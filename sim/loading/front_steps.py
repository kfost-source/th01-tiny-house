# SPDX-License-Identifier: GPL-3.0-or-later
"""The truck bed with the front steps in it: where they, their arms, both landing rails, the table and two flat stools go, and what shrinks for them. A trial on top of plan.yaml, which it leaves as it is (DEC-084).
  python sim/loading/front_steps.py
Boxes only, CALCULATED from ASSUMED sizes; the stools' 711 x 318 x 51 is SOURCED from a shop page."""
import math
import loading as L

GONE = ("table, folded, on the wheel", "closed box A, on the table", "closed box B, with 8 L of water", "closed box C, the two seats", "strap gear, battery driver")
NEW = {      # [x0, y0, z0], [dx, dy, dz], kg
    "front steps, folded, on the spare wheel": ([-1310, -845, 235], [685, 1344, 188], 40.5),      # whole flight 54.6 (sim/door-steps/results.txt) less handrail posts and tube 9.7 and foot panels 4.4, which have their own rows
    "closed box B, lower, with 8 L of water": ([-1310, -55, 0], [850, 315, 232], 34),      # 9 box, 8 water, 17 belongings
    "strap gear, lower": ([-1310, 265, 0], [850, 340, 232], 27),      # 43 split by room, ASSUMED
    "rest of the strap gear, where box C stood": ([640, -840, 0], [500, 480, 235], 16),
    "two front arms": ([-622, -90, 236], [162, 700, 200], 23.9),
    "table, folded, on edge": ([-522, -590, 0], [66, 500, 400], 6),
    "four foot panels of both flights, on the wheel box": ([290, -845, 230], [300, 171, 240], 8.8),
    "beam with socket, front door, on edge": ([-597, -709, 235], [880, 50, 160], 3.8),
    "landing rail with post, front door, on the arms": ([-557, -189, 436], [90, 1010, 45], 2.5),
    "winch and wheels of the stand, in a bag": ([-442, 351, 0], [120, 171, 300], 6),
    "ground boards of both flights, four lanes, on the front steps": ([-1025, -599, 423], [400, 1200, 30], 9.8),
    "four spacer bars of the ground boards, on the front steps": ([-1200, -600, 423], [160, 800, 4], 1.4),
    "plate holder of the rear door, on edge": ([490, 311, 0], [50, 272, 365], 5.35),
    "plate holder of the rear door, on box E": ([-472, -669, 400], [272, 365, 50], 5.35),
    "stool, flat, on box D": ([330, -629, 410], [711, 318, 51], 4),
}
RACK = {"handrail posts and tube, front flight": 9.7, "landing rail with post, rear door": 2.5, "stand for the flights, in pieces, without winch and wheels": 12.0}      # kg, on the cab's rack beside ladders and tripod tubes: nothing lies on the steps
RACK_LIMIT = 75      # kg, 165 lb, sim/loading/plan.yaml
PADS = "four pads, on edge"      # stays in its old place beside the curb, open to the sky: needed first on arrival

FIRST = ("spare wheel of the house and its carrier", "closed box B, lower, with 8 L of water", "strap gear, lower", "rest of the strap gear, where box C stood", "closed box D, on box C", "ground panel anchors, on the wheel box", "four foot panels of both flights, on the wheel box")      # in before the flight; everything else after it, the four pads at the curb too


def boxes():
    b = {k: v for k, v in L.boxes().items() if k not in GONE}; b |= {k: [[a, a + s] for a, s in zip(p, d)] for k, (p, d, _) in NEW.items()}
    return b


def study():
    b = boxes(); return dict(faults=L.truck_faults(b), spare_mm={k: round(L.limit(b[k]) - b[k][2][1]) for k in [*NEW, PADS]}, rack_kg=sum(v["kg"] for v in L.P["truck_items"].values() if v.get("place") == "roof") + sum(RACK.values()))


def way_in():
    """The flight slides in level at z 235, lengthwise in the bed's middle, and is turned on the deck of wheel, box B and strap gear. What stands in its way of the things that are in before it."""
    b = boxes(); l, w = NEW["front steps, folded, on the spare wheel"][0 + 1][1], NEW["front steps, folded, on the spare wheel"][1][0]; lane = [[-1310, 1175], [-w / 2, w / 2], [236, 423]]; r = math.hypot(l, w) / 2; mx, my = -550, 45; hit = []
    for k in FIRST:
        (x0, x1), (y0, y1), (z0, z1) = b[k]; near = math.hypot(max(x0 - mx, 0, mx - x1), max(y0 - my, 0, my - y1))
        if z1 > 236 and (L.meet(b[k], lane) or near < r): hit.append(k)
    return hit


def axle():
    """What the load adds to the empty rear axle, lb: each thing in its place; everything counted in full on it (the buying rule, 4,100)."""
    keep, T = dict(L.P["truck_items"]), L.P["truck_items"]
    try:
        for k in GONE: del T[k]
        T.update({k: dict(at=p, size=d, kg=m) for k, (p, d, m) in NEW.items()} | {k: dict(kg=m, place="roof") for k, m in RACK.items()}); x = L.axle(); return round(x["placed"]), round(x["full"]), sum(v["kg"] for v in T.values())
    finally: T.clear(); T.update(keep)


if __name__ == "__main__":
    r = study(); print("faults:", r["faults"] or "none", "| in the flight's way in:", way_in() or "none"); [print(f"  {k}: {v} mm to spare under the neck") for k, v in r["spare_mm"].items()]; print(f"cab's rack {r['rack_kg']:.1f} of {RACK_LIMIT} kg; rear axle, lb, by place and all of it: {axle()}")
