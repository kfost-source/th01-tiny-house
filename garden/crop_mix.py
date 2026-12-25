# SPDX-License-Identifier: GPL-3.0-or-later
"""The crops behind the plan, per city and month, for the garden calendar.   python garden/crop_mix.py   (about 1 minute)
Plan of DEC-021 with the lamps of the parts list (2.9 umol/J on 48 V), screens outside, damper in use; with two batches of mushrooms and without any. Writes spare_weight_mix.csv.
CALCULATED from ASSUMED yields (crops.csv). g_low and g_high keep the same areas and light and change only the yield. runs: False = too dark for the full garden, winter mode instead."""
from concurrent.futures import ProcessPoolExecutor
import json
import pandas as pd
import outside_screens as O  # noqa: F401
import spare_weight_days as D
from harvest_target import PLAN
from spare_weight import C, LAMPS

LAMP = "2.9 umol/J"; LAMPS[LAMP] = 2.9
CASES = {"plan": D.case(LAMP, **PLAN), "plan, no mushrooms": D.case(LAMP, **(PLAN | dict(mush=-1)))}                    # mush counts the batches beyond the first
WINTER = {"lettuce": (1.0, 14.0), "pea_shoot": (.25, 2.5), "radish_microgreen": (.25, 2.5)}                             # winter mode of the brief: half the shelves with leaves, half a square metre of microgreens


def main():
    with ProcessPoolExecutor(3) as ex: R = [r for x in ex.map(D.one, [(n, c, s, "damper in use") for n, c in CASES.items() for s in D.SITES]) for r in x]
    y = pd.read_csv(D.HERE / "crops.csv").set_index("crop")[["yield_low", "yield_exp", "yield_high"]]; rows = []
    for r in R:
        cap = r["mushrooms_g"]; k = (r["grams"] - cap) / (r["grams_month_average"] - cap); base = dict(case=r["case"], site=r["site"], month=r["month"], runs=r["runs"])
        mix = {c: (a, m, g) for c, (a, g, m) in json.loads(r["mix"]).items()} if r["runs"] else {c: (a, m, m * y.yield_exp[c] * .9) for c, (a, m) in WINTER.items()}
        q = (r["grams"] - cap) / (sum(g for *_, g in mix.values()) * k) * k                                              # the harvest after dark days, shared among the crops
        for c, (a, m, g) in mix.items(): rows.append(base | dict(crop=c, m2=a, mol=m, g_low=g * q * y.yield_low[c] / y.yield_exp[c], g_exp=g * q, g_high=g * q * y.yield_high[c] / y.yield_exp[c]))
        if cap: rows.append(base | dict(crop="oyster_mushroom", m2=0.0, mol=0.0, g_low=cap * 80 / 110, g_exp=cap, g_high=cap * 160 / 110))
    T = pd.DataFrame(rows).round(2); T.to_csv(D.HERE / "spare_weight_mix.csv", index=False, lineterminator="\n")
    print(T.groupby(["case", "site", "month"]).g_exp.sum().groupby("case").mean().round(1)); print(T[T.runs].groupby(["case", "crop"])[["m2", "g_exp"]].sum().div(T[T.runs].groupby("case").apply(lambda x: x[["site", "month"]].drop_duplicates().shape[0]), axis=0, level="case").round(2).to_string())


if __name__ == "__main__": main()
