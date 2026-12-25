# SPDX-License-Identifier: GPL-3.0-or-later
"""Nights a year whose lowest hour is under a limit: when nobody may sleep on battery. Three weather years, night 20:00 to 08:00 by the sun's zone. CALCULATED from data/weather.
  python sim/battery-box/cold_nights.py"""
from pathlib import Path
import pandas as pd

ZONE = {"Denver": -7, "Minneapolis": -6, "Seattle": -8, "Phoenix": -7, "Atlanta": -5}      # hours from UTC, standard time


def nights(city, limit):
    d = pd.read_csv(Path(__file__).parents[2] / f"data/weather/{city}.csv.gz", index_col=0, parse_dates=True).temp_air
    d.index = d.index + pd.Timedelta(hours=ZONE[city] + 4)             # 20:00 becomes midnight, so one night is one date
    night = d[d.index.hour < 12]; low = night.groupby(night.index.date).min()
    return round((low < limit).mean() * 365)


if __name__ == "__main__":
    for c in ZONE: print(c, {t: nights(c, t) for t in (0, 2, 10)})
