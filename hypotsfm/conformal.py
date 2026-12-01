"""Conformal calibration of quantile forecasts.

- CQR (Romano et al., 2019): symmetric widening of the [q_lo, q_hi] band per horizon step.
- Mondrian CQR: separate calibration per glycemic regime at the forecast origin, giving
  regime-conditional coverage (the low-glucose regime is where unconditional coverage usually fails).
- ACI (Gibbs & Candes, 2021): online adaptation of the miscoverage level to drift within a patient;
  the update for an origin uses only outcomes already observed (delay = horizon).
"""
from __future__ import annotations

import numpy as np

from .models import QS

REGIMES = {"low": (-np.inf, 90.0), "normal": (90.0, 180.0), "high": (180.0, np.inf)}


def regime_of(g0: np.ndarray) -> np.ndarray:
    lab = np.empty(len(g0), dtype=object)
    for name, (a, b) in REGIMES.items():
        lab[(g0 >= a) & (g0 < b)] = name
    return lab


def band(q: np.ndarray, alpha: float) -> tuple[np.ndarray, np.ndarray]:
    """Raw band from quantiles (n, H, Q) at miscoverage alpha, by interpolation over QS."""
    lo = np.apply_along_axis(lambda v: np.interp(alpha / 2, QS, v), 2, q)
    hi = np.apply_along_axis(lambda v: np.interp(1 - alpha / 2, QS, v), 2, q)
    return lo, hi


def _qhat(scores: np.ndarray, alpha: float) -> float:
    s = scores[~np.isnan(scores)]
    if len(s) == 0:
        return 0.0
    k = min(len(s), int(np.ceil((len(s) + 1) * (1 - alpha))))
    return float(np.sort(s)[k - 1])


def cqr_fit(q_cal, y_cal, alpha, groups=None):
    """Return per-horizon (and per-group) widening constants."""
    lo, hi = band(q_cal, alpha)
    sc = np.maximum(lo - y_cal, y_cal - hi)  # (n, H)
    H = sc.shape[1]
    if groups is None:
        return {"_all": np.array([_qhat(sc[:, h], alpha) for h in range(H)])}
    out = {"_all": np.array([_qhat(sc[:, h], alpha) for h in range(H)])}
    for g in np.unique(groups):
        m = groups == g
        if m.sum() >= 30:  # fall back to pooled constant for tiny groups
            out[g] = np.array([_qhat(sc[m, h], alpha) for h in range(H)])
    return out


def cqr_apply(q, alpha, consts, groups=None):
    lo, hi = band(q, alpha)
    if groups is None:
        c = consts["_all"][None]
    else:
        c = np.stack([consts.get(g, consts["_all"]) for g in groups])
    return lo - c, hi + c


def aci_online(q, y, alpha, gamma=0.005, H_delay=None):
    """ACI over a chronologically ordered test stream of one patient. Returns lo, hi (n, H)."""
    n, H, _ = q.shape
    lo = np.empty((n, H))
    hi = np.empty((n, H))
    for h in range(H):
        a_t = alpha
        delay = (h + 1) if H_delay is None else H_delay
        errs = []
        for t in range(n):
            # incorporate outcomes that are now observed
            if t - delay >= 0:
                y_prev = y[t - delay, h]
                if not np.isnan(y_prev):
                    l_p, h_p = errs[t - delay]
                    miss = float(not (l_p <= y_prev <= h_p))
                    a_t = a_t + gamma * (alpha - miss)
            a_eff = float(np.clip(a_t, 1e-3, 0.999))
            l = np.interp(a_eff / 2, QS, q[t, h])
            u = np.interp(1 - a_eff / 2, QS, q[t, h])
            if a_t <= 0:  # band must grow beyond the outermost quantiles
                span = q[t, h, -1] - q[t, h, 0]
                l, u = l - span * abs(a_t), u + span * abs(a_t)
            errs.append((l, u))
            lo[t, h], hi[t, h] = l, u
    return lo, hi
