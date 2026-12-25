#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""A light base for the unchanged dosing machine, and lighter walls beside it: weight against the list and strength (reports/gate-3/garden-dosing-base.md).   python garden/dosing_base.py
CALCULATED by hand formulas; the machine is not built and has no fixing points for the road (interfaces/ICD-01-dosing-machine.md)."""
import rack
G = 9.81; KG = 167.5                                                           # empty machine 162.5 kg and 5 kg of parts chosen in December, SOURCED from its documents and the weight list
HIGH = .55                                                                     # m, centre of mass over the base, ASSUMED: 0.60 m follows from its tilt of 19.9 degrees when full
ALONG, ACROSS = .80, .435                                                      # m between the hold-downs along the road; between the wheels across it (SOURCED)
LOAD = dict(forward=1.5, sideways=.5, up_down=3.0); SF = 1.5                   # g; up_down from SAF-08
OLD = {"Base and road mounts": 20.0, "Side wall 1": 6.0, "Side wall 2": 6.0}     # the weight list, ASSUMED there

t = rack.TUBE["1.5"]["kg"]
BASE = [("Two long rails of 1.0 m, three cross rails of 0.6 m, three front legs of 0.13 m, tube 1 1/2 in", (2 * 1.0 + 3 * .6 + 3 * .13) * t),
        ("Angle on the wall, 50 x 50 x 4 mm, 1.0 m, over the wheel cover", 1.04),
        ("Tray of 1.6 mm HDPE, 1,000 x 610 mm, rim 30 mm, 18 L", (1.0 * .61 + 2 * 1.61 * .03) * rack.LINER),
        ("Four steel hooks over the machine's base tubes beside the wheels", 4 * .35), ("Two stays from its upper frame to the wall", 2 * .5),
        ("Ten joints", 10 * .08), ("Ten floor and wall inserts with plates", 10 * .09)]
WALL = 1.295 * .62 * 1.15 * rack.SHEET + .5                                     # one folded sheet of 1.27 mm with 15% for its folds, and fixings


def base(): s = sum(k for _, k in BASE); return s * 1.12                       # 12% not listed


def forces():
    """N at one corner, with the safety factor: pull up in braking and pressing down, and the push along the road on the whole base."""
    w = KG * G; tip = w * LOAD["forward"] * HIGH / ALONG / 2; side = w * LOAD["sideways"] * HIGH / ACROSS / 2
    return {"pull up at one hook, braking": SF * (tip - w / 4), "pull up at one hook, sideways": SF * max(0, side - w / 4), "pull up at one hook, 3 g bump": SF * w * (LOAD["up_down"] - 1) / 4, "press down at one corner, 3 g bump": SF * w * LOAD["up_down"] / 4,
            "press down at one corner, braking": SF * (tip + w / 4), "push along the road, whole base": SF * w * LOAD["forward"]}


if __name__ == "__main__":
    for n, k in BASE: print(f"{k:5.1f} kg  {n}")
    print(f"base {base():.1f} kg, one wall {WALL:.1f} kg"); new = base() + 2 * WALL; old = sum(OLD.values()); print(f"new {new:.0f} kg, old {old:.0f} kg, less {old - new:.0f} kg; without side wall 2: {old - new + WALL:.0f} kg")
    f = forces(); [print(f"{v:6.0f} N  {k}") for k, v in f.items()]
    m = max(f["press down at one corner, 3 g bump"], f["press down at one corner, braking"]) / SF * .5 / 4; s = m * 1000 / rack.TUBE["1.5"]["Z"]; print(f"rail, corner load in the middle of 0.5 m: {s:.0f} of {rack.YIELD['tube']:.0f} N/mm2, {rack.YIELD['tube'] / s:.1f} times")
