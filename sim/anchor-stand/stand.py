# SPDX-License-Identifier: GPL-3.0-or-later
"""Pull test of a ground anchor without the house (SAF-17): one line from the anchor on the other side, level under the house, round a block on the tested anchor and straight up to a hoist under a tripod. So the anchor feels up and sideways at once.
python sim/anchor-stand/stand.py [--write]     (seconds, plain Python; --write renews results.csv and stand.svg)
CALCULATED by hand formulas, inputs with their source. Nothing is measured. Forces in N, lengths in m unless marked mm."""
import csv, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81; rad = math.radians
TEST = 14000.0; ANGLE = 40.0                                  # test pull along the strap (SAF-17 and faster-anchors.md) and the strap's angle, reports/gate-4/strap-bracket.md
WET = 0.30                                                    # friction of a plate on wet grass, ASSUMED
TRI = dict(high=1.40, radius=0.90, od=44.5, wall=3.2, E=69000.0, fy=240.0, uneven=1.5)      # apex above ground, feet from the anchor; aluminium tube 6061-T6, mm; one leg may carry this much more on rough ground, ASSUMED
BLOCK = 0.05                                                  # share of the line's pull lost in the block, ASSUMED
PAD = dict(side=0.45, thick=18.0)                             # plywood under each foot, m and mm
SOIL = 47900.0                                                # Pa, 1,000 lb per square foot, classes 4A and 4B, loose sand or firm clay: 24 CFR 3285.202, SOURCED
FEET = 32 * 0.0254                                            # feet of a test rig no nearer than this, or 4 plate widths or the depth if less: Federal Register 2014-21431, recommended practice, SOURCED
PLATE = dict(wide=18 * 0.0254, deep=13.5 * 0.0254, thick=0.105 * 0.0254, sides=7.5 * 0.0254)      # plate beside the shaft, m: Florida list of approved anchors, SOURCED
HELIX = dict(deep=1.2, soil=18000.0)                          # m; weight of soil, N/m3, ASSUMED
WALL = 0.297                                                  # anchor outside the wall, strap-bracket.md
KG = {"three legs with pins": 6.1, "head plate, steel": 2.5, "three pads with steel foot plates": 8.6, "chain between the feet": 1.0}      # hoist and scale come on top
KG_TOOLS = {"lever hoist 1.5 t": 7.0, "hanging scale 3 t": 4.0, "block, wire rope 6 m, shackles, push pole": 5.0, "joint between block and anchor head": 1.0, "two heavy blankets": 4.0}; PLATE_KG = 3.0      # ASSUMED, on no page read
USD = {"tripod, made": 250, "lever hoist": 420, "scale": 200, "block, wire rope, shackles, pole": 150, "joint and blankets": 80}; PLATE_USD = 20      # hoist and scale SOURCED in strap-bracket.md, rest ASSUMED
MIN = {"tripod over the anchor, level the pads": 2.0, "line under the house, round the block": 2.5, "hook up": 1.0, "pull slowly": 1.0, "hold": 1.0, "let off, unhook": 1.0, "blankets, fence, mark and read the movement": 2.5}; PLATE_MIN = 2.0      # minutes for one person, ASSUMED; plate: beside the shaft, for every anchor
ROD = dict(d=19.05, fy=345.0, clay=50000.0, arm=0.05)         # anchor shaft 3/4 in; clay of middling firmness, Pa; head above ground, m; ASSUMED
HEIGHT = {"anchor head": 0.075, "block": 0.15, "lever hoist, shortest": 0.38, "scale": 0.40, "hook at the top": 0.08}      # m, ASSUMED, on no page read
OTHER = dict(kit=6, place=5, drive=3, strap=1)                # minutes, way A2 of sim/service/anchors.yaml
ANCHORS = {("front", "sun"): 2.345, ("middle", "sun"): 3.890, ("rear", "sun"): 7.100, ("front", "door"): 2.345, ("middle", "door"): 3.265, ("rear", "door"): 7.100}; LEG = dict(x=2.35, y=0.75, clear=0.20)      # behind the hitch pin, strap-bracket.md; landing legs, neck.yaml


def split(): return TEST * math.sin(rad(ANGLE)), TEST * math.cos(rad(ANGLE))      # upward and sideways part of the test pull


def slanted():
    """A stand that pulls along the strap: what pushes it away along the ground, and what grips."""
    up, side = split(); return dict(needs_friction=round(side / up, 2), missing_n=round(side - WET * up))


def line(angle=0.0):
    """Pull the scale must show so that the anchor gets its full sideways part; angle: how far the line runs off the strap's direction, degrees. (scale N, up N, all together N)"""
    t = split()[1] / math.cos(rad(angle)) / (1 - BLOCK); level = t * (1 - BLOCK); return round(t), round(t), round(math.hypot(t, level))


def two_pulls():
    """What a pull of 14 kN up and then one of 10.7 kN level prove for a slanted pull, N: straight-line rule, and rule of squares."""
    up, side = split(); return round(TEST / (up / TEST + 1)), round(TEST / math.sqrt((up / TEST) ** 2 + 1))


def bare_rod():
    """Level pull at the head that bends an auger's shaft for good, with no plate beside it, N (long pile in clay, 9 times the clay's strength)."""
    m = ROD["fy"] * ROD["d"] ** 3 / 6 / 1000; p = 9 * ROD["clay"] * ROD["d"] / 1000; lo, hi = 0.0, 20000.0
    for _ in range(50): h = (lo + hi) / 2; lo, hi = (h, hi) if h * (ROD["arm"] + h / (2 * p)) < m else (lo, h)
    return round(lo, -2)


def shaft():
    """Bending of the shaft with its plate, N m: at the full test, plate pressed at half its depth; against what bends the shaft for good right through. Pressure on the plate, kPa. No proof: the approved pairs were pulled, not calculated."""
    side = split()[1]; area = PLATE["wide"] * (PLATE["deep"] + PLATE["sides"]) / 2; return round(side * (ROD["arm"] + PLATE["deep"] / 2), -1), round(ROD["fy"] * ROD["d"] ** 3 / 6000, -1), round(side / area / 1000)


def tripod(pull=None):
    """Legs, chain between the feet and soil under the pads; the line's upward end is all the tripod feels."""
    pull = pull or max(line(p[3])[0] for p in pairs()); t = TRI; long = math.hypot(t["high"], t["radius"]); leg = pull / 3 * long / t["high"]; inner = t["od"] - 2 * t["wall"]; i = math.pi / 64 * (t["od"] ** 4 - inner ** 4); buckle = math.pi ** 2 * t["E"] * i / (long * 1000) ** 2
    tie = pull / 3 * t["radius"] / t["high"] / math.sqrt(3); soil = pull / 3 * t["uneven"] / PAD["side"] ** 2; arm = (PAD["side"] - 0.10) / 2 * 1000; bend = soil * 1e-6 * arm ** 2 / 2 * 6 / PAD["thick"] ** 2; wall = WALL - t["radius"] / 2 * (1 - 0.70 / t["high"]) - t["od"] / 2000
    return dict(pull_n=round(pull), leg_n=round(leg), leg_factor=round(buckle / (leg * t["uneven"]), 1), chain_n=round(tie), pad_kpa=round(soil / 1000), soil_factor=round(SOIL / soil, 1), pad_mpa=round(bend, 1), clear_of_wall_mm=round(wall * 1000), room_left_mm=round((t["high"] - sum(HEIGHT.values())) * 1000))


def false_help(wet=False, pull=11289.0):
    """The feet press on the soil over the anchor's plate and make it hold a little better: extra pressure down there against the soil's own weight, % (Boussinesq). wet: water up to the grass."""
    z, r = HELIX["deep"], TRI["radius"]; extra = 3 * 3 * pull / 3 / (2 * math.pi * z * z) * (1 + (r / z) ** 2) ** -2.5; return round(100 * extra / ((HELIX["soil"] - (9810 if wet else 0)) * z))


def pairs():
    """Lines of the level pull under the house: front ones go crosswise, because the landing legs stand in the straight line. [(from, to, mm between line and the leg's middle, degrees off the strap's direction)]"""
    y = 1.507; out = []
    for a, b in ((("front", "sun"), ("middle", "door")), (("front", "door"), ("middle", "sun")), (("middle", "sun"), ("middle", "door")), (("rear", "sun"), ("rear", "door"))):
        xa, xb = ANCHORS[a], ANCHORS[b]; at = lambda d: xa + (xb - xa) * d / (2 * y); c = math.cos(math.atan2(xb - xa, 2 * y)); gap = min(abs(at(y - s * LEG["y"]) - LEG["x"]) for s in (-1, 1)) * c; out.append((" ".join(a), " ".join(b), round(gap * 1000), round(math.degrees(math.acos(c)))))
    return out


def minutes(n):
    """One person, n anchors: whole job, and the test alone for each anchor."""
    one = sum(MIN.values()) + PLATE_MIN; return round(OTHER["kit"] + n * (OTHER["place"] + OTHER["drive"] + OTHER["strap"] + one)), one


def weight(): return dict(tripod_kg=round(sum(KG.values()), 1), tools_kg=round(sum(KG_TOOLS.values()), 1), usd=sum(USD.values()), six_plates_kg=round(6 * PLATE_KG), six_plates_usd=6 * PLATE_USD)


def rows():
    up, side = split(); r = [("test pull", "up / sideways, N", f"{up:.0f} / {side:.0f}")] + [("stand along the strap", k, v) for k, v in slanted().items()] + [("two separate pulls prove, N", "straight-line / squares", "{} / {}".format(*two_pulls())), ("anchor without a plate", "bends for good at, N", bare_rod())] + [("tripod", k, v) for k, v in tripod().items()] + [("shaft with its plate", "bending / limit, N m; plate, kPa", "{} / {}; {}".format(*shaft())), ("tripod", "help from its feet, moist / soaked soil, %", f"{false_help()} / {false_help(True)}")]
    return r + [(f"line {a} to {b}", k, v) for a, b, g, d in pairs() for k, v in (("gap to a landing leg, mm", g), ("off the strap, degrees", d), ("scale / together on the anchor, N", "{} / {}".format(line(d)[0], line(d)[2])))] + [("minutes, one person", f"{n} anchors", minutes(n)[0]) for n in (6, 10)] + [("minutes, one person", "plate and test of one anchor", minutes(6)[1])] + [("weight and price", k, v) for k, v in weight().items()]


def svg():
    """Left: tripod beside the wall. Right: the lines seen from above."""
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 400" font-family="sans-serif" font-size="11"><rect width="800" height="400" fill="#fff"/>']; X = lambda x: 190 + 180 * x; Y = lambda z: 320 - 180 * z
    line = lambda x1, y1, x2, y2, c, w, d="": o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {d}/>'); text = lambda x, y, s: o.append(f'<text x="{x:.1f}" y="{y:.1f}">{s}</text>'); rect = lambda x, y, w, h, c: o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" stroke="#222" stroke-width=".6"/>')
    t = TRI; rect(10, Y(1.6), X(-WALL) - 10, 180 * 0.9, "#e8e2d5"); text(16, Y(1.5), "wall of the house"); line(10, 320, 390, 320, "#5d4037", 1.5)
    for y in (-t["radius"] / 2, t["radius"]): line(X(0), Y(t["high"]), X(y), Y(0.03), "#c62828", 5); rect(X(y) - 36, 314, 72, 6, "#d7b98e")
    line(X(-t["radius"] / 2), 308, X(t["radius"]), 308, "#c62828", 1.5, 'stroke-dasharray="4 3"'); line(X(0), Y(t["high"]), X(0), Y(0.06), "#1565c0", 2.5); rect(X(0) - 9, Y(0.65), 18, 40, "#1565c0"); rect(X(0) - 9, Y(1.2), 18, 40, "#fdd835"); line(10, 309, X(0), 309, "#1565c0", 2.5); o.append(f'<circle cx="{X(0):.1f}" cy="303" r="7" fill="#fff" stroke="#1565c0" stroke-width="2"/>'); rect(X(-0.075) - 2, 321, 4, 24, "#888"); line(X(0), 306, X(0), 372, "#5d4037", 5); line(X(0) - 16, 366, X(0) + 16, 366, "#5d4037", 5)
    text(X(0) + 16, Y(0.42), "lever hoist"); text(X(0.42), Y(1.09), "yellow: scale"); text(X(0) + 14, 345, "anchor with its plate"); text(X(0.72), 336, "pad"); text(12, 302, "to the anchor on"); text(12, 336, "the other side")
    U = lambda x: 420 + 66 * (x - 1.9); V = lambda y: 170 + 66 * y; rect(U(2.3), V(-1.21), 66 * 4.95, 66 * 2.42, "#f3efe6"); text(U(2.4), V(-1.02), "house from above, front on the left"); side = {"sun": 1, "door": -1}
    for a, b, *_ in pairs(): (pa, sa), (pb, sb) = a.split(), b.split(); line(U(ANCHORS[pa, sa]), V(1.507 * side[sa]), U(ANCHORS[pb, sb]), V(1.507 * side[sb]), "#1565c0", 2, 'stroke-dasharray="6 3"')
    for (p, s), x in ANCHORS.items(): o.append(f'<circle cx="{U(x):.1f}" cy="{V(1.507 * side[s]):.1f}" r="5" fill="#5d4037"/>')
    [rect(U(LEG["x"]) - 6, V(s * LEG["y"]) - 6, 12, 12, "#777") for s in (-1, 1)]; text(U(2.5), V(-0.70), "landing leg"); text(U(4.2), V(1.75), "blue: lines under the house")
    o.append('<text x="12" y="392">Left: one line pulls the anchor up and sideways at once. Right: where the lines run. Not a build drawing, anchor drawn shorter. Red: our stand. Blue: bought.</text></svg>'); return "\n".join(o) + "\n"


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
        (HERE / "stand.svg").write_text(svg(), encoding="utf-8", newline="\n")
