# SPDX-License-Identifier: GPL-3.0-or-later
"""Adds up the ten days of every month in fixes.csv to a year: power from outside, days alone, cold and hot hours, light for the plants. Writes year.csv.    python sim/twin/tables.py"""
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; DAYS = dict(zip(range(1, 13), (31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)))


def year(problem):
    r = pd.read_csv(HERE / "fixes.csv", low_memory=False); r = r[r.problem == problem].copy(); r[["city", "month", "garden", "power"]] = r.case.str.split(", ", n=3, expand=True); r["n"] = r.month.astype(int).map(DAYS); w = r.n / 10; k = lambda c, by: r[c] * by
    out = pd.DataFrame(dict(set=problem, city=r.city, garden=r.garden, power=r.power, days_no_post=k("days_without_post", w), outside_kwh=(r.shore_kwh_day - r.battery_gain_kwh / 10) * r.n, hours_plugged=k("plugged_h", w), days_half_flat=k("flat_days", w), h_over_28=k("over_28_h", w), h_under_18=k("under_18_h", w), h_under_16=k("under_16_h", w), diesel_l=k("diesel_l", w), cold_showers=k("cold_showers", w), meals_missed=k("meals_missed", w),
        use_kwh_day=k("load_kwh_day", r.n / 365.25), sun_kwh_day=k("sun_used_kwh_day", r.n / 365.25), lamps_kwh_day=k("lamps_kwh_day", r.n / 365.25), light_pct=k("plant_light_pct", r.n / 365.25), humidity_ok_pct=k("rh_ok_pct", r.n / 365.25)))
    return out.groupby(["set", "garden", "power", "city"], sort=False).sum(min_count=1).reset_index()


if __name__ == "__main__":
    have = set(pd.read_csv(HERE / "fixes.csv", usecols=["problem"]).problem); d = pd.concat([year(p) for p in ("year",) if p in have]); d.round(1).to_csv(HERE / "year.csv", index=False, lineterminator="\n"); pd.set_option("display.width", 260, "display.max_columns", 30, "display.max_rows", 300, "display.max_colwidth", 60); print(d.round(0).to_string(index=False))
