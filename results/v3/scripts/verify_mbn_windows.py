import pyarrow.dataset as ds, pyarrow as pa, pyarrow.compute as pc, pandas as pd, sys
dset = ds.dataset('data/metabonet/test.parquet')
sel = pd.read_csv(sys.argv[1]); ddir = sys.argv[2]; rows = []
for _, r in sel.iterrows():
    w = pd.read_csv(f"{ddir}/{r.pid}.csv", sep=";", usecols=["time"])
    t0, t1 = pd.Timestamp(w.time.iloc[0]) - pd.Timedelta("3min"), pd.Timestamp(w.time.iloc[-1]) + pd.Timedelta("3min")
    flt = (pc.field("id") == str(r.metabonet_id)) & (pc.field("date") >= pa.scalar(t0.to_datetime64().astype("datetime64[ns]"), pa.timestamp("ns"))) & (pc.field("date") <= pa.scalar(t1.to_datetime64().astype("datetime64[ns]"), pa.timestamp("ns")))
    x = dset.to_table(columns=["source_file", "cgm_device", "CGM"], filter=flt).to_pandas()
    x = x[x.CGM.notna()]
    vc = x.source_file.value_counts()
    rows.append(dict(pid=r.pid, metabonet_id=r.metabonet_id, label_source=r.source, label_device=r.device,
                     window_source=vc.index[0], window_device=x[x.source_file == vc.index[0]].cgm_device.iloc[0],
                     n_sources_in_window=len(vc), share_main=round(vc.iloc[0] / vc.sum(), 4)))
o = pd.DataFrame(rows); o.to_csv(sys.argv[3], index=False)
bad = o[(o.label_source != o.window_source) | (o.n_sources_in_window > 1)]
print(len(o), "checked;", (o.label_source != o.window_source).sum(), "mislabelled;", (o.n_sources_in_window > 1).sum(), "mixed")
print(bad.to_string())
