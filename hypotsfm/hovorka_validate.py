"""Validation of the in-house Hovorka implementation (Supplement S8).

1. Numerical: 1-min forward Euler vs an adaptive stiff solver (scipy LSODA, rtol 1e-8) on the same equations,
   for the paired-counterfactual quantity used in the paper (effect of +40 g or +3 U over 120 min), starting
   from saved in-simulation states.
2. Pharmacodynamic plausibility: plasma-insulin Tmax and glucose-lowering time course after a 1 U bolus, and
   glucose rise after 40 g of carbohydrate, versus published values for rapid-acting analogues and meals.
3. Therapy-parameter consistency: model-implied insulin sensitivity (mg/dL per U) and carbohydrate ratio
   (g/U) multiplied by the simulated total daily dose, compared with the empirical 1700-1800 and 450-500 rules.
4. Glycaemic face validity: CGM summary statistics of the simulated cohort versus HUPA-UCM and MetaboNet.

  python -m hypotsfm.hovorka_validate --obs data/hov_obs --hupa data/hupa --mbn data/mbn --out res_v2
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

from .hovorka import MGDL, Patient


def load_patient(d, pid):
    z = np.load(os.path.join(d, pid + ".npz"))
    pat = Patient.__new__(Patient)
    pat.p = json.loads(str(z["params"]))
    pat.basal, pat.isf = float(z["basal"]), 1.0
    return pat, z


def euler(pat, x0, minutes, bolus=0.0, carbs=0.0):
    x, g = x0.copy(), []
    for t in range(minutes):
        x = pat.step(x, pat.basal, bolus if t == 0 else 0.0, carbs if t == 0 else 0.0)
        g.append(x[10])
    return np.array(g) * MGDL, x


def ivp(pat, x0, minutes, bolus=0.0, carbs=0.0):
    """Same equations, adaptive solver; the bolus/meal enter as the same 1-min square pulse as in Euler."""
    u_b = pat.basal * 1000 / 60

    def f(t, x, u, c):
        x = x.copy()
        x[:6] = np.maximum(x[:6], 0)
        x[8:10] = np.maximum(x[8:10], 0)
        return pat.deriv(x, u, c)

    s1 = solve_ivp(f, (0, 1), x0, method="LSODA", rtol=1e-8, atol=1e-10,
                   args=(u_b + bolus * 1000, carbs * 1000 / 180))
    s2 = solve_ivp(f, (1, minutes), s1.y[:, -1], method="LSODA", rtol=1e-8, atol=1e-10,
                   t_eval=np.arange(1, minutes + 1), args=(u_b, 0.0))
    return np.concatenate([[s1.y[10, -1]], s2.y[10, 1:]]) * MGDL


def numerical(a, pids, rng):
    rows = []
    for pid in pids:
        pat, z = load_patient(a.obs, pid)
        st = z["states"]
        for k in rng.choice(np.arange(300, len(st) - 100), a.n_states, replace=False):
            x0 = st[k].copy()
            # free running from this state (no further scheduled inputs): factual vs counterfactual
            base_e, _ = euler(pat, x0, 120)
            base_i = ivp(pat, x0, 120)
            for kind, amt in (("carbs", 40.0), ("bolus", 3.0)):
                kw = {kind: amt}
                ce, _ = euler(pat, x0, 120, **kw)
                ci = ivp(pat, x0, 120, **kw)
                for h in (30, 60, 120):
                    ee, ei = ce[h - 1] - base_e[h - 1], ci[h - 1] - base_i[h - 1]
                    rows.append(dict(pid=pid, state=int(k), input=kind, horizon_min=h, effect_euler=ee,
                                     effect_ivp=ei, abs_diff=abs(ee - ei), rel_diff=abs(ee - ei) / max(abs(ei), 1e-6)))
                rows.append(dict(pid=pid, state=int(k), input=kind, horizon_min=-1,
                                 effect_euler=np.nan, effect_ivp=np.nan,
                                 abs_diff=float(np.max(np.abs(ce - ci))), rel_diff=np.nan))  # max trajectory gap
    return pd.DataFrame(rows)


def pharmacodynamics(a, pids):
    rows = []
    for pid in pids:
        pat, z = load_patient(a.obs, pid)
        x0 = pat._steady(pat.basal, 3000)
        # plasma insulin after 1 U on top of basal
        x, ins = x0.copy(), []
        for t in range(480):
            x = pat.step(x, pat.basal, 1.0 if t == 0 else 0.0, 0.0)
            ins.append(x[2])
        ins = np.array(ins) - x0[2]
        # euglycaemic-clamp analogue: glucose masses held at steady state; the glucose infusion needed equals the
        # extra insulin-dependent disposal plus EGP suppression (the quantity measured in clamp PK/PD studies)
        x, gir = x0.copy(), []
        for t in range(600):
            x = pat.step(x, pat.basal, 1.0 if t == 0 else 0.0, 0.0)
            x[6], x[7] = x0[6], x0[7]
            gir.append((x[3] - x0[3]) * x0[6] + (x[4] - x0[4]) * x0[7] + pat.p["EGP0"] * pat.p["BW"] * (x[5] - x0[5]))
        gir = np.array(gir)
        kg = int(gir.argmax())
        gir_tmax, gir_late50 = kg + 1, int(kg + np.argmax(gir[kg:] <= 0.5 * gir[kg])) + 1
        g1, _ = euler(pat, x0, 480, bolus=1.0)
        g0, _ = euler(pat, x0, 480)
        d = g1 - g0  # glucose-lowering effect of 1 U (negative)
        rate = -np.gradient(d)
        total = d[-1]
        k_max = int(np.argmin(d))
        t_max_drop = k_max + 1
        after = np.where(d[k_max:] >= 0.5 * d[k_max])[0]
        t_half_recovery = int(k_max + after[0]) + 1 if len(after) else 480
        gc, _ = euler(pat, x0, 480, carbs=40.0)
        dc = gc - g0
        # total daily insulin from the simulated 14 days
        tdd = float(z["bolus"].sum() / (len(z["bolus"]) / 1440) + pat.basal * 24)
        cr = float(z["cr"])
        isf_300 = -float(d[299])
        rows.append(dict(pid=pid, BW=pat.p["BW"], basal_U_h=pat.basal, tdd_U=tdd, tdd_U_per_kg=tdd / pat.p["BW"],
                         basal_share=pat.basal * 24 / tdd,
                         insulin_tmax_min=int(np.argmax(ins)) + 1, clamp_gir_tmax_min=gir_tmax,
                         clamp_gir_late_half_max_min=gir_late50,
                         effect_peak_rate_min=int(np.argmax(rate)) + 1,
                         max_drop_time_min=t_max_drop, half_recovery_min=t_half_recovery,
                         drop_1U_max=-float(d[k_max]), drop_1U_120=-float(d[119]), drop_1U_300=isf_300,
                         rise_40g_peak=float(dc.max()), rise_40g_tpeak_min=int(np.argmax(dc)) + 1,
                         rise_40g_120=float(dc[119]),
                         cr_g_per_U=cr, isf_x_tdd=isf_300 * tdd, cr_x_tdd=cr * tdd))
    return pd.DataFrame(rows)


def cgm_summary(d, prefix_filter=None):
    from .data import load_dir
    out = []
    for pid, df in load_dir(d).items():
        g = pd.to_numeric(df["glucose"], errors="coerce").dropna()
        if len(g) < 288:
            continue
        out.append(dict(pid=pid, mean=g.mean(), sd=g.std(), cv=g.std() / g.mean(), tir=((g >= 70) & (g <= 180)).mean(),
                        tbr=(g < 70).mean(), tar=(g > 180).mean()))
    return pd.DataFrame(out)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--obs", default="data/hov_obs")
    ap.add_argument("--hupa", default="data/hupa")
    ap.add_argument("--mbn", default="data/mbn")
    ap.add_argument("--out", default="res_v2")
    ap.add_argument("--n_states", type=int, default=5)
    ap.add_argument("--skip_num", action="store_true")
    a = ap.parse_args(argv)
    rng = np.random.default_rng(0)
    pids = sorted(f[:-4] for f in os.listdir(a.obs) if f.endswith(".npz"))
    fn = os.path.join(a.out, "hovorka_numerical.csv")
    num = pd.read_csv(fn) if (a.skip_num and os.path.exists(fn)) else numerical(a, pids, rng)
    num.to_csv(fn, index=False)
    e = num[num.horizon_min > 0]
    print("NUMERICAL (Euler vs LSODA), effect differences in mg/dL")
    print(e.groupby(["input", "horizon_min"]).agg(effect_ivp=("effect_ivp", "mean"), mean_abs=("abs_diff", "mean"),
                                                  max_abs=("abs_diff", "max"), max_rel=("rel_diff", "max")).round(3))
    print("max trajectory gap", num[num.horizon_min < 0].abs_diff.max().round(3))
    pd_ = pharmacodynamics(a, pids)
    pd_.to_csv(os.path.join(a.out, "hovorka_pd.csv"), index=False)
    print("\nPHARMACODYNAMICS (median [min-max])")
    for c in pd_.columns[1:]:
        print(f"{c:22s} {pd_[c].median():8.2f} [{pd_[c].min():.2f}-{pd_[c].max():.2f}]")
    rows = []
    for name, d in (("Hovorka (observational)", a.obs), ("HUPA-UCM", a.hupa), ("MetaboNet", a.mbn)):
        s = cgm_summary(d)
        r = {"cohort": name, "n": len(s)}
        for c in ("mean", "sd", "cv", "tir", "tbr", "tar"):
            r[c] = f"{s[c].median():.3g} ({s[c].quantile(.25):.3g}-{s[c].quantile(.75):.3g})"
        rows.append(r)
    fv = pd.DataFrame(rows)
    fv.to_csv(os.path.join(a.out, "hovorka_face_validity.csv"), index=False)
    print("\nFACE VALIDITY (median, IQR)\n", fv.to_string(index=False))


if __name__ == "__main__":
    main()
