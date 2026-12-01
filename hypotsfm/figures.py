"""Paper figures. Each function reads result CSVs and writes a PNG (300 dpi).

  python -m hypotsfm.figures --data_dir data/hupa --leak_pp leakage_real_per_patient.csv \
      --main results_main --sim results_sim --out figures
"""
from __future__ import annotations

import argparse
import glob
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .data import flag_real_readings, load_patient

plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
C_REAL, C_INT, C_ACC = "#1f4e79", "#9db7d5", "#c0392b"


def fig_interpolation(data_dir, out, pid="HUPA0003P", hours=3):
    df = load_patient(os.path.join(data_dir, pid + ".csv"))
    real = flag_real_readings(df["glucose"])
    g = df["glucose"]
    # pick a window with a clear rise in which every non-real point lies exactly on the interpolation line
    gv_all, rv_all = g.to_numpy(), real.to_numpy()
    L = hours * 12
    best, best_rise = 0, -1
    for i0 in range(0, len(gv_all) - L, 6):
        gw, rw = gv_all[i0:i0 + L], rv_all[i0:i0 + L]
        kn = np.flatnonzero(rw)
        if len(kn) < 3:
            continue
        nr = np.flatnonzero(~rw)
        nr = nr[(nr > kn[0]) & (nr < kn[-1])]
        if not np.allclose(np.interp(nr, kn, gw[kn]), gw[nr], rtol=1e-3):
            continue
        rise = gw[L // 2:].max() - gw[: L // 3].min()
        if rise > best_rise:
            best, best_rise = i0, rise
    w = slice(best, best + L)
    t = (np.arange(w.stop - w.start)) * 5
    gv, rv = g.iloc[w].to_numpy(), real.iloc[w].to_numpy()
    fig, ax = plt.subplots(figsize=(6.2, 2.8))
    ax.plot(t, gv, "-", color=C_INT, lw=1.5, label="Released 5-min series (interpolated)")
    ax.plot(t[~rv], gv[~rv], "o", mfc="white", mec=C_INT, ms=4, label="Interpolated point")
    ax.plot(t[rv], gv[rv], "o", color=C_REAL, ms=5, label="Real 15-min CGM reading")
    k = np.flatnonzero(~rv)[np.argmin(np.abs(np.flatnonzero(~rv) - len(rv) // 3))]
    nxt = k + np.flatnonzero(rv[k:])[0]
    ax.axvline(t[k], color=C_ACC, ls="--", lw=1)
    ax.annotate("origin between readings: its value\nalready depends on this future reading",
                xy=(t[nxt], gv[nxt]), xytext=(t[k] + 10, np.nanmin(gv) + 0.45 * (np.nanmax(gv) - np.nanmin(gv))), fontsize=7.5, color=C_ACC, va="top",
                arrowprops=dict(arrowstyle="->", color=C_ACC))
    ax.set_xlabel("minutes")
    ax.set_ylabel("glucose (mg/dL)")
    ax.legend(frameon=False, fontsize=7, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig1_interpolation.png"), dpi=300)
    plt.close(fig)


def fig_leakage_scatter(pp_csv, out):
    j = pd.read_csv(pp_csv)
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.0), sharey=False)
    for ax, h in zip(axs, (30, 60)):
        for m, c in (("persistence", "#7f8c8d"), ("chronos2", C_REAL)):
            g = j[(j.model == m) & (j.horizon_min == h)]
            ax.scatter(g.rmse_hon5, g.rmse_rep, s=14, color=c, label=m.replace("chronos2", "Chronos-2"))
        lim = [j[j.horizon_min == h][["rmse_rep", "rmse_hon5"]].min().min() * 0.9,
               j[j.horizon_min == h][["rmse_rep", "rmse_hon5"]].max().max() * 1.05]
        ax.plot(lim, lim, "k:", lw=0.8)
        ax.set_xlim(lim)
        ax.set_ylim(lim)
        ax.set_title(f"{h}-min horizon", fontsize=9)
        ax.set_xlabel("RMSE, leakage-free (mg/dL)")
        ax.set_ylabel("RMSE, earlier protocol (mg/dL)")
    axs[0].legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig2_leakage_per_patient.png"), dpi=300)
    plt.close(fig)


def fig_coverage(main_dir, out, runs=None):
    I = pd.read_csv(os.path.join(main_dir, "intervals.csv"))
    if runs:
        I = I[I.run.isin(runs)]
    s = I.groupby(["run", "horizon_min", "method", "regime"])["coverage"].mean().reset_index()
    meths = ["raw", "cqr", "mondrian_cqr", "aci"]
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.0), sharey=True)
    for ax, reg in zip(axs, ("all", "low")):
        for k, run in enumerate(sorted(s.run.unique())):
            sub = s[(s.run == run) & (s.regime == reg) & (s.horizon_min == 120)]
            vals = [sub[sub.method == m].coverage.mean() for m in meths]
            ax.plot(range(4), vals, "o-", ms=4, lw=1, label=run.split("__")[1] + " " + run.split("__")[2].split("_")[0])
        ax.axhline(0.9, color="k", ls=":", lw=0.8)
        ax.set_xticks(range(4), ["raw", "CQR", "Mondrian\nCQR", "ACI"])
        ax.set_title("all origins" if reg == "all" else "origin < 90 mg/dL", fontsize=9)
    axs[0].set_ylabel("90% interval coverage, 120 min")
    axs[1].legend(frameon=False, fontsize=6, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig3_coverage.png"), dpi=300)
    plt.close(fig)


def fig_decision_curves(main_dir, out, runs):
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    first = True
    for run in runs:
        f = os.path.join(main_dir, f"decision_curve__{run}.csv")
        if not os.path.exists(f):
            continue
        d = pd.read_csv(f)
        ax.plot(d.threshold, d.net_benefit, lw=1.2, label=run.split("__")[1] + " " + run.split("__")[2].split("_")[0])
        if first:
            ax.plot(d.threshold, d.treat_all, "k--", lw=0.8, label="alarm always")
            first = False
    ax.axhline(0, color="k", lw=0.8, label="never alarm")
    ax.set_ylim(-0.005, 0.04)
    ax.set_xlim(0.04, 0.32)
    ax.set_xlabel("risk threshold")
    ax.set_ylabel("net benefit")
    ax.legend(frameon=False, fontsize=6)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig4_decision_curves.png"), dpi=300)
    plt.close(fig)


def fig_interventional(sim_dir, out):
    d = pd.read_csv(os.path.join(sim_dir, "sim_interventional_long.csv"))
    d = d[d.horizon_min == 120]
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.0))
    for ax, inp in zip(axs, ("carbs", "bolus")):
        sub = d[d.input == inp]
        for m, c in zip(sorted(sub.model.unique()), ("#7f8c8d", C_ACC, C_REAL)):
            g = sub[sub.model == m]
            ax.scatter(g.true_effect, g.pred_effect, s=12, color=c, label=m, alpha=0.8)
        lim = [min(sub.true_effect.min(), sub.pred_effect.min()) - 5, max(sub.true_effect.max(), sub.pred_effect.max()) + 5]
        ax.plot(lim, lim, "k:", lw=0.8)
        ax.axhline(0, color="k", lw=0.5)
        ax.set_title("+40 g carbohydrate" if inp == "carbs" else "+3 U bolus", fontsize=9)
        ax.set_xlabel("true effect at 120 min (mg/dL)")
        ax.set_ylabel("predicted effect (mg/dL)")
    axs[0].legend(frameon=False, fontsize=6)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig5_interventional.png"), dpi=300)
    plt.close(fig)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir")
    ap.add_argument("--leak_pp")
    ap.add_argument("--main")
    ap.add_argument("--sim")
    ap.add_argument("--out", default="figures")
    ap.add_argument("--runs", default="")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    if a.data_dir:
        fig_interpolation(a.data_dir, a.out)
    if a.leak_pp:
        fig_leakage_scatter(a.leak_pp, a.out)
    if a.main:
        runs = a.runs.split(",") if a.runs else None
        fig_coverage(a.main, a.out, runs)
        fig_decision_curves(a.main, a.out, runs or [])
    if a.sim and os.path.exists(os.path.join(a.sim, "sim_interventional_long.csv")):
        fig_interventional(a.sim, a.out)


if __name__ == "__main__":
    main()
