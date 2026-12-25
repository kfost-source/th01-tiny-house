# SPDX-License-Identifier: GPL-3.0-or-later
"""The list of fixing points is made from its yaml, every load is over its plate only where the page says so, and no thing without a place gets one."""
import importlib.util
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parents[1]; s = importlib.util.spec_from_file_location("fixing_points", ROOT / "sim" / "interfaces" / "fixing_points.py"); F = importlib.util.module_from_spec(s); s.loader.exec_module(F)
D = yaml.safe_load(F.SRC.read_text(encoding="utf-8"))


def test_page_is_fresh(): assert (ROOT / "interfaces" / "fixing-points.md").read_text(encoding="utf-8") == F.text(D)


def test_load_by_hand():
    f = 1.5 * 9.81 * 10 / 1000; corners = [(x, y, 0) for x in (0, 1000) for y in (0, 1000)]; up = F.solve(corners, (500, 500, 0), 10)      # one corner open: two on the full diagonal carry half each, the third nothing
    assert abs(up - f * 2) < 1e-9      # a bump is 4 g down with gravity, and nothing sideways adds to it
    assert F.solve([(0, 0, 0), (1000, 0, 0)], (500, 0, 500), 10) is None      # one point left cannot stop a turn
    line = F.solve([(0, 0, 0), (0, 0, 1000), (1000, 0, 0), (1000, 0, 1000)], (500, 500, 500), 10); assert line > f * 3 * .5      # hung on a wall: the lever pulls


def test_clash_is_found(): assert F.gap((0, 10, 0, 10), (5, 20, 5, 20)) < 0 < F.gap((0, 10, 0, 10), (20, 30, 0, 10))


def test_every_row_has_owner_and_state():
    for i in D["items"]:
        assert i["by"] and i["why"] and i["place"] in ("drawn", "set", "open", "gone"), i["n"]
        assert (i["place"] == "open") == ("count" in i) and (i["place"] != "open" or not F.points(i)), i["n"]


def test_a_line_that_is_gone_keeps_the_other_numbers():
    ids = {r["id"]: r["item"]["n"] for r in F.table(D)}
    for k, i in enumerate(D["items"], 1): assert ids.get(f"FP-{k:02d}") == (None if i["place"] == "gone" else i["n"])


def test_a_plate_is_worth_less_near_a_hole_or_another_plate():
    n = D["near"]; assert F.left(n["plate"], 0) == .5 and F.left(n["plate"], 130) == .9 and F.left(n["plate"], 500) == 1 and F.left(n["hole"], 10) == .9


def test_what_stands_on_a_shared_plate_names_one_that_exists():
    names = {i["n"][13] for i in D["items"] if i["n"].startswith("Shared plate ")}; assert names == set("ABCDEFGH")
    for i in D["items"]:
        if "stands" in i: assert set(str(i["stands"]).replace(" and ", "").replace(" to ", "")) <= names, i["n"]
