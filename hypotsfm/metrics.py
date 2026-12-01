"""Accuracy, clinical error grids, interval quality and hypoglycemia-alarm metrics."""
from __future__ import annotations

import numpy as np
from matplotlib.path import Path
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score

from .models import QS

HYPO = 70.0


# ---------------------------------------------------------------- point accuracy
def point_metrics(y, yhat):
    m = ~np.isnan(y)
    e = yhat[m] - y[m]
    return {"rmse": float(np.sqrt(np.mean(e ** 2))), "mae": float(np.mean(np.abs(e))),
            "mard": float(np.mean(np.abs(e) / y[m]) * 100), "n": int(m.sum())}


def wql(y, q):
    """Mean weighted quantile (pinball) loss over QS: a discrete CRPS approximation."""
    m = ~np.isnan(y)
    yy, qq = y[m][:, None], q[m]
    loss = np.maximum(QS * (yy - qq), (QS - 1) * (yy - qq))
    return float(2 * loss.mean())


# ---------------------------------------------------------------- Clarke error grid (Clarke 1987)
def clarke_zones(ref, pred):
    ref, pred = np.asarray(ref, float), np.asarray(pred, float)
    z = np.full(len(ref), "B", dtype=object)
    A = (np.abs(pred - ref) <= 0.2 * ref) | ((ref <= 70) & (pred <= 70))
    E = ((ref >= 180) & (pred <= 70)) | ((ref <= 70) & (pred >= 180))
    C = ((ref >= 70) & (ref <= 290) & (pred >= ref + 110)) | ((ref >= 130) & (ref <= 180) & (pred <= (7 / 5) * ref - 182))
    D = ((ref >= 240) & (pred >= 70) & (pred <= 180)) | ((ref <= 175 / 3) & (pred >= 70) & (pred <= 180)) | \
        ((ref >= 175 / 3) & (ref <= 70) & (pred >= (6 / 5) * ref))
    z[D] = "D"
    z[C] = "C"
    z[E] = "E"
    z[A] = "A"
    return z


# ---------------------------------------------------------------- Parkes (consensus) grid, type 1 diabetes
# Exact port of ega::getParkesZones(type = 1, unit = "gram") (R package ega, CRAN), which follows
# Parkes et al. 2000 and Pfutzner et al. 2013. Zones default to A, then B, C, D, E polygons overwrite in order.
def _coef(x, y, xe, ye):
    return (ye - y) / (xe - x)


def _endy(sx, sy, maxx, c):
    return (maxx - sx) * c + sy


def _endx(sx, sy, maxy, c):
    return (maxy - sy) / c + sx


def parkes_zones(ref, pred):
    ref, pred = np.asarray(ref, float), np.asarray(pred, float)
    maxX = max(ref.max() + 20, 550)
    maxY = max((pred + 20).max(), maxX, 550)
    ce, cdu, cdl = _coef(35, 155, 50, 550), _coef(80, 215, 125, 550), _coef(250, 40, 550, 150)
    ccu, ccl = _coef(70, 110, 260, 550), _coef(260, 130, 550, 250)
    cbu, cbl = _coef(280, 380, 430, 550), _coef(385, 300, 550, 450)
    poly = {
        "E1": ([0, 35, _endx(35, 155, maxY, ce), 0, 0], [150, 155, maxY, maxY, 150]),
        "D1L": ([250, 250, maxX, maxX, 250], [0, 40, _endy(410, 110, maxX, cdl), 0, 0]),
        "D1U": ([0, 25, 50, 80, _endx(80, 215, maxY, cdu), 0, 0], [100, 100, 125, 215, maxY, maxY, 100]),
        "C1L": ([120, 120, 260, maxX, maxX, 120], [0, 30, 130, _endy(260, 130, maxX, ccl), 0, 0]),
        "C1U": ([0, 30, 50, 70, _endx(70, 110, maxY, ccu), 0, 0], [60, 60, 80, 110, maxY, maxY, 60]),
        "B1L": ([50, 50, 170, 385, maxX, maxX, 50], [0, 30, 145, 300, _endy(385, 300, maxX, cbl), 0, 0]),
        "B1U": ([0, 30, 140, 280, _endx(280, 380, maxY, cbu), 0, 0], [50, 50, 170, 380, maxY, maxY, 50]),
    }
    pts = np.c_[ref, pred]
    z = np.full(len(pts), "A", dtype=object)
    for key, zone in [("B1L", "B"), ("B1U", "B"), ("C1L", "C"), ("C1U", "C"), ("D1L", "D"), ("D1U", "D"), ("E1", "E")]:
        xs, ys = poly[key]
        z[Path(np.c_[xs, ys]).contains_points(pts)] = zone
    return z


def zone_share(z):
    return {f"z{k}": float(np.mean(z == k) * 100) for k in "ABCDE"}


# ---------------------------------------------------------------- intervals
def interval_metrics(y, lo, hi, alpha):
    m = ~np.isnan(y)
    y, lo, hi = y[m], lo[m], hi[m]
    cover = (y >= lo) & (y <= hi)
    width = hi - lo
    winkler = width + (2 / alpha) * ((lo - y) * (y < lo) + (y - hi) * (y > hi))
    return {"coverage": float(cover.mean()), "width": float(width.mean()), "winkler": float(winkler.mean())}


# ---------------------------------------------------------------- hypoglycemia risk
def p_below(q, thr=HYPO):
    """P(y_h < thr) from the quantile function by linear interpolation (n, H)."""
    p = np.empty(q.shape[:2])
    for i in range(q.shape[0]):
        for h in range(q.shape[1]):
            v = q[i, h]
            if thr <= v[0]:
                p[i, h] = QS[0] * max(0.0, 1 - (v[0] - thr) / max(1e-6, v[-1] - v[0]))
            elif thr >= v[-1]:
                p[i, h] = 1.0
            else:
                p[i, h] = np.interp(thr, v, QS)
    return p


def hypo_labels(y_now, Y_future):
    """Onset label: currently >= 70 and any real reading < 70 within the horizon."""
    fut = np.where(np.isnan(Y_future), np.inf, Y_future)
    return ((y_now >= HYPO) & (fut.min(1) < HYPO)).astype(int)


def risk_metrics(y_true, p):
    if y_true.sum() == 0 or y_true.sum() == len(y_true):
        return {"auroc": np.nan, "auprc": np.nan, "brier": float(brier_score_loss(y_true, p)), "ece": np.nan,
                "prevalence": float(y_true.mean())}
    bins = np.linspace(0, 1, 11)
    idx = np.clip(np.digitize(p, bins) - 1, 0, 9)
    ece = sum(abs(p[idx == b].mean() - y_true[idx == b].mean()) * (idx == b).mean() for b in range(10) if (idx == b).any())
    return {"auroc": float(roc_auc_score(y_true, p)), "auprc": float(average_precision_score(y_true, p)),
            "brier": float(brier_score_loss(y_true, p)), "ece": float(ece), "prevalence": float(y_true.mean())}


def alarm_metrics(times_min, y_series_real, alarm, horizon_min, days):
    """Event-level evaluation. An event = a run of real readings < 70 mg/dL. An event is detected if an
    alarm fired within [onset - horizon, onset). A false alarm = alarm with no event onset in the next horizon."""
    t = np.asarray(times_min)
    yr = np.asarray(y_series_real)
    below = yr < HYPO
    onsets = t[1:][below[1:] & ~below[:-1]]
    a_all = t[alarm.astype(bool)]
    # merge alarms into episodes: an alarm within `refractory` minutes of the previous one is the same episode
    refractory = 30.0
    episodes = []
    for x in a_all:
        if episodes and x - episodes[-1][1] <= refractory:
            episodes[-1][1] = x
        else:
            episodes.append([x, x])
    detected, leads = 0, []
    for o in onsets:
        w = a_all[(a_all >= o - horizon_min) & (a_all < o)]
        if len(w):
            detected += 1
            leads.append(o - w.min())
    false = sum(1 for s0, s1 in episodes if not np.any((onsets > s0) & (onsets <= s1 + horizon_min)))
    return {"events": int(len(onsets)), "sensitivity": detected / len(onsets) if len(onsets) else np.nan,
            "false_alarms_per_day": false / max(days, 1e-9), "median_lead_min": float(np.median(leads)) if leads else np.nan}


def decision_curve(y_true, p, thresholds=np.linspace(0.05, 0.6, 12)):
    """Net benefit (Vickers & Elkin 2006) of alarming when p >= threshold, vs alarm-all / alarm-none."""
    n = len(y_true)
    rows = []
    for th in thresholds:
        a = p >= th
        tp = np.sum(a & (y_true == 1))
        fp = np.sum(a & (y_true == 0))
        nb = tp / n - fp / n * th / (1 - th)
        nb_all = y_true.mean() - (1 - y_true.mean()) * th / (1 - th)
        rows.append({"threshold": float(th), "net_benefit": float(nb), "treat_all": float(nb_all)})
    return rows
