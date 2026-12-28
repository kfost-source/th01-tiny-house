# SPDX-License-Identifier: GPL-3.0-or-later
"""The truck bed with the front steps in it: where they, their arms, both landing rails, the table and two flat stools go, and what shrinks for them. A trial on top of plan.yaml, which it leaves as it is (DEC-084).
  python sim/loading/front_steps.py
Boxes only, CALCULATED from ASSUMED sizes; the stools' 711 x 318 x 51 is SOURCED from a shop page."""
import loading as L

GONE = ("table, folded, on the wheel", "closed box A, on the table", "closed box B, with 8 L of water", "closed box C, the two seats", "strap gear, battery driver")
NEW = {      # [x0, y0, z0], [dx, dy, dz], kg
    "front steps, folded, on the spare wheel": ([-1310, -845, 235], [685, 1344, 145], 54.6),
    "closed box B, lower, with 8 L of water": ([-1310, -55, 0], [850, 315, 232], 34),      # 9 box, 8 water, 17 belongings
    "strap gear, lower": ([-1310, 265, 0], [850, 340, 232], 27),      # 43 split by room, ASSUMED
    "rest of the strap gear, where box C stood": ([640, -840, 0], [500, 480, 235], 16),
    "two front arms": ([-622, -55, 232], [162, 700, 200], 23.9),
    "table, folded, on edge": ([-522, -560, 0], [66, 500, 400], 6),
    "stool 1, flat": ([-945, -845, 380], [318, 711, 51], 4),
    "stool 2, flat": ([-945, -134, 380], [318, 711, 51], 4),
    "landing rail with post, front door": ([-1310, -845, 380], [90, 1010, 45], 2.5),
    "beam with socket, front door": ([-1215, -845, 380], [160, 880, 50], 3.8),
    "landing rail with post, rear door": ([-1050, -845, 380], [90, 1010, 45], 2.5),      # its beam, 770 long, rides on the rear steps in the aisle
}
PADS = "four pads, on edge"      # now flat on the bag of blankets


def boxes():
    b = {k: v for k, v in L.boxes().items() if k not in GONE and k != PADS}; b |= {k: [[a, a + s] for a, s in zip(p, d)] for k, (p, d, _) in NEW.items()}
    b["four pads, flat on the blankets"] = [[580, 885], [400, 705], [350, 430]]; return b


def study():
    b = boxes(); return dict(faults=L.truck_faults(b), spare_mm={k: round(L.limit(b[k]) - b[k][2][1]) for k in [*NEW, "four pads, flat on the blankets"]})


if __name__ == "__main__":
    r = study(); print("faults:", r["faults"] or "none"); [print(f"  {k}: {v} mm to spare under the neck") for k, v in r["spare_mm"].items()]
