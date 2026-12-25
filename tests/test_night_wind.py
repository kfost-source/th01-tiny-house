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


def test_report_quotes_the_script():
    n = lambda v: f"{v:.1f}"; g = N.GRIP
    for s in (f"{n(N.tips(P))} / {n(N.tips(P, ball=True))} m/s", f"on its tyres | {n(N.worst(P))} |", f"{n(N.slides(P, g['dry, hard']))} / {n(N.slides(P, g['dry, hard'], False))}", f"{n(N.slides(P, g['wet grass']))} / {n(N.slides(P, g['wet grass'], False))}", f"{n(N.slides(P, g['ice']))} / {n(N.slides(P, g['ice'], True, 4))}", f"error gives {N.margin()}", f"Ours: {N.tips(P, safe=1):.0f}.", f"{N.water():,.0f} kg", "{} to {} stakes of {:.0f} kg".format(*N.stakes()), *("{} to {}%".format(*N.COUNTED[k]) for k in (7,)), f"{N.COUNTED[11][0]} to {N.COUNTED[11][1]}% under 11", f"about {n(N.leg_side(15) / 1000)} kN at 15 m/s, {n(N.leg_side(22) / 1000)} at 22", "take {:.0f}% of the wind but only {:.0f}% of the weight".format(100 * N.split(N.area()[2])[1], 100 * N.split(5.67 * .81)[1])): assert s in TEXT, s


def test_results_are_fresh():
    with open(ROOT / "sim/night-wind/results.csv", encoding="utf-8") as f: assert [tuple(r) for r in list(csv.reader(f))[1:]] == [tuple(map(str, r)) for r in N.rows()]


def test_shell_table_takes_seven_off():
    """Shell's real gusts and the forecasts beside them in the report: 7 m/s less, and never more than a real 22."""
    import re
    text = (Path(__file__).resolve().parents[1] / "reports/gate-4/anchors-or-not.md").read_text(encoding="utf-8"); part = text.split("## Shell's first sums")[1].split("\n## ")[0]; seen = 0
    for line in part.splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) == 5 and re.match(r"^\d", cells[2]):
            real, told = (re.split(r" / | to ", c) for c in (cells[2], cells[3])); assert [min(int(v), 22) - 7 for v in real] == [int(v) for v in told], line; seen += 1
    assert seen == 6


def test_rear_on_jacks():
    """Rear held by jacks at x 7.0 instead of the wheels: load of each, and tipping over feet 0.75 m from the middle."""
    a, z, x, roof = N.area(); share = (N.WHEEL["x"] * 0.81 - 2.35) / (7.0 - 2.35); kg = 5200; assert kg * share * 9.81 / 2 == pytest.approx(12300, abs=150)
    far = lambda g: ((kg * 9.81 - 0.6125 * g * g * 1.5 * 1.3 * roof) / 2 + 0.6125 * g * g * 1.5 * 2 * a * z / 1.5) * share; assert round(far(15), -3) == 16000 and round(far(22), -3) == 21000
    s = math.radians(1); assert N.speed(kg * 9.81 * (0.70 * math.cos(s) - z * math.sin(s)) / 1.5 / (2 * a * z + 1.3 * roof * 0.70)) == pytest.approx(19.9, abs=0.1)
    assert kg * (1 - share) / 2 * 9.81 / 0.25 / 1000 == pytest.approx(53, abs=1)


def test_rule_table_stays_within_shell():
    """Each step of the rule plus 7 m/s is no more than shell's reviewed real gust for that ground, all straps holding."""
    rows = [l for l in TEXT.split("## Shell's first sums")[0].splitlines() if l.startswith("| **up to")]; top = lambda l: int(l.split("up to ")[1].split(" ")[0])
    assert [top(l) for l in rows] == [3, 6, 11, 13] and 3 + 7 <= 10 and 6 + 7 <= 13.5 and 11 + 7 <= 18 and 13 + 7 <= 20      # shell's reviewed limits, 2026-12-25: wet / dry, wheels and legs only; wet / dry, six straps
    assert "1 degree" in rows[2].split("|")[3] and "nobody sleeps" in rows[3].split("|")[3]
