#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""A light base for the unchanged dosing machine, and lighter walls beside it: weight against the list and strength (reports/gate-3/garden-dosing-base.md).   python garden/dosing_base.py
CALCULATED by hand formulas; the machine is not built and has no fixing points for the road (interfaces/ICD-01-dosing-machine.md)."""
from itertools import product
import numpy as np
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


# Holds that do not share a bolt (SAF-08: one of them open). Room measure of floor plan 3, mm: x from the front wall, y from the sun wall, z from the floor. All of it moves with the machine
BARS, SHOE_X, SHOE_Z, RAIL_X, LEG_Y = (3671, 4577), ((3671, 3801), (4447, 4577)), (238, 488), (3790, 3920, 4050, 4210, 4340, 4470), 640
CASES = {"one direction at a time": [(0, 0, 3), (0, 0, -3), (.8, 0, 0), (-.8, 0, 0), (0, .5, 0), (0, -.5, 0)], "all at once": list(product((.8, -.8), (.5, -.5), (3, -3)))}
RAIL = dict(high=80, wide=50, t=4)                                               # mm, closed steel tube on the floor, ASSUMED


def shared(at, places, free, want, soft):
    """Forces of a stiff body on springs: kN at each place; free: which directions it holds; soft: how much each gives."""
    cols, idx = [], []
    for k, (p, f) in enumerate(zip(places, free)):
        for a in f: e = np.zeros(3); e["xyz".index(a)] = 1; cols.append(np.r_[e, np.cross((np.array(p) - at) / 1000, e)]); idx.append((k, "xyz".index(a)))
    A = np.array(cols).T; w = 1 / np.sqrt([soft[k] for k, _ in idx]); f = w * (np.linalg.pinv(A * w) @ want); assert abs(A @ f - want).max() < 1e-6; F = np.zeros((len(places), 3)); F[tuple(zip(*idx))] = f; return F


def supports(case, turned, one_bar=None, wall=1.0, kg=KG + 13.5):
    """kN at shoe, shoe, leg, leg (x, y, z) for one load in g; the shoes hold no pull away from the wall. one_bar: only this bar takes the push along the road, because a tongue slides out of its tube. wall: how much stiffer the wall is than the floor. 13.5 kg: bars, legs, tray."""
    x = 3659 + CG[0]; at = np.array([sum(BARS) - x if turned else x, 590 - CG[1], FLOOR * 1000 + CG[2]]); want = np.r_[np.array(case) * SF * G * kg / 1000, 0, 0, 0]
    along = lambda b: "x" if one_bar in (None, b) else ""
    return shared(at, [(BARS[0], 22, 363), (BARS[1], 22, 363), (BARS[0], LEG_Y, 0), (BARS[1], LEG_Y, 0)], [along(0) + "z", along(1) + "z", along(0) + "yz", along(1) + "yz"], want, [1 / wall, 1 / wall, 1, 1])


def on_rail(up, xs, k):
    """kN on each floor bolt of an elastic rail with kN at both legs; k: kN/mm that one floor plate gives (nobody has measured it)."""
    o, i = RAIL, 2 * RAIL["t"]; EI = 205 * (o["wide"] * o["high"] ** 3 - (o["wide"] - i) * (o["high"] - i) ** 3) / 12; n = sorted({*xs, *BARS}); m = len(n); K = np.zeros((2 * m, 2 * m)); f = np.zeros(2 * m)
    for a in range(m - 1): L = n[a + 1] - n[a]; K[2 * a:2 * a + 4, 2 * a:2 * a + 4] += EI / L ** 3 * np.array([[12, 6 * L, -12, 6 * L], [6 * L, 4 * L * L, -6 * L, 2 * L * L], [-12, -6 * L, 12, -6 * L], [6 * L, 2 * L * L, -6 * L, 4 * L * L]])
    for x in xs: K[2 * n.index(x), 2 * n.index(x)] += k
    for x, v in zip(BARS, up): f[2 * n.index(x)] += v
    u = np.linalg.solve(K, f); return np.array([k * u[2 * n.index(x)] for x in xs])


def bolts(name, shoe_x=SHOE_X, shoe_z=SHOE_Z, rail=RAIL_X, wall=(1 / 3, 1, 3), k=(2, 4, 10)):
    """kN on the hardest wall bolt and the hardest floor bolt, any one open: the worst of both ways round, one or two bars braking, a wall three times softer or stiffer than the floor, and floor plates that give more or less."""
    W = Q = 0
    for case, turned, one, soft in product(CASES[name], (False, True), (None, 0, 1), wall):
        F = supports(case, turned, one, soft)
        for b in (0, 1):
            P = [(x, 0, z) for x in shoe_x[b] for z in shoe_z]
            for out in range(len(P)): q = [v for i, v in enumerate(P) if i != out]; w = np.r_[F[b], np.cross((np.array([BARS[b], 35, 363]) - np.array([BARS[b], 0, 363])) / 1000, F[b])]; W = max(W, np.linalg.norm(shared(np.array([BARS[b], 0, 363.]), q, ["xyz"] * len(q), w, [1] * len(q)), axis=1).max())
        side = F[2:, :2].sum(0); tip = abs(side[1]) * RAIL["high"] / (.8 * RAIL["wide"] / 2)                        # the pull away from the wall enters at the rail's top and tips it over its edge
        for out, give in product(range(len(rail)), k): xs = [v for i, v in enumerate(rail) if i != out]; t = np.abs(on_rail(F[2:, 2], xs, give)) + tip / len(xs); Q = max(Q, float(np.sqrt(t ** 2 + (side @ side) / len(xs) ** 2).max()))
    return float(W), Q


HOLD = [("Platform under the wheels, over the wheel cover, as in the first version", (2 * 1.0 + 3 * .6 + 3 * .13) * t), ("Two end bars of 0.60 m, steel 40 x 12 mm", 2 * .6 * .04 * .012 * 7850), ("Eight tongues 20 x 33 mm with a screw drive for each bar", 8 * .11 + .6), ("Two legs of 0.36 m with braces, tube 1 1/2 in", 2 * (.36 + .5) * t), ("Rail on the floor between the legs, 1.0 m", 1.0 * t), ("Angle on the wall, 50 x 50 x 4 mm, 1.0 m", 1.04), ("Eight floor and wall inserts with plates", 8 * .09), ("Leak tray of 1.6 mm HDPE, rim 30 mm", (1.0 * .61 + 2 * 1.61 * .03) * rack.LINER)]


def hold_kg(): return 1.12 * sum(k for _, k in HOLD)


if __name__ == "__main__":
    print(f"from the floor to the machine's ballast plate {gap():.0f} mm; to the top of the wheel cover {COVER['top']} mm; room for a claw over its rails {MODEL['tray_front'] - MODEL['rails_top']} mm")
    for k, v in forces().items(): print(f"{v:6.0f} N  {k}")
    old = OLD["Side wall 1"] + OLD["Side wall 2"]; print(f"side wall {WALL:.1f} kg; one instead of two at 6 kg saves {old - WALL:.1f} kg")
    for n in CASES: print("one bolt open,", n, "kN on the hardest wall and floor bolt", [round(v, 2) for v in bolts(n)], "stiffness equal, floor plate 4 kN/mm", [round(v, 2) for v in bolts(n, wall=(1,), k=(4,))])
    print("held at the tube ends:"); [print(f"{v:6.0f} N  {k}") for k, v in held().items()]; f = held(); print(f"tube wall, pressed in its middle: {wall_bends(f['3 g, each of four tongues']):.0f}, one tongue out {wall_bends(f['3 g, each tongue when one is out']):.0f} N/mm2; all parts {hold_kg():.1f} kg"); print("lifting: N at a bar end, Nm at its screw, N for both ramps:", [round(v, 1) for v in lift()])
