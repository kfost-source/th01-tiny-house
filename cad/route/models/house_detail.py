# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""The whole house of a plan with the detailed groups in place of their blocks: a check for clashes, not the released house.
TH01_PLAN=<plan file> python cad/route/build.py house_detail

Weight and road limits are not judged here, because the groups leave out small parts; that stays with build.py house and compare.py.
"""
import os
import yaml
from spec import Model
from build123d import Location
from models import dosing_hold, floor_battery, garden, house, ladder_parts, openings, trailer
TAKES = ("root trays, vines above", "stacked shelves", "low shelves", "garden glass front")
BATTERY = ("floor battery, front half", "floor battery, rear half")      # older places; DEC-055 counts


def model(p):
    f = os.environ.get("TH01_PLAN")
    if not f: raise SystemExit("name the plan file in TH01_PLAN")
    plan = yaml.safe_load(open(f, encoding="utf-8")); known = [b["name"] for b in plan["blocks"]]
    if set(TAKES) - set(known): raise SystemExit(f"the plan has no block {sorted(set(TAKES) - set(known))}")
    plan["blocks"] = [b for b in plan["blocks"] if b["name"] not in TAKES + BATTERY]
    for q in plan["blocks"]:
        if "inside" in q: q["inside"] = [i for i in q["inside"] if i not in TAKES + BATTERY]
    b = house.assemble(p, plan); names = list(openings.D["openings"])
    keep = [q for q in b.parts if not any(f"({n})" in q.description for n in names) or q.description.startswith("Strip closing the wall's edge")]
    more = openings.model(p).parts + ladder_parts.model(p).parts + garden.model(p).parts + dosing_hold.model(p).parts; under = floor_battery.model(p).parts; frame = trailer.model(p).parts; cuts = [house.bounds(q.shape.moved(a)) for q in more if "Wall plate" in q.description for a in q.at]
    for q in keep:                                   # recess for the ladder plates in the wall
        if q.description.startswith(("Sun-side", "Far-side")): q.shape = house.minus(q.shape, cuts)
    for q in more:
        q.at = [None if a is None else b.home * a for a in q.at]; q.states = {k: [None if a is None else b.home * a for a in v] for k, v in q.states.items()}
    road = b.home * Location((0, 0, -plan["body"]["floor_above_road"]))
    for q in under: q.at = [road * a for a in q.at]
    print("\n".join(f"note: {n}" for n in b.notes)); return Model(os.environ.get("TH01_NAME") or "house_detail", keep + more + under + frame, ("travel", "home"), getattr(b, "rules", []))
