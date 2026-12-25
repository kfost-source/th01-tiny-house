#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Do hoses fit between the dosing machine's outlets and side wall 1? Room measure, mm. Hand check for reports/gate-3/outlet-hoses.md."""
from math import atan2, cos, degrees, hypot, radians, sin, tan

FACE = 3245                                     # outer end of the machine's push fittings (gate3/machine-in-house e8d30d92)
WALL = (3173, 3203)                             # side wall 1, garden face and machine face (floor plan 5, dfbff87c)
TRAY = (3130, 40)                               # root trays' rear end and their sun side edge; the drinking tank ends there too
TUBE, BEND = 12.7, 63.5                         # 1/2 inch tube outside; smallest bend of its middle line, 2.5 inch, SOURCED
GRIP, ELBOW, BODY = 22, 30, 12                  # ASSUMED: tube inside a fitting; an elbow's mouth to its crossing line; half its body
TURN = 12                                       # degrees the elbows of outlets 2 and 3 are turned down, so that their tubes pass the next elbow
DROP = 20                                       # ASSUMED: plug-in elbow, outlet's face to the middle of the leg that points away


def straight_bend():                            # a bend straight out of the outlet: needs a radius, half a tube and a little straight
    return BEND + TUBE / 2


def crop(sheet=WALL[1], out=12):                 # straight stub through the wall's sheet into an elbow on the garden side; its mouth `out` mm before the sheet
    axis = sheet - out - ELBOW
    return {"stub": GRIP + FACE - (sheet - out) + GRIP, "axis": axis, "to tray": axis - BODY - TRAY[0], "straight in the gap": FACE - sheet}


def corner(axis, y=15):                         # one smooth bend round the tray's corner into the strip at the sun wall
    c = (axis - BEND, y + BEND)
    return c[1], BEND - TUBE / 2 - hypot(TRAY[0] - c[0], TRAY[1] - c[1])


def reject(to_y=300, to_z=547, y=247, z=667, neighbours=((247, 547), (352, 547), (352, 667), (142, 547)), sheet=WALL[1]):
    a = atan2(to_y - y, z - to_z)               # the leg leans toward the walkway, past the outlet below
    near = min(abs((p - y) * cos(a) - (z - q) * cos(radians(90) - a)) for p, q in neighbours)
    return {"lean": degrees(a), "to sheet": FACE - DROP - BODY - sheet, "to next outlet, middle to middle": near, "bend ends at y": y + (z - 300) * tan(a) + BEND * sin(a), "z": 300 - BEND * cos(a)}


def past_next_elbow(step=105):                  # middle of a turned tube to the middle of the next outlet's elbow, less elbow and half a tube
    return step * sin(radians(TURN)) - BODY - TUBE / 2


def hooks(kn=.30, arm=19, angle=(60, 4), lower_kg=4, strip=.2, length=600):
    """Lower piece of side wall 1 on two fixed heads, with one head gone: MPa in the hook's angle at its fold; N of the squeezed bottom seal against the piece thrown up by 3 g; N sideways at 0.5 g and 1.5.
    lower_kg and strip (N for each mm of a soft hollow seal) ASSUMED."""
    return {"angle MPa": 2 * kn * 1000 * arm / (angle[0] * angle[1] ** 2 / 6), "seal holds down N": strip * length, "thrown up at 3 g N": lower_kg * 3 * 9.81, "sideways N": lower_kg * .5 * 9.81 * 1.5}


if __name__ == "__main__":
    print("hooks", {k: round(v) for k, v in hooks().items()})
    print("bend straight out of the outlet needs", straight_bend(), "of", FACE - WALL[1])
    c = crop(); print("crop outlet", c); print("round the tray's corner: bend starts at y %.1f, clear by %.1f" % corner(c["axis"]))
    print("past the next elbow, free: %.1f" % past_next_elbow())
    print("the same with the sheet on the garden face", crop(WALL[0])); print("drain", {k: round(v, 1) for k, v in reject().items()})
