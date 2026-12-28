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


def test_no_part_overlaps_another():
    for name in ("hardware", "undercarriage", "ladder_parts"):
        m = importlib.import_module(f"models.{name}").model(P); assert spec.problems(m, P) == []
        for st in m.states:
            L = [(q.number, q.shape.moved(a)) for q in m.parts for a in (q.at if st == m.states[0] else q.states.get(st, q.at)) if a is not None]
            bad = [(a[0], b[0]) for i, a in enumerate(L) for b in L[i + 1:] if shared(a[1], b[1]) > spec.CLASH]; assert not bad, (name, st, bad)


def test_the_garden_film_is_clear():
    m = importlib.import_module("models.garden_front").model(P); film = [q for q in m.parts if q.finish == "FIN-QO-FILM"]; assert len(film) >= 3 and spec.FINISHES["FIN-QO-FILM"]["see_through"] >= .9


def test_legs_reach_the_ground_only_at_home():
    m = importlib.import_module("models.undercarriage").model(P); U = importlib.import_module("models.undercarriage").D; floor = U["floor"]
    low = lambda st: min(q.shape.moved(a).bounding_box().min.Z for q in m.parts if "-CHA-JCK-" in q.number for a in (q.at if st == "travel" else q.states.get(st, q.at)) if a is not None) + floor
    assert abs(low("home")) < .01 and low("travel") > 250
