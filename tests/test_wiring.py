# SPDX-License-Identifier: GPL-3.0-or-later
"""Wiring sheets E1 to E9 and the 72-hour hand sum: does the plan do what the report says?"""
import re, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/power"))
import size as S, three_days as D, wiring as W  # noqa: E402

DANGER = [n for n in W.CASES if n != "Lamp switch at the bed"]
OUT = ROOT / "electronics/power/wiring"


@pytest.fixture(scope="module")
def faults(): return W.try_all()


def test_every_event_works_with_all_parts_well(faults): assert not [n for n, r in faults.items() if r["plain"]]
def test_no_single_fault_keeps_a_danger_running(faults): assert not {n: r for n, r in faults.items() if n in DANGER and (r["cut"] or r["weld"] or r["stuck"])}


def test_the_fault_search_can_find_something():
    """Broken on purpose: with every contact of the smoke relays stuck the fans go on."""
    assert "EXCHANGER" in W.case("Smoke", stuck=["KSM1", "KSM2"]); assert "XV101+XV102" in W.case("On the road", stuck=["KRD1", "KRD2"])
    assert "node:BUSA" in W.case("Main switch off", stuck=["KSA", "KSCA"]) and "node:BUSA" not in W.case("Main switch off", stuck=["KSA"])      # the filling converter feeds the bus


def test_fire_outside_stops_all_room_air_and_wakes():
    h = W.House().start().night().set(WHEEL=False); assert not h.run & (W.AIR | W.UNITS | {"DOORMAGNET"}); assert W.SIRENS <= h.run
    assert "EXCHANGER" in W.House().start().run


@pytest.mark.parametrize("watch", ["WIND", "STRAP", "WET", "BG", "RGR"])
def test_each_watch_sounds_both_sirens(watch): assert W.SIRENS <= W.House().start().set(**{watch: False}).run


def test_fallen_bed_door_sounds_only_at_night():
    assert W.SIRENS <= W.House().start().night().set(BDOOR=False).run; assert not W.SIRENS & W.House().start().set(BDOOR=False).run


def test_stay_inside_never_sounds_like_go_out():
    h = W.House().start().night().set(FV=False); assert W.STAY <= h.run and not W.SIRENS & h.run      # shore and the green lamp are lost too, and still no call to leave
    h.set(BG=False); assert W.SIRENS <= h.run and not W.STAY & h.run


@pytest.mark.parametrize("alarm", ["SM", "CO", "BG", "WHEEL", "RGR"])
def test_after_an_alarm_only_a_person_restarts(alarm):
    h = W.House().start().set(**{alarm: False}).set(**{alarm: True}); off = W.UNITS | {"HOB", "BEDFAN"}; assert not off & h.run
    h.set(ARST=True); h.set(ARST=False); assert "BEDFAN" in h.run or alarm == "BG"      # after battery gas both halves wait for START too
    j = W.House().start().set(ARST=True).set(**{alarm: False}).set(**{alarm: True}); assert not off & j.run      # jammed button


@pytest.mark.parametrize("blink", ["SM__1", "SM__2", "CO__2", "CO__1"])
def test_a_blink_that_locks_the_fans_is_heard(blink):
    """By day and by night, seen by one device only, and with a jammed reset button."""
    for h in (W.House().start(), W.House().start().night()):
        assert W.SIRENS <= h.set(**{blink: False}).set(**{blink: True}).run
    h = W.House().start().set(ARST=True).set(**{blink: False}).set(**{blink: True}); assert not {"ROOMUNIT", "EXCHANGER"} & h.run


def test_hob_and_climate_units_never_together():
    h = W.House().start(); assert W.UNITS <= h.run and "HOB" not in h.run
    h.set(ASK__HB1=True, NOHB=False); assert "HOB" in h.run and not W.UNITS & h.run
    h.set(ASK__HB1=False, NOHB=True, T20=False); assert not W.UNITS & h.run and "HOB" not in h.run; assert W.UNITS <= h.set(T20=True).run
    assert "HOB" not in W.House().start().set(ASK__HB1=True, NOHB=False, GFA=False).run


def test_one_board_alone_sounds_both_sirens(): assert W.SIRENS <= W.House(stuck=["KO11", "KO12", "KL1D", "KC1"]).start().set(BG=False).run


def test_gas_fans_outlive_the_house_supply(): assert "GASFANS" in W.House().start().set(RED=False).run and "GASFANS" not in W.House().start().set(SM=False).run


def test_warm_case_cannot_hide_frozen_cells(): assert not W.CHARGE & W.House(frozen=[c for c in W.PLAIN if c.startswith("AC.")]).start().set(W6H1=False, W6H2=False, AC=False).run


def test_stuck_buttons_start_nothing():
    h = W.House().start().set(START=True, TW=True).set(RED=False).set(RED=True); assert "BUSA" not in h.nodes and "BUSB" not in h.nodes
    h = W.House().start().set(RESET=True).set(FV=False).set(FV=True); assert "SH" not in h.nodes


def test_shore_returns_after_a_blink_but_not_after_smoke():
    h = W.House().start(); h.live.discard("POST"); assert "SH" not in h.settle().nodes; h.live.add("POST"); assert "SH" in h.settle().nodes
    h.set(SM=False).set(SM=True); assert "SH" not in h.nodes and "EXCHANGER" not in h.run


def test_dead_alarm_battery_keeps_the_air():
    h = W.House(primary=set(W.C["primary"]) - {"ALM1"}).start(); assert "EXCHANGER" in h.run and "SIREN2" in h.run


@pytest.mark.parametrize("post", [True, False])
def test_green_lamps_in_both_sleep_positions(post):
    h = W.House(primary=set(W.C["primary"]) - (set() if post else {"POST"})).start().night(post); assert {"GREEN1", "GREEN2"} <= h.run and not W.SIRENS & h.run
    assert not {"GREEN1", "GREEN2"} & h.set(M80=False, M40=False).run


def test_files_are_up_to_date():
    for s in W.C["sheets"]: assert (OUT / f"{s['id']}.svg").read_text(encoding="utf-8") == W.sheet(s), s["id"]
    n = f"{len(W.LINES)} lines, {len(W.COILS)} relays and contactors"; assert n in (OUT / "faults.md").read_text(encoding="utf-8")


def test_weight_without_the_batterys_own_parts():
    """By hand: W04 to W06 and W15, 1.4 x 2 x metres x mm2 x 0.00896 kg."""
    m = S.weight(S.circuits(6)); k = 1.4 * 2 * 8.96e-3; line = m["lines"]["Bus and truck cables, from the schedule"]["new"]
    assert line == pytest.approx(k * (2 * .8 * S.AWG[-1][0] + .8 * 21.2 + 3 * .8 * 13.3 + 9 * 21.2), abs=.05); t = (ROOT / "electronics/power/tables.md").read_text(encoding="utf-8"); assert f"wiring: {m['new']:.1f} kg" in t


def test_three_days_by_hand():
    """23.6 x 0.8 x 0.8 / 3 = 5.03 kWh a day, SYS-003. From 40 to 12% of an aged half: 2.6 kWh."""
    assert D.usable(.8) / 3 == pytest.approx(5.03, abs=.01); assert D.above(.4) == pytest.approx(2.64, abs=.01); assert D.hours(.8, D.base(1)) < 72; assert D.heat("Minneapolis") == pytest.approx(9.9, abs=.1)
    r = (ROOT / "reports/gate-3/wiring-plans.md").read_text(encoding="utf-8")
    for c in D.JANUARY_72H: d = D.base(1) + D.heat(c); assert re.search(rf"\| {c} \| {d:.1f} \| {D.hours(1, d):.0f} h \| \**{D.hours(.8, d):.0f} h", r), c


def test_bedtime_mark_holds_at_ten_degrees():
    """6.3 + (0.1605 - 0.110) x 14 / 0.92 = 7.07 kWh against 11.8 x (0.72 - 0.10) = 7.32."""
    assert D.BED_NEED == pytest.approx(7.07, abs=.02) and D.bed_has(.9) == pytest.approx(7.32, abs=.02) and D.BED_NEED < D.bed_has(.9)


def test_outside_start_only_for_the_road():
    """Red switch off, on again: the button outside starts the refrigerator and garden pumps only with the truck plug out of its parking socket, and nothing that is for living."""
    def again(park, **k): h = W.House(**k).start().set(PARK=park).set(RED=False).set(RED=True, TW=True); return h.set(OUTS=True).set(OUTS=False).set(TW=False)
    assert not W.HALVES & {f"node:{n}" for n in again(True).nodes}
    h = again(False); assert W.HALVES <= {f"node:{n}" for n in h.nodes} and "GARDENPUMPS" in h.run and not h.run & (W.UNITS | W.HEAT | W.LAMPS | W.AIR | {"DOSING", "WATERPUMP"})
    h = W.House().start().set(PARK=False).set(OUTS=True, TW=True).set(RED=False).set(RED=True); assert "BUSA" not in h.nodes and "BUSB" not in h.nodes      # held down: nothing
