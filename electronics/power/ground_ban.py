# SPDX-License-Identifier: GPL-3.0-or-later
"""HISTORY since DEC-093, solar panels on the roof only. What the rule "no ground panels on wet or dewy ground" takes away in each month, for five cities.   python electronics/power/ground_ban.py
Writes ground_ban_months.csv. A day is wet if the air reaches the limit between midnight and 11; the panels stay away all that day. The limit is ASSUMED: the weather files hold no dew and no rain."""
import csv
from pathlib import Path
import size as Z
HERE = Path(__file__).resolve().parent; LIMITS = (80, 85, 90)


def months(city):
    H, _ = Z.house(); w = H.weather(city).reset_index(drop=True); damp = w[w.hour <= 10].groupby("day").relative_humidity.max(); eff = Z.P["power"]["solar_efficiency"]["value"]; out = []
    for m in range(1, 13):
        x = w[w.month == m]; days = len(x) / 24; g = eff * 8 * Z.PV["w"] / 1000 * x.tilt50 / 1000; r = eff * Z.P["power"]["solar_roof"]["value"] * x.flat.sum() / 1000 / days; peak = x.day.map(damp); keep = {l: float(g[(peak < l).values].sum() / g.sum()) for l in LIMITS}
        out.append(dict(city=city, month=m, wet_days_pct_85=round(100 * (x.groupby("day").day.first().map(damp) >= 85).mean()), ground_lost_pct_80=round(100 * (1 - keep[80])), ground_lost_pct_85=round(100 * (1 - keep[85])), ground_lost_pct_90=round(100 * (1 - keep[90])),
            roof_kwh_day=round(r, 2), ground_kwh_day_every_day=round(g.sum() / days, 2), ground_kwh_day_dry_only_85=round(g.sum() / days * keep[85], 2)))
    return out


if __name__ == "__main__":
    rows = [r for c in Z.house()[0].SITES for r in months(c)]
    with open(HERE / "ground_ban_months.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print("ground_ban_months.csv written,", len(rows), "rows")
