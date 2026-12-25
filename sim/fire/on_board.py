# SPDX-License-Identifier: GPL-3.0-or-later
"""Two wall batteries that always stay on the house: how far each place on board is from every way out, and what gas arrives there. HAND SUM with the rough wind rule of open_unit.py, second floor plan (af72790) changed on paper.
  python3 sim/fire/on_board.py      writes on_board.txt here"""
import math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import open_unit as O  # noqa: E402

X0, X1, Y0, Y1 = -2.587, 4.823, -.137, 2.283      # outside of the body, m; x from the step to the rear, y from the sun side
# Ways out as the edge nearest to the rear. "nose window" does not exist: a proposal, in the front wall over the truck
EXITS = {"bed window sun side": (-1.10, Y0), "bed window door side": (-.85, Y1), "nose window (new)": (X0, 1.073), "front door": (1.946, Y1), "bath window": (1.16, Y0)}
# Middle of each unit's gas, on the outline. One or two units; the nearer one counts
PLACES = {"rear wall, both, no door there": [(X1, .20), (X1, 1.95)], "notch each side behind the wheels": [(4.48, Y0), (4.48, Y1)], "one long side, behind the wheels (one unit only)": [(4.48, Y0)], "sun side, ahead of the wheels, both": [(1.35, Y0), (1.95, Y0)],
          "far apart: rear wall and front wall under the bed": [(X1, .20), (0, Y0)], "open bay under the floor, behind the wheels": [(4.48, 1.07)]}
CASES = {"tested: 4 cells in 5 min": (4, 300), "1 fast cell, 30 s": (1, 30), "4 fast cells, 30 s": (4, 30)}
HF = (12, 16, 36, 200)
CALM = 2.7      # distances on a calm night against light wind, wall-battery-places.md


def around(a, b):
    """Shortest way round the outline of the body, m; for a gas source under the floor the straight line."""
    if X0 < a[0] < X1 and Y0 < a[1] < Y1: return math.dist(a, b)
    L, W = X1 - X0, Y1 - Y0
    def s(p):
        x, y = p[0] - X0, p[1] - Y0
        return x if abs(y) < 1e-9 else L + y if abs(x - L) < 1e-9 else L + W + (L - x) if abs(y - W) < 1e-9 else 2 * L + W + (W - y)
    d = abs(s(a) - s(b)); return min(d, 2 * (L + W) - d)


def gas(x, cells, seconds): return O.downwind(x, cells, seconds), O.downwind(x, cells, seconds) * 1e4 * O.G["co"] / (O.burnable() + O.G["co2"])      # % of gas, ppm of carbon monoxide


def report():
    lim, o = O.limit(), []
    o.append("Batteries always on board: places against ways out. HAND SUM, CALCULATED from ASSUMED and SOURCED inputs; no simulation, no test, no proof of safety. Written by sim/fire/on_board.py. Gas figures: Discover's fire test, 220 L a cell.")
    o.append(f"\n1 HOW FAR THE GAS REACHES, m, light wind | calm night, {CALM} times: quarter of the burnable limit ({lim:.1f} %) / 1,400 ppm of carbon monoxide")
    for n, (c, s) in CASES.items():
        a, b = O.distances(881.0 * c / 4, s)[1:]; o.append(f"  {n} | {a:.1f} / {b:.1f} | {a * CALM:.0f} / {b * CALM:.0f}")
    o.append("\n2 DISTANCE FROM THE NEARER UNIT, m: round the outside of the house (straight, under the floor or through it)")
    o.append("  place | " + " | ".join(EXITS))
    for n, u in PLACES.items(): o.append(f"  {n} | " + " | ".join(f"{min(around(p, e) for p in u):.1f} ({min(math.dist(p, e) for p in u):.1f})" for e in EXITS.values()))
    o.append("\n3 LIGHT WIND STRAIGHT ALONG THE STRAIGHT LINE: % of gas, ppm of carbon monoxide, at each way out")
    for k, (c, s) in CASES.items():
        o.append(f"  {k}")
        for n, u in PLACES.items(): o.append(f"    {n} | " + " | ".join("{:.1f} %, {:.0f}".format(*gas(min(math.dist(p, e) for p in u), c, s)) for e in EXITS.values()))
    o.append("\n4 HYDROGEN FLUORIDE, ppm, light wind, if none sticks to walls: " + " / ".join(f"{g} g a kWh" for g in HF)); o.append("  16 and 36: iron phosphate cells that did not burn, two ways of measuring, Sturk 2019. 12 and 200: burnt over a flame, Larsson 2017. Danger to life in 10 minutes from 170 ppm, lasting harm from 95 (EPA)")
    for n, c, s in (("tested: 4 cells in 5 min", 4, 300), ("1 fast cell, 30 s", 1, 30)):
        for x in (2.5, 2.9, 5.3, 5.7, 7.4): o.append(f"  {n}, {x} m | " + " / ".join(f"{O.hf_ppm(x, g, c, s):.0f}" for g in HF))
        for p in (170, 95): o.append(f"  {n}, falls to {p} ppm at m | " + " / ".join(f"{math.sqrt(O.hf_ppm(1, g, c, s) / p):.1f}" for g in HF))
    o.append("\n5 STAY INSIDE, all shut, fans off: what leaks in while four cells burst for 5 minutes, light wind, front end of the house, 5.7 m from the unit")
    for ach in (.5, 2, 5): f = ach / 3600 * 300; g, co = gas(5.7, 4, 300); o.append(f"  {ach} air changes an hour | {g * f:.2f} % gas | {co * f:.0f} ppm of carbon monoxide | hydrogen fluoride {O.hf_ppm(5.7, 16) * f:.0f} to {O.hf_ppm(5.7, 36) * f:.0f} ppm")
    o.append("\n6 EARLY LEAVING: tested failure, gas for 300 s at an even rate; share of its poison still to come when people pass the opening, s after the first gas: " + ", ".join(f"{t} s {1 - t / 300:.0%}" for t in (60, 100, 150)) + ". Gas needs " + " / ".join(f"{5.3 / v:.0f} s at {v} m/s" for v in (.5, 1, 2)) + " to the bed windows of place 1")
    o.append("\n7 WIDTH: law 2,591 mm (102 in), body 2,420: 171 mm left for both sides together. Unit depth 193 to 247 plus its gap: none fits outside a long wall without cutting into the body")
    o.append(f"  behind the wheels a side has 4,823 - 4,133 = 690 mm: one unit of 465 to 609 mm upright. Rear wall 2,420 mm: two units of 465 leave {2420 - 2 * 465} between them, of 609 leave {2420 - 2 * 609}")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "on_board.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
