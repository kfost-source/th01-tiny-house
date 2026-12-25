# SPDX-License-Identifier: GPL-3.0-or-later
"""Off-grid days with 8, 6, 4 or 2 ground boards, from the hourly output that the ground panel study worked out.
    python boards.py <ground_output.csv.gz> [folder of electrical's electronics/power]   writes boards.csv
Watts of one board on the 120 V side, losses inside; 0.93 of it reaches the battery, half on each half. No snow, no wind. 27 kWh, water hot all day in the saving mode too."""
import csv
import sys
from pathlib import Path
import numpy as np
import pandas as pd
file = sys.argv.pop(1)
import offgrid as O      # noqa: E402

if __name__ == "__main__":
    ground = pd.read_csv(file); (_, hn, _), (_, hs, _) = (O.loads(*O.house(k), k, None, {"hot water": 1.6} if k else None) for k in (False, True)); rows = []
    for s in hn:
        w = O.Z.house()[0].weather(s); hr = w.hour.values; days = w.day.values; day = ((days - days.min()) / np.timedelta64(1, "D")).astype(int); roof = O.Z.P["power"]["solar_efficiency"]["value"] * .98 / 1000 * O.ROOF * w.flat.values; one = ground[f"{s}_sold_30"].values / 1000 * .93; assert len(one) == len(w)
        for n, case, on, sun, k in [(n, "every day", 1., 1., {}) for n in (8, 6, 4, 2, 0)] + [(4, "off under 0 C", w.temp_air.values >= 0, 1., {}), (4, "older: 10% less sun, battery at 80%", 1., .9, dict(full=.8 * O.FULL))]:
            o, _, bed, out = O.year(roof * sun, n * one * on * sun, hr, day, hn[s], hs[s], **k); rows.append(dict(boards=n, case=case, city=s, **o, **O.nights(w, bed, out, aged="older" in case)))
    with open(O.HERE / "boards.csv", "w", newline="", encoding="utf-8") as f: q = csv.DictWriter(f, rows[0], lineterminator="\n"); q.writeheader(); q.writerows(rows)
