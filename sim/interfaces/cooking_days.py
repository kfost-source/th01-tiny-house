# SPDX-License-Identifier: GPL-3.0-or-later
"""Days a year with an evening (18:00 to 20:00) colder than a limit: when nobody wants the kitchen window open, so hood and hob stay off. CALCULATED from data/weather (2023 to 2025).
  python3 sim/interfaces/cooking_days.py"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
ZONES = {"Minneapolis": "America/Chicago", "Denver": "America/Denver", "Atlanta": "America/New_York", "Seattle": "America/Los_Angeles", "Phoenix": "America/Phoenix"}
LIMITS = (0, -10, -15, -20, -25)


def days(city):
    t = pd.read_csv(ROOT / f"data/weather/{city}.csv.gz", index_col=0).temp_air
    t.index = pd.to_datetime(t.index, utc=True).tz_convert(ZONES[city]); t = t[t.index.hour.isin((18, 19))]
    low = t.groupby(t.index.date).min(); return [round((low < k).sum() / 3, 1) for k in LIMITS]


if __name__ == "__main__":
    print("colder than, C:", *LIMITS)
    for c in ZONES: print(c, *days(c))
