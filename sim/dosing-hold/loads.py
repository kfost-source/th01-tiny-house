# SPDX-License-Identifier: GPL-3.0-or-later
"""SUPERSEDED by frame.py (DEC-089): this is the holder drawn before 2026-12-28.

Road loads of SAF-08 on the drawn holder of the dosing machine, by hand, one tongue missing.      python sim/dosing-hold/loads.py          writes loads.csv

SAF-08 as handed over on 2026-12-25: 3 g bump, 0.8 g forward, 0.5 g sideways, 0.5 g rearward, each alone at its full value with gravity, and all together at 60%; factor 1.5 with one fixing open. The bump is read two ways, because the older study took 3 g as already net of gravity.
"""
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
KG, G, SF = 167.5, 9.81, 1.5; W = KG * G * SF                    # N; weight SOURCED from the machine's papers
NEAR = 1 - (437 - 20) / 890                                      # share of the end nearer the centre of mass
CASES = {"bump, 3 g net": (3, 0, 0), "bump, 3 g and gravity": (4, 0, 0), "forward 0.8 g": (1, .8, 0), "rearward 0.5 g": (1, .5, 0), "sideways 0.5 g": (1, 0, .5), "together, 60%": (1 + 1.8, .48, .3)}      # g: down, along, sideways
RESULTS = {l["tongue"] + l["load"]: float(l["stress N/mm2"]) for l in csv.DictReader(open(HERE / "results.csv", encoding="utf-8")) if l["element mm"] == "1.0"}
UP = RESULTS["two lands of 4 mm beside the side wallsone tongue out"] / 1310; SIDE = RESULTS["sideways: flat on the side wall's whole heightsideways, four carry"] / 308      # N/mm2 per N
BAR, PLATES, TUBE = (10, 40), (4, 33), (38.1, 3.175); YIELD = {"bar and tongues, steel": 235, "machine's tube": 205, "legs, aluminium at a weld": 105}      # book values, ASSUMED
SUPPORTS, LOADS = (30, 621), (39.8, 99.8, 514.8, 574.8); LEVER = 17; PIN = 371; BRACE = 282          # mm: shoe's middle and leg; tongues; tube's middle to pad; pin and brace over the floor


def bend(force, out):
    """Largest bending in an end bar, Nmm, with the tongue number `out` missing and the rest sharing evenly."""
    y = [v for i, v in enumerate(LOADS) if i != out]; a, b = SUPPORTS; f = force / 3; left = sum(f * (b - v) for v in y) / (b - a); return max(abs(left * (v - a) - sum(f * (v - u) for u in y if u < v)) for v in y)


def case(down, along, side):
    v, a, s = W * down * NEAR, W * along, W * side / 2; t, h = BAR; w, d = PLATES; m_up = max(bend(v, i) for i in range(4)); m_al = max(bend(a, i) for i in range(4))      # one bar takes all that goes along the road, each bar half of what goes sideways
    bar = m_up / (t * h * h / 6) + m_al / (h * t * t / 6); plate = v / 3 / 2 * LEVER / (w * d * d / 6) + s / 3 / 2 * LEVER / (d * w * w / 6); tube = UP * v / 3 + SIDE * s / 3
    o, k = TUBE; z = (o ** 4 - (o - 2 * k) ** 4) / 12 / (o / 2); leg = s * (PIN - 38.1) / z + a / 2 * (PIN - BRACE) / z      # sideways only the pinned leg holds; the shoe is open to the front
    return dict(tongue=v / 3, bar=bar, plate=plate, tube=tube, leg=leg, corner=v / 2, foot=s * PIN / 250)


if __name__ == "__main__":
    out = [("case", "down on one tongue N", "down on each support N", "bar N/mm2", "tongue plate N/mm2", "machine's tube N/mm2", "leg N/mm2", "pull on the foot's bolts N")]
    for n, c in CASES.items(): r = case(*c); out.append((n, *(round(r[k]) for k in ("tongue", "corner", "bar", "plate", "tube", "leg", "foot"))))
    with open(HERE / "loads.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f, lineterminator="\n").writerows(out)
    for r in out: print(*r, sep=" | ")
    print("yield, ASSUMED:", YIELD)
