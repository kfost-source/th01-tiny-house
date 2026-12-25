# SPDX-License-Identifier: GPL-3.0-or-later
"""The smoke script must agree with a closed hand formula, and the fire report with the script. Says nothing about whether the inputs are right."""
import re, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import escape as E  # noqa: E402

RESULTS = (ROOT / "sim/fire/results.txt").read_text(encoding="utf-8"); REPORT = (ROOT / "reports/gate-3/fire-and-escape.md").read_text(encoding="utf-8")
ROWS = {tuple(c[:3]): c for c in ([x.strip() for x in q.split("|")] for q in RESULTS.split("\n4 TIME")[1].split("\n5 ")[0].splitlines()) if len(c) == 15}


@pytest.mark.parametrize("area,head,alpha", [(15.29, 1.68, .0469), (16.58, 1.19, .0469), (16.58, 1.0, .01172)])
def test_layer_matches_the_hand_formula(area, head, alpha):
    got = E.run([[area, 1, 0, 2.44]], alpha, 0, [head], free=1, swell=False, dt=.02, end=150)["layer"][0][0]
    assert got == pytest.approx(E.hand_formula(area, 2.44, head, alpha), rel=.03)


def test_escape_sum_by_hand():
    w = E.I["houses"]["bumper"]["ways"]["far bed window"]      # wake 15, partner 5, crawl 2.4, open 10, ladder 5, climb 10, down 5.99, climb 10, down 5.99
    assert E.escape(w) == pytest.approx((63.39, 69.38), abs=.01)


@pytest.mark.parametrize("house", list(E.I["houses"]))
def test_results_are_the_script_s(house):
    r = E.best(house, "kitchen", "bed"); c = ROWS[house, "kitchen", "bed"]
    assert [f"{r[k]:.0f}" for k in ("alarm", "left", "out", "ground", "need")] == [c[4], c[9], c[10], c[11], c[12]]


def test_report_matches_results():
    assert len(ROWS) == 25      # 24 cases and the heading
    for fire in E.I["fires"]:
        a, b = ROWS["gooseneck", fire, "bed"], ROWS["bumper", fire, "bed"]
        assert f"| {fire} | {a[9]} / {a[10]} | {b[9]} / {b[10]} | {a[12]} / {b[12]} |" in REPORT, fire
    assert all(c[14] == "NO" for c in ROWS.values() if c[0] != "house")
    d = [re.search(rf"growth {g}: .*difference (\d+)", RESULTS)[1] for g in E.I["growth"]]; assert " / ".join(d) in REPORT
