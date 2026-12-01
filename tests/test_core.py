import numpy as np
import pandas as pd

from hypotsfm.data import flag_real_readings
from hypotsfm.metrics import clarke_zones, parkes_zones, p_below
from hypotsfm.models import QS


def test_real_reading_recovery():
    n = 300
    g = np.full(n, np.nan)
    knots = np.arange(1, n, 3)
    g[knots] = 100 + 30 * np.sin(knots / 20)
    g = pd.Series(g).interpolate(limit_area="inside")
    flags = flag_real_readings(g).to_numpy()
    assert flags[knots[:-1]].all() and flags.sum() <= len(knots) + 1


def test_clarke_known_points():
    z = clarke_zones(np.array([100, 60, 250, 50, 300]), np.array([105, 65, 100, 200, 60]))
    assert list(z) == ["A", "A", "D", "E", "E"]


def test_parkes_identity_is_A():
    v = np.linspace(40, 400, 50)
    assert (parkes_zones(v, v) == "A").all()


def test_p_below_monotone():
    q = np.sort(np.random.default_rng(0).normal(90, 15, (5, 3, len(QS))), axis=2)
    p60, p80 = p_below(q, 60), p_below(q, 80)
    assert (p80 >= p60 - 1e-9).all()
