# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden's front: fits its place, holds on paper, and the report prints the computed numbers."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "interior" / "front"))
import combined as X  # noqa: E402
import front as F  # noqa: E402

REPORT = (ROOT / "reports" / "gate-2" / "garden-front.md").read_text(encoding="utf-8")
SAVED = json.loads((ROOT / "interior" / "front" / "results.json").read_text(encoding="utf-8"))
CHOSEN = F.C["chosen"]


def test_saved_results_are_current():
    for n in F.C["panes"]:
        assert round(sum(r[1] * r[2] for r in F.parts(n)), 1) == SAVED["panes"][n]["kg"]


def test_stands_clear_of_the_rack():
    assert F.C["place"]["y"][0] > 800 and F.C["place"]["beams_z"][0] >= 543


def test_openings():
    s = F.sizes()
    assert s["two_open"] > 700 and s["air_low_cm2"] >= 1000


def test_holds_on_the_road():
    c = F.checks(CHOSEN)
    assert min(c["reserve"].values()) >= F.C["factor"]
    assert c["leaf_reserve"] >= F.C["factor"]
    assert max(c["one_pin"].values()) <= 150
    assert max(c["insert"].values()) <= 900      # N, the simple sum; combined.py gives the bolts


def test_report_prints_the_results():
    for r in SAVED["panes"].values():
        for t in (f"{r['kg']} kg", f"{r['leaf_kg']:.1f} kg", f"{r['heat_mj']} MJ", f"{r['usd']:,.0f}"):
            assert t in REPORT, t
    c = SAVED["panes"][CHOSEN]["checks"]
    for v in c["insert"].values():
        if v > 100: assert f"{v:.0f} N" in REPORT, v
    for v in c["reserve"].values(): assert f"| {v:.1f} |" in REPORT, v


ALL = json.loads((ROOT / "interior" / "front" / "combined.json").read_text(encoding="utf-8"))
NOW, HURT = "posts with 1/8 in walls", "as chosen, one end of a post without hold"


def test_small_frame_agrees_with_hand_sums():
    f = X.Front(F.C["tube"], 1.0, "hinged", False)
    f.solve((0, 0, 1))
    assert abs(f.r[2::6].sum() + f.f[2::6].sum()) < 1e-3      # what goes in comes out
    n, e = [f.beams[1][i] for i in (0, X.PARTS // 2)], F.checks(CHOSEN)
    sag = abs(f.u[6 * n[1] + 2] - f.u[6 * n[0] + 2])
    assert .9 < sag / e["sag_mm"]["upper"] < 1.3
    x = f.solve((0.8, 0, 0))["post"]
    assert .5 < 2 * x / e["stress"]["one post alone, 0.8 g along the house"] < 1.5


def test_holds_all_directions_at_once():
    now = X.worst(F.C["tube"])
    assert now["reserve"] == ALL[NOW]["reserve"] and now["floor_bolt_n"] == ALL[NOW]["floor_bolt_n"]      # saved file is current
    assert min(now["reserve"].values()) >= 2 and min(ALL[HURT]["reserve"].values()) >= F.C["factor"]
    for r in ALL.values():
        for v in r["reserve"].values(): assert f"{v:.2f}" in REPORT, v
    k = F.C["factor"] / 1000
    assert f"{k * now['floor_bolt_n']['value']:.1f} kN" in REPORT
