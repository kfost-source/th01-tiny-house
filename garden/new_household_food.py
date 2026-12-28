# SPDX-License-Identifier: GPL-3.0-or-later
"""Food of floor plan 5 on the renewed household list (electronics/household/list.csv), and what the electricity for it comes to.   python garden/new_household_food.py   (about 15 minutes, one process; needs garden/still_true_climate.csv)
Out: the older house's lump of 7.3 kWh a day (5.7 in winter mode), its extra 0.8 for hot water, its 0.2 less for mushrooms that are left out, the 94 W of still_true.py. In, once: the list with the garden's pumps, dosing machine and fan.
  hookup          list "on a post"                              up to 4 kWh, none   list "normal"             a month in winter mode: pumps and dosing machine at a quarter, people live normally
The model adds its own 9% loss, so the list goes in at the machines. Lamps, drying, heating, cooling and frost stay the model's. Drying without its duct, 3% less sun and lamps at 2.7 umol/J as in still_true.py, "all four".
"inside": the crop program plans with sun less household and drying, and 12, 4 or 0 kWh a day set aside; the hourly books then let the post fill every gap, so outside power comes out higher than that. "on top": the crop program plans with the old household's kWh and without the drying (but with the new warmth, sun and lamps), and the post carries what household and drying take more.
Rows: the list; the same with relays at 37 W less; the same with today's warm trays and tank mats in place of the older house's battery and tank heaters. CALCULATED from ASSUMED yields and loads, climate SIMULATED."""
from pathlib import Path
import numpy as np, pandas as pd, yaml
import plan5_food as P
HERE = Path(__file__).parent; ROOT = HERE.parent; H, C = P.H, P.W.C
L = pd.read_csv(ROOT / "electronics/household/list.csv"); FROST = yaml.safe_load((ROOT / "electronics/household/loads.yaml").read_text(encoding="utf-8"))["frost"]; RELAY = 37 * .024
ADDED = P.W.HOT - P.W.HOT_H - .2      # kWh a day that shore_power_food.py, dark_spells.py and spare_weight_days.py still add to the household themselves, in the crop program and in the hourly books: hot water, less mushrooms
OLD = {k: x["value"] for k, x in C.P["energy_full"].items()}; LUMP = [k for k in OLD if k not in H.CLIMATE_LINES]


def day(power, rest, relays=0.0):
    """kWh a day at the machines, and W of it that warm the rooms."""
    k = "hookup_kwh" if power == P.A else "normal_kwh"; x = L[k].where(~(L.garden & rest), L.saving_kwh); return x.sum() - relays, (x * L.warm).sum() / .024


def trays(t, a=None): return sum(np.where(np.asarray(t) < x["only_under_c"], np.clip(x["w_per_k"] * (x["holds_c"] - np.asarray(t)), 0, x["most_w"]), 0.0) for x in FROST.values())


def main():
    read, light, sim, frost = pd.read_csv, P.light, H.simulate, H.frost_w; now = {}; seen = set()
    def table(f, *a, **k): return pd.concat([read(f, *a, **k), read(HERE / "still_true_climate.csv")]) if Path(f).name == "new_drying_climate.csv" else read(f, *a, **k)
    def house(*q, winter_base=False, a=H.A, **k):
        x, warm = day(now["power"], winter_base, now["relays"]); w = (x - ADDED) / .024; r = sim(*q, a=a | dict(base_heat_share=warm / w), base_w=w, **k); seen.add((now["power"], winter_base, round(float(r.base_w.iloc[0]) * .024 + ADDED, 3))); return r
    P.pd.read_csv, P.light, H.simulate, P.W.LAMPS["expected"] = table, lambda n, s: tuple(.97 * x for x in light(n, s)), house, 2.7
    rows = []
    for name, t in {"new list": {}, "relays 37 W less": dict(relays=RELAY), "warm trays and tank mats": dict(trays=True)}.items():
        H.frost_w = trays if t.get("trays") else frost
        for reading, g in (("inside", P.DUO), ("on top", P.DUO | P.TOP)):
            P.CASES["now"] = g | dict(way="final")
            for power in (P.A, P.B) + ((P.C_,) if reading == "inside" else ()):
                now.update(power=power, relays=t.get("relays", 0.0)); x = day(power, False, now["relays"])[0]
                for k in LUMP: C.P["energy_full"][k]["value"] = OLD[k] if reading == "on top" else (x - ADDED) / len(LUMP)      # the crop program's household
                for site in P.D.SITES: r = P.one(("now", power, site)); rows.append(dict(change=name, reading=reading, outside_power=power, site=site, household_kwh=round(x, 2), **{k: round(float(r[k]), 1) for k in ("grams", "outside_kwh_year", "outside_kwh_day_worst", "lamps_kwh", "full_garden_months", "in_band") if k in r}))
                print(name, reading, power, flush=True)
    print("household in the hourly books, kWh a day at the machines (power, winter mode, sum):", *sorted(seen), sep="\n  ")
    T = pd.DataFrame(rows); T.to_csv(HERE / "new_household_food.csv", index=False, lineterminator="\n")
    for c in ("grams", "outside_kwh_year", "outside_kwh_day_worst", "lamps_kwh", "full_garden_months", "in_band"): p = T.pivot_table(index=["outside_power", "reading", "change"], columns="site", values=c, sort=False); p["mean"] = p.mean(axis=1); print(c); print(p.round(1).to_string())


if __name__ == "__main__": main()
