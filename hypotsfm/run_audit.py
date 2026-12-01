"""Real-data counterfactual consistency audit (scenario C4).

Announced carbohydrate (+40 g) or bolus (+3 U) is added at the next step of each test origin, and the
change in the median forecast is recorded. On observational data this is a consistency check, not a
causal estimate: the expected signs are + for carbohydrate and - for insulin.

  python -m hypotsfm.run_audit --data_dir data/hupa --sim_rand_dir data/sim_rand --out results/real_audit.csv
"""
import argparse

import numpy as np
import pandas as pd

from .data import build_series, day_split, load_dir
from .models import QS, Chronos2, LGBMQuantile, SimAugmented, valid_origins
from .physio import _perturbed

MED = int(np.argmin(np.abs(QS - 0.5)))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--sim_rand_dir", default="")
    ap.add_argument("--out", default="real_audit.csv")
    ap.add_argument("--stride", type=int, default=8)
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--with_chronos", action="store_true")
    ap.add_argument("--scenario", default="C4_announced", choices=["C4_announced", "C5_announced_next"])
    ap.add_argument("--mono", action="store_true", help="add the monotone-constrained LightGBM")
    ap.add_argument("--only_mono", action="store_true", help="run only the monotone-constrained LightGBM")
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--protocol", default="native15", choices=["native15", "sub15"])
    a = ap.parse_args(argv)
    S = {p: build_series(p, d, a.protocol) for p, d in load_dir(a.data_dir).items()}
    pids = sorted(S)
    H, scen = 8, a.scenario
    split = {p: day_split(len(S[p].y), 15, 3, 3, 30) for p in pids}
    fold = {p: i % a.folds for i, p in enumerate(pids)}
    fm = Chronos2(ctx=192, device=a.device) if a.with_chronos else None
    rows = []
    for k in range(a.folds):
        train = [(S[q], split[q][0]) for q in pids if fold[q] != k]
        models = {} if a.only_mono else {"lgbm_global": LGBMQuantile(tune=True).fit(train, H, scen)}
        if a.mono or a.only_mono:
            models["lgbm_mono"] = LGBMQuantile(tune=True, monotone=True).fit(train, H, scen)
            models["lgbm_l2"] = LGBMQuantile(tune=True, point=True).fit(train, H, scen)
            if a.sim_rand_dir:
                models["lgbm_mono_simaug"] = SimAugmented(LGBMQuantile(tune=True, monotone=True),
                                                          a.sim_rand_dir).fit(train, H, scen)
        if a.sim_rand_dir and not a.only_mono:
            models["lgbm_simaug"] = SimAugmented(LGBMQuantile(tune=True), a.sim_rand_dir).fit(train, H, scen)
        if fm is not None and not a.only_mono:
            models["chronos2_zeroshot"] = fm
        for p in [q for q in pids if fold[q] == k]:
            ps = S[p]
            o = valid_origins(ps, split[p][2], 192, H, a.stride)
            for name, m in models.items():
                base = m.predict(ps, o, H, scen)[..., MED]
                for key, dose, sign in (("carbs", 40.0, 1), ("bolus", 3.0, -1)):
                    eff = m.predict(_perturbed(ps, o, key, dose), o, H, scen)[..., MED] - base
                    for h in (4, 8):
                        rows += [{"patient": p, "model": name, "input": key, "horizon_min": h * 15,
                                  "effect": float(e), "correct_sign": bool(np.sign(e) == sign)} for e in eff[:, h - 1]]
        print("fold", k, "done", flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(a.out, index=False)
    print(df.groupby(["model", "input", "horizon_min"]).agg(mean_effect=("effect", "mean"),
          correct_sign=("correct_sign", "mean"), n=("effect", "size")).round(3))


if __name__ == "__main__":
    main()
