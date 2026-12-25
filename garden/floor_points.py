#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""One drawing of the floor plates under garden, drinking tank and treatment vessels, x 2,000 to 3,770, y 150 to 930 (reports/gate-3/floor-under-garden.md).   python garden/floor_points.py   checks and draws reports/gate-3/floor-under-garden.svg
mm; x from the front wall, y from the sun wall. Loads kN upward with the factor 1.5, CALCULATED by the threads named."""
from math import hypot
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / "reports/gate-3/floor-under-garden.svg"
LONG, SMALL, EDGE, APART = 8.1, 3.6, 25, 40                                    # kN: one plate of 250 x 350 x 8; one of 120 to 200 (shell, SIMULATED, from interfaces). mm from a bolt to its plate's edge and between two plates: ASSUMED
STRIP = 1.13                                                                   # kN on one ring of the narrow garden tank: 51 kg, 3 g, factor 1.5, half at each side, the other strap lost
P = [  # name, x0, x1, y0, y1, [(who, force, [bolts])]
    ("A", 1990, 2240, 165, 515, [("narrow garden tank, rings", STRIP, [(2020, 235), (2062, 235)]), ("drinking tank", 3.5, [(2170, 330), (2170, 390)])]),
    ("B", 1990, 2340, 555, 805, [("narrow garden tank, rings", STRIP, [(2020, 775), (2062, 775)]), ("garden tray foot", 1.12, [(2114, 780), (2254, 780)]), ("drinking tank", 3.5, [(2170, 610), (2170, 670)])]),
    ("C", 2625, 2825, 260, 460, [("drinking tank", 3.5, [(2725, 330), (2725, 390)])]),
    ("D", 2570, 2820, 530, 880, [("drinking tank", 3.5, [(2725, 610), (2725, 670)]), ("glass front, middle foot", .71, [(2600, 825)])]),
    ("E", 3140, 3490, 265, 515, [("drinking tank", 3.5, [(3230, 330), (3230, 390)]), ("treatment vessels", 3.1, [(3414, 340)])]),
    ("F", 3110, 3460, 555, 805, [("drinking tank", 3.5, [(3230, 610), (3230, 670)]), ("treatment vessels", 3.1, [(3414, 700)]), ("garden tray foot", 1.12, [(3194, 780), (3334, 780)])]),
    ("G", 3520, 3770, 570, 920, [("dosing machine, front foot", 2.46, [(3641, 616), (3701, 616), (3641, 664), (3701, 664)]), ("glass front, rear post", 2.5, [(3570, 825), (3668, 825)])]),
    ("H", 3561, 3681, 270, 520, [("side wall 1", .30, [(3621, 330), (3621, 460)])])]
HOLES = [(2440, 660, 30), (2440, 480, 24)]                                       # drinking tank's pipes: x, y, radius
COVER = (2273, 4193, 252); PACK = (2540, 3760)                                   # the wheel cover ends at this y; between these x no bolt goes through the floor


def load(p): return sum(f for _, f, _ in p[5])
def gap(a, b): return hypot(max(0, a[1] - b[2], b[1] - a[2]), max(0, a[3] - b[4], b[3] - a[4]))
def bolts(p): return [b for _, _, B in p[5] for b in B]


def faults():
    R = []
    for i, p in enumerate(P):
        n, x0, x1, y0, y1, _ = p; allow = LONG if (x1 - x0) * (y1 - y0) == 250 * 350 else SMALL
        if load(p) > allow: R.append(f"{n}: {load(p):.1f} kN on {allow}")
        if x1 > COVER[0] and x0 < COVER[1] and y0 < COVER[2]: R.append(f"{n}: under the wheel cover")
        for x, y in bolts(p):
            if min(x - x0, x1 - x, y - y0, y1 - y) < EDGE: R.append(f"{n}: bolt {x}/{y} at the edge")
        for x, y, r in HOLES:
            if hypot(max(0, x0 - x, x - x1), max(0, y0 - y, y - y1)) < r + EDGE: R.append(f"{n}: hole {x}/{y}")
        R += [f"{n} and {q[0]}: {gap(p, q):.0f} mm apart" for q in P[i + 1:] if gap(p, q) < APART]
    B = [b for p in P for b in bolts(p)]; R += [f"bolts {a} {b} too close" for i, a in enumerate(B) for b in B[i + 1:] if hypot(a[0] - b[0], a[1] - b[1]) < 40]; return R


def draw():
    X, Y, S, W, H = lambda x: (x - 1940) * S + 50, lambda y: (y - 110) * S + 70, .62, 1230, 830; T = lambda x, y, s, z=13, a="start", c="#222", w="normal": f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" text-anchor="{a}" fill="{c}" font-weight="{w}">{s}</text>'
    box = lambda x0, x1, y0, y1, f, st="none", d="": f'<rect x="{X(x0):.1f}" y="{Y(y0):.1f}" width="{(x1 - x0) * S:.1f}" height="{(y1 - y0) * S:.1f}" fill="{f}" stroke="{st}" {d}/>'
    C = {"drinking tank": "#1f5fa8", "treatment vessels": "#0b7a75", "narrow garden tank, rings": "#7a4fb0", "garden tray foot": "#2e7d32", "glass front, middle foot": "#8a5a00", "glass front, rear post": "#8a5a00", "dosing machine, front foot": "#b3261e", "side wall 1": "#555"}
    L = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">', f'<rect width="{W}" height="{H}" fill="#fff"/>', T(50, 30, "Floor plates under the garden, from above (mm, to scale)", 18, w="bold"), T(50, 50, "CALCULATED places for floor plan 5, not for ordering. Number on each plate: all pulls together / what the plate allows, kN"),
         box(PACK[0], PACK[1], 130, 940, "#fdf1e3"), T(X(PACK[0]) + 6, Y(940) - 8, "Battery below, x 2,540 to 3,760: no bolt through the floor, only blind ones", 12, c="#8a4b00"), box(COVER[0], 3800, 130, COVER[2], "#d9d9d9"), T(X(2440), Y(200), "Wheel cover", 12), box(2170, 3280, 262, 760, "none", "#1f5fa8", 'stroke-dasharray="7 5"'), T(X(2860), Y(520), "Drinking tank above", 12, c="#1f5fa8")]
    for x, y, r in HOLES: L.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r * S:.1f}" fill="#fff" stroke="#222"/>' + T(X(x), Y(y) - r * S - 5, f"pipe {x:,}/{y}", 11, "middle"))
    for p in P:
        n, x0, x1, y0, y1, who = p; big = (x1 - x0) * (y1 - y0) == 87500; L.append(box(x0, x1, y0, y1, "#eef1f4", "#444", 'stroke-width="1.5" fill-opacity=".85"')); L.append(T(X(x1) - 6, Y(y0) + 18, f"{n}  {load(p):.1f} / {LONG if big else SMALL}", 13, "end", w="bold"))
        for w, _, B in who: L += [f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5" fill="{C[w]}"/>' for x, y in B]
    for x in range(2000, 3801, 200): L.append(f'<line x1="{X(x):.0f}" y1="{Y(945):.0f}" x2="{X(x):.0f}" y2="{Y(955):.0f}" stroke="#222"/>' + T(X(x), Y(985), f"x {x:,}", 11, "middle"))
    for y in range(200, 901, 100): L.append(T(44, Y(y) + 4, f"y {y}", 11, "end"))
    k = 0
    for w in dict.fromkeys(C): L.append(f'<circle cx="{60 + 290 * (k % 4)}" cy="{660 + 26 * (k // 4)}" r="5" fill="{C[w]}"/>' + T(72 + 290 * (k % 4), 664 + 26 * (k // 4), w[0].upper() + w[1:])); k += 1
    for i, p in enumerate(P): L.append(T(50 + 290 * (i % 4), 728 + 24 * (i // 4), f"{p[0]}: x {p[1]:,} to {p[2]:,}, y {p[3]} to {p[4]}", 12))
    L.append(T(50, 795, "8 mm thick. A, B, D, E, F, G: 250 x 350. C: 200 x 200. H: 120 x 250. Drinking tank: two bolts M8 at each point, 60 apart.", 12)); return "\n".join(L + ["</svg>"]) + "\n"


if __name__ == "__main__":
    OUT.write_text(draw(), encoding="utf-8")
    for p in P: print(p[0], p[1:5], f"{load(p):.2f} kN")
    print("faults:", faults() or "none")
