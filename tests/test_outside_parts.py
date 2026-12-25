# SPDX-License-Identifier: GPL-3.0-or-later
"""Skylight, screens, dish and stored panels in wind: limits, a second way to the same numbers, and the report quotes the script."""
import csv, importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
def load(name, path): s = importlib.util.spec_from_file_location(name, ROOT / path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
O = load("outside_parts", "sim/outside-parts/parts.py"); N = load("nose_case", "sim/nose-wind/case.py"); TEXT = (ROOT / "reports/gate-2/outside-parts-in-wind.md").read_text(encoding="utf-8")


def test_stored_results_are_fresh():
    with open(ROOT / "sim/outside-parts/results.csv", encoding="utf-8") as f: assert [tuple(r.values()) for r in csv.DictReader(f)] == [tuple(map(str, r)) for r in O.rows()]


def test_each_hold_alone_against_the_rule():
    w = O.skylight()[0]; s = O.screens(); a = O.aboard()
    assert w["glue"] >= 2 and w["cap_screws"] >= 2 and a["up_one_loop"] >= 1.5 and a["forward_belt"] >= 1.5 and a["sideways_one_loop"] >= 1.5
    assert s["magnets"] < 1.5 and O.aboard()["up_one_loop"] * O.SHARE < 1.5        # why latches, why four loops and not three
    assert O.skylight()[1]["vacuum_pane_slipping_mpa"] > O.GLASS["tempered"]      # why the maker's word is a must
    assert all(O.GLASS["annealed"] < x["vacuum_pane_mpa"] < O.GLASS["tempered"] and x["laminated_mpa"] < O.GLASS["strengthened"] for x in O.skylight())


def test_skylight_by_hand():
    pull = 0.5 * 1.225 * (105 / 3.6 + 20) ** 2 * 1.7 * 1.943 * 0.966 + 3 * 9.81 * 24.5 * 1.943 * 0.966
    assert O.skylight()[0]["pull_kn"] == pytest.approx(pull / 1000, abs=0.06) and O.skylight()[0]["glue"] == pytest.approx(0.138e6 * 0.025 / (pull / 1.943 / 2), abs=0.01)


def test_report_quotes_the_script():
    a, b = O.skylight(); s = O.screens(); k = O.under_nose(45, 1.0); m = O.under_nose(45, 1.5)
    for x in (f"{a['pull_kn']} kN | {b['pull_kn']} kN", f"{a['glue']:.1f} | {b['glue']:.1f} |", f"{a['cap_screws']} | {b['cap_screws']} |", f"{a['vacuum_pane_mpa']:.0f} MPa | {b['vacuum_pane_mpa']:.0f} MPa", f"{s['sky_roll_n']} N", f"only {s['magnets']}", f"**{k['anchor_for_2_n'] / 1000:.1f} / {m['anchor_for_2_n'] / 1000:.1f} kN**", f"up to {O.aboard()['eye_n'] / 1000:.1f} kN"): assert x in TEXT, x


@pytest.mark.parametrize("r", (0.0, 0.3))
def test_nose_model_is_closed(r):
    """Every edge of the house's surface belongs to two triangles that run through it in opposite directions, and the volume is that of the two boxes plus the cap."""
    edges = {}; vol = 0
    for t in N.house(r):
        p = [tuple(round(c, 6) for c in q) for q in t]; a, b, c = p
        if len({a, b, c}) < 3: continue
        vol += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6
        for e in ((a, b), (b, c), (c, a)): edges[e] = edges.get(e, 0) + 1
    assert all(n == 1 and edges.get(e[::-1]) == 1 for e, n in edges.items())
    boxes = 2 * N.W * ((N.REAR - N.NOSE) * (N.TOP - N.UNDER_NOSE) + (N.REAR - N.STEP) * (N.UNDER_NOSE - N.UNDER)); cap = 2 * N.W * (N.TOP - N.UNDER_NOSE) * r
    assert boxes <= abs(vol) + 1e-6 and abs(vol) <= boxes + cap + 1e-6 and (r == 0 or abs(vol) > boxes + 0.6 * cap)
