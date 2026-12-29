# SPDX-License-Identifier: GPL-3.0-or-later
"""The control program's seventh round: the seen button by its press, the warmed trays and the dirty tanks' mats, nobody aboard at 3 C, the garden unit's evening trial, starts one after the other, controllers that restart, words that cannot be true. All results SIMULATED."""
import sys
import pytest
from test_controls_ready import H, L, C, R, missing, press, says, words

sys.path.insert(0, str(L.ROOT / "software/server"))
SUN = lambda now: 1500.0
def post(h): h.shore = True; h.sun_w = SUN; h.obey = False; return h
def run(h, s, dt=10): return h.run(s, dt)
def count(h, *w): return sum(any(x in a for x in w) for a in words(h))


# 1. a press ends a waking, a jammed button ends nothing
def cold_night(): return H.House(t_out=-9, hour=6.5, soc=1.0)
@pytest.mark.parametrize("jammed", (True, False))
def test_only_a_press_ends_the_cold_waking_by_day(jammed):
    h = post(cold_night()); h.btn["seen"] = jammed; run(h, 1200); assert says(h, "TOO COLD OUTSIDE"); run(h, 1800); assert h.now / 3600 > 7 and says(h, "TOO COLD OUTSIDE") and h.act["danger"], words(h)
    h.btn["seen"] = False; run(h, 20); press(h, "seen"); run(h, 120); assert not says(h, "TOO COLD OUTSIDE"), words(h)


@pytest.mark.parametrize("jammed", (True, False))
def test_only_a_press_ends_the_battery_waking_by_day(jammed):
    h = H.House(t_out=4, hour=6.7, soc=.34); h.obey = False; h.btn["seen"] = jammed; run(h, 600); assert says(h, "HEAT WILL NOT LAST"); run(h, 1500); assert h.now / 3600 > 7 and says(h, "HEAT WILL NOT LAST"), words(h)
    h.btn["seen"] = False; run(h, 20); press(h, "seen"); run(h, 60); assert not says(h, "HEAT WILL NOT LAST", "BATTERY NEARLY EMPTY")


# 2. the warmed trays
def frost(**k): return post(H.House(**{**dict(t_out=-3, hour=9.0, soc=1.0), **k}))


def test_warm_trays_say_nothing_through_a_frosty_day_and_night():
    h = frost(); run(h, 60); seen = []; h.run(24 * 3600, 30, lambda x: seen.append(count(x, "REAR STEPS", "water stands in"))); assert not any(seen) and h.trays_warm["low"]


@pytest.mark.parametrize("cable, name", (("cable_low", "lower"), ("cable_up", "upper")))
def test_a_dead_cable_is_said_long_before_water_falls_and_the_units_heat_on(cable, name):
    h = frost(); run(h, 2 * 3600); h.faults = {cable: "dead"}; at = []; h.run(6 * 3600, 30, lambda x: at.append(x.now) if says(x, "ICE CAN FORM AT THE REAR STEPS") else None)
    assert at and at[0] - h.start <= 2 * 3600 + 3960, "within an hour or so, the earliest fall is after 2.9"; assert any(f"the {name} warm tray" in a for a in words(h)) and h.act["buzzer"] and not h.act["siren"]; assert h.hp == "heat" or h.g_heats or h.t_room > 18
    h.faults = {}; run(h, 2400); assert not says(h, "REAR STEPS")


@pytest.mark.parametrize("wire", (None, False))
def test_a_broken_wire_counts_as_a_cold_tray(wire):
    h = frost(); h.faults = {"tray_low": wire}; run(h, 2400); assert not says(h, "REAR STEPS"), "it may still be warming up"; run(h, 600); assert says(h, "ICE CAN FORM AT THE REAR STEPS")


def test_a_tray_that_rests_beside_its_unit_is_silent():
    h = frost(); h.faults = {"garden_unit": "dead"}; run(h, 4 * 3600); assert not h.trays_warm["up"] and not says(h, "REAR STEPS"), words(h)


def test_trays_that_rest_for_the_hob_are_silent():
    h = frost(hour=11.0); run(h, 3600); h.btn.update(hood=True, hob=True); h.win["desk"] = True; h.run(10, 2); h.btn.pop("hob"); assert h.act["hob"]; bad = []; h.run(2400, 10, lambda x: bad.append(count(x, "REAR STEPS"))); assert not any(bad)
    h.hob_latched = False; h.run(3600, 10, lambda x: bad.append(count(x, "REAR STEPS"))); assert not any(bad), "20 minutes of pause, then 45 to warm up"


def test_in_mild_weather_an_open_tray_contact_means_water():
    h = post(H.House(t_out=14, hour=10, soc=1.0)); h.faults = {"tray_low": False}; run(h, 3600); assert says(h, "water stands in the lower warm tray") and not says(h, "REAR STEPS")


def test_nobody_is_told_about_the_steps_in_an_empty_house():
    h = post(H.House(t_out=-3, hour=9, knob="AWAY", people=0)); h.faults = {"cable_low": "dead"}; run(h, 4 * 3600); assert not says(h, "REAR STEPS") and not says(h, "NOBODY STAYS ABOARD")


@pytest.mark.parametrize("tank, name", (("waste", "rear"), ("grey", "front")))
def test_the_dirty_tanks_mats_are_watched(tank, name):
    h = frost(); run(h, 3 * 3600); assert not says(h, "warming mat", "DIRTY TANK"); h.faults = {"mat_b": "dead"}; run(h, 40 * 3600, 60); assert says(h, f"the first warming mat of the {name} dirty tank is dead") and not says(h, "ABOUT TO FREEZE")
    h.faults = {"mat_b": "dead", "mat_a": "dead"}; run(h, 30 * 3600, 60); assert says(h, f"THE {name.upper()} DIRTY TANK IS ABOUT TO FREEZE") and h.act["buzzer"]
    h.faults = {f"t_{tank}": None}; run(h, 200); assert says(h, f"the thermometer of the {name} dirty tank is silent")


# 3. nobody aboard at 3 C or colder
@pytest.mark.parametrize("out, low, said", ((3, 8, True), (8, 3, True), (3.2, 3.2, False), (8, 4, False), (-10, 20, True), (None, 2, True), (8, None, False)))
def test_nobody_stays_aboard_at_three_degrees(out, low, said):
    h = post(H.House(t_out=8 if out is None else out, hour=12)); h.forecast_low = low; h.faults = {"t_out": None} if out is None else {}; run(h, 300); assert bool(says(h, "NOBODY STAYS ABOARD")) == said, words(h)
    if said: assert h.act["buzzer"] and not h.act["danger"]; h.now = 18 * 3600.0; run(h, 60); assert says(h, "3 C or colder before the warm trays are tested")


def test_the_word_of_three_degrees_does_not_flicker_and_ends_with_the_cold_test(monkeypatch):
    out = [3.0]; h = post(H.House(t_out=lambda now: out[0], hour=12)); run(h, 60); assert says(h, "NOBODY STAYS"); out[0] = 3.8; run(h, 60); assert says(h, "NOBODY STAYS"); out[0] = 4.2; run(h, 60); assert not says(h, "NOBODY STAYS"); out[0] = 3.8; run(h, 60); assert not says(h, "NOBODY STAYS")
    monkeypatch.setitem(L.CFG["trays"], "cold_tested", True); out[0] = 0.0; run(h, 60); assert not says(h, "NOBODY STAYS")


def test_beside_a_live_frame_nobody_is_sent_to_pack():
    h = frost(); h.frame_v = 230.0; run(h, 200); assert says(h, "THE FRAME IS LIVE") and not says(h, "NOBODY STAYS ABOARD"), words(h)


@pytest.mark.parametrize("what", ({"smoke": True}, {"batt_gas": True}))
def test_in_an_alarm_nobody_grits_steps_or_packs(what):
    h = frost(); h.faults = {"cable_low": "dead"}; run(h, 2 * 3600 + 600); assert says(h, "keep off them", "pack today")
    for k, v in what.items(): setattr(h, k, v)
    h.run(10); assert not says(h, "grit") and not says(h, "pack today"), words(h)


def test_program_and_home_server_hold_the_same_switch():
    import may_we as W
    assert (W.TRAY_C, W.TRAY_TESTED) == (C["trays"]["stay_c"], C["trays"]["cold_tested"]) == (3, False)


# 4. the garden unit's evening trial, and starts one after the other
def evening(**k): h = post(H.House(**{**dict(t_out=12, hour=18.0, t_room=20, soc=1.0), **k})); h.forecast_low = 9.0; h.faults = {"rh_garden": .4}; return h


def test_a_well_garden_unit_runs_once_in_the_evening_and_nothing_is_said():
    h = evening(); run(h, 60); ran = []; h.run(6 * 3600, 10, lambda x: ran.append((x.now / 3600, x.g_runs, count(x, "garden unit")))); on = [t for t, g, _ in ran if g]; assert on and 19 <= on[0] < 19.2 and on[-1] < 19.6, on[:1] + on[-1:]; assert not any(n for *_, n in ran) and not h.harm and h.out["CLM"]["gu_c"] == C["climate"]["garden_unit_c"]


def test_a_dead_garden_unit_behind_a_good_wire_is_known_before_bedtime():
    h = evening(); h.faults.update(garden_unit="dead", gu_ok=True); run(h, 3000); assert not says(h, "stands, although"); run(h, 1800); assert h.now / 3600 < 19.5 and says(h, "the garden unit was asked for heat and stands", "a climate unit is out"), words(h)


@pytest.mark.parametrize("why", ({"knob": "AWAY", "people": 0}, {"t_out": 30, "t_room": 26}))
def test_no_trial_in_an_empty_house_or_in_the_heat(why):
    h = evening(**why); run(h, 20); asked = []; h.run(3 * 3600, 10, lambda x: asked.append(x.out["CLM"]["gu_c"])); assert C["climate"]["garden_try_c"] not in asked


def test_a_coil_that_stays_warm_while_the_unit_should_dry_is_said():
    h = post(H.House(hour=12, t_out=15, t_room=22, soc=1.0)); h.rh = .62; h.faults = {"garden_unit_cools": False, "rh_room": .62, "rh_garden": .9}; run(h, 3600); assert h.g_cools and says(h, "its coil stays warm"), words(h)


def test_after_a_blackout_the_big_machines_start_one_after_the_other():
    h = H.House(hour=12, soc=1.0, t_out=15).run(900, 5); h.obey = False; h.cut = True; h.tap["kitchen"] = True; h.t_hot = 40.0; h.on = {"a": False, "b": False}; run(h, 600); h.t_hot = 40.0; h.now = h.now - h.now % C["garden"]["flood_every_s"] + C["garden"]["flood_every_s"]; h.on = {"a": True, "b": True}; first = {}; t0 = h.now
    def note(x):
        for k, on in (("pump", x.out["WTR"].get("pump")), ("garden", x.out["GDN"].get("flood")), ("heater", x.out["PWR"].get("hot_water"))):
            if on and x.now - t0 > 2: first.setdefault(k, x.now - t0)
    h.run(120, 1, note); w = C["power"]["starts_s"]; assert [round(first[k]) in (w[k], w[k] + 1, w[k] + 2) for k in w] == [True] * 3, first


def test_a_controller_that_restarts_without_a_blackout_gives_water_at_once():
    h = H.House(hour=12, soc=1.0, t_out=15).run(2000, 5); h.ctl["WTR"] = L.Water(h.nvm["WTR"]); h.run(2); assert h.out["WTR"]["pump"]


def test_the_dosing_machine_starts_no_batch_while_the_flush_pump_runs():
    h = H.House(hour=12, soc=1.0, t_out=15).run(2000, 5); assert h.out["GDN"]["feed_permit"]; h.tap["toilet"] = True; h.run(20); assert not h.out["GDN"]["feed_permit"] and h.out["GDN"]["doser"]; h.tap["toilet"] = False; h.run(20); assert h.out["GDN"]["feed_permit"]


# 5. the hob's two requests
def test_a_stuck_start_contact_is_said():
    h = post(H.House(hour=12, t_out=15, soc=1.0)); h.faults = {"start_contact_1": "stuck in"}; run(h, 60); assert says(h, "a START contact of the hob is stuck") and h.hp == "off"


def test_a_hob_that_is_held_back_says_press_end():
    h = post(H.House(hour=12, t_out=15, soc=1.0)); h.faults = {"contactor_garden": "stuck in"}; h.btn.update(hood=True, hob=True); h.win["desk"] = True; h.run(10, 2); h.btn.pop("hob"); run(h, 120); assert not h.act["hob"] and says(h, "the hob was asked for and stays off"); h.hob_latched = False; run(h, 30); assert not says(h, "press END")


def test_cooking_as_usual_says_nothing_about_requests():
    h = post(H.House(hour=12, t_out=15, soc=1.0)); h.btn.update(hood=True, hob=True); h.win["desk"] = True; h.run(10, 2); h.btn.pop("hob"); run(h, 300); assert h.act["hob"] and not count(h, "press END")


# 6. controllers that restart, words that cannot be true
@pytest.mark.parametrize("name", ("PWR", "WTR", "CLM", "GDN", "TRV", "PNL"))
@pytest.mark.parametrize("every", (18, 420))
def test_a_controller_that_restarts_again_and_again_is_named(name, every):
    h = H.House(hour=12, t_out=15, soc=1.0); h.faults = {name: ("reboots", every - 3, 3)}; h.run(max(200, 5 * every), 1); assert says(h, f"controller {name} starts again and again") and h.act["buzzer"], words(h)
    if name in ("CLM", "PWR"): assert h.act["text"], "people who are out hear of it"
    h.faults = {}; run(h, 3900); assert not says(h, "again and again")


def test_one_blackout_names_no_controller():
    h = H.House(hour=12, t_out=15, soc=1.0).run(60); h.cut = True; h.on = {"a": False, "b": False}; run(h, 60); h.on = {"a": True, "b": True}; run(h, 60); assert not says(h, "again and again")


@pytest.mark.parametrize("word", (None, 0.0))
def test_a_missing_or_zero_forecast_of_wind_is_said_by_day(word):
    h = H.House(hour=10, t_out=15, soc=1.0).run(300); h.forecast_wind = None; h.faults = {"forecast_gust": word}; run(h, 1300); assert says(h, "no forecast of wind and cold arrives") and h.act["buzzer"]; h.now = 17 * 3600.0; run(h, 60); assert says(h, "no forecast")


def test_a_night_on_battery_with_a_resting_server_asks_for_no_forecast():
    h = H.House(hour=21, t_out=15, soc=1.0); h.obey = False; h.forecast_wind = None; run(h, 60); bad = []; h.run(11 * 3600, 20, lambda x: bad.append(count(x, "no forecast of wind"))); assert not any(bad)


def test_a_level_that_stands_still_while_water_is_drawn_is_said():
    h = H.House(hour=12, t_out=15, soc=1.0).run(60); h.faults = {"lvl_fresh": "stuck"}; h.tap["kitchen"] = True; run(h, 240, 1); h.tap["kitchen"] = False; run(h, 120, 1); h.tap["kitchen"] = True; run(h, 240, 1); assert says(h, "its level stands still"), words(h)
    h = H.House(hour=12, t_out=15, soc=1.0).run(60)
    for _ in range(4): h.tap["kitchen"] = True; run(h, 240, 1); h.tap["kitchen"] = False; run(h, 120, 1)
    assert not says(h, "its level stands still"), words(h)


@pytest.mark.parametrize("wire, value, dark", (("truck_payload_kg", 9000.0, True), ("truck_people_kg", 0.0, True), ("truck_people_kg", 150.0, False)))
def test_numbers_that_cannot_be_true_keep_ready_dark(wire, value, dark):
    h = R.trip(); h.run(30); assert h.act["ready"]; h.faults = {wire: value}; h.run(5); assert h.act["ready"] != dark


@pytest.mark.parametrize("wind, dark", ((8.0, False), (9.2, True)))
def test_a_wind_meter_may_read_low(wind, dark):
    h = R.trip(); h.run(30); h.wind = wind; h.forecast_wind = h.trip_gust = wind; h.run(5); assert h.act["ready"] != dark


# 7. what the first fresh reader found
@pytest.mark.parametrize("what", ({"frame_v": 230.0}, {"wind": 20.0}, {"forecast_gust": 16.0}))
def test_no_errand_outdoors_beside_a_live_frame_or_a_call_to_leave(what):
    h = frost(); h.faults = {"cable_low": "dead", "t_waste": 1.0}; run(h, 7200); assert says(h, "keep off them", "empty it now")
    for k, v in what.items(): setattr(h, k, v)
    run(h, 300); assert not count(h, "keep off them", "empty it now", "pack today") and says(h, "ICE CAN FORM AT THE REAR STEPS"), words(h)


@pytest.mark.parametrize("every", (3000, 3600))
def test_cooking_every_hour_hides_no_dead_cable_and_blames_no_warm_tray(every):
    for faults in ({"cable_low": "dead", "cable_up": "dead"}, *([{}] if every == 3600 else [])):      # with 20 minutes of power in every 50 a sound tray stays cold as well, and the word is true
        h = frost(t_out=-8); h.faults = dict(faults); h.win["desk"] = True; h.btn["hood"] = True; bad = []
        def cook(x):
            t = (x.now - x.start) % every; x.btn["hob"] = t < 20; x.hob_latched = not 600 <= t < 620; "alarms" in x.bus.d and bad.append(count(x, "REAR STEPS"))
        h.run(6 * 3600, 10, cook); assert bool(bad[-1]) == bool(faults) and not any("tray" in k for k in h.harm), h.harm


def test_a_broken_hob_wire_leaves_the_lower_tray_watched_and_says_what_rests():
    h = frost(t_out=-10); h.faults = {"hob_on": None, "cable_low": "dead"}; run(h, 2 * 3600); assert says(h, "lower warm tray", "the garden unit rests, because a broken wire hides")


def test_a_silent_server_does_not_end_the_word_of_three_degrees_before_morning():
    h = post(H.House(t_out=6, hour=16)); h.forecast_low = -6; run(h, 60); h.faults = {"forecast_low": None}; seen = []; h.run(16 * 3600, 30, lambda x: seen.append(count(x, "NOBODY STAYS"))); assert all(seen[2:]); run(h, 3 * 3600); assert not says(h, "NOBODY STAYS")


def test_a_silent_outdoor_thermometer_is_said():
    h = post(H.House(t_out=-10, hour=12)); run(h, 10); h.forecast_low = None; h.faults = {"t_out": None}; run(h, 300); assert says(h, "the outdoor thermometer is silent"), words(h)


@pytest.mark.parametrize("t", (None, 1.0))
def test_a_cold_or_silent_dirty_tank_keeps_no_house_from_leaving(t):
    h = R.trip(t_out=-5); h.faults = {"t_waste": t}; h.run(200); assert h.act["ready"], (missing(h), words(h))


def test_an_emptied_dirty_tank_is_asked_for_a_look_and_no_emptying():
    h = frost(); h.faults = {"t_waste": 1.0}; run(h, 60); assert says(h, "empty it now"); h.level["waste"] = 0.0; run(h, 60); assert says(h, "reads empty") and not says(h, "empty it now")


def test_people_who_are_out_hear_of_a_freezing_dirty_tank():
    h = post(H.House(t_out=-8, hour=9, knob="AWAY", people=0)); h.faults = {"t_grey": 1.0}; run(h, 100); assert h.act["warn"]


def test_the_word_about_the_stuck_hob_relay_stays_whole_in_an_alarm():
    h = H.House(**dict(hour=12.0, t_out=15)).run(30); h.faults = {"relay_khd": "stuck in"}; h.refr["garden"] = True; h.run(120, 2); assert says(h, "press END at the hob before anybody resets"), words(h)


@pytest.mark.parametrize("room", (23.5, 25))
def test_the_trial_takes_place_in_a_warm_room(room):
    h = evening(t_room=room); h.faults.update(garden_unit="dead", gu_ok=True); run(h, 2 * 3600); assert says(h, "the garden unit was asked for heat and stands"), (h.t_room, words(h))


def test_an_evening_without_a_trial_is_said_when_the_hob_is_hot_all_evening():
    h = evening(hour=18.9); h.obey = False; h.faults.update(garden_unit="dead", gu_ok=True, hob_on=True, hob_shared=True); run(h, 3.3 * 3600, 20); assert says(h, "could not be tried this evening"), words(h)


@pytest.mark.parametrize("why", ({"knob": "AWAY", "people": 0, "t_room": 13}, {"t_out": 27, "t_room": 22}))
def test_the_trial_waits_for_people_and_a_cool_season(why):
    h = evening(**why); run(h, 20); asked = []; h.run(1.5 * 3600, 10, lambda x: asked.append(x.out["CLM"]["gu_c"])); assert C["climate"]["garden_try_c"] not in asked


def test_a_dead_mat_is_found_beside_a_controller_that_restarts():
    h = frost(); h.t_dirty["waste"] = 3.5; h.faults = {"t_waste": 3.5}
    for _ in range(4): run(h, 1260); h.ctl["WTR"] = L.Water(h.nvm["WTR"])
    run(h, 60); assert says(h, "the first warming mat of the rear dirty tank")


def test_restarts_beside_a_dead_supply_take_no_water():
    h = H.House(hour=12, soc=1.0, t_out=15).run(2000, 5); h.faults = {"psu_a": "dead"}; run(h, 60); on = []
    for _ in range(20): h.ctl["WTR"] = L.Water(h.nvm["WTR"]); h.run(20, 1, lambda x: on.append(x.out["WTR"]["pump"]))
    assert sum(on) > .85 * len(on)


def test_power_cuts_are_named_as_one_thing_and_old_starts_are_forgotten():
    h = H.House(hour=12, t_out=15, soc=1.0).run(60); h.obey = False; h.cut = True
    for _ in range(4): h.on = {"a": False, "b": False}; run(h, 60); h.on = {"a": True, "b": True}; run(h, 300)
    assert says(h, "the power has gone several times") and not says(h, "again and again")
    h = H.House(hour=8, t_out=15, soc=1.0).run(60)
    for _ in range(5): h.ctl["CLM"] = L.Climate(h.nvm["CLM"]); run(h, 2400)
    assert not says(h, "again and again")


@pytest.mark.parametrize("wire", (None, True))
def test_a_dead_or_jammed_seen_button_is_said(wire):
    h = H.House(hour=12, t_out=15).run(60); h.faults = {"btn_seen": wire}; run(h, 400); assert sum("button for seen warnings is jammed" in a for a in words(h)) == 1


def test_a_tank_that_is_filled_while_water_is_drawn_is_no_stuck_sensor():
    h = H.House(hour=12, t_out=15, soc=1.0); h.level["fresh"] = .5; h.shore_water = True; h.run(60); h.tap["kitchen"] = True; h.run(420); assert not says(h, "its level stands still")


def test_a_dead_unit_that_was_asked_to_dry_is_no_warm_coil():
    h = post(H.House(hour=12, t_out=15, t_room=22, soc=1.0)); h.faults = {"garden_unit": "dead", "gu_ok": True, "rh_room": .62, "rh_garden": .9}; run(h, 3600); assert not says(h, "its coil stays warm")


# 8. what the second fresh reader found in those mends
def test_a_garden_unit_that_rests_for_a_broken_hob_wire_counts_as_out():
    h = post(H.House(t_out=-3, hour=23, soc=1.0)); run(h, 60); assert not h.act["danger"]; h.faults = {"hob_on": None}; run(h, 300); assert says(h, "TOO COLD OUTSIDE FOR WHAT STILL WORKS") and h.act["danger"], words(h)


def test_with_both_units_out_nobody_is_told_to_count_on_one():
    h = post(H.House(t_out=8, hour=20, soc=1.0)); h.faults = {"hob_on": None, "heatpump": "dead"}; run(h, 1200); assert says(h, "both climate units are out", "count on no climate unit") and not says(h, "count on the rooms unit"), words(h)


@pytest.mark.parametrize("wire", (None, True))
def test_a_dead_seen_button_chirps_no_night_and_holds_no_house_back(wire):
    h = post(H.House(t_out=15, hour=23, soc=1.0)); h.faults = {"btn_seen": wire}; run(h, 400); on = []; h.run(3 * 3600, 20, lambda x: on.append(x.act["buzzer"])); assert says(h, "button for seen warnings") and not any(on), words(h)
    h = R.trip(); h.faults = {"btn_seen": wire}; h.run(400); assert h.act["ready"], missing(h)


@pytest.mark.parametrize("between", (60, 300))
def test_after_a_second_cut_the_machines_start_one_after_the_other_as_well(between):
    h = H.House(hour=12, soc=1.0, t_out=15).run(900, 5); h.obey = False; h.cut = True; h.tap["kitchen"] = True
    for _ in range(2): h.on = {"a": False, "b": False}; run(h, 120); h.on = {"a": True, "b": True}; h.t_hot = 40.0; t0 = h.now; first = {}; h.run(between, 1, lambda x: [first.setdefault(k, x.now - t0) for k, on in (("pump", x.out["WTR"].get("pump")), ("heater", x.out["PWR"].get("hot_water"))) if on and x.now - t0 > 1])
    w = C["power"]["starts_s"]; assert all(w[k] <= first[k] <= w[k] + 3 for k in first) and "pump" in first, first


@pytest.mark.parametrize("what", ({"frame_v": 230.0}, {"wind": 20.0}))
def test_the_home_servers_screens_hold_the_same_errands_back(what):
    import todo as T
    h = frost(); h.faults = {"cable_low": "dead", "t_waste": 1.0}; run(h, 7200); do = lambda: " ".join(x["do"] for x in T.todo({"alarms": words(h), "emergency": []}, most=99)); assert "Keep off the rear steps" in do() and "empty this tank" in do()
    for k, v in what.items(): setattr(h, k, v)
    run(h, 300); assert not any(w in do() for w in ("grit them", "mpty this tank", "Pack today", "pack today")) and "This waits" in do(), do()


def test_power_cuts_and_a_dead_thermometer_send_nobody_out_beside_a_live_frame():
    h = post(H.House(hour=12, t_out=2, soc=1.0)).run(60); h.cut = True
    for _ in range(4): h.on = {"a": False, "b": False}; run(h, 60); h.on = {"a": True, "b": True}; run(h, 120)
    press(h); h.faults = {"t_out": None, "pipe_t": 1.0}; run(h, 100); assert says(h, "look at plug", "read another one", "Drain only"); h.frame_v = 230.0; run(h, 100); assert says(h, "THE FRAME IS LIVE") and not count(h, "look at plug", "read another", "nobody stays aboard", "Drain only"), words(h)


@pytest.mark.parametrize("knob, soc", (("SAVER", .6), ("HOME", .5), ("HOME", .42)))
def test_a_garden_unit_that_rests_for_the_battery_is_no_missed_trial(knob, soc):
    h = H.House(hour=17, t_out=9, soc=soc, knob=knob); h.obey = False; h.forecast_low = 7.0; bad = []; run(h, 60); h.run(6 * 3600, 20, lambda x: bad.append(count(x, "could not be tried"))); assert not any(bad)


def test_a_loose_tray_contact_ends_no_count():
    h = frost(t_out=-15); h.faults = {"cable_low": "dead"}; said = []
    def loose(x): x.faults.pop("tray_low", None) if (x.now - x.start) % 2400 >= 10 else x.faults.update(tray_low=True); said.append(count(x, "REAR STEPS"))
    run(h, 60); h.run(4 * 3600, 10, loose); assert said[-1] and sum(said) > .5 * len(said)


def test_an_emptied_tank_holds_no_message_open():
    h = post(H.House(t_out=-8, hour=9, knob="AWAY", people=0)); h.faults = {"t_grey": 1.0}; h.level["grey"] = 0.0; run(h, 100); assert says(h, "reads empty") and not h.act["warn"]


def test_people_who_leave_for_the_cold_are_told_about_the_steps():
    h = frost(t_out=-9, hour=23.5); h.faults = {"cable_low": "dead", "cable_up": "dead"}; run(h, 2 * 3600); assert says(h, "WAKE UP and leave") and any("ICE CAN FORM" in a and "keep off the rear steps" in a for a in words(h)), words(h)


def test_after_the_road_mats_and_trays_get_their_time():
    h = R.trip(t_out=-8); h.faults = {"tray_low": False, "tray_up": False}; run(h, 7200); h.stow(False); h.knob = "HOME"; h.people = 2; h.obey = False; h.shore = True; h.sun_w = SUN; h.t_dirty = {"waste": 2.5, "grey": 2.5}; h.faults = {}; bad = []; run(h, 30); h.run(3 * 3600, 20, lambda x: bad.append(count(x, "warming mat", "REAR STEPS"))); assert not any(bad), words(h)


def test_with_a_silent_server_a_cold_tray_still_means_ice():
    h = post(H.House(t_out=6, hour=16, soc=1.0)); h.forecast_low = -6; run(h, 60); h.faults = {"forecast_low": None, "tray_low": False}; run(h, 3600); assert says(h, "ICE CAN FORM") and not says(h, "water stands"), words(h)


# 9. what the third fresh reader found
def screens(h, em=()):
    import todo as T
    return T.todo({"alarms": words(h), "emergency": list(em)}, most=99)


def test_the_screens_know_every_call_to_leave_that_the_panel_knows():
    import todo as T
    assert T.ALL_OUT.pattern == L.ALL_OUT.pattern + "|(?-i:STRONG WIND|LEAVE NOW)"
    assert T.ALL_OUT.search("SMOKE OUTSIDE: get ready, leave") and not T.ALL_OUT.search("wind sensor broken: nobody is woken by strong wind")


def test_smoke_outside_sends_nobody_to_the_tank_on_the_screens():
    h = frost(); h.faults = {"cable_low": "dead", "t_waste": 1.0}; run(h, 7200); import todo as T; do = " ".join(x["do"] for x in T.todo({"alarms": words(h) + ["SMOKE OUTSIDE: get ready, leave when the way is clear"]}, most=99)); assert "grit" not in do and "Empty this" not in do and "Pack today" not in do and "Keep off the rear steps" in do, do


@pytest.mark.parametrize("tray", ("cable_low", "cable_up"))
def test_who_leaves_in_smoke_reads_about_the_ice(tray):
    h = frost(t_out=-4); h.faults = {tray: "dead"}; run(h, 7200); assert says(h, "ICE CAN FORM"); h.smoke = True; run(h, 100); assert "smoke" in h.bus.d["emergency"][0] and any("ICE CAN FORM" in a and "keep off the rear steps" in a for a in words(h)), words(h)


def test_the_screens_name_no_dead_unit():
    h = post(H.House(t_out=8, hour=20, soc=1.0)); h.faults = {"hob_on": None, "heatpump": "dead"}; run(h, 1200); assert "ooms unit alone" not in " ".join(x["do"] for x in screens(h))


def test_beside_a_live_frame_nobody_looks_at_a_tank_or_plugs_in():
    h = post(H.House(t_out=-8, hour=12, soc=1.0)); h.faults = {"t_grey": 1.0}; h.level["grey"] = 0.0; run(h, 100); assert says(h, "look once"); h.frame_v = 230.0; run(h, 100); do = " ".join(x["do"] for x in screens(h)); assert not says(h, "look once") and "Look once" not in do
    import todo as T
    a = "NOT ENOUGH POWER TO COOL until evening"; assert "Plug in" in T.todo({"alarms": [a]})[0]["do"] and not any("Plug in" in x["do"] for x in T.todo({"alarms": [a, "THE FRAME IS LIVE: stay inside"]}, most=99))


@pytest.mark.parametrize("late", (0, 5, 15))
def test_a_machine_whose_turn_comes_later_still_waits_after_a_blackout(late):
    h = H.House(hour=12, soc=1.0, t_out=15).run(900, 5); h.obey = False; h.cut = True; h.tap["kitchen"] = True; h.on = {"a": False, "b": False}; run(h, 600); h.on = {"a": True, "b": True}; t0 = h.now; h.faults = {"lvl_fresh": 0.0}; run(h, late) if late else None; h.faults = {}; first = []
    h.run(60, 1, lambda x: first.append(x.now - t0) if x.out["WTR"].get("pump") and x.now - t0 > 1 else None); w = C["power"]["starts_s"]["pump"]; assert first and w <= first[0] <= w + 15, first[:3]


def test_a_flickering_contact_at_a_warm_tray_is_no_ice():
    h = frost(t_out=-5); bad = []
    def flicker(x): x.faults.update(tray_low=False) if (x.now - x.start) % 240 < 10 else x.faults.pop("tray_low", None); bad.append(count(x, "REAR STEPS"))
    run(h, 60); h.run(22 * 3600, 10, flicker); assert not any(bad)


# 10. after the cold test: in strong wind the trays hold less frost than the units
@pytest.mark.parametrize("wind, told, wakes", ((2.0, 4.0, False), (6.0, 4.0, True), (2.0, 7.0, True), (2.0, None, True), (None, 4.0, True)))
def test_in_strong_wind_the_sleeping_line_is_the_trays_line(wind, told, wakes, monkeypatch):
    monkeypatch.setitem(L.CFG["trays"], "cold_tested", True); assert C["climate"]["sleep_low_c"]["shore2"] < -4 < C["trays"]["wind_c"]
    h = post(H.House(t_out=-4, hour=23, soc=1.0)); h.forecast_gust = told; h.wind = wind or 2.0; h.faults = {"wind": None} if wind is None else {}; run(h, 600); assert says(h, "TOO COLD OUTSIDE FOR") == (wakes and None not in (wind, told)), "a short silence wakes nobody"; run(h, 900); assert says(h, "TOO COLD OUTSIDE FOR WHAT STILL WORKS") == wakes, words(h)


def test_a_gust_counts_for_an_hour_and_the_server_knows_the_same_line():
    import may_we as W
    h = post(H.House(t_out=-4, hour=22, soc=1.0)); h.forecast_gust = 4.0; h.wind = 6.0; run(h, 300); h.wind = 2.0; run(h, 1800); assert says(h, "TOO COLD OUTSIDE"); run(h, 2400); assert not says(h, "TOO COLD OUTSIDE"), words(h)
    assert W.TRAY_WIND_C == C["trays"]["wind_c"] + C["climate"]["forecast_error_k"] and abs(W.TRAY_WIND_MPH * .44704 - C["trays"]["wind_m_s"]) < .05


# 11. what the fourth fresh reader found
def test_a_typed_strong_forecast_and_a_set_clock_count_for_the_line(monkeypatch):
    monkeypatch.setitem(L.CFG["trays"], "cold_tested", True); h = post(H.House(t_out=-4, hour=3, soc=1.0)); h.forecast_gust = 4.0; run(h, 300); assert not says(h, "TOO COLD OUTSIDE"); h.faults = {"forecast_wind": 7.0, "forecast_wind_age_h": 1.0}; run(h, 100); assert says(h, "TOO COLD OUTSIDE"), words(h)
    h.faults = {}; run(h, 100); h.wind = 6.0; run(h, 100); h.wind = 2.0; h.now -= 9000; run(h, 1200); assert says(h, "TOO COLD OUTSIDE"), words(h)


def test_a_chattering_contact_hides_no_dead_cable_and_a_mended_tray_is_soon_good():
    h = frost(t_out=-5); h.faults = {"cable_low": "dead"}; seen = []
    def chatter(x): x.faults.update(tray_low=True) if int(x.now - x.start) % 40 < 20 else x.faults.pop("tray_low", None); seen.append(count(x, "REAR STEPS"))
    run(h, 60); h.run(4 * 3600, 5, chatter); assert seen[-1]
    h.faults = {"cable_low": "dead"}; run(h, 20 * 3600); h.faults = {}
    def flicker(x): x.faults.update(tray_low=False) if (x.now - x.start) % 240 < 10 else x.faults.pop("tray_low", None)
    h.run(6 * 3600, 10, flicker); assert not says(h, "REAR STEPS"), words(h)


def test_beside_a_live_frame_the_screens_keep_the_advice_and_drop_the_plug():
    import todo as T
    for _, _, do, _ in T.RULES: assert "lug in" not in T.no_plug(do) or "o not plug" in do, do
    assert T.no_plug("Plug in outside power, or leave with your pets before the heat.") == "Leave plug and cable alone. Leave with your pets before the heat."
    do = " ".join(x["do"] for x in T.todo({"alarms": ["THE FRAME IS LIVE: stay inside"], "t_out": -9, "shore_ok": False, "level_fresh": 20, "level_waste": 70}, most=99)); assert "Leave now" in do and "plug into" not in do and "Fill it" not in do and "empty it" not in do, do


# 12. what the fifth fresh reader found
def test_no_alarm_is_cut_so_that_its_advice_changes():
    import bridge as B, todo as T
    for two in (False, True):
        for asleep in (False, True): a = L.fan_words(two, asleep, False, True); cut = B.believable("alarms", {"alarms": [a]})[0]; assert T.beside({"alarms": [cut]}) == T.beside({"alarms": [a]}) == (False, True) and T.rule(cut) == T.rule(a), a


@pytest.mark.parametrize("danger", ({"alarms": ["THE FRAME IS LIVE: stay inside"]}, {"emergency": ["smoke"]}))
def test_the_sleep_page_holds_the_same_errands_back(danger):
    import may_we as W, todo as T
    from test_may_we import HOUSE, NIGHT, SETTLED, TIME, said
    a = ["ICE CAN FORM AT THE REAR STEPS within hours", "THE REAR DIRTY TANK IS ABOUT TO FREEZE: empty it now", "stale air: open a window", "freezing and battery low: get outside power"]; v = {**HOUSE, "t_out": 2, "shore_ok": False, "co2_a": 1500, "alarms": a, "emergency": []}
    do = lambda v: " ".join(x["do"] for x in W.sleep(v, said({**NIGHT, "s_low": 2}), TIME, SETTLED, (8, 60))["why"]) + " ".join(x["do"] for x in T.todo(v, most=99)); full = do(v); assert "Keep off the rear steps" in full and "mpty this tank" in full and "bed window" in full
    v = {**v, "alarms": a + danger.get("alarms", []), "emergency": danger.get("emergency", [])}; held = do(v); assert "grit" not in held and "mpty this tank" not in held, held
    if "emergency" in danger: assert "pen a bed window" not in held, held
    else: assert "Plug into" not in held and "Get outside power" not in held, held


def test_the_panel_asks_for_no_outside_power_beside_a_live_frame():
    h = post(H.House(hour=17, t_out=36, soc=.4)); h.shore = False; h.sun_w = lambda now: 0.0; h.obey = False; run(h, 1800); assert says(h, "get outside power"), words(h); h.frame_v = 230.0; run(h, 100); assert says(h, "THE FRAME IS LIVE: stay inside", "NOT ENOUGH POWER TO COOL") and not count(h, "get outside power", "STILL GET OUT", "leave with your pets"), words(h)


def test_a_restart_keeps_the_strong_wind_line(monkeypatch):
    monkeypatch.setitem(L.CFG["trays"], "cold_tested", True); h = post(H.House(t_out=-4, hour=1, soc=1.0)); h.faults = {"forecast_gust": None}; run(h, 1800); assert says(h, "TOO COLD OUTSIDE")
    h.now -= 1800; run(h, 120); assert says(h, "TOO COLD OUTSIDE"), words(h)


def test_an_old_typed_gust_counts_until_nine(monkeypatch):
    monkeypatch.setitem(L.CFG["trays"], "cold_tested", True); h = post(H.House(t_out=-4, hour=21, soc=1.0)); h.forecast_gust = 4.0; h.faults = {"forecast_wind": 7.0, "forecast_wind_age_h": 1.0}; run(h, 100); h.faults = {}; run(h, 5 * 3600); assert says(h, "TOO COLD OUTSIDE"), words(h)


def test_a_contact_closed_three_quarters_of_the_time_hides_no_dead_cable():
    h = frost(t_out=-5); h.faults = {"cable_low": "dead"}; seen = []
    def loose(x): x.faults.update(tray_low=True) if int(x.now - x.start) % 40 < 30 else x.faults.pop("tray_low", None); seen.append(count(x, "REAR STEPS"))
    run(h, 60); h.run(int(4.8 * 3600), 5, loose); assert seen[-1]


# 13. what the sixth fresh reader found in the home server's advice
def test_people_whom_the_smoke_holds_inside_keep_their_advice():
    import todo as T
    a = ["SMOKE OUTSIDE: get ready, leave", "AIR GETS OLD. If you cannot leave safely yet: open the bed window on the side away from the smoke"]; assert any("side away from the smoke" in x["do"] for x in T.todo({"alarms": a}, most=99))
    shut = "THE BED DOOR IS SHUT AND NO ALARM STANDS, WAKE UP: no fresh air reaches the bed. Smoke outside: the windows stay shut. Look through the pane"; lv, do, _ = T.rule(shut); assert lv == T.DANGER and "windows stay shut" in do and "Latch" not in do and "Smoke outside: the windows stay shut" in open(L.__file__, encoding="utf-8").read()


@pytest.mark.parametrize("beside", ((True, False), (False, True)))
def test_no_errand_on_tanks_or_loads_beside_fire_or_a_live_frame(beside):
    import todo as T
    for a in ("THE DRINKING TANK MAY BE LEAKING: drain it outside now", "garden tank low", "backup heater fuel low", "water stopped by the panel"): lv, do, _ = T.rule(a); assert T.hold_back(do, False, False, lv, a) == do and T.hold_back(do, *beside, lv, a).startswith("This waits"), a
    assert T.hold_back("Take things out and weigh again.", *beside).startswith("This waits")


def test_a_hot_house_with_a_live_frame_is_told_to_stay_inside_on_the_screens():
    import todo as T
    h = post(H.House(hour=17, t_out=36, soc=.4)); h.shore = False; h.sun_w = lambda now: 0.0; h.obey = False; run(h, 1800); h.frame_v = 230.0; run(h, 100); do = " ".join(x["do"] for x in screens(h)); assert "Leave with your pets" not in do and "Stay inside and touch no cable" in do, do
