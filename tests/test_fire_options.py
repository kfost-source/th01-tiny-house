# SPDX-License-Identifier: GPL-3.0-or-later
"""The options sum must start from the first study, behave the right way round, and match its own output and report. Says nothing about whether the inputs are right."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import escape as E  # noqa: E402
import options as X  # noqa: E402

TXT = (ROOT / "sim/fire/options.txt").read_text(encoding="utf-8"); REPORT = (ROOT / "reports/gate-3/fire-options.md").read_text(encoding="utf-8")
SET = X.O["sets"]["4 bed door and slow bedding"]


@pytest.mark.parametrize("house", X.HOUSES)
def test_kind_case_is_the_first_study(house):
    a, b = X.case(house, "kitchen", "kind", ()), E.best(house, "kitchen", "bed")
    assert (a["left"], a["ground"]) == pytest.approx((b["left"], b["ground"]), abs=.3)


def test_hand_sums():
    assert X.leak_area(20) == pytest.approx(20 / 3600 / (.65 * 6.455), rel=.001)              # sqrt(2 x 25 / 1.2) = 6.455 m/s
    assert X.needed("bumper", X.LV["middle"], True)[1] == pytest.approx(20 + 2.4 + 10 + 7.6 + 1.437 / .3, abs=.01)
    assert X.reach_in_bed_space("bumper") < 1 and X.reach_in_bed_space("gooseneck") < 1


@pytest.mark.parametrize("house", X.HOUSES)
def test_leakier_or_later_is_never_better(house):
    t = lambda **k: X.behind_door(house, "kitchen", "middle", 10, **k)[0]
    assert t(leak=.001) > t(leak=.003) > t(leak=.0075) and t(flap=1e9) < t(flap=5)
    assert X.case(house, "bed", "middle", ("door",))["left"] < X.case(house, "bed", "middle", ())["left"]      # the door harms in a bed fire


def test_a_lost_way_never_counts():
    assert not any(X.ok(X.case(h, "bed", k, s)) for h in X.HOUSES for k in ("kind", "harsh") for s in X.O["sets"].values())


def test_output_and_report_match_the_script():
    for i, (house, short) in enumerate(zip(X.HOUSES, "GB")):
        c = {f: X.case(house, f, "middle", SET) for f in X.OUTSIDE}; left = " / ".join(f"{c[f]['left']:.0f}" for f in X.OUTSIDE)
        kg, usd, _, _ = X.weigh(SET, i); row = next(q for q in REPORT.splitlines() if q.startswith("| **4") and f"| {short} |" in q)
        assert left in row and f"{kg:.0f} kg" in row and f"${usd:,}" in row and f"**{X.worst(house, 'harsh', SET)['left']:.0f}**" in row
        k = c["kitchen"]; assert f"4 bed door and slow bedding | {house} | middle | {k['left']:.0f} / {k['ground']:.0f} / {k['need']:.0f} |" in TXT
        assert not any(X.ok(q) for q in c.values())


def test_door_kinds():
    a = {k: X.kind_leak("gooseneck", v) for k, v in X.O["door_kinds"].items()}
    assert 1e4 * a["sliding, seals all round"][0] == pytest.approx(43.05 / 6.7 * 3.77 / 3600 / (.65 * 6.455) * 1e4, rel=.02)      # the tested door's 25.34 cfm = 43.05 m3/h over 6.7 m
    for i, (h, s) in enumerate(zip(X.HOUSES, "GB")):
        k = X.kind_leak(h, X.O["door_kinds"]["sliding, seals all round"]); v = [f"{X.stands_open(h, 'middle', q, 10):.0f}" for q in k]
        row = next(r for r in REPORT.splitlines() if r.startswith("| **Sliding, seals")); assert f"{v[0]} to {v[1]}" in row.split("|")[3 + i]
        assert X.stands_open(h, "middle", .06, 10) > X.worst(h, "middle", ("alarms", "ladders"))["left"]
