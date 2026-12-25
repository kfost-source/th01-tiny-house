# SPDX-License-Identifier: GPL-3.0-or-later
"""Quicker anchors: six, each tested with a stand and never against the house, and no way called good that its own source shows as too weak."""
import importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location("anchors", ROOT / "sim/service/anchors.py"); anchors = importlib.util.module_from_spec(s); s.loader.exec_module(anchors)

def test_today_is_the_same_as_in_the_set_up_study():
    power = anchors.fast.F["anchors"]["power"][1]
    for n in (6, 10): assert anchors.alone(anchors.WAYS["A0"], n) + power == pytest.approx(anchors.fast.minutes("S11", (), n)[1])

def test_nothing_pulls_against_the_house():
    for w in anchors.WAYS.values():
        if w["verdict"][:2] != "no": assert w["test"] >= 11 and "against the house" not in w["name"], w["id"]
    assert anchors.WAYS["A3"]["verdict"].startswith("no")

def test_two_people_do_not_halve_the_pull_tests():
    for w in anchors.WAYS.values(): assert anchors.alone(w) / 2 < anchors.two(w) < anchors.alone(w) and anchors.two(w) >= 6 * w["test"]

def test_every_anchor_is_pull_tested(): assert all(w["test"] >= 4 for w in anchors.WAYS.values())

def test_a_way_to_try_is_rated_in_every_soil_listed():
    for w in anchors.WAYS.values():
        if w["verdict"] in ("today", "try", "ask structures first", "try: repeated pulls not shown"): assert all(anchors.passes(w)), w["id"]
    assert anchors.passes(anchors.WAYS["A5"]) == [True, False, False] and anchors.WAYS["A5"]["verdict"] == "not shown to work"

def test_hand_sums():
    extra = 1.5 * (22 / 17) ** 2 - 1; assert 1.4 < extra < 1.6 and 5.5 < 4 * extra < 6.5            # t of water on a 4 t house
    wheel = 3400 * 9.81 / 4 / 1000; assert 4 * wheel / 1.5 < 2 * anchors.A["need_kn"]                # four truck wheels against two anchors

def test_trying_a_way_leaves_the_set_up_study_alone():
    a = dict(anchors.fast.F["anchors"]); anchors.evening(anchors.WAYS["A4"], 1); assert anchors.fast.F["anchors"] == a

def test_page_is_up_to_date(): assert (anchors.HERE / "anchors.md").read_text(encoding="utf-8") == anchors.page()

def test_six_or_ten_as_the_shell_study_rules():
    page = (ROOT / "reports/gate-4/faster-anchors.md").read_text(encoding="utf-8")
    assert (anchors.SIX, anchors.TEN) == (6, 10) and "| Firm and dry, level or up to 4 degrees | **Six:**" in page and "| Ice | **No sleeping in the house** |" in page
    for i, one, both in (("A0", 204, 141), ("A1", 150, 114), ("A2", 138, 108), ("A4", 94, 80), ("A5", 124, 101), ("A7", 160, 119), ("A3", 90, 57)):
        w = anchors.WAYS[i]; assert (anchors.alone(w), anchors.two(w)) == (one, both) and any(str(one) in x and str(both) in x for x in page.splitlines() if x.startswith("| ")), i
    assert "That way is withdrawn" in page and "only six places can exist" in page
    assert "**Without anchors nobody sleeps in the house.**" in page and "**Upper values, NOT REVIEWED**" in page
