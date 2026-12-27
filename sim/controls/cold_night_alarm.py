# SPDX-License-Identifier: GPL-3.0-or-later
"""The alarm that wakes people on a cold night (ICD-13), as a device of its own beside the simulated house.

Two chains with their own batteries and relays. No controller, server or network is in it, and nothing here can be
switched off by software. It reads the simulated house only through its own sensors, so each of them can be broken.
Figures: the sleeping table in software/control/settings.yaml, and ICD-13 for the rest (all ASSUMED or CALCULATED there).
"""
import control_house as H
C = H.C["climate"]; P = H.C["power"]; T = H.C["trays"]          # trays: warm trays for the thaw water outdoors; until their cold test nobody stays at stay_c or colder
WATCHES = ("shore", "battery", "unit_1", "unit_2", "outside", "bed")
KNOB = {"shore, both": ("shore2", ()), "battery, both": ("battery2", ("shore",)), "shore, one": ("shore1", ("unit_2",)), "battery, one": ("battery1", ("shore", "unit_2"))}      # the unit left out is the garden unit: with it alone nobody sleeps here in frost
WAIT = {"shore": 120, "battery": 0, "unit_1": 120, "unit_2": 120, "outside": 0, "bed": C["bed_wake_s"]}
NO_AIR, ARMED, QUIET, CLEAR, ARM_C = 1200, 14 * 3600, 600, 600, 10


class Chain:
    def __init__(self, i): self.i = i; self.since = {}; self.called = {}; self.gone = {}; self.tested = -1e9; self.green_t = None; self.quiet_t = -1e9; self.button = False; self.lamps = set(); self.sound = False; self.fault = set(); self.stale = {}


class ColdAlarm:
    """faults: {name: how}. Names end in _1 or _2 for the chain; without an end the part is common to both."""
    def __init__(self, house, knob="shore, both", faults=None): self.h = house; self.knob = knob; self.f = faults or {}; self.c = [Chain(1), Chain(2)]; self.warm_t = {1: house.now, 2: house.now}; self.asked = {1: 0.0, 2: 0.0}; self.btn = {}; self.key = False

    def line(self, x):
        row, out = KNOB[self.knob]
        if "shore" in x.called and row.startswith("shore"): row = "battery" + row[-1]
        if ("unit_1" in x.called or "unit_2" in x.called): row = row[:-1] + "1" if "unit_1" not in x.called else "none"
        return max(C["sleep_low_c"][row], T["wind_c"] if T["cold_tested"] else T["stay_c"])          # after the test: this box has no wind meter, so the line for strong wind counts on every night

    def raw(self, x, w, dt):
        """What the sensor of this watch says right now, True = trouble, with its waiting time."""
        h, f, i = self.h, self.f, x.i; soc = h.charge_of
        if w == "shore": return not h.shore
        if w == "battery": return any(f.get(f"meter_{k}") == "dead" or (1.0 if f.get(f"meter_{k}") == "reads full" else soc[k]) <= (P["night_wake_shore"] if self.knob.startswith("shore") and h.shore and h.t_out(h.now) < 0 else P["night_wake"]) for k in "ab")
        if w in ("unit_1", "unit_2"): return not self.live(int(w[-1]))
        if w == "outside": v = h.t_out(h.now); return f.get(f"out_{i}") == "dead" or (v + 10 if f.get(f"out_{i}") == "reads warm" else v) < self.line(x) + (0 if T["cold_tested"] else .01)          # before the test 3 C itself counts as too cold
        v = h.t_room; return f.get(f"bed_{i}") == "dead" or (v + 10 if f.get(f"bed_{i}") == "reads warm" else v) <= C["bed_wake_c"]

    def live(self, n):
        h = self.h; ok = (h.ac_ok and (h.on["a"] or h.on["b"]) and h.faults.get("heatpump") != "dead") if n == 1 else h.gu_ok
        return ok and h.now - self.warm_t[n] < NO_AIR

    def step(self, dt):
        h, f = self.h, self.f; now = h.now; flat = f.get("main battery") == "flat" or not (h.on["a"] or h.on["b"])
        for n in (1, 2):                                       # twenty minutes without warm air while the unit is asked to heat, or not asked while the bed is under 18 C
            asked = h.hp == "heat" if n == 1 else True; kelvin = 15.0 * {"runs, does nothing": 0, "coil thick with frost": .3}.get(h.faults.get("heatpump"), 1) if n == 1 else (15.0 if h.gu_ok else 0)
            if f.get(f"warm_air_{n}") == "stuck on warm" or (asked and kelvin >= C["unit_air_k"]) or (not asked and h.t_room >= 18): self.warm_t[n] = now
        first = any(h.smokes()[k] for k in range(7)) or h.board.nvm.get("why") or h.co or h.batt_gas or any(h.refr.values())
        for x in self.c:
            i = x.i; out = KNOB[self.knob][1]; power = f.get(f"battery_{i}") != "dead"; arm = now - x.tested < ARMED or h.t_out(now) + (25 if f.get(f"frost_{i}") == "reads warm" else 0) <= ARM_C or f.get(f"frost_{i}") == "dead"
            for w in WATCHES:
                if w in out: x.since.pop(w, None); continue
                bad = self.raw(x, w, dt) or f.get(f"wire_{w}_{i}") == "broken" or flat
                if f.get(f"relay_{w}_{i}") == "welded": bad = False
                if not bad: x.since.pop(w, None)
                else: x.since.setdefault(w, now)
                now_cold = w == "bed" and f.get(f"bed_{i}") != "reads warm" and h.t_room <= C["bed_wake_now_c"]
                due = bad and f.get(f"timer_{w}_{i}") != "never ends" and (now - x.since[w] >= (WAIT[w] if not f.get(f"wire_{w}_{i}") and not flat else 0) or now_cold)
                if due and arm:
                    if w not in x.called: x.called[w] = now; x.quiet_t = -1e9; x.green_t = None      # a new cause always sounds
                    x.gone.pop(w, None)
                elif w in x.called and not bad:
                    if now - x.gone.setdefault(w, now) >= CLEAR: x.called.pop(w); x.gone.pop(w)
            stuck = f.get(f"button_{i}") == "stuck"; press = bool(self.btn.get(i)) or stuck
            if press and not x.button and x.called and now - min(x.called.values()) < 7200: x.quiet_t = now
            x.button = press; x.lamps = set(x.called); x.fault = {k for k in (f"battery_{i}", f"siren_{i}") if f.get(k) == "dead"}
            loud = bool(x.called) and now - x.quiet_t >= QUIET and not (self.key and h.key_empty)
            x.sound = power and f.get(f"siren_{i}") != "dead" and loud
            if x.green_t is not None and (now - x.green_t >= ARMED or x.called or not power): x.green_t = None
        other = {1: self.c[1], 2: self.c[0]}
        for x in self.c: x.sound = x.sound or bool(other[x.i].fault) and f.get(f"battery_{x.i}") != "dead" and f.get(f"siren_{x.i}") != "dead" and now - x.quiet_t >= QUIET and not (self.key and h.key_empty)      # a dead part of one chain is told by the other
        self.sound = any(x.sound for x in self.c); self.out_first = first      # an alarm for smoke or gas has its own sound and comes first
        return self

    def test(self):
        """The evening test: the person cuts the supply of every relay in turn and listens for both sirens."""
        h, f = self.h, self.f; row, out = KNOB[self.knob]; charge = min(h.charge_of.values()) >= (C["bedtime_full"] if row.startswith("shore") and h.t_out(h.now) < 2 else .5 if row.startswith("shore") else .9)
        for x in self.c:
            i = x.i; x.tested = h.now; watch = [w for w in WATCHES if w not in out]
            sirens = all(f.get(f"siren_{i}") != "dead" and f.get(f"battery_{i}") != "dead" and f.get(f"relay_{w}_{i}") != "welded" for w in watch)
            fine = sirens and charge and not any(self.raw(x, w, 1) or f.get(f"wire_{w}_{i}") for w in watch) and f.get(f"button_{i}") != "stuck" and all(h.now - self.warm_t[int(w[-1])] < 3600 for w in watch if w.startswith("unit"))
            x.green_t = h.now if fine else None
        return self.green()

    def green(self): return tuple(x.green_t is not None for x in self.c)


def night(house, knob, faults=None, hours=9, dt=20.0, tested=True, each=None):
    """One night in the simulated house. Returns the alarm, whether both lamps were green at bedtime, and when it first sounded (hours, or None)."""
    house.obey = False; house.run(300, 10); a = ColdAlarm(house, knob, faults); a.step(dt); green = a.test() if tested else a.green(); first, t0 = None, house.now
    for _ in range(int(hours * 3600 / dt)):
        if each: each(house, a)
        house.step(dt); a.step(dt)
        if a.sound and first is None: first = (house.now - t0) / 3600
    return a, green, first
