import pandas as pd, numpy as np
from scipy.stats import wilcoxon
rng = np.random.default_rng(0)
def boot(x, B=2000):
    x = np.asarray(x); return np.percentile([rng.choice(x, len(x)).mean() for _ in range(B)], [2.5, 97.5])
rows = []
srcs = {"Simulator (UVA/Padova)": ["res_sim/sim_leakage_long.csv", "res_v2/sim_leakage_long_sim_extra.csv"],
        "MetaboNet": ["res_mbn/sim_leakage_long.csv", "res_v2/sim_leakage_long_mbn_extra.csv"]}
for coh, files in srcs.items():
    L = []
    for f in files:
        d = pd.read_csv(f); d["src"] = f; L.append(d)
    d = pd.concat(L)
    # chronos2 only from the first file; others from the extra file
    d = d[((d.src == files[0]) & (d.model == "chronos2")) | ((d.src == files[1]))]
    for (m, h), g in d.groupby(["model", "horizon_min"]):
        p = g.pivot_table(index="patient", columns=["context", "origin_phase"], values=["rmse_vs_true", "rmse_vs_interp"])
        R = p[("rmse_vs_interp", "A", "all")]; At = p[("rmse_vs_true", "A", "all")]
        Lf = p[("rmse_vs_true", "C", "real")]; D = p[("rmse_vs_true", "D", "all")]
        infl = (Lf - R) / Lf * 100
        rows.append(dict(cohort=coh, model=m, horizon_min=h, n=len(p), reported=R.mean(), vs_true_targets=At.mean(),
                         leakage_free=Lf.mean(), true5=D.mean(), target_leak=(At - R).mean(), context_leak=(Lf - At).mean(),
                         infl=infl.mean(), infl_lo=boot(infl)[0], infl_hi=boot(infl)[1], n_infl=int((R < Lf).sum()),
                         p=wilcoxon(R, Lf).pvalue, n_better_true5=int((R < D).sum())))
# HUPA real: reported = interp5-all scored all; leakage-free = interp5-real scored real (same 5-min grid, real origins)
import glob
def hupa(model):
    out = {}
    for proto, score in (("interp5-all", "all"), ("interp5-real", "real")):
        for f in glob.glob(f"runs_leak/{proto}__{model}__C0_cgm_only__*.npz"):
            z = np.load(f, allow_pickle=True); pid = f.split("__")[-1][:-4]
            q, y, R = z["test_q"], z["test_y"], z["test_real"]
            for h, hi in ((30, 5), (60, 11)):
                m = np.ones(len(y), bool) if score == "all" else R[:, hi]
                out[(proto, pid, h)] = np.sqrt(np.nanmean((q[m, hi, 4] - y[m, hi]) ** 2))
    return out
for m in ("persistence", "lgbm", "timesfm25", "chronos2"):
    o = hupa(m)
    if not o: continue
    for h in (30, 60):
        pids = sorted({k[1] for k in o if k[0] == "interp5-all" and k[2] == h} & {k[1] for k in o if k[0] == "interp5-real" and k[2] == h})
        R = np.array([o[("interp5-all", p, h)] for p in pids]); Lf = np.array([o[("interp5-real", p, h)] for p in pids])
        infl = (Lf - R) / Lf * 100
        rows.append(dict(cohort="HUPA-UCM", model=m, horizon_min=h, n=len(pids), reported=R.mean(), leakage_free=Lf.mean(),
                         infl=infl.mean(), infl_lo=boot(infl)[0], infl_hi=boot(infl)[1], n_infl=int((R < Lf).sum()), p=wilcoxon(R, Lf).pvalue))
t = pd.DataFrame(rows)
from statsmodels.stats.multitest import multipletests
t["p_holm"] = multipletests(t.p, method="holm")[1]
t.to_csv("res_v2/leakage_table_v2.csv", index=False)
pd.set_option("display.width", 250)
print(t.round(3).to_string())
