# SPDX-License-Identifier: GPL-3.0-or-later
"""The truck bed once the entry steps stay on the house (DEC-097): front flight, arms, rails, stand, boards and holders are gone; the things of the two aisle crates, the chairs, the table and both stools ride here. A trial on top of front_steps.py, which it leaves as it is.
  python sim/loading/turning_steps.py
Boxes only, CALCULATED from ASSUMED sizes."""
import front_steps as F
import loading as L

OUT = [k for k in F.NEW if k not in ("closed box B, lower, with 8 L of water", "strap gear, lower", "rest of the strap gear, where box C stood", "table, folded, on edge")]
F.NEW = {k: v for k, v in F.NEW.items() if k not in OUT} | {
    "flat closed box H, sport things, screen in padding, steel box": ([-1310, -845, 235], [785, 900, 135], 25.5),      # sport 15, screen 3, steel box 1.5, the box itself 6 (ASSUMED); about 82 L inside for 75 of sport things and the screen; stays packed in the truck
    "two outside chairs, folded, beside box H": ([-1310, 60, 235], [700, 545, 150], 6),      # beside it, on box B and the strap gear; folded size ASSUMED
    "stool 1, flat, in its slot on box H": ([-1240, -835, 370], [711, 318, 51], 4),
    "stool 2, flat, in its slot on the chairs": ([-1310, 100, 385], [711, 318, 51], 4),
}
F.RACK = {}
LAPTOPS = ("two laptops, cables, camera, in a padded bag on the cab's floor behind the passenger's seat, under a soft bag", 5)      # kg; 8 with the screen (interior/storage/storage.yaml), split ASSUMED. Never in the bed: frost, wet and shaking


def study():
    """Boxes that overlap or stand too high, the cab's rack in kg, and what the load adds to the truck's rear axle, lb, by place and all of it, with its kg."""
    k, kg = LAPTOPS; L.P["truck_items"][k] = dict(kg=kg, place="cab")
    try: r = F.study(); return dict(faults=r["faults"], spare_mm=r["spare_mm"], rack_kg=r["rack_kg"], axle=F.axle())
    finally: del L.P["truck_items"][k]


if __name__ == "__main__":
    r = study(); print("faults:", r["faults"] or "none"); [print(f"  {k}: {v} mm to spare under the neck") for k, v in r["spare_mm"].items()]; print(f"cab's rack {r['rack_kg']:.1f} of {F.RACK_LIMIT} kg; rear axle, lb, by place {r['axle'][0]}, all of it {r['axle'][1]}; load {r['axle'][2]:.1f} kg")
