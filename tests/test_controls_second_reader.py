# SPDX-License-Identifier: GPL-3.0-or-later
"""Alarm rules of 2026-12-25, tried by somebody who did not write the program. Each test is one breaking sequence of
reports/gate-3/controls-2-second-reading.md; its letter or number stands in the docstring. They look at what the PROGRAM asks for
(`h.out`), because in the simulated house the stop relays hide a wrong wish. Not covered: what the stop relays do in a power cut (K),
since the simulated house keeps their memory through one. SIMULATED, no expert has read this."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "sim/controls"), str(ROOT / "software/control")]
import control_house as H  # noqa: E402
L = H.L
# Names proposed here for wires that do not exist yet. Rename them here when the program chooses others.
CASE_WET, CONTACTOR = "batt_wet_a", "contactor_a_closed"
KINDS = ("smoke", "co", "batt_gas", "refr")


def ring(h, kind, on=True):
    if kind == "refr": h.refr["garden"] = on
    elif kind == "smoke": h.smoke_at[1] = on            # one sensor of three: the case in which heat came back by itself
    else: setattr(h, kind, on)
    return h


def press(h): h.btn["alarm"] = True; h.run(3); h.btn.pop("alarm"); return h.run(3)
def words(h): return [a for a in h.bus.d["alarms"][0]]
def also(h, **more): old = h.sense; h.sense = lambda: {**old(), **more}; return h
def leave_now(h): return [a for a in words(h) if L.level(a) == 3 and any(w in a.upper() for w in ("LEAVE", "GET OUT", "GOES OUTSIDE"))]


def asks(h, kind="batt_gas"):
    """Everything the program wants to have running that may not run in this alarm."""
    c, p = h.out["CLM"], h.out["PWR"]
    air = [k for k in ("fan1", "fan2", "bed_fan", "dehum", "hood_ok", "shower_ok", "mush_ok", "garden_follows_rooms") if c[k]] + ["hob"] * bool(p["hob_ok"])
    return air + ([] if kind == "co" else ["room unit"] * (c["hp"] != "off") + ["garden unit"] * bool(c["garden_unit"]))      # climate has not said whether carbon monoxide stops the units


def cold(**k): return H.House(**{**dict(t_out=0, t_room=15, hour=12, soc=1.0), **k}).run(60)
def hot(**k): return H.House(**{**dict(t_out=35, t_room=26, hour=12, soc=1.0, sun_w=lambda now: 1500.), **k}).run(60)


def test_the_helpers_see_a_house_that_runs():
    h = cold(); assert {"fan1", "bed_fan", "hob", "room unit", "garden unit"} <= set(asks(h)) and not leave_now(h)


# --- 1: battery gas
@pytest.mark.parametrize("who,what", [("PWR", "hot_water"), ("PWR", "charge"), ("PWR", "comfort_a"), ("PWR", "comfort_b"), ("PWR", "inverter_a"), ("PWR", "inverter_b"), ("PWR", "hob_ok"), ("GDN", "lamps_a"), ("GDN", "lamps_b"), ("GDN", "doser"), ("GDN", "flood")])
def test_battery_gas_switches_everything_off(who, what):
    """1a. Inverters may go last, so two minutes are given."""
    h = ring(cold(), "batt_gas").run(120); assert not h.out[who][what]


@pytest.mark.parametrize("kind", ["batt_gas", "refr"])
def test_gas_switches_no_room_lamps_on(kind):
    """1b. A lamp that burns on makes no spark, the switch does."""
    h = ring(cold(), kind).run(10); assert not h.out["PNL"]["lights_on"]


def test_battery_gas_starts_no_fan_at_the_battery():
    """1b. None until a fire engineer decides."""
    h = ring(cold(), "batt_gas").run(10); assert not h.out["PNL"]["bay_fan"] and not h.act["bay_fan"]


def test_battery_gas_starts_no_screen_motor_when_the_rooms_get_hot():
    """1b."""
    h = hot(); before = [h.out["CLM"][k] for k in ("screens", "screen_garden")]; ring(h, "batt_gas").run(10); h.t_room = h.t_mass = 29.5; h.run(1200, 5)
    assert [h.out["CLM"][k] for k in ("screens", "screen_garden")] == before


def test_a_lost_gas_signal_counts_as_gas():
    """1c."""
    h = cold(); h.faults["batt_gas"] = None; h.run(30); assert not asks(h) and not h.out["PNL"]["bay_fan"] and leave_now(h)


# --- 2: smoke
def test_heat_never_comes_back_by_itself_after_smoke():
    """2. In an empty house too, and the message says what that means."""
    h = ring(cold(knob="AWAY", people=0, t_room=9), "smoke").run(60); ring(h, "smoke", False).run(3 * 3600, 10)
    assert not asks(h) and h.hp == "off" and not h.act["garden_unit"]; assert any("freeze" in a.lower() for a in words(h))


def test_the_program_stops_heat_in_smoke_when_the_stop_relay_says_it_did_not_trip():
    """2. The second layer must not hang on the first."""
    h = cold(); h.faults["heat_stop"] = False; h.smoke = True; h.run(10); assert not asks(h)


def test_smoke_alone_tells_everybody_to_leave():
    """H."""
    h = ring(cold(), "smoke").run(10); assert any("SMOKE" in a.upper() for a in leave_now(h))


# --- 3: carbon monoxide
def test_carbon_monoxide_stops_every_fan_in_the_program():
    """3."""
    h = ring(cold(), "co").run(10); assert not asks(h, "co") and not h.out["CLM"]["damper"]


def test_carbon_monoxide_stops_every_fan_by_relay_with_all_controllers_dead():
    """3."""
    h = cold(); h.faults = {n: "unplugged" for n in L.CONTROLLERS}; ring(h, "co").run(10); assert not h.act["fan"] and not h.act["bed_fan"]


def test_low_carbon_monoxide_for_an_hour_stops_the_fans_too():
    """3."""
    h = cold(); h.co_ppm = 12.0; h.run(3700, 5); assert h.nvm["PNL"]["emergency"] == ["co"]; assert not asks(h, "co")


def test_no_reset_at_34_ppm():
    """3b."""
    h = cold(); h.co_ppm = 40.0; h.run(60); assert h.nvm["PNL"]["emergency"] == ["co"]; h.co_ppm = 34.0; press(h); assert h.nvm["PNL"]["emergency"] == ["co"]


def test_no_reset_with_a_dead_carbon_monoxide_meter():
    """3b. A dead meter does not read 0."""
    h = cold(); h.co_ppm = 40.0; h.run(60); h.faults = {"co_meter_rooms": "dead", "co_meter_bed": "dead"}; press(h); assert h.nvm["PNL"]["emergency"] == ["co"]


def test_clean_air_can_be_reset_at_once_whatever_the_eight_hour_average_says():
    """F. With the fans off in carbon monoxide, a reset that is refused for hours leaves the house without air."""
    h = cold(); h.co_ppm = 200.0; h.run(1800, 5); h.co_ppm = 0.0; h.run(600, 5); press(h); h.run(60); assert h.nvm["PNL"]["emergency"] == [] and h.out["CLM"]["fan1"]


# --- 4, B, C: what the panel tells people while an alarm stands
@pytest.mark.parametrize("kind", KINDS)
def test_nobody_is_sent_to_the_garden_doors_or_the_doorway_fan_in_an_alarm(kind):
    """4 and B. Also after the sensors have gone quiet, because only a person ends the alarm."""
    h = ring(hot(), kind).run(30); ring(h, kind, False); h.t_room = h.t_mass = 29.5; h.run(30); assert not h.out["CLM"]["garden_follows_rooms"]
    said = [a for a in words(h) if "Open the garden doors" in a or "start the doorway fan" in a]; assert not said


@pytest.mark.parametrize("kind", KINDS)
def test_nobody_is_told_to_air_the_house_in_an_alarm(kind):
    """C. Out, no airing."""
    h = ring(cold(), kind).run(3000, 5); assert not [a for a in words(h) if "open a window" in a.lower()]


# --- 5: a live post
@pytest.mark.parametrize("soc", [.33, .24, .14])
def test_at_a_live_post_the_house_heats_down_to_12_percent(soc):
    """5."""
    h = H.House(t_out=-10, t_room=18, hour=12, soc=soc); h.shore = True; h.faults = {f"soc_{m}_{x}": soc for m in ("bms", "shunt") for x in "ab"}; h.run(300)
    assert h.out["PWR"]["room_unit"] and h.out["CLM"]["hp"] == "heat" and h.out["CLM"]["garden_unit"]


# --- 6: 30 degC
@pytest.mark.parametrize("living,bed", [(29.0, 34.0), (34.0, 29.0)])
def test_any_room_over_30_sends_everybody_out_within_a_minute(living, bed):
    """6. SAF-21: any room."""
    h = hot(); h.faults = {"t_room1": living, "t_room2": bed}; h.run(65); assert any("EVERYONE LEAVE" in a for a in words(h))


# --- 7 and 8: the battery itself
def test_water_in_the_battery_case_wakes_people_and_stops_charging():
    """7."""
    h = also(H.House(t_out=20, hour=2.0, sun_w=lambda now: 500.), **{CASE_WET: True}).run(15); assert leave_now(h) and h.act["danger"] and not h.out["PWR"]["charge"]


def test_a_half_that_drops_out_wakes_people_on_a_warm_night():
    """8. Everybody out first; "seen" cannot make it quiet."""
    h = H.House(t_out=20, hour=2.0).run(60); also(h, **{CONTACTOR: False, "soc_bms_a": None, "soc_shunt_a": None, "volts_a": None}).run(15); h.btn["seen"] = True; h.run(5)
    assert leave_now(h) and h.act["danger"]


# --- A, E, I, J: what makes an alarm disappear without a person
@pytest.mark.parametrize("kind", KINDS)
def test_a_silent_panel_does_not_bring_air_heat_or_the_hob_back(kind):
    """A. The most dangerous one."""
    h = ring(cold(), kind).run(10); ring(h, kind, False).run(5); h.faults["PNL"] = "unplugged"; h.run(60); assert not asks(h, kind)


def test_a_silent_panel_without_an_alarm_takes_no_fresh_air():
    """The other side of A: a panel that dies in a healthy house must stop neither air nor heat."""
    h = cold(); h.faults["PNL"] = "unplugged"; h.run(120); assert {"fan1", "bed_fan", "room unit"} <= set(asks(h))


def test_a_silent_panel_and_a_quiet_leak_do_not_open_the_garden():
    """A with 4: the room unit is out, so the garden would be asked to follow the rooms."""
    h = ring(cold(), "refr").run(10); ring(h, "refr", False); h.faults = {"heatpump": "dead", "PNL": "unplugged"}; h.run(60); assert not h.out["CLM"]["garden_follows_rooms"]


@pytest.mark.parametrize("kind", KINDS)
def test_nothing_starts_after_a_power_cut_before_the_panel_has_spoken(kind):
    """I. All controllers start anew, only their lasting memory is left."""
    h = ring(cold(), kind).run(10); ring(h, kind, False).run(5); h.ctl = {n: k(h.nvm[n]) for n, k in L.CONTROLLERS.items()}; h.bus = L.Bus(); seen = []
    for _ in range(5): h.run(1); seen += asks(h, kind)
    assert not seen


@pytest.mark.parametrize("kind", ["smoke", "batt_gas"])
def test_an_alarm_whose_wire_is_lost_cannot_be_reset(kind):
    """E. The detector burns, somebody presses reset."""
    h = ring(cold(), kind).run(10); ring(h, kind, False); h.faults[kind] = None; h.run(5); press(h); assert kind in h.nvm["PNL"]["emergency"]


@pytest.mark.parametrize("kind", ["smoke", "batt_gas", "refr"])
def test_a_jammed_reset_button_does_not_lift_the_stop_relays(kind):
    """J. The relays, too, may only believe the moment of pressing."""
    h = cold(); h.btn["alarm"] = True; h.run(5); ring(h, kind).run(10); assert h.fan_stop; ring(h, kind, False).run(60); assert h.fan_stop


# --- L, M, N
def test_smoke_outside_still_ends_after_a_clock_that_starts_at_zero():
    """L."""
    h = cold(people=0); h.btn["smoke_out"] = True; h.run(5); h.btn = {}; h.run(60); h.faults["CLM"] = ("clock", 0); h.run(3700, 5); assert any("AIR IS USED UP" in a for a in words(h))


def test_the_30_minutes_without_cooling_do_not_start_anew_after_a_power_cut():
    """M. 25 minutes, a cut that sets the clock to zero, 10 more."""
    h = hot(); h.faults = {"heatpump": "dead", "t_room1": 28.6, "t_room2": 28.6}; h.run(1500, 5); h.faults["CLM"] = ("clock", 0); h.run(600, 5); assert any("EVERYONE LEAVE" in a for a in words(h))


def test_an_alarm_on_the_road_starts_no_heat_and_no_air():
    """N."""
    h = H.House(knob="TRAVEL", people=0, t_out=0, t_room=5, hour=12).run(30); assert not h.out["CLM"]["fan1"]; ring(h, "co").run(30); assert not asks(h)


def test_the_server_may_not_ask_for_away():
    """Decided 2026-12-25."""
    assert L.gateway({"server_ask": "AWAY"}, "server") is None and L.gateway({"server_ask": "SAVER"}, "server")
