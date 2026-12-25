# SPDX-License-Identifier: GPL-3.0-or-later
"""The digital twin of TH-01, first version: the real control code (software/control/logic.py) and its hard-wired layer run a house whose heat, air moisture, garden, water, hot water and
two battery halves act on each other. It joins existing models and holds no second copy of them:

  controls, relays, taps, leaks, carbon dioxide, rules   sim/controls/control_house.py    rooms, garden, climate machines, sun   sim/moisture/house.py
  loads of each half, efficiencies                       electronics/power/size.py        daily water and energy                 params/th01.yaml
SIMULATED from ASSUMED inputs. Nothing is measured."""
import importlib.util, sys
import numpy as np, pandas as pd, yaml
import sources as S
import physics as X
import size as E
H = X.H; I = S.I
sys.path.insert(0, str(S.CONTROLS / "software/control"))
_spec = importlib.util.spec_from_file_location("control_house", S.CONTROLS / "sim/controls/control_house.py"); C = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(C); L = C.L
KWH = {k: v["value"] for k, v in H.P["energy_full"].items()}; LIT = {k: v["value"] for k, v in H.P["water"].items()}
CLI, WAT, BAT, SOL, SHORE, AID, LOOP = I["climate"], I["water"], I["battery"], I["solar"], I["shore"], I["helpers"], I["loop"]; L.CFG["power"]["charge_min_t"] = -99      # each half has its own hardware limits here, see boxes()
DC, AC = E.C["dcdc"]["eff"], E.INV["eff"]; ESS = E.ess_half()
ESS_FANS, FRIDGE = (sum(l["run"] for l in E.C["loads"] if key in l["n"]) for key in ("fresh-air fans", "Refrigerator"))      # the first is 0 since the fresh-air exchanger has a row of its own that is not essential

# ---- the seams: each line of the control thread's house that the twin replaces must be there exactly once
_file = (S.CONTROLS / "sim/controls/control_house.py").read_text(encoding="utf-8"); _src = _file[_file.index("class House:"):]
def _cut(start, end): a = _src.index(start); assert _src.count(start) == 1, start; b = _src.index(end, a); return _src[a:b]
SEAMS = [
    (_cut("        q = self.people * 90 + lamps", "        self.fuel = max(0"), "        self.climate(dt, dict(lamps=lamps, dehum=dehum, damper=damper, hood=hood, hp=hp, unit_b=comfort[self.garden_half] and not low[self.garden_half], opened=opened))\n"),
    (_cut("        self.t_tank += (a + 3", "        self.rh = min("), "        self.boxes(dt, a, b)\n"),
    (_cut("        self.rh = min(", "        p = lambda k: bool("), ""),
    (_cut("        self.load = {\"a\": ESSENTIAL_W", "        self.t_hot = min("), "        self.load = self.loads(lamp, frost, comfort, inv, low, p, st, hp, hood, dehum, half)\n"),
    (_cut("        self.t_hot = min(", "        may = p("), "        self.heat_water(dt, comfort['ab'[self.heater_on_b]] and not low['ab'[self.heater_on_b]] and p('hot_water') and not (self.heater_on_b and self.cooking) and not (self.lock and self.garden_half == 'a'))\n"),
    ("self.load[x] *= half[x] / .91; self.charge[x] = self.sun_w(now) * SUN_SHARE[x] if may and half[x] else 0", "self.load[x] *= half[x]; self.charge[x] = self.source(x, now, may and half[x])"),
    ("(self.charge[x] - self.load[x]) / 1000", f"(self.charge[x] * {BAT['each_way']} - self.load[x] / {BAT['each_way']}) / 1000"),
    ('"rh_garden": .72, "t_garden": self.t_room + 1', '"rh_garden": self.rh_g, "t_garden": self.t_g'),
    ('if not (inv["a"] and o("PWR", "room_unit", True)) or dead("heatpump")', 'if not (inv["b" if self.room_unit_on_b else "a"] and o("PWR", "room_unit", True)) or dead("heatpump")'),
    ('self.ac_ok = bool(inv["a"] and', 'self.ac_ok = bool(inv["b" if self.room_unit_on_b else "a"] and'),
    ('self.burner = loop and', 'self.burner = loop and not (self.people and not self.awake and not self.heater_asleep) and'),
    ('LAST + .001)', 'LAST + .0001)'),      # starting a flat half by hand must not be a gift of energy
    ('"unit_on_b": False', '"unit_on_b": self.room_unit_on_b'),
    ('dehum = 250 if o("CLM", "dehum", False) and inv["b"] and not low["b"] else 0', 'dehum = 250 if o("CLM", "dehum", False) and inv[self.garden_half] and not low[self.garden_half] else 0'),
    ("(90 if self.t_batt < tf and warmers else 0)", "0"),
    ('half = {x: self.on[x] and not dead(f"half_{x}") for x in "ab"}', 'half = {x: self.on[x] and not dead(f"half_{x}") and not self.cut[x] for x in "ab"}'),
    ("st = self.bus.get(now, \"strict\") is True; frost = {x: (a + b)", "st = self.bus.get(now, \"strict\") is True; frost = {x: (a * (not self.tanks_by_air) + b)"),
    ("LAMPS_W * LAMP_SHARE[x]", "self.lamp_plan * self.lamp_share[x]"),
    ('"heater_full": True', '"heater_full": self.level["fresh"] > .03 or self.filled'),
]
for _a, _b in SEAMS: assert _src.count(_a) == 1, f"the control thread's house has changed, look at: {_a[:90]}"; _src = _src.replace(_a, _b)
_ns = vars(C); exec(_src, _ns); ControlledHouse = _ns["House"]


class Seen:
    """The bus with some keys read from another place."""
    def __init__(self, bus, key): self.bus, self.key = bus, key
    def get(self, now, k, *a, **q): return self.bus.get(now, self.key(k), *a, **q)
    def __getattr__(self, n): return getattr(self.bus, n)


class Twin(ControlledHouse):
    """body: a file name in bodies/. start: local standard time. plan: crops as in the moisture study. people_do: called before each step with (twin, hours since the start)."""
    def __init__(self, body="gooseneck-short", site="Atlanta", start="2024-04-17 00:00", plan="full", people=2, knob="HOME", soc=.8, health=1.0, place=None, jacket=None, t_room=20.5, rh=.5, snow=False, shore_w=0.0, ground=None, people_do=None, wx=None, steam=True, t_garden=22.0, wet=None, fixes=(), vents=True, ua=1.0, vapor=1.0, turn=0, clear=None, hold=None, room_for=45, **k):
        self.body = X.make_body(yaml.safe_load((S.HERE / "bodies" / f"{body}.yaml").read_text(encoding="utf-8"))); C.VOL = self.body["vol"] * 1000; self.run_ = Twin.kernel = getattr(Twin, "kernel", None) or X.compile_step()
        self.body["ua"] *= ua; X.weather_as(site, turn, clear, hold); d = X.sun_and_plants(site, plan, H.A); self.thirst = vapor; t0 = pd.Timestamp(start); local = d.day + pd.to_timedelta(d.hour, unit="h"); i0 = int(np.argmax(local.values >= np.datetime64(t0.floor("h")))); assert local.iloc[i0] == t0.floor("h"), start
        self.wx = {c: d[c].values[i0:i0 + 24 * room_for].astype(float) for c in ("temp_air", "wo", "pressure", "g_room", "g_garden", "other", "shade", "sun_mol", "lamp", "mol", "flat", "tilt50", "vapor_kg", "south", "dry_day", "dry_hour")}
        self.panels = {"roof": dict(SOL["roof_panels"]), "ground": dict(SOL["ground_panels"])}; self.dry_ground = {"never": None, "day": "dry_day", "hour": "dry_hour"}["never" if clear is not None else wet or I["wet_ground"]]
        if wx: wx(self.wx)
        self.place = dict(I["battery_places"][place or I["battery_place"]]); C.E_KWH = 2 * self.place["kwh"]; self.jacket, self.jacket_day = jacket, -1 if jacket is None else None
        self.cut = dict.fromkeys("ab", False); self.no_charge = dict.fromkeys("ab", False); self.warming = dict.fromkeys("ab", False); self.warm_w = dict.fromkeys("ab", 0.0); self.store = I["rooms"]["moisture_store"]
        self.day0 = t0; self.base_hour = t0.hour + t0.minute / 60; self.snow, self.shore_w, self.ground, self.people_do, self.steam_on, self.vents = snow, shore_w, SOL["ground_in_use"] if ground is None else ground, people_do, steam, vents
        self.t_g = t_garden; self.rh_g = .65; self.w = H.wrh(t_room, rh, self.wx["pressure"][0]); self.filled = True; self.lamp_plan = 0.0; self.winter = plan == "winter"; self.shower_fan = False; self.t_water = min(20.0, t_room); self.cooking = 0.0; self.steam = 0.0; self.warm = {"bath": WAT["shower_rise_k"], "kitchen": WAT["kitchen_rise_k"]}; self.awake = True
        self.cans = I["diesel"]["cans_l"]; self.r = {}; self.sum = dict.fromkeys(("sun", "lamps", "load", "room_unit", "garden_side", "hot", "wasted", "mol", "mol_plan", "caught", "vapor", "stopped", "fresh", "diesel", "shore", "people_steam", "vented", "sun_in", "burner", "wet_walls", "blocked", "pack_heat", "warmers"), 0.0); self.each = {}; self.log = []; self.peak_ac = {"a": 0.0, "b": 0.0}; self.catch_lost = 0.0; self.visits = []; self.over_ac = 0.0
        super().__init__(t_out=self.outdoor, people=people, hour=self.base_hour, knob=knob, soc=soc, sun_w=lambda now: sum(self.pv(now).values()) + self.shore, t_room=t_room, health=health, **k)
        self.rh = rh; self.shore = shore_w > 0; self.cells = dict.fromkeys("ab", max(self.t_out(self.now), 5.0)); self.t_stop = -1e9; self.t_mol = float(self.wx["mol"][:24].mean()); self.t_tank = max(5.0, self.t_tank); self.t_moved = self.t_plug = -1e9; self.shore_heat = 0.0; self.lamp_share = dict(C.LAMP_SHARE)
        for f in fixes: f(self)

    def advise(self, name, change, see=None):
        """Puts a change of the control code behind controller `name`: change(house, out, say) returns nothing and edits both. see(house, key): another key to read from the bus."""
        c = self.ctl[name]; old = c.step
        def step(now, s, bus):
            out, say = old(now, s, Seen(bus, lambda k: see(self, k)) if see else bus); change(self, out, say); return out, say
        c.step = step

    # ---- time and weather
    def at(self, name, now, smooth=False):
        x = (now - self.start) / 3600 + self.base_hour % 1; i = int(x); v = self.wx[name]; return float(v[i] if not smooth else v[i] + (v[i + 1] - v[i]) * (x - i))      # plain numbers: the control code asks "is True", and numpy's True is not
    def outdoor(self, now): return float(self.at("temp_air", now, True))
    def hours(self): return (self.now - self.start) / 3600

    # ---- solar and other sources, W into each battery half before the battery's own loss
    def pv(self, now):
        roof, tilt = self.at("flat", now), self.at("tilt50", now); s = dict(I["snow"] if self.snow else dict(roof=1.0, ground=1.0)); s["ground"] *= self.at(self.dry_ground, now) if self.dry_ground else 1.0; eff = H.val("power", "solar_efficiency") * E.PV["w"] / 1000
        return {x: min(eff * (self.panels["roof"][x] * roof * s["roof"] + self.panels["ground"][x] * tilt * s["ground"] * self.ground), SOL["charge_set_a"][x] * 53.0) for x in "ab"}
    def source(self, x, now, allowed):
        if not allowed: self.sum["blocked"] += self.pv(now)[x] * self.dt / 3.6e6; return 0.0      # packs too hot or too cold, or the half is off
        s = self.pv(now)[x]
        if self.no_charge[x]:      # too cold or too hot to charge: the sun feeds only the warmer, a post feeds the loads past the battery (inverter/chargers pass it through)
            took = min(s, self.warm_w[x]); grid = min(max(0.0, min(self.shore_w, SHORE["most_w"]) - self.shore_heat) / 2 * self.shore, max(0.0, self.load[x] / BAT["each_way"] ** 2 - took)); h = self.dt / 3.6e6; self.sum["blocked"] += (s - took) * h; self.sum["sun"] += took * h; self.sum["shore"] += grid * h; return took + grid
        g = max(0.0, min(self.shore_w, SHORE["most_w"]) - self.shore_heat) / 2 * self.shore + (E.C["truck"]["w"] * (x == "a") if self.km_h > 5 and self.truck else 0); room = max(0.0, (1 - self.charge_of[x]) * C.E_KWH / 2 * self.health * 3.6e6 / self.dt / BAT["each_way"] + self.load[x] / BAT["each_way"] ** 2)      # what the half can still take in this step
        used = min(s, room); grid = min(g, room - used); h = self.dt / 3.6e6; self.sum["sun"] += used * h; self.sum["wasted"] += (s - used) * h; self.sum["shore"] += grid * h; return used + grid

    # ---- rooms and garden
    def climate(self, dt, u):
        now = self.now; mode = L.CFG["modes"].get(self.bus.get(now, "mode") or "START", L.CFG["modes"]["START"]); hp = "off" if self.now - self.t_stop < 180 or (self.lock and self.room_unit_on_b and self.cooking) else u["hp"]; to = self.t_out(now); ok_b = u["unit_b"] and not self.cooking and to >= CLI["unit_stop_c"]; cool_b = ok_b and not self.no_units      # garden machines pause while the hob runs, DEC-024
        strict = self.bus.get(now, "strict") is True; cool = max(mode["cool"], L.CFG["power"]["strict_cool_above"]) if strict else mode["cool"]; heat = mode["heat"]
        if not self.up("CLM"): heat, cool = 18.0, 27.0                                                                 # the unit's own thermostat
        a1, a2 = self.air1, self.air2; fan = CLI["shower_fan_l_s"] if self.shower_fan and self.steam_on and self.up("CLM") else 0.0; hood = CLI["hood_l_s"] if u["hood"] else 0.0
        inside, down = self.at("shade", now), self.screens; pas = CLI["screen_pass"]; other = self.at("other", now); south = self.at("g_room", now) - other
        room_sun = (south * min(inside, pas) + other * pas) if down else south * inside + other; garden_sun = self.at("g_garden", now) * (min(inside, pas) if self.g_screen else inside)
        sun_mol = self.at("sun_mol", now) * (min(1.0, pas / inside) if self.g_screen else 1.0); lamp_mol = u["lamps"] * H.MOLKWH / 1000; mol = sun_mol + lamp_mol; self.t_mol += (mol - self.t_mol) * dt / 86400; n = H.A["night_vapor"]
        vapor = self.thirst * H.A["vapor_l_mol"] * ((1 - n) * mol + n * self.t_mol) * (0.25 if self.level["garden"] < .05 else 1.0)
        awake = self.awake and self.people and self.knob not in ("AWAY", "TRAVEL")
        unit = dict(qmax0=CLI["cool_w"] if cool_b else 1e-3, qdry=(CLI["cool_w"] * cool_b + CLI["dryer_w"]) if ok_b and u["dehum"] and not self.no_dryer else 1e-3, gheat=CLI["garden_heat_w"] if cool_b else 0.0, qheat=CLI["room_heat_w"] if hp == "heat" else 0.0, hset=heat + CLI["set_band"], cset=cool - CLI["set_band"],
                    qroom=CLI["cool_w"] * (1 - H.A["hot_derate"] * max(0.0, to - 35)) if hp == "cool" else 0.0, qburn=(CLI["burner_w"] if self.burner else 0.0) + self.dryer_heat)
        unit["qlimit"] = max(unit["qroom"], CLI["dryer_w"] if ok_b and u["dehum"] else 1e-3)
        if self.faults.get("heatpump") == "runs, does nothing": unit.update(qheat=0.0, qroom=0.0)
        warm = strict and to < 15; steam = max(0.0, self.steam - self.steam_cook) * (1 - CLI["steam_caught"] * bool(fan)) + self.steam_cook * (1 - CLI["steam_caught"] * bool(hood)); fanned = bool(self.door_fan and self.t_room > 26 and any(self.on.values())); src = self.people * H.val("moisture", "people") / 2 / 24 + steam      # warm: strict saver in the cold, exchanger off, supply fan without heat recovery
        self.shore_heat = 0.0; unit["qburn"] += self.loop_heat
        if self.shore_heaters and self.shore and self.t_room < heat: self.shore_heat = float(SHORE["heaters_w"][0] + SHORE["heaters_w"][1] * (self.t_room < heat - 1)); unit["qburn"] += self.shore_heat
        if self.tanks_by_air and self.t_tank < L.CFG["climate"]["frost_thermostat"]: unit["qburn"] -= 100.0
        leak = H.val("air", "leakage") * (CLI["road_leak_times"] if self.knob == "TRAVEL" else 1) + (hood + fan + (1.2 * u["opened"] if u["opened"] else 0.0)) * 3.6 / self.body["vol"]
        use = unit | dict(fresh=a1 + a2, ervs=H.A["ervs"] * (not warm) * a1 / max(1e-6, a1 + a2), leakach=leak, people=self.people * I["people"]["heat_w"], buf=self.store, winflow=H.A["window_flow_l_s"] if self.open_windows or (awake and self.vents and not hp == "cool") else 0.0, grh=min(H.A["garden_rh"], L.garden_limit(to)), gvent=H.A["garden_vent_l_s"] if u["damper"] else 1e-6, rset=self.dry_to or H.A["room_rh_set"], ervm=H.A["erv_moist"] * (not warm) * a1 / max(1e-6, a1 + a2))
        if fanned: use |= dict(gleak=AID["door_fan_l_s"], gmaxt=min(H.A["garden_max_t"], cool))      # the garden unit follows the rooms
        self.fan_on = fanned; self.exchanger_off = warm
        wx = dict(to=to, wo=self.at("wo", now, True), p=self.at("pressure", now), sun_room=room_sun, sun_garden=garden_sun, lamp=u["lamps"], vapor=vapor, src=src, base=self.indoor_w)
        (self.t_room, self.t_mass, self.t_g, self.w), r = X.step(self.run_, dt, (self.t_room, self.t_mass, self.t_g, self.w), wx, use, self.body); self.rh, self.rh_g, self.r = r["rh_room"], r["rh_garden"], r
        over = self.w - H.wsat(self.t_room, self.wx["pressure"][0])      # air cannot hold more: the rest is water on cold walls and windows
        if over > 0: self.w -= over; self.rh = r["rh_room"] = 1.0; self.sum["wet_walls"] += over * 1.2 * self.body["vol"] * self.store
        h = dt / 3600; g = r["garden_side_w"] + r["garden_dry_w"] + (r["dry_w"] - r["garden_dry_w"]) * (hp != "cool")      # the rooms are dried by their own unit while it cools, else by the dryer; the garden always by half B
        self.dryer_heat = (r["cond_garden"] * H.HFG / dt + r["garden_dry_w"]) if ok_b and not cool_b and self.t_room > 22 else 0.0      # without the garden unit the plain dryer leaves its heat in the house
        self.garden_w = g; self.room_w = max(0.0, r["cool_w"] + r["heat_w"] + r["dry_w"] - g); s = self.sum
        self.coil_fan = r["fan_w"]; s["mol"] += mol * h; s["mol_plan"] += self.at("mol", now) * h; s["vapor"] += r["vapor"]; s["stopped"] += r["plants_stopped"]; s["people_steam"] += src * h; s["lamps"] += u["lamps"] * h / 1000; s["room_unit"] += self.room_w * h / 1000; s["garden_side"] += g * h / 1000; s["vented"] += r["lost_garden"]; s["sun_in"] += r["sun_w"] * h / 1000; s["burner"] += CLI["burner_w"] * self.burner * h / 1000
        got = r["cond_garden"] + r["cond_room"]; s["caught"] += got; loops = LIT["garden_water"]; x = self.level["garden"] + (got - r["vapor"] - H.HARVEST_WATER * dt / 86400) / loops; self.catch_lost += max(0.0, x - 1) * loops; self.level["garden"] = min(1.0, max(0.0, x))

    def boxes(self, dt, a, b):
        """The two battery halves and the two tanks under the floor. Tank losses from the house model's geometry. t_batt, the one thermometer of the control code, shows the half that is further from comfort."""
        to, u, P, e = self.t_out(self.now), self.body["under"], self.place, BAT["each_way"]; near = to + self.box_air; out_w_k = P["jacket_w_k"] if self.jacket else P["out_w_k"] * self.windy; self.loop_heat = 0.0; alive = {x: self.on[x] and self.faults.get(f"half_{x}") != "dead" for x in "ab"}
        warmest = max(self.cells.values()); self.loop_on = bool(self.box_loop and P["loop_w_k"] and warmest > (LOOP["off_c"] if self.loop_on else LOOP["on_c"]) and warmest > self.t_room + 1 and any(self.on.values()))
        for x in "ab":
            c = self.cells[x]; lost = (self.charge[x] * (1 - e) + self.load[x] * (1 / e - 1)) * self.heat_share; own = P["own_w"] * alive[x] + lost; sun = P["sun_w"] * self.at("flat", self.now) / 1000 * (.2 if self.jacket else 1); fed = self.pv(self.now)[x] > 50 or self.shore
            self.warming[x] = c < (P["warm_off_c"] if self.warming[x] else P["warm_on_c"]); self.warm_w[x] = P["warmer_w"] * bool(self.warming[x] and alive[x] and not self.cut[x] and self.faults.get("frost") != "dead" and (not P["own_heater"] or self.charge_of[x] >= .5 or fed))
            inward = (P["rooms_w_k"] + P["loop_w_k"] * self.loop_scale * self.loop_on) * (c - self.t_room); self.loop_heat += inward; self.sum["pack_heat"] += own * dt / 3.6e6; self.sum["warmers"] += self.warm_w[x] * dt / 3.6e6
            self.cells[x] = c = c + (own + sun + self.warm_w[x] - inward - out_w_k * (c - near)) / (P["kj_k"] * 1e3) * dt
            self.no_charge[x] = c >= self.stop_c(x) or c < P["charge_min_c"] + self.no_charge[x] or (self.no_charge[x] and c >= P["again_c"] - (P["stop_c"] - self.stop_c(x))); self.cut[x] = c > P["off_high_c"] or c < P["off_low_c"] + 2 * self.cut[x] or (self.cut[x] and c > P["off_high_c"] - 4)
        self.too_hot = any(self.no_charge.values()); hot, cold = max(self.cells.values()), min(self.cells.values()); self.t_batt = hot if hot - 25 > 15 - cold else cold
        self.t_water += WAT["tank_w_k"] * (self.t_room - self.t_water) * dt / (4186 * max(20.0, self.level["fresh"] * L.TANKS["fresh"]))
        k, top = (sum(u[n][i] for n in ("treated greywater", "waste tank")) for i in (0, 1)); water = 4186 * (self.level["grey"] * LIT["tank_grey"] + self.level["waste"] * LIT["tank_waste"]) + 3e4
        self.t_tank += (a + k * (to - self.t_tank) + top * (self.t_room - self.t_tank)) / water * dt

    def heat_water(self, dt, may):
        lo, hi = WAT["heater_c"]; self.boil = bool(may and self.shore_heat < sum(SHORE["heaters_w"]) and (self.t_hot < (hi if getattr(self, "boil", False) else lo))); q = sum(self.flow[z] * dt / 60 * 4186 * self.warm.get(z, 0.0) for z in ("bath", "kitchen")) if self.t_hot > 40 else 0.0
        self.t_hot += ((WAT["heater_w"] * self.boil - self.tank_loss * (self.t_hot - self.t_room)) * dt - q) / 62800; self.sum["hot"] += WAT["heater_w"] * self.boil * dt / 3.6e6

    # ---- loads of each half, W at the battery
    indoor_w = 200.0; garden_w = room_w = coil_fan = 0.0; dt = 30.0; boil = False
    def loads(self, lamp, frost, comfort, inv, low, p, strict, hp, hood, dehum, half):
        m = "strict" if strict else "saver" if self.bus.get(self.now, "mode") == "SAVER" else None; sv = E.SAVER_W.get(m, {}); wake = 1.35 if self.awake and self.people else .35 if self.people else .10      # devices and lights: 17 h awake, 7 h asleep, little when nobody is there
        dev = (sv.get("lights_devices", KWH["room_devices"])) * 1000 / 24 * wake; pump = sv.get("pumps", KWH["pumps"]) * 1000 / 24; more = lambda air: max(0.0, KWH["fans"] * 1000 / 24 * air / 15 - ESS_FANS / 2)
        ac = {"a": comfort["a"] * dev + WAT["heater_w"] * self.boil + self.room_w + self.coil_fan * (hp == "cool"), "b": comfort["b"] * (not low["b"]) * (self.cooking + (60 if hood else 0)) + self.garden_w + self.coil_fan * (hp != "cool")}; g = self.garden_w + self.coil_fan * (hp != "cool")
        if self.heater_on_b: q = WAT["heater_w"] * self.boil; ac["a"] -= q; ac["b"] += q
        if self.garden_half == "a": ac["b"] -= g; ac["a"] += g
        dc = {"a": 15 * p("server") + 30 * p("starlink") + more(self.air1) * (not self.exchanger_off) + AID["door_fan_w"] / 2 * self.fan_on + AID["tank_air_w"] * self.tanks_by_air + LOOP["w"] * self.loop_on + CLI["burner_own_w"] * self.burner, "b": pump * comfort["b"] + more(self.air2) + AID["door_fan_w"] / 2 * self.fan_on - FRIDGE * (not p("fridge")) + 8 * self.shower_fan}
        if self.room_unit_on_b: ac["b"] += self.room_w; ac["a"] -= self.room_w
        for x in "ab": self.peak_ac[x] = max(self.peak_ac[x], ac[x]); self.over_ac += self.dt / 3600 * (ac[x] > E.INV["w40"])
        out = {x: ESS[x.upper()] - self.spared / 2 + dc[x] / DC + ac[x] / AC + E.INV["zero_w"] * bool(inv[x]) + lamp[x] + frost[x] + self.warm_w[x] for x in "ab"}
        fixed = sum((ESS[x.upper()] - self.spared / 2 + dc[x]) * bool(half[x]) for x in "ab") + ac["a"] - g * (self.garden_half == "a") - self.room_w * (not self.room_unit_on_b) - WAT["heater_w"] * self.boil * (not self.heater_on_b) + self.tank_loss * (self.t_hot - self.t_room) - self.coil_fan * (hp == "cool") + comfort["b"] * self.cooking; self.indoor_w = max(0.0, fixed); return out
    dryer_heat, box_air, windy, loop_scale, heat_share, stop_at = 0.0, 0.0, 1.0, 1.0, float(BAT["heat_share"]), None      # box_air: air round the packs warmer than the weather file's, K; windy: times the heat loss outdoors; stop_at: another temperature at which charging stops
    def stop_c(self, x): return self.stop_at or self.place["stop_c"]
    heater_asleep = I["diesel"]["asleep"]; tank_loss, spared = .875, 0.0      # hot tank, W/K; spared: electronics that draw less than in system.yaml, W for both halves together
    too_hot, box_loop, loop_on, loop_heat = False, True, False, 0.0
    room_unit_on_b = wants_hob = truck = no_units = no_dryer = no_feed = open_windows = joined = shore_heaters = tanks_by_air = door_fan = fan_on = exchanger_off = False; heater_on_b = lock = False; moves = 0; garden_half = "b"; dry_to = None; steam_cook = 0.0      # no_units: the garden unit is broken. joined: what if the two halves were one battery
    def up(self, n): return self.faults.get(n) not in ("unplugged", "frozen") and n not in self.off and any(self.on.values())

    # ---- one step of everything
    def step(self, dt):
        self.dt = dt
        if self.people_do: self.people_do(self, self.hours())
        x = int(self.hours() + self.base_hour % 1) // 24 * 24; mode = L.CFG["modes"].get(self.bus.get(self.now, "mode") or "START", L.CFG["modes"]["START"])      # the garden plan of this day; a winter plan already has the winter mode's share in it
        if self.jacket_day is not None and self.jacket_day != x: self.jacket_day, self.jacket = x, bool(self.wx["temp_air"][x:x + 240].mean() < 10)      # looked at once a day: the jacket is on if the next ten days are colder than 10 C on average
        self.lamp_plan = float(self.wx["lamp"][x:x + 24].max()) / (mode["lamps"] or 1 if self.winter else 1)
        out = self.out["GDN"]; want = self.level["garden"] < (WAT["garden_target"] if self.tap["garden"] else WAT["garden_target"] - .05); self.tap["garden"] = bool(want and not self.no_feed and out.get("feed_permit") and self.up("GDN"))
        fuel = self.fuel; super().step(dt); s = self.sum; h = dt / 3600; self.sum["diesel"] += (fuel - self.fuel) * I["diesel"]["tank_l"]
        self.level["garden"] = min(1.0, self.level["garden"] + self.flow["garden"] * dt / 60 / LIT["garden_water"]); self.level["waste"] = min(1.0, max(0.0, self.level["waste"] + (WAT["drained_l_day"] * bool(out.get("doser")) - WAT["evaporated_l_day"] / 2 * self.people * (self.level["waste"] > .05)) * dt / 86400 / LIT["tank_waste"]))
        if self.joined: self.charge_of.update(dict.fromkeys("ab", sum(self.charge_of.values()) / 2))
        s["load"] += sum(self.load.values()) * h / 1000; s["fresh"] += sum(self.flow.values()) * dt / 60
        self.log.append((self.hours(), self.t_out(self.now), self.t_room, self.t_g, self.rh, self.rh_g, self.co2, self.bed, self.charge_of["a"], self.charge_of["b"], self.load["a"], self.load["b"], self.charge["a"] + self.charge["b"], self.act["lamps"], self.level["fresh"], self.level["grey"], self.level["waste"], self.level["garden"], self.t_batt, self.t_tank, self.t_hot, self.fuel, float(self.burner), float(self.people), float(self.awake), self.room_w, self.garden_w, self.r["loss_w"], self.t_mass, self.t_water, sum(self.pv(self.now).values()), self.air1 + self.air2, float(self.act["text"]), float(self.act["leave"]), float(self.act["ready"]), float(self.too_hot), max(self.cells.values()), min(self.cells.values()), float(self.shore)))

    LOG = "h t_out t_room t_garden rh_room rh_garden co2 co2_bed soc_a soc_b load_a load_b charge lamps fresh grey waste garden t_batt t_tank t_hot fuel burner people awake room_unit garden_side losses t_mass t_water sun air told leave ready hot_stop cells_high cells_low plugged".split()
    def table(self): return pd.DataFrame(self.log, columns=self.LOG)
