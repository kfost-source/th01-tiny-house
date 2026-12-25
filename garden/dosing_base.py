#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""A light base for the unchanged dosing machine, and lighter walls beside it: weight against the list and strength (reports/gate-3/garden-dosing-base.md).   python garden/dosing_base.py
CALCULATED by hand formulas; the machine is not built and has no fixing points for the road (interfaces/ICD-01-dosing-machine.md)."""
import rack
G = 9.81; KG = 167.5                                                           # empty machine 162.5 kg and 5 kg of parts chosen in December, SOURCED from its documents and the weight list
HIGH = .512                                                                    # m, centre of mass of the EMPTY machine over its wheels' contact, SOURCED: its model, layout3_results.json
FLOOR = .175                                                                   # m, from the floor to that contact (floor plan gooseneck-7400)
ALONG, ACROSS, FEET = .80, .435, .90                                           # m between hold-downs along the road; between the wheels across it (SOURCED); between the outer floor and wall fixings along it, ASSUMED
LOAD = dict(forward=1.5, sideways=.5, up_down=3.0); SF = 1.5                   # g; up_down from SAF-08, taken as 3 g net, as in rack.py
OLD = {"Base and road mounts": 20.0, "Side wall 1": 6.0, "Side wall 2": 6.0}     # the weight list, ASSUMED there

t = rack.TUBE["1.5"]["kg"]                                                     # kg/m
# Heights over the wheels' contact in the machine's own model, mm (SOURCED, layout3_parts.json)
MODEL = dict(caster_plate=157, ballast_plate=163, rails=168, rails_top=208, tray_front=211)
COVER = dict(top=172, rear_end=4133, inward=252)                                # wheel cover, floor plan
WALL = 1.295 * .62 * 1.15 * rack.SHEET + .5                                     # one folded sheet of 1.27 mm with 15% for its folds, and fixings


def gap(): return FLOOR * 1000 + MODEL["ballast_plate"]                         # mm, floor to the lowest steel that can carry the machine between its wheels


def forces():
    """N with the safety factor. One at a time: 3 g up, 3 g down, 1.5 g braking, 0.5 g sideways."""
    w = KG * G; up = SF * w * LOAD["up_down"]; push = SF * w * LOAD["forward"]
    lift = lambda g, h, b: SF * max(0, w * g * h / b - w / 2)                    # one end or side leaves its support
    return {"pull at one hook of four, 3 g": up / 4, "pull at one hook, one of four open": up / 2, "press on one corner, 3 g": up / 4, "whole pull on floor and wall, 3 g": up, "of six fixings, each": up / 6, "of six fixings, one open": up / 5,
            "one end lifts in braking, about the floor": lift(LOAD["forward"], FLOOR + HIGH, FEET), "one side lifts, sideways, about the hooks": lift(LOAD["sideways"], HIGH, ACROSS), "push along the road": push, "push at each of six fixings": push / 6, "push, one of six open": push / 5}


# Held without changing it: its four base tubes, 40 x 25 mm, end open behind pushed-in plugs, eight ends in all. A steel bar at each end of the machine reaches into them with a tongue each (layout3_parts.json)
ENDS, TONGUES, INTO = (20, 910), 8, 20                                          # mm along the machine, model axes; tongues; mm that one reaches in: 24 are free before the wheels' screw sleeves
CG = (437, 274, 512)                                                            # mm, empty (layout3_results.json)
TUBE = dict(high=40, wide=25, t=2.0)                                            # mm; wall ASSUMED from the tube's weight in the model, 1.84 kg/m


def held(forward=.8, sideways=.5, up=3.0):
    """N with the safety factor. The end nearer the centre of mass takes more."""
    w = KG * G; near = 1 - (CG[0] - ENDS[0]) / (ENDS[1] - ENDS[0]); end = SF * w * up * max(near, 1 - near); arm = (CG[2] - 188) / 1000
    tip = SF * w * forward * arm / ((ENDS[1] - ENDS[0]) / 1000) - w * min(near, 1 - near); roll = SF * w * sideways * arm / .547 - w / 2
    return {"3 g, up or down, one end of the machine": end, "3 g, each of four tongues": end / 4, "3 g, each tongue when one is out": end / 3, "3 g, each of the two supports of an end bar": end / 2, "braking, push on one end bar": SF * w * forward,
            "sideways, push": SF * w * sideways, "braking, what lifts at one end": max(0, tip), "sideways, what lifts at one side": max(0, roll), "for comparison: four braked rubber wheels hold (friction 0.5, no bump)": w * .5}


def wall_bends(force): """N/mm2 in the tube's top wall if a tongue presses only its middle, 21 mm between the side walls"""; b = TUBE["wide"] - 2 * TUBE["t"]; return force * b / 8 / (INTO * TUBE["t"] ** 2 / 6)


def lift(rise=1 / 6, friction=.15, screw=.012):
    """N at the heavier bar end, Nm at an M12 screw there, N that push both back ends up their ramps."""
    w = KG * G; n = w * (1 - (CG[0] - ENDS[0]) / (ENDS[1] - ENDS[0])) / 2; return n, .2 * n * screw, w / 2 * (friction + rise) / (1 - friction * rise)


HOLD = [("Platform under the wheels, over the wheel cover, as in the first version", (2 * 1.0 + 3 * .6 + 3 * .13) * t), ("Two end bars of 0.60 m, steel 40 x 12 mm", 2 * .6 * .04 * .012 * 7850), ("Eight tongues 20 x 33 mm with a screw drive for each bar", 8 * .11 + .6), ("Two legs of 0.36 m with braces, tube 1 1/2 in", 2 * (.36 + .5) * t), ("Rail on the floor between the legs, 1.0 m", 1.0 * t), ("Angle on the wall, 50 x 50 x 4 mm, 1.0 m", 1.04), ("Eight floor and wall inserts with plates", 8 * .09), ("Leak tray of 1.6 mm HDPE, rim 30 mm", (1.0 * .61 + 2 * 1.61 * .03) * rack.LINER)]


def hold_kg(): return 1.12 * sum(k for _, k in HOLD)


if __name__ == "__main__":
    print(f"from the floor to the machine's ballast plate {gap():.0f} mm; to the top of the wheel cover {COVER['top']} mm; room for a claw over its rails {MODEL['tray_front'] - MODEL['rails_top']} mm")
    for k, v in forces().items(): print(f"{v:6.0f} N  {k}")
    old = OLD["Side wall 1"] + OLD["Side wall 2"]; print(f"side wall {WALL:.1f} kg; one instead of two at 6 kg saves {old - WALL:.1f} kg")
    print("held at the tube ends:"); [print(f"{v:6.0f} N  {k}") for k, v in held().items()]; f = held(); print(f"tube wall, pressed in its middle: {wall_bends(f['3 g, each of four tongues']):.0f}, one tongue out {wall_bends(f['3 g, each tongue when one is out']):.0f} N/mm2; all parts {hold_kg():.1f} kg"); print("lifting: N at a bar end, Nm at its screw, N for both ramps:", [round(v, 1) for v in lift()])
