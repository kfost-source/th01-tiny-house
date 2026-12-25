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


if __name__ == "__main__":
    print(f"from the floor to the machine's ballast plate {gap():.0f} mm; to the top of the wheel cover {COVER['top']} mm; room for a claw over its rails {MODEL['tray_front'] - MODEL['rails_top']} mm")
    for k, v in forces().items(): print(f"{v:6.0f} N  {k}")
    old = OLD["Side wall 1"] + OLD["Side wall 2"]; print(f"side wall {WALL:.1f} kg; one instead of two at 6 kg saves {old - WALL:.1f} kg")
