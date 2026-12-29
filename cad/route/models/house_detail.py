# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""The whole house of a plan with the detailed groups in place of their blocks: a check for clashes, not the released house.
TH01_PLAN=<plan file> python cad/route/build.py house_detail      on the road; with TH01_HOME=1 set up at home, with the steps that ride in the truck

Weight and road limits are not judged here, because the groups leave out small parts; that stays with build.py house and compare.py.
"""
import math, os
import yaml
from spec import HERE, Model, corner
from build123d import GeomType, Location
from models import air_ducts, aisle, bath, bed, ceiling_water, door_steps, dosing_hold, dosing_machine, electric_places, fastenings, feed_tank, fixtures, floor_battery, garden, garden_fittings, garden_pipes, hardware, house, kitchen, ladder_parts, living, openings, outdoor_units, outside, power_bay, shell_points, stairs, trailer, undercarriage, waterways
TAKES = ("root trays, vines above", "stacked shelves", "low shelves", "garden glass front", "dosing machine", "machine mount bars", "rear guard bar", "garden tanks", "garden tanks 2", "can for rejected batches")
LIBRARY = (kitchen, garden_fittings, living, bed, bath, stairs, fixtures, outside, outdoor_units, door_steps, ceiling_water, hardware, undercarriage, waterways, feed_tank, aisle, fastenings, air_ducts)      # realistic groups; TH01_PLAIN=1 leaves their blocks as they are
LESS = ("TH01-GRW-LED-3301-A", "TH01-GRW-SUN-3411-A", "TH01-GRW-SUN-3412-A")      # the rack's outline of the lamps, which garden_fittings draws, and its two plain pipes, which garden_pipes draws
LESS += ("TH01-WAT-FRS-3661-A",)      # the small dish in the water bay: one tray under all parts takes its place
LESS += outside.LESS      # outlines of the wheels and of the garden window's frame


def changed(plan):
    """The plan with house_changes.yaml on top."""
    C = yaml.safe_load((HERE / "house_changes.yaml").read_text(encoding="utf-8")); keep = lambda q: {k: v for k, v in q.items() if k != "why"}
    for part in ("blocks", "openings"):
        by = {q["name"]: q for q in plan[part]}
        for n, q in C[part].items():
            if n not in by: raise SystemExit(f"house_changes.yaml: the plan has no {n}")
            by[n].update(keep(q))
    if lost := set(C.get("closed") or ()) - {q["name"] for q in plan["openings"]}: raise SystemExit(f"house_changes.yaml: the plan has no opening {sorted(lost)}")
    plan["openings"] = [q for q in plan["openings"] if q["name"] not in (C.get("closed") or ())]
    if lost := set(C.get("gone") or ()) - {q["name"] for q in plan["blocks"]}: raise SystemExit(f"house_changes.yaml: the plan has no {sorted(lost)}")
    plan["blocks"] = [q for q in plan["blocks"] if q["name"] not in (C.get("gone") or ())]
    if again := {q["name"] for q in plan["blocks"]} & {q["name"] for q in C["new"]}: raise SystemExit(f"house_changes.yaml: the plan has {sorted(again)} now")
    if again := {q["name"] for q in plan["openings"]} & {q["name"] for q in C.get("holes") or ()}: raise SystemExit(f"house_changes.yaml: the plan has {sorted(again)} now")
    plan["openings"] += [keep(q) for q in C.get("holes") or ()]
    if C.get("deck"): plan["body"]["deck"]["layers"] = keep(C["deck"])
    plan["blocks"] += [keep(q) for q in C["new"]]; return plan


def taken(plan):
    """Names of the plan's blocks that a group replaces: the garden, the battery, and with the library every block its groups name."""
    more = () if os.environ.get("TH01_PLAIN") else tuple(n for g in LIBRARY for n in g.D["blocks"])
    return set(TAKES) | set(more) | {b["name"] for b in plan["blocks"] if b["name"].startswith(("floor battery", "garden top", "garden rear end", "garden rail")) or (more and b["name"].startswith("cushions, lamps"))}      # garden_front and bed draw these


def model(p):
    f = os.environ.get("TH01_PLAN")
    if not f: raise SystemExit("name the plan file in TH01_PLAN")
    plan = changed(yaml.safe_load(open(f, encoding="utf-8"))); known = [b["name"] for b in plan["blocks"]]
    if set(TAKES) - set(known): raise SystemExit(f"the plan has no block {sorted(set(TAKES) - set(known))}")
    gone = taken(plan)
    bay_kg = next(b for b in plan["blocks"] if b["name"] == "power bay")["kg"]["power_wiring"]      # the kitchen group draws the housing, power_bay what stands in it with this weight
    if "control cabinet" in gone:                    # the same: its electronics stay as a block inside, with the weight the drawn housing does not have
        q = next(b for b in plan["blocks"] if b["name"] == "control cabinet"); v = q["boxes"][0]; own = sum((k.mass if k.mass is not None else k.shape.volume * 1e-9 * p["materials"][k.material]["density"]["value"]) * len(k.at) for k in fixtures.model(p).parts if "AUT-CTL" in k.number)
        plan["blocks"].append({**q, "name": "control cabinet, electronics", "number": q["number"].replace("CTL-2001", "CTL-2101"), "kg": {k: round(w - own, 1) for k, w in q["kg"].items()}, "boxes": [[v[0] + 60, v[1] - 60, v[2] + 4, v[3] - 60, v[4] + 60, v[5] - 60]]})
    plan["blocks"] = [b for b in plan["blocks"] if b["name"] not in gone]
    for q in plan["blocks"]:
        if "inside" in q: q["inside"] = [i for i in q["inside"] if i not in gone]
    b = house.assemble(p, plan); names = list(openings.D["openings"])
    keep = [q for q in b.parts if not any(f"({n})" in q.description for n in names) or q.description.startswith("Strip closing the wall's edge")]
    more = openings.model(p).parts + ladder_parts.model(p).parts + garden.model(p).parts + (held := dosing_hold.model(p).parts); states = ("travel", "home"); machine = dosing_machine.model(p).parts; up = Location((0, 0, dosing_hold.D["raised"]))
    for q in machine: q.states = {**q.states, "home": list(q.at)}; q.at = [up * a for a in q.at]      # on the road the holder's ramps lift it off its wheels
    more += machine + garden_pipes.model(p).parts
    if not os.environ.get("TH01_PLAIN"): more = [q for q in more if q.number not in LESS] + [q for g in LIBRARY for q in g.model(p).parts if q.number not in LESS] + power_bay.model(p, bay_kg).parts
    for q in more:                                   # the rear steps' posts and rail ride on the crates now (models/aisle.py), no longer in the packet
        if q.number[5:14] == "INT-STP-4" and 4373 <= int(q.number[13:17]) <= 4379: q.states = {**q.states, "home": q.states.get("home", list(q.at))}; q.at = [None] * len(q.at)
    lead = [q.shape.moved(q.at[0] or q.states["home"][0]) for q in more if q.number[5:12] in ("GRW-DOS", "WAT-FRS") and q.number[13:15] == "35"]
    for q in keep:                                   # side wall 1 is a plain block: what goes through it takes its room
        if q.description.startswith("side wall 1"): q.shape = max(house.minus(q.shape, lead).solids(), key=lambda v: v.volume)      # without the cores of the hollow pipes
    if not os.environ.get("TH01_PLAIN"):             # the shelf over the bath and the block of the water treatment give room to the new pipes
        own = [q.shape.moved(a) for q in more for a in q.at if a is not None and q.number[5:14] in ("WAT-FRS-3", "CLI-HPM-3") and q.number[13:15] == "36"]
        for q in keep:
            if (n := q.description) in ("shelf over the bath", "water treatment"): q.shape = max(house.minus(q.shape, ceiling_water.shelf_cuts() if n.startswith("shelf") else own).solids(), key=lambda s: s.volume)
        for q in keep:                               # the heater's wool box leaves its corner to both frost drains
            if q.description == "water heater": q.shape = house.minus(q.shape, [waterways.heater_corner()])
        vent = [q.shape.moved(a) for q in more if q.number.endswith(("WST-4306-A", "WST-4310-A")) for a in q.at]
        for q in keep:                               # the shelf over the bath lets the front tank's vent pass
            if q.description == "shelf over the bath": q.shape = max(house.minus(q.shape, [*vent, waterways.shelf_way()]).solids(), key=lambda s: s.volume)
        for q in keep:                               # and is a board that carries the ducts
            if q.description == "shelf over the bath": q.shape = air_ducts.shelf(q.shape)
        strip = [q.shape for q in more if q.number.endswith("WLL-4307-A")]
        for q in keep:                               # two plain blocks give 2 mm to the glass-fibre strip beside the air intake
            if q.description in ("bed door", "flat duct over the stairs"): q.shape = max(house.minus(q.shape, strip).solids(), key=lambda s: s.volume)
        feed_tank.around_feet(keep, more)            # the sheet under the garden, cut out round what stands on the floor
        for q in more:                               # the shower's two sheets open inside the box of the front corner's frost valves
            if b_ := ceiling_water.sheet_cuts().get(q.number[9:17]): o = tuple(q.at[0].position); q.shape = house.minus(q.shape, [[v - o[i // 2] for i, v in enumerate(b_)]])
        places_ = electric_places.model(p).parts; electric_places.work(keep, places_); more += places_ + shell_points.work(p, keep, more)
        dosing_hold.work(keep, held)      # room for its plates, bushes and screws in wall and floor
        for q in keep + more:                        # rings and their plates under the floor's top skin
            if q.number[5:12] == "SHL-FLR" and any(w in q.description for w in ("firm top foam", "top skin", "Floor foam", "Strip of PVC foam")) and q.shape.bounding_box().max.X > 2400: q.shape = max(house.minus(q.shape, aisle.floor_room()).solids(), key=lambda v: v.volume)
        for q in list(more):
            if q.number.endswith("SOL-4005-A"): more += shell_points.split_strip(q, p)
        b.rules = [r for r in getattr(b, "rules", []) if not (r[0].endswith(("HPM-2004-A", "HPM-2005-A")) and r[1].endswith("STR-2002-A"))]      # the shelf now has an opening round the air exchanger and the preheater
    under = floor_battery.model(p).parts; frame = trailer.model(p).parts; cuts = [house.bounds(q.shape.moved(a)) for q in more if "Wall plate" in q.description for a in q.at]
    for q in keep:                                   # recess for the ladder plates in the wall
        if q.description.startswith(("Sun-side", "Far-side")): q.shape = house.minus(q.shape, cuts)
    k = ladder_parts.D["sunk"]; t = k["t"]; slot = [v for c in "xyz" for v in k["slot"][c]]; behind = [slot[0], slot[1] + t] + [slot[i] + (t if i % 2 else -t) for i in range(2, 6)]
    for q in keep + more:                            # slot in the bath wall for the sunk grab bar, and its box in the cupboard behind
        if q.description in ("Bath wall", "bath wall"): o = q.at[0].position if q in more else (0, 0, 0); q.shape = house.minus(q.shape, [[v - tuple(o)[i // 2] for i, v in enumerate([slot[0] - 1, k["wall_to_x"] + 1, *slot[2:]])]])
        if q.description == "entrance cupboard": q.shape = house.minus(q.shape, [behind])
    for q in more:
        q.at = [None if a is None else b.home * a for a in q.at]; q.states = {k: [None if a is None else b.home * a for a in v] for k, v in q.states.items() if k in states}
    if not os.environ.get("TH01_PLAIN"): frame = [q for q in frame if q.number not in LESS]
    road = b.home * Location((0, 0, -plan["body"]["floor_above_road"]))
    for q in under: q.at = [road * a for a in q.at]
    if os.environ.get("TH01_HOME"):                  # what stands only at home is in the files only when home is the drawn state
        for q in keep + more + under + frame: q.at, q.states = q.states.get("home", q.at), {"travel": q.at}
        states = states[::-1]
    for q in keep + more + under + frame:            # a corner that a later cut took away: its marker goes to the part's first real corner
        for k in {"corner", "point"} & set(q.points):
            v = q.points[k]; spots = [tuple(c) for c in q.shape.vertices()] + [tuple(e.arc_center) for e in q.shape.edges().filter_by(GeomType.CIRCLE)]
            if min(math.dist(tuple(v), c) for c in spots) > .0005: q.points = {**q.points, k: corner(q.shape)}; print(f"note: marker of {q.number} moved to a real corner")
    print("\n".join(f"note: {n}" for n in b.notes)); return Model(os.environ.get("TH01_NAME") or "house_detail", keep + more + under + frame, states, getattr(b, "rules", []))
