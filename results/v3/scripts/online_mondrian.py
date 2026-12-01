"""Online Mondrian CQR for low-glucose coverage (sensitivity analysis on saved forecasts).
For each test origin, the widening constant for its glycemic regime is the conformal quantile of nonconformity scores from
(i) other patients' calibration days, (ii) the patient's own calibration days and (iii) the patient's own earlier test
origins whose outcome has already been observed (origin + horizon <= current origin). Only past information is used."""
import sys, glob, os, re
import numpy as np, pandas as pd
sys.path.insert(0, "hypotsfm")
from hypotsfm import conformal as cf

ALPHA = 0.1
def scores(q, y, h):
    lo, hi = cf.band(q[:, h:h + 1], ALPHA); return np.maximum(lo[:, 0] - y[:, h], y[:, h] - hi[:, 0])

def run(rdir, tag, h, own_weight=1):
    files = sorted(glob.glob(f"{rdir}/{tag}__*.npz")); P = {}
    for f in files:
        z = np.load(f, allow_pickle=True); pid = re.search(r"__([^_]+P)\.npz$", f).group(1)
        yc = np.where(z["cal_real"], z["cal_y"], np.nan); yt = np.where(z["test_real"], z["test_y"], np.nan)
        P[pid] = dict(qc=z["cal_q"].astype(float), yc=yc, gc=cf.regime_of(z["cal_y0"]), qt=z["test_q"].astype(float), yt=yt,
                      gt=cf.regime_of(z["test_y0"]), ot=z["test_origins"])
    for d in P.values(): d["sc"] = scores(d["qc"], d["yc"], h); d["st"] = scores(d["qt"], d["yt"], h)
    rows = []
    for pid, d in P.items():
        lo, hi = cf.band(d["qt"][:, h:h + 1], ALPHA); lo, hi = lo[:, 0], hi[:, 0]
        pool = {g: np.concatenate([e["sc"][e["gc"] == g] for k, e in P.items() if k != pid]) for g in ("low", "normal", "high")}
        c = np.empty(len(lo))
        for i in range(len(lo)):
            g = d["gt"][i]
            seen = d["ot"] + h + 1 <= d["ot"][i]
            own = np.concatenate([d["sc"][d["gc"] == g], d["st"][seen & (d["gt"] == g)]])
            c[i] = cf._qhat(np.concatenate([pool[g]] + [own] * own_weight), ALPHA)
        c0 = cf._qhat(d["sc"], ALPHA)  # per-patient CQR (own calibration days, all regimes) on the same origins
        for meth, (L, U) in (("online_mondrian", (lo - c, hi + c)), ("cqr", (lo - c0, hi + c0))):
          for reg in ("all", "low"):
            sel = (np.ones(len(L), bool) if reg == "all" else d["gt"] == "low") & ~np.isnan(d["yt"][:, h])
            if (d["gt"] == "low").sum() < 5 and reg == "low": continue
            if sel.sum() == 0: continue
            y = d["yt"][sel, h]; rows.append(dict(method=meth, patient=pid, regime=reg, coverage=np.mean((y >= L[sel]) & (y <= U[sel])), width=np.mean(U[sel] - L[sel])))
    return pd.DataFrame(rows)

rng = np.random.default_rng(0)
def boot(x): x = np.asarray(x); return x.mean(), *np.percentile([rng.choice(x, len(x)).mean() for _ in range(2000)], [2.5, 97.5])
out = []
for coh, rdir, pref, models in [("HUPA-UCM main", "runs_real", "native15-real", ["chronos2", "timesfm25", "lgbm", "chronos2_ftlpo500"]),
                                ("HUPA-UCM 10-day window", "runs_real_ext", "native15-real", ["chronos2", "timesfm25", "lgbm"]),
                                ("MetaboNet main", "runs_mbn", "sub15-real", ["chronos2", "timesfm25", "lgbm", "chronos2_ftlpo500"]),
                                ("MetaboNet extension", "runs_mbx", "sub15-real", ["chronos2", "lgbm"])]:
    for m in models:
        r = run(rdir, f"{pref}__{m}__C0_cgm_only", h=(60 // (15)) - 1)
        for meth in ("cqr", "online_mondrian"):
          for reg in ("low", "all"):
            g = r[(r.regime == reg) & (r.method == meth)]; mu, lo, hi = boot(g.coverage)
            out.append(dict(cohort=coh, model=m, method=meth, regime=reg, n=len(g), coverage=round(mu, 3), lo=round(lo, 3), hi=round(hi, 3), width=round(g.width.mean(), 1)))
o = pd.DataFrame(out); o.to_csv("res_v2/online_mondrian.csv", index=False); print(o.to_string())
