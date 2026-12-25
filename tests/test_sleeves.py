# SPDX-License-Identifier: GPL-3.0-or-later
import importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("sleeves", ROOT / "climate/sleeves/sleeves.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)

def test_line_fits_and_vents():
    s = S.sleeve(); assert s["nut_gap"] > 5 and s["clear"] >= S.L["clear_mm2"] and s["behind"] > 0
    assert S.S["hole"][0] <= S.T["bore"] <= S.S["hole"][1] and S.S["pipe"][0] <= S.U["liquid_od"] < S.U["gas_od"] <= S.S["pipe"][1]
    assert S.S["gas_bar"] * 100 > 5 * S.L["test_kpa"]

def test_gauge_by_hand():
    first = 101.3 * 0.1 / 60; assert abs(S.decay(1.0, 1) - first) < 0.01 and S.decay(1.0, 60) < 60 * first      # 0.1 L an hour out of one litre; weaker as it empties

def test_pipe_needs_its_free_length():
    limit = S.D["shake"]["fatigue_mpa"]; assert S.shake(S.U["gas_od"]) < limit < S.shake(S.U["gas_od"], 500)

def test_longer_edge_thins_the_gas():
    a = [S.curtain(1, e, 1500)[1] for e in (750, 1500, 3000)]; assert a == sorted(a, reverse=True) and a[1] > 0.25 > a[2] > 0.20
    assert S.curtain(4, 3000, 1500)[1] < a[2] and abs(S.U["charge_kg"] / 4.2 / S.LFL - 0.40) < 0.02

def test_slots_work_for_pure_and_thinned_gas():
    for n in (1, 1.5, 2, 3, 4, 6, 10):
        deep, worst = S.trough(n); assert 0.04 < deep < S.D["trough"]["back"] / 1000 and worst < 1.25, n
    assert S.trough(4, holes=.0055, slots=0, lip=9)[0] > 1 and S.trough(1, holes=.02, slots=0, lip=9)[0] < 0.01      # the two hole sizes that fail, as the climate study found
    assert abs(sum(S.spill(2, S.trough(2, tilt=0)[0]) for _ in range(3)) - 2 * S.leak()) < 1e-5                         # what comes in goes out

def test_pipe_outdoors_fails_for_thinned_gas():
    assert S.duct(100, 1)[2] > 5 and S.duct(100, 4)[2] == 0 and S.duct(100, 8, -10)[0] < 0.5

def test_files_are_up_to_date():
    for k, t in {"results.md": S.page(), "sleeve.svg": S.draw_sleeve(), "trough.svg": S.draw_trough()}.items(): assert (S.HERE / k).read_text(encoding="utf-8") == t
    r = (ROOT / "reports/gate-2/refrigerant-sleeves.md").read_text(encoding="utf-8"); assert "BUILDING FROM THIS IS FORBIDDEN" in r and "SAF-25 stays unmet" in r
