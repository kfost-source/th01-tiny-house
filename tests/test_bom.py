# SPDX-License-Identifier: GPL-3.0-or-later
"""Form and sums of the parts list. Does not check that a price is still true."""
import csv
import re
from pathlib import Path

BOM = Path(__file__).parents[1] / "bom"
ROWS = list(csv.DictReader((BOM / "parts.csv").open(encoding="utf-8")))
TEXT = (BOM / "README.md").read_text(encoding="utf-8")


def diff(row):
    return (float(row["mass_kg"]) - float(row["design_kg"])) * int(row["quantity"])


def test_ids_are_unique_and_counted():
    assert len({r["id"] for r in ROWS}) == len(ROWS) == 44
    assert "44 lines" in TEXT


def test_every_figure_has_label_link_and_date():
    for r in ROWS:
        assert r["function"] and r["part"] and int(r["quantity"]) > 0, r["id"]
        assert bool(r["price"]) == (r["price_label"] in ("SOURCED", "ASSUMED")), r["id"]
        assert bool(r["mass_kg"]) == bool(r["mass_label"]) == bool(r["mass_basis"]), r["id"]
        assert not r["design_kg"] or r["design_source"], r["id"]
        if r["price"]:
            assert r["link"].startswith("https://") and r["read"], r["id"]
        if r["mass_basis"]:
            assert r["mass_basis"] in ("net", "shipping", "not stated"), r["id"]


def test_the_total_in_the_text_is_the_sum():
    dollars = [r for r in ROWS if r["price"] and r["currency"] == "USD" and r["id"] != "E-04"]
    total = sum(float(r["price"]) * int(r["quantity"]) for r in dollars)
    stated = float(re.search(r"About \$([\d,]+) for the (\d+) lines", TEXT)[1].replace(",", ""))
    assert abs(total - stated) < 50
    assert f"the {len(dollars)} lines with a price" in TEXT


def test_the_differences_in_the_text_are_the_sums():
    by_id = {r["id"]: r for r in ROWS}
    for key, stated in {"E-03": 4.05, "K-01": 3.0, "C-07": 4.2, "W-02": 1.7, "C-05": -6.4, "C-04": -3.2, "W-12": -1.4, "E-07": -1.4}.items():
        assert abs(diff(by_id[key]) - stated) < 0.05, key
    assert abs(diff(by_id["C-01"]) + diff(by_id["C-02"]) - 14.5) < 0.05


def test_every_part_named_in_the_text_exists():
    assert set(re.findall(r"\b[A-LN-Z]-\d\d\b", TEXT)) <= {r["id"] for r in ROWS}
