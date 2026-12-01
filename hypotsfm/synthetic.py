"""Synthetic HUPA-UCM-format data for smoke tests ONLY (no scientific value).
Mimics the file format: ';'-separated, 5-min grid, CGM real every 15 min and linearly interpolated."""
import argparse
import os

import numpy as np
import pandas as pd


def simulate(pid, days=6, seed=0):
    r = np.random.default_rng(seed)
    n = days * 288
    t = pd.date_range("2024-01-01", periods=n, freq="5min")
    carbs = np.zeros(n); bolus = np.zeros(n)
    for d in range(days):
        for hh in (7.5, 13.5, 20.5):
            i = d * 288 + int((hh + r.normal(0, .7)) * 12)
            if 0 <= i < n:
                c = r.uniform(30, 90); carbs[i] = c
                bolus[i] = c / 12 * r.lognormal(0, .35)  # imperfect carb counting -> hypos/hypers
    basal = np.full(n, 0.9 / 12)
    k = np.arange(60)
    ka = (k / 9.0) * np.exp(1 - k / 9.0); ka /= ka.sum()          # carb appearance
    ki = (k / 14.0) * np.exp(1 - k / 14.0); ki /= ki.sum()        # insulin action
    ra = np.convolve(carbs, ka)[:n]; ia = np.convolve(bolus + basal, ki)[:n]
    g = np.empty(n); g[0] = 130
    for i in range(1, n):
        g[i] = g[i-1] + 0.01 * (125 - g[i-1]) + 3.2 * ra[i] - 38 * ia[i] + 38 * 0.9 / 12 + r.normal(0, 1.2)
        g[i] = np.clip(g[i], 40, 400)
    real = np.zeros(n, bool); real[::3] = True
    cg = g.copy(); cg[real] += r.normal(0, 4, real.sum())
    cg = np.interp(np.arange(n), np.flatnonzero(real), cg[real])
    hr = 70 + 15 * np.sin(np.arange(n) / 288 * 2 * np.pi) + r.normal(0, 3, n)
    steps = np.where(r.random(n) < .2, r.integers(0, 400, n), 0)
    return pd.DataFrame({"time": t.strftime("%Y-%m-%dT%H:%M:%S"), "glucose": cg.round(1), "calories": (steps * .04 + 6).round(2),
                         "heart_rate": hr.round(0), "steps": steps, "basal_rate": basal.round(4),
                         "bolus_volume_delivered": bolus.round(2), "carb_input": (carbs / 10).round(2)})


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="synthetic"); ap.add_argument("--n", type=int, default=4)
    ap.add_argument("--days", type=int, default=6); a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for i in range(a.n):
        pid = f"HUPA{i+1:04d}P"
        simulate(pid, a.days, i).to_csv(os.path.join(a.out, pid + ".csv"), sep=";", index=False)
