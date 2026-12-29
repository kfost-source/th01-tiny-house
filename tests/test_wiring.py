# SPDX-License-Identifier: GPL-3.0-or-later
"""Wiring sheets E1 to E10 and the 72-hour hand sum: does the plan do what the report says?"""
import json, re, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/power"))
import lock_walk as K, roof_edge as E, size as S, three_days as D, wiring as W  # noqa: E402

ONE_ROW = ["Can of the dosing machine at 9 L", "The same can at 13 L", "Leak tray under the dosing machine wet", "Trough under the drain coupling wet", "A plug at the can pulled for the daily emptying", "The same can taken out"]      # one relay each, on purpose: a spill, tried once a month (wiring-post-and-relays.md, section 5)
DANGER = [n for n in W.CASES if n not in ["Lamp switch at the bed", "Doorway fan, OFF pressed"] + ONE_ROW]
OUT = ROOT / "electronics/power/wiring"


@pytest.fixture(scope="module")
def faults(): return W.try_all()


def test_every_event_works_with_all_parts_well(faults): assert not [n for n, r in faults.items() if r["plain"]]
def test_spill_at_the_dosing_machine_waits_only_for_named_faults(faults):
    for n in ONE_ROW: r = faults[n]; assert {str(c[0] if isinstance(c, tuple) else c) for c in r["cut"]} <= {"337"} and set(r["stuck"]) <= {"KCAN", "KDP"} and {k[1].strip("/").split(".")[0] for k in r["weld"]} <= {"KCAN", "CAN9", "CAN13", "DTAPE", "DTROF", "CANIN", "DPLG", "KDP"}, n
def test_no_single_fault_keeps_a_danger_running(faults): assert not {n: r for n, r in faults.items() if n in DANGER and (r["cut"] or r["weld"] or r["stuck"])}


def test_the_fault_search_can_find_something():
    """Broken on purpose: with every contact of the smoke relays stuck the fans go on."""
    assert "EXCHANGER" in W.case("Smoke", stuck=["KSM1", "KSM2"]); assert "XV101+XV102" in W.case("On the road", stuck=["KRD1", "KRD2"])
    assert "node:BUSA" in W.case("Main switch off", stuck=["KSA", "KSCA"]) and "node:BUSA" not in W.case("Main switch off", stuck=["KSA"])      # the filling converter feeds the bus


HOT = {"28 with cooling lost": dict(RCC=False, RH28=False), "28 at the bed alone": dict(RCC=False, RH28=False), "30 with cooling": dict(RH28=False, RH30=False), "30 without": dict(RCC=False, RH28=False, RH30=False)}


def test_a_hot_room_says_leave_now():
    """SAF-21 and SAF-44, DEC-090: 28 °C without cooling and 30 °C always; 28 °C with cooling is the board's warning tone."""
    warm = W.House().start().set(RH28=False); assert not W.SIRENS & warm.run and "ROOMSCOOL1" in warm.run and "ROOMSUNDER281" not in warm.run
    assert not W.SIRENS & W.House().start().set(RCC=False).run, "cooling lost in cool rooms"
    for e in HOT.values(): h = W.House().start().set(**e); assert W.SIRENS <= h.run and not {"ROOMSCOOL1", "ROOMSCOOL2"} & h.run
    dark = W.House().start(); dark.live -= {"L48A", "L48B", "POST"}; dark.settle(); assert "ROOMUNIT" not in dark.run and "ROOMSCOOL1" in dark.run; dark.set(RH28=False, RCC=False); assert "ROOMSCOOL1" not in dark.run and W.SIRENS <= dark.run      # house without any power, alarm batteries alone
    cold = dict(OUT10=True); assert not W.SIRENS & W.House().start().set(**cold).set(**HOT["28 with cooling lost"]).run and W.SIRENS <= W.House().start().set(**cold).set(**HOT["30 with cooling"]).run      # nobody is sent into the frost at 28


def test_cooking_on_a_warm_day_waits_for_thirty():
    h = W.running().ask_hob(); assert "HOB" in h.run; h.set(RCC=False, RH28=False); assert not W.SIRENS & h.run and W.SIRENS <= h.copy().set(RH30=False).run
    h.hold = {"KCL1", "KCL2"}; h.end_hob(); assert not W.SIRENS & h.run; h.hold = set(); assert W.SIRENS <= h.settle(range(len(W.LINES))).run      # pause over, 8 minutes over, coil still warm


def test_every_input_has_one_name_once():
    """R30 once named a solar sensor and a room thermostat; the second silently replaced the first."""
    names = re.findall(r"^  (\w+): \"", (ROOT / "electronics/power/wiring.yaml").read_text(encoding="utf-8").split("\nsheets:")[0], re.M); assert len(names) > 100 and len(names) == len(set(names)), {n for n in names if names.count(n) > 1}


@pytest.mark.parametrize("b", ["1", "2"])
def test_one_board_alone_calls_and_nobody_hears_stay_inside_too(b):
    for e in ({f"RH30__{b}": False}, {f"RH28__{b}": False, f"RCC__{b}": False}): assert W.SIRENS <= W.House().start().set(**e).run
    h = W.House().start().set(FV=False); assert W.STAY <= h.run and not W.SIRENS & h.run and "FRAMEWELL1" not in h.run
    assert W.STAY <= h.copy().set(RH28=False, RCC=False).run; h.set(**{f"RH30__{b}": False}); assert W.SIRENS <= h.run and not W.STAY & h.run


def test_an_hour_to_cool_a_house_after_the_road():
    h = W.House().start().set(PARK=False).set(**HOT["30 without"]); h.hold = {"KRH1", "KRH2"}; h.set(PARK=True); assert not W.SIRENS & h.run and W.SIRENS <= h.copy().set(NLslp=True).run
    h.hold = set(); assert W.SIRENS <= h.settle(range(len(W.LINES))).run


def test_rooms_heat_rests_on_the_road():
    h = W.House().start().set(PARK=False, NLday=True).set(**HOT["30 without"]); assert not W.SIRENS & h.run


@pytest.mark.parametrize("what", [k for k in HOT if "bed" not in k])
def test_one_fault_leaves_the_call_to_leave_a_hot_house(what):
    """Left: a whole kind of thermostat wrong in all its boxes; the frame watch at 28 °C, where 30 °C speaks through it."""
    silent = {f"{k} {n}" for k, n, f in W.single_faults() if not W.SIRENS & W.House().start().night().fault(**f).set(**HOT[what]).run}
    assert silent == {"28 with cooling lost": {"cut 8051", "cut 8052", "frozen RH28", "frozen RCC"}, "30 with cooling": {"frozen RH30"}, "30 without": set()}[what] , silent


def test_a_live_frame_keeps_nobody_in_at_thirty():
    h = W.House().start().set(FV=False); assert W.STAY <= h.run; h.set(**HOT["30 without"]); assert W.SIRENS <= h.run and not W.STAY & h.run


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


def after_the_pause(h): h.hold = set(); return h.settle(range(len(W.LINES)))


def test_hob_and_climate_units_never_together():
    h = W.House().start(); assert W.UNITS <= h.run and "HOB" not in h.run
    h.ask_hob(); assert "HOB" in h.run and not W.UNITS & h.run
    h.hold = {"KPT1", "KPT2"}; h.end_hob(); assert not W.UNITS & h.run and "HOB" not in h.run; assert W.UNITS <= after_the_pause(h).run      # 20 minutes, one timer for each unit
    assert "HOB" not in W.House().start().set(GFR__1=False).ask_hob().run


def test_one_board_alone_sounds_both_sirens(): assert W.SIRENS <= W.House(stuck=["KO11", "KO12", "KL1D", "KC1"]).start().set(BG=False).run


def test_gas_fans_outlive_the_house_supply(): assert W.GASFANS <= W.House().start().set(RED=False).run and not W.GASFANS & W.House().start().set(SM=False).run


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
    """The maker's box closes only at BOX, minutes after the button was let go."""
    h.set(RUNS=False, AD=False, AC=False, DROP=False, VEQ=False, TW=True, TF=True, TQ=True, TB=True); h.set(**{button: True}).set(**{button: False}).set(TW=False); return h


@pytest.mark.parametrize("comes, lives", [(dict(RUNS=True, AD=True, AC=True, DROP=True), True), (dict(RUNS=True, AC=True, DROP=True), True), (dict(AD=True, AC=True, DROP=True), False), ({}, False)])
def test_start_waits_for_the_box(comes, lives):
    """The first drawing held the half in by AD alone: with a real box no start would ever have stuck."""
    h = start_like_a_person(W.House().unlock()); assert {"FILLA", "FILLB"} <= h.run and "K1A" not in h.on and not h.run & (W.UNITS | {"FULLA"})
    h.set(BOXB=True); assert "BOXKEYA" not in h.run; h.set(BOXB=False)      # pressed too early: nothing
    h.set(VEQ=True); assert "FULLA" in h.run and "INVA" not in h.nodes and "V24A" not in h.nodes      # nothing drains the row before the box runs
    h.set(BOXB=True).set(**comes).set(BOXB=False).set(TB=False, TF=False); assert ("BUSA" in h.nodes) == lives


def test_flat_half_stays_connected_for_charging_only():
    h = W.House().start().set(AD=False, WARMT=True); assert {"SOLARA", "SHOREA"} <= h.run and "WARMA" not in h.run and "V24A" not in h.nodes
    h = W.House(primary=set(W.C["primary"]) - {"POST"}).start().set(AD=False); assert "BUSA" in h.nodes and "INVA" not in h.nodes and "SOLARA" in h.run


def test_after_a_box_fault_only_the_key_and_a_person_restart():
    h = W.House().start().set(RUNS=False, AD=False, AC=False); assert not {"BUSA", "BUSB"} & h.nodes
    h.set(RUNS=True, AD=True, AC=True); assert not {"BUSA", "BUSB"} & h.nodes
    h.set(BOXB=True); assert "BOXKEYA" not in h.run and not {"BUSA", "BUSB"} & h.nodes      # the box's own button alone, also a stuck one, brings nothing back
    assert not W.press(h.set(BOXB=False)) and {"LOCKEDA", "LOCKEDB"} <= h.run
    assert starts(h.unlock()) and {"BUSA", "BUSB"} <= h.nodes and not {"LOCKEDA", "LOCKEDB"} & h.run


def test_welded_box_contactor():
    """Reader's case: both proofs held closed. The box takes back both 'allowed': our own cut-off opens and START stays dead."""
    h = W.running().set(AD=False, AC=False); assert h.x["RUNS.A1"] and not {"K1A", "KSA", "KSCA"} & h.on and "LOCKEDA" in h.run
    h.set(MAIN=False).set(MAIN=True).set(KEY=True).set(KEY=False).set(START=True); assert not {"KSA", "KSCA"} & h.on


def test_a_box_that_closes_and_trips_at_once_is_caught():
    """Reader's case: closed for a tenth of a second. Only the stretched proofs see it; without them the walk finds the way past."""
    f = ("welds", (("127A", "/KRXA1"), ("128A", "/KRXA2"))); assert K.Walk(fault=f).way_from_rest() is not None


def test_keys_are_apart_and_a_lost_good_record_shows():
    """Reader's cases: one turn frees one half; heat that came and went lights LOCKED while the half still runs."""
    h = W.House().start().set(RUNS=False, AD=False, AC=False, DROP=False).set(MAIN=False).set(KEY__A=True).set(KEY__A=False); assert {"KPMA1", "KPMA2"} <= h.on and not {"KPMB1", "KPMB2"} & h.on
    h = W.House().start(); assert "LOCKEDA" not in h.run; h.set(H45__A=False).set(H45__A=True); assert "BUSA" in h.nodes and "LOCKEDA" in h.run


def test_stuck_cut_off_contact_leaves_the_empty_row_dark():
    """Reader's case: KR1 stuck in. FULL and BOX wait for the voltage as well."""
    h = W.House().unlock().fault(stuck=["KR1A"]); start_like_a_person(h); h.set(BOXB=True); assert not {"FULLA", "BOXKEYA"} & h.run


def test_box_that_says_yes_too_early_gets_no_charge_and_lets_go():
    """Reader's case: the box runs before our own cut-off is in. No charger may push into a bus without its battery, and the half may not stay half on."""
    h = W.House().unlock().set(VEQ=False, RUNS=True, AD=True, AC=True, TW=True).set(START=True).set(START=False).set(TW=False); assert not h.run & W.CHARGE and "V24A" not in h.nodes
    h.set(TF=False); assert not {"BUSA", "BUSB"} & h.nodes and not {"KSA", "KSCA"} & h.on


def test_one_flat_half_sheds_its_own_loads_while_the_other_runs():
    h = W.House().start().set(AD__A=False, WARMT=True); assert not h.run & {"STRIPSA", "WARMA", "FILLA"} and {"STRIPSB", "SOLARA"} <= h.run and "BUSB" in h.nodes


def test_moving_day_is_silent_but_for_real_danger():
    """Leaving: red switch off, straps off, truck plug in, red switch on, start outside. Then each real danger still sounds."""
    h = W.House().start().off("RED").set(DROP=False, AIR=False, VEQ=False); quiet = lambda: not W.SIRENS & h.run
    assert quiet(); h.set(STRAP=False); assert quiet(); h.set(PARK=False, WIND=False, BEDC=False); assert quiet(); h.set(RED=True); assert quiet()
    start_like_a_person(h, "OUTS").set(VEQ=True).set(BOXO=True).set(RUNS=True, AD=True, AC=True, DROP=True).set(BOXO=False, TF=False); assert quiet() and {"BUSA", "BUSB"} <= h.nodes and not h.run & W.UNITS
    for n in ("BG", "WET", "H53", "WHEEL", "RGR", "DROP"): assert W.SIRENS <= h.copy().set(**{n: False}).run, n


def test_sleepers_are_never_muted_by_a_switch():
    h = W.House().start().night().set(RED=False, DROP=False, RUNS=False, AD=False, AC=False); assert W.SIRENS <= h.run
    for n in ("AIR", "STRAP", "WIND"): assert W.SIRENS <= W.House().start().night().set(PARK=False, **{n: False}).run, n


def owner_off_and_on(h, s="MAIN"): return h.off(s).set(DROP=False).set(**{s: True})
def starts(h): return W.press(h) and W.runs(h)


@pytest.fixture(scope="module")
def lock(): return W.try_lock()


def test_no_single_fault_lets_an_owner_start_after_heat_or_gas(lock): assert not {n: r for n, r in lock.items() if r["plain"] or r["cut"] or r["weld"] or r["stuck"] or r["frozen"]}


def test_the_lock_search_can_find_something():
    """Broken on purpose: both relays of a permit stuck in, or both battery probes blind."""
    assert W.press(owner_off_and_on(W.House().start()))      # an ordinary start counts as 'came back'
    assert W.lock_fault(dict(stuck=["KPMA1", "KPMA2"]))["Battery gas"] and W.lock_fault(dict(frozen=[c for c in W.PLAIN if c.startswith("H53.")]))["Battery at 53 °C"]


def test_lock_leaves_the_owner_the_harmless_starts():
    """After our own OFF, by either switch, after an unfinished filling, or when nobody pressed BOX in time; after a flat battery. Frost with an empty battery keeps the half connected; switched off in that state it asks for the key."""
    for s in ("MAIN", "RED"): assert starts(owner_off_and_on(W.House().start(), s)), s
    for full in (False, True): h = start_like_a_person(owner_off_and_on(W.House().start())).set(VEQ=full).set(TF=False); assert not {"BUSA", "BUSB"} & h.nodes and starts(h)
    h = W.House().start().set(AD=False); assert "LOCKEDA" not in h.run and starts(owner_off_and_on(h))
    h = W.House().start().set(W6H1=False, W6H2=False, COLD1=False, COLD2=False).set(AC=False).set(AD=False); assert {"BUSA", "BUSB"} <= h.nodes and not {"LOCKEDA", "SIREN1"} & h.run
    assert not W.runs(h) and "SOLARA" not in h.run and "SOLARA" in h.set(AC=True).set(W6H1=True, W6H2=True, COLD1=True, COLD2=True).run
    h = W.House().start().set(W6H1=False, W6H2=False).set(AC=False, AD=False); assert "BUSA" in h.nodes and not W.press(owner_off_and_on(h))
    h = W.House().start().set(W6H1=False, W6H2=False).set(RUNS=False, AC=False, AD=False, DROP=False); assert {"LOCKEDA", "LOCKEDB"} <= h.run      # a real drop-out in frost


def test_box_button_is_dead_while_locked():
    """Reader's case: the half trips inside the ten minutes of the fill window; before, BOX alone brought it back."""
    h = owner_off_and_on(W.House().start()); start_like_a_person(h).set(VEQ=True, DROP=True).set(BOXB=True); assert "BOXKEYA" in h.run; h.set(RUNS=True, AD=True, AC=True).set(BOXB=False); assert W.runs(h) and h.x["TF.A1"]
    h.set(RUNS=False, AD=False, AC=False, DROP=False); assert not {"KSA", "KSCA", "K1A"} & h.on and "LOCKEDA" in h.run; assert "BOXKEYA" not in h.set(BOXB=True).run


def test_frost_heater_needs_air():
    h = W.House().start().set(ASK__CK1=False); assert "PREHEATER" in h.run
    for k in (dict(AIRX=False), dict(HBS=True), dict(CODE=False)): g = h.copy().set(ASK__WH=False).set(**k).set(OUT3=False); assert not {"PREHEATER", "EXCFAST"} & g.run, k


@pytest.mark.parametrize("dead", ["BG__1", "BG__2", "H53__A3", "H45__B4", "HOT75__A4", "WET__3", "WHEEL__1"])
def test_a_dead_sensor_locks(dead): assert not W.press(owner_off_and_on(W.House().start().set(**{dead: False})))


def test_lock_and_power_loss():
    """Holds after a blackout and with either alarm board dead; a blackout alone locks too, one dead alarm battery alone does not."""
    for gone in ({"ALM1"}, {"ALM2"}, {"ALM1", "ALM2"}):
        h = W.House(primary=set(W.C["primary"]) - gone).start(); assert starts(owner_off_and_on(h.copy())); assert not W.press(owner_off_and_on(h.set(BG=False).set(BG=True)))
    h = owner_off_and_on(W.House().start()); live, h.live = h.live, set(); h.settle(); h.live = live; assert not W.press(h.settle())


def test_danger_while_switched_off_locks_too(): assert not W.press(W.House().start().off().set(DROP=False).set(H53__A=False).set(H53__A=True).set(MAIN=True))


def test_key_counts_once_and_only_from_rest():
    """KAK in place of a timer: one turn, one permit. Quiet when the power comes back, also with the key left turned."""
    h = W.House().start().set(KEY=True).set(BG=False).set(BG=True); assert not W.press(owner_off_and_on(h))      # left turned
    h = W.House().start().set(BG=False); h.off().set(DROP=False).set(KEY=True); h.set(KEY=False).set(BG=True, MAIN=True); assert not W.press(h)      # gas still there
    h = W.House().start().off().set(KEY=True).set(BG=False); h.set(BG=True); live, h.live = h.live, set(); h.settle(); h.live = live; h.settle(); assert not {"KPMA1", "KPMA2"} & h.on; assert not W.press(h.set(MAIN=True))      # power back, key turned
    assert not {"KPMA1", "KPMA2"} & h.set(KEY=False).on; assert {"KPMA1", "KPMA2"} <= h.set(MAIN=False).set(KEY=True).on


# ---------------------------------------------------------------- every order of switching (lock_walk.py, DEC-063)
WALKS = [(d, False) for d in K.DANGERS] + [("H45.A", True)]


@pytest.mark.parametrize("danger,outside", WALKS)
def test_no_order_of_switching_gets_past_the_lock(danger, outside):
    """All parts well: owner, professional, box, danger, timers and both supplies in every order."""
    states, way, w = K.well(None, danger, outside); assert way is None and len(states) > 30_000
    for s in ("~run", "~danger", "~owed"): assert (states & K.U(w.bits(s)) != 0).any(), s      # the walk really gets there
    for s in ("V12G1", "V12G2"): assert (states & K.U(w.bits(s)) == 0).any(), s


def test_no_single_fault_between_gas_sensor_and_lock_gets_past():
    """A part of the full walk, which takes a quarter of an hour: lock_walk.py."""
    F = K.faults(None, "BG"); _, R = K.walk_faults(None, "BG", only=F); assert len(R) == len(F) > 25 and not {f: way for f, way in R.items() if way}


def test_the_full_walk_is_on_file_and_belongs_to_this_circuit():
    t = (OUT / "lock-walk.md").read_text(encoding="utf-8"); assert K.mark() in t, "circuit or walk changed: run lock_walk.py"
    rows = [l for l in t.splitlines() if l.startswith("| ") and "| none |" in l]; assert len(rows) == len(WALKS) and all(l.count("none") == 2 for l in rows) and f"| none | {len(K.faults())} |" in rows[0]


BOTH_WAYS = {("113A", "114A"): ["KPMA1 KPMA2", "KBOA1 KBOA2", "KRNA1 KRNA2"], ("124A", "125A"): ["KBS1 KBS2", "/KBOA1 /KBOA2", "KEY.A1 KEY.A2", "KAKA1 KAKA2", "/KSA /KSCA", "KWLA1 KWLA2", "/MAIN.PA1 /MAIN.PA2", "/RED.PA1 /RED.PA2", "KRNA1 KRNA2", "KPMA1 KPMA2"],
             ("127A", "128A"): ["KBS1 KBS2", "KPMA1 KPMA2", "TB.A1 TB.A2", "/KRXA1 /KRXA2"], ("129A", "130A"): ["/KEY.A3 /KEY.A4", "KAKA1 KAKA2", "KBS1 KBS2", "/KSA /KSCA"], ("131A", "132A"): ["KBS1 KBS2", "KPMA1 KPMA2", "KWLA1 KWLA2"],
             ("440", "441"): ["H45.A3 H45.A4", "H53.A3 H53.A4", "HOT75.A3 HOT75.A4", "H45.B3 H45.B4", "H53.B3 H53.B4", "HOT75.B3 HOT75.B4", "KBG1 KBG2", "WET.3 WET.4", "KFO1 KFO2"]}


@pytest.mark.parametrize("lines,pair", [(k, p) for k, v in BOTH_WAYS.items() for p in v])
def test_the_walk_notices_when_one_contact_is_missing_in_both_ways(lines, pair):
    """Every contact the lock stands on, bridged in way 1 and way 2 at once: the walk has to find a way past."""
    a, b = pair.split(); n = a.partition(".")[0]; d = {"KBG1": "BG", "WET": "WET", "KFO1": "WHEEL"}.get(n, a[:-1] if n in ("H45", "H53", "HOT75") else "H45.A")
    assert K.Walk(None, d, fault=("welds", ((lines[0], a), (lines[1], b)))).way_from_rest() is not None


def test_two_blind_proofs_open_it_and_block_the_next_start():
    """RUNS carries the lock. Both proofs stuck while the half runs: a way past. Stuck from before: START is dead."""
    f = ("welds", (("133A", "RUNS.A1"), ("134A", "RUNS.A2"))); assert K.one((None, "H45.A", False, False, f))[1] is not None and K.Walk(fault=f).way_from_rest() is None


def test_red_and_main_switch_stand_in_the_same_rows():
    """Why the walk with faults needs one of them only."""
    def tidy(row): return [tidy(e) if isinstance(e, list) else e for e in row]
    text = lambda a: sorted(str(l["row"]).count(a) for l in W.LINES if l["n"] in (101, 102, 124, 125)); assert text("'RED.") == text("'MAIN.") and text("'/RED.") == text("'/MAIN.")
    F = [("weld", ("101A", "RED.A1")), ("weld", ("102A", "RED.A2")), ("weld", ("124A", "/RED.PA1")), ("weld", ("125A", "/RED.PA2")), ("frozen", "RED")]; assert not any(K.walk_faults(red=True, only=F)[1].values())


@pytest.mark.parametrize("option,holds", [("older", False), ("latch", False), ("allowed-contacts", False), ("key-each-time", True)])
def test_the_walk_finds_the_holes_of_other_locks(option, holds): assert (K.well(option)[1] is None) == holds


def test_owner_needs_no_key_after_the_own_off():
    """Along one chain in the walk itself: key once, run, main switch off and on, run again, and so on."""
    w = K.Walk(); s = w.rest()
    def go(s, *names):
        for n in names:
            (_, ok, on, off), = [m for m in w.moves(s) if m[0] == n]; assert ok[0], n; s = w.settle(s & ~off | on)[0]; assert len(s) == 1
        return s
    s = go(s, "KEY turned", "KEY released", "MAIN on")
    for _ in range(3): s = go(s, "START pressed", "START released", "row filled", "BOX pressed", "BOX CLOSES", "box allows giving", "BOX released", "MAIN off", "0.5 s over, the box is told to open", "1.5 s over, our own cut-off opens", "a third of a second over, way 1", "a third of a second over, way 2", "row drained", "MAIN on")
    assert not w.past(s)[0]


@pytest.mark.parametrize("fan", ["GFR__1", "GFR__2", "GFR__3", "GFR__4", "GFG__1", "GFG__2", "GFG__3"])
def test_each_gas_fan_alone_stops_the_compressors_and_wakes_sleepers(fan):
    h = W.House().start().set(**{fan: False}); assert not h.run & (W.UNITS | W.LAMPS | W.HEAT | W.UNDER) and W.GASFANS <= h.run
    assert W.SIRENS <= W.House().start().night().set(**{fan: False}).run


ALARM_WIRES = {"402", "403", "408", "409", "410", "411", "427", "428", "429", "430", "432", "433", "8091", "8092"}


def test_fans_on_two_supplies():
    """A broken supply wire leaves fans at both units. A broken wire in the smoke and gas chain counts as that alarm and stops all seven, as smoke has to: these 14."""
    for l in W.LINES:
        off = W.GASFANS - W.running().fault(cut=[l["key"]]).run; alarm = l["key"] in ALARM_WIRES; assert (off == W.GASFANS) == alarm, l["key"]
        if l["key"] in ("435", "445", "446", "447", "448", "449", "450", "451", "452"): assert 1 <= len(off) <= 4 and any("GASFANR" + n not in off for n in "1234") and any("GASFANG" + n not in off for n in "123"), l["key"]
    for gone in ({"GFB"}, {"L48A", "L48B", "POST"}): h = W.running(); h.live -= gone; h.live |= {"ALM1", "ALM2"}; assert W.GASFANS <= h.settle().run, gone


def test_drying_by_flap_and_exchanger():
    h = W.House().start(); assert {"GARDENFLAP", "EXCFAST", "EXCHANGER"} <= h.copy().set(ASK__WH=False).run
    dry = h.set(ASK__WH=False, ASK__CK1=False); assert "EXCFAST" not in dry.copy().set(OUT3=False, CODE=False).run and "EXCFAST" in dry.copy().set(OUT3=False).run      # frost: only with the frost heater's post, the flap stays free
    assert {"GARDENFLAP", "GARDENFAN"} <= dry.copy().set(OUT3=False, CODE=False).run
    for n in ("RGR", "SM", "CO", "BG"): assert not {"GARDENFLAP", "EXCFAST", "GARDENFAN"} & dry.copy().set(**{n: False}).run, n
    assert "PREHEATER" not in dry.copy().ask_hob().run


def test_garden_flap_and_fan_stop_together():
    """One cut stops the fan and shuts the flap; the fan waits for both leaves; the lamp needs both seats; both pumps with brushes or without stop at the 3% warning."""
    assert not {"GARDENFLAP", "GARDENFAN"} & W.House(cut=["436"]).start().run
    for leaf in ("FLO__1", "FLO__2"): h = W.House().start().set(**{leaf: False}); assert "GARDENFAN" not in h.run and "GARDENFLAP" in h.run
    h = W.House().start(); assert "FLAPSHUT" not in h.run and "FLAPSHUT" not in h.copy().set(FLS__1=True).run and "FLAPSHUT" in h.set(FLS=True).run
    assert "FLUSHPUMP" in W.running().run and not {"FLUSHPUMP"} & W.running().set(OUT3=False, RGG=False).run


REST = {"both units on": ({}, ["543", "545"]), "garden unit at rest": ({"ASK__GU1": False}, ["544", "545"]), "rooms unit at rest": ({"T5": False}, ["542", "543", "545"])}


@pytest.mark.parametrize("state", REST)
def test_lower_tray_is_warm_whenever_either_unit_runs(state):
    """Both units' water runs through it. Only its own lines can leave it cold beside a running unit, and then board 1 knows that it is due; a wet tray (its 5 mA switch out) leaves the heating."""
    how, cuts = REST[state]; cold = []
    for k, n, f in W.single_faults():
        h = W.running().set(OUT10=True, **how).fault(**f)
        if h.run & W.UNITS and "TRAYLOW" not in h.run: cold.append((k, n)); assert "TRAYLOWDUE" in h.run, (k, n)
        assert "GARDENUNIT" not in h.run or "TRAYUP" in h.run or (k, n) == ("cut", "546"), (k, n)
    assert cold == [("cut", n) for n in cuts] + ([("stuck", "KYR")] if state == "garden unit at rest" else [])


def test_warm_trays_follow_the_units():
    for n in ("542", "543", "544", "545", "546"): assert W.UNITS <= W.running().fault(cut=[n]).run, n
    h = W.running().set(OUT10=True); assert "TRAYLOW" in h.copy().fault(cut=["111A"]).run and "TRAYUP" not in h.copy().set(ASK__GU1=False).run
    post = W.House(primary=set(W.C["primary"]) - {"L48A", "L48B"}).start().set(COVA=False).set(COVD=True); assert {"ROOMUNIT", "TRAYLOW"} <= post.run
    for e in ("SM", "CO", "RGR", "BG", "PARK", "WHEEL"): assert not W.TRAYS & h.copy().set(**{e: False}).run, e
    assert not W.TRAYS & W.running().set(TYL=False, TYU=False).run


def test_cold_tray_alarm_is_silent_while_a_tray_rests():
    """Found by the reader: one loop for both trays chirped all night beside a resting garden unit, and a dead lower tray added nothing."""
    h = W.running().set(OUT10=True); call = lambda g: {t for t in ("LOW", "UP") if f"TRAY{t}DUE" in g.run and f"TRAY{t}WELL" not in g.run}
    assert not call(h) and not call(h.copy().set(ASK__GU1=False).set(YTU=False)) and not call(h.copy().ask_hob().set(YTU=False, YTL=False)) and not call(W.House(primary=set(W.C["primary"]) - {"POST"}).start().fault(cut=["111A"]).set(ASK__GU1=False).set(YTU=False, YTL=False))
    assert call(h.copy().set(YTU=False)) == {"UP"} and call(h.copy().set(ASK__GU1=False).set(YTU=False, YWL=False)) == {"LOW"}


def test_each_dirty_tank_has_two_mats_that_share_nothing():
    """The six wires left belong to the battery gas watch: they switch both halves off, as gas does."""
    for k, n, f in W.single_faults():
        r = W.running().fault(**f).run; assert (k, n) in {("cut", x) for x in ("402", "403", "404", "405", "427", "428")} or r & {"REARMATA", "REARMATB"} and r & {"FRONTMATA", "FRONTMATB"}, (k, n)
    assert W.MATS <= W.running().run and not W.MATS & W.running().set(BG=False).run and not {"REARMATA", "REARMATB"} & W.running().set(TKR=False).run
    flat = W.running().set(AD=False); assert W.MATS <= flat.run and "INVA" in flat.nodes      # flat halves on a 30 A post: charging allowed, giving refused
    off = W.House(primary=set(W.C["primary"]) - {"POST"}).start().set(AD=False); assert not W.MATS & off.run      # flat and no post: a mat may not empty it further
    dead = W.House(primary=set(W.C["primary"]) - {"L48A", "L48B"}).start(); assert "TANKSWARM" in dead.run and "TANKSWARM" not in dead.set(TKC__1=False).run


def test_an_alarm_ends_the_hob_request_with_every_single_fault():
    """The contact of line 530 or relay KHD may stick: requests 1 and 2 read alarm and night switch themselves. Left are a welded main contact of the hob and a dead sensor, which never gave the alarm."""
    left = set()
    for k, n, f in W.single_faults():
        for ev in ("SM", "RGR", "HOBA", "NLday", "WHEEL"):
            for late in (False, True):
                h = W.running(); h.ask_hob().fault(**f) if late else h.fault(**f).ask_hob(); h.set(**{ev: False}).set(**{ev: True}).set(ARST=True).set(ARST=False)
                if "HOB" in h.run: left.add((k, n))
    assert left <= {("weld", ("520", "KHOB")), ("frozen", "NLday"), ("frozen", "RGR")}


def test_wires_the_program_asked_for():
    h = W.running(); assert "XVIN" in h.run and "XVIN" not in h.copy().set(ASK__FILL=False).run and "OUT_GARDEN_REMOTE" in h.run
    assert "IN_GARDEN_FAN" in h.run and not {"IN_SEEN_CLM", "IN_SEEN_GDN", "IN_GARDEN_COOLS"} & h.run and {"IN_SEEN_CLM", "IN_SEEN_GDN", "IN_GARDEN_COOLS"} <= h.copy().set(SEEN=True, GCC=True).run and "IN_GARDEN_FAN" not in h.set(GFT__2=False).run


def test_frost_sums_follow_their_studies():
    import importlib.util
    s = importlib.util.spec_from_file_location("melt", ROOT / "sim/moisture/meltwater.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    assert D.TRAYS_W_K == pytest.approx((2 * m.tray_w(-10) + 2.1) / 12, abs=.2); r = json.loads((ROOT / "water/plumbing/freeze.json").read_text(encoding="utf-8"))["tanks"]
    assert D.TANKS_W_K == pytest.approx(sum(v["w_per_k"] for k, v in r.items() if "-20 C, 30 mm, 100%" in k), abs=.15)


@pytest.fixture(scope="module")
def drains(): return W.try_drains()


def test_full_drain_stops_one_unit_in_warmth_and_none_in_the_cold():
    """The plumbing page's table. Cold first or drain first, one thermostat is enough, and nothing about the house's own warmth is asked."""
    for name, (event, rest) in W.DRAINS.items():
        assert W.UNITS - W.running().set(**event).run == rest, name
        for one in ("OUT10__1", "OUT10__2"): assert W.UNITS <= W.running().set(**event).set(**{one: True}).run and W.UNITS <= W.running().set(**{one: True}).set(**event).run


def test_in_the_cold_no_part_of_the_drain_stop_can_take_a_unit():
    """Against the healthy house, unlike the search above: every wire, relay and thermostat of the stop dead, drains full or free."""
    for event in ({}, dict(LVR=False, LVG=False, LR90=False)):
        for f in ("524", "525", "526", "527"): assert W.UNITS <= W.running().fault(cut=[f]).set(OUT10=True, **event).run, f
        assert W.UNITS <= W.running().fault(cut=["524", "525", "526"]).set(OUT10=True, **event).run


def test_no_single_fault_lets_a_drain_take_heating_or_the_other_unit(drains):
    for (kind, what, _), got in drains:
        for name, r in got.items(): assert not r["less"] and not r["other"], (kind, what, name)


def test_the_drain_search_can_find_something():
    assert "ROOMUNIT" not in W.running().fault(frozen=["OUT10.1", "OUT10.2"]).set(LVR=False).set(OUT10=True).run and "ROOMUNIT" in W.running().fault(stuck=["KDRR"]).set(LVR=False).run


def test_units_come_back_by_themselves():
    """Warm and cold: after the drain is free, and after a blink of the 24 V bar or of the whole 12 V side."""
    for event, unit in (("LVR", "ROOMUNIT"), ("LVG", "GARDENUNIT"), ("LR90", "GARDENUNIT")): h = W.running().set(**{event: False}); assert unit not in h.run and unit in h.copy().set(OUT10=True).run and unit in h.set(**{event: True}).run
    for cold in (False, True): h = W.running().set(OUT10=cold); h.cut = {"112", "139"}; assert not W.UNITS & h.settle().run; h.cut = set(); assert W.UNITS <= h.settle().run


def test_resting_unit_calls_no_siren_in_mild_weather():
    """RUOK and GUOK say 'power there', so they fall with the unit."""
    for unit, event, ok in (("ROOMUNIT", dict(LVR=False), "RUOK"), ("GARDENUNIT", dict(LR90=False), "GUOK")):
        h = W.House().start().night().set(**event); assert unit not in h.run; h.set(**{ok: False}); assert {"GREEN1", "GREEN2"} <= h.run and not W.SIRENS & h.run
        assert W.SIRENS <= W.House(cut=[dict(ROOMUNIT="513", GARDENUNIT="508")[unit]]).start().night().set(OUT10=True, **{ok: False}).run      # under 10 °C no drain may stop it, so a unit without power is a fault: it sounds
    assert W.SIRENS <= h.set(LVR=False).set(RUOK=False).run      # both out


def test_knob_b_works_while_the_garden_unit_rests():
    h = W.running().set(LR90=False).set(COVA=False).set(COVB=True); assert "KRB" in h.on and "ROOMUNIT" in h.run


def test_either_hob_alarm_cuts_hob_water_heater_and_water():
    h = W.House().start().ask_hob(); assert "HOB" in h.run and "WATERHEATER" in W.running().run
    for c in ("HOBA__1", "HOBA__2"): assert "HOB" not in h.copy().set(**{c: False}).run; g = W.running().set(**{c: False}); assert not {"WATERHEATER", "COOKER", "WATERPUMP", "XV102"} & g.run and W.UNITS <= g.run


@pytest.mark.parametrize("base", [{}, dict(OUT10=True), dict(NLday=False, NLslp=True, NLnop=False)])
def test_no_weld_stuck_relay_or_dead_sensor_takes_both_units(base):
    """Broken wires of the alarm chains do, on purpose. The hob's contactor KHOB did until its second contactor KFB was asked too."""
    for k, n, f in W.single_faults():
        if k != "cut": assert W.UNITS & W.running().fault(**f).set(**base).run, (k, n)


def test_welded_hob_contactor():
    for first in (False, True):      # welds at rest, or while cooking and is found when the hob is no longer asked for
        h = W.running(); h.ask_hob() if first else None; h.fault(stuck=["KHOB"]).end_hob(); assert W.UNITS <= h.run and not {"HOB", "COOKER"} & h.run
        h.ask_hob(); assert W.UNITS <= h.run and "HOB" not in h.run      # dead until repair, and the request too
    h = W.running().fault(stuck=["KFB"]); assert W.UNITS <= h.run and "HOB" not in h.run


def test_hob_and_units_together_only_past_a_mirror_contact():
    """One fault while the units run, while cooking, and from one to the other. A main contact that welds without its coil is what the mirror contact excludes."""
    for k, n, f in W.single_faults():
        a = W.running().fault(**f); b = a.copy().ask_hob(); c = b.copy().end_hob()
        d = W.running().ask_hob().fault(**f); e = d.copy().end_hob()
        for h in (a, b, c, d, e): assert not ("HOB" in h.run and W.UNITS & h.run) or n in (("514", "KRU"), ("520", "KHOB")), (k, n)


def test_one_24_volt_supply_carries_what_matters():
    """By hand, B alone: bar 35.9 of coils and 159 of machines, 234.5 of its own without the dosing machine, 2.2 for the garden's six relays held: 431.6 W, 17.8 A of 20. """
    r = W.one_supply("supply A gone, B alone"); assert r["run"] == pytest.approx(35.9 + 159 + 234.5 + 2.2, abs=1); v = W.CONVERTER["v"]
    for n in W.LOST24:
        r = W.one_supply(n); ok = r["run"] / v <= 1.02 * W.CONVERTER["amps"] and r["start"] / v <= W.CONVERTER["amps_5s"]; ok &= max(r["back"], r["then"]) / v <= (22 if "post" in n else W.CONVERTER["amps_5s"]); assert ok == ("KVA" not in n), n
        if "post" in n: assert r["start"] / v < 15
    known = {x[1:] for l in W.LINES for x in l["to"] if x[0] == "="}; assert all(k[1:] in known for d in W.C["load24"].values() for k in d if k[0] == "=")
    skip = ("SIREN", "IN_", "FLAPSHUT", "EXCFAST", "TRIPRESET"); fed = {x[1:] for l in W.LINES for x in l["to"] if x[0] == "=" and {"V24A", "V24B", "V24E"} & set(l["from"])}
    assert {x for x in fed if not x.startswith(skip)} <= {k[1:] for d in W.C["load24"].values() for k in d} | {"DISH"}      # no machine forgotten


@pytest.mark.parametrize("event", ["HOBA__1", "HOBA__2", "SM", "CO", "bar", "panel B", "night"])
def test_a_reset_never_switches_the_hob_on_again(event):
    h = W.running().ask_hob(); assert "HOB" in h.run
    if event == "bar": h.cut = {"112", "139"}; h.settle(); h.cut = set(); h.settle()
    elif event == "panel B": h.cut = {"111B", "116"}; h.settle(); assert "HOB" not in h.run; h.cut = set(); h.settle()
    elif event == "night": h.set(NLday=False).set(NLday=True)
    else: h.set(**{event: False}).set(**{event: True}).set(ARST=True).set(ARST=False)
    assert "HOB" not in h.run and W.UNITS <= h.run; assert "HOB" in h.ask_hob().run      # the alarm ended the request too, so the heating is back without END


def test_hob_alarm_cuts_even_with_the_new_press_relay_stuck():
    for c in ("HOBA__1", "HOBA__2"): h = W.running().ask_hob().fault(stuck=["KHD"]); assert "HOB" in h.run and "HOB" not in h.set(**{c: False}).run and "IN_HOB_3" in h.run


def test_a_wish_for_the_cooker_never_moves_the_hob():
    h = W.running().ask_hob(); assert "HOB" in h.set(ASK__B=False).run and "HOB" in h.set(ASK__B=True).run; h = W.running().set(ASK__B=False).ask_hob(); assert "HOB" in h.run and not W.UNITS & h.run
    h = W.running().set(ASK__B=False); assert "KFB" not in h.on


def test_one_press_one_start():
    h = W.running().set(HBS=True); assert "HOB" in h.run; h.set(HTO=False).set(HTO=True); assert "HOB" not in h.run and W.UNITS <= h.run      # held or jammed: the hour ends it, nothing starts again
    assert "HOB" in h.set(HBS=False).ask_hob().run and "HOB" not in h.end_hob().run


@pytest.mark.parametrize("gone", ["HOBA", "SM", "NLday"])
def test_a_button_jammed_during_an_alarm_or_at_night_starts_nothing_later(gone):
    g = W.running().set(**{gone: False}).set(HBS=True).set(**{gone: True})
    for k in ("RESET", "ARST"): g.set(**{k: True}).set(**{k: False})
    assert "HOB" not in g.run and "KHD" in g.on, "the hob may be asked for again, yet the jammed button starts nothing"
    assert "HOB" in g.set(HBS=False).ask_hob().run
    for f in ("SM", "HOBA", "RGR", "NLday"): h = W.running().set(**{f: False}).ask_hob(); assert "HOB" not in h.run; h.set(**{f: True}).set(ARST=True).set(ARST=False); assert "HOB" not in h.run, f      # pressed during an alarm


def test_a_button_jammed_under_end_or_after_the_hour_starts_nothing_later():
    """Found by the fourth reader: END held, START jammed, END let go lit the hob. The same with either hour timer open at the press."""
    for k in (dict(HBE=False), dict(HTO=False), dict(HTO__1=False, HTO__3=False), dict(HTO__2=False, HTO__4=False)):
        back = {c: True for c in k}
        for cooking in (False, True):
            h = W.running(); h.ask_hob() if cooking else None; h.set(**k).set(HBS=True).set(**back); assert "HOB" not in h.run, (k, cooking)
            assert "HOB" in h.set(HBS=False).ask_hob().run, "a new press works"
        h = W.running().set(HBS=True).set(**k).set(**back); assert "HOB" not in h.run and W.UNITS & after_the_pause(h).run and (len(k) == 2 or W.UNITS <= h.run), k      # jammed first, END or the hour after it


def test_one_dead_part_of_the_hob_costs_one_unit():
    for f in (["532"], ["533"], ["534"], ["535"], ["536"], ["537"]): assert W.UNITS & W.running().fault(cut=f).set(OUT10=True).run and W.UNITS & W.running().fault(cut=f).ask_hob().end_hob().run, f
    for r in ("KHQ1", "KHQ2", "KPT1", "KPT2"): h = W.running().fault(stuck=[r]).set(OUT10=True); assert len(W.UNITS & h.run) == 1 and "HOB" not in h.run, r


def at_rest(h): return h.set(PSW=False, PSH=False, FSW=False).set(ZSH=True)      # all taps shut, the house valve follows


def draw(h, supply=True, wire=True):
    """A hot tap opens at rest, with the pressure left on both sides; then house valve and cold side follow what the relays do. Tells each moment in which hot water flows alone."""
    alone = []; at_rest(h).set(PSC=True, PRS=True); see = lambda word, cold: alone.append(word) if {"XV105", "XV106"} <= h.run and not cold else None; see("at rest", False); h.set(PSH=True); see("tap open, house valve still shut", False)
    open_ = "XV102" in h.run; h.set(ZSH=not open_ and wire, PSC=open_ and supply, PRS=supply); see("later", open_ and supply); return alone


def test_hot_water_waits_for_cold():
    """SAF-18, reports/gate-3/plumbing-open-points.md: every single fault, with water ahead of the house valve and without."""
    assert not draw(W.running()) and {"XV102", "XV105", "XV106"} <= W.running().run and not {"XV106"} & at_rest(W.running()).run; late = {}
    for kind, name, f in W.single_faults():
        for supply in (True, False):
            got = draw(at_rest(W.running()).fault(**f), supply)
            if got: late.setdefault(f"{kind} {name}", set()).update(got)
    early = {"cut 921", "weld ('908', '/KZS')"}; assert set(late) <= early, late
    assert all(v == {"tap open, house valve still shut"} for v in late.values()), late      # the cold side still stands under pressure, for the moment the valve takes


def test_no_hot_water_alone_in_the_morning_after_a_night_on_battery():
    """Pressure tank used up overnight, main valve still on its way, pump at rest: found by a fresh reader. Fault before the night, in it, or in the morning; the knob in each order with the tap."""
    dry, tap, wake = dict(PSC=False, PRS=False, XVO=False, PSW=True), dict(PSH=True, FSW=True), dict(NLday=True, NLslp=False, NLp30=False, NLbat=False, NLnop=False, NLwat=True)
    for kind, name, f in W.single_faults():
        for at in (0, 1, 2):
            h = W.running(); h.fault(**f) if at == 0 else None; at_rest(h).night(post=False); h.fault(**f) if at == 1 else None; h.set(**dry)
            for moves in ((wake, tap), (tap, wake)):
                g = h.copy(); g.fault(**f) if at == 2 else None
                for m in moves: assert not {"XV105", "XV106"} <= g.set(**m).run, (kind, name, at, m)


def test_filling_passes_the_low_pressure_guard_for_four_minutes_only():
    low = dict(PRS=False, LOWP=False, PSC=False, PSW=True); assert "WATERPUMP" not in W.running().set(**low).run
    for s in ("LS103", "LS104"): assert "WATERHEATER" not in W.running().set(**{s: False}).run
    fill = lambda h: h.set(FILLB=True, FILT=True, RINT=True); h = fill(W.running()).set(FILLB=False).set(**low); assert {"WATERPUMP", "XV102", "XV106", "IN_FILLING"} <= h.run and not {"XV105", "WATERHEATER", "XV103", "XV104"} & h.run
    assert not {"WATERPUMP", "XV106"} & h.copy().set(FILT=False).run and "WATERPUMP" in h.copy().set(LOWP=True, PRS=True).set(FILT=False).run
    for e in (dict(FLOOR=False), dict(RUNT=False), dict(TLOW=False)): assert "WATERPUMP" not in h.copy().set(**e).run, e
    assert "WATERPUMP" not in fill(W.running()).set(FILT=False, RINT=False).set(**low).run      # jammed button: the timers have run out
    for kind, name, f in W.single_faults(): assert not {"XV105", "XV106"} <= fill(W.running().fault(**f)).set(**low).set(FILLB=False).run, (kind, name)
    both = {f"{kind} {name}" for kind, name, f in W.single_faults() if {"XV105", "XV106"} <= fill(W.running().fault(**f)).set(FILLB=False).run}; assert both and not any("XV106" in h.run and "XV102" not in h.run for h in [fill(W.running())]), both
    for kind, name, f in W.single_faults():      # with cold water there and the button pressed in a hot draw, a fault may leave an ordinary draw: then trips and house valve still work
        if f"{kind} {name}" in both: h = fill(W.running().fault(**f)).set(FILLB=False); assert "XV102" in h.run and not {"XV105", "XV106"} & h.set(PSC=False, TRIPA=False, TRIPB=False).run, (kind, name)


def test_one_trip_alone_keeps_the_coil_shut():
    """Found by a second reader: trip A tripped, trip B dead or slow, so the coil may be hot. FILL, rinse button 1 or a knob turned too early may not send it on."""
    press = {"FILL": [dict(FILLB=True, FILT=True, RINT=True), dict(FILLB=False)], "RINSE 1, knob shut": [dict(RB1=True, RINT=True), dict(RB1=False)],
             "knob shut too early": [dict(DV107=False, DVO=True, HVB=False), dict(RB1=True, RINT=True), dict(RB1=False), dict(DV107=True, DVO=False), dict(HVB=True)], "button 2 too early": [dict(RB1=True, RINT=True, HVB=False), dict(RB1=False), dict(RB2=True)]}
    left = {("weld", ("908", "KR2"), "button 2 too early"), ("weld", ("908", "TRIPA.3"), "FILL")}      # a stuck contact, a dead trip and a wrong hand at once
    for tap in (dict(PSH=True, PSW=True, FSW=True), dict(PSW=True), {}):
        for kind, name, f in [("", "", {})] + W.single_faults():
            if "TRIPA" in str(name): continue      # that is trip A itself, the second fault here
            for word, moves in press.items():
                h = at_rest(W.running().fault(**f)).set(TRIPA=False, **tap)
                for m in moves: assert "XV106" not in h.set(**m).run or (kind, name, word) in left, (kind, name, word, m)


def rinse(h):
    """The rinse after both trips, step by step as in reports/gate-2/plumbing.md. Tells what runs at each."""
    at_rest(h).set(TRIPA=False, TRIPB=False); log = [set(h.run)]
    for m in (dict(DV107=False, DVO=True, HVB=False, PSW=True), dict(RB1=True, RINT=True), dict(RB1=False), dict(HVB=True), dict(RINA=True, T40=True), dict(HVB=False, DV107=True, DVO=False), dict(RB2=True), dict(RB2=False, RINB=True), dict(HVB=True)): log.append(set(h.set(**m).run))
    return log


def test_rinse_after_a_scald_trip_runs_in_its_order():
    s = rinse(W.running()); assert not {"XV102", "XV105", "XV106", "TRIPRESET"} & s[0] and "XV102" in s[3] and not {"XV103", "XV104"} & s[3] and "XV106" in s[7] and "XV106" not in s[8] and "TRIPRESET" in s[9]
    assert not any("XV105" in x for x in s) and not any("TRIPRESET" in x for x in s[:9])
    for kind, name, f in W.single_faults():
        s = rinse(W.running().fault(**f)); assert not any({"XV105", "XV106"} <= x for x in s), (kind, name)
        assert not any("XV106" in x for x in s[:6]), (kind, name)      # step 2 watches a real rest of valve B
    h = W.running(); at_rest(h).set(TRIPA=False, TRIPB=False, DV107=True, DVO=False, RB1=True, RINT=True, RB2=True); assert not {"XV106", "TRIPRESET"} & h.run      # second button before the first half
    h = W.running(); at_rest(h).set(TRIPA=False, TRIPB=False, DV107=False, DVO=True, RB1=True, RINT=True).set(RB1=False, T40=True, RINA=True, HVB=True).set(DV107=True, DVO=False)
    assert "XV106" in h.copy().set(RB2=True).run and not {"XV106", "TRIPRESET"} & h.copy().set(RINT=False).set(RINT=True, RB2=True).run and "XV106" not in h.set(T40__3=False).set(T40=True, RB2=True).run      # ten minutes over, or one warm probe: from the start


def test_garden_feed_rests_at_gas_wet_floor_and_open_drain():
    both = {"GARDENFEED", "XV104"}; assert both <= W.running().run
    for e in (dict(RGR=False), dict(GTAPE=False), dict(HV6=False), dict(FLOOR=False)): assert not both & W.running().set(**e).run, e
    for r in ("KSPK1", "KSPK2"): assert not both & W.running().fault(stuck=[r]).set(RGR=False).run, r
    assert not (W.LOOPS | {"DOSING"}) & W.running().set(GTAPE=False).run


def test_garden_top_up_ends_by_float_by_time_and_by_the_high_float():
    """Asked by the garden: one float alone could send 165 L outdoors."""
    h = W.running().set(FEEDT=False); assert "XV104" not in h.run and "IN_FEED_OK" not in h.run and {"WATERPUMP", "XV101"} <= h.run; h.set(FEEDT=True); assert "XV104" not in h.run and "XV104" in h.set(LEAKR=True).set(LEAKR=False).run      # the timer lets go with the valve, the latch stays
    full = W.running().set(LS502=False); assert not {"XV101", "XV102", "WATERPUMP", "XV104"} & full.run and W.UNITS <= full.run
    assert "WATERPUMP" not in full.set(LS502=True).run and {"WATERPUMP", "XV104"} <= full.set(LEAKR=True).set(LEAKR=False).run
    assert "IN_GARDEN_LEVEL_OK" in W.running().run and "IN_GARDEN_LEVEL_OK" not in W.running().set(LS502=False).run
    name = lambda k, n: f"{k} {n}"; high = lambda f: W.running().fault(**f).set(LS501=False, LS502=False).run      # looked at without XV-104, which may be the part that sticks open
    left = {name(k, n) for k, n, f in W.single_faults() if {"WATERPUMP", "XV102"} <= high(f)}; assert left == {"frozen LS502"}, left      # only the float itself
    def runs_on(f): h = W.running().fault(**f).set(FEEDT=False); g = h.copy().set(FEEDT=True); return "XV104" in h.run or "XV104" in g.run
    late = {name(k, n) for k, n, f in W.single_faults() if runs_on(f)}      # five minutes over: goes on, or starts anew
    assert late == {"frozen FEEDT", "stuck KFE", "weld ('910', 'KFE')", "weld ('928', 'FEEDT')", "weld ('928', 'KFE')", "weld ('928', 'LEAKR.5')"}, late
    for k, n, f in W.single_faults(): assert not {"XV104"} <= high(f) or name(k, n) in ("weld ('910', 'LS501')", "frozen LS501"), n


def test_the_tank_overflow_is_warmed_in_frost_only():
    assert "OVERFLOWWARM" not in W.running().run and "OVERFLOWWARM" in W.running().set(TOV=True).run


def test_no_hot_water_in_a_night_on_battery():
    """The pump rests then, so an empty pressure tank is an ordinary state. Found by a fresh reader."""
    for kind, name, f in W.single_faults():
        h = W.running().night(post=False).set(PSC=False).fault(**f); assert not {"XV105", "XV106"} <= h.run, (kind, name)
    for r in ("KHW",): assert "XV106" not in W.running().night(post=False).fault(stuck=[r]).run
    h = W.running().fault(frozen=["PSC"]).night(post=False); assert "XV106" not in h.run
    h = at_rest(W.running().night(post=False)).set(PSH=True); assert "XV102" not in h.run and "XV102" in h.set(PSW=True).run      # an empty hot main leaves the cold taps their two minutes


def test_every_part_of_the_wait_shuts_both_hot_valves():
    hot = {"XV105", "XV106"}
    for e in (dict(PSC=False), dict(PRS=False), dict(UVOK=False), dict(ZSH=True), dict(FLOOR=False), dict(PSW=False, PSH=False, FSW=False)): assert "XV106" not in W.running().set(**e).run, e
    for c in ("917", "922", "923"): assert not hot & W.running().fault(cut=[c]).run, c
    h = W.running(); h.hold = {"KDT"}; h.set(PSW=False, PSH=False, FSW=False); assert "XV102" in h.run and not hot & h.run      # the end of a draw: hot shuts first
    for held in (dict(LW90=False), dict(LG75=False), dict(TAPS=False), dict(SM=False), dict(HOBA=False), dict(PARK=False)):      # something holds the house valve shut while the cold side keeps its pressure: found by a second reader
        for f in (dict(cut=["921"]), dict(weld=[("908", "/KZS")])): h = at_rest(W.running().fault(**f)).set(**held).set(PSH=True, PSW=True); assert "XV102" not in h.run and not hot & h.run, (held, f)
    for r in ("KHW", "KDH", "KDT", "KZS"):      # and no stuck helper takes away a scald trip
        assert "XV105" not in W.running().fault(stuck=[r]).set(TRIPA=False).run and "XV106" not in W.running().fault(stuck=[r]).set(TRIPB=False).run, r


def test_a_house_valve_stuck_open_burns_the_lamp_and_is_named():
    h = at_rest(W.running()).set(ZSH=False); assert "UVLAMP" in h.run and "IN_HOUSE_SHUT" not in h.run and "IN_HOUSE_SHUT" in at_rest(W.running()).run
    assert not {"WATERPUMP", "XV101", "XV102"} & h.set(TAPS=False).run and "UVLAMP" in h.run and "UVLAMP" in h.set(FLOOR=False).run
    assert "UVLAMP" in at_rest(W.running()).fault(cut=["921"]).run      # a broken wire counts as open
    assert "IN_COLD_THERE" in W.running().run and "IN_HOT_SHUT" in at_rest(W.running()).run and "IN_HOT_SHUT" not in at_rest(W.running()).fault(stuck=["KHW"]).run
    assert "IN_PUMP_LOW" in W.running().set(PRS=False).run and "IN_PUMP_LOW" not in W.running().run
    for r in ("KHW", "KZS"): assert W.relays_for(r)[0].startswith("relay"), r      # forcibly guided contacts, so the reading contact knows of a stuck one


@pytest.mark.parametrize("n", ["1", "2"])
def test_one_stuck_cold_switch_leaves_cold_taps_and_opens_no_hot_valve(n):
    """FM-W39: PS-102 alone, stuck on "cold is there", left the cold taps dry. Stuck: both sides of its change-over contact stay as they are."""
    other = {"1": "2", "2": "1"}[n]; shut = {"XV105", "XV106"}
    h = at_rest(W.running()).set(**{"PSC": True, "PSW": False}); assert "XV102" not in h.run
    h.set(**{f"PSW__{other}": True, f"PSC__{other}": False}); assert "XV102" in h.run and not shut & h.set(ZSH=False, PSH=True).run, "cold runs, hot rests without cold"
    h = at_rest(W.running()).set(**{f"PSW__{n}": True, f"PSC__{n}": False}); assert "XV102" in h.run and not shut & h.set(ZSH=False, PSH=True).run      # stuck on "low"
    h = at_rest(W.running()).set(**{f"PSW__{n}": False, f"PSC__{n}": False, f"PSW__{other}": True}); assert "XV102" in h.run and not shut & h.set(ZSH=False).run      # plug pulled: both sides open
    for low in (False, True):      # asleep on battery: stuck on "there" the other calls; stuck on "low" the two minutes run out
        h = at_rest(W.running()).night(post=False).set(**{f"PSW__{n}": low, f"PSC__{n}": not low}).set(**{f"PSW__{other}": True, f"PSC__{other}": False}); assert "XV102" in h.run and not shut & h.set(ZSH=False).run


def test_a_cut_out_of_a_tray_calls_by_itself():
    for c in ("YCO__1", "YCO__2"): h = W.running().set(**{c: False}); assert "TRAYCUTSWELL" not in h.run and W.UNITS <= h.run


def test_no_water_passes_a_dark_lamp_and_nothing_burns_at_rest():
    h = W.running(); wet = {"UVLAMP", "XV102", "WATERPUMP"}; assert wet <= h.run and not wet - {"WATERPUMP"} & at_rest(h.copy()).run and not wet & at_rest(h.copy()).set(UVOK=False).run and wet <= h.copy().set(PSW=False, PSH=False).run
    assert not {"XV102", "WATERPUMP"} & h.copy().set(TAPS=False).run and "XV101" not in h.copy().set(TAPS=False).run and "UVLAMP" not in h.copy().set(FLOOR=False, ZSH=True).run and "UVLAMP" in h.copy().set(FLOOR=False).run      # the program can shut the taps; a latched chain keeps no lamp lit, unless the house valve is stuck open
    assert not {"XV102", "WATERPUMP"} & h.set(UVOK=False).run
    h = W.running(); h.hold = {"KDL"}; at_rest(h); assert "UVLAMP" in h.run and "XV102" not in h.run      # the valve shuts first
    for c in ("110A", "915"): g = W.running().fault(cut=[c]).set(UVOK=False); assert "XV102" not in g.run


def test_water_rests_in_a_night_on_battery_and_runs_on_a_post():
    all_ = {"XV101", "XV102", "XV103", "XV104", "XV105", "XV106", "UVLAMP", "WATERPUMP"}; rest = dict(PSW=False, PSH=False, FSW=False, ZSH=True)
    assert not all_ & W.running().night(post=False).set(**rest).run and all_ <= W.running().night(post=True).run
    h = W.running().night(post=False); assert {"UVLAMP", "XV102"} <= h.run and not {"WATERPUMP", "XV101"} & h.run      # a tap at night: what the pressure tank holds, past the lamp
    assert not all_ & h.copy().set(PHT=False).set(ZSH=True).run and not all_ & h.set(FSW=False, PHT=False).set(ZSH=True).run; assert "WATERPUMP" in h.night(post=True).run      # tank empty: two minutes and all rests; awake or on a post the pump may take longer
    assert "WATERPUMP" not in W.running().set(XVO=False).run


def test_starts_one_after_the_other():
    h = W.running().fault(cut=["142"]); assert not (W.LOOPS | {"DOORFAN"}) & h.run and W.UNITS <= h.run
    for n in ("112", "139"): assert "[two diodes in a row for each supply]" in next(l for l in W.LINES if l["key"] == n)["row"]


def test_flush_pump_rests_while_supply_b_is_gone_and_in_a_leak():
    for f in (dict(cut=["110B"]), dict(cut=["141"])): h = W.running().fault(**f); assert "FLUSHPUMP" not in h.run and "WATERPUMP" in h.run and "FLUSHPUMP" in W.running().run
    for r in ("KFW1", "KFW2"): assert "FLUSHPUMP" not in W.running().fault(stuck=[r]).set(FLOOR=False).run


def test_dosing_machine_rests_while_supply_a_is_gone():
    h = W.running().fault(cut=["110A"]); assert "DOSING" not in h.run and W.UNITS | W.LOOPS <= h.run
    h = W.running().fault(cut=["140"]); assert "DOSING" not in h.run and W.UNITS | W.LOOPS | {"WATERPUMP"} <= h.run


def test_the_drain_relays_leave_the_alarm_batteries_alone():
    for l in W.LINES:
        if l["key"] in ("524", "525", "526", "527", "528", "529"): assert l["from"] == ["V24E"]
    h = W.House(primary=set(W.C["primary"]) - {"L48A", "L48B"}).start().set(COVA=False).set(COVD=True, OUT10=True, LVR=False); assert "ROOMUNIT" in h.run      # both batteries dead, post direct, funnel full, cold: it heats


def test_front_tank_rests_the_taps_at_each_mark():
    """Plumbing, 2026-12-28: grey side 75%, toilet side 90%, by wire."""
    for mark in ("LG75", "LW90"): h = W.running().set(**{mark: False}); assert not {"XV102", "XV105", "XV106"} & h.run and W.UNITS <= h.run and "XV102" in h.set(**{mark: True}).run, mark


def test_no_supply_of_one_half_stops_both_units():
    """Either 24 V supply, either feed of the shared bar, either 12 V supply of the detectors' alarm batteries."""
    for cut in ("110A", "110B", "112", "139"): assert W.UNITS <= W.running().fault(cut=[cut]).run, cut
    assert not W.UNITS & W.running().fault(cut=["112", "139"]).run


def test_frost_smoke_and_hob_alarm_stop_the_water():
    for e in ("FROST__1", "FROST__2", "FLOOR__1", "FLOOR__2"): h = W.running().set(ASK__CK1=False).set(**{e: False}).set(**{e: True}); assert not {"WATERPUMP", "XV101", "XV102"} <= h.run and "WATERPUMP" not in h.run
    h = W.running().set(FROST=False); assert not {"WATERPUMP", "FLUSHPUMP", "XV101", "XV102", "XVIN", "WATERHEATER"} & h.run and W.UNITS <= h.run
    h.set(FROST=True, KNOB=False).set(LEAKR=True).set(LEAKR=False); assert not {"WATERPUMP", "XVIN"} & h.run; assert "WATERPUMP" in h.set(KNOB=True).set(LEAKR=True).set(LEAKR=False).run
    for e in ("SM", "HOBA"): assert not {"WATERPUMP", "XV102"} & W.running().set(**{e: False}).run, e


def test_garden_lamps_go_off_at_thirty_degrees():
    for n in ("LT30__A1", "LT30__A2"): h = W.House().start().set(**{n: False}); assert not {"STRIPSA", "BARSA"} & h.run and {"STRIPSB", "BARSB"} <= h.run


def test_dark_uv_lamp_stops_the_pump(): assert "WATERPUMP" not in W.House().start().set(UVOK=False).run


@pytest.mark.parametrize("danger", ["WET", "H53", "WHEEL", "BG"])
def test_no_start_while_the_battery_is_in_danger(danger):
    h = start_like_a_person(W.House().start().set(RUNS=False, AD=False, AC=False).set(**{danger: False})).set(VEQ=True, RUNS=True, AD=True, AC=True).set(TF=False); assert not {"BUSA", "BUSB"} & h.nodes


@pytest.mark.parametrize("first", ["RGR", "RGG"])
def test_gas_fans_run_in_a_refrigerant_leak_until_another_alarm(first):
    """Climate rule: refrigerant alone never stops the gas fans; smoke, battery gas, unknown gas (same contact) and CO stop every fan and both units."""
    for other in ("SM", "BG", "CO"):
        h = W.House().start().set(**{first: False}); assert W.GASFANS <= h.run and not h.run & (W.UNITS | W.UNDER | {"XVIN"})
        h.set(**{other: False}); assert not h.run & (W.AIR | W.UNITS | W.GASFANS)


def test_pump_lamp_and_dosing_machine_hang_on_the_same_two_relays():
    def way(l): return l["live"] + [c for f in l["from"] if f in ("DMR", "DMW") for m in W.LINES if ">" + f in m["to"] for c in way(m)]      # the dosing machine and its valve share one feed, line 335
    for n in W.UNDER: l, = [l for l in W.LINES if "=" + n in l["to"]]; assert all(k in way(l) for k in ("KSPK1", "KSPK2")), n
    assert W.UNDER <= W.House().start().run


def test_files_are_up_to_date():
    for s in W.C["sheets"]: assert (OUT / f"{s['id']}.svg").read_text(encoding="utf-8") == W.sheet(s), s["id"]
    n = f"{len(W.LINES)} lines, {len(W.COILS)} relays and contactors"; assert n in (OUT / "faults.md").read_text(encoding="utf-8")


def test_weight_without_the_batterys_own_parts():
    """By hand: W04, W06 and W15, 1.4 x 2 x metres x mm2 x 0.00896 kg."""
    m = S.weight(S.circuits(6)); k = 1.4 * 2 * 8.96e-3; line = m["lines"]["Bus and truck cables, from the schedule"]["new"]
    assert line == pytest.approx(k * (2 * .8 * S.AWG[-1][0] + 2 * .8 * 13.3 + 9 * 21.2), abs=.05); t = (ROOT / "electronics/power/tables.md").read_text(encoding="utf-8"); assert f"wiring: {m['new']:.1f} kg" in t


def test_three_days_by_hand():
    """23.6 x 0.8 x 0.8 / 3 = 5.03 kWh a day, SYS-003. From 40 to 12% of an aged half: 2.6 kWh."""
    assert D.usable(.8) / 3 == pytest.approx(5.03, abs=.01); assert D.above(.4) == pytest.approx(2.64, abs=.01); assert D.hours(.8, D.base(1)) < 72; assert D.heat("Minneapolis") == pytest.approx(9.9, abs=.1)
    r = (ROOT / "reports/gate-3/wiring-plans.md").read_text(encoding="utf-8")
    for c in D.JANUARY_72H: d = D.base(1) + D.heat(c); assert re.search(rf"\| {c} \| {d:.1f} \| {D.hours(1, d):.0f} h \| \**{D.hours(.8, d):.0f} h", r), c


def test_bedtime_mark_at_ten_degrees():
    """6.3 + (0.2105 - 0.110) x 14 / 0.92 = 7.83 kWh against 11.8 x (0.72 - 0.05) = 7.91 at 95%; 90% holds 7.32, too little. Valves (35 W, 0.53 kWh) or lamp (28 W, 0.43 kWh) held on break 95%, both together break a full battery."""
    assert D.BED_NEED == pytest.approx(7.829, abs=.005) and D.bed_has(.9) == pytest.approx(7.32, abs=.02) and D.bed_has(.9) < D.BED_NEED < D.bed_has(.95) < D.BED_NEED_LAMP < D.BED_NEED_VALVES < D.bed_has(1) < D.BED_NEED_DRAWN
    rule = (ROOT / "requirements/system.sdoc").read_text(encoding="utf-8"); assert "at 95% or more on the battery" in rule


def test_what_the_night_sum_leaves_out_has_its_contact():
    """Valves and lamp are left out of the bedtime sum, so each of their lines must have the contact that puts it off."""
    for n, c in ((905, "NLwat.1"), (906, "KDW"), (907, "KHW"), (908, "NLwat.4"), (917, "NLwat.3"), (923, "KDH"), (911, "NLwat.2"), (914, "NLwat.8"), (915, "KDL")): assert [c in W.contacts(l["row"]) for l in W.LINES if l["n"] == n] == [True], n


def test_relays_that_can_hang_on_half_a_at_night():
    """The bedtime sum counts 62 W, cold relays KOC1 and KOC2 included; 62.6 since KSPK1 and KSPK2 carry the garden's feed too and KFE holds, 9 Wh a night of the 77 to spare; the room heat boxes take 0.6 W more, 9 Wh again; the contacts of KR1 and KS that find a stuck cut-off 0.72 W, 11 Wh, 29 of the 77 in all; two parking relays with a contact more for the garden's hose 0.36 W, 5 Wh, 34 in all: everything held in, less what only half B can feed."""
    h = W.modes()["night on battery, both units"].set(OUT10=True, RCC=False); P = W.C["parts"]; only_b = {"L48B", "STOPB1", "STOPB2", "BUSB", "V24B", "INVB", "DFW", "DMW", "HCA", "HCB", "GPM"}
    names = [r for r in W.COILS if r in h.on and not {f for i in W.MADE[r] for f in W.LINES[i]["from"]} <= only_b]
    assert 59 < sum(P[k]["w"] for r in names for k in ([k for k, p in P.items() if r in p.get("coils", [])] or W.relays_for(r))) <= 63.71


def test_roof_edge_by_hand():
    """Bend 45, lead 8.9: middle of the bend 45 + 4.45 + 2 + 4.45 = 55.9 in, 45 + 4.45 - 2 - 4.45 = 43 down; 70.5 to the corner less 43 = 27.5."""
    s = E.saddle(**E.FINE); assert s["centre"] == pytest.approx((55.9, 43.0)) and s["cut"] == pytest.approx(27.5, abs=.1); w = E.ways(); assert w["4. Rounded saddle, fine-stranded lead"]["cut"] == min(x["cut"] for x in w.values() if x["cut"])
    assert E.FINE["ri"] >= 5 * E.FINE["d"] and 4 * E.FINE["d"] < 37 and E.wall_box(**E.FINE)["deep"] < E.WALL / 2 + 5 and E.inside_c(E.WALL - 69) > E.DEW + 5
    assert (ROOT / "electronics/power/roof-edge.svg").read_text(encoding="utf-8") == E.draw() and E.table().splitlines()[-1] in (ROOT / "reports/gate-3/wiring-plans.md").read_text(encoding="utf-8")


def test_outside_start_only_for_the_road():
    """Red switch off, on again: the button outside starts the refrigerator and garden pumps only with the truck plug out of its parking socket, and nothing that is for living."""
    def again(park, **k): h = W.House(**k).start().set(PARK=park).off("RED").set(DROP=False).set(RED=True); W.press(h, "OUTS"); return h
    assert not W.HALVES & {f"node:{n}" for n in again(True).nodes}
    h = again(False); assert W.HALVES <= {f"node:{n}" for n in h.nodes} and W.LOOPS <= h.run and not h.run & (W.UNITS | W.HEAT | W.LAMPS | W.AIR | {"DOSING", "WATERPUMP"})
    h = W.House().start().set(PARK=False).set(OUTS=True, TW=True).set(RED=False).set(RED=True); assert "BUSA" not in h.nodes and "BUSB" not in h.nodes      # held down: nothing


# the wires the control program asked for, reports/gate-3/wiring-program-wires.md
WATER = {"XV101", "WATERPUMP", "XV104"}
def main_valve(h, **k): return (h := h.set(**k)).set(XVO="XV101" in h.run)      # the end switch follows the valve


def test_program_and_panel_shut_the_main_valve_and_a_dead_panel_does_not():
    h = W.running(); assert WATER | {"XV102"} <= h.run
    for k in (dict(MAINV=False), dict(PNLW=True)):
        g = main_valve(h.copy(), **k); assert not WATER & g.run and "IN_FEED_OK" in g.run, k
        assert WATER <= main_valve(g, **{n: not v for n, v in k.items()}).run      # comes back without a reset


def test_water_by_hand_goes_past_program_and_panel_only():
    dead = main_valve(W.running(), MAINV=False, PNLW=True); h = main_valve(dead.copy(), HANDW=True); assert WATER | {"XV102", "IN_WATER_BY_HAND"} <= h.run and "IN_WATER_BY_HAND" not in dead.run
    for k in (dict(FLOOR=False), dict(GREY=False), dict(FROST=False), dict(TAPS=False), dict(PARK=False)): assert not {"XV101", "WATERPUMP"} & main_valve(h.copy(), **k).run, k
    assert not {"XV102", "WATERPUMP"} & h.copy().set(UVOK=False).run      # a dark lamp holds, too


def test_garden_rests_without_costing_a_reset():
    h = W.running(); assert "XV104" in h.run; g = h.copy().set(ZGR=False); assert "XV104" not in g.run and {"XV101", "WATERPUMP", "IN_FEED_OK"} <= g.run and "XV104" in g.set(ZGR=True).run and "XV104" not in W.running().set(MAINV=False, ZGR=False, HANDW=True).run      # a dead program: water by hand fills no garden tank that may be split


def test_the_program_sees_the_water_lock_and_the_rinse():
    h = W.running(); assert {"IN_CHAIN_1", "IN_CHAIN_2", "IN_FEED_RUNS", "IN_GARDEN_DRAIN_SHUT", "IN_FEED_24", "IN_FRONT_COOL"} <= h.run and not {"IN_RINSING", "IN_RINSE_HALF", "IN_DRAINED_WTR", "IN_DRAINED_CLM"} & h.run
    g = h.copy().set(FLOOR=False); assert not {"IN_CHAIN_1", "IN_CHAIN_2"} & g.run and not {"IN_CHAIN_1", "IN_CHAIN_2"} & g.set(FLOOR=True).run and {"IN_CHAIN_1", "IN_CHAIN_2"} <= g.set(LEAKR=True).set(LEAKR=False).run
    r = h.copy().set(RINT=True, RB1=True); assert "IN_RINSING" in r.run and "IN_RINSE_HALF" not in r.run; r = r.set(RB1=False, T40=True, DVO=True, RINA=True); assert {"IN_RINSE_HALF", "IN_PROBES_COOL", "IN_BYPASS_SHUT"} <= r.run
    assert {"IN_DRAINED_WTR", "IN_DRAINED_CLM"} <= h.copy().set(KNOPEN=True).run and not {"IN_FEED_RUNS", "GARDENFEED"} & h.copy().set(HV6=False).run and not {"IN_FEED_RUNS", "GARDENFEED"} & h.copy().set(DELIV=False).run and "IN_MAIN_OPEN_1" in h.run and "IN_MAIN_OPEN_1" not in h.copy().set(XVO=False).run
    signals = [l for l in W.LINES if 931 <= int(l["key"][:3]) <= 947]; assert len(signals) == 17 and all(t.startswith("=IN_") for l in signals for t in l["to"]) and {f for l in signals for f in l["from"]} <= {"SIG", "SIR", "SIU"}      # none of them feeds anything


# faster filling and the last contacts, reports/gate-4/wiring-start-and-contacts.md
def test_full_within_four_minutes_or_the_filling_ends():
    fresh = lambda: start_like_a_person(owner_off_and_on(W.House().start())); live = {"BUSA", "BUSB"}
    h = fresh(); assert {"FILLA", "FILLB"} <= h.run      # both halves together
    h.set(TQ=False); assert not live & h.nodes and not {"FILLA", "FILLB"} & h.run and not {"KSA", "KSCA", "KSB", "KSCB"} & h.on and {"LOCKEDA", "LOCKEDB"} <= h.run      # a fault holds the voltage down: dark, and the permit is gone
    start_like_a_person(h); assert not {"FILLA", "FILLB"} & h.run; assert starts(h.unlock())      # a second press finds nothing, the key does
    h = fresh().set(VEQ=True).set(TQ=False); assert {"FULLA", "FULLB"} <= h.run      # FULL in time: the clock counts no more
    assert starts(h)


def test_one_stuck_clock_of_four_minutes_ends_the_filling_too():
    for c in ("TQ.A1", "TQ.A2"): h = start_like_a_person(owner_off_and_on(W.House().start())); h.fault(frozen=[c]).set(TQ=False); assert "FILLA" not in h.run, c


def test_a_cut_off_that_sticks_is_found_at_the_next_start():
    for r in ("KR1A", "K1A"): h = owner_off_and_on(W.House().start().fault(stuck=[r])); assert "FILLA" not in start_like_a_person(h).run, r


def test_filling_stops_at_the_batterys_own_voltage():
    h = start_like_a_person(owner_off_and_on(W.House().start())); assert "FILLA" in h.run and "FILLA" not in h.set(VHI=False).run


def test_step_contacts():
    h = W.running(); assert {"READY_STEPS", "IN_FRONT_STEP_DOWN", "IN_REAR_STEP_DOWN", "IN_TILT_OK_1", "IN_BOX_COOL_1"} <= h.run
    for i in range(1, 5): assert "READY_STEPS" not in h.copy().set(**{f"STL__{i}": False}).run and f"IN_STEP_LATCH{i}_1" not in h.copy().set(**{f"STL__P{i}": False}).run
    assert "IN_REAR_STEP_DOWN" in h.copy().set(SDN__1=False).run and "IN_FRONT_STEP_DOWN" not in h.copy().set(SDN__1=False).run


# ---------------------------------------------------------------- the garden's water, sheet E10
LOOP = {1: "LOOPLEAF", 2: "LOOPWALL", 3: "LOOPROOT"}


def outward(h):
    """What sends water outdoors right now: a pump whose valve does not stand at the plants' side, or the open valve of the hand pump's line."""
    return {x for i, x in LOOP.items() if x in h.run and h.real[i] == "out"} | h.run & {"XVCAN"}


def garden(f=(), **k):
    """A running house with one fault, and where the three valves really stand."""
    h = W.running().fault(**dict(f)); h.real = dict.fromkeys((1, 2, 3), "in"); return h


def move(h, stuck=()):
    """The valves follow their current; their end contacts say it, a frozen one goes on saying the old."""
    for _ in range(3):
        for i, x in enumerate(("LEAF", "WALL", "ROOT"), 1):
            if i not in stuck: h.real[i] = "out" if f"XV{x}" in h.run else "in"
            h.set(**{f"VLP{i}": h.real[i] == "in", f"VLW{i}": h.real[i] == "out"})
    return h


def hose(h, on, only="AB"):
    """One change-over contact each: a welded or frozen throw keeps its other throw open."""
    for x in only:
        key = {"A": "967", "B": "968"}[x]; held = (key, f"HOS{x}.1") in h.weld or f"HOS{x}.1" in h.frozen
        if on: h.set(**{f"HOF{x}": False}); h.set(**{f"HOS{x}": True})
        else: h.set(**{f"HOS{x}": False}); h.set(**{f"HOF{x}": not held})
    return h


def select(h, *places): h.set(LSN=False); return h.set(LSN=bool(places), **{f"LSL{i}": i in places for i in (1, 2, 3, 4)})
def ask(h, *places, stuck=()): select(h, *places); h.set(WOB=True).set(WOP=False); move(h, stuck); h.set(WOB=False).set(WOP=True); return move(h, stuck)
def twin(h): g = h.copy(); g.real = dict(h.real); return g


def test_garden_water_goes_out_one_way():
    for places in ((1,), (2,), (3,), (2, 3), (4,)):
        h = ask(garden(), *places); can = places == (4,); assert outward(h) == ({"XVCAN"} if can else {LOOP[i] for i in places}) and W.LOOPS <= h.run and "IN_WAY_SHUT" not in h.run and "GARDENFEED" not in h.run and ("PORTLAMP" in h.run) == can
        for stop in (dict(WOTA=False), dict(WOTB=False), dict(HOSA=False), dict(HOSB=False), dict(FUN1=False), dict(FUN2=False), dict(PTAPE=False), dict(PARK=False), dict(RGR=False), dict(LSN=False)):
            g = twin(h).set(**stop); assert not {"XVLEAF", "XVWALL", "XVROOT", "XVCAN"} & g.run, stop
            move(g); assert not outward(g) and (W.LOOPS <= g.run) == (not {"PTAPE", "RGR", "FUN1", "FUN2"} & set(stop)), stop
            g.set(**{k: True for k in stop}); move(g); assert not outward(g) and "IN_WAY_SHUT" in g.run, stop      # both ways let go, and it stays off until a new press
            if stop.keys() & {"HOSA", "HOSB", "WOTA", "WOTB", "FUN1", "FUN2", "LSN"}: assert outward(ask(g, *places)), stop      # one contact that bounced leaves no way relay behind
        g = move(twin(h).set(LPH=False)); assert outward(g) == ({"XVCAN"} if can else set())
        if not can: g = move(twin(h).set(LLO=False)); assert not W.LOOPS & g.run & {LOOP[i] for i in places}


def test_garden_button_held_or_jammed_starts_nothing():
    h = garden(); select(h, 1); h.set(WOB=True).set(WOP=False); move(h); assert outward(h)
    h.set(FUN1=False); move(h); h.set(FUN1=True); assert not outward(move(h))
    h = garden(); h.set(WOB=True); live, h.live = h.live, set(); h.settle(); h.live = live; h.settle(); h.set(WOP=False); select(h, 1); hose(hose(h, False), True); assert not outward(move(h))


def test_garden_hose_has_to_come_off_after_a_move_and_a_blackout():
    h = garden().set(PARK=False).set(PARK=True); assert not outward(ask(h, 1)); hose(h, False); assert not outward(ask(h, 1)); hose(h, True); assert outward(ask(h, 1)) == {"LOOPLEAF"}
    h = garden(); live, h.live = h.live, set(); h.settle(); h.live = live; h.settle(); assert not outward(ask(h, 1))


@pytest.mark.parametrize("x", ["A", "B"])
def test_garden_hose_contact_that_hangs_is_found_at_the_next_move(x):
    """Contact 1 welds on 'seated' and stays unseen; after the next move its proof relay stays out, so a second weld meets no water. While the house stands, the other contact stops the water."""
    f = dict(weld=[({"A": "967", "B": "968"}[x], f"HOS{x}.1")]); h = garden(f); assert outward(ask(h, 1)); hose(h, False); assert not outward(move(h)) and not outward(ask(h, 1))
    h = garden(f); hose(h, False).set(PARK=False).set(PARK=True); hose(h, True); assert not outward(ask(h, 1))


GARDEN_STOPS = {"hose off": None, "funnel full": dict(FUN1=False, FUN2=False), "pan wet": dict(PTAPE=False), "on the road": dict(PARK=False), "clocks over": dict(WOTA=False, WOTB=False), "selector on 0": dict(LSN=False, LSL1=False, LSL2=False, LSL3=False, LSL4=False), "acid": dict(LPH=False)}


@pytest.mark.parametrize("places", [(1,), (2, 3), (4,)])
def test_garden_water_stops_with_every_single_fault(places):
    """One broken wire, welded contact, stuck relay or frozen sensor, there before the press or coming while water runs; then the stop, then another press. Tape, truck plug's contact and the program's pH are one device each: frozen, they are the fault itself. A welded LPH contact likewise."""
    mine = {l["key"] for l in W.LINES if l["sheet"] == "E10" or l["n"] in (412, 413, 438)}; bad = set()
    own = {"pan wet": "PTAPE", "on the road": "PARK", "acid": "LPH"}
    for kind, name, f in W.single_faults():
        if kind == "cut" and name not in mine or kind == "weld" and name[0] not in mine or kind == "stuck" and not any(name in str(l["row"]) for l in W.LINES if l["key"] in mine): continue
        for early in (True, False):
            for stop, e in GARDEN_STOPS.items():
                if stop == "acid" and places == (4,): continue
                h = garden(f) if early else garden(); ask(h, *places)
                if not early: h.fault(**f); move(h)
                hose(h, False) if e is None else h.set(**e); left = outward(move(h))
                if stop == "acid": left -= {"XVCAN"}      # a valve that a welded selector contact opens moves no loop water: the hand pump does
                if stop != "selector on 0": left |= outward(ask(h, *places)) - ({"XVCAN"} if stop == "acid" else set())
                if left and not (kind in ("frozen", "weld") and own.get(stop, "-") in str(name)): bad.add((kind, str(name), stop))
    assert not bad, sorted(bad)


@pytest.mark.parametrize("i", [1, 2, 3])
def test_garden_valve_that_hangs(i):
    """Outward and no way open: its pump stands and the program hears it. At the plants' side while water out is asked: it goes on feeding the plants."""
    x = LOOP[i]; h = ask(garden(), i); assert outward(h) == {x}
    h.set(WOTA=False, WOTB=False); move(h, stuck=(i,)); assert x not in h.run and W.LOOPS - {x} <= h.run and "IN_LOOP_VALVES" not in h.run and not outward(h)
    h.set(WOTA=True, WOTB=True); ask(h, i % 3 + 1, stuck=(i,)); assert x not in h.run      # another loop goes out: the hung one stays still
    h = garden(); ask(h, i, stuck=(i,)); assert not outward(h) and x in h.run


def test_garden_pump_that_stands_is_heard():
    for l in W.LINES:
        if l["sheet"] == "E10" or l["n"] == 438:
            h = garden(dict(cut=[l["key"]])); dead = W.LOOPS - h.run; assert len(dead) == sum(f"IN_{x}_RUNS" not in h.run for x in ("LEAF", "WALL", "ROOT")), l["key"]
    assert not W.LOOPS & garden(dict(cut=["438"])).run
