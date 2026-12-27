# SPDX-License-Identifier: GPL-3.0-or-later
"""Pressure behind the house valve, the rear dirty tank with the warm trays, places of the new parts.  python water/plumbing/plumbing_points.py   writes plumbing_points.json
Gas law at one temperature, gauge pressures in bar. Water's growth from the usual table. Pipes count as stiff: the careful side for warming."""
import json, math
from itertools import combinations, product
from pathlib import Path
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


FAULTS = ("none", "PS-102 stuck on 'cold water there'", "PS-102 stuck on 'wanted'", "PS-103 stuck on 'wanted'", "PS-103 dead", "XV-102 stuck shut", "XV-102 stuck open", "lamp dead", "light sensor stuck on 'lit'", "relay 'wanted' stuck in", "XV-105 stuck open", "XV-106 stuck open")


def hot_without_cold(guard=True):
    """A hot tap stands open: in which states can hot water reach the mixer while no cold water does? Every single dead part, with water ahead of XV-102 and without it, before the lamp is lit and after. guard False: hot valves open at all times, as lines 907 and 908 stand today."""
    bad = []
    for f, supply, late in product(FAULTS, (True, False), (False, True)):
        called = f != "PS-103 dead" or f in ("PS-102 stuck on 'wanted'", "relay 'wanted' stuck in"); lit = f == "light sensor stuck on 'lit'" or late and called and f != "lamp dead"; house = f == "XV-102 stuck open" or f != "XV-102 stuck shut" and called and lit; cold = supply and house
        there = f == "PS-102 stuck on 'cold water there'" or cold and f != "PS-102 stuck on 'wanted'"; relay = not guard or called and lit and there; hot = (relay or f == "XV-105 stuck open") and (relay or f == "XV-106 stuck open")
        if hot and not cold: bad.append(f"{f}{'' if supply else ', no water ahead of XV-102'}{'' if late else ', lamp still dark'}")
    return bad


def rear_tank():
    stop = C.used_litres(D)["rear, kitchen"]; other = D["used_l_day"]["rear, kitchen"]; t = D["used_tanks"]["rear"]; top = t["box"][5] / 1000; ys = [t["box"][2], *t["walls_y"], t["box"][3]]; b = max(y - x for x, y in zip(ys, ys[1:])); r = {"without trays or units": round(stop / other, 1), "trays at their most": round(stop / (other + MELT), 1)}
    for c, (mean, most) in W.UNITS.items(): r[f"{c}, garden unit takes half"] = round(stop / (other + mean / 2), 1); r[f"{c}, frost: trays at their most and the garden unit dries alone"] = round(stop / (other + MELT + mean), 1)
    return dict(litres_to_the_stop=stop, days=r, room_over_the_stop_l=round(stop / .9 * .1, 1), hours_to_full_after_the_stop={"trays alone": round(stop / .9 * .1 / .7, 1), "trays and sink": round(stop / .9 * .1 / (.7 + other / 24), 1)}, widest_cell_mm=b, water_to_z={n: dict(z_mm=round(1000 * z), lid_mpa=round(.5 * 9810 * (z - top) / 1e6 * (b / t["wall_mm"]) ** 2, 1), push_on_the_capped_funnel_n=round(9810 * z * math.pi / 4 * .042 ** 2, 1)) for n, z in (("trays' notch", TRAY_NOTCH), ("crest of the new vent", D["rear_tank_relief"]["top_z"] / 1000), ("sink's waste, without that vent", .717))},
        meltwater_warmed_from_1_to_5_c_w=round(MELT * 4 * 4186 / 86400, 1), one_mat_holds_5_c_down_to_c=round(5 - (MATS_W - MELT * 4 * 4186 / 86400) / TANK_W_K))


def boxes():
    o = {n: v["body"] for n, v in D["places"]["water_bay"].items() if isinstance(v, dict)}; w = D["caught_water"]; x, y = w["own_hole"]["at"]; f = w["own_hole"]["rim_z"]; o["rooms funnel"] = [x - 25, x + 25, y - 25, y + 25, f - 35, f]
    for i, (a, b) in enumerate(zip(w["hoses"]["rooms unit"][2:], w["hoses"]["rooms unit"][3:])): o[f"rooms hose {i}"] = [min(a[0], b[0]) - 7, max(a[0], b[0]) + 7, min(a[1], b[1]) - 7, max(a[1], b[1]) + 7, min(a[2], b[2]), min(max(a[2], b[2]), 1000)]
    o["cold riser with foam"] = [4386, 4414, 6, 34, 85, 1000]; h = D["heater_bay"]; c = h["coil"]; mx, my = c["middle"]; r = c["across"] / 2
    return {"water bay": o, "heater bay": {"tank 25 L": h["tank_25_l"]["box"], "heater's box": [10, 690, 1642, 2142, 50, 380], "coil": [mx - r, mx + r, my - r, my + r, *c["z"]], "third tread": [238, 500, 1640, 2144, 669, 689], "its front": [473, 488, 1640, 2144, 462, 667], "fourth front": [223, 238, 1640, 2144, 691, 897], "mixer group": [240, 468, 1890, 2085, 385, 665]}}


def clash(): return [f"{g}: {a} / {b}" for g, o in boxes().items() for (a, p), (b, q) in combinations(o.items(), 2) if all(p[i] < q[i + 1] and q[i] < p[i + 1] for i in (0, 2, 4))]
def weight(): k = D["kg_open_points"]; return dict(added_kg=round(sum(k.values()), 2), likely_sum_before_kg=5668, limit_kg=5670, could_come_out_kg=round(sum(q["kg"] for q in D["could_come_out"]), 2))


def main(): r = dict(behind_the_house_valve=house_valve(), hot_without_cold={"hot valves wait for the cold side": hot_without_cold(), "as wired today": hot_without_cold(False)}, rear_tank=rear_tank(), clash=clash(), weight=weight()); (HERE / "plumbing_points.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": print(json.dumps(main(), indent=1))
