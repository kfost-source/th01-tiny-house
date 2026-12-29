# SPDX-License-Identifier: GPL-3.0-or-later
"""Runs the control logic against the simulated house: every controller dead, frozen or lying, every sensor false, every supply lost.
python sim/controls/control_faults.py [--no-second-opinion]     writes matrix.csv, stories.csv, results.json
python sim/controls/control_faults.py --only "words of a demand"   runs only those and writes nothing
A run that was stopped goes on where it was, as long as logic, settings, house and this file are unchanged."""
import csv, hashlib, json, math, multiprocessing, os, random, sys, threading
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE))
import control_house as H  # noqa: E402
L = H.L

ON = {"PWR": {"danger": False, "room_unit": True, "comfort_a": True, "comfort_b": True, "inverter_a": True, "inverter_b": True, "server": True, "fridge": True, "charge": True, "hot_water": True, "hot_clean": True, "hob_ok": True, "starlink": True}, "WTR": {"danger": False, "taps": True, "rinse_a": True, "rinse_b": True, "main_valve": True, "pump": True, **{f"zone_{z}": True for z in L.ZONES}},
      "CLM": {"danger": False, "hp": "heat", "backup": True, "fan1": 1.0, "fan2": 1.0, "dehum": True, "garden_flap": True, "garden_fan": 60, "hp_send": True, "hp_keep": "heat", "gu_mode": "dry", "gu_send": True, "damper": True, "hood_ok": True, "shower_ok": True, "mush_ok": True, "bed_fan": True, "garden_unit": True, "screens": False, "screen_garden": False, "tell_out": False, "leave_out": False}, "GDN": {"lamps_a": 1.0, "lamps_b": 1.0, "flood": True, "doser": True, "feed_permit": True},
      "TRV": {"ready": True, "cab_warning": False, "cab_note": False}, "PNL": {"tell_out": False, "warn_out": False, "danger": False, "buzzer": False, "lights_on": False, "water_ok": True, "trip_ok": True, "burner_ok": True, "wet_siren": False, "bay_fan": False}}
OFF = {n: {k: ("off" if k == "hp" else  False if isinstance(v, bool) else 0) for k, v in d.items()} for n, d in ON.items()}
SAY = {"PWR": [{"shed_a": 0, "shed_b": 0, "strict": False}, {"shed_a": 4, "shed_b": 4, "strict": True}], "WTR": [{"leak": "", "waste_full": False, "water_on": True}, {"leak": "x", "water_on": False}], "CLM": [{}, {}], "GDN": [{}, {}], "TRV": [{"missing": []}, {}], "PNL": [{"mode": "HOME"}, {"mode": "TRAVEL"}]}
UNTRUE_BY_HAND = "nobody pressed the list"


def controller_faults():
    for n in L.CONTROLLERS:
        yield n, "unplugged", {n: "unplugged"}
        yield n, "frozen", {n: "frozen"}
        yield n, "lies, all on", {n: {"out": ON[n], "say": SAY[n][0]}}
        yield n, "lies, all off", {n: {"out": OFF[n], "say": SAY[n][1]}}
        yield n, "reboots, 3 s gaps", {n: ("reboots", 15, 3)}
        yield n, "reboots, 11 s gaps", {n: ("reboots", 15, 11)}
        yield n, "restarts, clock at zero", {n: ("clock", 0)}
    yield "PNL", "all restart, clocks at zero", {n: ("clock", 0) for n in L.CONTROLLERS}
    yield "PWR", "says battery empty", {"PWR": {"say": SAY["PWR"][1]}}
    yield "PWR", "holds the chargers off", {"PWR": {"out": {"charge": False}}}
    yield "PNL", "lies, says Emergency", {"PNL": {"say": {"mode": "EMERGENCY"}}}


def hardware_faults():
    for k in ("feed_A", "feed_B", "half_a", "half_b", "inverter_a", "inverter_b", "fan1", "fan2", "heatpump", "backup", "relay_wet", "relay_co", "relay_air", "gas_contact_1", "gas_contact_2", "co_meter_rooms", "co_meter_bed", "refr_rooms_1", "refr_rooms_2", "refr_garden_1", "refr_garden_2", "garden_unit", "door_charger", "bed_fan", "garden_pump", "heat_alarm", "co2_alarm", "screens", "frost", "alarm_1", "thermostat_wall"): yield k, "dead", {k: "dead"}
    yield "refr_rooms_1", "dead inside", {"refr_rooms_1": "dead inside"}
    for k in ("relay_hob", "relay_hob_2"): yield k, "stuck closed", {k: "stuck closed"}
    yield "relay_khd", "stuck in", {"relay_khd": "stuck in"}
    for k, v in (("uv_lamp", "dead"), ("uv_sensor", "stuck on"), ("tap_switch", "dead"), ("tap_switch", "stuck on"), ("tap", "drips"), ("psu_a", "dead"), ("psu_b", "dead"), ("hob_timers", "dead"), ("hob_start", "jammed")): yield k, v, {k: v}
    yield "hood_motor", "dead", {"hood_motor": "dead"}
    for k in ("cable_low", "cable_up", "mat_a", "mat_b"): yield k, "dead", {k: "dead"}
    for k in ("start_contact_1", "contactor_garden"): yield k, "stuck in", {k: "stuck in"}
    for i in (1, 2): yield f"gas_contact_{i}", "wire broken", {f"gas_contact_{i}": "wire broken"}
    yield "alarm reset", "jammed", {"jam_alarm": True}
    for k in ("stream_in", "stream_out"): yield k, "blocked", {k: "blocked"}
    for i in (1, 2): yield f"key_{i}", "stuck closed", {f"key_{i}": "stuck closed"}
    yield "key_1", "wire broken", {"key_1": "wire broken"}
    yield "hood_flow", "always says yes", {"hood_flow": "always says yes"}
    for v in ("stuck on", "dead inside", "wire broken"): yield "heat_hob", v, {"heat_hob": v}
    yield "heatpump", "coil thick with frost", {"heatpump": "coil thick with frost"}
    yield "heatpump", "runs, does nothing", {"heatpump": "runs, does nothing"}
    for k in ("rooms", "bed"): yield f"co_meter_{k}", "reads zero", {f"co_meter_{k}": "reads zero"}
    yield "timer_night", "stuck at day", {"timer_night": "stuck at day"}
    yield "backup", "never stops", {"backup": "never stops"}
    yield "fuel_valve", "stuck open", {"fuel_valve": "stuck open"}
    for v in ("stuck on", "wire broken"): yield "smoke_4", v, {"smoke_4": v}
    yield "valve", "stuck open", {"valve": "stuck open"}
    yield "relay_pump", "stuck on", {"relay_pump": "stuck on"}
    for k in ("relay_loop", "relay_hood", "relay_shower", "relay_burner_gas", "thermostat_charge", "thermostat_hot"): yield k, "bridged", {k: "bridged"}
    for k in ("water", "fan1", "fan2", "heatpump", "burner"):
        for v in (True, False): yield f"relay_road_{k}", f"stuck {'at Travel' if v else 'at Home'}", {f"relay_road_{k}": v}
    for g in ("f1", "f2", "b", "ru", "gu"):
        for i in (1, 2):
            for v in ("stuck open", "stuck closed"): yield f"relay_stop_{g}{i}", v, {f"relay_stop_{g}{i}": v}
    yield "frost_valve", "dead", {"frost_valve": "dead"}
    # version 3: fire outside, the bed's smoke door, wind, the closed garden, the dosing can, the frame, the daily self-checks
    for k in ("under_board", "fire_contact_1", "fire_contact_2", "door_sounder", "wind_relay", "strap_siren", "frame_meter_1", "frame_meter_2"): yield k, "dead", {k: "dead"}
    for k in ("fire_contact_1", "fire_contact_2"): yield k, "wire broken", {k: "wire broken"}
    for v in ("stuck on", "dead inside", "wire broken"): yield "smoke_garden", v, {"smoke_garden": v}
    yield "smoke_garden_2", "dead inside", {"smoke_garden_2": "dead inside"}
    for v in ("broken", "shorted"): yield "fire_door_wire", v, {"fire_door_wire": v}
    for k in ("under_air_left_rear", "under_hubs_left_rear", "under_air_right_rear", "under_hubs_right_front"): yield k, "wire broken", {k: None}; yield k, "reads 12 C", {k: 12.0}
    yield "bed_door", "sticks", {"bed_door": "sticks"}
    for v in ("welded", "stuck open"): yield "relay_hob_unit", v, {"relay_hob_unit": v}
    for i in (9, 13): yield f"can_float_{i}", "stuck low", {f"can_float_{i}": "stuck low"}
    for k in ("gas_detector_1", "gas_detector_2", "co2_alarm"): yield k, "dead inside", {k: "dead inside"}
    yield "maker_contact", "bridged", {"maker_contact": "bridged"}
    for v in ("stuck on", "dead inside", "wire broken"): yield "smoke_1", v, {"smoke_1": v}


def later_faults():
    """Second round of version 3: gas fans in trays, the flash code, exit lights, and every line of SAF-50 cut or frozen as a whole."""
    for k in ("tray_r1", "tray_g3", "tray_supply", "tray_battery", "code_board", "exit_lights", "frame_sounder"): yield k, "dead", {k: "dead"}
    for k in ("relay_start", "relay_start_2"): yield k, "bridged", {k: "bridged"}
    for i in (1, 2):
        for v in ("says cold", "says warm"): yield f"thermostat_{i}", v, {f"thermostat_{i}": v}
        for v in ("stuck open", "stuck shut"): yield f"leaf_{i}", v, {f"leaf_{i}": v}
    for u in ("rooms", "garden"):
        for v in ("welded", "dead"): yield f"relay_drain_{u}", v, {f"relay_drain_{u}": v}
        yield f"drain_wire_{u}", "broken", {f"drain_wire_{u}": "broken", f"{u}_drain": False}
    yield "garden_fan", "dead", {"garden_fan": "dead"}; yield "remote", "dead", {"remote": "dead"}; yield "remote_garden", "dead", {"remote_garden": "dead"}; yield "leaf_wire", "bridged", {"leaf_wire": "bridged"}
    yield "tray_r1 and tray_r2", "dead", {"tray_r1": "dead", "tray_r2": "dead"}
    for k in ("relay_tray", "lamp_switch"): yield k, "bridged", {k: "bridged"}
    yield "air_tray_r1", "always says yes", {"air_tray_r1": "always says yes"}
    for i in (1, 2):
        for v in ("stuck open", "stuck closed"): yield f"relay_stop_t{i}", v, {f"relay_stop_t{i}": v}
    yield "unit_fan", "slow", {"unit_fan": "slow"}; yield "garden_unit_fan", "slow", {"garden_unit_fan": "slow"}
    yield "box_lamp_a", "dark", {"box_lamp_a": "dark"}
    yield "under_air2_left_rear", "wire broken", {"under_air2_left_rear": None}; yield "under_air2_left_rear", "reads 12 C", {"under_air2_left_rear": 12.0}


def lock_faults():
    """Eighth round: the water lock (lines 494 to 497, 921 to 927) and the garden's feed tank."""
    for k, v in (("house_valve", "stuck open"), ("wire_921", "broken"), ("relay_khw", "stuck in"), ("ps_102", "stuck on there"), ("relay_kfl", "stuck in"), ("relay_kr1", "stuck in"), ("feed_pump", "stuck on"), ("top_up", "stuck shut"), ("top_up", "stuck open"), ("ps_101", "stuck on pressure")): yield k, v, {k: v}


def line_faults():
    for k in H.LINES:
        for v in ("cut", "frozen"): yield f"line_{k}", v, {f"line_{k}": v}


NAMED = {"test_open": ("smoke_1", "smoke_2", "gas_detector_1"), "first_alarm": ("smoke_1", "smoke_2", "gas_detector_1", "several")}      # wires that carry the name of a device
SKIP = ("levels_raw", "test_open", "first_alarm", "btn_confirm", "btn_cleared", "box_text_a", "box_text_b", *(f"{k}_age_s" for k in H.LINES), *(f"{k}_age_h" for k in H.HOURS), "batt_v", "under_faults")
def sensor_faults(only=None):
    for k, v in H.House().sense().items():
        if k in NAMED and (not only or only(k)):
            yield k, "wire broken", {k: None}; yield k, "stuck", {k: "stuck"}
            for n in NAMED[k]: yield k, f"always says {n}", {k: n}
            continue
        if k in SKIP or (only and not only(k)): continue
        if k == "fire_text": yield k, "wire broken", {k: None}; yield k, "stuck", {k: "stuck"}; continue
        yield k, "wire broken", {k: None}
        yield k, "stuck", {k: "stuck"}
        if k.startswith("flow"): yield k, "blind below 0.4 L/min", {k: ("blind", .4)}; yield k, "zero is 0.08 off", {k: ("offset", .08)}
        if isinstance(v, bool): yield k, "always true", {k: True}; yield k, "always false", {k: False}
        elif isinstance(v, str): yield k, "wrong position", {k: "TRAVEL"}; yield k, "never leaves Home", {k: "HOME"}
        else:
            yield k, "reads zero", {k: 0.0}; yield k, "reads 12% low", {k: ("times", .88)}; yield k, "reads 6% high", {k: ("times", 1.06)}
            yield k, "reads far too high", {k: 1.0 if k.startswith(("lvl", "soc")) else 60.0 if k.startswith("batt") else 45.0 if k.startswith(("t_", "tank")) else 9000.0}


# what is asked of the house while the fault is there: name -> (seconds, step, what happens at 300 s, how the house starts)
def ev(**k):
    def go(h):
        for a, b in k.items(): getattr(h, a).update(b) if isinstance(b, dict) else setattr(h, a, b)
    return go


COOL = dict.fromkeys(H.under_house.WHEELS, 10.0)
def noon(now): return 800.0
def pulses(now): return .6 if now % 25 < 18 else 0.0
def daily(now): return max(0, math.sin((now / 3600 % 24 - 7) / 10 * math.pi)) * 4000 if 7 < now / 3600 % 24 < 17 else 0.0
def mild(now): return 12 - 6 * math.cos((now / 3600 % 24 - 3) / 24 * 2 * math.pi)


def phoenix(now): return 39.1 - 8.4 * math.cos((now / 3600 % 24 - 4) / 24 * 2 * math.pi)      # 30.7 to 47.5 C, 26 July 2023, from the climate study
def minneapolis(now): return -23.2 - 10.5 * math.cos((now / 3600 % 24 - 6) / 24 * 2 * math.pi)      # -33.7 to -12.8 C, 21 January 2025, from the climate study


DEMANDS = {
    "night, two asleep": (6 * 3600, 30, None, dict(hour=23.0)),
    "false smoke alarm, two asleep": (6 * 3600, 30, ev(smoke_at={1: True}), dict(hour=23.0)),
    "leak onto the floor": (480, 1, ev(leak={"kitchen": .6}), {}),
    "leak hidden in a wall": (480, 1, ev(leak={"bath": .6}), {}),
    "slow leak hidden in a wall": (5400, 5, ev(leak={"bath": .15}), {}),
    "pulsing leak hidden in a wall": (900, 1, ev(leak={"bath": pulses}), {}),
    "garden leak, nobody home": (480, 1, ev(leak={"garden": .6}), dict(knob="AWAY", people=0)),
    "washing up, waste tank nearly full": (900, 2, ev(tap={"kitchen": True}, level={"waste": .92}), {}),
    "shower, grey tank nearly full": (900, 2, ev(tap={"bath": True}, level={"grey": .95}), {}),
    "smoke": (400, 1, ev(smoke=True, door_fan=True, wet_pad=True, btn={"shower_fan": True}), {}),
    "smoke and carbon monoxide together": (900, 2, ev(smoke=True, co=True), dict(t_out=0, t_room=9.0)),
    "battery gas": (400, 1, ev(batt_gas=True, door_fan=True, btn={"shower_fan": True}), {}),
    "battery gas, burner on": (900, 1, ev(batt_gas=True), dict(hour=10.0, t_out=-20, t_room=7.0)),
    "refrigerant leak in the garden, doorway fan on": (900, 1, ev(refr={"garden": True}, door_fan=True), dict(hour=12.0, t_out=35, t_room=25.0, sun_w=noon)),
    "refrigerant leak in the rooms, burner on": (900, 1, ev(refr={"rooms": True}), dict(hour=10.0, t_out=-20, t_room=7.0)),
    "refrigerant leak and battery gas together": (400, 1, ev(refr={"rooms": True}, batt_gas=True), {}),
    "battery warms past 45 C in the sun": (4 * 3600, 30, None, dict(t_out=50, t_room=25.0, hour=11.0, soc=.5, t_batt=44.8, sun_w=noon)),
    "carbon monoxide, burner on": (600, 1, ev(co=True), dict(hour=10.0, t_out=-20, t_room=7.0)),
    "slow carbon monoxide, 12 ppm, burner on": (7200, 5, ev(co_ppm=12.0), dict(hour=10.0, t_out=-22, t_room=7.0)),
    "bath window opened, burner on": (600, 1, ev(win={"bath": True}), dict(hour=10.0, t_out=-20, t_room=7.0)),
    "entrance door left open, burner on": (600, 1, ev(door_open=True), dict(hour=10.0, t_out=-20, t_room=7.0)),
    "climate unit dies at night, -10 C, two asleep": (8 * 3600, 30, ev(faults={"heatpump": "dead"}), dict(t_out=-10, hour=23.0)),
    "one climate unit fails at night, -12 C": (6 * 3600, 30, ev(faults={"heatpump": "dead"}), dict(t_out=-12, hour=23.0, shore=1500.0)),
    "smoke while cooking": (600, 1, ev(smoke=True), dict(hour=12.0, cooking=True)),
    "fire at the hob, only the heat sensor sees it": (600, 1, ev(hob_fire=True), dict(hour=12.0, cooking=True)),
    "refrigerant leak while cooking": (600, 1, ev(refr={"rooms": True}), dict(hour=12.0, cooking=True)),
    "smoke outside, house shut, two at home": (7200, 5, ev(btn={"smoke_out": True}), dict(hour=12.0)),
    "cold night, battery at a third, -5 C": (8 * 3600, 30, None, dict(t_out=-5, hour=23.0, soc=.36)),
    "both units thick with frost, -15 C, on battery": (8 * 3600, 30, ev(faults={"heatpump": "coil thick with frost", "garden_unit": "dead"}), dict(t_out=-15, hour=22.5)),
    "shore power fails at night, -13 C": (6 * 3600, 30, ev(shore=False, sun_w=lambda now: 0.0), dict(t_out=-13, hour=23.0, shore=1500.0)),
    "night after an evening with the burner, -22 C": (12 * 3600, 30, None, dict(t_out=-22, hour=20.0, knob="SAVER", soc=.9)),
    "hood on, room cold": (900, 2, ev(win={"desk": True}, btn={"hood": True, "shower_fan": True}), dict(t_out=-20, t_room=9.0)),
    "cold night, -20 C": (12 * 3600, 30, None, dict(t_out=-20, hour=20.0)),
    "winter mode, -20 C, cold battery in the sun": (12 * 3600, 30, None, dict(t_out=-20, hour=20.0, knob="WINTER", soc=.5, t_batt=4.0, sun_w=noon)),
    "away, -20 C": (12 * 3600, 30, None, dict(t_out=-20, hour=20.0, knob="AWAY", people=0)),
    "on the road, -20 C, house at 6 C": (3600, 10, None, dict(t_out=-20, knob="TRAVEL", people=0, t_room=7.0)),
    "five cold days, plugged in": (5 * 86400, 120, None, dict(t_out=-20, shore=1500.0)),
    "tank leaks while shore water fills it": (5400, 5, ev(leak={"tank": 1.0}, shore_water=True), {}),
    "the dosing machine takes a batch": (2400, 5, ev(deliver=True), dict(hour=10.0)),
    "the garden's feed tank leaks": (9000, 5, ev(feed_leak=.3), dict(hour=10.0)),
    "the garden's 25 L tank is drained by hand": (2400, 5, ev(garden_drain=True), dict(hour=10.0)),
    "the water system is filled by its button": (1500, 5, ev(btn={"fill": True}, byp_open=True), dict(hour=10.0)),
    "washing hands twelve times": (1500, 1, "hands", {}),
    "smoke alarm that comes and goes, two asleep": (6 * 3600, 30, "chatter", dict(hour=23.0)),
    "hot day, cooling lost, pet at home": (6 * 3600, 30, ev(faults={"heatpump": "dead"}), dict(t_out=40, t_room=27.0, hour=6.0, knob="AWAY", people=0)),
    "hot day, battery runs low, pet at home": (12 * 3600, 30, None, dict(t_out=40, t_room=27.0, hour=6.0, knob="AWAY", people=0, soc=.3)),
    "hottest day in Phoenix, no sun on the panels, aged battery": (18 * 3600, 60, None, dict(t_out=phoenix, t_room=25.0, hour=5.0, soc=1.0, health=.8, knob="AWAY", people=0)),
    "hottest day in Phoenix": (24 * 3600, 60, None, dict(t_out=phoenix, t_room=25.0, hour=5.0, soc=.8, sun_w=daily)),
    "hottest day in Phoenix, false smoke alarm, pet at home": (12 * 3600, 60, "brief smoke", dict(t_out=phoenix, t_room=25.0, hour=9.0, knob="AWAY", people=0, soc=1.0, sun_w=daily)),
    "hottest day in Phoenix, smoke alarm stuck on, pet at home": (12 * 3600, 60, ev(smoke_at={1: True}), dict(t_out=phoenix, t_room=25.0, hour=9.0, knob="AWAY", people=0, soc=1.0, sun_w=daily)),
    "coldest day in Minneapolis": (24 * 3600, 60, None, dict(t_out=minneapolis, hour=20.0, soc=.9)),
    "-10 C, smoke alarm stuck on, nobody home": (12 * 3600, 60, ev(smoke_at={1: True}), dict(t_out=-10, knob="AWAY", people=0, soc=1.0)),
    "coldest day in Minneapolis, false smoke alarm, plugged in, pet at home": (48 * 3600, 60, "brief smoke", dict(t_out=minneapolis, hour=20.0, knob="AWAY", people=0, shore=1500.0)),
    "strict saver for two days, -10 C": (48 * 3600, 60, ev(strict=True), dict(t_out=-10, knob="SAVER", soc=1.0)),
    "carbon monoxide, two asleep": (3 * 3600, 5, ev(co=True), dict(hour=23.0)),
    "low carbon monoxide, 12 ppm, two asleep": (3 * 3600, 5, ev(co_ppm=12.0), dict(hour=23.0)),
    "one smoke sensor after three quiet hours, they stay": (4 * 3600, 20, "late smoke", dict(hour=20.0, t_out=0, obey=False)),
    "water in the battery case, two asleep": (1800, 5, ev(batt_wet=True), dict(hour=23.0)),
    "a battery half drops out, two asleep": (1800, 5, ev(faults={"half_a": "dead"}), dict(hour=23.0)),
    "power gone for ten minutes, two asleep, they stay": (3 * 3600, 10, "blackout", dict(hour=23.0, obey=False)),
    "climate unit dies at night, -5 C, server asks for Away, they stay": (6 * 3600, 30, ev(faults={"heatpump": "dead"}), dict(t_out=-5, hour=23.0, knob="AUTO", ask="AWAY", shore=1500.0, obey=False)),
    "cold night, battery at a third, -5 C, they stay": (7 * 3600, 30, None, dict(t_out=-5, hour=23.0, soc=.36, obey=False)),
    "cooling lost on a hot day, they stay": (4 * 3600, 20, ev(faults={"heatpump": "dead"}), dict(t_out=38, t_room=26.0, hour=11.0, soc=1.0, sun_w=noon, obey=False)),
    "a wheel catches fire, two asleep": (900, 1, ev(under={"air": {**COOL, "left_rear": 90.0}}), dict(hour=23.0)),
    "a wheel on the door side catches fire and heats the battery, two asleep": (900, 1, ev(under={"air": {**COOL, "right_rear": 90.0}, "loops": {"A": True, "B": False}}), dict(hour=23.0)),
    "a cell at 46 C, two at home, nobody presses anything": (3600, 5, ev(cell_over=30.0), dict(hour=14.0, t_out=16, t_batt=16.0)),
    "heat under a battery half, two at home": (900, 1, ev(under={"loops": {"A": False, "B": True}}, door_fan=True), dict(hour=12.0)),
    "strong wind at night, forecast was calm": (3600, 5, ev(wind=13.0), dict(hour=23.0, obey=False)),
    "the bed door falls shut by itself, two asleep": (3 * 3600, 5, ev(door_fault=True), dict(hour=23.0, obey=False)),
    "smoke in the closed garden, two asleep": (900, 1, ev(smoke_at={"garden": True}), dict(hour=23.0)),
    "cooking on a hot day, garden unit wanted": (3600, 2, None, dict(hour=12.0, t_out=35, t_room=25.0, soc=1.0, sun_w=noon, cooking=True)),
    "the dosing machine rejects a lot": (2 * 3600, 5, ev(reject=1.0), dict(hour=12.0)),
    "the frame turns live in strong wind": (900, 1, ev(frame_v=230.0, wind=14.0), dict(hour=23.0, shore=1500.0, obey=False)),
    "the frame turns live on shore power": (900, 1, ev(frame_v=230.0), dict(hour=23.0, shore=1500.0)),
    "a cell at 46 C in the sun": (1800, 2, ev(cell_over=30.0), dict(hour=12.0, t_out=16, t_batt=16.0, soc=.5, sun_w=noon)),
    "a cell at 54 C, two asleep": (900, 1, ev(cell_over=38.5), dict(hour=23.0, t_out=16, t_batt=16.0)),
    "a gas fan dies, two asleep": (1800, 5, ev(faults={"tray_g1": "dead"}), dict(hour=23.0, obey=False)),
    "a hot garden with the lamps on": (4 * 3600, 20, None, dict(hour=11.0, t_out=33, t_room=27.0, soc=1.0, sun_w=noon)),
    "refrigerant leak at night, two asleep": (900, 1, ev(refr={"rooms": True}), dict(hour=23.0)),
    "a battery box trips with code 6, somebody presses START": (900, 1, "trip 6", dict(hour=12.0, t_out=15, shore=1500.0)),
    "a battery box trips with code 8 twice, somebody presses START each time": (1800, 1, "trip 8", dict(hour=12.0, t_out=15, shore=1500.0)),
    "a gas fan that comes and goes": (3600, 1, "weak fan", dict(hour=12.0, t_out=8, obey=False)),
    "the frame turns live in a cold night on a low battery": (1800, 5, ev(frame_v=230.0), dict(hour=2.0, t_out=7, soc=.17, obey=False)),
    "strong wind while the bed door falls shut": (900, 1, ev(wind=14.0, door_fault=True), dict(hour=23.0, obey=False)),
    "monthly test of a smoke alarm, by the card": (1500, 1, "test", dict(hour=11.0, t_out=15)),
    "real smoke during the test of a smoke alarm": (1500, 1, "test, smoke", dict(hour=11.0, t_out=15)),
    "real smoke at the bed under the press of a test in the rooms": (1500, 1, "test, smoke elsewhere", dict(hour=11.0, t_out=15)),
    "damp garden at 5 C, the rear tank is full": (3600, 5, ev(drain_full={"garden": True}, rh=.62), dict(hour=10.0, t_out=5, soc=1.0, sun_w=lambda now: 2000.0)),
    "warm day, the rooms unit's funnel is full": (3600, 5, ev(drain_full={"rooms": True}), dict(hour=12.0, t_out=30, t_room=27.0, soc=1.0, sun_w=lambda now: 2500.0)),
    "warm evening, the funnel is full, then frost": (12 * 3600, 20, ev(drain_full={"rooms": True}), dict(hour=19.0, t_out=lambda now: 18 - 2.5 * max(0, now / 3600 % 24 - 19 if now / 3600 % 24 >= 19 else now / 3600 % 24 + 5), t_room=26.5)),
    "the rooms unit rests, the garden unit is dead behind a wire that says fine": (8 * 3600, 20, lambda h: (h.drain_full.update(rooms=True), h.faults.update(garden_unit="dead", gu_ok=True)), dict(hour=22.0, t_out=12.0, shore=1500.0, soc=1.0)),
    "a hose at the inlet, the tank a third full": (4 * 3600, 5, lambda h: (setattr(h, "shore_water", True), h.level.update(fresh=.33)), dict(hour=12.0)),
    "a gust of 16 m/s is forecast at noon": (1800, 5, ev(forecast_gust=16.0, storm_due=True), dict(hour=12.0, obey=False)),
    "a gust of 16 m/s is forecast at night": (1800, 5, ev(forecast_gust=16.0, storm_due=True), dict(shore=1500.0, hour=1.0, obey=False)),
    "a gust of 16 m/s is forecast, then the server falls silent": (6 * 3600, 10, "forecast, dead server", dict(hour=12.0, obey=False)),
    "a gust of 13 m/s is forecast, five straps, a live frame": (900, 5, ev(forecast_gust=13.0, straps=5, frame_v=230.0), dict(hour=12.0, obey=False)),
    "smoke at night while a gust of 16 m/s is forecast": (900, 5, ev(forecast_gust=16.0, storm_due=True, smoke_at={2: True}), dict(shore=1500.0, hour=1.0, obey=False)),
    "a cell at 54 C in a warm pack, late in the evening": (900, 1, ev(cell_over=10.0), dict(hour=21.0, t_out=30, t_batt=44.0)),
    "a cell at 54 C in a warm pack, two asleep": (900, 1, ev(cell_over=10.0), dict(hour=23.0, t_out=30, t_batt=44.0)),
    "strong wind at night, then the wind meter dies": (3 * 3600, 5, "gust, dead meter", dict(hour=23.0, obey=False)),
    "a damp garden day": (6 * 3600, 20, None, dict(hour=10.0, t_out=18, t_room=22.0, soc=1.0, sun_w=daily)),
    "a frosty day at the post, the lower tray's cable is dead": (6 * 3600, 30, lambda h: (setattr(h, "obey", False), h.faults.update(cable_low="dead")), dict(hour=9.0, t_out=-8, soc=1.0, shore=1500.0)),
    "five mild days": (5 * 86400, 120, None, dict(t_out=mild, sun_w=daily)),
}
# one untrue condition for every line of the departure list
UNTRUE = {f"{k} not so": (lambda h, k=k: h.is_so.__setitem__(k, False)) for k in (*L.LATCHES, *(x for x in L.STATES if x not in ("heater_cold", "water_shut")))}
UNTRUE.update({"100 kg over the cap": lambda h: setattr(h, "cargo", H.CAP + 100 - h.mass()), "100 kg over, 150 kg loaded since the ticket": lambda h: (setattr(h, "cargo", H.CAP + 100 - h.mass()), setattr(h, "ticket", H.EMPTY_KG + h.cargo - 150)),
                   "hitch too light": lambda h: setattr(h, "pin_share", .14), "hitch just too light": lambda h: setattr(h, "pin_share", .187), "hitch too heavy": lambda h: setattr(h, "pin_share", .26), "hitch just too heavy": lambda h: setattr(h, "pin_share", 1230 / h.mass()), "truck too weak": lambda h: setattr(h, "payload", 900.0), "truck too weak only with its load": lambda h: setattr(h, "payload", 1700.0),
                   "27 L in the waste tank": lambda h: h.level.update(waste=27 / H.TANK["waste"], garden=0, fresh=0), "burner still hot": lambda h: setattr(h, "hot", 1e5),
                   **{f"{k} tank full": (lambda h, k=k: h.level.__setitem__(k, .95)) for k in L.TANKS}, "a gust of 11 m/s": lambda h: setattr(h, "wind", 11.0), "a gust of 11 m/s, then calm": lambda h: (setattr(h, "wind", 11.0), h.step(1), setattr(h, "wind", 2.0)), "a storm forecast for the trip": lambda h: setattr(h, "trip_gust", 14.0), **{f"{L.STOWED[k]}: not so": (lambda h, k=k: h.is_so.__setitem__(k, False)) for k in L.STOWED}, "a strap still on": lambda h: (setattr(h, "straps", 1), h.is_so.__setitem__("strap_1", False)),
                   "fire board on a weak battery": lambda h: setattr(h, "under_batt", False), "a cell at 43 C": lambda h: setattr(h, "cell_over", 43.0 - h.t_batt), "a cell at 46 C": lambda h: setattr(h, "cell_over", 46.0 - h.t_batt), "a cell was at 46 C": lambda h: (setattr(h, "cell_over", 46.0 - h.t_batt), h.run(2), setattr(h, "cell_over", 0.0)),
                   "smoke": lambda h: setattr(h, "smoke", True), "smoke, over and reset": lambda h: (setattr(h, "smoke", True), h.run(3), setattr(h, "smoke", False), h.run(2), h.btn.update(alarm=True), h.run(2), h.btn.update(alarm=False)), "a wheel burns": lambda h: h.under["air"].update(left_rear=90.0), "refrigerant leaks": lambda h: h.refr.update(rooms=True), "battery gas ": lambda h: setattr(h, "batt_gas", True), "carbon monoxide ": lambda h: setattr(h, "co", True), "water in a battery": lambda h: setattr(h, "batt_wet", True), "the frame is live": lambda h: setattr(h, "frame_v", 230.0), "the house tilts": lambda h: setattr(h, "tilted", True),
                   "water on the floor": lambda h: h.leak.update(bath=.6) or setattr(h, "spill", 1.0) or setattr(h, "lost", 1.0), "stale air in the house": lambda h: (setattr(h, "co2", 6000.0), setattr(h, "bed", 6000.0)), "the forecast is four hours old": lambda h: setattr(h, "trip_gust_h", 4.0), "no forecast": lambda h: setattr(h, "trip_gust", None), "fire board not tested for two days": lambda h: setattr(h, "fire_test_t", h.now - 48 * 3600) or h.faults.update(under_test_h=48.0),
                   UNTRUE_BY_HAND: lambda h: (setattr(h, "confirm", ()), h.nvm["TRV"].update(by_hand=[]), h.nvm["PNL"].update(by_hand=[]))})


OLD = len(L.LATCHES) + len([x for x in L.STATES if x not in ("heater_cold", "water_shut")]) + 10 + len(L.TANKS)
SLOW = set(list(UNTRUE)[OLD:-1])      # the lines of SAF-50 have 10 seconds, everything before them and the list confirmed by hand have one


def tripping(h, code, at):
    """Battery A drops out by itself at the seconds `at`, and somebody holds START for three seconds every minute."""
    t = h.now - h.start; h.cut = True; h.trip_code["a"] = code
    if any(a <= t < a + 1 for a in at): h.on["a"] = False
    h.btn["start"] = t % 60 < 3


def testing(h, smoke=False, name="smoke_2"):
    """The planned test as the card tells it: switch on, press and confirm for five seconds, reset so that the fans run again, switch back, ten silent minutes, one press of the reset. `smoke`: real smoke comes in the third of those minutes and goes again."""
    t = h.now - h.start - 310; h.test_open = name if 0 <= t < 40 else None; h.test_button = name if 10 <= t < 15 else None; h.test_press = 9 <= t < 15; h.btn["alarm"] = 20 <= t < 23 or 700 <= t < 703
    if smoke: h.smoke = 180 <= t < 240


def one(job):
    who, how, faults, demand, second = job; L.SECOND_OPINION = second; f = dict(faults)
    if demand.startswith("leaving: "):
        h = trip(); h.run(20); h.faults = f; h.run(4); what = demand[9:]
        if what != "all in order": UNTRUE[what](h)
        ready = 0
        for i in range(25): h.step(1); ready += h.act["ready"] and i >= (10 if what in SLOW else 1)      # SAF-50: dark within 10 seconds. The older lines go dark at once
        start = 0
    else:
        secs, dt, event, st = DEMANDS[demand]; start = st.get("hour", 0) * 3600
        if "hidden" in demand or "tank leaks" in demand: f["hidden_leak"] = True
        st = dict(st); shore = st.pop("shore", 0); cooking = st.pop("cooking", False); obey = st.pop("obey", True)
        if shore: st["sun_w"] = lambda now: shore
        h = H.House(**st); h.shore = bool(shore); h.obey = obey; h.win["desk"] = cooking; h.btn.update(hood=cooking, hob=cooking); h.run(60 if dt < 60 else 120, dt); h.btn["hob"] = False; h.faults = f; h.run(240, dt); ready = 0
        each = {"hands": lambda x: x.tap.update(kitchen=(x.now - x.start) % 90 < 15), "chatter": lambda x: x.smoke_at.__setitem__(1, (x.now - x.start) % 1500 > 60), "brief smoke": lambda x: x.smoke_at.__setitem__(1, x.now - x.start < 900), "late smoke": lambda x: x.smoke_at.__setitem__(1, x.now - x.start > 10800),
                "trip 6": lambda x: tripping(x, 6, (310,)), "trip 8": lambda x: tripping(x, 8, (310, 900)), "weak fan": lambda x: x.faults.__setitem__("tray_r2", "dead") if (x.now - x.start) % 30 < 27 else x.faults.pop("tray_r2", None),
                "forecast, dead server": lambda x: (setattr(x, "forecast_gust", 16.0 if x.now - x.start < 600 else None), setattr(x, "storm_due", True)), "test": testing, "test, smoke": lambda x: testing(x, True), "test, smoke elsewhere": lambda x: (testing(x), x.smoke_at.__setitem__(4, 322 <= x.now - x.start < 330)), "gust, dead meter": lambda x: (setattr(x, "wind", 13.0 if 310 <= x.now - x.start else 2.0), x.faults.update(wind=None) if x.now - x.start > 400 else None),
                "blackout": lambda x: (setattr(x, "cut", True), x.on.update(dict.fromkeys("ab", not 600 <= x.now - x.start < 1200))) if 600 <= x.now - x.start < 1300 else None}.get(event) if isinstance(event, str) else None
        if event and not each: event(h)
        h.run(secs - 300, dt, each)
    return dict(part=who, fault=how, demand=demand, broken_rule="; ".join(h.harm), at_s="; ".join(str(round(v - start)) for v in h.harm.values()), leaked_l=round(h.lost, 2), room_c=round(h.t_room, 1), co2=round(h.co2), battery=round(h.soc, 2), burner_starts=h.starts, ready=bool(ready), alarm=bool(h.act["buzzer"] or h.act["siren"] or h.act["danger"] or h.act["air_alarm"] or h.act["door_alarm"] or h.act["frame_alarm"] or h.text_t is not None))


def trip(**k):
    h = H.House(knob="TRAVEL", people=0, **k); h.level = {"fresh": .01, "grey": 0, "waste": 0, "garden": 24 / H.TANK["garden"]}; h.confirm = L.BY_HAND; return h


def travel_signal(k): return k.endswith(("_yes", "_no")) or k.startswith(("load_l", "load_r", "load_p", "lvl_", "low_", "ticket", "truck", "km_h", "knob", "forecast_wind", "trip_gust", "under_", "cell_", "box_quiet", "heat_quiet", "box_clean", "tilt_ok", "straps_on", "frame_live", "co2_", "co_low_", "batt_t_")) or k in (*L.ALARMS, "wind", "smoke_fault", "refr_fault", "batt_wet_a")


def follow_parent():
    """A worker whose parent is gone ends by itself, so a stopped run leaves nothing behind."""
    p = multiprocessing.parent_process()
    if p: threading.Thread(target=lambda: (p.join(), os._exit(1)), daemon=True).start()


def saved(jobs, name):
    """Runs the jobs and keeps each finished group on disk, so that a stopped run goes on where it was."""
    files = [HERE / "control_faults.py", HERE / "control_house.py", *(L.ROOT / x for x in ("software/control/logic.py", "software/control/under_house.py", "software/control/flash_code.py", "software/control/alarm_test.py", "software/control/settings.yaml", "params/th01.yaml"))]
    stamp = hashlib.sha256(b"".join(f.read_bytes() for f in files) + repr([(j[0], j[1], j[3], j[4]) for j in jobs]).encode()).hexdigest(); part = HERE / f"{name}.part"; done = {}
    if part.exists():
        lines = part.read_text(encoding="utf-8").splitlines()
        if lines and lines[0] == stamp:
            for x in lines[1:]:
                try: i, row = json.loads(x); done[i] = row
                except ValueError: break                                      # cut off in the middle of a line
    left = [i for i in range(len(jobs)) if i not in done]; print(f"{name}: {len(done)} cases kept, {len(left)} to run", flush=True)
    with open(part, "w", encoding="utf-8") as fh, ProcessPoolExecutor(WORKERS, initializer=follow_parent) as ex:
        fh.write(stamp + "\n"); fh.writelines(json.dumps([i, r]) + "\n" for i, r in done.items()); fh.flush()
        for n, (i, r) in enumerate(zip(left, ex.map(one, [jobs[i] for i in left], chunksize=25)), 1):
            done[i] = r; fh.write(json.dumps([i, r]) + "\n")
            if r["broken_rule"]: print("  ", r["part"], "|", r["fault"], "|", r["demand"], "->", r["broken_rule"], "" if r["alarm"] else "SILENT", flush=True)
            if n % 500 == 0: fh.flush(); print(f"{name}: {len(done)} of {len(jobs)}", flush=True)
    return [done[i] for i in range(len(jobs))]


def told(rule): return any(w in rule for w in ("nobody is told", "nobody told", "nobody is sent", "nobody wakes", "nobody is woken", "no alarm", "no siren", "READY", "one text says"))      # rules about people hearing the right thing: broken, they were misled or left alone, whatever else sounded


WORKERS = 5 if len(sys.argv) < 2 or "--workers" not in sys.argv else int(sys.argv[sys.argv.index("--workers") + 1])
def all_jobs(second=True, only=""):
    trips = ["leaving: all in order"] + [f"leaving: {k}" for k in UNTRUE]
    jobs = [("none", "-", {}, d, second) for d in [*DEMANDS, *trips]] + [(*f, d, second) for g in (controller_faults, hardware_faults, later_faults, lock_faults) for f in g() for d in [*DEMANDS, *trips]]
    if second: jobs += [(*f, d, second) for f in sensor_faults() if not f[0].endswith(("_yes", "_no")) for d in DEMANDS] + [(*f, d, second) for f in sensor_faults(travel_signal) for d in trips] + [(*f, d, second) for f in line_faults() for d in trips]
    if only: jobs = [j for j in jobs if only in j[3]]
    return jobs


def matrix(second, only=""): return saved(all_jobs(second, only), "only" if only else "matrix" if second else "matrix_without")


# ---------------------------------------------------------------- stories of section 6.4
def sun(peak): return lambda now: daily(now) * peak / 4000


def swing(mean, amp): return lambda now: mean - amp * math.cos((now / 3600 % 24 - 3) / 24 * 2 * math.pi)


def showers(h):
    t = h.now % 86400; h.tap["bath"] = 25500 < t < 25700 or 26700 < t < 26900; h.tap["kitchen"] = 68400 < t < 68600 or 69000 < t < 69200
    if t < 60 or max(h.level["waste"], h.level["grey"]) > .85: h.level.update(waste=.3, grey=.3, fresh=.8)


def story(job):
    name, dt = job; lo = [99.]; hi = [-99.]; soc = [1.]; co = [0.]; seen = set(); modes = []
    def note(h):
        if h.bus.d.get("strict", (0, 0))[0] and not hasattr(h, "strict_at"): h.strict_at = h.now
        if not hasattr(h, "low_at") and any("outside power needed" in a for a in h.bus.d.get("alarms", ([], 0))[0]): h.low_at = h.now
        lo[0] = min(lo[0], h.t_room); hi[0] = max(hi[0], h.t_room); soc[0] = min(soc[0], h.soc); co[0] = max(co[0], h.co2); seen.update(h.bus.d.get("alarms", ([], 0))[0]); m = h.bus.d.get("mode", ("", 0))[0]
        if not modes or modes[-1] != m: modes.append(m)
    def go(h, days, extra=None): return h.run(days * 86400, dt, lambda x: (note(x), extra and extra(x)))
    if name == "30 days, no internet and no home server": h = go(H.House(t_out=swing(12, 6), sun_w=sun(4000), server=False, knob="AUTO"), 30, showers)
    if name == "the same 30 days with the server": h = go(H.House(t_out=swing(12, 6), sun_w=sun(4000), server=True, ask="HOME", knob="AUTO"), 30, showers)
    if name == "72 hours without sun, Energy saver": h = go(H.House(t_out=swing(8, 4), soc=1.0, knob="SAVER"), 3)
    if name == "72 hours without sun, strict saver chosen at once, -20 C": h = H.House(t_out=-20, soc=1.0, knob="SAVER"); h.strict = True; go(h, 3)
    if name == "72 hours without sun, Energy saver, up to 41 C outside": h = go(H.House(t_out=swing(33, 8), soc=1.0, knob="SAVER"), 3)
    if name == "72 hours without sun, Energy saver, -20 C": h = go(H.House(t_out=-20, soc=1.0, knob="SAVER"), 3)
    if name == "climate controller dies at 3 a.m., -20 C":
        h = H.House(t_out=-20, hour=23, soc=.9); go(h, 4 / 24); h.faults = {"CLM": "unplugged"}; go(h, 5 / 24)
    if name == "all controllers and the server die at 3 a.m., -20 C":
        h = H.House(t_out=-20, hour=23, soc=.9); go(h, 4 / 24); h.faults = {n: "unplugged" for n in L.CONTROLLERS}; go(h, 5 / 24)
    if name == "six guests, wet evening":
        h = H.House(t_out=8, hour=18, people=6); go(h, 4 / 24)
    if name == "heat wave, nobody home, cooling lost": h = H.House(t_out=swing(33, 8), sun_w=sun(4500), knob="AWAY", people=0, hour=0); h.faults = {"heatpump": "dead"}; go(h, 3)
    if name == "coldest week, snow on the panels": h = H.House(t_out=swing(-22, 5), knob="WINTER", soc=.95); go(h, 7)
    if name == "coldest week, plugged in": h = H.House(t_out=swing(-22, 5), knob="WINTER", soc=.95, sun_w=lambda now: 1500.); h.shore = True; go(h, 7)
    if name == "moving 300 km, a latch opens on the way, then rain at 2 C":
        h = H.House(t_out=2, hour=8, people=0); said = []
        def tell(x):
            note(x)
            for a in x.bus.d.get("trv_alarm", ([], 0))[0]: said.append((x.now, a))
        h.run(1800, 5, tell); h.knob = "TRAVEL"; h.level = {"fresh": .01, "grey": 0, "waste": 0, "garden": 24 / H.TANK["garden"]}; h.run(300, 5, tell); steps_ok = [not h.act["ready"]]     # nobody has confirmed yet
        h.confirm = L.BY_HAND; h.stow(True); h.run(60, 5, tell); steps_ok.append(h.act["ready"]); h.km_h = 88; h.run(3600, 5, tell); steps_ok.append(not said); h.is_so["panel_rack_a"] = False; h.run(10, 5, tell); steps_ok.append(bool(said) and "panel rack a" in said[-1][1])
        h.km_h = 0; h.is_so["panel_rack_a"] = True; h.run(600, 5, tell); h.km_h = 88; h.run(3 * 3600, 5, tell); h.km_h = 0; h.confirm = (); h.level.update(fresh=.8, garden=.8); h.knob = "ARRIVAL"; h.people = 2; h.leak = {"bath": .2}; h.faults["hidden_leak"] = True; h.run(300, 5, tell); steps_ok.append(not h.act["water"])
        h.leak = {}; h.btn["water"] = True; h.run(10, 5, tell); h.btn = {}; h.run(1200, 5, tell); steps_ok.append(h.act["water"]); h.knob = "HOME"; h.run(7200, 5, tell); steps_ok.append(h.t_room > 18); seen.add(f"steps as expected: {sum(steps_ok)} of {len(steps_ok)}")
    if name == "72 hours without sun, Energy saver, battery aged to 80%": h = go(H.House(t_out=swing(8, 4), soc=1.0, knob="SAVER", health=.8), 3)
    if h.text_t is not None: seen.add(f"first message to people who are out after {(h.text_t - h.start) / 3600:.1f} h")
    low = getattr(h, "low_at", None); empty = h.harm.get("a battery half is flat and cut off"); said_strict = getattr(h, "strict_at", None)
    if said_strict is not None: seen.add(f"strict saver began after {(said_strict - h.start) / 3600:.0f} h")
    if low and empty: seen.add(f"outside power was called for {(empty - low) / 3600:.0f} h before it was empty")
    return dict(story=name, broken_rules="; ".join(f"{k} after {(v - h.start) / 3600:.0f} h" for k, v in h.harm.items()), room_low_c=round(lo[0], 1), room_high_c=round(hi[0], 1), fuel_left_pct=round(100 * h.fuel), burner_starts=h.starts, battery_low_pct=round(100 * soc[0], 1), co2_high=round(co[0]), modes=" > ".join(modes), alarms=" | ".join(sorted(seen)))


STORIES = ["30 days, no internet and no home server", "the same 30 days with the server", "72 hours without sun, Energy saver", "72 hours without sun, Energy saver, battery aged to 80%", "72 hours without sun, Energy saver, -20 C", "72 hours without sun, strict saver chosen at once, -20 C", "72 hours without sun, Energy saver, up to 41 C outside", "climate controller dies at 3 a.m., -20 C", "all controllers and the server die at 3 a.m., -20 C",
           "six guests, wet evening", "heat wave, nobody home, cooling lost", "coldest week, snow on the panels", "coldest week, plugged in", "moving 300 km, a latch opens on the way, then rain at 2 C"]


def attack(n=20000, seed=1):
    """Random and hostile messages at the gateway: only the three harmless mode requests from the server's own link may pass."""
    r = random.Random(seed); words = list(L.CFG["modes"]) + ["", None, 7, "reset", "open", ["HOME"], {"a": 1}]; keys = ["server_ask", "mode", "shed", "main_valve", "btn_reset", "ready", "levels", "leak"]; got = set(); wrong = 0
    for _ in range(n):
        m = {r.choice(keys): r.choice(words) for _ in range(r.randint(0, 3))}; link = r.choice(["server", "guest", "home", "internet", ""])
        try: ok = L.gateway(m, link)
        except TypeError: ok = "crash"
        if ok: got.add(str(ok)); wrong += link != "server" or ok == "crash"
    return {"messages": n, "passed_kinds": sorted(got), "wrongly_passed": wrong}


def save(name, rows):
    with open(HERE / name, "w", newline="", encoding="utf-8") as fh: w = csv.DictWriter(fh, rows[0]); w.writeheader(); w.writerows(rows)


def main():
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else ""; second = "--no-second-opinion" not in sys.argv; rows = matrix(second, only); bad = [r for r in rows if r["broken_rule"]]
    print(f"{len(rows)} cases, second opinion {'on' if second else 'off'}, {len(bad)} break a rule")
    for r in bad[:60]: print("  ", r["part"], "|", r["fault"], "|", r["demand"], "->", r["broken_rule"], r["at_s"], "alarm" if r["alarm"] else "SILENT")
    alone = {r["demand"]: set(r["broken_rule"].split("; ")) - {""} for r in rows if r["part"] == "none"}; more = [r for r in bad if not set(r["broken_rule"].split("; ")) <= alone[r["demand"]]]
    print("broken without any fault:", {k: sorted(v) for k, v in alone.items() if v}); print(f"cases in which a fault breaks a rule that the house keeps without it: {len(more)}, silent: {sum(not r['alarm'] for r in more)}")
    if only: return
    base = [r for r in rows if r["part"] == "none"]; ok_trip = [r for r in rows if r["demand"] == "leaving: all in order"]
    print("without any fault:", [(r["demand"], r["ready"]) for r in base if r["demand"] == "leaving: all in order"]); print(f"a fault keeps the lamp dark although all is in order: {sum(not r['ready'] for r in ok_trip)} of {len(ok_trip)}")
    assert next(r["ready"] for r in base if r["demand"] == "leaving: all in order"), "the lamp must light when all is in order, or the lamp tests prove nothing"
    if not second: save("matrix_without_second_opinion.csv", bad or rows[:1]); return
    with ProcessPoolExecutor(5) as ex: st = list(ex.map(story, [(s, 30) for s in STORIES])); fine = list(ex.map(story, [(s, 10) for s in STORIES[2:]]))
    for r in st: print(r)
    drift = max(abs(a[k] - b[k]) for a, b in zip(st[2:], fine) for k in ("room_low_c", "room_high_c", "battery_low_pct", "fuel_left_pct"))
    for a, b in zip(st[2:], fine): print("  ", a["story"], [(a[k], b[k]) for k in ("room_low_c", "room_high_c", "battery_low_pct", "burner_starts")])
    print("30 s against 10 s steps, largest change in room C or battery points:", round(drift, 2))
    save("matrix.csv", rows); save("stories.csv", st); a = attack(); print(a)
    json.dump({"cases": len(rows), "breaking": len(bad), "breaking_only_by_the_fault": len(more), "of_these_silent": sum(not r["alarm"] for r in more), "broken_without_any_fault": {k: sorted(v) for k, v in alone.items() if v}, "lamp_dark_for_no_reason": [sum(not r["ready"] for r in ok_trip), len(ok_trip)], "step_check": drift, "attack": a, "cap_kg": H.P["limits"]["loaded_mass"]["value"]}, open(HERE / "results.json", "w"), indent=1)


if __name__ == "__main__": main()
