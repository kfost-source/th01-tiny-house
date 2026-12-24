# SPDX-License-Identifier: GPL-3.0-or-later
"""The heat solver must match a published case, a cold bridge must be caught, and the chosen joints must stay above the dew point (SYS-005)."""
import json, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "sim/shell-joints"), str(ROOT / "params")]
import heat as H  # noqa: E402
import joints as J  # noqa: E402


def test_solver_matches_the_published_case():
    got, q = H.iso_case_2()
    assert all(abs(a - b) < .1 for a, b in got.values()) and abs(q - 9.5) < .05


def test_plain_wall_is_exact():
    r = H.solve([(0, 135, 0, 100, "f"), (-20, 0, 0, 100, H.OUT), (135, 160, 0, 100, H.IN)], dict(f=.034), {H.IN: .13, H.OUT: .04}, {H.IN: 21., H.OUT: -10.})
    assert r["air"][H.IN]["q"] / .1 == pytest.approx(31 / (.17 + .135 / .034), rel=1e-9)


@pytest.mark.parametrize("group", list(J.JOINTS))
def test_chosen_joints_stay_dry(group):
    rsi = .13 if group in J.GLASSY else .25
    r = J.run((group, J.CHOSEN[group], rsi, *J.MESH[J.JOINTS[group][J.CHOSEN[group]][2]], False))
    assert r["t_min"] >= J.dew(J.T_IN, J.RH) and abs(r["heat_balance"]) < 1e-3
    old = next(q for q in json.loads((ROOT / "sim/shell-joints/joints.json").read_text(encoding="utf-8"))["rows"] if q["joint"] == group and q["build"] == J.CHOSEN[group] and q["rsi"] == rsi)
    assert abs(old["t_min"] - r["t_min"]) < .01        # the stored map belongs to the present sizes


def test_a_metal_edge_is_caught():
    assert J.run(("wall to floor", "aluminium", .13, 8, 1.0, False))["t_min"] < J.dew(J.T_IN, J.RH)
