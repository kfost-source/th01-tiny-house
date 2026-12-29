# SPDX-License-Identifier: GPL-3.0-or-later
"""Battery in the floor: sizes, places, weights and beams a second way, and the stored results are fresh."""
import importlib.util, math
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("floor_pack", ROOT / "sim/floor-pack/pack.py"); K = importlib.util.module_from_spec(_s); _s.loader.exec_module(K)
EPT, ROY, SPLIT, AHEAD = "EPT 48 V", "RoyPow MBmax14.3H", "one between, one behind", "both ahead of the axles"


def test_stored_results_are_fresh(): assert (ROOT / "sim/floor-pack/results.txt").read_text(encoding="utf-8") == K.report()


def test_tray_and_height_by_hand():
    assert K.tray(EPT) == pytest.approx((810 + 48, 465, 250 + 6 + 4)); assert K.lowest(EPT) == pytest.approx(700 - 41 - 20 - 1 - 5 - 250 - 4 - 40 - 27)
    assert K.between_tubes() == pytest.approx((5630 - 2437 - 150 - 450 + 51 + 14, 5630 - 2437 - 150 + 450 - 51 - 14))


def test_moving_air_ahead_and_behind():
    assert K.layouts(EPT)[SPLIT] and K.layouts(ROY)[SPLIT] and not K.layouts("Expion360 Edge")[SPLIT]; long, short, _ = K.body(EPT); assert short == 465 + 40 + 120
    for a, b in K.B["places"]["split"].values(): assert a + short <= b
    assert K.air_left(EPT) == K.air_left(ROY) == pytest.approx((627 - 465) / 2 - 60) and K.air_left("Expion360 Edge") == pytest.approx(4.5)
    assert not K.layouts("RoyPow S51150A-A")[SPLIT] and not K.layouts("Victron SuperPack NG")[SPLIT]


def test_mg_hangs_sixteen_too_low(): assert K.lowest("MG RS230") == pytest.approx(274 + 10) and K.lowest(ROY) > 300 and K.layouts("MG RS230")[SPLIT]


def test_expion_leaves_room_for_the_pipe():
    n = "Expion360 Edge"; assert K.packs(n) == 8 and K.tray(n)[:2] == (558 * 2 + 10 + 44, 450 + 48) and 1823 - 29 - (1073 + K.tray(n)[0] / 2) >= 80


def test_weight_and_hitch_by_moments():
    w = K.weight(EPT, SPLIT); kg = sum(w.values()); assert w["batteries"] == 204 and w["fire floor over both bays and between them"] == pytest.approx(1.44 * 1.647 * 19.1 + 4)
    xs = K.middles(EPT, SPLIT); m, h, _ = K.balance(kg, xs); assert K.balance(kg, [K.centre(EPT, SPLIT)])[1] < h; assert m == pytest.approx(5659 - 403 + kg)
    lever = (5659 * 2175 - 403 * 4167 + kg / 2 * sum(xs)) / m; assert h == pytest.approx((5630 - 2437 - lever) / 5630)
    assert K.balance(kg, K.middles(EPT, AHEAD))[1] > h > .18


def test_cross_tubes_by_statics():
    q = K.arms(ROY, 140); a = (1500 - 858) / 2; iw, iu = (80 * 60 ** 3 - 72 * 52 ** 3) / 12, (60 * 80 ** 3 - 52 * 72 ** 3) / 12; p = 140 * 9.81 * 20
    tip = p * (598 - (700 - 67 - 123.5)) / 565 / 2; assert q["along"] == pytest.approx(p / 4 * a * 30 / iw + tip * a * 40 / iu, rel=1e-6)
    sag = 140 * 9.81 / 4 * a * a * (3 * 1500 - 4 * a) / 6 / 210000 / iw; assert q["hertz along"] == pytest.approx(math.sqrt(9810 / sag) / 2 / math.pi)


@pytest.mark.parametrize("name", [ROY, "EPT 48 V", "Expion360 Edge"])
def test_arms_hold_each_choice_and_one_may_be_missing(name):
    for miss in (0, 1): q = K.arms(name, K.hung(name), miss); assert max(q["along"], q["up"]) < 700 and min(q["hertz along"], q["hertz up"]) > 30


def test_pipes_clear_what_they_pass(): assert min(K.ducts(K.middles(ROY, SPLIT))["gaps"].values()) >= 0 and len(K.ducts([0, 0])["gaps"]) == 6


def test_one_cell_poison(): assert K.poison(ROY) == pytest.approx([.896 * 16, .896 * 36])


def test_pipes_stand_off_doors_and_windows():
    q = K.pipe_to_openings(); assert q["glass door"] == pytest.approx(math.hypot(147, 770) - 65, abs=1) and min(q.values()) == q["glass door"] > 700
    assert K.pipe_to_openings([(4940, 490)])["glass door"] < 200      # the place given up


def test_crash_room(): q = K.crash(EPT); assert q["rear tube to bar"] == 4890 - 3652 - 625 > 580 and q["battery to body"] == 4813 - 3652 - 80 - 20 - 425 and q["battery to bar"] == 4890 - 3652 - 80 - 20 - 425


def test_jacket_by_its_two_heat_flows():
    t = K.jacket_outside(500); inside = 2 * math.pi * .06 * (500 - t) / math.log(66 / 41); assert inside == pytest.approx(10 * 2 * math.pi * .066 * (t - 35))


def test_rail_loads(): q = K.rail_loads(ROY); assert q["along"] == pytest.approx(K.hung(ROY) * 9.81 * 20 / 4000) and K.rail_loads(ROY, 1)["up"] == pytest.approx(2 * q["up"])


def test_open_frame_replaces_the_closed_tray():
    w, c = K.weight(ROY, SPLIT), K.closed(ROY, SPLIT); assert w["open steel frames"] == 40 and not any(k.startswith(("trays", "steel lids", "ribs")) for k in w) and K.tray(ROY) == (858, 465, 257)


def test_road_parts_are_counted_once():
    w = K.weight(ROY, SPLIT); assert sum(K.B["road"]["kg"].values()) == pytest.approx(71.0) and sum(k.startswith("guard") for k in w) == 1 and not any("tire" in k for k in w)


@pytest.mark.parametrize("name", [ROY, EPT, "Expion360 Edge"])
def test_groups_hold_every_line_once(name): assert sum(K.grouped(name, SPLIT).values()) == pytest.approx(sum(K.weight(name, SPLIT).values()))


def test_three_ways():
    import sys; sys.path.insert(0, str(ROOT / "sim/floor-pack")); import pack_ways as W
    a, b, c = (W.lines("MG RS230", w) for w in ("apart", "together", "single")); assert list(a) == list(b) == list(c) and b["batteries"] == 190 == 2 * c["batteries"]; assert sum(c.values()) < sum(b.values()) < sum(a.values()) - 10
    x0, x1 = W.ONE["battery"]; t0, t1 = 5056 - 2437 + 51, 5956 - 2437 - 51; assert x1 - x0 == 653 and t0 + 20 + 10 < x0 - 61 and x1 + 5 + 15 + 10 < t1 - 20 and t1 - t0 == 798      # plugs 61 ahead of the sockets, 15 of fittings at the outlet, axles 20 either way; h = W.pipe_heights(); assert h["over axle tube"] > 20 and h["under rear tube"] > 15; assert 2 * 389 + W.ONE["gap"] < W.GUARD_WIDTH < 1442
    q = W.one_place_tubes(); assert q["along"] < 700 and q["bar alone"] < 355 and q["hertz along"] > 30


def test_cad_file_matches_the_decision():
    import sys, yaml; sys.path.insert(0, str(ROOT / "sim/floor-pack")); import pack_ways as W
    d = yaml.safe_load((ROOT / "sim/floor-pack/dec-055.yaml").read_text(encoding="utf-8")); b, h = d["boxes"], W.pipe_heights()
    for n in ("battery_1", "battery_2"): assert [b[n][a][1] - b[n][a][0] for a in "xyz"] == d["product"]["size"] and b[n]["x"] == W.ONE["battery"] and b[n]["z"] == h["battery"]
    assert [b["cross_tube_front"]["x"][0], b["cross_tube_rear"]["x"][1]] == W.ONE["room"] and d["gas_outlets"]["z"] == h["outlet"]
    assert round(sum(W.lines("MG RS230", "together").values())) == d["weight_kg"]["complete"]
    web = d["axle_hangers"]["inner_faces_y"]
    for n in ("front", "rear"): y = b[f"cross_tube_{n}"]["y"]; assert y[0] - web[0] == web[1] - y[1] == d["rail_angles"]["shims_each_end"]
    under, z = d["gas_outlets"]["under_sun_rail"], [p[1] for p in d["gas_outlets"]["pipe_middle_x_z"]]; assert z == sorted(z, reverse=True) and under["middle_z"] < z[-1] and under["top_z"] == under["middle_z"] + 41 < 394      # water runs down to the low point


def test_frame_and_joints_hold():
    import sys; sys.path.insert(0, str(ROOT / "sim/floor-pack")); import pack_joints as J
    for c in J.CASES:
        for part, share in J.used(c).items(): assert 0 <= share < (1 if c.startswith("crash") else .35), (c, part)
    assert max(J.shared().values()) < 1 and max(J.pipe_guard().values()) < 1


def test_forward_stop_clears_plugs_and_holds():
    import sys, yaml; sys.path.insert(0, str(ROOT / "sim/floor-pack")); import forward_stop as S
    d = yaml.safe_load((ROOT / "sim/floor-pack/dec-055.yaml").read_text(encoding="utf-8")); b, m = d["boxes"], d["module"]
    for n in (1, 2):
        y0 = b[f"battery_{n}"]["y"][0]; assert b[f"box_{n}"]["x"][1] - b[f"box_{n}"]["x"][0] == m["box_x"] and b[f"box_{n}"]["x"][0] - m["sockets_ahead_of_box"] == b[f"battery_{n}"]["x"][0]
        for leg in (2 * n - 1, 2 * n):
            l, k = b[f"front_leg_{leg}"], b[f"front_block_{leg}"]; assert l["x"][1] < k["x"][0] and k["x"][1] == b[f"box_{n}"]["x"][0] and sum(l["y"]) / 2 - 323 == pytest.approx(S.ARMS[leg - 1], abs=.5)
            for plug in (m["power"]["minus_across"], m["power"]["plus_across"]): assert min(abs(e - y0 - plug) for e in l["y"]) > 27      # half a plug of 38 and at least 8 of air
    parts = ("cross tube", "leg", "weld of leg to tube", "side beam at the front corner", "the same with two corner plates", "corner plates")
    for missing in (0, 1, 2): assert all(S.forward(20, 1, missing)[k] < 1 for k in parts)
    assert S.old_bolts(S.forward(20)["twist on one side beam, kN m"] * 1e6) > 1 and S.forward(20)["weld of side beam to tube, no plates"] > 1      # why the corner is welded, with plates
    for n in range(1, 5):
        foot, plate = b[f"rear_foot_{n}"], b[f"cradle_plate_rear_{n}"]; assert foot["z"][0] == plate["z"][1] == b[f"front_leg_{n}"]["z"][0] and b[f"hanger_rear_{n}"]["z"] == [b["guard"]["z"][1], plate["z"][0]]
        assert all(foot["y"][1] <= b[f"battery_{m}"]["y"][0] or foot["y"][0] >= b[f"battery_{m}"]["y"][1] for m in (1, 2)) and b["guard"]["y"][0] < foot["y"][0] and foot["y"][1] < b["guard"]["y"][1]
        block = b[f"rear_block_{n}"]["y"]; assert max(block[0] - foot["y"][1], foot["y"][0] - block[1]) >= 3
    for n in (1, 2):
        for end in ("front", "rear"): cross = b[f"cradle_cross_{end}_{n}"]; assert cross["y"] == [b[f"cradle_plate_{end}_{2 * n - 1}"]["y"][1], b[f"cradle_plate_{end}_{2 * n}"]["y"][0]] and cross["x"][0] < b[f"cradle_plate_{end}_{n}"]["x"][1] and (end == "rear" or cross["x"][0] >= b[f"box_{n}"]["x"][0])
    assert S.strip(22500, 12) < 1 < S.strip(22500, 8) and S.plate() < 1 and S.plate(8, 6., 75) < 1
    assert S.forward(20)["tube bends, mm"] < 13 and S.feet() < 1 and S.hertz()["both ends"] > 30


def test_parts_do_not_meet_and_the_battery_comes_down():
    """Boxes of dec-055.yaml only: no two solid parts overlap, and a battery with cradle, plugs and 15 mm at the outlet passes straight down between legs, strips and axle tubes moved 20 mm forward and 15 back."""
    import itertools, yaml
    d = yaml.safe_load((ROOT / "sim/floor-pack/dec-055.yaml").read_text(encoding="utf-8")); b = d["boxes"]; meet = lambda p, q: all(p[a][0] < q[a][1] - .01 and q[a][0] < p[a][1] - .01 for a in "xyz")
    solid = {n: {a: v[a] for a in "xyz"} for n, v in b.items() if not n.startswith(("battery", "keep_free", "fire_floor_edge"))}; r = d["rail_angles"]
    for part in ("web_leg", "tube_leg", "shoe"):
        for i, x in enumerate(r[part]["x"]):
            for side, y in (("sun", r[part]["y"]), ("door", [2146 - v for v in r[part]["y"][::-1]])): solid[f"rail {part} {i} {side}"] = {"x": x, "y": y, "z": r[part]["z"]}
    for i, x in enumerate(d["axle_tubes"]["x"]):
        for move in (-d["axles_may_move"]["forward"], 0, d["axles_may_move"]["back"]): solid[f"axle {i} {move}"] = {"x": [v + move for v in x], "y": [283, 1863], "z": d["axle_tubes"]["z"]}
    solid["dirty tank"] = {"x": [3775, 4435], "y": [390, 1756], "z": [547, 697]}; joined = lambda p, q: all(n.startswith(("axle", "rail")) for n in (p, q))
    assert not [(p, q) for (p, u), (q, v) in itertools.combinations(solid.items(), 2) if meet(u, v) and not joined(p, q)]
    for n in (1, 2):
        s = b[f"box_{n}"]; y0 = s["y"][0]; own = [s, *(b[f"cradle_cross_{e}_{n}"] for e in ("front", "rear")), *(b[f"{k}_{i}"] for i in (2 * n - 1, 2 * n) for k in ("front_block", "rear_block", "cradle_plate_front", "cradle_plate_rear"))]
        own += [{"x": [s["x"][0] - 132, s["x"][0]], "y": [y0 + c - 20, y0 + c + 20], "z": [470, 604]} for c in (107, 282)]; o = d["gas_outlets"]; own += [{"x": [s["x"][1], o["x"] + 15], "y": [o["y"][n - 1] - 41, o["y"][n - 1] + 41], "z": [o["z"] - 41, o["z"] + 41]}]
        own += [{"x": [s["x"][0] - 33, s["x"][1] + 33], "y": [y0 + 24, y0 + 365], "z": [s["z"][1] - 64, s["z"][1]]}]
        stay = {k: v for k, v in solid.items() if not k.startswith(("cradle", "guard", "hanger", "box", "front_block", "rear_block"))}
        for down in range(2, 460, 4):
            for p in own: hit = [k for k, v in stay.items() if meet({**p, "z": [v - down for v in p["z"]]}, v)]; assert not hit, (n, down, p, hit)


def test_fire_floor_makes_room_for_the_knees():
    """The hangers' last sizes (DEC-074) are in the battery's CAD file; the knees keep clear of battery, angles and guard within the axles' play; the main board has no notch and leaves room for the bolts; jacket and cap leave rail and floor no warmer than the hanger alone did."""
    import yaml
    import knee_notch as N
    d = N.D; h, f = d["axle_hangers"], N.F1["axles"]; o = N.HOUSE; plate = yaml.safe_load((ROOT / "sim/gooseneck/axle_hanger.yaml").read_text(encoding="utf-8"))["plate"]
    assert h["plate"] == N.F1["hanger_bolts"]["plate"]["rear"][1] and h["inner_faces_y"] == [N.MID - N.FACE + h["plate"], N.MID + N.FACE - h["plate"]] and h["z"] == f["hangers"]["z"] and [[v + o for v in x] for x in h["x"]] == f["hangers"]["x"] and [v + o for v in h["tube_middles_x"]] == f["tubes"]["x_middle"]
    b = N.F1["hanger_bolts"]; assert all(sorted(v + o for v in c) == sorted({*b[e]["hanger"], *b[e]["tube"]}) for c, e in zip(h["columns_x"], ("front", "rear"))) and plate["outline"][0][1] == h["z"][1]
    room = N.room(); assert all(l[0][0] >= 3 for l in room.values()) and min(room["front", d["axles_may_move"]["back"]])[2] == "web_leg 1" and min(N.wrapped(e, m) for e in ("front", "rear") for m in N.MOVES) > 10
    ends = N.ends(); assert ends.pop("rear hanger as made to the packer, axles back (so it is cut at x 3748)") < 0 < min(ends.values())
    k = d["fire_floor_at_the_rear_knees"]; board = d["boxes"]["fire_floor"]; j = d["fire_floor_joint"]; p = k["piece"]; foot = N.H["foot"]["x"]; c = h["tube_middles_x"]
    assert k["steel_through_it"]["x"] == [c[1] + v for v in foot["rear"]] and p["x"][0] < k["steel_through_it"]["with_the_axles_moved_x"][0] == c[1] + foot["rear"][0] - 20 and p["x"][1] > k["steel_through_it"]["with_the_axles_moved_x"][1] == c[1] + foot["rear"][1] + 15
    assert c[0] + foot["front"][1] + 15 < board["x"][0] and k["steel_through_it"]["y"][1] < p["y"][0] < p["y"][1] == j["lower_board_ends_y"][0] and board["y"] == j["upper_board_ends_y"] and d["boxes"]["fire_floor_edge_sun"]["y"][1] == board["y"][0] and d["boxes"]["fire_floor_edge_door"]["y"][0] == board["y"][1]
    assert board["y"][0] < d["boxes"]["battery_1"]["y"][0] - 100 and board["y"][1] > d["boxes"]["battery_2"]["y"][1] + 100; q = N.bolt(); assert q["was"] < q["needs"] < q["now"]
    before, bare, kept = (N.heat(800, **a) for a in (dict(knee=False), {}, dict(jacket=25, cap=10))); assert all(u <= v for u, v in zip(kept[-1], before[-1])) and bare[-1][0] > 1.4 * before[-1][0] and N.past(kept, 1, 75) < 30 and N.past(kept, 2, 75) < 15
    assert (ROOT / "sim/floor-pack/knee_notch.txt").read_text(encoding="utf-8") == N.report()


def test_covers_slow_the_heat_from_the_hangers():
    """Cures 3 and E match the CAD file; every cure stays under the 30 asked; covers without the battery's tube ends bring next to nothing; small gaps spoil the cure; the text file is the program's own."""
    import rail_heat as R
    c = R.D["rail_heat_covers"]; full = R.FULL; assert (c["hanger_jacket"]["wool"], c["inner_board"]["t"], c["knee_bar_wrap"]["from_the_upper_bolt"], (c["tube_jacket"]["outboard"], c["tube_jacket"]["inboard_of_the_hanger"])) == (full["low"], full["board"], full["knee_bar"], full["tube"]) and c["cross_tube_ends"]["length"] == full["ends"]
    skin = {f: [R.when("floor skin 75 C", R.run(f, **k)) for k in R.CURES.values()] for f in (800, 1000)}; three = list(R.CURES).index(R.THREE); assert all(v[three] > 2 * v[2] and max(v) < 30 for v in skin.values())
    assert all(v[i] < v[2] + 1.1 for v in skin.values() for i, n in enumerate(R.CURES) if n[:2] in ("1.", "2c")) and R.when("floor skin 75 C", R.run(800, **full, bare_part=.03)) < 12
    assert (ROOT / "sim/floor-pack/rail_heat.txt").read_text(encoding="utf-8") == R.report()


def test_smallest_covers():
    """Against a battery fire the 11 kg pass 7.5 minutes at 800 and 1,000 C whole, and at 800 C with 3 of 100 open, and miss it at 1,000; wheel box covers miss it at 1,000 C even whole; bare flanges or a rail without its boards spoil the tube ends' covers."""
    import floor_spots as F, rail_heat as R
    c = R.D["fire_covers_smallest"]; w = c["sheet"]["wool"]; k = F.kilos(); skin = lambda fire, **a: R.when("floor skin 75 C", R.run(fire, **{**R.ENDS, **a})); through = lambda fire, foam, mm=w, bare=0.: F.run(fire, mm, F.WOOL if mm else None, foam, bare=bare)[1]
    assert c["tube_ends"]["tube_length"] == R.ENDS["ends"] and [c[n]["kg"] for n in ("tube_ends", "floor_ahead", "floor_behind")] == [round(R.kilos()["E"]), round(k["floor ahead of the fire floor"]), round(k["floor behind it to x 3,990"])]
    assert all(through(f, 135) > 7.5 and skin(f) > 8 and through(f, 135, 0) < 2.5 and through(f, 40, 0) < 1.2 and skin(f, outer="web") < 4 and skin(f, board=0, outer="none") <= 2 for f in (800, 1000))
    assert min(through(800, 135, bare=.03), skin(800, bare_part=.03)) > 7.5 > max(through(1000, 135, bare=.03), skin(1000, bare_part=.03)) and through(1000, 40) < 7.5
    assert (ROOT / "sim/floor-pack/floor_spots.txt").read_text(encoding="utf-8") == F.report()


def test_rail_boards_and_wheel_box():
    """The rail's outer board stands inside the channel, from flange to flange, clear of legs; a steel liner alone buys at most about a minute at a wheel box in a full fire, 13 mm of wool on it over five; the weights are the programs'."""
    import floor_spots as F, rail_heat as R
    import yaml
    F1 = yaml.safe_load((ROOT / "chassis/frame-v1.yaml").read_text(encoding="utf-8")); b = R.D["rail_fire_boards"]; f = F1["rails"]; o = b["outer"]; assert o["y"][0] == 1073 - f["b"] - f["web"][0] and f["z"][0] + f["tf"] + 2 < o["z"][0] and o["z"][1] < f["z"][1] - f["tf"] - 2 and b["lip"]["z"][1] <= 700
    assert all(not o["x"][0] < F1["legs"][n]["x"] - 2437 < o["x"][1] for n in ("front", "rear")) and [b["kg"][k] for k in ("outer_and_lip", "inner", "pads_and_wraps")] == [round(v) for v in list(R.kilos().values())[:3]] and R.D["wheel_box_liner"]["kg_each"] == round(F.kilos()["the same with wool 13"])
    m = R.D["axle_hangers"]["tube_middles_x"]; assert b["tube_wrap"]["x"] == [[round(c) - 90, round(c) + 85] for c in m] and b["hanger_pad"]["wool"] == R.FIT["plate"]
    floor = lambda **k: R.when("floor skin 75 C", R.run(800, minutes=10, **k)); assert floor(**R.FIT) >= 6.5 > 5 > floor(**{**R.FIT, "plate": 0, "tubes_bare": True}) and floor(**{**R.FIT, "leak": (R.LEAK, 99.), "wet": 3.}) >= 5.5
    assert floor(**R.FIT, high="pad") >= 6.5 > 4.5 >= floor(**R.FIT, high="bare") and floor(**R.FIT, web=.0074, bracket=13) >= 6 > 4 >= floor(**R.FIT, web=.0074, bracket=0)
    flame = lambda n, **k: F.run(800, *F.BOX[n], 40, limit=300, **k)[1]; assert flame("as drawn") < 1 < flame("steel 0.4 with 15 mm of air") < 2.5 and flame("steel 0.4 with wool 13") > 6 and flame("as drawn", grow=5) > 3
