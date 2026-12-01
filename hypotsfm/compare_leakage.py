"""Real-data leakage audit: per-patient comparison of the earlier protocol with the leakage-free one.

  python -m hypotsfm.compare_leakage --reported results_leak_all/accuracy.csv --honest results_leak_real/accuracy.csv
Rows in --reported come from 'interp5-all' runs scored on all points; rows in --honest from 'native15-real' runs.
"""
import argparse

import pandas as pd
from scipy.stats import wilcoxon


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--reported", required=True)
    ap.add_argument("--honest", required=True)
    ap.add_argument("--out", default="leakage_audit.csv")
    a = ap.parse_args(argv)
    r = pd.read_csv(a.reported)
    h = pd.read_csv(a.honest)
    r["model"] = r.run.str.split("__").str[1]
    h["model"] = h.run.str.split("__").str[1]
    r = r[r.run.str.startswith("interp5-all")]
    h = h[h.run.str.startswith("native15-real")]
    rows = []
    for (m, hz), g in r.groupby(["model", "horizon_min"]):
        g2 = h[(h.model == m) & (h.horizon_min == hz)]
        j = g.merge(g2, on="patient", suffixes=("_rep", "_hon"))
        if len(j) < 3:
            continue
        p = wilcoxon(j.rmse_rep, j.rmse_hon).pvalue
        rows.append({"model": m, "horizon_min": hz, "rmse_reported": j.rmse_rep.mean(), "rmse_leakage_free": j.rmse_hon.mean(),
                     "inflation_pct": ((j.rmse_hon - j.rmse_rep) / j.rmse_hon * 100).mean(),
                     "mard_reported": j.mard_rep.mean(), "mard_leakage_free": j.mard_hon.mean(),
                     "patients_lower_when_leaky": int((j.rmse_rep < j.rmse_hon).sum()), "n": len(j), "wilcoxon_p": p})
    df = pd.DataFrame(rows)
    df.to_csv(a.out, index=False)
    print(df.round(3).to_string())


if __name__ == "__main__":
    main()
