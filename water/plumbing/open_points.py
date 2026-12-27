# SPDX-License-Identifier: GPL-3.0-or-later
"""Pressure behind the house valve, the rear dirty tank with the warm trays, places of the new parts.  python water/plumbing/open_points.py   writes open_points.json
Gas law at one temperature, gauge pressures in bar. Water's growth from the usual table. Pipes count as stiff: the careful side for warming."""
import json, math
from itertools import combinations
from pathlib import Path
import caught_water as W, empties as C
HERE = Path(__file__).parent; D = C.load(); B = D["behind_house_valve"]; ATM = 1.013
GROWTH = {(10, 30): .0040, (20, 10): -.0015, (8, 65): .0195}      # share of the volume
MELT, TRAY_NOTCH = 15.0, .285                      # L/day at most and the trays' overflow, reports/gate-3/meltwater.md
MATS_W, TANK_W_K = 60.0, 1.8                       # one mat; reports/gate-3/wiring-warm-trays.md


def gas(vessel, fill, p): return vessel * (fill + ATM) / (max(p, fill) + ATM)
def pressure(vessel, fill, p, more): return (p + ATM) * gas(vessel, fill, p) / (gas(vessel, fill, p) - more) - ATM


def house_valve():
    v, g = B["AC-103"]["litres"], B["AC-103"]["gas_bar"]; start, stop = B["pump_bar"]; s = B["PS-102"]; cold = C.empties(D)[1]["cold"]["litres"]; first = gas(v, g, s["shuts_falling_bar"]) - gas(v, g, stop); least = gas(v, g, s["shuts_falling_bar"]) - gas(v, g, start)
    return dict(first_water_ml=[round(1000 * least), round(1000 * first)], lasts_s_at_6_l_min=[round(least / 6 * 60, 1), round(first / 6 * 60, 1)], drip_of_1_ml_a_minute_calls_every_min=[round(1000 * least), round(1000 * first)],
        warmed_from_10_to_30_c_bar=round(pressure(v, g, stop, cold * GROWTH[10, 30]), 1), cooled_from_20_to_10_c_bar=round(pressure(v, g, start, cold * GROWTH[20, 10]), 2), relief_opens_bar=4.0,
        heater_from_8_to_65_c_bar=round(pressure(5.0, 1.4, stop, 15 * GROWTH[8, 65]), 1), switch_order_ok=s["shuts_falling_bar"] + s["spread_bar"] < s["opens_rising_bar"] - s["spread_bar"] and s["opens_rising_bar"] + s["spread_bar"] <= start,
        night_from_the_tank_l=[round(8.0 - gas(8.0, B["AC-101"]["gas_bar"], a), 1) for a in (start, stop)])


def rear_tank():
    stop = C.used_litres(D)["rear, kitchen"]; other = D["used_l_day"]["rear, kitchen"]; t = D["used_tanks"]["rear"]; top = t["box"][5] / 1000; ys = [t["box"][2], *t["walls_y"], t["box"][3]]; b = max(y - x for x, y in zip(ys, ys[1:])); r = {"without trays or units": round(stop / other, 1), "trays at their most": round(stop / (other + MELT), 1)}
    for c, (mean, most) in W.UNITS.items(): r[f"{c}, garden unit takes half"] = round(stop / (other + mean / 2), 1); r[f"{c}, frost: trays at their most and the garden unit dries alone"] = round(stop / (other + MELT + mean), 1)
    head = TRAY_NOTCH - top; p = 9810 * head / 1e6
    return dict(litres_to_the_stop=stop, days=r, room_over_the_stop_l=round(stop / .9 * .1, 1), hours_of_meltwater_over_the_stop=round(stop / .9 * .1 / .7, 1), water_can_stand_to_z_mm=1000 * TRAY_NOTCH, push_on_the_capped_funnel_n=round(9810 * TRAY_NOTCH * math.pi / 4 * .042 ** 2, 1), widest_cell_mm=b, lid_mpa=round(.5 * p * (b / t["wall_mm"]) ** 2, 1),
        meltwater_warmed_from_1_to_5_c_w=round(MELT * 4 * 4186 / 86400, 1), one_mat_holds_5_c_down_to_c=round(5 - (MATS_W - MELT * 4 * 4186 / 86400) / TANK_W_K))


def boxes():
    o = {n: v["body"] for n, v in D["places"]["water_bay"].items() if isinstance(v, dict)}; w = D["caught_water"]; x, y = w["own_hole"]["at"]; f = w["own_hole"]["rim_z"]; o["rooms funnel"] = [x - 25, x + 25, y - 25, y + 25, f - 35, f]
    for i, (a, b) in enumerate(zip(w["hoses"]["rooms unit"][2:], w["hoses"]["rooms unit"][3:])): o[f"rooms hose {i}"] = [min(a[0], b[0]) - 7, max(a[0], b[0]) + 7, min(a[1], b[1]) - 7, max(a[1], b[1]) + 7, min(a[2], b[2]), min(max(a[2], b[2]), 1000)]
    o["cold riser with foam"] = [4386, 4414, 6, 34, 85, 1000]; h = D["heater_bay"]; c = h["coil"]; mx, my = c["middle"]; r = c["across"] / 2
    return {"water bay": o, "heater bay": {"tank 25 L": h["tank_25_l"]["box"], "heater's box": [10, 690, 1642, 2142, 50, 380], "coil": [mx - r, mx + r, my - r, my + r, *c["z"]], "third tread": [238, 500, 1640, 2144, 669, 689], "its front": [473, 488, 1640, 2144, 462, 667], "fourth front": [223, 238, 1640, 2144, 691, 897], "mixer group": [240, 468, 1890, 2085, 385, 665]}}


def clash(): return [f"{g}: {a} / {b}" for g, o in boxes().items() for (a, p), (b, q) in combinations(o.items(), 2) if all(p[i] < q[i + 1] and q[i] < p[i + 1] for i in (0, 2, 4))]
def weight(): k = D["kg_open_points"]; return dict(added_kg=round(sum(k.values()), 2), likely_sum_before_kg=5666, limit_kg=5670, could_come_out_kg=round(sum(q["kg"] for q in D["could_come_out"]), 2))


def main(): r = dict(behind_the_house_valve=house_valve(), rear_tank=rear_tank(), clash=clash(), weight=weight()); (HERE / "open_points.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": print(json.dumps(main(), indent=1))
