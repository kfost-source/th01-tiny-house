# SPDX-License-Identifier: GPL-3.0-or-later
"""What each extra 0.1 kWh a day costs a year off the grid, per city: normal days, hookup days, nights by the rule in force and by the draft rule.
    python small_loads.py [folder electronics/power, as offgrid.py]   writes small_loads.csv
The plan of offgrid_table.py, new. The load runs evenly all day, half on each battery half, in both modes, and its warmth is not counted. Adding up holds to about 1.5 kWh a day."""
import numpy as np, pandas as pd
import offgrid as O
Z, STEPS = O.Z, [0., .25, .5, .75, 1., 1.25, 1.5]

if __name__ == "__main__":
    hn = O.loads(*O.house(False), False, None)[1]; hs = O.loads(*O.house(True), True, None, {"hot water": 1.6})[1]; rows = []
    for s in hn:
        w = Z.house()[0].weather(s); days = w.day.values; day = ((days - days.min()) / np.timedelta64(1, "D")).astype(int); roof = Z.P["power"]["solar_efficiency"]["value"] * .98 / 1000 * O.ROOF * w.flat.values
        for kwh in (28.6, 23.6):
            for x in STEPS: more = x / 24 / 2 / .98; o, _, bed, out = O.year(roof, 0. * roof, w.hour.values, day, hn[s] + more, hs[s] + more, full=kwh / 2); rows.append(dict(battery_kwh=kwh, city=s, extra_kwh_day=x, **{k: o[k] for k in ("normal_days", "saving_days", "hookup_days")}, **{k: O.nights(w, bed, out)[k] for k in ("nights_at_10_or_warmer", "nights_off_grid")}))
    r = pd.DataFrame(rows); r.to_csv(O.HERE / "small_loads.csv", index=False, lineterminator="\n"); K = ["normal_days", "hookup_days", "nights_at_10_or_warmer", "nights_off_grid"]
    for (kwh, s), g in r.groupby(["battery_kwh", "city"], sort=False): b = [np.polyfit(g.extra_kwh_day, g[k], 1)[0] / 10 for k in K]; e = [(g[k] - g[k].iloc[0] - 10 * q * g.extra_kwh_day).abs().max() for k, q in zip(K, b)]; print(kwh, s, "per 0.1 kWh a day:", *(f"{k} {q:+.1f} (off by {z:.0f} at most)" for k, q, z in zip(K, b, e)))
    print(r.pivot_table(index=["battery_kwh", "extra_kwh_day"], columns="city", values=K, sort=False).to_string())
