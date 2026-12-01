import numpy as np, pandas as pd, sys
sys.argv = [sys.argv[0]]
exec(open("cov_analysis.py").read().split("rng = np.random.default_rng(0)")[0])  # load(), per_patient()
rng = np.random.default_rng(0)
def boot(d, B=2000):
    d = np.asarray(d); return d.mean(), *np.percentile([rng.choice(d, len(d)).mean() for _ in range(B)], [2.5, 97.5])
runs = ["lgbm__C0_cgm_only", "lgbm__C4_announced", "lgbm__C5_announced_next"]
parts = []
for name, rdir, sem in (("MetaboNet main", "runs_mbn", "res_v2/mbn_input_semantics.csv"), ("MetaboNet extension", "runs_mbx", "res_v2/mbx_input_semantics.csv")):
    tags = [f"sub15-real__{r}" for r in runs]
    df = per_patient(load(rdir, tags), tags)
    piv = df.pivot_table(index=["patient", "horizon_min"], columns="run", values="rmse").reset_index()
    piv["group"] = piv.patient.map(pd.read_csv(sem).set_index("pid").input_group); piv["cohort"] = name
    parts.append(piv)
P = pd.concat(parts); P.to_csv("res_v2/covariate_pp_mbx_pooled.csv", index=False)
out = []
for coh in ("MetaboNet main", "MetaboNet extension", "pooled"):
    Q = P if coh == "pooled" else P[P.cohort == coh]
    for grp in ["all", "carbs_and_meal_boluses", "automated_microdosing", "bolus_no_carbs", "no_bolus_log"]:
        q = Q if grp == "all" else Q[Q.group == grp]
        for h, qq in q.groupby("horizon_min"):
            r = dict(cohort=coh, group=grp, horizon_min=h, n=len(qq), C0=qq[runs[0]].mean(), C4=qq[runs[1]].mean(), C5=qq[runs[2]].mean())
            for b, lab in ((runs[1], "gain_C4"), (runs[2], "gain_C5")):
                m, lo, hi = boot((qq[runs[0]] - qq[b]).values)
                r[lab], r[lab + "_lo"], r[lab + "_hi"] = m, lo, hi
            out.append(r)
o = pd.DataFrame(out); o.to_csv("res_v2/covariate_groups_ext.csv", index=False)
pd.set_option("display.width", 250)
print(o[o.horizon_min == 120].round(2).to_string())
