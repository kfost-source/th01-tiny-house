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
    # without a board the cells pass 130 C in minutes; a bare rail is lost faster still
    assert F.run("mineral fibre board", 0)["runaway"] <= 6 and F.rail() < 5 and round(F.rail(25, fail=200, inner=500, inner_mm=10)) == 26


def test_guard_table():
    row = next(q for q in TEXT.splitlines() if q.startswith("| **Steel 700, 2 mm**")); got = [float(x) for x in re.findall(r"\*\*([\d.]+)\*\*", row)]
    lines = [q for q in (D / "guard.txt").read_text(encoding="utf-8").splitlines() if q.startswith("550 span 25 deep  steel 700, 2 mm") and "slide" not in q]
    assert got[1:] == [float(re.search(r"moves up\s+([\d.]+)", q)[1]) for q in lines]


def test_weight_table():
    rows = "\n".join(H.rows()); assert "together 176.7" in rows and "507 becomes 504" in rows and "527 becomes 524" in rows and "car at 19 km/h, pickup 16" in rows
    assert "| **176.7** |" in TEXT and "**504 / 524;**" in TEXT


def test_new_guard_is_one_piece():
    """The guard drawn now, never simulated: every part of the mesh hangs together and weighs what the hand sum says."""
    import guard as g
    t = g.deck("steel 700, 2 mm", "jack at the free side edge", 14.0, 565.0, 25.0, False, True)[0].splitlines()
    i, j = t.index("*NODE, NSET=ALL"), t.index("*ELEMENT, TYPE=C3D8I, ELSET=E"); k = next(q for q in range(j + 1, len(t)) if t[q][0] == "*")
    at = {int(a): (float(x), float(y), float(z)) for a, x, y, z in (q.split(",") for q in t[i + 1:j])}; up = {n: n for n in at}; vol = 0
    def root(n):
        while up[n] != n: n = up[n]
        return n
    for q in t[j + 1:k]:
        e = [int(v) for v in q.split(",")][1:]; a, b = at[e[0]], at[e[6]]; vol += (b[0] - a[0]) * (b[1] - a[1]) * (b[2] - a[2]); r = root(e[0])
        for n in e: up[root(n)] = r
    assert len({root(n) for n in at}) == 1
    assert vol * 7.85e-6 == pytest.approx(.5 * .565 * 28.3 / 1.0875 + .565 * .05 * .006 * 7850, rel=.03)


def test_side_push_input():
    """The side push was never run here: each mesh is one piece, the loads add up to 250 kN, every stop has nodes, and the reader of results understands a made-up answer."""
    import side_push as S
    import numpy as np
    for layout in S.LAYOUT:
        for push in S.PUSH:
            text, m = S.deck(layout, push); at = m["nodes"]; up = {n: n for n in at}
            def root(n):
                while up[n] != n: up[n] = up[up[n]]; n = up[n]
                return n
            for _, e in m["elements"]:
                a, b = at[e[0]], at[e[6]]; assert all(b[i] > a[i] for i in range(3))
                for n in e[1:]: up[root(n)] = root(e[0])
            assert len({root(n) for n in at}) == 1 and all(len(v) >= 6 for v in m["hold"].values()), (layout, push)
            area = dict(q for side in m["load"].values() for q in side); push_kN = sum(float(p) * area[int(n)] for n, p in re.findall(r"(\d+), P5, ([\d.]+)", text)) / 1000
            assert push_kN == pytest.approx(250, rel=1e-3)
            assert sum(area.values()) == pytest.approx(2 * 600 * S.TF, rel=.01)
    fake = "".join(f"\n displacements (vx,vy,vz) for set TIP and time  {t:.7E}\n\n   1  0.0E+00 -{20 * t:.6E}  0.0E+00\n   2  0.0E+00 -{40 * t:.6E}  0.0E+00\n\n total force (fx,fy,fz) for set TUBEA and time  {t:.7E}\n\n   0.0E+00  {1e5 * t:.6E}  0.0E+00\n\n equivalent plastic strain (elem, integ.pnt.,pe)for set ALU and time  {t:.7E}\n\n   1   1  {.05 * t:.6E}\n" for t in (.2, .4, .6, 1.0))
    path, stops = S.read(fake); assert len(path) == 4 and path[-1] == pytest.approx((250, 40, .05)) and stops == {"TUBEA": pytest.approx(100)}
    assert "PASS" in S.verdict("low tubes", "between, half height", path, stops) and "FAIL" in S.verdict("low tubes", "between, half height", path[:1], stops)
