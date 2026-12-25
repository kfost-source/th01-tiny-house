# SPDX-License-Identifier: GPL-3.0-or-later
"""Does the garden rack fit a floor plan, and who reaches the shelves (reports/gate-3/garden-rack.md).   python garden/fit_plan.py cad/route/plans/gooseneck-7400.yaml
The plan's boxes against the rack's real parts and the garden front's posts, mm. CALCULATED; the person is ASSUMED."""
import sys
from math import sqrt
import yaml
import rack, smallest_garden as g
X = 3636                                                                       # where the high shelves begin in floor plan version 3 (d357b2d): 20 mm above side wall 1
PARTS = {  # x, y, z from and to; front and its posts: interior/front/front.yaml on gate2/plan-2-check
    "front post, front door end": (1562, 1600, 806, 844, 0, 2440), "front post, rear end": (3600, 3638, 806, 844, 0, 2440), "foot angle of the rear post": (3638, 3689, 802, 848, 0, 51),
    "trays, rail and feet": (1600, 3580, 0, 800, 0, 603), "end frames and lamp bars": (1600, 3580, 0, 800, 603, 2425), "high shelves": (X, X + 1000, 0, 600, 1300, 2440),
    "leaves of the high shelves": (X, X + 1000, 604, 642, 1300, 2440), "low shelves": (2619, 3334, 1546, 2146, 175, 1335)}
OWN = ("root trays", "stacked shelves", "low shelves", "garden glass front", "side wall", "garden tanks", "drinking water", "water treatment")      # drawn in the plan for these very parts, or under the trays on purpose
CLEAR = 1000 - 2 * 25.4                                                        # between the front uprights of the high shelves' end frames


def clashes(plan):
    out = []
    for name, r in PARTS.items():
        for s in plan["blocks"]:
            for b in s.get("boxes", []):
                for h in ([0, 0, 0], s["home"]) if "home" in s else ([0, 0, 0],):
                    d = [min(r[2 * i + 1], b[2 * i + 1] + h[i]) - max(r[2 * i], b[2 * i] + h[i]) for i in range(3)]
                    if min(d) > 0 and not s["name"].startswith(OWN): out.append((name, s["name"], "as used" if h != [0, 0, 0] else "as drawn", d))
    return out


def deepest(z, edge, step=0, shoulder=1350, arm=650, chest=130, rim=40):
    """How far in from the shelf's front (y 600) a hand gets at height z when something ends at y = edge and the person stands against it; None: not even the front. The arm bends over the pan's rim, 40 mm under the plants. Person of about 1.65 m."""
    from_front = edge + chest - 600; up = z - shoulder - step; over = z - rim - shoulder - step
    straight = sqrt(max(0, arm ** 2 - up ** 2)) - from_front
    if straight > 0 and up * from_front / (from_front + straight) >= over: return round(min(600, straight))
    left = arm - sqrt(from_front ** 2 + over ** 2); return round(min(600, sqrt(left ** 2 - rim ** 2))) if left > rim else None


HEIGHT = dict(lowest=1580, middle=1890, top=2200)                              # mm, where the hand picks


def top_shelf():
    """Three ways with the high shelves: m2 in loose trays, kg, wall pull, power, food. A tray stands in the pan's liner: 400 x 275 mm, four to a shelf, water drips in at the middle, runs out over the open end into the gutter."""
    tray = .40 * .275; T1 = rack.TUBE["1"]["kg"]; m, li, _ = rack.pan(*rack.PANS["high"][:4]); loose = 4 * (tray + 2 * (.40 + .275) * .03) * rack.LINER
    shelf = (m + li + 2 * .25 + 2 * .35 + 2 * .13 + 2 * .21 + 4 * .04 + 2 * .55 * T1 + 4 * .08) * 1.12                                      # what goes with one shelf, rack.py's list
    _, F, M = rack.checks(); leaves = 5.2; out = {}
    for name, n, area, extra in (("three shelves", 3, 12 * tray, 3 * loose), ("half a top shelf", 2.5, 10 * tray, 2.5 * loose), ("no top shelf", 2, 8 * tray, 2 * loose)):
        kg = M["high"] * n / 3 + extra; up = rack.SF * 3 * rack.G * (kg / 4 * 600 + leaves / 2 * 640) / 380; side = rack.SF * .5 * rack.G * (kg + leaves) / 2
        mol = 14.0; g_day = area * mol * sum(float(g.C[c]["yield_exp"]) for c in ("lettuce", "chard", "basil", "green_onion")) / 4 * g.LOSS; lamp = area * mol / g.EFF
        a = rack.area(); out[name] = dict(high_m2=area, all_m2=area + a["low"] + a["leaf_tray"], dry_kg_less=(3 - n) * shelf - extra, wall_pull=up, with_side=up + side, up_down=rack.SF * 3 * rack.G * (kg / 4 + leaves / 2), lamp_kwh=lamp, all_kwh=lamp + area * mol * g.CLIMATE, g_day=g_day)
    return out


if __name__ == "__main__":
    for c in clashes(yaml.safe_load(open(sys.argv[1], encoding="utf-8"))): print(*c)
    print("clear between the uprights", round(CLEAR, 1))
    for what, edge in (("against the leaves", 642), ("table, flap down", 910), ("table, flap up", 1120)):
        for step in (0, 200, 400): print(what, "step", step, {n: deepest(z, edge, step) for n, z in HEIGHT.items()})
    for n, r in top_shelf().items(): print(n, {k: round(v, 2) for k, v in r.items()})
