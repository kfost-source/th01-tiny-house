# SPDX-License-Identifier: GPL-3.0-or-later
"""Way out for water from the tanks above the floor battery, and the fallback without a second dirty tank.  python water/plumbing/leak_ways.py   writes leak_ways.json"""
import json, math
from pathlib import Path
import empties as C, forward_tank as F, supports as P
from offgrid_water import USE
HERE = Path(__file__).parent; D = C.load(); G = 9.81
HOLE_MM, HEAD_M = 25, .30                    # hole in a tank (SAF-35) and height of water over it when full
N = .009                                     # Manning's roughness of clean plastic, handbook value from memory, ASSUMED
GARDEN = {"by the wall": (170, 780, 480), "second": (170, 780, 480), "third": (182, 535, 480)}      # mm inside, asked for by the garden thread


def hole_l_s(mm=HOLE_MM, head=HEAD_M): return .62 * math.pi / 4 * (mm / 1000) ** 2 * math.sqrt(2 * G * head) * 1000
def pipe_l_s(inside_mm, fall): d = inside_mm / 1000; return math.pi / 4 * d * d * (d / 4) ** (2 / 3) * math.sqrt(fall) / N * 1000      # running full, no pressure


def main():
    g = {k: round(a * b * c * .9 / 1e6) for k, (a, b, c) in GARDEN.items()}; f = F.main(); front = C.used_litres(D)["front, grey"]; kitchen = USE["kitchen"] + USE["cleaning"]; garden = USE["dosing machine rinse"] + USE["old plant water"]; shower = USE["shower"] + USE["basin"]
    inlet = 697 - 5 - 24 - 1690 * F.FALL - 24 + 3.7                 # inside bottom of a kitchen pipe that ran on under the floor from x 2,395 to the front tank at x 705
    box = D["used_tanks"]["front"]["box"]; floor = 837 + box[4] + 35; depth = inlet - 10 - floor; low = front * max(depth - 9, 0) / 163
    r = dict(hole_l_s=round(hole_l_s(), 2), pipe_l_s={f"{mm} mm, fall {s:.1%}": round(pipe_l_s(mm, s), 2) for mm in (40, 50) for s in (.0075, .025)}, garden_tanks_l=g, one_garden_tank_fits_above_the_stop=max(g.values()) < f["room_above_stop_l"],
             no_second_tank=dict(front_days_all_water=round(front / (shower + kitchen + garden), 1), with_saver_habits=round(front / (16 + 6 + 9 + 2 + garden), 1), garden_resting_and_saver=round(front / (16 + 6 + 9 + 2), 1), by_gravity_stop_would_leave_l=round(low), by_gravity_days=round(low / (shower + kitchen + garden), 1)))
    (HERE / "leak_ways.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": [print(f"{k:38} {v}") for k, v in main().items()]
