# SPDX-License-Identifier: GPL-3.0-or-later
"""The blast sum: agrees with the rule's short form, and the report shows its figures. Says nothing about a real blast."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import blast as X  # noqa: E402
TEXT = (ROOT / "reports/gate-3/blast-vent.md").read_text(encoding="utf-8"); P = X.I["places"]


def test_against_the_short_form(monkeypatch):
    """C = 0.0223 x burning velocity x turbulence, for gases near 8 bar."""
    p = P["A1"]; monkeypatch.setitem(X.I["gas"], "high", {"su": .46, "pmax": 8.0})
    assert X.needed(p, "high", .1, True) == pytest.approx(.0223 * .46 * X.turbulence(p, .46, .1, True) * X.surface(p["inside"]) / .1 ** .5, rel=.06)


def test_a_bigger_opening_helps_and_packs_do_not():
    a = [X.pressure(P[k], "high", True) for k in ("A0", "A2", "A1")]; assert a == sorted(a)
    assert X.pressure(P["A0"], "high", False) < X.pressure(P["A0"], "high", True)
    assert X.flow(2, 200) == pytest.approx(4 * X.flow(1, 200))


def test_clear_openings():
    w, h, d = X.I["pack"]; assert P["A1"]["open"] == pytest.approx(.92 * .57 - 2 * h * 3 * d, abs=.003); assert P["C1"]["open"] == pytest.approx(1.492 * .471 - 3 * w * h, abs=.003)


def test_report_and_output():
    assert (ROOT / "sim/fire/blast.txt").read_text(encoding="utf-8") == X.report()
    f = lambda k: "{:.1f} to {:.1f}".format(X.pressure(P[k], "low", True), X.pressure(P[k], "high", True))
    for k in ("A1", "A2", "B", "C1"): assert f(k) in TEXT, k
    assert "| 4 | {:,.0f} | {:.0f} | {:.0f} |".format(*(X.flow(4, a) for a in (80, 200, 400))) in TEXT
