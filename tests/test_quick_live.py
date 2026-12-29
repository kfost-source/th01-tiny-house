# SPDX-License-Identifier: GPL-3.0-or-later
"""reports/gate-3/quick-to-move-wiring.md says what electronics/power/quick_live.py gives."""
import subprocess, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/power")); import quick_live as Q
PAGE = (ROOT / "reports/gate-3/quick-to-move-wiring.md").read_text(encoding="utf-8")


def test_results_file_is_fresh():
    assert subprocess.run([sys.executable, str(ROOT / "electronics/power/quick_live.py")], capture_output=True, text=True, check=True).stdout == (ROOT / "electronics/power/quick_live.md").read_text(encoding="utf-8")


def test_own_power_has_no_way_back_through_soil_and_a_post_has():
    for e in (Q.STRAPS, Q.LEGS):
        assert Q.through("own power, live wire on the frame", e) == 0 and Q.bared(Q.SUN, e) > 200
        assert all(Q.frame_v(c, e) > 12 and Q.through(c, e) > 100 for c in ("post earth broken, live wire on the frame", "post earth itself live"))
    assert "| **89** | **176** | 113 / 224 |" in PAGE and "| **113** | **226** | 119 / 237 |" in PAGE and "| **18 to 94** | **34 to 187** | 61 to 116 / 111 to 230 |" in PAGE and "| **17 to 93** | **34 to 184** | 60 to 114 / 109 to 226 |" in PAGE


def test_a_torn_lead_in_the_soil_makes_own_power_dangerous_too():
    c = "own power, bared roof plus touches soil"; assert Q.through(c, Q.STRAPS, 100) > 30 and Q.through(c, Q.STRAPS, 5) > 180 and Q.through(c, Q.LEGS, 100) > Q.through(c, Q.STRAPS, 100)


def test_bare_mounts_miss_the_limit():
    assert Q.body_ma(Q.ASK) < 5 and Q.film(60, 157) / 4 < Q.ASK / 20 and Q.film(500, 200) / 2 < Q.ASK and Q.need_mm(200, 2) == pytest.approx(960)


def test_filling():
    assert 2.7 <= Q.fill_min(8) <= Q.fill_min(8, Q.WORST) <= 3.0 and Q.fill_min(5, Q.WORST) < 5
    today = Q.fault_for(5, 10, Q.WORST); assert Q.fault_for(8, 4, Q.WORST) < today < Q.fault_for(8, 6, Q.WORST) and abs(Q.fault_for(8, 4) - Q.fault_for(5, 10)) < 15      # FULL within 4 min hides about as much as today
