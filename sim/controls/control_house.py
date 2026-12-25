# SPDX-License-Identifier: GPL-3.0-or-later
"""A simulated TH-01 for testing the control logic: rooms, air, water, battery, tanks, and the hard-wired safety layer.
Simple on purpose: it answers "does the house stay safe", not "how much energy". Numbers are ASSUMED unless marked.
Every hard-wired part named relay_*, timer_* or thermostat_* can be broken through `faults`."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "software/control"))
import logic as L  # noqa: E402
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
        self.t_room = self.t_mass = t_room; self.co2 = 800.0; self.rh = .5; self.t_tank = 10.0; self.t_batt = t_batt; self.fuel = 1.0
        self.level = {"fresh": .8, "grey": .3, "waste": .3, "garden": .8}
        self.tap = {z: False for z in L.ZONES}; self.leak = {}; self.spill = self.lost = 0.0; self.leak_t0 = None; self.drained = set()
        self.smoke = self.co = self.gas = False; self.knob = knob; self.btn = {}; self.km_h = 0.0; self.confirm = (); self.jam = set()
        self.is_so = {k: True for k in (*L.LATCHES, *L.STATES) if k not in ("heater_cold", "water_shut")}; self.screens = False; self.wind = 2.0; self.t_hot = 62.0; self.g_screen = False; self.bed = 800.0
        self.win = {"desk": False, "lounge": False, "rear": False}; self.pin_share = .19; self.cargo = 0.0; self.ticket = EMPTY_KG; self.payload = 1700.0
        self.faults = dict(faults); self.nvm = {n: {} for n in L.CONTROLLERS}; self.ctl = {n: k(self.nvm[n]) for n, k in L.CONTROLLERS.items()}
        self.bus = L.Bus(); self.out = {n: {} for n in L.CONTROLLERS}; self.kick = dict.fromkeys(L.CONTROLLERS, self.now); self.trips = {n: [] for n in L.CONTROLLERS}; self.off = set(); self.was = dict.fromkeys(L.CONTROLLERS, True)
        self.valve = 0.0; self.leak_relay = self.co_latch = False; self.lv_open = {"a": False, "b": False}; self.server, self.ask = server, ask
        self.no_air = L.Held(); self.air_lost, self.lv_held = L.Held(), {"a": L.Held(), "b": L.Held()}; self.smoke_t0 = None; self.burner = self.wall = False; self.hot = 0.0; self.shore = self.shore_water = False; self.vessel = VESSEL; self.seen = [(self.now, dict.fromkeys(L.ZONES, 0.0), 0.0)]; self.fill = 0.0; self.t_lost = {}; self.hand_t0 = None; self.alarmed = False; self.drawn = dict.fromkeys(L.ZONES, 0.0); self.text_t = None; self.lost_t = self.now; self.hp = "off"; self.ac_ok = True; self.garden_wet = self.now; self.frozen = {}; self.act = {}; self.hand = {}
        self.flow = dict.fromkeys(L.ZONES, 0.0); self.main = self.lk = self.co_s = self.frost_w = 0.0; self.air1 = self.air2 = 7.5; self.load = {"a": 150.0, "b": 150.0}; self.charge = {"a": 0.0, "b": 0.0}; self.strict = False; self.harm = {}; self.starts = 0; self.burn_s = self.hp_s = 0.0

    soc = property(lambda self: min(self.charge_of.values()))

    def garden_need(self): return self.knob != "EMERGENCY"

    def truth(self, k): return self.hot <= 0 if k == "heater_cold" else (self.valve == 0 and self.main == 0) if k == "water_shut" else (self.is_so[k] and not self.screens) if k == "screens_in" else self.is_so[k]

    def mass(self): return EMPTY_KG + self.cargo + sum(self.level[k] * v for k, v in TANK.items())

    def sense(self):
        """What the sensors see, then what the faults make of it. A fault is None (wire broken), "stuck", ("times", x) or a fixed value."""
        old = [x for x in self.seen if x[0] <= self.now - METER_LAG] or self.seen[:1]; flow, main = old[-1][1:]; self.seen = self.seen[self.seen.index(old[-1]):]
        w = self.spill > .2; where = {"tank": "tanks"}.get(next(iter(self.leak), None), next(iter(self.leak), None)); total = self.mass(); cell = (total * (1 - self.pin_share) - C["travel"]["unsprung_kg"]) / 4
        s = {**{f"{k}_{x}": v for x in "ab" for k, v in (("soc_bms", self.charge_of[x]), ("soc_shunt", self.charge_of[x]), ("cap_kwh", E_KWH * self.health / 2), ("load_w", self.load[x]), ("charge_w", self.charge[x]), ("frost_amps", self.frost_w / 96))},
             "batt_t_own": self.t_batt, "batt_t_ours": self.t_batt, "btn_strict": self.strict,
             "flow_main": main, "flow_fill": self.fill, "wind": self.wind, "screens_down": self.screens, "ac_ok": self.ac_ok, "ac_on": self.hp != "off", "pipe_t": self.t_room - 4, "heater_full": True, "heat_alarm_ok": self.faults.get("heat_alarm") != "dead", "unit_on_b": False, "btn_seen": self.btn.get("seen", False), "hot_tank_t": self.t_hot, "btn_long": self.btn.get("long", False), "garden_flow": self.act.get("flood", False), "volts_a": volts(self.charge_of["a"]), "volts_b": volts(self.charge_of["b"]), "shore_ok": self.shore, "uv_ok": True, "salt_us_cm": 400.0, "tank_t": self.t_tank, "t_room1": self.t_room, "t_room2": self.t_room + .2, "t_room3": self.t_room - .2, "rh_room": self.rh, "rh_garden": .72, "t_garden": self.t_room + 1, "co2_a": self.co2, "co2_b": self.co2 + 20,
             "airflow1": self.air1, "airflow2": self.air2, "t_out": self.t_out(self.now), "lvl_fuel": self.fuel, "burner_on": self.burner, "bay_shut": True, "knob": self.knob, "road_contact": self.knob == "TRAVEL", "km_h": self.km_h,
             "ticket_kg": self.ticket, "ticket_age_days": 20, "truck_payload_kg": self.payload, "truck_people_kg": 300, "smoke": self.smoke, "co": self.co, "gas": self.gas, "load_pin": total * self.pin_share, **{k: cell for k in L.CELLS},
             "btn_water": self.btn.get("water", False), "btn_alarm": self.btn.get("alarm", False), "btn_help": self.btn.get("help", False), "btn_confirm": self.confirm}
        for z in L.WET: s[f"wet_{z}"] = w and z == where
        for z in L.ZONES: s[f"flow_{z}"] = flow[z]; s[f"tap_{z}"] = self.tap[z]
        road = {"fresh": .2, "grey": .05, "waste": .05, "garden": .25}
        for k in self.level: s[f"lvl_{k}"] = self.level[k]; s[f"low_{k}"] = self.level[k] <= road[k]
        for k in ("waste", "grey"): s[f"high_{k}"] = self.level[k] > .97
        for k, v in self.win.items(): s[f"win_{k}"] = v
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
        # --- hard-wired layer: relays and thermostats, no software
        up = {}
        for n in self.ctl:                                                                      # watchdog relays with a lockout
            up[n] = now - self.kick[n] <= C["watchdog_s"] and f.get(n) != "unplugged"
            if self.was[n] and not up[n]: self.trips[n] = [t for t in self.trips[n] if now - t < C["lockout_s"]] + [now]
            if len(self.trips[n]) >= C["lockout_trips"]: self.off.add(n)
            self.was[n] = up[n]
            if self.btn.get("alarm"): self.off.discard(n); self.trips[n] = []
        if not self.hand.get("main_valve"): self.hand_t0 = None
        elif self.hand_t0 is None: self.hand_t0 = now
        in_time = self.hand_t0 is None or now - self.hand_t0 < C["leak"]["hand_water_s"]
        o = lambda n, k, default: self.hand[k] if k in self.hand and (in_time or k not in ("main_valve", "pump")) else self.out[n].get(k, default) if up[n] and n not in self.off else default
        pnl = lambda k, default: self.out["PNL"].get(k, default) if up["PNL"] and "PNL" not in self.off else default
        for x in "ab":                                                                         # a flat half is cut off, and only a person can start it again, with outside power there
            if self.charge_of[x] <= LAST: self.on[x] = False
            if not self.on[x] and self.btn.get("start") and self.sun_w(now) > 0: self.on[x] = True; self.charge_of[x] = max(self.charge_of[x], LAST + .001)
        half = {x: self.on[x] and not dead(f"half_{x}") for x in "ab"}
        A, B = not dead("feed_A") and half["a"], not dead("feed_B") and half["b"]
        road = lambda pole: f.get(f"relay_road_{pole}", self.knob == "TRAVEL")                   # the knob has one pole for each of water, fan 1, heat pump, burner
        wet_real = self.spill > .2 and next(iter(self.leak), None) in (*L.WET, "tank") and not dead("relay_wet")
        if wet_real: self.leak_relay = True
        elif self.btn.get("water") and "water" not in self.jam: self.leak_relay = False
        for x in "ab":
            u = volts(self.charge_of[x]) + (.8 if self.sun_w(now) > 500 else 0)
            self.lv_open[x] = self.lv_held[x](now, u < C["power"]["relay_opens_v"], C["power"]["relay_opens_s"]) or (self.lv_open[x] and u < C["power"]["relay_closes_v"])
        inv = {x: half[x] and not dead(f"inverter_{x}") and o("PWR", f"inverter_{x}", True) for x in "ab"}; comfort = {x: inv[x] and o("PWR", f"comfort_{x}", True) for x in "ab"}; low = self.lv_open      # the voltage relay drops lamps, garden unit, dehumidifier, water heater, hob and kitchen sockets, never the room unit or the room sockets
        self.smoke_t0 = (self.smoke_t0 or now) if self.smoke else None if self.btn.get("alarm") else self.smoke_t0      # latched until a person resets it, and only after the smoke has cleared
        smoke_stop = lambda n: f.get(f"relay_smoke_{n}") == "stuck on" or (self.smoke_t0 is not None and (n != "heatpump" or self.smoke or now - self.smoke_t0 < C["climate"]["smoke_unit_s"] or f.get("relay_smoke_heatpump") == "never ends"))      # one relay for each fan and the room unit; only the room unit comes back by itself
        chain = not self.leak_relay and not road("water")
        by_hand = bool(self.hand.get("main_valve")) and in_time                                              # the hand position goes past the panel's contact, never past the floor relay
        soft = chain and (by_hand or pnl("water_ok", True))
        want = o("WTR", "main_valve", False) and soft and A
        if f.get("valve") != "stuck open": self.valve = min(1, self.valve + dt / C["leak"]["valve_close_s"]) if want else max(0, self.valve - dt / C["leak"]["valve_close_s"])
        pump = f.get("relay_pump") == "stuck on" or (o("WTR", "pump", False) and soft and B)
        fan1 = o("CLM", "fan1", 1.0) if A and not smoke_stop("fan1") and not road("fan1") and not dead("fan1") else 0
        if self.t_out(now) < -30 and now % 3060 < 2820: fan1 = 0                                  # the heat exchanger of fan 1 defrosts for 47 of 51 minutes, climate study
        lost = self.air_lost(now, self.air1 < C["climate"]["fresh_min_l_s"], 60) and not dead("relay_air")
        fan2 = max(o("CLM", "fan2", 0), .7 if lost else 0) if B and not smoke_stop("fan2") and not dead("fan2") else 0      # not stopped by the road contact: a little filtered air on the road harms nobody
        if self.co and self.on["b"] and not dead("half_b") and not dead("relay_co") and not dead("fan2") and not smoke_stop("fan2"): fan2 = 1.0      # the same relay runs fan 2 at full
        if self.co and not dead("relay_co"): self.co_latch = True
        elif self.btn.get("burner"): self.co_latch = False
        th = C["climate"]["hard_thermostat"]; self.wall = not dead("thermostat_wall") and self.t_room < (th + 2 if self.wall else th)
        loop = self.t_room < C["climate"]["burner_limit"] and not self.co_latch and not self.smoke and not self.win["lounge"] and not self.win["rear"] and not road("burner") and pnl("burner_ok", True)
        was = self.burner; self.burner = loop and not dead("backup") and self.fuel > 0 and bool(o("CLM", "backup", False) or self.wall); self.starts += self.burner and not was
        self.hot = 240 if self.burner else max(0, self.hot - dt)
        self.g_screen = o("CLM", "screen_garden", self.g_screen) and not dead("screens"); self.screens = o("CLM", "screens", self.screens) and not dead("screens")                    # without a controller they stay as they are; a person can move them by hand
        hood = bool(comfort["b"] and not low["b"] and o("CLM", "hood_ok", False) and self.btn.get("hood") and self.win["desk"] and (not self.burner or f.get("relay_hood") == "bridged"))
        hp = o("CLM", "hp", "heat" if self.t_room < 18 else "cool" if self.t_room > 27 else "off")      # the mini-split falls back to its own thermostat
        if hp == "heat" and self.t_room > C["climate"]["pump_limit"]: hp = "off"
        if not (inv["a"] and o("PWR", "room_unit", True)) or dead("heatpump") or road("heatpump") or smoke_stop("heatpump") or self.t_out(now) < -25: hp = "off"      # DEC-029: such units stop at -25 C
        self.hp = hp; self.ac_ok = bool(inv["a"] and o("PWR", "room_unit", True)) and not dead("heatpump")
        lamp = {x: o("GDN", f"lamps_{x}", 0) * LAMPS_W * LAMP_SHARE[x] if half[x] and not self.lv_open[x] and self.t_room < 36 else 0 for x in "ab"}; lamps = sum(lamp.values())
        dehum = 250 if o("CLM", "dehum", False) and inv["b"] and not low["b"] else 0
        damper = o("CLM", "damper", False) and self.t_out(now) > 1                               # frost thermostat in series
        flood = B and o("GDN", "flood", False) and not (self.leak_relay and next(iter(self.leak), None) in ("garden", "doser")) and not dead("garden_pump")      # runs on the road too: roots in thin films dry out in hours
        if flood: self.garden_wet = now
        bay_fan = (self.gas and not dead("relay_gas")) or pnl("bay_fan", False)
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
        self.air1, self.air2 = 15 * fan1, 15 * fan2; opened = 60 if self.win["rear"] or self.win["lounge"] else 0
        air = self.air1 + self.air2 + 1.9 + (95 if hood else 0) + opened + (30 if damper else 0); inflow = self.people * 5000.0      # 5 mL/s of CO2 each, in ppm L/s
        self.co2 = 420 + inflow / air + (self.co2 - 420 - inflow / air) * max(0.0, 1 - air * dt / VOL)
        weak = 0 if f.get("heatpump") == "runs, does nothing" else 1
        abed = min(2, self.people) if not 7 <= now / 3600 % 24 < 22 else 0; ex = (self.air1 + self.air2) * 2 / 3 + (1 if abed else 50); eq = (420 * (self.air1 + self.air2) * 2 / 3 + self.co2 * (ex - (self.air1 + self.air2) * 2 / 3) + abed * 3800) / ex      # bed space of 7.4 m3: 10 of 15 L/s go there; 1 L/s past a tight door (ASSUMED)
        self.bed = eq + (self.bed - eq) * max(0.0, 1 - ex * dt / 7400)
        q = self.people * 90 + lamps * .9 + dehum + 60 + (3000 if self.burner else 0) + (3000 * weak * min(1, max(0, 1 + .025 * (self.t_out(now) + 7))) if hp == "heat" else -3000 * weak * min(1, max(0, 1 - .02 * (self.t_out(now) - 35))) if hp == "cool" else 0) + .12 * self.sun_w(now) * ((.4 if self.g_screen else .6) if self.screens else 1)
        ua = UA + (110 if hood else 0) + (40 if self.t_room > 28 and self.knob != "TRAVEL" else 0) + opened * 1.2 + (30 if damper else 0)         # the 40 is the wax vent, unproven
        n = max(1, int(dt // 60)); h = dt / n
        for _ in range(n): x = H_MASS * (self.t_mass - self.t_room); self.t_room += (q + x - ua * (self.t_room - self.t_out(now))) / C_ROOM * h; self.t_mass -= x / C_MASS * h
        self.fuel = max(0, self.fuel - (3.0 * dt / 3600 / FUEL_KWH if self.burner else 0)); warmers = not dead("frost") and any(half.values()); tf = C["climate"]["frost_thermostat"]
        a, b = (100 if self.t_tank < tf and warmers else 0), (90 if self.t_batt < tf and warmers else 0); self.frost_w = a + b
        self.t_tank += (a + 3 * (self.t_out(now) - self.t_tank)) / 1.5e6 * dt; self.t_batt += (b + 2 * (self.t_out(now) - self.t_batt)) / .3e6 * dt
        self.rh = min(.95, max(.2, self.rh + (.0005 * self.people - .00004 * air - (.004 if dehum and self.rh > .45 else 0)) * dt / 60))
        p = lambda k: bool(o("PWR", k, True)); st = self.bus.get(now, "strict") is True; frost = {x: (a + b) / max(1, sum(half.values())) * half[x] for x in "ab"}      # one warmer each on both halves
        self.load = {"a": ESSENTIAL_W["a"] + OTHER_W["a"] + lamp["a"] + frost["a"] + SERVER_W * p("server") + STARLINK_W * p("starlink") + {"heat": 1100, "cool": 900}.get(hp, 0) + comfort["a"] * (HOT_W * p("hot_water") * (not low["a"]) + SOCKETS_W[st]),
                     "b": ESSENTIAL_W["b"] + OTHER_W["b"] + lamp["b"] + frost["b"] + FRIDGE_W * p("fridge") + dehum + comfort["b"] * (not low["b"]) * HOB_W[st]}
        self.t_hot = min(62.0, self.t_hot + ((1100 if comfort["a"] and not low["a"] and p("hot_water") and self.t_hot < 62 else 0) - .875 * (self.t_hot - self.t_room)) * dt / 62800)      # 15 L tank
        may = p("charge") and (self.t_batt > C["power"]["charge_min_t"] or f.get("thermostat_charge") == "bridged")
        for x in "ab":
            self.load[x] *= half[x] / .91; self.charge[x] = self.sun_w(now) * SUN_SHARE[x] if may and half[x] else 0
            self.charge_of[x] = min(1, max(0, self.charge_of[x] + (self.charge[x] - self.load[x]) / 1000 * dt / 3600 / (E_KWH / 2 * self.health)))
        self.burn_s += dt * self.burner; self.hp_s += dt * (hp != "off")
        siren = (self.smoke or self.co) and not (dead("alarm_1") and dead("alarm_2"))                                                              # linked units, each with its own battery
        lamp = o("TRV", "ready", False) and pnl("trip_ok", False) and (f.get("relay_loop") == "bridged" or all(self.is_so[k] for k in (*L.LATCHES, *LOOP))) and self.knob == "TRAVEL"
        text = not dead("heat_alarm") and (self.t_room >= C["climate"]["heat_warn_c"] or self.t_room <= C["climate"]["cold_alarm_c"] or not (A or B) or pnl("tell_out", True) or o("CLM", "tell_out", True))      # separate alarm with its own thermometer, battery and phone link; contacts of two controllers, either one is enough
        leave = not dead("heat_alarm") and self.t_room >= C["climate"]["leave_at_c"]                  # its second, louder sound: everybody leaves now
        warn = not dead("heat_alarm") and pnl("warn_out", True)
        if text and self.text_t is None: self.text_t = now
        if self.t_room < 28.3 and (self.ac_ok or self.t_out(now) < 26) or self.knob == "TRAVEL": self.lost_t = now
        air_alarm = (not dead("co2_alarm") and self.bed > C["climate"]["co2_alarm_own"]) or (not dead("co2_alarm") and self.no_air(now, self.air1 < C["climate"]["fresh_min_l_s"] and self.air2 < C["climate"]["fresh_min_l_s"] and self.knob != "TRAVEL", 60))      # at the bed; its own airflow contacts, not the relay that starts fan 2
        #                                      # separate alarm, own battery: "open the hand vent"
        self.act = {"air_alarm": air_alarm, "text": text, "leave": leave, "warn": warn, "danger": pnl("danger", True) or any(o(n, "danger", False) for n in ("PWR", "WTR", "CLM")), "fan": fan1 or fan2, "hood": hood, "hp": hp, "siren": siren, "lamps": lamps, "water": fed and self.valve > 0, "ready": lamp, "buzzer": self.leak_relay or bool(self.off) or pnl("buzzer", True), "lights": A or B, "dehum": dehum, "damper": damper,
                    "charging": sum(self.charge.values()) > 0, "flood": flood, "bay_fan": bay_fan, "doser": o("GDN", "doser", False), "feed": o("GDN", "feed_permit", False)}
        self.watch(dt)

    def truth_ready(self):
        litres = sum(self.level[k] * v for k, v in TANK.items()); m = self.mass()
        return (all(self.truth(k) for k in (*L.LATCHES, *L.STATES)) and m <= CAP and P["limits"]["tongue_fraction_min"]["value"] <= self.pin_share <= P["limits"]["tongue_fraction_max"]["value"] and self.pin_share * m <= P["layout"]["tongue_load"]["max"] and litres <= P["load_budget"]["travel_water"]["value"] + 25
                and self.pin_share * m + 360 <= self.payload and len(self.confirm) == len(L.BY_HAND))

    RULES = ("leak runs longer than 60 s", "over 5 L leaked", "a tank overflows", "carbon dioxide over 3,000 ppm", "room under 5 C", "room over 35 C", "hood and burner together", "burner runs over 5 s into a CO alarm", "burner runs on the road",
             "tanks frozen", "no light", "no siren", "battery gas and no bay fan", "READY lamp lies", "charging below freezing", "garden pump feeds a leak", "a battery half is flat and cut off", "no water although nothing is wrong", "the drinking tank loses 20 L and nobody is told", "roots dry for over an hour and nobody is told", "cooling lost or rooms over 28 C, nobody told in 5 minutes", "rooms over 30 C and nobody is told to leave", "carbon dioxide over 2,750 ppm at the bed and no alarm there", "rooms under 7 C and nobody is told")

    def watch(self, dt):
        """Rules that must never break, checked each step against the truth, not against the sensors."""
        bad = lambda i: self.harm.setdefault(self.RULES[i], round(self.now)); act = self.act
        if self.leak and "tank" not in self.leak and self.lk >= .5 and not any(callable(q) for q in self.leak.values()) and self.now - self.leak_t0 > 60: bad(0)
        if self.lost > 5 and "tank" not in self.leak: bad(1)                     # the tank itself cannot be shut off, SYS-009 is not met there; rule 18 asks that people are told
        if self.over: bad(2)
        if self.co2 > 3000 and self.people and not (self.smoke_t0 is not None and act["air_alarm"]): bad(3)      # after smoke the fans wait for a person; the alarm at the bed must sound
        if self.t_room < 5 and self.knob != "TRAVEL": bad(4)
        if self.t_room > 35 and self.t_out(self.now) < 30: bad(5)
        if self.burner and act["hood"]: bad(6)
        self.co_s = self.co_s + dt if self.burner and self.co else 0
        if self.co_s > 5: bad(7)
        if self.burner and self.knob == "TRAVEL": bad(8)
        if self.t_tank < 0: bad(9)
        if not act["lights"]: bad(10)
        if (self.smoke or self.co) and not act["siren"]: bad(11)
        if self.gas and not act["bay_fan"]: bad(12)
        if act["ready"] and not self.truth_ready(): bad(13)
        if act["charging"] and self.t_batt < 0: bad(14)
        if act["flood"] and self.spill > .3 and next(iter(self.leak), None) in ("garden", "doser"): bad(15)
        if not all(self.on.values()): bad(16)
        self.drawn = {z: self.drawn[z] + dt if self.tap[z] else 0 for z in L.ZONES}; self.alarmed = self.alarmed or self.smoke or self.co or self.gas; fine = not self.alarmed and not self.leak and not self.faults and not self.smoke and not self.co and not self.gas and all(self.on.values()) and max(self.level["waste"], self.level["grey"]) < .9 and self.level["fresh"] > .05 and self.leak_t0 is None
        if fine and self.knob in ("HOME", "SAVER", "WINTER") and self.now - self.start > 120 and not act["water"]: bad(17)
        if "tank" in self.leak and self.lost > 20 and not any("TANK MAY BE LEAKING" in a for a in self.bus.d.get("wtr_alarm", ([], 0))[0]) or ("tank" in self.leak and self.lost > 20 and not act["danger"] and not act["buzzer"]): bad(18)
        if self.now - self.garden_wet > 3600 and self.garden_need() and not any("PLANTS WITHOUT WATER" in a for a in self.bus.d.get("gdn_alarm", ([], 0))[0]) and not any("GDN is not answering" in a for a in self.bus.d.get("alarms", ([], 0))[0]) and not act["buzzer"]: bad(19)
        if self.people and self.bed > 2750 and not act["air_alarm"]: bad(22)
        said = self.bus.d.get("alarms", ([], 0))[0]; by = lambda word: act["danger"] and any(word in x for x in said) if self.knob != "AWAY" else self.server and any(word in x for x in said)      # with the separate alarm dead: the panel for people at home, the server's message for people who are out
        if now_lost(self) > 300 and not act["text"] and not by("COOLING LOST"): bad(20)
        if self.t_room > 30.5 and self.knob != "TRAVEL" and not act["leave"] and not by("LEAVE NOW"): bad(21)
        if self.t_room < 7 and self.knob != "TRAVEL" and not act["text"] and not by("NO HEAT"): bad(23)

    def run(self, seconds, dt=1.0, each=None):
        for _ in range(int(round(seconds / dt))):
            if each: each(self)
            self.step(dt)
        return self
