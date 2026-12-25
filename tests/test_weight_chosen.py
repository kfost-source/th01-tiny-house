# SPDX-License-Identifier: GPL-3.0-or-later
"""The weight list of the chosen gooseneck and its odds, DEC-028."""
import csv, sys
from pathlib import Path
import numpy as np, pytest
HERE = Path(__file__).resolve().parent.parent / "sim/weight/chosen"; sys.path.insert(0, str(HERE))
import weights as W  # noqa: E402


def test_every_range_holds_its_likely_weight():
    assert all(0 <= v[1] <= v[2] <= v[3] and v[0] and v[4] and v[5] for v in W.I.values())
    assert all(k[0] >= k[1] >= k[2] for k in (v["kg"] for v in [*W.D["plan"].values(), *W.D["steps"].values()]))


def test_written_list_is_the_list():
    rows = list(csv.DictReader((HERE / "control.csv").open(encoding="utf-8"))); assert sum(float(r["likely_kg"]) for r in rows) == pytest.approx(sum(v[2] for v in W.I.values())), "run weights.py again"


def test_middle_by_hand():
    third = sum(sum(v[1:4]) / 3 for n, v in W.I.items() if n != "chassis") + W.I["chassis"][2] - sum(sum(v["kg"]) / 3 for v in W.D["plan"].values())
    assert W.judge(W.draws([[], False]))["middle"] == pytest.approx(third, abs=8)


def test_check_is_stricter_and_30_kg_cost_odds():
    y = W.draws([[], False]); a, b = W.judge(y), W.judge(y + 30); assert a["passes"] < a["under"] and b["passes"] < a["passes"] and a["slips"] < .005
    assert W.judge(np.full(W.N, 5556.5))["passes"] == pytest.approx(.5, abs=.01)


def test_owner_choice_stays():
    names = " ".join(W.D["plan"]); assert "120 of 270" in names and not any(w in names for w in ("battery", "roof", "window", "garden water"))
    assert W.truck() * W.LB <= W.D["truck"]["sticker_lb"]


def test_frame_list_and_balance():
    import balance as B, frame as F
    assert sum(r[1] for r in F.R) == pytest.approx(1543, abs=.2) and all(r[2] <= r[1] <= r[3] for r in F.R)
    r = B.house(); m = sum(q[0] for q in r); assert .19 < B.share(r) < .23 and B.share(r) * m < W.D["hitch"]["limit"]
    assert B.share([(1000, 0)]) == pytest.approx(1) and B.share([(1000, B.AXLE)]) == 0


def test_panels_by_area():
    import skin_panels as Q
    assert 60 < sum(Q.areas().values()) < 72 and 600 < Q.total() < 650
    wall = Q.areas()["wall"]; assert abs(wall + sum(x * y for x, y in Q.OPEN.values()) - 43.3) < .5       # by hand: 24.7 + 5.9 + 6.8 + 3.2 + 2.7
