# SPDX-License-Identifier: GPL-3.0-or-later
"""The low bed page prints the computed places."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "interior" / "lowbed"))
import lowbed as L  # noqa: E402


def test_page_prints_the_places():
    page = (ROOT / "reports" / "gate-2" / "low-bed.md").read_text(encoding="utf-8")
    p, saved = L.places(), json.loads((ROOT / "interior" / "lowbed" / "results.json").read_text(encoding="utf-8"))
    for k, q in p.items():
        assert saved[k]["hob"] == round(q["hob"]) and f"{q['long']:,}" in page
        for v in (q["beside"], q["hob"]): assert f"{v:.0f} mm" in page
    assert p["B"]["spare"] == p["C"]["spare"] == 76 and "76 mm to spare" in page
    assert p["A"]["at_the_hob"] == -28 and p["B"]["over_head"] == 940 and f"{p['B']['to_glass_door']:,} mm" in page
