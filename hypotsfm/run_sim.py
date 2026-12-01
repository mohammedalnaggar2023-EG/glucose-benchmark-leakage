"""Simulator experiments (ground truth known).

  python -m hypotsfm.run_sim leakage --sim_dir data/sim --out results_sim
  python -m hypotsfm.run_sim interventional --sim_dir data/sim --out results_sim

leakage: on 5-min virtual CGM, compare
  A  base-paper protocol: interpolated context, scored against interpolated targets
  B  same forecasts as A, scored against the true 5-min CGM          -> target leakage = B - A
  C  causal context (only readings already taken), scored vs truth   -> context leakage = C - B
  D  true 5-min context, scored vs truth (what a real 5-min CGM allows)
interventional: paired factual / counterfactual simulations from the same physiological state
  (+40 g carbs or +3 U bolus announced at the origin); compares each model's predicted response
  with the true response of the simulated patient.
"""
from __future__ import annotations

import argparse
import copy
import glob
import os

import numpy as np
import pandas as pd

from .data import build_series, day_split, load_patient
from .models import QS, Chronos2, FMPhysioHybrid, LGBMQuantile, TimesFM25, valid_origins
from .sim import SAMPLE_MIN, interpolate_like_hupa

MED = int(np.argmin(np.abs(QS - 0.5)))


def causal_interp(g5: np.ndarray, t: int, phase: int = 0) -> np.ndarray:
    """What is knowable at step t: real readings up to t, linearly joined, last real reading carried forward."""
    idx = np.arange(t + 1)
    knots = idx[(idx - phase) % 3 == 0]
    out = np.interp(idx, knots, g5[knots])
    out[knots[-1]:] = g5[knots[-1]]
    return out


def _ctx_window(g5, gi, o, L, cond):
    """Last L context values at origin o under condition A (interpolated), C (causal) or D (true 5-min)."""
    if cond == "A":
        return gi[o + 1 - L: o + 1]
    if cond == "D":
        return g5[o + 1 - L: o + 1]
    idx = np.arange(o + 1 - L, o + 1)
    k0 = ((o + 1 - L) // 3) * 3
    knots = np.arange(k0, o + 1, 3)
    out = np.interp(idx, knots, g5[knots])
    out[idx >= knots[-1]] = g5[knots[-1]]
    return out


def _lgbm_leakage(series, Hs, L=24, train_stride=6):
    """Global squared-error LightGBM per context condition, trained on all patients' pre-test days with
    contexts built the same way as at test time (A: interpolated targets, as in the earlier protocol;
    C and D: true targets). Returns {(pid, cond): (n_origins, max(Hs)) predictions}."""
    import lightgbm as lgb
    H = max(Hs)

    def feats(C):
        return np.hstack([C, C[:, -1:] - C[:, -2:-1], C[:, -1:] - C[:, -4:-3]])

    out = {}
    for cond in ("A", "C", "D"):
        Xs, Ys = [], []
        for pid, (g5, gi, te0, origins) in series.items():
            tr = np.arange(L, te0 - H, train_stride)
            nan_c = np.concatenate([[0], np.cumsum(np.isnan(g5))])
            tr = tr[(nan_c[tr + H + 1] - nan_c[tr + 1 - L]) == 0]
            if len(tr) == 0:
                continue
            C = np.stack([_ctx_window(g5, gi, o, L, cond) for o in tr])
            tgt = gi if cond == "A" else g5
            Xs.append(feats(C))
            Ys.append(np.stack([tgt[tr + h] - C[:, -1] for h in Hs], 1))
        X, Y = np.vstack(Xs), np.vstack(Ys)
        models = [lgb.LGBMRegressor(objective="regression", num_leaves=31, learning_rate=0.05, n_estimators=300,
                                    min_child_samples=20, verbose=-1).fit(X, Y[:, j]) for j in range(len(Hs))]
        for pid, (g5, gi, te0, origins) in series.items():
            C = np.stack([_ctx_window(g5, gi, o, L, cond) for o in origins])
            P = np.full((len(origins), H), np.nan)
            for j, h in enumerate(Hs):
                P[:, h - 1] = C[:, -1] + models[j].predict(feats(C))
            out[(pid, cond)] = P
        print("lgbm leakage condition", cond, "trained on", len(X), "windows", flush=True)
    return out


def leakage(a):
    files = sorted(glob.glob(os.path.join(a.sim_dir, "*.csv")))
    fm = Chronos2(ctx=a.ctx_steps) if not a.no_fm else None
    extra = [m for m in a.extra_models.split(",") if m]
    tfm = TimesFM25(ctx=a.ctx_steps) if "timesfm25" in extra else None
    keep = {}
    Hs = [6, 12]  # 30, 60 min at 5-min steps
    H = max(Hs)
    rows = []
    for f in files:
        pid = os.path.basename(f)[:-4]
        g5 = pd.read_csv(f, sep=";")["glucose"].interpolate(limit=2, limit_area="inside").to_numpy(float)
        if len(g5) < a.min_days * 288:
            print(pid, "skipped: record shorter than", a.min_days, "days", flush=True)
            continue
        idx = np.arange(len(g5))
        knots = idx[(idx % 3 == 0) & ~np.isnan(g5)]
        gi = np.interp(idx, knots, g5[knots])  # 15-min subsample, linearly interpolated (HUPA-UCM style)
        gi[np.isnan(g5)] = np.nan
        n = len(g5)
        te0 = n - int(a.test_days * 288)
        cand = np.arange(max(te0, a.ctx_steps), n - H, a.stride)
        nan_c = np.concatenate([[0], np.cumsum(np.isnan(g5))])
        ok = (nan_c[cand + H + 1] - nan_c[cand + 1 - a.ctx_steps]) == 0  # complete context and targets
        origins = cand[ok]
        if len(origins) < 20:
            print(pid, "skipped: too few complete windows", flush=True)
            continue
        Ytrue = np.stack([g5[origins + h] for h in range(1, H + 1)], 1)
        Yint = np.stack([gi[origins + h] for h in range(1, H + 1)], 1)
        ctxA = [gi[max(0, o + 1 - a.ctx_steps): o + 1] for o in origins]
        ctxC = [causal_interp(g5, o)[max(0, o + 1 - a.ctx_steps): o + 1] for o in origins]
        ctxD = [g5[max(0, o + 1 - a.ctx_steps): o + 1] for o in origins]
        preds = {}
        for name, ctxs in (("A", ctxA), ("C", ctxC), ("D", ctxD)):
            preds[("persistence", name)] = np.stack([np.full(H, c[-1]) for c in ctxs])
            if fm is not None:
                out = []
                for b in range(0, len(ctxs), 64):
                    qs, _ = fm.pipe.predict_quantiles([{"target": c.astype(np.float32)} for c in ctxs[b:b + 64]],
                                                      prediction_length=H, quantile_levels=[0.5])
                    out += [np.asarray(q)[0, :, 0] for q in qs]
                preds[("chronos2", name)] = np.stack(out)
            if tfm is not None:
                out = []
                for b in range(0, len(ctxs), 64):
                    pt, _ = tfm.m.forecast(horizon=H, inputs=[c.astype(np.float32) for c in ctxs[b:b + 64]])
                    out += list(np.asarray(pt)[:, :H])
                preds[("timesfm25", name)] = np.stack(out)
        phase = np.where(origins % 3 == 0, "real", "interpolated")
        keep[pid] = dict(g5=g5, gi=gi, te0=te0, origins=origins, Ytrue=Ytrue, Yint=Yint, phase=phase, preds=preds)
        print(pid, "forecasts done", flush=True)
    if "lgbm" in extra:
        lp = _lgbm_leakage({p: (k["g5"], k["gi"], k["te0"], k["origins"]) for p, k in keep.items()}, Hs)
        for (p, cond), P in lp.items():
            keep[p]["preds"][("lgbm", cond)] = P
    for pid, k in keep.items():
        origins, Ytrue, Yint, phase, preds = k["origins"], k["Ytrue"], k["Yint"], k["phase"], k["preds"]
        for (model, cond), P in preds.items():
            for h in Hs:
                for ph in ("all", "real", "interpolated"):
                    m = np.ones(len(origins), bool) if ph == "all" else phase == ph
                    e_true = P[m, h - 1] - Ytrue[m, h - 1]
                    rows.append({"patient": pid, "model": model, "context": cond, "horizon_min": h * SAMPLE_MIN,
                                 "origin_phase": ph, "rmse_vs_true": float(np.sqrt(np.mean(e_true ** 2))),
                                 "rmse_vs_interp": float(np.sqrt(np.mean((P[m, h - 1] - Yint[m, h - 1]) ** 2))),
                                 "n": int(m.sum())})
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(a.out, f"sim_leakage_long{a.suffix}.csv"), index=False)
    # summary: protocol A as reported (vs interpolated) vs honest causal protocol C (vs truth)
    s = []
    for (model, h, ph), g in df.dropna().groupby(["model", "horizon_min", "origin_phase"]):
        piv = g.pivot_table(index="patient", columns="context", values=["rmse_vs_true", "rmse_vs_interp"])
        A_rep = piv[("rmse_vs_interp", "A")]
        A_true = piv[("rmse_vs_true", "A")]
        C_true = piv[("rmse_vs_true", "C")]
        D_true = piv[("rmse_vs_true", "D")]
        s.append({"model": model, "horizon_min": h, "origin_phase": ph,
                  "A_reported_rmse": A_rep.mean(), "A_vs_truth": A_true.mean(), "C_causal_vs_truth": C_true.mean(),
                  "D_true5min_vs_truth": D_true.mean(),
                  "target_leakage": (A_true - A_rep).mean(), "context_leakage": (C_true - A_true).mean(),
                  "inflation_pct": ((C_true - A_rep) / C_true * 100).mean(),
                  "patients_inflated": int((A_rep < C_true).sum()), "n_patients": len(piv)})
    sm = pd.DataFrame(s)
    sm.to_csv(os.path.join(a.out, f"sim_leakage_summary{a.suffix}.csv"), index=False)
    print(sm.round(2).to_string())


# ------------------------------------------------------------------ interventional audit
class _Planned:
    """Replays recorded actions in a copied environment; optional extra bolus at one step."""

    def __init__(self, df, k0, extra_bolus_step=None, extra_bolus=0.0):
        self.df, self.k0, self.eb_step, self.eb = df, k0, extra_bolus_step, extra_bolus


def _branch(env0, df, k0, steps, extra_carb_min=None, extra_carb=0.0, extra_bolus_step=None, extra_bolus=0.0):
    from simglucose.controller.base import Action
    env = copy.deepcopy(env0)
    if extra_carb_min is not None:
        env.scenario.extra = {extra_carb_min: extra_carb}
    bg = []
    for k in range(k0, k0 + steps):
        r = df.iloc[k]
        bol = r["bolus_volume_delivered"] + (extra_bolus if k == extra_bolus_step else 0.0)
        env.step(Action(basal=r["basal_rate"] / SAMPLE_MIN, bolus=bol / SAMPLE_MIN))
        bg.append(env.patient.observation.Gsub)
    return np.array(bg)


def interventional(a):
    from simglucose.controller.base import Action
    from .sim import _make_env, _patient_params, meal_plan
    files = sorted(glob.glob(os.path.join(a.sim_dir, "*.csv")))
    pids = [os.path.basename(f)[:-4] for f in files]
    names = [f"adult#{i:03d}" for i in range(1, 11)] + [f"adolescent#{i:03d}" for i in range(1, 11)]
    series = {p: build_series(p, load_patient(f), "native15") for p, f in zip(pids, files)}
    H = 8  # 120 min on the 15-min grid
    scen = "C4_announced"
    splits = {p: day_split(len(series[p].y), 15, 3, 3, 30) for p in pids}
    fm = Chronos2(ctx=192)
    out_long = os.path.join(a.out, "sim_interventional_long.csv")
    rows, done = [], set()
    if os.path.exists(out_long):  # resume: keep finished patients
        prev = pd.read_csv(out_long)
        rows, done = prev.to_dict("records"), set(prev.patient)
    for j, (p, f) in enumerate(zip(pids, files)):
        if a.max_patients and j >= a.max_patients:
            break
        if p in done:
            continue
        if len(series[p].y) < a.min_days * 96:  # simulator stopped early (extreme glucose)
            print(p, "skipped: record shorter than", a.min_days, "days", flush=True)
            continue
        others = [(series[q], splits[q][0]) for q in pids if q != p]
        lgbm = LGBMQuantile().fit(others, H, scen)
        models = {"chronos2_zeroshot": fm, "lgbm_global": lgbm}
        if not a.skip_hybrid:
            models["chronos2+physio"] = FMPhysioHybrid(fm, fit_stride=8).fit(others, H, scen)
        ps = series[p]
        o = valid_origins(ps, splits[p][2], 192, H, 1)
        rng = np.random.default_rng(j)
        o = np.sort(rng.choice(o, size=min(a.n_origins, len(o)), replace=False))
        # re-run the simulation to reach each origin's exact physiological state
        seed = a.seed + j
        rng_sim = np.random.default_rng(seed)
        meals = meal_plan(a.days, rng_sim)
        env, start = _make_env(names[j], seed, meals)
        df5 = pd.read_csv(f, sep=";")
        env.reset()
        t5 = pd.to_datetime(df5["time"])
        k_of = {t: k for k, t in enumerate(t5)}
        targets = {k_of[ps.t[i]]: i for i in o}
        kmax = max(targets) + 1
        for k in range(kmax):
            if k in targets:
                i = targets[k]
                steps = H * 3 + 1
                base = _branch(env, df5, k, steps)
                carb = _branch(env, df5, k, steps, extra_carb_min=(k + 1) * SAMPLE_MIN, extra_carb=40.0)
                bol = _branch(env, df5, k, steps, extra_bolus_step=k + 1, extra_bolus=3.0)
                # true effects at the 15-min grid points t_i + 15h (h = 1..H); branch index 0 = state after step k
                idx = [3 * h - 1 for h in range(1, H + 1)]
                true_eff = {"carbs": (carb - base)[idx], "bolus": (bol - base)[idx]}
                for mname, m in models.items():
                    q0 = m.predict(ps, np.array([i]), H, scen)[0, :, MED]
                    for key, dose in (("carbs", 40.0), ("bolus", 3.0)):
                        ps2 = copy.copy(ps)
                        ps2.cov = dict(ps.cov)
                        arr = ps.cov[key].copy()
                        arr[i + 1] += dose
                        ps2.cov[key] = arr
                        q1 = m.predict(ps2, np.array([i]), H, scen)[0, :, MED]
                        pe = q1 - q0
                        for h in (4, 8):
                            rows.append({"patient": p, "origin": int(i), "model": mname, "input": key, "dose": dose,
                                         "horizon_min": h * 15, "true_effect": float(true_eff[key][h - 1]),
                                         "pred_effect": float(pe[h - 1])})
            r = df5.iloc[k]
            env.step(Action(basal=r["basal_rate"] / SAMPLE_MIN, bolus=r["bolus_volume_delivered"] / SAMPLE_MIN))
        print(p, "done", flush=True)
        pd.DataFrame(rows).to_csv(out_long, index=False)
    df = pd.DataFrame(rows)
    df.to_csv(out_long, index=False)
    g = df.groupby(["model", "input", "horizon_min"])
    sm = g.apply(lambda d: pd.Series({
        "true_effect_mean": d.true_effect.mean(), "pred_effect_mean": d.pred_effect.mean(),
        "sign_agreement": float(np.mean(np.sign(d.pred_effect) == np.sign(d.true_effect))),
        "effect_mae": float(np.mean(np.abs(d.pred_effect - d.true_effect))),
        "effect_corr": float(np.corrcoef(d.pred_effect, d.true_effect)[0, 1]) if d.pred_effect.std() > 0 else np.nan,
        "n": len(d)})).reset_index()
    sm.to_csv(os.path.join(a.out, "sim_interventional_summary.csv"), index=False)
    print(sm.round(3).to_string())


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["leakage", "interventional", "remedy"])
    ap.add_argument("--sim_dir", required=True)
    ap.add_argument("--out", default="results_sim")
    ap.add_argument("--ctx_steps", type=int, default=288)
    ap.add_argument("--test_days", type=float, default=3)
    ap.add_argument("--stride", type=int, default=2)
    ap.add_argument("--no_fm", action="store_true")
    ap.add_argument("--extra_models", default="", help="comma list: timesfm25,lgbm")
    ap.add_argument("--suffix", default="")
    ap.add_argument("--n_origins", type=int, default=12)
    ap.add_argument("--max_patients", type=int, default=0)
    ap.add_argument("--days", type=int, default=12)
    ap.add_argument("--seed", type=int, default=100)
    ap.add_argument("--min_days", type=float, default=9)
    ap.add_argument("--skip_hybrid", action="store_true")
    ap.add_argument("--rand_dir", default="data/sim_rand")
    ap.add_argument("--regimes", default="obs,rand,both")
    ap.add_argument("--folds", type=int, default=4)
    ap.add_argument("--fit_stride", type=int, default=8)
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    {"leakage": leakage, "interventional": interventional, "remedy": remedy}[a.cmd](a)



# ------------------------------------------------------------------ remedy: interventional training data
def remedy(a):
    """Does training on simulator data with randomized (glucose-independent) inputs fix input blindness?

    Test set = the observational virtual patients and the exact origins / true responses of the
    interventional audit (read from sim_interventional_long.csv). Models are trained with K-fold
    cross-validation over virtual-patient identity on observational, randomized or combined cohorts,
    never on the test patient (in either cohort)."""
    true = pd.read_csv(os.path.join(a.out, "sim_interventional_long.csv"))
    true = true[true.model == "chronos2_zeroshot"]
    test_pids = sorted(true.patient.unique())
    H, scen = 8, "C4_announced"

    def load(d):
        out = {}
        for f in sorted(glob.glob(os.path.join(d, "*.csv"))):
            p = os.path.basename(f)[:-4]
            ps = build_series(p, load_patient(f), "native15")
            if len(ps.y) >= a.min_days * 96:
                out[p] = ps
        return out

    obs, rnd = load(a.sim_dir), load(a.rand_dir)
    folds = {p: i % a.folds for i, p in enumerate(sorted(set(obs) | set(rnd)))}
    fm = Chronos2(ctx=192)
    rows, acc = [], []
    for regime in a.regimes.split(","):
        for k in range(a.folds):
            tests = [p for p in test_pids if folds[p] == k]
            if not tests:
                continue
            train = []
            if regime in ("obs", "both"):
                train += [(obs[q], day_split(len(obs[q].y), 15, 3, 3, 30)[0]) for q in obs if folds[q] != k]
            if regime in ("rand", "both"):
                # randomized cohort: all days are training data (it is never tested)
                train += [(rnd[q], slice(0, len(rnd[q].y))) for q in rnd if folds[q] != k]
            models = {f"lgbm_global[{regime}]": LGBMQuantile().fit(train, H, scen)}
            if not a.skip_hybrid:
                models[f"chronos2+physio[{regime}]"] = FMPhysioHybrid(fm, fit_stride=a.fit_stride).fit(train, H, scen)
            for p in tests:
                ps = obs[p]
                origins = np.array(sorted(true[true.patient == p].origin.unique()))
                for mname, m in models.items():
                    q0 = m.predict(ps, origins, H, scen)[..., MED]
                    for key, dose in (("carbs", 40.0), ("bolus", 3.0)):
                        ps2 = copy.copy(ps)
                        ps2.cov = dict(ps.cov)
                        arr = ps.cov[key].copy()
                        arr[origins + 1] += dose
                        ps2.cov[key] = arr
                        eff = m.predict(ps2, origins, H, scen)[..., MED] - q0
                        for j, i in enumerate(origins):
                            for h in (4, 8):
                                t = true[(true.patient == p) & (true.origin == i) & (true.input == key) & (true.horizon_min == h * 15)]
                                rows.append({"patient": p, "origin": int(i), "model": mname, "input": key, "horizon_min": h * 15,
                                             "true_effect": float(t.true_effect.iloc[0]), "pred_effect": float(eff[j, h - 1])})
                    # forecast accuracy on the observational test window (does the remedy cost accuracy?)
                    o = valid_origins(ps, day_split(len(ps.y), 15, 3, 3, 30)[2], 192, H, 2)
                    qq = m.predict(ps, o, H, scen)[..., MED]
                    Y = np.stack([ps.y[o + h] for h in range(1, H + 1)], 1)
                    for h in (2, 4, 8):
                        e = qq[:, h - 1] - Y[:, h - 1]
                        e = e[~np.isnan(e)]
                        acc.append({"patient": p, "model": mname, "horizon_min": h * 15, "rmse": float(np.sqrt(np.mean(e ** 2)))})
            print(regime, "fold", k, "done", flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(a.out, "sim_remedy_long.csv"), index=False)
    pd.DataFrame(acc).to_csv(os.path.join(a.out, "sim_remedy_accuracy.csv"), index=False)
    sm = df.groupby(["model", "input", "horizon_min"]).apply(lambda d: pd.Series({
        "true_effect_mean": d.true_effect.mean(), "pred_effect_mean": d.pred_effect.mean(),
        "fraction_recovered": d.pred_effect.mean() / d.true_effect.mean(),
        "sign_agreement": float(np.mean(np.sign(d.pred_effect) == np.sign(d.true_effect))),
        "effect_mae": float(np.mean(np.abs(d.pred_effect - d.true_effect))),
        "effect_corr": float(np.corrcoef(d.pred_effect, d.true_effect)[0, 1]) if d.pred_effect.std() > 0 else np.nan,
        "n": len(d)})).reset_index()
    sm.to_csv(os.path.join(a.out, "sim_remedy_summary.csv"), index=False)
    print(sm.round(3).to_string())
    print(pd.DataFrame(acc).groupby(["model", "horizon_min"]).rmse.mean().unstack().round(2))


if __name__ == "__main__":
    main()
