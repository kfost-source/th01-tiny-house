# SPDX-License-Identifier: GPL-3.0-or-later
"""Heat from one failed battery cell to the next: energy adds up, the model still agrees with the two published tests, and the report shows its figures. Says nothing about a real pack."""
import sys
from pathlib import Path
import numpy as np
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/battery-spread"))
import bought as M, cell_spread as S  # noqa: E402
TEXT = (ROOT / "reports/gate-3/battery-spread.md").read_text(encoding="utf-8"); OUT = (ROOT / "sim/battery-spread/cell_spread.txt").read_text(encoding="utf-8")


def test_no_heat_is_lost_or_made():
    r = S.run("100 Ah", 3, S.layer("aerogel", 3), 400, base=False, air=dict(h_side=0, h_top=0), hours=1, react=dict(T2=900, T1=800))
    assert sum(r["end"] - 45) == pytest.approx(400e3 / S.I["cp"], rel=.01)


def test_published_50_ah_modules():
    bare, sheet = S.test_50(dt=2.0), S.test_50("aerogel", 3, dt=2.0); assert S.count(bare) == 4 and S.count(sheet) == 1
    assert bare["gone"][-1] == pytest.approx(2216, rel=.15) and sheet["faces"][1] == pytest.approx([168, 139], abs=25)


def test_published_100_ah_module():
    g = S.test_100(dt=2.0)["gone"]; assert None not in g and np.mean(np.diff(g)) == pytest.approx(450, rel=.1)
    assert S.count(S.test_100("fixed", 60, dt=2.0)) == 1 and S.count(S.test_100("fixed", 120, dt=2.0)) == 4


def test_more_insulation_is_never_worse_for_big_cells_without_plate():
    p = [S.verdict(S.row("280 Ah", mm=m, heat="high", base=False))[1] for m in (3, 5, 8)]; assert p == sorted(p, reverse=True)


def test_two_cells_take_the_row():
    assert S.count(S.row("280 Ah", mm=8, heat="high", first=(0, 1), hours=6)) == 8 and S.count(S.row("280 Ah", mm=8, heat="high")) == 1


def test_module_figures_in_the_report():
    one, fast, still = M.fire(1, 0), M.fire(16, 60), M.fire(16, 60, under_w_m2k=3)
    for k in ("lid", "tray", "floor", "other"): assert f"| {one[k][0]:.0f} |" in TEXT and any(f"{b}{fast[k][0]:.0f}" in TEXT for b in ("| ", "**"))
    assert f"**{still['other'][0]:.0f}**" in TEXT and still["other"][0] > S.D["vent"] > fast["other"][0]
    assert f"after {fast['foam after'][0]:.0f} min" in TEXT and "foam after" not in one
    kg, _, h = M.barrier(); assert f"{kg:.1f} kg/m²" in TEXT and max(h["shell"][:2] + h["jet"][:2]) < 75 and f"{h['shell'][0]:.0f} / {h['shell'][1]:.0f}" in TEXT
    q = M.spots(); assert f"about {q[0]:.0f} degrees" in TEXT and f"plain steel {q[1]:.0f}" in TEXT and q[0] < q[1] < M.spots(k=M.M["barrier"]["stainless_skin"])[1]
    hf, _ = M.poison(); assert f"{hf['low']:.0f} to {hf['usual']:.0f} g" in TEXT


def test_output_and_report_agree():
    for line in ("280 Ah, bare 0 mm: 7 MORE", "280 Ah, mica 2 mm: 7 MORE", "100 Ah, aerogel 3 mm: stays, neighbour 135"): assert line in OUT
    out = (ROOT / "sim/battery-spread/bought.txt").read_text(encoding="utf-8")
    for x in ("hottest neighbour", "1,000 C, upper skin plain steel: 131, 230", "still air, skirt or snow, 3 W/m2K: 155"): assert x in out


def test_wrapped_tray_loses_the_margin():
    u = lambda v: dict.fromkeys(("h_under", "h_side", "h_top"), v); more = lambda **k: S.count(S.row("280 Ah", heat="high", air=u(1.5), **k)) > 1
    assert more() and not more(start=40) and not more(plate_m=.012) and "**40 °C, barely;** at 45 all go" in TEXT


def test_open_frame_without_a_plate_under_the_cells():
    a, c = S.I["open_frame"]["still air"], S.I["steel_case"]; assert S.count(S.row("280 Ah", heat="high", air=a, start=25, plate=c, plate_m=c["m"])) > 1
    f = M.flame(); assert f[25] > f[50] > f[100] and f"about {f[25]:.0f} minutes at 25 kW/m²" in TEXT and M.open_frame(16, 60, burnt=.5)["board"][0] > 1000


def test_two_mg_side_by_side():
    assert M.facing(1, 1, 1) == pytest.approx(.1998, abs=.001)      # known value for two squares
    hot = [1000] * 1800 + [max(45, 1000 - i) for i in range(1000)]; bare, sheet, board = (M.beside(hot, p) for p in (None, "sheet", "board"))
    assert bare[0] > sheet[0] > 129 > board[0] and bare[2] < sheet[2] and f"**{bare[0]:.0f}, {bare[2]:.0f} min** | **{sheet[0]:.0f}, {sheet[2]:.0f} min** | {board[0]:.0f} |" in TEXT
    assert M.beside(hot, mm=300)[2] == pytest.approx(4.6, abs=.4)
    out = (ROOT / "sim/battery-spread/bought.txt").read_text(encoding="utf-8")
    for x in ("cells one a minute, its side at most 363: 100 / 63 / 45 / 93", "50 kW/m2 for 5 min: 173 (3) / 101 / 45"): assert x in out
    hf, l = M.poison("mg"); assert 32 * hf["low"] == pytest.approx(380, rel=.02) and 32 * hf["usual"] == pytest.approx(850, rel=.02) and 32 * l["high"] == pytest.approx(11000, rel=.02)
