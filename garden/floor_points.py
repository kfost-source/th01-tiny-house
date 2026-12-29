#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""One drawing of the pulls on the floor under garden, drinking tank and dosing machine, on three plates (reports/gate-3/floor-under-garden.md).   python garden/floor_points.py   checks and draws reports/gate-3/floor-under-garden.svg
mm; x from the front wall, y from the sun wall. Loads kN upward with the factor 1.5, CALCULATED by the threads named."""
from math import hypot
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / "reports/gate-3/floor-under-garden.svg"
THICK = {"1": 6, "2": 6, "3": 6}                                               # mm, aluminium 6061; foam strip of 80 kg/m3 over the rail, x 1,430 to 3,400, y 252 to 420 (reports/gate-2/shell-rear-units.md, sections 2, 4 and 6); plate 3 back to 6: sim/fixings/garden_wall.py
ONE, PAIR, SINGLE, EDGE, APART = 7.3, 6.3, 5.3, 100, 250                       # kN for a pull with all its near neighbours, for two nearer than 250 mm, for two on a separate plate of 160 x 160; mm to the plate's edge and to the next pull's nearest bolt. 6.3: shell's limit for post and ring, 100 mm apart, SIMULATED. 7.3: with every pull at once shell's run uses 0.89 of what we allow, and the hardest group here is 6.55 kN: 6.55 / 0.89
WITH = 25.9                                                                    # kg, shell's count: plates, bushes with collars, filling, foam strip less the plain foam it replaces
STRIP = 1.13                                                                   # kN on one ring of the narrow garden tank: 51 kg, 3 g, factor 1.5, half at each side, the other strap lost
TANK = {(2270, 355): 2.0, (2270, 665): 1.4, (2590, 355): 1.6, (2590, 665): 1.1, (2890, 355): 2.9, (2890, 665): 2.0}   # kN at each place of the drinking tank, one strap of a pair lost, plumbing df3da6da
PLATES = {"1": [(1430, 2233, 135, 925), (2233, 2400, 252, 925)], "2": [(2480, 3391, 252, 925)], "3": [(4032, 4302, 505, 865)]}   # each as rectangles side by side; 3 is a little more than shell's 250 x 350, 8.1 kN in its middle
G = [  # who, kN of the whole group, its bolts. Bolts of one group count as one pull
    ("long garden tanks, ring", 2.9, [(1700, 775)]), ("long garden tanks, ring", 2.9, [(1900, 775)]),
    ("narrow garden tank, rings", STRIP, [(2020, 235), (2062, 235)]), ("narrow garden tank, rings", STRIP, [(2020, 775), (2062, 775)]),
    *[("drinking tank", k, [(x, y), (x, y + 60)]) for (x, y), k in TANK.items()],
    ("garden tray foot", 1.12, [(2114, 780), (2254, 780)]), ("garden tray foot", 1.12, [(2850, 780), (2990, 780)]),
    ("glass front, front post", 2.6, [(1532, 825), (1630, 825)]), ("glass front, middle foot", .71, [(2600, 825)]), ("glass front, rear post", 2.6, [(3120, 825), (3218, 825)]),
    *[("dosing machine, foot", 3.1, [(x, y) for x in X for y in (670, 710)]) for X in ((3231, 3291), (4137, 4197))], ("side wall 1", .30, [(3184, 355), (3184, 450)])]
HOLES = [(2440, 660, 30), (2440, 480, 24), (4192, 546, 21), (4352, 590, 21)]      # drinking tank's pipes in the gap; garden tray's drain, through plate 3; funnel for the can: x, y, radius
PACK = (2540, 3760)                                                             # between these x no bolt goes through the floor
CAN = (3640, 4165, 310, 640)                                                    # the can for rejected water; it slides out to larger y
COVER = (2233, 4153, 252)                                                       # wheel cover, up to this y


def middle(g): B = g[2]; return sum(x for x, _ in B) / len(B), sum(y for _, y in B) / len(B)
def between(a, b): return min(hypot(x - u, y - v) for x, y in a[2] for u, v in b[2])                # nearest bolts
def area(): return sum((b - a) * (d - c) for R in PLATES.values() for a, b, c, d in R) / 1e6
def kg(t=None): return sum((b - a) * (d - c) * (t or THICK[n]) for n, R in PLATES.items() for a, b, c, d in R) * 2.7e-6


def to_edge(x, y):
    """mm from a bolt to the edge of the plate it sits in; 0 if in none. The seam between a plate's own rectangles is no edge."""
    for R in PLATES.values():
        inside = lambda u, v: any(a <= u <= b and c <= v <= d for a, b, c, d in R)
        if inside(x, y): near_hole = min((hypot(x - a, y - b) - c for a, b, c in HOLES), default=400); return min(near_hole, next((r for r in range(1, 400) if any(not inside(x + r * i / 8, y + r * j / 8) for i in range(-8, 9) for j in range(-8, 9) if abs(i * i + j * j - 64) < 8)), 400))
    return 0


def near(g): return [h for h in G if h is not g and between(g, h) < APART and not g[0] == h[0] == "long garden tanks, ring"]      # 2.9 kN is one ring with the other strap lost: never both


def misses():
    """What stands too near an edge; two pulls nearer than 250 mm that come to more than 6.3 kN; a pull that comes to more than 7.3 with all its near neighbours."""
    edge = [(g[0], b, to_edge(*b)) for g in G for b in g[2] if to_edge(*b) < EDGE]; both, more = [], []
    for g in G:
        N = near(g)
        for h in N:
            if G.index(h) > G.index(g) and g[1] + h[1] > PAIR: both.append((g[0], h[0], round(between(g, h)), round(g[1] + h[1], 2)))
        s = g[1] + sum(h[1] for h in N)
        if len(N) > 1 and s > ONE: more.append((g[0], tuple(round(v) for v in middle(g)), round(s, 2)))
    return edge, both, more


def draw():
    S, W, H = .38, 1230, 640; X, Y = lambda x: (x - 1400) * S + 60, lambda y: (y - 100) * S + 75; T = lambda x, y, s, z=13, a="start", c="#222", w="normal": f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" text-anchor="{a}" fill="{c}" font-weight="{w}">{s}</text>'
    box = lambda a, b, c, d, f, st="none", e="": f'<rect x="{X(a):.1f}" y="{Y(c):.1f}" width="{(b - a) * S:.1f}" height="{(d - c) * S:.1f}" fill="{f}" stroke="{st}" {e}/>'
    C = {"drinking tank": "#1f5fa8", "long garden tanks, ring": "#c2189b", "narrow garden tank, rings": "#7a4fb0", "garden tray foot": "#2e7d32", "glass front, front post": "#8a5a00", "glass front, middle foot": "#8a5a00", "glass front, rear post": "#8a5a00", "dosing machine, foot": "#b3261e", "side wall 1": "#555"}
    L = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">', f'<rect width="{W}" height="{H}" fill="#fff"/>', T(60, 30, "Three floor plates under garden and dosing machine, from above (mm, to scale)", 18, w="bold"), T(60, 50, f"CALCULATED places for floor plan 5, not for ordering. Aluminium, all three of 6 mm. Number at each pull: kN upward, factor 1.5. Red ring: over our limit"),
         box(PACK[0], PACK[1], 120, 960, "#fdf1e3"), T(X(PACK[0]) + 6, Y(960) - 6, "Battery below, x 2,540 to 3,760: no bolt through the floor, only blind ones", 12, c="#8a4b00"), box(COVER[0], COVER[1], 120, COVER[2], "#d9d9d9"), T(X(2300), Y(195), "Wheel cover", 12)]
    L.append(box(*CAN, "#e8f0fb", "#1f5fa8", 'stroke-dasharray="5 4"') + T(X(CAN[0]) + 8, Y(430), "Can, slides out", 12, c="#1f5fa8"))
    for n, R in PLATES.items():
        pts = [(R[0][0], R[0][2]), (R[0][1], R[0][2])] + ([(R[1][0], R[1][2]), (R[1][1], R[1][2]), (R[1][1], R[1][3])] if len(R) > 1 else [(R[0][1], R[0][3])]) + [(R[0][0], R[0][3])]
        L.append(f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="#eef1f4" fill-opacity=".85" stroke="#444" stroke-width="1.5"/>' + T(X(R[0][0]) + 8, Y(R[0][2]) + 20, f"Plate {n}", 14, w="bold"))
    for x, y, r in HOLES: L.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r * S:.1f}" fill="#fff" stroke="#222"/>')
    L.append(T(X(2440), Y(735), "pipes", 11, "middle") + T(X(4320), Y(560), "drain, funnel", 11)); _, both, more = misses(); bad = {m[1] for m in more} | {tuple(round(v) for v in middle(g)) for g in G for h in near(g) if g[1] + h[1] > PAIR}
    for g in G:
        (mx, my), low = middle(g), max(y for _, y in g[2])
        if (round(mx), round(my)) in bad: L.append(f'<circle cx="{X(mx):.1f}" cy="{Y(my):.1f}" r="17" fill="none" stroke="#d00" stroke-width="2"/>')
        L += [f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4.5" fill="{C[g[0]]}"/>' for x, y in g[2]]; right = max(x for x, _ in g[2]); L.append(T(X(right) + 8, Y(my) + 4, f"{g[1]:.1f}", 12) if len(g[2]) != 2 or g[2][0][0] == g[2][1][0] else T(X(mx), Y(low) - 21, f"{g[1]:.1f}", 12, "middle"))
    for x in range(1500, 4301, 400): L.append(f'<line x1="{X(x):.0f}" y1="{Y(965):.0f}" x2="{X(x):.0f}" y2="{Y(980):.0f}" stroke="#222"/>' + T(X(x), Y(1008), f"x {x:,}", 11, "middle"))
    for y in range(200, 901, 100): L.append(T(52, Y(y) + 4, f"y {y}", 11, "end"))
    for k, w in enumerate(C): L.append(f'<circle cx="{66 + 230 * (k % 5)}" cy="{565 + 26 * (k // 5)}" r="5" fill="{C[w]}"/>' + T(77 + 230 * (k % 5), 569 + 26 * (k // 5), w[0].upper() + w[1:]))
    return "\n".join(L + ["</svg>"]) + "\n"


if __name__ == "__main__":
    OUT.write_text(draw(), encoding="utf-8"); print(f"{area():.2f} m2, plates alone {kg():.1f} kg, {WITH} with bushes and foam strip")
    for n, v in zip(("too near an edge", "two pulls nearer than 250 mm, over 6.3 kN together", "one with all its near neighbours, over 7.3"), misses()): print(f"{n}: {v or 'none'}")
    for i, g in enumerate(G): [print(f"  {g[0]} / {h[0]}: {between(g, h):.0f} mm, {g[1] + h[1]:.2f} kN") for h in near(g) if G.index(h) > i]
