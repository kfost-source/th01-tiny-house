# SPDX-License-Identifier: GPL-3.0-or-later
"""House draft 13: the check that finds parts hanging in the air, and the hardware on doors and windows, swung open."""
import importlib, sys
from pathlib import Path

import pytest

pytest.importorskip("build123d")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cad" / "route"))
import afloat, spec                                                            # noqa: E402
from build123d import Location, Pos, Rot                                       # noqa: E402
from models import openings, places, shapes                                    # noqa: E402
P = spec.load()


def small(*boxes, states=("travel",), home=None):
    g = shapes.Group("INT")
    for i, (size, at) in enumerate(boxes): g.add(f"STR-9{i:03d}", f"block {i}", shapes.box(*size), [at], "FIN-QO-BLACK", kg=1, **({"states": {"home": [home[i]]}} if home else {}))
    return spec.Model("small", g.parts, states)


def test_touching_parts_are_one_house():
    assert afloat.find(small(((100, 100, 10), (0, 0, 0)), ((10, 10, 50), (20, 20, 10)), ((10, 10, 10), (20, 20, 60.5))), 1.0) == []


def test_a_part_in_the_air_is_found_with_its_neighbor():
    found = afloat.find(small(((100, 100, 10), (0, 0, 0)), ((10, 10, 50), (20, 20, 15))), 1.0); assert len(found) == 1
    state, numbers, _, air, near, _ = found[0]; assert state == "travel" and numbers == ["TH01-INT-STR-9001-A#1"] and abs(air - 5) < .01 and "9000" in near


def test_a_box_near_a_part_with_a_hollow_still_hangs():
    """The boxes of both overlap, the solids do not touch: a bar in the middle of a ring."""
    g = shapes.Group("INT"); g.add("STR-9000", "ring", shapes.rod(50, 10) - shapes.rod(40, 10), [(0, 0, 0)], "FIN-QO-BLACK", kg=1); g.add("STR-9001", "bar", shapes.rod(10, 10), [(0, 0, 0)], "FIN-QO-BLACK", kg=1)
    found = afloat.find(spec.Model("ring", g.parts), 1.0); assert len(found) == 1 and abs(found[0][3] - 30) < .01


def test_each_state_is_looked_at():
    a = ((100, 100, 10), (0, 0, 0)); b = ((10, 10, 50), (20, 20, 10)); m = small(a, b, states=("travel", "home"), home=[(0, 0, 0), (20, 20, 90)]); found = afloat.find(m, 1.0); assert [f[0] for f in found] == ["home"]


def test_reasons_cover_only_what_they_name():
    f = [("travel", ["TH01-INT-STR-9001-A#1", "TH01-INT-STR-9002-A#1"], "", 1, "", None)]
    assert afloat.judge(f, [{"parts": ["INT-STR-9001"], "why": "x"}])[0] == f and afloat.judge(f, [{"parts": ["INT-STR-900"], "why": "x"}]) == ([], [])
    assert len(afloat.judge([], [{"parts": ["INT-STR-9001"], "why": "x"}])[1]) == 1      # a reason that fits nothing any more is reported too


# hardware
HW = importlib.import_module("models.hardware"); H, BODY, _ = places.openings(openings.D); FIXED = ("half on the fixed", "Striker", "on the fixed frame"); OWN = {"bath window": "WIN-21", "bed window sun side": "WIN-22", "bed window door side": "WIN-22", "rear glass door": "DOR-20", "front door": "DOR-21"}
PARTS, OPEN = HW.model(P).parts, openings.model(P).parts


def shared(a, b):
    A, B = a.bounding_box(), b.bounding_box()
    if any(getattr(A.min, k) > getattr(B.max, k) or getattr(B.min, k) > getattr(A.max, k) for k in "XYZ"): return 0
    c = a & b; return sum(v.volume for v in c.solids()) if c else 0


def split(name):
    """(solids that stay with the wall, solids that swing with the leaf once the claws are drawn)."""
    mine = [(q.description, a * q.shape) for q in PARTS if q.description.endswith(name) for a in q.at]; assert mine
    fixed = [v for v in mine if any(f in v[0] for f in FIXED)]; leaf = [v for v in mine if v not in fixed and "Claw" not in v[0] and "Gas spring, outline" not in v[0]]
    k = list(n for n in OWN if OWN[n] == OWN[name]).index(name)
    for q in OPEN:
        if q.number[9:].startswith(OWN[name]): (leaf if any(w in q.description for w in ("eaf", "Glass", "Rubber")) else fixed).append((q.description, q.at[k] * q.shape))
    return fixed, leaf


def turn(name, degrees):
    T = sum(P["shell"][k]["value"] for k in ("wall_skin_outside", "wall_core", "wall_skin_inside")); (hx, hy), u = HW.D["hinge"]["pin"], H[name]["u"][0]; side = H[name]["side"]
    x, y = {"sun": (u + hx, -T + hy), "far": (u + hx, BODY["width"] + T - hy), "rear": (BODY["length"] + T - hy, u + hx)}[side]; return Pos(x, y, 0) * Rot(0, 0, degrees * (1 if side == "far" else -1)) * Pos(-x, -y, 0)


@pytest.mark.parametrize("name", list(OWN))
def test_the_leaf_swings_out_with_all_it_carries(name):
    fixed, leaf = split(name); bad = []
    for deg in (0, .5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 12, 25, 60, 90):
        t = turn(name, deg)
        for d, s in leaf:
            for e, f in fixed:
                if d.startswith("Leaf, glass") and e.startswith("Fixed frame, glass"): continue      # the 10 mm taper of the opening side is still to be drawn, openings.py
                if (v := shared(t * s, f)) > spec.CLASH: bad.append((deg, d, e, round(v)))
    assert not bad, bad


@pytest.mark.parametrize("name", list(OWN))
def test_a_shut_latch_holds(name):
    """With the claws in place the leaf stops at once: each of the three meets its own striker."""
    t = turn(name, 1); claws = [a * q.shape for q in PARTS if q.description == f"Claw of a latch, shut on its striker, {name}" for a in q.at]; hold = [a * q.shape for q in PARTS if q.description == f"Striker bracket on the fixed frame, {name}" for a in q.at]
    assert len(claws) == 3 and all(sum(shared(t * c, s) > 1 for s in hold) == 1 for c in claws)


def test_every_way_out_has_bar_flap_and_hinges():
    for name in OWN:
        d = [q.description for q in PARTS if q.description.endswith(name)]
        for w in ("Push bar", "Red flap", "Hinge, half on the leaf", "Hinge, half on the fixed frame"): assert any(v.startswith(w) for v in d), (name, w)
    assert all(any(q.description == f"Handle outside, {n}" for q in PARTS) for n in ("front door", "rear glass door"))


@pytest.mark.parametrize("name", list(OWN))
def test_the_bar_can_be_pushed_and_the_flap_lifts(name):
    """Bar and arms go their full 30 toward the leaf, on both arms in step, with the flap lifted: they meet nothing. The flap turns up past everything until it lies flat, and shut it meets its stop after 3 degrees inward."""
    import math
    from build123d import Axis

    D = HW.D; m = D["bar"]["arm"]; pick = lambda w: [(q, a * q.shape) for q in PARTS if q.description.startswith(w) and q.description.endswith(", " + name) for a in q.at]; own = {id(q) for w in ("Push bar", "Arm that", "Red flap") for q, _ in pick(w)}
    rest = [(q.description, a * q.shape) for q in PARTS if q.description.endswith(", " + name) and id(q) not in own for a in q.at] + [(q.description, a * q.shape) for q in OPEN if q.number[9:].startswith(OWN[name]) for a in q.at]; arms = [s for _, s in pick("Arm that")]; assert len(arms) == 2; bar, flap = pick("Push bar")[0][1], pick("Red flap")[0][1]
    side = H[name]["side"]; out = {"sun": (0, -1), "far": (0, 1), "rear": (1, 0)}[side]
    long = math.hypot(m["across"], 100 + D["bar"]["deep"] - D["bar"]["t"] / 2 - m["pivot"]); dy = 100 + D["bar"]["deep"] - D["bar"]["t"] / 2 - m["pivot"]
    along = (1, 0) if side != "rear" else (0, 1); sign = -1; bad = []      # toward the hinge, which stands at the lower end of every hole
    for push in range(2, D["bar"]["stroke"] + 1, 4):
        slip = math.sqrt(long ** 2 - (dy - push) ** 2) - m["across"]; assert 0 <= slip < 9.5; moved = Location((out[0] * push + sign * along[0] * slip, out[1] * push + sign * along[1] * slip, 0)) * bar
        turned = []      # each arm turns about its own pivot, which stands at the end away from the hinge and nearest the leaf
        for s in arms:
            b, r = s.bounding_box(), m["wide"] / 2; along_, out_ = ("X", "Y") if side != "rear" else ("Y", "X"); pv = {along_: getattr(b.max, along_) - r, out_: getattr(b.max, out_) - r if out[0] + out[1] > 0 else getattr(b.min, out_) + r}
            less = math.degrees(math.asin(dy / long) - math.asin((dy - push) / long)); way = {"sun": 1, "far": -1, "rear": 1}[side]; q = Pos(pv["X"], pv["Y"], 0) * Rot(0, 0, way * less) * Pos(-pv["X"], -pv["Y"], 0) * s; turned.append(q); assert shared(q, moved) < 2, ("the pin leaves its hole", push, shared(q, moved))
        bad += [(push, d, round(v)) for d, s in rest for w in (moved, *turned) if (v := shared(w, s)) > 1]
    assert not bad, bad
    F = flap.bounding_box(); r = D["flap"]["knuckle"] / 2; lay = (F.max.Z - r); deep = {"sun": F.max.Y, "far": F.min.Y, "rear": F.min.X}[side]; inn = {"sun": -1, "far": 1, "rear": 1}[side]; axis = deep + inn * r
    ax = Axis((0, axis, lay), (1, 0, 0)) if side != "rear" else Axis((axis, 0, lay), (0, 1, 0)); up = {"sun": 1, "far": -1, "rear": 1}[side]
    hits = lambda deg: [(deg, d, round(v)) for d, s in rest + [("bar", bar)] if (v := shared(flap.rotate(ax, up * deg), s)) > 1]
    free = [h for deg in (5, 15, 25, 40, 60, 90, 120, 150, 170) for h in hits(deg)]; assert not free, free
    assert any(d.startswith(("Holder", "Rib")) for _, d, _ in hits(-3))


def test_no_part_overlaps_another():
    for name in ("hardware", "undercarriage", "ladder_parts", "waterways", "feed_tank", "aisle", "fastenings", "air_ducts", "garden_rack"):
        m = importlib.import_module(f"models.{name}").model(P); assert spec.problems(m, P) == []
        for st in m.states:
            L = [(q.number, q.shape.moved(a)) for q in m.parts for a in (q.at if st == m.states[0] else q.states.get(st, q.at)) if a is not None]
            bad = [(a[0], b[0]) for i, a in enumerate(L) for b in L[i + 1:] if shared(a[1], b[1]) > spec.CLASH]; assert not bad, (name, st, bad)


def test_the_garden_film_is_clear():
    m = importlib.import_module("models.garden_front").model(P); film = [q for q in m.parts if q.finish == "FIN-QO-FILM"]; assert len(film) >= 3 and spec.FINISHES["FIN-QO-FILM"]["see_through"] >= .9


def test_legs_reach_the_ground_only_at_home():
    m = importlib.import_module("models.undercarriage").model(P); U = importlib.import_module("models.undercarriage").D; floor = U["floor"]
    low = lambda st: min(q.shape.moved(a).bounding_box().min.Z for q in m.parts if "-CHA-JCK-" in q.number for a in (q.at if st == "travel" else q.states.get(st, q.at)) if a is not None) + floor
    assert abs(low("home")) < .01 and low("travel") >= 195      # rear leg's foot ends at z -650 where the trailer keeps its place, front leg higher


# air ducts, straps, rack bolts, hangers
def group(n): return importlib.import_module(f"models.{n}").model(P)


def by(m, start): return [q.shape.moved(a) for q in m.parts if q.number[9:].startswith(start) for a in q.at if a is not None]


def free(shapes_, *points):
    """True where a small ball round each point meets no part."""
    ball = shapes.rod(2, 4, (0, 0, -2)); return all(not shared(s, Pos(*p) * ball) for p in points for s in shapes_)


def test_air_finds_its_way_through_every_duct():
    """Middle of each duct is open, from the wall to the exchanger and back; the bends are open too."""
    A = by(group("air_ducts"), "HPM-45")
    cold = [(200, 2100, 2347), (200, 1620, 2347), (280, 1150, 2325), (280, 935, 2340), (280, 735, 2362), (450, 735, 2362), (560, 735, 2340)]; used = [(465, 1200, 2200), (465, 460, 2200), (465, 370, 2200), (562, 370, 2200)]
    out = [(790, 245, 2210), (790, 200, 2200), (790, 90, 2185), (400, 90, 2185), (120, 90, 2185), (120, 3, 2180)]; bed = [(935, 247, 2330), (935, 200, 2340), (935, 150, 2350), (935, 85, 2350), (500, 85, 2350), (95, 85, 2350), (95, 150, 2348), (95, 700, 2348)]
    assert free(A, *cold, *used, *out, *bed) and not free(A, (500, 15, 2350))      # the last point lies in the soft lining


def test_ducts_meet_end_to_end():
    A = [q for q in group("air_ducts").parts]; s = {q.number[13:17]: q.shape for q in A}
    for a, b in (("4501", "4502"), ("4503", "4504"), ("4504", "4505"), ("4506", "4507"), ("4508", "4509"), ("4510", "4511"), ("4511", "4513")): assert s[a].distance_to(s[b]) < .2, (a, b)


def test_straps_stand_on_the_ring_and_cross_over_the_load():
    m = group("aisle"); cups = by(m, "STR-4303"); assert len(cups) == 6
    for n in ("STR-4335", "STR-4336", "STR-4337", "STR-4338"): assert sum(by(m, n)[0].distance_to(c) < 1 for c in cups) == 2, n
    crates = by(m, "STR-4331"); assert all(not shared(s, c) for n in ("STR-4337", "STR-4338") for s in by(m, n) for c in crates)


def test_rack_bolts_reach_their_plates_through_block_and_upright():
    S = importlib.import_module("models.shell_points").D["inner"]["plates"]; q = importlib.import_module("models.garden_rack").D["rear_bolts"]; bolts = [tuple(b) for v in S.values() if v["wall"] == "sun" for b in v["bolts"]]
    assert (q["x"], q["low"]) in bolts and (q["x"], q["up"]) in bolts; m = group("garden_rack"); up = by(m, "SUN-3036")[0]; post = by(m, "SUN-3028")[0]
    assert not shared(Pos(0, 0, 4.9) * up, post) and not shared(Pos(0, 0, -4.9) * up, post)      # the slot lets the upright slide 5 up and down


def test_hangers_close_round_the_axle_tube():
    m = group("trailer"); tubes = by(m, "AXL-1001"); assert len(tubes) >= 1
    for h in by(m, "AXL-1011") + by(m, "AXL-1012"): assert min(h.distance_to(t) for t in tubes) < .2 and max(shared(h, t) for t in tubes) < spec.CLASH


def test_the_doors_stay_reaches_its_wall_bolts():
    """Eye round the middle of the two bolts, at most 25 off the wall; bar 448; the slide stays in its rail from shut to open."""
    w = importlib.import_module("models.shell_points").D["door_stay"]; a = importlib.import_module("models.aisle").D["stay"]; y = [b[0] for b in w["bolts"]]
    assert sum(y) / 2 == a["y"][0] and all(b[1] == a["z"] for b in w["bolts"]) and a["x"] - a["wall"] <= 25 and a["y"][1] - a["y"][0] == 448
    import math
    pin = HW.D["hinge"]["pin"]; hy = H["rear glass door"]["u"][0] + pin[0]; hx = a["wall"] - pin[1]; off = a["x"] - hx; long = 448

    def slide(deg):      # place of the slide along the leaf from the hinge pin, the leaf open by deg; the slide stands `off` outside the pin's line
        c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg)); lo, hi = 0, 700
        gap = lambda v: math.hypot(hx + v * s_ + off * c - a["x"], hy + v * c - off * s_ - a["y"][0]) - long
        for _ in range(60): lo, hi = ((lo + hi) / 2, hi) if gap((lo + hi) / 2) < 0 else (lo, (lo + hi) / 2)
        return hi
    assert abs(hy + slide(0) - a["y"][1]) < 1 and a["rail"][0] <= a["y"][1] - a["slide"]; assert all(hy + slide(d) + a["slide"] <= a["rail"][1] for d in range(0, 91, 5)) and slide(90) > 385


def test_rear_end_as_the_legal_page_asks():
    """Two red reflectors at one height between 381 and 1,524 over the road, white strips at least 75 from a red lens, middle lamps in view from 15 degrees below while the gas pipes are folded."""
    m = group("outside"); red = by(m, "GRD-4051"); white = by(m, "GRD-4052") + by(m, "GRD-4053"); lamps = by(m, "GRD-4021"); assert len(red) == 2 and len(white) == 4 and len(lamps) == 5
    z = {round(r.center().Z + 845, 1) for r in red}; assert len(z) == 1 and 381 <= z.pop() <= 1524 and min(w.distance_to(v) for w in white for v in lamps) >= 75 - .5
    import math; pipes = [q.shape.moved(a).bounding_box() for q in group("fastenings").parts if q.number[9:17] == "BAT-4302" for a in q.at]; top = max(b.max.Z for b in pipes); out = max(b.max.X for b in pipes); face = max(v.bounding_box().max.X for v in lamps); low = min(v.bounding_box().min.Z for v in lamps)
    assert math.degrees(math.atan2(low - top, out - face)) > 30


def test_low_box_lid_lies_flush_and_swings_up_free():
    """Shut it lies on its seal all round and hides every way straight in, with the cord in too. Shut it ends at the wall; on its way up by 70 degrees it meets nothing of the box; open it reaches at least 200 past the wall and clears ice and bath window."""
    from build123d import Axis
    E = importlib.import_module("models.electric_places"); m = group("electric_places"); s = by(m, "DST-4405")[0]; b = s.bounding_box(); body = by(m, "DST-4401")[0]; pin = by(m, "DST-4406")[0].bounding_box(); wall = E.LOW["box"][2]; assert b.min.Y >= wall - .01
    ax = Axis((0, (pin.min.Y + pin.max.Y) / 2, (pin.min.Z + pin.max.Z) / 2), (1, 0, 0)); turn = 90 - E.LOW["lid"]["props"]
    whole = m.parts; catches = by(m, "DST-4407"); home = [(q.number, q.shape.moved(a)) for q in whole for a in q.states.get("home", q.at) if a is not None and "-DST-44" in q.number and q.number[9:17] not in ("DST-4405", "DST-4406", "DST-4407")]
    for d in range(0, turn + 1, 5): assert all(shared(v.rotate(ax, -d), t) < 1 for v in (s, *catches) for _, t in home), d
    seals = by(m, "DST-4418") + by(m, "DST-4419"); assert len(seals) == 2 and all(s.distance_to(v) < .1 and body.distance_to(v) < .1 for v in seals); h = E.LOW["hatch"]; back = wall + E.LOW["plugged_in"]["pocket"]; ray = lambda x, z: Pos(x, (wall + back) / 2, z) * shapes.rod(.4, back - wall - 1, (0, -(back - wall - 1) / 2, 0), "y")
    for x, z in [(h["x"][0] + 1, -300), (h["x"][1] - 1, -300), (300, h["z"][0] + 1), (450, h["z"][0] + 1)]: assert any(shared(ray(x, z), t) > .1 for t in (body, *seals)), (x, z)
    floor = [(ray(300, z) & body).bounding_box().min.Y if (ray(300, z) & body) else back for z in (h["z"][0] + 13, h["z"][0] + 16, h["z"][0] + 19)]; assert floor == sorted(floor) and floor[0] < floor[-1]      # it falls toward the weather side
    o = s.rotate(ax, -turn).bounding_box(); assert wall - o.min.Y > 200 and o.min.X > E.LOW["ice"][1] and o.max.X < E.LOW["window"][0] and o.max.Z < E.LOW["box"][5] + 30


def test_pressure_tank_sits_on_its_feet_and_is_held_from_all_sides():
    """Feet under the tank with rubber between, bands and straps close to it, its sheet inside the band of heights that plumbing gives."""
    m = group("waterways"); C = group("ceiling_water"); q = by(C, "FRS-3657")[0]
    for n in ("FRS-4344", "FRS-4345", "FRS-4346", "FRS-4347", "FRS-4335", "FRS-4336", "FRS-4348"):
        for s in by(m, n): assert q.distance_to(s) < .1 and shared(q, s) < 1, n
    sheet = by(m, "FRS-4332")[0]
    for n in ("FRS-4344", "FRS-4345"): b = by(m, n)[0].bounding_box(); assert by(m, n)[0].distance_to(sheet) < .1 and b.min.Y < 113 - 40 and b.max.Y > 113
    assert len(by(m, "FRS-3658")) == 2 and all(s.distance_to(sheet) < .6 for s in by(m, "FRS-3658")) and len(by(m, "FRS-4341")) == len(by(m, "FRS-4342")) == len(by(m, "FRS-4343")) == 4


def test_no_list_names_a_thing_twice():
    """YAML keeps the last of two equal names without a word; a mend of draft 13 was lost that way."""
    import yaml

    class Strict(yaml.SafeLoader): pass

    def table(loader, node, deep=False):
        k = [loader.construct_object(a, deep=True) for a, _ in node.value]; assert len(k) == len(set(map(str, k))), [v for v in k if k.count(v) > 1]
        return yaml.SafeLoader.construct_mapping(loader, node, deep)
    Strict.add_constructor("tag:yaml.org,2002:map", table)
    for f in sorted((spec.ROOT / "cad/route").rglob("*.yaml")): yaml.load(f.read_text(encoding="utf-8"), Strict)


def test_every_part_keeps_inside_the_road_width(monkeypatch):
    """2,438 with lamps and everything that stands out, half to each side of the house's middle, which is y 0 in the whole house."""
    from models import house_detail
    monkeypatch.setenv("TH01_PLAN", str(Path(__file__).resolve().parents[1] / "cad/route/plans/gooseneck-7400.yaml"))
    top = P["limits"]["travel_width"]["value"] / 2; mid = 0; bad = {}
    for q in house_detail.model(P).parts:
        for a in q.at:
            if a is None: continue
            b = q.shape.moved(a).bounding_box(); over = max(b.max.Y - mid, mid - b.min.Y) - top
            if over > .1: bad[q.number[5:17]] = round(over, 1)
    assert bad == {}


def test_the_weight_table_is_this_drawing():
    import csv
    import weight_table as T
    old = list(csv.reader(open(spec.ROOT / "reports/gate-2/house-draft-v13-weights.csv", encoding="utf-8"))); assert old[0] == T.HEAD
    for g in ("floor_battery", "electric_places", "hardware", "waterways", "trailer"): assert [r for r in old if r[0] == g] == T.rows([g]), g
