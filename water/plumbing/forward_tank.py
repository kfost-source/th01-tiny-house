# SPDX-License-Identifier: GPL-3.0-or-later
"""Rear dirty tank moved ahead of the axles, to make room for the floor battery: litres, falls, weights.  python water/plumbing/forward_tank.py   writes forward_tank.json
Room x, y in mm; z in mm above the ROAD (floor surface 837, underside of the floor 697)."""
import json, math
from pathlib import Path
import empties as C, supports as P
HERE = Path(__file__).parent; D = C.load(); FLOOR, UNDER = 837, 697
BOX = [1880, 2480, 383, 1763, 400, 697]; STOP = 590; WALLS_Y = [830, 1290]      # highest water before the taps shut; two inner walls, clear of both inlets
FALL = .038                                              # 2% plus what 1 degree of lean takes away
KITCHEN = dict(start=(4456, 1760), end=(2395, 1675), outside=48.3, room=175)      # indoors, above the floor, under fridge and shelves (undersides 175 to 182); 1 1/2 in pipe
GARDEN = dict(start=(3866, 430), end=(2390, 480), outside=42.2, room=150)          # indoors too, under the dosing machine (175) and the drinking tank (150); 1 1/4 in. A first version ran under the floor, through the battery's fire floor
USE = 21.1                                               # litres a day, plumbing.yaml


def litres(z):
    """Water up to height z above the road: foam 30 mm on sides and floor, 4 mm walls, floor falling 2% and 1%."""
    x, y = BOX[1] - BOX[0] - 68, BOX[3] - BOX[2] - 68; return x * y * (z - BOX[4] - 34 - .02 * x / 2 - .01 * y / 4) / 1e6


def main():
    run = lambda q: abs(q["start"][0] - q["end"][0]) + abs(q["start"][1] - q["end"][1]); k, g = KITCHEN, GARDEN; b = BOX[:4] + [BOX[4] - FLOOR, BOX[5] - FLOOR]; shell = P.shell_kg(dict(box=b, wall_mm=4, walls_y=WALLS_Y)); hung = P.slung(shell, b, 4, litres(STOP)); empty = shell + hung["kg"]
    old = P.shell_kg(D["used_tanks"]["rear"]) + P.slung(P.shell_kg(D["used_tanks"]["rear"]), D["used_tanks"]["rear"]["box"], 4, 65)["kg"]
    r = dict(litres_to_stop=round(litres(STOP)), days=round(litres(STOP) / USE, 1), room_above_stop_l=round(litres(UNDER - 4) - litres(STOP)), empty_kg=round(empty, 1), more_than_today_kg=round(empty - old, 1), parked_at_stop_kg=round(empty + litres(STOP)), parked_brim_full_kg=round(empty + litres(UNDER - 4)),
             kitchen_pipe=dict(m=round(run(k) / 1000, 2), falls_mm=round(run(k) * FALL), height_needed_mm=round(run(k) * FALL + k["outside"] + 1), height_there_mm=k["room"]), garden_pipe=dict(m=round(run(g) / 1000, 2), falls_mm=round(run(g) * FALL), height_needed_mm=round(run(g) * FALL + g["outside"] + 1), height_there_mm=g["room"]), room_for_one_dosing_machine_rinse=litres(UNDER - 4) - litres(STOP) > 33,
             hitch_more_kg=round((empty * (3233 - sum(BOX[:2]) / 2) - old * (3233 - 4098)) / 5670, 1), shrunk_behind_the_wheels_l=round((675 - 68) * (430 - 68) * (200 - 38 - .02 * 607 / 2 - .01 * 362 / 4) * .9 / 1e6))
    (HERE / "forward_tank.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": [print(f"{k:28} {v}") for k, v in main().items()]
