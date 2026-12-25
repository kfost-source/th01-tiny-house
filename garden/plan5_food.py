# SPDX-License-Identifier: GPL-3.0-or-later
"""Food of floor plan 5 (gate2/interior-short fffbbb7e) for the three choices, what each change of the plan costs, and what would win food back without moving anything.
Run:  python garden/plan5_food.py      (about 15 minutes, one process; --dryer: only plan 5 with and without a dryer; --shared: runs only the shared drying and the no-dryer cases inside the limit again and keeps the other rows; needs garden/plan5_light.csv, SIMULATED with Radiance by plan5_light.py)
Same model as shore_power_food.py and dark_spells.py: six roof panels, no mushrooms, 15% loss of leaves, herbs and shoots. Choice C counts beds that die in long dark spells.
New here: areas, the sun on vines and trays, and the sun and heat that pass the smaller garden window and skylight. The rest of the house is the older model's. CALCULATED from ASSUMED yields."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json, sys
import numpy as np, pandas as pd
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
CASES = {"as run before": OLD, "smaller beds only": OLD | AREAS, "plan 5": NEW,
         "plan 5, window 2.78": NEW | dict(window=2.775, light="plan 5, skylight 1.65, window 2.78"),
         "+ better lamps, 3.05": NEW | dict(lamp=3.05), "+ 0.2 m2 of leaves become shoots": NEW | dict(shoots=.7), "+ 0.4 m2 of leaves become shoots": NEW | dict(shoots=.9),
         "+ 2 kWh a day more": NEW | dict(more=2), "+ 4 kWh a day more": NEW | dict(more=4), "11 kinds are enough": NEW | dict(relax=dict(min_crops=11)), "no crop over 20% of plan 5": NEW | dict(relax=dict(cap=.2 * 4.11))}
WET = NEW | dict(dryer=False, lamps=.6); TOP = dict(top=True)      # no dryer in the garden (reports/gate-3/gas-leak-fix.md). lamps: share of the climate study's full lamp light. top: the climate units' extra power comes on top of the choice's limit instead of out of it
CASES |= {"no dryer, lamps 60%": WET, "no dryer, lamps 60%, climate on top": WET | TOP, "no dryer, lamps full, climate on top": WET | TOP | dict(lamps=1.0), "no dryer, lamps by season, climate on top": WET | TOP | dict(lamps="season"),
          "no dryer, 60%, on top, 0.2 m2 to shoots": WET | TOP | dict(shoots=.7), "no dryer, 60%, on top, 0.4 m2 to shoots": WET | TOP | dict(shoots=.9), "no dryer, 60%, on top, + 2 kWh a day": WET | TOP | dict(more=2),
          "no dryer, by season, on top, 0.4 m2 to shoots": WET | TOP | dict(lamps="season", shoots=.9), "no dryer, 60%, 0.4 m2 to shoots": WET | dict(shoots=.9), "no dryer, by season, 0.4 m2 to shoots": WET | dict(lamps="season", shoots=.9)}
DUO = NEW | dict(dryer=False, way="pick", lamps=1.0); HUSH = DUO | dict(way="silent", lamps="silent"); FREE, DAMP, SHEET = dict(lamps=None), dict(lamps="damp"), dict(power="more_kwh_sheet")
# Climate units and fresh-air exchanger dry together, from 53% (reports/gate-3/garden-dryer.md, garden/new_drying_climate.csv). silent: no climate unit dries from 22 to 6 h, lamps a little lower in the dampest months. FREE: lamps may give more than the climate study's full light. DAMP: lamps at 80% in Atlanta and Minneapolis, its answer if plants give a quarter more water. SHEET: units catch only 1.3 L a kWh
CASES |= {"shared drying": DUO, "shared drying, on top": DUO | TOP, "shared drying, more light than studied, on top": DUO | TOP | FREE, "shared drying, 80% lamps in damp places": DUO | DAMP, "shared drying, 80% lamps in damp places, on top": DUO | TOP | DAMP, "shared drying, 1.3 L a kWh": DUO | SHEET, "shared drying, 1.3 L a kWh, on top": DUO | TOP | SHEET,
          "shared drying, silent nights, lamps full, on top": HUSH | TOP | dict(lamps=1.0), "shared drying, silent nights, on top": HUSH | TOP}
CASES |= {f"shared drying{n}, {m} m2 to shoots": g | dict(shoots=.5 + m) for n, g in (("", DUO), (", on top", DUO | TOP)) for m in (.2, .4)}
DRY = 90.0      # % of a month's hours with 40 to 60% humidity that full lamps must leave, or they go down to 60% ("season")
plain_climate, plain_books, plain_solve, GIVEN = W.climate, F.dispatch, W.C.solve, []
FIRST = ("as run before", "plan 5"); real = H.glass, H.SKY_M2, H.SKY_OVER, H.TRAYS, H.GARDEN_M3, H.A["stay_sky"]
ZONE = {z: H.Z[z]["area"]["value"] for z in ("sun_wall", "root_trays")}; FULL = H.PLAN["full"]; H.PLAN["full level"] = FULL; W.LEVELS[:] = [("full level" if n == "full" else n, p) for n, p in W.LEVELS]      # "full" is also the house model's measure of a planted bed; it follows the plan's areas below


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
    W.C.BASE["area"].update(sun_wall=g["vines"], microgreens=g["shoots"]); bed = min(1.0, g["leaf"] - g["shoots"]); W.FLOOR = 110 + 98 * bed + 180 * g["shoots"]; Q.SHOOTS = 180 * g["shoots"] / (W.FLOOR - 110); H.PLAN["winter"] = (0.0, 0.0, 14 * bed + 10 * g["shoots"])      # winter mode: 98 g of leaves on 1 m2, 180 g of shoots on 1 m2
    new = g["window"] is not None; H.Z["sun_wall"]["area"]["value"], H.Z["root_trays"]["area"]["value"] = (g["vines"], g["roots"]) if new else ZONE.values(); H.PLAN["full"] = (20 * g["vines"], 25 * g["roots"], 14 * (g["leaf"] - g["shoots"]) + 10 * g["shoots"]) if new else FULL
    F.ROOTS, F.MICRO, F.CARE, F.MORE = g["roots"], g["shoots"], g.get("care", 34.0), g.get("relax", {})
    S.crop_sun = lambda site, a=H.A: light(g["light"], site); Q.LEAF, Q.SKY = g["leaf"], H.SKY_M2


def shared(site, way, power="more_kwh"):
    """The same three things for the shared drying; the third is the lamp share that silent nights allow."""
    T = pd.read_csv(HERE / "new_drying_climate.csv"); T = T[(T.site == site) & (T.way == way)].sort_values("mol"); out = {}
    for m, q in T.groupby("month"): x, y, b = q.mol.values, q[power].values, q.in_band.values; full = q[(q.plants == "full") & (q.lamps == 1)].iloc[0]; out[m] = (lambda z, x=x, y=y: np.interp(z, x, y), full.lamp_mol, full.share_silent, lambda z, x=x[1:], b=b[1:]: np.interp(z, x, b))
    return out


def no_dryer(site):
    """By month: function from light on the plants to extra kWh a day, lamp light at full lamps, and lamp share by season."""
    T = pd.read_csv(HERE / "no_dryer_climate.csv"); T = T[T.site == site].sort_values("mol"); out = {}
    for m, q in T.groupby("month"): x, y = q.mol.values, q.more_kwh.values; full = q[(q.plants == "full") & (q.lamps == 1)].iloc[0]; out[m] = (lambda z, x=x, y=y: np.interp(z, x, y), full.lamp_mol, 1.0 if full.in_band_without >= DRY else .6)
    return out


def damp(g, site):
    """Puts the missing dryer into the crop program (power, most lamp light) and into the hourly books."""
    W.climate, F.dispatch, W.C.solve = plain_climate, plain_books, plain_solve; GIVEN.clear()
    if g.get("dryer", True): return
    N = shared(site, g["way"], g.get("power", "more_kwh")) if "way" in g else no_dryer(site); most = lambda m: 1e9 if g["lamps"] is None else N[m][1] * ((.8 if site in ("Atlanta", "Minneapolis") else 1.0) if g["lamps"] == "damp" else N[m][2] if isinstance(g["lamps"], str) else g["lamps"])
    def climate(a):
        k, out = plain_climate(a)
        return k, {m: q | dict(lamp_mol=most(m), **({} if g.get("top") else dict(more=N[m][0]))) for m, q in out.items()}
    def solve(cl, *a, **k):
        """The crop program with the extra power at the light it chooses itself: one straight line through the whole curve would misread it."""
        if "more" not in cl: return plain_solve(cl, *a, **k)
        x, found = 60.0, None
        for _ in range(16):
            z = float(cl["more"](x)); r = plain_solve(cl | dict(kwh=[y + z for y in cl["kwh"]]), *a, **k)
            if r is None: x *= .6; continue
            miss = float(cl["more"](r["mol"])) - z
            if miss < .05: found = r                                 # only a garden whose own extra power was really set aside counts
            if abs(miss) < .03: break
            x = .5 * (x + r["mol"])
        return found
    def books(r, *b, **k):
        days = r.groupby("month").size() / 24; given = r.mol
        for _ in range(4):      # the extra power follows the light the plants really get, and that light follows the power left
            more = {m: float(N[m][0](v)) for m, v in (given.groupby(r.month).sum() / days).items()}; z = plain_books(r.assign(total_w=r.total_w + r.month.map(more) * 1000 / 24 * (1 + D.LF)), *b, **k); given = r.mol - z[0] * H.MOLKWH
        GIVEN.append(given.groupby(r.month).sum() / days); return z
    W.climate, F.dispatch, W.C.solve = climate, books, solve


def one(a):
    name, power, site = a; g = CASES[name]; setup(g); damp(g, site); n = F.SHORE[power]; use = f"up to {n + g.get('more', 0)} kWh a day" if n else power; r = dict(case=name, outside_power=power, site=site)
    if not n: t = pd.DataFrame(F.one(("6 panels", 0, "none", 2.8, H.SKY_M2, g["leaf"], site))); r |= dict(outside_kwh_year=t.outside.mean() * 365, outside_kwh_day_worst=t.outside.max(), lamps_kwh=t.lamps.mean())
    if not n: q = Q.one(("6 panels", "none", site)); return r | dict(grams=q["dead_after_dark_lamps"], before_deaths=q["as_before"])
    t = pd.DataFrame(F.one(("6 panels", 0, use, g.get("lamp", 2.8), H.SKY_M2, g["leaf"], site)))
    if "way" in g: N = shared(site, g["way"]); b = {q.month: float(N[q.month][3](GIVEN[("full", "winter", "part").index(q.mode)][q.month])) for q in t.itertuples()}; r["in_band"] = np.average([b[m] for m in range(1, 13)], weights=[31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])      # hours at 40 to 60% humidity at the light the plants really get
    return r | dict(grams=t.grams.mean() - F.LEAF_LOSS * t.leafy.mean(), leafy=t.leafy.mean(), other=t.grams.mean() - t.leafy.mean(), full_garden_months=int(t.runs.sum()), kinds=t.kinds.mean(), lamps_kwh=t.lamps.mean(), outside_kwh_year=t.outside.mean() * 365, outside_kwh_day_worst=t.outside.max(), limits=json.dumps(t.limits.str.split(r" \+ ").explode().value_counts().to_dict()), **({"dimmed": dimmed(t, g, site)} if name == "plan 5" else {}))


def dimmed(t, g, site):
    """The same beds as with a dryer, every lamp at 60%: food follows the light each crop still gets. Crops that get less than they need to live are not taken out: kind."""
    v, r = light(g["light"], site); sun = dict(sun_wall=v, root_trays=r); out = []
    for q in t.itertuples():
        mix = json.loads(q.mix) if q.mix else {}; had = sum(x[1] for x in mix.values()); x = [(c, m2, gr, mol, max(0.0, mol - m2 * (float(sun[W.C.C.zone[c]][q.month]) if W.C.C.zone[c] in sun else 0.0))) for c, (m2, gr, mol) in mix.items()]
        net = lambda c: 1 - F.LEAF_LOSS * (W.C.C.group[c] in ("leaves", "herbs", "microgreens"))
        out.append(q.grams / had * sum(gr * net(c) * (1 - .4 * p / mol) for c, m2, gr, mol, p in x) if had else q.grams * (1 - F.LEAF_LOSS) * .6)
    return sum(out) / len(out)


def main(pick=None):
    jobs = [(n, p, s) for n, g in CASES.items() for p in (A, B, C_) for s in D.SITES if (not pick or n in pick) and not (p == C_ and ("more" in g or "relax" in g or "top" in g or "lamp" in g))]
    with ProcessPoolExecutor(1) as ex: R = pd.DataFrame(ex.map(one, jobs)).round(1)
    if "--shared" in sys.argv: old = pd.read_csv(HERE / "plan5_food.csv"); R = pd.concat([old[~old.case.isin(pick) & ~old.case.str.startswith("shared")], R], ignore_index=True); pick = None
    if not pick: R.to_csv(HERE / "plan5_food.csv", index=False, lineterminator="\n")
    p = R.pivot_table(index=["outside_power", "case"], columns="site", values="grams", sort=False); p["mean"] = p.mean(axis=1); print(p.round(1).to_string()); print(R.groupby(["outside_power", "case"], sort=False)[[c for c in R.columns[4:] if c != "limits"]].mean().round(1).to_string())


if __name__ == "__main__": main([n for n in CASES if n.startswith(("shared", "no dryer, lamps 60%", "no dryer, 60%, 0.4", "no dryer, by season, 0.4"))] if "--shared" in sys.argv else [n for n in CASES if n == "plan 5" or "no dryer" in n] if "--dryer" in sys.argv else FIRST if "--first" in sys.argv else None)
