# SPDX-License-Identifier: GPL-3.0-or-later
"""The comparison page for the owner says what the counted table says."""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DAYS = dict(zip(range(1, 13), (31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)))
PAGE = (ROOT / "reports/gate-1/food-without-a-hookup.md").read_text(encoding="utf-8")


def table():
    year = defaultdict(lambda: [0.0, 0.0, 0.0])
    for r in csv.DictReader(open(ROOT / "garden/own_power_options.csv", encoding="utf-8")):
        y, d = year[r["option"], r["city"]], DAYS[int(r["month"])]
        y[0] += float(r["grams"]) * d / 365.25; y[1] += float(r["days"]) * d; y[2] += float(r["outside_kwh_day"]) * d
    out = defaultdict(list)
    for (o, _), v in year.items(): out[o].append(v)
    return out


def test_page_follows_the_table():
    T = table()
    for way in ("1", "2a", "2b", "3a", "3b", "3c", "4a", "4b", "4c"):
        line = next(x for x in PAGE.splitlines() if re.match(rf"\| (\*\*)?{way}\. ", x) and x.count("|") == 8)
        cell = [c.strip() for c in line.split("|")[1:-1]]; g, d, k = zip(*T[way])
        assert len(g) == 5
        assert abs(float(cell[1]) - sum(g) / 5) <= .51 and abs(float(cell[4].split()[0]) - sum(d) / 5) <= .51, line
        assert abs(float(cell[6].replace(",", "")) - sum(k) / 5) <= 5.1, line


def test_order_behind_the_recommendation():
    m = {o: sum(x[0] for x in v) / len(v) for o, v in table().items()}
    assert max(m["1"], m["3a"], m["3b"]) < 50 < m["2a"] < m["4b"] < m["part garden, post all year"] < m["full garden, post all year"]
    assert min(x[1] for x in table()["house without a garden, savings"]) > 100
