# SPDX-License-Identifier: GPL-3.0-or-later
"""The panel table of reports/gate-2/stronger-roof-panels.md must match panels.py, and today's panel must give the numbers of the roof mounts study."""
import csv, pathlib, sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "electronics/normal-days"))
import panels as N      # noqa: E402

ROWS = list(csv.DictReader(open(ROOT / "electronics/normal-days/panel-results.csv", encoding="utf-8"))); REP = (ROOT / "reports/gate-2/stronger-roof-panels.md").read_text(encoding="utf-8")
LINES = [[x.strip().strip("*") for x in l.split("|")[1:-1]] for l in REP.split("## The panels")[1].split("## How sure")[0].splitlines() if l.startswith("| ") and "| Size" not in l and "---" not in l]


def test_table_matches_the_sums():
    assert len(LINES) == len(ROWS) - 1      # the made-to-order panel stands in the answer only
    for q, r in zip(LINES, ROWS):
        f = lambda a, b: f"{float(r[a]):.2f} ({float(r[b]):.2f})"
        assert q[4] == f("if_test_17", "if_test_25") and q[5] == f("factor_17", "factor_25"), q[0]
        assert int(q[8]) == int(r["more_kg"]), q[0]
        if r.get("won"): assert q[9] == f"{r['won']} / {r['saved']}", q[0]


def test_sums_still_give_the_written_results():
    for r, s in zip(ROWS, N.table(lambda p: {})):
        for k in ("factor_17", "factor_25", "more_kg", "left_along", "left_skylight"): assert float(r[k]) == pytest.approx(float(s[k])), (r["panel"], k)


def test_todays_panel_is_the_one_of_the_mounts_study():
    h = N.hold(N.TODAY); assert h["1.7"] == pytest.approx(3.08, abs=.01) and h["2.5"] == pytest.approx(2.09, abs=.01); assert 6 * (N.TODAY["kg"] + N.mount_kg(N.TODAY)) == pytest.approx(85, abs=.6)


def test_no_frame_with_2400_pa_passes_however_many_clamps():
    for p in N.P:
        if p["made_as"] == "frame" and p["rear_pa"] == 2400: assert N.hold(p, 8) == N.hold(p, 29) and N.hold(p)["1.7"] < 1


def test_mounts_study_is_left_as_it_was():
    a = dict(N.M.P); N.mount_kg(N.P[3], 19); assert N.M.P == a
