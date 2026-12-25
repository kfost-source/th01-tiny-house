# SPDX-License-Identifier: GPL-3.0-or-later
"""A simulated TH-01 for testing the control logic: rooms, air, water, battery, tanks, and the hard-wired safety layer.
Simple on purpose: it answers "does the house stay safe", not "how much energy". Numbers are ASSUMED unless marked.
Every hard-wired part named relay_*, timer_* or thermostat_* can be broken through `faults`."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "software/control"))
import logic as L, under_house  # noqa: E402
P, C = L.PARAMS, L.CFG

UA, C_ROOM, C_MASS, H_MASS = 35.0, 1.0e6, 2.5e6, 150.0        # W/K, J/K, J/K, W/K: sim/moisture/house.py
VOL = P["air"]["volume"]["value"] * 1000                      # L of air
E_KWH = P["power"]["battery_nominal"]["value"]
LAMPS_W = P["energy_full"]["garden_lights"]["value"] / 16 * 1000; LAMP_SHARE = {"a": .4, "b": .6}; SUN_SHARE = {"a": .4, "b": .6}      # DEC-024: each half has its own bank and its own panels
# average W of a day on each half, DEC-024: 8.1 kWh/day in Energy saver and 4.4 in the strict saver, climate machines, lamps and frost warmers not counted
ESSENTIAL_W, FRIDGE_W = {"a": 46.0, "b": 38.0}, 29.0
SERVER_W, STARLINK_W, HOT_W, SOCKETS_W, HOB_W, OTHER_W = 15.0, 30.0, 71.0, (20.0, 5.0), (42.0, 12.0), {"a": 3.0, "b": 13.0}      # pairs: normal and strict
VESSEL, METER_LAG, FILL_L_MIN = 1.6, 2.0, 8.0                  # L that the pressure tank gives with the pump off; s; shore water into the drinking tank
LAST = .05                                                    # a voltage relay opens that half's contactor here
FUEL_KWH = 40.0                                               # heat in the 5 L on board: 5.9 L gave 48 kWh in DEC-017
VOLTS = [(0, 44.8), (.05, 48.5), (.1, 50.2), (.2, 51.2), (.5, 52.4), (.9, 53.2), (1, 53.6)]      # 16 cells in series, lightly loaded; shape ASSUMED
TANK, CAP = L.TANKS, P["limits"]["loaded_mass"]["value"]
EMPTY_KG = .90 * CAP                                          # house with cargo and no water, a share of the cap so that it follows the shared number
LOOP = ("jacks_up", "panels_in", "shore_off")


def volts(soc):
    for (a, u), (b, v) in zip(VOLTS, VOLTS[1:]):
        if soc <= b: return u + (v - u) * (soc - a) / (b - a)
    return VOLTS[-1][1]


def now_lost(h): return h.now - h.lost_t


class View:
    """The bus as seen by a controller whose own clock is behind."""
    def __init__(self, bus, off): self.bus, self.off = bus, off
    def get(self, now, *a, **k): return self.bus.get(now + self.off, *a, **k)


class House:
    def __init__(self, t_out=5.0, people=2, hour=0.0, knob="HOME", soc=0.8, sun_w=lambda now: 0.0, t_room=20.0, t_batt=10.0, server=True, ask=None, health=1.0, faults=()):
        self.now = self.start = hour * 3600.0; self.t_out = t_out if callable(t_out) else (lambda now: t_out)
        self.people, self.sun_w, self.health = people, sun_w, health; self.charge_of = {"a": soc, "b": soc} if not isinstance(soc, dict) else dict(soc); self.on = {"a": True, "b": True}
        self.t_room = self.t_mass = t_room; self.co2 = 800.0; self.rh = .5; self.t_tank = 10.0; self.t_batt = t_batt; self.fuel = 1.0 if C["climate"]["diesel_fitted"] else 0.0
        self.level = {"fresh": .8, "grey": .3, "waste": .3, "garden": .8}
        self.tap = {z: False for z in L.ZONES}; self.leak = {}; self.spill = self.lost = 0.0; self.leak_t0 = None; self.drained = set()
        self.smoke = self.co = self.batt_gas = False; self.smoke_at = {i: False for i in (*range(1, 6), "garden")}; self.hob_fire = False; self.key = people == 0 and knob == "AWAY"; self.key_t = self.now - 1e6 if self.key else None; self.key_empty = self.key; self.hand_run = None; self.start_was = True; self.forecast_gust = 5.0; self.co_ppm = 0.0; self.night_switch = self.door_open = self.bed_shut = False; self.co_box = {"rooms": [], "bed": []}; self.co_hour = {k: L.Held() for k in ("rooms", "bed")}; self.co_fast = {k: L.Held() for k in ("rooms", "bed")}; self.door_held = L.Held(); self.asked = L.Held(); self.obey = True; self.gu_ok = True; self.forecast_low = 20.0; self.night_lock = None; self.door_batt = 1.0; self.siren_held = L.Held(); self.smoke_out = self.out_was = False; self.forecast_high = 25.0; self.want_heat = L.Held(); self.hand_pressed = False; self.hob_latched = True; self.spark = False; self.hob_relay = False; self.refr = {"rooms": False, "garden": False}; self.door_fan = self.wet_pad = False; self.quiet = L.Held(); self.many = self.gas_latch = self.refr_latch = self.fan_stop = self.heat_stop = False; self.gas_s = self.air_s = self.hot_s = 0.0; self.knob = knob; self.btn = {}; self.km_h = 0.0; self.confirm = (); self.jam = set()
        self.is_so = {k: True for k in (*L.LATCHES, *L.STATES) if k not in ("heater_cold", "water_shut")}; self.screens = False; self.wind = 2.0; self.t_hot = 62.0; self.g_screen = False; self.bed = 800.0
        self.win = {"desk": False, "lounge": False, "rear": False, "bath": False}; self.pin_share = .19; self.cargo = 0.0; self.ticket = EMPTY_KG; self.payload = 1700.0
        self.faults = dict(faults); self.nvm = {n: {} for n in L.CONTROLLERS}; self.ctl = {n: k(self.nvm[n]) for n, k in L.CONTROLLERS.items()}
        self.bus = L.Bus(); self.out = {n: {} for n in L.CONTROLLERS}; self.kick = dict.fromkeys(L.CONTROLLERS, self.now); self.trips = {n: [] for n in L.CONTROLLERS}; self.off = set(); self.was = dict.fromkeys(L.CONTROLLERS, True)
        self.valve = 0.0; self.leak_relay = self.co_latch = self.lit_was = self.cut = self.dropped = self.stands = self.siren_was = self.reset_was = self.fresh = self.air_latch = self.batt_wet = self.half_out = self.run_dry = False; self.co_fan_s = self.warm_s = self.bare_s = 0.0; self.lv_open = {"a": False, "b": False}; self.server, self.ask = server, ask
        self.no_air = L.Held(); self.no_bed = L.Held(); self.board = under_house.Board(); self.under = {"loops": {"A": True, "B": True}, "air": dict.fromkeys(under_house.WHEELS, 10.0), "hubs": dict.fromkeys(under_house.WHEELS, 12.0)}; self.straps, self.straps_set, self.parked_s = 6, True, 1e6; self.cell_over = 0.0; self.under_s = 0.0; self.timers = {}
        self.door_fault = False; self.bed_held = L.Held(); self.frame_v = 0.0; self.frame_held = L.Held(); self.frame_open = self.fire_latch = self.hob_was = self.g_runs = self.can_cut = self.can_reset_was = False; self.hob_off_t = -1e9; self.hp = "off"; self.can = 0.0; self.can_in = True; self.reject = 0.0; self.stop_fire = [False, False]; h17 = C["climate"]["selfcheck_at"]; self.checked = dict.fromkeys(("gas_test_h", "air_test_h"), self.now - (self.now / 3600 - h17) % 24 * 3600);  self.uneven = L.Held(); self.ex_off = False; self.out1 = 7.5; self.burner_latch = False; self.air_lost, self.lv_held = L.Held(), {"a": L.Held(), "b": L.Held()}; self.smoke_t0 = None; self.burner = self.wall = False; self.hot = 0.0; self.shore = self.shore_water = False; self.vessel = VESSEL; self.seen = [(self.now, dict.fromkeys(L.ZONES, 0.0), 0.0)]; self.fill = 0.0; self.t_lost = {}; self.hand_t0 = None; self.alarmed = False; self.drawn = dict.fromkeys(L.ZONES, 0.0); self.text_t = None; self.lost_t = self.now; self.hp = "off"; self.ac_ok = True; self.garden_wet = self.now; self.frozen = {}; self.act = {}; self.hand = {}
        self.flow = dict.fromkeys(L.ZONES, 0.0); self.main = self.lk = self.co_s = self.frost_w = 0.0; self.air1 = self.air2 = 7.5; self.load = {"a": 150.0, "b": 150.0}; self.charge = {"a": 0.0, "b": 0.0}; self.strict = False; self.harm = {}; self.starts = 0; self.burn_s = self.hp_s = 0.0

    soc = property(lambda self: min(self.charge_of.values()))

    def garden_need(self): return self.knob != "EMERGENCY"

    def truth(self, k): return self.hot <= 0 if k == "heater_cold" else (self.valve == 0 and self.main == 0) if k == "water_shut" else (self.is_so[k] and not self.screens) if k == "screens_in" else self.is_so[k]

    def mass(self): return EMPTY_KG + self.cargo + sum(self.level[k] * v for k, v in TANK.items())

    def smokes(self):
        """Three smoke sensors in the rooms, then two at the bed: True alarm, False clear, None shows a fault. "dead inside" reads clear and shows nothing. Last the 57 C heat sensor by the hob (fire plan): it counts as a fire alarm, but it cannot see that smoke has gone, so it never helps to bring the heating back. Which alarm on the market can do this is open. The very last is the smoke sensor in the closed garden, linked to the others."""
        return [{"stuck on": True, "dead inside": False, "wire broken": None}.get(self.faults.get(f"smoke_{i}"), self.smoke or self.smoke_at[i]) for i in range(1, 6)] + [{"stuck on": True, "dead inside": False, "wire broken": None}.get(self.faults.get("heat_hob"), self.hob_fire)] + [{"stuck on": True, "dead inside": False, "wire broken": None}.get(self.faults.get("smoke_garden"), self.smoke or self.smoke_at["garden"])]

    def fire_outside(self):
        """The truth: something burns or glows under or beside the house."""
        u = C["under_house"]; return not all(self.under["loops"].values()) or any(self.under["air"][w] >= u["air_c"] or self.under["hubs"][w] > u["hub_c"] for w in under_house.WHEELS)

    def leaks(self):
        """Two refrigerant sensors for each climate unit, one in its box and one low in its space: True when one of them sees gas, None when one is dead and the other sees none."""
        r = {}
        for k, v in self.refr.items():
            two = [None if self.faults.get(f"refr_{k}_{i}") == "dead" else False if self.faults.get(f"refr_{k}_{i}") == "dead inside" else v for i in (1, 2)]; r[k] = True if True in two else None if None in two else False
        return r

    def co_seen(self):
        """The two low-level meters, one of them in the bed's supply air."""
        v = max(self.co_ppm, 200.0 if self.co else 0.0); return {k: None if self.faults.get(f"co_meter_{k}") == "dead" else 0.0 if self.faults.get(f"co_meter_{k}") == "reads zero" else v for k in ("rooms", "bed")}

    def hp_able(self): return int(self.ac_ok and self.faults.get("heatpump") != "runs, does nothing")

    def asleep_hours(self): a, b = C["climate"]["night_hours"]; h = self.now / 3600 % 24; return h >= a or h < b

    def night(self):
        """The timer relay, lifted only by the key "house empty", and the switch at the bed, which nothing lifts."""
        return self.night_switch or (not self.key_empty and self.asleep_hours() and self.faults.get("timer_night") != "stuck at day")

    def sense(self):
        """What the sensors see, then what the faults make of it. A fault is None (wire broken), "stuck", ("times", x) or a fixed value."""
        old = [x for x in self.seen if x[0] <= self.now - METER_LAG] or self.seen[:1]; flow, main = old[-1][1:]; self.seen = self.seen[self.seen.index(old[-1]):]
        w = self.spill > .2; where = {"tank": "tanks"}.get(next(iter(self.leak), None), next(iter(self.leak), None)); total = self.mass(); cell = (total * (1 - self.pin_share) - C["travel"]["unsprung_kg"]) / 4
        s = {**{f"{k}_{x}": v for x in "ab" for k, v in (("soc_bms", self.charge_of[x]), ("soc_shunt", self.charge_of[x]), ("cap_kwh", E_KWH * self.health / 2), ("load_w", self.load[x]), ("charge_w", self.charge[x]), ("frost_amps", self.frost_w / 96))},
             "batt_t_own": self.t_batt, "batt_t_ours": self.t_batt, "btn_strict": self.strict,
             "flow_main": main, "flow_fill": self.fill, "wind": self.wind, "screens_down": self.screens, "ac_ok": self.ac_ok, "ac_on": self.hp != "off", "ac_heats": self.hp == "heat", "unit_air_k": 15.0 * {"runs, does nothing": 0, "coil thick with frost": .3}.get(self.faults.get("heatpump"), 1) if self.hp == "heat" else 0.0, "pipe_t": self.t_room - 4, "heater_full": True, "heat_alarm_ok": self.faults.get("heat_alarm") != "dead", "unit_on_b": False, "btn_seen": self.btn.get("seen", False), "hot_tank_t": self.t_hot, "btn_long": self.btn.get("long", False), "garden_flow": self.act.get("flood", False), "volts_a": volts(self.charge_of["a"]), "volts_b": volts(self.charge_of["b"]), "shore_ok": self.shore, "uv_ok": True, "salt_us_cm": 400.0, "tank_t": self.t_tank, "t_room1": self.t_room, "t_room2": self.t_room + .2, "t_room3": self.t_room - .2, "rh_room": self.rh, "rh_garden": .72, "t_garden": self.t_room + 1, "co2_a": self.co2, "co2_b": self.co2 + 20,
             "airflow1": min(self.air1, self.out1), "airflow2": self.air2, "t_out": self.t_out(self.now), "lvl_fuel": self.fuel, "burner_on": self.burner, "bay_shut": True, "knob": self.knob, "road_contact": self.knob == "TRAVEL", "km_h": self.km_h,
             "ticket_kg": self.ticket, "ticket_age_days": 20, "truck_payload_kg": self.payload, "truck_people_kg": 300, "smoke": True in self.smokes() or self.smokes()[:3].count(None) > 1 or self.smokes()[3:].count(None) > 1, "smoke_fault": None in self.smokes(), "night": self.night(), **{f"co_low_{k}": v for k, v in self.co_seen().items()}, **{f"{k}_{i}": v for k, v in (("win_bath", self.win["bath"]), ("door", self.door_open)) for i in (1, 2)}, "co": self.co, "batt_gas": self.batt_gas, "cell_max_a": self.t_batt + self.cell_over, "cell_max_b": self.t_batt, "straps_on": self.straps, "straps_set": self.straps_set, "parked_s": self.parked_s, "under_faults": self.act.get("under", {}).get("night_no", []), "fire_out": any(self.stop_fire), "fire_text": (self.act.get("under", {}).get("text") or [None])[0],
             "bed_door_shut": self.bed_shut, "frame_live": self.frame_open, "hob_on": bool(self.act.get("hob")), "can_9": self.faults.get("can_float_9") != "stuck low" and self.can >= C["garden"]["can_stop_l"], "can_13": self.faults.get("can_float_13") != "stuck low" and self.can >= C["garden"]["can_cut_l"], "can_in": self.can_in, "can_cut": self.can_cut, **{k: (self.now - t) / 3600 for k, t in self.checked.items()}, "batt_wet_a": self.batt_wet, "batt_wet_b": False, **{f"contactor_{x}_closed": self.on[x] and self.faults.get(f"half_{x}") != "dead" for x in "ab"}, "water_drained": self.run_dry, "airflow_bed": bool(self.act.get("bed_fan", True)), "test_days": 10, "heat_stop": self.heat_stop, **{f"refr_{k}": v is True for k, v in self.leaks().items()}, "refr_fault": None in self.leaks().values(), "gu_ok": self.gu_ok, "forecast_low": self.forecast_low, "forecast_high": self.forecast_high, "smoke_out": self.smoke_out, "co2_bed": {"dead": None, "dead inside": 700.0}.get(self.faults.get("co2_alarm"), self.bed), "dehum_ok": self.faults.get("dehum") != "dead", "night_lock": self.night_lock, "post_lock": None, "forecast_gust": self.forecast_gust, "house_empty": self.key_empty, "burner_hand": self.hand_run is not None, "door_batt": self.door_batt, "load_pin": total * self.pin_share, **{k: cell for k in L.CELLS},
             "btn_water": self.btn.get("water", False), "btn_alarm": bool(self.btn.get("alarm") or self.faults.get("jam_alarm")), "btn_help": self.btn.get("help", False), "btn_confirm": self.confirm}
        for z in L.WET: s[f"wet_{z}"] = w and z == where
        for z in L.ZONES: s[f"flow_{z}"] = flow[z]; s[f"tap_{z}"] = self.tap[z]
        road = {"fresh": .2, "grey": .05, "waste": .05, "garden": .25}
        for k in self.level: s[f"lvl_{k}"] = self.level[k]; s[f"low_{k}"] = self.level[k] <= road[k]
        for k in ("waste", "grey"): s[f"high_{k}"] = self.level[k] > (.92 if k == "waste" else .97)
        for k, v in self.win.items(): s.update({f"win_{k}": v} if k != "bath" else {})
        for k in (*L.LATCHES, *L.STATES): s[f"{k}_yes"] = self.truth(k); s[f"{k}_no"] = not s[f"{k}_yes"]
        for k, f in self.faults.items():
            if k in s: s[k] = self.frozen.setdefault(k, s[k]) if f == "stuck" else (s[k] * f[1] if s[k] is not None else None) if isinstance(f, tuple) and f[0] == "times" else (0.0 if (s[k] or 0) < f[1] else s[k]) if isinstance(f, tuple) and f[0] == "blind" else (s[k] or 0) + f[1] if isinstance(f, tuple) and f[0] == "offset" else f
        s["levels_raw"] = {k: s[f"lvl_{k}"] for k in self.level}
        return s

    def step(self, dt):
        self.now += dt; now = self.now; self.bus.stale = max(C["stale_s"], 2 * dt); s = self.sense(); f = self.faults; dead = lambda k: f.get(k) == "dead"
        # --- software layer
        if self.server and self.ask and f.get("SRV") is None:
            m = L.gateway({"server_ask": self.ask}, "server")
            if m: self.bus.put(now, m)
        for n, c in self.ctl.items():
            how = f.get(n)
            if not any(self.on.values()): continue                                              # no power at all: every controller is dark
            if how in ("unplugged", "frozen") or (isinstance(how, tuple) and how[0] == "reboots" and (now - self.start) % (how[1] + how[2]) >= how[1]): self.t_lost[n] = "gap"; continue        # ("reboots", on, off)
            if isinstance(how, tuple) and how[0] == "reboots":
                if dt > how[1]: self.off.add(n)                                                 # too fast for this time step: three trips have already locked it out
                if self.t_lost.pop(n, None): c = self.ctl[n] = L.CONTROLLERS[n](self.nvm[n])       # a true restart: only the lasting memory is left
            off = 0.0
            if how == ("clock", 0):                                                             # restarted once with its clock at zero
                if n not in self.t_lost: self.t_lost[n] = now; c = self.ctl[n] = L.CONTROLLERS[n](self.nvm[n])
                off = self.t_lost[n]
            out, say = c.step(now - off, s, self.bus if not off else View(self.bus, off))
            if isinstance(how, dict): out = {**out, **how.get("out", {})}; say = {**say, **how.get("say", {})}
            self.out[n] = out; self.kick[n] = now; self.bus.put(now, say)
        # a reset counts only as a fresh press, also in the relays: they are latched "stopped": they need power to stay closed, so a power cut can only stop, never start
        down = bool(self.btn.get("alarm") or f.get("jam_alarm")); self.fresh = down and not self.reset_was; self.reset_was = down
        # --- hard-wired layer: relays and thermostats, no software
        if self.frame_held(now, self.frame_v > C["under_house"]["frame_live_v"], 1) and not dead("frame_meter"): self.frame_open = True      # opens the shore contactor by itself; stays open until a person presses the reset and the frame is quiet
        elif self.fresh and self.frame_v <= C["under_house"]["frame_live_v"]: self.frame_open = False
        if self.frame_open and self.shore: self.shore = False; self.sun_w = lambda now: 0.0
        # the two parts whose silent death would hurt most test themselves once a day
        if now / 3600 % 24 >= C["climate"]["selfcheck_at"] and now / 3600 % 24 < C["climate"]["selfcheck_at"] + max(.1, 2 * dt / 3600):
            if f.get("gas_detector") != "dead inside" and "dead" not in (f.get("gas_contact_1"), f.get("gas_contact_2")): self.checked["gas_test_h"] = now
            if not dead("co2_alarm") and f.get("co2_alarm") != "dead inside": self.checked["air_test_h"] = now
        up = {}
        for n in self.ctl:                                                                      # watchdog relays with a lockout
            up[n] = now - self.kick[n] <= C["watchdog_s"] and f.get(n) != "unplugged"
            if self.was[n] and not up[n]: self.trips[n] = [t for t in self.trips[n] if now - t < C["lockout_s"]] + [now]
            if len(self.trips[n]) >= C["lockout_trips"]: self.off.add(n)
            self.was[n] = up[n]
            if self.fresh: self.off.discard(n); self.trips[n] = []
        if not self.hand.get("main_valve"): self.hand_t0 = None
        elif self.hand_t0 is None: self.hand_t0 = now
        in_time = self.hand_t0 is None or now - self.hand_t0 < C["leak"]["hand_water_s"]
        o = lambda n, k, default: self.hand[k] if k in self.hand and (in_time or k not in ("main_valve", "pump")) else self.out[n].get(k, default) if up[n] and n not in self.off else default
        pnl = lambda k, default: self.out["PNL"].get(k, default) if up["PNL"] and "PNL" not in self.off else default
        for x in "ab":                                                                         # a flat half is cut off, and only a person can start it again, with outside power there
            if self.charge_of[x] <= LAST: self.on[x] = False
            if not self.on[x] and self.btn.get("start") and self.sun_w(now) > 0: self.on[x] = True; self.charge_of[x] = max(self.charge_of[x], LAST + .001)
        half = {x: self.on[x] and not dead(f"half_{x}") for x in "ab"}; self.half_out = not all(half.values())      # a contact on each half says so, on the siren's own battery
        if self.t_room - 4 < C["climate"]["drain_at_c"] and not dead("frost_valve") and self.knob != "TRAVEL": self.run_dry = True      # wax valves near 3 C at the pipes, no power needed; whether the tank empties this way is open, see the water design
        A, B = not dead("feed_A") and half["a"], not dead("feed_B") and half["b"]
        road = lambda pole: f.get(f"relay_road_{pole}", self.knob == "TRAVEL")                   # the knob has one pole for each of water, fan 1, fan 2, heat pump, burner
        wet_real = self.spill > .2 and next(iter(self.leak), None) in (*L.WET, "tank") and not dead("relay_wet")
        if wet_real: self.leak_relay = True
        elif self.btn.get("water") and "water" not in self.jam: self.leak_relay = False
        for x in "ab":
            u = volts(self.charge_of[x]) + (.8 if self.sun_w(now) > 500 else 0)
            self.lv_open[x] = self.lv_held[x](now, u < C["power"]["relay_opens_v"], C["power"]["relay_opens_s"]) or (self.lv_open[x] and u < C["power"]["relay_closes_v"])
        inv = {x: half[x] and not self.spark and not dead(f"inverter_{x}") and o("PWR", f"inverter_{x}", True) for x in "ab"}; comfort = {x: inv[x] and o("PWR", f"comfort_{x}", True) for x in "ab"}; low = self.lv_open      # the voltage relay drops lamps, garden unit, dehumidifier, water heater, hob and kitchen sockets, never the room unit or the room sockets
        # fire outside: a siren board of its own, own battery (SAF-49)
        sensed = {g: {k: f.get(f"under_{g}_{k}", v) for k, v in self.under[g].items()} for g in ("loops", "air", "hubs")}
        und = self.board.step(sensed["loops"], sensed["air"], sensed["hubs"], bool(self.btn.get("alarm") or f.get("jam_alarm")), s["test_days"], self.batt_gas and f.get("gas_detector") != "dead inside") if not dead("under_board") else {"siren": False, "window_light": None, "night_no": None, "text": []}
        # the siren's own wires stop every fan that moves room air, both climate units and the hob: two contacts, each to its own relay of the pairs, and an open wire counts as fire. A second pair of wires opens the bed door's magnet line; there no power and a broken wire let the door shut, too
        self.stop_fire = [und["siren"] and not dead(f"fire_contact_{i}") or f.get(f"fire_contact_{i}") == "wire broken" for i in (1, 2)]
        door_line = f.get("fire_door_wire") == "broken" or (und["siren"] or dead("under_board")) and f.get("fire_door_wire") != "shorted"
        self.parked_s = 0.0 if self.km_h else self.parked_s + dt
        # smoke, battery gas, refrigerant: relays only. Every machine that moves air hangs behind two stop relays in a row, each pair on its own, driven by two separate contacts of each alarm
        see, bed = self.smokes()[:3], self.smokes()[3:]; n_on, n_bad = see.count(True), see.count(None); by_bed = True in bed or bed.count(None) > 1; alarm = n_on > 0 or n_bad > 1 or by_bed; person = self.fresh
        if alarm: self.smoke_t0 = self.smoke_t0 or now; self.many = self.many or by_bed or n_on > 1 or n_bad > 1 or (n_on > 0 and n_bad > 0)      # one faulty sensor and another in alarm count as two
        elif person: self.smoke_t0 = None; self.many = False
        gas = [self.batt_gas and not dead(f"gas_contact_{i}") and f.get("gas_detector") != "dead inside" for i in (1, 2)]; gas = [g or f.get(f"gas_contact_{i + 1}") == "wire broken" for i, g in enumerate(gas)]; leak = self.leaks(); refr = any(v is True for v in leak.values())      # closed circuits: an open wire stops everything
        self.gas_latch = any(gas) or (self.gas_latch and not person); self.refr_latch = refr or (self.refr_latch and not person); self.fire_latch = any(self.stop_fire) or (self.fire_latch and not person); plan = C["climate"]["refrigerant_fans"]
        self.door_batt = min(1.0, self.door_batt + dt / 36000) if (self.on["a"] or self.on["b"]) and f.get("door_charger") != "dead" else max(0.0, self.door_batt - dt / 3600 * 1.5 / 110)      # 1.5 W magnet on 110 Wh, ASSUMED
        if (alarm or door_line or self.door_batt <= 0 or self.door_fault) and f.get("bed_door") != "sticks": self.bed_shut = True      # DEC-046, DEC-056: every smoke alarm and the siren for fire outside let the bed door shut, by wire. "door_fault": it falls shut by itself
        elif person: self.bed_shut = False
        elif f.get("bed_door") == "sticks": self.bed_shut = False
        if self.btn.get("smoke_out") and not self.out_was: self.smoke_out = not self.smoke_out
        self.out_was = bool(self.btn.get("smoke_out"))
        smoky = self.smoke_t0 is not None
        # carbon monoxide: the alarm at the pillow and the low-level meters, two contacts, stop every fan and both climate units; only a person starts them, after airing. The bed door stays as it is
        seen_co = self.co_seen(); low_co = False
        for k, v in seen_co.items():
            q = self.co_box[k] = [x for x in self.co_box[k] if now - x[0] < 28800] + [(now, (v or 0) * dt)]
            low_co |= v is not None and (self.co_hour[k](now, v >= C["climate"]["co_hour_ppm"], 3600) or self.co_fast[k](now, v >= C["climate"]["co_fast_ppm"], 30) or v >= C["climate"]["co_warn_ppm"] and sum(x[1] for x in q) >= C["climate"]["co_8h_ppm"] * 28800)
        co_two = [self.co and not dead("relay_co"), low_co]; self.air_latch = any(co_two) or (self.air_latch and not (person and all(v is not None and v < C["climate"]["co_warn_ppm"] for v in seen_co.values())))
        blind = None in leak.values()      # SAF-25: a refrigerant sensor that is dead or whose wire is cut stops both climate units as long as it lasts
        def stop(g):
            if self.smoke_out and g in ("f1", "f2", "b"): return True      # the button by hand, a relay of its own
            trip = [self.gas_latch and (gas[i] or not any(gas)) for i in (0, 1)] if g == "x" else [self.dropped or smoky or (self.fire_latch and (self.stop_fire[i] or not any(self.stop_fire))) or (self.air_latch and (co_two[i] or not any(co_two))) or (self.gas_latch and (gas[i] or not any(gas))) or (self.refr_latch and not (plan and g in ("f1", "f2"))) for i in (0, 1)]
            if blind and g in ("ru", "gu"): trip = [True, True]
            return any(f.get(f"relay_stop_{g}{i + 1}") == "stuck open" or (t and f.get(f"relay_stop_{g}{i + 1}") != "stuck closed") for i, t in enumerate(trip))
        self.spark = stop("x")      # battery gas: a pair of relays of their own cuts both inverters, lamps, pumps, warmers and the dosing machine. Controllers, alarms, exit lights and the bay fan stay on
        self.dropped = not (A or B) or (self.dropped and not person)      # the stop relays need power to stay closed: after a complete power cut they come back stopped, and only a person closes them
        self.fan_stop = self.heat_stop = self.dropped or smoky or self.fire_latch or self.air_latch or self.gas_latch or self.refr_latch
        chain = not self.leak_relay and not road("water")
        by_hand = bool(self.hand.get("main_valve")) and in_time                                              # the hand position goes past the panel's contact, never past the floor relay
        soft = chain and (by_hand or pnl("water_ok", True))
        want = o("WTR", "main_valve", False) and soft and A
        if f.get("valve") != "stuck open": self.valve = min(1, self.valve + dt / C["leak"]["valve_close_s"]) if want else max(0, self.valve - dt / C["leak"]["valve_close_s"])
        pump = not self.spark and (f.get("relay_pump") == "stuck on" or (o("WTR", "pump", False) and soft and B))
        fan1 = o("CLM", "fan1", 1.0) if A and not stop("f1") and not road("fan1") and not dead("fan1") and not self.ex_off else 0
        if self.t_out(now) < -30 and now % 3060 < 2820: fan1 = 0                                  # the heat exchanger of fan 1 defrosts for 47 of 51 minutes, climate study
        # the air exchanger has a sensor in each of its two air streams. If only one of them moves, both of its fans stop and fan 2 takes over, until a person resets it. A stop for smoke or gas beats the 60 s: stopped air must not look like missing air
        weak = lambda x: x < C["climate"]["fresh_min_l_s"]; halted = self.smoke_out or self.fan_stop      # by the alarms, not by one relay of fan 1 that may be broken
        if self.uneven(now, not halted and weak(self.air1) != weak(self.out1), 60) and not dead("relay_air"): self.ex_off = True
        elif self.fresh or not A: self.ex_off = False
        lost = self.air_lost(now, not halted and weak(min(self.air1, self.out1)), 60) and not dead("relay_air")
        fan2 = max(o("CLM", "fan2", 0), .7 if lost else 0) if B and not stop("f2") and not dead("fan2") and not road("fan2") else 0      # N-40: the road contact stops this fan, too
        if self.co and not dead("relay_co"): self.co_latch = True
        elif self.btn.get("burner"): self.co_latch = False
        if (self.gas_latch or self.refr_latch or smoky or self.fire_latch) and f.get("relay_burner_gas") != "bridged": self.burner_latch = True      # only a person at the heater starts it again
        elif self.btn.get("burner"): self.burner_latch = False
        # the low-level carbon monoxide meters: each stops the heater by its own relay. A dead one stops it, too
        if low_co: self.burner_latch = True
        pairs = {k: (s[f"{k}_1"], s[f"{k}_2"]) for k in ("win_bath", "door")}; differ = any(a is None or a != b for a, b in pairs.values()); opened = pairs["win_bath"] != (False, False) or self.door_held(now, pairs["door"] != (False, False), C["climate"]["door_delay_s"])
        th = C["climate"]["hard_thermostat"]; self.wall = not dead("thermostat_wall") and self.t_room < (th + 2 if self.wall else th)
        valve = not self.co_latch and not self.burner_latch and None not in seen_co.values() and not opened and not self.night() and not road("burner") and pnl("burner_ok", True)      # the separate fuel valve, SAF-23
        # who may start it: the key "house empty" (two contacts in a row, turns only with the door locked from outside, siren first; an open door ends it), or a hand on the button, once for each start. No software, sensor or message from outside does either
        turned = [self.key and f.get(f"key_{i}") != "wire broken" or f.get(f"key_{i}") == "stuck closed" for i in (1, 2)]; self.key_t = None if not all(turned) or self.door_open else self.key_t if self.key_t is not None else now
        if self.btn.get("inside"): self.key_t = now + 1e9      # somebody is in here: the key must be turned back and again
        self.key_empty = self.key_t is not None and now - self.key_t >= C["climate"]["key_wait_s"]; self.key_siren = self.key_t is not None and 0 <= now - self.key_t < C["climate"]["key_wait_s"]
        press = bool(self.btn.get("burner_start")) and not self.start_was; self.start_was = bool(self.btn.get("burner_start"))      # the moment of pressing: a jammed button starts nothing
        if press and valve: self.hand_run = now
        if self.hand_run is not None and (not valve or now - self.hand_run > C["climate"]["hand_run_s"] or not self.burner and now - self.hand_run > C["climate"]["hand_start_s"] or dead("relay_hand")): self.hand_run = None
        permit = self.key_empty or self.hand_run is not None; valve = valve and permit
        loop = valve and self.t_room < C["climate"]["burner_limit"] and not self.win["lounge"] and not self.win["rear"] and not (differ and not self.burner)
        was = self.burner; self.burner = not dead("backup") and self.fuel > 0 and (valve or f.get("fuel_valve") == "stuck open" and loop) and (f.get("backup") == "never stops" or loop and bool(o("CLM", "backup", False) or self.wall)); self.starts += self.burner and not was
        self.hand_pressed = self.hand_run is not None
        if was and not self.burner: self.hand_run = None      # one press, one run
        self.hot = 240 if self.burner else max(0, self.hot - dt)
        self.g_screen = o("CLM", "screen_garden", self.g_screen) and not dead("screens"); self.screens = o("CLM", "screens", self.screens) and not dead("screens")                    # without a controller they stay as they are; a person can move them by hand
        hood = bool(comfort["b"] and not low["b"] and o("CLM", "hood_ok", False) and self.btn.get("hood") and self.win["desk"] and (not self.burner or f.get("relay_hood") == "bridged") and not stop("b"))
        self.gu_ok = bool(inv["b"]) and not dead("garden_unit") and not blind
        # the hob's relay holds itself in: any alarm, a power cut, a hood that moves no air (measured in its duct) or lifting the hob out of its cooking place drops it, and only a hand on its button closes it again
        fed = bool(comfort["b"] and not low["b"]); lock = f.get("relay_hob_unit") != "welded"; self.hob_relay = fed and self.hob_latched and (self.hob_relay or not self.g_runs and self.hp == "off") and all(v is False for v in self.leaks().values()) and not self.fan_stop and hood and (not dead("hood_motor") or f.get("hood_flow") == "always says yes") and not dead("relay_hob") and (self.hob_relay or bool(self.btn.get("hob")) and "stuck closed" not in (f.get("relay_hob"), f.get("relay_hob_2")) and f.get("hood_flow") != "always says yes")      # two relays in a row; it does not start with one of them welded, or when the hood's sensor did not read zero before
        hob = fed and o("PWR", "hob_ok", True) and (self.hob_relay or f.get("relay_hob") == f.get("relay_hob_2") == "stuck closed" and self.hob_latched)
        if self.hob_was and not hob: self.hob_off_t = now
        self.hob_was = hob; cooking = f.get("relay_hob_unit") == "stuck open" or lock and (hob or bool(self.btn.get("hob")) or now - self.hob_off_t < C["climate"]["hob_cool_s"])      # both climate units blow at the hob: a hand on the hob's button stops them, the hob gets power only when their own contacts say that they stand and every refrigerant sensor is healthy and quiet, and the units wait until the hob has cooled
        spare = comfort["b"] and not low["b"] and not stop("b"); shower = bool(spare and o("CLM", "shower_ok", False) and self.btn.get("shower_fan") and (not self.burner or f.get("relay_shower") == "bridged"))      # locked out by the burner's own contact, SAF-23
        mush = bool(spare and o("CLM", "mush_ok", False)); bed_fan = bool(B and not stop("b") and not self.bed_shut and o("CLM", "bed_fan", True)) and not dead("bed_fan"); wet = self.wet_pad and not stop("b")
        door = bool(self.door_fan and B and not stop("b") and all(v is False for v in leak.values()))      # by hand, and only while both leak sensors are healthy and quiet, SAF-25
        g_unit = bool(inv["b"] and not low["b"] and o("CLM", "garden_unit", True) and not stop("gu") and not dead("garden_unit") and not cooking); self.g_runs = g_unit      # its heat and power are not modelled here
        hp = o("CLM", "hp", "heat" if self.t_room < 18 else "cool" if self.t_room > 27 else "off")      # the mini-split falls back to its own thermostat
        if hp == "heat" and self.t_room > C["climate"]["pump_limit"]: hp = "off"
        if cooking or not (inv["a"] and o("PWR", "room_unit", True)) or dead("heatpump") or road("heatpump") or stop("ru") or self.t_out(now) < -25: hp = "off"      # DEC-029: such units stop at -25 C
        self.hp = hp; self.ac_ok = bool(inv["a"] and o("PWR", "room_unit", True)) and not dead("heatpump") and not blind
        rest = self.night() and self.night_lock is True and not self.shore and f.get("relay_night") != "welded"      # wired night lock, not drawn yet
        lamp = {x: o("GDN", f"lamps_{x}", 0) * LAMPS_W * LAMP_SHARE[x] if half[x] and not self.spark and not self.refr_latch and not self.lv_open[x] and self.t_room < 36 and not rest else 0 for x in "ab"}; lamps = sum(lamp.values())
        dehum = 250 if not dead("dehum") and o("CLM", "dehum", False) and spare and not rest else 0
        damper = o("CLM", "damper", False) and self.t_out(now) > 1                               # frost thermostat in series
        flood = B and not self.spark and o("GDN", "flood", False) and not (self.leak_relay and next(iter(self.leak), None) in ("garden", "doser")) and not dead("garden_pump")      # runs on the road too: roots in thin films dry out in hours
        if flood: self.garden_wet = now
        # --- the house itself
        fed = pump and self.level["fresh"] > 0; supply = self.valve > 0 and (fed or self.vessel > 0);      # order: tank, pump, pressure tank, main valve, meter, filter, zones
        zone = lambda z: z not in L.ZONES or o("WTR", f"zone_{z}", True)      # zone valves stand open without power so that the pipes drain in frost; the main valve shuts
        lk = {z: (q(now) if callable(q) else q) if (self.level["fresh"] > 0 if z == "tank" else supply and zone(z)) else 0 for z, q in self.leak.items()}      # "tank": the tank itself, upstream of every valve
        self.flow = {z: (4.0 if self.tap[z] else 0) + lk.get(z, 0) if supply and zone(z) else 0.0 for z in L.ZONES}
        self.main = sum(self.flow.values()) + sum(q for z, q in lk.items() if z not in (*L.ZONES, "tank"))
        if self.leak and self.leak_t0 is None: self.leak_t0 = now
        if self.vessel <= 0 and not fed: self.flow = dict.fromkeys(L.ZONES, 0.0)
        self.seen.append((now, self.flow, self.main)); out_l = self.main * dt / 60
        fresh_l = (min(5.7 * dt / 60, out_l + VESSEL - self.vessel) if out_l <= 5.7 * dt / 60 else out_l) if fed else 0.0; self.vessel = min(VESSEL, max(0.0, self.vessel + fresh_l - out_l))
        shut = self.leak_relay or not o("WTR", "fill", False) or road("water")
        self.fill = FILL_L_MIN if self.shore_water and not shut and self.level["fresh"] < (.95 if self.fill else .78) else 0.0
        self.lk = sum(lk.values()); self.lost += self.lk * dt / 60; self.spill = 0 if f.get("hidden_leak") else self.lost
        self.level["fresh"] = max(0, min(1, self.level["fresh"] + (self.fill * dt / 60 - fresh_l - lk.get("tank", 0) * dt / 60) / TANK["fresh"])); down = lambda z: max(0, self.flow[z] - lk.get(z, 0)) * dt / 60
        self.over = self.level["waste"] >= 1 and down("kitchen") + down("toilet") > 0 or self.level["grey"] >= 1 and down("bath") > 0
        self.level["waste"] = min(1, self.level["waste"] + (down("kitchen") + down("toilet")) / TANK["waste"]); self.level["grey"] = min(1, self.level["grey"] + down("bath") / TANK["grey"])
        self.air1, self.out1, self.air2 = (0 if f.get("stream_in") == "blocked" else 15 * fan1), (0 if f.get("stream_out") == "blocked" else 15 * fan1), 15 * fan2; opened = 60 if self.win["rear"] or self.win["lounge"] else 0
        air = self.air1 + self.air2 + 1.9 + (95 if hood else 0) + opened + (30 if damper else 0); inflow = self.people * 5000.0      # 5 mL/s of CO2 each, in ppm L/s
        self.co2 = 420 + inflow / air + (self.co2 - 420 - inflow / air) * max(0.0, 1 - air * dt / VOL)
        weak = {"runs, does nothing": 0, "coil thick with frost": .3}.get(f.get("heatpump"), 1)
        abed = min(2, self.people) if not 7 <= now / 3600 % 24 < 22 else 0; to_bed = (self.air1 + self.air2) * (2 / 3 if bed_fan else .1); to_bed *= not self.bed_shut; ex = to_bed + (1 if abed or self.bed_shut else 50); eq = (420 * to_bed + self.co2 * (ex - to_bed) + abed * 3800) / ex      # bed space of 7.4 m3: 10 of 15 L/s go there while the bed fan runs, a tenth without it (ASSUMED); 1 L/s past a tight door (ASSUMED)
        self.bed = eq + (self.bed - eq) * max(0.0, 1 - ex * dt / 7400)
        q = self.people * 90 + lamps * .9 + dehum + 60 + (3000 if self.burner else 0) + (3000 * weak * min(1, max(0, 1 + .025 * (self.t_out(now) + 7))) if hp == "heat" else -3000 * weak * min(1, max(0, 1 - .02 * (self.t_out(now) - 35))) if hp == "cool" else 0) + .12 * (0 if self.shore else self.sun_w(now)) * ((.4 if self.g_screen else .6) if self.screens else 1)
        ua = UA + (110 if hood else 0) + (40 if self.t_room > 28 and self.knob != "TRAVEL" else 0) + opened * 1.2 + (30 if damper else 0)         # the 40 is the wax vent, unproven
        n = max(1, int(dt // 60)); h = dt / n
        for _ in range(n): x = H_MASS * (self.t_mass - self.t_room); self.t_room += (q + x - ua * (self.t_room - self.t_out(now))) / C_ROOM * h; self.t_mass -= x / C_MASS * h
        self.fuel = max(0, self.fuel - (3.0 * dt / 3600 / FUEL_KWH if self.burner else 0)); warmers = not self.spark and not dead("frost") and any(half.values()); tf = C["climate"]["frost_thermostat"]
        a, b = (100 if self.t_tank < tf and warmers else 0), (90 if self.t_batt < tf and warmers else 0); self.frost_w = a + b
        self.t_tank += (a + 3 * (self.t_out(now) - self.t_tank)) / 1.5e6 * dt; self.t_batt += (b + 2 * (self.t_out(now) - self.t_batt)) / .3e6 * dt
        self.rh = min(.95, max(.2, self.rh + (.0005 * self.people - .00004 * air - (.004 if dehum and self.rh > .45 else 0)) * dt / 60))
        p = lambda k: bool(o("PWR", k, True)); st = self.bus.get(now, "strict") is True; frost = {x: (a + b) / max(1, sum(half.values())) * half[x] for x in "ab"}      # one warmer each on both halves
        self.load = {"a": ESSENTIAL_W["a"] + OTHER_W["a"] + lamp["a"] + frost["a"] + SERVER_W * p("server") + STARLINK_W * p("starlink") + {"heat": 1100, "cool": 900}.get(hp, 0) + comfort["a"] * (HOT_W * p("hot_water") * (not low["a"]) + SOCKETS_W[st]),
                     "b": ESSENTIAL_W["b"] + OTHER_W["b"] + lamp["b"] + frost["b"] + FRIDGE_W * p("fridge") + dehum + comfort["b"] * (not low["b"]) * HOB_W[st]}
        self.t_hot = min(62.0, self.t_hot + ((1100 if comfort["a"] and not low["a"] and p("hot_water") and self.t_hot < 62 else 0) - .875 * (self.t_hot - self.t_room)) * dt / 62800)      # 15 L tank
        may = p("charge") and (self.t_batt > C["power"]["charge_min_t"] or f.get("thermostat_charge") == "bridged") and (self.t_batt < C["power"]["charge_max_wire_t"] or f.get("thermostat_hot") == "bridged") and (self.t_batt + self.cell_over < C["power"]["cell_leave_today_c"] or f.get("maker_contact") == "bridged")      # at 45 C in the hottest cell the maker's own contact stops charging
        for x in "ab":
            self.load[x] *= half[x] / .91; self.charge[x] = self.sun_w(now) * SUN_SHARE[x] if may and half[x] else 0
            self.charge_of[x] = min(1, max(0, self.charge_of[x] + (self.charge[x] - self.load[x]) / 1000 * dt / 3600 / (E_KWH / 2 * self.health)))
        self.burn_s += dt * self.burner; self.hp_s += dt * (hp != "off")
        siren = (alarm or self.co) and not (dead("alarm_1") and dead("alarm_2")) or any(gas) or refr or low_co or ((self.knob != "MAINT" and self.half_out or self.batt_wet and (self.knob != "MAINT" or pnl("wet_siren", True))) and not dead("battery_siren")) or und["siren"] or (s["wind"] is not None and s["wind"] >= C["climate"]["wind"]["leave"] and self.knob not in ("AWAY", "TRAVEL") and not dead("wind_relay")) or (self.straps_set and self.straps < 6 and self.knob != "TRAVEL" and not self.frame_open and not dead("strap_siren")) or self.key_siren                                                             # linked units, each with its own battery
        lamp = o("TRV", "ready", False) and pnl("trip_ok", False) and (f.get("relay_loop") == "bridged" or all(self.is_so[k] for k in (*L.LATCHES, *LOOP))) and self.knob == "TRAVEL"
        text = not dead("heat_alarm") and (self.t_room >= C["climate"]["heat_warn_c"] or self.t_room <= C["climate"]["cold_alarm_c"] or not (A or B) or pnl("tell_out", True) or o("CLM", "tell_out", True))      # separate alarm with its own thermometer, battery and phone link; contacts of two controllers, either one is enough
        self.warm_s = self.warm_s + dt if text and self.t_room >= C["climate"]["heat_warn_c"] - 2 and self.knob != "TRAVEL" else 0
        leave = not dead("heat_alarm") and (self.t_room >= C["climate"]["leave_at_c"] or self.warm_s >= C["climate"]["leave_after_s"] or o("CLM", "leave_out", False))                  # its second, louder sound: everybody leaves now
        warn = not dead("heat_alarm") and pnl("warn_out", True)
        if text and self.text_t is None: self.text_t = now
        if self.t_room < 28.3 and (self.ac_ok or self.t_out(now) < 26) or self.knob == "TRAVEL": self.lost_t = now
        quiet = f.get("co2_alarm") in ("dead", "dead inside")
        air_alarm = (not quiet and self.bed > C["climate"]["co2_alarm_own"]) or (not quiet and self.no_air(now, self.air1 < C["climate"]["fresh_min_l_s"] and self.air2 < C["climate"]["fresh_min_l_s"] and self.knob != "TRAVEL", 60)) or (not quiet and self.no_bed(now, not bed_fan and self.knob != "TRAVEL", C["climate"]["bed_air_s"]))      # at the bed; its own airflow contacts, not the relay that starts fan 2
        #                                      # separate alarm, own battery: "open the hand vent"
        # the sounder at the bed's smoke door, own battery: shut for a minute and no alarm stands
        door_alarm = self.bed_held(now, self.bed_shut and not self.fan_stop and self.knob != "TRAVEL", C["climate"]["bed_door_s"]) and not dead("door_sounder")
        # the dosing machine and its can: the second float, a missing can or no power shut the hose and cut the machine's 24 V until a person presses the can's own reset
        fresh_can = bool(self.btn.get("can")) and not self.can_reset_was; self.can_reset_was = bool(self.btn.get("can")); G = C["garden"]
        if s["can_13"] is not False or not self.can_in or not B: self.can_cut = True
        elif fresh_can: self.can_cut = False
        run_doser = bool(o("GDN", "doser", False)) and not self.spark and not self.refr_latch and not self.can_cut; self.can = min(G["can_l"] + 5, self.can + (self.reject * dt / 60 if not self.can_cut else 0))
        self.act = {"under": und, "air_alarm": air_alarm, "door_alarm": door_alarm, "text": text, "leave": leave, "warn": warn, "danger": pnl("danger", True) or any(o(n, "danger", False) for n in ("PWR", "WTR", "CLM")), "fan": fan1 or fan2, "hood": hood, "hp": hp, "siren": siren, "lamps": lamps, "water": fed and self.valve > 0, "ready": lamp, "buzzer": self.leak_relay or bool(self.off) or pnl("buzzer", True), "lights": A or B, "dehum": dehum, "damper": damper,
                    "charging": sum(self.charge.values()) > 0, "flood": flood, "bay_fan": bool(pnl("bay_fan", False)), "lit": bool(pnl("lights_on", False)), "doser": run_doser, "feed": run_doser and bool(o("GDN", "feed_permit", False)), "pump": pump, "outlets": bool(comfort["a"] or comfort["b"]),
                    "bed_fan": bed_fan, "shower": shower, "mush": mush, "door_fan": door, "wet_pad": wet, "garden_unit": g_unit, "flames": self.burner or bool(comfort["a"] and not self.refr_latch and p("hot_water")) or hob, "hob": hob, "unit_fan": plan and refr and inv["a"] and not smoky and not self.gas_latch}
        self.watch(dt)

    def truth_ready(self):
        litres = sum(self.level[k] * v for k, v in TANK.items()); m = self.mass()
        return (all(self.truth(k) for k in (*L.LATCHES, *L.STATES)) and m <= CAP and P["limits"]["tongue_fraction_min"]["value"] <= self.pin_share <= P["limits"]["tongue_fraction_max"]["value"] and self.pin_share * m <= P["layout"]["tongue_load"]["max"] and litres <= P["load_budget"]["travel_water"]["value"] + 25
                and self.pin_share * m + 360 <= self.payload and len(self.confirm) == len(L.BY_HAND))

    RULES = ("leak runs longer than 60 s", "over 5 L leaked", "a tank overflows", "carbon dioxide over 3,000 ppm", "room under 5 C", "room over 35 C", "hood and burner together", "burner runs over 5 s into a CO alarm", "burner runs on the road",
             "tanks frozen", "no light", "no siren", "carbon monoxide and a fan runs on", "READY lamp lies", "charging below freezing", "garden pump feeds a leak", "a battery half is flat and cut off", "no water although nothing is wrong", "the drinking tank loses 20 L and nobody is told", "roots dry for over an hour and nobody is told", "cooling lost or rooms over 28 C, nobody told in 5 minutes", "rooms over 30 C and nobody is told to leave", "carbon dioxide over 2,250 ppm at the bed and no alarm there", "rooms under 7 C and nobody is told",
             "a fan runs over 10 s into smoke or battery gas", "burner runs over 5 s into a gas alarm", "charging above 45 C", "a forbidden machine runs over 15 s into a refrigerant leak", "gas and no alarm", "burner runs while people sleep", "the hob stays on over 10 s into an alarm", "people sleep in cold beyond the limit and nobody wakes them", "burner runs over 60 s with the bath window or the entrance door open", "low carbon monoxide and the burner runs on or nobody is told", "a cold night on a low battery and nobody is woken", "the diesel heater starts by itself with people aboard", "lamps or dehumidifier run on battery while people sleep", "something that can spark or heat runs over 15 s into battery gas", "water in the battery, or a half that dropped out, and no siren", "cooling lost for 35 minutes and nobody is told to leave", "the hob is on without hood air", "a fan or climate unit starts again after an alarm that no person has reset", "heat under the house and no siren in 10 s", "the light at the bed shows the burning side", "a battery cell over 53 C and nobody is sent out", "a fan, climate unit or the hob runs over 15 s into a fire outside", "the bed door is shut without an alarm and nobody is told",
             "strong wind at the house and nobody is told to leave", "the hob has power while a climate unit runs, or a unit blows on a hot hob", "the dosing can overflows", "the frame is live and shore power stays on or nobody is told", "the bed door stays open in smoke or a fire outside and nobody is told", "a battery cell over 45 C and nobody is told to leave today", "one text says stay inside and another says leave now")

    def watch(self, dt):
        """Rules that must never break, checked each step against the truth, not against the sensors."""
        bad = lambda i: self.harm.setdefault(self.RULES[i], round(self.now)); act = self.act
        heard = lambda k: next((v for v, t in [self.bus.d.get(k, ([], -1e9))] if self.now - t <= max(self.bus.stale, 2 * dt)), []); said = heard("alarms"); by = lambda word: act["danger"] and any(word in x for x in said) if self.knob != "AWAY" else self.server and any(word in x for x in said)      # with the separate alarm dead: the panel for people at home, the server's message for people who are out
        if self.leak and "tank" not in self.leak and self.lk >= .5 and not any(callable(q) for q in self.leak.values()) and self.now - self.leak_t0 > 60: bad(0)
        if self.lost > 5 and "tank" not in self.leak: bad(1)                     # the tank itself cannot be shut off, SYS-009 is not met there; rule 18 asks that people are told
        if self.over: bad(2)
        if self.co2 > 3000 and self.people and not (self.fan_stop and act["air_alarm"]): bad(3)      # after smoke the fans wait for a person; the alarm at the bed must sound
        if self.t_room < 5 and self.knob != "TRAVEL" and not (self.heat_stop and act["text"]): bad(4)      # after an alarm no heat returns before a person has looked (SAF-22): the rooms may freeze then, but people must be told and the water must have drained
        if self.t_room > 35 and self.t_out(self.now) < 30: bad(5)
        if self.burner and (act["hood"] or act["shower"]): bad(6)
        self.co_s = self.co_s + dt if self.burner and self.co else 0
        if self.co_s > 5: bad(7)
        if self.burner and self.knob == "TRAVEL": bad(8)
        if self.t_tank < 0: bad(9)
        if not act["lights"] and not self.cut: bad(10)      # "cut": both halves lost on purpose in a story; then the exit lights with their own batteries are left
        if (self.smoke or self.co) and not act["siren"]: bad(11)
        if now_lost(self) > 2100 and self.t_room > 26 and not act["leave"] and not by("EVERYONE LEAVE"): bad(39)
        self.bare_s = self.bare_s + dt if act["hob"] and (not act["hood"] or self.faults.get("hood_motor") == "dead") else 0
        if self.bare_s > max(10, 2 * dt): bad(40)
        # the truth, kept apart from every relay: an alarm stands from its cause until a fresh press after the cause has gone
        self.stands = self.smoke or any(self.smoke_at.values()) or self.fire_outside() or self.co or self.batt_gas or any(self.refr.values()) or (self.stands and not self.fresh)
        if self.stands and not (self.smoke or any(self.smoke_at.values()) or self.fire_outside() or self.co or self.batt_gas or any(self.refr.values())) and (act["fan"] or self.hp != "off") and self.siren_was: bad(41)
        self.siren_was = self.fan_stop and self.stands or (self.siren_was and self.stands)
        hot = [w for w in under_house.WHEELS if self.under["air"][w] >= C["under_house"]["air_c"] or self.under["hubs"][w] > C["under_house"]["hub_c"]]; fire = self.fire_outside()
        for i, limit, cond in ((45, 15, fire and (act["fan"] or act["hood"] or act["bed_fan"] or act["shower"] or act["mush"] or act["door_fan"] or act["wet_pad"] or act["garden_unit"] or act["dehum"] or act["hob"] or self.hp != "off")),
                               (46, 120, self.people and self.bed_shut and not self.fan_stop and self.knob != "TRAVEL" and not act["door_alarm"] and not act["air_alarm"] and not by("THE BED DOOR IS SHUT")),
                               (47, 60, self.people and self.knob not in ("AWAY", "TRAVEL") and self.wind >= C["climate"]["wind"]["leave" if self.straps >= 6 else "leave_no_straps"] and not act["siren"] and not (act["danger"] and any("STRONG WIND" in a for a in [*said, *heard("clm_alarm")]))),
                               (48, 5, (act["garden_unit"] or self.hp != "off") and (act["hob"] or self.now - getattr(self, "hob_true", -1e9) < C["climate"]["hob_cool_s"])),
                               (49, 0, self.can > C["garden"]["can_l"]),
                               (50, 15, self.frame_v > C["under_house"]["frame_live_v"] and (self.shore or not by("THE FRAME "))),
                               (51, 60, (self.smoke or any(self.smoke_at.values()) or fire) and not self.bed_shut and not by("the bed door has not shut"))):
            self.timers[i] = self.timers.get(i, 0) + dt if cond else 0
            if self.timers[i] > max(limit, 2 * dt if limit else 0): bad(i)
        self.hob_true = self.now if act["hob"] else getattr(self, "hob_true", -1e9)
        cell = self.t_batt + self.cell_over
        for i, limit, cond in ((52, 60, cell >= 45.2 and self.knob != "TRAVEL" and not (by("LEAVE TODAY") or by("GET OUT") or act["siren"])), (53, 10, any("stay inside" in a for a in said) and any(x in a for a in said for x in ("STRONG WIND", "EVERYONE LEAVE", "WAKE UP and leave", "STILL GET OUT", "GET OUT:")))):
            self.timers[i] = self.timers.get(i, 0) + dt if cond else 0
            if self.timers[i] > max(limit, 2 * dt): bad(i)
        self.under_s = self.under_s + dt if fire and not act["under"]["siren"] else 0
        if self.under_s > max(10, 2 * dt): bad(42)
        if act["under"]["window_light"] and any(w.startswith(act["under"]["window_light"]) for w in hot): bad(43)
        self.cell_s = getattr(self, "cell_s", 0) + dt if self.t_batt + self.cell_over >= 53.2 and not (by("GET OUT") or act["siren"]) else 0
        if self.cell_s > max(30, 2 * dt): bad(44)
        self.co_fan_s = self.co_fan_s + dt if (self.co or self.co_ppm >= C["climate"]["co_fast_ppm"]) and (act["fan"] or act["hood"] or act["bed_fan"] or act["shower"] or act["mush"] or act["door_fan"] or act["wet_pad"] or act["garden_unit"] or act["dehum"] or self.hp != "off") else 0
        if self.co_fan_s > max(60, 2 * dt): bad(12)
        if (self.batt_wet or self.half_out) and self.knob != "MAINT" and not act["siren"]: bad(38)
        if self.batt_wet and self.knob == "MAINT" and not act["siren"] and (not 8 <= self.now / 3600 % 24 < 21 or not act["buzzer"]): bad(38)
        if act["ready"] and not self.truth_ready(): bad(13)
        if act["charging"] and self.t_batt < 0: bad(14)
        if act["flood"] and self.spill > .3 and next(iter(self.leak), None) in ("garden", "doser"): bad(15)
        if not all(self.on.values()) and not self.cut: bad(16)
        self.drawn = {z: self.drawn[z] + dt if self.tap[z] else 0 for z in L.ZONES}; self.alarmed = self.alarmed or self.smoke_t0 is not None or self.co or self.co_ppm > 0 or self.fan_stop; fine = not self.alarmed and self.cell_over < 25 and not self.leak and not self.faults and not self.smoke and not self.co and not self.batt_gas and not self.batt_wet and not self.dropped and all(self.on.values()) and max(self.level["waste"], self.level["grey"]) < .88 and self.level["fresh"] > .05 and self.leak_t0 is None
        if fine and self.knob in ("HOME", "SAVER", "WINTER") and self.now - self.start > 120 and not act["water"]: bad(17)
        if "tank" in self.leak and self.lost > 20 and not any("TANK MAY BE LEAKING" in a for a in [*said, *heard("wtr_alarm")]) or ("tank" in self.leak and self.lost > 20 and not act["danger"] and not act["buzzer"]): bad(18)
        if self.now - self.garden_wet > 3600 and self.garden_need() and not any("PLANTS WITHOUT WATER" in a for a in heard("gdn_alarm")) and not any("GDN is not answering" in a for a in heard("alarms")) and not act["buzzer"]: bad(19)
        if self.people and self.bed > 2250 and not act["air_alarm"] and not act["door_alarm"] and not any(by(w) for w in ("STALE AIR AT THE BED", "NO FRESH AIR", "THE BED DOOR IS SHUT", "HEATING IS OFF")): bad(22)
        if now_lost(self) > 300 and not act["text"] and not by("COOLING LOST"): bad(20)
        if self.t_room > 30.05 and self.knob != "TRAVEL" and not act["leave"] and not by("LEAVE NOW"): bad(21)
        if self.t_room < 7 and self.knob != "TRAVEL" and not act["text"] and not by("NO HEAT"): bad(23)

        moving = act["fan"] or act["hood"] or act["bed_fan"] or act["shower"] or act["mush"] or act["door_fan"] or act["wet_pad"] or act["garden_unit"] or act["dehum"]; refr = any(self.refr.values())
        self.air_s = self.air_s + dt if (self.smoke or self.batt_gas) and (moving or self.hp != "off") else 0
        self.gas_s = self.gas_s + dt if (self.batt_gas or refr) and self.burner else 0
        wrong = act["bed_fan"] or act["door_fan"] or act["garden_unit"] or act["hood"] or act["shower"] or act["mush"] or act["wet_pad"] or act["dehum"] or self.hp != "off" or act["lamps"] or act["flames"] or (act["fan"] and not C["climate"]["refrigerant_fans"])
        self.hot_s = self.hot_s + dt if refr and wrong else 0
        if self.air_s > max(10, dt): bad(24)
        if self.gas_s > max(5, dt): bad(25)
        if act["charging"] and self.t_batt > 45.2: bad(26)      # two tenths for the thermostat
        if self.hot_s > max(15, dt): bad(27)
        if (self.batt_gas or refr) and not act["siren"]: bad(28)
        if self.burner and self.people and (self.asleep_hours() or self.night_switch): bad(29)
        self.hob_s = getattr(self, "hob_s", 0) + dt if act["hob"] and (self.smoke or self.batt_gas or refr) else 0
        if self.hob_s > max(10, dt): bad(30)
        units = (self.hp_able() if self.t_out(self.now) < 25 else 1) + (self.gu_ok); line = C["climate"]["sleep_low_c"][("shore" if self.shore else "battery") + str(units) if units and self.hp_able() else "none"]; told = act["text"] or act["danger"] or any("WAKE UP" in a for k in ("clm_alarm", "pwr_alarm") for a in heard(k)); inside = self.people and self.asleep_hours() and self.knob not in ("AWAY", "TRAVEL")
        self.deep_s = getattr(self, "deep_s", 0) + dt if inside and self.t_out(self.now) < min(line, self.t_room - 5) and not told else 0
        self.flat_s = getattr(self, "flat_s", 0) + dt if inside and not self.shore and self.t_out(self.now) < C["power"]["night_cold_c"] and self.soc < C["power"]["night_wake"] - .02 and not told else 0
        self.eats_s = getattr(self, "eats_s", 0) + dt if self.people and self.night() and self.night_lock and not self.shore and (act["lamps"] or act["dehum"]) else 0
        if self.eats_s > max(60, dt): bad(36)
        if self.flat_s > max(300, dt): bad(34)
        if self.deep_s > max(600, dt): bad(31)
        if self.burner and self.people and not self.hand_pressed: bad(35)
        if not self.batt_gas: self.lit_was = act["lit"]
        self.spark_s = getattr(self, "spark_s", 0) + dt if self.batt_gas and (act["outlets"] or act["pump"] or act["flood"] or act["doser"] or act["lamps"] or act["hob"] or act["lit"] != self.lit_was or self.hp != "off" or self.frost_w) else 0
        if self.spark_s > max(15, 2 * dt): bad(37)
        self.open_s = getattr(self, "open_s", 0) + dt if self.burner and (self.win["bath"] or self.door_open) else 0
        if self.open_s > max(60, dt): bad(32)
        self.low_s = getattr(self, "low_s", 0) + dt if self.co_ppm >= C["climate"]["co_hour_ppm"] else 0
        if self.low_s > 3720 and (self.burner or not (act["danger"] or act["siren"])): bad(33)
        if self.obey and self.people and self.siren_held(self.now, act["siren"], 300): self.people = 0          # the siren: everybody is out within five minutes, the knob stays as it was
        # people do what the alarm says: half an hour after "wake up" they have left and turned the knob to Away (ASSUMED)
        if self.obey and self.people and self.asked(self.now, any("WAKE UP" in a for k in ("clm_alarm", "pwr_alarm") for a in heard(k)) or (act["text"] and self.t_room < C["climate"]["cold_alarm_c"]), 1800): self.people = 0; self.knob = "AWAY"; self.key = True; self.night_switch = False
        # and awake people press the button of the diesel heater two minutes after the house asks for it (ASSUMED)
        self.btn["burner_start"] = bool(self.obey and self.people and not self.asleep_hours() and self.want_heat(self.now, any("START THE DIESEL HEATER BY HAND" in a for a in heard("clm_alarm")) and not self.burner, 120))

    def run(self, seconds, dt=1.0, each=None):
        for _ in range(int(round(seconds / dt))):
            if each: each(self)
            self.step(dt)
        return self
