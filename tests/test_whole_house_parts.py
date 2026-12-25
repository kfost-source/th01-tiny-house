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
    # A line can be dropped ("out") before any product was named for it.
    assert all(r["part"] or r["state"] in ("none", "out") for r in ROWS)
    assert all(not r["part"] and not r["price"] for r in ROWS if r["state"] == "none")


def test_every_figure_has_its_label_and_every_price_a_page():
    for r in ROWS:
        assert bool(r["mass_kg"]) == bool(r["mass_label"]), r["id"]
        assert not r["price"] or r["price_label"], r["id"]
        assert not r["price"] or r["currency"] or "currency still to be shown" in r["note"], r["id"]
        if r["price_label"] == "SOURCED":
            assert r["link"].startswith("https://") and r["read"], r["id"]


def test_differences_point_to_lines():
    ids = {r["id"] for r in ROWS}
    assert all(set(x["ids"]) <= ids and x["owner"] in wh.DATA["owners"] for k in ("weight", "price") for x in wh.DATA["differ"][k])


def test_offers_point_to_lines_and_name_a_doubt():
    ids = {r["id"] for r in ROWS}
    for x in wh.OFFERS:
        assert set(x) <= {"line", "fits", "part", "values", "kg", "price", "stock", "link", "but", "verdict"} and x["line"] in ids, x["part"]
        assert x["fits"] in wh.FITS and x["but"] and x["values"] and x["price"], x["part"]


def test_files_are_up_to_date():
    assert (wh.HERE / "whole-house.md").read_text(encoding="utf-8") == wh.page()
    assert (wh.HERE / "candidates.md").read_text(encoding="utf-8") == wh.offers()
    assert (wh.HERE / "whole-house.csv").read_text(encoding="utf-8") == wh.table()


def test_parts_at_risk_have_a_second_choice_or_say_none():
    ids = {r["id"] for r in ROWS}
    for x in wh.RISK["rows"]:
        assert (not x["line"] or x["line"] in ids) and x["risk"] in wh.RISKS and x["hurts"] in wh.HURTS and x["second"] and x["change"], x["part"]
    assert {"N-01", "T-02", "E-07", "W-04"} <= {x["line"] for x in wh.RISK["rows"]}
