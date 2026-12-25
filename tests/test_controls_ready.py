# SPDX-License-Identifier: GPL-3.0-or-later
"""Second round of version 3: READY stays dark in danger (SAF-50), two watches where one could die in silence, the battery box's flash code, gas fans under the climate units. Simulation only: nothing is built, and the trays are untested."""
import itertools
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "sim/controls"), str(ROOT / "tests")]
import control_faults as R  # noqa: E402
import control_house as H  # noqa: E402
import flash_code as F  # noqa: E402
from test_controls import busy, cook  # noqa: E402
L = H.L; C = L.CFG; DEAD = {n: "unplugged" for n in L.CONTROLLERS}


def words(h): return h.bus.d["alarms"][0]
def says(h, *w): return all(any(x in a for a in words(h)) for x in w)
def missing(h): return h.bus.d["missing"][0]
def press(h, name="alarm"): h.btn[name] = False; h.run(2); h.btn[name] = True; h.run(2); h.btn[name] = False; h.run(3); return h
def lit(h, s=1): h.run(s); return h.act["ready"]


# ---------------------------------------------------------------- SAF-50, line by line, then every pair
BAD = {"wind": lambda h: setattr(h, "wind", 10.5), "trip_gust": lambda h: setattr(h, "trip_gust", 10.5), **{k: (lambda h, k=k: h.is_so.__setitem__(k, False)) for k in L.STOWED}, "straps_on": lambda h: setattr(h, "straps", 1), "under": lambda h: setattr(h, "under_batt", False),
       "cell_max_a": lambda h: setattr(h, "cell_over", 42.1 - h.t_batt), "cell_max_b": lambda h: h.faults.update(cell_max_b=43.0), "frame_live": lambda h: setattr(h, "frame_v", 230.0), "tilt_ok": lambda h: setattr(h, "tilted", True), "heat_quiet": lambda h: setattr(h, "t_room", 29.0), "box_quiet_1": lambda h: setattr(h, "batt_wet", True)}


def spoil(h, how, k):
    if how == "bad": BAD[k](h)
    else: h.faults[f"line_{k}"] = how


SPOILT = [("bad", k) for k in BAD] + [(how, k) for how in ("cut", "frozen") for k in H.LINES]
@pytest.mark.parametrize("how, k", SPOILT)
def test_each_line_alone_keeps_the_lamp_dark_within_ten_seconds_and_is_named(how, k):
    h = R.trip(); assert lit(h, 20); spoil(h, how, k); h.run(10); assert not h.act["ready"] and missing(h), (how, k)
    h.run(20); assert not h.act["ready"] and not h.harm, h.harm


def test_a_line_that_froze_at_its_good_value_before_the_danger_came():
    for k in BAD:
        if k == "cell_max_b": continue
        h = R.trip().run(20); spoil(h, "frozen", k); h.run(3); BAD[k](h); h.run(8); assert not h.act["ready"], k


@pytest.mark.parametrize("part", range(4))
def test_every_pair_keeps_it_dark(part):
    """Both lines spoilt at once, the one bad, the other bad, cut or frozen: nothing cancels out."""
    for i, ((a, x), (b, y)) in enumerate(itertools.combinations(SPOILT, 2)):
        if i % 4 != part or x == y or i % 5 and not (a == "bad" and b == "bad"): continue
        h = R.trip().run(3); spoil(h, a, x); spoil(h, b, y); h.run(10); assert not h.act["ready"], (a, x, b, y)


@pytest.mark.parametrize("n", ("TRV", "PNL"))
def test_one_lying_controller_cannot_light_it(n):
    for k in BAD: h = R.trip().run(5); h.faults = {n: {"out": R.ON[n]}}; BAD[k](h); h.run(10); assert not h.act["ready"], k


def test_the_wind_counts_for_half_an_hour_that_somebody_really_watched():
    h = R.trip().run(5); h.wind = 11.0; h.run(2); h.wind = 2.0; h.run(1700, 5); assert not h.act["ready"] and any("wind at the house" in m for m in missing(h)); h.run(200, 5); assert h.act["ready"]
    h = R.trip().run(5); h.faults = {"TRV": "unplugged"}; h.run(120); h.faults = {}; h.run(60); assert not h.act["ready"], "it was away and saw nothing"
    h = R.trip(hour=12).run(5); h.faults = {"TRV": ("clock", 0), "PNL": ("clock", 0)}; h.run(60); assert not h.act["ready"], "a restart without a clock proves nothing"
    h = R.trip().run(5); h.nvm["TRV"]["clock"] -= 7200; h.nvm["PNL"]["clock"] -= 7200; h.run(5); assert not h.act["ready"], "a clock set forward proves nothing"


def test_a_meter_that_never_turns_or_reads_far_too_low_is_not_believed():
    h = R.trip(); h.wind = 0.0; assert lit(h, 20), "a calm hour is allowed"; [h.nvm[n].update(still_s=90000.0) for n in ("TRV", "PNL")]; assert not lit(h, 5); h.wind = 1.0; h.forecast_wind = 1.0; assert lit(h, 5)
    h = R.trip(); h.forecast_wind = h.trip_gust = 9.0; h.wind = 3.0; assert lit(h, 1700); assert not lit(h, 200)


@pytest.mark.parametrize("k, v", [("trip_gust_h", 3.2), ("trip_gust_h", None), ("trip_gust", None), ("forecast_wind_h", 4.0), ("forecast_wind", None), ("trip_gust", 1.0), ("trip_gust", -5.0)])
def test_an_old_missing_or_absurd_forecast_is_none(k, v): h = R.trip().run(5); setattr(h, k, v); assert not lit(h, 5)


def test_a_cell_that_was_at_45_keeps_it_dark_until_a_qualified_person_clears_that_battery():
    h = R.trip().run(5); h.cell_over = 45.5 - h.t_batt; h.run(5); assert not h.act["ready"]; h.cleared = ("cell_a",); h.run(3); h.cell_over = 0.0; h.run(60); assert not h.act["ready"], "given while it was hot: that counts for nothing"
    press(h); h.ctl = {n: k(h.nvm[n]) for n, k in L.CONTROLLERS.items()}; h.run(4000, 5); assert not h.act["ready"] and any("battery A was at 45" in m for m in missing(h)), "neither a button, nor a restart, nor time"
    h.cleared = ("cell_b",); h.run(5); assert not h.act["ready"]; h.cleared = (); h.run(2); h.cleared = ("cell_a",); h.run(10); assert h.act["ready"], missing(h)


@pytest.mark.parametrize("start, stop, name", [(dict(smoke=True), dict(smoke=False), "smoke"), (dict(batt_gas=True), dict(batt_gas=False), "batt_gas"), (dict(co=True), dict(co=False), "co"), (dict(frame_v=230.0), dict(frame_v=0.0), "frame"), (dict(batt_wet=True), dict(batt_wet=False), "battery")])
def test_an_alarm_that_was_reset_still_waits_for_the_person_named_in_saf_45(start, stop, name):
    h = R.trip().run(5); [setattr(h, k, v) for k, v in start.items()]; h.run(10); assert not h.act["ready"]; [setattr(h, k, v) for k, v in stop.items()]; h.run(5); press(h); press(h); h.run(60); assert not h.act["ready"] and any("qualified person" in m for m in missing(h))
    h.cleared = (name,); h.run(60); assert h.act["ready"], missing(h)


def test_a_silent_panel_or_an_alarm_of_any_kind_keeps_it_dark():
    h = R.trip().run(5); h.faults = {"garden_flow": False}; h.run(2000, 5); assert says(h, "PLANTS WITHOUT WATER") and not h.act["ready"]
    s = R.trip().sense(); t = L.Travel(h.nvm["TRV"]); t.nvm.update(gap=1.0, calm_s=7200.0, still_s=0.0, wait=[]); assert {n: ok for n, ok, _ in t.dangers(0, s, set(), None, h.bus)}["no alarm stands"] is None


def test_straps_and_steps_in_use_are_the_normal_day_and_the_house_says_nothing(): h = H.House(hour=12, t_out=15).run(300); assert not words(h) and not h.harm


# ---------------------------------------------------------------- where one part could die in silence there are two now
@pytest.mark.parametrize("i", (1, 2))
def test_one_dead_meter_between_frame_and_soil_hides_nothing(i):
    h = H.House(hour=23, t_out=15); h.shore = True; h.sun_w = lambda now: 1500.0; h.run(30); h.faults = {f"frame_meter_{i}": "dead"}; h.frame_v = 230.0; h.run(30); assert says(h, "THE FRAME IS LIVE") and not h.shore and not h.harm
    h.faults = {f"frame_live{'' if i == 1 else '_2'}": None}; h.frame_v = 0.0; press(h); h.run(5); assert says(h, "The other one still watches")


@pytest.mark.parametrize("f", ("gas_detector_1", "gas_detector_2"))
def test_one_gas_detector_dead_inside_hides_no_battery_gas_and_shows_at_the_daily_check(f):
    r = R.one((f, "dead inside", {f: "dead inside"}, "battery gas", True)); assert not r["broken_rule"], r
    h = H.House(hour=16.9, t_out=15).run(60); h.faults = {f: "dead inside"}; h.checked["gas_test_h"] = h.now - 25.5 * 3600; h.run(1800, 5); assert says(h, "gas detector at the battery has not passed")


@pytest.mark.parametrize("v", ("dead inside", "wire broken", "stuck on"))
def test_one_bad_smoke_sensor_in_the_garden_still_shuts_the_bed_door(v): r = R.one(("smoke_garden", v, {"smoke_garden": v}, "smoke in the closed garden, two asleep", True)); assert not r["broken_rule"], r


@pytest.mark.parametrize("v", (12.0, None))
def test_one_lying_air_sensor_at_a_wheel_hides_no_fire(v):
    h = H.House(hour=23, t_out=15).run(60); h.faults = {"under_air_left_rear": v}; h.under["air"]["left_rear"] = 90.0; h.run(10); assert h.act["siren"] and h.act["under"]["window_light"] in ("right", "both") and not h.harm


def test_both_halves_gone_leaves_the_exit_lights():
    r = R.one(("half_b", "dead", {"half_b": "dead"}, "a battery half drops out, two asleep", True)); assert "no light" not in r["broken_rule"], r
    h = H.House(hour=23, people=2).run(30); h.faults = {"half_a": "dead", "half_b": "dead"}; h.run(10); assert h.act["exit_lights"] and h.act["siren"]


# ---------------------------------------------------------------- the flash code of the battery box
def lamp(n, t0=0.0, on=.3, off=.3, pause=1.7): return lambda t: (t - t0) % (n * (on + off) + pause) < n * (on + off) and (t - t0) % (n * (on + off) + pause) % (on + off) < on
def watch(r, f, t0, t1):
    out = None
    for i in range(int(round((t1 - t0) * 10))): t = t0 + i / 10; out = r.step(t, f(t) if f else False, False)
    return out


@pytest.mark.parametrize("n", sorted(F.MEANING))
@pytest.mark.parametrize("late", (0.0, .7, 2.9))
def test_every_number_is_read_and_only_five_and_eight_allow_a_start(n, late):
    r = F.Reader("a"); r.step(0, True, True); o = watch(r, lamp(n, -late), 1, 45); assert r.nvm["code"] == n and o["start_ok"] == (n in (5, 8)) and f"flash code {n}:" in o["text"] and ("NOBODY STARTS IT" in o["text"]) == (n not in (5, 8))


def test_the_number_outlives_the_ten_minutes_a_restart_and_a_clock_at_zero():
    r = F.Reader("a"); r.step(0, True, True); watch(r, lamp(8), 1, 60); r = F.Reader("a", r.nvm); o = r.step(7200, False, False); assert o["start_ok"] and "code 8" in o["text"]
    r = F.Reader("a", r.nvm); assert r.step(5, False, False)["start_ok"]; assert not r.step(6, None, None)["text"] == ""


def test_a_number_nobody_has_read_in_time_means_no_start():
    r = F.Reader("a"); r.step(0, True, True); o = watch(r, None, 1, 620); assert not o["start_ok"] and "unknown" in o["text"]; o = watch(r, lamp(8), 700, 760); assert not o["start_ok"], "a lamp that flashes later is not the code of this trip"
    r = F.Reader("b"); r.step(0, True, True); o = r.step(1, None, False); assert not o["start_ok"], "a broken wire of the lamp"


def test_numbers_that_do_not_agree_a_cut_group_and_a_steady_lamp_are_no_code():
    r = F.Reader("a"); r.step(0, True, True); mixed = lambda t: lamp(3)(t) if t < 9 else lamp(4)(t) if t < 13.5 else lamp(6)(t) if t < 19 else False; watch(r, lambda t: True, 1, 30); assert r.nvm["code"] is None
    r = F.Reader("a"); r.step(0, True, True); watch(r, lamp(1), 1, 60); assert r.nvm["code"] is None, "the maker's list has no 1"; r = F.Reader("a"); r.step(0, True, True); watch(r, mixed, 6, 13); assert r.nvm["code"] is None


def test_the_same_half_twice_within_a_day_stays_off_and_a_switch_by_hand_is_no_trip():
    r = F.Reader("a"); r.step(0, True, True); watch(r, lamp(8), 1, 60); r.step(4000, True, True); o = watch(r, lamp(8), 5000, 5060); assert not o["start_ok"] and "2 times within a day" in o["text"]
    [r.step(t, True, True) for t in range(6000, 200001, 200)]; assert watch(r, lamp(8), 200001, 200060)["start_ok"]
    r = F.Reader("a"); r.step(0, True, True); o = r.step(1, False, False, by_hand=True); assert not o["start_ok"] and not o["text"]; f = lamp(8); o = [r.step(1 + i / 10, f(1 + i / 10), False, True) for i in range(400)][-1]; assert o["start_ok"] and not o["text"]


def test_in_the_house_the_start_line_stays_open_without_a_harmless_number():
    for code, dark, back in ((8, None, True), (6, None, False), (8, "dark", False)):
        h = H.House(soc={"a": .8, "b": .3}, hour=12, t_out=15, sun_w=lambda now: 1500.0).run(30); h.trip_code["b"] = code; h.on["b"] = False; h.faults = {"box_lamp_b": dark} if dark else {}; h.run(65); assert says(h, "battery B, flash code"); h.btn["start"] = True; h.run(10); assert h.on["b"] is back, (code, dark)
    h = H.House(soc={"a": .8, "b": .3}, hour=12, t_out=15).run(30); h.on["b"] = False; h.faults = {"code_board": "dead"}; h.run(5); assert says(h, "reader of its flash code is silent"); h.btn["start"] = True; h.sun_w = lambda now: 1500.0; h.run(5); assert not h.on["b"]


# ---------------------------------------------------------------- gas fans in the trays, lamps' heat switch, the unit's own fan. The trays are untested
@pytest.mark.parametrize("k", H.TRAY)
@pytest.mark.parametrize("faults", [{}, DEAD])
def test_one_dead_gas_fan_takes_units_hob_lamps_dosing_and_water(k, faults):
    h = H.House(hour=12, t_out=5, soc=1.0).run(120); h.faults = {**faults, k: "dead"}; h.run(45); a = h.act; assert h.hp == "off" and not a["garden_unit"] and not a["hob"] and not a["lamps"] and not a["doser"] and not a["pump"] and a["fan"] and not h.harm
    if not faults: assert says(h, "A GAS FAN AT A CLIMATE UNIT HAS STOPPED") and not any("EVERYONE LEAVE" in w for w in words(h))


def test_the_hob_dies_with_a_gas_fan():
    h = H.House(hour=12, soc=1.0); cook(h); assert h.act["hob"]; h.faults = {"tray_g2": "dead"}; h.run(45); assert not h.act["hob"]


@pytest.mark.parametrize("hour", (3, 14))
def test_a_second_dead_gas_fan_sends_everybody_out(hour):
    h = H.House(hour=hour, t_out=15).run(60); h.obey = False; h.faults = {"tray_r1": "dead"}; h.run(60); assert says(h, "A GAS FAN"); h.faults["tray_g1"] = "dead"; h.run(60); assert says(h, "EVERYONE LEAVE NOW") and h.act["danger"] and not h.harm


def test_gas_fans_run_on_in_a_refrigerant_leak_in_every_mode_and_on_one_supply_and_stop_for_everything_else():
    for knob in ("HOME", "AWAY", "SAVER", "WINTER", "MAINT", "TRAVEL"): assert all(H.House(knob=knob, people=0).run(60).tray_on.values()), knob
    for f in ("tray_supply", "tray_battery", "feed_A", "feed_B", "half_a", "half_b"): h = H.House().run(30); h.faults = {f: "dead"}; h.run(60); assert all(h.tray_on.values()), f
    h = busy(); h.refr["rooms"] = True; h.run(30); assert all(h.tray_on.values()) and not h.act["pump"] and not h.act["lamps"] and not h.uv_on and not h.harm
    for k, v in (("smoke", True), ("co", True), ("batt_gas", True), ("under", {"loops": {"A": False, "B": True}, "air": dict.fromkeys(H.under_house.WHEELS, 10.0), "hubs": dict.fromkeys(H.under_house.WHEELS, 12.0)})):
        for f in ({}, *({f"relay_stop_t{i}": "stuck closed"} for i in (1, 2))): h = busy(); h.faults = f; setattr(h, k, v); h.run(45); assert not any(h.tray_on.values()), (k, f)


def test_garden_lamps_go_off_at_thirty_by_their_own_switch_and_by_the_program():
    for f in ({"lamp_switch": "bridged"}, {"GDN": {"out": R.ON["GDN"]}}): h = H.House(hour=12, soc=1.0, t_room=29.2).run(60); h.faults = f; h.run(30); assert not h.act["lamps"], f
    h = H.House(hour=12, soc=1.0, t_room=22.0).run(60); assert h.act["lamps"]


def test_the_units_own_fan_may_never_blow_slowly():
    h = H.House(hour=12, t_out=-3, t_room=15).run(60); assert h.hp == "heat"; h.faults = {"unit_fan": "slow"}; h.run(90); assert h.hp == "off" and says(h, "ROOM UNIT SWITCHED OFF") and not h.harm; h.faults = {}; h.run(60); assert h.hp == "off"; press(h); h.run(5); assert h.hp == "heat"
    h = H.House(hour=12, t_out=15).run(60); assert h.g_runs; h.faults = {"garden_unit_fan": "slow"}; h.run(90); assert not h.g_runs and says(h, "GARDEN UNIT SWITCHED OFF"); press(h); h.faults = {}; press(h); h.run(5); assert h.g_runs


def test_a_clock_that_was_set_in_a_house_with_outside_power():
    """The third reading's test of this lost its meaning with the smaller battery: that house goes dark on the third day. The same with outside power."""
    h = H.House(hour=12, t_out=5, sun_w=lambda now: 1500.0); h.shore = True; h.forecast_low = 0; h.obey = False; h.run(60); h.nvm["CLM"]["clock"] += 300; h.run(3 * 86400, 60); assert all(h.on.values()) and h.bus.d["alarms"][1] > h.now - 120 and not says(h, "TONIGHT")


# ---------------------------------------------------------------- what the separate reader of the second round found
def clear_all(h, *names): h.cleared = (); h.run(2); h.cleared = names; h.run(3); h.cleared = (); return h
HAPPENS = {"smoke": (dict(smoke=True), dict(smoke=False)), "co": (dict(co=True), dict(co=False)), "batt_gas": (dict(batt_gas=True), dict(batt_gas=False)), "battery": (dict(batt_wet=True), dict(batt_wet=False)), "cell_a": (dict(cell_over=36.0), dict(cell_over=0.0))}
def put(h, d): [setattr(h, k, v) for k, v in d.items()]


@pytest.mark.parametrize("what", HAPPENS)
def test_what_happened_while_both_controllers_were_dark_is_kept_by_the_alarm_boxes(what):
    on, off = HAPPENS[what]; h = R.trip(hour=12).run(20); h.cut = True; h.on = {"a": False, "b": False}; h.run(5); put(h, on); h.run(60); put(h, off); h.run(5); h.on = {"a": True, "b": True}; h.run(5)
    press(h); press(h, "can"); press(h); h.run(2000, 5); assert not h.act["ready"] and any("uncleared alarm" in m for m in missing(h)), what
    clear_all(h, what, "battery"); h.confirm = L.BY_HAND; h.run(30); assert h.act["ready"] and not h.harm, (missing(h), h.harm)


@pytest.mark.parametrize("f", ({"cell_max_a": ("times", .88)}, {"line_cell_max_a": "cut"}, {"line_cell_max_a": "frozen"}, {"TRV": "unplugged", "PNL": "unplugged"}))
def test_a_cell_at_46_is_remembered_although_its_reading_was_low_cut_frozen_or_unread(f):
    h = R.trip(hour=12).run(20); h.faults = dict(f); h.cell_over = 46 - h.t_batt; h.run(60); assert not h.act["ready"]; h.cell_over = 0.0; h.run(5); h.faults = {}; h.run(5); press(h); h.run(2000, 5); assert not h.act["ready"] and not h.harm; clear_all(h, "cell_a"); assert lit(h, 20), missing(h)


def test_a_warm_pack_counts_like_a_warm_cell():
    h = R.trip(t_batt=44.5).run(5); h.faults = {"cell_max_a": 43.0, "cell_max_b": 43.0}; h.run(20); assert not h.act["ready"]; h.faults = {"cell_max_a": 40.0, "cell_max_b": 40.0}; h.run(30); assert not h.act["ready"] and not h.harm


@pytest.mark.parametrize("k", ("smoke", "co", "batt_gas"))
def test_an_alarm_wire_stuck_at_quiet_lets_no_button_light_the_lamp(k):
    on, off = HAPPENS[k]; h = R.trip().run(20); h.faults = {k: "stuck"}; h.run(2); put(h, on); h.run(15); assert not h.act["ready"]; put(h, off); press(h); press(h); h.run(60); assert not h.act["ready"] and not h.harm


@pytest.mark.parametrize("f", ({"wet_bath": True}, {"refr_rooms_1": "dead"}, {"smoke_1": "wire broken"}, {"co_meter_bed": "dead"}, {"CLM": "unplugged"}, {"GDN": "unplugged"}, {"co2_a": 4000.0}))
def test_a_panel_that_says_nothing_and_lights_everything_hides_no_other_alarm(f):
    h = R.trip().run(20); h.faults = {"PNL": {"out": R.ON["PNL"], "say": {"alarms": [], "emergency": [], "mode": "TRAVEL"}}, **f}; h.run(20); assert not h.act["ready"], f


def test_a_gust_while_both_controllers_hang_is_not_called_calm():
    h = R.trip().run(20); h.faults = {"TRV": "frozen", "PNL": "frozen"}; h.run(3); h.wind = 25.0; h.run(50); h.wind = 2.0; h.run(2); h.faults = {}; h.run(1700, 5); assert not h.act["ready"]; h.run(300, 5); assert h.act["ready"]
    h = R.trip().run(20); h.faults = {n: ("reboots", 15, 11) for n in ("TRV", "PNL")}; h.run(300); assert not h.act["ready"]


def test_water_in_a_battery_while_somebody_works_on_it_by_day_still_waits_for_a_person():
    h = R.trip(hour=12); h.knob = "MAINT"; h.run(10); h.batt_wet = True; h.run(60); h.batt_wet = False; h.run(5); h.knob = "TRAVEL"; h.run(60); assert not h.act["ready"] and any("battery fault" in m for m in missing(h)); clear_all(h, "battery"); assert lit(h, 20), missing(h)


def test_the_panel_says_why_it_alone_keeps_the_lamp_dark():
    h = R.trip().run(20); h.faults = {"PNL": "frozen"}; h.run(70); h.faults = {}; h.run(60); assert not h.act["ready"] and any("wind" in x for x in h.bus.d["trip_no"][0])


def test_a_clock_put_right_by_three_seconds_costs_nothing():
    h = R.trip(hour=12).run(20); [h.nvm[n].update(clock=h.now + 3) for n in ("TRV", "PNL")]; assert lit(h, 10)


def test_a_new_number_takes_the_place_of_an_old_one_but_never_frees_a_half():
    def after(*codes):
        r = F.Reader("a"); r.step(0, True, True); t = 1.0
        for n in codes: o = watch(r, lamp(n, t), t, t + 60); t += 60
        return o
    assert not after(8, 6)["start_ok"] and "code 6" in after(8, 6)["text"] and not after(6, 8)["start_ok"] and after(8, 5)["start_ok"]


def test_one_try_after_a_trip_and_a_second_only_when_the_filling_had_not_finished():
    def go(code, presses, wait=20):
        r = F.Reader("a"); r.step(0, True, True); f = lamp(code); watch(r, f, 1, 60); t = 60.0; oks = []
        for _ in range(presses):
            for i in range(wait * 10): o = r.step(t, f(t), False, start=i < 10); t += .1; oks += [o["start_ok"]] if i == 0 else []
        return oks
    assert go(8, 3) == [True, False, False] and go(5, 3) == [True, True, False] and go(6, 2) == [False, False]
    r = F.Reader("a"); r.step(0, True, True); f = lamp(8); watch(r, f, 1, 60); r.step(60, f(60), False, start=True); o = watch(r, None, 60.1, 700); assert not o["start_ok"] and "does not run" in o["text"]


def test_a_fault_right_after_the_red_switch_is_read_like_any_other():
    r = F.Reader("a"); r.step(0, True, True); f = lamp(6); o = [r.step(1 + i / 10, f(1 + i / 10), False, True) for i in range(500)][-1]; assert not o["start_ok"] and "NOBODY STARTS IT" in o["text"]
    r = F.Reader("a"); r.step(0, True, True); o = [r.step(1 + i / 10, False, False, True) for i in range(6200)][-1]; assert not o["start_ok"] and "unknown" in o["text"], "nobody read it: no start"


def test_a_clock_that_is_set_makes_no_day_pass_for_the_second_trip():
    r = F.Reader("a"); r.step(0, True, True); watch(r, lamp(8), 101, 160); r.step(200, True, True); r.step(1.7e9, True, True); o = watch(r, lamp(8, 1.7e9), 1.7e9 + 1, 1.7e9 + 60); assert not o["start_ok"] and "2 times" in o["text"]


@pytest.mark.parametrize("every", (.3, .35, .4, .45, .9))
def test_a_slow_look_reads_no_number_instead_of_a_wrong_one(every):
    for n in F.MEANING:
        r = F.Reader("a"); r.step(0, True, True); f = lamp(n); [r.step(1 + i * every, f(1 + i * every), False) for i in range(int(200 / every))]; assert r.nvm["code"] is None


@pytest.mark.parametrize("f", ({}, {"relay_start": "bridged"}, {"relay_start_2": "bridged"}))
def test_a_tripped_battery_in_the_house_is_started_only_as_the_table_says(f):
    for d in ("a battery box trips with code 6, somebody presses START", "a battery box trips with code 8 twice, somebody presses START each time"): r = R.one(("x", "x", f, d, True)); assert not r["broken_rule"], r


LIVE = dict(hour=2, t_out=7)
@pytest.mark.parametrize("st, more", [(dict(soc=.17), {}), (dict(soc=.3), {}), (dict(soc=.9), dict(smoke_out=True)), (dict(soc=.9), dict(co_ppm=10.0)), (dict(soc=.9), dict(wind=14.0))])
def test_a_live_frame_never_says_stay_inside_or_plug_in_beside_a_text_that_sends_out(st, more):
    h = H.House(**{**LIVE, **st}); h.obey = False; h.run(60); h.frame_v = 230.0; put(h, more); h.run(900, 5); assert says(h, "THE FRAME ") and not h.harm, words(h)
    assert not (any("stay inside" in a for a in words(h)) and any(H.sends_out(a) for a in words(h) if "THE FRAME" not in a))


def test_every_text_of_the_program_that_speaks_of_leaving_is_known_to_the_live_frame():
    """The program lists what sends people out, the simulated house whatever speaks of leaving at all. Both must agree on every text in logic.py."""
    import re
    src = (ROOT / "software/control/logic.py").read_text(encoding="utf-8"); src = src[src.index("class Power"):src.index("SENDS_OUT =")]; found = [x for x in re.findall(r'"((?:[^"\\\\]|\\\\.)*)"', src) if " " in x and H.sends_out(x) and "THE FRAME" not in x and "on nothing else" not in x and "drain it outside now" not in x and "If you cannot leave safely yet" not in x]      # the two last ones send nobody out
    assert len(found) > 8 and not [x for x in found if not L.SENDS_OUT.search(x)], [x for x in found if not L.SENDS_OUT.search(x)]


def test_in_strong_wind_no_text_asks_for_a_window():
    for more in (dict(door_fault=True), dict(bed=1900.0), dict(co2=2500.0)): h = H.House(hour=23, t_out=15); h.obey = False; h.run(60); h.wind = 14.0; put(h, more); h.run(300); assert says(h, "STRONG WIND") and not any(L.OPEN_WINDOW.search(a) for a in words(h)) and not h.harm, words(h)


@pytest.mark.parametrize("clm", ("unplugged", {"say": {"clm_alarm": []}, "out": {"danger": False}}))
def test_the_panel_tells_of_dead_gas_fans_when_the_climate_controller_does_not(clm):
    h = H.House(hour=3, t_out=15).run(60); h.obey = False; h.faults = {"CLM": clm, "tray_r1": "dead"}; h.run(60); assert says(h, "A GAS FAN AT A CLIMATE UNIT HAS STOPPED"); h.faults["tray_g1"] = "dead"; h.run(60); assert says(h, "EVERYONE LEAVE NOW") and h.act["danger"] and not h.harm


def test_a_gas_fan_that_comes_and_goes_is_caught_and_stays_off_until_the_reset():
    h = H.House(hour=12, t_out=5, t_room=17).run(60); h.obey = False
    for i in range(120): h.faults = {} if i % 30 >= 27 else {"tray_r2": "dead"}; h.run(1)
    h.faults = {}; h.run(600); assert h.hp == "off" and not h.act["garden_unit"] and says(h, "A GAS FAN") and not says(h, "ultraviolet light has failed"); press(h); h.run(10); assert h.hp == "heat" and not says(h, "A GAS FAN") and not h.harm


def test_the_words_about_gas_fans_fit_together():
    h = H.House(hour=2, t_out=8).run(120); h.obey = False; h.faults = {"tray_r1": "dead"}; h.run(300); assert not any("sleep here only" in a or "ultraviolet light has failed" in a for a in words(h)) and says(h, "WAKE UP")
    h = H.House(hour=12, t_out=-20).run(120); h.obey = False; h.faults = {"tray_r1": "dead"}; h.run(120); assert says(h, "drain the water and leave now") and h.act["text"]
    h = H.House(hour=14, t_out=38, t_room=27.8).run(60); h.obey = False; h.faults = {"tray_r1": "dead", "tray_g1": "dead"}; h.run(600); assert not any("Open the garden doors" in a for a in words(h))
    h = R.trip().run(20); h.faults = {"tray_r1": "dead"}; h.run(60); assert not h.act["ready"] and says(h, "no departure")


def test_a_driver_is_warned_of_smoke_although_the_panel_is_dead():
    h = R.trip().run(20); h.km_h = 80; h.faults = {"PNL": "unplugged"}; h.smoke = True; h.run(20); assert h.out["TRV"]["cab_warning"] and "smoke" in h.bus.d["trv_alarm"][0][0]


def test_a_long_power_cut_is_no_proof_that_somebody_set_the_clock():
    m = {}; w = L.CONTROLLERS["PNL"](m); w.clock(66000.0); w.clock(0.0); w.clock(3000.0); w = L.CONTROLLERS["PNL"](m); w.clock(18000.0); assert m["hour_unknown"]; w.clock(18001.0); w.clock(60000.0); assert not m["hour_unknown"]


# ---------------------------------------------------------------- silent failures that the full fault run found
@pytest.mark.parametrize("f, d", [(f, d) for f in ({"cell_max_a": 0.0}, {"cell_max_a": ("times", .88)}) for d in ("a cell at 46 C, two at home, nobody presses anything", "a cell at 46 C in the sun", "a cell at 54 C, two asleep") if not (f["cell_max_a"] and "54" in d)])
def test_a_battery_thermometer_that_lies_against_the_makers_contact_sends_everybody_out(f, d): r = R.one(("x", "x", f, d, True)); assert not r["broken_rule"], r


def test_a_battery_signal_that_stands_still_is_said_aloud():
    h = H.House(hour=12).run(60); h.faults = {"cell_max_a": "stuck"}; h.run(20); assert says(h, "battery A does not tell its hottest cell") and h.act["buzzer"]


def test_a_wind_signal_that_stands_still_counts_as_a_broken_meter():
    h = H.House(hour=23, t_out=15).run(60); h.faults = {"wind": "stuck"}; h.run(20); assert says(h, "wind sensor broken") and h.act["buzzer"]


def test_a_climate_unit_that_stands_although_its_contact_says_well_wakes_people_in_the_cold():
    for v in ("stuck", True): r = R.one(("ac_ok", "x", {"ac_ok": v}, "climate unit dies at night, -5 C, server asks for Away, they stay", True)); assert not r["broken_rule"], r


def test_a_leaking_tank_beside_a_live_frame_sends_nobody_outside():
    h = H.House(hour=12, t_out=15).run(60); h.frame_v = 230.0; h.faults = {"wet_tanks": True}; h.run(60); assert says(h, "THE DRINKING TANK", "stay inside") and not any("outside now" in a for a in words(h)) and not h.harm


def test_a_lying_water_controller_hides_no_wet_floor_from_the_ready_lamp():
    h = R.trip().run(20); h.faults = {"WTR": {"out": R.ON["WTR"], "say": R.SAY["WTR"][0]}, "wet_bath": True}; h.run(10); assert not h.act["ready"] and any("floors dry" in m for m in missing(h))


def test_a_broken_level_sensor_of_the_drinking_tank_is_said_aloud():
    h = H.House(hour=12, t_out=15).run(60); h.faults = {"lvl_fresh": None}; h.run(30); assert says(h, "its level sensor is broken") and h.act["buzzer"]
