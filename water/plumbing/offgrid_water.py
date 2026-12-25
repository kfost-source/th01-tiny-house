# SPDX-License-Identifier: GPL-3.0-or-later
"""How many days do two people have before a tank is empty or full, and what stretches it?  python water/plumbing/offgrid_water.py   writes offgrid_water.json
Three dirty chambers fill while the drinking tank empties. The first one to end sets the days."""
import csv, json, math
from pathlib import Path
import empties as C
HERE = Path(__file__).parent; ROOT = HERE.parent.parent; D = C.load(); TANK = D["water_tanks"]["drinking"]["litres"]; CANS = 30.0      # litres; two carried canisters of 15 L for drinking and cooking, not plumbed
# litres a day for two people: params/th01.yaml and plumbing.yaml, ASSUMED unless said; garden closed, its own water caught and given back (SIMULATED, DEC-007)
USE = {"shower": 24.0, "basin": 8.0, "kitchen": 12.0, "to drink": 8.0, "toilet": 8.0, "cleaning": 2.0, "dosing machine rinse": 4.2, "old plant water": 2.9, "plants, not caught": 2.4}
INTO = {"shower": "grey", "basin": "grey", "kitchen": "kitchen", "cleaning": "kitchen", "dosing machine rinse": "kitchen", "old plant water": "kitchen", "toilet": "toilet"}
RAIN = {"Phoenix": (183, 33), "Denver": (390, 84), "Minneapolis": (803, 119), "Seattle": (999, 156), "Atlanta": (1281, 116)}      # mm and wet days a year, NOAA averages 1991 to 2020, SOURCED: currentresults.com/Weather/US/average-annual-precipitation-by-city.php
ROOF_M2, CAUGHT = 7.8 * 2.42, .7      # whole roof seen from above; share that reaches a tank after splash, first flush and overflow, ASSUMED


URINE = 3.0            # litres a day of two people into the toilet, ASSUMED; the 8 L are flush water only
REST = {"dosing machine rinse": 0.0, "old plant water": 0.0, "plants, not caught": 2.2}      # shelves only, five cities, damper shut, sim/moisture/monthly.csv; Denver 4.1


def days(use, other=0.0):
    """use: litres a day of each use. other: litres a day of the toilet's flush that do not come from the drinking tank."""
    v = {k.split(", ")[1]: x for k, x in C.used_litres(D).items()}; tank = {"drinking": float(TANK), **v}; out = {"drinking": sum(use.values()) - min(other, use["toilet"])}
    for k, n in INTO.items(): out[n] = out.get(n, 0) + use[k]
    out["toilet"] += URINE
    d = {k: round(tank[k] / q, 1) for k, q in out.items() if q > 0}; return dict(litres_a_day=round(out["drinking"], 1), days=d, ends_first=min(d, key=d.get), lasts=min(d.values()))


def spare_dew():
    """Caught water the plants do not need, litres a day by city: year's mean and best month. Garden closed, shelves only ("rest")."""
    o = {}
    for r in csv.DictReader((ROOT / "sim/moisture/monthly.csv").open(encoding="utf-8")):
        if r["plan"] == "rest" and r["option"].startswith("F "): o.setdefault(r["site"], []).append(float(r["spare_caught_l"]))
    return {k: dict(mean=round(sum(v) / 12, 1), best_month=round(max(v), 1), months_without=sum(x == 0 for x in v)) for k, v in o.items()}


TOTE_L, BAG_L = 132.0, 379.0      # 35 and 100 US gallons, makers' figures in the report
def week(use, n=7):
    """Parked for n days: litres to bring beyond the full drinking tank, litres to take away, all of them, because the house drives empty; tote loads."""
    fresh = sum(use.values()) * n; dirty = (sum(use[k] for k in INTO) + URINE) * n; aboard = sum(C.used_litres(D).values())
    return dict(fresh_l=round(fresh), fresh_to_bring_l=round(fresh - TANK), dirty_l=round(dirty), dirty_while_parked_l=round(dirty - aboard), tote_loads=math.ceil(dirty / TOTE_L), one_bag_is_enough=fresh - TANK <= BAG_L)


def main():
    thrift = USE | {"shower": 16.0, "basin": 6.0, "kitchen": 9.0}; two = {"old plant water": 1.45}; rest = REST      # habits: 8 L a shower, tap shut while soaping, dishes wiped first. ASSUMED
    ways = {"today": (USE, 0), "today, toilet needs 12 L": (USE | {"toilet": 12.0}, 0), "rain, dew or shower water for the toilet only": (USE, 8), "plant water changed every two weeks": (USE | two, 0), "garden rests": (USE | rest, 0), "garden's damper open, Denver or Phoenix": (USE | {"plants, not caught": 13.0}, 0), "shorter showers, less at the taps": (thrift, 0),
            "the same, shorter flushes, 6 L": (thrift | {"toilet": 6.0}, 0), "thrift and plant water every two weeks": (thrift | two, 0), "the same, and 8 L of other water for the toilet": (thrift | two, 8), "thrift and garden rests": (thrift | rest, 0), "thrift, garden rests, 8 L of other water": (thrift | rest, 8)}
    r = dict(use=USE, sum_l_day=round(sum(USE.values()), 1), ways={k: days(*v) for k, v in ways.items()}, dew_l_day=spare_dew(), rain={k: dict(mean_l_day=round(mm * ROOF_M2 * CAUGHT / 365, 1), l_a_wet_day=round(mm * ROOF_M2 * CAUGHT / n), wet_days=n) for k, (mm, n) in RAIN.items()})
    g = days(USE); s = days(USE, 8); g2 = round(C.used_litres(D)["front, grey"] / (32 - 8), 1); r["shower_water_to_toilet_days"] = dict(grey=g2, **{k: v for k, v in s["days"].items() if k != "grey"}, lasts=min(g2, *(v for k, v in s["days"].items() if k != "grey")))      # shower water also leaves the grey side
    r["today_with_two_canisters_days"] = min(round((TANK + CANS) / g["litres_a_day"], 1), *(v for k, v in g["days"].items() if k != "drinking")); r["week"] = {"today": week(USE), "saver habits, 6 L flush": week(thrift | {"toilet": 6.0})}; r["carried_away_for_one_more_day_l"] = round(sum(USE[k] for k in INTO) + URINE, 1); (HERE / "offgrid_water.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__":
    r = main(); [print(k, v) for q in ("ways", "dew_l_day", "rain", "week") for k, v in r[q].items()]; print({k: r[k] for k in ("sum_l_day", "shower_water_to_toilet_days", "carried_away_for_one_more_day_l")})
