# SPDX-License-Identifier: GPL-3.0-or-later
"""How many nights (20 to 9 h) stay under the wind limits for sleeping in the house, five cities.   python night_gusts.py <folder with City.epw>   writes night_gusts.csv
Limits (anchors study, provisional, 2026-12-25), forecast gust in m/s, wet or unknown ground / dry until morning: without straps 3 / 6, with six straps 11 / 13. The alarm sounds at a real 8 without straps, 15 with.
Wind: typical-year airport files (TMY3), one reading an hour at about 10 m, no gusts and NO FORECAST. Gust = strongest hourly reading of the night times a factor: 1.5 (ASSUMED, as the panel study) or 1.86 (strongest gust of an hour against its mean, source in sim/night-wind of the anchor study). A sheltered place has less wind than an airport.
The forecast is made up: real gust plus a random error with a standard deviation of 3.5 or 5 m/s, no lower than 0 (ASSUMED). Dry: no rain, dew or snow left on the ground in any hour of the night, by ground.py from the same file. Thunderstorms, soft and icy ground are not taken out."""
import csv
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import ground
rng = np.random.default_rng(1); DRAWS = 400; rows = []
for city in ("Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"):
    r = np.array([[float(x[i]) for i in (1, 3, 6, 8, 9, 13, 21)] for x in csv.reader(open(Path(sys.argv[1]) / f"{city}.epw", encoding="latin-1")) if x[0].isdigit() and len(x) > 25]); assert len(r) == 8760 and r[:, 6].max() < 60
    d = pd.DataFrame(dict(month=r[:, 0].astype(int), hour=r[:, 1].astype(int) - 1, temp_air=r[:, 2], relative_humidity=r[:, 3], pressure=r[:, 4], ghi=r[:, 5])); damp = ground.wet(d, rain_rh=ground.FIT[city])[0]; night = lambda x: np.array([np.concatenate([x, x[:24]])[k * 24 + 20:k * 24 + 33].max() for k in range(365)])
    top, wet = night(r[:, 6]), night(damp.astype(float)) > 0
    for factor in (1.5, 1.86):
        gust = top * factor; o = dict(city=city, gust_factor=factor, dry_nights=int((~wet).sum()), **{f"real_under_{g}_pct": round(100 * (gust < g).mean()) for g in (3, 6, 7, 8, 11, 13, 15, 18)})
        for error in (3.5, 5.0):
            said = np.maximum(0, gust + rng.normal(0, error, (DRAWS, 365)))
            for name, low, high, alarm in (("no_straps", 3, 6, 8), ("six_straps", 11, 13, 15)): ok = said < np.where(wet, low, high); o |= {f"{name}_nights_error_{error}": round(ok.sum(axis=1).mean()), f"{name}_alarm_nights_error_{error}": round((ok & (gust >= alarm)).sum(axis=1).mean(), 1)}
        exact = lambda low, high: int((gust < np.where(wet, low, high)).sum()); rows.append(o | dict(no_straps_nights_perfect=exact(3, 6), six_straps_nights_perfect=exact(11, 13), six_straps_real_18=round((((np.maximum(0, gust + rng.normal(0, 3.5, (DRAWS, 365)))) < np.where(wet, 11, 13)) & (gust >= 18)).sum(axis=1).mean(), 1)))
with open(Path(__file__).with_name("night_gusts.csv"), "w", newline="", encoding="utf-8") as f: o = csv.DictWriter(f, rows[0], lineterminator="\n"); o.writeheader(); o.writerows(rows)
print(pd.DataFrame(rows).set_index(["city", "gust_factor"]).T.to_string())
