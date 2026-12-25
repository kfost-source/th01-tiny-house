# SPDX-License-Identifier: GPL-3.0-or-later
"""Six ways to carry the batteries (sim/battery-box/ways.py): lever by hand and the claims of the report."""
import csv, importlib.util
from pathlib import Path
import pytest
_d = Path(__file__).parents[1] / "sim/battery-box"
_s = importlib.util.spec_from_file_location("battery_ways_sums", _d / "ways.py"); W = importlib.util.module_from_spec(_s); _s.loader.exec_module(W)


def test_hitch_by_hand_and_today_unchanged():
    assert W.hitch(*W.NOW[:1], (W.NOW[1],)) == pytest.approx(W.HITCH)
    assert W.hitch(408, W.FRONT) - W.HITCH == pytest.approx(408 * (3233 - 1050) / 5670 + 362 * 927 / 5670, abs=.5)


def test_ahead_of_the_wheels_breaks_the_21_percent():
    share = {k: W.hitch(b + e, xs) / (W.LIKELY - 362 + b + e) for k, (b, e, xs) in W.WAYS.items()}
    assert all(v > .21 for k, v in share.items() if not k.startswith("3 ")) and share["5 two Discover on carts, one carried ahead, one behind"] == pytest.approx(.220, abs=.001)


def test_less_battery_costs_little_food_but_the_dark_days():
    r = {(x["size"].split(",")[0], x["city"]): x for x in csv.DictReader(open(_d / "ways-energy.csv", encoding="utf-8"))}
    for c in ("Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"):
        assert 0 < float(r["six packs", c]["light_pct"]) - float(r["four packs or two Pytes", c]["light_pct"]) < 2
        assert int(r["four packs or two Pytes", c]["h72_moved_aged_pct"]) == 0 and int(r["six packs", c]["h72_loads_moved_pct"]) >= 99
