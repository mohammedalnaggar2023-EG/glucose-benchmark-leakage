"""Statistical comparison: Diebold-Mariano with Harvey-Leybourne-Newbold correction; Friedman + Nemenyi."""
from __future__ import annotations

import numpy as np
from scipy import stats


def diebold_mariano(e1, e2, h=1, power=2):
    """H0: equal predictive accuracy. Negative statistic => model 1 better. Returns (stat, p)."""
    m = ~(np.isnan(e1) | np.isnan(e2))
    d = np.abs(e1[m]) ** power - np.abs(e2[m]) ** power
    n = len(d)
    if n < 10:
        return np.nan, np.nan
    dbar = d.mean()
    gamma = [np.sum((d[k:] - dbar) * (d[: n - k] - dbar)) / n for k in range(h)]
    var = (gamma[0] + 2 * sum(gamma[1:])) / n
    if var <= 0:
        return np.nan, np.nan
    dm = dbar / np.sqrt(var)
    hln = np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    stat = dm * hln
    return float(stat), float(2 * stats.t.sf(abs(stat), df=n - 1))


# Studentized range q_alpha/sqrt(2) for alpha = 0.05 (Demsar 2006, Table 5), k = 2..10
_Q05 = {2: 1.960, 3: 2.343, 4: 2.569, 5: 2.728, 6: 2.850, 7: 2.949, 8: 3.031, 9: 3.102, 10: 3.164,
        11: 3.219, 12: 3.268, 13: 3.313, 14: 3.354, 15: 3.391}


def friedman_nemenyi(score_table):
    """score_table: (n_patients, k_models), lower = better. Returns p-value, mean ranks, critical difference."""
    X = np.asarray(score_table, float)
    X = X[~np.isnan(X).any(1)]
    n, k = X.shape
    p = stats.friedmanchisquare(*X.T).pvalue if k >= 3 else np.nan
    ranks = np.apply_along_axis(stats.rankdata, 1, X).mean(0)
    cd = _Q05.get(k, np.nan) * np.sqrt(k * (k + 1) / (6 * n))
    return float(p), ranks, float(cd)
