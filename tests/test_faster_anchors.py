# SPDX-License-Identifier: GPL-3.0-or-later
"""Quicker anchors: ten, each tested, and no way called good that its own source shows as too weak."""
import importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location("anchors", ROOT / "sim/service/anchors.py"); anchors = importlib.util.module_from_spec(s); s.loader.exec_module(anchors)

def test_today_is_the_same_as_in_the_set_up_study():
    assert anchors.TEN == 10 and anchors.alone(anchors.WAYS["A0"]) == pytest.approx(anchors.fast.minutes("S11")[1])

def test_every_anchor_is_pull_tested(): assert all(w["test"] >= 4 for w in anchors.WAYS.values())

def test_a_way_to_try_is_rated_in_every_soil_listed():
    for w in anchors.WAYS.values():
        if w["verdict"] in ("today", "try", "ask structures first", "best where possible"): assert all(anchors.passes(w)), w["id"]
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
    for i, six, ten in (("A3", 90, 146), ("A8", 46, 74)):
        w = anchors.WAYS[i]; assert (anchors.alone(w, 6), anchors.alone(w)) == (six, ten) and f"{six} (" in page and f"{ten} (" in page
    assert "**Without anchors nobody sleeps in the house.**" in page and "**Upper values, NOT REVIEWED**" in page
