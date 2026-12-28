# SPDX-License-Identifier: GPL-3.0-or-later
"""The truck bed with the front steps in it: where they, their arms, both landing rails, the table and two flat stools go, and what shrinks for them. A trial on top of plan.yaml, which it leaves as it is (DEC-084).
  python sim/loading/front_steps.py
Boxes only, CALCULATED from ASSUMED sizes; the stools' 711 x 318 x 51 is SOURCED from a shop page."""
import loading as L

GONE = ("table, folded, on the wheel", "closed box A, on the table", "closed box B, with 8 L of water", "closed box C, the two seats", "strap gear, battery driver")
NEW = {      # [x0, y0, z0], [dx, dy, dz], kg
    "front steps, folded, on the spare wheel": ([-1310, -845, 235], [685, 1344, 188], 54.6),
    "closed box B, lower, with 8 L of water": ([-1310, -55, 0], [850, 315, 232], 34),      # 9 box, 8 water, 17 belongings
    "strap gear, lower": ([-1310, 265, 0], [850, 340, 232], 27),      # 43 split by room, ASSUMED
    "rest of the strap gear, where box C stood": ([640, -840, 0], [500, 480, 235], 16),
    "two front arms": ([-622, -90, 236], [162, 700, 200], 23.9),
    "table, folded, on edge": ([-522, -590, 0], [66, 500, 400], 6),
}
RACK = {"landing rail with post, front door": 2.5, "beam with socket, front door": 3.8, "landing rail with post, rear door": 2.5, "stool 1, flat": 4, "stool 2, flat": 4}      # kg, on the cab's rack beside ladders and tripod tubes: nothing lies on the steps
RACK_LIMIT = 75      # kg, 165 lb, sim/loading/plan.yaml
PADS = "four pads, on edge"      # stays in its old place beside the curb, open to the sky: needed first on arrival


def boxes():
    b = {k: v for k, v in L.boxes().items() if k not in GONE}; b |= {k: [[a, a + s] for a, s in zip(p, d)] for k, (p, d, _) in NEW.items()}
    return b


def study():
    b = boxes(); return dict(faults=L.truck_faults(b), spare_mm={k: round(L.limit(b[k]) - b[k][2][1]) for k in [*NEW, PADS]}, rack_kg=sum(v["kg"] for v in L.P["truck_items"].values() if v.get("place") == "roof") + sum(RACK.values()))


if __name__ == "__main__":
    r = study(); print("faults:", r["faults"] or "none"); [print(f"  {k}: {v} mm to spare under the neck") for k, v in r["spare_mm"].items()]; print(f"cab's rack {r['rack_kg']:.1f} of {RACK_LIMIT} kg")
