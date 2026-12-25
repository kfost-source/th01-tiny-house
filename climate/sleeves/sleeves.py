# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Sums and drawing for the refrigerant sleeves and spill troughs: python climate/sleeves/sleeves.py writes results.md and the two drawings; --check compares."""
import math, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "sleeves.yaml").read_text(encoding="utf-8")); G = 9.81
MOL = 24.465                                                             # litres a mole at 25 C and one atmosphere
U, S, T, W, L = D["unit"], D["seal"], D["tube"], D["wall"], D["limit"]
GAS, AIR = D["gas"]["molar_g"] / MOL, D["air"]["molar_g"] / MOL; LFL = D["gas"]["lfl_vol"] * GAS       # kg/m3
circle = lambda d: math.pi * d * d / 4


def sleeve():
    nut = U["wrench_max"] / math.cos(math.radians(30)); wrapped = U["gas_od"] + 2 * D["insulation"]; long = W["thick"] + 2 * D["plate"]["thick"] + T["out"]
    tube = (circle(T["bore"] + 2 * T["wall"]) - circle(T["bore"])) * long * 1e-9 * T["density"]
    plates = 2 * (D["plate"]["side"] ** 2 - circle(T["bore"] + 2 * T["wall"])) * D["plate"]["thick"] * 1e-9 * T["density"]
    return dict(nut=nut, nut_gap=S["hole"][0] - nut, clear=circle(T["bore"]) - circle(wrapped), long=long, behind=long - S["deep"], hole=T["bore"] + 2 * T["wall"],
                drop=long * math.tan(math.radians(T["fall_deg"])), kg=tube + plates + S["kg"] + D["extra_kg"])


def decay(litres, minutes, kpa=None, air=101.3):
    """Fall of the gauge in kPa for the largest allowed leak at the start of the test. The leak gets weaker as the pressure falls."""
    p = kpa or L["test_kpa"]; return p * (1 - math.exp(-L["leak_cm3_h"] * minutes / 60 / 1000 * air / (litres * p)))


def space(wrapped=True):
    """Litres behind the seal with a bung at the outer end."""
    s = sleeve(); return (circle(T["bore"]) - circle(U["gas_od"] + (2 * D["insulation"] if wrapped else 0))) * s["behind"] * 1e-6


def shake(od, free=None):
    """Bending stress in MPa of a copper pipe held at both ends when one end moves sideways."""
    q = D["shake"]; return 3 * q["e_gpa"] * 1000 * od * q["move"] / (free or q["free"]) ** 2


def mix(n): return AIR + (GAS - AIR) / n                                # kg/m3 of gas thinned to n times its volume
def leak(minutes=1): return U["charge_kg"] / minutes / 60 / GAS         # m3/s of pure gas


def curtain(minutes, edge, fall):
    """Gas from an even edge along a wall, falling through the room, end of the leak: (average, peak) share of the burnable limit where it lands. The layer it builds on the floor is drawn in again. No draught, no jet."""
    q, p, dt = leak(minutes), D["plume"], 0.25; e, h = edge / 1000, fall / 1000; b = G * (GAS - AIR) / AIR * q / e
    flow = lambda z: (2 * p["alpha"]) ** (2 / 3) * b ** (1 / 3) * z * p["wall"] * e; layer = c = held = land = 0.0
    for _ in range(int(minutes * 60 / dt)):
        z = max(h - layer, 0.05); land = (q * GAS + (flow(h) - flow(z)) * c) / (flow(h) + q); held += q * GAS * dt
        layer = min(layer + (flow(z) + q) * dt / D["room"]["floor_m2"], D["room"]["high"]); c = held / (D["room"]["floor_m2"] * layer)
    return land / LFL, land * p["peak"] / LFL


def over(n, h):
    """Over one metre of level edge, or through upright slots of one metre width in all, m3/s."""
    r = mix(n); return 0.6 * (2 / 3) ** 1.5 * max(h, 0) ** 1.5 * math.sqrt(G * (r - AIR) / r)


def spill(n, x, holes=0.0, slots=None, lip=None):
    """m3/s from a metre of trough where the gas stands x m deep. holes: m2 in the bottom, slots: m of width in the front, both for the whole trough; lip: height of the front edge, m."""
    t = D["trough"]; long = t["edge"] / 1000; slots = t["slots"] * t["slot"] / 1000 if slots is None else slots; lip = t["lip"] / 1000 if lip is None else lip; r = mix(n)
    return (0.6 * holes * math.sqrt(2 * G * max(x, 0) * (r - AIR) / r) + slots * over(n, x)) / long + over(n, x - lip)


def trough(n, minutes=1, tilt=None, **kind):
    """(depth of the gas at the middle in m, strongest place against the average) for gas thinned n times."""
    t = D["trough"]; long = t["edge"] / 1000; slope = math.tan(math.radians(t["tilt_deg"] if tilt is None else tilt)); at = [(i / 30 - 1) * long / 2 * slope for i in range(61)]; lo, hi, q = 0.0, 9.0, leak(minutes) * n
    for _ in range(45):
        h = (lo + hi) / 2; f = [spill(n, h + a, **kind) for a in at]; lo, hi = (h, hi) if sum(f) / 61 * long < q else (lo, h)
    return h, max(f) / (sum(f) / 61)


def duct(d, n, out=25.0):
    """Pa that push gas thinned n times down a pipe of d mm to the outdoors, Pa it needs, and the wind in m/s that just stops it."""
    q = D["duct"]; a = circle(d) * 1e-6; r = mix(n); push = lambda c: (r - D["air"]["molar_g"] / 22.414 * 273.15 / (273.15 + c)) * G * q["drop"] / 1000
    need = 0.5 * r * (leak() * n / a) ** 2 * (q["bends"] + q["rough"] * q["drop"] / d); spare = push(out) - need
    return push(out), need, math.sqrt(2 * spare / (1.2 * q["wind_cp"])) if spare > 0 else 0.0


def flange(cap=True, out=-10.0, inside=21.0):
    """Coldest the steel seal gets indoors: still air in the blind hole (3 W/m2K, ASSUMED) against the room's air (8 W/m2K) through the cap. The pipe itself is left out."""
    q = S["cap"]; u = 1 / (1 / 8 + (q["thick"] / 1000 / q["k"] if cap else 0)); a, b = 3 * circle(T["bore"]), u * circle(S["outer"]); return inside - (inside - out) * a / (a + b)


def house():
    h, p, s = D["house"], {k: v["v"] for k, v in D["price"].items()}, sleeve(); n = h["pipes"]
    t = D["trough"]; trough = (t["edge"] * t["blank"]) * t["thick"] * 1e-9 * 2700 * 1.10 + 0.4; glands = h["cables"] + h["barrier_cables"]
    kg = dict(sleeves=n * s["kg"], glands=glands * 0.08, drains=h["drains"] * 0.35, troughs=2 * trough)
    usd = dict(sleeves=n * (p["seal"] + p["tube"]), glands=glands * p["gland"], drains=h["drains"] * (p["drain"] + p["tube"]), troughs=2 * p["trough"])
    return kg, usd, trough


def page():
    s = sleeve(); kg, usd, tr = house(); t = D["trough"]; pct = lambda x: f"{100 * x:.0f}%"; mm = lambda x: f"{1000 * x:.0f}" if x < 3 else "over 3,000"
    o = ["# Sleeve and trough sums", "", "> **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** Made by `python climate/sleeves/sleeves.py`. CALCULATED from the numbers in `sleeves.yaml`, many of them ASSUMED.", "", "| What | Value | Limit |", "| --- | --- | --- |",
         f"| Nut of the line set, corner to corner | {s['nut']:.0f} mm | through {S['hole'][0]} mm, {s['nut_gap']:.0f} mm to spare |", f"| Free opening of the sleeve beside the wrapped gas pipe | {s['clear']:.0f} mm² | {L['clear_mm2']} mm² or more |",
         f"| Tube length, hole in the panel | {s['long']:.0f} mm, {s['hole']:.0f} mm wide | |", f"| Fall to the outside | {s['drop']:.0f} mm | |", f"| Weight of one sleeve | {s['kg']:.2f} kg | |",
         f"| Bending in the pipe on the road, {D['shake']['move']} mm movement, {D['shake']['free']} mm free | gas pipe {shake(U['gas_od']):.0f} MPa, liquid pipe {shake(U['liquid_od']):.0f} MPa | {D['shake']['fatigue_mpa']} MPa |", f"| The same with 500 mm free | {shake(U['gas_od'], 500):.0f} MPa | {D['shake']['fatigue_mpa']} MPa |",
         f"| Seal's steel face indoors at -10 °C outside, bare | {flange(False):.1f} °C | above 11.6 °C |", f"| The same under its foam cap | {flange():.1f} °C | above 11.6 °C, or the cap keeps room air out |", "", f"## What the gauge shows when {L['leak_cm3_h']} cm³ an hour leak at {L['test_kpa']} kPa", "", f"Space behind the seal: {space():.2f} L with a wrapped pipe, {space(False):.2f} L with a bare one. So a bottle is always needed.", "", "| Space with the bottle | in 10 minutes | in 10 minutes, high in the mountains, air at 83 kPa |", "| --- | --- | --- |"]
    o += [f"| {v} L | {decay(v, 10):.1f} kPa | {decay(v, 10, air=83):.1f} kPa |" for v in (0.5, 1.0)]
    o += ["", f"## Gas from the trough, share of the burnable limit ({LFL:.3f} kg/m³)", "", f"All {U['charge_kg']} kg, falling {t['fall']} mm along a wall, at the end of the leak, with the layer it has built on the floor.", "", "| Length that spills evenly | gone in 1 minute, average | in 1 minute, peak | in 4 minutes, peak |", "| --- | --- | --- | --- |"]
    o += [f"| {e} mm | {pct(curtain(1, e, t['fall'])[0])} | {pct(curtain(1, e, t['fall'])[1])} | {pct(curtain(4, e, t['fall'])[1])} |" for e in (729, 750, 1500, 3000)]
    o += ["", "## How the gas gets out of the trough, leak of one minute", "", f"Depth of the gas in mm / strongest place against the average when the trough leans {t['tilt_deg']}° along its length (16 mm over 3 m).", "", f"| Gas thinned to | 55 cm² of holes in the bottom | 200 cm² of holes | **{t['slots']} upright slots of {t['slot']} mm, front edge {t['lip']} mm** |", "| --- | --- | --- | --- |"]
    kinds = (dict(holes=.0055, slots=0, lip=9), dict(holes=.02, slots=0, lip=9), {}); cell = lambda n, k: "{} / {:.1f}".format(mm(trough(n, **k)[0]), trough(n, **k)[1])
    o += [f"| {n} times its volume | " + " | ".join(cell(n, k) for k in kinds) + " |" for n in (1, 1.5, 2, 3, 4, 6, 10)]
    worst = lambda a: max(trough(n, tilt=a)[1] for n in (1, 1.5, 2, 3, 4, 6, 10)); peak = curtain(1, t["edge"], t["fall"])[1]
    o += ["", "The more gas in one place, the richer it lands there (power 2/3). Peak at the floor with the slots: " + ", ".join(f"{pct(peak * worst(a) ** (2 / 3))} at {a}° of lean" for a in (0, .1, .3, .5, 1)) + "."]
    o += ["", "## The other idea: a pipe that leads the gas outdoors, no fan", "", f"Pipe falls {D['duct']['drop']} mm. Pa that push / Pa it needs for a leak of one minute, and the wind on the mouth that stops it.", "", "| Pipe | pure gas | thinned to 2 times | 4 times | 8 times |", "| --- | --- | --- | --- | --- |"]
    o += [f"| {d} mm | " + " | ".join("{:.0f} / {:.0f}, {}".format(*x[:2], f"stops at {x[2]:.0f} m/s" if x[2] else "**not enough**") for x in (duct(d, n) for n in (1, 2, 4, 8))) + " |" for d in D["duct"]["wide"]]
    o += ["", "Push at -10 °C outside: " + ", ".join(f"{duct(100, n, -10)[0]:.1f} Pa thinned to {n}" for n in (1, 2, 4, 8)) + f". With a fan: {U['charge_kg'] / 60 / (0.25 * LFL) * 1000:.0f} L/s keep a one-minute leak at 25% of the limit inside the pipe."]
    o += ["", "## The whole house, as far as designed", "", "| | Weight, kg | Price, US dollars |", "| --- | --- | --- |"]
    o += [f"| {k} | {kg[k]:.1f} | {usd[k]:.0f} |" for k in kg] + [f"| **sum** | **{sum(kg.values()):.1f}** | **{sum(usd.values()):.0f}** |"]
    return "\n".join(o) + "\n"


def svg(w, h, body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="15"><rect width="{w}" height="{h}" fill="#fff"/><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#333"/></marker></defs>{"".join(body)}</svg>\n'


def text(x, y, t, a="start", b=""): return f'<text x="{x}" y="{y}" text-anchor="{a}" fill="#222" {b}>{t}</text>'
def box(x, y, w, h, f, e="#333"): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" stroke="{e}"/>'
def dim(x1, y1, x2, y2, t, dy=-6): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#333" marker-start="url(#a)" marker-end="url(#a)"/>' + (text((x1 + x2) / 2, y1 + dy, t, "middle") if y1 == y2 else text(x1 + 8, (y1 + y2) / 2 + 5, t))
def lead(x1, y1, x2, y2, t, a="start"): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#777"/><circle cx="{x1}" cy="{y1}" r="3" fill="#777"/>' + text(x2 + (6 if a == "start" else -6), y2 + 5, t, a)


def draw_sleeve():
    k = 3.0; x0, y0 = 330, 300; th = W["thick"] * k; r = T["bore"] / 2 * k; w = T["wall"] * k; p = D["plate"]; out = x0 + th; b = []           # indoors left, outdoors right; drawn level, the fall is written
    b += [text(480, 34, "Sleeve for one refrigerant pipe, cut lengthwise", "middle", 'font-size="20" font-weight="bold"'), text(480, 58, "Not to be built from. Sizes in mm. Drawn level; in the wall it falls outward.", "middle"), text(120, 96, "INDOORS", "middle", 'font-weight="bold"'), text(850, 96, "OUTDOORS", "middle", 'font-weight="bold"')]
    for y, h in ((y0 - 190, 190 - r - w), (y0 + r + w, 190 - r - w)):
        b += [box(x0, y, th, h, "#fdf3d0"), box(x0 - W["skins"][1] * k, y, W["skins"][1] * k, h, "#4a7"), box(out, y, W["skins"][0] * k, h, "#4a7")]
    half = p["side"] / 2 * k; pt = p["thick"] * k
    for y in (y0 - half, y0 + r + w): b += [box(x0 - 3 - pt, y, pt, half - r - w, "#2b7"), box(out + 4, y, pt, half - r - w, "#2b7")]
    left = x0 - 3 - pt; right = out + 4 + pt + T["out"] * k
    for y in (y0 - r - w, y0 + r): b.append(box(left, y, right - left, w, "#1a6"))
    sd = S["deep"] * k; pr = U["gas_od"] / 2 * k; ins = D["insulation"] * k
    for y in (y0 - r, y0 + pr): b.append(box(left, y, sd, r - pr, "#555"))
    fl = S["outer"] / 2 * k
    for y in (y0 - fl, y0 + pr): b.append(box(left - 9, y, 9, fl - pr, "#999"))
    for y in (y0 - pr - ins, y0 + pr): b += [box(left + sd + 6, y, 900 - left - sd, ins, "#cde"), box(60, y, left - 75 - 60, ins, "#cde")]
    for y in (y0 - fl - 24, y0 + pr): b.append(box(left - 75, y, 66, fl + 24 - pr, "#cde"))
    b.append(box(60, y0 - pr, 846, 2 * pr, "#c73"))
    b += [dim(x0, 100, out, 100, f"wall {W['thick']}"), dim(left, 512, left + sd, 512, f"seal {S['deep']}"), dim(left, 548, right, 548, f"tube {sleeve()['long']:.0f}"), dim(right + 22, y0 - r, right + 22, y0 + r, f"bore {T['bore']}")]
    b += [lead(left + 90, y0 - 40, 250, 160, "two-half rubber seal, one pipe", "end"), lead(left - 40, y0 - 70, 250, 192, "insulating cap, can be taken off", "end"), lead(right - 80, y0 - r - 4, 790, 160, "glass-epoxy tube"), lead(out + 8, y0 - 120, 790, 192, "plate 120 x 120, glued"),
          lead(right - 25, y0 + r - 14, 790, 440, "open to outdoors,"), text(796, 464, f"{sleeve()['clear']:.0f} mm² free"), text(796, 484, "under a cowl, not drawn"), lead(120, y0, 40, 430, "copper pipe, no joint here"), text(480, 590, "Bond line all round: epoxy between tube and foam, and under both plates. No raw foam edge stays open.", "middle"), text(480, 612, f"Falls {T['fall_deg']}° outward. First pipe clamps within 200 mm on both sides, so that the seal carries no movement.", "middle")]
    return svg(980, 630, b)


def draw_trough():
    t = D["trough"]; k = .27; x, y = 70, 130; b = [text(480, 34, "Spill trough under the box of an indoor unit", "middle", 'font-size="20" font-weight="bold"'), text(480, 58, "Not to be built from. Sizes in mm. It spreads a heavy gas; it does not make a leak harmless.", "middle"), text(70, 100, "Seen from the front", "start", 'font-weight="bold"')]
    uw, uh, tw = U["indoor_size"][0] * k, U["indoor_size"][2] * k, t["edge"] * k; ux = x + (tw - uw) / 2; ty = y + uh + 22
    b += [box(ux - 16, y - 10, uw + 32, uh + 32, "#f4f4f4"), box(ux, y, uw, uh, "#e6eef7"), text(ux + uw / 2, y + 46, "indoor unit 729", "middle"), box(x, ty, tw, t["back"] * k, "#ddd"), box(x, ty + (t["back"] - t["lip"]) * k, tw, t["lip"] * k, "#bbb")]
    b += [f'<line x1="{x + tw * (i + .5) / t["slots"]:.1f}" y1="{ty + (t["back"] - t["lip"]) * k:.1f}" x2="{x + tw * (i + .5) / t["slots"]:.1f}" y2="{ty + t["back"] * k:.1f}" stroke="#fff" stroke-width="2"/>' for i in range(t["slots"])]
    b += [dim(x, ty + 90, x + tw, ty + 90, f"{t['edge']} level, {t['slots']} upright slots of {t['slot']}, one every {t['edge'] // t['slots']}", 18), text(640, y + 40, "box round the unit,"), text(640, y + 60, "open into the trough")]
    y2, x2, c = 410, 230, 1.0; bot = y2 + t["back"] * c; w = t["deep"] * c
    d = 1000 * trough(1)[0] * c
    b += [f'<path d="M{x2} {bot - d:.0f}H{x2 + w:.0f}q24 6 26 60V{bot + 40:.0f}h-20q0 -40 -6 -40H{x2}z" fill="#c9b6e4" opacity=".7"/>', f'<polyline points="{x2},{y2} {x2},{bot:.0f} {x2 + w:.0f},{bot:.0f}" fill="none" stroke="#333" stroke-width="4"/>', f'<line x1="{x2 + w:.0f}" y1="{bot:.0f}" x2="{x2 + w:.0f}" y2="{bot - t["lip"] * c:.0f}" stroke="#333" stroke-width="4" stroke-dasharray="9 5"/>', f'<line x1="{x2 - 8}" y1="{y2 - 20}" x2="{x2 - 8}" y2="{bot + 40:.0f}" stroke="#4a7" stroke-width="6"/>',
          text(x2 - 20, y2 + 10, "wall", "end"), text(x2 - 20, y2 + 110, f"back {t['back']}", "end"), text(x2 + 12, bot - 14, "heavy gas"), dim(x2, bot + 60, x2 + w, bot + 60, f"{t['deep']}", 20)]
    b += [text(480, y2 - 6, "Cut across, larger", "start", 'font-weight="bold"')] + [text(480, y2 + 24 + 26 * i, q) for i, q in enumerate((f"front {t['lip']} high, slots from the bottom to the top edge", f"pure gas stands {1000 * trough(1)[0]:.0f} deep and leaves through the slots", "thinned gas stands higher and also runs over the edge", "level within 5 over the whole length", "aluminium sheet 0.8, stiffened by a hem", "1,500 or more above the floor, nothing under it", "nothing that sparks inside or near it"))]
    return svg(980, 720, b)


if __name__ == "__main__":
    F = {"results.md": page(), "sleeve.svg": draw_sleeve(), "trough.svg": draw_trough()}
    if "--check" in sys.argv:
        old = [k for k, t in F.items() if not (HERE / k).exists() or (HERE / k).read_text(encoding="utf-8") != t]; print("sleeves up to date" if not old else f"out of date: {old}"); sys.exit(bool(old))
    for k, t in F.items(): (HERE / k).write_text(t, encoding="utf-8", newline="\n")
    print(F["results.md"])
