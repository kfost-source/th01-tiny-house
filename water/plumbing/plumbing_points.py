# SPDX-License-Identifier: GPL-3.0-or-later
"""Pressure behind the house valve, the rear dirty tank with the warm trays, places of the new parts.  python water/plumbing/plumbing_points.py   writes plumbing_points.json
Gas law at one temperature, gauge pressures in bar. Water's growth from the usual table. Pipes count as stiff: the careful side for warming."""
import json, math
from itertools import combinations, product
from pathlib import Path
import yaml
import caught_water as W, empties as C
HERE = Path(__file__).parent; D = C.load(); B = D["behind_house_valve"]; ATM = 1.013
GROWTH = {(10, 30): .0040, (20, 10): -.0015, (8, 65): .0195, (43, 20): -.0072}      # share of the volume
MELT, TRAY_NOTCH = 15.0, .285                      # L/day at most and the trays' overflow, reports/gate-3/meltwater.md
MATS_W, TANK_W_K = 60.0, 1.8                       # one mat; reports/gate-3/wiring-warm-trays.md


def gas(vessel, fill, p): return vessel * (fill + ATM) / (max(p, fill) + ATM)
def pressure(vessel, fill, p, more): return (p + ATM) * gas(vessel, fill, p) / (gas(vessel, fill, p) - more) - ATM


def lasts(v, g, p0, q_full=6 / 60, p_full=2.2):
    """Seconds until a vessel is empty from p0 on, while a tap that gives 6 L/min at 2.2 bar takes less and less."""
    t, p, dt = 0.0, p0, .001; left = gas(v, g, g) - gas(v, g, p0)
    while left > 1e-4 * v: q = q_full * math.sqrt(max(p, .01) / p_full); left -= q * dt; t += dt; p = (g + ATM) * v / (v - left) - ATM
    return t


def house_valve():
    v, g = B["AC-103"]["litres"], B["AC-103"]["gas_bar"]; start, stop = B["pump_bar"]; s = B["PS-102"]; e = C.empties(D)[1]; cold, hot = e["cold"]["litres"], e["hot"]["litres"]; at, d = s["shuts_falling_bar"], s["spread_bar"]; before = [gas(v, g, at) - gas(v, g, p) for p in (start, stop)]; after = [v - gas(v, g, p) for p in (at - d, at)]
    return dict(water_before_the_call_ml=[round(1000 * q) for q in before], water_after_the_call_ml=[round(1000 * q) for q in after], lasts_s_after_the_call=[round(lasts(v, g, p), 1) for p in (at - d, at)], drip_of_1_ml_a_minute_calls_every_min=[round(1000 * q) for q in before],
        warmed_from_10_to_30_c_bar=round(pressure(v, g, stop, cold * GROWTH[10, 30]), 1), cooled_from_20_to_10_c_bar=round(pressure(v, g, start, cold * GROWTH[20, 10]), 2), hot_main_cooled_from_43_to_20_c_bar=round(pressure(v, g, start, hot * GROWTH[43, 20]), 2), relief_opens_bar=4.0,
        heater_from_8_to_65_c_bar=round(pressure(5.0, 1.4, stop, 15 * GROWTH[8, 65]), 1), switch_order_ok=at + d + .05 < s["opens_rising_bar"] - d and s["opens_rising_bar"] + d <= start - .1 + 1e-9,
        night_from_the_tank_l=[round(8.0 - gas(8.0, B["AC-101"]["gas_bar"], a), 1) for a in (start, stop)])


FAULTS = ("none", "PS-102 stuck on 'cold water there'", "PS-102 stuck on 'wanted'", "PS-104 stuck on 'cold water there'", "PS-104 stuck on 'wanted'", "PS-103 stuck on 'wanted'", "PS-103 dead", "XV-102 stuck shut", "XV-102 stuck open", "lamp dead", "light sensor stuck on 'lit'", "relay 'wanted' stuck in", "XV-105 stuck open", "XV-106 stuck open")


def hot_without_cold(guard=True, pair=True):
    """A hot tap stands open: in which states can hot water reach the mixer while no cold water does? Every single dead part, with water ahead of XV-102 and without it, before the lamp is lit and after. guard False: hot valves open at all times, as lines 907 and 908 stand today; pair False: PS-102 alone, without PS-104."""
    bad = []
    for f, supply, late in product(FAULTS, (True, False), (False, True)):
        called = f != "PS-103 dead" or f in ("PS-102 stuck on 'wanted'", "PS-104 stuck on 'wanted'", "relay 'wanted' stuck in"); lit = f == "light sensor stuck on 'lit'" or late and called and f != "lamp dead"; house = f == "XV-102 stuck open" or f != "XV-102 stuck shut" and called and lit; cold = supply and house
        there = all(f == f"{s} stuck on 'cold water there'" or cold and f != f"{s} stuck on 'wanted'" for s in (("PS-102", "PS-104") if pair else ("PS-102",))); relay = not guard or called and lit and there; hot = (relay or f == "XV-105 stuck open") and (relay or f == "XV-106 stuck open")
        if hot and not cold: bad.append(f"{f}{'' if supply else ', no water ahead of XV-102'}{'' if late else ', lamp still dark'}")
    return bad


def rear_tank():
    stop = C.used_litres(D)["rear, kitchen"]; other = D["used_l_day"]["rear, kitchen"]; t = D["used_tanks"]["rear"]; top = t["box"][5] / 1000; ys = [t["box"][2], *t["walls_y"], t["box"][3]]; b = max(y - x for x, y in zip(ys, ys[1:])); r = {"without trays or units": round(stop / other, 1), "trays at their most": round(stop / (other + MELT), 1)}
    for c, (mean, most) in W.UNITS.items(): r[f"{c}, garden unit takes half"] = round(stop / (other + mean / 2), 1); r[f"{c}, frost: trays at their most and the garden unit dries alone"] = round(stop / (other + MELT + mean), 1)
    return dict(litres_to_the_stop=stop, days=r, room_over_the_stop_l=round(stop / .9 * .1, 1), hours_to_full_after_the_stop={"trays alone": round(stop / .9 * .1 / .7, 1), "trays and sink": round(stop / .9 * .1 / (.7 + other / 24), 1)}, widest_cell_mm=b, water_to_z={n: dict(z_mm=round(1000 * z), lid_mpa=round(.5 * 9810 * (z - top) / 1e6 * (b / t["wall_mm"]) ** 2, 1), push_on_the_capped_funnel_n=round(9810 * z * math.pi / 4 * .042 ** 2, 1)) for n, z in (("trays' notch", TRAY_NOTCH), ("crest of the overflow", D["rear_tank_overflow"]["runs_over_z"] / 1000), ("sink's waste, overflow blocked", .717))},
        meltwater_warmed_from_1_to_5_c_w=round(MELT * 4 * 4186 / 86400, 1), one_mat_holds_5_c_down_to_c=round(5 - (MATS_W - MELT * 4 * 4186 / 86400) / TANK_W_K))


def boxes():
    o = {n: v["body"] for n, v in (D["places"]["water_bay"] | D["places"]["cold_switches"]).items() if isinstance(v, dict)}; w = D["caught_water"]; x, y = w["own_hole"]["at"]; f = w["own_hole"]["rim_z"]; o["rooms funnel"] = [x - 25, x + 25, y - 25, y + 25, f - 35, f]
    for i, (a, b) in enumerate(zip(w["hoses"]["rooms unit"][2:], w["hoses"]["rooms unit"][3:])): o[f"rooms hose {i}"] = [min(a[0], b[0]) - 7, max(a[0], b[0]) + 7, min(a[1], b[1]) - 7, max(a[1], b[1]) + 7, min(a[2], b[2]), min(max(a[2], b[2]), 1000)]
    o["cold riser with foam"] = [4386, 4414, 6, 34, 85, 1000]; h = D["heater_bay"]; c = h["coil"]; mx, my = c["middle"]; r = c["across"] / 2
    return {"water bay": o, "heater bay": {"buttons": h["buttons"]["box"], "heater's box": [10, 690, 1642, 2142, 50, 380], "coil": [mx - r, mx + r, my - r, my + r, *c["z"]], "third tread": [238, 500, 1640, 2144, 669, 689], "its front": [473, 488, 1640, 2144, 462, 667], "fourth front": [223, 238, 1640, 2144, 691, 897], "mixer group": [240, 468, 1890, 2085, 385, 665]} | {f"{n} with rod": [x - 20, x + 20, y - 20, y + 20, z, D["heater_outlet"]["rods"]["to_z"]] for n, (x, y, z) in D["heater_outlet"]["valves"].items()} | {f"entry pipe {n}": b for n, z in (("cold", h["entry"]["cold"][2]), ("hot", h["entry"]["hot"][2])) for b in ([6, 34, 1640, 1760, z - 14, z + 14],)} | {"relief funnel": h["relief_funnel"]["box"], "entry pipes to the bay": [6, 235, 1746, 1774, 381, 435]}}


def reach():
    """Rooms unit's funnel and flap from the front of the water bay, two pieces, each lifted over the suction pipe and drawn forward. Names what stands in the way."""
    c = D["caught_water"]["own_hole"]; x, y = c["at"]; w = D["places"]["suction_way"]; r = 9.5; flap = c["trap"]["z"][1] - c["trap"]["z"][0]; tall = c["rim_z"] - c["trap"]["z"][1]
    b = {k: v for k, v in boxes()["water bay"].items() if k != "rooms funnel"} | {n: [p[0] - 11, p[0] + 11, p[1] - 11, p[1] + 11, p[2] - 11, p[2] + 11] for n, p in D["places"]["water_bay"].items() if isinstance(p, list)}
    b |= {f"suction pipe {i + 1}": [min(p[0], q[0]) - r, max(p[0], q[0]) + r, min(p[1], q[1]) - r, max(p[1], q[1]) + r, min(p[2], q[2]) - r, max(p[2], q[2]) + r] for i, (p, q) in enumerate(zip(w, w[1:]))}
    top = max(v[5] for k, v in b.items() if k.startswith("suction") and v[0] < x + 25 and v[1] > x - 25) + 1; out = [x - 25, x + 25, y - 25, 320]
    ways = {"funnel, 50 wide": [*out, top, top + tall], "flap, 50 wide": [*out, top, top + flap], "tube or flat fingers, 70 wide and 38 high, to the rim": [x - 48, x + 22, y, 320, 152, 190]}
    return {n: [k for k, v in b.items() if all(w[i] < v[i + 1] and v[i] < w[i + 1] for i in (0, 2, 4))] for n, w in ways.items()}


def vent():
    """SAF-46 as DEC-078 reads it: the vent's end against every opening of the plan. 3 m, or 0.92 m over the top of a door or a window that opens; 3.048 m, measured level, from every air intake (legal thread, 2026-12-28). Fixed glass, outlets and holes in the floor are left out."""
    p = yaml.safe_load((HERE.parent.parent / "cad/route/plans/gooseneck-7400.yaml").read_text(encoding="utf-8")); v = D["rear_tank_vent"]; x, y = v["way"][-1][:2]; z = v["top_z"]; o = {}; W = {"sun": -137, "far": 2283, "rear": 4813}
    for q in p["openings"]:
        if q["side"] not in W or q.get("opens") == "fixed" or "outlet" in q["name"] or "pipes" in q["name"]: continue
        c = lambda t, r: min(max(t, r[0]), r[1]); near = (W["rear"], c(y, q["u"]), c(z, q["v"])) if q["side"] == "rear" else (c(x, q["u"]), W[q["side"]], c(z, q["v"])); m = math.dist((x, y, z), near) / 1000; level = math.dist((x, y), near[:2]) / 1000; over = (z - q["v"][1]) / 1000
        o[q["name"]] = dict(m=round(m, 2), level_m=round(level, 2), over_its_top_m=round(over, 2), ok=q["kind"] in ("door", "window") and (m >= 3 or over >= .92) or level >= 3.048)
    x, y, X, Y, h, r = 4884, 215, 41, 105, 4140, 2640      # mouth of the battery's gas pipes, x 4,843 to 4,925, y 110 to 320, up at home and down on the road (gooseneck-7400.yaml, house_changes.yaml)
    vx, vy = v["way"][-1][:2]; o["battery gas mouth"] = {n: round(math.dist((vx, vy, z), (x - X, min(max(vy, y - Y), y + Y), t)) / 1000, 2) for n, t in (("at home", h), ("on the road", r))} | {"ok": False}      # 2.3 m asked round a possible flame, sim: gas-in-wind.md
    return o


def stuck_flap():
    """The heater's drain flap outdoors sticks and nobody is there: does all water find its way into the front dirty tank?"""
    h = D["heater_outlet"]; w = h["second_way"]; e = C.empties(D)[1]; q = max((e[n]["litres"] + e[n]["pushed_out_by_vessel"]) / C.drain_minutes(D, e[n]["litres"] + e[n]["pushed_out_by_vessel"], e[n]["top_m"], e[n]["bottom_m"]) for n in ("heater", "coil")) * 2 / 60      # L/s, both valves open, start faster than the mean: factor 2 on the larger mean
    over = 1000 * (q / 1000 / (1.8 * h["sump"]["weir"]["wide"] / 1000)) ** (2 / 3); a, b = w["pipe"][:2]; run = math.dist(a[:2], b[:2]); fall = (a[2] - b[2]) / run; d = w["bore_mm"] / 1000; deep = next(y for y in range(1, 100) if (lambda t: (d * d / 8 * (t - math.sin(t))) ** 3 * 9.81 / (d * math.sin(t / 2)))(2 * math.acos(1 - 2 * y / 100)) >= (q / 1000) ** 2) / 100 * d; level = a[2] - w["bore_mm"] / 2 + 1500 * deep + max(0, run * math.tan(math.radians(1)) - (a[2] - b[2]))      # critical depth at the drop, energy 1.5 times that, house leaning 1 degree against the pipe
    box = h["sump"]["box"]; wide = (box[1] - box[0]) * (box[3] - box[2]) / 1e6; inlet = a[2] / 1000 - d / 2; v, g, p0 = D["nodes"]["AC-102"]["vessel"], 1.4, 3.4; left, z, top = (v - gas(v, g, p0)) / 1000, inlet, 0.0      # first seconds: the vessel presses, heater hot at 3.4 bar (sim/road-and-leaks), both valves open, flap outdoors shut
    for _ in range(4000):
        press = v * (g + ATM) / (v - 1000 * left) - ATM if left > 0 else 0.0; jet = D["drain"]["cd"] * C.area(D["drain"]["valve_bore_mm"]) * math.sqrt(2 * (100 * press + 9.81 * .5)); left -= .005 * jet; out = math.pi / 4 * d * d * math.sqrt(2 * 9.81 * max(0.0, z - inlet) / 4); z = max(inlet, z + .005 * (jet + q / 2000 - out) / wide); top = max(top, z)      # 4: entry, duckbill, bend, wall and the speed itself; the pull of the drop behind the bend is left out
    room = lambda s: C.used_litres(D, 1.0)["front, grey"] * (1 - s); comes = sum(e[n]["litres"] + e[n]["pushed_out_by_vessel"] for n in ("heater", "coil", "cold", "hot"))
    return dict(litres_a_second=round(q, 3), stands_over_the_weir_mm=round(over, 1), pipe_falls=round(fall, 3), highest_water_z_leaning_1_degree=round(max(level, h["sump"]["weir"]["z"] + over)), first_burst_highest_z=round(1000 * top), lid_z=h["sump"]["lid_z"], comes_l=round(comes, 1), room_l={"at 90%": round(room(.9), 1), "at its own stop": round(room(D["tank_stops"]["front, grey"]), 1)}, grey_days_at_its_stop=round(C.used_litres(D, D["tank_stops"]["front, grey"])["front, grey"] / D["used_l_day"]["front, grey"], 1))


def overflow():
    """Litres a second over the crest, with the water at the trays' notch; same with the house 1 degree out of level between trays and crest."""
    o = D["rear_tank_overflow"]; a = math.pi / 4 * (o["bore_mm"] / 1000) ** 2; w = [v for v in o["way"]]; m = sum(math.dist(p, q) for p, q in zip(w, w[1:])) / 1000; tilt = math.radians(1) * 1.45; f = lambda h: round(1000 * a * math.sqrt(2 * 9.81 * h / (2.5 + .03 * m / (o["bore_mm"] / 1000))), 2)
    h = TRAY_NOTCH - o["runs_over_z"] / 1000 - o["bore_mm"] / 1000; ends = w[-1]; door = D["ways_out"]["rear door"]; return dict(metres=round(m, 2), kg=round(m * math.pi * (o["outside_mm"] - 1.8) * 1.8e-3 * .91, 2), litres_a_second_before_the_notch=f(h), the_same_one_degree_out=f(h - tilt), falls=all(p[2] > q[2] for p, q in zip(w[1:], w[2:])), pipe_ends_from_the_door_m=round(math.dist(ends[:2], door[0]) / 1000, 2))


def settled(q, more=0.0): return C.pump_bar(q) - more - sum(C.AT8.values()) * (q / 8) ** 2 - C.kv(q, 3.7) - C.loss(q, 1.5, 12.07, 12)      # bar at PS-102 while the pump runs and q L/min flow for long; more: extra loss of the house valve


def hot_side():
    """Does PS-102 let hot water come, and stay, with the pump running? Worst spread of its marks."""
    b = D["behind_house_valve"]; s = b["PS-102"]; up = s["opens_rising_bar"] + s["spread_bar"]; down = s["shuts_falling_bar"] + s["spread_bar"]; more = b["XV-102_loss_bar"]; q = 1.0
    while settled(q + .05, more) > down: q += .05
    return dict(at_rest_over_opening=round(b["pump_bar"][0] - .1 - up, 2), one_tap_of_6_l_min_over_opening=round(settled(6, more) - up, 2), the_same_if_the_house_valve_loses_0_55=round(settled(6, .55) - up, 2), hot_stays_up_to_l_min=round(q, 1), pump_with_two_taps_bar=round(C.pump_bar(9), 2))


def tail():
    """Coldest outdoor air at which the overflow's end stays over 0 °C, trickle's own warmth left out."""
    t = D["rear_tank_overflow"]["warm_tail"]; r = D["rear_tank_overflow"]["outside_mm"] / 2; return dict(open_down_to_c=round(-t["heat_w"] * math.log((r + t["foam_mm"]) / r) / (2 * math.pi * .035 * t["metres"])))


def clash():
    meant = lambda a, b: "relief funnel" in (a, b) and "with rod" in a + b or a.startswith("entry") and b.startswith("entry") or "heater's box" in (a, b) and (a + b).count("with rod")      # one pipe run; the wool leaves the rods their corner
    return [f"{g}: {a} / {b}" for g, o in boxes().items() for (a, p), (b, q) in combinations(o.items(), 2) if not meant(a, b) and all(p[i] < q[i + 1] and q[i] < p[i + 1] for i in (0, 2, 4))]
def weight(): k = D["kg_open_points"]; return dict(draft_13_kg=round(sum(D["kg_draft13"].values()), 2), added_kg=round(sum(k.values()), 2), likely_sum_before_kg=5668, limit_kg=5670, could_come_out_kg=round(sum(q["kg"] for q in D["could_come_out"]), 2))


def main(): r = dict(behind_the_house_valve=house_valve(), hot_without_cold={"hot valves wait for the cold side": hot_without_cold(), "as wired today": hot_without_cold(False)}, rear_tank=rear_tank(), overflow=overflow(), overflow_end=tail(), vent=vent(), stuck_flap=stuck_flap(), pressure_to_spare_bar=hot_side(), in_the_way_to_the_rooms_funnel=reach(), clash=clash(), weight=weight()); (HERE / "plumbing_points.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": print(json.dumps(main(), indent=1))
