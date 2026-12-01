import sys, os, shutil, pandas as pd
sys.path.insert(0, "hypotsfm")
from hypotsfm import figures_v2 as F
out = "figures_v3"; os.makedirs(out, exist_ok=True)
for f in ("fig1_interpolation.png", "fig3_covariate_leakage.png", "fig5_interventional.png"):
    shutil.copy(f"figures_v2/{f}", out)
# Fig 2: same-origin leakage table; MetaboNet panel = all eligible subjects with leakage results
t = pd.read_csv("res_v2/leakage_table_v3.csv")
mcoh = "MetaboNet pooled" if (t.cohort == "MetaboNet pooled").any() else "MetaboNet"
t = t[t.cohort != "MetaboNet"].replace({"cohort": {mcoh: "MetaboNet"}}) if mcoh != "MetaboNet" else t
t.to_csv("/tmp/leak_fig.csv", index=False)
F.fig_leakage_v2("/tmp/leak_fig.csv", out)
# Fig 4: low-range coverage incl. leave-patients-out fine-tuning
runs_h = [("native15-real__persistence__C0_cgm_only", "Persistence", "#9aa0a6"), ("native15-real__lgbm__C0_cgm_only", "LightGBM", "#e8710a"),
          ("native15-real__timesfm25__C0_cgm_only", "TimesFM 2.5", "#7b1fa2"), ("native15-real__chronos2__C0_cgm_only", "Chronos-2 48 h", "#1a73e8"),
          ("native15-real__chronos2_ftlpo500__C0_cgm_only", "Chronos-2 fine-tuned (LPO)", "#0b8043")]
runs_m = [(r.replace("native15-real", "sub15-real"), l, c) for r, l, c in runs_h]
F.fig_coverage({"HUPA-UCM": (pd.read_csv("results_v3_hupa/intervals.csv"), runs_h),
                "MetaboNet": (pd.read_csv("results_v3_mbn/intervals.csv"), runs_m)}, out)
print(os.listdir(out))
