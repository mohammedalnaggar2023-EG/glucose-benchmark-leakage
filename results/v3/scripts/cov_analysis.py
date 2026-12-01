import numpy as np, glob, pandas as pd, collections
def load(runs_dir, tags):
    res = collections.defaultdict(dict)
    for t in tags:
        for f in glob.glob(f"{runs_dir}/{t}__*.npz"):
            z = np.load(f, allow_pickle=True); p = f.split("__")[-1][:-4]
            res[t][p] = (z["test_origins"], z["test_q"], z["test_y"], z["test_real"])
    return res
def per_patient(res, tags):
    pats = sorted(set.intersection(*[set(res[t]) for t in tags]))
    rows = []
    for p in pats:
        common = set(res[tags[0]][p][0])
        for t in tags: common &= set(res[t][p][0])
        for t in tags:
            o, q, y, R = res[t][p]; mo = np.isin(o, list(common))
            for h, hi in ((30, 1), (60, 3), (120, 7)):
                m = mo & R[:, hi]
                rows.append(dict(patient=p, run=t.split("__", 1)[1], horizon_min=h, rmse=float(np.sqrt(np.mean((q[m, hi, 4] - y[m, hi]) ** 2))), n=int(m.sum())))
    return pd.DataFrame(rows)
rng = np.random.default_rng(0)
def boot(d, B=2000):
    d = np.asarray(d); bs = [rng.choice(d, len(d)).mean() for _ in range(B)]
    return d.mean(), *np.percentile(bs, [2.5, 97.5])
out = []
for name, rdir, pref in (("HUPA-UCM", "runs_real", "native15-real"), ("MetaboNet", "runs_mbn", "sub15-real")):
    runs = ["lgbm__C0_cgm_only", "lgbm__C4_announced", "lgbm__C5_announced_next", "lgbm_l2__C4_announced", "lgbm_mono__C4_announced", "lgbm_mono__C5_announced_next"]
    tags = [f"{pref}__{r}" for r in runs]
    df = per_patient(load(rdir, tags), tags)
    df.to_csv(f"res_v2/covariate_pp_{name}.csv", index=False)
    piv = df.pivot_table(index=["patient", "horizon_min"], columns="run", values="rmse").reset_index()
    if name == "MetaboNet":
        g = pd.read_csv("res_v2/mbn_input_semantics.csv").set_index("pid").input_group
        piv["group"] = piv.patient.map(g)
    else:
        piv["group"] = "all"
    for grp in ["all"] + sorted(set(piv.group) - {"all"}):
        q = piv if grp == "all" else piv[piv.group == grp]
        for h, qq in q.groupby("horizon_min"):
            r = dict(cohort=name, group=grp, horizon_min=h, n=len(qq))
            for col in runs:
                r[col] = qq[col].mean()
            for a, b, lab in (("lgbm__C0_cgm_only", "lgbm__C4_announced", "gain_C4"), ("lgbm__C0_cgm_only", "lgbm__C5_announced_next", "gain_C5"),
                              ("lgbm_l2__C4_announced", "lgbm_mono__C4_announced", "cost_mono_C4")):
                m, lo, hi = boot((qq[a] - qq[b]).values) if len(qq) > 1 else ((qq[a] - qq[b]).mean(), np.nan, np.nan)
                r[lab], r[lab + "_lo"], r[lab + "_hi"] = m, lo, hi
            out.append(r)
o = pd.DataFrame(out); o.to_csv("res_v2/covariate_groups.csv", index=False)
pd.set_option("display.width", 250)
print(o[["cohort", "group", "horizon_min", "n", "lgbm__C0_cgm_only", "lgbm__C4_announced", "lgbm__C5_announced_next", "lgbm_mono__C4_announced", "gain_C4", "gain_C4_lo", "gain_C4_hi", "gain_C5", "gain_C5_lo", "gain_C5_hi", "cost_mono_C4", "cost_mono_C4_lo", "cost_mono_C4_hi"]].round(2).to_string())
