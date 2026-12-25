# SPDX-License-Identifier: GPL-3.0-or-later
"""What cold or hot batteries in an open frame under the floor cost.   python electronics/power/frost_charge.py   writes frost_charge.csv
Off-grid mode, no garden, six roof panels, third pair to the emptier half, three years hour by hour. SIMULATED with one temperature for a whole half.
ASSUMED: 1,000 J/kgK; heat path to the air below; 500 W warmer a half; 3% of what goes in and out stays as heat; air under the house as in the weather file or some degrees above it by day."""
import csv
from pathlib import Path
import no_garden as N, size as Z
# kWh and kg of one half, most kW taken from 0 to 10 C, charging stops above, starts again below
BATTERIES = {"MG RS230, stop at 42": (11.8, 95., 1e9, 42., 38.), "MG RS230, stop at 45": (11.8, 95., 1e9, 45., 43.)}      # DEC-055, one module a half. Data sheet: charge 0 to 55 C, no lower current near frost given; stop and restart are our own switch; 45 and 43 are the default limits in its manual
FLOOR, WARMER = .2, .5; FRAMES = {"open, wind": 5.5, "screened": 2.5}      # W/K a half: 1.1 m2 of case at 5 W/m2K; under half of it when shielded from wind and road
COLD = {"no cold limit": (None, None), "no warmer": (-99., -99.), "warmed to 3 C when the sun is up": (-99., 3.), "warmed to 12 C when the sun is up": (-99., 12.), "3 C all the time": (3., 3.), "10 C all the time": (10., 10.)}      # held at night, held in sun hours


def run(own, sun, air, bat, ua, night, day, over=0., feeds=False, cold=True, hot=True):
    """own: kW drawn on A and B. sun: kW into the bus from the whole roof. over: degrees above the air in sun hours. feeds: a stopped battery still lets the sun carry the running loads."""
    kwh, kg, slow, stop, again = bat; whk = kg * 1000 / 3600; k = 1 - pow(2.718281828, -ua / whk); soc = [.8 * kwh] * 2; T = [max(air[0], 0.)] * 2; off = [False] * 2; out = warm = 0.; days = set(); hotdays = set(); pair = 0; hh = ch = up = 0; longest = now = 0
    for i in range(len(air)):
        if i % 24 in (6, 14): pair = soc.index(min(soc))
        for h in (0, 1):
            s = sun[i] * (2 / 3 if h == pair else 1 / 3); load = own[h][i]; w = 0.; a = air[i] + (over if s > .1 else 0.); T[h] += (a - T[h]) * k
            want = day if s > .02 else night
            if want is not None and T[h] < want: w = min(WARMER, (want - T[h]) * ua / 1000 / k); T[h] += w * 1000 * k / ua
            off[h] = hot and (T[h] > stop or off[h] and T[h] > again); frozen = cold and T[h] < .5; need = (load + w) / .98
            if s > .1: up += 1; hh += off[h]; ch += frozen
            if off[h] or frozen: net = (min(s * .98, need) if feeds else 0.) - need
            else: net = min(s * .98 - need, slow if cold and T[h] < 10 else 1e9)
            if off[h]: hotdays.add(i // 24)
            if h == 0: now = now + 1 if off[0] else 0; longest = max(longest, now)
            new = min(soc[h] + net, kwh); T[h] += abs(new - soc[h]) * 30 / whk; soc[h] = new; warm += w
            if soc[h] < FLOOR * kwh: out += FLOOR * kwh - soc[h]; soc[h] = FLOOR * kwh; days.add(i // 24)
    y = len(air) / 8766
    return [round(out / y), round(len(days) / y), round(warm / y), round(100 * ch / up, 1), round(100 * hh / up, 1), round(len(hotdays) / y, 1), longest]


if __name__ == "__main__":
    H, Y = Z.house(); _, own = N.loads("offgrid"); eff = Z.P["power"]["solar_efficiency"]["value"]; rows = []
    for s in H.SITES:
        f = Y[s, "full"]; sun = (eff * N.ROOF * f.flat.values / 1000).tolist(); air = f.temp_air.values.tolist(); o = [x.tolist() for x in own[s]]
        for b, bat in BATTERIES.items():
            for fr, ua in FRAMES.items():
                for w, (n, d) in COLD.items(): rows.append([s, b, fr, "cold: " + w, *run(o, sun, air, bat, ua, n, d, cold=n is not None, hot=False)])
            for over in (0, 3, 8):
                for feeds in (False, True): rows.append([s, b, "open, wind", f"heat: {over} C above the air by day, " + ("sun still carries the loads" if feeds else "all chargers stop"), *run(o, sun, air, bat, 5.5, -99., 3., over, feeds)])
    import numpy as np
    for s, v in own.items():
        for h, x in zip("AB", v):
            x = np.asarray(x) * 1000 / 51.2; print(s, h, "A drawn: mean %.0f, worst hour %.0f, worst 3 h %.0f, worst 8 h %.0f" % (x.mean(), x.max(), *(np.convolve(x, np.ones(k) / k, "valid").max() for k in (3, 8))))
    p = Path(__file__).resolve().parent / "frost_charge.csv"
    with open(p, "w", newline="", encoding="utf-8") as g: w = csv.writer(g, lineterminator="\n"); w.writerow(["city", "battery", "frame", "case", "outside_kwh_year", "outside_days_year", "warmer_kwh_year", "sun_hours_too_cold_pct", "sun_hours_too_hot_pct", "days_too_hot_year", "longest_stop_h"]); w.writerows(rows)
    print(p.read_text(encoding="utf-8"))
