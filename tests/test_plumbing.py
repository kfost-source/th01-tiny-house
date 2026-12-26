# SPDX-License-Identifier: GPL-3.0-or-later
"""Plumbing: every section empties, planted faults are caught, no single fault scalds, results on file are current."""
import copy, csv, json, math, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "water/plumbing"))
pytest.importorskip("networkx")
import empties as C  # noqa: E402
import scald as S  # noqa: E402
import freeze as F  # noqa: E402
import supports as P  # noqa: E402
import loop as LO  # noqa: E402
import tanks as TK  # noqa: E402
D = C.load(); BEST = next(w for w in S.WAYS if w.startswith("5"))


def test_every_section_empties(): assert C.empties(D)[0] == []


@pytest.mark.parametrize("name", [n for n, v in D["nodes"].items() if v.get("drain")])
def test_a_missing_drain_is_caught(name): d = copy.deepcopy(D); d["nodes"][name]["drain"] = False; assert C.empties(d)[0]


@pytest.mark.parametrize("name", [n for n, v in D["nodes"].items() if v.get("air") and not v.get("spare")])
def test_a_missing_air_inlet_is_caught(name): d = copy.deepcopy(D); d["nodes"][name]["air"] = False; assert C.empties(d)[0]

def test_a_spare_air_inlet_is_near_the_limit(): N = D["nodes"]; assert [n for n, v in N.items() if v.get("spare")] == ["VB-BH"] and .25 < N["TMV-2"]["z"] - N["HF"]["z"] < D["rules"]["stub_max_m"]      # the only one the sums could do without


@pytest.mark.parametrize("name", ["CB", "CS", "HB", "HS", "CR", "CE", "HE"])
def test_a_sag_is_caught(name): d = copy.deepcopy(D); d["nodes"][name]["z"] = 0.05; assert C.empties(d)[0]


@pytest.mark.parametrize("name", ["XV-102", "XV-106", "P-101", "CV-101"])
def test_a_lost_barrier_is_caught(name): d = copy.deepcopy(D); d["nodes"][name]["cut"] = False; assert C.empties(d)[0]


@pytest.mark.parametrize("name, z", [("CX", 2.33), ("HX", 2.33), ("CE", 2.28), ("HE", 2.35), ("CR", 2.33), ("CX", 2.36)])
def test_the_pipes_over_the_aisle_must_fall(name, z): d = copy.deepcopy(D); d["nodes"][name]["z"] = z; assert C.empties(d)[0]


def test_nothing_on_the_wall_under_the_bath_window_is_high(): assert max(D["nodes"][n]["z"] for n in ("CS", "CB", "CF", "HS", "HB", "HF")) < .4


def test_long_runs_still_fall_with_the_house_one_degree_out():
    N = D["nodes"]
    for q in C.pipes(D):
        if q["m"] > .5 and q["bore"] != "vessel": assert abs(N[q["a"]]["z"] - N[q["b"]]["z"]) / q["m"] > math.tan(math.radians(D["rules"]["tilt_deg"]))


def test_drain_time_by_hand():
    a = math.pi / 4 * .008 ** 2 * .6; assert C.drain_minutes(D, 17, .55, .04) == pytest.approx(.017 / a / math.sqrt(2 * 9.81 * (.255 + .1)) / 60, rel=.12)


def test_water_behind_the_central_mixer(): assert max(C.behind_mixer(D).values()) < 3.0
def test_one_tap_gets_its_flow(): assert all(C.at_tap(D, t, h)["l_min"] >= w[0] for t, w in C.OUT.items() for h in (True, False))
def test_no_single_fault_scalds_with_the_chosen_way(): assert all(v["peak_c"] <= 49 for v in S.table()[BEST].values())
def test_drinking_tank_ends_before_the_gardens_front_rail():
    import leak_path as X; t = D["water_tanks"]["drinking"]; side = X.TRAY["y"][1]; assert t["y_low"][1] + 10 == side and side + 5 <= P.FRONT == 755 < 762 and side < P.PULL < P.FRONT and max(X.RECESS["y"][1], X.POCKET["y"][1]) <= t["y_low"][1] - 10      # rail and feet are 38 mm tube, y 762 to 800; stop 5 mm, strap 2.5
    o = P.main()["loads"]["drinking tank"]; assert o["one_side_stop_left_mpa"] < P.LIMIT and max(v for q in o["tie_bolts_n"].values() for v in q.values()) < 3000      # garden's floor plates were sized for 3.0 kN a place
def test_leak_path_of_the_drinking_tank():
    import leak_path as X; r = X.main(); assert r["outlet_blocked"]["under_the_edge_mm"] > 15 and r["water_over_the_tray_floor_while_it_runs_mm"] < 40 and min(r["tank_drain_z"]) > 0 and X.POCKET["x"][1] < 3173      # the garden's rear wall
def test_the_old_ways_fail(): t = S.table(); assert all(max(v["peak_c"] for v in t[w].values()) > 49 for w in S.WAYS if w[0] in "1234")
def test_probe_and_valves_must_be_quick(): q = S.OPEN; assert S.slug(1, q=q) < S.COIL < S.slug(1.5, q=q) and S.slug(1, act=2, q=q) < S.COIL < S.slug(1, act=2.5, q=q)      # with the flow limiter dead
def test_no_drain_pipe_runs_under_the_floor():
    for q in D["used"]:
        x0, x1, y0, y1, *_ = D["used_tanks"][q["into"].split(",")[0]]["box"]; x, y = q["at"]; run = abs(q["fixture"][0] - x) + abs(q["fixture"][1] - y)
        t = D["used_tanks"][q["into"].split(",")[0]]; r = {"1 1/4 in": 21, "1 1/2 in": 24, "3 in": 44.5}[q["size"]] + 25; w = 30 + t["wall_mm"]      # the pipe with 25 mm for its flange, not only its middle
        assert x0 + w + r <= x <= x1 - w - r and y0 + w + r <= y <= y1 - w - r and run * .02 + 48 < 137 and run < (1800 if q["id"] == "D5" else 900), q["id"]      # above the floor, under the cabinets, with 2% of fall
        assert all(abs(y - v) >= r + t["wall_mm"] / 2 for v in t["walls_y"]), q["id"]
def test_a_leaning_house_leaves_little_in_the_dirty_tanks(): assert max(C.held_back(D).values()) < 5
def test_by_pass_needs_its_checks():
    e = dict(cold_lost=1, bypass=1); assert S.cold_tap(e | dict(no_by_pass_checks=1)) > 49 and S.cold_tap(e) < 49 and all(S.cold_tap(e | {k: 1}) < 49 for k in ("cv102", "cv103"))

def test_only_the_toilet_drops_into_its_chamber():
    c = D["used_tanks"]["front"]["toilet_chamber"]; inside = [q["id"] for q in D["used"] if c["x"][0] < q["at"][0] < c["x"][1] and c["y"][0] < q["at"][1] < c["y"][1]]
    assert inside == ["D4"] == [q["id"] for q in D["used"] if "toilet" in q["into"]]
def test_dirty_tanks_hold_what_the_report_says():
    # NOT as long as the drinking water, 2.8 days: the frame leaves the front tank no more room
    assert set(C.used_litres(D)) == set(D["used_l_day"]) and all(v / D["used_l_day"][k] > 2.2 for k, v in C.used_litres(D).items())
def test_a_tank_at_its_stop_has_room_for_ice(): r = F.main(); assert r["room_for_ice"]["stopped at 90%"] > 0 > r["room_for_ice"]["stopped at 95%"] and r["garden"]["155 L, -37 C, 30 mm foam and lids"]["hours_to_0"] is None
def test_freezing_by_hand(): v = F.under_floor([0, 1000, 0, 1000, -300, -100], 100, -20, .03, start=10, hours=5); assert v["hours_to_0"] is None and v["w_per_k"] == pytest.approx(1.8 / (.03 / .035 + .05) + 1 / (.1 / .035), abs=.06)
def test_straps_hold_full_tanks(): o = P.main()["loads"]; assert all(o[k]["edge_mpa"] < P.LIMIT and o[k]["at_3g"]["skin_mpa"] < P.LIMIT and o[k]["at_3g"]["foam_shear_mpa"] < P.FOAM_SHEAR / 1.5 and o[k]["rest"]["sag_mm"] < 2 for k in ("front tank", "rear tank", "drinking tank")) and max(o[k]["web_share"] for k in ("drinking tank", "garden tanks")) < 1      # since 2026-12-25 this load has the 1.5 and one lost strap in it (SAF-08): the old 0.70 kN is now 2.4
def test_no_dead_part_and_ordinary_loss_of_cold_water_scalds(): h = S.hidden(BEST); assert len(h) == 45 and max(h.values()) <= 49
def test_the_second_trip_is_needed(): assert any({"trip A dead", "trip B dead"} == set(p[:2]) for p in S.pairs(BEST))
def test_leaving_out_the_loop_costs_time_not_litres(): l = LO.lost(); a, b, c = l.values(); assert a == b and c["drinking_days"] < 2 and LO.main()["left_out_kg"] == 9.6
def test_tank_table(): rows, a, f = TK.main(); assert rows["Drinking tank"]["litres"] >= D["water_tanks"]["drinking"]["litres"] == 165 and sum(r["litres"] for r in a.values()) > 140 > sum(r["litres"] for r in f.values())
def test_basin_pipes_fit_the_far_tap(): z = D["nodes"]; assert all(math.hypot(.8, z["TMV-2"]["z"] - z[t]["z"]) <= .9 < D["rules"]["dead_pipe_m"] for t in ("CF", "HF"))
def test_drain_card_needs_no_power(): assert not any(w in s["what"] for s in D["steps"] for w in ("Press", "pump runs", "button"))


def test_results_on_file_are_current():
    r = json.loads((ROOT / "water/plumbing/results.json").read_text(encoding="utf-8")); assert r["litres_behind_central_mixer"] == C.behind_mixer(D)
    assert json.loads((ROOT / "water/plumbing/scald.json").read_text(encoding="utf-8"))["single_faults"] == json.loads(json.dumps(S.table()))


def test_parts_cover_every_valve():
    rows = list(csv.DictReader((ROOT / "water/plumbing/parts.csv").open(encoding="utf-8"))); n = lambda t: next(int(r["number"]) for r in rows if t in r["tags"])
    assert n("DV-101") == 2 + sum(bool(v.get("drain")) for v in D["nodes"].values()) and n("VB-102") == sum(bool(v.get("air")) for v in D["nodes"].values()) - 2      # VA-101 lets air in too, but is a frost valve
def test_peroxide_dose():
    import disinfect as X; r = X.main(); assert r["peroxide_3_percent_l"] * 30 / D["water_tanks"]["drinking"]["litres"] == pytest.approx(.3, abs=.002) and r["left_mg_l"]["with_one_rinse_of_20_l"] < .5 and X.STRENGTH <= 30      # never more than 3%
    t = (C.HERE.parent.parent / "reports/gate-2/water-after-a-move.md").read_text(encoding="utf-8"); assert f"About {r['hands_min']['day_1']} minutes of work on the first day and {r['hands_min']['day_2']} on the second" in t
def test_quick_drain():
    import drain_time as X; r = X.main(); w = r["linked handles, heater drain 12.07 mm"]; assert w == [5.0, 8.9, 11.9] and r["linked handles, heater drain 6 mm"][1] > 10      # the report's numbers
    assert X.job(2, 6, False, 1) > sum(s[2] for s in X.STEPS) + X.LOOK      # the look waits for the slowest outlet
def test_tanks_run_dry():
    import run_dry as X; r = X.main(); assert max(v["1 deg"] for v in r["stays_l"].values()) < 2 and max(v["2 deg"] for v in r["stays_l"].values()) < 5      # the departure check trusts "empty" under 5 L
    f = {(i, j): 0. for i in range(100) for j in range(50)}; assert X.left(f, set(), set(), (0, 25), .01, 3.14159) == pytest.approx(.5 * .01 * 1 * 1 * .5 * 1000 + 1.1, abs=.15)      # flat floor 1 x 0.5 m, 1% away from the drain: a wedge, plus lip and film
    assert X.stepped_hz(100, 266, 754) == pytest.approx(X.hz(.488, .1495), rel=.03) and all(sum(c) > 1100 for v in r["cells_mm"].values() for c in [list(v.values())[0]] if len(c) == 3)      # over the level part of the floor the step does not matter
    assert sum("EVERY cell" in s for s in D["level_reading"]) == 1 and r["behind_a_blocked_hole_l"]["front, grey, far side"] > 30      # a probe at the lowest point alone would call this empty
    assert X.hz(.69, .075) == pytest.approx((9.81 * .075) ** .5 / 2 / .69, rel=.03)      # shallow water: a wave there and back
    assert D["water_tanks"]["drinking"]["fall"] == .03 and [q["into"] for q in D["used"] if q["id"] == "D8"] == ["front, grey"]
def test_water_off_grid():
    import offgrid_water as X; r = X.main(); w = r["ways"]; assert w["today"]["lasts"] == 2.3 and w["today"]["ends_first"] == "drinking" and r["today_with_two_canisters_days"] == 2.7      # floor plan 5: 165 L; two carried canisters of 15 L
    assert r["week"]["today"]["dirty_l"] == pytest.approx(7 * r["carried_away_for_one_more_day_l"], abs=1) and r["week"]["today"]["one_bag_is_enough"]; assert w["shorter showers, less at the taps"]["lasts"] == 2.8 and w["the same, shorter flushes, 6 L"]["lasts"] == 2.9 and all(sum(X.USE[k] for k in X.INTO if X.INTO[k] == c) == pytest.approx(D["used_l_day"][n], abs=.15) for c, n in (("grey", "front, grey"), ("kitchen", "rear, kitchen")))
def test_frost_water_ends_away_from_the_ways_out():
    def away(p):
        o = []
        for (a, b), (c, e) in D["ways_out"].values(): t = max(0, min(1, ((p[0] - a) * (c - a) + (p[1] - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2))); o.append(math.hypot(p[0] - a - t * (c - a), p[1] - b - t * (e - b)))
        return min(o)
    under = max(away((x, y)) for x in range(0, 4800, 50) for y in range(-137, 2284, 50)); assert 1850 < under < 2000 and away(D["collected_outlet"]["under_the_house"]) == pytest.approx(1508, abs=5)      # no place under the house is 2 m from every way out; the battery takes the best one
    assert away(D["collected_outlet"]["hose_end"]) >= 2000
    R = D["rear_corner_outlet"]; assert away(R["hose_end"]) == pytest.approx(2108, abs=2) and away(R["pipe"][-1]) == pytest.approx(1045, abs=2) and R["pipe"][0] == [q["at"] for n, q in D["floor_drains"].items() if n.startswith("pump")][0]      # with the hose 2.1 m, without it 1.0
    assert not any("DV-108" in n for n in D["floor_drains"])      # the kitchen's frost water stays in the house
def test_frost_water_of_kitchen_and_front_corner_drops_through_air():
    F = D["indoor_funnels"]; N = D["nodes"]; K = D["corner_drain"]; assert list(F) == ["kitchen"] and set(F["kitchen"]["valves"] + K["valves"]) == {"DV-108", "DV-109", "DV-110", "DV-111"} and F["kitchen"]["joins"] in {q["id"] for q in D["used"]}
    for k in (F["kitchen"], K): assert k["outlet_z"] - k["rim_z"] >= 40 and all(N[v]["z"] * 1000 - k["outlet_z"] >= 75 for v in k["valves"])      # open drop; 75: body of the valve, ASSUMED
    s = C.empties(D)[1]; assert s["cold"]["litres"] + s["hot"]["litres"] < C.used_litres(D)["rear, kitchen"] / .9 * .1      # even all of it fits above the tank's stop
def test_front_frost_valves_open_before_their_pipes_freeze():
    import frost_corner as X; r = X.main(); w = r["coldest_pipe_when_the_valve_opens"]; assert w["old"] < -3 and w["new"] > .5 and (h := r["hard_cases_valve_1_C_late_and_warmest_place"])["openings covered"]["-37 C outdoors"] == -2.1 < 0 < h["openings open, all rooms alike"]["-37 C outdoors"] == w["new"] and all(t > .5 for v in r["rear_risers_1_C_late"].values() for t in v.values())      # by hand sums; a trial has to measure it
    assert all(D["nodes"][v]["z"] < D["nodes"][n]["z"] == min(D["nodes"][m]["z"] for m in g) for v, n, g in (("DV-110", "CN", ("CN", "CS", "CB", "CF")), ("DV-111", "HN", ("HN", "HS", "HB", "HF"))))
    b = D["corner_drain"]["box"]; assert max(b[0], b[2]) < 60 and r["false_opening_at_18_C_indoors_needs_outdoors_below"] < -45
def test_weight_of_the_change_is_told_with_its_bad_case():
    import weight_change as X; r = X.main(); c, t = r["check"], {k[:10]: v for k, v in r["taken_out"].items()}; h = r["house"]; assert h["as planned"]["likely_sum_kg"][1] <= X.LIMIT < h["flush pump and thin pipe refused"]["likely_sum_kg"][1] and r["net_kg"] == 1.0 and D["nodes"]["AC-101"]["vessel"] == 5.0 and abs(c["front_tank"] - t["front dirt"]) <= .1 and abs(c["drinking_floor"] - t["drinking t"]) <= .1 and abs(c["thin_drains"] - t["drain pipe"]) <= .1
    w = P.walls_mpa(); assert w["lid"] < 20 and w["inner_wall"] < 20 and w["widest_cell_mm"] == 355      # factor 1.5 is in it; polyethylene gives way at about 20
def test_ceiling_way_is_the_one_in_the_pipe_list():
    W, N = D["ceiling_way"], D["nodes"]; z = lambda n: N[n]["z"] * 1000
    for line, pts in (("cold", {0: "CW", 1: "CR", 3: "CU", 6: "CE", 7: "CF", 8: "CB", 9: "CN"}), ("cold_kitchen", {0: "CU", 3: "CX", 4: "CK"}), ("hot", {0: "HN", 1: "HB", 2: "HF", 3: "HE", 7: "HU", 10: "HX", 11: "HK"})):
        for i, n in pts.items(): assert n is None or W[line][i][2] == pytest.approx(z(n), abs=1), (line, n)
    m = {(q["a"], q["b"]): q["m"] for q in C.pipes(D)}; run = lambda l, a, b: sum(math.dist(p, q) for p, q in zip(W[l][a:b], W[l][a + 1:b + 1])) / 1000
    for k, l, a, b in ((("CR", "CW"), "cold", 0, 1), (("CU", "CR"), "cold", 1, 3), (("CU", "CE"), "cold", 3, 6), (("CE", "CF"), "cold", 6, 7), (("CU", "CX"), "cold_kitchen", 0, 3), (("CX", "CK"), "cold_kitchen", 3, 4), (("HE", "HF"), "hot", 2, 3), (("HU", "HE"), "hot", 3, 7), (("HU", "HX"), "hot", 7, 10), (("HX", "HK"), "hot", 10, 11), (("CB", "CN"), "cold", 8, 9), (("HB", "HN"), "hot", 0, 1)): assert run(l, a, b) <= m[k] < run(l, a, b) + .16, k
    assert json.loads((ROOT / "water/plumbing/ceiling_fit.json").read_text(encoding="utf-8"))["overlaps"] == []
def test_one_wall_in_each_garden_tank():
    import garden_walls as X; r = X.main(); assert r["inside_the_band"] and r["kg"] < 1.0 and r["moved_with"] < .4 * r["moved_without"]
    for n, v in r["tanks"].items(): assert v["hz_with"] > 1.8 * v["hz_without"] and v["litres_for_0_8_hz"] < v["litres"] * .55 and v["pump_cell_lower_mm"] < 3 and v["climbs_to_z"] < v["z"][1] and v["full_on_one_side"]["mpa"] < 15, n
    assert X.hz(.068, .3625) == pytest.approx(math.sqrt(9.81 * math.pi / .3625 * math.tanh(math.pi * .068 / .3625)) / 2 / math.pi) and X.ROAD == dict(leaf=12.0, sun=8.0, root=5.0)
def test_water_from_the_air():
    import caught_water as X; r = X.main(); a = r["by_city"]["Atlanta"]; assert a["two ways, half each"]["lasts"] == a["all into the rear dirty tank"]["lasts"] == 2.0 < r["booked_before"]["lasts"] == 2.3      # the plants' water is no longer given back
    assert all(w["two ways, half each"]["days"]["kitchen"] >= w["all into the rear dirty tank"]["days"]["kitchen"] for w in (*r["by_city"].values(), *r["worst_day"].values())) and all(f == "upright" or f >= D["rules"]["min_fall"] for v in r["hose_fall"].values() for f in v)
    h = D["caught_water"]["hoses"]; k = D["indoor_funnels"]["kitchen"]; x, y, z = h["garden unit"][-1]; assert k["box"][0] < x < k["box"][1] and k["box"][2] < y < k["box"][3] and 40 <= z - 7 - k["rim_z"] and X.core(10, .4) == 0 < X.core(0, .4)
def test_one_fault_stops_one_climate_unit_at_most():
    import caught_water as X; o = X.one_fault(); assert len(D["caught_water"]["stops"]) == 2 and all(len(u) == 1 for u in o.values()) and any("90%" in s for s in o) and not any("tape" in s for s in o)      # SAF-21; one leak over the aisle can wet every tape, so tapes stop water only
    assert len(set(D["caught_water"]["supplies"].values())) == 2 and D["caught_water"]["blocks"] == ["cooling", "drying"]      # heating is the frost guard: it stays
    a, b = (h[-1][:2] for h in D["caught_water"]["hoses"].values()); assert math.dist(a, b) > 1500      # two drains far apart
def test_the_sinks_pipe_falls_all_the_way():
    w = [q for q in D["used"] if q["id"] == "D3"][0]; a, b, c, d = w["way"]; assert w["fixture"] == a[:2] and w["at"] == c[:2] == d[:2] and a[2] - 190 > b[2] and (b[2] - c[2]) / math.dist(b[:2], c[:2]) > .15 and min(b[2], c[2]) - 24 > 85      # 190: length of the dry trap, ASSUMED; 85: top of the cupboard's floor
    assert c[1] - 24 > 1586 + 15 and c[2] - 24 > 85      # behind the door leaf
def test_little_water_is_left_for_the_road():
    import run_dry as X; s = X.main()["stays_l"]; assert s["drinking"]["2 deg"] <= 4 and s["front, grey"]["2 deg"] + s["front, toilet"]["2 deg"] <= 3 and s["rear dirty"]["2 deg"] <= 2      # limits of the sway study, house up to 2 degrees out of level
    assert s["drinking"]["1 deg"] <= 2 and s["front, grey"]["1 deg"] + s["front, toilet"]["1 deg"] <= 1 and s["rear dirty"]["1 deg"] <= 1      # its aims, at the 1 degree the departure check asks for
def test_no_drain_over_the_battery():
    for n, q in D["floor_drains"].items(): assert q["at"][0] + q["pipe_mm"] / 2 < 2540 or q["at"][0] - q["pipe_mm"] / 2 > 3760, n      # DEC-055
    assert all(not 2540 < q["at"][0] < 3760 for q in D["used"]); b = D["used_tanks"]["rear"]["box"]; x, y = D["floor_drains"]["pump, suction, cold: DV-104, 106, 102"]["at"]; assert b[0] >= 3775 and y + 30 < b[2] and x - 30 > 3712
    import run_dry as X; assert min(X.hz(c / 1000, .023) for c in X.cells((b[2] + 34, b[3] - 34), D["used_tanks"]["rear"]["walls_y"], 4)) > .75      # a quarter full it swings well above the house's 0.5
def test_leaks_above_the_battery_stay_in():
    import leak_ways as X; r = X.main(); assert r["hole_l_s"] == pytest.approx(.74, abs=.01) and r["no_second_tank"]["front_days_all_water"] == 1.7 and r["garden_floor"]["water_mm"]["3 deg"] < X.FLOOR["rim"]
    t = X.tub(1000, 500, 300, 345); assert t["highest_water_mm"] == pytest.approx(300 * .5 / .53 + .0524 * 770, abs=1)      # by hand: the water spreads into the gap, then leans
def test_smaller_tanks(): import tank_sizes as X; r = X.main(); assert r["today"]["litres"]["drinking"] == 200 and 12 < r["all about two days"]["saves_kg"] < 15 and r["one day"]["saves_kg"] > 25
def test_the_tanks_drain_pipe_clears_the_ties():
    import leak_path as X; d = X.TANK_DRAIN; z = lambda x: 55 - d["fall"] * (d["start"] - x)      # mm, bottom of the pipe over the floor
    assert z(2590 - 30) > 25 + 5 and z(2590 - 30) < 40 and all(q["id"] != "D6" for q in D["used"])      # solid ties 25 high; one 40 high would be hit at x 2,590; the dosing machine has no pipe to the tank (DEC-057)
