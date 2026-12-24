# SPDX-License-Identifier: GPL-3.0-or-later
"""Known-answer tests for sim/moisture/house.py. Needs numba and pvlib; skipped where they are missing."""
import sys
from pathlib import Path
import pytest
pytest.importorskip("numba"); pytest.importorskip("pvlib")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sim/moisture"))
import house as H  # noqa: E402


def test_dew_point_of_the_brief():
    assert H.dewpoint(H.wrh(21.0, 0.55, 101325.0), 101325.0) == pytest.approx(11.6, abs=0.1)


def test_garden_air_moisture_of_the_brief():
    assert 1000 * H.wrh(24.0, 0.70, 101325.0) == pytest.approx(13.2, abs=0.2)


def test_crop_plan_light_and_water():
    assert sum(H.PLAN["full"]) == pytest.approx(110.5); assert 110.5 * H.A["vapor_l_mol"] == pytest.approx(18.8, abs=0.1)


def test_heat_loss_of_plan_b_by_hand():
    """14.21 m2 of roof, 40.70 of wall, 16.21 of floor, 8.99 of glass at 0.9, a door at 1.2, two wheel covers and the power bay."""
    g = H.geometry(); hand = 14.215 * .27 + 40.70 * .29 + 16.214 * .29 + 8.991 * .9 + 1.558 * 1.2 + (1.418 * 1.318 - .929 * .29) + (3.661 * .951 - .8505 * .29)
    assert g["ua"] == pytest.approx(hand, abs=0.05)


def test_garden_glass_comes_from_the_floor_plan():
    assert H.glass("south", True) == pytest.approx(1.85 * 1.5); assert H.glass("south") == pytest.approx(4.49, abs=0.01)


def test_frost_heaters():
    assert H.frost_w([10.0] * 48).max() == 0
    hand = sum(max(0, ((a * b + 2 * (a + b) * c) / (.17 + .02 / .034)) * (h + 20) - a * b * .29 * (21 - h) - own) for a, b, c, h, own in ((1.68, .547, .392, 5, 30), (.9, 1.3, .15, 3, 0), (.6, 1.2, .19, 3, 0)))
    assert H.frost_w([-20.0] * 48)[-1] == pytest.approx(hand, rel=1e-3)


def test_cold_plate_does_nothing_when_outdoor_air_is_warm():
    assert H.cold_plate(22.0, H.wrh(22.0, 0.7, 101325.0), 25.0, 101325.0, .045, .13, .65, .6) == (0.0, 0.0)


@pytest.mark.skipif(not (H.ROOT / "_scratch/weather/Atlanta.csv").exists(), reason="weather not fetched; run reports/gate-0/budget_check.py")
@pytest.mark.parametrize("opt", list(H.OPT))
def test_water_books_close(opt):
    r = H.simulate("Atlanta", opt=opt); inn = r.vapor.sum() + r.people_vapor.sum()
    out = r.cond_garden.sum() + r.cond_room.sum() + r.lost_vent.sum() + r.lost_garden.sum() + r.store.iloc[-1] - r.store.iloc[0]
    assert abs(inn - out) < 1e-3 * inn


@pytest.mark.skipif(not (H.ROOT / "_scratch/weather/Minneapolis.csv").exists(), reason="weather not fetched; run reports/gate-0/budget_check.py")
def test_a_lost_mini_split_gives_no_heat():
    r = H.simulate("Minneapolis", plan="winter", opt=next(k for k in H.OPT if k[0] == "A"), a=H.A | dict(hp_evap_w=1.0, hp_heat_w=0.0))
    assert r.heat_w.sum() == 0 and r[r.month == 1].t_room.min() < 0


def test_crop_plan_uses_the_house_model():
    sys.path.insert(0, str(H.ROOT / "garden")); import crop_optimizer as C, numpy as np
    for closed in (True, False):
        for cl in C.climate(closed).values():
            fit = np.max([k * np.array(cl["light"]) + z for k, z in C.climate_lines(cl)], axis=0); assert abs(fit - cl["kwh"]).max() < 0.7


def test_backup_heater_is_strong_enough_and_behind_the_axles():
    """DEC-017: with all power lost in Minneapolis, the stored run needs no more than the chosen heater's 3.5 kW to hold 20 C, and more than 2 kW."""
    import pandas as pd
    t = pd.read_csv(H.HERE / "backup_heat.csv"); r = t[(t.site == "Minneapolis") & t.state.str.startswith("all power") & (t.hold_c == 20)].set_index("heater_w")
    assert 2000 < r.peak_hour_w[9000] < 3500 and r.low_c[2000] < 16 < 20 < r.low_c[4000]
    g = H.geometry(); by_hand = (g["ua"] + 15 * 1.206 + .2 * g["vol"] / 3.6 * 1.206 / 1) * 52; assert abs(by_hand - 2869) < 60          # 18 C inside, -34 C outside, no recovery
    b = H.K.boxes(H.K.CHOSEN)["backup heater"]["box"]; assert H.K.X0 + b[0] / 1000 > H.K.v("layout", "axle_x") / 1000 and b[5] < -H.K.WALL
