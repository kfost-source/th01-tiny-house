# SPDX-License-Identifier: GPL-3.0-or-later
"""The house script on two made-up bodies: with a floor over the truck and on one level. Clashes and the match between programs are checked by cad/route/build.py."""
import copy, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "cad/route")]
import house_weights, plan as PL, spec  # noqa: E402
from models import house, joints  # noqa: E402
P = spec.load(); PLANS = {n: PL.load(n) for n in ("dummy-step", "dummy-flat")}; D = {k: v["density"]["value"] for k, v in P["materials"].items() if "density" in v}


def bare(name, **k):
    """The body alone, without openings, furniture and things to weigh."""
    q = copy.deepcopy(PLANS[name]); q["blocks"] = [b for b in q["blocks"] if b["name"] == "table"]; q["openings"] = []; q["body"].update(k); q["ends"]["rear"] = q["body"]["length"] + 200; return q


@pytest.fixture(scope="module", params=list(PLANS))
def built(request): return house.assemble(P, PLANS[request.param])


def test_both_bodies_are_accepted(built):
    m = house.Model(built.plan["name"], built.parts, ("travel", "home"), getattr(built, "rules", [])); assert spec.problems(m, P) == []
    assert all(q.number[-6] == "9" for q in built.parts if "-SHL-" in q.number)


# where each joint of DEC-027 shows up in the dummy: from (x, y) of its section to the plan's axes
B = PLANS["dummy-step"]["body"]; T = 137.0; F = joints.FB + 135 + joints.FT; R = 122.0; W, H, DF = B["width"], B["height"], B["deck"]["floor"]; X0 = B["deck"]["front"] - T
CUTS = {"wall to floor": lambda x, y: (400, x - T, y - F), "wall to roof": lambda x, y: (400, x - T, H + R - y), "wall corner": lambda x, y: (X0 + x, y - T, 1500), "window edge": lambda x, y: (1900, x - T, 600 + y - 400), "skylight edge": lambda x, y: (900 + y - 400, 650, H + R - x),
        "wheel cover": lambda x, y: (1300, x - T, y - F), "door sill": lambda x, y: (450, W + T - x, y - F), "step over the truck": lambda x, y: (x - T, 900, DF - F + y)}


@pytest.fixture(scope="module")
def step():
    q = copy.deepcopy(PLANS["dummy-step"]); q["wheels"].update(inward=230, top=100); q["blocks"] = [b for b in q["blocks"] if b["name"] == "table"]      # the study's cover
    from nanocct.BRepClass3d import BRepClass3d_SolidClassifier      # one per solid; making it anew for every point takes minutes
    return [(q, house.bounds(q.shape), BRepClass3d_SolidClassifier(q.shape.solids()[0].wrapped)) for q in house.assemble(P, q).parts if "-SHL-" in q.number]


def holds(solid, w):
    from nanocct.gp import gp_Pnt
    from nanocct.TopAbs import TopAbs_IN
    solid.Perform(gp_Pnt(*w), 1e-4); return solid.State() == TopAbs_IN


@pytest.mark.parametrize("name", CUTS)
def test_cut_through_the_house_shows_the_joint(step, name):
    """The middle of every cell of the joint's section, looked up in the solids of the house."""
    rows = joints.sections(P)[name]; every = [b for *_, a, c in rows for b in (*a, *c)]; inside = lambda b, x, y: b[0] < x < b[1] and b[2] < y < b[3]
    mid = lambda i: [(a + b) / 2 for a, b in zip(c, c[1:]) if b - a > .01] if (c := sorted({round(b[j], 6) for b in every for j in (i, i + 1)})) else []
    wrong, tried = [], 0
    for x in mid(0):
        for y in mid(2):
            if name == "door sill" and y < 0 < x: continue      # the floor angle's lower leg runs on under the door; the study left it out
            want = next((m[0] for *_, m, a, c in rows if any(inside(b, x, y) for b in a) and not any(inside(b, x, y) for b in c)), None); w = CUTS[name](x, y)
            got = [q.material for q, b, solid in step if all(b[2 * i] < w[i] < b[2 * i + 1] for i in range(3)) and holds(solid, w)]; tried += 1
            if got != ([want] if want else []): wrong.append((round(x, 1), round(y, 1), want, got))
    assert tried > 30 and not wrong, wrong[:8]


@pytest.mark.parametrize("name", PLANS)
def test_body_has_no_holes_and_no_double_walls(name):
    """Without openings, floor + walls + roof + covers must fill exactly the space between the outside and the rooms. Hand sum, in liters."""
    b = house.assemble(P, bare(name)); q = b.plan; L, W, H = (q["body"][k] for k in ("length", "width", "height")); d = q["body"]["deck"]; (x0, x1), y1, z1, o = q["wheels"]["x"], q["wheels"]["inward"], q["wheels"]["top"], 42.0; wide = W + 2 * T
    out = (L + 2 * T) * wide * (H + F + R); room = L * W * H
    if d: out += -d["front"] * wide * (H - d["floor"] + F + R); room += -d["front"] * W * (H - d["floor"])
    want = out - room + 2 * (x1 - x0) * y1 * z1 - 2 * (x1 - x0 - 2 * o) * (y1 - o + T) * (z1 - o + F); got = sum(s.shape.volume for s in b.parts if "-SHL-" in s.number and "angle" not in s.description)
    assert got / 1e6 == pytest.approx(want / 1e6, abs=.05)


@pytest.mark.parametrize("key, more", [("length", 300), ("width", 300), ("height", 200)])
def test_a_longer_body_gets_the_right_weight(key, more):
    """Hand sum of the added floor, walls and roof per square meter. Angles left out."""
    s = P["shell"]; sk, xps, pvc = D["skin"], D["core"], D["foam_pvc"]; v = lambda k: s[k]["value"]; od, id_, wc, rc = v("wall_skin_outside"), v("wall_skin_inside"), v("wall_core"), v("roof_core")
    wall, roof, floor = (od + id_) * sk + wc * xps, (od + id_) * sk + rc * pvc, (joints.FB + joints.FT) * sk + (wc - joints.FF) * xps + joints.FF * pvc; b = PLANS["dummy-flat"]["body"]; W, L, H = b["width"], b["length"], b["height"]
    want = {"length": (W + 2 * T) * (floor + roof) + 2 * H * wall, "width": (L + 2 * T) * (floor + roof) + 2 * H * wall, "height": 2 * ((L + 2 * T) + (W + 2 * T - 2 * od)) * od * sk + 2 * ((L + 2 * T - 2 * od) + (W + 2 * id_)) * wc * xps + 2 * (L + W + 2 * id_) * id_ * sk}[key] * more * 1e-9
    kg = lambda q: sum(x.shape.volume * 1e-9 * D[x.material] for x in house.assemble(P, q).parts if "-SHL-" in x.number and "angle" not in x.description); assert kg(bare("dummy-flat", **{key: b[key] + more})) - kg(bare("dummy-flat")) == pytest.approx(want, rel=.002)


def test_glass_is_as_much_smaller_as_the_readme_says(built):
    pane = lambda n: max((house.bounds(q.shape) for q in built.parts if q.description == f"Laminated pane 4.4 mm ({n})"), key=lambda b: b[1] - b[0]); hole = {o["name"]: o for o in built.plan["openings"]}
    for n, less in (("garden window", 70), ("skylight", 45)): b = pane(n); u = hole[n]["u"]; assert (b[0] + 30, b[1] - 30) == pytest.approx((u[0] + less, u[1] - less))      # 30 mm of the pane sit in the frame


def test_loose_parts_are_the_real_ones_in_their_place(built):
    q = {x.number: x for x in built.parts}; u = q["TH01-CLI-HPM-0003-A"]; b = house.bounds(u.shape.moved(built.home.inverse() * u.at[0])); assert b[::2] == pytest.approx([-450, 300, 0]) and u.mass == 24.8
    box = next(x for x in built.parts if x.number == "TH01-PWR-BAT-9001-A"); o = house.bounds(box.shape.moved(box.at[0])); packs = q["TH01-PWR-BAT-0002-A"]; assert len(packs.at) == 6
    for a in packs.at: i = house.bounds(packs.shape.moved(a)); assert all(i[k] >= o[k] + 38 - 1e-6 and i[k + 1] <= o[k + 1] - 38 + 1e-6 for k in (0, 2, 4))
    t = next(x for x in built.parts if x.description == "table"); assert t.states["home"][0].position.Z - t.at[0].position.Z == pytest.approx(700); s = next(x for x in built.parts if x.description == "steps"); assert s.at == [None] and s.states["home"][0]


def test_weights_and_hitch_load_agree_with_a_hand_sum():
    b, rows, t, blocks = house_weights.weigh(P, PLANS["dummy-step"]); r = {x["line"]: x for x in rows}; e, l = t["empty"], t["loaded"]; own = sum(max(x["together"], x["plan_list"]) if x["by_volume"] else x["together"] for k, x in r.items() if k not in P["load_budget"])      # drawn lines are filled up to the list
    assert r["interior"]["together"] == pytest.approx(71) and r["water_system"]["not_drawn"] == 12 and r["water_system"]["together"] == 30 and r["shell"]["note"] == "LOOK" and t["no_place_on_the_road"] == 12
    assert e["kg"] == pytest.approx(own - 12) and l["kg"] == pytest.approx(e["kg"] + 50); a = PLANS["dummy-step"]["axle"]["x"]; c = PLANS["dummy-step"]["coupler_x"]; assert e["hitch_kg"] == pytest.approx(e["kg"] * (a - e["cg"][0]) / (a - c)); assert l["hitch_kg"] - e["hitch_kg"] == pytest.approx((10 * (a - 1300) + 40 * (a - 2000)) / (a - c))


def test_the_later_loose_parts_can_be_placed_too():
    b = house.assemble(P, spoil(lambda q: q["blocks"].append(dict(name="smoke relay", kind="parts", use=["TH01-SAF-ALM-0101-A"], boxes=[[400, 540, 700, 840, 1840, 1895]], kg={"safety": 0.2})))); assert sum(q.number == "TH01-SAF-ALM-0101-A" for q in b.parts) == 1


def test_weight_that_nobody_drew_rides_with_its_line():
    a = house_weights.weigh(P, spoil(lambda q: None))[2]["empty"]; q = spoil(lambda q: q["list_kg"].update(shell=q["list_kg"]["shell"] + 100)); b, rows, t, _ = house_weights.weigh(P, q); t = t["empty"]
    s = [(x.shape.volume * 1e-9 * P["materials"][x.material]["density"]["value"], x.shape.moved(b.home.inverse() * x.at[0]).center().X) for x in b.parts if "-SHL-" in x.number and next(r for r in rows if r["line"] == "shell") and x.number.split("-")[2] not in ("WIN", "SKY", "DOR")]
    x = sum(k * c for k, c in s) / sum(k for k, _ in s); arm = (b.plan["axle"]["x"] - x) / (b.plan["axle"]["x"] - b.plan["coupler_x"]); assert t["kg"] == pytest.approx(a["kg"] + 100) and t["hitch_kg"] == pytest.approx(a["hitch_kg"] + 100 * arm, abs=1)


def spoil(f, name="dummy-step"): q = copy.deepcopy(PLANS[name]); f(q); return q
def block(q, n): return next(b for b in q["blocks"] if b["name"] == n)


@pytest.mark.parametrize("f, words", [
    (lambda q: q.pop("wheels"), "wheels"), (lambda q: q["body"].pop("deck"), "write null"), (lambda q: q.update(colour="red"), "unknown key colour"), (lambda q: q.update(sizes_are="glass"), "finished hole"), (lambda q: q.pop("undrawn"), "undrawn missing"),
    (lambda q: q.update(status="final"), "a final plan needs"), (lambda q: q["openings"][0].update(v=[600, 1950]), "does not lie inside"), (lambda q: q["openings"][4].update(v=[20, 1700]), "a door starts at 0"), (lambda q: q["openings"][0].pop("opens"), "opens missing"),
    (lambda q: q["openings"][1].update(v=[700, 1500]), "does not lie inside"), (lambda q: block(q, "bench").pop("label"), "label"), (lambda q: block(q, "bench").update(boxes=[[1, 2, 3, 4, 5]]), "needs boxes"), (lambda q: block(q, "bench").update(number="TH01-INT-LNG-9002-A"), "used twice"),
    (lambda q: block(q, "bench").update(kg={"water_system": 3}), "needs kg there"), (lambda q: block(q, "steps").pop("home"), "needs home"), (lambda q: block(q, "heater in the bench").update(inside=["bed 2"]), "not in the plan"), (lambda q: q.pop("list_kg"), "list_kg"),
    (lambda q: q["list_kg"].update(shel=2000), "unknown budget line shel"), (lambda q: q["undrawn"][0].update(kg=-5), "kg above 0"), (lambda q: q["undrawn"][0].update(at=[.8, .75, -.25]), "millimeters"), (lambda q: q["undrawn"][0].update(at=[30000, 750, 0]), "not on the trailer"), (lambda q: q["undrawn"].pop(), "no cargo"),
    (lambda q: q.update(coupler_x=1500), "coupler must be ahead"), (lambda q: q["axle"].update(x=-50), "axle under the lower room"), (lambda q: block(q, "table").update(boxes=[[31000, 31500, 0, 500, 0, 40]]), "reaches outside"), (lambda q: q.pop("ends"), "ends: needs"), (lambda q: q["ends"].update(rear=2000), "rear lies inside"),
    (lambda q: q.update(name="../../cad/x"), "name missing or wrong"), (lambda q: q.update(name="test-rig"), "name missing or wrong"), (lambda q: q.update(dummy="no"), "dummy: true belongs"), (lambda q: q.update(name="my-house"), "dummy: true belongs"), (lambda q: q["body"].update(length=7726), "at most 3000 long"),
    (lambda q: q["openings"][7].update(v=[690, 790]), "does not lie inside"), (lambda q: q["openings"][6].update(u=[1000, 1060], v=[100, 160]), "wheel cover"), (lambda q: q["openings"][5].update(u=[950, 1450], v=[20, 160]), "wheel cover"), (lambda q: q["openings"][5].update(u=[757, 1200]), "only 7 mm from front door"), (lambda q: q["openings"][5].update(u=[600, 1200]), "overlaps front door"),
    (lambda q: q["openings"][1].update(u=[-400, 300]), "does not lie inside"), (lambda q: block(q, "battery").update(more_places=[[900, 0, 0]]), "more_places has no meaning"), (lambda q: block(q, "battery").update(travel=False, home=[0, 0, 0]), "travel has no meaning"), (lambda q: block(q, "bench").update(turn=90), "turn has no meaning")])
def test_incomplete_plans_are_refused_in_words(f, words):
    bad = PL.problems(spoil(f)); assert any(words in b for b in bad), bad
    with pytest.raises(SystemExit, match="PLAN REFUSED"): house.assemble(P, spoil(f))


@pytest.mark.parametrize("f, words", [
    (lambda q: block(q, "battery").update(boxes=[[100, 600, 47, 1453, -532, -142]]), "do not fit"), (lambda q: block(q, "outdoor unit").update(boxes=[[-450, -200, 300, 1100, 0, 520]]), "does not fit in its box"), (lambda q: block(q, "outdoor unit").update(use=["TH01-CLI-HPM-0099-A"]), "not a loose part"),
    (lambda q: block(q, "heater in the bench").update(boxes=[[1000, 1100, 800, 900, 0, 100]]), "is not inside"), (lambda q: block(q, "heater in the bench").update(boxes=[[1700, 2000, 100, 400, 100, 400]]), "17% of it sticks out"),
    (lambda q: block(q, "bed").update(boxes=[[-1050, 60, 50, 1000, 780, 1000]]), "runs through it")])
def test_parts_that_do_not_fit_are_refused(f, words):
    with pytest.raises(SystemExit, match=words): house.assemble(P, spoil(f))


def test_turned_battery_box_still_holds_six_packs():
    q = spoil(lambda q: block(q, "battery").update(boxes=[[100, 1660, 400, 920, -532, -142]])); b = house.assemble(P, q); assert len(next(x for x in b.parts if x.number == "TH01-PWR-BAT-0002-A").at) == 6


@pytest.mark.parametrize("args", [["--release"], ["--onshape"], ["--release", "--accept-list"]])
def test_a_house_that_is_not_final_cannot_leave_the_scratch_folder(monkeypatch, tmp_path, args):
    import build, yaml
    q = spoil(lambda q: q.pop("dummy")); f = tmp_path / "p.yaml"; f.write_text(yaml.safe_dump(q)); monkeypatch.setattr(sys, "argv", ["build.py", "house", "--plan", str(f), *args])
    with pytest.raises(SystemExit, match="not final"): build.main()
    good = dict(date="2026-12-24", decision="DEC-027"); q.update(status="final", final=good); assert PL.final(q) and not PL.final(PLANS["dummy-step"])
    for x in (dict(good, date="no"), dict(good, decision="DEC-"), dict(good, decision="DEC-999"), None, "yes"): assert not PL.final({**q, "final": x})
    assert not PL.final({**q, "dummy": False}) and not PL.may_leave({**q, "dummy": True})


def test_only_the_two_test_bodies_as_they_stand_may_be_released():
    for n in PLANS: assert PL.may_leave(PLANS[n]) and not PL.may_leave(spoil(lambda q: q["body"].update(length=2900), n)) and not PL.may_leave({**PLANS[n], "dummy": "no"})


def test_a_final_plan_must_leave_enough_wall():
    assert any("from the step corner" in x for x in PL.wall_strips(PLANS["dummy-step"])) and PL.problems(PLANS["dummy-step"]) == []


def test_floor_thickness_is_the_one_that_is_built(built): assert PL.thick("floor") == pytest.approx(built.F) and PL.thick("wall") == pytest.approx(built.T)


def test_a_share_of_another_line_follows_its_block():
    """Things only at home weigh nothing on the hitch, and copies share the weight between their places."""
    w = lambda f: house_weights.weigh(P, spoil(f)); a = w(lambda q: None)[2]; b = w(lambda q: block(q, "steps")["kg"].update(interior=50))[2]
    assert b["empty"]["hitch_kg"] == pytest.approx(a["empty"]["hitch_kg"]) and b["empty"]["kg"] == pytest.approx(a["empty"]["kg"]) and b["no_place_on_the_road"] == a["no_place_on_the_road"] + 50
    c = w(lambda q: block(q, "roof panel")["kg"].update(interior=100))[2]; k = PLANS["dummy-step"]; ax, cx = k["axle"]["x"], k["coupler_x"]; assert c["empty"]["hitch_kg"] - a["empty"]["hitch_kg"] == pytest.approx(100 * (ax + 750) / (ax - cx)) and c["empty"]["cg"][1] != a["empty"]["cg"][1]


def whole(**k):
    """The same small body checked like a house, with the frame's ends and weights that nobody drew."""
    import check
    q = spoil(lambda q: q.pop("dummy"), "dummy-flat"); q["name"] = "not-a-house"; q["ends"].update(k.get("ends", {})); q["undrawn"][0]["kg"] = k.get("frame", 150); b = house.assemble(P, q); m = dict(road=house_weights.road(P, b), whole_house=True, states=["travel"], parts=[])
    return {r[0]: r for r in check.road_rows(m, dict(boxes={"travel": [1100, -900, 0, 4100, 900, 2900]}), P)}, check.rollup({**m}, dict(parts=[]), P)


def test_length_counts_from_coupler_to_rear_light_and_undrawn_weight_counts():
    r, m = whole(); assert r["travel length, coupler to rearmost point, mm"][2] == pytest.approx(2800 + 1400) and m["ok"]
    r, m = whole(ends=dict(rear=7400)); assert not r["travel length, coupler to rearmost point, mm"][4]
    r, m = whole(frame=5000); assert not m["ok"] and m["house"] > 5670
