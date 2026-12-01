import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
INK, MUTED, GRID = "#202124", "#5f6368", "#dadce0"
BLUE, ORANGE, GRAY = "#1a73e8", "#e8710a", "#9aa0a6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False})
fig = plt.figure(figsize=(13.28, 5.31), dpi=200)
fig.text(0.015, 0.94, "What glucose-forecasting benchmarks miss", fontsize=17, weight="bold", color=INK)
fig.text(0.015, 0.885, "Foundation models and baselines on HUPA-UCM (25), MetaboNet (281) and two simulators", fontsize=10.5, color=MUTED)
W, B, H = 0.29, 0.30, 0.46
xs = [0.04, 0.37, 0.70]
heads = ["1  Interpolated CGM leaks the future", "2  Summed future inputs leak dosing", "3  Learned insulin effect: wrong sign"]
subs = ["30-min RMSE, Chronos-2 (mg/dL)", "120-min RMSE gain from future inputs (mg/dL)", "Glucose change 120 min after +3 U, Hovorka (mg/dL)"]
axs = []
for x, h, s in zip(xs, heads, subs):
    fig.text(x - 0.01, 0.80, h, fontsize=12, weight="bold", color=INK)
    fig.text(x - 0.01, 0.765, s, fontsize=9.5, color=MUTED)
    axs.append(fig.add_axes([x + 0.03, B, W - 0.04, H]))
# panel 1: reported vs leakage-free
a = axs[0]; cats = ["HUPA-UCM", "MetaboNet"]; rep = [17.41, 18.87]; lf = [19.93, 21.46]; xx = np.arange(2)
a.bar(xx - 0.19, rep, 0.36, color=GRAY, label="Reported (interpolated)")
a.bar(xx + 0.19, lf, 0.36, color=BLUE, label="Leakage-free (real readings)")
for i in range(2):
    a.text(xx[i] - 0.19, rep[i] + 0.3, f"{rep[i]:.1f}", ha="center", fontsize=9, color=INK)
    a.text(xx[i] + 0.19, lf[i] + 0.3, f"{lf[i]:.1f}", ha="center", fontsize=9, color=INK)
    a.text(xx[i], 24.2, ["+11.6%", "+8.8%"][i], ha="center", fontsize=11, weight="bold", color=INK)
a.set_xticks(xx, cats); a.set_ylim(0, 26); a.set_yticks([0, 10, 20])
a.legend(loc="lower center", bbox_to_anchor=(0.5, -0.42), ncol=1, frameon=False, fontsize=9)
# panel 2: C4 vs C5
a = axs[1]; cats = ["All patients", "Automated\nmicro-dosing"]; c4 = [3.59, 7.02]; c5 = [0.88, 1.37]
a.bar(xx - 0.19, c4, 0.36, color=GRAY, label="Summed over horizon (oracle)")
a.bar(xx + 0.19, c5, 0.36, color=BLUE, label="Next-step announcement (causal)")
for i in range(2):
    a.text(xx[i] - 0.19, c4[i] + 0.15, f"{c4[i]:.1f}", ha="center", fontsize=9, color=INK)
    a.text(xx[i] + 0.19, c5[i] + 0.15, f"{c5[i]:.1f}", ha="center", fontsize=9, color=INK)
a.set_xticks(xx, cats); a.set_ylim(0, 8.5); a.set_yticks([0, 4, 8])
a.legend(loc="lower center", bbox_to_anchor=(0.5, -0.42), ncol=1, frameon=False, fontsize=9)
# panel 3: true vs predicted bolus effect (Hovorka)
a = axs[2]; labs = ["True\n(simulator)", "LightGBM,\nobservational", "Sign-constrained,\nrandomized data"]; v = [-73.4, 10.4, -5.6]
cols = [ORANGE, GRAY, BLUE]; xx3 = np.arange(3)
a.bar(xx3, v, 0.6, color=cols)
for i in range(3):
    a.text(xx3[i], v[i] + (3 if v[i] > 0 else -9), f"{v[i]:+.0f}", ha="center", fontsize=10, weight="bold", color=INK)
a.axhline(0, color=MUTED, lw=1); a.set_xticks(xx3, labs, fontsize=8.5); a.set_ylim(-88, 25); a.set_yticks([-80, -40, 0])
a.text(1.0, -9, "wrong sign", ha="center", fontsize=9, color=MUTED, style="italic")
# checklist strip
box = FancyBboxPatch((0.015, 0.02), 0.97, 0.085, boxstyle="round,pad=0.004,rounding_size=0.01", transform=fig.transFigure,
                     facecolor="#f1f3f4", edgecolor="none")
fig.patches.append(box)
fig.text(0.03, 0.06, "Benchmark checklist:", fontsize=11, weight="bold", color=INK, va="center")
fig.text(0.172, 0.06, "detect interpolation  ·  score only real readings  ·  declare known future inputs  ·  "
         "report low-range coverage  ·  test interventions", fontsize=10.5, color=INK, va="center")
for ext in ("png", "pdf"):
    fig.savefig(f"figures_v3/graphical_abstract.{ext}", facecolor="white")
print("ok")
