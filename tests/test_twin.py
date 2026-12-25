# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks of the digital twin (sim/twin). The first three need only the saved results; the rest need numba, pvlib, the weather files and the control code, and are skipped where one is missing."""
import csv, os, sys
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parent.parent; TWIN = ROOT / "sim/twin"
rows = lambda name: list(csv.DictReader(open(TWIN / name, encoding="utf-8")))


def test_every_story_and_virtual_test_was_run():
    assert {r["group"] for r in rows("results.csv")} == {"weekday", "3am", "coldest", "dinner", "heatwave", "move", "vt10", "vt12", "vt23"}


def test_saved_runs_lose_no_energy():
    assert all(float(r["energy_gap_pct"]) < .5 for r in rows("results.csv"))


def test_hand_sums_agree_within_a_quarter():
    assert all(abs(float(r["apart_pct"])) <= 25 for r in rows("hand.csv"))


@pytest.fixture(scope="module")
def T():
    pytest.importorskip("numba"); pytest.importorskip("pvlib"); had, path = os.environ.get("TH01_PARAMS"), list(sys.path)
    ours = lambda: {n: m for n, m in sys.modules.items() if str(getattr(m, "__file__", "") or "").startswith(str(ROOT)) and not n.startswith(("test_", "tests"))}
    before = ours()      # the twin changes the house and layout modules it loads: give it fresh ones and put the old ones back, or the other tests would see its trailer
    for n in before: del sys.modules[n]
    sys.path.insert(0, str(TWIN))
    try:
        import twin
        yield twin
    except SystemExit as e: pytest.skip(str(e))
    finally:
        for n in ours(): del sys.modules[n]
        sys.modules.update(before); sys.path[:] = path
        if had is None: os.environ.pop("TH01_PARAMS", None)


@pytest.mark.parametrize("body", ["gooseneck-short", "bumper-pull"])
def test_a_quiet_spring_day_breaks_no_rule(T, body):
    h = T.Twin(body=body); h.run(86400, 60); q = h.table(); assert not h.harm; assert q.t_room.between(18, 27).all(); assert q.co2_bed.max() < 1500
    e = .98; stored = sum(h.charge_of[x] - .8 for x in "ab") * 15; assert stored == pytest.approx(h.sum["sun"] * e - h.sum["load"] / e, abs=1e-6)


def test_the_control_code_gets_plain_numbers(T):
    """numpy's True is not True for the control code: a READY lamp stayed dark for that reason."""
    h = T.Twin(); h.run(3600, 60); assert not [k for k, v in h.sense().items() if type(v).__module__ == "numpy"]


def test_carbon_dioxide_by_hand(T):
    h = T.Twin(); h.run(4 * 3600, 60); assert h.co2 == pytest.approx(420 + 2 * 5000 / 16.9, rel=.01)


def test_heading_turns_the_sun_and_nothing_else(T):
    X = T.X; X.weather_as("Denver", 90); w = X.H.weather("Denver"); X.weather_as("Denver"); s = X.H.weather("Denver")
    assert w.north.mean() == pytest.approx(s.east.mean()); assert w.east.mean() == pytest.approx(s.south.mean()); assert w.tilt50.mean() == pytest.approx(s.tilt50.mean()); assert w.temp_air.equals(s.temp_air)


def test_shedding_the_dryer_makes_the_house_damp(T):
    """The main finding: half B low, dryer off, rooms over 60%, while half A is well filled."""
    h = T.Twin(soc={"a": .8, "b": .33}, start="2024-04-17 18:00"); h.run(5 * 3600, 60); assert h.charge_of["a"] > .5; assert h.table().rh_room.max() > .62


def test_a_unit_on_half_b_stops_with_the_inverter_of_half_b(T):
    """The first version cooled the house from a dead battery."""
    h = T.Twin(site="Phoenix", start="2023-07-20 12:00", knob="AWAY", people=0, soc={"a": .9, "b": .06}, t_room=28.0); h.room_unit_on_b = True; h.pv = lambda now: {"a": 0.0, "b": 0.0}; h.run(3600, 60); assert h.hp == "off"; assert not h.ac_ok


def test_an_empty_house_without_power_gets_no_heat_from_its_devices(T):
    h = T.Twin(people=0, soc=.04, start="2024-04-17 00:00"); h.run(1800, 60); assert not any(h.on.values()); assert h.indoor_w < 50      # only the hot water tank cooling down
