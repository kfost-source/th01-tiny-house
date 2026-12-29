# SPDX-License-Identifier: GPL-3.0-or-later
"""Control program, ninth round. Everything here is SIMULATED."""
import pytest
from test_controls_ready import H, L, says, words
from test_controls_water_lock import day, blackout, push


def cold(hour=9.0, out=-15.0, soc=.38, low=None, shore=False, sun=0.0, **k):
    h = H.House(hour=hour, t_out=out, soc=soc, sun_w=lambda now: float(sun), **k); h.obey = False; h.shore = shore; h.forecast_low = float(out if low is None else low); return h


def count(h, text, secs, dt=10):
    """How often a word begins within this time."""
    seen = [False, 0]
    def look(x):
        if "alarms" in x.bus.d:
            now = bool(says(x, text)); seen[1] += now and not seen[0]; seen[0] = now
    h.run(secs, dt, look); return seen[1]


# 1. the reader of round 8's last ten mends
@pytest.mark.parametrize("faults", ({"CLM": "unplugged"}, {"t_out": None}, {"soc_shunt_a": .95, "soc_shunt_b": .95}))
def test_awake_people_hear_that_the_heat_ends_whatever_is_silent(faults):
    h = cold(); h.faults = dict(faults); h.run(120, 5); assert says(h, "HEAT WILL NOT LAST, EVERYONE LEAVE NOW") and h.act["danger"], words(h)


def test_a_warm_day_with_a_silent_outdoor_thermometer_sends_nobody_out():
    h = cold(out=27, low=18); h.faults = {"t_out": None}; h.run(300, 5); assert not says(h, "HEAT WILL NOT LAST"), words(h)


def test_a_silent_thermometer_in_the_cold_is_no_heat():
    h = cold(out=-15); h.forecast_high = -8.0; h.faults = {"t_out": None, "heatpump": "dead", "garden_unit": "dead"}; h.run(4000, 10); assert not says(h, "over 30 C") and not says(h, "COOLING LOST"), words(h)


@pytest.mark.parametrize("stuck", (0.0, .70, None))
def test_one_broken_meter_wakes_nobody_in_a_full_house_on_a_good_post(stuck):
    h = cold(hour=21.0, out=0, soc=.85, shore=True, sun=3000); h.run(300, 10); h.faults = {"soc_bms_a": stuck}; assert count(h, "WAKE UP", 4 * 3600) == 0, words(h)


def test_a_meter_that_sticks_high_hides_no_empty_half():
    h = cold(hour=12.0, out=-5, soc=.60); h.run(300, 10); h.faults = {"soc_shunt_a": .60, "soc_shunt_b": .60}; h.run(9 * 3600, 10); low = min(h.charge_of.values()); assert low < .40 and (says(h, "HEAT WILL NOT LAST")), (low, words(h))


@pytest.mark.parametrize("out, post", ((0, 1100), (5, 900), (0, 1000)))
def test_a_weak_post_that_holds_the_level_lets_people_sleep(out, post):
    h = cold(hour=22.5, out=out, soc=.6, shore=True, sun=post); assert count(h, "WAKE UP", 8 * 3600) <= 1 and min(h.charge_of.values()) > .57, h.charge_of


def test_a_post_that_loses_wakes_people_once():
    h = cold(hour=23.0, out=0, soc=.7, shore=True, sun=200); assert count(h, "THE POST GIVES LESS", 3 * 3600) == 1 and h.act["danger"], (words(h), h.charge_of)


def test_a_blink_of_the_post_and_a_restart_wake_nobody():
    h = cold(hour=23.0, out=0, soc=.6, shore=True, sun=1400); n = 0
    for k in range(4): h.run(1800, 10); h.shore = False; h.run(10, 5); h.shore = True; n += count(h, "WAKE UP", 900, 5); h.ctl["PWR"] = L.CONTROLLERS["PWR"](h.nvm["PWR"]); n += count(h, "WAKE UP", 900, 5)
    assert n == 0


def test_each_half_is_judged_by_itself():
    h = cold(hour=23.0, out=0, soc={"a": .5, "b": .78}, shore=True, sun=3000); h.run(900, 10); h.faults = {"charge_w_b": 3000.}      # the meter of its charger sticks
    p = h.ctl["PWR"]; p.at_post("b", .78, {"shore_ok": True, "charge_w_b": 3000., "load_w_b": 0.}, 10)
    for i in range(400): p.at_post("b", .78 - i * 1e-4, {"shore_ok": True, "charge_w_b": 3000., "load_w_b": 0.}, 10); p.at_post("a", .5 + i * 1e-4, {"shore_ok": True, "charge_w_a": 3000., "load_w_a": 0.}, 10)
    assert p.nvm["post"]["b"]["lose"] and not p.nvm["post"]["a"]["lose"]


def test_the_first_hour_of_the_night_speaks_without_the_siren():
    h = cold(hour=21.0, out=0, soc=.74, shore=True, sun=100); quiet = loud = 0
    def look(x):
        nonlocal quiet, loud
        hr = x.now / 3600 % 24
        if 22.05 <= hr < 22.45: quiet += bool(says(x, "WAIT WITH SLEEPING")); loud += bool(says(x, "WAKE UP"))
    h.run(1.4 * 3600, 10, look); assert quiet and not loud, (quiet, loud, words(h))
    h.run(.8 * 3600, 10); assert says(h, "WAKE UP") and h.act["danger"], words(h)      # lower at half past ten than at ten, or eleven o'clock


def test_shore_power_that_goes_at_night_wakes_people():
    h = cold(hour=22.2, out=0, soc=.92, shore=True, sun=3000); h.run(1200, 10); assert not says(h, "WAKE UP"), words(h)
    h.shore = False; h.run(60, 5); assert not says(h, "WAKE UP"); h.run(180, 5); assert says(h, "SHORE POWER IS GONE") and h.act["danger"], words(h)
    h.shore = True; h.run(60, 5); assert not says(h, "SHORE POWER IS GONE"), words(h)


def test_plugged_in_and_full_the_bedtime_words_go():
    h = cold(hour=.4, out=12, low=12, soc=.5, knob="AWAY", people=0); h.run(60, 5); h.knob = "HOME"; h.people = 2; h.run(60, 5); assert says(h, "95%"), words(h)
    h.shore = True; h.sun_w = lambda now: 5000.0; h.run(4.5 * 3600, 10); assert min(h.charge_of.values()) > .95 and not says(h, "95%") and not says(h, "not enough in the battery"), words(h)


def test_a_stuck_wish_contact_is_named_soon_after_a_blackout():
    h = day(); blackout(h, 120); h.run(60, 2); push(h, "water"); h.faults = {"water_wanted": False}
    h.tap["kitchen"] = True; h.run(30, 2); h.tap["kitchen"] = False; h.run(100, 2); assert says(h, "says no although water has just run") and not says(h, "feed of the water inputs"), words(h)


def test_a_dripping_tap_is_named_with_a_full_rear_tank_too():
    h = day(); h.level["waste"] = .95; h.run(60, 2); h.faults = {"water_wanted": True}; h.run(3 * 3600, 10); assert says(h, "water is wanted without end"), words(h)


# 2. failures that nobody noticed
@pytest.mark.parametrize("fault", ({"flow_garden": 0.0}, {"flow_garden": "stuck"}, {"wet_kitchen": None}, {"uv_lamp": "dead"}, {"flow_bath": None}, {"tap_garden": True}, {"salt_us_cm": None}))
def test_a_leaking_feed_tank_is_told_beside_every_other_fault(fault):
    h = day(hour=9.0); h.run(600, 5); h.faults = dict(fault); h.run(240, 5); h.feed_leak = 1.0; told = []
    h.run(3000, 5, lambda x: told.append(getattr(x, "feed_lost", 0)) if not told and says(x, "feed tank", "leak") else None); assert told and told[0] < 20, (told, words(h))


def test_a_healthy_feed_tank_is_accused_of_nothing():
    h = day(hour=9.0); seen = []
    def look(x):
        if (x.now - x.start) % 14400 < 5: x.deliver = True
        seen.extend(a for a in words(x) if "feed tank" in a)
    h.run(12 * 3600, 5, look); assert not seen, seen[:2]


def trip(**faults):
    from test_controls_ready import R
    h = R.trip(); h.faults = dict(faults); return h


def test_ready_asks_for_a_look_when_the_wind_meter_stands_still():
    h = trip(); h.forecast_wind = 0.0; h.run(60); assert h.act["ready"], h.bus.d["missing"][0]
    h.faults = {"wind": 0.0}; h.run(1900); assert not h.act["ready"] and any("trees and flags" in m for m in h.bus.d["missing"][0]), h.bus.d["missing"][0]
    h.confirm = (*L.BY_HAND, L.STILL_AIR); h.run(20); assert h.act["ready"], h.bus.d["missing"][0]


@pytest.mark.parametrize("k", ("under_batt_ok", "tilt_ok"))
def test_ready_stays_dark_on_a_contact_that_never_moved(k):
    h = trip(**{k: True}); h.run(60); assert not h.act["ready"] and any("has not moved" in m for m in h.bus.d["missing"][0]), h.bus.d["missing"][0]


# 3. main valve by wire (DEC-098), lines 905, 931, 932, 943, 947
def test_a_leak_that_only_the_program_finds_shuts_valve_pump_and_house_valve():
    h = day(); h.faults = {"hidden_leak": True}; h.leak = {"tanks": .6}; h.run(400, 2); o = h.out["WTR"]; assert o["taps"] is False and o["main_valve"] is False and h.valve == 0 and not h.act["water"] and h.bus.d["leak"][0], words(h)
    h.hand = {"main_valve": True}; h.tap["kitchen"] = True; h.run(60, 2); assert h.flow["kitchen"] == 0, "the clock never goes past the tap lock"


@pytest.mark.parametrize("k", ("salt_us_cm", "flow_bath"))
def test_a_stuck_main_valve_is_told_and_the_tap_lock_holds(k):
    h = day(); h.faults = {k: None, "valve": "stuck open"}; h.run(120, 2); assert says(h, "main valve stands open", "lever at the tank") and h.out["WTR"]["taps"] is False, words(h)
    h.faults = {}; h.run(60, 2); assert not says(h, "main valve stands open") and h.out["WTR"]["taps"], words(h)


def test_a_jammed_clock_for_water_by_hand_is_told():
    h = day(); h.faults = {"water_by_hand": True}; h.run(1000, 5); assert not says(h, "clock for water by hand"); h.run(400, 5); assert says(h, "clock for water by hand"), words(h)


def test_the_water_lock_says_when_it_waits():
    h = day(); h.leak_relay = True; h.run(90, 2); assert says(h, "water lock has let go"), words(h); push(h, "water"); h.run(60, 2); assert not says(h, "water lock has let go"), words(h)
    h.faults = {"chain_1": False}; h.run(60, 2); assert says(h, "one relay of the water lock") and not says(h, "waits for a person"), words(h)


# 4. the post's 14 and 10 A (DEC-096)
def amps(h): return h.out["PWR"]["amps_a"], h.out["PWR"]["amps_b"]


def test_fourteen_amperes_only_behind_a_persons_word_and_half_b_on_the_post():
    h = day(); h.run(20, 2); assert amps(h) == (12, 12); push(h, "post_30"); h.run(20, 2); assert amps(h) == (12, 12), "no post at all"
    h.shore = True; h.run(20, 2); assert amps(h) == (12, 12); push(h, "post_30"); h.run(20, 2); assert amps(h) == (14, 10)
    h.faults = {"post_b": False}; h.run(10, 2); assert amps(h) == (12, 12); h.faults = {}; h.run(10, 2); assert amps(h) == (14, 10)
    h.shore = False; h.run(2, 1); h.shore = True; h.run(30, 1); assert amps(h) == (12, 12), "another outlet, perhaps: somebody tells it again"
    push(h, "post_30"); h.run(20, 2); assert amps(h) == (14, 10); h.faults = {"PNL": "unplugged"}; h.run(30, 2); assert amps(h) == (12, 12)


def test_the_post_charges_to_95_until_the_word_on_a_full_battery_is_settled(monkeypatch):
    h = day(); h.shore = True; h.forecast_low = -5.0; h.now += 7200; h.run(20, 2); assert h.out["PWR"]["charge_to"] == .95
    monkeypatch.setitem(L.CFG["power"], "full_on_cold", True); h.run(20, 2); assert h.out["PWR"]["charge_to"] == 1.0; h.forecast_low = 14.0; h.run(20, 2); assert h.out["PWR"]["charge_to"] == .95


# 5. garden water in a dirty tank (SAF-46)
def test_garden_water_in_a_dirty_tank_sends_everybody_out_and_a_shower_does_not():
    T = H.TANK; h = day(); h.level.update(garden=.9, grey=.2, waste=.2); h.run(10, 2)
    for i in range(8): h.level["garden"] -= 1 / T["garden"]; h.level["grey"] += 1 / T["grey"]; h.run(30, 5)
    assert says(h, "GARDEN WATER RUNS INTO A DIRTY TANK") and h.act["danger"], words(h)
    h = day(); h.level.update(garden=.9, grey=.2, waste=.2); h.tap["bath"] = True; h.run(240, 2); assert h.level["grey"] > .25 and not says(h, "GARDEN WATER"), words(h)


def test_no_output_of_the_program_moves_garden_water_to_a_drain():
    h = day(); names = {k for o in h.out.values() for k in o}; assert not [k for k in names if ("loop" in k or "garden" in k) and ("drain" in k or "out" in k or "empty" in k or "dump" in k)], names


# 6. READY: folded steps (DEC-097), brake test
@pytest.mark.parametrize("k", [f"step_latch_{i}" for i in range(1, 5)])
def test_ready_wants_every_latch_of_the_folded_steps(k):
    h = trip(); h.run(60); assert h.act["ready"]; h.is_so[k] = False; h.run(12); assert not h.act["ready"] and any("latch" in m for m in h.bus.d["missing"][0])
    h = trip(); h.run(60); h.faults = {f"{k}_yes": None, f"{k}_no": None}; h.run(12); assert not h.act["ready"]


def test_a_short_brake_test_halts_the_count_only_once_the_rule_allows_it(monkeypatch):
    for allowed in (False, True):
        monkeypatch.setitem(L.CFG["ready"], "brake_test", allowed); h = trip(); h.run(60); h.km_h = 8; h.run(60); h.km_h = 0; h.run(20); assert h.act["ready"] is allowed, h.bus.d["missing"][0]
    h.km_h = 8; h.run(150); h.km_h = 0; h.run(20); assert not h.act["ready"], "a longer drive starts it anew"


# 7. words of the newest handbook
def test_the_panel_sends_nobody_to_a_can_a_rear_step_or_a_drain():
    text = (L.ROOT / "software/control/logic.py").read_text(encoding="utf-8")
    for old in ("then test, empty, fresh soda", "grit them", "drain the water and leave", "top up the garden water"): assert old not in text, old
    for key in ("waste tank 80% full: empty it", "DIRTY TANK IS ABOUT TO FREEZE"): assert "PLUG_OUT" in next(x for x in text.splitlines() if key in x), key


def test_an_emptied_dirty_tank_hides_no_garden_water_right_after():
    T = H.TANK; h = day(); h.level.update(garden=.9, grey=.9, waste=.5); h.run(60, 5); h.level.update(grey=.02, waste=.02); h.run(30, 5)
    for i in range(8): h.level["garden"] -= 1 / T["garden"]; h.level["grey"] += 1 / T["grey"]; h.run(30, 5)
    assert says(h, "GARDEN WATER RUNS INTO A DIRTY TANK"), words(h)


# 8. mends after the last two readers
def test_a_live_frame_at_night_keeps_everybody_inside():
    h = cold(hour=23.0, out=8.0, soc=.92, shore=True); h.run(1500, 5); h.frame_v = 230.0
    for _ in range(30): h.run(30, 5); assert not says(h, "SHORE POWER IS GONE") and not says(h, "STILL GET OUT"), words(h)
    assert says(h, "THE FRAME IS LIVE: stay inside"), words(h)


def test_thirty_amperes_are_told_again_after_a_dark_house_or_a_silent_panel():
    h = day(); h.shore = True; h.run(20, 2); push(h, "post_30"); h.run(20, 2); assert amps(h) == (14, 10)
    h.faults = {"PNL": "unplugged"}; h.shore = False; h.run(600, 5); h.shore = True; h.faults = {}; h.run(60, 2); assert amps(h) == (12, 12), "silent panel"
    h = day(); h.shore = True; h.run(20, 2); push(h, "post_30"); h.run(20, 2); h.shore = False; h.on = {"a": False, "b": False}; h.run(600, 2); h.shore = True; h.run(10, 2); h.on = {"a": True, "b": True}; h.run(60, 2); assert amps(h) == (12, 12), "dark house"


def test_a_leak_beside_a_broken_salt_meter_and_the_hand_clock_opens_the_tap_lock():
    h = day(); h.faults = {"salt_us_cm": None}; h.run(60, 2); assert h.out["WTR"]["taps"]
    h.hand = {"main_valve": True, "pump": True, "zone_kitchen": True}; h.run(20, 2); h.faults = {"salt_us_cm": None, "hidden_leak": True}; h.leak = {"kitchen": 4.0}; h.run(120, 2); assert h.out["WTR"]["taps"] is False and says(h, "do not drink"), words(h)


def test_a_full_can_with_a_wet_floor_sends_everybody_out():
    h = day(); h.can = 16; h.faults = {"can_13": True, "can_9": True, "wet_doser": True}; h.run(60, 2); assert says(h, "ACID MAY BE ON THE FLOOR") and h.act["danger"], words(h)


def test_a_step_latch_that_opens_on_the_road_warns_the_cab():
    h = trip(); h.run(60); h.km_h = 70; h.run(30); h.is_so["step_latch_4"] = False; h.run(30); assert says(h, "STOP. No longer true", "latch"), words(h)


def test_ice_words_beside_smoke_leave_the_rear_door_open_as_the_second_way():
    from test_controls_warm_trays import frost, run
    h = frost(t_out=-4); h.faults = {"cable_low": "dead"}; run(h, 7200); h.smoke = True; run(h, 100); assert says(h, "ICE CAN FORM", "Only if the front is blocked") and not says(h, "front door only"), words(h)


def test_a_silent_battery_meter_delays_no_call_for_heat():
    h = cold(hour=22.0, out=0.0, soc={"a": .5, "b": .95}); h.run(600, 10); h.faults = {k: None for k in ("soc_shunt_a", "load_w_a", "charge_w_a", "cap_kwh_a")}
    while not says(h, "HEAT WILL NOT LAST") and h.charge_of["a"] > .3: h.run(60, 10)
    assert says(h, "HEAT WILL NOT LAST") and h.charge_of["a"] >= .385, h.charge_of
