# SPDX-License-Identifier: GPL-3.0-or-later
import importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("covers", ROOT / "sim/covers/covers.py"); K = importlib.util.module_from_spec(spec); spec.loader.exec_module(K)


def test_lighter_than_the_list_even_at_the_heavy_end():
    lo, mid, hi = map(K.total_kg, range(3)); assert lo < mid < K.C["old_list"]["night shutters"] and mid < hi < sum(K.C["old_list"].values()) - 25


def test_every_roll_stays_inside_the_wall():
    room = K.depth() - K.S["clear"]; assert all(K.roll_mm(w, K.S["edge_mm"][1]) <= room for w in K.W.values())
    assert K.roll_mm(K.W["garden"], K.S["edge_mm"][2]) > room      # a thick edge does not fit: the report says so


def test_heat_by_hand():
    assert abs(K.saved_w_k(8.75, 0.6) - 8.75 * (0.9 - 1 / (1 / 0.9 + 0.6))) < 1e-9 and abs(K.dew(21, 0.55) - 11.6) < 0.1


def test_cover_inside_wets_the_glass_and_outside_does_not():
    dp = K.dew(21, 0.55); r = K.C["added_r"]
    for p, f in K.C["shares"].items():
        assert abs(K.coldest(p) - (-10 + 31 * f)) < 1e-6 and K.coldest(p, r["inside cellular blinds"][0]) < dp < K.coldest(p) < K.coldest(p, 0, r["outside screen, night"][0])


def test_sun_no_worse_than_the_climate_study(): assert K.passes() <= 0.15


def test_wind_and_time():
    assert all(min(K.wind(w, 22)["screw"], K.wind(w, 22)["fabric"]) >= 1.5 for w in K.W.values()) and len(K.W) * sum(K.S["time_s"].values()) <= 300


def test_escape_sash_needs_the_taper_and_leaves_a_way():
    for w in K.W.values():
        if w["escape"]: need, a, b = K.swing(w["wide"], w["high"]); assert K.H["sash_gap"] < need < 12 and a >= 432 and b >= 610      # oval of 610 x 432 mm, SYS-011


def test_results_are_current(): assert (K.HERE / "results.md").read_text(encoding="utf-8") == K.text()
