# SPDX-License-Identifier: GPL-3.0-or-later
"""Stops that keep the folded rear steps from sliding in the aisle on the road (SAF-08, DEC-084). By hand, CALCULATED from ASSUMED sizes; the way of counting from reports/gate-3/shell-open-points.md, section 4.
One bar across the aisle at each end of the packet: tube 60 x 20 x 3 on edge, two feet round the load rings, two corner angles that hold the packet's corners. mm, N, kg. Every sum is made with ONE foot doing all of it.
  python sim/loading/step_stops.py"""
PACKET = 60                      # kg, flight 54.6 with posts, knee and rail; nothing rides on it
G = {"forward": .8, "rearward": .5, "sideways": .5}; load = lambda way: PACKET * 9.81 * G[way] * 1.5
YIELD = {"aluminium": 110, "steel": 235}      # aluminium beside its welds
FRONT = dict(way="forward", z=84, corner="aluminium", ends=(894, 1511), high=95)      # landing plate's inner edge
REAR = dict(way="rearward", z=138, corner="steel", ends=(864, 1541), high=165)        # links' ends, z 113 to 163
FEET = (1090, 1420); MIDDLE = 1202.5; FOOT = 120; LEVER = 80; BOLTS = 90      # foot's middle along y, its side, bolts to its far edge, bolts apart
RIB = dict(t=8, high=40, n=2); W_FOOT = RIB["n"] * RIB["t"] * RIB["high"] ** 2 / 6      # ribs beside the ring from the bar to the far edge
W_TUBE = (60 * 20**3 - 54 * 14**3) / 12 / 10; T_TUBE = 2 * 57 * 17 * 3
W_ANGLE = 5 * 30**2 / 6      # corner angle 50 x 30 x 5; only its 30 wide leg along the packet counted, on edge
A_TUBE = 60 * 20 - 54 * 14; A_ANGLE = 375; RHO = {"aluminium": 2.7e-6, "steel": 7.85e-6}


def bar(b):
    f, s = load(b["way"]), load("sideways"); arm = max(FEET[1] - MIDDLE, MIDDLE - FEET[0]); far = max(FEET[1] - b["ends"][0], b["ends"][1] - FEET[0])
    bend, twist = f / 2 * far / W_TUBE, f * (b["z"] - 30) / T_TUBE; tube = (bend**2 + 3 * twist**2) ** .5      # one end's half, carried to the foot at the other side
    foot = f * b["z"] / W_FOOT; corner = f * (b["z"] - 60) / W_ANGLE; pull = f * b["z"] / LEVER; tip = s * b["z"] / (FEET[1] - FEET[0])
    kg = A_TUBE * (b["ends"][1] - b["ends"][0]) * RHO["aluminium"] + 2 * A_ANGLE * b["high"] * RHO[b["corner"]] + 2 * (FOOT**2 * 8 + RIB["n"] * RIB["t"] * RIB["high"] * 95) * RHO["aluminium"]
    return dict(load=f, tube=tube, foot=foot, corner=corner, factor=min(YIELD["aluminium"] / tube, YIELD["aluminium"] / foot, YIELD[b["corner"]] / corner), pull_one_foot=pull, tip_sideways=tip, bolt_shear=f * arm / BOLTS + f / 2, kg=kg)


def weight(): return dict(bars=bar(FRONT)["kg"] + bar(REAR)["kg"], bolts=.4, blocks=.5)


if __name__ == "__main__":
    for n, b in (("front", FRONT), ("rear", REAR)): print(n, {k: round(v, 2) for k, v in bar(b).items()})
    w = weight(); print({k: round(v, 2) for k, v in w.items()}, "sum", round(sum(w.values()), 1), "kg")
