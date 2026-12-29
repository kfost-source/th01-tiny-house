# SPDX-License-Identifier: GPL-3.0-or-later
"""The control program's eighth round: the water lock's four wires, the rinse after a scald trip, the garden's feed tank, two short blackouts, the rooms unit's funnel beside a live frame. All results SIMULATED."""
import pytest
from test_controls import cook
from test_controls_ready import H, L, C, press, says, words

def day(**k): h = H.House(**{**dict(hour=12.0, t_out=15, soc=1.0), **k}); h.run(120, 2); return h
def push(h, k, s=4): h.btn[k] = True; h.run(s, 2); h.btn.pop(k)
def draw(h, s=60, z="kitchen"): h.tap[z] = True; h.run(s, 2); h.tap[z] = False


# 1. lines 494 to 497
def test_a_healthy_draw_raises_nothing_and_opens_and_shuts_the_house_valve():
    h = day(); h.tap["kitchen"] = True; h.run(60, 2); assert h.house_valve and h.hot_open and h.flow["kitchen"] > 0
    h.tap["kitchen"] = False; h.run(300, 2); assert not h.house_stood and not h.hot_open and not says(h, "house valve") and not says(h, "hot water flow") and h.out["WTR"]["taps"], words(h)


@pytest.mark.parametrize("fault", ({"house_valve": "stuck open"}, {"wire_921": "broken"}))
def test_a_house_valve_that_left_shut_at_rest_stops_pump_and_main_valve(fault):
    h = day(); draw(h); h.faults = fault; h.run(150, 2); w = h.out["WTR"]
    assert says(h, "use the canister") and not (w["taps"] or w["main_valve"] or w["pump"]) and h.valve == 0, words(h)
    assert h.uv_on and not says(h, "light sensor of the water lamp") and not says(h, "run each tap for a minute"), "the lamp burns by wire, and its sensor is right"
    h.tap["kitchen"] = True; h.run(60, 2); assert h.flow["kitchen"] == 0; h.tap["kitchen"] = False
    push(h, "water"); h.run(60, 2); assert says(h, "use the canister"), "a press while it still stands open changes nothing"
    h.faults = {}; h.run(100, 2); assert says(h, "use the canister"); push(h, "water"); h.run(60, 2); assert not says(h, "use the canister") and h.out["WTR"]["taps"], words(h)


@pytest.mark.parametrize("dark", ({"uv_lamp": "dead"}, {"psu_a": "dead"}))
def test_an_open_house_valve_beside_a_dark_lamp_asks_for_the_reset_and_a_minute_at_each_tap(dark):
    h = day(); h.faults = {"house_valve": "stuck open", **dark}; h.run(120, 2)
    assert says(h, "No tap until the water reset, then run each tap for a minute") and not h.out["WTR"]["main_valve"] and h.valve == 0, words(h)
    h.faults = {"house_valve": "stuck open"}; h.run(1900, 5); assert says(h, "run each tap for a minute"), "what has passed stays said"


@pytest.mark.parametrize("k", ("flow_bath", "flow_main", "wet_garden", "salt_us_cm"))
def test_the_hand_switch_gives_water_past_a_broken_meter_and_never_past_the_lock(k):
    hand = {"main_valve": True, "pump": True, "zone_kitchen": True}
    h = day(); h.faults = {k: None}; h.run(120, 2); h.hand = hand; h.tap["kitchen"] = True; h.run(20, 2); assert h.flow["kitchen"] > 0 and h.uv_on
    h = day(); h.faults = {"house_valve": "stuck open"}; h.run(120, 2); h.hand = hand; h.tap["kitchen"] = True; h.run(20, 2); assert h.flow["kitchen"] == 0


def test_hot_water_that_may_flow_at_rest_switches_the_heater_off():
    h = day(); assert h.out["PWR"]["hot_water"]; h.faults = {"relay_khw": "stuck in"}; h.run(60, 2)
    assert says(h, "hot water is off") and not h.out["PWR"]["hot_water"] and h.out["WTR"]["taps"], words(h)
    h.faults = {}; h.run(4, 2); push(h, "water"); h.run(20, 2); assert h.out["PWR"]["hot_water"]


def test_cold_water_behind_a_shut_valve_while_water_flows_shuts_the_taps():
    c = L.Water(); s = dict(day().sense(), house_shut=True, cold_there=True, water_wanted=False, uv_ok=False); say = []
    for t in range(0, 119): say = []; assert c.hot_lock(*(lambda: (c.nvm.update(gap=1.0, flow_s=0.0), (float(t), s, False, False, 4.0, False, say))[1])())
    c.nvm["gap"] = 1.0; assert not c.hot_lock(120.0, s, False, False, 4.0, False, say) and "use the canister" in say[-1]


def test_a_filling_relay_that_sticks_is_said_after_five_minutes():
    h = day(); h.btn["fill"] = True; h.run(280, 2); assert not says(h, "relay for filling"); h.btn.pop("fill"); h.faults = {"relay_kfl": "stuck in"}; h.run(330, 2)
    assert says(h, "nothing guards the drinking pump"), words(h); h.faults["lvl_fresh"] = None; h.run(20, 2); assert not h.out["WTR"]["pump"], "nobody knows the level: the pump rests"


@pytest.mark.parametrize("k", ("house_shut", "hot_shut", "cold_there", "filling", "pump_low", "feed_ok", "garden_level_ok", "garden_drain_shut"))
def test_a_broken_wire_of_the_lock_is_named_and_leaves_the_water_on(k):
    h = day(); h.faults = {k: None}; h.run(120, 2); assert (says(h, "water lock's wire") or says(h, "the program's wire")) and h.out["WTR"]["taps"], words(h)


# 2. rinse
def rinse(h):
    h.dv107 = h.byp_open = True; push(h, "rinse1"); h.run(60, 2); h.byp_open = False; h.run(20, 2); return h


def test_the_whole_rinse_goes_through_and_no_leak_is_called():
    h = rinse(day()); assert h.kr2 and not h.trip_ready and not says(h, "leak"), words(h)
    h.dv107 = False; h.btn["rinse2"] = True; h.run(16, 2); assert not h.trip_ready; h.run(20, 2); assert h.out["WTR"]["rinse_b"]; h.btn.pop("rinse2"); h.run(4, 2); assert h.trip_ready
    h.run(700, 5); assert not h.kr2 and not h.out["WTR"]["rinse_a"] and not h.out["WTR"]["rinse_b"] and not says(h, "leak") and h.out["WTR"]["taps"], words(h)


def test_less_than_two_litres_or_less_than_ten_seconds_leave_the_first_half_open():
    h = day(); h.dv107 = h.byp_open = True; push(h, "rinse1"); h.run(14, 2); h.byp_open = False; h.run(60, 2); assert not h.kr2
    h.byp_open = True; h.run(60, 2); h.byp_open = False; h.run(8, 2); assert not h.kr2; h.run(12, 2); assert h.kr2


def test_a_probe_that_rises_starts_the_count_anew():
    h = day(); h.dv107 = h.byp_open = True; push(h, "rinse1"); h.run(60, 2); h.byp_open = False; h.probe_hot = True; h.run(4, 2); h.probe_hot = False; h.run(60, 2); assert not h.kr2
    h.byp_open = True; h.run(60, 2); h.byp_open = False; h.run(20, 2); assert h.kr2


@pytest.mark.parametrize("fault", ({"WTR": "unplugged"}, {"bypass_shut": None}, {"probes_cool": None}, {"flow_main": None}, {"rinsing": None}, {"flow_main": 0.0}))
def test_every_doubt_leaves_hot_water_off(fault): h = day(); h.faults = fault; rinse(h); assert not h.kr2


def test_a_rinse_relay_that_sticks_blinds_no_look_for_leaks():
    h = day(); h.faults = {"relay_kr1": "stuck in"}; h.run(720, 5); assert says(h, "a rinse lasts longer"), words(h); h.byp_open = True; h.faults["hidden_leak"] = True; h.leak["pipes"] = 1.0; h.run(120, 2); assert h.valve == 0 and says(h, "leak")


# 3. the garden's feed tank
def test_a_delivery_begins_at_24_litres_and_ends_although_the_tank_falls():
    h = day(); h.feed_l = 23.5; h.faults = {"top_up": "stuck shut"}; h.deliver = True; h.run(300, 5); assert not h.feeds and not h.out["GDN"]["feed_permit"]
    h.faults = {}; h.run(60, 5); assert h.feeds; h.run(1200, 5); assert not h.deliver and h.feed_l > 24 and not says(h, "topped up again and again") and not says(h, "leak"), (h.feed_l, words(h))


def test_a_tank_that_stays_low_is_said():
    h = day(); h.feed_l = 10.0; h.faults = {"top_up": "stuck shut"}; h.run(3000, 10); assert not says(h, "stays under 24 L"); h.run(900, 10); assert says(h, "stays under 24 L")


def test_a_split_feed_tank_is_called_at_the_second_top_up():
    h = day(); h.feed_leak = .1; out = []; h.run(900, 5, lambda x: out.append(bool(says(x, "topped up again and again")))); assert not any(out); h.run(1500, 5); assert says(h, "topped up again and again"), (h.feed_l, h.nvm["GDN"].get("top_ups"), words(h))


def test_deliveries_day_after_day_raise_no_call():
    h = H.House(hour=9.0, t_out=15, soc=1.0); h.run(10, 2); out = []
    for _ in range(4): h.deliver = True; h.run(5400, 10, lambda x: out.append(any(says(x, w) for w in ("topped up", "stays under 24", "feed pump")))); assert not h.deliver and h.feed_l >= 24
    assert not any(out), words(h)


def test_a_feed_pump_that_runs_by_itself_is_said():
    h = day(hour=22.0); h.faults = {"feed_pump": "stuck on"}; h.spill = 0; h.leak["bath"] = 1.0; h.run(300, 5); assert says(h, "feed pump runs although"), words(h)


# 4. two short blackouts within ten minutes
def blackout(h, s): h.on = {"a": False, "b": False}; h.run(s, 1); h.on = {"a": True, "b": True}
@pytest.mark.parametrize("second", (3, 8, 28, 45))
def test_a_second_short_blackout_starts_pump_and_heater_one_after_the_other(second):
    h = day(); draw(h); blackout(h, 60); h.run(240, 1); blackout(h, second); at = {}
    t0 = h.now
    for _ in range(150):
        h.step(1)
        for k, on in (("pump", h.out["WTR"].get("pump")), ("heater", h.out["PWR"].get("hot_water"))):
            if on: at.setdefault(k, h.now - t0)
    assert 20 <= at["pump"] <= 35 and at["heater"] - at["pump"] >= 20, at


@pytest.mark.parametrize("up, away", ((22, 35), (24, 31), (15, 3), (15, 11)))
def test_a_controller_that_starts_again_and_again_gets_water_to_the_taps(up, away):
    h = day(); h.faults = {"WTR": ("reboots", up, away)}; on = []
    for _ in range(900): h.step(1); on.append(bool(h.out["WTR"].get("pump")))
    assert "WTR" in h.off or sum(on[300:]) > 100


# 5. faults that went unnoticed
@pytest.mark.parametrize("fault", (None, "stuck", 0.0))
def test_a_gust_forecast_that_is_broken_stuck_or_zero_is_said_by_day(fault):
    h = day(); h.faults = {"forecast_gust": fault}; h.run(1500, 5); assert says(h, "no believable gust"), words(h); h.faults = {}; h.run(20, 5); assert not says(h, "no believable gust")


def test_a_tank_that_reads_full_from_one_moment_to_the_next_is_said():
    h = day(); h.faults = {"lvl_fresh": 1.0}; h.run(60, 5); assert says(h, "reads full from one moment"), words(h); h.faults = {}; h.run(20, 5); assert not says(h, "reads full from one moment")


def test_a_hose_fills_the_tank_without_that_word():
    h = H.House(hour=12, t_out=15, soc=1.0); h.level["fresh"] = .7; h.shore_water = True; h.run(10, 5); out = []; h.run(2 * 3600, 10, lambda x: out.append(bool(says(x, "reads full")))); assert h.level["fresh"] > .9 and not any(out)


# 6. the rooms unit's funnel
def funnel(live=False, on=True, **k):
    h = H.House(hour=12, t_out=8, soc=1.0); h.drain_full["rooms"] = True; [setattr(h, a, b) for a, b in k.items()]; h.frame_v = 60.0 if live else 0.0; h.run(400, 2); return h


def test_beside_a_live_frame_the_funnel_is_cleared_from_inside_only_once_the_electrician_has_agreed(monkeypatch):
    h = funnel(live=True); assert says(h, "THE FRAME IS LIVE") and not says(h, "tube and syringe") and says(h, "funnel of the rooms unit is full"), words(h)
    assert L.CFG["drains"]["funnel_inside"] is False
    monkeypatch.setitem(L.CFG["drains"], "funnel_inside", True); h = funnel(live=True); assert says(h, "clear it from inside, at the water bay, with tube and syringe"), words(h)
    h = funnel(); assert says(h, "empty it today") and not says(h, "syringe"), "nothing else stands: the everyday text"
    for k in (dict(smoke=True), dict(batt_gas=True), dict(wind=20.0)): h = funnel(live=True, **k); assert not says(h, "syringe"), (k, words(h))
    h = funnel(live=True); h.drain_full = {"rooms": False, "garden": True}; h.run(4000, 5); assert not says(h, "syringe") and says(h, "rear dirty tank is full"), words(h)


# 7. what the first reader of this round found
@pytest.mark.parametrize("flow", (.1, .5, 1.2, 2.0, 3.5))
def test_a_split_feed_tank_is_called_aloud_whatever_it_loses(flow):
    h = day(hour=9.0); h.feed_leak = flow; h.run(3 * 3600 if flow < .4 else 3000, 5); assert says(h, "topped up again and again") and h.out["PNL"]["buzzer"] and h.feed_lost < 45, (h.feed_lost, words(h))
    h.btn["seen"] = True; h.run(5, 5); h.btn.pop("seen"); h.run(20, 5); assert not says(h, "topped up again and again")


def test_the_refill_after_a_delivery_is_no_top_up():
    h = H.House(hour=9.0, t_out=15, soc=1.0); h.run(10, 2); h.deliver = True; h.run(3600, 10); h.feed_l = 23.9; h.run(600, 10); assert not says(h, "topped up"), words(h)
    h.feed_l = 23.9; h.run(600, 10); assert says(h, "topped up")


def test_a_feed_pump_contact_that_always_says_yes_hides_no_leak():
    h = day(hour=9.0); h.feed_leak = .3; h.faults = {"feed_runs": True}; h.run(1500, 5); assert says(h, "over ten minutes that it runs") and says(h, "topped up again and again") or h.run(2400, 5) and says(h, "topped up again and again"), words(h)


@pytest.mark.parametrize("gas", ("refr", "smoke"))
def test_no_errand_to_tank_or_breaker_beside_a_call_to_leave(gas):
    import sys; sys.path.insert(0, str(L.ROOT / "software/server")); import todo as T
    h = day(); h.feed_leak = 2.0; h.run(1200, 5); assert says(h, "into its pan"); h.faults = {"feed_pump": "stuck on"}; h.run(60, 5)
    if gas == "refr": h.refr["garden"] = True
    else: h.smoke = True
    h.run(100, 2); do = " ".join(x["do"] for x in T.todo({"alarms": words(h), "emergency": h.bus.d["emergency"][0]}, most=30)); assert not says(h, "into its pan") and "breaker" not in do and "pan" not in do.split(), (words(h), do)


def test_a_wanted_contact_that_says_no_accuses_nobody_else():
    h = day(); h.faults = {"water_wanted": False}; h.tap["kitchen"] = True; h.run(120, 2)
    assert says(h, "although water has just run") and not says(h, "house valve") and not says(h, "hot water flow") and not says(h, "light sensor") and h.flow["kitchen"] > 0 and h.out["PWR"]["hot_water"], words(h)
    h.tap["kitchen"] = False; h.run(200, 2); assert h.out["WTR"]["taps"], words(h)


def test_cold_taps_are_named_only_while_they_may_run():
    h = day(); h.faults = {"relay_khw": "stuck in"}; h.run(120, 2); assert says(h, "Use the cold taps only")
    h.faults["house_valve"] = "stuck open"; h.run(120, 2); assert says(h, "hot water is off") and not says(h, "cold taps"), words(h)


def test_a_leak_in_the_common_pipe_shows_during_a_rinse_with_the_by_pass_shut():
    h = day(); h.faults = {"hidden_leak": True}; push(h, "rinse1"); h.leak["pipes"] = 2.0; h.run(90, 2); assert h.valve == 0 and h.lost < 4, h.lost


def test_a_rinse_wire_that_blinks_begins_no_new_ten_minutes():
    w = L.Water(); w.nvm["gap"] = 1.0; seen = [w.rinse_time(float(t), t % 300 != 0) for t in range(1, 3000)]; assert seen[100] and not any(seen[1000:1190])


def test_a_stuck_filling_relay_blames_only_itself():
    h = day(); h.faults = {"relay_kfl": "stuck in"}; h.run(900, 2); assert says(h, "relay for filling") and not says(h, "a rinse lasts"), words(h)


def test_the_panel_ends_the_excuse_of_a_rinse_by_itself():
    h = day(); h.faults = {"WTR": {"say": {"rinse": True, "leak": ""}, "out": {"main_valve": True, "taps": True, "pump": True}}, "hidden_leak": True}; h.run(700, 5); h.leak["pipes"] = 1.0; h.run(120, 2); assert not h.out["PNL"]["water_ok"], words(h)


@pytest.mark.parametrize("k", ("rinsing", "rinse_half", "bypass_shut", "probes_cool"))
def test_a_broken_wire_of_the_rinse_is_named(k): h = day(); h.faults = {k: None}; h.run(120, 2); assert says(h, "water lock's wire"), words(h)


def test_a_full_tank_whose_sensor_sticks_at_the_top_is_said():
    h = H.House(hour=12, t_out=15, soc=1.0); h.level["fresh"] = .945; h.run(20, 5); h.faults = {"lvl_fresh": 1.0}; h.run(60, 5); assert says(h, "reads full"), words(h)


def test_typing_the_gust_in_ends_its_call():
    h = day(); h.faults = {"forecast_gust": None}; h.run(900, 5); assert says(h, "no believable gust"); h.forecast_wind = 4.0; h.forecast_wind_h = 0.0; h.run(30, 5); assert not says(h, "no believable gust"), words(h)


# 8. what the second reader found
def test_a_dry_pan_and_the_seen_press_fill_the_tank_and_keep_the_house_in_water():
    h = day(hour=9.0); h.feed_leak = 1.2; h.run(3000, 5); assert says(h, "topped up again and again"); h.feed_leak = 0.0; h.run(600, 5)
    assert not says(h, "is not believed") and not says(h, "without end"), words(h)
    push(h, "seen"); push(h, "water"); h.run(1500, 5); assert h.feed_l >= 24 and not says(h, "leak") and h.out["WTR"]["main_valve"], (h.feed_l, words(h)); h.tap["kitchen"] = True; h.run(20, 2); assert h.flow["kitchen"] > 0


@pytest.mark.parametrize("first", ("fill", "rinse1"))
def test_a_rinse_right_after_a_filling_or_rinse_is_no_leak(first):
    h = day(); push(h, first); h.run(640, 2); rinse(h); assert h.kr2 and h.out["WTR"]["main_valve"] and not says(h, "leak"), words(h)


def test_a_filling_into_the_heater_with_the_by_pass_shut_is_no_leak():
    h = day(); h.faults = {"hidden_leak": True}; push(h, "fill"); h.leak["pipes"] = 4.0; h.run(230, 2); assert h.valve == 1, "15 L into the heater"
    h.run(900, 2); assert h.valve == 0, "it goes on for longer than a filling"


def test_the_road_after_a_delivery_raises_no_call_at_arrival():
    h = H.House(hour=9.0, t_out=15, soc=1.0); h.run(10, 2); h.deliver = True; h.run(3600, 10); h.knob = "TRAVEL"; h.run(600, 10); h.feed_l = 0.0; h.run(600, 10); h.knob = "HOME"; h.run(1500, 5); assert h.feed_l > 20 and not says(h, "topped up"), words(h)


def test_a_tank_filled_by_the_hose_before_still_shows_a_jump_to_full():
    h = H.House(hour=9, t_out=15, soc=1.0); h.level["fresh"] = .6; h.shore_water = True; h.run(2 * 3600, 10); assert h.level["fresh"] > .9; h.shore_water = False; h.run(10, 5)
    while h.level["fresh"] > .73: draw(h, 200); h.run(900, 10)
    h.faults = {"lvl_fresh": 1.0}; h.run(60, 5); assert says(h, "reads full"), words(h)


@pytest.mark.parametrize("s", (6, 10, 14, 40, 120))
def test_short_draws_beside_a_dead_wanted_contact_accuse_nobody_else(s):
    h = day(); h.faults = {"water_wanted": False}
    for _ in range(3): draw(h, s); h.run(200, 2)
    assert says(h, "although water has just run") and not says(h, "house valve") and not says(h, "hot water flow") and not says(h, "light sensor") and h.out["WTR"]["taps"], words(h)


def test_the_seen_button_pressed_for_something_else_wipes_no_count():
    h = day(hour=9.0); h.feed_leak = .3; heard = []
    for _ in range(6): h.run(290, 5); heard.append(bool(says(h, "topped up"))); push(h, "seen", 10)
    assert any(heard)


def test_two_top_ups_days_apart_are_no_split_tank():
    h = H.House(hour=9.0, t_out=15, soc=1.0); h.shore = True; h.sun_w = lambda now: 1500.0; h.run(60, 5)
    for _ in range(3): h.feed_l = 23.9; h.run(600, 10); assert not says(h, "topped up"), words(h); h.run(90000, 60)


# 9. what the third reader found
@pytest.mark.parametrize("hold", (55, 60))
@pytest.mark.parametrize("fault", ({"house_valve": "stuck open"}, {"wire_921": "broken"}))
def test_an_open_house_valve_shows_after_an_ordinary_draw_and_accuses_no_contact(monkeypatch, hold, fault):
    monkeypatch.setattr(H.House, "HOLD_S", hold); h = day(); h.faults = fault; draw(h, 40); h.run(200, 2); assert says(h, "use the canister") and not says(h, "although water has just run"), words(h)


def test_a_delivery_wipes_no_standing_call():
    h = day(hour=9.0); h.feed_leak = .3; h.run(1800, 5); assert says(h, "topped up again and again"); h.deliver = True; h.run(300, 5); assert says(h, "topped up again and again")


def test_a_pipe_that_breaks_after_the_four_minutes_of_filling_shows():
    h = day(); h.faults = {"hidden_leak": True}; push(h, "fill"); h.run(260, 2); h.leak["pipes"] = 4.0; h.run(60, 2); assert h.valve == 0 and h.lost < 4


def test_little_top_ups_days_apart_never_add_up_to_a_call():
    h = H.House(hour=9.0, t_out=15, soc=1.0); h.shore = True; h.sun_w = lambda now: 1500.0; h.run(60, 5)
    for _ in range(14): h.nvm["GDN"]["top_age"] = 9e4; h.feed_l = 23.8; h.run(400, 10); assert not says(h, "topped up"), words(h)


@pytest.mark.parametrize("what", ("leak", "co"))
def test_a_leak_or_a_little_carbon_monoxide_takes_the_word_back_that_lets_the_server_rest(what):
    h = H.House(hour=23.0, t_out=15, soc=1.0); h.forecast_high = 18.0; h.obey = False; h.run(400, 5); assert h.bus.d["server_rests"][0] is True
    if what == "leak": h.leak["kitchen"] = 1.0
    else: h.co_ppm = 12.0
    h.run(120, 5); assert h.bus.d["server_rests"][0] is False, words(h)


# 10. wiring's last points: lines 495, 498, 499, 930, and three stricter limits
def test_a_house_valve_that_says_shut_while_people_shower_is_said_and_leaves_the_water_on():
    h = day(); h.faults = {"house_shut": True}; h.tap["bath"] = True; h.run(200, 2); assert says(h, "says shut while water runs") and h.flow["bath"] > 0 and h.out["WTR"]["taps"], words(h)


def test_a_pressure_switch_that_sticks_in_a_drained_house_keeps_hot_water_off():
    h = day(); h.run_dry = True; h.run(300, 5); assert not says(h, "pump's pressure switch"); h.faults = {"ps_101": "stuck on pressure"}; h.run(200, 5); assert says(h, "pump's pressure switch") and not h.out["PWR"]["hot_water"], words(h)


def test_a_top_up_valve_that_sticks_open_shuts_all_taps_and_says_why():
    h = day(); h.faults = {"top_up": "stuck open"}; h.run(300, 2); assert h.valve == 0 and says(h, "garden tank, use the canister"), words(h)


def test_a_filling_past_five_minutes_is_locked_said_and_comes_back_with_the_water_reset():
    h = day(hour=9.0); h.feed_leak = 3.5; h.feed_l = 5.0; h.run(600, 5); assert not h.kfe and says(h, "ran past five minutes"), words(h)
    lost = h.feed_lost; h.run(3600, 5); assert h.feed_lost - lost < 30; h.feed_leak = 0.0; push(h, "seen"); push(h, "water"); h.run(600, 5); assert h.kfe and h.feed_l >= 24, (h.feed_l, words(h))


def test_a_tank_drained_by_hand_is_said_and_is_no_leak():
    h = day(hour=9.0); h.garden_drain = True; h.run(4000, 5); assert says(h, "garden drain open") and not says(h, "stays under 24 L") and h.feed_l == 0
    h.garden_drain = False; h.run(900, 5); assert h.feed_l >= 24 and not says(h, "topped up") and not says(h, "garden drain"), words(h)


@pytest.mark.parametrize("low", (-5.0, 6.0, 14.0))
def test_ninety_percent_at_bedtime_on_every_night_with_shore_power(low):
    h = H.House(hour=21.8, t_out=max(low, 5), soc=.86, sun_w=lambda now: 0.0); h.shore = True; h.forecast_low = low; h.run(1200, 5); assert says(h, "both battery halves must be at 90%"), words(h)


def test_shore_power_wakes_at_eighty_percent_in_a_mild_cold_night_too():
    h = H.House(hour=1.0, t_out=6, soc=.79, sun_w=lambda now: 0.0); h.shore = True; h.forecast_low = 6.0; h.run(3600, 5); assert says(h, "THE POST GIVES LESS"), words(h)


@pytest.mark.parametrize("high, said", ((24.0, False), (25.0, True)))
def test_nobody_who_needs_help_stays_alone_from_25_degrees(high, said):
    h = H.House(hour=9.0, t_out=18, soc=1.0); h.run(30, 5); h.forecast_high = high; h.forecast_low = 12.0; h.knob = "AWAY"; h.people = 0; h.run(60, 5); assert bool(says(h, "NOBODY ALONE HERE")) is said, words(h)


def test_the_hot_water_lamp_wants_an_hour_at_sixty_and_two_hours_under_55_put_it_out():
    from test_controls import pwr
    p = L.Power(); b = L.Bus(); t = [0]
    def f(minutes, x):
        for _ in range(minutes): t[0] += 60; on = p.step(t[0], {**pwr(), "hot_tank_t": x}, b)[0]["hot_clean"]
        return on
    assert not f(59, 60.5); assert f(3, 60.5); assert f(118, 54.0); assert f(1, 56.0) and f(118, 54.0) and not f(4, 54.0); assert not f(50, 61.0) and not f(1, 59.0) and not f(50, 61.0) and f(12, 61.0)


def test_a_locked_filling_keeps_the_call_of_a_split_tank_standing():
    h = day(hour=10.0); h.feed_leak = .3; h.run(9000, 5); assert not h.harm and says(h, "topped up again and again"), (h.harm, words(h))


# 11. after the fourth separate reader
def test_after_an_overfull_garden_tank_the_reason_stands_until_the_water_reset():
    h = day(); h.faults = {"top_up": "stuck open"}; h.run(300, 2); assert h.valve == 0; h.faults = {}; h.feed_l = 5.0; h.tap["kitchen"] = True; h.run(600, 2)
    assert h.flow["kitchen"] == 0 and says(h, "garden tank, use the canister") and not says(h, "is not believed"), words(h); push(h, "water"); h.run(60, 2); assert h.flow["kitchen"] > 0 and not says(h, "canister"), words(h)


def test_a_stuck_pump_switch_is_forgotten_with_the_reset_in_a_filled_house():
    h = day(); h.run_dry = True; h.faults = {"ps_101": "stuck on pressure"}; h.run(300, 5); assert says(h, "pump's pressure switch"); h.faults = {}; h.run_dry = False; h.run(60, 5); push(h, "water"); h.run(60, 5); assert not says(h, "pump's pressure switch")


def test_a_blackout_of_the_whole_house_leaves_the_taps_dry_until_the_reset_and_says_so():
    h = day(); blackout(h, 120); h.tap["kitchen"] = True; h.run(120, 2); assert h.flow["kitchen"] == 0 and says(h, "wait for the water reset") and not says(h, "is not believed"), words(h)
    push(h, "water"); h.run(120, 2); assert h.flow["kitchen"] > 0 and not says(h, "wait for the water reset"), words(h)


def test_a_lost_feed_of_the_inputs_accuses_neither_valve_nor_relay():
    h = day(); h.faults = {"supply_a": False, "water_wanted": False, "house_shut": False, "hot_shut": False}; h.run(200, 2); assert says(h, "feed of the water inputs") and h.out["WTR"]["taps"] and not says(h, "stands open") and not says(h, "lets hot water flow"), words(h)
    h.faults = {}; h.run(2000, 5); assert not says(h, "hot water is off") and not says(h, "feed of the water inputs"), words(h)


def test_a_battery_that_fills_at_the_post_wakes_nobody():
    h = H.House(hour=23.0, t_out=8, soc=.6, sun_w=lambda now: 3000.0); h.shore = True; h.forecast_low = 8.0; h.run(1500, 5); assert not says(h, "THE POST GIVES LESS"), words(h)
    h = H.House(hour=23.0, t_out=8, soc=.6, sun_w=lambda now: 0.0); h.shore = True; h.forecast_low = 8.0; h.run(3600, 5); assert says(h, "THE POST GIVES LESS"), words(h)


def test_ninety_percent_is_asked_in_the_evening_only_and_forgotten_once_it_is_there():
    h = H.House(hour=15.0, t_out=14, soc=.85, sun_w=lambda now: 2500.0); h.shore = True; h.run(300, 5); assert not says(h, "at 90%"), words(h)
    h = H.House(hour=21.9, t_out=14, soc=.86, sun_w=lambda now: 3500.0); h.shore = True; h.run(600, 5); assert says(h, "at 90%"); h.run(2 * 3600, 10); assert min(h.charge_of.values()) > .9 and not says(h, "at 90%"), words(h)


def test_awake_on_battery_everybody_leaves_at_forty_percent_in_the_cold():
    for low, soc, out in ((4.0, .39, True), (4.0, .45, False), (15.0, .39, False)):
        h = H.House(hour=12.0, t_out=low + 1, soc=soc, sun_w=lambda now: 0.0); h.obey = False; h.forecast_low = low; h.run(120, 5); assert bool(says(h, "HEAT WILL NOT LAST, EVERYONE LEAVE NOW")) is out, (low, soc, words(h))


def test_cooling_lost_and_28_degrees_sends_everybody_out_at_once():
    h = H.House(t_out=36, t_room=26.0, hour=13, soc=1.0, sun_w=lambda now: 2000.); h.obey = False; h.run(60, 5); h.faults = {"heatpump": "dead"}; h.run(120, 5); assert not says(h, "EVERYONE LEAVE NOW"), words(h)
    h.t_room = 28.6; h.run(120, 5); assert says(h, "EVERYONE LEAVE NOW"), words(h)


@pytest.mark.parametrize("lvl, on", ((.70, True), (.78, False)))
def test_the_taps_rest_at_three_quarters_of_the_front_grey_tank(lvl, on):
    h = day(); h.level["grey"] = lvl; h.run(60, 2); h.tap["kitchen"] = True; h.run(20, 2); assert (h.flow["kitchen"] > 0) is on, words(h)


# 12. after the fifth separate reader
@pytest.mark.parametrize("why", ("stuck shunt", "charger that comes and goes"))
def test_a_half_that_loses_at_the_post_is_said_whatever_one_meter_says(why):
    on = why != "stuck shunt"; h = H.House(hour=22.5, t_out=0, soc={"a": .45, "b": 1.0}, sun_w=lambda now: 4000.0 if on and now % 280 < 20 else 0.0); h.shore = True; h.obey = False; h.forecast_low = 0.0
    if not on: h.faults = {"soc_shunt_a": .9}
    h.run(3 * 3600, 10); assert says(h, "THE POST GIVES LESS") and h.act["danger"], words(h)


def test_who_plugs_in_after_the_call_is_left_in_peace():
    h = H.House(hour=1.0, t_out=5, soc=.36, sun_w=lambda now: 0.0); h.obey = False; h.forecast_low = 5.0; h.run(120, 5); assert says(h, "HEAT WILL NOT LAST"); h.shore = True; h.sun_w = lambda now: 5000.0; h.run(2400, 10); assert not says(h, "THE POST GIVES LESS") and not h.act["danger"], words(h)


@pytest.mark.parametrize("zone", ("bath", "kitchen"))
def test_a_tap_left_open_at_a_full_grey_tank_is_no_leak_afterwards(zone):
    h = day(); h.level["grey"] = .745; h.tap["bath"] = True; h.run(120, 2); h.tap[zone] = True; h.run(300, 2); assert h.flow["bath"] == 0 and not says(h, "is not believed") and not says(h, "without end"), words(h)
    h.level["grey"] = .1; h.run(120, 2); assert h.flow[zone] > 0 and not says(h, "leak"), words(h)


@pytest.mark.parametrize("faults, soc, low, out", (({"t_out": None}, .38, 18.0, 27.0), ({"soc_shunt_a": .30}, .95, 2.0, 5.0), ({"soc_shunt_a": None, "soc_bms_a": None}, .95, 2.0, 5.0), ({}, .386, 8.0, 17.0)))
def test_awake_people_are_sent_out_by_real_cold_and_a_real_low_battery_only(faults, soc, low, out):
    h = H.House(hour=11.0, t_out=out, soc=soc, sun_w=lambda now: 0.0); h.obey = False; h.forecast_low = low; h.run(60, 5); h.faults = faults; h.run(200, 5); assert not says(h, "HEAT WILL NOT LAST"), words(h)


def test_who_comes_home_after_midnight_hears_of_a_low_battery():
    h = H.House(knob="AWAY", people=0, hour=0.4, t_out=8, soc=.5, sun_w=lambda now: 0.0); h.shore = True; h.run(60, 5); h.knob = "HOME"; h.people = 2; h.run(60, 5); assert says(h, "at 90%"), words(h)


def test_the_reset_in_the_first_minute_after_a_blackout_ends_its_call():
    h = day(); blackout(h, 120); h.run(20, 1); push(h, "water"); h.run(600, 2); assert not says(h, "the power was gone"), words(h)


def test_a_meal_on_a_hot_day_sends_nobody_out():
    h = H.House(t_out=33, t_room=26.5, hour=12, soc=1.0, sun_w=lambda now: 3000.0); h.run(60, 5); cook(h); h.run(900, 5); h.hob_latched = False; h.run(4, 2); h.hob_latched = True; assert not h.act["hob"]; seen = []
    h.run(3600, 5, lambda x: seen.extend(a for a in x.bus.d["alarms"][0] if "EVERYONE LEAVE" in a)); assert not seen, seen[:1]
