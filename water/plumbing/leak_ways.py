# SPDX-License-Identifier: GPL-3.0-or-later
"""Tubs that hold a leaking tank's water above the floor battery, and the fallback without a second dirty tank.  python water/plumbing/leak_ways.py   writes leak_ways.json"""
import json, math
from pathlib import Path
import empties as C, forward_tank as F, supports as P
from offgrid_water import USE
HERE = Path(__file__).parent; D = C.load(); G = 9.81
HOLE_MM, HEAD_M = 25, .30                    # hole in a tank (SAF-35) and height of water over it when full
GARDEN = {"by the wall": (170, 780, 480), "second": (170, 780, 480), "third": (182, 535, 480)}      # mm inside, asked for by the garden thread


TUB = dict(gap=10, wall=4, lean=3)          # mm of air between tank and tub, mm of polyethylene, degrees. ASSUMED


def hole_l_s(mm=HOLE_MM, head=HEAD_M): return .62 * math.pi / 4 * (mm / 1000) ** 2 * math.sqrt(2 * G * head) * 1000


def tub(x, y, water, side, step=0.0):
    """A tub round a tank, as high as `side`. Whatever hole the tank gets, the water only levels out between tank and tub. mm. step: m2 of extra upright wall. Returns the highest water on a lean, room left under the edge, kg."""
    g, w = TUB["gap"], TUB["wall"]; level = water * x * y / (x * y + 2 * (x + y) * g); lean = math.tan(math.radians(TUB["lean"])) * (x + y + 4 * g) / 2; return dict(highest_water_mm=round(level + lean), under_the_edge_mm=round(side - level - lean), kg=round((x * y + 2 * (x + y + 4 * g) * side) / 1e6 * w * .95 + step * w * .95, 1))


def main():
    g = {k: round(a * b * c * .9 / 1e6) for k, (a, b, c) in GARDEN.items()}; F.main(); front = C.used_litres(D)["front, grey"]; kitchen = USE["kitchen"] + USE["cleaning"]; garden = USE["dosing machine rinse"] + USE["old plant water"]; shower = USE["shower"] + USE["basin"]
    inlet = 697 - 5 - 24 - 1690 * F.FALL - 24 + 3.7                 # inside bottom of a kitchen pipe that ran on under the floor from x 2,395 to the front tank at x 705
    box = D["used_tanks"]["front"]["box"]; floor = 837 + box[4] + 35; depth = inlet - 10 - floor; low = front * max(depth - 9, 0) / 163
    tubs = {"drinking": tub(1110, 700, 302, 345), "garden, two large": tub(348, 780, 432, 480), "garden, third": tub(182, 535, 432, 480)}
    r = dict(hole_l_s=round(hole_l_s(), 2), garden_tanks_l=g, tubs=tubs, tubs_kg=round(sum(v["kg"] for v in tubs.values()), 1),
             no_second_tank=dict(front_days_all_water=round(front / (shower + kitchen + garden), 1), with_saver_habits=round(front / (16 + 6 + 9 + 2 + garden), 1), garden_resting_and_saver=round(front / (16 + 6 + 9 + 2), 1), by_gravity_stop_would_leave_l=round(low), by_gravity_days=round(low / (shower + kitchen + garden), 1)))
    (HERE / "leak_ways.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": [print(f"{k:38} {v}") for k, v in main().items()]
