"""Evaluate saved forecasts: accuracy, error grids, conformal intervals, hypoglycemia risk and alarms,
statistical tests, subgroups (CSII vs MDI) and runtime. Writes CSV tables and summary.md to --out.

  python -m hypotsfm.evaluate --runs runs --out results --score real
"""
from __future__ import annotations

import argparse
import glob
import os
from collections import defaultdict

import numpy as np
import pandas as pd
from sklearn.isotonic import IsotonicRegression

from . import conformal as cf
from . import metrics as M
from .stats import diebold_mariano, friedman_nemenyi

MED = 4  # index of the 0.5 quantile in QS


def load_runs(run_dir):
    runs = defaultdict(dict)
    for f in sorted(glob.glob(os.path.join(run_dir, "*.npz"))):
        base = os.path.basename(f)[:-4]
        tag, pid = base.rsplit("__", 1)
        runs[tag][pid] = dict(np.load(f, allow_pickle=True))
    return runs


def masked(Y, R, score):
    Y = Y.astype(float).copy()
    if score == "real":
        Y[~R.astype(bool)] = np.nan
    return Y


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", default="results")
    ap.add_argument("--score", default="real", choices=["real", "all"])
    ap.add_argument("--alpha", type=float, default=0.1)
    ap.add_argument("--horizons_min", default="30,60,120")
    ap.add_argument("--hypo_window_min", type=int, default=60)
    ap.add_argument("--ref", default="", help="reference run tag for Diebold-Mariano tests")
    ap.add_argument("--include", default="", help="regex: only evaluate run tags that match")
    ap.add_argument("--exclude_patients", default="", help="comma list of patients to drop (sensitivity)")
    ap.add_argument("--n_boot", type=int, default=2000)
    ap.add_argument("--align_origins", action="store_true",
                    help="restrict every run to the test/calibration origins shared by all runs (paired comparison)")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    runs = load_runs(a.runs)
    if a.include:
        import re
        runs = {k: v for k, v in runs.items() if re.search(a.include, k)}
    if a.exclude_patients:
        drop = set(a.exclude_patients.split(","))
        runs = {k: {p: d for p, d in v.items() if p not in drop} for k, v in runs.items()}
    if a.align_origins and runs:
        pids = set.intersection(*[set(v) for v in runs.values()])
        runs = {k: {p: v[p] for p in pids} for k, v in runs.items()}
        for p in pids:
            for part in ("cal", "test"):
                common = set.intersection(*[set(runs[k][p][f"{part}_origins"].tolist()) for k in runs])
                for k in runs:
                    d = runs[k][p]
                    keep = np.isin(d[f"{part}_origins"], sorted(common))
                    for f in ("origins", "q", "y", "real", "y0"):
                        d[f"{part}_{f}"] = d[f"{part}_{f}"][keep]
    hz = [int(x) for x in a.horizons_min.split(",")]

    acc, intv, risk, alarms, grids, rt = [], [], [], [], [], []
    per_patient_rmse = defaultdict(dict)
    sq_err = defaultdict(dict)
    for tag, pats in runs.items():
        any_p = next(iter(pats.values()))
        step, H = int(any_p["step"]), int(any_p["H"])
        # ---------- pooled calibration sets for Mondrian CQR and risk recalibration
        hw = min(H, a.hypo_window_min // step)
        cal_p, cal_lab = [], []
        for pid, d in pats.items():
            Yc = masked(d["cal_y"], d["cal_real"], "real")
            cal_p.append(M.p_below(d["cal_q"][:, :hw]).max(1))
            cal_lab.append(M.hypo_labels(d["cal_y0"], Yc[:, :hw]))
        cal_p, cal_lab = np.concatenate(cal_p), np.concatenate(cal_lab)
        iso = IsotonicRegression(out_of_bounds="clip").fit(cal_p, cal_lab) if 0 < cal_lab.sum() < len(cal_lab) else None
        # alarm threshold: highest threshold with calibration sensitivity >= 0.8
        thr = 0.5
        if cal_lab.sum() > 0:
            pc = iso.predict(cal_p) if iso is not None else cal_p
            for t in np.linspace(0.95, 0.01, 95):
                if (pc[cal_lab == 1] >= t).mean() >= 0.8:
                    thr = float(t)
                    break

        # pooled conformal calibration: calibration days of all patients (never test days)
        pq, py, pg = [], [], []
        for pid, d in pats.items():
            pq.append(d["cal_q"].astype(float))
            py.append(masked(d["cal_y"], d["cal_real"], a.score))
            pg.append(cf.regime_of(d["cal_y0"]))
        pq, py, pg = np.concatenate(pq), np.concatenate(py), np.concatenate(pg)
        c_pool = cf.cqr_fit(pq, py, a.alpha)
        c_pool_m = cf.cqr_fit(pq, py, a.alpha, groups=pg)

        test_p_all, test_lab_all = [], []
        for pid, d in pats.items():
            Yt = masked(d["test_y"], d["test_real"], a.score)
            Yc = masked(d["cal_y"], d["cal_real"], a.score)
            qt, qc = d["test_q"].astype(float), d["cal_q"].astype(float)
            rt.append({"run": tag, "patient": pid, "ms_per_forecast": float(d["test_ms"])})
            # ---------- accuracy and error grids at chosen horizons
            for m in hz:
                h = m // step - 1
                if h >= H or h < 0:
                    continue
                pm = M.point_metrics(Yt[:, h], qt[:, h, MED])
                pm.update({"wql": M.wql(Yt[:, h], qt[:, h]), "run": tag, "patient": pid, "horizon_min": m,
                           "csii": bool(d["csii"])})
                acc.append(pm)
                per_patient_rmse[(tag, m)][pid] = pm["rmse"]
                sq_err[(tag, m)][pid] = (qt[:, h, MED] - Yt[:, h], d["test_origins"])
                ok = ~np.isnan(Yt[:, h])
                grids.append({"run": tag, "patient": pid, "horizon_min": m, "ref": Yt[ok, h], "pred": qt[ok, h, MED]})
            # ---------- intervals: raw, CQR, Mondrian CQR, ACI
            lo_r, hi_r = cf.band(qt, a.alpha)
            c_all = cf.cqr_fit(qc, Yc, a.alpha)
            lo_c, hi_c = cf.cqr_apply(qt, a.alpha, c_all)
            g_c, g_t = cf.regime_of(d["cal_y0"]), cf.regime_of(d["test_y0"])
            c_m = cf.cqr_fit(qc, Yc, a.alpha, groups=g_c)
            lo_m, hi_m = cf.cqr_apply(qt, a.alpha, c_m, groups=g_t)
            stride_steps = max(1, int(np.median(np.diff(d["test_origins"])))) if len(d["test_origins"]) > 1 else 1
            lo_p, hi_p = cf.cqr_apply(qt, a.alpha, c_pool)
            lo_pm, hi_pm = cf.cqr_apply(qt, a.alpha, c_pool_m, groups=g_t)
            lo_a, hi_a = cf.aci_online(qt, Yt, a.alpha, H_delay=None if stride_steps == 1 else int(np.ceil(H / stride_steps)))
            for m in hz:
                h = m // step - 1
                if h >= H or h < 0:
                    continue
                for meth, (lo, hi) in {"raw": (lo_r, hi_r), "cqr": (lo_c, hi_c), "mondrian_cqr": (lo_m, hi_m),
                                       "aci": (lo_a, hi_a), "cqr_pooled": (lo_p, hi_p),
                                       "mondrian_pooled": (lo_pm, hi_pm)}.items():
                    for reg in ["all", "low"]:
                        sel = np.ones(len(Yt), bool) if reg == "all" else (g_t == "low")
                        if sel.sum() < 5:
                            continue
                        im = M.interval_metrics(Yt[sel, h], lo[sel, h], hi[sel, h], a.alpha)
                        im.update({"run": tag, "patient": pid, "horizon_min": m, "method": meth, "regime": reg})
                        intv.append(im)
            # ---------- hypoglycemia risk and alarms
            Yr = masked(d["test_y"], d["test_real"], "real")
            p = M.p_below(qt[:, :hw]).max(1)
            p_cal = iso.predict(p) if iso is not None else p
            lab = M.hypo_labels(d["test_y0"], Yr[:, :hw])
            test_p_all.append(p_cal)
            test_lab_all.append(lab)
            tmin = d["times_min"]
            o = d["test_origins"]
            span = slice(int(o.min()), int(o.max()) + hw + 1) if len(o) else slice(0, 0)
            real = d["real_full"][span].astype(bool)
            days = (tmin[span][-1] - tmin[span][0]) / 1440 if len(o) else 1
            alarm_t = tmin[o][p_cal >= thr]
            full_alarm = np.isin(tmin[span][real], alarm_t)
            am = M.alarm_metrics(tmin[span][real], d["y_full"][span][real], full_alarm, a.hypo_window_min, days)
            am.update({"run": tag, "patient": pid, "threshold": thr})
            alarms.append(am)
        tp, tl = np.concatenate(test_p_all), np.concatenate(test_lab_all)
        rm = M.risk_metrics(tl, tp)
        rm.update({"run": tag, "window_min": a.hypo_window_min, "recalibrated": iso is not None})
        risk.append(rm)
        pd.DataFrame(M.decision_curve(tl, tp)).assign(run=tag).to_csv(
            os.path.join(a.out, f"decision_curve__{tag}.csv"), index=False)

    # ---------- error-grid shares (pooled over patients)
    gz = []
    for (tag, m) in sorted({(g["run"], g["horizon_min"]) for g in grids}):
        ref = np.concatenate([g["ref"] for g in grids if g["run"] == tag and g["horizon_min"] == m])
        pr = np.concatenate([g["pred"] for g in grids if g["run"] == tag and g["horizon_min"] == m])
        row = {"run": tag, "horizon_min": m}
        row.update({f"clarke_{k}": v for k, v in M.zone_share(M.clarke_zones(ref, pr)).items()})
        row.update({f"parkes_{k}": v for k, v in M.zone_share(M.parkes_zones(ref, pr)).items()})
        gz.append(row)

    # ---------- statistics
    tests = []
    for m in hz:
        tags = [t for (t, mm) in per_patient_rmse if mm == m]
        if len(tags) >= 2:
            common = sorted(set.intersection(*[set(per_patient_rmse[(t, m)]) for t in tags]))
            if len(common) >= 3:
                tab = np.array([[per_patient_rmse[(t, m)][p] for t in tags] for p in common])
                pv, ranks, cd = friedman_nemenyi(tab)
                for t, r in zip(tags, ranks):
                    tests.append({"test": "friedman_nemenyi", "horizon_min": m, "run": t, "mean_rank": r,
                                  "friedman_p": pv, "nemenyi_cd": cd, "n_patients": len(common)})
        if a.ref and (a.ref, m) in sq_err:
            for t in tags:
                if t == a.ref:
                    continue
                wins = 0
                for pid, (e1, o1) in sq_err[(t, m)].items():
                    if pid not in sq_err[(a.ref, m)]:
                        continue
                    e2, o2 = sq_err[(a.ref, m)][pid]
                    common_o, i1, i2 = np.intersect1d(o1, o2, return_indices=True)
                    st, pv = diebold_mariano(e1[i1], e2[i2], h=max(1, m // 15))
                    tests.append({"test": "diebold_mariano", "horizon_min": m, "run": t, "vs": a.ref, "patient": pid,
                                  "dm_stat": st, "p": pv})

    out = {"accuracy": pd.DataFrame(acc), "intervals": pd.DataFrame(intv), "hypo_risk": pd.DataFrame(risk),
           "alarms": pd.DataFrame(alarms), "error_grids": pd.DataFrame(gz), "stats": pd.DataFrame(tests),
           "runtime": pd.DataFrame(rt)}
    for k, df in out.items():
        df.to_csv(os.path.join(a.out, f"{k}.csv"), index=False)

    # ---------- bootstrap CIs over patients (patients are the independent unit)
    rng = np.random.default_rng(0)
    ci_rows = []
    A_ = out["accuracy"]
    for (tag, m), g in (A_.groupby(["run", "horizon_min"]) if len(A_) else []):
        for col in ("rmse", "mard", "wql"):
            v = g[col].to_numpy()
            bs = rng.choice(v, size=(a.n_boot, len(v)), replace=True).mean(1)
            ci_rows.append({"run": tag, "horizon_min": m, "metric": col, "mean": v.mean(),
                            "ci_low": np.percentile(bs, 2.5), "ci_high": np.percentile(bs, 97.5), "n_patients": len(v)})
    I_ = out["intervals"]
    for (tag, m, meth, reg), g in (I_.groupby(["run", "horizon_min", "method", "regime"]) if len(I_) else []):
        v = g["coverage"].to_numpy()
        bs = rng.choice(v, size=(a.n_boot, len(v)), replace=True).mean(1)
        ci_rows.append({"run": tag, "horizon_min": m, "metric": f"coverage_{meth}_{reg}", "mean": v.mean(),
                        "ci_low": np.percentile(bs, 2.5), "ci_high": np.percentile(bs, 97.5), "n_patients": len(v)})
    out["bootstrap_ci"] = pd.DataFrame(ci_rows)
    out["bootstrap_ci"].to_csv(os.path.join(a.out, "bootstrap_ci.csv"), index=False)

    # ---------- summary
    lines = ["# Results summary", f"scoring: {a.score} readings, alpha={a.alpha}", ""]
    A = out["accuracy"]
    if len(A):
        lines += ["## Accuracy (mean over patients)", A.groupby(["run", "horizon_min"])[["rmse", "mae", "mard", "wql"]]
                  .mean().round(2).to_markdown(), ""]
        lines += ["## Accuracy by insulin delivery (CSII vs MDI)", A.groupby(["run", "horizon_min", "csii"])["rmse"]
                  .mean().round(2).unstack().to_markdown(), ""]
    I = out["intervals"]
    if len(I):
        lines += ["## 90% interval coverage / width", I.groupby(["run", "horizon_min", "method", "regime"])[["coverage", "width"]]
                  .mean().round(3).to_markdown(), ""]
    if len(out["hypo_risk"]):
        lines += ["## Hypoglycemia onset risk", out["hypo_risk"].round(3).to_markdown(index=False), ""]
    if len(out["alarms"]):
        lines += ["## Alarms (event level)", out["alarms"].groupby("run")[["sensitivity", "false_alarms_per_day",
                  "median_lead_min"]].mean().round(2).to_markdown(), ""]
    if len(gz):
        lines += ["## Error grids (% of points)", out["error_grids"].round(1).to_markdown(index=False), ""]
    if len(rt):
        lines += ["## Runtime", out["runtime"].groupby("run")["ms_per_forecast"].mean().round(2).to_markdown(), ""]
    with open(os.path.join(a.out, "summary.md"), "w") as f:
        f.write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
