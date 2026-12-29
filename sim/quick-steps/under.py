# SPDX-License-Identifier: GPL-3.0-or-later
"""Treads that fold away under the floor (front) and under the guard bar (rear): swing of the links, first look. Each tread hangs on two parallel links a side from the part before it.
  python sim/quick-steps/under.py      writes under.txt. mm. CALCULATED from ASSUMED places."""
import math
from pathlib import Path
HERE = Path(__file__).resolve().parent
# name: (inner edge and top when folded, the same in use), in the frame of the part before it, taken from absolute places; h: how far the tread's pin hangs under its parent's in use; pin: the tread's pin under its top; depth of the tread
FRONT = [("front 1", (1905, -175), (2290, -211), (0, 0), (0, 0), 250, 200, 370), ("front 2", (2025, -210), (2650, -422), (1905, -175), (2290, -211), 270, 98, 240), ("front 3", (2025, -245), (2880, -633), (2025, -210), (2650, -422), 270, 98, 240)]
REAR = [("rear 1", (4900, -335), (5150, -419), (0, 0), (0, 0), 200, 111, 250), ("rear 2", (4900, -370), (5390, -632), (4900, -335), (5150, -419), 270, 80, 250)]
LOW = {"front": -450, "rear": -456}      # frame rail's underside; gas pipes' underside


def level(l):
    """Link length; lean e of the link in use, + is past the lowest point, so load pushes the tread back in and a catch has to hold it; how far the tread dips under its place in use; force on the catches for 1 N on the tread; lowest pin when folded, z."""
    _, a, b, pa, pb, h, pin, _ = l; dx, dz = (b[0] - pb[0]) - (a[0] - pa[0]), (b[1] - pb[1]) - (a[1] - pa[1]); e = (dx * dx + dz * dz + 2 * h * dz) / (2 * dx); L = math.hypot(e, h)
    return dict(link=L, lean=e, dip=L - h if e > 0 else 0, catch=max(0, e / h), start=math.degrees(math.atan2(dx - e, h + dz)), pin_folded=a[1] - pin)


def report():
    out = []
    for side, ls in (("front", FRONT), ("rear", REAR)):
        for l in ls: d = level(l); out.append(f"{l[0]}: link {d['link']:.0f}, lean in use {d['lean']:.0f}, dips {d['dip']:.0f} on the way, catch {d['catch']:.2f} of the load, folded link {d['start']:.0f} degrees off upright, lowest pin folded z {d['pin_folded']}, room to {LOW[side]}: {d['pin_folded'] - LOW[side]}")
    return "\n".join(out) + "\n"


if __name__ == "__main__": s = report(); (HERE / "under.txt").write_text(s, encoding="utf-8", newline="\n"); print(s)
