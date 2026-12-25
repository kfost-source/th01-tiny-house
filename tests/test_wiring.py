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


def start_like_a_person(h, button="START", **box):
    """The maker's box says 'allowed' only once it runs, minutes after the button was let go."""
    h.set(AD=False, AC=False, VEQ=False, TW=True, TF=True); h.set(**{button: True}).set(**{button: False}).set(TW=False); return h


@pytest.mark.parametrize("comes, lives", [(dict(AD=True, AC=True), True), (dict(AC=True), True), ({}, False)])
def test_start_waits_for_the_box(comes, lives):
    """The first drawing held the half in by AD alone: with a real box no start would ever have stuck."""
    h = start_like_a_person(W.House().settle()); assert {"FILLA", "FILLB"} <= h.run and "K1A" not in h.on and not h.run & (W.UNITS | {"READYA"})
    h.set(BOXB=True); assert "BOXKEYA" not in h.run; h.set(BOXB=False)      # pressed too early: nothing
    h.set(VEQ=True); assert "READYA" in h.run and "INVA" not in h.nodes and "V24A" not in h.nodes      # nothing drains the row before the box runs
    h.set(**comes).set(TF=False); assert ("BUSA" in h.nodes) == lives


def test_flat_half_stays_connected_for_charging_only():
    h = W.House().start().set(AD=False, WARMT=True); assert {"SOLARA", "SHOREA"} <= h.run and "WARMA" not in h.run and "V24A" not in h.nodes
    h = W.House(primary=set(W.C["primary"]) - {"POST"}).start().set(AD=False); assert "BUSA" in h.nodes and "INVA" not in h.nodes and "SOLARA" in h.run


def test_after_a_box_fault_only_a_person_restarts_from_outside_the_bay():
    h = W.House().start().set(AD=False, AC=False); assert not {"BUSA", "BUSB"} & h.nodes
    h.set(AD=True, AC=True); assert not {"BUSA", "BUSB"} & h.nodes
    h.set(BOXB=True); assert "BOXKEYA" not in h.run and not {"BUSA", "BUSB"} & h.nodes      # the box's own button alone, also a stuck one, brings nothing back
    start_like_a_person(h.set(BOXB=False)).set(VEQ=True, AD=True, AC=True).set(TF=False); assert {"BUSA", "BUSB"} <= h.nodes


def test_box_that_says_yes_too_early_gets_no_charge_and_lets_go():
    """Reader's case: the box runs before our own cut-off is in. No charger may push into a bus without its battery, and the half may not stay half on."""
    h = W.House().settle(); h.set(VEQ=False, TW=True).set(START=True).set(START=False).set(TW=False); assert not h.run & W.CHARGE and {"FILLA", "FILLB"} <= h.run
    h.set(TF=False); assert not {"BUSA", "BUSB"} & h.nodes and not {"KSA", "KSCA"} & h.on


def test_one_flat_half_sheds_its_own_loads_while_the_other_runs():
    h = W.House().start().set(AD__A=False, WARMT=True); assert not h.run & {"STRIPSA", "WARMA", "FILLA"} and {"STRIPSB", "SOLARA"} <= h.run and "BUSB" in h.nodes


def test_moving_day_is_silent_but_for_real_danger():
    """Leaving: red switch off, straps off, truck plug in, red switch on, start outside. Then each real danger still sounds."""
    h = W.House().start().set(RED=False, DROP=False, AIR=False, AD=False, AC=False, VEQ=False); quiet = lambda: not W.SIRENS & h.run
    assert quiet(); h.set(STRAP=False); assert quiet(); h.set(PARK=False, WIND=False, BEDC=False); assert quiet(); h.set(RED=True); assert quiet()
    start_like_a_person(h, "OUTS").set(VEQ=True).set(AD=True, AC=True, DROP=True).set(TF=False); assert quiet() and {"BUSA", "BUSB"} <= h.nodes and not h.run & W.UNITS
    for n in ("BG", "WET", "H53", "WHEEL", "RGR", "DROP"): assert W.SIRENS <= h.copy().set(**{n: False}).run, n


def test_sleepers_are_never_muted_by_a_switch():
    h = W.House().start().night().set(RED=False, DROP=False, AD=False, AC=False); assert W.SIRENS <= h.run
    for n in ("AIR", "STRAP", "WIND"): assert W.SIRENS <= W.House().start().night().set(PARK=False, **{n: False}).run, n


def test_dark_uv_lamp_stops_the_pump(): assert "WATERPUMP" not in W.House().start().set(UVOK=False).run


@pytest.mark.parametrize("danger", ["WET", "H53", "WHEEL", "BG"])
def test_no_start_while_the_battery_is_in_danger(danger):
    h = start_like_a_person(W.House().start().set(AD=False, AC=False).set(**{danger: False})).set(VEQ=True, AD=True, AC=True).set(TF=False); assert not {"BUSA", "BUSB"} & h.nodes


@pytest.mark.parametrize("first", ["RGR", "RGG"])
def test_gas_fans_run_in_a_refrigerant_leak_until_another_alarm(first):
    """Climate rule: refrigerant alone never stops the gas fans; smoke, battery gas, unknown gas (same contact) and CO stop every fan and both units."""
    for other in ("SM", "BG", "CO"):
        h = W.House().start().set(**{first: False}); assert "GASFANS" in h.run and not h.run & (W.UNITS | W.UNDER | {"XVIN"})
        h.set(**{other: False}); assert not h.run & (W.AIR | W.UNITS | {"GASFANS"})


def test_pump_lamp_and_dosing_machine_hang_on_the_same_two_relays():
    for n in W.UNDER: l, = [l for l in W.LINES if "=" + n in l["to"]]; assert {"KSPK1", "KSPK2"} <= set(l["live"]), n
    assert W.UNDER <= W.House().start().run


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
    """6.3 + (0.1655 - 0.110) x 14 / 0.92 = 7.14 kWh against 11.8 x (0.72 - 0.10) = 7.32."""
    assert D.BED_NEED == pytest.approx(7.14, abs=.02) and D.bed_has(.9) == pytest.approx(7.32, abs=.02) and D.BED_NEED < D.bed_has(.9)


def test_outside_start_only_for_the_road():
    """Red switch off, on again: the button outside starts the refrigerator and garden pumps only with the truck plug out of its parking socket, and nothing that is for living."""
    def again(park, **k): h = W.House(**k).start().set(PARK=park).set(RED=False).set(RED=True, TW=True); return h.set(OUTS=True).set(OUTS=False).set(TW=False)
    assert not W.HALVES & {f"node:{n}" for n in again(True).nodes}
    h = again(False); assert W.HALVES <= {f"node:{n}" for n in h.nodes} and "GARDENPUMPS" in h.run and not h.run & (W.UNITS | W.HEAT | W.LAMPS | W.AIR | {"DOSING", "WATERPUMP"})
    h = W.House().start().set(PARK=False).set(OUTS=True, TW=True).set(RED=False).set(RED=True); assert "BUSA" not in h.nodes and "BUSB" not in h.nodes      # held down: nothing
