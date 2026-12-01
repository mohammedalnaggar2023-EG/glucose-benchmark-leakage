"""MetaboNet (Wolff et al., J Diabetes Sci Technol 2026) holdout set -> HUPA-UCM-format CSVs.

Selection (reproducible, seed 0): native 5-min sensors only (no FreeStyle Libre), source study is not
HUPA-UCM, a record of at least `keep_days`, and >= `min_cov` CGM availability in the last `keep_days`.
Subject ids are unique only within a source study, so a subject is keyed by (id, source_file).
Subjects are sampled stratified by source study. Only the last `keep_days` are written.
Units: basal/bolus are U per 5-min row (as in HUPA-UCM); carbs are grams (written as 10-g servings).
Memory-light: pass 1 reads a few columns per row group; pass 2 reads only selected subjects' windows.
"""
import argparse
import os

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.dataset as ds
import pyarrow.parquet as pq


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--parquet", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--n", type=int, default=60)
    ap.add_argument("--keep_days", type=int, default=21)
    ap.add_argument("--min_cov", type=float, default=0.85)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--rest_of", default="", help="selection CSV: write every other eligible subject instead of a sample")
    ap.add_argument("--prefix", default="MBN")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)

    # pass 1: per-subject first/last time, source, device
    f = pq.ParquetFile(a.parquet)
    parts = []
    for i in range(f.num_row_groups):
        t = f.read_row_group(i, columns=["id", "date", "source_file", "cgm_device"]).to_pandas()
        # subject ids are only unique within a source study, so a subject is the pair (id, source_file)
        parts.append(t.groupby(["id", "source_file"]).agg(first=("date", "min"), last=("date", "max"),
                                                          device=("cgm_device", "first")))
    info = pd.concat(parts).groupby(level=[0, 1]).agg(first=("first", "min"), last=("last", "max"),
                                                      device=("device", "first"))
    info = info.reset_index().rename(columns={"source_file": "source"})
    info.index = info["id"].astype(str) + "|" + info["source"]
    info = info[(info.source != "HUPA-UCM") & (~info.device.fillna("").str.contains("Libre"))]
    info = info[(info["last"] - info["first"]).dt.days >= a.keep_days]

    # pass 2: last keep_days of each candidate, read through a filtered dataset scan
    dset = ds.dataset(a.parquet)
    cols = ["id", "date", "CGM", "basal", "bolus", "carbs", "heartrate", "steps"]
    windows, cov = {}, {}
    for sid, row in info.iterrows():
        start = row["last"] - pd.Timedelta(days=a.keep_days)
        flt = ((pc.field("id") == row["id"]) & (pc.field("source_file") == row["source"])
               & (pc.field("date") > pa.scalar(start.to_datetime64(), pa.timestamp("ns"))))
        w = dset.to_table(columns=cols, filter=flt).to_pandas()
        w["date"] = w.date.dt.round("5min")
        w = w.sort_values("date").drop_duplicates("date").set_index("date")
        grid = pd.date_range(w.index.min(), w.index.max(), freq="5min")
        w = w.reindex(grid)
        c = w.CGM.notna().mean()
        if c >= a.min_cov:
            windows[sid], cov[sid] = w, c
    meta = info.loc[list(windows)].assign(coverage=pd.Series(cov))
    rng = np.random.default_rng(a.seed)
    share = meta.source.value_counts(normalize=True)
    alloc = (share * a.n).round().clip(lower=1).astype(int)
    chosen = []
    for src, k in alloc.items():
        ids = sorted(meta[meta.source == src].index)
        chosen += list(rng.choice(ids, size=min(k, len(ids)), replace=False))
    chosen = sorted(chosen)
    if a.rest_of:  # extension cohort: all eligible subjects not in an earlier sample
        r = pd.read_csv(a.rest_of)
        prev = set(r.metabonet_id.astype(str) + "|" + r.source)
        chosen = sorted(s for s in meta.index if s not in prev)
    sel_rows = []
    for j, sid in enumerate(chosen):
        w = windows[sid]
        pid = f"{a.prefix}{j + 1:04d}P"
        out = pd.DataFrame({
            "time": w.index.strftime("%Y-%m-%dT%H:%M:%S"),
            "glucose": w.CGM.to_numpy(),
            "calories": 0.0,
            "heart_rate": w.heartrate.fillna(70).to_numpy(),
            "steps": w.steps.fillna(0).to_numpy(),
            "basal_rate": w.basal.fillna(0).to_numpy(),
            "bolus_volume_delivered": w.bolus.fillna(0).to_numpy(),
            "carb_input": w.carbs.fillna(0).to_numpy() / 10.0,
        })
        out.to_csv(os.path.join(a.out, pid + ".csv"), sep=";", index=False)
        sel_rows.append({"pid": pid, "metabonet_id": meta.loc[sid, "id"], "source": meta.loc[sid, "source"],
                         "device": meta.loc[sid, "device"], "coverage": round(float(cov[sid]), 4)})
    sel = pd.DataFrame(sel_rows)
    sel.to_csv(a.out.rstrip("/") + "_selection.csv", index=False)
    print("eligible", len(meta), "selected", len(sel))
    print(sel.source.value_counts().to_string())


if __name__ == "__main__":
    main()
