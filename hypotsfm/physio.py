"""Counterfactual physiological-consistency audit.

A covariate-aware forecaster should respond to inputs in the physiologically expected direction:
announced carbohydrates should raise the forecast, announced insulin should lower it, and the effect
should grow with the horizon. We perturb the known-future covariates at the first future step and
measure the sign agreement and the dose-response of the median forecast.
"""
from __future__ import annotations

import copy

import numpy as np

from .models import QS


def _perturbed(ps, origins, key, delta):
    ps2 = copy.copy(ps)
    ps2.cov = dict(ps.cov)
    arr = ps.cov[key].copy()
    arr[origins + 1] += delta
    ps2.cov[key] = arr
    return ps2


def consistency_audit(model, ps, origins, H, scenario="C4_announced",
                      carb_doses=(20.0, 40.0, 60.0), bolus_doses=(1.0, 2.0, 4.0)):
    med = int(np.argmin(np.abs(QS - 0.5)))
    base = model.predict(ps, origins, H, scenario)[..., med]
    rows = []
    for key, doses, expected in (("carbs", carb_doses, +1), ("bolus", bolus_doses, -1)):
        for d in doses:
            pert = model.predict(_perturbed(ps, origins, key, d), origins, H, scenario)[..., med]
            eff = pert - base  # (n, H)
            rows.append({
                "input": key, "dose": d,
                "sign_agreement_last_h": float(np.mean(np.sign(eff[:, -1]) == expected)),
                "mean_effect_by_h": eff.mean(0).round(2).tolist(),
            })
    return rows
