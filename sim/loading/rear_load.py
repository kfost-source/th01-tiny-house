# SPDX-License-Identifier: GPL-3.0-or-later
"""Belongings that stay in the house on the road: which can ride farther to the rear, so that less weight rests on the truck's hitch (DEC-097). CALCULATED from ASSUMED weights and litres of interior/storage/storage.yaml.
  python sim/loading/rear_load.py"""
from pathlib import Path
import yaml
S = yaml.safe_load((Path(__file__).resolve().parents[2] / "interior/storage/storage.yaml").read_text(encoding="utf-8"))
X = {"stairs": 500, "linen cabinet": 997, "entrance cupboard": 1388, "pots pull-out": 2416, "food drawers": 2416, "fridge": 3616, "hob block": 4065, "kitchen": 4456}      # middle of each place, from the front wall inside, interior/short/plan.py
KITCHEN = {"hob block": 67, "kitchen": 64}; KITCHEN_KG = 55; PULL_OUT = (100, 12); AXLES = 5610 - 2437      # litres; kg on the road; litres and kg of the pull-out; middle of the axles from the front wall
TRUCK = ("sport, walking, hobby", "two folding chairs for outside", "two laptops, screen, cables, camera", "lidded steel box for the laptops")      # DEC-097
MOVE = {"books": ("entrance cupboard", "kitchen"), "vacuum cleaner, mop, bottles": ("entrance cupboard", "kitchen"), "papers, passports, in a lockable box": ("stairs", "kitchen"),
        "kitchen paper and reserve": ("hob block", "food drawers"), "pots, pans, lids": ("entrance cupboard", "pots pull-out"), "kettle, pressure cooker, blender": ("hob block", "pots pull-out")}


WATER = (20, 1.6, 2200, 4430)      # WITHDRAWN 2026-12-29: this water rides in the truck (SAF-43) and is counted there, so only the 11 kg of the belongings hold. Was: drinking water for the road, two canisters of 10 L: litres, kg of both canisters, from, to: rear corner on the sun side, x 4,230 to 4,630, y 240 to 540, up to z 300


def things(): return {n: v for g in S["things"].values() for n, v in g.items() if n not in TRUCK and not str(v[3]).startswith("truck") and v[3] != "none"}


def study():
    t = things(); at = {}
    for n, (l, kg, _, road, *m) in t.items(): at[n] = [(m or [l])[0], kg, "hob block" if road == "kitchen" else "entrance cupboard" if "crates" in road else road]
    before = {n: v[2] for n, v in at.items()}; off = {}
    for n, (a, b) in MOVE.items(): assert at[n][2] == a, (n, at[n][2]); at[n][2] = b; off[n] = at[n][1] * (X[b] - X[a]) / 5610
    rear = [v for v in at.values() if v[2] in KITCHEN]; pull = [v for v in at.values() if v[2] == "pots pull-out"]
    return dict(off=off, belongings=sum(off.values()), water=(WATER[0] + WATER[1]) * (WATER[3] - WATER[2]) / 5610, together=sum(off.values()) + (WATER[0] + WATER[1]) * (WATER[3] - WATER[2]) / 5610, moved_kg=sum(at[n][1] for n in MOVE) + WATER[0] + WATER[1], house_kg=sum(v[1] for v in at.values()), middle_before=sum(at[n][1] * X.get(p, 1388) for n, p in before.items()) / sum(v[1] for v in at.values()), middle_after=sum(v[1] * X[v[2]] for v in at.values()) / sum(v[1] for v in at.values()),
                kitchen=(sum(v[0] for v in rear), sum(KITCHEN.values()), sum(v[1] for v in rear), KITCHEN_KG), pull_out=(sum(v[0] for v in pull), PULL_OUT[0], sum(v[1] for v in pull), PULL_OUT[1]))


if __name__ == "__main__":
    for k, v in study().items(): print(k, {n: round(q, 1) for n, q in v.items()} if isinstance(v, dict) else v if isinstance(v, tuple) else round(v, 1))
