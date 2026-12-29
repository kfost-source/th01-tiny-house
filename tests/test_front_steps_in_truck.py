# SPDX-License-Identifier: GPL-3.0-or-later
"""The truck bed with the front steps: nothing overlaps, and the page prints the tightest places (DEC-084)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sim" / "loading"))
import front_steps as F  # noqa: E402


def test_fits_and_page():
    r = F.study(); page = (ROOT / "reports/gate-2/plan-5-places.md").read_text(encoding="utf-8")
    assert not r["faults"] and min(r["spare_mm"].values()) >= 0 and r["rack_kg"] <= F.RACK_LIMIT
    assert all(f"{v} mm" in page for v in sorted(r["spare_mm"].values())[:2])


def test_the_check_sees_an_overlap():
    b = F.boxes(); b["table, folded, on edge"][0] = [-1300, -1234]; assert F.L.truck_faults(b)


def test_the_owners_picture_is_current():
    import truck_with_steps as T
    assert T.OUT.read_text(encoding="utf-8") == T.draw() and f"({T.total():.0f} kg)" in (ROOT / "handbook/routines/8-packing-the-truck.md").read_text(encoding="utf-8")


def test_front_flight_is_counted_once():
    sys.path.insert(0, str(ROOT / "sim/door-steps")); import steps as S
    parts = F.NEW["front steps, folded, on the spare wheel"][2] + F.RACK["handrail posts and tube, front flight"] + F.NEW["four foot panels of both flights, on the wheel box"][2] / 2
    assert abs(parts - S.weights()["one flight, all of it"]) < .1
