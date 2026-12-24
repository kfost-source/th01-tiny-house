# SPDX-License-Identifier: GPL-3.0-or-later
import json, sys
from pathlib import Path
import pytest
np = pytest.importorskip("numpy"); pytest.importorskip("scipy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sim" / "towing"))
import compare_cases as C  # noqa: E402
import layout_final as A  # noqa: E402
import ride  # noqa: E402
from loads import axle_for, props  # noqa: E402
J = lambda n: json.loads((Path(A.__file__).parent / "results" / f"{n}.json").read_text(encoding="utf-8"))


def test_list_weight_is_kept_wherever_things_go():
    m = sum(r[2] for r in A.B)
    for kw in ({}, dict(deck=80), dict(cargo_rear=1), dict(cargo_front=1), dict(power_z=1.1)): assert sum(i[0] for i in A.load(**kw)) == pytest.approx(m)
    assert sum(i[0] for i in A.load(total=5670)) == pytest.approx(5670)


def test_deck_shell_is_not_shortened_and_sits_over_the_truck():
    d = next(r for r in A.B if r[1] == "deck shell"); assert d[2] == pytest.approx(248.9, abs=.1) and d[5] == pytest.approx(2.45)
    assert A.place("shell", "deck shell", 0, 0)[0] == pytest.approx(1.075)


def test_chosen_axle_place_keeps_the_hitch_in_its_limits():
    for tot in (None, 5670): t = props(A.load(tot), 5.85); assert .19 < t["frac"] < .21 and t["tongue"] < 1191
    assert props(A.load(5670, cargo_front=1), 5.85)["tongue"] > 1191


def test_results_pass_at_88_down_to_18_percent():
    r = J("layout_final_sway")
    assert all(max(v["left"]["88"]) < .05 for v in r.values()) and max(r["own weight|planned 20%, slid to 18%"]["left"]["105"]) > .05


def test_short_form_of_a_trailer_matches_the_itemised_house():
    d = C.C["trailers"]["gooseneck now"]
    for w, kw in (("planned", {}), ("rear", dict(cargo_rear=1)), ("front", dict(cargo_front=1))):
        t, u = C.state(d, 5.85, w), props(A.load(5670, **kw), 5.85)
        assert t["tongue"] == pytest.approx(u["tongue"], rel=.01) and t["iz"] == pytest.approx(u["iz"], rel=.04)


def test_chosen_axle_places_pass_sway_and_the_loading_rule_holds():
    r = J("compare_cases"); T = C.C["trailers"]
    for n, a in (("gooseneck now", 5.85), ("gooseneck 1 m shorter, high", 5.35), ("bumper-pull 8.0 m, high", 6.66)):
        assert all(max(r[f"{n}|{a}|{w}"]["left"]) < .05 for w in C.LOADS)
        u, t = C.rule(T[n], a), C.state(T[n], a); f = T[n]["front"] + .4
        assert t["tongue"] + u["add"] * (1 - f / a) == pytest.approx(T[n]["hitch_max"])
    assert max(r["bumper-pull 8.0 m, high|6.58|rear"]["left"]) > .05


def test_spring_bars_move_load_to_the_front_axle():
    d = C.C["trailers"]["bumper-pull 8.0 m"]; ov, _ = C.setup(d); t = C.state(d, 6.66); g = C.Q.rig(t, 6.66, A.SHORT, tk=dict(overhang=ov))
    M0, g0 = C.bars(g, t, 6.66, 0); M, h = C.bars(g, t, 6.66, 1); assert M0 == 0 and g0["truck_axles"] == g["truck_axles"]
    assert h["truck_axles"][0][1] > g["truck_axles"][0][1] and h["truck_axles"][1][1] < g["truck_axles"][1][1] and h["trailer_axles"][0][1] > g["trailer_axles"][0][1]


def test_leaning_house_lifts_a_wheel_no_later_than_a_stiff_one():
    t = props(A.load(), 5.85); stiff = 1.01 * t["x"] / 5.85 / (t["z"] - C.Q.N["hitch_z"] * (1 - t["x"] / 5.85))       # half track over height, less what the hitch holds
    assert .45 < J("layout_final_tip")["merged layout|88"]["turn_lift_g"] < stiff


def test_ride_model_rests_on_its_wheels():
    q = ride.model(2.0, .25, 2.0); assert q["m"].sum() + 2 * ride.AXLE["un"] == pytest.approx(sum(r[0] for r in ride.ROWS), rel=1e-3)
    assert ride.road(2.2) * 1e6 == pytest.approx(16, rel=.1)            # ISO 8608 class A, whose IRI is 2.2 by the usual formula
