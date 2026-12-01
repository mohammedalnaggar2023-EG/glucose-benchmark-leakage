import pandas as pd, numpy as np
t = pd.read_csv("res_v2/leakage_table_v3.csv")
LAB = {"persistence": "Persistence", "lgbm": "LightGBM", "timesfm25": "TimesFM 2.5", "chronos2": "Chronos-2"}
COH = [("HUPA-UCM", "HUPA-UCM"), ("Simulator (UVA/Padova)", "UVA/Padova simulator"), ("MetaboNet", "MetaboNet, main sample"),
       ("MetaboNet extension", "MetaboNet, extension cohort"), ("MetaboNet pooled", "MetaboNet, all eligible")]
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
def fp(p):
    if p > 0.995: return "1"
    if p >= 0.01: return f"{p:.2f}"
    m, e = f"{p:.1e}".split("e-"); return f"{m}×10⁻{str(int(e)).translate(SUP)}"
def n(x): return f"{x:.1f}".replace("-", "−")
def ci(r): return f"{n(r.infl)} ({n(r.infl_lo)} to {n(r.infl_hi)})"
L = ["**Table S3a. Interpolation leakage at 60 min (RMSE, mg/dL; per-patient inflation).**", "",
     "| Cohort | Model | n | Reported | Leakage-free | Inflation, % (95% CI) | Patients inflated | Holm-adjusted p |", "|---|---|---|---|---|---|---|---|"]
for c, name in COH:
    for i, m in enumerate(LAB):
        r = t[(t.cohort == c) & (t.model == m) & (t.horizon_min == 60)]
        if r.empty: continue
        r = r.iloc[0]
        L.append(f"| {name if i == 0 else ''} | {LAB[m]} | {r.n} | {r.reported:.2f} | {r.leakage_free:.2f} | {ci(r)} | {r.n_infl} | {fp(r.p_holm)} |")
L += ["", "**Table S3b. Inflation of the cohort-mean RMSE (leakage-free mean minus reported mean, as % of the leakage-free mean), all cohorts.**", "",
      "| Cohort | Model | n | 30 min, per-patient mean % | 30 min, % of cohort mean | 60 min, per-patient mean % | 60 min, % of cohort mean |", "|---|---|---|---|---|---|---|"]
for c, name in COH:
    for i, m in enumerate(LAB):
        r = t[(t.cohort == c) & (t.model == m)].set_index("horizon_min")
        if r.empty: continue
        pm = {h: (r.loc[h, "leakage_free"] - r.loc[h, "reported"]) / r.loc[h, "leakage_free"] * 100 for h in (30, 60)}
        L.append(f"| {name if i == 0 else ''} | {LAB[m]} | {r.loc[30, 'n']} | {n(r.loc[30, 'infl'])} | {n(pm[30])} | {n(r.loc[60, 'infl'])} | {n(pm[60])} |")
open("s3_tables.md", "w").write("\n".join(L)); print("\n".join(L))
