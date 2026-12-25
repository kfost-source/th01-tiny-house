# SPDX-License-Identifier: GPL-3.0-or-later
import math, importlib.util, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/covers"))
spec = importlib.util.spec_from_file_location("windows", ROOT / "sim/windows/windows.py"); W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
spec = importlib.util.spec_from_file_location("window_plate", ROOT / "sim/windows/plate.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)


def test_whole_plate_against_a_published_case():      # plastic plate, 6.28 m square, 12 mm, 800 Pa, edges free to slide: 322 mm by finite elements, as read by the reviewer (PMC10647286); small push: 0.00406 q a4 / D (Timoshenko)
    p = P.Plate(6.28, 6.28, .012, e=2.4e9, nu=.38)
    assert abs(p.solve(1e-3).top_bulge() / (.00406 * 1e-3 * 6.28 ** 4 / p.d) - 1) < .01
    for q in (50, 200, 800): p.solve(q)
    assert abs(p.top_bulge() - .322) < .005


def test_table_belongs_to_todays_panes():
    a, b = W.pane(W.PICK["garden"]); p = P.Plate(a / 1e3, b / 1e3, .0032)
    for q in (50, 200, 700): p.solve(q)
    assert abs(p.stress()[0] / W.curve(W.PICK["garden"], 3.2, 700, 2) - 1) < .02 and abs(p.mean_bulge() / W.curve(W.PICK["garden"], 3.2, 700, 1) - 1) < .02
    assert set(W.curves()) == {(*W.pane(q), t) for q in W.PICK.values() for i in (0, 1) for _, t in W.builds(q, i)}


def test_gas_between_panes_by_hand():      # a pane that hardly gives keeps the whole difference in height: 101,325 less 79,495 Pa
    assert abs(W.air(2000) - 79495) < 50
    soft, stiff = (max(W.glass(W.PICK[k], 0, 2000)) for k in ("garden", "kitchen")); assert soft < stiff and max(W.glass(W.PICK["kitchen"])) < .01


def test_every_way_out_passes_the_oval(): assert all(W.passes(W.way(W.PICK[k])) for k in W.C["escapes"]) and not W.passes((600, 420))


def test_glass_holds_twice_the_wind():
    assert all(W.margin(p) >= W.C["factor"] and W.margin(p, W.C["wind"]["in"]) >= W.C["factor"] for p in W.PICK.values()) and all(W.margin(W.PICK[k], c) >= W.C["factor"] for k, c in W.C["wind"]["out_high"].items())


def test_climb_and_coming_down():
    H = W.C["height"]; assert all(W.valley(p, 2) <= W.C["stress_mpa"] and W.climb(p, 1, H["warm_k"]) >= 2500 for p in W.PICK.values()) and W.climb(W.PICK["garden"], 2, H["warm_k"], H["factory"]) + H["factory"] >= 2600


def test_leaf_with_one_latch_open(): assert all(max(W.upright(p)[2:4]) <= W.C["upright"]["bend_mm"] for p in W.PICK.values() if W.own(p))


def test_strips_fit_and_garden_has_its_factor():
    f, k = W.C["frame"]["own frame"], W.C["upright"]["strips"]; assert max(k["out"][0], k["in"][0]) <= f["leaf"] - f["bite"] - 2 * f["wall"] and f["wall"] + k["out"][1] < 14
    p = W.PICK["garden"]; assert W.least_factor(p) >= W.C["wind"]["out"]["garden"] and W.least_factor(p, True) >= W.C["wind"]["in"]


def test_loose_corner_by_hand():      # even load w over half the height, and a point load at the corner: w a4 / 4 EI + 2 P a3 / 3 EI is the most
    ei, load, corner, bow, _ = W.upright(W.PICK["rear door"]); a = 1.93 / 2; assert .9 < corner / (load / 1.93 * a ** 4 / 4 / ei) < 1.4 and bow < 5 * load / 1.93 * 1.93 ** 4 / 384 / ei


def test_front_door_keeps_its_hole(): assert W.C["front"]["clear"][0] >= 818 and W.C["front"]["clear"][1] >= 1986 and W.front("own")[0][0] <= 915 and W.front("own")[0][1] <= 2052


def test_sun_cover():
    x = {k: v[0] for k, v in W.travel().items()}; assert x["rollers down and mats inside"] < .1 * x["nothing"] < .4 * x["nothing"] < x["reflecting mats inside"] < .6 * x["nothing"]


def test_weight_by_hand():
    p = W.PICK["bed, sun"]; g, f, h = W.kg(p); assert abs(g - .846 * .696 * (26.75 + .813)) < .05 and 8 < f < 11 and abs(W.old("bed, sun") - (.76 * 24.5 + 3.5 * 1.5 + .7)) < .01
    assert all(sum(W.kg(q)) - W.old(k) < 7 for k, q in W.PICK.items())      # the coordinator's line for a lighter alternative


def test_heat():
    assert .9 < W.mean_u() < .96 and W.u_air(W.PICK["garden"]) > .85 and W.FRAME_U["opens"] > W.FRAME_U["fixed"]


def test_nothing_meets_when_a_leaf_opens():
    s = importlib.util.spec_from_file_location("window_clash", ROOT / "sim/windows/clash.py"); X = importlib.util.module_from_spec(s); s.loader.exec_module(X)
    for n in X.OPENINGS:
        still, turns = X.scene(n); assert X.way(n, True) >= W.C["limits"]["oval"][1]
        for t in turns: assert all(X.room(n, t, k)[0] >= (1 if t == "leaf" else X.E["sag"] + 1) for k in still if (t, k) != ("latch with its pull", "strikers"))      # the leaf lies on its seal strips when shut


def test_handle_for_a_jam():
    s = importlib.util.spec_from_file_location("window_release", ROOT / "sim/windows/window_release.py"); X = importlib.util.module_from_spec(s); s.loader.exec_module(X); R = W.C["release"]
    assert X.pull(R["wind"], max(R["friction"])) <= W.C["limits"]["force"] and all(n >= 2 for _, n in X.holds().values()) and min(X.shake()) >= 2 and all(X.striker(n)[2] >= W.C["factor"] for n in ("bath", "bed, sun", "rear door")) and R["claw_off"] < R["studs"]["apart"] / 2 and X.parting()[0] < X.parting()[1] and R["slide"]["stroke"] >= (R["slide"]["hole"] + R["slide"]["slot"]) / 2 and W.C["latch_place"]["striker"] == W.C["latch_place"]["free"] + R["striker"]["claw_in"] and X.way_left(True) >= W.C["limits"]["oval"][1]
    assert abs(X.side_load(0) - (180 * 1.75 + 43)) < 1


def test_side_wind_on_the_garden():
    s = importlib.util.spec_from_file_location("window_side_wind", ROOT / "sim/windows/side_wind.py"); X = importlib.util.module_from_spec(s); s.loader.exec_module(X); out, inn = X.cases()
    near = (2.42 - 1.665) / 1.435; b = 1.1 - .3 * math.log10(1.435 * 1.5); assert abs(out[0][1] - (near * b + (1 - near) * .5 + .2)) < .001      # by hand
    pulls = [v for _, v in out]; assert max(pulls[:3] + pulls[5:]) <= W.C["wind"]["out"]["garden"] < min(pulls[3:5]) and inn[0][1] < W.C["wind"]["in"]
    assert min(X.limit(h, k, t, 1) for _, h, k, t in X.AIR) > .99 * pulls[2] and min(X.limit(h, k, t, -1) for _, h, k, t in X.AIR) > inn[0][1]


def load(name): s = importlib.util.spec_from_file_location("window_" + name, ROOT / f"sim/windows/{name}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def test_two_plate_methods_agree():
    a, b = (v / 1e3 for v in W.pane(W.PICK["garden"])); q = 200; g = load("plate_grid").Grid(a, b, 40, 32).curve(.0039, [q / 4, q]); p = P.Plate(a, b, .0039); s = p.solve(q).stress()[0]
    assert abs(g[1][-1] / p.mean_bulge() - 1) < .02 and abs(g[3][-1] / s - 1) < .04


def test_list_for_version_3():
    v = load("version3"); assert abs(v.total("likely") - (W.total() - sum(W.kg(W.PICK["kitchen"])) + 3)) < .01 and 860 + 44 <= 914 and all(v.HERE.joinpath(n).read_text(encoding="utf-8") == t for n, t in v.pages().items())


def test_order_sheets_are_marked_and_current():
    o = load("order_sheets"); assert len(o.pages()) == 5
    for n, t in o.pages().items(): assert "**DO NOT SEND." in "\n".join(t.split("\n")[:4]) and (o.OUT / n).read_text(encoding="utf-8") == t and "@" not in t
    assert all("Not a proven way out" in o.pages()[n + ".md"] for n in ("07b-glass-units", "07c-front-door", "07e-frames"))


def test_bars_hold_without_the_glass_and_leave_the_way():
    b = load("bed_guard"); s, f, bend, *_ = b.bar(); assert abs(s - 1000 * 838 / 4 / ((40 * 20 ** 3 - 34 * 14 ** 3) / 120)) < .01 and f >= 2 and bend < b.G["behind"]
    (room, _), way = b.swing(); assert room > b.K.E["sag"] + 1 and way >= W.C["limits"]["oval"][0] and max(b.gaps()) <= 150 and min(b.neighbours().values()) >= 5 and b.HERE.joinpath("bed-guard.md").read_text(encoding="utf-8") == b.text()
    q = b.flap(); assert min(q["flap"][1], q["rib"][1], q["bars"][1]) >= 2 and b.leaning(b.L.R["friction"][1], b.G["worst_x"]) <= 89 < b.leaning(b.L.R["friction"][2], b.G["worst_x"]) and b.L.push(b.L.side_load(18) + b.lean_load(b.G["worst_x"])) <= 89 and b.bracket(3000)[1] >= 2 and min(q["left"], q["hit"][1]) > 10 and q["lift"] < 20      # the bars bend towards the push bar


def test_window_over_a_burning_wheel():
    o = load("over_wheel"); one, two = (o.heat(k, 800) for k in (450, 900)); assert abs(o.flame(450) - 1.99) < .01 and 60 < one < 90 < two < 116 and abs(o.heat(450, o.O["base"] + 1e3 * o.flame(450)) - 20) < .1
    p = o.O["people"]["slowest"] + o.O["siren"]; assert o.seconds(two, "inner")[0] < o.O["people"]["middle"] + o.O["siren"] and o.seconds(one, "inner")[0] < p and o.seconds(two * .7, "inner")[0] < p < o.seconds(two * .4, "inner")[0] and o.HERE.joinpath("over-wheel.md").read_text(encoding="utf-8") == o.text()


def test_window_ajar():
    a = load("ajar"); assert .1 <= a.GAP < .102 and a.shape(6.6)[0] < .035 and abs(a.air(20, False) - 1e3 * .6 / 3 * a.GAP * .728 ** 1.5 * math.sqrt(9.81 * 20 / 293)) < .01
    assert a.arm(a.load(22))[1] > 2 and a.load(22) < a.L.R["hold_n"] / 3 and a.HERE.joinpath("ajar.md").read_text(encoding="utf-8") == a.text()
