# SPDX-License-Identifier: GPL-3.0-or-later
"""The equipment and joint parts say what the project files say. The CAD files themselves are checked by cad/route/build.py."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "cad/route"), str(ROOT / "sim/shell-joints")]
import spec  # noqa: E402
import equipment_weights as W  # noqa: E402
import joints as study  # noqa: E402  the heat study, not the CAD model
from models import equipment, joints  # noqa: E402
P = spec.load(); EQ = equipment.model(P); JO = joints.model(P)
SAME = {"skin": "grp", "glass_fibre_profile": "grp", "core": "xps", "foam_pvc": "pvc", "glass": "glass", "rubber": "epdm"}      # the study calculates skins and profiles alike
SKIP = {"spacer", "gap", "vac", "tape", "hollow", "steel", study.IN, study.OUT, None}           # air, seals without a wall thickness, strips without a material
NAME = {"door sill": "door sill", "power bay partition": "inverter bay wall", "step over the truck": "gooseneck step"}


def test_both_models_are_accepted():
    for m in (EQ, JO): assert spec.problems(m, P) == []


def test_sizes_come_from_the_interior_plan():
    size = {q.number: q.shape.bounding_box().size for q in EQ.parts}; B = equipment.blocks()
    for q in equipment.E["parts"]:
        c = B[q["block"]]; s = size[q.get("n", c["n"])]; got = [s.X, s.Y, s.Z]; assert got == pytest.approx(q.get("size", c["size"]), abs=.01)
        if "size" in q: assert "size_from" in q and all(g <= r + 1 for g, r in zip(got, c["size"])), f"{q['block']} does not fit its place"      # 1 mm: the plan rounds the machine's size
    assert sum(q["size"][2] for q in equipment.E["parts"] if q["block"] == "outdoor units") <= B["outdoor units"]["size"][2]      # one above the other


def test_every_typed_weight_has_a_reason_and_the_held_parts_are_not_drawn():
    for q in equipment.E["parts"]: assert ("kg" in q) == ("why" in q) == ("label" in q)
    drawn = {q["block"] for q in equipment.E["parts"]}; assert not drawn & {"power bay", "low power box", "breaker panel", "bath wall", "stair wall", "side wall 1", "side wall 2", "door", "skylight"}
    assert all(len(r) == 3 and all(r) for r in equipment.E["no_agreed_size"]) and "controller" not in " ".join(q.description for q in EQ.parts).lower()


def test_every_block_of_the_plan_is_drawn_held_or_listed():
    """A block added to the interior later must not be forgotten here."""
    left = set(equipment.blocks()) - {q["block"] for q in equipment.E["parts"]} - {"battery box"}
    assert {b for b in left if not b.startswith(("window ", "roof panel "))} == {"power bay", "low power box", "breaker panel", "bath wall", "stair wall", "side wall 1", "side wall 2", "door", "skylight", "deck guard"}


def test_tanks_hold_what_they_must():
    v = {q.number: q.shape.volume / 1e6 for q in EQ.parts}
    for n, l in (("WAT-FRS-0001", 200), ("WAT-GRY-0001", 120), ("WAT-WST-0001", 100), ("WAT-GRY-0002", 25), ("GRW-DOS-0002", 155), ("WAT-HOT-0001", 15)): assert v[f"TH01-{n}-A"] > 1.1 * l


@pytest.mark.parametrize("name", [n for n in joints.sections(P) if n != "frame hold"])
def test_joint_sections_match_the_heat_study_cell_by_cell(name):
    g = NAME.get(name, name); f, a, *_ = study.JOINTS[g][study.CHOSEN.get(g, "50 mm foam, skin cut, bay lined")]; boxes = f(*a)[0]; rows = joints.sections(P)[name]
    inside = lambda q, x, y, e=0: q[0] + e < x < q[1] - e and q[2] + e < y < q[3] - e
    def there(x, y): return next((SAME[mat[0]] for *_, mat, add, cut in rows if any(inside(b, x, y) for b in add) and not any(inside(b, x, y) for b in cut)), None)
    def studied(x, y): return next((b[4] for b in reversed(boxes) if inside(b, x, y)), None)
    every = [*boxes, *(b for *_, add, cut in rows for b in (*add, *cut))]; cuts = lambda i: sorted({round(b[j], 6) for b in every for j in (i, i + 1)}); mid = lambda c: [(p + q) / 2 for p, q in zip(c, c[1:])]
    wrong, tried = [], 0                                 # the middle of every cell between all edges of both descriptions: nothing thinner than an edge can hide
    for x in mid(cuts(0)):
        for y in mid(cuts(2)):
            s, t = studied(x, y), there(x, y); s = None if s in SKIP else "xps" if s == "core_frame" else s      # the foam in the frames is not chosen; the study gives it nearly the conductivity of the wall foam
            if known(name, x, y): continue
            tried += 1
            if s != t: wrong.append((round(x, 2), round(y, 2), s, t))
    assert tried > 30 and not wrong, wrong[:8]


def known(name, x, y):
    """Places where the CAD follows the weight count or the text of DEC-027 instead of the heat drawing."""
    w = study.W
    if name == "wall to roof": return -2 <= x <= 0 or -2 <= y <= 0                                     # outside angle 1.5 mm in the strength and weight sums, 2 mm in the heat drawing
    if name == "wall corner": return -2 <= x <= 0 or -2 <= y <= 0 or (study.OD + study.WC <= x <= w and y <= w)      # the same, one leg shorter; the heat drawing lets a thin skin cross the foam
    if name == "wheel cover": return w + 230 - 42 <= x <= w + 230 - 42 + study.OD and study.F + 100 - 42 + study.OD <= y       # the heat drawing lets the outside skin cross the cover's foam
    if name == "step over the truck": return -60 <= x <= 0 and -2 <= y <= 0 or -2 <= x <= 0 and -60 <= y <= 0 or (w - 38 <= x <= w + 2 and study.F <= y <= study.F + 2) or (w <= x <= w + 2 and study.F - 38 <= y <= study.F + 2) or -12 <= x <= 0 and y <= 0 or -12 <= y <= 0 and x <= 0       # angles only counted by weight; the steel beam belongs to the chassis
    return False


def test_joint_weights_agree_with_the_study():
    """Angles drawn against a hand sum: width x thickness x density."""
    q = {x.number: x for x in JO.parts}["TH01-SHL-FLR-0101-A"]; d = P["materials"]["glass_fibre_profile"]["density"]["value"]
    assert q.shape.volume * 1e-9 * d == pytest.approx((study.F + 60 + 60 + 2) / 1e3 * .002 * d, rel=.002)


def test_mass_list_rows_are_found():
    for q in equipment.E["parts"]: assert W.listed(q)[0] >= 0
