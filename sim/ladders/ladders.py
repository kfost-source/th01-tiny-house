# SPDX-License-Identifier: GPL-3.0-or-later
"""Escape ladders at the bed windows and the bath window (SAF-40, SYS-011): a straight ladder that leans out from two pivots under the sill.
python sim/ladders/ladders.py [--write]     (seconds, plain Python; --write renews results.csv and ladder.svg)
CALCULATED by hand formulas, inputs with their source. Nothing is measured."""
import csv, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81; q = lambda v: 0.5 * 1.225 * v * v
PERSON = 150.0; HARD = 2.0; WORSE = 0.7                       # kg, asked; times weight for a hard step or a caught slip, ASSUMED; share on the worse side, ASSUMED
PULL = 0.3                                                    # sideways, in or out, of the same load, ASSUMED
# heights above the road, m. Beds: 2.30 on gate4/loading-plan, and the neck goes up 0.086; bath: floor 0.837 and sill 0.940, gate2/interior-short
WAY = {"bed": dict(sill=2.386, wall_end=1.706, length=2.496, below=0.19, kg=6.35), "bath": dict(sill=1.777, wall_end=0.70, length=1.886, below=0.16, kg=5.0)}   # length: the dealer's closed length, 8 ft 2.25 in, and the same 2.25 in over 6 ft; kg: 8 ft from the maker's sheet, 14 lb; 6 ft by its 1.5 lb a foot, no such size on the sheet
OUT = 0.35                                                    # m, a person's middle outside the rung they stand on: the most, for someone who leans back, ASSUMED
TOP = 0.10; OFF = 0.10                                        # m: rail above the pivot; pivot from the wall's face
ANGLE = (60.0, 75.5)                                          # degrees: flattest we accept, ASSUMED; the usual pitch of a leaning ladder, one out to four up
LABEL = 3340.0                                                # N, 750 lb on the maker's sheet, which does not say at which pitch
RAIL = dict(high=70.0, wide=30.0, t=3.0, limit=215.0)         # mm, aluminium channel: height SOURCED (2.75 in), the rest ASSUMED; yield, 6061-T6 welded nowhere, MPa: careful value
PLATE = dict(rows=0.120, bolts=4, insert=3000.0)              # wall plate: distance between its two rows of M8, four in all; one insert in the shell, N, ASSUMED and untested
TONGUE = dict(wide=50.0, t=5.0, arm=8.0, limit=205.0)         # stainless hook tongue behind the plate, mm, MPa
WIND = dict(area=0.44, drag=1.5)                              # gate4/loading-plan, for 8 ft
FOOT = (0.30, 0.60, 0.004)                                    # m, aluminium plate under both rails (0.483 wide), and its thickness
POST = dict(od=38.0, wall=3.0, pull=500.0, arm=0.60)          # mm; hand pull at the arm, N and m, ASSUMED
KG = {"arms with pivots": 0.8, "two holds against lifting on each arm": 0.4, "foot plate, hinged": 2.2, "two pegs": 0.5, "post": 1.3}; WALL_KG = {"two wall plates, inserts, stiffening": 1.1, "two grab bars inside": 0.7}      # ASSUMED from sizes


def lean(way, ground=0.0):
    """Angle in degrees and foot distance from the pivot, m; ground: how much higher (+) or lower the ground is. None if the ladder does not reach."""
    w = WAY[way]; free = w["length"] - TOP; h = w["sill"] - w["below"] - ground
    return (round(math.degrees(math.asin(h / free)), 1), round(math.sqrt(free ** 2 - h ** 2), 2)) if h < free else None


def ground_range(way):
    """Ground lower / higher than the road by this much still gives an angle inside ANGLE, m."""
    w = WAY[way]; h = w["sill"] - w["below"]; free = w["length"] - TOP; return tuple(round(h - free * math.sin(math.radians(a)), 2) for a in ANGLE[::-1])


def pivots(way):
    """One wall plate, N. Person on the top rung, worse side: all weight on the pivots, none on the foot. Bolts: two rows; the upper row takes the pull of the weight's lever and the pull outward."""
    load = PERSON * G * HARD; v = load * WORSE; h = load * PULL * WORSE; row = v * OFF / PLATE["rows"] + h; pull = row / 2; shear = v / PLATE["bolts"]
    z = TONGUE["wide"] * TONGUE["t"] ** 2 / 6; return dict(load_n=round(load), down_n=round(v), out_or_in_n=round(h), upper_row_n=round(row), pull_per_bolt_n=round(pull), shear_per_bolt_n=round(shear), insert_factor=round(PLATE["insert"] / (pull + shear), 2), tongue_factor=round(TONGUE["limit"] / (row * TONGUE["arm"] / z), 1))


def lever(way, angle, out=OUT):
    """Largest bending moment in the ladder per newton of person, m: rung at t from the pivot, person `out` metres outside it, foot on ice."""
    free = WAY[way]["length"] - TOP; c = math.cos(math.radians(angle)); return max((t * c + out) * (1 - t / free) for t in (i * free / 400 for i in range(400)))


def bend(way, angle):
    """Bending in the worse rail with the hard step, MPa and factor on yield; then 150 kg standing still against the label: used alike at the usual pitch, and as a bare bench load pressed on the middle at that pitch."""
    r = RAIL; i = r["t"] * r["high"] ** 3 / 12 + 2 * ((r["wide"] - r["t"]) * r["t"]) * ((r["high"] - r["t"]) / 2) ** 2; m = PERSON * G * lever(way, angle); s = m * HARD * WORSE * 1000 / (i / (r["high"] / 2)); steep = ANGLE[1]
    return dict(rail_mpa=round(s), rail_factor=round(r["limit"] / s, 1), all_on_one_rail_factor=round(r["limit"] / s * WORSE, 1), share_of_label_same_use=round(m / (LABEL * lever(way, steep)), 2), share_of_label_bench=round(m / (LABEL * math.cos(math.radians(steep)) * (WAY[way]["length"] - TOP) / 4), 2))


def side_wind(v, wide=0.45):
    """Empty 8 ft ladder, wind along the wall, foot free: everything ends in the two pivots. Up or down, and in or out, per pivot, N."""
    f = q(v) * WIND["area"] * WIND["drag"]; h = WAY["bed"]["sill"] - WAY["bed"]["below"]; own = WAY["bed"]["kg"] * G / 4
    return dict(force_n=round(f), lifts_n=round(f * h / 2 / wide - own), pulls_n=round(f * lean("bed")[1] / 2 / wide), side_n=round(f))


def hanging():
    """The same ladder hung upright on hooks that cannot turn, climber 0.35 m outside the rungs, 0.18 m from the wall, no legs on the wall: moment in the two hooks, N m, against ours."""
    load = PERSON * G * HARD; return round(load * (OUT + 0.18)), round(load * OFF)


def lowest_rung(way, angle=None):
    """Person on the lowest rung, past the foot: the ladder tips about its foot and pulls the worse pivot up; and the foot's push on the ground, N."""
    free = WAY[way]["length"] - TOP; a = math.radians(angle or lean(way)[0]); d = free * math.cos(a); x = d - 0.33 * math.cos(a) + OUT; load = PERSON * G * HARD; return round(load * (x / d - 1) * WORSE), round(load * x / d)


def shove(way="bed", wide=0.45):
    """The same person pushes along the wall, 1 m below the pivots, foot not held: one pivot up, one down, N."""
    return round(PERSON * G * HARD * PULL * 1.0 / wide)


def plate_mpa():
    """Foot plate, foot in the middle of its short side: ground pushes the two halves up."""
    push = lowest_rung("bed", ANGLE[1])[1] / (FOOT[0] * FOOT[1]); return round(push * (FOOT[0] / 2) ** 2 / 2 / (FOOT[2] ** 2 / 6) / 1e6)


def post_factor():
    d, w = POST["od"], POST["wall"]; z = math.pi * (d ** 4 - (d - 2 * w) ** 4) / (32 * d); return round(RAIL["limit"] / (POST["pull"] * POST["arm"] * 1000 / z), 1)


def sinks(way, by):
    """The foot comes this much nearer to the house when it sinks by that much, m; or it hangs free."""
    new = lean(way, -by); return round(lean(way)[1] - new[1], 2) if new else "hangs"


def slide_slope(way): return round(90 - lean(way)[0], 1)       # degrees: the foot moves on a circle about the pivot; only ground that falls towards the house more steeply than this lets it slip in


def rows():
    r = [(w, "angle and foot distance on level ground", " / ".join(map(str, lean(w)))) for w in WAY] + [(w, "ground lower and higher that still works, m", " / ".join(map(str, ground_range(w)))) for w in WAY] + [(w, "ground falling to the house that lets the foot slip, degrees", slide_slope(w)) for w in WAY]
    r += [("wall plate", k, x) for k, x in pivots("bed").items()] + [(f"{w}, rails at {a} degrees", k, x) for w in WAY for a in (ANGLE[0], lean(w)[0]) for k, x in bend(w, a).items()]
    r += [(f"empty, {v} m/s along the wall", k, x) for v in (22, 45) for k, x in side_wind(v).items()] + [("hung stiffly / pivots", "moment on both, N m", " / ".join(map(str, hanging())))]
    r += [(f"{w}, {n}", "person on the lowest rung lifts one pivot with / foot pushes, N", " / ".join(map(str, lowest_rung(w, a)))) for w in WAY for n, a in (("level", None), ("steepest", ANGLE[1]))] + [("bed", "person pushes along the wall, foot not held, one pivot up, N", shove()), ("foot plate", "bending, MPa", plate_mpa()), ("post", "factor", post_factor())] + [(w, f"foot sinks {round(1000 * b)} mm: comes in by, m", sinks(w, b)) for w in WAY for b in (0.05, 0.10, 0.20)] + [("foot plate", "pressure on the ground, kPa", round(lowest_rung("bed", ANGLE[1])[1] / (FOOT[0] * FOOT[1]) / 1000))]
    aboard = {w: round(WAY[w]["kg"] + sum(KG.values()), 1) for w in WAY}; return r + [(w, "in the truck, kg", x) for w, x in aboard.items()] + [("each window", "in the wall, kg", round(sum(WALL_KG.values()), 1)), ("three windows", "truck / house, kg", f"{2 * WAY['bed']['kg'] + WAY['bath']['kg'] + 3 * sum(KG.values()):.1f} / {3 * sum(WALL_KG.values()):.1f}")]


def svg():
    """Side view of bed and bath window with the ladder, 1:10 in mm on the page."""
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -40 520 385" font-family="sans-serif" font-size="9"><rect y="-40" width="520" height="385" fill="#fff"/>']; Y = lambda z: 300 - 100 * z
    line = lambda x1, z1, x2, z2, c="#222", w=1, d="": o.append(f'<line x1="{x1:.1f}" y1="{Y(z1):.1f}" x2="{x2:.1f}" y2="{Y(z2):.1f}" stroke="{c}" stroke-width="{w}" {d}/>'); text = lambda x, z, s, a="start": o.append(f'<text x="{x:.1f}" y="{Y(z):.1f}" text-anchor="{a}">{s}</text>')
    for x0, w in ((60, "bed"), (320, "bath")):
        W = WAY[w]; a, d = lean(w); top = W["sill"] + 0.45; o.append(f'<rect x="{x0 - 14}" y="{Y(W["sill"]):.1f}" width="14" height="{100 * (W["sill"] - W["wall_end"]):.1f}" fill="#cfd8dc" stroke="#222"/>'); line(x0 - 14, W["sill"], x0 - 14, top, d='stroke-dasharray="4 3"'); line(x0, W["sill"], x0, top, d='stroke-dasharray="4 3"')
        line(x0 - 20, W["sill"] + 0.1, x0 - 20, W["sill"] + 0.5, "#c62828", 3); px, pz = x0 + 100 * OFF, W["sill"] - W["below"]; c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); free = W["length"] - TOP
        line(x0, pz, px, pz, "#c62828", 3); line(px - 100 * TOP * c, pz + TOP * s, px + 100 * d, 0, "#1565c0", 3); o.append(f'<circle cx="{px:.1f}" cy="{Y(pz):.1f}" r="3" fill="#c62828"/>')
        line(px, pz, px, W["sill"] + 0.9, "#c62828", 2); n = 0.0
        while n < free - 0.1: x, z = px + 100 * n * c, pz - n * s; o.append(f'<circle cx="{x:.1f}" cy="{Y(z):.1f}" r="2.4" fill="#fff" stroke="#1565c0"/>'); n += 0.33
        line(px + 100 * d - 15, 0, px + 100 * d + 15, 0, "#c62828", 4); text(x0 + 4, W["sill"] + 0.02, f"sill {W['sill']:.2f} m"); text(px + 100 * d - 10, -0.14, f"foot {d + OFF:.2f} m from the wall"); text(px + 60 * d + 14, pz * 0.45, f"{a:.0f}°"); text(x0 - 26, W["sill"] + 0.3, "bar", "end"); text(x0 - 40, 3.3, f"{w.capitalize()} window")
    line(5, 0, 515, 0, "#5d4037", 1.5); text(5, -0.24, "Side view, not a build drawing. Rung places ASSUMED. Blue: bought ladder."); text(5, -0.35, "Red: our parts (grab bar inside, arm with pivot, post beside the window, foot plate)."); return "\n".join(o + ["</svg>", ""])


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
        (HERE / "ladder.svg").write_text(svg(), encoding="utf-8", newline="\n")
