#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""One drawing of the pulls on the floor under garden, drinking tank and treatment vessels, on two long plates (reports/gate-3/floor-under-garden.md).   python garden/floor_points.py   checks and draws reports/gate-3/floor-under-garden.svg
mm; x from the front wall, y from the sun wall. Loads kN upward with the factor 1.5, CALCULATED by the threads named."""
from math import hypot
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / "reports/gate-3/floor-under-garden.svg"
ALLOW, EDGE, APART, THICK = {5: 4.0, 6: 5.3, 8: 8.0}, 100, 250, 8                # kN for one pull by plate thickness; mm to the plate's edge and to the next pull: shell, by hand, 2026-12-25; thickness decided by the coordinator, 2026-12-25
STRIP = 1.13                                                                   # kN on one ring of the narrow garden tank: 51 kg, 3 g, factor 1.5, half at each side, the other strap lost
PLATES = {"1": [(1430, 2273, 135, 925), (2273, 2400, 252, 925)], "2": [(2480, 3841, 252, 925)]}   # each as rectangles side by side
G = [  # who, kN of the whole group, its bolts. Bolts of one group count as one pull
    ("long garden tanks, ring", 2.9, [(1700, 775)]), ("long garden tanks, ring", 2.9, [(1900, 775)]),
    ("narrow garden tank, rings", STRIP, [(2020, 235), (2062, 235)]), ("narrow garden tank, rings", STRIP, [(2020, 775), (2062, 775)]),
    *[("drinking tank", 3.5, [(x, y), (x, y + 60)]) for x in (2270, 2725, 3055) for y in (355, 610)],
    ("garden tray foot", 1.12, [(2114, 780), (2254, 780)]), ("garden tray foot", 1.12, [(3194, 780), (3334, 780)]),
    ("treatment vessels", 3.1, [(3414, 355)]), ("treatment vessels", 3.1, [(3414, 680)]),
    ("glass front, front post", 2.5, [(1532, 825), (1630, 825)]), ("glass front, middle foot", .71, [(2600, 825)]), ("glass front, rear post", 2.5, [(3570, 825), (3668, 825)]),
    ("dosing machine, front foot", 2.46, [(x, y) for x in (3681, 3741) for y in (616, 664)]), ("side wall 1", .30, [(3621, 355), (3621, 450)])]
HOLES = [(2440, 660, 30), (2440, 480, 24)]                                       # drinking tank's pipes, in the gap between the plates: x, y, radius
PACK = (2540, 3760)                                                             # between these x no bolt goes through the floor
COVER = (2273, 4193, 252)                                                       # wheel cover, up to this y


def middle(g): B = g[2]; return sum(x for x, _ in B) / len(B), sum(y for _, y in B) / len(B)
def between(a, b): (x, y), (u, v) = middle(a), middle(b); return hypot(x - u, y - v)
def area(): return sum((b - a) * (d - c) for R in PLATES.values() for a, b, c, d in R) / 1e6
def kg(t=THICK): return area() * t * 2.7


def to_edge(x, y):
    """mm from a bolt to the edge of the plate it sits in; 0 if in none. The seam between a plate's own rectangles is no edge."""
    for R in PLATES.values():
        inside = lambda u, v: any(a <= u <= b and c <= v <= d for a, b, c, d in R)
        if inside(x, y): return next((r for r in range(1, 400) if any(not inside(x + r * i / 8, y + r * j / 8) for i in range(-8, 9) for j in range(-8, 9) if abs(i * i + j * j - 64) < 8)), 400)
    return 0


def near(g): return [h for h in G if h is not g and between(g, h) < APART and not g[0] == h[0] == "long garden tanks, ring"]      # 2.9 kN is one ring with the other strap lost: never both


def misses(t=THICK):
    """Strict reading of shell's rule: what stands too near an edge, and what goes over the limit if all pulls nearer than 250 mm count as one."""
    edge = [(g[0], b, to_edge(*b)) for g in G for b in g[2] if to_edge(*b) < EDGE]; both, more = [], []
    for g in G:
        N = near(g)
        for h in N:
            if G.index(h) > G.index(g) and g[1] + h[1] > ALLOW[t]: both.append((g[0], h[0], round(between(g, h)), round(g[1] + h[1], 2)))
        if len(N) > 1 and g[1] + sum(h[1] for h in N) > ALLOW[t]: more.append((g[0], tuple(round(v) for v in middle(g)), round(g[1] + sum(h[1] for h in N), 2)))
    return edge, both, more


def draw():
    S, W, H = .47, 1230, 640; X, Y = lambda x: (x - 1400) * S + 60, lambda y: (y - 100) * S + 75; T = lambda x, y, s, z=13, a="start", c="#222", w="normal": f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" text-anchor="{a}" fill="{c}" font-weight="{w}">{s}</text>'
    box = lambda a, b, c, d, f, st="none", e="": f'<rect x="{X(a):.1f}" y="{Y(c):.1f}" width="{(b - a) * S:.1f}" height="{(d - c) * S:.1f}" fill="{f}" stroke="{st}" {e}/>'
    C = {"drinking tank": "#1f5fa8", "treatment vessels": "#0b7a75", "long garden tanks, ring": "#c2189b", "narrow garden tank, rings": "#7a4fb0", "garden tray foot": "#2e7d32", "glass front, front post": "#8a5a00", "glass front, middle foot": "#8a5a00", "glass front, rear post": "#8a5a00", "dosing machine, front foot": "#b3261e", "side wall 1": "#555"}
    L = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">', f'<rect width="{W}" height="{H}" fill="#fff"/>', T(60, 30, "Two long floor plates under the garden, from above (mm, to scale)", 18, w="bold"), T(60, 50, f"CALCULATED places for floor plan 5, not for ordering. Aluminium, {THICK} mm. Number at each pull: kN upward, factor 1.5. Red ring: too close to its neighbours for {THICK} mm"),
         box(PACK[0], PACK[1], 120, 960, "#fdf1e3"), T(X(PACK[0]) + 6, Y(960) - 6, "Battery below, x 2,540 to 3,760: no bolt through the floor, only blind ones", 12, c="#8a4b00"), box(COVER[0], 3860, 120, COVER[2], "#d9d9d9"), T(X(2300), Y(195), "Wheel cover", 12)]
    for n, R in PLATES.items():
        pts = [(R[0][0], R[0][2]), (R[0][1], R[0][2])] + ([(R[1][0], R[1][2]), (R[1][1], R[1][2]), (R[1][1], R[1][3])] if len(R) > 1 else [(R[0][1], R[0][3])]) + [(R[0][0], R[0][3])]
        L.append(f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="#eef1f4" fill-opacity=".85" stroke="#444" stroke-width="1.5"/>' + T(X(R[0][0]) + 8, Y(R[0][2]) + 20, f"Plate {n}", 14, w="bold"))
    for x, y, r in HOLES: L.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r * S:.1f}" fill="#fff" stroke="#222"/>')
    L.append(T(X(2440), Y(735), "pipes", 11, "middle")); _, both, more = misses(); bad = {m[1] for m in more} | {tuple(round(v) for v in middle(g)) for g in G for h in near(g) if g[1] + h[1] > ALLOW[THICK]}
    for g in G:
        (mx, my), low = middle(g), max(y for _, y in g[2])
        if (round(mx), round(my)) in bad: L.append(f'<circle cx="{X(mx):.1f}" cy="{Y(my):.1f}" r="17" fill="none" stroke="#d00" stroke-width="2"/>')
        L += [f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4.5" fill="{C[g[0]]}"/>' for x, y in g[2]]; right = max(x for x, _ in g[2]); L.append(T(X(right) + 8, Y(my) + 4, f"{g[1]:.1f}", 12) if len(g[2]) != 2 or g[2][0][0] == g[2][1][0] else T(X(mx), Y(low) - 21, f"{g[1]:.1f}", 12, "middle"))
    for x in range(1500, 3801, 300): L.append(f'<line x1="{X(x):.0f}" y1="{Y(965):.0f}" x2="{X(x):.0f}" y2="{Y(980):.0f}" stroke="#222"/>' + T(X(x), Y(1008), f"x {x:,}", 11, "middle"))
    for y in range(200, 901, 100): L.append(T(52, Y(y) + 4, f"y {y}", 11, "end"))
    for k, w in enumerate(C): L.append(f'<circle cx="{66 + 230 * (k % 5)}" cy="{565 + 26 * (k // 5)}" r="5" fill="{C[w]}"/>' + T(77 + 230 * (k % 5), 569 + 26 * (k // 5), w[0].upper() + w[1:]))
    return "\n".join(L + ["</svg>"]) + "\n"


if __name__ == "__main__":
    OUT.write_text(draw(), encoding="utf-8"); print(f"{area():.2f} m2, {kg():.1f} kg at {THICK} mm, {kg(8):.1f} at 8")
    for t in (6, 8): print(t, "mm:", *[f"\n  {n}: {v or 'none'}" for n, v in zip(("too near an edge", "two pulls nearer than 250 mm, over the limit together", "three or more, over the limit together"), misses(t))])
