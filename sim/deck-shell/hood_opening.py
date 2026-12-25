# SPDX-License-Identifier: GPL-3.0-or-later
"""Hood opening in the door wall 180 mm in front of the front door's hole (906 x 2,050 mm): what the strip of wall between them keeps. Height of the opening ASSUMED, a low and a tall one. SIMULATED, 100 mm mesh.
Run: python sim/deck-shell/hood_opening.py"""
import shell_house as H

def run(tag, x, hood=None, add=2.0, corners=("rear top",), size=400.):
    O["door"] = ["far", x, x + 906, 0, 2050]; O.pop("hood", None); P["door"] = list(corners); P.pop("hood", None)
    if hood: O["hood"] = ["far", 360, 860, *hood]; P["hood"] = ["rear top"]
    R, info = H.study(100, tag, parkedtoo=True, say=lambda *a: None, slots=True, **H.lean(add, size)); near = {k: v for k, v in R.items() if k[0].startswith("far")}
    print(f"{tag}: " + "; ".join(f"{a} {b} {v[0]:.2f} ({v[1]}, at {v[2]})" for (a, b), v in sorted(near.items(), key=lambda q: q[1][0])[:5]), flush=True)


if __name__ == "__main__":
    H.use("short"); O, P = H.C["openings"], H.C["patches"]; Z = (1600, 1900)
    run("door hole from 889, as before", 889); run("door hole from 1,040, one corner strengthened", 1040)
    run("the same with hood opening", 1040, Z)
    run("hood opening; both top corners of the door and the hood's rear top corner, 4 mm", 1040, Z, 4., ("front top", "rear top"))
    run("the same, places 600 mm wide", 1040, Z, 4., ("front top", "rear top"), 600.)
    run("no hood opening, 2 mm, 600 mm wide at the door's rear top corner", 1040, None, 2., ("rear top",), 600.)
    run("hood opening, 2 mm, 600 mm wide, three corners", 1040, Z, 2., ("front top", "rear top"), 600.)
