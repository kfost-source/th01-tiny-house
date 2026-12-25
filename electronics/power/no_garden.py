# SPDX-License-Identifier: GPL-3.0-or-later
"""What the house uses in a day with no garden at all, line by line, and whether six roof panels carry it.   python electronics/power/no_garden.py   writes no_garden.csv and no_garden_year.csv
No lamps, no plants, no garden pumps; the garden room stays part of the house. Base loads are those of the winter mode in th01.yaml, ASSUMED."""
import csv
from pathlib import Path
import size as Z
HERE = Path(__file__).resolve().parent; ROOF = 6 * Z.PV["w"] / 1000


def loads():
    H, Y = Z.house(); H.PLAN["none"] = [0.0 * x for x in H.PLAN["full"]]; w = Z.P["energy_winter"]; lf = Z.P["energy_common"]["loss_fraction"]["value"]; hot = w["hot_water"]["value"]; base = 1000 / 24 * (sum(w[k]["value"] for k in ("automation", "cooking", "room_devices", "fans", "fridge")) + Z.HOUSE_HOT); out = {}
    for s in H.SITES:
        r = H.simulate(s, plan="none", opt="G as F plus an exhaust damper", base_w=base); kwh = lambda c: float(r[c].mean() * 24 / 1000)
        x = {"Hot water": hot, "Automation": w["automation"]["value"], "Cooking": w["cooking"]["value"], "Room devices": w["room_devices"]["value"], "Fans": w["fans"]["value"] + kwh("fan_w"), "Refrigerator": w["fridge"]["value"], "Heating": kwh("heat_w"), "Cooling": kwh("cool_w"), "Drying the air": kwh("dry_w"), "Frost warmers": kwh("frost_w")}
        total = float(r.total_w.mean() * 24 / 1000) + Z.HOT * (1 + lf); x["Losses in inverters and chargers"] = total - sum(x.values()); x["TOTAL"] = total; out[s] = (r, x)
    return out


if __name__ == "__main__":
    L = loads(); H, Y = Z.house(); names = sorted((k for k in next(iter(L.values()))[1] if k != "TOTAL"), key=lambda k: -sum(L[s][1][k] for s in L)) + ["TOTAL"]
    with open(HERE / "no_garden.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(["kwh_per_day_year_average", *L]); w.writerows([n, *(round(L[s][1][n], 2) for s in L)] for n in names)
    for s, (r, x) in L.items(): Y.update({(s, k): r for k in ("winter", "rest", "half", "full")})
    e = Z.energy(6, 0, roof_size=ROOF, only="winter")
    with open(HERE / "no_garden_year.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["city", "roof_kwh_day", "load_kwh_day", "outside_kwh_year", "outside_days_year"]); w.writerows([s, round(v["solar_kwh_day"], 1), round(v["load_kwh_day"], 1), round(v["outside_kwh_year"]), round(v["outside_days_year"])] for s, v in e.items())
    print(open(HERE / "no_garden.csv").read(), open(HERE / "no_garden_year.csv").read())
