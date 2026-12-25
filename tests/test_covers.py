# SPDX-License-Identifier: GPL-3.0-or-later
import csv, importlib.util, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("covers", ROOT / "sim/covers/covers.py"); K = importlib.util.module_from_spec(spec); spec.loader.exec_module(K)
sys.modules["covers"] = K; spec = importlib.util.spec_from_file_location("covers_escape", ROOT / "sim/covers/escape.py"); X = importlib.util.module_from_spec(spec); spec.loader.exec_module(X)


def test_lighter_than_the_list_even_at_the_heavy_end():
    lo, mid, hi = map(K.total_kg, range(3)); assert lo < mid < hi < 28      # what the weight plan counts
    assert K.all_framed_kg() < mid


def test_every_roll_stays_inside_the_wall():
    assert all(K.edge_limit(w) > 2.35 for w in K.W.values() if w["kind"] == "roller") and K.roll_room() - K.roll_mm(K.W["garden"], K.S["edge_mm"][1]) > 5
    assert K.C["rail"]["coil"]["mm"] == K.S["edge_mm"][1]      # one zip in both sums


def test_heat_by_hand():
    assert abs(K.saved_w_k(8.75, 0.6) - 8.75 * (0.9 - 1 / (1 / 0.9 + 0.6))) < 1e-9 and abs(K.dew(21, 0.55) - 11.6) < 0.1


def test_cover_inside_wets_the_glass_and_outside_does_not():
    dp = K.dew(21, 0.55); r = K.C["added_r"]
    for p, f in K.C["shares"].items():
        assert abs(K.coldest(p) - (-10 + 31 * f)) < 1e-6 and K.coldest(p, r["inside cellular blinds"][0]) < dp < K.coldest(p) < K.coldest(p, 0, r["outside screen, night"][0])


def test_sun_near_the_climate_study(): assert K.passes() <= 0.15 < K.passes("framed") < 0.23


def test_wind_and_time():
    assert all(min(K.wind(w, 22)["screw"], K.wind(w, 22)["fabric"]) >= 1.5 for w in K.W.values() if w["kind"] == "roller") and 2 * sum(K.S["time_s"].values()) <= 300


def test_wind_by_hand():      # pull, bulge and pressure must fit the same arc
    w = K.W["garden"]; z = K.wind(w, 22); assert abs(z["pull_n_m"] * 8 * z["sag"] / 1e3 / (w["wide"] / 1e3) ** 2 - .5 * 1.225 * 22 ** 2 * 1.2) < 1 and K.hold(1000, 0)["screw_n"] < K.hold(1000, 300)["screw_n"]


def test_rail_holds_the_zip():
    r = K.rail(); assert r["slot"] < K.C["rail"]["coil"]["mm"] < r["groove"] and r["slot"] > K.S["fabric"]["mm"] and 0.3 < r["kg_m"] < 0.4


def test_framed_screens_can_be_ordered_and_lie_on_the_leaf():
    f = K.C["framed"]; got = [w for w in K.W.values() if w["kind"] == "framed"]; assert len(got) == 5 and f["border"] >= K.H["fixed_side"] + K.H["sash_gap"] and X.E["screen_deep"] > f["frame"]["deep"]
    assert all(w["wide"] - 2 * f["border"] <= f["max_mm"][0] and w["high"] - 2 * f["border"] <= f["max_mm"][1] and not (w["kind"] == "roller" and w["escape"]) for w in K.W.values())
    assert abs(K.framed_kg(K.W["bed, sun"]) - 1.1 * (.878 * .728 * .583 + 3.212 * .18 + .2)) < .05      # by hand


def test_every_escape_window_turns_free_with_its_screen():
    for w in X.OUT.values():
        assert X.sweep(w["wide"], only="far side of")[0] - X.E["sag"] > 2 and X.sweep(w["wide"])[0] > .9      # 1 mm is the slit at the seal strip
        a, b = X.clear(w); assert max(a, b) >= 610 and min(a, b) >= 432 and X.opens_enough_at(w) < X.E["open_to"] - 5 and X.clear(w, 90)[0] >= 432
    assert X.sweep(660, 0)[0] < 0      # the bath window jams with straight sides


def test_push_spring_and_bar():
    for w in X.OUT.values():
        assert X.push(w, 0, spring=False) < X.E["allowed_n"] and X.push(w, 10) < X.E["allowed_n"] and X.self_limit(w) >= 10 and X.spring_room(w["wide"]) > 5 and X.anchor_room(w["wide"]) > 20
        assert abs(X.load_nm(w, 10) - X.load_nm(w) - .5 * 1.225 * 100 * 1.1 * np.prod(X.size(w)) * X.size(w)[0] / 2) < 1e-6
    a, b = X.spring_length(0), X.spring_length(X.E["open_to"]); assert a - (b - a) >= X.E["spring"]["dead_length"] and X.E["bar"]["stroke"] < X.E["bar"]["deep"]
    work = X.E["spring"]["n"] * (b - a) / 1e3; turn = np.trapezoid([X.spring_nm(K.W["bath"], d) for d in range(101)], np.radians(range(101))); assert abs(work / turn - 1) < .02      # moment and length must tell the same energy


def test_notch_keeps_the_frame_dry():
    rows = list(csv.reader(open(ROOT / "sim/covers/frame_notch.csv", encoding="utf-8")))[1:]; dp = K.dew(21, .55); assert len(rows) == 11
    assert all(float(r[3]) > dp + 1 for r in rows if "one seal" not in r[0]) and all(float(r[3]) < dp for r in rows if "one seal" in r[0])


def test_results_are_current(): assert (K.HERE / "results.md").read_text(encoding="utf-8") == K.text() and (K.HERE / "escape.md").read_text(encoding="utf-8") == X.text()
