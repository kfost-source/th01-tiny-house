# SPDX-License-Identifier: GPL-3.0-or-later
"""MG RS230 bare under the floor: heat from its own current, the maker's stops at 45 and 55 C, five cities, weather of 2023 to 2025.
  python sim/battery-box/mg_heat.py        writes mg_heat.csv
SIMULATED from ASSUMED air speed and air warmth under the house; resistance and stops SOURCED from the maker's manual 1.2. Report: reports/gate-2/battery-mg-rs230.md"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE)); import floor_loop as L
SIZE, KG = L.HALVES["MG RS230, one"]
MOHM, VOLT, OWN = (12.0, 18.0, 30.0), 51.2, 12.0        # new and worn out (table 11); 30 gives the 20 K at 46 A that the maker's graph 7.4.1 shows for a worn one without water (read by the reviewer); own use, W, ASSUMED as in floor_loop.py
LID = 1.0                                        # W/m2K over the lid, 6 mm under the fire floor, which passes almost nothing on: ASSUMED
STOP_CHARGE, GO_CHARGE, STOP_USE, GO_USE = 45.0, 43.0, 55.0, 53.0; OUR_STOP = (42.0, 40.0)      # setting "Default", tables 14 and 15
HALF_PV_W, LOAD_W, HOT_LOAD_W, UNIT_FROM = 2800.0, 425.0, 900.0, 30.0      # one half: most sun power into the battery side; the house's mean load; the same with one climate unit running hard, ASSUMED; air above which it does
OFF = dict(Phoenix=7, Denver=7, Minneapolis=6, Atlanta=5, Seattle=8)       # hours behind UTC, for days of local time
CASES = {"milder": dict(add_k=3.0, mohm=12.0, film=5.0), "hard": dict(add_k=8.0, mohm=18.0, film=5.0), "hard, wind 8 W/m2K": dict(add_k=8.0, mohm=18.0, film=8.0), "hard, still 3 W/m2K": dict(add_k=8.0, mohm=18.0, film=3.0),
         "hard, our switch at 42": dict(add_k=8.0, mohm=18.0, film=5.0, charge=OUR_STOP), "milder, our switch at 42": dict(add_k=3.0, mohm=12.0, film=5.0, charge=OUR_STOP), "hard, worn as in the graph": dict(add_k=8.0, mohm=30.0, film=5.0), "air 10 K warmer": dict(add_k=10.0, mohm=18.0, film=5.0)}


def dew_c(air, humidity):
    g = np.log(np.maximum(humidity, 1) / 100) + 17.62 * air / (243.12 + air); return 243.12 * g / (17.62 - g)


def heat_w(amps, mohm):
    return amps ** 2 * mohm / 1000


def rise_k(amps, mohm, film=L.AIR):
    """Cells over the air around, after many hours at this current."""
    return (OWN + heat_w(amps, mohm)) / L.paths(SIZE, air=film, plate=False, top=LID)[0]


def run(air, sun, add_k, mohm, film, t0=15.0, stops=True, charge=(STOP_CHARGE, GO_CHARGE)):
    """Hourly current from sun and load, 5 minute steps. Charge kept at half full, so that every hour of sun charges: too warm rather than too cool."""
    ua = L.paths(SIZE, air=film, plate=False, top=LID)[0]; dt, t, no, off = 300.0, t0, False, False; rows = []
    for a, s in zip(air, sun):
        load = HOT_LOAD_W if a > UNIT_FROM else LOAD_W; pv = HALF_PV_W * min(1.0, s / 1000); high, low, stopped, dead = t, t, 0, 0
        for _ in range(12):
            no = stops and (t > charge[1] if no else t >= charge[0]); off = stops and (t > GO_USE if off else t >= STOP_USE)
            amps = 0.0 if off else (load if no else abs(pv - load)) / VOLT; stopped += no; dead += off
            t += (OWN + heat_w(amps, mohm) + ua * (a + add_k - t)) * dt / (KG * L.KJ_KGK * 1e3); high, low = max(high, t), min(low, t)
        rows.append((a, s, high, low, stopped / 12, dead / 12))
    return pd.DataFrame(rows, columns=["air", "sun", "high", "low", "no_charge", "no_power"])


if __name__ == "__main__":
    for m in MOHM: print(m, "mOhm: W and K over the air at 9, 18, 35, 52, 69, 100 A:", [(round(heat_w(i, m)), round(rise_k(i, m), 1)) for i in (9, 18, 35, 52, 69, 100)])
    print("time constant h", round(KG / 3.6 / L.paths(SIZE, plate=False, top=LID)[0], 1)); rows = []
    for city, off in OFF.items():
        air, sun, _ = L.C.weather(city, HERE.parents[1] / "data/weather"); y = len(air) / 8766
        for case, k in CASES.items():
            d = run(air, sun, **k); day = d.groupby((np.arange(len(d)) - off) // 24).agg(air=("air", "max"), high=("high", "max"), dead=("no_power", "sum"), stopped=("no_charge", "sum")); cool = day[day.air <= 35]; n = run(air, sun, **k, stops=False).high.max()
            rows.append(dict(city=city, case=case, highest_c=d.high.max(), highest_without_stops=n, days_over_40=(day.high > 40).sum() / y, days_charge_stops=(day.stopped > 0).sum() / y, sun_h_without_charge=(d.no_charge * (d.sun > 100)).sum() / y, days_no_power=(day.dead > 0).sum() / y, h_no_power=d.no_power.sum() / y,
                             highest_on_days_to_35=cool.high.max(), h_no_power_on_days_to_35=cool.dead.sum() / y, days_charge_stops_to_35=(cool.stopped > 0).sum() / y, coolest_day_charge_stops=day.air[day.stopped > 0].min(), coolest_day_no_power=day.air[day.dead > 0].min()))
        wet = pd.read_csv(HERE.parents[1] / f"data/weather/{city}.csv.gz", index_col=0).relative_humidity.values
        d = run(air, sun, 0.0, 12.0, 5.0); g = L.paths(SIZE, plate=False, top=LID)[0] / L.CELLS_CASE; d["wet"] = d.low + g * (air - d.low) < dew_c(air, wet); w3 = run(air + 3.0, sun, 0.0, 12.0, 5.0); d["wet3"] = w3.low + g * (air + 3 - w3.low) < dew_c(air, wet); day = d.groupby((np.arange(len(d)) - off) // 24).low.min()
        rows.append(dict(city=city, case="frost", highest_c=np.nan, lowest_c=d.low.min(), days_under_minus20=(day < -20).sum() / y, h_under_dew_point=d.wet.sum() / y, **{k: d[c].groupby((np.arange(len(d)) - off) // 24).any().sum() / y for k, c in (("days_under_dew_point", "wet"), ("days_under_dew_point_3k", "wet3"))}, sun_h_under_3=((d.low < 3) & (d.sun > 100)).sum() / y))
    r = pd.DataFrame(rows).round(1); r.to_csv(HERE / "mg_heat.csv", index=False, lineterminator="\n"); print(r.to_string())
