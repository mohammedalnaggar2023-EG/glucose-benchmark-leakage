import numpy as np

from hypotsfm.detect import detect


def test_detector_flags_interpolation_and_not_noise():
    rng = np.random.default_rng(0)
    real = 120 + np.cumsum(rng.normal(0, 3, 400))
    idx = np.arange(1200)
    interp = np.interp(idx, idx[::3], real)
    assert detect(interp)["interpolated"] and detect(interp)["best_factor"] == 3
    noisy = 120 + np.cumsum(rng.normal(0, 3, 1200))
    assert not detect(noisy)["interpolated"]


def test_hovorka_bolus_lowers_and_carbs_raise_glucose():
    from hypotsfm.hovorka import Patient
    p = Patient(np.random.default_rng(1))
    g0 = p.glucose(p.x)
    x_b, x_c = p.x.copy(), p.x.copy()
    for t in range(120):
        x_b = p.step(x_b, p.basal, 3.0 if t == 0 else 0.0)
        x_c = p.step(x_c, p.basal, 0.0, 40.0 if t == 0 else 0.0)
    assert p.glucose(x_b) < g0 - 20 and p.glucose(x_c) > g0 + 20


def test_hovorka_euler_matches_adaptive_solver():
    from hypotsfm.hovorka import Patient
    from hypotsfm.hovorka_validate import euler, ivp
    p = Patient(np.random.default_rng(3))
    for kw in ({"bolus": 3.0}, {"carbs": 40.0}):
        e = euler(p, p.x, 120, **kw)[0] - euler(p, p.x, 120)[0]
        i = ivp(p, p.x, 120, **kw) - ivp(p, p.x, 120)
        assert abs(e[-1] - i[-1]) < 3.0


def test_ohio_converter(tmp_path):
    from hypotsfm.ohio import parse
    x = tmp_path / "1-ws-training.xml"
    ev = "".join(f'<event ts="01-01-2027 {h:02d}:{m:02d}:20" value="{100 + h}"/>' for h in range(3) for m in range(0, 60, 5))
    x.write_text(f'<patient id="1"><glucose_level>{ev}</glucose_level><basal><event ts="01-01-2027 00:00:00" value="1.2"/></basal>'
                 '<temp_basal><event ts_begin="01-01-2027 01:00:00" ts_end="01-01-2027 02:00:00" value="0"/></temp_basal>'
                 '<bolus><event ts_begin="01-01-2027 00:30:00" ts_end="01-01-2027 00:30:00" type="normal" dose="3"/></bolus>'
                 '<meal><event ts="01-01-2027 00:30:00" type="Lunch" carbs="40"/></meal></patient>')
    df = parse([str(x)])
    assert df.glucose.notna().sum() == 36 and abs(df.basal_rate.iloc[0] - 0.1) < 1e-9
    assert df.loc["2027-01-01 01:30", "basal_rate"] == 0 and df.bolus_volume_delivered.sum() == 3 and df.carb_input.sum() == 40
