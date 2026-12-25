# SPDX-License-Identifier: GPL-3.0-or-later
"""The whole-house parts list: every line has a state and an owner, and a gap is never dressed up as a product."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location("whole_house", ROOT / "bom/whole_house.py")
wh = importlib.util.module_from_spec(s)
s.loader.exec_module(wh)
ROWS = wh.rows()


def test_every_line_once_with_state_and_owner():
    assert len({r["id"] for r in ROWS}) == len(ROWS) == 44 + len(wh.DATA["new"])
    assert all(r["state"] in wh.STATES and r["owner"] in wh.DATA["owners"] and r["from"] for r in ROWS)


def test_no_product_means_none_named():
    assert all((r["state"] == "none") == (not r["part"]) and not (r["state"] == "none" and r["price"]) for r in ROWS)


def test_every_figure_has_its_label_and_every_price_a_page():
    for r in ROWS:
        assert bool(r["mass_kg"]) == bool(r["mass_label"]), r["id"]
        assert not r["price"] or r["price_label"], r["id"]
        assert not r["price"] or r["currency"] or "currency not shown" in r["note"], r["id"]
        if r["price_label"] == "SOURCED":
            assert r["link"].startswith("https://") and r["read"], r["id"]


def test_differences_point_to_lines():
    ids = {r["id"] for r in ROWS}
    assert all(set(x["ids"]) <= ids and x["owner"] in wh.DATA["owners"] for k in ("weight", "price") for x in wh.DATA["differ"][k])


def test_files_are_up_to_date():
    assert (wh.HERE / "whole-house.md").read_text(encoding="utf-8") == wh.page()
    assert (wh.HERE / "whole-house.csv").read_text(encoding="utf-8") == wh.table()
