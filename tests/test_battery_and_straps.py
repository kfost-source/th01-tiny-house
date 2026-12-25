# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand checks of the battery notch beside the ground straps (sim/battery-and-straps/near.py) and of what the report quotes."""
import csv, importlib.util, math
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / "sim/battery-and-straps"
spec = importlib.util.spec_from_file_location("near", D / "near.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
TEXT = (ROOT / "reports/gate-4/battery-and-straps.md").read_text(encoding="utf-8")


def test_strap_runs_through_the_unit_only_behind_the_wheels():
    assert S.strap_at(S.BAR["y"]) == pytest.approx(0.615, abs=0.01) and S.strap_at(S.OUT) == 0
    assert [S.blocked(p) for p in S.PLACES] == [True, True, False] and S.gap("ahead of the wheels") == pytest.approx(6.6825 - 4.56, abs=0.03)


def test_rear_strap_balances_round_the_front_one():
    t = S.rear_strap("ahead of the wheels"); h = S.heavier("as counted until now")
    assert t * (math.cos(math.radians(40)) + 0.17 * math.sin(math.radians(40))) * (4.56 - 1.97) == pytest.approx(h["wheels"] * (5.67 - 1.97) + h["legs"] * (2.35 - 1.97), rel=1e-3) and t < 14000


def test_tripod_foot_and_tyre():
    assert S.foot_and_tyre(7.10) == pytest.approx(7.10 - 0.779 - 0.225 - 6.51, abs=0.01) or S.foot_and_tyre(7.10) == pytest.approx(1.057 - 0.225 - 1.13, abs=0.01)
    assert all(S.foot_and_tyre(x, True) > 0 for x in (7.10, 6.815, 4.56, 3.89)); w = S.turned_legs(); a = [math.radians(v) for v in (82, 190, 300)]
    assert sum(w) == pytest.approx(1, abs=0.011) and abs(sum(p * math.cos(q) for p, q in zip(w, a))) < 0.01 and abs(sum(p * math.sin(q) for p, q in zip(w, a))) < 0.01 and max(w) * 3 < 1.5


def test_weights_are_put_back():
    state = lambda: (S.N.HITCH, dict(S.N.KG), S.R.N.HITCH, dict(S.R.N.KG), S.H.KG); before = state(); S.heavier("notches, lean"); assert before == state()


def test_front_legs_by_hand():
    assert S.heavier("notches, first count")["front_kg"] == pytest.approx((5200 + 78) * 5.67 * 0.193 / (5.67 - 2.35), abs=2)


def test_report_quotes_the_script():
    row = lambda start: next(x for x in TEXT.splitlines() if x.startswith(start)); h = [S.heavier(c) for c in S.CASES]
    assert all(f"{x['front_kg']:,}" in row("| On the front legs") for x in h) and all(f"{x['lost'] / 1000:.1f}" in row("| Middle strap") for x in h) and all(f"{x['front'] / 1000:.1f}" in row("| Front strap") for x in h)
    assert all(str(x["lost_limit"]) in row("| It passes") and f"{x['dry']} / {x['ribs']} / {x['wet']}" in row("| Pads hold") for x in h)
    for start, p in (("| 7,100", "rear as planned"), ("| 6,815", "between"), ("| **4,560", "ahead of the wheels")): assert f"{S.rear_strap(p) / 1000:.1f} kN" in row(start) and f"{S.gap(p):.1f}" in row(start)


def test_results_are_fresh():
    with open(D / "results.csv", encoding="utf-8") as f: assert [tuple(r) for r in csv.reader(f)][1:] == [tuple(str(v) for v in r) for r in S.rows()]
    assert (D / "near.svg").read_text(encoding="utf-8") == S.svg()
