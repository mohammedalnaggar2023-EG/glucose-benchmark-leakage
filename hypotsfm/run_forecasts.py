"""Generate calibration + test forecasts for every (model, scenario, training regime, patient).

Training regimes (RQ2)
  zeroshot : foundation model used as is (context only)
  local    : fitted on the patient's own chronological training split
  global   : fitted on other patients only (K-fold leave-patients-out) -> unseen-patient generalisation
Outputs one .npz per run in --out, consumed by evaluate.py.

Example
  python -m hypotsfm.run_forecasts --data_dir HUPA-UCM/Preprocessed --protocol native15 \
      --models persistence,lgbm,chronos2 --scenarios C0_cgm_only,C2_physio_past --horizon_min 120
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np

from .data import build_series, chrono_split, day_split, load_dir
from .models import (ARIMA, Chronos2, FMPhysioHybrid, LGBMQuantile, NHiTSLite, Persistence, QS, SimAugmented, TimesFM25,
                     timed_predict, valid_origins)

ZERO_SHOT = {"chronos2", "timesfm25", "arima"}


def make_model(name, ctx, device):
    if name == "persistence":
        return Persistence(), "local"
    if name == "arima":
        return ARIMA(), "zeroshot"
    if name == "lgbm":
        return LGBMQuantile(tune=True), "global"
    if name == "lgbm_mono":  # physiological sign (monotone) constraints on insulin and carbohydrate inputs
        return LGBMQuantile(tune=True, monotone=True), "global"
    if name == "lgbm_l2":  # same squared-error + residual-quantile construction, unconstrained (ablation)
        return LGBMQuantile(tune=True, point=True), "global"
    if name == "lgbm_mono_simaug":
        m = SimAugmented(LGBMQuantile(tune=True, monotone=True), os.environ.get("SIM_RAND_DIR", "data/sim_rand"))
        m.name = "lgbm_mono_simaug"
        return m, "global"
    if name == "lgbm_simaug":  # global LightGBM + randomized simulator cohort in training
        return SimAugmented(LGBMQuantile(tune=True), os.environ.get("SIM_RAND_DIR", "data/sim_rand")), "global"
    if name == "lgbm_local":
        m = LGBMQuantile(n_estimators=150)
        m.name = "lgbm_local"
        return m, "local"
    if name == "chronos2":
        return Chronos2(ctx=ctx, device=device), "zeroshot"
    if name == "chronos2_ctx7d":  # personalization through longer individual history (in-context)
        m = Chronos2(ctx=ctx * 7 // 2, device=device)
        m.name = "chronos2_ctx7d"
        return m, "zeroshot"
    if name == "chronos2_lora_global":
        return Chronos2(ctx=ctx, device=device, finetune=True), "global"
    if name == "chronos2_lora_local":
        return Chronos2(ctx=ctx, device=device, finetune=True), "local"
    if name == "chronos2_physio_hybrid":
        return FMPhysioHybrid(Chronos2(ctx=ctx, device=device), fit_stride=16), "global"
    if name == "nhits":  # trained deep baseline (global, leave-patients-out)
        return NHiTSLite(), "global"
    if name.startswith("chronos2_lpofull") or name.startswith("chronos2_ctx7d_ftlpo"):
        # fine-tuning sensitivity analyses, leave-patients-out: full fine-tuning, or LoRA with 7-day context
        full = name.startswith("chronos2_lpofull")
        steps = int(name.rsplit("lpofull" if full else "ftlpo", 1)[1])
        m = Chronos2(ctx=ctx if full else ctx * 7 // 2, device=device, finetune=True, ft_steps=steps, ft_batch=16,
                     ft_mode="full" if full else "lora", ft_lr=1e-5 if full else 1e-4)
        m.name = name
        return m, "global"
    if name.startswith("chronos2_ftlpo"):  # LoRA fine-tuning per fold on other patients only (leave-patients-out)
        steps = int(name[len("chronos2_ftlpo"):] or os.environ.get("FT_STEPS", "150"))
        m = Chronos2(ctx=ctx, device=device, finetune=True, ft_steps=steps, ft_batch=16)
        m.name = name
        return m, "global"
    if name.startswith("chronos2_ft"):  # Chronos-2 fine-tuned with LoRA once on all patients' training days
        steps = int(name[len("chronos2_ft"):] or os.environ.get("FT_STEPS", "150"))  # e.g. chronos2_ft500
        m = Chronos2(ctx=ctx, device=device, finetune=True, ft_steps=steps, ft_batch=16)
        m.name = name
        return m, "pooled"
    if name == "timesfm25":
        return TimesFM25(ctx=ctx), "zeroshot"
    raise ValueError(name)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--protocol", default="native15", choices=["native15", "interp5", "sub15"])
    ap.add_argument("--models", default="persistence,lgbm,chronos2")
    ap.add_argument("--scenarios", default="C0_cgm_only")
    ap.add_argument("--horizon_min", type=int, default=120)
    ap.add_argument("--ctx_hours", type=float, default=48)
    ap.add_argument("--stride", type=int, default=1, help="use every k-th valid origin (compute budget)")
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--patients", default="", help="comma list to restrict (pilot runs)")
    ap.add_argument("--origins", default="real", choices=["real", "all"],
                    help="'all' replicates earlier work (origins on interpolated points) for the leakage audit")
    ap.add_argument("--split", default="days", choices=["days", "fraction"])
    ap.add_argument("--cal_days", type=float, default=3)
    ap.add_argument("--test_days", type=float, default=3)
    ap.add_argument("--max_train_days", type=float, default=30)
    ap.add_argument("--test_days_max", type=float, default=0,
                    help="if >0: per-patient test window = min(this, record days - context - cal_days) (extended-window sensitivity)")
    ap.add_argument("--exclude", default="", help="comma list of patients to drop (sensitivity analyses)")
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--out", default="runs")
    a = ap.parse_args(argv)

    os.makedirs(a.out, exist_ok=True)
    raw = load_dir(a.data_dir)
    if a.patients:
        raw = {k: v for k, v in raw.items() if k in a.patients.split(",")}
    if a.exclude:
        raw = {k: v for k, v in raw.items() if k not in a.exclude.split(",")}
    series = {pid: build_series(pid, df, a.protocol) for pid, df in raw.items()}
    step = next(iter(series.values())).step_min
    H = a.horizon_min // step
    ctx = int(a.ctx_hours * 60 / step)
    pids = sorted(series)
    fold_of = {p: i % a.folds for i, p in enumerate(pids)}
    if a.split == "days":
        def _td(p):
            if a.test_days_max <= 0:
                return a.test_days
            days = len(series[p].y) * step / 1440
            return max(a.test_days, min(a.test_days_max, days - a.ctx_hours / 24 - a.cal_days))
        splits = {p: day_split(len(series[p].y), step, a.cal_days, _td(p), a.max_train_days) for p in pids}
    else:
        splits = {p: chrono_split(len(series[p].y)) for p in pids}

    for mname in a.models.split(","):
        for scen in a.scenarios.split(","):
            model, regime = make_model(mname, ctx, a.device)
            tag = f"{a.protocol}-{a.origins}__{mname}__{scen}"
            fitted_fold = None
            order = sorted(pids, key=lambda q: (fold_of[q], q)) if regime == "global" else pids
            for p in order:
                ps = series[p]
                tr, ca, te = splits[p]
                if regime == "local":
                    model.fit([(ps, tr)], H, scen)
                elif regime == "pooled" and fitted_fold is None:
                    # one fit on every patient's training days (out-of-time; test days are never seen)
                    model.fit([(series[q], splits[q][0]) for q in pids], H, scen)
                    fitted_fold = "all"
                elif regime == "global" and fitted_fold != fold_of[p]:
                    # other patients' data up to their own calibration window (capped), never the test patient
                    train = [(series[q], splits[q][0]) for q in pids if fold_of[q] != fold_of[p]]
                    model.fit(train, H, scen)
                    fitted_fold = fold_of[p]
                res = {}
                for part, sl in (("cal", ca), ("test", te)):
                    o = valid_origins(ps, sl, max(ctx, 16), H, a.stride, require_real=(a.origins == "real"))
                    q, ms = timed_predict(model, ps, o, H, scen)
                    Y = np.stack([ps.y[o + h] for h in range(1, H + 1)], 1)
                    R = np.stack([ps.is_real[o + h] for h in range(1, H + 1)], 1)
                    res.update({f"{part}_origins": o, f"{part}_q": q.astype(np.float32), f"{part}_y": Y,
                                f"{part}_real": R, f"{part}_y0": ps.y[o], f"{part}_ms": ms})
                np.savez_compressed(os.path.join(a.out, f"{tag}__{p}.npz"), **res,
                                    times_min=((ps.t - ps.t[0]).total_seconds() / 60).to_numpy(),
                                    y_full=ps.y, real_full=ps.is_real, csii=ps.csii, step=step, H=H,
                                    regime=regime, qs=QS)
                print(f"{tag} {p}: test n={len(res['test_origins'])}, {res['test_ms']:.1f} ms/forecast", flush=True)
    with open(os.path.join(a.out, "config.json"), "w") as f:
        json.dump(vars(a), f, indent=1)


if __name__ == "__main__":
    main()
