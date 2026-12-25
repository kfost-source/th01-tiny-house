# SPDX-License-Identifier: GPL-3.0-or-later
"""Where the water of a leaking tank stays or goes: tub of the drinking tank, sealed floor under the garden tanks; and the fallback without a second dirty tank.  python water/plumbing/leak_ways.py   writes leak_ways.json"""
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


FLOOR = dict(x=(1600, 3580), y=(0, 800), rim=120, less={"wheel cover": 1.247 * .252, "garden tanks": .360 * .790 + .192 * .545, "water bay": .280 * .525})      # garden floor, mm; m2 that cannot take water; the rim is asked for, not drawn


def garden_floor(litres):
    """One garden tank empties onto the sealed garden floor: height of the water, level and at the low end when the house leans along its length. mm"""
    x, y = FLOOR["x"][1] - FLOOR["x"][0], FLOOR["y"][1] - FLOOR["y"][0]; free = x * y / 1e6 - sum(FLOOR["less"].values()); h = litres / free; r = {f"{d} deg": round(h + math.tan(math.radians(d)) * math.hypot(x, y) / 2) for d in (0, 1, 2)}
    return dict(free_m2=round(free, 2), water_mm=r, more_rim_kg=round(2 * (x + y) / 1000 * (FLOOR["rim"] - 50) / 1000 * 3 * .95, 1))


def main():
    g = {k: round(a * b * c * .9 / 1e6) for k, (a, b, c) in GARDEN.items()}; F.main(); front = C.used_litres(D)["front, grey"]; kitchen = USE["kitchen"] + USE["cleaning"]; garden = USE["dosing machine rinse"] + USE["old plant water"]; shower = USE["shower"] + USE["basin"]
    inlet = 697 - 5 - 24 - 1670 * F.FALL - 24 + 3.7                 # inside bottom of a kitchen pipe that ran on under the floor from x 2,375 to the front tank at x 705
    box = D["used_tanks"]["front"]["box"]; floor = 837 + box[4] + 35; depth = inlet - 10 - floor; low = front * max(depth - 9, 0) / 163
    r = dict(hole_l_s=round(hole_l_s(), 2), drinking_tub=tub(1110, 700, 302, 345), garden_tanks_l=g, garden_tubs_dropped_kg=round(tub(348, 780, 432, 480)["kg"] + tub(182, 535, 432, 480)["kg"], 1), garden_floor=garden_floor(max(g.values())),
             no_second_tank=dict(front_days_all_water=round(front / (shower + kitchen + garden), 1), with_saver_habits=round(front / (16 + 6 + 9 + 2 + garden), 1), garden_resting_and_saver=round(front / (16 + 6 + 9 + 2), 1), by_gravity_stop_would_leave_l=round(low), by_gravity_days=round(low / (shower + kitchen + garden), 1)))
    (HERE / "leak_ways.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": [print(f"{k:38} {v}") for k, v in main().items()]
