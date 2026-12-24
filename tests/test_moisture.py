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


def test_cold_plate_does_nothing_when_outdoor_air_is_warm():
    assert H.cold_plate(22.0, H.wrh(22.0, 0.7, 101325.0), 25.0, 101325.0, .045, .13, .65, .6) == (0.0, 0.0)


@pytest.mark.skipif(not (H.ROOT / "_scratch/weather/Atlanta.csv").exists(), reason="weather not fetched; run reports/gate-0/budget_check.py")
@pytest.mark.parametrize("opt", list(H.OPT))
def test_water_books_close(opt):
    r = H.simulate("Atlanta", opt=opt); inn = r.vapor.sum() + r.people_vapor.sum()
    out = r.cond_garden.sum() + r.cond_room.sum() + r.lost_vent.sum() + r.lost_garden.sum() + r.store.iloc[-1] - r.store.iloc[0]
    assert abs(inn - out) < 1e-3 * inn
