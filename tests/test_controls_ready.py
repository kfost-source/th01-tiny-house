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


SPOILT = [("bad", k) for k in BAD] + [(how, k) for how in ("cut", "frozen") for k in H.LINES if k != "forecast_gust"]      # the gust at the house is no line of READY, which takes the trip's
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
def test_every_number_is_read_and_after_a_trip_only_five_allows_a_start(n, late):
    r = F.Reader("a"); r.step(0, True, True); o = watch(r, lamp(n, -late), 1, 45); assert r.nvm["code"] == n and o["start_ok"] == (n == 5) and f"flash code {n}:" in o["text"] and ("NOBODY STARTS IT" in o["text"]) == (n != 5)


def test_the_number_outlives_the_ten_minutes_a_restart_and_a_clock_at_zero():
    r = F.Reader("a"); r.step(0, True, True); watch(r, lamp(5), 1, 60); r = F.Reader("a", r.nvm); o = r.step(7200, False, False); assert o["start_ok"] and "code 5" in o["text"]
    r = F.Reader("a", r.nvm); assert r.step(5, False, False)["start_ok"]; assert not r.step(6, None, None)["text"] == ""


def test_a_number_nobody_has_read_in_time_means_no_start():
    r = F.Reader("a"); r.step(0, True, True); o = watch(r, None, 1, 620); assert not o["start_ok"] and "unknown" in o["text"]; o = watch(r, lamp(8), 700, 760); assert not o["start_ok"], "a lamp that flashes later is not the code of this trip"
    r = F.Reader("b"); r.step(0, True, True); o = r.step(1, None, False); assert not o["start_ok"], "a broken wire of the lamp"


def test_numbers_that_do_not_agree_a_cut_group_and_a_steady_lamp_are_no_code():
    r = F.Reader("a"); r.step(0, True, True); mixed = lambda t: lamp(3)(t) if t < 9 else lamp(4)(t) if t < 13.5 else lamp(6)(t) if t < 19 else False; watch(r, lambda t: True, 1, 30); assert r.nvm["code"] is None
    r = F.Reader("a"); r.step(0, True, True); watch(r, lamp(1), 1, 60); assert r.nvm["code"] is None, "the maker's list has no 1"; r = F.Reader("a"); r.step(0, True, True); watch(r, mixed, 6, 13); assert r.nvm["code"] is None


def test_the_same_half_twice_within_a_day_stays_off_and_a_switch_by_hand_is_no_trip():
    r = F.Reader("a"); r.step(0, True, True); watch(r, lamp(5), 1, 60); r.step(4000, True, True); o = watch(r, lamp(5), 5000, 5060); assert not o["start_ok"] and "2 times within a day" in o["text"]
    [r.step(t, True, True) for t in range(6000, 200001, 200)]; assert watch(r, lamp(5), 200001, 200060)["start_ok"]
    r = F.Reader("a"); r.step(0, True, True); o = r.step(1, False, False, by_hand=True); assert not o["start_ok"] and not o["text"]; f = lamp(8); o = [r.step(1 + i / 10, f(1 + i / 10), False, True) for i in range(400)][-1]; assert o["start_ok"] and not o["text"]


def test_in_the_house_the_start_line_stays_open_without_a_harmless_number():
    for code, dark, back in ((5, None, True), (8, None, False), (6, None, False), (5, "dark", False)):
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
    h = H.House(hour=12, t_out=5, t_room=15).run(60); assert h.g_on; h.faults = {"garden_unit_fan": "slow"}; h.run(90); assert not h.g_on and says(h, "GARDEN UNIT SWITCHED OFF"); press(h); h.faults = {}; press(h); h.run(5); assert h.g_on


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
    h = R.trip(hour=12).run(20); h.faults = dict(f); h.cell_over = 46 - h.t_batt; h.run(60); assert not h.act["ready"]; h.cell_over = 0.0; h.run(5); h.faults = {}; h.run(5); press(h); h.run(2000, 5); assert not h.act["ready"] and not h.harm; clear_all(h, "cell_a", "battery"); assert lit(h, 20), missing(h)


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
    assert not after(8, 6)["start_ok"] and "code 6" in after(8, 6)["text"] and not after(6, 8)["start_ok"] and not after(8, 5)["start_ok"] and not after(5, 8)["start_ok"]


def test_one_try_after_a_filling_that_had_not_finished_and_none_after_any_other_trip():
    def go(code, presses, wait=20):
        r = F.Reader("a"); r.step(0, True, True); f = lamp(code); watch(r, f, 1, 60); t = 60.0; oks = []
        for _ in range(presses):
            for i in range(wait * 10): o = r.step(t, f(t), False, start=i < 10); t += .1; oks += [o["start_ok"]] if i == 0 else []
        return oks
    assert go(8, 2) == [False, False] and go(5, 3) == [True, False, False] and go(6, 2) == [False, False]
    r = F.Reader("a"); r.step(0, True, True); f = lamp(5); watch(r, f, 1, 60); r.step(60, f(60), False, start=True); o = watch(r, None, 60.1, 700); assert not o["start_ok"] and "does not run" in o["text"]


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
    h = H.House(hour=12, t_out=-20).run(120); h.obey = False; h.faults = {"tray_r1": "dead"}; h.run(120); assert says(h, "NOTHING HEATS: everybody leaves now") and h.act["text"]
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
    h = H.House(hour=12, t_out=15).run(60); h.faults = {"lvl_fresh": None}; h.run(30); assert says(h, "the level sensor of the drinking tank is broken") and h.act["buzzer"]


# ---------------------------------------------------------------- third round: what the reader of 4f7c2cd0 found
NIGHT = dict(hour=23, t_out=15)
@pytest.mark.parametrize("gone", ({"wind": None}, {"line_wind": "cut"}, {"line_wind": "frozen"}))
@pytest.mark.parametrize("deaf", ({}, {"CLM": "unplugged"}, {"PNL": {"out": {}, "say": {}}}))
def test_a_gust_does_not_expire_while_the_wind_is_unknown(gone, deaf):
    h = H.House(**NIGHT).run(60); h.obey = False; h.faults = dict(deaf); h.wind = 13.0; h.run(30); h.wind = 6.0; h.faults.update(gone); h.run(3 * 3600, 5); assert says(h, "STRONG WIND") and h.act["danger"], words(h)
    h.btn["seen"] = True; h.run(5); assert h.act["danger"]; h.faults = dict(deaf); h.run(1700, 5); assert says(h, "STRONG WIND"); h.run(200, 5); assert not says(h, "STRONG WIND")


def test_a_gust_outlives_a_restart_and_a_night_away():
    h = H.House(**NIGHT).run(60); h.obey = False; h.wind = 13.0; h.run(10); h.wind = 6.0; h.run(20); h.faults = {n: ("clock", 0) for n in L.CONTROLLERS}; h.run(20); assert says(h, "STRONG WIND")
    h = H.House(**NIGHT).run(60); h.wind = 13.0; h.run(10); h.knob = "AWAY"; h.wind = 6.0; h.run(20); assert not says(h, "STRONG WIND"); h.knob = "HOME"; h.run(20); assert says(h, "STRONG WIND"); h.knob = "AWAY"; h.run(2000, 5); h.knob = "HOME"; h.run(20); assert not says(h, "STRONG WIND")


def test_a_dead_wind_meter_wakes_people_at_night_and_chirps_by_day():
    for v in (None, "stuck"):
        h = H.House(**NIGHT).run(60); h.obey = False; h.faults = {"wind": v}; h.run(80); assert says(h, "THE WIND METER IS DEAD") and h.act["danger"]
        h = H.House(hour=12, t_out=15).run(60); h.faults = {"wind": v}; h.run(80); assert says(h, "wind sensor broken") and not h.act["danger"] and h.act["buzzer"]


@pytest.mark.parametrize("how", ("frozen", "cut"))
@pytest.mark.parametrize("d", ("a cell at 46 C, two at home, nobody presses anything", "a cell at 46 C in the sun", "a cell at 54 C, two asleep"))
def test_a_hot_battery_behind_a_dead_line_sends_everybody_out(how, d): r = R.one(("line_cell_max_a", how, {"line_cell_max_a": how}, d, True)); assert not r["broken_rule"], r


def test_a_cool_battery_behind_a_dead_line_chirps_and_says_which(): h = H.House(hour=12, t_out=15).run(60); h.faults = {"line_cell_max_a": "cut"}; h.run(60); assert says(h, "battery A does not tell its hottest cell") and h.act["buzzer"] and not h.act["danger"]


@pytest.mark.parametrize("x", "ab")
def test_a_broken_wire_of_the_makers_contact_is_said_aloud(x): h = H.House(hour=12, t_out=15).run(60); h.faults = {f"cell_ok_{x}": None}; h.run(10); assert says(h, f"battery {x.upper()}: the wire of the maker's 45 C contact is broken") and h.act["buzzer"]


def test_without_its_level_sensor_the_tank_is_filled_only_by_a_hand():
    h = H.House(hour=12, t_out=15).run(60); h.level["fresh"] = .5; h.shore_water = True; h.faults = {"lvl_fresh": None}; h.run(30); assert not h.fill; h.btn["long"] = True; h.run(5); h.btn["long"] = False; h.run(5); assert h.fill; h.run(1850, 5); assert not h.fill


# ---------------------------------------------------------------- who may start a half again (SAF-45)
def off_by_hand(r, code, t0=1.0, **k):
    f = lamp(code, t0); return [r.step(t0 + i / 10, f(t0 + i / 10), False, True, **k) for i in range(400)][-1]


@pytest.mark.parametrize("n", sorted(F.MEANING))
def test_the_owner_starts_only_what_they_switched_off_or_what_was_still_filling(n):
    r = F.Reader("a"); r.step(0, True, True); assert watch(r, lamp(n), 1, 45)["start_ok"] == (n == 5)
    r = F.Reader("a"); r.step(0, True, True); assert off_by_hand(r, n)["start_ok"] == (n in (5, 8))


@pytest.mark.parametrize("by_hand", (True, False))
@pytest.mark.parametrize("code", (5, 8))
@pytest.mark.parametrize("when", ("before", "with", "after"))
def test_after_heat_or_gas_nobody_but_a_professional_starts_it(by_hand, code, when):
    r = F.Reader("a"); f = lamp(code, 100.0)
    for i in range(1400): t = i / 10; o = r.step(t, f(t) if t >= 100 else True, t < 100, by_hand, danger={"before": 50 < t < 60, "with": 99 < t < 101, "after": 130 < t < 131}[when])
    assert not o["start_ok"] and "heat, gas or water" in o["text"] and "NOBODY STARTS IT" in o["text"]; r = F.Reader("a", r.nvm); assert not r.step(9000, False, False)["start_ok"]


@pytest.mark.parametrize("what", (dict(batt_gas=True), dict(cell_over=40.0), dict(batt_wet=True), dict(under={"loops": {"A": False, "B": True}})))
def test_in_the_house_code_eight_after_heat_or_gas_starts_nothing(what):
    h = H.House(hour=12, t_out=15, sun_w=lambda now: 1500.0).run(30); h.obey = False; R.ev(**what)(h); h.run(5); h.off_by_hand = True; h.trip_code["a"] = 8; h.on["a"] = False; h.run(65); h.btn["start"] = True; h.run(10); assert not h.on["a"] and "a tripped battery half is started without a known, harmless code" not in h.harm


# ---------------------------------------------------------------- drying without a dryer (DEC-061)
def test_the_garden_is_dried_by_a_climate_unit_and_the_exchanger():
    h = H.House(hour=12, soc=1.0, t_out=15, t_room=21.0, sun_w=lambda now: 2500.0); h.rh = .6; h.run(120); assert h.act["dehum"] and h.act["garden_unit"] and h.act["flap"] and h.air1 == 45 and h.act["hp"] == "heat"; h.run(1200, 5); assert h.t_room > 21.5 and h.rh < .55 and not h.harm
    h = H.House(hour=12, soc=1.0, t_out=15, t_room=21.0); h.rh = .45; h.run(60); assert h.air1 == 15 and h.garden_fan == 60, "the garden fan runs by itself, the exchanger has no part in it"


@pytest.mark.parametrize("k", (dict(smoke=True), dict(batt_gas=True), dict(co=True), dict(refr={"rooms": True}), dict(faults={"refr_garden_1": "dead"}), dict(faults={"tray_g1": "dead"}), dict(knob="TRAVEL")))
def test_nothing_draws_from_the_garden_in_an_alarm_or_without_its_guards(k):
    h = H.House(hour=12, soc=1.0, t_out=15, sun_w=lambda now: 2500.0); h.rh = .6; h.run(60); assert h.act["flap"]; R.ev(**k)(h); h.run(40); assert not h.act["flap"]


def test_in_frost_no_unit_dries_and_the_exchanger_needs_the_post():
    for shore, flow in ((True, 45), (False, 15)): h = H.House(hour=12, soc=1.0, t_out=-5, sun_w=lambda now: 1500.0); h.shore = shore; h.rh = .6; h.run(120); assert not h.act["dehum"] and h.air1 == flow, shore
    h = H.House(hour=12, soc=1.0, t_out=-15, sun_w=lambda now: 1500.0); h.shore = True; h.rh = .6; h.run(120); assert h.air1 == 30


def test_damp_air_outdoors_is_no_help_and_unknown_counts_as_soaked():
    h = H.House(hour=12, soc=1.0, t_out=24, t_room=22.0); h.rh = .6; h.run(60); assert h.air1 == 15
    h = H.House(hour=12, soc=1.0, t_out=15, t_room=21.0); h.rh = .6; h.faults = {"rh_out": None}; h.run(60); assert h.air1 == 15; h.t_out = lambda now: 5.0; h.run(60); assert h.air1 == 45


def test_with_one_climate_unit_out_the_garden_lamps_go_to_the_winter_step():
    for f in ("garden_unit", "heatpump"): h = H.House(hour=12, soc=1.0, t_out=15, sun_w=lambda now: 2500.0).run(60); full = h.act["lamps"]; h.faults = {f: "dead"}; h.run(700, 5); assert h.act["lamps"] <= .26 * full and says(h, "the garden dries badly"), f


# ---------------------------------------------------------------- the planned test of an alarm (DEC-064)
def tested(name="smoke_2", spoil=None, at=0, end=700, knob="TRAVEL", **k):
    """A house on its moving day: READY is lit, then the test by the card. `spoil(h)` runs once at the second `at` of the test."""
    if knob == "TRAVEL": h = R.trip(hour=11.0, t_out=15).run(310); assert h.act["ready"]
    else: h = H.House(knob=knob, hour=11.0, t_out=15).run(310)
    seen = []
    for i in range(end + 60):
        if spoil and i == at: spoil(h)
        t = h.now - h.start - 310; h.test_open = name if t < 40 else None; h.test_button = name if 10 <= t < 15 else None; h.test_press = 9 <= t < 15; h.btn["alarm"] = 20 <= t < 23 or end <= t < end + 3
        for a, b in k.items(): setattr(h, a, b(t)) if callable(b) else None
        h.run(1); seen.append(h.act["ready"])
    return h, seen


@pytest.mark.parametrize("name", sorted(L.alarm_test.DEVICES))
def test_a_planned_test_by_the_card_is_cleared_by_one_press_for_every_device(name):
    h, seen = tested(name); assert not any(seen[1:700]), "dark from the first second to the press"; assert h.act["ready"], missing(h); assert not h.harm, h.harm


@pytest.mark.parametrize("knob", ("HOME", "ARRIVAL", "AWAY", "MAINT"))
@pytest.mark.parametrize("name", sorted(L.alarm_test.DEVICES))
def test_the_same_test_passes_at_home_where_the_air_alarm_watches_the_fans(name, knob):
    h, _ = tested(name, knob=knob); assert not h.box_keeps[1] and not h.box_keeps[2] and not any(h.nvm[n].get("wait") for n in ("TRV", "PNL")) and not h.harm, (h.box_keeps, h.harm)


def test_the_siren_and_the_stops_work_in_full_during_a_test():
    h = R.trip(hour=11.0, t_out=15).run(310); h.knob = "HOME"; h.stow(False); h.run(60); h.test_open = "smoke_1"; h.run(5); h.test_press = True; h.run(1); h.test_button = "smoke_1"; h.run(5); assert h.act["siren"] and not h.act["fan"] and h.bed_shut and says(h, "SMOKE: EVERYONE LEAVE NOW", "the test sounds")


REAL = {"never opened": dict(test_open=lambda t: None), "never confirmed": dict(test_press=lambda t: False), "confirm button jammed": dict(test_press=lambda t: True), "sounded before the press": dict(test_button=lambda t: "smoke_2" if 5 <= t < 15 else None), "another device": dict(test_button=lambda t: "smoke_3" if 10 <= t < 15 else None),
        "another kind": dict(test_button=lambda t: "co_alarm" if 10 <= t < 15 else None), "sounds on for 61 s": dict(test_button=lambda t: "smoke_2" if 10 <= t < 77 else None, test_open=lambda t: "smoke_2" if t < 100 else None), "again after two minutes": dict(test_button=lambda t: "smoke_2" if 10 <= t < 15 or 120 <= t < 122 else None),
        "another one while the house listens": dict(test_button=lambda t: "smoke_2" if 10 <= t < 15 else "gas_detector_1" if 500 <= t < 502 else None), "switch left on": dict(test_open=lambda t: "smoke_2"), "switch turned to another device": dict(test_open=lambda t: "smoke_2" if t < 20 else "smoke_3" if t < 40 else None),
        "carbon monoxide at 10 ppm": dict(co_ppm=lambda t: 10.0 if 300 <= t < 320 else 0.0), "somebody calls for help": dict(btn=lambda t: {"help": 300 <= t < 310, "alarm": 700 <= t < 703}), "pressed after nine minutes": dict(btn=lambda t: {"alarm": 560 <= t < 563})}
@pytest.mark.parametrize("why", REAL)
def test_everything_else_is_a_real_alarm_and_waits_for_the_qualified_person(why):
    h, seen = tested(**REAL[why]); press(h); h.run(700, 5); press(h); h.run(5); assert not any(seen[12:]) and not h.act["ready"] or why == "pressed after nine minutes" and not any(seen[1:]), missing(h)
    if why != "pressed after nine minutes": assert any("qualified person" in m for m in missing(h)) or h.test_open; h.test_open = None; h.test_press = False; h.run(5); clear_all(h, *L.TO_CLEAR); press(h); h.run(1900, 5); assert h.act["ready"], (why, missing(h))


@pytest.mark.parametrize("f", ({"first_alarm": None}, {"first_alarm": "several"}, {"test_open": "nonsense"}, {"smoke": None}, {"night": True}, {"hob_on": True}, {"co_low_bed": None}, {"test_press": True}))
def test_a_house_that_cannot_tell_clears_nothing(f):
    h, _ = tested(spoil=lambda h: h.faults.update(f)); h.faults = {}; h.run(60); press(h); h.run(60); assert not h.act["ready"] and any("qualified person" in m for m in missing(h))


@pytest.mark.parametrize("n", ("TRV", "PNL"))
@pytest.mark.parametrize("at", (12, 300, 650))
def test_a_restart_during_the_test_makes_it_a_real_alarm(n, at):
    h, _ = tested(spoil=lambda h: h.ctl.__setitem__(n, L.CONTROLLERS[n](h.nvm[n])), at=at); press(h); h.run(60); assert not h.act["ready"] and h.box_keeps[1] == {"smoke"}


@pytest.mark.parametrize("before", ("smoke", "cell_a", "batt_gas"))
def test_a_test_clears_nothing_that_stood_before_it(before):
    def spoil(h): [h.nvm[n].update(wait=[before]) for n in ("TRV", "PNL")]; h.box_keeps = {1: {before}, 2: {before}}
    h, _ = tested(spoil=spoil); press(h); h.run(60); assert not h.act["ready"] and before in h.nvm["TRV"]["wait"] and before in h.nvm["PNL"]["wait"] and before in h.box_keeps[1]


def test_no_message_from_a_network_opens_a_test():
    for k in ("test_open", "test_press", "first_alarm", "test_clear", "btn_cleared"): assert L.gateway({k: "smoke_2"}, "server") is None


def test_burnt_toast_without_test_mode_keeps_the_strict_rule():
    h = R.trip(hour=11.0, t_out=15).run(310); h.smoke_at[2] = True; h.run(20); h.smoke_at[2] = False; h.run(20); press(h); h.run(1300, 5); press(h); h.run(20); assert not h.act["ready"] and any("qualified person" in m for m in missing(h))


# ---------------------------------------------------------------- the third round's own reader, 26 December: every finding has a test here
def test_the_wind_of_the_drive_is_no_gust_but_a_gust_at_the_stop_is():
    for speed, wind in ((40, 11.0), (90, 25.0)):
        h = R.trip(hour=11, t_out=15).run(60); h.km_h = speed; h.wind = wind; h.run(600, 5); h.km_h = 0; h.wind = 2.0; h.run(30); h.knob = "ARRIVAL"; h.stow(False); h.run(120); assert not says(h, "STRONG WIND") and not h.act["danger"], words(h)
    h = R.trip(hour=11, t_out=15).run(60); h.wind = 14.0; h.run(30); h.wind = 6.0; h.knob = "ARRIVAL"; h.stow(False); h.run(60); assert says(h, "STRONG WIND"), "blown while it stood"
    h = H.House(**NIGHT).run(60); h.obey = False; h.faults = {"km_h": 45.0}; h.wind = 14.0; h.run(30); assert says(h, "STRONG WIND"), "a wheel sensor that lies hides no wind at home"


@pytest.mark.parametrize("seized", (0.0, ("times", .3)))
@pytest.mark.parametrize("deaf", ({}, {"CLM": "unplugged"}, {"PNL": {"out": {}, "say": {}}}))
def test_a_gust_stands_when_the_meter_seizes_or_reads_too_low(seized, deaf):
    h = H.House(**NIGHT).run(60); h.obey = False; h.forecast_wind = 11.0; h.faults = dict(deaf); h.wind = 13.0; h.run(30); h.faults["wind"] = seized; h.wind = 17.0; h.run(3 * 3600, 5); assert says(h, "STRONG WIND") and h.act["danger"], words(h)
    h.faults = dict(deaf); h.wind = 0.0; h.run(1900, 5); assert says(h, "STRONG WIND"), "a meter at 0 may be jammed"; press(h); assert says(h, "STRONG WIND"), "the fresh forecast still calls for strong wind"; h.forecast_wind = 2.0; h.run(30); press(h); assert not says(h, "STRONG WIND"), "a person has looked"


@pytest.mark.parametrize("forecast, age, after", ((5.0, 1, 2.0), (2.0, 9, 1.0), (5.0, 1, 1.8), (11.0, 1, 6.0)))
def test_after_a_storm_the_alarm_ends_by_itself_in_moving_air(forecast, age, after):
    h = H.House(**NIGHT).run(60); h.obey = False; h.forecast_wind = forecast; h.forecast_wind_h = age; h.wind = 13.0; h.run(30); h.wind = after; h.run(1700, 5); press(h); assert says(h, "STRONG WIND"), "nobody ends it early"; h.run(200, 5); assert not says(h, "STRONG WIND")


@pytest.mark.parametrize("forecast", (2.0, 4.0, 11.0))
def test_a_calm_forecast_does_not_make_a_jammed_meter_believable(forecast):
    h = H.House(**NIGHT).run(60); h.obey = False; h.forecast_wind = forecast; h.wind = 13.0; h.run(30); h.faults = {"wind": 0.0}; h.wind = 17.0; h.run(4 * 3600, 5); assert says(h, "STRONG WIND") and "strong wind at the house and nobody is told to leave" not in h.harm


def test_a_gust_before_the_drive_stays_where_it_blew():
    h = R.trip(hour=11, t_out=15).run(60); h.wind = 9.0; h.run(30); h.wind = 3.0; h.km_h = 80; h.run(3600, 5); h.km_h = 0; h.run(30); h.knob = "ARRIVAL"; h.stow(False); h.run(60); assert not says(h, "STRONG WIND")


@pytest.mark.parametrize("hour", (12, 23))
def test_beside_a_live_frame_a_dead_wind_meter_sends_nobody_out_in_calm_weather(hour):
    h = H.House(hour=hour, t_out=15).run(60); h.obey = False; h.faults = {"wind": None}; h.frame_v = 230.0; h.run(120); assert says(h, "THE FRAME IS LIVE: stay inside") and not any(H.sends_out(a) for a in words(h)), words(h)
    h.faults = {}; h.wind = 14.0; h.run(60); assert says(h, "STRONG WIND", "THE FRAME MAY BE LIVE AS WELL, STILL GET OUT")


def test_beside_a_fire_outside_a_dead_wind_meter_gives_no_second_advice():
    h = H.House(**NIGHT).run(60); h.obey = False; h.faults = {"wind": None}; h.run(90); h.under["air"]["left_rear"] = 90.0; h.run(30); assert says(h, "FIRE OUTSIDE") and not says(h, "THE WIND METER IS DEAD AND")


def test_burnt_toast_and_a_dead_line_of_a_cool_battery_send_nobody_out():
    h = H.House(**NIGHT).run(60); h.obey = False; h.batt_gas = True; h.run(20); h.batt_gas = False; h.run(5); press(h); h.run(20); h.faults = {"line_cell_max_a": "cut"}; h.run(300); assert h.act["danger"] and says(h, "GET OUT"), "after battery gas it is no small thing"
    h = H.House(**NIGHT).run(60); h.obey = False; h.smoke_at[2] = True; h.run(10); h.smoke_at[2] = False; h.run(5); press(h); h.run(60); h.faults = {"line_cell_max_a": "cut"}; h.run(300); assert not h.act["danger"] and h.act["buzzer"] and says(h, "battery A does not tell its hottest cell"), words(h)


def bump(**k):
    """From second 300 to 400 of the test something else happens, then all is as before."""
    was = {}
    def f(name, v): return lambda t: v if 300 <= t < 400 else was.setdefault(name, BEFORE[name])
    return {n: f(n, v) for n, v in k.items()}


BEFORE = dict(wind=3.0, t_room=20.0, tilted=False, faults={}, frame_v=0.0)
DURING = {"a gust": dict(wind=13.0), "45 C in the rooms": dict(t_room=45.0), "tilt": dict(tilted=True), "a smoke sensor breaks": dict(faults={"smoke_4": "wire broken"}), "a refrigerant sensor dies": dict(faults={"refr_rooms_1": "dead"}), "an alarm box dies": dict(faults={"alarm_1": "dead"}), "the heat alarm dies": dict(faults={"heat_alarm": "dead"}), "a dead controller": dict(faults={"WTR": "unplugged"})}
@pytest.mark.parametrize("what", DURING)
def test_whatever_else_sounds_while_the_house_listens_makes_the_test_a_real_alarm(what):
    for knob in ("HOME", *(["TRAVEL"] if what != "a gust" else [])):      # with the knob at Travel wind is no alarm: READY has a line of its own for it
        h, _ = tested(knob=knob, **bump(**DURING[what])); h.run(1900, 5); press(h); h.run(60); assert not h.act["ready"] and "smoke" in h.box_keeps[1 if what != "an alarm box dies" else 2] and "smoke" in h.nvm["TRV"]["wait"], (knob, missing(h))


@pytest.mark.parametrize("name, real", (("smoke_2", dict(smoke=True)), ("gas_detector_1", dict(batt_gas=True)), ("refr_rooms_1", dict(refr={"rooms": True, "garden": False}))))
def test_a_real_alarm_under_the_press_is_told_by_the_second_device(name, real):
    well = {k: {"smoke": False, "batt_gas": False, "refr": {"rooms": False, "garden": False}}[k] for k in real}
    h, _ = tested(name, test_open=lambda t: name if t < 100 else None, end=760, **{k: (lambda t, k=k: real[k] if 12 <= t < 70 else well[k]) for k in real}); press(h); h.run(60); assert not h.act["ready"] and any("qualified person" in m for m in missing(h)), missing(h)


def test_a_button_held_for_nine_minutes_is_no_test():
    h, _ = tested(test_open=lambda t: "smoke_2" if t < 560 else None, test_press=lambda t: 9 <= t < 545, test_button=lambda t: "smoke_2" if 10 <= t < 545 else None, end=1300); press(h); h.run(60); assert not h.act["ready"] and any("qualified person" in m for m in missing(h))


def test_no_test_opens_while_a_warning_stands():
    h = H.House(hour=11, t_out=15).run(60); h.faults = {"lvl_fresh": None}; h.run(60); assert says(h, "level"); h.test_open = "smoke_2"; h.run(3); assert not any(h.ctl[n].held["alarm_test"].phase for n in ("TRV", "PNL"))
    h.test_open = None; press(h, "seen"); h.run(3); h.test_open = "smoke_2"; h.run(3); assert all(h.ctl[n].held["alarm_test"].phase == "open" for n in ("TRV", "PNL")), "confirmed, so silent"
    h = H.House(hour=11, t_out=15).run(60); h.test_open = "smoke_2"; h.run(3); assert all(h.ctl[n].held["alarm_test"].phase == "open" for n in ("TRV", "PNL"))


def test_a_bouncing_contact_wipes_no_lock():
    for code, bad in ((6, False), (5, True)):
        r = F.Reader("a"); r.step(0, True, True, danger=bad); watch(r, lamp(code), 1, 60); assert not r.step(60.1, False, False)["start_ok"]; r.step(60.2, True, True); f = lamp(8, 60.3)
        for i in range(600): o = r.step(60.3 + i / 10, f(60.3 + i / 10), False, True)
        assert not o["start_ok"] and "NOBODY STARTS IT" in o["text"], (code, o)
        for i in range(700): r.step(121 + i, True, True)
        f = lamp(8, 821.0); assert [r.step(821 + i / 10, f(821 + i / 10), False, True) for i in range(400)][-1]["start_ok"], "a professional has started it and it has run for minutes"


def test_one_start_by_the_owner_and_no_second_one():
    r = F.Reader("a"); r.step(0, True, True); f = lamp(8); assert off_by_hand(r, 8)["start_ok"]; oks = []
    for n in range(5):
        for i in range(300): o = r.step(50 + n * 300 + i, False, False, True, start=i < 2); oks += [o["start_ok"]] if i == 0 else []
    assert oks == [True, False, False, False, False]
    r = F.Reader("a"); r.step(0, True, True); off_by_hand(r, 8); r.step(42, False, False, True, start=True); [r.step(42 + i, True, True) for i in range(1, 60)]; f = lamp(5, 102.0); o = [r.step(102 + i / 10, f(102 + i / 10), False) for i in range(400)][-1]; assert not o["start_ok"], "it ran for a minute and dropped out"


def test_what_the_alarm_boxes_remember_keeps_the_start_line_open():
    for kept in (True, None): r = F.Reader("a"); r.step(0, True, True); assert not off_by_hand(r, 8, kept=kept)["start_ok"]
    sun = dict(hour=12, t_out=15, sun_w=lambda now: 1500.0)
    h = H.House(**sun).run(30); h.obey = False; h.batt_gas = True; h.run(19); h.batt_gas = False; h.run(650, 5); h.off_by_hand = True; h.trip_code["a"] = 8; h.on["a"] = False; h.run(65); h.btn["start"] = True; h.run(10); assert not h.on["a"], "gas eleven minutes earlier"
    h = H.House(**sun).run(30); h.obey = False; h.faults = {"code_board": "dead"}; h.cell_over = 45.0; h.run(30); h.off_by_hand = True; h.on["a"] = False; h.run(30); h.cell_over = 0.0; h.trip_code["a"] = 8; h.faults = {}; h.run(65); h.btn["start"] = True; h.run(10); assert not h.on["a"], "a hot cell while the code board was dead"
    h = H.House(**sun).run(30); h.off_by_hand = True; h.trip_code["a"] = 8; h.on["a"] = False; h.run(65); h.btn["start"] = True; h.run(10); assert h.on["a"], "nothing has happened: one start"


def test_the_simulated_house_sees_a_start_after_heat_or_gas():
    h = H.House(hour=12, t_out=15, sun_w=lambda now: 1500.0).run(30); h.obey = False; h.batt_gas = True; h.run(19); h.batt_gas = False; h.run(650, 5); h.off_by_hand = True; h.trip_code["a"] = 8; h.on["a"] = False; h.run(65); h.faults = {"relay_start": "bridged", "relay_start_2": "bridged"}; h.btn["start"] = True; h.run(5); assert "a tripped battery half is started without a known, harmless code" in h.harm


def test_the_garden_unit_does_not_dry_where_it_has_to_warm():
    def dries(**k):
        h = H.House(hour=12, t_out=3, t_room=k.pop("t_room", 20.0), soc=1.0, sun_w=lambda now: 2000.0); h.faults = k; h.rh = .62; h.run(60); h.rh = .62; h.run(5); return h.out["CLM"]["dehum"]
    assert dries() and not dries(ac_ok=False, t_room=15.0) and not dries(t_room=6.0)


def test_in_deep_cold_the_exchanger_keeps_its_everyday_step():
    for t, fast in ((-15, True), (-26, False), (-29, False)):
        h = H.House(hour=12, t_out=t, soc=1.0); h.shore = True; h.rh = .62; h.run(60); h.rh = .62; h.run(5); assert (h.out["CLM"]["fan1"] > 1) is fast, t


# ---------------------------------------------------------------- and the reader after that one
@pytest.mark.parametrize("at", (20, 100))
def test_what_sounds_before_the_switch_is_turned_back_spoils_the_test_as_well(at):
    h, _ = tested(wind=lambda t: 13.0 if at <= t < at + 10 else 3.0, test_open=lambda t: "smoke_2" if t < at + 60 else None, end=900, knob="HOME"); assert "smoke" in h.box_keeps[1] and not h.act["ready"]


def test_the_house_sees_a_real_alarm_that_is_cleared_as_a_test(monkeypatch):
    monkeypatch.setattr(L.alarm_test.AlarmTest, "step", lambda self, gap, s, well, words=(): "smoke" if s["btn_alarm"] is True else None)
    assert "a real alarm is cleared as if it were a planned test" in R.one(("none", "", {}, "real smoke during the test of a smoke alarm", True))["broken_rule"]


def mended(r, t):
    """A professional starts it, and it runs for minutes with its lamp lit."""
    for i in range(700): r.step(t + i, True, True)
    return t + 700.0


def by_hand(r, code, t): f = lamp(code, t); return [r.step(t + i / 10, f(t + i / 10), False, True) for i in range(400)][-1]


def test_after_a_professional_has_started_it_the_owner_may_switch_off_and_on():
    r = F.Reader("a"); r.step(0, True, True); watch(r, lamp(6), 1, 60); t = mended(r, 61); watch(r, lamp(6, t), t, t + 60); t = mended(r, t + 61); assert by_hand(r, 8, t)["start_ok"]
    r = F.Reader("a"); r.step(0, True, True); o = by_hand(r, 8, 1.0); assert o["start_ok"]; r.step(42, False, False, True, start=True); [r.step(42 + i, True, True) for i in range(1, 240)]; assert by_hand(r, 8, 282.0)["start_ok"], "it ran for four minutes and was switched off once more"


def test_a_contact_that_sticks_closed_beside_a_dark_lamp_frees_nothing():
    r = F.Reader("a"); r.step(0, True, True); watch(r, lamp(6), 1, 60); [r.step(61 + i, False, True) for i in range(900)]; assert not by_hand(r, 8, 961.0)["start_ok"]


@pytest.mark.parametrize("n", ("smoke_2", "heat_hob"))
def test_open_gap_real_smoke_at_the_named_device_alone_passes_as_a_test(n):
    """OPEN, on purpose: the house can only tell this once a device says "test" on a wire of its own. This test fails on the day the gap is closed."""
    h, _ = tested(n, test_open=lambda t: n if t < 70 else None, end=760, smoke_at=None, hob_fire=(lambda t: 12 <= t < 50 and n == "heat_hob"), btn=lambda t: {"alarm": 60 <= t < 63 or 760 <= t < 763}, test_button=lambda t: n if 10 <= t < (50 if n == "smoke_2" else 15) else None); assert not h.box_keeps[1]


@pytest.mark.parametrize("what", ("wheel", "loop"))
@pytest.mark.parametrize("start, stop", ((11, 45), (12, 20), (16, 60)))
def test_real_heat_at_a_wheel_or_a_battery_during_the_test_of_the_fire_board_stays_a_real_alarm(what, start, stop):
    """The board stands for every wheel, hub and battery half. When it names one, the planned test of the board itself is over."""
    def heat(h, on): h.under["air"]["left_rear"] = 90.0 if on and what == "wheel" else 10.0; h.under["loops"]["A"] = not (on and what == "loop")
    h = R.trip(hour=11.0, t_out=15).run(310); assert h.act["ready"]
    for t in range(760): h.test_open = "siren_board" if t < 60 else None; h.test_button = "siren_board" if 10 <= t < 15 else None; h.test_press = 9 <= t < 15; h.btn["alarm"] = 50 <= t < 53 or 720 <= t < 723; heat(h, start <= t < stop); h.run(1)
    assert not h.act["ready"] and "fire_out" in h.nvm["PNL"]["wait"] and "fire_out" in h.nvm["TRV"]["wait"] and not h.harm, (h.box_keeps, h.harm)


@pytest.mark.parametrize("reads", (-60.0, 250.0, 900.0, None, 10.0))
def test_the_makers_contact_open_beside_a_senseless_thermometer_sends_everybody_out(reads):
    h = H.House(**NIGHT).run(60); h.obey = False; h.faults = {"cell_ok_a": False, "cell_max_a": reads}; h.run(60); assert says(h, "nobody knows how hot it is") and h.act["danger"], words(h)


# ---------------------------------------------------------------- fourth round, 26 December: a cell that reads too low, and the forecast alone
@pytest.mark.parametrize("d", ("a cell at 54 C, two asleep", "a cell at 54 C in a warm pack, two asleep"))
@pytest.mark.parametrize("reads", (("times", .88), ("times", .85), ("offset", -6.0), 47.0))
def test_a_cell_at_54_that_reads_too_low_sends_sleepers_out(d, reads):
    r = R.one(("cell_max_a", "low", {"cell_max_a": reads}, d, True)); assert not r["broken_rule"], r


def test_a_cell_far_hotter_than_its_pack_sends_people_out_by_day_and_an_evenly_warm_pack_does_not():
    h = H.House(hour=12, t_out=16, t_batt=16.0).run(60); h.obey = False; h.cell_over = 30.0; h.run(30); assert says(h, "one cell far hotter") and h.act["danger"] and not says(h, "LEAVE TODAY"), words(h)
    h = H.House(hour=12, t_out=30, t_batt=44.0).run(60); h.obey = False; h.cell_over = 2.0; h.run(60); assert says(h, "LEAVE TODAY") and not says(h, "GET OUT"), words(h)
    h = H.House(hour=12, t_out=30, t_batt=54.0).run(5); h.faults = {"cell_max_a": 47.0, "cell_max_b": 47.0}; h.run(30); assert says(h, "GET OUT"), "both pack thermometers say more"
    h = H.House(hour=12, t_out=16, t_batt=16.0).run(60); h.faults = {"batt_t_own": 60.0}; h.run(60); assert not says(h, "GET OUT"), "one lying probe beside cool cells"


def test_the_forecast_alone_warns_at_eight_and_sends_everybody_out_at_fifteen():
    for clm in ({}, {"CLM": "unplugged"}, {"PNL": {"out": {}, "say": {}}}):
        for hour in (12, 2):
            h = H.House(hour=hour, t_out=15).run(60); h.obey = False; h.faults = dict(clm); h.forecast_gust = 7.9; h.run(30); assert not says(h, "are forecast"), words(h)
            h.forecast_gust = 9.0; h.run(30); assert says(h, "look at all six straps") and not says(h, "STRONG WIND")
            h.forecast_gust = 15.0; h.run(30); assert says(h, "STRONG WIND IS COMING", "everybody leaves now") and h.act["danger"] and bool(says(h, "STRONG WIND IS COMING", "WAKE UP")) == (hour == 2), words(h)
            h.forecast_gust = 6.0; h.run(4000, 5); assert says(h, "STRONG WIND"), "one sender alone ends no call"; press(h); assert not says(h, "STRONG WIND"), "a new forecast and a person end it"


def test_a_missing_strap_counts_from_twelve():
    h = H.House(hour=12, t_out=15).run(60); h.straps = 5; h.forecast_gust = 11.0; h.run(30); assert says(h, "look at all six straps"); h.forecast_gust = 13.0; h.run(30); assert says(h, "put on all six now"), words(h)


def test_a_dead_server_ends_no_storm_warning_and_a_typed_forecast_counts_as_well():
    h = H.House(hour=12, t_out=15).run(60); h.obey = False; h.forecast_gust = 16.0; h.run(30); h.forecast_gust = None; h.run(12 * 3600, 30); assert says(h, "STRONG WIND IS COMING"); press(h); assert says(h, "STRONG WIND"), "nobody knows a newer forecast"; h.forecast_wind = 5.0; h.forecast_wind_h = 0.0; h.run(60); assert not says(h, "STRONG WIND")
    h = H.House(hour=12, t_out=15).run(60); h.obey = False; h.forecast_gust = None; h.forecast_wind = 16.0; h.run(30); assert says(h, "STRONG WIND IS COMING")


def test_a_forecast_beside_a_live_frame_calls_the_operator_and_nobody_steps_out_in_calm_air():
    h = H.House(hour=12, t_out=15).run(60); h.obey = False; h.forecast_gust = 17.0; h.frame_v = 230.0; h.run(60); assert says(h, "THE FRAME IS LIVE: stay inside", "beside a live frame", "THE FRAME IS LIVE: stay inside") and not any(H.sends_out(a) for a in words(h)), words(h)
    h.wind = 14.0; h.run(30); assert says(h, "STILL GET OUT")


def test_nobody_is_called_out_of_a_house_at_away_or_on_the_road():
    for knob in ("AWAY", "TRAVEL"): h = H.House(knob=knob, hour=12, t_out=15).run(60); h.forecast_gust = 20.0; h.run(60); assert not says(h, "are forecast")


def test_a_press_for_burnt_toast_ends_no_storm_alarm():
    h = H.House(**NIGHT).run(60); h.obey = False; h.wind = 13.0; h.run(30); h.wind = 0.0; h.run(1900, 5); h.smoke_at[2] = True; h.run(20); h.smoke_at[2] = False; h.run(20); press(h); assert says(h, "STRONG WIND"), "that press was for the toast"; h.run(400, 5); press(h); assert not says(h, "STRONG WIND")


@pytest.mark.parametrize("hour", (12, 2))
@pytest.mark.parametrize("gust", (9.0, 13.0, 17.0))
def test_beside_a_live_frame_or_in_a_fire_no_forecast_sends_anybody_to_the_straps(hour, gust):
    for what in (dict(frame_v=230.0), dict(smoke_at={2: True}), dict(cell_over=45.0)):
        h = H.House(hour=hour, t_out=15).run(60); h.obey = False; h.straps = 5; h.forecast_gust = gust
        for k, v in what.items(): getattr(h, k).update(v) if isinstance(v, dict) else setattr(h, k, v)
        h.run(60); assert not says(h, "look at all six") and not says(h, "put on all six") and "one text says stay inside and another says leave now" not in h.harm, (what, words(h))
        if "frame_v" not in what: assert not says(h, "by a door") and says(h, "LEAVE NOW" if "smoke_at" in what else "GET OUT"), words(h)


def test_a_forecast_in_calm_air_leaves_the_bed_window_as_a_way_out():
    h = H.House(hour=2, t_out=15).run(60); h.obey = False; h.forecast_gust = 16.0; h.faults = {"door_batt": 0.0}; h.run(60); assert says(h, "STRONG WIND IS COMING") and not says(h, "NO WINDOW") and says(h, "open the bed window"), words(h)
    h.wind = 14.0; h.run(30); assert says(h, "NO WINDOW") and not says(h, "open the bed window")


@pytest.mark.parametrize("gust", (89.0, 90.0, 9000.0))
def test_a_forecast_too_high_to_be_true_counts_as_strong(gust): h = H.House(hour=12, t_out=15).run(60); h.obey = False; h.forecast_gust = gust; h.run(30); assert says(h, "STRONG WIND IS COMING")


def test_the_call_does_not_flicker_and_a_drive_or_a_day_ends_it():
    h = H.House(hour=12, t_out=15).run(60); h.obey = False; heard = []
    for i in range(20): h.forecast_gust = 14.9 if i % 2 else 15.0; h.run(30); heard.append(h.act["danger"])
    assert all(heard); h.forecast_gust = 5.0; h.run(23 * 3600, 60); assert says(h, "STRONG WIND"); h.run(2 * 3600, 60); assert not says(h, "STRONG WIND")
    h = R.trip(hour=11.0, t_out=15).run(310); h.forecast_gust = 16.0; h.run(60); h.km_h = 60.0; h.run(900, 5); h.km_h = 0.0; h.forecast_gust = None; h.run(60); assert all("coming" not in h.nvm[k] or h.nvm[k]["coming"][0] < 15 for k in ("CLM", "PNL")), h.nvm["PNL"].get("coming")


def jam_after_a_gust(**k):
    h = H.House(**NIGHT).run(60); h.obey = False; h.wind = 13.0; h.run(30); h.wind = 0.0; h.run(1900, 5)
    for a, b in k.items(): setattr(h, a, b)
    return h.run(30)


def test_a_press_that_another_alarm_asks_for_ends_no_storm_alarm():
    h = jam_after_a_gust(); h.stop_heat = True; h.faults = {"heat_stop": True}; h.run(30); assert says(h, "press the reset"); press(h); h.faults = {}; h.run(10); assert says(h, "STRONG WIND"), words(h)
    h = jam_after_a_gust(frame_v=230.0); press(h); assert says(h, "STRONG WIND")
    h = jam_after_a_gust(); h.faults = {"tray_r1": False}; h.run(60); press(h); assert says(h, "STRONG WIND")
    h = jam_after_a_gust(); press(h); assert not says(h, "STRONG WIND"), "a press of its own"


def test_the_home_servers_strong_forecast_holds_the_storm_alarm_as_the_typed_one_does():
    h = jam_after_a_gust(forecast_gust=14.0); press(h); assert says(h, "STRONG WIND", "everybody leaves now")


@pytest.mark.parametrize("hour", (21.0, 21.9, 7.1, 9.5))
def test_an_early_or_late_sleeper_above_a_hot_cell_hears_get_out(hour):
    h = H.House(hour=hour, t_out=30, t_batt=44.0).run(60); h.obey = False; h.cell_over = 10.0; h.faults = {"cell_max_a": ("times", .88), "cell_max_b": ("times", .88)}; h.run(60); assert says(h, "GET OUT") and h.act["danger"], words(h)


def test_with_the_panel_dead_the_power_controller_sends_sleepers_out():
    h = H.House(hour=2, t_out=30, t_batt=44.0).run(60); h.obey = False; h.faults = {"PNL": "unplugged"}; h.run(60); h.cell_over = 2.5; h.run(60); assert any("WAKE UP, GET OUT" in a for a in h.bus.get(h.now, "pwr_alarm")) and h.act["danger"]


def test_a_battery_that_cools_down_calls_nobody_out_and_a_live_frame_keeps_people_in():
    h = H.House(hour=17, t_out=25, t_batt=38.0).run(60); h.obey = False; h.cell_over = 8.0; h.run(60); assert says(h, "LEAVE TODAY"); h.cell_over = 4.0; h.run(4 * 3600, 30); assert not says(h, "GET OUT"), words(h)
    h = H.House(hour=2, t_out=25, t_batt=43.0).run(60); h.obey = False; h.frame_v = 230.0; h.run(30); h.cell_over = 3.0; h.run(60); assert says(h, "stay inside") and says(h, "LEAVE TODAY") and not says(h, "GET OUT"), words(h)


@pytest.mark.parametrize("fault", ({"fire_text": None}, {"line_under": "cut"}, {"line_under": "frozen"}))
def test_a_fire_during_the_boards_own_test_stays_a_real_alarm_when_its_words_do_not_arrive(fault):
    h = R.trip(hour=11.0, t_out=15).run(310); assert h.act["ready"]; h.faults = dict(fault)
    for t in range(760): h.test_open = "siren_board" if t < 60 else None; h.test_button = "siren_board" if 10 <= t < 15 else None; h.test_press = 9 <= t < 15; h.btn["alarm"] = 50 <= t < 53 or 720 <= t < 723; h.under["air"]["left_rear"] = 90.0 if 11 <= t < 45 else 10.0; h.run(1)
    assert not h.act["ready"] and "a real alarm is cleared as if it were a planned test" not in h.harm, h.harm


# ---------------------------------------------------------------- the second separate look at the fourth round
def test_the_day_counts_from_the_last_strong_word():
    h = H.House(hour=12, t_out=15).run(60); h.obey = False; h.forecast_gust = 20.0; h.run(30); h.forecast_gust = 15.5; h.run(23 * 3600, 60); assert says(h, "gusts of 16 m/s") or says(h, "gusts of 15 m/s"); h.forecast_gust = None; h.run(6 * 3600, 60); assert says(h, "STRONG WIND IS COMING")


@pytest.mark.parametrize("server", (None, 3.0))
def test_a_wire_that_is_gone_for_a_moment_is_nobody_who_typed(server):
    h = H.House(hour=12, t_out=15).run(60); h.obey = False; h.forecast_gust = 16.0; h.run(30); h.forecast_gust = server; h.run(60)
    for f in ({"line_forecast_wind": "cut"}, {"forecast_wind": None}, {"forecast_wind": 1.0}): h.faults = f; h.run(3); h.faults = {}; h.run(60); assert says(h, "STRONG WIND IS COMING"), f
    h.forecast_wind_h = 0.0; h.run(30); assert not says(h, "STRONG WIND"), "now somebody has typed"


class Seen(dict):
    def __init__(self, *a): super().__init__(*a); self.asked = set()
    def __getitem__(self, k): self.asked.add(k); return super().__getitem__(k)


def test_the_power_controller_reads_only_wires_that_the_list_gives_it():
    import csv
    rows = {r["name"]: r for r in csv.DictReader(open(ROOT / "software/control/signals.csv", encoding="utf-8"))}; to = next(k for k in rows["night"] if "PWR" in (rows["night"][k] or ""))
    for hour, over in ((12, 0.0), (12, 3.0), (2, 3.0), (2, 10.0)):
        h = H.House(hour=hour, t_out=25, t_batt=43.0).run(60); h.cell_over = over; h.faults = {"PNL": "unplugged"}; h.run(30); s = Seen(h.sense()); h.ctl["PWR"].step(h.now, s, h.bus)
        lost = {k for k in s.asked if k not in rows or not {"PWR", "every controller"} & {rows[k][to].split(",")[0], *rows[k][to].split()}}; assert not lost, lost


def test_with_the_panel_dead_the_power_controller_knows_the_frame_and_the_makers_contact():
    h = H.House(hour=2, t_out=30, t_batt=43.0).run(60); h.obey = False; h.frame_v = 230.0; h.faults = {"PNL": "unplugged"}; h.run(60); h.cell_over = 3.5; h.run(60); said = h.bus.get(h.now, "pwr_alarm"); assert any("LEAVE TODAY" in a for a in said) and not any("GET OUT" in a for a in said), said
    for hour, word in ((2, "GET OUT"), (12, "LEAVE TODAY")): h = H.House(hour=hour, t_out=30, t_batt=39.0).run(60); h.obey = False; h.faults = {"PNL": "unplugged", "cell_max_a": ("times", .88)}; h.run(60); h.cell_over = 10.0; h.run(60); said = h.bus.get(h.now, "pwr_alarm"); assert any(word in a for a in said), said


def test_a_mended_gas_fan_that_still_waits_for_the_press_ends_no_storm_alarm():
    h = jam_after_a_gust(); h.faults = {"tray_r1": False}; h.run(120); h.faults = {}; h.run(400, 5); assert says(h, "GAS FAN"); press(h); assert says(h, "STRONG WIND") and not says(h, "GAS FAN"), words(h)


@pytest.mark.parametrize("v, comes", ((91, 90.0), (9000.0, 90.0), (90, 90), (-1, None), (True, None), ("20", None), (float("nan"), None)))
def test_the_gateway_lets_no_strong_forecast_vanish(v, comes): r = L.gateway({"forecast_gust": v}, "server"); assert (r or {"forecast_gust": None})["forecast_gust"] == comes


def test_a_dead_server_keeps_its_strong_forecast_against_the_reset():
    h = jam_after_a_gust(forecast_gust=14.0); h.forecast_gust = None; h.run(60); press(h); assert says(h, "STRONG WIND", "only once the forecast has dropped"), words(h)


def test_beside_a_live_frame_nobody_is_told_to_look_at_a_loose_strap():
    h = H.House(hour=2, t_out=15).run(60); h.obey = False; h.straps = 5; h.straps_set = True; h.run(30); assert says(h, "Look at it only in calm weather"); h.frame_v = 230.0; h.run(30); assert says(h, "stay inside") and not says(h, "Look at it only")


# ---------------------------------------------------------------- full drains, garden fan and flap (DEC-067, wiring's lines 460 to 474)
def damp(t_out=5, **k): h = H.House(**{**dict(hour=10, t_out=t_out, t_room=22.0, soc=1.0, sun_w=lambda now: 2500.0), **k}); h.rh = .62; return h.run(120)


def test_in_the_cold_a_full_drain_leaves_the_garden_unit_its_heat_and_ends_its_drying():
    h = damp(); assert h.act["dehum"]; h.drain_full["garden"] = True; h.run(30); assert not h.act["dehum"] and h.act["garden_unit"] and says(h, "rear dirty tank is full", "may only heat") and not says(h, "rests"), words(h)
    h.run(3600, 5); assert not h.harm; h.drain_full["garden"] = False; h.rh = .62; h.run(200); assert not h.act["dehum"], "a float that bobs switches nothing"; h.rh = .62; h.run(200); assert h.act["dehum"], "under 10 C nothing waits for the relay"


def test_in_warm_weather_the_wire_stops_the_unit_and_people_get_a_message_and_no_siren():
    h = H.House(hour=23, t_out=20, t_room=27.5, soc=1.0).run(120); h.forecast_high = 23.0; assert h.act["hp"] == "cool"; h.drain_full["rooms"] = True; h.run(1200, 5); assert h.act["hp"] == "off" and says(h, "funnel of the rooms unit is full", "rests until half an hour") and not h.act["danger"], words(h)
    h.drain_full["rooms"] = False; h.run(1500, 5); assert h.act["hp"] == "off" and says(h, "rests for half an hour"); h.t_room = h.t_mass = 27.5; h.run(600, 5); assert h.act["hp"] == "cool" and not says(h, "rests") and not h.harm


def test_a_unit_that_comes_back_cooling_in_the_cold_is_told_to_heat_again():
    h = H.House(hour=19, t_out=lambda now: 20 if now % 86400 < 20 * 3600 else 2, t_room=27.5, soc=1.0).run(120); h.shore = True; assert h.hp_set == "cool"; h.drain_full["rooms"] = True; h.run(3000, 5); assert "rooms" in h.rest_t; h.t_room = h.t_mass = 15.0; h.run(900, 5); assert h.act["hp"] == "heat" and not h.harm
    h = H.House(hour=12, t_out=2, t_room=18.0, soc=1.0).run(60); h.shore = True; h.hp_set = "cool"; h.run(90); assert h.act["hp"] == "heat", "whoever changed it: asked again within a minute"


def test_a_room_unit_that_does_not_hear_the_program_is_said_aloud():
    h = H.House(hour=12, t_out=2, t_room=18.0, soc=1.0).run(60); h.obey = False; h.shore = True; h.hp_set = "cool"; h.faults = {"remote": "dead"}; h.run(700, 5); assert says(h, "COOLS ALTHOUGH IT MAY NOT"), words(h)


@pytest.mark.parametrize("u", ("rooms", "garden"))
def test_a_dead_feed_is_a_warning_and_its_inputs_count_for_nothing(u):
    h = damp(); h.faults = {k: False for k in (f"{u}_feed", f"{u}_drain", f"{u}_drain_relay", "cold_1" if u == "rooms" else "cold_2")}; h.run(120); assert says(h, "lost their feed") and not says(h, "is full") and not says(h, "thermostat"), words(h); assert bool(h.act["dehum"]) == (u == "rooms"), "in the cold an unknown drain counts as full"
    h = damp(t_out=20, t_room=22.0); h.faults = {f"{u}_feed": False}; h.run(120); assert h.act["dehum"], "in mild weather the wire looks after it"


@pytest.mark.parametrize("f, words_", (({"rooms_drain_relay": False}, "stays open beside a free drain"), ({"cold_1": False}, "thermostat 1 says warm"), ({"cold_2": False}, "thermostat 2 says warm"), ({"exch_tray_dry": False}, "tray of the fresh-air exchanger")))
def test_drain_relays_thermostats_and_the_exchangers_tray_are_watched(f, words_): h = damp(); h.faults = f; h.run(2700, 5); assert says(h, words_) and not h.act["danger"], words(h)


def test_a_drain_relay_that_hangs_is_said_aloud(): h = damp(t_out=20); h.faults = {"relay_drain_garden": "welded"}; h.drain_full["garden"] = True; h.run(120); assert says(h, "does not let go") and not h.act["dehum"]


def test_the_garden_fan_runs_day_and_night_and_stops_before_its_flap():
    for hour, flow in ((12, 60), (2, 30)): h = H.House(hour=hour, t_out=15).run(60); assert h.garden_fan == flow and all(h.leaf.values())
    h = H.House(hour=12, t_out=15).run(60); h.knob = "TRAVEL"; h.contact = True; h.run(60); assert not h.garden_fan and not any(h.leaf.values())


@pytest.mark.parametrize("f", ({"leaf_1": "stuck shut"}, {"leaf_2": "stuck shut"}, {"leaf1_away": False}, {"leaf1_shut": True}, {"leaf2_shut": None}))
def test_a_leaf_that_sticks_or_a_broken_switch_locks_the_garden_fan_until_a_person_has_looked(f):
    h = H.House(hour=12, t_out=15).run(60); h.faults = dict(f); h.run(90); assert not h.garden_fan and says(h, "garden flap, leaf") and not h.harm, words(h); look(h); h.run(60); assert says(h, "garden flap, leaf") and not h.garden_fan, "a press alone mends nothing"
    h.faults = {}; h.run(60); assert says(h, "garden flap, leaf") and not h.garden_fan; press(h); assert says(h, "garden flap, leaf"), "the reset of alarms has no part in it"; look(h); h.run(60); assert h.garden_fan == 60 and not says(h, "garden flap")


def test_a_leaf_that_sticks_open_shows_in_the_monthly_test():
    h = H.House(hour=11, t_out=15).run(60); h.faults = {"leaf_2": "stuck open"}; h.run(60); assert h.garden_fan == 60 and not says(h, "garden flap"); h.nvm["CLM"]["flap_s"] = 31 * 86400; h.run(4000, 5); assert says(h, "garden flap, leaf 2") and not h.garden_fan
    h = H.House(hour=11, t_out=15).run(60); h.nvm["CLM"]["flap_s"] = 31 * 86400; h.run(4000, 5); assert h.garden_fan == 60 and not says(h, "garden flap") and h.nvm["CLM"]["flap_s"] < 3600


@pytest.mark.parametrize("k", (dict(refr={"garden": True}), dict(smoke=True), dict(batt_gas=True), dict(co=True)))
def test_the_garden_fan_stops_within_seconds_of_gas_or_smoke(k): h = H.House(hour=12, t_out=15).run(60); assert h.garden_fan; R.ev(**k)(h); h.run(10); assert not h.garden_fan and not h.out["CLM"]["garden_fan"]


# the reader's points on these rules
def look(h): h.btn["seen"] = True; h.run(3); h.btn["seen"] = False; h.run(5)


def test_a_full_garden_drain_silences_no_siren_for_a_dead_room_unit():
    cold = lambda now: 11.6 if 19 * 3600 < now % 86400 or now % 86400 < 3600 else 4.0
    h = H.House(hour=22.5, knob="SAVER", t_out=cold, soc=1.0).run(120); h.shore = True; h.obey = False; h.forecast_low = 3.0; h.drain_full["garden"] = True; h.run(1800, 5); assert "garden" in h.rest_t and not says(h, "A CLIMATE UNIT HAS STOPPED"), words(h)
    h.faults = {"heatpump": "dead"}; h.run(600, 5); assert says(h, "WAKE UP"), words(h); h.run(2 * 3600, 10); assert says(h, "WAKE UP") and h.act["danger"], "and it stays when the garden unit comes back in the cold"


def test_a_resting_unit_alone_wakes_nobody_and_two_resting_units_do():
    h = H.House(hour=22.5, t_out=11.6, soc=1.0).run(120); h.shore = True; h.obey = False; h.forecast_low = 3.0; h.run(60); h.drain_full["rooms"] = True; h.run(3000, 5); assert "rooms" in h.rest_t and not says(h, "WAKE UP"), words(h)
    h.drain_full["garden"] = True; h.run(600, 5); assert says(h, "A CLIMATE UNIT HAS STOPPED, WAKE UP"), words(h)


def test_an_open_wire_of_the_drain_relay_excuses_no_dead_unit():
    h = H.House(hour=22.5, t_out=11.6, soc=1.0).run(120); h.shore = True; h.obey = False; h.forecast_low = 3.0; h.faults = {"rooms_drain_relay": False}; h.run(600, 5); assert not says(h, "WAKE UP") and not says(h, "rests for"), words(h)
    h.faults = {**h.faults, "heatpump": "dead"}; h.run(600, 5); assert says(h, "WAKE UP"), words(h)


@pytest.mark.parametrize("unit, fault", (("ROOM", "remote"), ("GARDEN", "remote_garden")))
def test_a_unit_that_cools_into_a_full_drain_in_the_cold_is_said_within_a_quarter_of_an_hour(unit, fault):
    h = damp(t_room=25.0); h.obey = False; h.faults = {fault: "dead"}
    if unit == "ROOM": h.hp_set = "cool"
    h.drain_full.update(rooms=True, garden=True); h.run(840, 5); assert says(h, f"THE {unit} UNIT COOLS ALTHOUGH IT MAY NOT", "water runs over"), words(h)


def test_beside_a_dead_program_a_unit_keeps_its_last_setting_and_that_is_heat_in_the_cold_also_with_a_full_drain():
    h = H.House(hour=12, t_out=2, soc=1.0).run(60); h.shore = True; assert h.hp_keep == "heat"; h.faults = {"CLM": "unplugged"}; h.t_room = h.t_mass = 15.0; h.run(60); assert h.act["hp"] == "heat"
    h = H.House(hour=12, t_out=30, t_room=26, soc=1.0).run(60); assert h.hp_keep == "cool"; h.drain_full["rooms"] = True; h.run(30); assert h.hp_keep == "cool", "without power it hears nothing"
    h = H.House(hour=12, t_out=30, t_room=26, soc=1.0).run(60); h.smoke = True; h.run(30); assert h.out["CLM"]["hp_keep"] == "off"


def test_a_return_of_power_sends_at_once_and_a_unit_that_pauses_is_left_in_peace():
    h = H.House(hour=1, t_out=2, soc=1.0).run(1200); h.shore = True; n = 0
    for _ in range(1200): h.run(1); n += bool(h.out["CLM"]["hp_send"])
    assert n <= 25, n
    c = L.Climate(); c.clock(0); go = [c.send(t, "x", "heat", 100 <= t, False, False)[0] for t in range(0, 130)]; assert go[0] and go[60] and go[100] and sum(go) == 3, [i for i, g in enumerate(go) if g]


@pytest.mark.parametrize("now_, forecast, calls", ((24, 35.0, True), (24, None, True), (20, 22.0, False)))
def test_a_resting_room_unit_calls_cooling_lost_when_a_hot_day_is_forecast(now_, forecast, calls):
    h = H.House(hour=9, t_out=now_, t_room=24.0, soc=1.0).run(60); h.obey = False; h.forecast_high = forecast; h.nvm["CLM"]["hot_t"] = h.now; h.drain_full["rooms"] = True; h.run(500, 5); assert bool(says(h, "COOLING LOST")) is calls, words(h)


def test_a_lost_supply_of_the_flap_blames_no_leaf_and_it_starts_again_by_itself():
    h = H.House(hour=12, t_out=15).run(60); h.faults = {"leaf_1": "stuck shut", "leaf_2": "stuck shut"}; h.run(120); assert says(h, "garden flap does not move") and not says(h, "leaf 1"), words(h); h.faults = {}; h.run(60); assert h.garden_fan == 60 and not says(h, "garden flap")


def test_a_locked_flap_keeps_no_press_from_the_storm_alarm():
    h = jam_after_a_gust(); h.faults = {"leaf_1": "stuck shut"}; h.run(400, 5); assert says(h, "garden flap, leaf 1"); press(h); assert not says(h, "STRONG WIND")


def test_a_dead_garden_fan_is_said(): h = H.House(hour=12, t_out=15).run(60); h.faults = {"garden_fan": "dead"}; h.run(120); assert says(h, "garden fan was asked to run and stands still")


def test_the_garden_fan_waits_for_both_leaves_and_stops_before_the_flap_shuts():
    c = L.Climate(); c.clock(0); s = {"leaf1_shut": False, "leaf1_away": True, "leaf2_shut": True, "leaf2_away": False, "btn_seen": False, "garden_fan_turns": True}
    assert c.garden_air(0, s, True)[:2] == (True, 0); s.update(leaf2_shut=False, leaf2_away=True); assert c.garden_air(1, s, True)[:2] == (True, 30)
    c.nvm["flap_test"] = 0.0; assert c.garden_air(2, s, True)[:2] == (True, 0) and c.garden_air(9, s, True)[:2] == (False, 0)


def test_at_night_the_garden_is_dried_at_most_24_minutes_an_hour():
    h = damp(hour=1, t_out=5); h.shore = True; on = 0
    h.run(3600 - (h.now % 3600))
    for _ in range(360): h.rh = .62; h.run(10, 10); on += 10 * bool(h.act["dehum"])
    assert 1300 <= on <= 1500, on


def test_a_nearly_full_rear_tank_is_said_in_the_evening_and_at_90_percent_it_counts_as_a_full_drain():
    h = H.House(hour=18, t_out=15).run(60); h.level["waste"] = .77; h.run(60); assert says(h, "over three quarters full"); h.level["waste"] = .92; h.run(60); assert says(h, "rear dirty tank is full")


def test_a_room_unit_back_from_its_drain_counts_for_the_night_only_once_seen_heating():
    h = H.House(hour=18, t_out=lambda now: 12 if now % 86400 < 19 * 3600 else 5, t_room=21.5, soc=1.0).run(120); h.shore = True; h.forecast_low = 3.0; h.drain_full["rooms"] = True; h.run(3600, 5); assert h.nvm["CLM"]["unseen"] and says(h, "still to be seen heating"), words(h)
    h.t_room = h.t_mass = 17.0; h.run(900, 5); assert h.act["hp"] == "heat" and not says(h, "still to be seen heating")


def test_the_makers_contact_counts_beside_a_silent_thermometer_and_ends_charging():
    h = H.House(hour=2, t_out=30, t_batt=40.0, soc=.5).run(60); h.obey = False; h.faults = {"PNL": "unplugged", "cell_max_a": None, "cell_ok_a": False}; h.run(60); said = h.bus.get(h.now, "pwr_alarm"); assert any("GET OUT" in a for a in said) and not h.out["PWR"]["charge"], said


def test_a_cool_room_beside_a_resting_room_unit_sends_nobody_out_but_one_that_cools_instead_of_heating_does():
    h = H.House(hour=22.5, t_out=11.6, soc=1.0).run(120); h.shore = True; h.obey = False; h.forecast_low = 3.0; h.drain_full["rooms"] = True; h.run(600, 5); h.t_room = h.t_mass = 17.0; h.run(120, 5); assert "rooms" in h.rest_t and not says(h, "THE ROOM UNIT IS OUT"), words(h)
    h = H.House(hour=22.5, t_out=3, soc=1.0).run(120); h.shore = True; h.obey = False; h.faults = {"remote": "dead"}; h.hp_set = "cool"; h.t_room = h.t_mass = 17.0; h.run(800, 5); assert says(h, "THE ROOM UNIT IS OUT, WAKE UP", "COOLS ALTHOUGH"), words(h)


def test_a_unit_that_rests_after_a_full_drain_is_asked_for_no_drying():
    h = damp(t_out=20); h.shore = True; h.drain_full["garden"] = True; h.run(120); h.drain_full["garden"] = False; h.rh = .62; h.run(500); h.rh = .62; h.run(60); assert "garden" in h.rest_t and says(h, "rests for half an hour") and not h.act["dehum"], words(h)


def test_a_garden_unit_that_dies_by_itself_wakes_sleepers_and_a_resting_room_unit_is_said_as_one_unit():
    h = H.House(hour=22.5, t_out=3, soc=1.0).run(120); h.shore = True; h.obey = False; h.forecast_low = 3.0; h.faults = {"garden_unit": "dead"}; h.run(600, 5); assert says(h, "A CLIMATE UNIT HAS STOPPED, WAKE UP"), words(h)
    h = H.House(hour=22.5, t_out=11.6, soc=1.0).run(120); h.shore = True; h.obey = False; h.forecast_low = 9.0; h.forecast_high = 16.0; h.drain_full["rooms"] = True; h.t_room = h.t_mass = 17.0; h.run(2400, 5); assert "rooms" in h.rest_t and h.out["CLM"]["hp"] == "heat" and not says(h, "WAKE UP") and says(h, "a climate unit is out") and not says(h, "both climate units"), words(h)


@pytest.mark.parametrize("wrong", (True, None))
def test_a_wrong_fault_wire_hides_no_lost_cooling_while_the_room_unit_rests(wrong):
    h = H.House(hour=12, t_out=30, t_room=27.0, soc=1.0).run(60); h.obey = False; h.faults = {"ac_ok": wrong}; h.drain_full["rooms"] = True; h.run(240, 5); assert says(h, "COOLING LOST"), words(h); h.run(1800, 5); assert says(h, "EVERYONE LEAVE NOW"), words(h)


# DEC-068: 95% at bedtime without shore power, and the hob's two contactors (lines 475 to 477)
@pytest.mark.parametrize("soc, shore, hour, said", ((.93, False, 21, True), (.97, False, 21, False), (.93, True, 21, False), (.93, False, 17, False)))
def test_without_shore_power_both_halves_are_at_95_percent_at_bedtime(soc, shore, hour, said):
    h = H.House(hour=hour, t_out=17, soc=soc, sun_w=lambda now: 300.0 if shore else 0.0); h.shore = shore; h.forecast_low = 16.0; h.run(60, 5); assert bool(says(h, "must be at 95% at bedtime")) is said, words(h)


def test_a_welded_hob_contactor_leaves_the_climate_units_running_and_is_said():
    h = H.House(hour=12, t_out=5, t_room=15.0, soc=1.0).run(60); h.shore = True; h.faults = {"relay_hob": "stuck closed"}; h.run(600, 5)
    assert says(h, "hob contactor welded: hob and cooker socket stay dead") and h.act["hp"] == "heat" and not h.kfb and not h.act["hob"], words(h)


def test_a_welded_shared_contactor_shows_at_the_daily_pause_and_the_hob_stays_off():
    h = H.House(hour=9.9, t_out=15, soc=1.0).run(60); h.faults = {"relay_hob_2": "stuck closed"}; h.run(60); assert not says(h, "hob contactor"); h.run(600); assert says(h, "shared hob contactor welded") and not h.out["PWR"]["hob_ok"], words(h)
    h.faults = {}; h.run(30); assert not says(h, "hob contactor") and h.out["PWR"]["hob_ok"]


def test_the_daily_pause_is_half_a_minute_and_leaves_a_running_hob_alone():
    h = H.House(hour=9.95, t_out=15, soc=1.0).run(10); off = 0
    for _ in range(600): h.run(1); off += not h.out["PWR"]["hob_ok"]
    assert 28 <= off <= 32, off


def test_two_welded_contactors_are_danger():
    h = H.House(hour=12, t_out=15, soc=1.0).run(60); h.faults = {"relay_hob": "stuck closed", "relay_hob_2": "stuck closed"}; h.smoke = True; h.run(60); assert says(h, "THE HOB IS LIVE", "tell the fire service") and not says(h, "breaker") and h.act["danger"], words(h)


def test_two_contactors_that_weld_while_somebody_cooks_are_named_without_any_other_alarm():
    h = H.House(hour=18, t_out=3, soc=1.0).run(60); h.shore = True; h.win["desk"] = True; h.btn.update(hood=True, hob=True); h.run(600, 2); assert h.act["hob"]; h.btn.pop("hob")
    h.run(600, 5); assert not says(h, "hob contactor") and not says(h, "THE HOB IS LIVE"), words(h)
    h.faults = {"relay_hob": "stuck closed", "relay_hob_2": "stuck closed"}; h.hob_relay = False; h.run(120, 2); assert says(h, "THE HOB IS LIVE", "breaker") and h.act["danger"], words(h)


@pytest.mark.parametrize("alarm", ("smoke", "refr"))
def test_a_welded_hob_asks_for_nothing_while_people_leave(alarm):
    h = H.House(hour=12, t_out=5, soc=1.0).run(60); h.shore = True; h.faults = {"relay_hob": "stuck closed"}; h.run(120, 2); assert says(h, "hob contactor welded", "run on"), words(h)
    if alarm == "smoke": h.smoke = True
    else: h.refr["rooms"] = True
    h.run(60); assert says(h, "hob contactor welded") and not says(h, "run on") and not says(h, "electrician"), words(h)


@pytest.mark.parametrize("hour, soc", ((21, .96), (0.6, .60)))
def test_no_night_on_battery_passes_before_the_night_switch(hour, soc):
    h = H.House(hour=hour, t_out=18, soc=soc, sun_w=lambda now: 0.0); h.forecast_low = 18.0; h.run(60, 5); assert says(h, "nobody sleeps here on battery"), words(h)
    h.shore = True; h.run(60, 5); assert not says(h, "nobody sleeps here on battery"), words(h)


def test_shore_power_lost_late_at_night_is_said():
    h = H.House(hour=21.5, t_out=18, soc=.95, sun_w=lambda now: 0.0); h.shore = True; h.forecast_low = 18.0; h.run(3600, 5); assert not says(h, "nobody sleeps here on battery"); h.shore = False; h.run(60, 5); assert says(h, "nobody sleeps here on battery"), words(h)


def test_the_relay_for_a_new_press_is_watched_and_a_hob_that_was_taken_away_waits_for_a_hand():
    h = H.House(hour=12, t_out=15, soc=1.0).run(60); h.refr["rooms"] = True; h.faults = {"relay_khd": "stuck in"}; h.run(60); assert says(h, "asks for a new press at the hob is stuck"), words(h)
    h = H.House(hour=12, t_out=15, soc=1.0).run(60); h.win["desk"] = True; h.btn.update(hood=True, hob=True); h.run(10, 2); h.btn.pop("hob"); assert h.act["hob"]; h.smoke = True; h.run(10); assert not h.act["hob"]; h.smoke = False; press(h); h.run(3700, 5); assert not h.act["hob"], "only START brings it back"; assert h.out["PWR"]["hob_ok"], "the wish for the cooker socket waits for nothing"; h.btn["hob"] = True; h.run(10, 2); assert h.act["hob"]


@pytest.mark.parametrize("name", ("hob_shared", "hob_may", "hob_on"))
def test_a_silent_contact_of_the_hob_is_said(name): h = H.House(hour=12, t_out=15, soc=1.0).run(60); h.faults = {name: None}; h.run(120); assert says(h, "contact of the hob's contactors is silent"), words(h)


def test_beside_a_live_frame_the_battery_night_gives_no_line_of_its_own():
    h = H.House(hour=21, t_out=15, soc=1.0); h.shore = True; h.run(60); h.frame_v = 230.0; h.run(120, 2); assert says(h, "THE FRAME IS LIVE") and not says(h, "nobody sleeps here on battery") and "one text says stay inside and another says leave now" not in h.harm, words(h)
