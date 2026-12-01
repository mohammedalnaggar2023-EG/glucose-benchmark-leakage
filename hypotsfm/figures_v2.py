"""Figures for the revised manuscript (v2).

  python -m hypotsfm.figures_v2 --res_v2 res_v2 --res_sim res_sim --res_mbn res_mbn --out figures_v2
"""
from __future__ import annotations

import argparse
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

C = {"persistence": "#9aa0a6", "chronos2": "#1a73e8", "timesfm25": "#7b1fa2", "lgbm": "#e8710a"}
LAB = {"persistence": "Persistence", "chronos2": "Chronos-2", "timesfm25": "TimesFM 2.5", "lgbm": "LightGBM"}
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})


def fig_leakage(tables: dict, out):
    """Panel per cohort: target and context leakage (stacked) and the honest error, 30-min horizon."""
    fig, axes = plt.subplots(1, len(tables), figsize=(3.4 * len(tables), 3.0), sharey=False)
    for ax, (title, df) in zip(np.atleast_1d(axes), tables.items()):
        d = df[(df.horizon_min == 30) & (df.origin_phase == "all")].set_index("model")
        models = [m for m in ("persistence", "lgbm", "timesfm25", "chronos2") if m in d.index]
        x = np.arange(len(models))
        rep = d.loc[models, "A_reported_rmse"].to_numpy()
        tgt = d.loc[models, "target_leakage"].to_numpy()
        ctx = d.loc[models, "context_leakage"].to_numpy()
        ax.bar(x, rep, color=[C[m] for m in models], alpha=0.35, label="Reported (conventional)")
        ax.bar(x, tgt, bottom=rep, color=[C[m] for m in models], alpha=0.65, hatch="//", label="+ target leakage")
        ax.bar(x, ctx, bottom=rep + tgt, color=[C[m] for m in models], alpha=1.0, label="+ context leakage")
        ax.scatter(x, d.loc[models, "D_true5min_vs_truth"], marker="_", s=400, color="k", zorder=3,
                   label="True 5-min CGM context")
        for i, m in enumerate(models):
            ax.text(i, rep[i] + tgt[i] + ctx[i] + 0.3, f"{d.loc[m, 'inflation_pct']:.1f}%", ha="center", fontsize=8)
        ax.set_xticks(x, [LAB[m] for m in models], rotation=20)
        ax.set_title(title)
        ax.set_ylabel("30-min RMSE (mg/dL)")
        ax.set_ylim(min(rep) * 0.8, max(rep + tgt + ctx) * 1.12)
    np.atleast_1d(axes)[0].legend(fontsize=7, frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig2_leakage_decomposition.png"), dpi=300)


def fig_covariates(cov_csv, out):
    o = pd.read_csv(cov_csv)
    o = o[(o.horizon_min == 120) & (o.cohort == "MetaboNet")]
    order = ["all", "carbs_and_meal_boluses", "automated_microdosing", "bolus_no_carbs", "no_bolus_log"]
    names = {"all": "All (n=62)", "carbs_and_meal_boluses": "Meal boluses\n+ carbs (n=34)",
             "automated_microdosing": "Automated\nmicro-dosing (n=16)", "bolus_no_carbs": "Boluses,\nno carbs (n=5)",
             "no_bolus_log": "No bolus\nlog (n=7)"}
    o = o.set_index("group").loc[order]
    x = np.arange(len(order))
    w = 0.26
    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    for k, (col, lab, colr, sgn) in enumerate((("gain_C4", "Gain with oracle future inputs (C4)", "#e8710a", 1),
                                               ("gain_C5", "Gain with next-step announcement (C5)", "#1a73e8", 1),
                                               ("cost_mono_C4", "Cost of sign constraints (C4)", "#5f6368", -1))):
        m = sgn * o[col].to_numpy()
        lo, hi = sgn * o[col + "_lo"].to_numpy(), sgn * o[col + "_hi"].to_numpy()
        lo, hi = np.minimum(lo, hi), np.maximum(lo, hi)
        ax.bar(x + (k - 1) * w, m, w, color=colr, label=lab)
        ax.errorbar(x + (k - 1) * w, m, yerr=[m - lo, hi - m], fmt="none", ecolor="k", lw=0.8, capsize=2)
    ax.axhline(0, color="k", lw=0.6)
    ax.set_xticks(x, [names[g] for g in order])
    ax.set_ylabel("120-min RMSE change (mg/dL)")
    ax.legend(fontsize=7, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig3_covariate_leakage.png"), dpi=300)


def fig_coverage(cov: dict, out):
    """Low-range (<90 mg/dL) coverage of 90% intervals at 60 min by calibration method, per cohort."""
    meths = ["raw", "cqr", "mondrian_cqr", "aci", "cqr_pooled", "mondrian_pooled"]
    mlab = ["Raw", "CQR", "Mondrian", "ACI", "Pooled\nCQR", "Pooled\nMondrian"]
    fig, axes = plt.subplots(1, len(cov), figsize=(3.6 * len(cov), 3.0), sharey=True)
    for ax, (title, (df, runs)) in zip(np.atleast_1d(axes), cov.items()):
        d = df[(df.horizon_min == 60) & (df.regime == "low")]
        for r, (tag, lab, col) in enumerate(runs):
            g = d[d.run == tag].groupby("method").coverage.mean().reindex(meths)
            ax.plot(np.arange(len(meths)), g.to_numpy(), "o-", color=col, label=lab, ms=4)
        ax.axhline(0.9, color="k", ls="--", lw=0.8)
        ax.set_xticks(np.arange(len(meths)), mlab, fontsize=7)
        ax.set_title(title)
    np.atleast_1d(axes)[0].set_ylabel("Coverage below 90 mg/dL, 60 min")
    h, l = np.atleast_1d(axes)[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=5, fontsize=7, frameon=False)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(os.path.join(out, "fig4_low_range_coverage.png"), dpi=300)


def fig_interventional(sims: dict, out):
    """Mean true vs predicted 120-min response to +40 g and +3 U, per simulator and model."""
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2), sharey=False)
    for ax, inp, lab in ((axes[0], "carbs", "+40 g carbohydrate"), (axes[1], "bolus", "+3 U insulin")):
        labels, true, pred = [], [], []
        for sim, df in sims.items():
            d = df[(df.input == inp) & (df.horizon_min == 120)]
            for m, g in d.groupby("model", sort=False):
                labels.append(f"{sim}\n{m}")
                true.append(g.true.mean())
                pred.append(g.predicted.mean())
        y = np.arange(len(labels))
        ax.barh(y + 0.2, true, 0.4, color="#9aa0a6", label="True response")
        ax.barh(y - 0.2, pred, 0.4, color="#1a73e8", label="Predicted response")
        ax.axvline(0, color="k", lw=0.6)
        ax.set_yticks(y, labels, fontsize=6)
        ax.invert_yaxis()
        ax.set_title(lab)
        ax.set_xlabel("Change in glucose at 120 min (mg/dL)")
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=2, fontsize=7, frameon=False)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(os.path.join(out, "fig5_interventional.png"), dpi=300)


def fig_leakage_v2(table_csv, out):
    t = pd.read_csv(table_csv)
    t = t[t.horizon_min == 30]
    cohorts = ["HUPA-UCM", "Simulator (UVA/Padova)", "MetaboNet"]
    titles = ["HUPA-UCM (real, interpolated release)", "UVA/Padova simulator", "MetaboNet (native 5-min)"]
    models = ["persistence", "lgbm", "timesfm25", "chronos2"]
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.1))
    for ax, coh, ttl in zip(axes, cohorts, titles):
        d = t[t.cohort == coh].set_index("model").reindex(models)
        x = np.arange(len(models))
        rep = d.reported.to_numpy()
        lf = d.leakage_free.to_numpy()
        if d.target_leak.notna().all():
            tg = d.target_leak.to_numpy()
            ax.bar(x, rep, color=[C[m] for m in models], alpha=0.35)
            ax.bar(x, tg, bottom=rep, color=[C[m] for m in models], alpha=0.6, hatch="////", edgecolor="w", lw=0)
            ax.bar(x, lf - rep - tg, bottom=rep + tg, color=[C[m] for m in models], alpha=1.0)
        else:
            ax.bar(x, rep, color=[C[m] for m in models], alpha=0.35)
            ax.bar(x, lf - rep, bottom=rep, color=[C[m] for m in models], alpha=1.0)
        for i, m in enumerate(models):
            ax.text(i, max(lf[i], rep[i]) + 0.3, f"+{d.loc[m, 'infl']:.1f}%" if d.loc[m, "infl"] > 0 else f"{d.loc[m, 'infl']:.1f}%",
                    ha="center", fontsize=7.5)
        ax.set_xticks(x, [LAB[m] for m in models], rotation=20, fontsize=8)
        ax.set_ylim(min(rep) - 3, max(lf) + 2)
        ax.set_title(ttl, fontsize=9)
    axes[0].set_ylabel("30-min RMSE (mg/dL)")
    from matplotlib.patches import Patch
    hd = [Patch(facecolor="#777", alpha=0.35, label="Reported (conventional protocol)"),
          Patch(facecolor="#777", alpha=0.6, hatch="////", label="+ target leakage"),
          Patch(facecolor="#777", alpha=1.0, label="+ context leakage = leakage-free error")]
    fig.legend(handles=hd, loc="lower center", ncol=3, fontsize=7.5, frameon=False)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(os.path.join(out, "fig2_leakage.png"), dpi=300)
