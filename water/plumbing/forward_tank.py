# SPDX-License-Identifier: GPL-3.0-or-later
"""Rear dirty tank moved ahead of the axles, to make room for the floor battery: litres, falls, weights.  python water/plumbing/forward_tank.py   writes forward_tank.json
Room x, y in mm; z in mm above the ROAD (floor surface 837, underside of the floor 697)."""
import json, math
from pathlib import Path
import empties as C, run_dry as R, supports as P
HERE = Path(__file__).parent; D = C.load(); FLOOR, UNDER = 837, 697
BOX = [1860, 2460, 383, 1763, 400, 697]; STOP = 590; WALLS_Y = [830, 1290]      # highest water before the taps shut; two inner walls, clear of both inlets
FALL = .038                                              # 2% plus what 1 degree of lean takes away
KITCHEN = dict(start=(4456, 1760), end=(2375, 1675), outside=48.3, room=175)      # indoors, above the floor, under fridge and shelves (undersides 175 to 182); 1 1/2 in pipe
GARDEN = dict(start=(3866, 430), end=(2370, 480), outside=42.2, room=150)          # indoors too, under the dosing machine (175) and the drinking tank (150); 1 1/4 in. A first version ran under the floor, through the battery's fire floor
MEMBER = 102                                             # width of a cross-member along the house; z 573 to 700. The changed frame (simulated, not reviewed) has one at x 1,453 and one for ground straps at 2,063 in place of the one at 2,533
TUBE = 2593                                              # middle of the front axle tube, 102 mm, z 309 to 411; it is fixed to the frame, only its arms move
TYRE = dict(x=2743, radius=403)                          # front wheel; the tube moved 40 mm forward and the wheel with it. Its outline stands at y under 252
SHORT = {"behind a member at 2,063": dict(member=2063, box=[2126, 2500], kitchen=2375, garden=2370, top=680), "ahead of a member at 2,263": dict(member=2263, box=[1525, 2145], kitchen=2100, garden=2184)}
FOUR = [679, 942, 1204, 1467]                            # inner walls of the shorter tank: four, so that forgotten water cannot swing with the house (sway study), clear of both inlets; the drain stands in the middle part, near the front wall
DRAIN_X = 2200                                           # so that its 60 mm pipe passes ahead of the front tyre on its way out under the rail
USE = 21.1                                               # litres a day, plumbing.yaml


def litres(z, box=BOX):
    """Water up to height z above the road: foam 30 mm on sides and floor, 4 mm walls, floor falling 2% and 1%."""
    x, y = box[1] - box[0] - 68, box[3] - box[2] - 68; return x * y * (z - box[4] - 34 - .02 * x / 2 - .01 * y / 4) / 1e6


def short(member, box, kitchen, garden, top=UNDER, walls=FOUR):
    """A shorter tank on one side of the strap member: litres, kg, gaps, height for the two pipes."""
    b = box + BOX[2:5] + [top]; local = b[:4] + [b[4] - FLOOR, b[5] - FLOOR]; shell = P.shell_kg(dict(box=local, wall_mm=4, walls_y=walls)); kg = shell + P.slung(shell, local, 4, litres(STOP, b))["kg"]
    need = lambda q, x: round((abs(q["start"][0] - x) + abs(q["start"][1] - q["end"][1])) * FALL + q["outside"] + 1); others = [1453, member]
    return dict(litres_to_stop=round(litres(STOP, b)), days=round(litres(STOP, b) / USE, 1), room_above_stop_l=round(litres(top - 4, b) - litres(STOP, b)), empty_kg=round(kg, 1), kitchen_height_mm=need(KITCHEN, kitchen), garden_height_mm=need(GARDEN, garden),
                gap_to_members_mm=round(min(max(b[0] - m - MEMBER / 2, m - MEMBER / 2 - b[1]) for m in others)), gap_to_axle_tube_mm=TUBE - 51 - b[1], drain_pipe_to_tyre_mm=round(TYRE["x"] - TYRE["radius"] - DRAIN_X - 30))


def walls_against_swinging():
    """The adopted shorter tank with two and with four inner walls: widths of the parts, swings a second when a tenth or a quarter full, litres behind one blocked hole when full to the stop, litres that stay after draining."""
    b = SHORT["behind a member at 2,063"]["box"] + BOX[2:]; X, y0, y1 = (b[1] - b[0] - 68) / 1000, b[2] + 34, b[3] - 34; full = litres(STOP, b); deep = full / X / (y1 - y0) * 1000; out = {}
    for name, w in (("two", WALLS_Y), ("four", FOUR)):
        c = R.cells((y0, y1), w, 4); k = len(c) // 2; t = R.tank(X, (y1 - y0) / 1000, ((DRAIN_X - b[0] - 34) / 1000, ((b[2] + b[3]) / 2 - y0) / 1000), .01, .02, [(v - y0) / 1000 for v in w])
        out[name] = dict(cells_mm=c, swings_a_second={f"{int(q * 100)}% full": [round(R.hz(v / 1000, deep / 1000 * q), 2) for v in c] for q in (.1, .25)}, behind_one_blocked_hole_l=round(max(sum(c[:k]), sum(c[k + 1:])) / sum(c) * full), the_same_brim_full_l=round(max(sum(c[:k]), sum(c[k + 1:])) / sum(c) * litres(676, b)), stays_l={f"{g} deg": R.worst(t, g) for g in (0, 1, 2, 3)}, walls_kg=round(len(w) * X * .267 * 4 * .95, 1))
    return out


def main():
    run = lambda q: abs(q["start"][0] - q["end"][0]) + abs(q["start"][1] - q["end"][1]); k, g = KITCHEN, GARDEN; b = BOX[:4] + [BOX[4] - FLOOR, BOX[5] - FLOOR]; shell = P.shell_kg(dict(box=b, wall_mm=4, walls_y=WALLS_Y)); hung = P.slung(shell, b, 4, litres(STOP)); empty = shell + hung["kg"]
    old = P.shell_kg(D["used_tanks"]["rear"]) + P.slung(P.shell_kg(D["used_tanks"]["rear"]), D["used_tanks"]["rear"]["box"], 4, 65)["kg"]
    r = dict(litres_to_stop=round(litres(STOP)), days=round(litres(STOP) / USE, 1), room_above_stop_l=round(litres(UNDER - 4) - litres(STOP)), empty_kg=round(empty, 1), more_than_today_kg=round(empty - old, 1), parked_at_stop_kg=round(empty + litres(STOP)), parked_brim_full_kg=round(empty + litres(UNDER - 4)),
             kitchen_pipe=dict(m=round(run(k) / 1000, 2), falls_mm=round(run(k) * FALL), height_needed_mm=round(run(k) * FALL + k["outside"] + 1), height_there_mm=k["room"]), garden_pipe=dict(m=round(run(g) / 1000, 2), falls_mm=round(run(g) * FALL), height_needed_mm=round(run(g) * FALL + g["outside"] + 1), height_there_mm=g["room"]), room_for_one_dosing_machine_rinse=litres(UNDER - 4) - litres(STOP) > 33,
             hitch_more_kg=round((empty * (3233 - sum(BOX[:2]) / 2) - old * (3233 - 4098)) / 5670, 1), shrunk_behind_the_wheels_l=round((675 - 68) * (430 - 68) * (200 - 38 - .02 * 607 / 2 - .01 * 362 / 4) * .9 / 1e6),
             shorter={k: short(**v) for k, v in SHORT.items()}, walls=walls_against_swinging())
    (HERE / "forward_tank.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": [print(f"{k:28} {v}") for k, v in main().items()]
