# SPDX-License-Identifier: GPL-3.0-or-later
"""Plumbing: every section empties, planted faults are caught, no single fault scalds, results on file are current."""
import copy, csv, json, math, sys
from pathlib import Path
import pytest, yaml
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
        assert x0 + w + r <= x <= x1 - w - r and y0 + w + r <= y <= y1 - w - r and run * .02 + 48 < 137 and run < 900, q["id"]      # above the floor, under the cabinets, with 2% of fall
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
    import drain_time as X; r = X.main(); w = r["linked handles, heater drain 8 mm"]; assert w == [6.6, 8.5, 11.2] and r["linked handles, heater drain 6 mm"][1] > 10      # the report's numbers
    assert X.job(2, 6, False, 1) > sum(s[2] for s in X.STEPS) + X.LOOK      # the look waits for the slowest outlet
def test_tanks_run_dry():
    import run_dry as X; r = X.main(); assert max(v["1 deg"] for v in r["stays_l"].values()) < 2 and max(v["2 deg"] for v in r["stays_l"].values()) < 5      # the departure check trusts "empty" under 5 L
    f = {(i, j): 0. for i in range(100) for j in range(50)}; assert X.left(f, set(), set(), (0, 25), .01, 3.14159) == pytest.approx(.5 * .01 * 1 * 1 * .5 * 1000 + 1.1, abs=.15)      # flat floor 1 x 0.5 m, 1% away from the drain: a wedge, plus lip and film
    assert X.stepped_hz(100, 266, 754) == pytest.approx(X.hz(.488, .1495), rel=.03) and all(sum(c) > 1100 for v in r["cells_mm"].values() for c in [list(v.values())[0]] if len(c) == 3)      # over the level part of the floor the step does not matter
    assert sum("EVERY cell" in s for s in D["level_reading"]) == 1 and r["behind_a_blocked_hole_l"]["front, grey, far side"] > 30      # a probe at the lowest point alone would call this empty
    assert X.hz(.69, .075) == pytest.approx((9.81 * .075) ** .5 / 2 / .69, rel=.03)      # shallow water: a wave there and back
    assert D["water_tanks"]["drinking"]["fall"] == .03 and not {"D5", "D8"} & {q["id"] for q in D["used"]}      # gone with DEC-076
def test_water_off_grid():
    import offgrid_water as X; r = X.main(); w = r["ways"]; assert w["today"]["lasts"] == 2.3 and w["today"]["ends_first"] == "drinking" and r["today_with_two_canisters_days"] == 2.3      # floor plan 5: 165 L; two carried canisters of 15 L bring nothing more since the grey side rests at 75% (2026-12-28), 2.7 before
    assert r["week"]["today"]["dirty_l"] == pytest.approx(7 * r["carried_away_for_one_more_day_l"], abs=1) and r["week"]["today"]["one_bag_is_enough"]; assert w["shorter showers, less at the taps"]["lasts"] == 2.8 and w["the same, shorter flushes, 6 L"]["lasts"] == 2.9 and all(sum(X.USE[k] for k in X.INTO if X.INTO[k] == c) == pytest.approx(D["used_l_day"][n], abs=.15) for c, n in (("grey", "front, grey"), ("kitchen", "rear, kitchen")))
def test_frost_water_ends_away_from_the_ways_out():
    def away(p):
        o = []
        for (a, b), (c, e) in D["ways_out"].values(): t = max(0, min(1, ((p[0] - a) * (c - a) + (p[1] - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2))); o.append(math.hypot(p[0] - a - t * (c - a), p[1] - b - t * (e - b)))
        return min(o)
    under = max(away((x, y)) for x in range(0, 4800, 50) for y in range(-137, 2284, 50)); assert 1850 < under < 2000 and away(D["collected_outlet"]["under_the_house"]) == pytest.approx(1508, abs=5)      # no place under the house is 2 m from every way out; the battery takes the best one
    assert away(D["collected_outlet"]["hose_end"]) >= 2000
    R = D["rear_corner_outlet"]; assert away(R["hose_end"]) == pytest.approx(2108, abs=2) and away(R["pipe"][-1]) == pytest.approx(940, abs=2) and R["pipe"][0] == [q["at"] for n, q in D["floor_drains"].items() if n.startswith("pump")][0]      # with the hose 2.1 m, without it 0.9
    assert not any("DV-108" in n for n in D["floor_drains"])      # the kitchen's frost water stays in the house
def test_frost_water_of_kitchen_and_front_corner_drops_through_air():
    F = D["indoor_funnels"]; N = D["nodes"]; K = D["corner_drain"]; assert list(F) == ["kitchen"] and set(F["kitchen"]["valves"] + K["valves"]) == {"DV-108", "DV-109", "DV-110", "DV-111"} and F["kitchen"]["joins"] in {q["id"] for q in D["used"]}
    for k in (F["kitchen"], K): assert k["outlet_z"] - k["rim_z"] >= 40 and all(N[v]["z"] * 1000 - k["outlet_z"] >= 75 for v in k["valves"])      # open drop; 75: body of the valve, ASSUMED
    s = C.empties(D)[1]; assert s["cold"]["litres"] + s["hot"]["litres"] < C.used_litres(D)["rear, kitchen"] / .9 * .1      # even all of it fits above the tank's stop
def test_the_trays_branch_sits_on_straight_pipe_of_the_sinks_drain():
    """Same heights in all four files; branch between the bend's end and the cupboard's floor; the frost line falls to a point on the drain."""
    from pathlib import Path
    import math, yaml
    R = Path(__file__).resolve().parent.parent / "cad" / "route"; f = lambda n: yaml.safe_load((R / n).read_text(encoding="utf-8")); k, t, c = f("kitchen.yaml"), f("outdoor_units.yaml")["tee"], f("ceiling_water.yaml")["sink_drain"]["way"]; w = next(q for q in D["used"] if q["id"] == "D3")["way"]
    assert w[1:3] == c and [v[2] for v in c] == k["drain"]["bend_z"] == t["sink"][2:4] and t["at"] == c[1][:2]
    a, b = c; run = ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5; assert (a[2] - b[2]) / run > .15
    end = b[2] - t["sink"][4] * math.tan(math.atan2(run, a[2] - b[2]) / 2); assert 85 <= t["z"][0] < t["z"][1] <= end and D["places"]["tray_tee_on_D3"] == [*t["at"], sum(t["z"]) / 2]      # end of a bend of that radius
    l = D["indoor_funnels"]["kitchen"]["line"]; assert all(p[2] > q[2] for p, q in zip(l, l[1:])); e = l[-1]; s = (e[0] - a[0]) / (b[0] - a[0]); assert abs(a[1] + s * (b[1] - a[1]) - e[1]) < 2 and abs(a[2] + s * (b[2] - a[2]) - e[2]) < 2
def test_front_frost_valves_open_before_their_pipes_freeze():
    import frost_grid as X; r = X.main()["cases"]; old = r.pop("as drawn in house draft 11"); assert old["front"]["-37 C outdoors"]["coldest_pipe_c"] < -3      # the sum finds the fault it was made for
    low = lambda o: min(v["coldest_pipe_c"] for x in o.values() for k, v in x.items() if "outdoors" in k); two = {n: low(r.pop(n)) for n in X.FAULTS_IN_PAIRS}; assert min(two.values()) == pytest.approx(-.4, abs=.05)      # two things wrong at once: told on the page
    for n, o in r.items(): f = o["front"]; assert set(o) == {"front", "kitchen, cold", "kitchen, hot", "water bay, pump", "water bay, suction", "water bay, cold"} and low(o) >= .8 and all(f[k]["other_places_may_be_colder_than_the_bath_by_k"] >= 2.4 for k in f if "outdoors" in k), n
    n = "as designed, all packed, openings covered"; assert low(r[n]) >= 1.5; k = r["openings of the sink cupboard free"]["kitchen, cold"]["-20 C outdoors"]; assert k["room_at_the_alarm_c"] <= 12 < 20 < r[n]["kitchen, cold"]["-20 C outdoors"]["room_at_the_alarm_c"]      # why the openings are required
    assert X.kitchen(plate=0, packed=True, body=X.WOOD)["kitchen, cold"][0]["cold drop"] > .39      # the 60 mm of air behind the goods count as 60, not as a whole cupboard
    f = r[n]["front"]; assert f["-37 C outdoors"]["room_when_it_opens_on_time_c"] < 16 and f["shares"]["sensor"] >= max(f["shares"][v] for v in ("DV-110", "DV-111")) - .003      # the alarm feels what the valves feel
def test_the_heat_sum_by_hand():
    import numpy as np, frost_grid as X; c = X.Cut(1000, 1000); c.sx[:] = c.sy[:] = 0; f = c.solve(); assert f((800, -5)) == pytest.approx(.30 * .13 + .30 * .0025 / (.135 / (1 / .30 - .17)), rel=.02)      # a bare wall far from the corner: U times the inner film
    assert X.room_when(3, .25, -37) == pytest.approx((3 + .25 * 37) / .75) and X.place(X.room_when(2, .2, -37), .2, -37) == pytest.approx(2)
def test_the_front_box_and_its_ways():
    K = D["corner_drain"]; N = D["nodes"]; b = K["box"]; i = [b[0], b[1] - 1.5 - K["foam_mm"], b[2], b[3] - 1.5 - K["foam_mm"]]
    for v, foot in (("DV-110", "CN"), ("DV-111", "HN")):
        w, o = K["ways"][v], K["outlets"][v]; assert w[0][2] == N[foot]["z"] * 1000 and w[-1][2] == pytest.approx(N[v]["z"] * 1000) and o[0][2] == w[-1][2] - K["body_high"] and o[-1][2] == K["outlet_z"] and all(p[2] > q[2] for l in (w, o) for p, q in zip(l, l[1:]))
        x, y, _ = w[-1]; assert i[0] <= x - 17 and x + 17 <= i[1] and i[2] <= y - 17 and y + 17 <= i[3]      # the body fits inside the foam
    (x, y, _), (u, w, _) = (K["ways"][v][-1] for v in K["valves"]); assert abs(x - u) >= 34 and K["plate_z"][1] < N["CN"]["z"] * 1000 - 10
    y = json.loads(json.dumps(__import__("yaml").safe_load((ROOT / "cad/route/ceiling_water.yaml").read_text(encoding="utf-8"))["corner_box"])); assert y["ways"] == K["ways"] and y["sensor"] == K["sensor"]
def test_pressure_behind_the_house_valve():
    import plumbing_points as X; r = X.main(); h = r["behind_the_house_valve"]; at = D["behind_house_valve"]["PS-102"]; assert h["switch_order_ok"] and h["warmed_from_10_to_30_c_bar"] < 3.6 and min(h["cooled_from_20_to_10_c_bar"], h["hot_main_cooled_from_43_to_20_c_bar"]) > at["shuts_falling_bar"] + at["spread_bar"] and h["water_after_the_call_ml"][0] >= 50 and h["lasts_s_after_the_call"][0] >= 1.0 and h["heater_from_8_to_65_c_bar"] < 3.6
    assert r["clash"] == [] and r["rear_tank"]["water_to_z"]["crest of the overflow"]["lid_mpa"] < 20 / 1.5 < 20 < r["rear_tank"]["water_to_z"]["sink's waste, overflow blocked"]["lid_mpa"] and 1 < min(r["rear_tank"]["days"].values()) and X.pressure(1.0, 0, 0, .5) == pytest.approx(X.ATM) and r["weight"]["likely_sum_before_kg"] + r["weight"]["added_kg"] < r["weight"]["limit_kg"]
    assert D["nodes"]["XV-102"]["z"] > D["nodes"]["UV-101"]["z"] > D["nodes"]["CW"]["z"] and D["caught_water"]["own_hole"]["trap"]["z"][1] <= D["caught_water"]["own_hole"]["rim_z"] - 35 and D["caught_water"]["hoses"]["rooms unit"][-1][2] - 7 - D["caught_water"]["own_hole"]["rim_z"] >= 40
def test_a_full_rear_tank_runs_over_far_from_the_door_before_anything_else():
    """Second reader, 2026-12-27: crest lower than trays' notch and kitchen funnel, also one degree out of level; end where the frost drain's hose starts; coil relieved; pressures leave room; the flap can be drawn out."""
    import plumbing_points as X; r = X.main(); o, v = r["overflow"], D["rear_tank_overflow"]; z = v["runs_over_z"]; low = min(X.TRAY_NOTCH * 1000, D["indoor_funnels"]["kitchen"]["rim_z"]); assert z + v["bore_mm"] + 1450 * math.tan(math.radians(1)) < low and v["way"][3][2] - v["bore_mm"] / 2 >= z - 10 and o["falls"] and o["the_same_one_degree_out"] >= .3
    e, f = v["way"][-1], D["rear_corner_outlet"]["pipe"][-1]; assert math.dist(e[:2], f) <= 60 and math.dist(e[:2], f) > 16 + 25 and D["rear_tank_vent"]["top_z"] >= 1930 + 914      # both ends over one funnel, the vent 3 ft over the rear door
    p = r["pressure_to_spare_bar"]; assert min(p["at_rest_over_opening"], p["one_tap_of_6_l_min_over_opening"]) >= 0 > p["the_same_if_the_house_valve_loses_0_55"] and 5.5 < p["hot_stays_up_to_l_min"] < 7 and [g for g in D["guards"] if g["id"] == "PS-101"][0]["low_bar"] + .1 < p["pump_with_two_taps_bar"]
    k = D["heater_bay"]["coil_relief"]; assert any(k["valve"] in q and "HC" in q for q in D["pipes"] if isinstance(q, list)) and D["behind_house_valve"]["pump_bar"][1] + .1 < k["opens_at_most_bar"] < k["parts_hold_bar"] and r["overflow_end"]["open_down_to_c"] <= -25
    assert all(w == [] for w in r["in_the_way_to_the_rooms_funnel"].values())
def test_roof_vent_keeps_its_distance_and_misses_one_hatch():
    import plumbing_points as X; v = X.vent(); assert {n for n, q in v.items() if not q["ok"]} == {"bay hatch", "battery gas mouth"} and v["rear glass door"]["over_its_top_m"] >= .92 and all(v[n]["level_m"] >= 3.048 for n in ("hood air flap", "bed air intake")) and D["rear_tank_vent"]["top_z"] >= 2900
    way = D["rear_tank_vent"]["way"]; assert way[-1][:2] == D["rear_tank_vent"]["roof_hole"] and way[-1][2] == D["rear_tank_vent"]["top_z"] and all(a[2] <= b[2] for a, b in zip(way, way[1:]))      # always rising, so its own water runs back
    sys.path.insert(0, str(ROOT / "garden")); import feed_tank as T; r = D["rear_tank_vent"]["outside_mm"] / 2; near = lambda b: min(math.hypot(max(b[0] - x, 0, x - b[1]), max(b[2] - y, 0, y - b[3])) - r for x, y, z in way[2:] if True)
    assert all(near(b) > 0 for n, b in T.FEED.items()) and near(T.PAN) > 0 and near(T.TANK["box"]) > 0
def test_heater_drains_over_the_frames_hole():
    h, f = D["heater_outlet"], yaml.safe_load((ROOT / "chassis/frame-v1.yaml").read_text(encoding="utf-8"))["floor_holes"]["heater_drain"]; x, y, z = h["pipe"][-1]; assert [x, y] == D["floor_drains"]["heater: DV-103, 107"]["at"] and math.dist([x, y], f["house_at"]) <= 2 and h["outside_mm"] < f["hole"] and z + 845 <= 440
    a, w = h["sump"]["box"], h["sump"]["weir"]; assert all(a[0] < v[0] < a[1] and w["y"] < v[1] < a[3] and v[2] > w["z"] and v[2] == D["nodes"][n]["z"] * 1000 for n, v in h["valves"].items()) and h["hose_end"] == D["collected_outlet"]["hose_end"]
def test_a_stuck_flap_floods_nothing():
    import plumbing_points as X; r = X.stuck_flap(); h = D["heater_outlet"]; a, b, c = h["second_way"]["pipe"]; x, y, _ = h["relief_pipe"]["way"][-1]; s = h["sump"]; d7 = next(q for q in D["used"] if q["id"] == "D7"); assert r["highest_water_z_leaning_1_degree"] < r["first_burst_highest_z"] < r["lid_z"] and r["room_l"]["at 90%"] < r["comes_l"] < r["room_l"]["at its own stop"] and r["grey_days_at_its_stop"] >= 2.0
    assert a[2] + 16 < s["box"][5] and a[2] - h["second_way"]["bore_mm"] / 2 < s["weir"]["z"] and b[2] - 16 >= 0 and a[2] > b[2] > c[2] and a[2] + 16 < 50 and d7["at"] == b[:2] and s["box"][0] < x < s["box"][1] and s["box"][2] < y < s["weir"]["y"] and h["relief_pipe"]["way"][-1][2] > s["weir"]["z"]
def test_front_tank_breathes_through_the_rear_vent():
    v = D["front_tank_vent"]; g, t, r = v["grey"], v["toilet"], D["rear_tank_vent"]["way"]; f = D["used_tanks"]["front"]["box"]; assert g[-1][:2] == r[-1][:2] and r[-2][2] < g[-1][2] < r[-1][2] and all(a[2] < b[2] for a, b in zip(g, g[1:])) and all((b[2] - a[2]) / math.dist(a[:2], b[:2]) >= .0195 for a, b in zip(g[1:], g[2:])) and t[-1][:2] == g[0][:2] and t[-1][2] > 1000
    assert all(f[0] + 30 < p[0] < f[1] - 30 and f[2] + 30 < p[1] < f[3] - 30 for p in (g[0], t[0]))
def test_vessels_and_flap_can_be_reached():
    g, c = D["gauge_valves"], D["rear_tank_overflow"]["cap"]; assert set(g) == {n for n in D["nodes"] if n.startswith("AC-")} and c["at"] == D["rear_tank_overflow"]["way"][3][:2] and c["draw_out_to_z"] - c["z"][1] >= D["rear_tank_overflow"]["flap"]["z"][1] - D["rear_tank_overflow"]["flap"]["z"][0]
    near = min(math.dist((p[0] + t / 50 * (q[0] - p[0]), p[1] + t / 50 * (q[1] - p[1])), c["at"]) for p, q in zip(D["rear_tank_vent"]["way"], D["rear_tank_vent"]["way"][1:]) for t in range(51)); assert near - 16 - c["across"] / 2 >= 15      # the vent passes beside the flap's way out
def test_dark_lamp_states_are_all_named():
    page = (ROOT / "reports/gate-3/plumbing-open-points.md").read_text(encoding="utf-8"); assert len(D["dark_lamp"]) == 9 and sum(k in (ROOT / "reports/gate-3/wiring-hot-lock.md").read_text(encoding="utf-8").split("stuck open,**")[1].split("\n")[0] for k in ("refrigerant", "gas fan", "smoke", "carbon monoxide", "battery gas", "fire outside", "Travel", "both halves off", "supply A")) == 9 and all(w in page for w in ("alarm at 3%", "one gas fan", "smoke", "carbon monoxide", "battery gas", "fire outside", '"Travel"', "both halves off", "supply A dead"))
def test_garden_tank_is_in_the_drain_list(): s = next(q for q in D["steps"] if "HV-106" in q["what"]); assert "garden tank" in s["run"] and next(q for q in D["steps"] if q.get("wait"))["after"] == [9] and D["nodes"]["XV-104"]["z"] > D["nodes"]["CG"]["z"]
def test_parts_list_buys_what_the_page_says():
    import csv; q = {k["tag"] if "tag" in k else next(iter(k.values())): " ".join(str(v) for v in k.values()) for k in csv.DictReader((ROOT / "water/plumbing/parts.csv").open(encoding="utf-8"))}; b = D["behind_house_valve"]
    for n in ("PS-102", "PS-103", "PS-104"): assert f"{b['PS-102']['shuts_falling_bar']} bar falling" in q[n] and f"{b['PS-102']['opens_rising_bar']} rising" in q[n]
    for n in ("AC-103", "AC-104"): assert f"{b[n]['gas_bar']}" in q[n] and "0.8" not in q[n].split("3.5 bar")[-1]
    assert {"ZS-102", "FS-102", "overflow of the rear tank"} <= set(q)
def test_hot_water_waits_for_cold_water():
    import plumbing_points as X; a, b = X.hot_without_cold(pair=False), X.hot_without_cold(False); assert X.hot_without_cold() == [] and a == ["PS-102 stuck on 'cold water there', no water ahead of XV-102"] and "none, lamp still dark" in b      # the one left with a single cold switch is cold water lost with that guard dead, PS-104 closes it (wiring, 2026-12-28): the two trips stand behind it, scald.py
    assert X.lasts(.16, .8, .9) < .2 < X.lasts(.16, .3, 1.1)      # the first setting was empty before the lamp was lit
def test_places_for_cad_agree_with_the_pipe_list():
    N, W = D["nodes"], D["places"]; B = W["water_bay"]
    for n, p in B.items(): assert (p["port"] if isinstance(p, dict) else p)[2] == pytest.approx(N[n]["z"] * 1000, abs=1), n
    m = {(q["a"], q["b"]): q["m"] for q in C.pipes(D)}; at = lambda n: B[n]["port"] if isinstance(B[n], dict) else B[n]
    for (a, b), l in m.items():
        if a in B and b in B: assert math.dist(at(a), at(b)) / 1000 <= l + .05, (a, b, math.dist(at(a), at(b)))
    c = D["heater_bay"]["coil"]; assert c["turns"] * math.pi * (c["across"] - 16) / 1000 == pytest.approx(7.2, abs=.1) and c["z"][1] - 8 == pytest.approx(N["TS-106"]["z"] * 1000, abs=1) and c["z"][0] + 8 == pytest.approx(N["HC"]["z"] * 1000, abs=1)
    for k, pts in {**{f"basin {a}": v for a, v in W["basin"].items()}, **{f"kitchen {a}": v for a, v in W["kitchen_tap"].items()}}.items(): assert sum(math.dist(p, q) for p, q in zip(pts, pts[1:])) / 1000 <= .82, k
def test_weight_of_the_change_is_told_with_its_bad_case():
    import weight_change as X; r = X.main(); c, t = r["check"], {k[:10]: v for k, v in r["taken_out"].items()}; h = r["house"]; assert h["as planned"]["likely_sum_kg"][1] <= X.LIMIT < h["flush pump and thin pipe refused"]["likely_sum_kg"][1] and r["net_kg"] == 1.0 and D["nodes"]["AC-101"]["vessel"] == 5.0 and abs(c["front_tank"] - t["front dirt"]) <= .1 and abs(c["drinking_floor"] - t["drinking t"]) <= .1 and abs(c["thin_drains"] - t["drain pipe"]) <= .1
    w = P.walls_mpa(); assert w["lid"] < 20 and w["inner_wall"] < 20 and w["widest_cell_mm"] == 355      # factor 1.5 is in it; polyethylene gives way at about 20
def test_ceiling_way_is_the_one_in_the_pipe_list():
    W, N = D["ceiling_way"], D["nodes"]; z = lambda n: N[n]["z"] * 1000
    for line, pts in (("cold", {0: "CW", 1: "CR", 3: "CU", 6: "CE", 7: "CF", 8: "CB", 10: "CN"}), ("cold_kitchen", {0: "CU", 3: "CX", 4: "CK"}), ("hot", {0: "HN", 2: "HB", 3: "HF", 4: "HE", 8: "HU", 11: "HX", 12: "HK"})):
        for i, n in pts.items(): assert n is None or W[line][i][2] == pytest.approx(z(n), abs=1), (line, n)
    m = {(q["a"], q["b"]): q["m"] for q in C.pipes(D)}; run = lambda l, a, b: sum(math.dist(p, q) for p, q in zip(W[l][a:b], W[l][a + 1:b + 1])) / 1000
    m["CR", "CW"] = m["CR", "CG"] + m["CG", "CW"]      # the garden's top-up leaves the riser between them
    for k, l, a, b in ((("CR", "CW"), "cold", 0, 1), (("CU", "CR"), "cold", 1, 3), (("CU", "CE"), "cold", 3, 6), (("CE", "CF"), "cold", 6, 7), (("CU", "CX"), "cold_kitchen", 0, 3), (("CX", "CK"), "cold_kitchen", 3, 4), (("HE", "HF"), "hot", 3, 4), (("HU", "HE"), "hot", 4, 8), (("HU", "HX"), "hot", 8, 11), (("HX", "HK"), "hot", 11, 12), (("CB", "CN"), "cold", 8, 10), (("HB", "HN"), "hot", 0, 2)): assert run(l, a, b) <= m[k] < run(l, a, b) + .16, k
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
    import leak_ways as X; r = X.main(); assert r["hole_l_s"] == pytest.approx(.74, abs=.01) and r["no_second_tank"]["front_days_all_water"] == 1.4 and r["garden_floor"]["water_mm"]["3 deg"] < X.FLOOR["rim"]
    t = X.tub(1000, 500, 300, 345); assert t["highest_water_mm"] == pytest.approx(300 * .5 / .53 + .0524 * 770, abs=1)      # by hand: the water spreads into the gap, then leans
def test_smaller_tanks(): import tank_sizes as X; r = X.main(); assert r["today"]["litres"]["drinking"] == 200 and 12 < r["all about two days"]["saves_kg"] < 15 and r["one day"]["saves_kg"] > 25
def test_the_tanks_drain_pipe_clears_the_ties():
    import leak_path as X; d = X.TANK_DRAIN; z = lambda x: 55 - d["fall"] * (d["start"] - x)      # mm, bottom of the pipe over the floor
    assert z(2590 - 30) > 25 + 5 and z(2590 - 30) < 40 and all(q["id"] != "D6" for q in D["used"])      # solid ties 25 high; one 40 high would be hit at x 2,590; the dosing machine has no pipe to the tank (DEC-057)
def test_water_treatment_has_its_own_fixings():
    import bay_holder as X; r = X.main(); H = X.H
    assert all(q["pull_kn"] < .8 * q["allowed_kn"] for q in r["plates"].values()) and all(a < b for a, b in r["bending_n_mm2"].values()) and max(r["bands"]["one_strap_n_mm2"], r["bands"]["one_band_n_mm2"]) < 50
    assert all(g["kg"] >= sum(g["parts"].values()) for g in H["groups"].values()) and sum(g["kg"] for g in H["groups"].values()) == 24.5
    assert min(v[0] for v in r["room"]["piece_to_nearest_neighbour"].values()) >= 1 and min(r["room"]["plates"].values()) >= 50 and r["room"]["machine_ends_before_the_first_plate_mm"] == 118 and r["room"]["bolt_to_plate_edge_mm"] >= 30 and all(q["share_of_shells_limit"] < 1 and q["pull_kn"] <= .64 for q in r["plates"].values()) and max(H["groups"]["pressure tank"]["a"]) <= 4600 and r["room"]["plates_end_before_the_corner_angle_mm"] == 6
    m = 12.5 * 9.81 * 4 * 1.5 * .113 / .14 / 1000; assert .5 * m < r["pull_on_the_hardest_bolt_kn"]["pressure tank"] < m + .37      # by hand: 0.59 kN pair on two upper bolts, all of it on one if the other is open, with half the weight
def test_garden_water_has_its_own_way_out():
    import garden_gas as G; p = ROOT / "water/plumbing/garden_gas.json"; old = json.loads(p.read_text()); assert G.main() == old; w = D["garden_way"]; o = old["own_way"]; assert o["funnel_takes_l_min"] > 1.3 * o["comes_l_min"] and o["litres"] == 84
    rims = 490; b = w["funnel"]["box"]; assert all(w["lines"][n][1][2] - 8 > max(rims, b[5]) and b[0] < w["lines"][n][1][0] < b[1] and b[2] + 8 < w["lines"][n][1][1] < b[3] for n in w["loops"]) and w["wall"]["z_out"] < w["wall"]["z_in"]
    can = w["can_line"]["way"]; assert can[-1][2] - 8 > rims and b[2] + 8 < can[-1][1] < b[3] - 8 and all(r["ppm_after"] > 100 for r in old["machine_can_9_l_at_ph_7_into_the_rear_tank"].values())
    ys = sorted([can[-1][1]] + [w["lines"][n][1][1] for n in w["loops"]]); assert min(y - x for x, y in zip(ys, ys[1:])) >= 18; c = old["cases"]["very bad"]; assert c["all 84 L with the sewer open, tank's first air"]["bath_ppm"] < 100 < c["84 L with a whole bottle of acid"]["bath_ppm"]
