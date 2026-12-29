# SPDX-License-Identifier: GPL-3.0-or-later
"""Version 3 of the control program: fire outside, strong wind, the bed's smoke door, the closed garden, the dosing can, battery steps, a live frame, daily self-checks. Simulation only."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "sim/controls"), str(ROOT / "tests")]
import control_faults as R  # noqa: E402
import control_house as H  # noqa: E402
from test_controls import busy, cook, moving  # noqa: E402
L = H.L; U = H.under_house; DEAD = {n: "unplugged" for n in L.CONTROLLERS}; C = L.CFG


def says(h, *words): return all(any(w in a for a in h.bus.d["alarms"][0]) for w in words)
def press(h, name="alarm"): h.btn[name] = False; h.run(2); h.btn[name] = True; h.run(2); h.btn[name] = False; h.run(3); return h


# ---------------------------------------------------------------- fire outside (SAF-49)
@pytest.mark.parametrize("faults", [{}, DEAD, {"fire_contact_1": "dead"}, {"fire_contact_2": "dead"}, *({f"relay_stop_{g}{i}": "stuck closed"} for g in ("f1", "f2", "b", "ru", "gu") for i in (1, 2))])
def test_a_fire_outside_stops_all_moving_air_by_wire_and_shuts_the_bed_door(faults):
    h = busy(); h.faults = dict(faults); h.under["air"]["left_rear"] = 80.0; h.run(10)
    assert not moving(h) and h.act["siren"] and h.bed_shut and not h.burner and h.act["under"]["window_light"] == "right"
    h.under["air"]["left_rear"] = 10.0; h.run(3600, 10); assert not moving(h) and h.bed_shut, "only a person, never the clock"; assert not h.harm, h.harm


def test_the_same_with_the_hob_on_and_after_a_persons_reset():
    h = busy(hob=True); h.under["loops"]["B"] = False; h.run(10); assert not h.act["hob"] and not moving(h); press(h); assert h.act["siren"], "still burning: the reset does nothing"
    h.under["loops"]["B"] = True; h.run(5); press(h); h.run(60); assert not h.act["siren"] and h.act["fan"] and not h.act["hob"] and not h.bed_shut


@pytest.mark.parametrize("hot, light", [*(({"air": {w: 70.0}}, U.AWAY_FROM[w.split("_")[0]]) for w in U.WHEELS), *(({"hubs": {w: 200.0}}, U.AWAY_FROM[w.split("_")[0]]) for w in U.WHEELS), ({"loops": {"A": False}}, "right"), ({"loops": {"B": False}}, "right"), ({"air": {"left_front": 70.0, "right_rear": 70.0}}, "both")])
def test_the_lit_window_is_never_the_one_beside_the_heat(hot, light):
    h = H.House(hour=23, t_out=15).run(60)
    for k, v in hot.items(): h.under[k].update(v)
    h.run(10); assert h.act["under"]["window_light"] == light and h.act["siren"] and says(h, "FIRE OUTSIDE") and not h.harm


def test_battery_gas_as_well_makes_both_windows_blink():
    h = H.House(hour=23, t_out=15).run(60); h.under["loops"]["A"] = False; h.run(5); h.batt_gas = True; h.run(5); assert h.act["under"]["window_light"] == "both"


@pytest.mark.parametrize("faults, words", [({"under_board": "dead"}, "FIRE ALARM FOR OUTSIDE"), ({"under_air_left_rear": None}, "left rear wheel"), ({"under_hubs_right_front": None}, "right front hub")])
def test_a_blind_fire_board_is_told_and_nobody_is_sent_to_bed(faults, words):
    h = H.House(hour=17, t_out=15).run(60); h.faults = faults; h.run(40); assert says(h, words, "DO NOT SLEEP HERE TONIGHT")


def test_one_reading_is_no_fire_and_a_broken_wire_is_loud():
    h = H.House().run(30); h.under["air"]["left_rear"] = 90.0; h.run(1); h.under["air"]["left_rear"] = 10.0; h.run(10); assert not h.act["siren"]
    h = busy(); h.faults = {"fire_contact_1": "wire broken"}; h.run(10); assert not moving(h)
    h = H.House().run(30); h.faults = {"fire_door_wire": "broken"}; h.run(5); assert h.bed_shut


# ---------------------------------------------------------------- wind (SAF-17)
@pytest.mark.parametrize("hour, forecast", [(3, 5.0), (14, 5.0), (23, None)])
@pytest.mark.parametrize("faults", [{}, DEAD, {"PNL": "unplugged"}, {"CLM": "unplugged"}, {"wind_relay": "dead"}])
def test_twelve_metres_a_second_wakes_everybody_whatever_the_forecast_said(hour, forecast, faults):
    h = H.House(t_out=15, hour=hour).run(60); h.obey = False; h.forecast_gust = forecast; h.faults = dict(faults); h.wind = 11.9; h.run(30); assert not h.act["siren"]
    h.wind = 12.0; h.run(10); assert h.act["siren"] or (h.act["danger"] and says(h, "STRONG WIND")); assert not h.harm


def test_without_all_six_straps_eight_counts_and_a_loose_strap_is_told():
    h = H.House(t_out=15, hour=23).run(60); h.obey = False; h.straps = 5; h.run(10); assert h.act["siren"] and says(h, "STRAP IS LOOSE, WAKE UP")
    h.wind = 8.0; h.run(10); assert says(h, "STRONG WIND")
    h = H.House(t_out=15, hour=17); h.straps, h.straps_set = 0, False; h.run(60); assert says(h, "not all six straps are on") and not h.act["siren"]


def test_the_alarm_does_not_flicker_between_two_gusts():
    h = H.House(t_out=15, hour=23).run(60); h.obey = False; h.wind = 13.0; h.run(5); h.wind = 6.0; h.run(1500, 5); assert says(h, "STRONG WIND"); h.run(600, 5); assert not says(h, "STRONG WIND")


# ---------------------------------------------------------------- the bed's smoke door (DEC-056)
@pytest.mark.parametrize("faults", [{}, DEAD, {"door_sounder": "dead"}, {"CLM": "unplugged"}])
def test_a_bed_door_that_falls_shut_without_an_alarm_wakes_people_within_a_minute_or_so(faults):
    h = H.House(t_out=15, hour=23).run(60); h.obey = False; h.faults = dict(faults); h.door_fault = True; h.run(75); assert h.bed_shut and not h.act["bed_fan"]
    assert h.act["door_alarm"] or (h.act["danger"] and says(h, "THE BED DOOR IS SHUT")); h.run(600); assert not h.harm, h.harm
    h.door_fault = False; press(h); h.run(60); assert not h.bed_shut and not h.act["door_alarm"]


def test_a_shut_or_unknown_bed_door_forbids_the_night():
    h = H.House(t_out=15, hour=17).run(30); h.door_fault = True; h.run(90); assert says(h, "smoke door does not stand open")
    h = H.House(t_out=15, hour=17).run(30); h.faults = {"bed_door_shut": None}; h.run(30); assert says(h, "smoke door does not stand open", "its contact is broken")


def test_smoke_shuts_the_door_without_its_own_sounder_and_a_sticking_door_is_told():
    h = H.House(hour=23, t_out=15).run(60); h.smoke = True; h.run(120); assert h.bed_shut and not h.act["door_alarm"]
    h = H.House(hour=23, t_out=15).run(60); h.faults = {"bed_door": "sticks"}; h.smoke = True; h.run(30); assert not h.bed_shut and says(h, "the bed door has not shut")


def test_stale_air_at_the_bed_wakes_people_at_2000():
    h = H.House(hour=23, t_out=15).run(60); h.obey = False; h.faults = {"CLM": "frozen"}; h.faults = {}; h.bed = 2100.0; h.run(3); assert says(h, "STALE AIR AT THE BED, WAKE UP") and h.act["danger"]
    h = H.House(hour=23, t_out=15).run(60); h.obey = False; h.faults = DEAD; h.bed = 2300.0; h.run(3); assert h.act["air_alarm"]


# ---------------------------------------------------------------- closed garden, hob and garden unit
@pytest.mark.parametrize("faults", [{}, DEAD])
def test_smoke_in_the_closed_garden_alone_is_a_fire_alarm(faults):
    h = busy(); h.faults = dict(faults); h.smoke_at["garden"] = True; h.run(10); assert h.act["siren"] and not moving(h) and h.bed_shut


@pytest.mark.parametrize("faults", [{}, {"relay_hob_unit": "welded"}, {"CLM": {"out": {"garden_unit": True}}}])
def test_hob_and_garden_unit_never_run_together(faults):
    h = H.House(t_out=35, t_room=26, hour=12, soc=1.0, sun_w=lambda now: 1500.); h.faults = dict(faults); h.run(60); assert h.act["garden_unit"]; h.win["desk"] = True; h.btn.update(hood=True, hob=True); both = []; h.run(20, 1, lambda x: both.append((x.act["garden_unit"] or x.hp != "off") and x.act["hob"])); h.btn["hob"] = False; h.run(300, 1, lambda x: both.append((x.act["garden_unit"] or x.hp != "off") and x.act["hob"])); assert not any(both)
    if "relay_hob_unit" in faults: return      # then the hob simply does not start
    assert h.act["hob"]; h.hob_latched = False; h.run(900, 5); assert not h.act["garden_unit"] and h.hp == "off" and not h.act["hob"], "the plate is still hot"; h.run(600, 5); assert h.act["garden_unit"]


# ---------------------------------------------------------------- the dosing machine's own can (DEC-057)
def test_the_can_stops_feeding_at_nine_litres_and_cuts_the_machine_at_thirteen():
    h = H.House(hour=12); h.reject = 1.0; h.run(60); assert h.act["feed"]; h.run(8.2 * 60); assert not h.act["feed"] and says(h, "the dosing can is nearly full"); h.run(3600); assert not h.act["doser"] and 13 <= h.can < 13.2 and says(h, "THE DOSING CAN IS FULL") and not h.harm
    h.can = 0.0; h.reject = 0.0; h.run(30); assert not h.act["doser"], "empty again, but no person has pressed its reset"; press(h, "can"); h.run(5); assert h.act["doser"] and h.act["feed"]


@pytest.mark.parametrize("faults", [{"can_float_9": "stuck low"}, {"GDN": {"out": R.ON["GDN"]}}, {"GDN": "frozen"}, {"can_9": None}, {"can_13": None}])
def test_one_fault_never_lets_the_can_overflow(faults):
    h = H.House(hour=12).run(30); h.faults = dict(faults); h.reject = 1.0; h.run(3600); assert h.can < C["garden"]["can_l"] and "the dosing can overflows" not in h.harm


def test_without_the_can_in_its_place_nothing_is_dosed(): h = H.House(hour=12).run(30); h.can_in = False; h.run(5); assert not h.act["doser"] and says(h, "not in its place")


# ---------------------------------------------------------------- battery steps, Maintenance, live frame, self-checks
@pytest.mark.parametrize("knob", ["HOME", "MAINT", "SAVER"])
def test_battery_steps_42_45_53(knob):
    h = H.House(knob=knob, t_out=15, t_batt=38.0, hour=12, sun_w=lambda now: 1500., soc=.5).run(60); assert h.act["charging"]      # an evenly warm pack by day: a lone hot cell, or sleepers above it, bring "get out" at 45 already
    for over, word, charging in ((4.5, "IS TOO WARM", True), (7.5, "LEAVE TODAY", False), (15.5, "GET OUT", False)): h.cell_over = over; h.run(20); assert says(h, word) and h.act["danger"] and h.act["charging"] == charging, over


@pytest.mark.parametrize("knob", ["HOME", "MAINT"])
def test_a_leaking_drinking_tank_is_told_at_maintenance_and_with_a_dead_water_controller(knob):
    for f in ({}, {"WTR": "unplugged"}): h = H.House(knob=knob, t_out=15).run(60); h.faults = {**f, "hidden_leak": True}; h.leak = {"tank": 1.0}; h.run(3600, 5); assert says(h, "THE DRINKING TANK MAY BE LEAKING") and h.act["danger"], f


SHOUTS = {"smoke": dict(smoke=True), "fire outside": dict(under={"loops": {"A": False, "B": True}, "air": dict.fromkeys(U.WHEELS, 10.0), "hubs": dict.fromkeys(U.WHEELS, 12.0)}), "monoxide": dict(co=True), "battery gas": dict(batt_gas=True), "cell": dict(cell_over=45.0), "wind": dict(wind=13.0), "frame": dict(frame_v=50.0), "bed air": dict(bed=2300.0), "bed door": dict(door_fault=True)}
@pytest.mark.parametrize("what", list(SHOUTS))
def test_maintenance_silences_no_danger_to_people(what):
    def words(knob):
        h = H.House(knob=knob, t_out=15).run(60); h.obey = False
        for k, v in SHOUTS[what].items(): setattr(h, k, v)
        h.run(90); loud = h.act["siren"] or h.act["danger"] or h.act["air_alarm"] or h.act["door_alarm"]; return {a for a in h.bus.d["alarms"][0] if L.loud([a])}, loud
    home, m = words("HOME"), words("MAINT"); assert home[1] and m[1] and home[0] <= m[0], home[0] - m[0]


def test_a_live_frame_cuts_shore_power_keeps_people_inside_and_waits_for_a_person():
    h = H.House(t_out=15, hour=23, sun_w=lambda now: 1500.); h.shore = True; h.run(60); h.frame_v = 11.0; h.run(60); assert h.shore; h.frame_v = 230.0; h.run(5); assert not h.shore and says(h, "THE FRAME IS LIVE") and h.act["danger"]
    h.frame_v = 0.0; h.run(600); assert says(h, "THE FRAME IS LIVE"); press(h); assert not says(h, "THE FRAME IS LIVE")


@pytest.mark.parametrize("faults, words", [({"gas_detector": "dead inside"}, "gas detector"), ({"co2_alarm": "dead inside"}, "carbon dioxide alarm at the bed has not passed")])
def test_the_two_parts_whose_silent_death_would_hurt_most_are_found_within_a_day(faults, words):
    h = H.House(t_out=15, hour=12).run(60); assert not says(h, "self-check"); h.faults = dict(faults); h.run(31 * 3600, 60); assert says(h, words, "DO NOT SLEEP HERE TONIGHT")


# ---------------------------------------------------------------- left over from the third reading and the fault run
def test_with_the_panel_dead_the_climate_controller_still_sends_people_out_of_the_heat():
    h = H.House(t_out=40, t_room=27.5, hour=10, soc=1.0); h.obey = False; h.run(60); h.faults = {"PNL": "unplugged", "heatpump": "dead"}; left = []; h.run(3 * 3600, 5, lambda x: left.append(x.act["leave"])); assert any(left) and "cooling lost for 35 minutes and nobody is told to leave" not in h.harm


def test_a_clock_that_was_set_again_ends_the_warning_about_the_hour():
    h = H.House(hour=30).run(30); w = L.CONTROLLERS["CLM"]({}); w.nvm["hour_unknown"] = True; w.nvm["clock"] = 1000.0; s = h.sense(); w.step(1000.0, s, h.bus); w.step(1000.0 + 5 * 3600, s, h.bus); assert not w.nvm["hour_unknown"]


@pytest.mark.parametrize("hour, faults, unknown, siren", [(12, {}, False, False), (20.5, {}, False, False), (21.2, {}, False, True), (3, {}, False, True), (7.8, {}, False, True), (8.2, {}, False, False), (12, {}, True, True), (12, {"PNL": "unplugged"}, False, True), (3, DEAD, False, True)])
def test_water_in_the_battery_at_maintenance_wakes_people_at_night_and_speaks_by_day(hour, faults, unknown, siren):
    h = H.House(knob="MAINT", t_out=15, hour=hour).run(60); h.nvm["PNL"]["hour_unknown"] = unknown; h.faults = dict(faults); h.batt_wet = True; h.run(30); assert h.act["siren"] == siren and (siren or h.act["buzzer"] and says(h, "water in the case of battery A")) and not h.harm
    h = H.House(knob="MAINT", t_out=15, hour=hour).run(60); h.faults = {"half_b": "dead"}; h.run(30); assert not h.act["siren"], "a half that somebody has switched off is no alarm there"


def test_maintenance_is_a_reason_not_to_sleep_here():
    h = H.House(knob="MAINT", t_out=15, hour=17).run(60); assert says(h, "DO NOT SLEEP HERE TONIGHT: the knob stands on Maintenance"); h = H.House(t_out=15, hour=17).run(60); assert not says(h, "Maintenance")


def test_a_panel_broken_for_good_after_an_alarm_keeps_the_heat_off_and_says_who_must_look():
    h = H.House(t_out=5, hour=12); h.obey = False; h.run(60); h.smoke = True; h.run(20); h.smoke = False; h.faults = {"PNL": "unplugged"}; h.run(120); text = [a for a in h.bus.d["clm_alarm"][0] if "STAYS OFF" in a]; assert text and "replace the panel" in text[0] and h.act["danger"]
    press(h); h.run(600, 5); assert h.act["hp"] == "off" and h.air2 > 5, "after the press the wired relay gives fresh air again"; assert any("STAYS OFF" in a for a in h.bus.d["clm_alarm"][0]); h.faults = {}; h.run(30); press(h); press(h); h.run(120); assert h.act["fan"] and not says(h, "STAYS OFF")


def test_one_dead_refrigerant_sensor_blocks_the_hob_and_a_cook_on_a_hot_day_raises_no_false_alarm():
    h = H.House(t_out=20, hour=12, soc=1.0).run(60); h.faults = {"refr_rooms_1": "dead"}; h.win["desk"] = True; h.btn.update(hood=True, hob=True); h.run(20); assert not h.act["hob"]
    h = H.House(t_out=32, t_room=25, hour=12, soc=1.0, sun_w=lambda now: 1500.).run(60); cook(h); h.run(1200, 2); assert h.act["hob"] and h.hp == "off" and not says(h, "COOLING LOST")


def test_every_new_alarm_leads_to_the_right_advice_on_the_screens():
    sys.path.insert(0, str(ROOT / "software/server")); import todo as T
    for text, level, card in (("BATTERY A IS OVER 53 C, GET OUT: everybody leaves now", 3, T.FIRE), ("BATTERY A IS OVER 45 C: LEAVE TODAY, before it cuts fans", 3, T.HOT), ("STRONG WIND: everybody leaves now by a door", 3, T.STORM), ("STRONG WIND, WAKE UP: x", 3, T.STORM), ("A STRAP IS LOOSE, WAKE UP: x", 3, T.STORM), ("THE BED DOOR IS SHUT AND NO ALARM STANDS, WAKE UP: x", 3, T.AIR), ("HEATING IS OFF AND STAYS OFF: the panel by the door has broken after an alarm", 3, T.COLD), ("DO NOT SLEEP HERE TONIGHT: the carbon dioxide alarm at the bed is dead", 2, T.COLD)):
        assert T.rule(text)[0] == level and T.rule(text)[2] == card, text


@pytest.mark.parametrize("faults", [{}, DEAD, {"GDN": {"out": R.ON["GDN"]}}, {"PNL": "unplugged"}])
def test_leaking_refrigerant_stops_the_dosing_machine_until_a_person_comes(faults):
    h = H.House(hour=12, t_out=15).run(30); assert h.act["doser"]; h.faults = dict(faults); h.refr["garden"] = True; h.run(5); assert not h.act["doser"]; h.refr["garden"] = False; h.run(900, 5); assert not h.act["doser"]


@pytest.mark.parametrize("what", [dict(batt_gas=True), dict(smoke=True), dict(cell_over=45.0), dict(faults={"half_a": "dead"})])
def test_a_reason_to_leave_at_once_beats_stay_inside_when_the_frame_may_be_live(what):
    h = H.House(t_out=15, hour=23).run(60); h.obey = False; h.frame_v = 60.0
    for k, v in what.items(): setattr(h, k, v)
    h.run(20); assert says(h, "THE FRAME MAY BE LIVE AS WELL, STILL GET OUT") and not says(h, "stay inside")


# ---------------------------------------------------------------- what a separate reader found, 2026-12-25
@pytest.mark.parametrize("dead, hot", [("under_air_right_rear", {"loops": {"B": False}}), ("under_hubs_right_front", {"loops": {"A": False}}), ("under_air_right_rear", {"air": {"left_rear": 90.0}})])
def test_a_side_whose_sensor_is_dead_is_never_shown_as_the_clean_one(dead, hot):
    h = H.House(t_out=15, hour=23).run(60); h.faults = {dead: None, dead.replace("air_", "air2_"): None}      # both sets of air sensors at that wheel
    if "air" in dead: h.under["air"]["right_rear"] = 300.0
    for k, v in hot.items(): h.under[k].update(v)
    h.run(10); assert h.act["under"]["window_light"] == "both" and "the light at the bed shows the burning side" not in h.harm


@pytest.mark.parametrize("hour, said", [(22.2, True), (1, True), (6.9, True), (8, False), (16, True)])
def test_the_reasons_not_to_sleep_here_stay_all_night(hour, said):
    h = H.House(t_out=15, hour=hour, soc=1.0); h.obey = False; h.forecast_gust = 9.0; h.run(90); assert says(h, "DO NOT SLEEP HERE TONIGHT") == said
    h = H.House(knob="MAINT", t_out=15, hour=hour).run(60); assert says(h, "the knob stands on Maintenance") == said


def test_a_battery_that_was_full_at_bedtime_does_not_complain_when_it_is_used_at_night():
    h = H.House(t_out=8, hour=21.8, soc=.95, sun_w=lambda now: 300.); h.shore = True; h.forecast_low = 5.0; h.obey = False; h.run(6 * 3600, 20); assert not says(h, "DO NOT SLEEP HERE TONIGHT"), h.bus.d["alarms"][0]


def test_a_live_frame_and_strong_wind_or_heat_give_one_advice_only():
    for k in (dict(wind=14.0), dict(t_room=31.0)):
        h = H.House(t_out=15 if "wind" in k else 40, hour=12).run(60); h.obey = False; h.frame_v = 230.0
        for a, v in k.items(): setattr(h, a, v)
        h.run(20); assert says(h, "STILL GET OUT") and not says(h, "stay inside") and "one text says stay inside and another says leave now" not in h.harm


def test_a_second_power_cut_does_not_make_the_hour_known_again():
    w = L.CONTROLLERS["PNL"]({}); w.clock(66000.0); w.clock(0.0); assert w.nvm["hour_unknown"]; w.clock(3000.0); w.clock(6000.0); w.clock(0.0); assert w.nvm["hour_unknown"]; w.clock(80000.0); assert not w.nvm["hour_unknown"], "somebody has set it"


@pytest.mark.parametrize("what, word", [(dict(smoke=True), "smoke in the house"), (dict(batt_gas=True), "gas at the battery"), (dict(under={"loops": {"A": True, "B": True}, "air": dict.fromkeys(U.WHEELS, 10.0), "hubs": {**dict.fromkeys(U.WHEELS, 12.0), "left_rear": 300.0}}), "fire under or beside")])
def test_the_driver_is_told_the_real_reason_and_the_lamp_stays_on_when_the_truck_stands(what, word):
    h = R.trip(); h.run(30); h.km_h = 80
    for k, v in what.items(): setattr(h, k, v)
    h.run(20); assert h.out["TRV"]["cab_warning"] and any(word in a for a in h.bus.d["trv_alarm"][0]); h.km_h = 0; h.run(600, 5); assert h.out["TRV"]["cab_warning"] and any(word in a for a in h.bus.d["trv_alarm"][0])


@pytest.mark.parametrize("held", [1, 2, 30])
def test_one_press_ends_a_fire_outside_everywhere(held):
    h = H.House(t_out=15, hour=12).run(60); h.obey = False; h.under["air"]["left_rear"] = 90.0; h.run(30); h.under["air"]["left_rear"] = 10.0; h.run(30); h.btn["alarm"] = True; h.run(held); h.btn["alarm"] = False; h.run(60); assert not h.act["siren"] and not says(h, "FIRE OUTSIDE") and h.bus.d["emergency"][0] == []


def test_fire_outside_in_strong_wind_and_smoke_outside_give_one_way():
    h = H.House(t_out=15, hour=23).run(60); h.obey = False; h.under["air"]["left_rear"] = 90.0; h.wind = 14.0; h.run(20); assert says(h, "FIRE OUTSIDE", "STRONG WIND") and not says(h, "The bed windows may not open")
    h = H.House(t_out=15, hour=23).run(60); h.obey = False; h.btn["smoke_out"] = True; h.door_fault = True; h.run(90); assert says(h, "THE BED DOOR IS SHUT") and not says(h, "Latch a bed window")


def test_a_silent_air_alarm_is_silent_in_the_simulated_house_too(): h = H.House(t_out=15, hour=23).run(60); h.obey = False; h.faults = {**DEAD, "co2_alarm": "dead inside"}; h.bed = 2300.0; h.run(10); assert not h.act["air_alarm"]


def test_leave_today_has_two_tellers_and_does_not_flicker():
    h = H.House(t_out=15, t_batt=38.0, hour=12, soc=.5, sun_w=lambda now: 1500.).run(60); h.cell_over = 8.0; h.faults = {"PWR": "unplugged"}; h.run(30); assert says(h, "LEAVE TODAY") and h.act["danger"]
    h.faults = {}; h.run(30); h.cell_over = 5.0; h.run(30); assert says(h, "LEAVE TODAY") and not h.act["charging"]; h.cell_over = 1.0; h.run(30); assert not says(h, "LEAVE TODAY") and h.act["charging"]


def test_the_help_button_does_not_hide_a_shut_bed_door():
    h = H.House(t_out=15, hour=23).run(60); h.obey = False; press(h, "help"); h.door_fault = True; h.run(90); assert says(h, "THE BED DOOR IS SHUT")


def test_the_checks_do_not_believe_the_last_words_of_a_dead_panel():
    h = H.House(t_out=15, hour=12).run(60); h.obey = False; h.frame_v = 230.0; h.faults = {"frame_meter": "dead"}; h.run(5); h.bus.d["alarms"] = (["THE FRAME IS LIVE"], h.now); h.faults["PNL"] = "unplugged"; h.run(120); assert "the frame is live and shore power stays on or nobody is told" in h.harm


def test_a_power_cut_does_not_call_an_empty_can_full(): h = H.House(hour=12).run(30); h.can_cut = True; h.run(5); assert says(h, "has been cut off") and not says(h, "CAN IS FULL")
