# SPDX-License-Identifier: GPL-3.0-or-later
"""Share of nights (20 to 8 h) whose strongest gust stays under 7, 11, 15, 18 m/s, five cities.   python night_gusts.py folder_with_epw   writes night_gusts.csv
Wind: typical-year airport files (TMY3), one reading an hour at about 10 m, no gusts. Gust = strongest hourly reading of the night times a factor: 1.5 (ASSUMED, as the panel study), 1.86 (strongest gust of an hour against its mean, source in sim/night-wind of the anchor study)."""
import csv
import sys
from pathlib import Path
rows = []
for city in ("Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"):
    r = [x for x in csv.reader(open(Path(sys.argv[1]) / f"{city}.epw", encoding="latin-1")) if x[0].isdigit() and len(x) > 25]
    w = [float(x[21]) for x in r]; assert len(w) == 8760 and max(w) < 60
    top = [max((w + w[:24])[d * 24 + 20:d * 24 + 32]) for d in range(365)]; cold = [d for d in range(365) if (d < 59 or d >= 334)]
    for factor in (1.5, 1.86):
        for when, days in (("year", range(365)), ("December to February", cold)): rows.append(dict(city=city, gust_factor=factor, nights=when, **{f"under_{g}_pct": round(100 * sum(top[d] * factor < g for d in days) / len(days)) for g in (7, 11, 15, 18)}))
with open(Path(__file__).with_name("night_gusts.csv"), "w", newline="", encoding="utf-8") as f: o = csv.DictWriter(f, rows[0], lineterminator="\n"); o.writeheader(); o.writerows(rows)
