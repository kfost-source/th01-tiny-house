# SPDX-License-Identifier: GPL-3.0-or-later
"""The house with six roof panels and more panels in five ways, five cities.   python electronics/power/roof_only.py   writes roof_only.csv and wall_winter.csv
"plan" keeps the garden at its full plan all year and buys the missing power. "no garden" takes the loads of no_garden.py.
Swing-out panels: level, 4 x 430 W. How much the wind takes away is one share per city from the hinged-panel study's yearly totals, spread evenly over all hours; workdays: also in from 8 to 17, Monday to Friday.
Wall: 1.5 kW glued upright on the south side, unshaded."""
import csv
from pathlib import Path
import numpy as np
import size as Z, no_garden as N
HERE = Path(__file__).resolve().parent; ROOF = 6 * Z.PV["w"] / 1000; WALL = 1.5
OUT = {"Denver": .862, "Minneapolis": .690, "Seattle": .896, "Phoenix": .957, "Atlanta": .846}      # share of the swing-out panels' sun left after the wind rule, from gate2/loose-panels, hinged.md


def wx(s): return Z.house()[0].weather(s)
def swing(s, work=False):
    w = wx(s); home = ~((w.day.dt.weekday < 5) & (w.hour >= 8) & (w.hour < 17)).values if work else 1.; return 4 * Z.PV["w"] / 1000 * w.flat.values / 1000 * OUT[s] * home
def wall(s): return WALL * wx(s).south.values / 1000


CASES = {"six on the roof": (0, None), "plus four swing-out, in for wind": (0, swing), "plus four swing-out, in for wind and workdays": (0, lambda s: swing(s, True)), "plus 1.5 kW on the wall": (0, wall), "plus four swing-out and the wall": (0, lambda s: swing(s) + wall(s)), "plus four loose, tilted 50, every day": (4, None), "plus eight loose, tilted 50, every day": (8, None)}
if __name__ == "__main__":
    rows = []; H, Y = Z.house(); keep = dict(Y); bare = {(s, k): r for s, (r, _) in N.loads().items() for k in ("winter", "rest", "half", "full")}
    for name, (g, sun) in CASES.items():
        a = Z.energy(6, g, roof_size=ROOF, more_sun=sun); b = Z.energy(6, g, roof_size=ROOF, more_sun=sun, keep=True); Y.update(bare); c = Z.energy(6, g, roof_size=ROOF, more_sun=sun, only="winter"); Y.update(keep)
        rows += [dict(case=name, city=s, solar_kwh_day=round(a[s]["solar_kwh_day"], 1), crop_light_pct=round(a[s]["light_pct"]), outside_kwh_year=round(a[s]["outside_kwh_year"]), outside_days_year=round(a[s]["outside_days_year"]), plan_outside_kwh_year=round(b[s]["outside_kwh_year"]), plan_outside_days_year=round(b[s]["outside_days_year"]), no_garden_outside_kwh_year=round(c[s]["outside_kwh_year"]), no_garden_outside_days_year=round(c[s]["outside_days_year"])) for s in a]; print(name, flush=True)
    with open(HERE / "roof_only.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
    eff = Z.P["power"]["solar_efficiency"]["value"]
    with open(HERE / "wall_winter.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["city", "wall_dec_kwh_day", "wall_jan_kwh_day", "wall_jun_kwh_day", "wall_year_kwh_day", "roof_dec_kwh_day", "roof_jan_kwh_day"])
        for s in OUT: x = wx(s); row = [s] + [round(24 * eff * WALL * x.south[x.month == k].mean() / 1000, 1) for k in (12, 1, 6)] + [round(24 * eff * WALL * x.south.mean() / 1000, 1)] + [round(24 * eff * ROOF * x.flat[x.month == k].mean() / 1000, 1) for k in (12, 1)]; w.writerow(row)
