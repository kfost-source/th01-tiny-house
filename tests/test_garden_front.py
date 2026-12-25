# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden's front: fits its place, holds on paper, and the report prints the computed numbers."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "interior" / "front"))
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
    assert max(c["insert"].values()) <= 900      # N, the garden rack's own target for the wall


def test_report_prints_the_results():
    for r in SAVED["panes"].values():
        for t in (f"{r['kg']} kg", f"{r['leaf_kg']:.1f} kg", f"{r['heat_mj']} MJ", f"{r['usd']:,.0f}"):
            assert t in REPORT, t
    c = SAVED["panes"][CHOSEN]["checks"]
    for v in c["insert"].values():
        if v > 100: assert f"{v:.0f} N" in REPORT, v
    for v in c["reserve"].values(): assert f"| {v:.1f} |" in REPORT, v
