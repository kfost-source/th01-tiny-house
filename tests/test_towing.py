# SPDX-License-Identifier: GPL-3.0-or-later
import sys
from pathlib import Path
import pytest
np = pytest.importorskip("numpy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sim" / "towing"))
import linear as L  # noqa: E402
from loads import I, P, axle_for, cases, props  # noqa: E402
A = "A travel water, cargo in place"


def test_masses_match_the_budget():
    s = lambda k: sum(v["value"] for v in P[k].values())
    assert props(cases()[A], 5.3)["m"] == pytest.approx(s("mass_budget") + s("load_budget"))


def test_tongue_by_moments_about_the_axle():
    t = props([(1000, 4.0, 1, 0), (500, 6.0, 1, 0)], 5.0)
    assert t["tongue"] == pytest.approx((1000 * 1.0 - 500 * 1.0) / 5.0)


def test_axle_solver_gives_the_asked_share():
    it = cases()[A]
    assert props(it, axle_for(it, 0.118))["frac"] == pytest.approx(0.118)


def test_published_critical_speed():
    assert L.critical_speed(L.published()) == pytest.approx(I["published"]["critical_speed"], rel=0.03)


def test_endless_truck_matches_hand_formula():
    t = props(cases()[A], 5.3); r = L.rig(t, 5.3, relax=False, aero=False); r["m1"] *= 1e6; r["J1"] *= 1e6
    r["trailer_axles"] = [(5.3, sum(c for _, c in r["trailer_axles"]))]
    assert L.sway(r, 29.17)[0] == pytest.approx(L.hand(t, 5.3, 29.17)[0], rel=0.01)


def test_rear_cargo_is_worse():
    z = {k: L.sway(L.rig(props(v, 5.3), 5.3), 29.17)[0] for k, v in cases().items()}
    assert z["U2 all cargo at the rear wall"] < 0.4 * z[A]


def test_chrono_agrees_with_the_linear_model():
    """Guards the review finding: slip must be taken at road height, or roll adds false damping."""
    import json
    c = json.loads((Path(L.__file__).parent / "results" / "results.json").read_text(encoding="utf-8"))["cases"]
    assert all(abs(v["chrono_small"] - v["linear"]) < 0.02 for v in c.values())
