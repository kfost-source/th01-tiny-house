# SPDX-License-Identifier: GPL-3.0-or-later
"""Bracket that ties the lower frame rail to a ground anchor (SAF-17): two aluminium angles with a steel bar between them, on the bolts that already join a cross-member to the rail; a turnbuckle, a short chain, a spring that shows the tension.
python sim/strap-bracket/bracket.py [--write]     (seconds, plain Python; --write renews results.csv and bracket.svg)
CALCULATED by hand formulas, inputs with their source. Nothing is measured. Lengths in mm, forces in N, stresses in N/mm2; x behind the hitch pin, y from the house's middle line outward, z above the road."""
import csv, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; rad = math.radians; G = 9.81
TEST = 14000.0; TOP = 21000.0; WORK = 7000.0                  # pull test and working load along the strap; what must hold without breaking (24 CFR 3285.402, 3280.306: 3,150 and 4,725 lb), SOURCED; hardest pull at a 22 m/s gust, coordinator 2026-12-25
RAIL = dict(web=725.0, tw=7.4, tf=11.9, b=102.0, top=699.5, d=305.0, fy=240.0, back=721.3, root=10.0)      # C12 of 6061-T6, sim/gooseneck/neck.yaml on gate1/neck-frame, not approved yet; web: its middle; back: its inner face; root: fillet, handbook value from memory
WALL = 1210.0; FLOOR = 700.0                                  # outer face of the wall, underside of the floor
BAR = dict(y=774.0, z=615.0, d=25.4, fy=655.0)                # steel bar the strap hangs on; 4140, heat treated, ASSUMED
EAR = dict(t=15.9, web=76.0, out=102.0, low=438.0, high=668.0, rows=(456.0, 638.0), gauge=45.0, cols=96.0)      # angle 4 x 3 x 5/8 in; rows and columns of bolts are those of the cross-member's own angles (neck.yaml, joint)
BOLT = dict(area=84.3, fy=450.0, hole=13.0, pry=2.45)                     # M12, stainless A4-70; extra pull if the leg turns about its free edge, 31 mm past the bolt
ANGLES = (35.0, 40.0, 45.0); DRAWN = 40.0                                   # strap above the ground, degrees; steeper brings the anchor to the wall
SCREW = dict(d=15.9, pitch=25.4 / 11, k=0.20, bar=300.0)      # turnbuckle 5/8 in, two threads turn at once; friction number ASSUMED
SPRING = dict(d=7.0, D=30.0, n=8, G=78000.0)                  # wire, mm: the loop of chain stands straight at 1 kN
KG = {"two angles, corners cut": 2.90, "bar with head, nut and spacer tubes": 0.80, "link plate, steel": 0.40, "longer bolts, tape, paste, bonding wire": 0.35}; FRONT_KG = 1.0      # front: a steel ear welded on the neck's foot, ASSUMED
GEAR = {"turnbuckle 5/8 x 6 in, jaw and jaw": 1.456, "chain 5/16 in grade 43, 0.45 m": 0.75, "grab hook": 0.352, "spring": 0.30, "two shackles 1/2 in": 0.72, "bar and clip": 0.25}      # turnbuckle and hook SOURCED, chain 1.1 lb a foot SOURCED for the same chain with hooks, rest ASSUMED
USD = {"turnbuckle": 148, "grab hook": 9.5, "chain": 5, "spring": 15, "shackles": 24, "bar and clip": 10, "bracket": 110}; KIT = {"lever hoist": 420, "scale": 200, "meter and stake": 40}      # turnbuckle, hook, hoist, scale SOURCED, the rest ASSUMED
# shorter gooseneck: compare.py on gate1/neck-frame with the axles at 5.67 m; boxes and openings from interior/short/plan.py on gate2/interior-short, whose x counts from the inner face of the front wall
CROSS = {"front, neck's foot": 2345, "overlap end": 3265, "ahead of the axles": 3890, "behind the axles": 6380, "between": 6815, "rear": 7200}; IN = 2300 + 137; TYRES = (5670 - 450 - 390, 5670 + 450 + 390)
BLOCK = {"sun side": {"low power box": (IN + 100, IN + 1100, 60), "bath window": (IN + 500, IN + 1160, 150)}, "door side": {"chemical box": (IN + 100, IN + 640, 60), "front door": (IN + 1040, IN + 1800, 150)}}; ROOM = 100; NEW = 4560; RAIL_X = (2300, 7230); INSIDE = {"backup heater": (IN + 1950, IN + 2600)}      # last number: distance the strap keeps; NEW: place looked at for one more cross-member; RAIL_X: ends of the aluminium; INSIDE: backup heater and its fuel, between the rails
WEIGHT = 5670.0; LEGS = (13000.0, 6000.0)                     # kg at the limit; one front leg and one rear jack before the pull, N, trailer thread 2026-12-25


def ground(angle):
    """Where the strap meets level ground: from the middle line, and outside the wall."""
    y = BAR["y"] + BAR["z"] / math.tan(rad(angle)); return round(y), round(y - WALL)


def ears(angle, pull=TOP):
    """From the bar to the rail. The bracket leans on its lower edge; the two upper bolts take all the outward pull. The web is held between two thick angles. leg: lever to the middle of the ear; leg_worst: the bar presses on the ear's inner edge; inner: the frame's own 12.7 mm angle behind the web, same bolts."""
    e = EAR; h, v = pull * math.cos(rad(angle)), pull * math.sin(rad(angle)); line = BAR["z"] + (BAR["y"] - RAIL["web"]) * math.tan(rad(angle)); heel = e["low"] + 5; top = e["rows"][1]
    row = h * (line - heel) / (top - heel); each = row / 2; vm = math.hypot(each * BOLT["pry"], math.sqrt(3) * v / 4) / BOLT["area"]
    def leg(t, lever): return round(RAIL["fy"] / (each * lever / ((min(e["high"] - top, lever) + lever - BOLT["hole"]) * t ** 2 / 6)), 1)
    span = 2 * (e["cols"] - e["gauge"] + e["t"] / 2); bar = pull * span / 4 / (math.pi * BAR["d"] ** 3 / 32); bearing = pull / 2 / (BAR["d"] * e["t"])
    return dict(line_at_web=round(line), upper_row_n=round(row), bolt=round(BOLT["fy"] / vm, 1), leg=leg(e["t"], e["gauge"] - e["t"] / 2), leg_worst=leg(e["t"], e["gauge"]), inner=leg(12.7, e["gauge"] - 6.35), bar=round(BAR["fy"] / bar, 1), hole=round(1.5 * RAIL["fy"] / bearing, 1), up_n=round(TEST * math.sin(rad(angle))))


def fits():
    """Which joint of rail and cross-member is free for a strap: {side: {joint: what stands in the way, or None}}."""
    out = {}
    for side, bl in BLOCK.items():
        out[side] = {}
        for n, x in {**CROSS, "one more": NEW, "rear, moved to 7,100": 7100}.items():
            why = (["rail ends"] if x + EAR["cols"] - EAR["gauge"] + EAR["web"] > RAIL_X[1] else []) + (["own part needed"] if n.startswith("front") else []) + ([k for k, (a, b) in INSIDE.items() if n == "one more" and a - 51 < x < b + 51]) + [k for k, (a, b, r) in bl.items() if a - r < x < b + r] + (["tyres"] if TYRES[0] - ROOM - 60 < x < TYRES[1] + ROOM + 60 else []); out[side][n] = why[0] if why else None
    return out


def others(pull=TOP):
    """Two other ways to grip the rail between cross-members, same pull at 45 degrees: a clamp on the bottom flange; a fin with four bolts of its own through the web, once the floor's joint has let go."""
    h = pull * math.sqrt(0.5); r = RAIL; twist = h * (FLOOR - (380 + 800 - r["web"])); z = r["tf"] * r["b"] ** 2 / 6
    return dict(clamp_twist_nm=round(twist / 1000), clamp_web=round(r["fy"] / (twist / (700 * r["tw"] ** 2 / 6)), 1), fin_rail=round(r["fy"] / (0.94 * h * (CROSS["behind the axles"] - CROSS["ahead of the axles"]) / 4 / z), 1))      # 94% of the side pull goes into the top flange, by the lever of its height


def tighten():
    """Turnbuckle: force at the bar's end for a pull, and turns to let go; the spring; how far a strap gives from 1 to 7 kN."""
    s, p = SCREW, SPRING; force = lambda n: 2 * s["k"] * s["d"] * n / s["bar"]; k = p["G"] * p["d"] ** 4 / (8 * p["D"] ** 3 * p["n"]); taut = 1000.0; travel = taut / k
    steel = 0.02 * 450 * (WORK - taut) / (3900 * 4.448) + (WORK - taut) * 400 / (205000 * 145); poly = 0.07 * 870 * (WORK - taut) / (3333 * 4.448); turns = math.ceil((travel + steel + 15) / (2 * s["pitch"]))      # at the rated load a chain stretches about 2%, polyester up to 7%, SOURCED (Tata Steel TIS 0003); 15 mm to lift the hook off its link, ASSUMED
    return dict(hand_at_1kn_n=round(force(1000)), hand_at_7kn_n=round(force(WORK)), spring_travel_mm=round(travel), spring_mpa=round(8 * 1.35 * taut * p["D"] / (math.pi * p["d"] ** 3)), steel_gives_mm=round(steel, 1), polyester_gives_mm=round(poly), turns_to_open=turns, seconds_each=round(5 + 3.5 * turns + 5 + 5))


def slide(kg):
    """Test pull at 40 degrees, no strap on the other side: friction the tyres alone would need, legs carrying what the trailer thread gives, in proportion to the weight."""
    side = TEST * math.cos(rad(DRAWN)); legs = 2 * sum(LEGS) * kg / WEIGHT; return round(side / (kg * G - legs), 2)


def line_left(up=0.0):
    """Length left for hook, chain and spring once everything else is in the line at 40 degrees, on ground this much higher, mm: link plate 60, turnbuckle 402 closed (longer of the sheet's two lengths) and 50 open, shackles 48 and 48, anchor's head 70. All but the turnbuckle ASSUMED."""
    return round((BAR["z"] - up) / math.sin(rad(DRAWN)) - 60 - 402 - 50 - 96 - 70)


def weight():
    b, g = sum(KG.values()), sum(GEAR.values()); return dict(bracket_kg=round(b, 1), gear_kg=round(g, 1), six_house_kg=round(4 * b + 2 * FRONT_KG), six_gear_kg=round(6 * g), six_usd=round(6 * sum(USD.values()), -2), kit_usd=sum(KIT.values()))


def rows():
    r = [("ground", f"{a:.0f} degrees, from the middle / outside the wall, mm", "{} / {}".format(*ground(a))) for a in ANGLES]
    for a in ANGLES: r += [(f"bracket at {a:.0f} degrees, 21 kN", k, v) for k, v in ears(a).items()]
    r += [(f"place, {s}", n, w or "free") for s, d in fits().items() for n, w in d.items()] + [("other ways, 21 kN", k, v) for k, v in others().items()] + [("tightening", k, v) for k, v in tighten().items()]
    return r + [("left for hook, chain and spring, mm", f"ground {u:+.0f} mm", line_left(u)) for u in (-100.0, 0.0, 100.0)] + [("friction the tyres would need", f"{m:.0f} kg", slide(m)) for m in (4000.0, WEIGHT)] + [("weight and price", k, v) for k, v in weight().items()]


def svg():
    """Left: cut across the house at one rail, 1 mm = 0.42 units. Right: the bracket seen from outside, 1 mm = 0.8 units."""
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 400" font-family="sans-serif" font-size="11"><rect width="800" height="400" fill="#fff"/>']; X = lambda y: (y - 640) * 0.42 + 20; Y = lambda z: 345 - z * 0.42
    rect = lambda x, y, w, h, c: o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" stroke="#222" stroke-width=".6"/>'); box = lambda y0, z0, y1, z1, c: rect(X(y0), Y(z1), (y1 - y0) * .42, (z1 - z0) * .42, c); dot = lambda x, y, r, c: o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#222"/>')
    line = lambda a, b, c, w, d="": o.append(f'<line x1="{X(a[0]):.1f}" y1="{Y(a[1]):.1f}" x2="{X(b[0]):.1f}" y2="{Y(b[1]):.1f}" stroke="{c}" stroke-width="{w}" {d}/>'); text = lambda x, y, s: o.append(f'<text x="{x:.1f}" y="{y:.1f}">{s}</text>')
    r, e = RAIL, EAR; w0 = r["back"]; w1 = w0 + r["tw"]; bot = r["top"] - r["d"]; box(640, FLOOR, WALL, 770, "#e8e2d5"); box(640, 573, w0, 700, "#dfe6e9"); box(w0, bot, w1, r["top"], "#b0bec5"); box(w1, r["top"] - r["tf"], w0 + r["b"], r["top"], "#b0bec5"); box(w1, bot, w0 + r["b"], bot + r["tf"], "#b0bec5")
    box(w1, e["low"], w1 + e["out"], e["high"], "#ef9a9a"); y, _ = ground(DRAWN); d = lambda t: (BAR["y"] + t * (y - BAR["y"]), BAR["z"] * (1 - t)); line(d(0), d(.1), "#c62828", 6); line(d(.1), d(.5), "#1565c0", 5); line(d(.5), d(1), "#1565c0", 2.5, 'stroke-dasharray="6 3"'); dot(X(BAR["y"]), Y(BAR["z"]), 5, "#fff")
    line((y, 40), (y, -60), "#5d4037", 5); line((640, 0), (1640, 0), "#5d4037", 1.5); text(X(650), Y(725), "floor of the house"); text(X(650), Y(330), "rail"); text(X(d(.3)[0]) + 14, Y(d(.3)[1]), "turnbuckle"); text(X(d(.7)[0]) + 14, Y(d(.7)[1]), "chain with spring"); text(X(y) + 10, Y(55), f"anchor, {ground(DRAWN)[1]} mm"); text(X(y) + 10, Y(25), "outside the wall")
    cx, U = 640, lambda v: 45 + (r["top"] - v) * .8; rect(cx - 120, U(r["top"]), 240, r["d"] * .8, "#b0bec5"); lever = e["gauge"] - e["t"]
    for s in (-1, 1):
        a, b = sorted((s * (e["cols"] - e["gauge"]), s * (e["cols"] - e["gauge"] + e["web"]))); rect(cx + a * .8, U(e["high"]), (b - a) * .8, (e["high"] - e["low"]) * .8, "#ef9a9a"); a, b = sorted((s * (e["cols"] - e["gauge"]), s * (e["cols"] - lever))); rect(cx + a * .8, U(e["high"]), (b - a) * .8, (e["high"] - e["low"]) * .8, "#c62828"); [dot(cx + s * e["cols"] * .8, U(z), 6, "#555") for z in e["rows"]]
    rect(cx - 64 * .8 - 8, U(BAR["z"]) - 10, 128 * .8 + 16, 20, "#eceff1"); rect(cx - 5, U(BAR["z"]) - 14, 10, 60, "#c62828"); text(cx - 120, 30, "From outside: rail, two ears, bar, link plate"); text(cx - 120, 305, "Bolts are those of the cross-member behind the rail")
    o.append('<text x="12" y="390">Left: cut across the house, strap at 40 degrees. Not a build drawing. Red: our bracket. Blue: bought parts.</text></svg>'); return "\n".join(o) + "\n"


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
        (HERE / "bracket.svg").write_text(svg(), encoding="utf-8", newline="\n")
