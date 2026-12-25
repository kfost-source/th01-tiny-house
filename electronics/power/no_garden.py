# SPDX-License-Identifier: GPL-3.0-or-later
"""What the house uses in a day with no garden at all, line by line, and whether six roof panels carry it.   python electronics/power/no_garden.py   writes no_garden.csv, no_garden_year.csv, no_garden_months.csv
No lamps, no plants, no garden pumps; the garden room stays part of the house. Heating, cooling, drying and frost from the house model, everything else from the table `daily` in system.yaml, for today's design, with the savings, and the off-grid mode on two wall units."""
import csv
from pathlib import Path
import size as Z
HERE = Path(__file__).resolve().parent; ROOF = 6 * Z.PV["w"] / 1000; MODES = {"now": "today's design", "saving": "with the savings", "offgrid": "off-grid mode"}; WALL = 2 * 14.3 / Z.B["pack_kwh"]      # two 14.3 kWh wall units instead of six packs, counted in packs
CLIMATE = {"heating": ("heat_w", "120 V", 1), "cooling": ("cool_w", "120 V", .5), "drying the air": ("dry_w", "120 V", 0), "frost warmers": ("frost_w", "48 V", .5), "coil fans": ("fan_w", "24 V", .5)}      # column of the house model, bus, share on half A


def loads(mode="now"):
    """Per city: kWh a day from the battery, line by line, and the hourly kW on each half."""
    H, _ = Z.house(); H.PLAN["none"] = [0.0 * x for x in H.PLAN["full"]]; d = Z.daily(mode); flat = {h: sum(x[h] for x in d.values()) / 24 for h in "AB"}; lines, hourly = {}, {}
    for s in H.SITES:
        r = H.simulate(s, plan="none", opt="G as F plus an exhaust damper", base_w=1000 / 24 * sum(x["room"] for x in d.values())); kw = {n: r[c].values / 1000 / Z.EFF[b] for n, (c, b, a) in CLIMATE.items()}
        lines[s] = {n: x["A"] + x["B"] for n, x in d.items()} | {n: float(x.mean() * 24) for n, x in kw.items()}
        hourly[s] = tuple(flat[h] + sum(kw[n] * (a if h == "A" else 1 - a) for n, (c, b, a) in CLIMATE.items()) for h in "AB")
    return lines, hourly


def table(name, head, rows):
    with open(HERE / name, "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
    print((HERE / name).read_text(encoding="utf-8"), flush=True)


if __name__ == "__main__":
    L = {m: loads(m) for m in MODES}; S = list(L["now"][0]); names = sorted(L["now"][0][S[0]], key=lambda n: -sum(L["now"][0][s][n] for s in S))
    table("no_garden.csv", ["design", "kwh_per_day_from_battery", *S], [[MODES[m], n, *(round(L[m][0][s][n], 2) for s in S)] for m in MODES for n in names] + [[MODES[m], "TOTAL", *(round(sum(L[m][0][s].values()), 1) for s in S)] for m in MODES])
    runs = {(m, k): Z.energy(WALL if m == "offgrid" else 6, 0, roof_size=ROOF, own=L[m][1], swing=k == "third pair to the emptier half") for m in MODES for k in ("even split", "third pair to the emptier half")}
    table("no_garden_year.csv", ["design", "roof", "city", "roof_kwh_day", "load_kwh_day", "outside_kwh_year", "outside_days_year", "thrown_away_kwh_day"], [[MODES[m], k, s, round(v["solar_kwh_day"], 1), round(v["load_kwh_day"], 1), round(v["outside_kwh_year"]), round(v["outside_days_year"]), round(v["spill_kwh_day"], 1)] for (m, k), e in runs.items() for s, v in e.items()])
    table("no_garden_months.csv", ["design", "city", "what", *range(1, 13)], [[MODES[m], s, w, *(round(x, d) for x in v[c])] for m in MODES for s, v in runs[m, "third pair to the emptier half"].items() for w, c, d in (("roof kWh a day", "sun_by_month", 1), ("use kWh a day", "load_by_month", 1), ("outside kWh a month", "outside_by_month", 0))])
