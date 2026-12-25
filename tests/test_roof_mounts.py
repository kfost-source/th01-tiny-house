# SPDX-License-Identifier: GPL-3.0-or-later
"""Roof panel mounts: hand checks, the choice against the rule, and the report quotes the script."""
import importlib.util, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("roof_mounts", ROOT / "sim/roof-mounts/mounts.py"); M = importlib.util.module_from_spec(spec); sys.modules["roof_mounts"] = M; spec.loader.exec_module(M)
TEXT = (ROOT / "reports/gate-2/roof-panel-mounts.md").read_text(encoding="utf-8"); Q, UP = M.pull_pa(M.WORST, 1.7), M.pull_pa(M.WORST, 2.5)


def test_wind_by_hand():
    assert M.pull_pa(40, 1.0) == pytest.approx(980)      # half x 1.225 x 1,600
    assert Q == pytest.approx(2517, abs=5)


def test_the_makers_own_spacing_gives_the_makers_own_load():
    assert M.panel_holds_pa(M.even(5)) == pytest.approx(2400) and M.panel_holds_pa(M.even(5)) / Q < 1


def test_wire_equals_a_plain_catenary():
    """Pull and rise found together must balance the load (w L2 / 8 f) and the wire's own stretch (8/3 (f/L)2)."""
    gap = M.WIRE["every"]; f, t, _ = M.wire(Q, gap); L, w = M.P["width"] * 1000, Q * gap / 1e6
    assert t == pytest.approx(w * L ** 2 / 8 / f, rel=1e-6) and t / M.WIRE["ea_kn"] == pytest.approx(8 / 3 * (f / L) ** 2, rel=1e-6)


def test_the_choice_against_the_rule():
    s = M.closed(M.LINES)
    for q in (Q, UP): assert M.panel_holds_pa(s) / q >= 2 and M.glue_factor(q, s) >= 2 and M.panel_holds_pa(2 * s) > q and M.end_line(M.LINES, q) > 1.5
    assert M.panel_holds_pa(2 * M.closed(12)) < UP and "**0.79**" in TEXT      # why not 12
    assert "SAF-08 stays **not shown**" in (ROOT / "decisions/DEC-044.md").read_text(encoding="utf-8")


def test_counting_figures_and_room_beside_the_skylight():
    s = M.closed(M.LINES); n = M.panel_holds_pa(s) / 1.5; one = M.panel_holds_pa(2 * s) / 1.5
    assert n / Q == pytest.approx(2.05, abs=0.01) and n / UP == pytest.approx(1.39, abs=0.01) and "**Count with 2.05 at the measured wind factor and 1.39" in TEXT and f"counting figures are {one / Q:.2f} and {one / UP:.2f}" in TEXT
    free = 2420 - 1267; need = M.P["width"] * 1000 + 2 * 45; assert free == 1153 and need - free == pytest.approx(30, abs=1) and "**30 mm are missing;**" in TEXT


def test_report_quotes_the_script():
    s = M.closed(M.LINES); kg = 6 * (M.mount_kg() + M.P["kg"]); f, t, w = M.wire(Q, M.WIRE["every"])
    for x in (f"**{M.panel_holds_pa(s) / Q:.2f}**", f"**{M.panel_holds_pa(s) / UP:.2f}**", f"{s * 1000:.0f} mm", f"**{kg:.0f} kg with their mounts", f"{t:.1f} kN of pull, {w:.1f} on", "**{:.0f} °C** | **{:.0f} °C**".format(*M.temps())): assert x in TEXT, x
