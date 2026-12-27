# SPDX-License-Identifier: GPL-3.0-or-later
"""ICD-13 in the simulated house: every row of its section 7, and eight nights. All results SIMULATED.
The nights in frost are tried as they will be after the cold test of the warm trays; the box of today is tried by itself."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "sim/controls"), str(ROOT / "software/control")]
import cold_night_alarm as A, control_house as H


def house(out, shore=True, soc=1.0, watts=2500., **k): h = H.House(t_out=out, hour=21.9, soc=soc, sun_w=(lambda now: watts) if shore else (lambda now: 0.0), **k); h.shore = shore; return h
def cut(hour, **k): return lambda h, a: [setattr(h, n, v) for n, v in k.items()] if h.now / 3600 > 22 + hour else None
def fails(hour, what): return lambda h, a: h.faults.update(what) if h.now / 3600 > 22 + hour else None



@pytest.fixture(autouse=True)
def trays_tested(monkeypatch): monkeypatch.setitem(A.T, "cold_tested", True)


# name: outside, shore, charge, knob, what happens after some hours, both lamps green at bedtime, sounds within so many hours (None: never)
NIGHTS = {"shore, both units, -2 C, nothing happens": (-2, True, 1.0, "shore, both", None, True, None),
          "battery, both units, +6 C, nothing happens": (6, False, .95, "battery, both", None, True, None),
          "shore, one unit, +1 C, nothing happens": (1, True, 1.0, "shore, one", None, True, None),
          "battery, one unit, +6 C, nothing happens": (6, False, .95, "battery, one", None, True, None),
          "shore power goes at one o'clock, -3 C": (-3, True, 1.0, "shore, both", cut(3, shore=False, sun_w=lambda now: 0.0), True, 3.2),
          "the rooms unit stops at one o'clock, -3 C": (-3, True, 1.0, "shore, both", fails(3, {"heatpump": "dead"}), True, 3.2),
          "the room unit blows cold air from one o'clock, -3 C": (-3, True, 1.0, "shore, both", fails(3, {"heatpump": "runs, does nothing"}), True, 6),
          "battery night on a battery that is not full, +6 C": (6, False, .43, "battery, both", None, False, 9)}


@pytest.mark.parametrize("name", list(NIGHTS))
def test_eight_nights(name):
    out, shore, soc, knob, each, green, within = NIGHTS[name]; h = house(out, shore, soc)
    if knob.endswith("one"): h.faults = {"garden_unit": "dead"}
    a, lamps, first = A.night(h, knob, each=each); assert lamps == (green, green), (name, [x.lamps for x in a.c]); assert (first is None) if within is None else first is not None and first <= within, (name, first, [x.lamps for x in a.c])


def test_nobody_gets_green_lamps_below_the_line():
    for knob, out, shore in (("shore, both", -3.5, True), ("battery, both", 4, False), ("shore, one", -1, True), ("battery, one", 4, False)): assert A.night(house(out, shore), knob, hours=.1)[1] == (False, False), knob


@pytest.mark.parametrize("knob", ["shore, both", "shore, one"])
def test_until_the_trays_cold_test_three_degrees_is_too_cold(knob, monkeypatch):
    monkeypatch.setitem(A.T, "cold_tested", False)
    for out, green in ((1, False), (3, False), (3.5, True)):
        h = house(out); h.faults = {"garden_unit": "dead"} if knob.endswith("one") else {}; a, lamps, first = A.night(h, knob, hours=.2); assert lamps == (green, green) and (first is None) == green, (out, lamps, first)
    a, lamps, first = A.night(house(5), knob, hours=1.5, each=cut(1, t_out=lambda now: 2.)); assert a.c[0].sound and a.c[1].sound and "outside" in a.c[0].lamps


@pytest.mark.parametrize("watch", A.WATCHES)
def test_a_broken_wire_sounds_at_once_and_a_welded_relay_is_found_in_the_evening(watch):
    a, _, first = A.night(house(-5), "shore, both", {f"wire_{watch}_1": "broken"}, hours=.1); assert first is not None and a.c[0].sound
    a, green, _ = A.night(house(-2), "shore, both", {f"relay_{watch}_1": "welded"}, hours=.1); assert green == (False, True)


BAD = {"shore": cut(1, shore=False, sun_w=lambda now: 0.0), "unit_1": fails(1, {"heatpump": "dead"}), "unit_2": fails(1, {"garden_unit": "dead"}), "battery": cut(1, charge_of={"a": .38, "b": .9}), "outside": cut(1, t_out=lambda now: -12), "bed": cut(1, t_room=12.0)}
@pytest.mark.parametrize("watch", A.WATCHES)
@pytest.mark.parametrize("chain", [1, 2])
@pytest.mark.parametrize("how", ["relay", "timer", "battery", "siren", "button"])
def test_with_any_one_part_of_a_chain_broken_the_other_chain_still_wakes_people(watch, chain, how):
    name, value = {"relay": (f"relay_{watch}_{chain}", "welded"), "timer": (f"timer_{watch}_{chain}", "never ends"), "battery": (f"battery_{chain}", "dead"), "siren": (f"siren_{chain}", "dead"), "button": (f"button_{chain}", "stuck")}[how]
    a, _, _ = A.night(house(-3), "shore, both", {name: value}, hours=1.5, each=BAD[watch]); assert a.c[2 - chain].sound and watch in a.c[2 - chain].lamps


def test_a_meter_that_reads_full_is_silent_and_the_cold_bed_is_the_watch_behind():
    a, _, first = A.night(house(4, False, .5), "battery, both", {"meter_a": "reads full", "meter_b": "reads full"}, hours=20, tested=True); assert first is not None and not {"battery"} & a.c[0].lamps


@pytest.mark.parametrize("sensor", ["out", "bed"])
def test_a_thermometer_that_reads_warm_blinds_one_chain_only(sensor):
    a, _, _ = A.night(house(-3), "shore, both", {f"{sensor}_1": "reads warm"}, hours=1.5, each=BAD["outside" if sensor == "out" else "bed"]); w = "outside" if sensor == "out" else "bed"; assert w not in a.c[0].lamps and w in a.c[1].lamps and a.sound


def test_warm_air_stuck_on_warm_is_caught_by_the_supply_or_the_cold_bed():
    a, _, first = A.night(house(-3), "shore, both", {"warm_air_1": "stuck on warm"}, hours=2, each=BAD["unit_1"]); assert "unit_1" in a.c[0].lamps
    a, _, first = A.night(house(-12, t_room=17), "shore, both", {"warm_air_1": "stuck on warm"}, hours=9, each=fails(1, {"heatpump": "runs, does nothing", "garden_unit": "dead"})); assert first and "bed" in a.c[0].lamps and "unit_1" not in a.c[0].lamps, a.h.t_room


def test_a_flat_main_battery_sounds_both_chains():
    a, _, _ = A.night(house(-5), "shore, both", {"main battery": "flat"}, hours=.1); assert all(x.sound for x in a.c)


def test_untested_the_frost_thermostats_arm_it_and_the_lamps_stay_dark():
    a, green, first = A.night(house(-3), "shore, both", hours=2, tested=False, each=BAD["shore"]); assert green == (False, False) and first
    a, green, first = A.night(house(-3), "shore, both", {"frost_1": "reads warm"}, hours=2, tested=False, each=BAD["shore"]); assert not a.c[0].sound and a.c[1].sound


def test_the_wrong_knob_is_the_stricter_one():
    assert A.night(house(-5), "battery, both", hours=.1)[1] == (False, False)


def test_the_button_is_quiet_for_ten_minutes_and_a_new_cause_sounds_at_once():
    a, _, _ = A.night(house(-3), "shore, both", hours=1.2, each=BAD["shore"]); go = lambda s: [(a.h.step(10.), a.step(10.)) for _ in range(s // 10)]; assert a.sound
    a.btn = {1: True, 2: True}; go(20); a.btn = {}; go(300); assert not a.sound and a.c[0].lamps; a.h.t_room = 12.0; go(20); assert a.sound; a.btn = {1: True, 2: True}; go(20); assert not a.sound; go(650); assert a.sound, "a stuck button counts once"


def test_it_never_falls_silent_by_itself():
    a, _, _ = A.night(house(-3), "shore, both", hours=8, each=BAD["unit_2"]); assert a.sound and "unit_2" in a.c[0].lamps


def test_the_key_mutes_only_after_its_siren_and_somebody_inside_cancels_it():
    a, _, _ = A.night(house(-3), "shore, both", hours=1.2, each=BAD["shore"]); h = a.h; go = lambda s: [(h.step(5.), a.step(5.)) for _ in range(s // 5)]
    a.key = h.key = True; go(60); assert a.sound and h.act["siren"]; h.btn["inside"] = True; go(5); h.btn["inside"] = False; go(300); assert a.sound and not h.key_empty
    h.key = False; go(10); h.key = True; go(200); assert h.key_empty and not a.sound and a.c[0].lamps


def test_no_controller_can_silence_it():
    h = house(-3); h.faults = {n: "unplugged" for n in H.L.CONTROLLERS}; h.server = False; a, _, _ = A.night(h, "shore, both", hours=1.5, each=BAD["shore"]); assert a.c[0].sound and a.c[1].sound
