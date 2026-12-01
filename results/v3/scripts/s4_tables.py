import pandas as pd
names = {"persistence": "Persistence", "arima": "ARIMA(2,1,1)", "lgbm_local": "LightGBM, local", "lgbm": "LightGBM, global",
         "nhits": "N-HiTS-style MLP", "timesfm25": "TimesFM 2.5", "chronos2": "Chronos-2, 48 h", "chronos2_ctx7d": "Chronos-2, 7 days",
         "chronos2_ft500": "Chronos-2, fine-tuned, pooled", "chronos2_ftlpo500": "Chronos-2, fine-tuned, leave-patients-out"}
for d, pref, title in (("results_v3_hupa", "native15-real", "Table S4a. HUPA-UCM"), ("results_v3_mbn", "sub15-real", "Table S4b. MetaboNet")):
    s = pd.read_csv(f"{d}/stats.csv"); s["run"] = s.run.str.replace(pref + "__", "").str.replace("__C0_cgm_only", "")
    f = s[s.test == "friedman_nemenyi"]; rk = f.pivot(index="run", columns="horizon_min", values="mean_rank")
    cd = f.nemenyi_cd.iloc[0]; n = int(f.n_patients.iloc[0]); k = len(rk)
    dm = s[s.test == "diebold_mariano"]
    print(f"**{title} (n = {n}; Nemenyi critical difference {cd:.2f}, k = {k}).**\n")
    print("| Model | Rank 30 min | Rank 60 min | Rank 120 min | DM better / worse vs Chronos-2 (30 / 60 / 120 min) |\n|---|---|---|---|---|")
    for r in names:
        if r not in rk.index: continue
        if r == "chronos2": c = "reference"
        else:
            parts = []
            for h in (30, 60, 120):
                g = dm[(dm.run == r) & (dm.horizon_min == h)]
                parts.append(f"{int(((g.p < .05) & (g.dm_stat < 0)).sum())}/{int(((g.p < .05) & (g.dm_stat > 0)).sum())}")
            c = " · ".join(parts)
        print(f"| {names[r]} | {rk.loc[r,30]:.2f} | {rk.loc[r,60]:.2f} | {rk.loc[r,120]:.2f} | {c} |")
    print()
