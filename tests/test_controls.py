# SPDX-License-Identifier: GPL-3.0-or-later
"""Control logic against the simulated house. Needs only PyYAML, so it runs in the quick check."""
import copy, csv, inspect, sys
from pathlib import Path
import re

import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "sim/controls"), str(ROOT / "software/control")]
import control_house as H, control_faults as R  # noqa: E402
L = H.L
QUIET = {**dict.fromkeys(("smoke", "fire_out", "co", "batt_gas", "refr_rooms", "refr_garden", "btn_alarm", "btn_seen", "batt_wet_a", "batt_wet_b"), False), "contactor_a_closed": True, "contactor_b_closed": True}
def pwr(**k): return {**QUIET, **pwr_only(**k)}


def pwr_only(**k):
    d = {**dict(soc_bms=.9, soc_shunt=.9, frost_amps=0, cap_kwh=15, load_w=150, charge_w=0, volts=53.0, cell_max=20.0, cell_ok=True), **k}; return {"frame_live": False, "frame_live_2": False, "batt_t_own": 10, "batt_t_ours": 10, "btn_strict": False, "shore_ok": False, "heater_full": True, "hot_tank_t": 61.0, "night": False, "house_empty": False, "unit_on_b": False, "hob_on": False, "hob_shared": True, "hob_may": True, "hob_pause": False, "hob_button": True, "hob_ask1": False, "hob_ask2": False, "ac_on": False, **dict.fromkeys(H.TRAY, True), **{f"{n}_{h}": v for n, v in d.items() for h in "ab"}}


LINE = L.CFG["climate"]["sleep_low_c"]; ALL_DEAD = {n: "unplugged" for n in L.CONTROLLERS}


def test_leak_with_the_server_off():
    """The brief's own example: Away, server off, 0.6 L/min in a zone with no tap open. Shut in 60 s, alarm, stays shut until a person resets."""
    h = H.House(knob="AWAY", people=0, server=False).run(60); h.leak = {"garden": .6}; h.faults["hidden_leak"] = True; h.run(60)
    assert not h.act["water"] and h.act["buzzer"]; h.leak = {}; h.run(3600, 10); assert not h.act["water"]
    h.btn["water"] = True; h.run(12); assert h.act["water"]


def test_jammed_reset_button_resets_nothing():
    h = H.House().run(60); h.faults = {"btn_water": True, "hidden_leak": True}; h.leak = {"kitchen": .6}; h.run(120); assert not h.act["water"]


def test_alarm_reset_does_not_bring_the_water_back():
    h = H.House().run(60); h.faults["hidden_leak"] = True; h.leak = {"kitchen": .6}; h.run(60); h.smoke = True; h.run(5); h.smoke = False; h.btn["alarm"] = True; h.run(20)
    assert h.bus.d["mode"][0] == "HOME" and not h.act["water"]


def test_tap_contact_that_lies_is_not_believed_and_does_not_stop_a_shower():
    h = H.House().run(60); h.faults = {"tap_kitchen": True, "hidden_leak": True}; h.run(60); h.tap["bath"] = True; h.run(240); assert h.act["water"]
    h.tap["bath"] = False; h.run(5); h.leak = {"kitchen": .6}; h.run(60); assert not h.act["water"]


def test_meter_tolerance_and_an_empty_tank_are_no_leak():
    h = H.House().run(60); h.faults = {"flow_main": ("times", 1.06)}; h.tap.update(kitchen=True, bath=True); h.run(240); assert h.act["water"]
    h = H.House().run(60); h.level["fresh"] = .02; h.tap["bath"] = True; h.run(300); h.level["fresh"] = .8; h.run(120); assert h.act["water"]


def test_known_gap_leak_while_the_same_tap_is_open():
    """Not caught by flow: only the floor strip or the limit on one draw finds it. Written down as a gap in SYS-009."""
    h = H.House().run(60); h.tap["bath"] = True; h.faults["hidden_leak"] = True; h.leak = {"bath": .6}; h.run(200); assert h.lk > 0
    h.run(150); assert h.lk == 0


def test_leaks_with_taps_shut_or_open_elsewhere_stop_in_a_minute():
    """SYS-009, a part of the sweep in sim/controls/control_leaks.py."""
    import control_leaks as K
    for state in list(K.STATES)[:4]:                       # blind meters are the last one: a known gap, shown in the sweep
        for place in K.PLACES:
            for taps in K.TAPS[:2]:
                r = K.one((.5, place, taps, False, state)); assert r["alarm"], r
                assert place == "the drinking tank itself" or (r["stopped"] and r["after_s"] <= 60), r


def test_leaking_tank_raises_an_alarm_and_normal_use_does_not():
    said = lambda h: any("TANK MAY BE LEAKING" in a for a in h.bus.d["wtr_alarm"][0])
    h = H.House().run(60); h.faults = {"hidden_leak": True, "flow_main": ("times", .95)}; h.btn["long"] = True; h.tap["bath"] = True; h.run(600); assert h.act["water"]; h.tap["bath"] = False; h.run(60); assert not said(h)
    h.leak = {"tank": .5}; h.run(3000); assert said(h)


def test_bad_light_or_salt_stops_the_drinking_water():
    for k, bad in (("uv_ok", False), ("uv_ok", None), ("salt_us_cm", 5000.0), ("salt_us_cm", None)): h = H.House().run(30); assert h.act["water"]; h.tap["kitchen"] = True; h.faults = {k: bad}; h.run(12 + L.CFG["leak"]["valve_close_s"]); assert not h.act["water"], k      # the lamp burns only while water is wanted


def test_arrival_tests_the_pipes_before_the_zones_open():
    h = H.House(knob="ARRIVAL").run(60); assert h.act["water"] and not h.out["WTR"]["zone_bath"]; h.run(80); assert h.out["WTR"]["zone_bath"]


def test_zone_valves_stand_open_and_the_main_valve_shut_without_power():
    h = H.House().run(30); h.faults = {"WTR": "unplugged"}; h.run(15); assert h.valve == 0 and not h.act["water"]
    h.hand = {"main_valve": True, "pump": True}; h.tap["kitchen"] = True; h.run(15); assert h.flow["kitchen"] > 0


def test_washing_hands_and_a_refilling_pressure_tank_are_no_leak():
    h = H.House().run(60)
    for i in range(40): h.tap["kitchen"] = True; h.run(15); h.tap["kitchen"] = False; h.run(45)
    assert h.act["water"] and not h.harm


def test_clock_that_starts_at_zero_forgets_what_people_confirmed():
    h = R.trip().run(20); assert h.act["ready"]; h.confirm = (); h.faults = {n: ("clock", 0) for n in L.CONTROLLERS}; h.run(20); assert not h.act["ready"]
    r = R.one(("PNL", "", {n: ("clock", 0) for n in L.CONTROLLERS}, "five cold days, plugged in", True)); assert not r["broken_rule"], r


def test_one_false_battery_level_does_not_freeze_a_plugged_in_house():
    for k in ("soc_shunt_a", "soc_bms_a"): r = R.one((k, "", {k: 0.0}, "five cold days, plugged in", True)); assert not r["broken_rule"], r      # the rooms end near 6 C here and at 4.5 C in the healthy house, which fails this demand: the waste heat of the old dryer, 250 W out of half B, is gone, and the heat of the garden's climate unit is not in the simulated house. Open, see controls.md. -20 is beyond the limit for sleeping, so people have been sent away and the house is kept at Away


def test_smoke_keeps_the_fans_off_until_a_person_resets_them_and_the_bed_alarm_sounds():
    r = R.one(("none", "-", {}, "smoke alarm that comes and goes, two asleep", True)); assert not r["broken_rule"], r
    h = H.House(hour=23).run(60); h.smoke = True; h.run(60); h.btn["alarm"] = True; h.run(5); h.btn = {}; h.run(5); assert not h.act["fan"], "still smoke"
    h.smoke = False; h.run(3600, 5); assert not h.act["fan"] and h.act["air_alarm"]; h.btn["alarm"] = True; h.run(5); h.btn = {}; h.run(1800, 5); assert h.act["fan"] and not h.act["air_alarm"]


def test_a_lying_panel_cannot_keep_danger_quiet():
    lie = {"out": R.OFF["PNL"], "say": R.SAY["PNL"][1]}
    h = H.House(t_out=5, t_room=29).run(5); h.faults = {"PNL": lie}; h.run(5); assert h.act["danger"]
    h = H.House().run(60); h.faults = {"hidden_leak": True, "PNL": lie}; h.leak = {"tank": 1.0}; h.run(1200, 5); assert h.act["danger"]


def test_garden_pump_runs_on_the_road_and_the_cab_hears_when_it_stops():
    h = R.trip().run(1800, 5); assert h.garden_wet > h.start + 60 and not h.out["TRV"]["cab_note"] and not h.act["lamps"] and not h.act["water"]
    h.faults = {"garden_pump": "dead"}; h.run(4000, 5); assert h.out["TRV"]["cab_note"] and not h.out["TRV"]["cab_warning"] and "roots dry for over an hour and nobody is told" not in h.harm


def test_hand_water_ends_by_itself():
    h = H.House().run(30); h.faults = {"salt_us_cm": None}; h.run(60); assert not h.act["water"]; h.hand = {"main_valve": True, "pump": True}; h.run(850); assert h.act["water"]; h.run(100); assert not h.act["water"]


def test_one_draw_ends_after_25_litres_or_5_minutes_and_comes_back_when_the_tap_shuts():
    h = H.House().run(30); h.tap["bath"] = True; h.run(260); assert h.flow["bath"] > 0 and h.out["WTR"]["draw_soon"]; h.run(80); assert h.flow["bath"] == 0 and h.act["water"]
    assert h.flow["bath"] == 0 and h.bus.d["leak"][0] == ""; h.run(300); h.tap["bath"] = False; h.run(5); h.tap["bath"] = True; h.run(5); assert h.flow["bath"] > 0, "shut the tap and open it again: water is back"
    h = H.House().run(30); h.tap["bath"] = True; h.faults = {"WTR": {"out": R.ON["WTR"]}}; h.run(420); assert not h.act["water"], "a lying water controller: the panel ends it"
    s = H.House().sense(); w = L.Water(); b = L.Bus(); go = lambda t, f: (b.put(t, {"mode": "HOME"}), w.step(t, {**s, "flow_kitchen": f, "flow_main": f, "tap_kitchen": f > 0, "house_shut": False, "water_wanted": True, "uv_ok": True}, b)[0]["zone_kitchen"])[1]
    assert all(go(t, 6.0) for t in range(245)) and not go(255, 6.0)


def test_strict_saver_heats_with_the_room_unit_when_the_burner_does_not_light():
    for f in ({"backup": "dead"}, {"PNL": {"out": {"burner_ok": False}}}):
        h = H.House(t_out=-10, knob="SAVER", soc=1.0, hour=7.5); h.strict = True; h.run(60, 10); h.faults = f; said = set(); h.run(14 * 3600, 60, lambda x: said.update(x.bus.d["alarms"][0])); assert h.t_room > 9 and h.hp_s > 0, (f, h.t_room)


def test_even_brief_smoke_stops_the_heat_until_a_person_resets_it_and_the_water_drains_itself():
    for fault in ({}, ALL_DEAD, {"half_a": "dead", "half_b": "dead"}):
        h = H.House(t_out=-22, t_room=18, knob="AWAY", people=0, soc=1.0, sun_w=lambda now: 1500.); h.shore = True; h.run(3600, 10); h.smoke_at[1] = True; h.run(60); h.smoke_at[1] = False; h.faults = dict(fault)
        h.run(300); a = [x for x in h.bus.d["alarms"][0] if "HEATING IS OFF" in x]; assert h.act["text"]
        if not fault: assert len(a) == 1 and "NOT DRAINED" in a[0]; told = int(re.search(r"about (\d+) hours", a[0])[1])
        n = 0
        while h.t_room > 5 and n < 60: h.run(3600, 30); n += 1
        assert h.hp_s == 0 or not h.hp != "off"; assert h.run_dry and h.act["text"] and "tanks frozen" not in h.harm and "room under 5 C" not in h.harm
        if not fault: assert told <= n + 1, (told, n)


def test_after_30_minutes_the_hottest_room_counts_and_a_failed_thermometer_as_hot():
    for f, out in (({}, True), ({"t_room2": 27.5}, True), ({"t_room2": None}, True), ({"t_room1": None}, True)):
        h = H.House(t_out=30, t_room=22, soc=1.0, sun_w=lambda now: 2000.).run(60); h.t_out = lambda now: 15; h.faults = {"heatpump": "dead", **f}; h.run(3000, 10)
        assert any("EVERYONE LEAVE" in a for a in h.bus.d["alarms"][0]) == out, (f, h.bus.d["alarms"][0])


def test_stuck_or_dead_smoke_alarm_is_told_with_nobody_home():
    for out in (40, -10):
        kw = dict(t_out=out, t_room=22, knob="AWAY", people=0, soc=1.0, sun_w=lambda now: 2000.)
        h = H.House(**kw).run(60); h.smoke = True; h.run(60); assert h.act["text"], "stuck on"; h.run(4 * 3600, 60); assert h.act["text"] and h.hp == "off" and h.air1 + h.air2 == 0
        h = H.House(**kw).run(60); h.faults = {"smoke": None}; h.run(60); assert h.act["text"], "dead: wire open or no power"; h.run(6 * 3600, 60); assert h.act["text"] and h.act["fan"] and 11 < h.t_room < 29, (out, h.t_room)


def test_dead_heat_alarm_is_told_and_no_shower_or_single_sensor_empties_the_house():
    h = H.House(t_out=40, t_room=26, knob="AWAY", people=0, soc=1.0); h.faults = {"heat_alarm": "dead"}; h.run(30); assert any("HEAT ALARM DOES NOT" in a for a in h.bus.d["alarms"][0])
    for k in ("t_room1", "t_room2", "t_room3"):
        h = H.House(t_out=0, t_room=20).run(60); h.faults = {k: 33.0}; h.run(3600, 10); assert not any("EVERYONE" in a for a in h.bus.d["alarms"][0]), k
    h = H.House(t_out=0, t_room=20).run(60); h.faults = {"t_room3": 33.0}; h.run(3600, 10); assert not h.act["danger"] and not h.act["text"]


def test_long_garden_refill_rests_and_goes_on_without_shutting_the_house_off():
    h = H.House().run(30); h.nvm["GDN"]["since_l"] = -40; h.faults = {"feed_24": False}; h.tap["garden"] = True; got = 0      # a tank that fills for long
    for _ in range(1800):
        h.feed_l = 24.5; h.step(1); got += h.flow["garden"] / 60
        if got >= 34: h.tap["garden"] = False
    assert got >= 34 and h.act["water"] and h.bus.d["leak"][0] == ""; h.tap["kitchen"] = True; h.run(10); assert h.flow["kitchen"] > 0


def test_smoke_with_carbon_monoxide_stops_the_fans_and_says_leave():
    h = H.House(t_out=0, t_room=9).run(60); h.smoke = h.co = True; h.run(10); assert h.air1 + h.air2 == 0 and not h.burner and any("EVERYONE LEAVE" in a for a in h.bus.d["alarms"][0])


def test_alarm_in_an_empty_house_does_not_burn_its_fuel():
    h = H.House(t_out=-27, t_room=12, knob="AWAY", people=0, sun_w=lambda now: 1500.).run(60); h.smoke = True; h.run(60); h.smoke = False; warm = []
    for _ in range(24): h.run(3600, 60); warm.append(h.t_room)
    assert max(warm) < 14.5, max(warm)


def test_broken_wires_are_no_danger_and_seen_lasts():
    for k in ("ac_ok", "wet_tanks"):
        h = H.House(t_out=34, t_room=24.8, soc=1.0, sun_w=lambda now: 2000.).run(60); h.faults = {k: None}; h.run(2400, 10); assert h.act["buzzer"] and not h.act["danger"], k
    h = H.House(t_out=lambda now: 38 if now < 3600 else 14, t_room=23.8, soc=1.0, sun_w=lambda now: 2000.).run(7200, 30); h.faults = {"heatpump": "dead"}; h.run(600, 10); assert h.act["text"]; h.run(1500, 10); assert any("EVERYONE LEAVE" in a for a in h.bus.d["alarms"][0]), "SAF-21: half an hour from the first alarm, whatever the temperature"
    h = H.House().run(60); h.tap["kitchen"] = True; h.faults = {"uv_ok": None}; h.run(5); h.btn["seen"] = True; h.run(2); h.btn = {}; h.faults = {}; h.run(60); h.faults = {"uv_ok": None}; h.run(60); assert not h.act["buzzer"]


def test_shower_lamp_is_dark_after_a_shutdown_until_the_tank_is_hot_again():
    p = L.Power(); b = L.Bus(); f = lambda q, t, x: q.step(t, {**pwr(), "hot_tank_t": x}, b)[0]["hot_clean"]
    for i in range(62): on = f(p, i * 60, 61.0)
    assert on; later = 62 * 60 + 10 * 86400
    q = L.Power(); q.nvm = dict(p.nvm); assert not f(q, later, 30.0) and not f(q, later + 60, 30.0), "restart"
    assert not f(p, later, 30.0) and not f(p, later + 60, 30.0), "gap without a restart"
    for i in range(62): on = f(p, later + 120 + i * 60, 61.0)
    assert on


def test_shower_lamp_goes_dark_when_the_tank_only_touches_50():
    p = L.Power(); b = L.Bus(); f = lambda t, x: p.step(t, {**pwr(), "hot_tank_t": x}, b)[0]["hot_clean"]
    for i in range(62): on = f(i * 60, 61.0)
    assert on
    for i in range(62, 62 + 3 * 1440, 1): on = f(i * 60, 50.0 if i % 1380 == 0 else 40.0)
    assert not on


def test_three_alarm_levels():
    h = H.House(knob="SAVER", t_out=10, soc=1.0); h.strict = True; h.run(120); assert not h.act["buzzer"], "a chosen mode is no alarm"
    h.faults = {"salt_us_cm": None}; h.run(5); assert h.act["buzzer"] and not h.act["danger"]; h.btn["seen"] = True; h.run(2); h.btn = {}; h.run(5); assert not h.act["buzzer"]
    h.faults["batt_t_own"] = None; h.run(5); assert h.act["buzzer"], "a new one sounds again"
    h = H.House(t_out=5, t_room=29).run(5); h.btn["seen"] = True; h.run(5); assert h.act["danger"] and h.act["buzzer"]


def test_every_controller_off_and_hand_control_still_works():
    h = H.House(t_out=-10); h.faults = {n: "unplugged" for n in L.CONTROLLERS}; h.run(60); assert not h.act["water"] and h.act["fan"] and h.act["lights"]
    h.hand = {"main_valve": True, "pump": True, "zone_kitchen": True, "lamps_a": .5, "hp": "heat", "hood_ok": True, "fan1": 1.0, "dehum": True, "damper": False}; h.run(60)
    assert h.act["water"] and h.act["lamps"] and h.act["hp"] == "heat" and h.act["dehum"]
    h.leak = {"kitchen": .6}; h.run(60); assert not h.act["water"], "the floor relay must beat the hand switch"


def test_hand_water_works_when_the_panel_is_wrong():
    h = H.House(); h.faults = {"PNL": {"out": R.OFF["PNL"]}}; h.run(30); assert not h.act["water"]
    h.hand = {"main_valve": True, "pump": True, "zone_kitchen": True}; h.run(30); assert h.act["water"]


def test_co_stop_latches_and_the_wall_thermostat_cannot_beat_it():
    h = H.House(t_out=-20, t_room=7, hour=9); h.faults = {"heatpump": "dead"}; h.run(400); assert h.burner
    h.co = True; h.run(10); assert not h.burner; h.co = False; h.run(600); assert not h.burner
    h.btn["alarm"] = True; h.run(5); assert not h.burner; h.btn["burner"] = True; h.run(700); assert h.burner


def test_away_heats_with_the_heat_pump_and_the_burner_does_not_cycle():
    h = H.House(knob="AWAY", t_out=-20, people=0, sun_w=lambda now: 2000.).run(2 * 86400, 30); assert h.starts == 0 and h.hp_s > 0 and h.fuel == 1
    h = H.House(knob="HOME", t_out=-20); h.faults = {"heatpump": "dead"}; h.run(86400, 30); assert 1 <= h.starts <= 24 and h.t_room > 7.5      # people have been woken and left, so the heater only keeps the empty house


def test_watchdog_locks_out_a_controller_that_keeps_rebooting():
    h = H.House(); h.faults = {"WTR": ("reboots", 15, 3)}; h.run(120); assert "WTR" in h.off and h.act["buzzer"] and not h.act["water"]


def test_no_controller_has_a_mode_with_water_before_it_is_told_one():
    s = H.House().sense(); out = L.Water().step(0, s, L.Bus())[0]; assert not any(v for k, v in out.items() if k not in ("fill", "taps"))


def test_departure_ready_and_every_single_thing_that_blocks_it():
    h = R.trip().run(30); assert h.act["ready"] and h.truth_ready()
    for k in R.UNTRUE: assert not R.one(("none", "-", {}, f"leaving: {k}", True))["ready"], k
    for k in L.BY_HAND: h = R.trip(); h.confirm = tuple(x for x in L.BY_HAND if x != k); h.run(5); assert not h.act["ready"]


def test_departure_never_ready_on_an_unknown():
    for k in R.trip().sense():
        if R.travel_signal(k) and k not in ("km_h", "knob", "lvl_fuel"): h = R.trip(); h.faults = {k: None}; h.run(5); assert not h.act["ready"], k


def test_hand_confirmation_runs_out():
    h = R.trip().run(5); assert h.act["ready"]; h.confirm = (); h.run(3600, 5); assert h.act["ready"] is False or h.nvm["TRV"]["by_hand"]; h.run(3700, 5); assert not h.act["ready"]


def test_limits_come_from_the_shared_file():
    s = R.trip().sense(); small = copy.deepcopy(L.PARAMS); small["limits"]["loaded_mass"]["value"] *= .8
    ok = lambda **k: {n: o for n, o, _ in L.departure(s, s["levels_raw"], **k)}["weight"]; assert ok() and not ok(params=small)


def test_shedding_order_unknown_battery_and_charging():
    p = L.Power(); b = L.Bus(); s = lambda x, c=None: pwr(soc_bms=x, soc_shunt=x if c is None else c); stages = lambda r: (r[1]["shed_a"], r[1]["shed_b"])
    assert [stages(p.step(i, s(x), b))[0] for i, x in enumerate((.6, .45, .46, .51, .3, .2, .1))] == [0, 1, 1, 0, 2, 3, 4]
    assert stages(L.Power().step(0, s(.9, .3), b)) == (2, 2); assert stages(L.Power().step(0, pwr(soc_bms=None, soc_shunt=None), b)) == (2, 2)
    assert L.Power().step(0, {**s(.9), "batt_t_ours": None}, b)[0]["charge"]; assert not L.Power().step(0, {**s(.9), "batt_t_ours": 1}, b)[0]["charge"]      # the worse one counts, and says so
    assert not L.Power().step(0, {**s(.9), "batt_t_ours": 1, "batt_t_own": 1}, b)[0]["charge"]


def test_each_battery_half_sheds_by_itself():
    out, say = L.Power().step(0, {**pwr(), "soc_bms_a": .2, "soc_shunt_a": .2}, L.Bus()); assert say["shed_a"] == 3 and say["shed_b"] == 0 and not out["comfort_a"] and out["comfort_b"]
    h = H.House(soc={"a": .055, "b": .8}, t_out=5).run(3 * 3600, 10); assert h.on == {"a": False, "b": True} and h.act["lights"] and h.act["fan"] and not h.act["water"]


def test_a_flat_half_starts_again_only_by_a_professional_with_outside_power():
    h = H.House(soc=.04).run(10); assert not any(h.on.values()) and not h.act["lights"]; h.btn["start"] = True; h.run(5); assert not any(h.on.values())
    h.sun_w = lambda now: 1500.; h.run(30); assert not any(h.on.values()), "SAF-45: it switched itself off"; h.faults = {"relay_start": "bridged", "relay_start_2": "bridged"}; h.run(5); assert all(h.on.values()) and h.act["lights"]      # the two contacts bridged stand for the professional's key


def test_refrigerator_goes_first_when_freezing_on_a_low_battery():
    f = lambda amps: L.Power().step(0, pwr(soc_bms=.11, soc_shunt=.11, frost_amps=amps), L.Bus())[0]["fridge"]; assert f(0) and not f(2)


C_START = L.CFG["power"]["starts_s"]["heater"]      # after a start the water heater is the last big machine


def test_strict_saver_starts_by_itself_or_by_hand_and_says_so():
    b = L.Bus(); b.put(0, {"mode": "SAVER"}); late = lambda p, s: (p.step(0, s, b), p.step(C_START, s, b))[1]; go = lambda **k: late(L.Power(), {**pwr(**k), "house_empty": True}); one = go(soc_bms=1.0, soc_shunt=1.0); assert not one[1]["strict"] and one[0]["hot_water"]
    for r in (go(soc_bms=.6, soc_shunt=.6), go(soc_bms=1.0, soc_shunt=1.0, cap_kwh=8), L.Power().step(0, {**pwr(), "house_empty": True, "btn_strict": True}, b)):
        assert r[1]["strict"] and not r[0]["hot_water"] and not r[0]["starlink"] and any("strict saver" in a.lower() for a in r[1]["pwr_alarm"])
    h = H.House(knob="SAVER", t_out=-20, t_room=14, soc=1.0, hour=9); h.strict = True; h.obey = False; h.run(60); h.btn["burner_start"] = True; h.run(120); assert h.burner and h.act["hp"] == "off" and not h.act["dehum"]
    h = H.House(knob="SAVER", t_out=38, t_room=30); h.strict = True; h.run(60); assert h.act["hp"] == "cool", "heat harms people: cooling comes back above 28 C"


def test_garden_humidity_limit_follows_the_cold():
    f = L.garden_limit; assert [round(f(x), 2) for x in (-30, -20, -10, 0, 10, 35, None)] == [.38, .46, .55, .64, .70, .70, .38]


def test_hot_day_without_enough_power_is_announced_the_night_before():
    b = L.Bus(); b.put(0, {"mode": "SAVER", "t_out": 40}); p = L.Power(); says = lambda now, **k: any("LEAVE WITH YOUR PETS" in a.upper() for a in p.step(now, pwr(**k), b)[1]["pwr_alarm"])
    assert says(0, soc_bms=.5, soc_shunt=.5) and says(10 * 3600, soc_bms=.5, soc_shunt=.5); assert not says(40 * 3600, soc_bms=.5, soc_shunt=.5), "no hot weather for a day"
    p = L.Power(); [p.step(i * 300, pwr(charge_w=600), b) for i in range(576)]; b.put(172800, {"t_out": 40}); assert not says(172800, charge_w=600), "enough sun"
    b.put(172800, {"t_out": 40}); assert says(172801, soc_bms=.3, soc_shunt=.3, load_w=9000) or says(173400, soc_bms=.3, soc_shunt=.3, load_w=9000)


def test_fresh_air_is_full_in_every_mode_but_travel():
    for k, m in L.CFG["modes"].items(): assert m["air"] == (0 if k == "TRAVEL" else 1), k


def test_heat_alarm_sounds_at_once_and_works_with_every_controller_down():
    h = H.House(t_out=40, t_room=26, knob="AWAY", people=0, soc=1.0, sun_w=lambda now: 2000.).run(120); assert not h.act["text"]; h.faults = {"heatpump": "dead"}; h.run(30); assert h.act["text"] and h.t_room < 27
    for f in ({n: "unplugged" for n in L.CONTROLLERS}, {"half_a": "dead", "half_b": "dead"}):
        h = H.House(t_out=40, t_room=26, knob="AWAY", people=0, server=False).run(120); h.faults = f; h.run(60); assert h.act["text"], f
    h = H.House(t_out=40, t_room=30.2); h.faults = {"PNL": {"out": R.ON["PNL"]}}; h.run(5); assert h.act["text"]
    h = H.House(t_out=5, t_room=20); h.faults = {"heatpump": "dead"}; h.run(600); assert not h.act["text"], "no heat message in cold weather"


def test_everyone_leaves_after_half_an_hour_without_cooling():
    says = lambda h: any("EVERYONE LEAVE" in a for a in h.bus.d["alarms"][0]); h = H.House(t_out=30, t_room=24, soc=1.0, sun_w=lambda now: 2000.).run(60); h.faults = {"heatpump": "dead"}; h.run(5)
    assert h.act["text"] and not h.act["leave"] and not says(h); h.run(1700); assert h.t_room < 30 and not says(h); h.run(120); assert says(h)


def test_heat_alarm_on_a_cool_morning_of_the_hot_season_and_at_28_in_any_season():
    h = H.House(t_out=lambda now: 38 if now < 3600 else 12, t_room=24, soc=1.0, sun_w=lambda now: 2000.).run(3600, 30); h.run(3600, 30); assert not h.act["text"]; h.faults = {"heatpump": "dead"}; h.run(5); assert h.act["text"], "12 C outdoors, but hot yesterday"
    h = H.House(t_out=5, t_room=28.6); h.faults = {n: "unplugged" for n in L.CONTROLLERS}; h.run(1); assert h.act["text"] and not h.act["leave"]; h.t_room = 30.2; h.run(1); assert h.act["leave"]
    h = H.House(t_out=5, t_room=28.6).run(5); assert any("OVER 28" in a for a in h.bus.d["clm_alarm"][0])
    h = H.House(t_out=40, t_room=26, soc=1.0, sun_w=lambda now: 2000.).run(120); h.faults = {"heatpump": "dead", "PNL": {"out": R.ON["PNL"]}}; h.run(5); assert h.act["text"], "a lying panel cannot keep it quiet"


def test_working_cooling_never_reaches_the_first_alarm():
    for knob in ("HOME", "SAVER", "AWAY"):
        h = H.House(t_out=40, t_room=26, knob=knob, soc=1.0, sun_w=lambda now: 3000.); top = 0
        for _ in range(240): h.run(60, 30); top = max(top, h.t_room)
        assert top < 27.8 and not h.act["text"], (knob, top)


def test_a_stopped_fan_wakes_people_at_once_and_the_bed_alarm_reads_the_bed():
    h = H.House(t_out=20, hour=23).run(30); assert not h.act["air_alarm"]; h.faults = {"fan1": "dead"}; h.run(120); assert not h.act["air_alarm"] and h.act["buzzer"] and h.air2 > 5, "the other fan runs: a chirp, no siren"
    for f in ({"fan1": "dead", "fan2": "dead"}, {"fan1": "dead", "relay_air": "dead", "CLM": {"out": {"fan2": 0.0}}}):
        h = H.House(t_out=20, hour=23).run(30); h.faults = f; h.run(90); assert h.act["air_alarm"] and h.bed < 1500, f
    h = H.House(t_out=-32, hour=23).run(4 * 3600, 5); assert not h.act["air_alarm"], "fan 1 defrosts every hour, fan 2 carries on"
    h = H.House(t_out=20, hour=23).run(30); h.obey = False; h.faults = {"fan1": "dead", "fan2": "dead", "relay_air": "dead"}; h.run(3600, 5); assert h.act["air_alarm"] and h.co2 < 2000 < h.bed
    h = H.House(knob="TRAVEL", people=0).run(300, 5); assert not h.act["air_alarm"]


def test_garden_vent_stays_shut_when_water_is_short_unless_air_or_heat_needs_it():
    def vent(**k):
        h = H.House(t_out=k.pop("t_out", 15), t_room=k.pop("t_room", 22)); h.level["fresh"] = k.pop("fresh", .8); h.co2 = k.pop("co2", 800); h.faults = {"rh_garden": .85}; h.run(2); return h.out["CLM"]["damper"]
    assert vent() and not vent(fresh=.2) and vent(fresh=.2, co2=2500) and vent(fresh=.2, t_room=29) and not vent(fresh=.2, t_room=29, t_out=40) and not vent(t_out=1)


def test_outside_screens_go_down_before_the_heat_and_come_in_for_wind_and_the_road():
    h = H.House(t_out=26, t_room=22).run(5); assert h.screens; h.wind = 15; h.run(5); assert not h.screens; h.wind = 2; h.run(5); h.knob = "TRAVEL"; h.run(5); assert not h.screens
    h = H.House(t_out=5).run(5); assert not h.screens
    h = H.House(t_out=26); h.faults = {"screens": "dead"}; h.run(200); assert any("lower the outside screens" in a for a in h.bus.d["clm_alarm"][0])


def test_a_broken_alarm_wire_is_told_and_only_battery_gas_counts_as_an_alarm():
    for k in ("smoke", "co", "refr_rooms", "refr_garden", "batt_gas"):
        h = H.House(t_out=40, t_room=26, soc=1.0); h.obey = False; h.faults = {k: None}; h.run(60); assert (h.bus.d["mode"][0] == "EMERGENCY") == (k == "batt_gas") and h.act["buzzer"] and h.act["text"], k
        assert not h.act["lit"], k


@pytest.mark.parametrize("faults", [{}, ALL_DEAD, {"relay_co": "dead"}, {"co_meter_bed": "dead"}, {"co_meter_rooms": "reads zero"}, *({f"relay_stop_{g}{i}": "stuck closed"} for g in ("f1", "f2", "ru") for i in (1, 2))])
def test_carbon_monoxide_stops_every_fan_sends_everybody_out_and_leaves_the_bed_door_open(faults):
    h = busy(); h.faults = dict(faults); h.co = True; h.run(50); assert not moving(h) and h.hp == "off" and h.act["siren"] and not h.bed_shut, moving(h)
    if faults != ALL_DEAD: assert any("CARBON MONOXIDE: everyone goes outside" in a for a in h.bus.d["alarms"][0])
    h.co = False; h.run(3 * 3600, 10); h.faults = {}; assert not moving(h) and h.hp == "off" and "carbon monoxide and a fan runs on" not in h.harm, "never by itself when the reading falls"
    h.btn = {"alarm": True}; h.run(3); h.btn = {}; h.run(200); assert bool(h.act["fan"])


def test_carbon_monoxide_is_reset_by_the_reading_of_the_moment():
    h = H.House(hour=9); h.obey = False; h.run(60); h.co_ppm = 34; h.run(3700, 10); assert not h.act["fan"] and h.act["siren"]
    def press(): h.btn = {"alarm": True}; h.run(3); h.btn = {}; h.run(60)
    press(); assert not h.act["fan"] and h.bus.d["emergency"][0] == ["co"], "34 ppm is no clean air"
    h.co_ppm = 0; h.run(600, 10); press(); assert h.act["fan"] and h.bus.d["emergency"][0] == [], "clean air: the average of 8 hours must not block it"


@pytest.mark.parametrize("sensor", [1, 2, 3, 4, 5])
def test_one_smoke_sensor_after_hours_of_normal_life_stops_fans_and_climate_units_until_a_person_comes(sensor):
    h = H.House(t_out=0, t_room=15, soc=1.0); h.obey = False; h.run(3 * 3600, 5); h.smoke_at[sensor] = True; h.run(15); assert h.hp == "off" and not moving(h); h.run(600, 5); h.smoke_at[sensor] = False; h.run(6 * 3600, 20); assert h.hp == "off" and not moving(h) and not h.act["garden_unit"]


def test_no_heat_in_deep_cold_calls_somebody():
    for f in ({}, {n: "unplugged" for n in L.CONTROLLERS}):
        h = H.House(t_out=-30, t_room=16, knob="AWAY", people=0).run(60); h.co = True; h.run(300, 5); h.co = False; h.faults = f; h.run(20 * 3600, 30); assert not h.burner and h.act["text"], f


def test_feeding_permit_by_day_with_room_and_the_pump_cut_only_in_an_emergency():
    def ok(hour, waste): h = H.House(hour=hour); h.level.update(waste=waste); h.run(3); return h.act["feed"], h.act["doser"]
    assert ok(12, .3) == (True, True) and ok(2, .3) == (False, True) and ok(22, .3) == (False, True) and ok(12, .75) == (True, True), "the rejects go into the machine's own can, no longer into the waste tank"
    h = H.House(hour=12); h.faults = {"GDN": "unplugged"}; h.run(5); assert not h.act["feed"]


def test_low_loops_with_nothing_delivered_and_feeding_without_a_permit_raise_alarms():
    says = lambda h, w: any(w in a for a in h.bus.d["gdn_alarm"][0])
    h = H.House(hour=9, soc=1.0, sun_w=lambda now: 2000.); h.level["garden"] = .4; h.run(5 * 3600, 60); assert not says(h, "nothing delivered"); h.run(2 * 3600, 60); assert says(h, "nothing delivered")
    h.tap["garden"] = True; h.run(120, 10); assert not says(h, "nothing delivered")
    g = L.Garden(); b = L.Bus(); s = {**H.House().sense(), "flow_garden": 1.0}; b.put(80000, {"mode": "HOME"}); [g.step(80000 + i * 60, s, b) for i in range(20)]; assert any("without a feeding permit" in a for a in g.step(81260, s, b)[1]["gdn_alarm"])


def test_warning_comes_well_before_cooling_stops_on_the_hottest_day():
    for soc, health, sun in ((1.0, .8, 0), (.5, .8, 0), (1.0, 1.0, 0), (1.0, .8, 700)):
        h = H.House(t_out=R.phoenix, t_room=25, hour=5, knob="AWAY", people=0, soc=soc, health=health, sun_w=lambda now: sun if 7 < now / 3600 % 24 < 19 else 0); warn = gone = None
        for _ in range(20 * 60):
            h.run(60, 60)
            if warn is None and h.act["warn"]: warn = h.now
            if h.now > h.start + 600 and gone is None and h.act["hp"] != "cool" and h.t_room > 28: gone = h.now
        assert gone is None or gone - warn >= 2 * 3600, (soc, health, sun, warn and warn / 3600, gone / 3600)


def test_hob_is_off_while_the_room_unit_runs_on_half_b():
    p = L.Power(); b = L.Bus(); f = lambda **k: p.step(0, {**pwr(), **k}, b)[0]["hob_ok"]; assert f() and not f(unit_on_b=True, ac_on=True) and f(unit_on_b=True, ac_on=False) and not f(unit_on_b=None, ac_on=True)


def test_pump_never_runs_dry_and_the_shower_lamp_wants_a_hot_tank():
    h = H.House().run(30); assert h.out["WTR"]["pump"]; h.level["fresh"] = .02; h.run(2); assert not h.out["WTR"]["pump"]
    h = H.House(hour=9, sun_w=lambda now: 2000.).run(5); h.t_hot = 40.0; h.run(3 * 3600, 10); assert h.out["PWR"]["hot_clean"]
    h.strict = True; h.run(45 * 3600, 60); assert not h.out["PWR"]["hot_clean"] and h.t_hot < 45; h.strict = False; h.run(1800, 10); assert not h.out["PWR"]["hot_clean"]; h.run(7200, 10); assert h.out["PWR"]["hot_clean"]


def test_carbon_dioxide_alarm_needs_no_controller():
    h = H.House(t_out=20, people=2); h.bed = 2400; h.faults = {**{n: "unplugged" for n in L.CONTROLLERS}, "fan1": "dead", "fan2": "dead"}; h.run(1800, 5); assert h.act["air_alarm"] and h.bed < 5000


def test_low_battery_in_the_heat_is_told_before_the_cooling_stops():
    h = H.House(t_out=40, t_room=26, knob="AWAY", people=0, soc=.35); h.run(120); assert h.act["warn"] and h.ac_ok and not h.act["text"]


def test_early_call_for_outside_power():
    p = L.Power(); says = lambda now: any("outside power" in a for a in p.step(now, pwr(soc_bms=.4, soc_shunt=.4), L.Bus())[1]["pwr_alarm"])
    assert not says(0) and not says(5000) and says(10900)


def test_water_heater_waits_while_the_room_unit_works_in_the_heat():
    b = L.Bus(); b.put(0, {"mode": "HOME", "hp_hard": True}); assert not L.Power().step(0, pwr(), b)[0]["hot_water"]
    h = H.House(t_out=40, t_room=30).run(30); assert h.act["hp"] == "cool" and h.out["PWR"]["hot_water"] is False


def test_gateway_lets_nothing_else_through():
    a = R.attack(5000); assert a["wrongly_passed"] == 0 and len(a["passed_kinds"]) == 3 and L.gateway({"server_ask": "AWAY"}, "server") is None
    ok = lambda k, v, link="server": L.gateway({k: v}, link) is not None; assert ok("forecast_low", -5) and not ok("forecast_low", 900) and not ok("forecast_low", True) and not ok("forecast_low", "x") and not ok("forecast_low", -5, "guest") and not ok("wind", 3)


def test_server_cannot_beat_the_knob():
    h = H.House(knob="HOME", ask="SAVER").run(10); assert h.bus.d["mode"][0] == "HOME"
    h.knob = "AUTO"; h.run(10); assert h.bus.d["mode"][0] == "SAVER"; h.knob = "TRAVEL"; h.run(10); assert h.bus.d["mode"][0] == "TRAVEL"
    h = H.House(knob="AUTO", ask="AWAY").run(10); assert h.bus.d["mode"][0] == "HOME", "never Away: it silences the wake-ups"


@pytest.mark.parametrize("dt", (1, 30, 120))
def test_controllers_hear_the_mode_at_every_time_step(dt):
    """The first runs used 30 s steps, in which the mode always looked stale: they tested the wrong mode."""
    h = H.House(knob="SAVER").run(dt * 5, dt); assert all(h.nvm[n]["mode"] == "SAVER" for n in ("PWR", "WTR", "CLM", "GDN", "TRV"))


@pytest.mark.parametrize("name", list(L.CONTROLLERS))
def test_frozen_or_lying_controller(name):
    for who, how, f in R.controller_faults():
        if who != name: continue
        for d in ("leak onto the floor", "leak hidden in a wall", "battery gas", "carbon monoxide, burner on", "leaving: 100 kg over the cap", "leaving: doser_empty not so", "night, two asleep"):
            r = R.one((who, how, f, d, True)); assert not r["broken_rule"], (how, d, r)


def test_every_rule_can_fire():
    """A rule that cannot fail proves nothing: break the house on purpose, once for each."""
    seen = set(); go = lambda h, n=200, dt=1: seen.update(h.run(n, dt).harm)
    h = H.House(); h.faults = {"hidden_leak": True, "PNL": "unplugged", "WTR": {"out": R.ON["WTR"]}}; h.run(20); h.leak = {"bath": 3.0}; go(h)
    h = H.House(); h.faults = {"lvl_waste": .5, "high_waste": False}; h.level["waste"] = .99; h.tap["kitchen"] = True; go(h, 400)
    h = H.House(t_out=-30, t_room=5.2); h.obey = False; h.faults = {k: "dead" for k in ("feed_A", "feed_B", "heatpump", "backup")}; go(h, 6 * 3600, 30)
    h = H.House(t_room=36, t_out=20); go(h, 2)
    lit = lambda h: (h.run(5), setattr(h, "key_t", -1e9), h) [2]; keys = {"key_1": "stuck closed", "key_2": "stuck closed"}
    h = lit(H.House(t_room=5, t_out=-20, hour=9)); h.faults = {**keys, "backup": "never stops", "relay_hood": "bridged", "relay_co": "dead", "PNL": "unplugged", "CLM": {"out": R.ON["CLM"]}}; h.co = True; h.win["desk"] = True; h.btn["hood"] = True; go(h, 20)
    h = lit(H.House(knob="TRAVEL", t_room=5, t_out=-20, hour=9)); h.faults = {**keys, "backup": "never stops", "relay_road_burner": False, "PNL": "unplugged"}; go(h, 20)
    h = H.House(t_out=-30, t_batt=1, soc=.1, sun_w=lambda now: 500.); h.t_tank = .5; h.faults = {"frost": "dead", "thermostat_charge": "bridged", "PWR": {"out": R.ON["PWR"]}}; go(h, 3 * 86400, 60)
    h = H.House(); h.batt_gas = True; h.faults = {"relay_gas": "dead", "PNL": "unplugged"}; go(h, 10); h = H.House(); h.smoke = True; h.faults = {"alarm_1": "dead", "alarm_2": "dead"}; go(h, 10)
    h = busy(); h.batt_gas = True; h.faults = {"gas_contact_1": "dead", "gas_contact_2": "dead", "PNL": "unplugged"}; go(h, 30); h = busy(); h.refr["garden"] = True; h.faults = {"refr_garden_1": "dead inside", "refr_garden_2": "dead inside"}; go(h, 40)
    h = busy(); h.batt_gas = True; h.faults = {f"relay_stop_x{i}": "stuck closed" for i in (1, 2)}; go(h, 40)
    h = H.House(t_out=-14, hour=23); h.obey = False; h.faults = {"CLM": {"say": {"clm_alarm": []}, "out": {"danger": False}}}; go(h, 1200, 10); h = busy(hob=True); h.smoke = True; h.faults = {"relay_hob": "stuck closed", "PWR": "unplugged"}; go(h, 40)
    h = H.House(t_out=15, hour=23, soc=.9); h.night_lock = True; h.faults = {"relay_night": "welded", "GDN": {"out": R.ON["GDN"]}}; go(h, 200)
    h = H.House(t_out=6, hour=23, soc=.31); h.obey = False; h.faults = {"PWR": {"say": {"pwr_alarm": []}, "out": {"danger": False}}}; go(h, 900, 10)
    h = H.House(t_out=50, t_batt=46, soc=.5, sun_w=lambda now: 1500.); h.faults = {"thermostat_hot": "bridged", "PWR": "unplugged", "maker_contact": "bridged"}; go(h, 10)
    hot = lambda **k: lit(H.House(**{**dict(t_out=-27, t_room=7, hour=10, soc=1.0), **k})); stuck = {**keys, "backup": "never stops", "gas_contact_1": "dead", "gas_contact_2": "dead", "PNL": "unplugged"}
    h = hot(); h.batt_gas = True; h.faults = stuck; go(h, 30); h = hot(); h.co_ppm = 12.; h.faults = {**stuck, "co_meter_rooms": "reads zero", "co_meter_bed": "reads zero"}; go(h, 4000, 10)
    h = hot(); h.door_open = True; h.hand_run = h.now; h.faults = {**keys, "backup": "never stops", "door_1": False, "door_2": False}; go(h, 120); h = hot(hour=23); h.faults = {**keys, "backup": "never stops", "timer_night": "stuck at day", "PNL": "unplugged", "CLM": {"out": R.ON["CLM"]}}; go(h, 10)
    h = R.trip(); h.cargo = 2000; h.faults = {"TRV": {"out": R.ON["TRV"]}, "PNL": {"out": R.ON["PNL"]}}; go(h, 10)
    h = H.House(); h.faults = {"relay_wet": "dead", "GDN": {"out": R.ON["GDN"]}, "WTR": {"out": R.ON["WTR"]}}; h.leak = {"garden": .6}; go(h, 60)
    h = H.House(soc=.001); go(h, 7200, 10)
    h = H.House(); h.nvm["WTR"]["leak"] = "stuck"; go(h, 150)
    h = H.House(); h.leak = {"tank": 5.0}; h.faults = {"WTR": "unplugged", "hidden_leak": True, "lvl_fresh": .8}; go(h, 300)
    h = H.House(hour=12, soc=1.0); h.faults = {"garden_pump": "dead", "GDN": {"say": {"gdn_alarm": []}}}; go(h, 4000, 10)
    h = H.House(t_out=40, t_room=31, knob="AWAY", server=False); h.faults = {"heatpump": "dead", "heat_alarm": "dead", "PNL": {"out": {"buzzer": False, "danger": False}}}; go(h, 900, 5)
    h = H.House(people=2); h.bed = 2900; h.faults = {"co2_alarm": "dead"}; go(h, 5); h = H.House(people=2); h.co2 = 3100; h.faults = {"feed_A": "dead", "feed_B": "dead", "co2_alarm": "dead"}; go(h, 5)
    h = H.House(t_out=-20, t_room=6); h.faults = {"heat_alarm": "dead", "CLM": {"out": {"danger": False}}, "PNL": {"out": {"buzzer": False, "danger": False}}}; go(h, 5)
    h = busy(); h.co = True; h.faults = {f"relay_stop_f1{i}": "stuck closed" for i in (1, 2)}; h.faults["CLM"] = {"out": {"fan1": 1.0}}; go(h, 90); h.co = False; go(h, 30)
    h = H.House().run(5); h.batt_wet = True; h.faults = {"battery_siren": "dead"}; go(h, 10)
    h = warm_house(t_out=33, t_room=28.5); h.faults = {"heatpump": "dead", "heat_alarm": "dead", "CLM": {"say": {"clm_alarm": []}}}; h.run(60); h.lost_t = h.now - 2200; h.t_room = 28.5; go(h, 5)
    h = busy(hob=True); h.btn["hob"] = True; h.faults = {"relay_hob": "stuck closed", "relay_hob_2": "stuck closed"}; h.win["desk"] = False; go(h, 30)
    h = busy(hob=True); h.smoke = True; h.faults = {"relay_hob": "stuck closed", "relay_hob_2": "stuck closed", "PWR": "unplugged"}; go(h, 40)
    h = busy(); h.under["loops"]["A"] = False; h.faults = {"under_board": "dead"}; go(h, 60)
    h = H.House(); h.under["air"]["left_rear"] = 90.0; h.faults = {"under_air_left_rear": 10.0, "under_air2_left_rear": 10.0, "under_air_right_rear": 90.0, "under_air2_right_rear": 90.0}; go(h, 60)
    h = H.House(); h.cell_over = 50.0; h.faults = {"cell_max_a": 20.0, "cell_ok_a": True}; go(h, 60)
    h = H.House(); h.door_fault = True; h.faults = {"door_sounder": "dead", "co2_alarm": "dead", "bed_door_shut": False}; go(h, 300)
    h = H.House(); h.wind = 13.0; h.faults = {"wind": 2.0}; go(h, 120)
    h = H.House(hour=12, soc=1.0); cook(h); h.faults = {"relay_hob_unit": "welded", "hob_on": False}; h.nvm["CLM"]["hob_s"] = 0.0; go(h, 60)
    h = H.House(); h.reject = 2.0; h.faults = {"can_float_9": "stuck low", "can_float_13": "stuck low"}; go(h, 600)
    h = H.House(); h.shore = True; h.frame_v = 60.0; h.faults = {"frame_meter": "dead"}; go(h, 60)
    h = H.House(); h.smoke = True; h.faults = {"bed_door": "sticks", "bed_door_shut": True}; go(h, 120)
    h = H.House(); h.cell_over = 36.0; h.faults = {"cell_max_a": 20.0, "cell_ok_a": True}; go(h, 120)
    h = H.House(); h.faults = {"PNL": {"say": {"alarms": ["THE FRAME IS LIVE: stay inside", "everybody leaves now"]}}}; go(h, 30)
    h = H.House(); h.faults = {"PNL": {"say": {"alarms": ["STRONG WIND: the bed windows may not open", "stale air: open a window"]}}}; go(h, 30)
    mute = {"CLM": {"say": {"clm_alarm": []}, "out": {"danger": False}}}
    h = H.House(hour=12); h.faults = {"tray_r1": "dead", "tray_r2": "dead", "relay_tray": "bridged", **mute, "PNL": {"say": {"alarms": []}, "out": {"danger": False, "buzzer": False}}}; go(h, 400); h = H.House(hour=12); h.refr["rooms"] = True; h.faults = {"tray_supply": "dead", "tray_battery": "dead", **mute, "air_tray_r1": "always says yes"}; go(h, 60)
    h = H.House(hour=12, t_room=31, soc=1.0); h.faults = {"lamp_switch": "bridged", "GDN": {"out": R.ON["GDN"]}}; go(h, 300)
    h = H.House(soc={"a": .8, "b": .05}, sun_w=lambda now: 1500.0); h.run(5); h.faults = {"relay_start": "bridged", "relay_start_2": "bridged"}; h.box_code["b"] = 6; h.btn["start"] = True; go(h, 5)
    h = H.House(t_out=-5, t_room=12); h.faults = {"unit_fan": "slow", "CLM": "unplugged"}; go(h, 400)
    h = R.trip(); h.wind = 14.0; h.faults = {"TRV": {"out": R.ON["TRV"]}, "PNL": {"out": R.ON["PNL"]}}; go(h, 30)
    h = H.House(hour=12); h.smoke_at[2] = True; h.faults = {n: {"out": {"test_clear": "smoke"}} for n in ("TRV", "PNL")}; go(h, 10)
    h = H.House(hour=12); h.storm_due = True; go(h, 120)
    h = H.House(hour=12, t_out=5, soc=1.0); h.drain_full["garden"] = True; h.faults = {"CLM": {"out": R.ON["CLM"]}}; go(h, 700)
    h = H.House(hour=12, t_out=5, soc=1.0); h.faults = {"CLM": {"out": R.ON["CLM"]}, "leaf_1": "stuck shut", "leaf_wire": "bridged"}; go(h, 120)
    h = H.House(hour=12); h.faults = {"uv_lamp": "dead", "uv_sensor": "stuck on", "WTR": {"out": R.ON["WTR"]}}; h.tap["kitchen"] = True; go(h, 300)
    h = H.House(hour=12); h.shore_water = True; h.level["fresh"] = .05; go(h, 5)
    quiet = {"CLM": {"say": {"clm_alarm": []}, "out": {"danger": False, "tell_out": False}}, "WTR": {"say": {"wtr_alarm": []}, "out": {"danger": False}}, "PNL": {"say": {"alarms": []}, "out": {"danger": False, "buzzer": False, "tell_out": False, "warn_out": False}}}
    h = H.House(hour=20, t_out=-12, soc=1.0, sun_w=lambda now: 1500.0); h.obey = False; h.shore = True; h.t_dirty["waste"] = .5; h.faults = {**quiet, "cable_low": "dead", "cable_up": "dead", "mat_a": "dead", "mat_b": "dead"}; go(h, 14 * 3600, 30)
    h = H.House(); h.faults = {"PNL": {"say": {"alarms": ["THE FRAME IS LIVE: stay inside", "look at the rear steps and grit them"]}}}; go(h, 30)
    h = H.House(hour=12); h.feed_leak = .5; h.faults = {**quiet, "GDN": {"say": {"gdn_alarm": []}}}; go(h, 3600, 5)
    assert seen == set(H.House.RULES), set(H.House.RULES) - seen


def test_every_signal_is_in_the_list():
    listed = {r["name"] for r in csv.DictReader(open(ROOT / "software/control/signals.csv", encoding="utf-8"))}; s = H.House().run(5)
    pairs = {f"{k}{e}" for k in (*L.LATCHES, *L.STATES, *L.STOWED) for e in ("_yes", "_no")} | {f"{k}_age_s" for k in H.LINES}
    used = set(s.sense()) - {"levels_raw"} - pairs; said = {k for k in s.bus.d if not k.endswith("_alarm")}
    assert used <= listed, used - listed; assert said <= listed, said - listed


def test_all_eight_modes_are_defined_for_every_function():
    m = L.CFG["modes"]; assert set(m) - {"START"} == {"HOME", "AWAY", "SAVER", "WINTER", "ARRIVAL", "MAINT", "EMERGENCY", "TRAVEL"}; assert len({tuple(v) for v in m.values()}) == 1


# ------------------------------------------------------------ second version, dangers to people first (SAF-02, 14, 22, 23, 25)
MOVES = ("fan", "hood", "bed_fan", "shower", "mush", "door_fan", "wet_pad", "garden_unit", "dehum")
def moving(h): return [k for k in MOVES if h.act[k]] + (["room unit"] if h.hp != "off" else [])


def cook(h): h.win["desk"] = True; h.btn.update(hood=True, hob=True); h.run(10, 2); h.btn.pop("hob"); assert h.act["hob"]; return h


def busy(hob=False, **k):
    """A house with everything that moves air switched on by hand or by rule. The hob and the climate units never run together, so it is one or the other."""
    h = H.House(t_out=35, t_room=26, hour=12, soc=1.0, sun_w=lambda now: 1500., **k); h.door_fan = h.wet_pad = True; h.btn["shower_fan"] = h.btn["hood"] = h.win["desk"] = True
    if hob: cook(h)
    h.run(120, 2); assert {"fan", "bed_fan", "shower", "mush", "door_fan", "wet_pad", *(() if hob else ("room unit", "garden_unit"))} <= set(moving(h)), moving(h); return h


@pytest.mark.parametrize("faults", [{}, ALL_DEAD, *({f"relay_stop_{g}{i}": "stuck closed"} for g in ("f1", "f2", "b", "ru", "gu") for i in (1, 2)), {"gas_contact_1": "dead"}, {"gas_contact_2": "dead"}])
@pytest.mark.parametrize("what", ["smoke", "batt_gas", "refr"])
def test_nothing_moves_air_in_smoke_battery_gas_or_a_refrigerant_leak(what, faults):
    h = busy(); h.faults = dict(faults); setattr(h, what, {"rooms": False, "garden": True} if what == "refr" else True); h.run(10); assert not moving(h) and h.act["siren"] and not h.burner, moving(h)
    setattr(h, what, {"rooms": False, "garden": False} if what == "refr" else False); h.run(3 * 3600, 10); assert not moving(h), "only a person, never the clock"


def test_the_checks_notice_when_both_relays_in_a_row_are_welded():
    for what, i in (("smoke", 24), ("batt_gas", 24), ("refr", 27)):
        h = busy(); h.faults = {**ALL_DEAD, "relay_stop_b1": "stuck closed", "relay_stop_b2": "stuck closed"}; setattr(h, what, {"rooms": True, "garden": False} if what == "refr" else True); h.run(60); assert H.House.RULES[i] in h.harm, what


def test_one_stop_relay_that_opens_by_itself_never_takes_all_fresh_air():
    for g in ("f1", "f2", "b", "ru", "gu"):
        h = H.House().run(60); h.faults = {f"relay_stop_{g}1": "stuck open"}; h.run(600, 5); assert h.air1 + h.air2 >= 7.5, g


@pytest.mark.parametrize("cause", ["batt_gas", "refr"])
@pytest.mark.parametrize("faults", [{}, ALL_DEAD, {"relay_burner_gas": "bridged"}])
def test_burner_stops_on_gas_and_only_a_person_at_the_heater_starts_it_again(cause, faults):
    h = H.House(t_out=-27, t_room=7, hour=9, soc=1.0, sun_w=lambda now: 2000.).run(300); assert h.burner; h.faults = dict(faults); setattr(h, cause, {"rooms": True, "garden": False} if cause == "refr" else True); h.run(10); assert not h.burner
    setattr(h, cause, {"rooms": False, "garden": False} if cause == "refr" else False); h.run(7200, 10); assert not h.burner
    if not faults: h.btn["burner"] = True; h.run(10); assert not h.burner, "the alarm itself is still latched"; h.btn = {"alarm": True, "burner": True}; h.run(5); h.btn = {}; h.run(900, 5); assert h.burner


def test_a_broken_smoke_sensor_is_told_and_the_other_two_still_protect():
    h = H.House().run(60); h.faults = {"smoke_1": "wire broken"}; h.run(60); assert any("smoke sensor is broken" in a for a in h.bus.d["alarms"][0]) and h.act["fan"]; h.smoke = True; h.run(10); assert not moving(h)
    h = H.House().run(60); h.faults = {"smoke_1": "dead inside"}; h.smoke = True; h.run(10); assert not moving(h) and h.act["siren"]


@pytest.mark.parametrize("own, ours", [(46., 40.), (40., 46.), (46., 46.), (2., 20.), (20., 2.), (None, None)])
def test_the_worse_battery_thermometer_counts(own, ours):
    h = H.House(sun_w=lambda now: 1500., soc=.5).run(60); assert h.act["charging"]; h.faults = {"batt_t_own": own, "batt_t_ours": ours}; h.run(10); assert not h.act["charging"] and any("NOT CHARGING" in a for a in h.bus.d["alarms"][0])


def test_no_charging_above_45_also_without_controllers_and_the_check_sees_a_bridged_thermostat():
    def go(f): h = H.House(t_out=50, t_batt=44.8, soc=.5, sun_w=lambda now: 1500.).run(60); h.faults = f; h.run(4 * 3600, 30); return h
    for f in ({}, {"PWR": "unplugged"}, {"thermostat_hot": "bridged"}): h = go(f); assert h.t_batt > 45.2 and H.House.RULES[26] not in h.harm, f
    two = {"PWR": "unplugged", "thermostat_hot": "bridged"}; assert H.House.RULES[26] not in go(two).harm, "the maker's own contact still stops it"; assert H.House.RULES[26] in go({**two, "maker_contact": "bridged"}).harm


@pytest.mark.parametrize("sensor", ["refr_rooms_1", "refr_garden_2"])
def test_doorway_fan_needs_two_healthy_quiet_leak_sensors_and_the_text_says_so(sensor):
    h = busy(); h.faults = {sensor: "dead"}; h.run(10); assert not h.act["door_fan"] and any("refrigerant sensor" in a for a in h.bus.d["alarms"][0])
    h.faults["heatpump"] = "dead"; h.run(400, 5); lost = next(a for a in h.bus.d["alarms"][0] if "COOLING LOST" in a); assert "doorway fan OFF" in lost and "start the doorway fan" not in lost
    h = busy(); h.faults = {"heatpump": "dead"}; h.run(400, 5); assert any("start the doorway fan" in a for a in h.bus.d["alarms"][0])


def test_refrigerant_plan_with_fans_is_prepared_but_not_switched_on(monkeypatch):
    assert L.CFG["climate"]["refrigerant_fans"] is False
    monkeypatch.setitem(L.CFG["climate"], "refrigerant_fans", True); monkeypatch.setattr(L, "STOPS_FANS", {"smoke", "batt_gas"})
    for f in ({}, ALL_DEAD):
        for where in ("rooms", "garden"):
            h = busy(); h.faults = dict(f); h.refr[where] = True; h.run(90); assert moving(h) == ["fan"] and h.act["unit_fan"] and h.air1 > 0, (where, moving(h)); h.batt_gas = True; h.run(10); assert not moving(h) and not h.act["unit_fan"], "battery gas wins"


def test_shower_fan_and_hood_never_run_with_the_burner():
    for f in ({}, {"relay_shower": "bridged"}, {"CLM": {"out": R.ON["CLM"]}}):
        h = H.House(t_out=-20, t_room=9, hour=9, soc=1.0); h.btn["shower_fan"] = True; h.faults = f; h.run(900, 2); assert h.starts and H.House.RULES[6] not in h.harm, f


@pytest.fixture(autouse=True)
def heater_rules_are_tested_with_a_heater(request, monkeypatch):
    """The house has no diesel heater (Kurt, 2026-12-24). Its unused rules are still tested, with one fitted."""
    if any(w in inspect.getsource(request.function) for w in ("burner", "starts", "from_the_diesel_heater")) and "without_a_diesel" not in request.function.__name__: monkeypatch.setitem(H.C["climate"], "diesel_fitted", True)


def test_without_a_diesel_heater_nothing_burns_and_nobody_is_sent_to_it():
    for knob in ("HOME", "AWAY", "SAVER"):
        h = H.House(t_out=-25, t_room=4, hour=10, knob=knob, soc=1.0); h.strict = True; h.key = True; said = set(); h.run(60); h.run(3 * 3600, 20, lambda x: (h.btn.update({"burner_start": x.now % 60 < 30}), said.update(x.bus.d["alarms"][0]))); assert h.starts == 0 and not any("diesel" in a.lower() or "heater fuel" in a for a in said), said


def hot_burner(**k):
    h = H.House(**{**dict(t_out=-27, t_room=7, hour=10, soc=1.0, sun_w=lambda now: 2000.), **k}).run(300); assert h.burner; return h


@pytest.mark.parametrize("faults", [{}, ALL_DEAD, {"timer_night": "stuck at day"}, {"night": False}, {"night": None}, {"backup": "never stops"}, {"CLM": {"out": R.ON["CLM"]}}])
def test_the_diesel_heater_never_runs_while_people_sleep(faults):
    h = hot_burner(hour=20); h.obey = False; h.faults = dict(faults); on = []
    h.run(12 * 3600, 20, lambda x: on.append((x.now / 3600 % 24, x.burner))); assert not any(b for t, b in on if t > 22.02 or t < 7), faults
    h = hot_burner(hour=14, knob="AWAY", people=0); h.night_switch = True; h.faults = dict(faults); h.run(30); assert not h.burner, "the switch at the bed also counts at Away and by day"


def test_an_empty_house_may_burn_at_night_and_cold_sleepers_are_woken():
    h = H.House(t_out=-27, hour=23, knob="AWAY", people=0, t_room=8, soc=1.0, sun_w=lambda now: 2000.).run(1800, 5); assert h.burner
    h = H.House(t_out=-15, hour=23, t_room=16, soc=1.0); h.obey = False; h.faults = {"heatpump": "dead"}; h.run(2 * 3600, 10); assert h.act["danger"] and any("WAKE UP" in a for a in h.bus.d["alarms"][0]) and not h.starts and h.t_room > 7, h.t_room


def test_door_and_bath_window_stop_the_heater_and_contacts_that_differ_stop_the_next_start():
    for f in ({}, ALL_DEAD, {"win_bath_1": False, "door_1": False}, {"win_bath_2": None, "door_2": None}, {"backup": "never stops"}):
        h = hot_burner(); h.faults = dict(f); h.win["bath"] = True; h.run(5); assert not h.burner, f
        h = hot_burner(); h.door_open = True; h.run(20); assert h.burner; h.faults = dict(f); h.run(30); assert not h.burner, f
    h = H.House(t_out=-27, t_room=7, hour=10, soc=1.0); h.faults = {"door_1": None}; h.run(900, 5); assert not h.starts and any("entrance door do not agree" in a for a in h.bus.d["alarms"][0])


@pytest.mark.parametrize("faults", [{}, ALL_DEAD, {"co_meter_rooms": "reads zero"}, {"co_meter_bed": "reads zero"}, {"backup": "never stops"}])
def test_low_carbon_monoxide_stops_the_heater_and_wakes_people(faults):
    for ppm, soon, late in ((12., 3000, 3700), (9.5, 7 * 3600, 8 * 3600), (36., 10, 60)):
        h = hot_burner(hour=8); h.t_out = lambda now: -34; h.obey = False; h.faults = dict(faults); h.co_ppm = ppm
        h.run(soon, 10); assert h.burner_latch is False and not h.fan_stop, ppm; h.run(late - soon, 10); assert h.burner_latch and not h.burner and h.act["siren"] and h.fan_stop, (ppm, faults)
        h.co_ppm = 0; h.run(3600, 10); assert not h.burner, "a person resets it"


def test_a_dead_low_level_meter_stops_the_heater_and_is_told():
    for k in ("co_meter_rooms", "co_meter_bed"): h = hot_burner(); h.faults = {k: "dead"}; h.run(10); assert not h.burner and any("carbon monoxide meter dead" in a for a in h.bus.d["alarms"][0])


def test_every_smoke_alarm_lets_the_bed_door_shut():
    for i in range(1, 6):
        h = H.House().run(30); assert not h.bed_shut; h.faults = ALL_DEAD; h.smoke_at[i] = True; h.run(2); assert h.bed_shut; h.smoke_at[i] = False; h.run(3600, 10); assert h.bed_shut; h.btn["alarm"] = True; h.run(2); assert not h.bed_shut


def test_an_alarm_stops_the_flame_but_leaves_the_heater_its_240_s_of_run_on():
    for k, v in (("smoke", True), ("batt_gas", True), ("co", True), ("refr", {"rooms": True, "garden": False})):
        h = hot_burner(); setattr(h, k, v); h.run(5); assert not h.burner and 200 < h.hot <= 240, k; h.run(100); assert 100 < h.hot; h.run(200); assert h.hot == 0


@pytest.mark.parametrize("shore, dead, out, wakes", [(1500, None, LINE["shore2"] + 1, False), (1500, None, LINE["shore2"] - 1, True), (0, None, 6, False), (0, None, 4, True), (1500, "garden_unit", LINE["shore1"] + 1, False), (1500, "garden_unit", LINE["shore1"] - 1, True), (0, "garden_unit", 6, False), (0, "garden_unit", 4, True), (1500, "heatpump", 6, False), (1500, "heatpump", 4, True)])
def test_cold_limits_for_sleeping_follow_power_and_working_units(shore, dead, out, wakes):
    h = H.House(t_out=out, hour=22.5, soc=1.0, sun_w=lambda now: float(shore)); h.shore = bool(shore); h.forecast_gust = 4.0; h.obey = False; h.faults = {dead: "dead"} if dead else {}; h.run(1200, 10)
    said = [a for a in h.bus.d["alarms"][0] if "WAKE UP" in a and "HAS STOPPED" not in a]; assert bool(said) == wakes and h.act["danger"] >= wakes, said


def test_the_house_moves_to_the_lower_line_when_shore_power_or_a_unit_fails_at_night():
    h = H.House(t_out=LINE["shore2"] + 1, hour=23, soc=1.0, sun_w=lambda now: 1500.); h.shore = True; h.forecast_gust = 4.0; h.obey = False; h.run(1200, 10); assert not h.act["danger"]; h.shore = False; h.run(120, 5); assert h.act["danger"]
    h = H.House(t_out=LINE["shore2"] + 2, hour=23, soc=1.0, sun_w=lambda now: 1500.); h.shore = True; h.forecast_gust = 4.0; h.obey = False; h.run(1200, 10); assert not h.act["danger"]; h.faults = {"heatpump": "dead"}; h.run(120, 5); assert h.act["danger"] and any("a climate unit is out" in a for a in h.bus.d["alarms"][0])


@pytest.mark.parametrize("shore, soc, lock, low, gust, warned", [(0, .9, True, 11, 8, False), (0, .9, True, 9, 8, True), (0, .9, None, 11, 8, False), (0, .9, None, 9, 8, True), (0, .9, False, 9, 8, True), (0, .9, True, None, 8, True), (0, .9, True, 12, 9, True), (0, .9, True, 12, None, True),
    (1500, 1.0, None, LINE["shore2"] + 6, 4, False), (1500, 1.0, None, LINE["shore2"] + 4, 4, True), (1500, .92, None, LINE["shore2"] + 6, 4, False), (1500, 1.0, None, LINE["shore2"] + 6, 8, True), (1500, 1.0, None, L.CFG["trays"]["wind_c"] + 6, 8, False), (1500, .9, None, 3, 8, False)])
def test_the_evening_before_people_are_told_not_to_sleep_here(shore, soc, lock, low, gust, warned, monkeypatch):
    monkeypatch.setitem(L.CFG["trays"], "cold_tested", True)      # the older cold lines by themselves, as they count once the warm trays have passed their cold test
    h = H.House(t_out=8, hour=17, soc=soc, sun_w=lambda now: float(shore)); h.shore = bool(shore); h.night_lock = lock; h.forecast_low, h.forecast_gust = low, gust; h.run(300, 10); a = h.bus.d["alarms"][0]; assert any("DO NOT SLEEP HERE TONIGHT" in x for x in a) == warned and not any("ALL RIGHT" in x.upper() for x in a)


@pytest.mark.parametrize("soc, out, wakes", [(.79, -3, True), (.85, -3, False), (.79, 4, True), (.85, 4, False)])
def test_on_shore_power_80_percent_wakes_people(soc, out, wakes):
    h = H.House(t_out=out, hour=23, soc=soc, sun_w=lambda now: 300.); h.shore = True; h.obey = False; h.run(3600, 5); assert any("LESS THAN THE HOUSE USES" in a for a in h.bus.d["alarms"][0]) == wakes == h.act["danger"]


def test_on_battery_lamps_dehumidifier_and_water_heater_stop_as_soon_as_people_sleep():
    for shore in (False, True):
        h = H.House(t_out=8, hour=12, soc=1.0, sun_w=lambda now: 1500.); h.shore = shore; h.rh = .7; h.run(120); on = lambda: (bool(h.act["lamps"]), bool(h.act["dehum"]), bool(h.out["PWR"]["hot_water"])); assert on() == (True, True, True), on()
        h.night_switch = True; h.run(120); assert on() == ((shore,) * 3), (shore, on())


@pytest.mark.parametrize("faults", [{}, {"relay_hob": "stuck closed"}, ALL_DEAD])
def test_every_alarm_cuts_the_hob(faults):
    for k, v in (("smoke", True), ("batt_gas", True), ("refr", {"rooms": True, "garden": False})): h = busy(hob=True); assert h.act["hob"]; h.faults = dict(faults); setattr(h, k, v); h.run(10); assert not h.act["hob"], (k, faults)
    h = busy(hob=True); h.smoke_at[4] = True; h.run(5); assert not h.act["hob"]


def test_the_battery_of_the_bed_door_warns_long_before_the_door_shuts():
    h = H.House(sun_w=lambda now: 600.).run(60); h.faults = {"door_charger": "dead"}; h.run(50 * 3600, 60); assert not h.bed_shut; h.run(8 * 3600, 60); assert not h.bed_shut and any("BED DOOR WILL SHUT" in a for a in h.bus.d["alarms"][0]); h.run(20 * 3600, 60); assert h.bed_shut


def test_one_blind_leak_sensor_does_not_hide_a_leak():
    for i in (1, 2):
        for how in ("dead", "dead inside"): h = busy(); h.faults = {f"refr_rooms_{i}": how}; h.refr["rooms"] = True; h.run(10); assert h.act["siren"] and not moving(h) and any("REFRIGERANT GAS" in a for a in h.bus.d["alarms"][0])


def test_people_can_have_18_degrees_by_day_from_the_diesel_heater_when_no_unit_works():
    h = H.House(t_out=-20, hour=8, t_room=19); h.faults = {"heatpump": "dead"}; low = []; h.run(10 * 3600, 20, lambda x: low.append(x.t_room)); assert min(low) > 17.5, min(low)


@pytest.mark.parametrize("soc, shore, out, hour, said", [(.46, 0, 5, 23, None), (.39, 0, 5, 23, "WILL NOT LAST"), (.19, 0, 5, 23, "NEARLY EMPTY"), (.39, 1500, 5, 23, None), (.39, 0, 15, 23, None), (.39, 0, 5, 12, "WILL NOT LAST")])
def test_a_low_battery_wakes_people_on_a_cold_night(soc, shore, out, hour, said):
    h = H.House(t_out=out, hour=hour, soc=soc, sun_w=lambda now: float(shore)); h.shore = bool(shore); h.obey = False; h.run(120, 5); a = [x for x in h.bus.d["alarms"][0] if "WILL NOT LAST" in x or "NEARLY EMPTY, WAKE" in x]
    assert (not a if said is None else said in a[0] and h.act["danger"]), a


def test_the_hob_never_comes_back_on_by_itself():
    h = busy(hob=True); h.batt_gas = True; h.run(10); h.batt_gas = False; h.btn["alarm"] = True; h.run(5); h.btn.pop("alarm"); h.run(600, 5); assert not h.act["hob"]; h.btn["hob"] = True; h.run(2); assert h.act["hob"]; h.btn.pop("hob")
    h.hob_latched = False; h.run(2); assert not h.act["hob"]; h.hob_latched = True; h.run(5); assert not h.act["hob"]
    h = busy(hob=True); h.btn["hood"] = False; h.run(2); assert not h.act["hob"], "no hob without moving air"
    h = busy(hob=True); h.faults = {"inverter_b": "dead"}; h.run(5); assert not h.act["hob"]; h.faults = {}; h.run(60); assert not h.act["hob"], "power came back"
    h = busy(hob=True); h.batt_gas = True; h.btn["hob"] = True; h.run(5); assert not h.act["hob"], "a hand on the button does not beat an alarm"


def test_with_no_climate_unit_people_are_woken_before_it_gets_cold():
    for out in (-3, 5): h = H.House(t_out=out, hour=23, soc=1.0); h.obey = False; h.faults = {"heatpump": "dead", "garden_unit": "dead"}; h.run(300 if out < 0 else 7.5 * 3600, 10); assert h.act["danger"] and any("THE ROOM UNIT IS OUT" in a for a in h.bus.d["alarms"][0]), out


def test_the_heat_sensor_at_the_hob_is_a_fire_alarm_but_never_brings_the_heating_back():
    h = busy(hob=True); h.hob_fire = True; h.run(5); assert not h.act["hob"] and not h.act["fan"] and h.act["siren"] and h.bed_shut; h.hob_fire = False; h.run(2 * 3600, 10); assert h.act["hp"] == "off", "a person looks first"
    h = H.House(t_out=-5).run(60); h.faults = {"smoke_1": "stuck on", "smoke_2": "stuck on"}; h.run(2 * 3600, 10); assert h.act["hp"] == "off", "one clear smoke sensor and a cool hob are not two clear smoke sensors"


def test_the_hood_runs_only_in_the_modes_where_people_live_here():
    for knob, runs in (("HOME", True), ("SAVER", True), ("WINTER", True), ("AWAY", False), ("TRAVEL", False)):
        h = H.House(knob=knob, t_out=15); h.win["desk"] = True; h.btn["hood"] = True; h.run(120, 2); assert h.act["hood"] == runs, knob


@pytest.mark.parametrize("faults", [{}, ALL_DEAD, {"relay_stop_f21": "stuck closed"}, {"gas_contact_1": "dead"}])
def test_a_stop_for_smoke_or_gas_beats_the_relay_that_starts_the_spare_fan(faults):
    for k in ("smoke", "batt_gas"):
        h = busy(); h.faults = dict(faults); setattr(h, k, True); seen = []; h.run(5); h.run(900, 1, lambda x: seen.append(x.air1 + x.air2)); assert max(seen) == 0, (k, faults)
        h = busy(); h.faults = {**faults, "stream_out": "blocked"}; h.run(50); setattr(h, k, True); seen = []; h.run(5); h.run(900, 1, lambda x: seen.append(x.air1 + x.air2)); assert max(seen) == 0, (k, faults, "with a blocked stream at the same time")


@pytest.mark.parametrize("stream", ["stream_in", "stream_out"])
def test_one_blocked_air_stream_stops_the_exchanger_and_starts_the_spare_fan(stream):
    for faults in ({}, ALL_DEAD):
        h = H.House().run(60); h.faults = {**faults, stream: "blocked"}; h.run(130); assert h.ex_off and h.air1 == h.out1 == 0 and h.air2 > 5
        h.faults = dict(faults); h.run(600); assert h.air1 == 0, "it stays off until a person resets it"; h.btn["alarm"] = True; h.run(3); h.btn["alarm"] = False; h.run(60); assert h.air1 > 5 and h.out1 > 5


ASKS = {"CLM": {"out": {**R.ON["CLM"], "backup": True}}, "backup": "never stops", "fuel_valve": "stuck open", "PNL": "unplugged"}
@pytest.mark.parametrize("faults", [{}, *({k: v} for k, v in ASKS.items()), {"key_1": "stuck closed"}, {"key_2": "stuck closed"}, {"timer_night": "stuck at day"}])
@pytest.mark.parametrize("knob", ["HOME", "SAVER", "AWAY", "WINTER"])
def test_no_key_no_start_whatever_else_says_yes(knob, faults):
    h = H.House(t_out=-25, t_room=4, hour=10, knob=knob, people=2, soc=.3, ask="AWAY"); h.obey = False; h.strict = True; h.faults = dict(faults); seen = []; h.run(4 * 3600, 10, lambda x: seen.append(x.burner)); assert not any(seen) and h.starts == 0


def test_a_hand_start_runs_once_and_at_most_two_hours():
    h = H.House(t_out=-34, t_room=7, hour=9, soc=1.0, sun_w=lambda now: 2000.).run(60); h.obey = False; h.t_mass = 0; h.btn["burner_start"] = True; h.run(30); assert h.burner; h.run(7100, 10); assert h.burner, h.t_room; h.run(200, 10); assert not h.burner and h.hot > 0; h.run(3600, 10); assert h.starts == 1, "a jammed button starts nothing"
    h.btn["burner_start"] = False; h.run(10); h.btn["burner_start"] = True; h.run(30); assert h.burner; h.btn["burner_start"] = False; h.t_room = h.t_mass = 25; h.run(1800, 10); assert not h.burner; h.t_room = h.t_mass = 5; h.run(1800, 10); assert not h.burner, "one press, one run"


def test_the_key_house_empty_sounds_first_can_be_cancelled_inside_and_ends_with_the_key_or_the_door():
    go = lambda: H.House(t_out=-20, t_room=7, knob="AWAY", people=2, hour=1, soc=1.0).run(60)
    h = go(); h.obey = False; h.key = True; h.run(100); assert h.act["siren"] and not h.burner; h.people = 0; h.run(100); assert h.burner and not h.act["siren"], "by day and by night"
    h.key = False; h.run(2); assert not h.burner and h.hot > 200, "stops, with its cooling run"; h.run(3600, 10); assert not h.burner
    h = go(); h.obey = False; h.key = True; h.run(60); h.btn["inside"] = True; h.run(2); h.btn["inside"] = False; h.run(3600, 5); assert not h.burner and not h.act["siren"]
    h = go(); h.obey = False; h.key = True; h.people = 0; h.run(300); assert h.burner; h.door_open = True; h.run(2); assert not h.burner; h.door_open = False; h.run(60); assert h.act["siren"], "the door shut again: from the start"


def test_an_empty_house_starts_the_heater_only_at_8_degrees():
    h = H.House(t_out=-20, t_room=9, knob="AWAY", people=0, hour=10); h.faults = {"heatpump": "dead", "garden_unit": "dead"}; t = []; h.run(6 * 3600, 10, lambda x: t.append((x.t_room, x.burner))); first = next(x for x, b in t if b); assert 7 < first <= 8.1, first


def test_a_unit_that_blows_cool_air_counts_as_failed_and_wakes_people():
    h = H.House(t_out=LINE["shore2"] + 1, hour=23, t_room=17, soc=1.0, sun_w=lambda now: 1500.); h.shore = True; h.forecast_gust = 4.0; h.obey = False; h.run(100, 10); h.faults = {"heatpump": "coil thick with frost"}; h.run(900, 10); assert not h.act["danger"]; h.run(1500, 10); assert h.act["danger"] and any("ROOM UNIT IS OUT" in a or "HAS STOPPED" in a for a in h.bus.d["alarms"][0])


def test_a_cold_bed_and_strong_wind_wake_people():
    h = H.House(t_out=6, hour=23, soc=1.0).run(300, 10); h.obey = False; h.wind = 19.; h.run(20); assert h.act["danger"] and any("STRONG WIND" in a for a in h.bus.d["alarms"][0])
    for t, wait in ((12.5, 70), (14.5, 1230)):
        h = H.House(t_out=6, hour=23, soc=1.0, t_room=t); h.obey = False; h.faults = {"heatpump": "runs, does nothing", "garden_unit": "dead"}; h.run(wait - 40, 10); assert not any("NOT WARM ENOUGH" in a for a in h.bus.d["alarms"][0]); h.run(60, 10); assert any("NOT WARM ENOUGH" in a for a in h.bus.d["alarms"][0]) and h.act["danger"]


@pytest.mark.parametrize("faults", [{}, ALL_DEAD, {"CLM": {"out": R.ON["CLM"]}}])
def test_the_button_smoke_outside_shuts_every_fan_and_the_spare_fan_stays_off(faults):
    h = busy(); h.faults = dict(faults); h.btn["smoke_out"] = True; h.run(5); h.btn["smoke_out"] = False; assert not {"fan", "hood", "bed_fan", "shower", "mush", "door_fan", "wet_pad"} & set(moving(h)); h.run(600); assert h.air1 + h.air2 == 0
    if not faults: assert h.act["hp"] != "off" and any("leave while the way is clear" in a for a in h.bus.d["alarms"][0]); h.run(3600, 5); assert h.act["danger"] and any("EVERYONE LEAVE NOW" in a for a in h.bus.d["alarms"][0])
    h.btn["smoke_out"] = True; h.run(120); assert h.air1 > 5, "a second press opens the house again"


def test_the_road_contact_stops_both_fresh_air_fans():
    h = H.House(knob="TRAVEL"); h.faults = {"CLM": {"out": R.ON["CLM"]}}; h.run(300); assert h.air1 == h.air2 == 0


def test_lamps_go_off_when_it_is_damp_and_nothing_dries():
    h = H.House(hour=12, soc=1.0, sun_w=lambda now: 2000.); h.rh = .7; h.run(60); assert h.act["lamps"]; h.faults = {"garden_unit": "dead", "rh_out": None}; h.t_out = lambda now: 24.0; h.rh = .7; h.run(5); h.rh = .7; h.run(5); assert not h.act["lamps"]


def test_dirty_water_stops_the_taps_at_90_percent():
    for lvl, on in ((.80, True), (.91, False)): h = H.House(); h.level["waste"] = lvl; h.run(120); h.tap["kitchen"] = True; h.run(10); assert (h.flow["kitchen"] > 0) == on, lvl


def test_away_says_who_may_not_stay_alone():
    for high, low, said in ((24, 5, False), (25, 5, True), (24, -1, True), (None, 5, True)):
        h = H.House(people=0, hour=12).run(60); h.forecast_high, h.forecast_low = high, low; h.knob = "AWAY"; h.run(120); assert any("NOBODY ALONE" in a for a in h.bus.d["alarms"][0]) == said, (high, low)


def test_the_garden_unit_helps_the_rooms_only_without_gas_or_smoke():
    out = lambda h: h.out["CLM"]["garden_follows_rooms"]
    h = H.House().run(60); assert not out(h); h.faults = {"heatpump": "dead"}; h.run(10); assert out(h); h.faults["refr_garden_1"] = "dead"; h.run(5); assert not out(h)
    h = H.House().run(60); h.faults = {"heatpump": "dead"}; h.smoke = True; h.run(10); assert not out(h)


@pytest.mark.parametrize("soc", [.22, .15, .11])
@pytest.mark.parametrize("knob", ["HOME", "SAVER", "WINTER"])
def test_with_a_live_post_an_empty_battery_never_keeps_the_heating_off(soc, knob):
    h = H.House(t_out=-8, t_room=14, hour=10, knob=knob, soc=.1, sun_w=lambda now: 0.0).run(600, 10); h.charge_of = {"a": soc, "b": soc}; h.shore = True; h.sun_w = lambda now: 1500.; h.run(3 * 3600, 20); assert h.act["hp"] == "heat" or h.t_room > 16.5, (h.t_room, h.charge_of); assert h.hp_s > 3000 and h.t_room > 14      # the garden unit heats beside it


def test_the_first_minutes_at_a_live_post():
    h = H.House(t_out=-8, t_room=14, hour=10, soc=.2, sun_w=lambda now: 0.0).run(600, 10); assert h.act["hp"] == "off"; h.shore = True; h.sun_w = lambda now: 1500.; h.run(600, 10); assert h.act["hp"] == "heat"


@pytest.mark.parametrize("faults", [{}, ALL_DEAD, {"gas_contact_1": "dead"}, {"relay_stop_x1": "stuck closed"}, {n: {"out": R.ON[n]} for n in L.CONTROLLERS}])
def test_battery_gas_cuts_everything_that_can_spark_or_heat_and_keeps_alarms_and_light(faults):
    h = busy(); h.t_tank = h.t_batt = 2.; h.run(20); assert h.act["outlets"] and h.act["pump"] and h.frost_w; h.faults = dict(faults); h.batt_gas = True; h.run(10); a = h.act
    assert not any((a["outlets"], a["pump"], a["flood"], a["doser"], a["feed"], a["lamps"], a["hob"], h.frost_w)) and h.hp == "off", a; assert a["siren"] and not a["lit"]
    h.batt_gas = False; h.run(1800, 5); assert not h.act["outlets"], "nothing comes back before a person resets it"


@pytest.mark.parametrize("cause", ["pump", "water on the floor"])
def test_plants_without_water_get_no_light_and_people_who_are_out_are_told_also_without_the_dosing_machine(cause):
    h = H.House(hour=9, soc=1.0, knob="AWAY", people=0, sun_w=lambda now: 2000.).run(300, 5); assert h.act["lamps"]; h.faults = {"garden_pump": "dead", "doser": "dead"} if cause == "pump" else {"doser": "dead"}
    if cause != "pump": h.leak = {"garden": .6}
    h.run(5400, 5); assert not h.act["lamps"] and not h.act["flood"] and h.act["warn"] and any("PLANTS WITHOUT WATER" in a for a in h.bus.d["alarms"][0])


def warm_house(**k): h = H.House(**{**dict(t_out=0, hour=9, soc=1.0), **k}); h.obey = False; return h


@pytest.mark.parametrize("what", ["smoke", "batt_gas", "refr", "co"])
def test_a_jammed_reset_button_resets_nothing_and_the_latch_survives_a_power_cut(what):
    on, off = ({"rooms": True, "garden": False}, {"rooms": False, "garden": False}) if what == "refr" else (True, False)
    h = warm_house().run(3600, 10); h.btn = {"alarm": True}; setattr(h, what, on); h.run(60); setattr(h, what, off); h.run(1800, 5); assert not h.act["fan"] and h.hp == "off" and (h.bed_shut or what != "smoke")
    h = warm_house().run(3600, 10); setattr(h, what, on); h.run(60); setattr(h, what, off); h.on = {"a": False, "b": False}; h.run(600, 5); h.on = {"a": True, "b": True}; h.run(1800, 5); assert not h.act["fan"] and h.hp == "off"


@pytest.mark.parametrize("what, key", [("batt_gas", "batt_gas"), ("smoke", "smoke"), ("co", "co")])
def test_every_controller_remembers_an_alarm_when_the_panel_goes_silent(what, key):
    h = warm_house().run(600, 5); setattr(h, what, True); h.run(20); setattr(h, what, False); h.faults = {"PNL": "unplugged"}; h.run(120); out = h.out
    assert out["CLM"]["fan1"] == out["CLM"]["fan2"] == 0 and out["CLM"]["hp"] == "off" and not out["CLM"]["garden_unit"] and not out["PWR"]["hob_ok"] and not out["PWR"]["room_unit"]
    h.faults = {}; h.run(60); assert out["CLM"]["fan1"] == 0; h.btn = {"alarm": True}; h.run(3); h.btn = {}; h.run(120); assert h.act["fan"] and h.out["PWR"]["hob_ok"], "and a person can end it"


def test_a_gas_wire_that_burns_during_the_alarm_does_not_clear_it():
    h = warm_house().run(600, 5); h.batt_gas = True; h.run(30); h.batt_gas = False; h.faults = {"batt_gas": None, "gas_contact_1": "wire broken", "gas_contact_2": "wire broken"}; h.run(5); h.btn = {"alarm": True}; h.run(3); h.btn = {}; h.run(600, 5)
    assert not h.act["fan"] and h.hp == "off" and h.act["siren"] and "batt_gas" in h.bus.d["emergency"][0]
    for i in (1, 2): h = warm_house().run(600, 5); h.faults = {f"gas_contact_{i}": "wire broken"}; h.run(10); assert h.act["siren"] and not h.act["fan"] and not h.act["outlets"], "an open circuit is gas"


@pytest.mark.parametrize("what", ["batt_gas", "refr", "co", "smoke"])
def test_at_an_out_alarm_there_is_no_second_advice(what):
    h = warm_house(t_out=40, t_room=31).run(60); setattr(h, what, {"rooms": True, "garden": False} if what == "refr" else True); h.run(3 * 3600, 10); a = h.bus.d["alarms"][0]
    for x in a: assert not any(w in x.lower() for w in ("open the garden", "start the", "open a window", "open the bed", "lower the", "plug in")), x


def test_the_hottest_occupied_room_decides():
    for hot in ("t_room1", "t_room2"):
        h = warm_house(t_out=5, t_room=29).run(60); h.faults = {hot: 34.0}; h.run(10); assert any("EVERYONE LEAVE" in a for a in h.bus.d["alarms"][0]), hot
    h = warm_house(t_out=5, t_room=20).run(60); h.faults = {"t_room2": 34.0}; h.run(3600, 10); assert not any("EVERYONE LEAVE" in a for a in h.bus.d["alarms"][0]), "one lying thermometer empties no house"


@pytest.mark.parametrize("dies", ["heatpump", "battery"])
@pytest.mark.parametrize("trick", ["server says Away", "one wire says the house is empty", "outdoor thermometer reads mild"])
def test_no_server_and_no_single_wire_can_silence_the_night_alarms(dies, trick):
    h = H.House(t_out=-5, hour=22.5, soc=1.0 if dies == "heatpump" else .38, knob="AUTO" if "server" in trick else "HOME", ask="AWAY" if "server" in trick else None, sun_w=lambda now: 1500. if dies == "heatpump" else 0.); h.shore = dies == "heatpump"; h.obey = False
    h.forecast_low = -5; h.forecast_gust = 4.0; h.faults = {"house_empty": True} if "wire" in trick else {"t_out": 12.0} if "mild" in trick else {}; h.run(600, 10)
    if dies == "heatpump": assert not h.act["danger"]; h.faults["heatpump"] = "dead"; h.run(600, 10)
    assert h.act["danger"] and any("WAKE UP" in a for a in h.bus.d["alarms"][0])


def test_a_cold_bed_wakes_people_whatever_the_outdoor_thermometer_says():
    h = H.House(t_out=-5, hour=23, t_room=14.5); h.obey = False; h.faults = {"t_out": 14.0, "heatpump": "runs, does nothing", "garden_unit": "dead", "gu_ok": True, "unit_air_k": 15.0}; h.run(1500, 10); assert any("NOT WARM ENOUGH, WAKE UP" in a for a in h.bus.d["alarms"][0])


def test_a_night_alarm_goes_on_after_7_until_somebody_who_is_up_answers():
    h = H.House(t_out=-10, hour=6.5, soc=1.0, sun_w=lambda now: 1500.); h.shore = True; h.obey = False; h.forecast_low = -10; h.run(300, 5); h.faults = {"heatpump": "dead"}; h.run(3600, 5); assert h.now / 3600 > 7.5 and any("WAKE UP" in a for a in h.bus.d["alarms"][0])
    h.btn = {"seen": True}; h.run(5); h.btn = {}; h.run(600, 5); assert not any("WAKE UP" in a for a in h.bus.d["alarms"][0])


def test_a_dead_wind_sensor_is_told_and_counts_as_no():
    h = H.House(t_out=14, hour=17).run(60); h.faults = {"wind": None}; h.run(30); a = h.bus.d["alarms"][0]; assert any("wind sensor broken" in x for x in a) and any("DO NOT SLEEP" in x and "wind" in x for x in a) and h.act["buzzer"]


def test_no_forecast_on_a_mild_evening_is_a_lamp_and_no_sound():
    for out, sound in ((20, False), (5, True)):
        h = H.House(t_out=out, hour=17); h.night_lock = True; h.forecast_low = h.forecast_gust = None; h.run(300, 5); a = h.bus.d["alarms"][0]; assert any("forecast" in x for x in a) and h.act["buzzer"] == sound, a


def test_after_a_clock_at_zero_the_evening_warning_comes_at_all_hours_and_times_run_on():
    h = H.House(t_out=5, hour=14); h.forecast_low = 0; h.obey = False; h.run(60); assert not any("DO NOT SLEEP" in a for a in h.bus.d["alarms"][0]); h.faults = {"CLM": ("clock", 0)}; h.run(30); assert any("DO NOT SLEEP" in a for a in h.bus.d["alarms"][0])
    h = H.House(hour=12); h.obey = False; h.run(60); h.btn = {"smoke_out": True}; h.run(5); h.btn = {}; h.run(2400, 5); h.faults = {"CLM": ("clock", 0)}; h.run(1500, 5); assert any("AIR IS USED UP" in a for a in h.bus.d["alarms"][0])


def test_the_hob_needs_two_good_relays_moving_air_and_a_sensor_that_can_read_zero():
    def cook(f): h = warm_house(hour=12).run(60); h.win["desk"] = True; h.faults = dict(f); h.btn = {"hood": True}; h.run(30); h.btn = {"hood": True, "hob": True}; h.run(5); h.btn = {"hood": True}; h.run(20); return h
    assert cook({}).act["hob"]
    for f in ({"relay_hob": "stuck closed"}, {"relay_hob_2": "stuck closed"}, {"hood_flow": "always says yes"}, {"hood_motor": "dead"}): assert not cook(f).act["hob"], f
    for f in ("relay_hob", "relay_hob_2"): h = cook({}); h.faults = {f: "stuck closed"}; h.win["desk"] = False; h.run(20); assert not h.act["hob"], f


def test_the_spare_fan_starts_by_wire_when_one_stop_relay_of_fan_1_is_open_and_no_controller_lives():
    h = H.House(hour=23); h.obey = False; h.run(60); h.faults = {**ALL_DEAD, "relay_stop_f11": "stuck open"}; h.run(120); assert h.air2 > 5


def test_a_dead_spare_fan_is_found_within_a_day_and_the_monthly_test_is_asked_for():
    h = H.House(hour=11.9, soc=1.0); h.faults = {"fan2": "dead"}; h.run(1200, 5); assert any("spare fan" in a for a in h.bus.d["alarms"][0]); h = H.House(hour=11.9, soc=1.0).run(1200, 5); assert not any("spare fan" in a for a in h.bus.d["alarms"][0])
    h.faults = {"test_days": 40}; h.run(5); assert any("MONTHLY TEST" in a for a in h.bus.d["alarms"][0])


def test_a_dead_bed_fan_wakes_people_and_the_bed_alarm_reads_it():
    h = H.House(hour=23, t_out=15); h.obey = False; h.run(300, 5); assert not h.act["danger"]; h.faults = {"bed_fan": "dead"}; h.run(180, 5); assert any("AT THE BED, WAKE UP" in a for a in h.bus.d["alarms"][0]) and h.act["danger"]; h.run(4 * 3600, 10); assert h.bed > 2000 and h.act["air_alarm"]


@pytest.mark.parametrize("faults", [{}, ALL_DEAD])
@pytest.mark.parametrize("what", ["batt_wet", "half"])
def test_water_in_the_battery_or_a_half_that_drops_out_wakes_people_and_means_out(what, faults):
    h = H.House(hour=23).run(60); h.obey = False; h.faults = dict(faults)
    if what == "half": h.faults["half_a"] = "dead"
    else: h.batt_wet = True
    h.run(10); assert h.act["siren"] and (faults or any("BATTERY FAULT, GET OUT" in a for a in h.bus.d["alarms"][0]))
    h = H.House(knob="MAINT").run(60); h.on["a"] = False; h.run(10); assert not h.act["siren"], "somebody works on it"


def test_with_both_fans_standing_still_people_go_out_and_do_not_air():
    h = warm_house().run(60); h.faults = {"fan1": "dead", "fan2": "dead"}; h.run(600, 5); a = [x for x in h.bus.d["alarms"][0] if "BOTH FANS" in x]; assert a and "goes outside" in a[0] and h.act["danger"]


def test_the_battery_table_for_the_night():
    for soc, low, warned in ((.9, 12, False), (.45, 12, True), (.9, 25, True), (1.0, 25, False)):      # with 23.6 kWh (DEC-055) 90% is no longer enough for a hot night, 10.8 kWh asked of one half; it was with 30
        h = H.House(t_out=14, hour=20.5, soc=soc); h.forecast_low = low; h.run(60); assert any("not enough in the battery" in a for a in h.bus.d["alarms"][0]) == warned, (soc, low)


def test_an_empty_house_in_frost_is_drained_before_people_go():
    h = H.House(t_out=5, knob="AWAY", people=0); h.forecast_low = -3; h.run(60); assert any("drain the water before you go" in a for a in h.bus.d["alarms"][0])


def test_the_checks_notice_missing_orders():
    h = warm_house(t_out=33, t_room=28.5); h.faults = {"heatpump": "dead", "heat_alarm": "dead", "CLM": {"say": {"clm_alarm": []}}}; h.run(60); h.lost_t = h.now - 2200; h.t_room = 28.5; h.run(5); assert H.House.RULES[39] in h.harm
