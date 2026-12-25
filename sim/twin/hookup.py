# SPDX-License-Identifier: GPL-3.0-or-later
"""No garden, six roof panels: outside power a year with the big battery, with the small lead battery of the hookup version, and with none.
    python hookup.py [folder of electrical's electronics/power]   writes hookup.csv
Loads, sun and the switched third pair are electrical's (no_garden.py, size.py), hour by hour, 2023 to 2025, so the rows stand beside its table.
Lead: 1.35 kWh a day's swing on each half, at most 5 A into each string at 54 V, 80% of it comes back (ASSUMED), the roof split evenly. "lead, least" is never charged by the hookup: the least that must be bought, but hard on lead batteries, which then stay unfilled for months. "lead, filled up" is topped up from the hookup from 14 to 17 h every day.
"at the times people use it" puts cooking at 7, 12 and 18 h and hot water at 7 and 20 h, or hot water at 11 to 14 h; the others spread both evenly over the day."""
import csv
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else str(HERE.parents[1] / "electronics" / "power"))
import size as Z      # noqa: E402
import no_garden as N      # noqa: E402

BATTERY = {"big": (15.36 * .8, 99., 1., 0), "lead, least": (1.35, .27, .80, 0), "lead, filled up": (1.35, .27, .80, 1), "none": (0., 0., 1., 0)}      # usable kWh a half, kW into it, share that comes back (the big one's 2% each way is already in sun and loads), filled up by the hookup in the afternoon


def spread(kwh, hours): x = np.zeros(24); x[list(hours)] = kwh / len(hours); return x


def full_night(roof, load, cap, i):
    """Does a battery that was charged full at noon carry the house to the next noon?  Each half with its fixed pair and half of the third."""
    for h in (0, 1):
        c = cap
        for k in range(i, i + 24):
            c = min(cap, c + roof[k] * .5 - load[h][k] / .98)
            if c < 0: return False
    return cap > 0


def year(s, own, lines, battery, when):
    w = Z.house()[0].weather(s); hr = w.hour.values; n = len(w); cap, into, back, fill = BATTERY[battery]
    load = [own[0].copy(), own[1].copy()]
    if when != "evenly":
        cook, hot = lines["cooking"], lines["hot water"]
        load[1] += (spread(cook, (7, 12, 18)) - cook / 24)[hr]; load[0] += (spread(hot, (7, 20) if when == "as used" else (11, 12, 13, 14)) - hot / 24)[hr]
    roof = Z.P["power"]["solar_efficiency"]["value"] * N.ROOF * w.flat.values / 1000 * .98
    soc = [.75 * cap] * 2; pair = 0; bought = 0.; days = set(); dry = np.ones(n, bool)
    for i in range(n):
        if hr[i] in (6, 14): pair = 0 if soc[0] < soc[1] else 1 if soc[1] < soc[0] else int(load[1][i] > load[0][i])
        for h in (0, 1):
            net = roof[i] * (.5 if battery != 'big' else 2 / 3 if h == pair else 1 / 3) - load[h][i] / .98
            if net >= 0:
                took = min(net, into, (cap - soc[h]) / back); soc[h] += took * back
                if fill and 14 <= hr[i] < 17: x = min(into - took, (cap - soc[h]) / back); soc[h] += x * back; bought += x
            else:
                take = min(soc[h], -net); soc[h] -= take
                if -net - take > 1e-9: bought += -net - take; days.add(i // 24); dry[i] = False
    y = n / 8766; out = w.temp_air.values; noons = np.flatnonzero(hr == 12)[:-1]; free = [i for i in noons if dry[i:i + 24].all()]; low = np.array([out[i + 8:i + 20].min() for i in free])      # a night away: no outside power from noon to noon; its low is the coldest hour from 20 to 8 h
    return dict(use_kwh_day=round(sum(x.sum() for x in load) / n * 24, 1), outside_kwh_year=round(bought / y), days_without_outside_power=round(365 - len(days) / y), nights_starting_full=round(sum(full_night(roof, load, cap, i) for i in noons) / y), nights_away=round(len(free) / y), nights_away_low_2c=round((low >= 2).sum() / y), nights_away_low_10c=round((low >= 10).sum() / y), nights_low_2c=round(sum(out[i + 8:i + 20].min() >= 2 for i in noons) / y), nights_low_10c=round(sum(out[i + 8:i + 20].min() >= 10 for i in noons) / y))


if __name__ == "__main__":
    rows = []
    for mode in N.MODES:
        lines, own = N.loads(mode)
        for s in own:
            hot = [k for k in lines[s] if "hot" in k and "water" in k][0]; ln = dict(cooking=next(v for k, v in lines[s].items() if "cooking" in k), **{"hot water": lines[s][hot]})
            for b in BATTERY:
                for when in ("evenly", "as used", "hot water at noon"):
                    rows.append(dict(design=N.MODES[mode], city=s, battery=b, loads=when, **year(s, own[s], ln, b, when)))
        print(mode, flush=True)
    with open(HERE / "hookup.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
