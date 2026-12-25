# SPDX-License-Identifier: GPL-3.0-or-later
"""Food of floor plan 5 (gate2/interior-short fffbbb7e) for the three choices, what each change of the plan costs, and what would win food back without moving anything.
Run:  python garden/plan5_food.py      (about 15 minutes; needs garden/plan5_light.csv, SIMULATED with Radiance by plan5_light.py)
Same model as shore_power_food.py and dark_spells.py: six roof panels, no mushrooms, 15% loss of leaves, herbs and shoots. Choice C counts beds that die in long dark spells.
New here: areas, the sun on vines and trays, and the sun and heat that pass the smaller garden window and skylight. The rest of the house is the older model's. CALCULATED from ASSUMED yields."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import pandas as pd
import dark_spells as Q
import outside_screens as O
import shore_power_food as F
import solar_places as S
import spare_weight as W
import spare_weight_days as D

H, HERE = S.H, Path(__file__).parent
FILE = HERE / "plan5_light.csv"; RUN, P5 = "run of 412 g", "plan 5, skylight 1.65, door edge in"
OLD = dict(vines=2.0, roots=1.0, leaf=2.28, shoots=.5, window=None, sky=None, length=None, light=RUN, over=None)
NEW = dict(vines=1.55, roots=.77, leaf=1.79, shoots=.5, window=2.15, sky=1.65, length=1.53, light=P5, over=.785 * .79)      # over: share of the skylight above the garden, by depth and by length
A, B, C_ = "up to 12 kWh a day", "up to 4 kWh a day", "none"; F.SHORE.update({f"up to {n} kWh a day": n for n in (6, 8, 14, 16)})
AREAS = {k: NEW[k] for k in ("vines", "roots", "leaf")}
CASES = {"as run before": OLD, "smaller beds only": OLD | AREAS, "plan 5": NEW, "plan 5, skylight 1.72": NEW | dict(sky=1.72, light="plan 5, skylight 1.72"), "plan 5, sun edge of the skylight in": NEW | dict(light="plan 5, skylight 1.65, sun edge in"),
         "plan 5, window 2.78": NEW | dict(window=2.775, light="plan 5, skylight 1.65, window 2.78"),
         "+ better lamps, 3.05": NEW | dict(lamp=3.05), "+ 0.2 m2 of leaves become shoots": NEW | dict(shoots=.7), "+ 0.4 m2 of leaves become shoots": NEW | dict(shoots=.9), "+ 10 minutes more care": NEW | dict(care=44.0),
         "+ 0.2 m2 to shoots, better lamps": NEW | dict(shoots=.7, lamp=3.05), "+ 2 kWh a day more": NEW | dict(more=2), "+ 4 kWh a day more": NEW | dict(more=4), "11 kinds are enough": NEW | dict(relax=dict(min_crops=11)), "no crop over 20% of plan 5": NEW | dict(relax=dict(cap=.2 * 4.11))}
FIRST = ("as run before", "plan 5"); real = H.glass, H.SKY_M2, H.SKY_OVER, H.TRAYS, H.GARDEN_M3, H.A["stay_sky"]


def light(name, site):
    """Sun on vines and trays, mol/m2 a day by month, after the loss under the outside screens."""
    if name == RUN: return O.crop_sun(site)
    d = pd.read_csv(FILE); d = d[(d.case == name) & (d.site == site)].groupby("month")[["vines_mol", "trays_mol"]].sum(); assert len(d) == 12, name
    q = O.LOST.loc[site]; return d.vines_mol * (1 - q.vines_lost_share), d.trays_mol * (1 - q.trays_lost_share)


def setup(g):
    """Puts one garden into the house model and the crop program."""
    glass, sky, over, trays, m3, stay = real; H.glass, H.SKY_M2, H.SKY_OVER, H.TRAYS, H.GARDEN_M3, H.A["stay_sky"] = real
    if g["window"]: H.glass = lambda face, garden=None: glass(face, garden) - ((glass("south", True) - g["window"]) if face == "south" else 0.0)
    if g["sky"]: H.SKY_M2, H.SKY_OVER, H.A["stay_sky"] = g["sky"], g["over"], stay * g["over"] / over
    if g["length"]: H.TRAYS = (g["length"], *trays[1:]); H.GARDEN_M3 = m3 - (trays[0] - g["length"]) * trays[1] * trays[2]
    W.C.BASE["area"].update(sun_wall=g["vines"], microgreens=g["shoots"]); F.ROOTS, F.MICRO, F.CARE, F.MORE = g["roots"], g["shoots"], g.get("care", 34.0), g.get("relax", {})
    S.crop_sun = lambda site, a=H.A: light(g["light"], site); Q.LEAF, Q.SKY = g["leaf"], H.SKY_M2


def one(a):
    name, power, site = a; g = CASES[name]; setup(g); n = F.SHORE[power]; use = f"up to {n + g.get('more', 0)} kWh a day" if n else power; r = dict(case=name, outside_power=power, site=site)
    if not n: q = Q.one(("6 panels", "none", site)); return r | dict(grams=q["dead_after_dark_lamps"], before_deaths=q["as_before"])
    t = pd.DataFrame(F.one(("6 panels", 0, use, g.get("lamp", 2.8), H.SKY_M2, g["leaf"], site)))
    return r | dict(grams=t.grams.mean() - F.LEAF_LOSS * t.leafy.mean(), leafy=t.leafy.mean(), other=t.grams.mean() - t.leafy.mean(), full_garden_months=int(t.runs.sum()), kinds=t.kinds.mean(), lamps_kwh=t.lamps.mean(), outside_kwh_year=t.outside.mean() * 365, outside_kwh_day_worst=t.outside.max())


def main(pick=None):
    jobs = [(n, p, s) for n, g in CASES.items() for p in (A, B, C_) for s in D.SITES if (not pick or n in pick) and not (p == C_ and ("more" in g or "relax" in g))]
    with ProcessPoolExecutor(3) as ex: R = pd.DataFrame(ex.map(one, jobs)).round(1)
    if not pick: R.to_csv(HERE / "plan5_food.csv", index=False, lineterminator="\n")
    p = R.pivot_table(index=["outside_power", "case"], columns="site", values="grams", sort=False); p["mean"] = p.mean(axis=1); print(p.round(1).to_string()); print(R.groupby(["outside_power", "case"], sort=False)[[c for c in R.columns[4:]]].mean().round(1).to_string())


if __name__ == "__main__": main(FIRST if "--first" in sys.argv else None)
