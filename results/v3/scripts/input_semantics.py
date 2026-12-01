import sys, glob, os, pandas as pd, numpy as np
def feats(f):
    d = pd.read_csv(f, sep=";")
    days = len(d) / 288
    b = d.bolus_volume_delivered.fillna(0); c = d.carb_input.fillna(0)
    return dict(bolus_per_day=(b > 0).sum() / days, median_bolus_U=float(b[b > 0].median()) if (b > 0).any() else 0.0,
                carb_entries_per_day=(c > 0).sum() / days)
def group(r):
    if r["bolus_per_day"] == 0: return "no_bolus_log"
    if r["median_bolus_U"] < 0.4 and r["bolus_per_day"] > 30: return "automated_microdosing"
    if r["carb_entries_per_day"] == 0: return "bolus_no_carbs"
    return "carbs_and_meal_boluses"
d, sel, out = sys.argv[1:4]
s = pd.read_csv(sel).set_index("pid")
rows = []
for f in sorted(glob.glob(f"{d}/*.csv")):
    pid = os.path.basename(f)[:-4]; r = dict(pid=pid, source=s.source.get(pid), device=s.device.get(pid), **feats(f)); r["input_group"] = group(r); rows.append(r)
o = pd.DataFrame(rows); o.to_csv(out, index=False); print(pd.crosstab(o.source, o.input_group)); print(o.input_group.value_counts())
