# SPDX-License-Identifier: GPL-3.0-or-later
"""House wiring plans from wiring.yaml: draws one SVG a sheet and tries the logic with every broken wire and every stuck contact.
   python electronics/power/wiring.py          draws electronics/power/wiring/E*.svg and writes faults.md beside them
It proves only that the plan as written does what it says. Timers count as finished; voltages, sizes and real parts are not in it."""
import copy
import functools
import itertools
import math
import re
from concurrent.futures import ProcessPoolExecutor
from html import escape
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
C = yaml.safe_load((HERE / "wiring.yaml").read_text(encoding="utf-8"))
PART = lambda e: isinstance(e, str) and (e.startswith("[") or re.fullmatch(r"F\d+", e))      # fuse or plain part: only passes power on


def fill(x, **k):
    if isinstance(x, str):
        for a, b in k.items(): x = x.replace("$" + a, b)
        return x
    return [fill(e, **k) for e in x] if isinstance(x, list) else x


def expand(drawn=False):
    """All lines of the house. drawn: only half A and board 1, as on the sheets."""
    out = []
    for s in C["sheets"]:
        for l in s["lines"]:
            ks = [{}] if l.get("once") else [{"h": h} for h in "AB"] if s.get("each_half") else [{"b": b, "o": "21"[int(b) - 1]} for b in "12"] if s.get("boards") else [{}]
            for k in ks[:1] if drawn else ks: out.append({**l, "sheet": s["id"], "from": fill(l["from"], **k), "row": fill(l["row"], **k), "to": fill(l["to"], **k), "key": f"{l['n']}{k.get('h') or k.get('b') or ''}"})
    return out


LINES = expand()
for _l in LINES: _l["live"] = [e for e in _l["row"] if not PART(e)]      # what can open
COILS = {t for l in LINES for t in l["to"] if t[0] not in "=>"}


def contacts(row):
    for e in row:
        if isinstance(e, list):
            for b in e: yield from contacts(b)
        elif not PART(e): yield e


MADE = {t: [i for i, l in enumerate(LINES) if t in l["to"]] for l in LINES for t in l["to"]}      # name to the lines that make it
USES = {}                                                                                          # name to the lines that listen to it
for _i, _l in enumerate(LINES):
    for _n in [c.lstrip("/") for c in contacts(_l["row"])] + _l["from"]: USES.setdefault(_n, set()).add(_i)
PLAIN = sorted({c.lstrip("/") for l in LINES for c in contacts(l["row"])} - COILS)
OPEN_AT_REST = ("START.", "OUTS.", "BOXB.", "BOXO.", "RESET.", "ARST.", "HBS", "SEEN", "GCC", "LEAKR.", "MUTE.", "NLbat", "NLslp", "COVB", "COVD", "KEY.", "FLS.", "OUT10.", "ZSH", "FILLB", "RB1", "RB2", "DVO", "T40", "RINA", "RINB", "TOV", "DFON", "CANR", "PNLW", "HANDW", "KNOPEN", "TESTB", "HOF", "WOB", "LSL", "LSN", "VLW")      # not pressed, not chosen, not shut, not cold; ZSH: a tap runs, so the house valve stands open; T40: hot water in the pipes
HEALTHY = {c: not c.startswith(OPEN_AT_REST) for c in PLAIN}


@functools.cache
def family(n):
    hit = [c for c in HEALTHY if c == n or re.match(re.escape(n) + r"([.\d]|$)", c)]; assert hit, n
    return hit


class House:
    """Relays with a memory. cut: lines with a broken wire. weld: (line key, contact) stuck closed. stuck: relays that never let go. frozen: contacts of a sensor that says "well" for ever."""
    def __init__(self, cut=(), weld=(), stuck=(), frozen=(), primary=None):
        self.cut, self.weld, self.stuck = set(cut), set(weld), set(stuck); self.frozen = set(frozen); self.hold = set(); self.asked, self.count = set(), "AB"; self.x = dict(HEALTHY); self.live = set(primary or C["primary"]); self.on, self.nodes, self.run, self.go = set(stuck), set(), set(), [False] * len(LINES)

    def closed(self, key, e):
        if isinstance(e, list): return any(all(self.closed(key, y) for y in b) for b in e)
        if PART(e) or (key, e) in self.weld: return True
        no = e[0] != "/"; n = e if no else e[1:]; return (n in self.on if n in COILS else self.x[n]) == no

    def fed(self, l):
        if l["key"] in self.cut or not any(f in self.live or f in self.nodes for f in l["from"]): return False
        for e in l["live"]:
            if not self.closed(l["key"], e): return False
        return True

    def copy(self):
        h = copy.copy(self); h.x, h.live, h.on, h.nodes, h.run, h.go = dict(self.x), set(self.live), set(self.on), set(self.nodes), set(self.run), list(self.go); return h

    def settle(self, dirty=None):
        """One line after the other, as real relays move: of two that lock each other out, one wins. Only lines that can have changed are looked at again."""
        dirty = set(range(len(LINES))) if dirty is None else set(dirty)
        for _ in range(60):
            if not dirty and (late := {c for h in "AB" if not {f"KS{h}", f"KSC{h}"} & self.on for c in self.x if c.startswith(f"TQ.{h}") and not self.x[c] and c not in self.frozen}): dirty = set().union(*(USES[c] for c in late)); self.x |= dict.fromkeys(late, True)      # the clock of the filling goes back once both stop relays are out
            if not dirty: self.run = {t[1:] for i, l in enumerate(LINES) if self.go[i] for t in l["to"] if t[0] == "="}; return self
            now, dirty = sorted(dirty), set()
            for i in now:
                self.go[i] = self.fed(LINES[i])
                for t in LINES[i]["to"]:
                    if t[0] == "=": continue
                    n = t.lstrip(">"); where = self.nodes if t[0] == ">" else self.on; is_on = any(self.go[j] for j in MADE[t]) or t in self.stuck or t in self.hold and t in self.on
                    if is_on != (n in where): (where.add if is_on else where.discard)(n); dirty |= USES.get(n, set())
        raise RuntimeError("the relays never come to rest")

    def set(self, **k):
        """Names with a dot are written with two underscores. A family such as RED moves all its poles."""
        dirty = set()
        for n, v in k.items():
            hit = family(n.replace("__", "."))
            for c in hit:
                if c not in self.frozen and self.x[c] != v: self.x[c] = v; dirty |= USES[c]
        return self.settle(dirty)

    def off(self, switch="MAIN"):
        """A hand opens the main or red switch while the house runs. The two cut-off timers hold on: 0.5 s later the box opens and takes back 'allowed', 1.5 s after the switch our own cut-off follows."""
        last, box = {"KSTA", "KSTB"}, {"KSUA", "KSUB"}; late = lambda names: {i for i, l in enumerate(LINES) if names & set(l["to"])}
        self.hold = last | box; self.set(**{switch: False}); self.hold = last; self.settle(late(box)); self.set(AD=False, AC=False, RUNS=False); self.hold = set(); return self.settle(late(last))

    def unlock(self):
        """As the professional does: half at rest, turn the key, let go. The box is off meanwhile and allows nothing."""
        self.settle(); self.set(MAIN=False, AD=False, AC=False, RUNS=False); self.set(KEY=True); self.set(KEY=False); return self.set(MAIN=True)

    def start(self):
        """As people do: lock cleared, everything well, press start and both hand resets, let go, start window over, the box runs and allows, fill window over."""
        self.unlock(); self.set(ARST=True); self.set(ARST=False); self.set(START=True, RESET=True, LEAKR=True); self.set(START=False, RESET=False, LEAKR=False); self.set(TW=False); self.set(BOXB=True); self.set(RUNS=True, AD=True, AC=True); return self.set(BOXB=False).set(TF=False, TQ=False, TB=False).set(DFON=True, CANR=True).set(DFON=False, CANR=False).set(HOSA=False, HOSB=False, HOFA=True, HOFB=True).set(HOFA=False, HOFB=False).set(HOSA=True, HOSB=True)

    def fault(self, cut=(), weld=(), stuck=(), frozen=()):
        """Something breaks while the house runs."""
        self.cut, self.weld, self.stuck, self.frozen = self.cut | set(cut), self.weld | set(weld), self.stuck | set(stuck), self.frozen | set(frozen); return self.settle()

    def night(self, post=True): return self.set(NLday=False, NLslp=True, NLp30=post, NLbat=not post, NLnop=not post, NLwat=post)

    def turn(self, stuck=()):
        """The garden's three valves follow their current, those in stuck stay where they are."""
        for i, x in enumerate(("LEAF", "WALL", "ROOT"), 1):
            if i not in stuck: out = f"XV{x}" in self.run; self.set(**{f"VLP{i}": not out, f"VLW{i}": out})
        return self

    def water_out(self, *places, stuck=()):
        """Selector on these places, button pressed and let go, valves turn."""
        self.set(LSN=False); self.set(LSN=bool(places), **{f"LSL{i}": i in places for i in (1, 2, 3, 4)}); self.set(WOB=True).set(WOP=False); return self.set(WOB=False).set(WOP=True).turn(stuck)

    def ask_hob(self): return self.set(HBS=True).set(HBS=False)
    def end_hob(self): return self.set(HBE=False).set(HBE=True)


AIR = {"EXCHANGER", "SPAREFAN", "BEDFAN", "DOORFAN", "HOOD", "MIXFANS", "GARDENFAN", "HOODFLAP", "GARDENFLAP", "EXCFAST"}      # every fan that may bring smoke or gas in; the gas fans at the units come on top
UNITS = {"ROOMUNIT", "GARDENUNIT"}
TRAYS = {"TRAYLOW", "TRAYUP"}      # warm trays under the outdoor units: live only with a unit
MATS = {"REARMATA", "REARMATB", "FRONTMATA", "FRONTMATB"}      # dirty tanks
GASFANS = {f"GASFAN{x}" for x in ("R1", "R2", "R3", "R4", "G1", "G2", "G3")}
LOOPS = {"LOOPLEAF", "LOOPWALL", "LOOPROOT"}      # the garden's three loop pumps
UNDER = {"DOSING", "XVREJECT", "WATERPUMP", "UVLAMP", "GARDENFEED", "XV104"}      # stand under the room unit: off together
LAMPS = {"STRIPSA", "STRIPSB", "BARSA", "BARSB"}
HEAT = {"WATERHEATER", "HOB", "COOKER", "PREHEATER"}
CHARGE = {"SOLARA", "SOLARB", "SHOREA", "SHOREB", "TRUCKCHARGE"}
WARM = {"WARMA", "WARMB"}
STAY = {"STAYIN1", "STAYIN2"}
SIRENS = {"SIREN1", "SIREN2"}
HALVES = {"node:BUSA", "node:BUSB"}
KEEP = HALVES | {"node:SH"}      # goes on
# what happens, what must then be off, what must be on
CASES = {
    "Main switch off": (dict(MAIN=False), HALVES | {"node:SH"} | CHARGE | WARM | UNITS | TRAYS | HEAT | LAMPS | AIR, set()),
    "Red switch off": (dict(RED=False), HALVES | {"node:SH"} | CHARGE | WARM | UNITS | TRAYS | HEAT | LAMPS | AIR, set()),
    "Battery gas": (dict(BG=False), AIR | UNITS | TRAYS | LAMPS | HEAT | GASFANS | UNDER | WARM | MATS | HALVES, SIRENS),
    "Refrigerant": (dict(RGR=False), UNITS | TRAYS | LAMPS | HEAT | AIR - {"EXCHANGER", "SPAREFAN"} | LOOPS | UNDER, SIRENS | GASFANS | {"EXCHANGER"}),
    "One gas fan of the room unit without air": (dict(GFR__1=False), UNITS | TRAYS | LAMPS | HEAT | UNDER, {"EXCHANGER"}),
    "One gas fan of the garden unit without air": (dict(GFG__3=False), UNITS | TRAYS | LAMPS | HEAT | UNDER, {"EXCHANGER"}),
    "Garden at 30 °C": (dict(LT30=False), LAMPS, {"EXCHANGER"} | GASFANS),
    "No air through the exchanger": (dict(AIRX=False), {"PREHEATER"}, GASFANS),
    "Half A off, exchanger still": (dict(RUNS__A=False, AD__A=False, AC__A=False, DROP__A=False, AIRX=False), {"PREHEATER"}, set()),
    "Smoke": (dict(SM=False), AIR | UNITS | TRAYS | HEAT | LAMPS | {"node:SH", "DOORMAGNET"} | GASFANS, set()),
    "Carbon monoxide": (dict(CO=False), AIR | UNITS | TRAYS | GASFANS, set()),
    "On the road": (dict(PARK=False), AIR | UNITS | TRAYS | LAMPS | HEAT | {"XV101+XV102", "XVIN"} | UNDER, set()),
    "Frame live": (dict(FV=False), {"node:SH", "SHOREA", "SHOREB"} | SIRENS, STAY | {"EXCHANGER"}),
    "Battery case too cold": (dict(COLD1=False, COLD2=False, W6H1=False, W6H2=False, AC=False), CHARGE, KEEP),
    "Cells frozen, case warm": (dict(W6H1=False, W6H2=False, AC=False), CHARGE, KEEP),
    "Battery too hot": (dict(HOT1=False, HOT2=False, AC=False), CHARGE | WARM, KEEP),
    "Lamp switch at the bed": (dict(BEDL=False), LAMPS, {"EXCHANGER"}),
    "Doorway fan, OFF pressed": (dict(DFOFF=False), {"DOORFAN"}, UNITS | {"EXCHANGER", "BEDFAN"}),
    "Can of the dosing machine at 9 L": (dict(CAN9=False), {"GARDENFEED"}, set()),
    "The same can at 13 L": (dict(CAN9=False, CAN13=False), {"GARDENFEED", "DOSING", "XVREJECT"}, LOOPS | {"CANLAMP"}),
    "The same can taken out": (dict(CANIN=False), {"DOSING", "XVREJECT"}, LOOPS),
    "Leak tray under the dosing machine wet": (dict(DTAPE=False), {"GARDENFEED", "DOSING", "XVREJECT"}, LOOPS | {"CANLAMP"}),
    "A plug at the can pulled for the daily emptying": (dict(DPLG=False, DTROF=False, CAN13=False, CAN9=False), {"DOSING", "XVREJECT"}, LOOPS),
    "Trough under the drain coupling wet": (dict(DTROF=False), {"GARDENFEED", "DOSING", "XVREJECT"}, LOOPS | {"CANLAMP"}),
    "Floor wet": (dict(FLOOR=False), {"XV101+XV102", "WATERPUMP", "FLUSHPUMP", "XVIN"}, set()),
    "The program finds a leak": (dict(MAINV=False, TAPS=False, XVO=False), {"XV101+XV102", "WATERPUMP"}, {"UVLAMP"}),
    "Fire outside": (dict(WHEEL=False), AIR | UNITS | TRAYS | HEAT | GASFANS | {"DOORMAGNET"}, SIRENS),
}


def lost(h, off, on):
    """What is wrong: things that should be off and run, and things that should run and don't."""
    is_on = lambda x: x[5:] in h.nodes if x.startswith("node:") else set(x.split("+")) <= h.run
    return sorted(x for x in off if is_on(x)) + sorted("no " + x for x in on if not is_on(x))


def case(name, house=None, **faults):
    event, off, on = CASES[name]; h = house.copy() if house else House(**faults).start(); return lost(h.set(**event), off, on)


BASES = {"both climate units on": {}, "cooking, both climate units off": {"HBS": True}, "drying in frost": {"ASK__CK1": False, "ASK__WH": False, "OUT3": False}, "asleep on a post": {"NLday": False, "NLslp": True, "NLnop": False}}      # what the household is doing
PAIRS = ("HTO", "OUT10", "FROST", "HOBA", "SM", "CO", "BG", "WHEEL", "FV", "LT30", "WET", "HOT75", "battery probe", "H60", "RUNS", "TB", "TF", "TQ")      # two devices: odd and even contacts
HALVED = ("HOT75", "battery probe", "H60", "RUNS", "TB", "TF", "TQ", "KEY")                                                   # and own ones for each half


def sensors():
    """Families of contacts that hang on one device. Every gas fan has its own air switch."""
    out = {}
    for c in PLAIN:
        f, _, pole = c.partition("."); f = {"H45": "battery probe", "H53": "battery probe"}.get(f, f)
        out.setdefault(" ".join([f, *(pole[0] if f in HALVED else ""), *("21"[int(c[-1]) % 2] if f in PAIRS else ""), *(c[-2] if f in ("GFR", "GFG") else "")]), set()).add(c)
    return out


def one_fault(f):
    """What one fault that arises while the house runs leaves running in each case. Only that counts, and a call on which no sounder works. A siren that the fault itself had set off before the event is not counted. Second: does it stop all fresh air by itself?"""
    h = running().fault(**f); out = {}
    for state in BASES.values():
        g = h.copy().set(**state); g = g.set(HBS=False) if "HBS" in state else g      # a press, then let go
        for n in CASES:
            event, off, on = CASES[n]; h2 = g.copy().set(**event); bad = lost(h2, off, on); bad = [b for b in bad if not b.startswith("no ") and not (b in SIRENS and b in g.run)] + (["NO SOUND"] if on & (SIRENS | STAY) and not h2.run & (SIRENS | STAY) else [])
            if bad: out[n] = sorted(set(out.get(n, [])) | set(bad))
    return out, not h.run & {"EXCHANGER", "SPAREFAN"}


@functools.cache
def _running(): return House().start()
def running(): return _running().copy()


def single_faults():
    return [("cut", l["key"], dict(cut=[l["key"]])) for l in LINES] + [("weld", (l["key"], c), dict(weld=[(l["key"], c)])) for l in LINES for c in contacts(l["row"])] + [("stuck", r, dict(stuck=[r])) for r in sorted(COILS)] + [("frozen", n, dict(frozen=c)) for n, c in sensors().items()]


def try_all():
    """Each case with one contact welded, one relay stuck, one wire broken, one whole sensor frozen on "well"."""
    F = single_faults(); out = {n: dict(plain=case(n), cut={}, weld={}, stuck={}, frozen={}) for n in CASES}; NO_AIR.clear()
    with ProcessPoolExecutor() as pool:
        for (kind, name, _), (got, still) in zip(F, pool.map(one_fault, [f for *_, f in F], chunksize=8)):
            if still: NO_AIR.append(f"{kind} {name}")
            for n, bad in got.items(): out[n][kind][name] = bad
    return out


NO_AIR = []
# ---------------------------------------------------------------- full drains: a stop in warm weather only
DRAINS = {      # what stands full, which unit must stop in warm weather
    "Rooms unit's funnel full, or its wire cut": (dict(LVR=False), {"ROOMUNIT"}), "Kitchen funnel full, or its wire cut": (dict(LVG=False), {"GARDENUNIT"}),
    "Rear dirty tank at 90%, or its wire cut": (dict(LR90=False), {"GARDENUNIT"}), "Drinking pipe leaks, all tapes wet": (dict(FLOOR=False), set()), "Everything full": (dict(LVR=False, LVG=False, LR90=False), UNITS)}


def drain_fault(f):
    """One fault, then each drain. Warm outdoors: who runs on against the drain, who stops though its own drain is free, who still runs. Cold: who loses the power that a free drain would leave, whether the cold or the full drain comes first."""
    out = {}
    for n, (event, rest) in DRAINS.items():
        h = running().fault(**f); free = h.run & UNITS; warm = h.copy().set(**event); c = h.copy().set(OUT10=True); own = c.run & UNITS; cold = (warm.copy().set(OUT10=True).run & c.set(**event).run) & UNITS; warm = warm.run & UNITS
        out[n] = dict(wrong=sorted(warm & rest), less=sorted((own | free) - cold), other=sorted(free - rest - warm), heats=sorted(own), cools=sorted(warm))
    return out


def try_drains():
    F = single_faults()
    with ProcessPoolExecutor() as pool: return list(zip(F, pool.map(drain_fault, [f for *_, f in F], chunksize=16)))


def drain_page():
    R = try_drains(); say = lambda k, n: f"line {n} broken" if k == "cut" else f"{n[1]} in line {n[0]} stuck" if k == "weld" else f"{n} stuck"; F = lambda x: ", ".join({"ROOMUNIT": "rooms", "GARDENUNIT": "garden"}[i] for i in sorted(x)) or "none"
    pick = lambda n, i: "; ".join(say(k, m) for (k, m, _), got in R if got[n][i]) or "none"
    o = ["", "## Full drains: a stop in warm weather only", "", "Over 10 °C outdoors a full drain takes the power of its own unit. Under 10 °C it takes nothing, so heating stays.", "", "| What stands full | Warm outdoors: stops | runs on | Cold outdoors: has power | Single faults that let it run on in warmth | that take power in the cold which a free drain would leave | that stop a unit with a free drain | Single faults that leave no unit in warmth |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for n, (event, _) in DRAINS.items():
        warm = running().set(**event).run & UNITS; o.append(f"| **{n}** | {F(UNITS - warm)} | {F(warm)} | {F(running().set(**event).set(OUT10=True).run & UNITS)} | {pick(n, 'wrong')} | {pick(n, 'less')} | {pick(n, 'other')} | {sum(not got[n]['cools'] for _, got in R) if warm else 'all: both stop'} of {len(R)} |")
    both = [m for (k, m, _), got in R if k == "cut" and not got["Everything full"]["heats"]]
    return o + ["", f"**Broken wires that take the heating of BOTH units by themselves, full drains or free ones: {len(both)}** (lines {', '.join(f'{x[:3]} on board {x[3:]}' if len(x) > 3 else x for x in both)}). They belong to gas, smoke, fire, parking and air alarms, where a broken wire has to count as the alarm. The frost valves in the pipes need neither unit nor power."]


# ---------------------------------------------------------------- the start lock
LOCKS = {      # what must lock the START button until the professional's key
    "Battery gas": dict(BG=False), "Battery at 45 °C": dict(H45=False), "Battery at 53 °C": dict(H53=False), "Power bay at 75 °C": dict(HOT75=False), "Water at the batteries": dict(WET=False),
    "Fire outside": dict(WHEEL=False), "Both halves drop out, nobody switched": dict(RUNS=False, AD=False, AC=False, DROP=False)}


def runs(h): return bool({"V24A", "V24B"} & h.nodes)


def press(h, button="START", filling=(), box=True, trips=False):
    """One whole start by a person: START, filling, FULL, BOX. filling: a danger that comes and goes while it fills. box: it says yes. trips: it drops out right after. True: a half came on at some moment; with a danger or a trip only what comes after that counts. h.count: the halves that count, h.asked: the halves whose box was asked to run."""
    on = lambda: any(f"BUS{x}" in h.nodes for x in h.count); key = "BOXO" if button == "OUTS" else "BOXB"; no = dict(RUNS=False, AD=False, AC=False, DROP=False); h.asked = set()
    def hold_box(): h.set(**{key: True}); h.asked |= {x for x in "AB" if f"BOXKEY{x}" in h.run}; yes = {f"{n}__{x}": True for x in "AB" if f"BOXKEY{x}" in h.run for n in no}; h.set(**yes) if box and yes else None; came = on(); h.set(**{key: False}); return came
    h.set(**no, VEQ=False, TW=True, TF=True, TQ=True, TB=True); h.set(**{button: True}); came = on(); h.set(**{button: False}); h.set(TW=False); came |= on()
    if filling: h.set(**filling).set(**dict.fromkeys(filling, True)); came = on()
    h.set(VEQ=True, DROP=True); h.set(TQ=False); came |= hold_box()
    if trips: h.count = "".join(h.asked); h.set(**no); came = on(); h.set(DROP=True); came |= hold_box()      # a half whose box a fault had kept from running has not tripped
    h.set(TB=False); came |= on(); h.set(TF=False); return came | on()


def owner_tries(h):
    """Everything an owner can reach: both switches, START and BOX inside and outside, all resets, a jammed button, the truck plug, and waiting for a power loss. Names the try that brought a half back."""
    def flick(s): h.off(s); h.set(DROP=False); h.set(**{s: True})
    def resets(): h.set(ARST=True, RESET=True, LEAKR=True); h.set(ARST=False, RESET=False, LEAKR=False)
    if not any(f"BUS{x}" in h.nodes for x in h.count) and press(h): return "START"
    for s in ("MAIN", "RED"):
        flick(s); resets()
        if press(h): return f"{s} off and on, START"
    h.set(START=True, BOXB=True, TW=True, TB=True, TF=True, TQ=True, VEQ=True); flick("RED"); h.set(DROP=True, **{f"{n}__{x}": True for x in "AB" if f"BOXKEY{x}" in h.run for n in ("RUNS", "AD", "AC")})
    if any(f"BUS{x}" in h.nodes for x in h.count): return "START and BOX jammed"
    h.set(START=False, BOXB=False, RUNS=False, AD=False, AC=False, PARK=False); flick("RED")
    if press(h, "OUTS"): return "START outside"
    h.set(PARK=True); live, h.live = h.live, set(); h.settle(); h.live = live; h.settle(); flick("MAIN"); resets()
    return "after a power loss" if press(h) else None


def switched_off(f): return running().fault(**f).off().set(DROP=False).set(MAIN=True)


def lock_fault(f):
    """Each danger while the house runs, and again in the middle of a start; a trip right after the start; a box that refuses."""
    out = {}
    for n, e in LOCKS.items():
        trip = "RUNS" in e; h = running().fault(**f).set(**e); out[n] = owner_tries(h if trip else h.set(**dict.fromkeys(e, True)))
        if trip: continue
        h = switched_off(f); out[n + ", during the filling"] = "the start goes on" if press(h, filling=e) else owner_tries(h)
    h = switched_off(f); out["Half trips right after its start"] = "BOX again" if press(h, trips=True) else owner_tries(h) if h.asked else None
    h = switched_off(f); press(h, box=False); h.count = "".join(h.asked); out["Box refuses to run"] = owner_tries(h) if h.asked else None; return out      # asked: a fault that keeps START, the fill window or BOX dead leaves the box at rest, and nothing has gone wrong yet


def try_lock():
    """The danger comes, goes away again, and the owner tries everything: with all parts well, then with each single fault."""
    F = single_faults(); out = {n: dict(plain=x, cut={}, weld={}, stuck={}, frozen={}) for n, x in lock_fault({}).items()}
    with ProcessPoolExecutor() as pool:
        for (kind, name, _), got in zip(F, pool.map(lock_fault, [f for *_, f in F], chunksize=8)):
            for n, way in got.items():
                if way: out[n][kind][name] = [way]
    return out


# ---------------------------------------------------------------- can one 24 V supply carry what hangs on it?
CONVERTER = yaml.safe_load((HERE / "system.yaml").read_text(encoding="utf-8"))["dcdc"]
LOST24 = {"supply A gone, B alone": ("V24B", dict(cut=["110A"])), "supply B gone, A alone": ("V24A", dict(cut=["110B"])), "A gone, and the voltage watch KVA stuck in": ("V24B", dict(cut=["110A"], stuck=["KVA"])), "B gone, and the voltage watch KVB stuck in": ("V24A", dict(cut=["110B"], stuck=["KVB"])),
          "both well, A set higher and feeding the bar": ("V24A", {}), "both well, B's own machines": (None, {}), "both batteries off, the post's supply alone": ("PSD", {})}


LATE = {"=LOOPLEAF": 1, "=LOOPWALL": 1, "=LOOPROOT": 1, "=GARDENFEED": 1, "=WATERPUMP": 1, "=FLUSHPUMP": 2, "=DOSING": 3}      # after supply comes back: 1 seconds later (KLB; the pump waits for its lamp), 2 a minute (KVB), 3 half an hour (KVA)
PULL_IN, CONTACTORS = 12, set(C["parts"]["ac"]["coils"] + C["parts"]["pair"]["coils"])      # W more while a large contactor pulls in, A


def coil_w(r): return sum(C["parts"][k]["w"] for k in ([k for k, p in C["parts"].items() if r in p.get("coils", [])] or relays_for(r)))


def one_supply(name):
    """Watts on one 24 V supply: everything running at the same time, and the largest single start on top. Coldest hour, all machines asked for."""
    bar, f = LOST24[name]; h = running().set(OUT10=True, OUT3=False).fault(**f); behind = {"SL1", "SL2"}; own = [b for b in ("V24A", "V24B") if b == bar] or (["V24B"] if bar is None else []); bars = own + (["V24E"] if bar else [])
    rows = {k: v for b in bars for k, v in C["load24"][b].items() if k[0] != "=" or k[1:] in h.run}; fed = set(bars) | (behind if bar else set()) | ({"DFW", "DMW", "HCA", "HCB", "GPM"} if "V24B" in bars else set()); coils = sum(coil_w(r) for r in h.on & COILS if any(fed & set(LINES[i]["from"]) for i in MADE[r]))
    run = coils + sum(v[0] for v in rows.values()); return dict(run=run, start=run + max(v[1] - v[0] for v in rows.values()), back=coils + sum(v[1] for k, v in rows.items() if k not in LATE) + PULL_IN * sum(1 for r in h.on & COILS if r in CONTACTORS and any(set(bars) & set(LINES[i]["from"]) for i in MADE[r])), then=run + sum(v[1] - v[0] for k, v in rows.items() if LATE.get(k) == 1), rows=rows, coils=coils)


def supply_page():
    v = CONVERTER["v"]; o = ["", "## Can one 24 V supply carry what hangs on it?", "", f"CALCULATED from the list `load24` in `wiring.yaml`, most of it ASSUMED. Everything runs at the same time in the coldest hour; the largest single start comes on top. One converter ({CONVERTER['name']}) gives {CONVERTER['amps']} A for good and {CONVERTER['amps_5s']} A for 5 s (SOURCED), the one planned before gave 15.7.", "", "| Which supply | Runs, W | A | With the largest start, A | Comes back after a blackout: first moment, A | seconds later, pumps, A | Holds |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for n in LOST24:
        r = one_supply(n); a, b = r["run"] / v, r["start"] / v; post = "post" in n; lim = (15, 22) if post else (CONVERTER["amps"], CONVERTER["amps_5s"])
        o.append(f"| {n} | {r['run']:.0f} | {a:.1f} | {b:.1f} | {r['back'] / v:.1f} | {r['then'] / v:.1f} | {'**NO**' if a > 1.02 * lim[0] or max(b, r['back'] / v, r['then'] / v) > lim[1] else '**yes**' if a < .98 * lim[0] else '**at the limit**'}{', it needs 15 A, 22 for a second' if post else ''} |")
    return o


# ---------------------------------------------------------------- drawing
STEP, H, X0 = 118, 92, 150
COL = {"L48": "#b3261e", "BUS": "#b3261e", "STOP": "#b3261e", "SUN": "#b3261e", "ALM": "#6a3d9a", "GR": "#6a3d9a", "MAGB": "#6a3d9a", "POST": "#1f4e9c", "SH": "#1f4e9c", "DIR": "#1f4e9c", "INV": "#1f4e9c", "RU": "#1f4e9c", "GUL": "#1f4e9c", "YLL": "#1f4e9c", "V12": "#8a5a00", "V24": "#00695c", "PSS": "#00695c", "PSD": "#00695c", "SL": "#00695c"}
colour = lambda s: next((c for k, c in COL.items() if s.startswith(k)), "#333")
T = lambda x, y, t, size=11, w="", a="middle", c="#222": f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{a}" fill="{c}"{" font-weight=" + chr(34) + "bold" + chr(34) if w else ""}>{escape(t)}</text>'


def wrap(t, n):
    out = [""]
    for w in t.split():
        if len(out[-1]) + len(w) + 1 > n and out[-1]: out.append("")
        out[-1] = (out[-1] + " " + w).strip()
    return out


RELAY = {t: l["n"] for l in LINES for t in l["to"] if t[0] not in "=>"}


def meaning(n):
    base = n.lstrip("/")
    if base in RELAY: return f"relay, line {RELAY[base]}"
    k = max((i for i in C["inputs"] if base.startswith(i)), key=len, default=None); return C["inputs"][k] if k else "?"


def width(row): return sum(max(width(b) for b in e) if isinstance(e, list) else 1 for e in row)
def height(row): return max([sum(height(b) for b in e) if isinstance(e, list) else 1 for e in row] or [1])


def draw_row(row, x, y, c, end):
    """Elements from x at height y, wire on to end."""
    o, x1 = [], x
    for e in row:
        if isinstance(e, list):
            w = max(width(b) for b in e) * STEP; yy = y
            for i, b in enumerate(e):
                o += draw_row(b, x1, yy, c, x1 + w)
                if i: o.append(f'<path d="M{x1} {y}V{yy}M{x1 + w} {y}V{yy}" stroke="{c}" stroke-width="2" fill="none"/>')
                yy += height(b) * H
            x1 += w; continue
        m = x1 + STEP / 2
        if PART(e):
            fuse = e[0] == "F"; txt = [f"{e[1:]} A"] if fuse else wrap(e[1:-1], 17); bw = 40 if fuse else 104; bh = 18 if fuse else 12 * len(txt) + 8
            o.append(f'<path d="M{x1} {y}H{x1 + STEP}" stroke="{c}" stroke-width="2"/><rect x="{m - bw / 2}" y="{y - bh / 2}" width="{bw}" height="{bh}" fill="#fff" stroke="{c}" stroke-width="1.6"/>')
            o += [T(m, y - bh / 2 + 14 + 12 * i - (0 if not fuse else 1), t, 10.5) for i, t in enumerate(txt)]
            if fuse: o.append(T(m, y - 15, "fuse", 9.5, c="#555"))
        else:
            nc = e[0] == "/"; o.append(f'<path d="M{x1} {y}H{m - 8}M{m + 8} {y}H{x1 + STEP}M{m - 8} {y - 12}V{y + 12}M{m + 8} {y - 12}V{y + 12}" stroke="{c}" stroke-width="2" fill="none"/>')
            if nc: o.append(f'<path d="M{m - 14} {y + 13}L{m + 14} {y - 13}" stroke="{c}" stroke-width="2"/>')
            o.append(T(m, y - 17, e.lstrip("/"), 12, "b")); o += [T(m, y + 25 + 11 * i, t, 9.3, c="#444") for i, t in enumerate(wrap(("open while on: " if nc else "") + meaning(e), 21)[:4])]
        x1 += STEP
    o.append(f'<path d="M{x1} {y}H{end}" stroke="{c}" stroke-width="2"/>'); return o


def sheet(s):
    ls = [l for l in expand(True) if l["sheet"] == s["id"]]; wmax = max(width(l["row"]) for l in ls); xe = X0 + wmax * STEP + 10; W = xe + 385; notes = [wrap("• " + n, int(W / 6.4)) for n in s["notes"]]; y = 112 + 16 * sum(map(len, notes)) + 40; o = []
    o += [T(20, 34, f"TH-01  {s['id']}  {s['title']}", 21, "b", "start"), T(20, 58, "Concept, NOT FOR CONSTRUCTION. No part bought, built or tested. All contacts drawn without power." + ("  Half A drawn, half B is the same with its own parts." if s.get("each_half") else "  Board 1 drawn." if s.get("boards") else ""), 12.5, a="start", c="#b3261e")]; yy = 84
    for n in notes:
        for t in n: o.append(T(20, yy, t, 12, a="start")); yy += 16
    for l in ls:
        c = colour(l["from"][0]); h = height(l["row"]) * H; o.append(f'<rect x="8" y="{y - 36}" width="{W - 16}" height="{h - 4}" fill="{"#f6f7f9" if ls.index(l) % 2 else "#fff"}"/>'); o.append(T(14, y + 4, str(l["n"]), 13, "b", "start", "#777"))
        o += [T(X0 - 8, y - 4 - 13 * (len(l["from"]) - 1 - i) + 8 * (len(l["from"]) - 1) - 4, f, 11.5, "b", "end", colour(f)) for i, f in enumerate(l["from"])]; o.append(f'<path d="M{X0 - 100} {y + 8 * (len(l["from"]) - 1) + 0}H{X0 - 4}V{y}H{X0}" stroke="{c}" stroke-width="2" fill="none"/>')
        if len(l["from"]) > 1: o.append(T(X0 - 8, y + 8 * (len(l["from"]) - 1) + 14, "over diodes", 9.5, a="end", c="#555"))
        o += draw_row(l["row"], X0, y, c, xe)
        for i, t in enumerate(l["to"]):
            x = xe + i * 92; n = t.lstrip("=>"); w = 86 if t[0] in "=>" else 44; w = max(w, 8.6 * len(n) + 12)
            if i: o.append(f'<path d="M{xe - 6} {y}V{y + 21}H{x}V{y}" stroke="{c}" stroke-width="1.5" fill="none"/>')
            shape = f'<circle cx="{x + 24}" cy="{y}" r="22" fill="#fff" stroke="{c}" stroke-width="2"/>' if t[0] not in "=>" else f'<rect x="{x}" y="{y - 15}" width="{w}" height="30" rx="{0 if t[0] == "=" else 14}" fill="{"#fff" if t[0] == "=" else "#eef3fb"}" stroke="{c}" stroke-width="2"/>'
            o += [shape, T(x + (24 if t[0] not in "=>" else w / 2), y + 4, n, 11.5, "b")]
        nx = max(xe + 92 * (len(l["to"]) - 1) + 24, xe) + 96 if len(l["to"]) < 2 else xe + 205; o += [T(nx, y - 4 + 14 * i, t, 11.5, a="start") for i, t in enumerate(wrap(l["does"], int((W - nx - 14) / 6.1)))]; y += h
    legend = "Two bars: contact, closed while its relay is held in or all is well. Bars with a stroke: closed while the relay is OFF. Circle: relay or contactor coil. Square box: machine. Round box: a supply made here, used on other lines. A, B: battery halves."
    y += 0
    for t in wrap(legend, int(W / 6)): o.append(T(20, y, t, 11, a="start", c="#555")); y += 15
    sup = [f"{k}: {v}" for k, v in C["primary"].items() if any(k in l["from"] for l in ls)]
    for t in sup: o.append(T(20, y, t, 11, a="start", c="#555")); y += 15
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {y:.0f}" width="{W:.0f}" height="{y:.0f}" font-family="Arial, Helvetica, sans-serif"><!-- SPDX-License-Identifier: CERN-OHL-S-2.0. Written by wiring.py from wiring.yaml, do not edit --><rect width="100%" height="100%" fill="#fff"/>' + "\n".join(o) + "</svg>\n"


def relays_for(name):
    """Which small relays, side by side, give this name its contacts: the choice that holds with the least power."""
    P = C["parts"]; use = [c for l in LINES for c in contacts(l["row"]) if c.lstrip("/") == name]; off = sum(c[0] == "/" for c in use); on = len(use) - off; kinds = [(k, *x) for k in ("relay4", "relay6") for x in P[k]["sets"]]
    fits = [m for n in range(1, 6) for m in itertools.combinations_with_replacement(kinds, n) if sum(x[1] for x in m) >= on and sum(x[2] for x in m) >= off]
    return [x[0] for x in min(fits, key=lambda m: (sum(P[x[0]]["w"] for x in m), len(m)))]


def tally():
    """Weight and holding power of every coil, from the parts list."""
    P = C["parts"]; rows = {}; M = modes()
    for r in sorted(COILS):
        for k in [k for k, p in P.items() if r in p.get("coils", [])] or relays_for(r): rows.setdefault(k, []).append(r)
    return {k: dict(n=len(v), kg=len(v) * P[k]["kg"], w={m: sum(P[k]["w"] for r in v if r in h.on) for m, h in M.items()}) for k, v in rows.items()}


def modes(): return {"day on a post": House().start().set(WARMT=False, TRON=False, DFOFF=False), "off the grid, room unit only": House(primary=set(C["primary"]) - {"POST"}).start().set(ASK=False, CLK1=False, CLK2=False, WARMT=False, TRON=False, DFOFF=False), "night on battery, both units": House(primary=set(C["primary"]) - {"POST", "SUNA", "SUNB"}).start().night(False).set(WARMT=False, TRON=False, DFOFF=False, DAYL=False)}


def page():
    R = try_all(); o = ["<!-- written by wiring.py, do not edit -->", "# One fault at a time", "", f"SIMULATED by `electronics/power/wiring.py` on the plan as written: {len(LINES)} lines, {len(COILS)} relays and contactors, {sum(1 for l in LINES for _ in contacts(l['row']))} contacts, both halves and both boards. Timers count as finished. **It checks the plan, not a real house.**", "", "| What happens | All parts well | One wire broken | One contact stuck closed, and what then still runs | One relay stuck in, and what then still runs | One whole sensor or switch says \"well\" for ever |", "| --- | --- | --- | --- | --- | --- |"]
    f = lambda d: "; ".join(f"{(k if isinstance(k, str) else k[1] + ' in line ' + k[0])}: {', '.join(x.replace('node:', 'supply ') for x in v)}" for k, v in d.items()) or "nothing"
    for n, r in R.items(): o.append(f"| **{n}** | {', '.join(r['plain']) or 'as planned'} | {f(r['cut'])} | {f(r['weld'])} | {f(r['stuck'])} | {f(r['frozen'])} |")
    air = "; ".join(x.replace("cut ", "line ") for x in NO_AIR); o += ["", "**Single faults that stop all fresh air by themselves** (danger comes first, so a broken wire in the alarm chain stops the fans; 'fresh air stopped' must then wake people): " + (air or "none") + "."]
    L = try_lock(); o += ["", "## The lock after heat or gas: chosen stories", "", "Every order of switching stands in `lock-walk.md`; this table tells single stories with the whole house in it. The danger comes, goes away again, and the owner then tries everything within reach: both switches off and on, START and BOX inside and outside, jammed buttons, every reset, a power loss of the whole house. **\"nothing\" means: no fault of this kind lets a battery half come back without the professional's key.**", "", "| What happened | All parts well | One wire broken | One contact stuck closed | One relay stuck in | One whole sensor or switch says \"well\" for ever |", "| --- | --- | --- | --- | --- | --- |"]
    for n, r in L.items(): o.append(f"| **{n}** | {r['plain'] or 'stays locked'} | {f(r['cut'])} | {f(r['weld'])} | {f(r['stuck'])} | {f(r['frozen'])} |")
    o += drain_page() + supply_page()
    if "parts" in C:
        t = tally(); ms = list(modes()); o += ["", "## Relays and contactors", "", "| Part | Number | kg | " + " | ".join(f"W held, {m}" for m in ms) + " |", "| --- | --- | --- |" + " --- |" * len(ms)] + [f"| {C['parts'][k]['name']} | {v['n']} | {v['kg']:.1f} | " + " | ".join(f"{v['w'][m]:.1f}" for m in ms) + " |" for k, v in t.items()] + [f"| **Together** | {sum(v['n'] for v in t.values())} | {sum(v['kg'] for v in t.values()):.1f} | " + " | ".join(f"{sum(v['w'][m] for v in t.values()):.0f}" for m in ms) + " |"]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    out = HERE / "wiring"; out.mkdir(exist_ok=True)
    for s in C["sheets"]: (out / f"{s['id']}.svg").write_text(sheet(s), encoding="utf-8", newline="\n")
    (out / "faults.md").write_text(page(), encoding="utf-8", newline="\n"); print(page())
