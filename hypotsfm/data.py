"""HUPA-UCM loading, real-reading recovery, leakage-free resampling and physiological covariates.

HUPA-UCM preprocessed files (one CSV per patient, ';'-separated, 5-min grid) contain:
time, glucose, calories, heart_rate, steps, basal_rate, bolus_volume_delivered, carb_input
CGM was subsampled to 15 min and LINEARLY interpolated to 5 min (Hidalgo et al., Data in Brief 2024).
Linear interpolation uses the NEXT real reading, so any 5-min context that ends between two real
readings already contains future information. This module recovers the real (knot) readings and
builds a causal 15-min series on which every forecast origin and every scored target is a real reading.
"""
from __future__ import annotations

import glob
import os
from dataclasses import dataclass

import numpy as np
import pandas as pd

COLS = ["glucose", "calories", "heart_rate", "steps", "basal_rate", "bolus_volume_delivered", "carb_input"]
# Insulin delivery mode per patient (Data in Brief 2024, Table 1)
CSII = {"HUPA0001P", "HUPA0002P", "HUPA0003P", "HUPA0004P", "HUPA0005P", "HUPA0006P", "HUPA0007P",
        "HUPA0009P", "HUPA0010P", "HUPA0011P", "HUPA0016P", "HUPA0018P", "HUPA0022P", "HUPA0025P"}


def load_patient(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, sep=";")
    df["time"] = pd.to_datetime(df["time"])
    df = df.sort_values("time").drop_duplicates("time").set_index("time")
    df = df[COLS].astype(float)
    # Re-index to a strict 5-min grid; genuine gaps stay NaN
    full = pd.date_range(df.index.min().floor("5min"), df.index.max().ceil("5min"), freq="5min")
    df = df.reindex(full)
    df.index.name = "time"
    return df


def load_dir(data_dir: str) -> dict[str, pd.DataFrame]:
    out = {}
    for p in sorted(glob.glob(os.path.join(data_dir, "*.csv"))):
        out[os.path.basename(p).replace(".csv", "")] = load_patient(p)
    if not out:
        raise FileNotFoundError(f"No CSV files in {data_dir}")
    return out


# ---------------------------------------------------------------- real-reading recovery
def flag_real_readings(g: pd.Series, tol: float = 1e-3) -> pd.Series:
    """Mark CGM values that are original 15-min readings (interpolation knots).

    Within each contiguous non-NaN segment, try the three possible phases (index mod 3). For a phase r,
    points not in r should equal the linear interpolation between the neighbouring r-points. The phase
    with the highest agreement is taken as the real-reading phase.
    """
    real = pd.Series(False, index=g.index)
    vals = g.to_numpy()
    isn = np.isnan(vals)
    # contiguous segments
    idx = np.arange(len(vals))
    seg_id = np.cumsum(np.r_[True, isn[1:] != isn[:-1]])
    for s in np.unique(seg_id[~isn]):
        pos = idx[(seg_id == s) & ~isn]
        if len(pos) < 4:
            real.iloc[pos] = True
            continue
        best_r, best_score = 0, -1.0
        for r in range(3):
            knots = pos[(pos - pos[0]) % 3 == r]
            if len(knots) < 2:
                continue
            others = pos[((pos - pos[0]) % 3 != r) & (pos > knots[0]) & (pos < knots[-1])]
            if len(others) == 0:
                continue
            interp = np.interp(others, knots, vals[knots])
            score = np.mean(np.abs(interp - vals[others]) < tol * np.maximum(1, np.abs(vals[others])))
            if score > best_score:
                best_r, best_score = r, score
        knots = pos[(pos - pos[0]) % 3 == best_r]
        real.iloc[knots] = True
    return real


# ---------------------------------------------------------------- physiological covariates
def insulin_on_board(units_per_step: np.ndarray, step_min: float, dia_min: float = 240.0) -> np.ndarray:
    """IOB with a linear-decay action profile over the duration of insulin action (causal)."""
    k = int(round(dia_min / step_min))
    kernel = 1.0 - np.arange(k) / k  # fraction remaining
    x = np.nan_to_num(units_per_step)
    return np.convolve(x, kernel)[: len(x)]


def carbs_on_board(carb_per_step: np.ndarray, step_min: float, absorb_min: float = 180.0) -> np.ndarray:
    k = int(round(absorb_min / step_min))
    kernel = 1.0 - np.arange(k) / k
    x = np.nan_to_num(carb_per_step)
    return np.convolve(x, kernel)[: len(x)]


@dataclass
class PatientSeries:
    pid: str
    t: pd.DatetimeIndex
    y: np.ndarray                 # glucose on the chosen grid (NaN = missing)
    is_real: np.ndarray           # True where y is an original CGM reading
    cov: dict[str, np.ndarray]    # covariates aligned with y
    step_min: int
    csii: bool


def build_series(pid: str, df5: pd.DataFrame, protocol: str = "native15") -> PatientSeries:
    """protocol='native15': causal 15-min series of real readings only (recommended, leakage-free).
    protocol='interp5' : the 5-min interpolated series used by earlier work (for the leakage audit)."""
    if protocol == "sub15":
        # native 5-min CGM (no interpolation): keep one fixed 15-min phase, the one with most readings
        mins = df5.index.minute.to_numpy() % 15
        ok = df5["glucose"].notna().to_numpy()
        best = max((0, 5, 10), key=lambda m: int(np.sum(ok & (mins == m))))
        real5 = pd.Series((mins == best) & ok, index=df5.index)
        protocol = "native15"
    else:
        real5 = flag_real_readings(df5["glucose"])
    if protocol == "interp5":
        step = 5
        d = df5.copy()
        y = d["glucose"].to_numpy()
        is_real = real5.to_numpy()
    elif protocol == "native15":
        step = 15
        # anchor the 15-min grid on the real readings, aggregate covariates over the PRECEDING 15 min
        d = df5.copy()
        d["is_real"] = real5
        knots = d.index[d["is_real"]]
        grid = pd.date_range(knots.min(), knots.max(), freq="15min")
        agg = d[["calories", "steps", "basal_rate", "bolus_volume_delivered", "carb_input"]].rolling(
            "15min", closed="right").sum()
        hr = d["heart_rate"].rolling("15min", closed="right").mean()
        g = d["glucose"].where(d["is_real"])
        d = pd.concat([g, agg, hr], axis=1).reindex(grid)
        y = d["glucose"].to_numpy()
        is_real = ~np.isnan(y)
    else:
        raise ValueError(protocol)

    insulin = np.nan_to_num(d["basal_rate"].to_numpy()) + np.nan_to_num(d["bolus_volume_delivered"].to_numpy())
    carbs_g = np.nan_to_num(d["carb_input"].to_numpy()) * 10.0  # servings -> grams
    tod = (d.index.hour * 60 + d.index.minute).to_numpy() / 1440.0
    cov = {
        "bolus": np.nan_to_num(d["bolus_volume_delivered"].to_numpy()),
        "basal": np.nan_to_num(d["basal_rate"].to_numpy()),
        "carbs": carbs_g,
        "heart_rate": pd.Series(d["heart_rate"].to_numpy()).ffill().fillna(70).to_numpy(),
        "steps": np.nan_to_num(d["steps"].to_numpy()),
        "iob": insulin_on_board(insulin, step),
        "cob": carbs_on_board(carbs_g, step),
        "tod_sin": np.sin(2 * np.pi * tod),
        "tod_cos": np.cos(2 * np.pi * tod),
    }
    return PatientSeries(pid, d.index, y.astype(float), is_real.astype(bool), cov, step, pid in CSII)


# Covariate scenarios (RQ1). "future" = covariates whose values over the horizon are given to the model.
SCENARIOS = {
    "C0_cgm_only": dict(past=[], future=[]),
    "C1_raw_past": dict(past=["bolus", "basal", "carbs", "heart_rate", "steps"], future=[]),
    "C2_physio_past": dict(past=["iob", "cob", "heart_rate", "steps"], future=[]),
    # time of day is always known; announced meals/boluses = optimistic "meal announcement" scenario
    "C3_physio_tod": dict(past=["iob", "cob", "heart_rate", "steps", "tod_sin", "tod_cos"],
                          future=["tod_sin", "tod_cos"]),
    "C4_announced": dict(past=["iob", "cob", "heart_rate", "steps", "tod_sin", "tod_cos", "carbs", "bolus"],
                         future=["tod_sin", "tod_cos", "carbs", "bolus"]),
    # causal announcement: only the carbohydrate/bolus entered at the next step is known; later doses
    # (e.g. corrections or automated insulin delivery responding to future glucose) are not
    "C5_announced_next": dict(past=["iob", "cob", "heart_rate", "steps", "tod_sin", "tod_cos", "carbs", "bolus"],
                              future=["tod_sin", "tod_cos", "carbs", "bolus"], next_only=True),
}


def chrono_split(n: int, fr=(0.6, 0.2, 0.2)) -> tuple[slice, slice, slice]:
    a = int(n * fr[0])
    b = int(n * (fr[0] + fr[1]))
    return slice(0, a), slice(a, b), slice(b, n)


def day_split(n: int, step_min: int, cal_days: float = 3, test_days: float = 3,
              max_train_days: float | None = None) -> tuple[slice, slice, slice]:
    """Equal-length evaluation windows for every patient: the last `test_days` are the test set, the
    `cal_days` before them the conformal calibration set, everything earlier is training (optionally
    capped to the most recent `max_train_days`). Gives each patient equal weight regardless of record length."""
    per_day = int(24 * 60 / step_min)
    te0 = max(0, n - int(test_days * per_day))
    ca0 = max(0, te0 - int(cal_days * per_day))
    tr0 = 0 if max_train_days is None else max(0, ca0 - int(max_train_days * per_day))
    return slice(tr0, ca0), slice(ca0, te0), slice(te0, n)
