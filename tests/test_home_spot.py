# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand checks of the home spot (sim/home-spot/spot.py) and of what its report quotes."""
import csv, importlib.util, math
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / "sim/home-spot"
spec = importlib.util.spec_from_file_location("spot", D / "spot.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
TEXT = (ROOT / "reports/gate-4/home-spot.md").read_text(encoding="utf-8")


def test_front_strap_by_hand():
    push, left = S.H.loads(22.0)[1]
    t = S.straps(22.0)["slide"]
    assert t * math.cos(S.LEAN) + S.GRIP * (left + t * math.sin(S.LEAN)) == pytest.approx(push, abs=2)


def test_front_eye_lost_balances_round_the_wheels():
    t = S.front_lost(22.0, 3.89); push, left = S.H.loads(22.0)[1]
    held = t * (math.cos(S.LEAN) + S.GRIP * math.sin(S.LEAN)) * (5.67 - 3.89) + S.GRIP * left * (5.67 - 2.35)
    assert held == pytest.approx(push * (5.67 - 2.35), rel=1e-3) and S.WORK < t < S.FAIL


def test_weight_of_the_house_is_put_back():
    before = S.H.KG; S.straps(22.0, "empty"); S.front_lost(22.0, 3.89, "empty"); assert S.H.KG == before == 5200


def test_limits():
    assert max(S.straps(S.limit()).values()) == pytest.approx(S.WORK, rel=0.01) and S.limit() > S.CAP and S.forecast() == 15


def test_strip_by_hand():
    weight = 6.0 * 0.70 * 0.45 * 2350 * 9.81
    assert S.strip(14000)["lift"] == pytest.approx(weight * 3.0 / (14000 * math.sin(math.radians(40)) * (7.55 - 1.97)), abs=0.01)
    assert min(S.strip(S.FAIL).values()) > 1.2 and S.strip(S.FAIL, gravel=False)["slide"] < 1 and S.strip(3 * S.WORK, spread=True)["roll"] < 1


def test_strip_stays_clear_of_the_tyres_and_holds_every_eye():
    b = S.STRIP; assert S.OUT + b["off"] - b["wide"] / 2 > 1.01 + 0.12 + 0.10
    assert all(b["x"][0] + 0.3 < x < b["x"][1] - 0.3 for x, _ in S.EYES.values()) and sum(2 if s == "both" else 1 for _, s in S.EYES.values()) == 6


def test_amounts_and_minutes():
    a = S.amounts(); assert a["concrete_m3"] == pytest.approx(3.78) and a["gravel_tons"] == pytest.approx(60 * 0.2 * 1900 / 907.2, abs=0.1)
    assert S.minutes() == dict(strange_lawn=146.0, here=35.0, leaving=18.0)


def test_report_quotes_the_script():
    c = list(S.cost().values()); money = lambda p: f"${p[0]:,.0f} to {p[1]:,.0f}"
    for part in (money(c[0][0]), money(c[1][0]), f"| {c[0][1]} | {c[1][1]}, then", f"{S.limit()} m/s", f"{S.pier('sand') / 1000:.1f} kN upward", f"{S.amounts()['concrete_yards']} cubic yards"): assert part in TEXT, part
    for g, bold in ((18.0, ""), (22.0, "**"), (25.0, ""), (45.0, "")):
        f = ".0f" if g == 45 else ".1f"; p, e = (max(S.straps(g, w).values()) / 1000 for w in ("people", "empty")); line = next(x for x in TEXT.splitlines() if x.startswith(f"| {bold}{g:.0f} m/s"))
        assert format(p, f) in line and format(e, f) in line
    for pull, water, start in ((14000, False, "| 14 kN on the"), (21000, False, "| 21 kN on the"), (14000, True, "| 14 kN, water")):
        line = next(x for x in TEXT.splitlines() if x.startswith(start)); assert all(f"{v - 1e-9:.1f}" in line for v in S.strip(pull, water).values()), line
    line = next(x for x in TEXT.splitlines() if x.startswith("| All three straps")); assert all(f"{v:.1f}" in line for v in S.strip(S.whole(22.0), spread=True).values()) and f"{S.whole(22.0) / 1000:.1f} kN" in line
    assert f"{S.limit(lost=True)} m/s, {S.limit('empty', lost=True)} for the empty" in TEXT


def test_results_are_fresh():
    with open(D / "results.csv", encoding="utf-8") as f: assert [tuple(r) for r in csv.reader(f)][1:] == [tuple(str(v) for v in r) for r in S.rows()]
    assert (D / "plan.svg").read_text(encoding="utf-8") == S.svg()
