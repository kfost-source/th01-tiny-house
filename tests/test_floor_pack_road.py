# SPDX-License-Identifier: GPL-3.0-or-later
"""Floor battery on the road: sums agree with a sum by hand and the report shows the newest results. Says nothing about a real guard, crash or fire."""
import re
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; D = ROOT / "sim/floor-pack-road"; sys.path.insert(0, str(D))
import hand as H  # noqa: E402
import tyre_fire as F  # noqa: E402
TEXT = (ROOT / "reports/gate-3/floor-pack-road.md").read_text(encoding="utf-8")


def test_by_hand():
    assert H.brl_steel(150, 30) == pytest.approx(0.72, abs=.05)
    assert H.both(2000, 36) == pytest.approx(.5 * 2000 * 5530 / 7530 * 100, rel=.001)
    assert H.crest(2500, 300, 0, 5000) == pytest.approx(13.75, abs=.05)      # 0.3 * 5 / 2.5^2 rad
    assert (D / "hand.txt").read_text(encoding="utf-8") == "\n".join(H.rows()) + "\n"


def test_fire_figures_in_report():
    for board, mm, n in (("microporous board, sealed in", 25, "| **74** |"), ("mineral fibre board", 25, "| 196 |")):
        r = F.run(board, mm); assert n in TEXT and re.sub(r"\D", "", n) == f"{r['top']:.0f}"
    # steady state by hand: all heat that passes a thin board warms the module; it can never pass the flame's heat
    assert F.run("mineral fibre board", 0)["runaway"] <= 6 and F.rail() < 5 and F.rail(15, fail=200) is None


def test_guard_table():
    row = next(q for q in TEXT.splitlines() if q.startswith("| **Steel 700, 2 mm**")); got = [float(x) for x in re.findall(r"\*\*([\d.]+)\*\*", row)]
    lines = [q for q in (D / "guard.txt").read_text(encoding="utf-8").splitlines() if q.startswith("550 span 25 deep  steel 700, 2 mm") and "slide" not in q]
    assert got[1:] == [float(re.search(r"moves up\s+([\d.]+)", q)[1]) for q in lines]
