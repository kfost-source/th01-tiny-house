# SPDX-License-Identifier: GPL-3.0-or-later
"""Stops that keep the folded rear steps from sliding in the aisle on the road (SAF-08, DEC-084). By hand, CALCULATED from ASSUMED sizes; the way of counting from reports/gate-3/shell-open-points.md, section 4.
One bar across the aisle at each end of the packet: tube 60 x 20 x 3 on edge, two feet round the load rings, two corner angles that hold the packet's corners. mm, N, kg. Every sum is made with ONE foot doing all of it.
  python sim/loading/step_stops.py"""
import math
BARE = 43      # kg, what the flight weighs without posts, rail and foot panels, with its blocks (sim/door-steps/handling.py)
PACKET = 60                      # kg; without posts, rail and foot panels it is 42 (handling.py), 60 is kept
CRATES = 50                      # kg behind it: two crates 24.5, chairs 6, beam 3.5, tub and cans 2, stool 4, the rear flight's posts and tube 9.7. Shell counted 66.5, with plate holders and landing rail, which now ride in the truck, and a loose plate that is part of the flight
G = {"forward": .8, "rearward": .5, "sideways": .5}; load = lambda way, kg=PACKET: kg * 9.81 * G[way] * 1.5
YIELD = {"aluminium": 110, "steel": 235}      # aluminium beside its welds
FRONT = dict(way="forward", z=84, corner="aluminium", ends=(894, 1511), high=95)      # landing plate's inner edge
REAR = dict(way="rearward", z=138, corner="steel", ends=(864, 1541), high=165)        # links' ends, z 113 to 163
CRATE_FRONT = dict(way="forward", z=60, corner="aluminium", ends=(895, 1505), high=95, kg=CRATES, on_rear_feet=True)      # second bar on the packet's rear feet, x 3,925 to 3,945
CRATE_REAR = dict(way="rearward", z=60, corner="aluminium", ends=(895, 1505), high=95, kg=CRATES)      # x 4,607 to 4,627, behind the rings at 4,575, with two noses of the same tube, 66 long, that reach past the rings to the crates
UPPER = 19.2      # kg of it on top of the crates
HEAP = dict(high=301, long=594, half=271)      # middle of the crates' heap over the floor; its foot; the shorter way from its middle to the foot's side, posts taken 29 off
STRAP = 2200                     # N, working load to buy, on the strap's own label: 25 mm webbing, cam buckle pulled by hand
TIGHT = 600                      # N, tightened at most; shell allows 700, 600 leaves the loops something
FEET = (1090, 1420); MIDDLE = 1202.5; FOOT = 120; LEVER = 80; BOLTS = 90      # foot's middle along y, its side, bolts to its far edge, bolts apart
RIB = dict(t=8, high=40, n=2); W_FOOT = RIB["n"] * RIB["t"] * RIB["high"] ** 2 / 6      # ribs beside the ring from the bar to the far edge
W_TUBE = (60 * 20**3 - 54 * 14**3) / 12 / 10; T_TUBE = 2 * 57 * 17 * 3
W_ANGLE = 5 * 30**2 / 6      # corner angle 50 x 30 x 5; only its 30 wide leg along the packet counted, on edge
A_TUBE = 60 * 20 - 54 * 14; A_ANGLE = 375; RHO = {"aluminium": 2.7e-6, "steel": 7.85e-6}


def bar(b):
    f, s = load(b["way"], b.get("kg", PACKET)), load("sideways", b.get("kg", PACKET)); arm = max(FEET[1] - MIDDLE, MIDDLE - FEET[0]); far = max(FEET[1] - b["ends"][0], b["ends"][1] - FEET[0])
    bend, twist = f / 2 * far / W_TUBE, f * (b["z"] - 30) / T_TUBE; tube = (bend**2 + 3 * twist**2) ** .5      # one end's half, carried to the foot at the other side
    foot = f * b["z"] / W_FOOT; corner = f * (b["z"] - 60) / W_ANGLE or 1e-9; pull = f * b["z"] / LEVER; tip = s * b["z"] / (FEET[1] - FEET[0])
    feet = 0 if b.get("on_rear_feet") else 2
    kg = A_TUBE * (b["ends"][1] - b["ends"][0]) * RHO["aluminium"] + 2 * A_ANGLE * b["high"] * RHO[b["corner"]] + feet * (FOOT**2 * 8 + RIB["n"] * RIB["t"] * RIB["high"] * 95) * RHO["aluminium"]
    return dict(load=f, tube=tube, foot=foot, corner=corner, factor=min(YIELD["aluminium"] / tube, YIELD["aluminium"] / foot, YIELD[b["corner"]] / corner), pull_one_foot=pull, tip_sideways=tip, bolt_shear=f * arm / BOLTS + f / 2, kg=kg)


def straps(kg):
    """Two straps lengthwise, laid crosswise so that each passes near the middle, and a third straight along y 1,090. Counted as if only ONE were left, with two legs against 3 g up, 1.5 on it. N a leg. With one of three lost nothing lifts (shell 4e)."""
    return kg * 9.81 * 3 * 1.5 / 2


def heap():
    """Turning left after the crates' own weight, N mm; the straps take it with a lever of about 500."""
    w = CRATES * 9.81; return dict(forward=max(0, load("forward", CRATES) * HEAP["high"] - w * HEAP["long"] / 2), sideways=max(0, load("sideways", CRATES) * HEAP["high"] - w * HEAP["half"]))


def loops():
    """Two loops from the front rings round the rear end of what lies on the crates, two from the rear rings round its front end, one of each pair lost. N in the other; ends 771 and 930 away from the ring, 560 high."""
    return dict(rearward=load("rearward", UPPER) * math.hypot(771, 560) / 771, forward=load("forward", UPPER) * math.hypot(930, 560) / 930)


def ring():
    """Most pull on one ring plate at x 3,884, N: up case with a leg of each load, or a push with the stop's pull and the straps against tipping; both with two straps tightened. Allowed 4,050 (shell)."""
    return 2 * TIGHT + max(straps(BARE) + straps(CRATES), bar(REAR)["pull_one_foot"] + heap()["forward"] / 500 + loops()["rearward"] * 560 / 960)


def landing(lift, soft=.024):
    """Only if a whole ring plate is lost, or without the third strap: the crates' side has risen by `lift` mm (shell 4d: 26, up to 49) and falls back flat onto its foam mat. Energy, N mm: weight times half the lift, and 1.5 times that again for the other strap, stretched by 3 g, pulling down (upper bound). soft: N/mm2 the mat presses back for each mm, 0.12 at half of its 10 mm, ASSUMED. Returns J, the edge's crush in mm, N on the floor, N/mm2 at the edge."""
    area = HEAP["long"] * 2 * HEAP["half"]; e = CRATES * 9.81 * lift / 2 * 2.5; crush = (6 * e / soft / area) ** .5; return e / 1000, crush, soft * crush * area / 2, soft * crush


def weight(): return dict(bars=bar(FRONT)["kg"] + bar(REAR)["kg"], crates_bars=bar(CRATE_FRONT)["kg"] + bar(CRATE_REAR)["kg"], bolts=.6, noses=.2, blocks=.7, four_straps=2.4, four_loops=1.6, third_straps=1.2, second_belt=.3, mat=.2)


if __name__ == "__main__":
    for n, b in (("front", FRONT), ("rear", REAR), ("crates, front", CRATE_FRONT), ("crates, rear", CRATE_REAR)): print(n, {k: round(v, 2) for k, v in bar(b).items()})
    w = weight(); print({k: round(v, 2) for k, v in w.items()}, "sum", round(sum(w.values()), 1), "kg")
    print("a strap's leg, N, of", STRAP, {"steps": round(straps(BARE)), "crates": round(straps(CRATES))}, {k: round(v) for k, v in heap().items()}, "loops", {k: round(v) for k, v in loops().items()}, "ring", round(ring()), "landing", [[round(v, 2) for v in landing(h)] for h in (26, 49)])
