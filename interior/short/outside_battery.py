# SPDX-License-Identifier: GPL-3.0-or-later
"""Two weatherproof battery units, 900 x 465 x 247 mm and 136 kg each, outside the body of the shorter gooseneck: where, how near to every opening, and what the hitch gets.
Distances: shortest straight line to the edge of each hole. 20 kg of holder a unit ASSUMED. Free width beside the rail 358 mm: battery thread."""
import math
import plan as P

W, UNIT, HOLDER = P.K.W, 136, 20; SPOTS = {      # boxes [x0, x1, y0, y1, z0, z1]
    "sun side ahead of the wheels, on edge": [[100, 1000, -110, 137, -610, -145], [1100, 2000, -110, 137, -610, -145]],
    "one each side ahead of the wheels, on edge": [[1100, 2000, -110, 137, -610, -145], [1100, 2000, W - 137, W + 110, -610, -145]],
    "front wall under the raised bed, upright": [[-400, -153, 560, 1025, -160, 740], [-400, -153, 1065, 1530, -160, 740]]}


def holes():
    c = P.c; o = {}
    for s, a, b, z0, z1 in [*c["glass"], ["far", *c["door"], 0, 2000], ["south", *c["holes"]["bed air intake"][1:]]]:
        n = {("far", 1040): "front door", ("south", 200): "bed air intake"}.get((s, a), f"window {s} {a}"); o[n] = [a, b, *((-137, -137) if s == "south" else (W + 137, W + 137)), z0, z1] if s != "rear" else [P.L + 137, P.L + 137, a, b, z0, z1]
    return o


def gap(p, q): return math.sqrt(sum(max(p[i] - q[i + 1], q[i] - p[i + 1], 0) ** 2 for i in (0, 2, 4))) / 1000


def hitch(kg, x): a = P.E["axle"]["planned"]; return kg * (a - x) / (a - P.E["pin"])


if __name__ == "__main__":
    P.run(); old = sum(P.b["battery box"]["box"][:2]) / 2; out = hitch(316 + 37, old)      # 37: barrier and heating of the old box in small_items
    for k, boxes in SPOTS.items():
        near = sorted((round(min(gap(b, h) for b in boxes), 2), n) for n, h in holes().items())[:4]; new = sum(hitch(UNIT + HOLDER, (b[0] + b[1]) / 2) for b in boxes)
        print(k, "\n   nearest m", near, "\n   above the road", P.E["floor"] + boxes[0][4], "mm; hitch", f"{new - out:+.0f} kg; balance to the side {sum((UNIT + HOLDER) * ((b[2] + b[3]) / 2 - W / 2) for b in boxes) / 5600:+.0f} mm")
