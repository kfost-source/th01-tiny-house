# SPDX-License-Identifier: GPL-3.0-or-later
"""Nights without ground anchors: hand sums against simple checks, and the report quotes the script."""
import csv, importlib.util, math
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("night", ROOT / "sim/night-wind/night.py"); N = importlib.util.module_from_spec(spec); spec.loader.exec_module(N)
TEXT = (ROOT / "reports/gate-4/anchors-or-not.md").read_text(encoding="utf-8"); P = N.KG["people"]


def test_tipping_by_hand():
    q = N.AIR / 2 * N.tips(P, safe=1, ball=True) ** 2; a, z, _, roof = N.area(); half = 1.01 * 0.81
    assert P * 9.81 * half == pytest.approx(q * (2.0 * a * z + 1.3 * roof * half), rel=1e-6)


def test_what_must_be_worse_is_worse():
    assert N.worst(P, True) < N.worst(P) < N.tips(P) and N.tips(P, ball=True) < N.tips(P); assert N.tips(N.KG["empty"]) < N.tips(P)
    s = [N.slides(P, g) for g in N.GRIP.values()]; assert s == sorted(s, reverse=True)
    for g in N.GRIP.values(): assert N.slides(P, g, False) < N.slides(P, g) and N.slides(P, g, True, 4) < N.slides(P, g)


def test_rule_leaves_the_margin():
    r = N.rule(); assert r["wet"][0] == 7 and r["dry"][0] == 10 and r["wet"][1] <= r["dry"][1]
    for k in r: assert r[k][0] + N.margin() <= min(N.SHELL[k], N.worst(P), N.slides(P, N.GRIP[{"dry": "dry, hard", "wet": "wet grass"}[k]], False, 1.0))
    for k, (low, _) in r.items(): assert f"up to {low} m/s" in TEXT


def test_report_quotes_the_script():
    n = lambda v: f"{v:.1f}"; g = N.GRIP
    for s in (f"{n(N.tips(P))} / {n(N.tips(P, ball=True))} m/s", f"on its tyres | {n(N.worst(P))} |", f"**{n(N.slides(P, .5, False, 1.0))} / {n(N.slides(P, .3, False, 1.0))}**", f"{n(N.slides(P, g['dry, hard']))} / {n(N.slides(P, g['dry, hard'], False))}", f"{n(N.slides(P, g['wet grass']))} / {n(N.slides(P, g['wet grass'], False))}", f"{n(N.slides(P, g['ice']))} / {n(N.slides(P, g['ice'], True, 4))}", f"error gives {N.margin()}", f"Ours: {N.tips(P, safe=1):.0f}.", f"{N.water():,.0f} kg", "{} to {} stakes of {:.0f} kg".format(*N.stakes()), *("{} to {}%".format(*N.COUNTED[k]) for k in (7,)), f"{N.COUNTED[11][1]}% of nights", f"about {n(N.leg_side(15) / 1000)} kN at 15 m/s, {n(N.leg_side(22) / 1000)} at 22", "take {:.0f}% of the wind but only {:.0f}% of the weight".format(100 * N.split(N.area()[2])[1], 100 * N.split(5.67 * .81)[1])): assert s in TEXT, s


def test_results_are_fresh():
    with open(ROOT / "sim/night-wind/results.csv", encoding="utf-8") as f: assert [tuple(r) for r in list(csv.reader(f))[1:]] == [tuple(map(str, r)) for r in N.rows()]
