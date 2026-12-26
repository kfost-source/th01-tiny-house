# SPDX-License-Identifier: GPL-3.0-or-later
"""What plants that die in long dark spells take off the food without extra power.   python garden/dark_spells.py   (a few minutes)
shore_power_food.py lets food follow the light day by day. Here a bed dies after more than four dark days in a row and starts again from seed: shoots feed after 10 lit days, everything else after 49 (the digital twin's rule, ASSUMED; kind to tomato and roots, which need longer).
A dark day is one on which a bed's lamps get less than half of what they ask ("lamps"), or on which lamp and sun together give less than half of the plan ("all light"), which is kinder to plants at the windows.
With "up to N kWh a day" lamps never stop, so nothing can die that way; main() checks it. Same months, same choice of garden as in shore_power_food.py. After 15% loss of leaves. CALCULATED."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import numpy as np, pandas as pd
import shore_power_food as F
import solar_places as S
import spare_weight as W
import spare_weight_days as D
from harvest_target import PLAN

PLACES = F.PLACES | {"14 panels, safer ground kind": 8 * 2.3 / 3.3}      # sixteen 24 V panels on the same eight boards bring 2.3 kW to the battery in full sun instead of 3.3 (reports/gate-2/ground-panel-safety.md, a proposal)
DEAD, WAIT = 4, dict(shoots=10, rest=49); LEAF, SKY = 2.28, 2.0      # m2 of leaves and shoots, m2 of skylight glass


def fed(dark, wait):
    """True on days on which a bed gives food. It stands ready on the first day."""
    grown, run, out = wait, 0, []
    for d in dark:
        run = run + 1 if d else 0
        if run > DEAD: grown = 0
        elif not d: grown += 1
        out.append(grown >= wait)
    return np.array(out)


def one(a):
    place, shore, site = a; seen = []; kwh = F.SHORE[shore]; S.dark = 1 - SKY / S.H.SKY_M2; S.H.crop_sun, S.H.forcing = S.crop_sun, S.forcing; m2 = W.C.BASE["area"] | dict(shelves=LEAF - F.MICRO, root_trays=F.ROOTS)
    def books(r, winter, *b, **k): z = F.dispatch(r, np.full(len(r), kwh > 0), *b, battery_first=True, **k); seen.append(r.assign(lost=z[0])); return z
    D.dispatch = books; p = PLAN | dict(mush=-1, lamp="expected", roof=S.SIX_ROOF); extra = 0.2 - (W.HOT - W.HOT_C) + kwh
    c = D.case(**p, panels=PLACES[place], area=m2, labor=F.CARE, energy_extra=extra, **F.MORE); part = D.case(**p, panels=PLACES[place], guard=False, area=m2, labor=F.CARE, energy_extra=extra, **(F.MORE | dict(min_crops=5, groups=[])))
    runs = {}
    for n, x, skip in (("full", c, ()), ("winter", c, range(1, 13)), ("part", part, ())): runs[n] = S.months((a, x, site, "damper in use"), skip), seen[-1]
    days = {n: q.assign(got=q.mol - q.lost * S.H.MOLKWH).groupby("day").agg(month=("month", "first"), lamp=("lamp", "sum"), lost=("lost", "sum"), mol=("mol", "sum"), got=("got", "sum")) for n, (_, q) in runs.items()}; rows = {}
    for i in range(12):
        f, w, t = (runs[n][0][i] for n in ("full", "winter", "part")); n = "full" if f["runs"] and f["grams"] >= w["grams"] else "winter" if w["grams"] >= t["grams"] else "part"; r = runs[n][0][i]; mix = json.loads(r["mix"]) if r["mix"] else {}
        g = {k: x[1] for k, x in mix.items()}; all_ = sum(g.values()); shoots = sum(v for k, v in g.items() if W.C.C.group[k] == "microgreens") / all_ if g else SHOOTS; food = r["grams"] - r["mushrooms_g"]; leafy = F.leaf_share(r)
        d = days[n][days[n].month == r["month"]].copy(); d["shoots"] = food * shoots * (1 - F.LEAF_LOSS); d["rest"] = food * (1 - shoots) * (1 - F.LEAF_LOSS * ((leafy - shoots) / (1 - shoots) if shoots < 1 else 0)); d["part"] = d.got / max(d.got.mean(), 1e-9); rows[r["month"]] = d
    d = pd.concat(rows.values()).sort_index(); assert d.index.is_unique
    out = dict(place=place, outside_power=shore, site=site, as_before=((d.shoots + d.rest) * d.part).mean())
    for k, dark in (("lamps", d.lost * 1000 > .5 * d.lamp), ("all_light", d.got < .5 * d.mol)): out[f"dead_after_dark_{k}"] = ((d.shoots * fed(dark, WAIT["shoots"]) + d.rest * fed(dark, WAIT["rest"])) * d.part).mean(); out[f"dark_days_a_year_{k}"] = dark.mean() * 365
    x = (d.shoots + d.rest) * d.part; out["months_with_10_g_or_more_before_deaths"] = int((x.groupby(d.month).mean() >= 10).sum()); out["g_aug_to_jan_before_deaths"] = x[d.month.isin([8, 9, 10, 11, 12, 1])].mean(); out["g_feb_to_jul_before_deaths"] = x[d.month.between(2, 7)].mean()
    return out


SHOOTS = 90 / 188      # winter mode: about 90 g of shoots in the 188 g without mushrooms (crops.csv), the rest leaves


def main():
    jobs = [(p, k, s) for k in F.SHORE for p in PLACES for s in D.SITES]
    with ProcessPoolExecutor(3) as ex: R = pd.DataFrame(ex.map(one, jobs)).round(1)
    R.to_csv(Path(__file__).parent / "dark_spells.csv", index=False, lineterminator="\n"); print(R.to_string()); print(R.groupby(["outside_power", "place"], sort=False)[list(R.columns[3:])].mean().round(0).to_string())
    assert (R[R.outside_power != "none"].dark_days_a_year_lamps == 0).all()


if __name__ == "__main__": main()
