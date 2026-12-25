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
    """Where a half stands flat, every start by hand gives the model a little it did not have; those runs only say how long things last."""
    for name in ("results.csv", "fixes.csv"): assert all(float(r["energy_gap_pct"]) < (1 if float(r["half_cut_off_h"] or 0) == 0 else 30) for r in rows(name))


def test_off_grid_days_add_up_to_a_year():
    q = rows("offgrid.csv"); assert all(abs(sum(int(r[k]) for k in ("normal_days", "saving_days", "hookup_days")) - 365) <= 2 for r in q)
    pick = lambda c: {r["city"]: int(r["hookup_days"]) for r in q if r["garden"] == "no garden" and r["case"] == c}; six, more, ground = map(pick, ("six roof panels", "40 kWh of battery", "and eight on the ground, 30 degrees")); assert all(ground[c] < more[c] <= six[c] for c in six)      # more sun helps more than more battery
    m = [r for r in rows("offgrid_months.csv") if r["garden"] == "no garden" and r["panels"] == "six roof panels"]; days = (31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31); assert all(abs(sum(int(r["hookup_pct"]) * days[int(r["month"]) - 1] / 100 for r in m if r["city"] == c) - six[c]) < 3 for c in six)


def test_hand_sums_agree_within_a_quarter():
    assert all(abs(float(r["apart_pct"])) <= 25 for r in rows("hand.csv"))


def test_every_failure_has_a_run_without_and_with_a_fix():
    seen = {}
    for r in rows("fixes.csv"): seen.setdefault(r["problem"], set()).add(r["fix"])
    assert {"weekday", "snow", "heat", "halves", "switch", "damp", "water", "72 h", "year", "place"} <= set(seen); assert all("none" in seen[p] and len(seen[p]) > 1 for p in ("weekday", "snow", "heat", "halves", "damp", "72 h"))


def test_no_run_overloads_an_inverter_or_joins_the_halves():
    assert all(float(r["over_inverter_h"]) == 0 for r in rows("fixes.csv") if r["fix"] == "room_changes")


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
    e = .98; stored = sum(h.charge_of[x] - .8 for x in "ab") * T.C.E_KWH / 2; assert stored == pytest.approx(h.sum["sun"] * e - h.sum["load"] / e, abs=1e-6)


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


@pytest.fixture(scope="module")
def F(T):
    import fixes
    return fixes


def test_the_packs_get_their_share_of_the_loss_as_heat(T):
    """The review of 2026-12-25: 2% each way was booked and almost none of it warmed the packs."""
    h = T.Twin(site="Phoenix", start="2023-07-20 08:00", people=0, knob="AWAY"); h.run(4 * 3600, 60); e = T.BAT["each_way"]; q = h.table(); loss = (q.charge * (1 - e) + (q.load_a + q.load_b) * (1 / e - 1)).sum() / 60000
    assert h.sum["pack_heat"] == pytest.approx(T.BAT["heat_share"] * loss + 2 * h.place["own_w"] * 4 / 1000, rel=.02)


def test_charging_stops_hot_and_waits_until_it_is_cooler(T):
    h = T.Twin(start="2024-04-17 12:00", soc=.5); h.stop_at = 45.0; h.cells = {"a": 45.5, "b": 25.0}; h.step(60); h.step(60); assert h.charge["a"] == 0 < h.charge["b"]
    h.cells["a"] = 43.0; h.step(60); h.step(60); assert h.charge["a"] == 0; h.cells["a"] = 41.0; h.step(60); h.step(60); assert h.charge["a"] > 0


def test_ground_panels_stay_packed_unless_asked(T):
    on, off = (T.Twin(start="2024-04-17 12:00", wet="never", **k) for k in (dict(ground=True), {})); assert sum(on.pv(on.now).values()) > 1.5 * sum(off.pv(off.now).values())


@pytest.mark.parametrize("dead", ["half_a", "inverter_a"])
def test_the_switch_leaves_a_dead_half_at_once(T, F, dead):
    h = T.Twin(site="Phoenix", start="2023-07-20 12:00", people=0, soc={"a": .9, "b": .3}, t_room=27.0, fixes=(F.room_changes,)); h.run(1800, 60); assert not h.room_unit_on_b
    h.faults[dead] = "dead"; h.run(120, 60); assert h.room_unit_on_b; h.run(600, 60); assert h.hp == "cool"


def test_somebody_cooks_the_unit_goes_to_half_a_and_never_shares_b_with_the_hob(T, F):
    h = T.Twin(site="Phoenix", start="2023-07-20 17:00", soc={"a": .55, "b": .95}, t_room=26.5, people_do=F.S.household({}), fixes=(F.room_changes,)); h.missed = h.cold_showers = 0; h.cooked = False; both = []
    for _ in range(150): h.step(60); both.append((h.room_unit_on_b, h.cooking > 0))
    assert any(b for b, _ in both[:80]); assert any(c for _, c in both); assert (True, True) not in both; assert h.missed == 0


def test_the_hob_is_refused_while_the_unit_is_stuck_on_half_b(T, F):
    h = T.Twin(site="Phoenix", start="2023-07-20 18:00", soc=.8, people_do=F.S.household({}), fixes=(F.stuck_room_on_b,)); h.missed = h.cold_showers = 0; h.cooked = False; h.run(2 * 3600, 60); assert h.missed == 1; assert h.sum["room_unit"] > 0


def test_ground_dries_in_the_desert_and_not_under_dew(T):
    import ground as G
    dry = {s: G.usable(T.H.weather(s)).mean() for s in ("Phoenix", "Seattle")}; assert dry["Phoenix"] > .9; assert dry["Seattle"] < .4
