# SPDX-License-Identifier: GPL-3.0-or-later
"""Coldest inside surface at two window frames: the fixed garden window, flush with the inside of the wall, with and without a notch outside for the rolled-up screen; and a window that opens, 30 mm behind the wall's face, with one or three seals.
python sim/covers/frame_notch.py          writes frame_notch.csv, about 10 s. Same grid, materials and glass as sim/shell-joints/joints.py"""
import csv, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "shell-joints"))
import joints as J  # noqa: E402
REVEAL, OPENING = 67, 30                  # frame behind the wall's face: wall 137 less frame 70; the shell study's place


MAT = J.K | dict(still=.045)              # a 6 mm gap of air shut off by seals, radiation counted; ASSUMED


def build(notch, order, opens=""):
    """opens: fixed frame 30, gap 6, sash 34 with the glass, a strip on the room side. 'one seal' at the strip only, 'three seals' hollow ones: behind the notch, half way and at the strip."""
    boxes, _ = J.window("lined", order, OPENING if opens else REVEAL, 18 if opens else 30); top = 400; y0 = top + 5; y1 = y0 + 65; x0 = OPENING if opens else REVEAL; x1 = x0 + 70; a, b = y0 + 25, y0 + 31
    if opens:
        boxes = [q for q in boxes if q[2] < y0]; g, _ = J.glazing(x0 + 24, y1 - 18, 860, order)
        boxes += [(-J.AIR, x0, y0, top + 460, J.OUT), (x0, x1, y0, top + 460, J.OUT), (x1, J.W + 60, y0, top + 460, J.IN), (x1, J.W, top, top + 12, "pvc"), (x1, J.W + 2, top + 12, top + 13.5, "grp"), (x0 + 28, x1, y1, top + 460, J.IN)]
        for lo, hi in ((y0, a), (b, y1)): boxes += [(x0, x1, lo, hi, "grp"), (x0 + 3, x1 - 3, lo + 3, (hi if hi < y1 else y1 - 18) - 3, "core_frame")]
        boxes += [(x0 + 20, x0 + 50, y1 - 21, y1, "epdm"), *g, (x0 + 24, x0 + 46.6, y1 - 21, y1 - 18, "epdm"), (x1, x1 + 6, a - 14, b + 14, "grp"), (x1 - 8, x1, a, b, "hollow")]
        if opens == "three seals": f = x0 + notch + 4; boxes += [(f, x1 - 8, a, b, "still"), (f, f + 8, a, b, "hollow"), (x0 + 40, x0 + 48, a, b, "hollow")]
    if notch:
        for lo, hi in ((y0, a), (b, y1)) if opens else ((y0, y1),): boxes += [(x0, x0 + notch, lo, hi, J.OUT), (x0 + notch, x0 + notch + 3, lo, hi, "grp")]
    return [q for q in boxes if q[1] > q[0] and q[3] > q[2]]


def coldest(notch, order, opens="", h=None):
    r = J.solve(build(notch, order, opens), MAT, {J.IN: .13, J.OUT: .04}, {J.IN: J.T_IN, J.OUT: J.T_OUT}, *(h or J.MESH[2]), dim=2); return float(r["air"][J.IN]["ts"].min()), float(r["balance"])


if __name__ == "__main__":
    rows = [("window", "notch mm", "panes", "coldest inside surface C", "heat balance W")]
    for opens, notches in (("", (0, 16)), ("one seal", (0,)), ("three seals", (0,))):
        name = f"opens, {opens}" if opens else "fixed"
        for order, panes in (("vac out", "vacuum pane outside, laminated inside"), ("vac in", "laminated outside, vacuum pane inside")):
            for n in notches: t, b = coldest(n, order, opens); rows.append((name, n, panes, f"{t:.1f}", f"{abs(b):.3f}"))
        t, b = coldest(notches[-1], "vac out", opens, J.FINER[2]); rows.append((name, notches[-1], "the first, finer grid", f"{t:.1f}", f"{abs(b):.3f}"))
    with open(HERE / "frame_notch.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f, lineterminator="\n").writerows(rows)
    for r in rows: print(*r, sep=" | ")
