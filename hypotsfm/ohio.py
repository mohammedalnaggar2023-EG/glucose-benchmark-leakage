"""Convert the OhioT1DM XML files (data use agreement required) to the HUPA-UCM CSV format used by every pipeline.

One CSV per patient: the training XML followed by the test XML on a 5-min grid. Glucose readings (Medtronic Enlite,
every 5 min) are snapped to the nearest 5-min slot without interpolation; gaps stay empty. Basal rate is the
scheduled rate overridden by temporary basal rates, stored as units per 5 min like HUPA-UCM. Boluses (dose) and meal
carbohydrates are summed per slot. Heart rate and steps (Basis band, 2018 cohort only) are kept when present.

  python -m hypotsfm.ohio --xml_dir OhioT1DM --out data/ohio
then, e.g.,
  python -m hypotsfm.detect data/ohio/*.csv
  python -m hypotsfm.run_forecasts --data_dir data/ohio --protocol real5 --test_days 10 ...
"""
from __future__ import annotations

import argparse
import glob
import os
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd

FMT = "%d-%m-%Y %H:%M:%S"
COLS = ["glucose", "calories", "heart_rate", "steps", "basal_rate", "bolus_volume_delivered", "carb_input"]


def _events(root, tag):
    node = root.find(tag)
    return [] if node is None else [e.attrib for e in node.findall("event")]


def _ts(s):
    return pd.to_datetime(s, format=FMT)


def parse(paths):
    """Parse one or more XML files of the same patient into a 5-min frame."""
    g, basal, temp, bol, meal, hr, st = [], [], [], [], [], [], []
    for p in paths:
        r = ET.parse(p).getroot()
        g += [(_ts(e["ts"]), float(e["value"])) for e in _events(r, "glucose_level")]
        basal += [(_ts(e["ts"]), float(e["value"])) for e in _events(r, "basal")]
        temp += [(_ts(e["ts_begin"]), _ts(e["ts_end"]), float(e["value"])) for e in _events(r, "temp_basal")]
        bol += [(_ts(e["ts_begin"]), float(e["dose"])) for e in _events(r, "bolus")]
        meal += [(_ts(e["ts"]), float(e["carbs"])) for e in _events(r, "meal")]
        hr += [(_ts(e["ts"]), float(e["value"])) for e in _events(r, "basis_heart_rate")]
        st += [(_ts(e["ts"]), float(e["value"])) for e in _events(r, "basis_steps")]
    if not g:
        raise ValueError(f"no glucose in {paths}")
    t0 = min(t for t, _ in g).floor("5min")
    t1 = max(t for t, _ in g).ceil("5min")
    idx = pd.date_range(t0, t1, freq="5min")
    df = pd.DataFrame(index=idx, columns=COLS, dtype=float)
    df[["calories", "steps", "bolus_volume_delivered", "carb_input"]] = 0.0

    def snap(t):
        return t.round("5min")

    gs = pd.Series({snap(t): v for t, v in sorted(g)})  # later reading wins within a slot
    df.loc[gs.index.intersection(idx), "glucose"] = gs
    if hr:
        h = pd.Series([v for _, v in hr], index=[snap(t) for t, _ in hr]).groupby(level=0).mean()
        df.loc[h.index.intersection(idx), "heart_rate"] = h
    for lst, col in ((st, "steps"), (bol, "bolus_volume_delivered"), (meal, "carb_input")):
        if lst:
            s = pd.Series([v for _, v in lst], index=[snap(t) for t, _ in lst]).groupby(level=0).sum()
            df.loc[s.index.intersection(idx), col] = s
    # basal: step function of scheduled rate (U/h), overridden by temporary basal; stored as U per 5 min
    rate = pd.Series(np.nan, index=idx)
    for t, v in sorted(basal):
        s = max(snap(t), idx[0])  # a schedule set before the first reading applies from the start
        if s <= idx[-1]:
            rate[s] = v
    rate = rate.ffill().fillna(0.0)
    for b, e, v in temp:
        rate[(rate.index >= snap(b)) & (rate.index < snap(e))] = v
    df["basal_rate"] = rate / 12.0
    df.index.name = "time"
    return df


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--xml_dir", required=True, help="folder(s) with <id>-ws-training.xml and <id>-ws-testing.xml")
    ap.add_argument("--out", required=True)
    ap.add_argument("--prefix", default="OHIO")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    files = sorted(glob.glob(os.path.join(a.xml_dir, "**", "*.xml"), recursive=True))
    by_id = {}
    for f in files:
        pid = os.path.basename(f).split("-")[0]
        by_id.setdefault(pid, []).append(f)
    rows = []
    for pid, fs in sorted(by_id.items()):
        fs = sorted(fs, key=lambda f: ("testing" in f, f))  # training first, then testing
        df = parse(fs)
        name = f"{a.prefix}{pid}P"
        df.reset_index().assign(time=lambda d: d.time.dt.strftime("%Y-%m-%dT%H:%M:%S")).to_csv(
            os.path.join(a.out, name + ".csv"), sep=";", index=False)
        rows.append(dict(pid=name, ohio_id=pid, files=len(fs), days=round(len(df) / 288, 1),
                         cgm_coverage=round(df.glucose.notna().mean(), 3),
                         test_start=pd.to_datetime(min(
                             (e.attrib["ts"] for f in fs if "testing" in f
                              for e in ET.parse(f).getroot().find("glucose_level").findall("event")),
                             key=lambda s: _ts(s), default=None), format=FMT) if any("testing" in f for f in fs) else None))
        print(rows[-1])
    pd.DataFrame(rows).to_csv(os.path.join(os.path.dirname(os.path.abspath(a.out)), "ohio_cohort.csv"), index=False)


if __name__ == "__main__":
    main()
