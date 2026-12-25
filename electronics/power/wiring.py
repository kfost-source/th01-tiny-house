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
OPEN_AT_REST = ("START.", "OUTS.", "BOXB.", "BOXO.", "RESET.", "ARST.", "ASK.HB1", "LEAKR.", "MUTE.", "NLbat", "NLslp", "COVB", "COVD")      # not pressed, not chosen
HEALTHY = {c: not c.startswith(OPEN_AT_REST) for c in PLAIN}


@functools.cache
def family(n):
    hit = [c for c in HEALTHY if c == n or re.match(re.escape(n) + r"([.\d]|$)", c)]; assert hit, n
    return hit


class House:
    """Relays with a memory. cut: lines with a broken wire. weld: (line key, contact) stuck closed. stuck: relays that never let go. frozen: contacts of a sensor that says "well" for ever."""
    def __init__(self, cut=(), weld=(), stuck=(), frozen=(), primary=None):
        self.cut, self.weld, self.stuck = set(cut), set(weld), set(stuck); self.frozen = set(frozen); self.x = dict(HEALTHY); self.live = set(primary or C["primary"]); self.on, self.nodes, self.run, self.go = set(stuck), set(), set(), [False] * len(LINES)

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
            if not dirty: self.run = {t[1:] for i, l in enumerate(LINES) if self.go[i] for t in l["to"] if t[0] == "="}; return self
            now, dirty = sorted(dirty), set()
            for i in now:
                self.go[i] = self.fed(LINES[i])
                for t in LINES[i]["to"]:
                    if t[0] == "=": continue
                    n = t.lstrip(">"); where = self.nodes if t[0] == ">" else self.on; is_on = any(self.go[j] for j in MADE[t]) or t in self.stuck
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

    def start(self):
        """As a person does: everything well, press start and both hand resets, let go, start window over."""
        self.settle(); self.set(ARST=True); self.set(ARST=False); self.set(START=True, RESET=True, LEAKR=True); self.set(START=False, RESET=False, LEAKR=False); return self.set(TW=False, TF=False)

    def night(self, post=True): return self.set(NLday=False, NLslp=True, NLp30=post, NLbat=not post, NLnop=not post)


AIR = {"EXCHANGER", "SPAREFAN", "BEDFAN", "DOORFAN", "HOOD", "MIXFANS", "GARDENFAN", "HOODFLAP"}      # every fan that may bring smoke or gas in; the gas fans at the units come on top
UNITS = {"ROOMUNIT", "GARDENUNIT"}
UNDER = {"DOSING", "WATERPUMP", "UVLAMP"}      # stand under the room unit: off together
LAMPS = {"STRIPSA", "STRIPSB", "BARSA", "BARSB"}
HEAT = {"WATERHEATER", "HOB", "COOKER", "DRYER", "PREHEATER"}
CHARGE = {"SOLARA", "SOLARB", "SHOREA", "SHOREB", "TRUCKCHARGE"}
WARM = {"WARMA", "WARMB"}
STAY = {"STAYIN1", "STAYIN2"}
SIRENS = {"SIREN1", "SIREN2"}
HALVES = {"node:BUSA", "node:BUSB"}
KEEP = HALVES | {"node:SH"}      # goes on
# what happens, what must then be off, what must be on
CASES = {
    "Main switch off": (dict(MAIN=False), HALVES | {"node:SH"} | CHARGE | WARM | UNITS | HEAT | LAMPS | AIR, set()),
    "Red switch off": (dict(RED=False), HALVES | {"node:SH"} | CHARGE | WARM | UNITS | HEAT | LAMPS | AIR, set()),
    "Battery gas": (dict(BG=False), AIR | UNITS | LAMPS | HEAT | {"GASFANS"} | UNDER | WARM | HALVES, SIRENS),
    "Refrigerant": (dict(RGR=False), UNITS | LAMPS | HEAT | AIR - {"EXCHANGER", "SPAREFAN"} | {"GARDENPUMPS"} | UNDER, SIRENS | {"EXCHANGER", "GASFANS"}),
    "Gas fan without air": (dict(GFA=False), UNITS | LAMPS | HEAT | UNDER, {"EXCHANGER"}),
    "Smoke": (dict(SM=False), AIR | UNITS | HEAT | LAMPS | {"node:SH", "DOORMAGNET", "GASFANS"}, set()),
    "Carbon monoxide": (dict(CO=False), AIR | UNITS | {"GASFANS"}, set()),
    "On the road": (dict(PARK=False), AIR | UNITS | LAMPS | HEAT | {"XV101+XV102", "XVIN"} | UNDER, set()),
    "Frame live": (dict(FV=False), {"node:SH", "SHOREA", "SHOREB"} | SIRENS, STAY | {"EXCHANGER"}),
    "Battery case too cold": (dict(COLD1=False, COLD2=False, W6H1=False, W6H2=False, AC=False), CHARGE, KEEP),
    "Cells frozen, case warm": (dict(W6H1=False, W6H2=False, AC=False), CHARGE, KEEP),
    "Battery too hot": (dict(HOT1=False, HOT2=False, AC=False), CHARGE | WARM, KEEP),
    "Lamp switch at the bed": (dict(BEDL=False), LAMPS, {"EXCHANGER"}),
    "Floor wet": (dict(FLOOR=False), {"XV101+XV102", "WATERPUMP", "XVIN"}, set()),
    "Fire outside": (dict(WHEEL=False), AIR | UNITS | HEAT | {"DOORMAGNET", "GASFANS"}, SIRENS),
}


def lost(h, off, on):
    """What is wrong: things that should be off and run, and things that should run and don't."""
    is_on = lambda x: x[5:] in h.nodes if x.startswith("node:") else set(x.split("+")) <= h.run
    return sorted(x for x in off if is_on(x)) + sorted("no " + x for x in on if not is_on(x))


def case(name, house=None, **faults):
    event, off, on = CASES[name]; h = house.copy() if house else House(**faults).start(); return lost(h.set(**event), off, on)


BASES = {"both climate units on": {}, "cooking, both climate units off": {"ASK__HB1": True, "NOHB": False}, "asleep on a post": {"NLday": False, "NLslp": True, "NLnop": False}}      # what the household is doing
def sensors():
    """Families of contacts that hang on one device. Smoke, CO, battery gas, wheels and frame watch have two devices: odd and even contacts."""
    out = {}
    for c in PLAIN:
        f = c.split(".")[0]; out.setdefault(f + (" " + "21"[int(c[-1]) % 2] if f in ("SM", "CO", "BG", "WHEEL", "FV", "GFA") else ""), set()).add(c)
    return out


def one_fault(f):
    """What one fault leaves running in each case. Only that counts, and a call on which no sounder works. A siren that the fault itself had set off before the event is not counted. Second: does it stop all fresh air by itself?"""
    h = House(**f).start(); out = {}
    for state in BASES.values():
        g = h.copy().set(**state)
        for n in CASES:
            event, off, on = CASES[n]; h2 = g.copy().set(**event); bad = lost(h2, off, on); bad = [b for b in bad if not b.startswith("no ") and not (b in SIRENS and b in g.run)] + (["NO SOUND"] if on & (SIRENS | STAY) and not h2.run & (SIRENS | STAY) else [])
            if bad: out[n] = sorted(set(out.get(n, [])) | set(bad))
    return out, not h.run & {"EXCHANGER", "SPAREFAN"}


def try_all():
    """Each case with one contact welded, one relay stuck, one wire broken, one whole sensor frozen on "well"."""
    F = [("cut", l["key"], dict(cut=[l["key"]])) for l in LINES] + [("weld", (l["key"], c), dict(weld=[(l["key"], c)])) for l in LINES for c in contacts(l["row"])] + [("stuck", r, dict(stuck=[r])) for r in sorted(COILS)] + [("frozen", n, dict(frozen=c)) for n, c in sensors().items()]
    out = {n: dict(plain=case(n), cut={}, weld={}, stuck={}, frozen={}) for n in CASES}; NO_AIR.clear()
    with ProcessPoolExecutor() as pool:
        for (kind, name, _), (got, still) in zip(F, pool.map(one_fault, [f for *_, f in F], chunksize=8)):
            if still: NO_AIR.append(f"{kind} {name}")
            for n, bad in got.items(): out[n][kind][name] = bad
    return out


NO_AIR = []
# ---------------------------------------------------------------- drawing
STEP, H, X0 = 118, 92, 150
COL = {"L48": "#b3261e", "BUS": "#b3261e", "STOP": "#b3261e", "SUN": "#b3261e", "ALM": "#6a3d9a", "GR": "#6a3d9a", "MAGB": "#6a3d9a", "POST": "#1f4e9c", "SH": "#1f4e9c", "DIR": "#1f4e9c", "INV": "#1f4e9c", "V12": "#8a5a00", "V24": "#00695c", "PSS": "#00695c", "PSD": "#00695c", "SL": "#00695c"}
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


def modes(): return {"day on a post": House().start().set(WARMT=False, TRON=False), "off the grid, room unit only": House(primary=set(C["primary"]) - {"POST"}).start().set(ASK=False, CLK1=False, CLK2=False, WARMT=False, TRON=False), "night on battery, both units": House(primary=set(C["primary"]) - {"POST", "SUNA", "SUNB"}).start().night(False).set(WARMT=False, TRON=False, DAYL=False)}


def page():
    R = try_all(); o = ["<!-- written by wiring.py, do not edit -->", "# One fault at a time", "", f"SIMULATED by `electronics/power/wiring.py` on the plan as written: {len(LINES)} lines, {len(COILS)} relays and contactors, {sum(1 for l in LINES for _ in contacts(l['row']))} contacts, both halves and both boards. Timers count as finished. **It checks the plan, not a real house.**", "", "| What happens | All parts well | One wire broken | One contact stuck closed, and what then still runs | One relay stuck in, and what then still runs | One whole sensor or switch says \"well\" for ever |", "| --- | --- | --- | --- | --- | --- |"]
    f = lambda d: "; ".join(f"{(k if isinstance(k, str) else k[1] + ' in line ' + k[0])}: {', '.join(x.replace('node:', 'supply ') for x in v)}" for k, v in d.items()) or "nothing"
    for n, r in R.items(): o.append(f"| **{n}** | {', '.join(r['plain']) or 'as planned'} | {f(r['cut'])} | {f(r['weld'])} | {f(r['stuck'])} | {f(r['frozen'])} |")
    air = "; ".join(x.replace("cut ", "line ") for x in NO_AIR); o += ["", "**Single faults that stop all fresh air by themselves** (danger comes first, so a broken wire in the alarm chain stops the fans; 'fresh air stopped' must then wake people): " + (air or "none") + "."]
    if "parts" in C:
        t = tally(); ms = list(modes()); o += ["", "## Relays and contactors", "", "| Part | Number | kg | " + " | ".join(f"W held, {m}" for m in ms) + " |", "| --- | --- | --- |" + " --- |" * len(ms)] + [f"| {C['parts'][k]['name']} | {v['n']} | {v['kg']:.1f} | " + " | ".join(f"{v['w'][m]:.1f}" for m in ms) + " |" for k, v in t.items()] + [f"| **Together** | {sum(v['n'] for v in t.values())} | {sum(v['kg'] for v in t.values()):.1f} | " + " | ".join(f"{sum(v['w'][m] for v in t.values()):.0f}" for m in ms) + " |"]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    out = HERE / "wiring"; out.mkdir(exist_ok=True)
    for s in C["sheets"]: (out / f"{s['id']}.svg").write_text(sheet(s), encoding="utf-8", newline="\n")
    (out / "faults.md").write_text(page(), encoding="utf-8", newline="\n"); print(page())
