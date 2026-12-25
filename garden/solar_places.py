# SPDX-License-Identifier: GPL-3.0-or-later
"""Harvest of the plan with the solar panels in other places than on the ground.   python garden/solar_places.py   (about 5 minutes)
Six panels stay flat on the roof. Instead of eight tilted ones on the ground: none, or a flat tray of six or four more that slides out over the door side. in_share: part of the sun during which the tray is in (wind, travel); then its panels give nothing.
The tray of six covers the skylight while it is in, the tray of four never does. Sun by the hour from the house model; it agrees with the monthly values of the ground panel work within 0.1 kWh/m2 a day.
Ground panels on dry ground only: cut by the share of their yearly sun that electrical expects to lose (ESTIMATE), the same in every month. Each month takes the better of full garden and winter mode; winter mode may use outside power. CALCULATED."""
from concurrent.futures import ProcessPoolExecutor
import pandas as pd
import outside_screens as O
import spare_weight as W
import spare_weight_days as D
from harvest_target import PLAN, RESTART
from spare_weight import H

LOST = dict(Denver=.14, Minneapolis=.79, Seattle=.95, Phoenix=.06, Atlanta=.86)
CASES = {"ground, every day": (8, 0, 0, 0), "ground, dry only": (-8, 0, 0, 0), "a. six on the roof": (0, 0, 0, 0)}                       # ground panels (negative: only on dry ground), panels in the tray, in_share, share of the skylight that is dark
for x in (0, .25, .5): CASES[f"b. and a tray of six, in for {x:.0%}"] = (0, 6, x, x)
for x in (0, .25, .5): CASES[f"c. and a tray of four, in for {x:.0%}"] = (0, 4, x, 0)
SIX_ROOF = PLAN["roof"]; real_run = W.run; dark = 0.0


def sky_share(site):
    """Part of the crops' light that comes through the skylight, by month (daylight study, low hedge layout; ASSUMED the same for the chosen layout)."""
    d = pd.read_csv(H.ROOT / "sim/daylight/crop_light.csv"); d = d[(d.site == site) & (d.layout == "B low hedge")]; a, b = (d[d.shades == k].set_index("month") for k in ("open", "open, no skylight")); return 1 - b.vines_mol / a.vines_mol, 1 - b.trays_mol / a.trays_mol


def crop_sun(site, a=H.A):
    v, t = O.crop_sun(site, a); sv, st = sky_share(site); return v * (1 - dark * sv), t * (1 - dark * st)


def forcing(site, plan="full", a=H.A):
    d = O.forcing(site, plan, a)
    if dark: base = O.forcing(site, plan, a | dict(stay_sky=0.0)); d["sun_garden"], d["sun_room"] = d.sun_garden - dark * (d.sun_garden - base.sun_garden), sky_free(site, d, base)
    return d


def sky_free(site, d, base):                                # the room loses its part of the skylight's sun too: with stay_sky = q the garden keeps q of it and the room 1 - q
    sky = (d.sun_garden - base.sun_garden) / H.A["stay_sky"]; return d.sun_room - dark * (1 - H.A["stay_sky"]) * sky


def months(job, skip=(), keep=None):
    """D.one, with winter mode in the months of skip. keep: for each month the share of the ground panels' sun that is left."""
    at, inside = [0], [False]
    def run(*a, **k):
        if inside[0]: return real_run(*a, **k)
        at[0] += 1; inside[0] = True
        if keep: a = (*a[:3], a[3] * keep[at[0]], *a[4:])
        try: return None if at[0] in skip else real_run(*a, **k)
        finally: inside[0] = False
    W.run = run
    try: return D.one(job)
    finally: W.run = real_run


def on_ground(n, site): return n if n >= 0 else -n * (1 - LOST[site])


def one(a):
    global dark
    name, site = a; ground, tray, x, dark = CASES[name]; H.crop_sun, H.forcing = crop_sun, forcing
    job = (name, D.case(**(PLAN | dict(roof=SIX_ROOF + tray * (1 - x))), panels=on_ground(ground, site)), site, "damper in use"); full = months(job); winter = months(job, range(1, 13)); assert not any(r["runs"] for r in winter)
    return [f if f["runs"] and f["grams"] >= w["grams"] else w for f, w in zip(full, winter)]


def main():
    with ProcessPoolExecutor(3) as ex: T = pd.DataFrame([r for x in ex.map(one, [(n, s) for n in CASES for s in D.SITES]) for r in x])
    rows = []
    for (c, s), t in T.groupby(["case", "site"], sort=False):
        w = t[t.month.between(3, 10)]; m = t.mushrooms_g.mean(); g = t.grams.mean(); rows.append(dict(panels=c, site=s, year=g, year_four_moves=g - 4 * RESTART * m, mar_oct=w.grams.mean(), mar_oct_four_moves=w.grams.mean() - 4 * RESTART * m, no_mushrooms=g - m, full_garden_months=int(t.runs.sum()), outside_kwh_day=t.outside_kwh.mean(), outside_kwh_day_worst_month=t.outside_kwh.max()))
    R = pd.DataFrame(rows).round(1); R.to_csv(D.HERE / "solar_places.csv", index=False, lineterminator="\n")
    for k in ("year", "year_four_moves", "mar_oct_four_moves", "full_garden_months", "outside_kwh_day", "outside_kwh_day_worst_month"): p = R.pivot(index="panels", columns="site", values=k).loc[list(CASES)]; p["mean"] = p.mean(axis=1); print(k); print(p.round(1).to_string())


if __name__ == "__main__": main()
