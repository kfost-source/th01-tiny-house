# SPDX-License-Identifier: GPL-3.0-or-later
"""Latches of the escape windows and moving panels: limits, sums done a second way, and the report quotes the script."""
import csv, importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("holds", ROOT / "sim/holds/holds.py"); H = importlib.util.module_from_spec(_s); _s.loader.exec_module(H)
TEXT = (ROOT / "reports/gate-2/latches-and-hinges.md").read_text(encoding="utf-8"); k = lambda n: f"{n / 1000:.1f}"


def test_stored_results_are_fresh():
    with open(ROOT / "sim/holds/results.csv", encoding="utf-8") as f: assert [tuple(r.values()) for r in csv.DictReader(f)] == [tuple(map(str, r)) for r in H.rows()]


def test_window_balances():
    """Latch side and hinges together carry wind, sideways push and seals; the spring adds nothing to the sum, it only moves load from hinge to latch."""
    for n, w in H.WIN.items():
        r = H.window(n, H.ROAD, 1.7); a = w["wide"] * w["high"]
        assert r["latch_side_n"] + 2 * r["hinge_out_n"] == pytest.approx(0.5 * 1.225 * (105 / 3.6 + 20) ** 2 * 1.7 * a + 0.5 * 9.81 * 23 + 180 * 2 * (w["wide"] + w["high"]), abs=3)
        assert min(H.window(n, H.ROAD, c)[f] for c in (1.7, 2.5) for f in ("latch_factor_one_open", "second_catch_factor")) >= 2


def test_panels_out_balance():
    """Tray: edge pressed down minus tail pulled up is wind plus weight on the worst rail. Forces agree with gate2/loose-panels within 10%."""
    r = H.out(22, 1.2); assert r["tray_edge"] - r["tray_tail"] == pytest.approx(2 * (0.5 * 1.225 * 22 ** 2 * 1.2 * 2.054 * 1.093 + (7.3 + H.frame_kg()["kg"]) * 9.81) * 0.625, abs=3)
    assert r["swing_arm"] == pytest.approx(2900, rel=0.1) and r["tray_edge"] == pytest.approx(2400, rel=0.1)
    assert H.frame_kg()["beam_has_cm3"] >= H.frame_kg()["beam_needs_cm3"]


def test_loose_corner_by_a_second_way():
    """Bed frame as four bars on a grid, corners joined stiffly, three corners held, half the latch load up and down: same opening as the script's closed formula."""
    np = pytest.importorskip("numpy"); w, h = 0.95, 0.80; ei, gj = H.TUBE["ei"], H.TUBE["gj"]; P = H.window("bed", H.ROAD, 2.5)["latch_side_n"] / 2
    pts = [(0, 0), (w, 0), (w, h), (0, h)]; K = np.zeros((12, 12))                       # each corner: lift, turn about x, turn about y
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
        dx, dy = pts[b][0] - pts[a][0], pts[b][1] - pts[a][1]; L = abs(dx) + abs(dy); c, s = dx / L, dy / L
        k = np.array([[12, 0, 6 * L, -12, 0, 6 * L], [0, 0, 0, 0, 0, 0], [6 * L, 0, 4 * L * L, -6 * L, 0, 2 * L * L], [-12, 0, -6 * L, 12, 0, -6 * L], [0, 0, 0, 0, 0, 0], [6 * L, 0, 2 * L * L, -6 * L, 0, 4 * L * L]]) * ei / L ** 3
        for i, j, v in ((1, 1, 1), (4, 4, 1), (1, 4, -1), (4, 1, -1)): k[i, j] = v * gj / L
        r = np.array([[1, 0, 0], [0, c, s], [0, s, -c]]); R = np.zeros((6, 6)); R[:3, :3] = R[3:, 3:] = r      # slope along the bar and twist about it, from the two turns
        ix = [3 * a, 3 * a + 1, 3 * a + 2, 3 * b, 3 * b + 1, 3 * b + 2]; K[np.ix_(ix, ix)] += R.T @ k @ R
    f = np.zeros(12); f[3], f[6] = -P, P; free = [i for i in range(12) if i not in (0, 9, 3)]             # hinges at x = 0, good latch at (w, 0), loose corner at (w, h)
    assert np.linalg.solve(K[np.ix_(free, free)], f[free])[free.index(6)] * 1000 == pytest.approx(H.leaf("bed", 2 * P)["loose_corner_mm"], abs=0.2)


def test_report_quotes_the_script():
    b, B = (H.window("bed", H.ROAD, c) for c in (1.7, 2.5)); f = H.frame_kg(); lo, hi, r, R = H.out(22, 1.2), H.out(22, 2.0), H.shut(1.7), H.shut(2.5); s = H.HOUSE["trays"]; pair = lambda n: f"{k(lo[n])} / {k(hi[n])}"
    c, C = (H.leaf("bed", x["latch_side_n"])["loose_corner_mm"] for x in (b, B)); j = [H.jerk(x["latch_side_n"], 8) for x in (b, B)]; more = [f[n] for n in ("four_swing_more_kg", "four_leaves_more_kg", "two_trays_more_kg", "two_trays_four_rails_more_kg")]
    for x in (f"**{k(b['latch_side_n'])} / {k(B['latch_side_n'])} kN**", f"{b['latch_factor_one_open']} / {B['latch_factor_one_open']}", f"{k(b['hinge_all_n'])} / {k(B['hinge_all_n'])}", f"**{c + 0.01:.0f} mm, {C:.0f} in the upper case**", f"{4500 / j[0]:.1f} / {4500 / j[1]:.1f}", "| " + " | ".join(f"+{m}" for m in more) + " |",
              "| **" + "** | **".join(f"{base + m}{' kg' if i == 0 else ''}" for i, (base, m) in enumerate(zip((137, 137, 138, 138), more))) + "** |", f"{pair('swing_arm')} | {pair('leaf_arm')} | {pair('tray_edge')} | {pair('tray4_edge')} |", " | ".join(f"**{pair(n)}**" for n in ("swing_one_end_gone", "leaf_one_arm_gone", "tray_edge_one_rail_gone", "tray4_edge_one_rail_gone")),
              f"{k(r['swing_corner_one_open'])} / {k(R['swing_corner_one_open'])} kN | **{k(r['leaf_lock_one_open'])} / {k(R['leaf_lock_one_open'])}** | {k(r['tray4_foot_one_open'])} / {k(R['tray4_foot_one_open'])},", f"{H.limit(s[0])} / {H.limit(s[1])} | {H.limit(s[0] * 22 / 23.9)} / **{H.limit(s[1] * 22 / 23.9)}**"): assert x in TEXT, x


def test_three_latches():
    """Any two hold with a factor of 2; one corner open: moments about the middle latch leave nothing for the other corner. The report has the numbers."""
    for n in H.WIN:
        lo, hi = (H.three(H.window(n, H.ROAD, c)["latch_side_n"], H.WIN[n]["high"]) for c in (1.7, 2.5)); assert hi["factor_one_open"] >= 2 and hi["loose_corner_mm"] < 30
        assert abs(lo["middle_n"] + 2 * lo["corner_n"] - lo["worst_one_open_n"]) <= 2 and f"{lo['factor_one_open']} / {hi['factor_one_open']}" in TEXT
    d = H.three(H.door(), H.DOOR["high"]); assert d["factor_one_open"] >= 2 and d["loose_corner_mm"] > 30 and f"**{d['loose_corner_mm']:.0f}**" in TEXT and f"| **{d['worst_one_open_n'] / 1000:.1f}** |" in TEXT
    assert H.release(H.window("bed", 22, 1.7, 0)["latch_side_n"]) < 89
    ei, kg = H.strips(); r = H.three(H.door(), H.DOOR["high"], ei); assert r["loose_corner_mm"] < 20 and f"give {ei / 1000:.1f} kN m²" in TEXT and f"opens {r['loose_corner_mm']:.0f} mm and the edge bows 14, for **{kg:.1f} kg an upright.**" in TEXT
