"""Detect linearly interpolated CGM readings in any regularly sampled CGM file.

For an upsampling factor k (e.g. k = 3 for 15-min readings placed on a 5-min grid) and each phase r < k, the
points that are not on phase r should lie exactly on the straight line joining the neighbouring phase-r points
if the series was produced by linear interpolation. Within each gap-free segment the best phase is kept, and
the share of non-knot points that lie on those lines (relative tolerance 1e-3) is reported. Real CGM noise makes
that share close to 0; interpolation makes it close to 1.

  python -m hypotsfm.detect data/hupa/*.csv --col glucose --sep ";" --out interpolation_report.csv

Exit code 2 if any file is flagged, so the check can run in a data pipeline.
"""
from __future__ import annotations

import argparse
import sys

import numpy as np
import pandas as pd


def share_on_lines(vals: np.ndarray, k: int, tol: float = 1e-3, min_seg: int = 8):
    """Share of non-knot points lying on the knot lines, best phase per gap-free segment; and the count."""
    isn = np.isnan(vals)
    idx = np.arange(len(vals))
    seg = np.cumsum(np.r_[True, isn[1:] != isn[:-1]])
    hit, tot = 0, 0
    for s in np.unique(seg[~isn]):
        pos = idx[(seg == s) & ~isn]
        if len(pos) < max(min_seg, 2 * k + 1):
            continue
        best = (0, 0)
        for r in range(k):
            knots = pos[(pos - pos[0]) % k == r]
            others = pos[((pos - pos[0]) % k != r) & (pos > knots[0]) & (pos < knots[-1])]
            if len(knots) < 2 or len(others) == 0:
                continue
            fit = np.interp(others, knots, vals[knots])
            ok = int(np.sum(np.abs(fit - vals[others]) < tol * np.maximum(1, np.abs(vals[others]))))
            if ok / len(others) > (best[0] / best[1] if best[1] else -1):
                best = (ok, len(others))
        hit, tot = hit + best[0], tot + best[1]
    return (hit / tot if tot else np.nan), tot


def detect(vals: np.ndarray, ks=(2, 3, 4, 5, 6), threshold: float = 0.5):
    res = {k: share_on_lines(vals, k) for k in ks}
    k_best = max(res, key=lambda k: -1 if np.isnan(res[k][0]) else res[k][0])
    share, n = res[k_best]
    return dict(best_factor=k_best, share_on_lines=share, n_tested=n,
                interpolated=bool(share >= threshold) if not np.isnan(share) else False,
                **{f"share_k{k}": res[k][0] for k in ks})


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--col", default="glucose")
    ap.add_argument("--sep", default=None, help="field separator (default: auto)")
    ap.add_argument("--threshold", type=float, default=0.5)
    ap.add_argument("--out", default="")
    a = ap.parse_args(argv)
    rows = []
    for f in a.files:
        df = pd.read_csv(f, sep=a.sep, engine="python")
        r = detect(pd.to_numeric(df[a.col], errors="coerce").to_numpy(float), threshold=a.threshold)
        rows.append({"file": f, **r})
    out = pd.DataFrame(rows)
    if a.out:
        out.to_csv(a.out, index=False)
    print(out.round(3).to_string(index=False))
    flagged = int(out.interpolated.sum())
    print(f"\n{flagged} of {len(out)} files look linearly interpolated (share of points on knot lines >= {a.threshold}).")
    sys.exit(2 if flagged else 0)


if __name__ == "__main__":
    main()
