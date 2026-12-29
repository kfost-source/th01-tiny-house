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


def test_deck_shell_sits_over_the_truck():
    for w, n in (("short", 1), ("ball", 0)):
        A.use(w); assert len([r for r in A.B if r[1] == "deck shell"]) == n
    A.use("short"); assert A.place("shell", "deck shell", 0, 0)[0] == pytest.approx(1.075)


def test_chassis_parts_replace_the_interior_lists_chassis():
    for w in ("short", "ball"):
        A.use(w); names = [r[1] for r in A.B if r[0] == "chassis"]; assert "lower frame" not in names and "tongue" not in names and len(names) > 15
    A.use("short")


def test_chosen_axle_place_keeps_the_hitch_in_its_limits():
    A.use("short"); a = A.AX
    for tot in (None, 5670):
        for kw in ({}, dict(cargo_rear=.5), dict(cargo_front=.5)): t = props(A.load(tot, **kw), a); assert t["frac"] >= .18 and t["tongue"] <= 1250


def test_battery_group_stands_behind_the_wheels():
    A.use("short"); b = [r for r in A.B if r[1].startswith(A.WITH)]; assert len(b) == 4 and sum(r[2] for r in b) == pytest.approx(361)
    assert sum(i[0] for i in A.load() if i[1] == A.BATTERY) == pytest.approx(361) and A.AX + .15 < A.BATTERY - .31 and A.BATTERY + .31 < A.PIN + 4.676


def test_results_pass_at_88_down_to_18_percent():
    assert all(max(v["left"]["88"]) < .05 for v in J("layout_short_sway").values())


def test_chosen_axle_places_pass_sway_and_the_loading_rule_holds():
    r = J("compare_cases"); T = C.C["trailers"]
    for n, a in (("gooseneck, battery behind the wheels", 5.67), ("bumper-pull, battery behind the wheels", 7.74), ("bumper-pull as drawn", 7.02)):
        assert all(max(r[f"{n}|{a}|{w}"]["left"]) < .05 for w in C.LOADS)
        t = C.state(T[n], a); assert r[f"{n}|{a}|planned"]["hitch_kg"] == pytest.approx(t["tongue"])               # results belong to the lists in the folder
        u = C.rule(T[n], a); f = T[n]["front"] + .4; assert t["tongue"] + u["add"] * (1 - f / a) == pytest.approx(T[n]["hitch_max"])
    A.use("short")


def test_longer_tongue_only_moves_the_house_back():
    T = C.C["trailers"]; a, b = C.state(T["bumper-pull as drawn"], 7.24), C.state(T["bumper-pull, tongue 0.5 m longer"], 7.74); A.use("short")
    assert a["m"] == pytest.approx(b["m"]) and .4 < b["x"] - a["x"] < .51


def test_spring_bars_move_load_to_the_front_axle():
    d = C.C["trailers"]["bumper-pull as drawn"]; ov, _ = C.setup(d); t = C.state(d, 7.16); A.use("short"); g = C.Q.rig(t, 7.16, A.SHORT, tk=dict(overhang=ov))
    M0, g0 = C.bars(g, t, 7.16, 0); M, h = C.bars(g, t, 7.16, 1); assert M0 == 0 and g0["truck_axles"] == g["truck_axles"]
    assert h["truck_axles"][0][1] > g["truck_axles"][0][1] and h["truck_axles"][1][1] < g["truck_axles"][1][1] and h["trailer_axles"][0][1] > g["trailer_axles"][0][1]


def test_leaning_house_lifts_a_wheel_no_later_than_a_stiff_one():
    A.use("short"); a = A.AX; t = props(A.load(), a); stiff = 1.01 * t["x"] / a / (t["z"] - C.Q.N["hitch_z"] * (1 - t["x"] / a))       # half track over height, less what the hitch holds
    assert .45 < J("layout_short_tip")["as drawn|88"]["turn_lift_g"] < stiff


def test_ride_model_rests_on_its_wheels():
    q = ride.model(2.0, .25, 2.0); assert q["m"].sum() + 2 * ride.AXLE["un"] == pytest.approx(sum(r[0] for r in ride.ROWS), rel=1e-3)
    assert ride.road(2.2) * 1e6 == pytest.approx(16, rel=.1)            # ISO 8608 class A, whose IRI is 2.2 by the usual formula


def test_wet_speeds_hold_and_dry_failures_are_named():
    r = {k[len("gooseneck, battery behind the wheels|"):]: v for k, v in J("brake_rules").items() if k.startswith("gooseneck")}
    assert all(v["ok"] for k, v in r.items() if "|48 km/h|" in k and "0.3 g" not in k) and all(v["ok"] for k, v in r.items() if "|56 km/h|340 m|" in k)      # 30 mph in bends, 35 mph elsewhere
    assert {c: r[f"dry|88 km/h|0.18 g|{c}"]["ok"] for c in ("all brakes work", "one axle failed", "one inner wheel failed", "all house brakes failed")} == {"all brakes work": True, "one axle failed": True, "one inner wheel failed": False, "all house brakes failed": False}


def test_ten_mph_under_the_yellow_sign_keeps_the_lane():
    for posted, deg in ((55, 12), (50, 12), (45, 12), (35, 12)):                     # posted speed, side pull there from the ball-bank limit
        assert np.tan(np.radians(deg)) * ((posted - 10) / posted) ** 2 < .15
    r = J("brake_dry"); assert all(v["ok"] for k, v in r.items() if int(k.split()[0]) <= 72 and float(k.split("|")[1][:4]) <= .15)


def test_house_leaves_the_lane_when_the_truck_drifts():
    import brake_turn as B
    t = np.arange(0, 10, .01); R_ = 300.0; p = 20 * t / R_; off = np.where(t > 6, -(t - 6) * .3, 0.0); q = np.zeros((len(t), 12)); q[:, 0] = t; q[:, 8], q[:, 9], q[:, 10] = (R_ + off) * np.sin(p), R_ - (R_ + off) * np.cos(p), p
    r = B.look(dict(hist=q.tolist(), folded=False), 7.0); assert r["radius"] == pytest.approx(R_, rel=.01) and r["hitch"] == pytest.approx(-1.2, abs=.02) and not r["ok"]


def test_weight_error_forward_limit_is_the_hitch():                                # older runs, with the former 1,276 kg
    v = J("weight_error")["gooseneck, battery behind the wheels|5.67"]; assert v["planned_kg"] + 5670 * v["forward_planned"] / 5.67 == pytest.approx(1276)


def test_balance_rule_room_is_what_moving_a_part_uses():
    import balance_rule as K
    q = K.rule(5.67)["5,670 kg"]; assert q["half"][0] < q["x"] < q["half"][1] and 5670 * (q["half"][1] - q["x"]) > 400 and 5670 * (q["x"] - q["half"][0]) > 330
    A.use("short"); it = A.load(5670); part = 400 / (4.649 - 2.2); t = props(it + [(-part, 2.2, 1.0, .5)], 5.67); r = props(it + [(-part, 2.2, 1.0, .5)] + [(-135, q["x"] - 0, 1.3, .6), (135, q["x"], 1.3, .6)], 5.67)
    assert t["m"] * (.82 * 5.67 - t["x"]) == pytest.approx(5670 * (.82 * 5.67 - q["x"]) - 400, abs=1) and r["m"] == pytest.approx(t["m"])


def test_wind_rule_keeps_a_wheel_down_with_a_gust_above_the_forecast():
    r = J("wind_rule"); assert len(r) == 15 and all(min(v) > .02 for v in r.values()) and all(min(v) > .2 for k, v in r.items() if k.startswith("bad"))
    w = J("wind_steps")["bad: 4,950 kg, 70 mm off, 50 mm higher|88|0"]; assert w[-1][0] == 0                                      # 16 m/s at 88 km/h: SAF-30 is not met


def test_quarter_full_tanks_fail_and_the_travel_state_passes():
    r = J("water_sway"); w = lambda n: max(max(v["left"]) for k, v in r.items() if k.startswith(n))
    assert w("garden 33 kg (storage") < .05 < min(w("rear waste tank, a quarter"), w("drinking tank, no inner walls, a quarter"), w("front waste tank, a quarter"))


def test_added_part_between_the_limits_harms_both():
    import balance_rule as K
    A.use("short"); a = 5.67; it = A.load(5404); t = props(it, a); room = lambda t: (t["m"] * ((1 - K.LOW) * a - t["x"]), a * (K.MOST - t["tongue"]))
    for kg, x in ((100, 5.0), (100, 3.0), (100, 6.5), (-100, 5.0), (-100, 3.0), (-100, 6.5)):
        u = props(it + [(kg, x, 1.0, .5)], a); assert [p - q for p, q in zip(room(t), room(u))] == pytest.approx(K.cost(kg, x, a), abs=.5)
    assert min(K.cost(100, 5.0, a)) > 0 and max(K.cost(-100, 5.0, a)) < 0


def test_water_allowed_as_dry_stays_under_the_limit():
    r = J("water_dry"); assert all(v < .05 for k, v in r.items() if k.startswith("4 + 3 + 2")) and r["8 + 5 + 3 L|rear tank ahead of the axles|0.18"] > .05


def test_plan5_last_check():
    """The house of 2026-12-29, as planned and with 40 kg moved to the rear: one scale range and every cell of the driving table."""
    for t in ("", "_rear40"):
        h, w, q = J("plan5_hitch" + t), J("plan5_wind" + t), J("plan5_water" + t)
        assert .188 * 5670 < 1070 < h["5670|5.61"]["tongue"] < 1225 < h["5951|5.61"]["tongue"] and h["5100|5.61"]["frac"] > .188
        assert all(max(v["left"]) < .05 for v in J("plan5_sway" + t).values())
        assert max(x for k, v in q.items() if k.startswith(("nothing", "4 + 3", "one", "two")) and "|18%|" not in k for x in v.values()) < .05
        keep = [x[0] for v in w.values() for c, x in v.items() if not c.startswith("bend 0.10 g 1")]; assert min(keep) > .04
        assert min(v["bend 0.10 g 10 mph"][0] for k, v in w.items() if k.endswith("|12")) < .01           # why the last row says 5 mph in bends
    assert 18 < J("plan5_hitch")["5670|5.61"]["tongue"] - J("plan5_hitch_rear40")["5670|5.61"]["tongue"] < 22
