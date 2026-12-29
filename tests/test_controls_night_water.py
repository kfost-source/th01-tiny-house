# SPDX-License-Identifier: GPL-3.0-or-later
"""The control program's sixth round: a garden unit that only its wire calls well, the water lamp, the 24 V supplies, the hob's timers, home server and dish on battery, the hose. All results SIMULATED."""
import pytest
from test_controls_ready import H, L, C, press, says, words

NIGHT = dict(hour=23.0, t_out=15, soc=1.0)
DAY = dict(hour=12.0, t_out=15, soc=1.0)
def awake(h): h.obey = False; h.forecast_high = 18.0; return h
def run(h, s, dt=5): return h.run(s, dt)


# 1. the garden unit
@pytest.mark.parametrize("t_out", (13, 16))
def test_a_garden_unit_that_stands_behind_a_good_wire_wakes_people_when_the_rooms_unit_rests(t_out):
    h = awake(H.House(hour=23, t_out=t_out, t_room=20, soc=1.0)); h.shore = True; h.sun_w = lambda now: 1500.0; h.drain_full["rooms"] = True; h.faults = {"garden_unit": "dead", "gu_ok": True}
    run(h, 2 * 3600); assert says(h, "garden unit was asked for heat and stands", "both climate units are out") and h.act["buzzer"], words(h)
    out = []; h.run(3 * 3600, 5, lambda x: out.append(bool(says(x, "stands, although")))); assert all(out), "it stays said"; h.faults = {}; run(h, 1800); assert not says(h, "stands, although"), words(h)


def test_a_garden_unit_that_heats_beside_a_resting_rooms_unit_raises_nothing():
    h = awake(H.House(hour=23, t_out=12, t_room=20, soc=1.0)); h.shore = True; h.sun_w = lambda now: 1500.0; h.drain_full["rooms"] = True; seen = []; run(h, 60)
    h.run(8 * 3600, 10, lambda x: seen.append((x.g_runs, bool(says(x, "stands, although")), x.act["danger"]))); assert any(a for a, _, _ in seen) and not any(b or c for _, b, c in seen), words(h)


def test_the_garden_unit_is_asked_warm_only_until_it_has_been_seen_running():
    h = H.House(hour=12, t_out=12, t_room=20, soc=1.0); h.shore = True; h.sun_w = lambda now: 1500.0; run(h, 60); assert h.out["CLM"]["gu_c"] == C["climate"]["garden_unit_c"]
    h.drain_full["rooms"] = True; asked = []; h.run(3600, 5, lambda x: asked.append(x.out["CLM"]["gu_c"])); assert C["climate"]["garden_try_c"] in asked and asked[-1] < C["climate"]["garden_try_c"] and not h.harm


def test_a_garden_unit_that_waits_for_the_hob_is_no_dead_one():
    h = H.House(hour=12, t_out=5, t_room=15, soc=1.0); h.shore = True; h.sun_w = lambda now: 1500.0; run(h, 60); h.btn.update(hood=True, hob=True); h.win["desk"] = True; h.run(10, 2); h.btn.pop("hob"); assert h.act["hob"]; run(h, 1500); assert not says(h, "stands, although"), words(h)


def test_five_cold_days_on_outside_power_stay_warm():
    h = H.House(t_out=-15, t_room=20, hour=12, soc=1.0, sun_w=lambda now: 1500.0); h.shore = True; cold = []; h.run(2 * 86400, 60, lambda x: cold.append(x.t_room)); assert min(cold) > 10


# 2. water lamp, supplies
def test_a_dark_lamp_at_rest_is_no_alarm_and_a_tap_lights_it():
    h = H.House(**DAY).run(300); assert not h.uv_on and h.act["water"] and not words(h); h.tap["kitchen"] = True; run(h, 60, 1); assert h.uv_on and h.act["water"] and not words(h)


@pytest.mark.parametrize("fault", ({"uv_lamp": "dead"}, {"uv_ok": None}))
def test_a_lamp_that_stays_dark_while_water_is_wanted_shuts_the_water(fault):
    h = H.House(**DAY).run(60); h.tap["kitchen"] = True; h.faults = dict(fault); h.run(C["leak"]["uv_wait_s"] + 5 + C["leak"]["valve_close_s"]); assert not h.act["water"] and says(h, "ultraviolet light has failed"), words(h)


def test_light_at_rest_shuts_the_taps_until_a_person_and_a_dark_sensor_say_otherwise():
    h = H.House(**DAY).run(60); h.faults = {"uv_lamp": "dead", "uv_sensor": "stuck on"}; run(h, 200); assert says(h, "lit while the lamp rests") and h.out["WTR"]["taps"] is False
    h.tap["kitchen"] = True; run(h, 60, 1); assert not h.house_valve and not h.harm; h.tap["kitchen"] = False; press(h, "water"); run(h, 30); assert h.out["WTR"]["taps"] is False, "it still lies"
    h.faults = {}; run(h, 200); assert h.out["WTR"]["taps"] is False, "a person has to look"; press(h, "water"); run(h, 30); assert h.out["WTR"]["taps"] and not says(h, "lit while"), words(h)


def test_water_wanted_silent_or_without_end_is_said():
    h = H.House(**DAY).run(60); h.faults = {"water_wanted": None}; run(h, 200); assert says(h, "nobody watches the water lamp")
    h = H.House(**DAY).run(60); h.faults = {"tap_switch": "stuck on"}; run(h, C["leak"]["wanted_s"] - 60); assert not says(h, "without end"); run(h, 200); assert says(h, "water is wanted without end"), words(h)


@pytest.mark.parametrize("half, text", (("a", "24 V supply A is gone"), ("b", "24 V supply B is gone")))
def test_a_dead_supply_and_a_silent_contact_are_said_apart(half, text):
    h = H.House(**DAY).run(2000, 5); h.faults = {f"psu_{half}": "dead"}; run(h, 120); assert says(h, text), words(h)
    s = H.House(**DAY).run(2000, 5).sense(); w = L.Water(); [w.step(43200 + i, {**s, f"supply_{half}": None}, L.Bus()) for i in range(100)]; got = w.step(43301, {**s, f"supply_{half}": None}, L.Bus())[1]["wtr_alarm"]; assert any(f"contact of 24 V supply {half.upper()} is silent" in a for a in got) and not any("is gone" in a for a in got)


def test_the_dosing_machine_waits_for_a_person_after_its_supply_was_gone():
    h = H.House(**DAY).run(2000, 5); assert h.out["GDN"]["doser"]; h.faults = {"psu_a": "dead"}; run(h, 60); h.faults = {}; run(h, 2400); assert not h.out["GDN"]["doser"] and any("look at its batch" in a for a in h.bus.d["gdn_alarm"][0])
    press(h, "seen"); run(h, 30); assert h.out["GDN"]["doser"]


# 3. the hob's timers and contactors
def heat(h): h.btn.update(hood=True, hob=True); h.win["desk"] = True; h.run(10, 2); h.btn.pop("hob"); assert h.act["hob"]; return h


def test_a_pause_timer_that_does_not_hold_is_said_and_forgotten_when_it_holds_again():
    h = heat(H.House(**DAY).run(60)); assert not says(h, "pause timer"); h.faults = {"hob_timers": "dead"}; run(h, 60); assert says(h, "a pause timer of the hob"); h.faults = {}; run(h, 10); assert not says(h, "pause timer")


def test_a_jammed_start_button_is_said():
    h = H.House(**DAY).run(60); h.faults = {"hob_start": "jammed"}; run(h, C["power"]["hob_start_s"] - 60); assert not says(h, "START button"); run(h, 120); assert says(h, "START button of the hob")


def test_both_hob_contactors_welded_while_cooking_are_said_once_the_hob_should_be_off():
    h = heat(H.House(**DAY).run(60)); h.faults = {"relay_hob": "stuck closed", "relay_hob_2": "stuck closed"}; h.smoke = True; run(h, 30); h.smoke = False; press(h); run(h, 300); assert says(h, "both its contactors are welded", "Switch off its breaker now"), words(h); assert not h.out["PWR"]["hob_ok"]


# 4. home server and dish on battery
def rests(h): return h.out["PWR"]["server"] is False and h.out["PWR"]["starlink"] is False


def test_server_and_dish_rest_for_a_calm_night_on_battery_and_the_server_hears_it_first():
    h = awake(H.House(**NIGHT)); h.run(60); assert h.bus.d["server_rests"][0] and h.out["PWR"]["server"]; run(h, C["power"]["server_warn_s"] + 60); assert rests(h) and not says(h, "forecast"), words(h)
    run(h, 7 * 3600); assert rests(h) and not says(h, "forecast"), "the last forecast still counts"; run(h, 2 * 3600); assert h.out["PWR"]["server"] and h.out["PWR"]["starlink"]


@pytest.mark.parametrize("why", ("shore", "day", "away", "empty", "windy", "unknown", "climate silent"))
def test_server_and_dish_stay_on(why):
    h = awake(H.House(**{**NIGHT, **({"hour": 12.0} if why == "day" else {}), **({"knob": "AWAY", "people": 0} if why == "away" else {}), }))
    if why == "empty": h.faults = {"house_empty": True}
    if why == "shore": h.shore = True; h.sun_w = lambda now: 1500.0
    if why == "windy": h.forecast_gust = C["climate"]["wind"]["night"] + .5
    if why == "unknown": h.faults = {"forecast_wind": None, "forecast_gust": None}
    if why == "climate silent": h.faults = {"CLM": "unplugged"}
    run(h, 1200); assert h.out["PWR"]["server"] and h.out["PWR"]["starlink"], why


def test_during_a_storm_alarm_the_server_is_on_so_that_a_new_forecast_can_come():
    h = awake(H.House(**NIGHT)); run(h, 900); assert rests(h); h.wind = 18.0; run(h, 60); assert says(h, "STRONG WIND") and h.out["PWR"]["server"]; h.wind = 1.0; run(h, 60); assert h.out["PWR"]["server"]


def test_a_forecast_told_before_the_rest_is_kept_no_longer_than_a_night():
    c = L.Climate(); b = L.Bus(); s = H.House(**NIGHT).sense(); k = next(k for k in L.FORECAST if s.get(k) is not None); b.put(0, {"server_rests": True}); assert c.night_words(0, s, b)[k] == s[k]
    keep = C["climate"]["night_keep_s"]; b.put(keep - 60, {"server_rests": True}); assert c.night_words(keep - 60, {**s, k: None}, b)[k] == s[k]
    b.put(keep + 60, {"server_rests": True}); assert c.night_words(keep + 60, {**s, k: None}, b)[k] is None
    c = L.Climate(); b.put(0, {"server_rests": True}); c.clock(0); c.night_words(0, s, b); later = C["climate"]["night_boot_s"] + 60
    for now in range(60, later + 60, 60): c.clock(now); b.put(now, {"server_rests": False}); told = c.night_words(now, {**s, k: None}, b)[k]; assert (told == s[k]) if now < later - 120 else True, now
    assert told is None, "a server that should be on and stays silent is missing"


def test_outside_power_that_goes_at_night_is_said():
    h = awake(H.House(**NIGHT)); h.shore = True; h.sun_w = lambda now: 1500.0; run(h, 600); assert not says(h, "outside power has failed"); h.shore = False; h.sun_w = lambda now: 0.0; run(h, 120); assert says(h, "outside power has failed in the night", "night switch"), words(h)
    h = awake(H.House(**NIGHT)); run(h, 600); assert not says(h, "outside power has failed"), "a night that began on battery lost nothing"


# 5. city water
def test_the_inlet_opens_with_a_hose_shuts_without_one_and_a_press_looks_again():
    h = H.House(**DAY); h.level["fresh"] = .33; seen = []; h.run(1800, 1, lambda x: seen.append(x.out["WTR"].get("fill", False))); assert any(seen) and sum(seen) <= C["leak"]["hose_blind_s"] + 5, "five minutes without water, by meter and level: no hose is on"
    h.shore_water = True; run(h, 600); assert not h.out["WTR"]["fill"]; press(h, "long"); run(h, 600); assert h.out["WTR"]["fill"] and h.level["fresh"] > .33
    h.run(4 * 3600, 5); assert h.level["fresh"] > .9 and not h.out["WTR"]["fill"] and not h.harm


def test_the_inlet_looks_again_by_itself_and_rests_for_a_night_on_battery():
    h = H.House(hour=9.0, t_out=15, soc=1.0); h.level["fresh"] = .33; run(h, 300); h.shore_water = True; run(h, C["leak"]["hose_again_s"] + 60); assert h.level["fresh"] > .33
    h = awake(H.House(**NIGHT)); h.level["fresh"] = .33; h.shore_water = True; run(h, 600); assert not h.out["WTR"]["fill"]; h.shore = True; h.sun_w = lambda now: 1500.0; run(h, 600); assert h.out["WTR"]["fill"]


# 6. what the separate reader found
SUN = lambda now: 1500.0
def post(h): h.shore = True; h.sun_w = SUN; return h
WELD = {"relay_hob": "stuck closed", "relay_hob_2": "stuck closed"}
def end(h): h.hob_latched = False; h.run(4, 2); h.hob_latched = True; return h


def test_a_drip_hides_no_lying_lamp_sensor():
    h = H.House(hour=8, t_out=15, soc=1.0).run(60); h.faults = {"uv_lamp": "dead", "uv_sensor": "stuck on", "tap": "drips"}; run(h, 900, 1); assert h.out["WTR"]["taps"] is False and says(h, "lit while the lamp rests") and not h.harm


def test_a_drip_that_stops_and_starts_is_said_and_ordinary_use_is_not():
    h = H.House(hour=8, t_out=15, soc=1.0).run(60); h.faults = {"tap": "drips"}; run(h, 5400, 1); assert says(h, "water is wanted without end"), words(h)
    h = H.House(hour=8, t_out=15, soc=1.0).run(60); seen = []
    def use(x): x.tap["kitchen"] = x.now % 900 < 60; x.level["waste"] = .2; seen.append(bool(says(x, "without end")))
    h.run(4 * 3600, 2, use); assert not any(seen)


@pytest.mark.parametrize("what", ("smoke", "batt_gas", "co", "help"))
def test_any_alarm_and_the_call_for_help_bring_server_and_dish_back(what):
    h = awake(H.House(**NIGHT)); run(h, 900); assert rests(h)
    if what == "help": h.btn["help"] = True
    else: setattr(h, what, True)
    run(h, 60); assert h.out["PWR"]["server"] and h.out["PWR"]["starlink"]; run(h, 3600); assert h.out["PWR"]["server"], words(h)


@pytest.mark.parametrize("end_of_rest", ("morning", "shore at two"))
def test_while_the_server_starts_its_last_forecast_counts(end_of_rest):
    h = awake(H.House(hour=23, t_out=14, t_room=20, soc=1.0)); h.forecast_low = 12.0; h.drain_full["rooms"] = True; bad = []; run(h, 3 * 3600)
    if end_of_rest != "morning": post(h)
    h.run(6 * 3600, 5, lambda x: bad.extend(a for a in words(x) if "COOLING LOST" in a or "no forecast" in a)); assert not bad and h.server_on, bad[:1]


@pytest.mark.parametrize("other", ({"frame_v": 50.0}, {"batt_gas": True}, {"smoke": True}))
def test_outside_power_lost_at_night_gives_no_errand_beside_another_alarm(other):
    h = post(awake(H.House(hour=23, t_out=5, soc=1.0))); h.forecast_low = 4.0; run(h, 600); [setattr(h, k, v) for k, v in other.items()]
    if "frame_v" not in other: h.shore = False; h.sun_w = lambda now: 0.0
    run(h, 300); assert not any("night switch" in a and ":" in a for a in words(h)) and not says(h, "outside power has failed"), words(h)


@pytest.mark.parametrize("other", ("cell", "fans", "wind"))
def test_a_live_hob_sends_nobody_to_a_breaker_while_people_leave(other):
    h = heat(H.House(hour=12, t_out=5, soc=1.0).run(60)); h.faults = dict(WELD); run(h, 60); end(h); run(h, 120); assert says(h, "Switch off its breaker now")
    if other == "cell": h.cell_over = 60.0
    if other == "fans": h.faults.update(tray_r1="dead", tray_g1="dead")
    if other == "wind": h.wind = 20.0
    run(h, 300); assert says(h, "THE HOB IS LIVE") and not says(h, "breaker") and any(L.SENDS_OUT.search(a) for a in words(h)), words(h)


@pytest.mark.parametrize("wire", (None, False))
def test_a_broken_current_contact_of_the_garden_unit_wakes_nobody_and_overheats_nothing(wire):
    h = awake(H.House(hour=22.5, t_out=13.0, t_room=20, soc=1.0)); h.forecast_low = 8.0; h.drain_full["rooms"] = True; h.faults = {"garden_unit_runs": wire}; hot = []; loud = []
    def dry(x): x.rh = .35; hot.append(x.t_room); loud.append(x.act["danger"] or bool(says(x, "stands, although")))
    run(h, 60); h.run(6 * 3600, 10, dry); h.drain_full["rooms"] = False; h.run(6 * 3600, 10, dry); assert not any(loud) and max(hot) < 24.2, (max(hot), words(h)); assert wire is False or says(h, "whether the garden unit runs is broken")


def test_a_broken_night_wire_is_said_and_leaves_the_server_on_by_day():
    h = awake(H.House(hour=9, t_out=15, soc=1.0, sun_w=SUN)); h.faults = {"night": None}; run(h, 1800); assert h.out["PWR"]["server"] and says(h, "night timer and the bed switch is broken"), words(h)


def test_the_rest_of_server_and_dish_is_told_without_a_chirp():
    h = awake(H.House(**NIGHT)); run(h, 600); assert says(h, "home server and dish rest until 7 h") and L.level(next(a for a in words(h) if "dish rest" in a)) == 1


@pytest.mark.parametrize("how", ("silent first", "restart"))
def test_a_batch_that_stood_is_kept_through_a_silent_contact_and_a_restart(how):
    h = H.House(hour=12, t_out=15, soc=1.0).run(2000, 5); h.faults = {"psu_a": "dead", **({"supply_a": None} if how == "silent first" else {"GDN": "unplugged"})}; run(h, 5, 1); h.faults = {"psu_a": "dead"}; run(h, 600); h.faults = {}; run(h, 2000); assert not h.act["doser"] and any("look at its batch" in a for a in h.bus.d["gdn_alarm"][0])


@pytest.mark.parametrize("why", ("gas", "supply"))
def test_a_dark_lamp_with_a_known_cause_is_no_failed_lamp(why):
    h = H.House(hour=8, t_out=15, soc=1.0).run(60); h.tap["kitchen"] = True
    if why == "gas": h.refr["rooms"] = True
    else: h.faults = {"psu_a": "dead"}
    run(h, 60, 1); h.tap["kitchen"] = False; h.refr["rooms"] = False; h.faults = {}; run(h, 2400); press(h); run(h, 60); assert not says(h, "ultraviolet light has failed"), words(h)


def test_a_failed_lamp_stays_failed_until_the_water_reset_and_then_gets_one_try():
    h = H.House(hour=8, t_out=15, soc=1.0).run(60); h.tap["kitchen"] = True; h.faults = {"uv_lamp": "dead"}; run(h, 60, 1); assert not h.act["water"]; h.faults = {}; run(h, 60, 1); assert not h.act["water"], "a flicker brings no water back"
    press(h, "water"); run(h, 30, 1); assert h.act["water"] and not says(h, "ultraviolet"); h.faults = {"uv_lamp": "dead"}; run(h, 60, 1); assert not h.act["water"]


def test_a_hob_with_both_contactors_welded_and_a_silent_wire_counts_as_live():
    h = heat(H.House(hour=12, t_out=5, soc=1.0).run(60)); h.faults = {**WELD, "hob_shared": None}; run(h, 60); end(h); h.btn["hood"] = True; run(h, 300); assert h.act["hob"] and says(h, "THE HOB IS LIVE") and h.act["danger"], words(h)


def test_a_blink_of_supply_a_gives_no_wrong_word_about_the_taps():
    h = H.House(hour=12, t_out=15, soc=1.0).run(2000, 5); h.faults = {"psu_a": "dead"}; h.run(5, 1); h.faults = {}; run(h, 300); assert says(h, "supply A is gone, or it was within the last half hour") and not says(h, "taps stay dry"), words(h)


@pytest.mark.parametrize("flow", (0.0, None))
def test_a_dead_meter_of_the_city_water_is_said_and_the_tank_still_fills(flow):
    h = post(H.House(hour=9, t_out=15, soc=1.0)); h.level["fresh"] = .3; h.shore_water = True; h.faults = {"flow_fill": flow}; seen = []
    def use(x): x.tap["kitchen"] = x.now % 3600 < 120; x.level["waste"] = x.level["grey"] = .2; seen.append(bool(says(x, "meter of the city water")))
    run(h, 10); h.run(6 * 3600, 2, use); assert h.level["fresh"] > .7 and any(seen) and not h.harm, words(h)


def test_a_level_that_stands_still_while_the_hose_fills_shuts_the_inlet_and_wakes_nobody():
    h = post(awake(H.House(hour=22, t_out=15, soc=1.0))); h.level["fresh"] = .5; h.shore_water = True; h.faults = {"lvl_fresh": .5}; loud = []
    run(h, 10); h.run(3 * 3600, 5, lambda x: loud.append(x.act["danger"])); assert not any(loud) and says(h, "level stood still") and not h.out["WTR"]["fill"] and h.level["fresh"] < .95, words(h)


def test_both_units_without_heat_are_both_named():
    h = awake(H.House(hour=22.6, t_out=12, t_room=20, soc={"a": .9, "b": .34})); h.rh = .4; h.forecast_low = 11.0; h.drain_full["rooms"] = True; run(h, 1800); assert says(h, "both climate units stand"), words(h)


# 7. what the second look found in the mends
def test_strict_saver_chosen_at_night_wakes_nobody():
    h = awake(H.House(hour=22, t_out=8, t_room=20, soc=.6)); h.forecast_low = 7.0; run(h, 1800); h.knob = "SAVER"; loud = []; h.run(3600, 5, lambda x: loud.append(x.act["danger"])); assert not any(loud), words(h)


@pytest.mark.parametrize("fill", ("blips", .2, 1.0))
def test_a_leaking_tank_shows_whatever_the_fill_meter_says(fill):
    h = awake(H.House(hour=9, t_out=15, soc=1.0)); h.level["fresh"] = .9; run(h, 60); h.leak = {"tank": 1.0}
    def meter(x): x.faults = {"flow_fill": (.2 if x.now % 60 < 5 else 0.0) if fill == "blips" else fill}
    h.run(1500, 5, meter); assert says(h, "DRINKING TANK"), words(h)


@pytest.mark.parametrize("t_room, cooks", ((20.0, False), (21.5, False), (20.0, True)))
def test_a_dead_garden_unit_is_found_in_the_evening(t_room, cooks):
    h = awake(H.House(hour=20, t_out=12, t_room=t_room, soc=1.0)); post(h); h.drain_full["rooms"] = True; h.faults = {"garden_unit": "dead", "gu_ok": True}
    if cooks: h.btn.update(hood=True, hob=True); h.win["desk"] = True; h.run(10, 2); h.btn.pop("hob")
    run(h, 1800); h.hob_latched = False; run(h, 10); h.hob_latched = True; run(h, 2.5 * 3600); assert says(h, "stands, although"), words(h)


def test_a_live_hob_names_its_breaker_while_most_people_stay():
    h = heat(H.House(hour=12, t_out=5, soc=1.0).run(60)); h.faults = dict(WELD); run(h, 60); end(h); h.faults["CLM"] = {"say": {"clm_alarm": ["COOLING LOST OR ROOMS OVER 28 C: children, older, ill or pregnant people and pets leave now. Everyone leaves if the cooling is not back in 30 minutes"]}}; run(h, 120); assert says(h, "COOLING LOST", "Switch off its breaker now"), words(h)


def test_after_a_mended_gas_fan_the_lamp_is_still_well():
    h = H.House(hour=9, t_out=15, soc=1.0).run(60); h.faults = {"tray_r1": "dead"}; run(h, 200); h.faults = {}; run(h, 60); h.tap["kitchen"] = True; run(h, 60, 1); h.tap["kitchen"] = False; run(h, 240); press(h); run(h, 200); assert not says(h, "ultraviolet") and h.act["water"], words(h)


def test_both_units_standing_is_one_advice():
    h = awake(H.House(hour=22.6, t_out=12, t_room=20, soc={"a": .9, "b": .34})); h.rh = .4; h.forecast_low = 11.0; h.drain_full["rooms"] = True; run(h, 1800); assert says(h, "both climate units stand") and not says(h, "a climate unit is out:"), words(h)


def test_a_slow_hose_with_a_broken_meter_fills_and_the_meter_is_said():
    h = post(H.House(hour=9, t_out=15, soc=1.0)); h.level["fresh"] = .4; h.shore_water = True; h.faults = {"flow_fill": None}; run(h, 10); real = L.TANKS["fresh"]
    def slow(x): x.level["fresh"] = min(x.level["fresh"], slow.last + 1.5 * 5 / 60 / real); slow.last = x.level["fresh"]
    slow.last = h.level["fresh"]; h.run(3 * 3600, 5, slow); assert h.level["fresh"] > .9 or h.out["WTR"]["fill"], h.level["fresh"]; assert says(h, "meter of the city water is broken")


def test_washing_up_in_short_bursts_is_no_drip():
    h = H.House(hour=9, t_out=15, soc=1.0).run(60); seen = []
    def wash(x): x.tap["kitchen"] = x.now % 60 < 10; x.level["waste"] = .2; seen.append(bool(says(x, "without end")))
    h.run(3600, 1, wash); assert not any(seen)


def test_the_water_reset_ends_the_word_about_a_level_that_stood_still():
    h = post(awake(H.House(hour=12, t_out=15, soc=1.0))); h.level["fresh"] = .5; h.shore_water = True; h.faults = {"lvl_fresh": .5}; run(h, 3 * 3600); assert says(h, "level stood still"); h.shore_water = False; h.faults = {}; press(h, "water"); run(h, 60); assert not says(h, "level stood still"), words(h)


def test_a_room_that_grew_warmer_during_the_try_brings_the_next_try_soon():
    h = post(awake(H.House(hour=20, t_out=12, t_room=20.0, soc=1.0))); h.drain_full["rooms"] = True; h.faults = {"garden_unit": "dead", "gu_ok": True}; h.rh = .4
    for _ in range(400):
        h.run(5, 5)
        if h.out["CLM"].get("gu_c") == C["climate"]["garden_try_c"]: break
    run(h, 300); h.t_room += .7; h.t_mass = h.t_room; run(h, 2.5 * 3600); assert says(h, "stands, although"), words(h)


# the third fresh reader's points
@pytest.mark.parametrize("blip", (True, False))
def test_a_blip_of_a_gas_fans_switch_leaves_the_lamp_watched(blip):
    h = H.House(hour=9, t_out=15, soc=1.0).run(60)
    if blip: h.faults = {"tray_r1": "dead"}; h.run(1); h.faults = {}; h.run(120)
    h.faults = {"uv_lamp": "dead"}; h.tap["kitchen"] = True; run(h, 120, 1); assert says(h, "ultraviolet light has failed"), words(h)


@pytest.mark.parametrize("text", ("NO FRESH AIR: everybody goes outside now, do not stop to air", "IT IS COLD AND NOTHING HEATS: drain the water and leave now", "SMOKE OUTSIDE: get ready, leave by the far door"))
def test_every_call_to_go_out_silences_the_errand_to_the_breaker(text): assert L.ALL_OUT.search(text)


def test_in_the_strict_saver_an_alarm_brings_the_dish_back():
    h = awake(H.House(hour=23, knob="SAVER", t_out=15, soc=1.0)); h.strict = True; run(h, 600); assert not h.out["PWR"]["starlink"]; h.smoke = True; run(h, 60); assert h.out["PWR"]["starlink"] and h.out["PWR"]["server"], words(h)


def test_a_slow_hose_with_a_meter_dead_at_zero_fills_and_the_meter_is_said():
    h = post(H.House(hour=9, t_out=15, soc=1.0)); h.level["fresh"] = .4; h.shore_water = True; h.faults = {"flow_fill": 0.0}; run(h, 10); real = L.TANKS["fresh"]
    def slow(x):
        if x.out["WTR"].get("fill"): x.level["fresh"] = min(1.0, slow.last + 1.2 * 5 / 60 / real)
        slow.last = x.level["fresh"]
    slow.last = h.level["fresh"]; h.run(3 * 3600, 5, slow); assert h.level["fresh"] > .6 and says(h, "meter of the city water shows nothing"), (h.level["fresh"], words(h))


@pytest.mark.parametrize("leak", (3.0, 5.0, 7.0, 0.0))
def test_a_leak_under_a_dry_floor_strip_is_said_early_while_the_hose_runs_and_a_sound_tank_is_left_alone(leak, monkeypatch):
    monkeypatch.setattr(H, "FILL_L_MIN", 8.0); h = post(H.House(hour=9, t_out=15, soc=1.0)); h.level["fresh"] = .3; h.shore_water = True; h.faults = {"hidden_leak": True}; run(h, 60)
    if leak: h.leak = {"tank": leak}
    said = lambda: says(h, "drinking tank was filled") or says(h, "DRINKING TANK")
    for _ in range(720):
        h.level["waste"] = h.level["grey"] = .2; h.tap["kitchen"] = not leak and h.now % 1800 < 60; run(h, 10)
        if said(): break
    assert bool(said()) is bool(leak) and h.lost <= 12, (h.lost, words(h))
