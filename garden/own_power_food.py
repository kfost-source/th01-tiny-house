# SPDX-License-Identifier: GPL-3.0-or-later
"""How much food without a hookup, or with one only in the dark months?   python garden/own_power_food.py   (about 25 minutes, 4 processes)
Lamp garden: the food model of new_household_food.py, choice "none" of dark_spells.py (lamps last in line for the battery, beds die after more than four dark days), month by month, on the renewed household list with or without its savings (electronics/household), and with the battery of DEC-055 (18.9 kWh between full and 20%).
  hookup from November to February: those months are taken from the run in which the post carries everything, the others from the run without; plants are taken as alive at the change.
Daylight garden: hardy leaves (lettuce, spinach, chard, kale, a quarter each) at the garden window and in the root trays, no lamp at all. Harvest = daylight of floor plan 5 (plan5_light.csv after the screens' loss, 3% less for the fan box) x bed x g for each mol. "middle" takes the crop table's LOW yields, because plants in dim light give less; "high" its expected ones; "low" a third under the low ones. Under 5 mol/m2 a day nothing is counted (ASSUMED). 15% is trimmed or spoiled.
  its power: the house of floor plan 5 with that vapour (short_house.py, lamps 0), pumps and dosing machine at a quarter, in the battery's books of electronics/household/household.py.
CALCULATED and SIMULATED from ASSUMED yields and loads; nothing has been grown."""
import multiprocessing, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
SETS = {"as now": None, "savings": "wiring's three and the three habits"}
BOARDS = {"six roof panels": 0, "and four on the ground, safer wiring": 4 * 2.3 / 3.3, "and eight on the ground, safer wiring": 8 * 2.3 / 3.3, "and eight on the ground, at full strength": 8}
PACKS = 23.6 * .8 / (5.12 * .95 * .90)      # the food model's packs that hold as much as DEC-055 between full and 20%
SITES = ["Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"]; DARK = (11, 12, 1, 2)
KINDS = ("lettuce", "spinach", "chard", "kale"); LEAST_MOL = 5.0


def lamps(job):
    """One city, one set of savings, one number of panels: by month g a day, kWh from outside, share of days with outside power."""
    sys.path[:0] = [str(HERE), str(ROOT / "electronics/household")]; import new_household_food as N, household as h
    name, place, power, site = job; P, Q, F, H, C = N.P, N.P.Q, N.P.F, N.H, N.C; L, _ = h.changed(SETS[name]); read, light, sim = pd.read_csv, P.light, H.simulate; own = power == "none"
    def day(rest): m = "normal" if own else "hookup"; x = {n: q["saving" if q.get("garden") and rest else m] for n, q in L.items()}; return sum(x.values()), sum(x[n] * L[n]["warm"] for n in x) / .024
    def table(f, *a, **k): return pd.concat([read(f, *a, **k), read(HERE / "still_true_climate.csv")]) if Path(f).name == "new_drying_climate.csv" else read(f, *a, **k)
    def house(*q, winter_base=False, a=H.A, **k): x, warm = day(winter_base); w = (x - N.ADDED) / .024; return sim(*q, a=a | dict(base_heat_share=warm / w), base_w=w, **k)
    P.pd.read_csv, P.light, H.simulate, P.W.LAMPS["expected"] = table, lambda n, s: tuple(.97 * x for x in light(n, s)), house, 2.7
    g = P.DUO | dict(way="final") | ({} if own else P.TOP); P.setup(g); P.damp(g, site); real = P.D.case; P.D.case = lambda *a, **k: real(*a, **k) | dict(packs=PACKS); F.PLACES["six"] = Q.PLACES["six"] = BOARDS[place]
    for k in N.LUMP: C.P["energy_full"][k]["value"] = (day(False)[0] - N.ADDED) / len(N.LUMP) if own else N.OLD[k]
    seen, keep = [], F.dispatch
    def books(r, *b, **k): z = keep(r, *b, **k); seen.append(pd.DataFrame(dict(day=r.day.values, month=r.month.values, out=z[1])).groupby("day").agg(month=("month", "first"), out=("out", "sum"))); return z
    F.dispatch = books
    if own:
        got = []; fed, concat = Q.fed, pd.concat
        def watch(x, *a, **k): d = concat(x, *a, **k); (got.append(d) if "part" in getattr(d, "columns", ()) and "shoots" in d.columns else None); return d
        Q.pd.concat = watch
        try: q = Q.one(("six", "none", site))
        finally: Q.pd.concat = concat
        d = got[-1].sort_index(); dark = d.lost * 1000 > .5 * d.lamp; food = (d.shoots * fed(dark, Q.WAIT["shoots"]) + d.rest * fed(dark, Q.WAIT["rest"])) * d.part; assert abs(food.mean() - q["dead_after_dark_lamps"]) < .01; grams = food.groupby(d.month).mean(); t = seen[2]
        out = t.out.groupby(t.month)
        return [dict(garden="lamps", loads=name, panels=place, post=power, city=site, month=m, grams=grams[m], outside_kwh_day=out.mean()[m], days_outside=(t.out > .05).groupby(t.month).mean()[m]) for m in range(1, 13)]
    t = pd.DataFrame(F.one(("six", 0, power, 2.8, H.SKY_M2, g["leaf"], site))).set_index("month")
    return [dict(garden="lamps", loads=name, panels=place, post=power, city=site, month=m, grams=t.grams[m] - F.LEAF_LOSS * t.leafy[m], outside_kwh_day=t.outside[m], days_outside=1.0) for m in range(1, 13)]


def daylight(job, lit=False):
    sys.path[:0] = [str(HERE), str(ROOT / "electronics/household")]
    name, place, site = job; import household as h, final_table as F, air_dryer as G, plan5_food as P
    F.O.BOX_W = 0.; H, S = G.H, G.S; p, mon = h.place(site); v, t = (x * .97 for x in P.light(P.P5, site)); C = pd.read_csv(HERE / "crops.csv").set_index("crop"); bed = P.NEW["vines"], P.NEW["roots"]
    light = lambda m: sum(b * x[m] * (x[m] >= LEAST_MOL) for b, x in zip(bed, (v, t))); g = {k: .85 * C.loc[list(KINDS), f"yield_{c}"].mean() * f for k, c, f in (("low", "low", 2 / 3), ("middle", "low", 1), ("high", "exp", 1))}
    L, house = h.changed(SETS[name]); plants = {k: q["saving"] for k, q in L.items() if q.get("garden")}; force = S.forcing
    def forcing(s, plan, **k): d = force(s, "full", lamps=0.0); d["plan"] = "none"; return d
    S.forcing = forcing; h._air.clear(); extra = lambda mode: h.halves(mode, L, True) - h.halves(mode, L)
    try: a, r = h.load(site, "normal", SETS[name]); b, _ = h.load(site, "saving", SETS[name])
    finally: S.forcing = force
    a, b = a + extra("normal" if lit else "saving"), b + extra("saving"); kw = BOARDS[place] / 8 * 3.3; boards = kw * .93 * F.O.tilted(site) / 1000 if kw else None
    st, short, _ = h.count(p, a, b, boards=boards); z = pd.DataFrame(dict(m=mon, s=st, k=short)).groupby("m")
    if lit: return [dict(loads=name, panels=place, city=site, month=m, days_house=z.s.apply(lambda q: (q == 2).mean())[m]) for m in range(1, 13)]      # house, pumps and dosing machine at full; lamps still left out, so "at least"
    return [dict(garden="daylight", loads=name, panels=place, post="none", city=site, month=m, grams=light(m) * g["middle"], grams_low=light(m) * g["low"], grams_high=light(m) * g["high"], outside_kwh_day=z.k.mean()[m], days_outside=z.s.apply(lambda q: (q == 2).mean())[m], normal_days=z.s.apply(lambda q: (q == 0).mean())[m], mol=light(m), damp=(r.rh_room > .6).groupby(r.month).mean()[m]) for m in range(1, 13)]


def pumps(job): return daylight(job, True)


def options(T, X):
    """The ways side by side: one row for each city and month."""
    cut = lambda g, l, p, o="none": T[(T.garden == g) & (T.loads == l) & (T.panels == p) & (T.post == o)].set_index(["city", "month"]).sort_index(); X = X.set_index(["loads", "panels", "city", "month"]).sort_index().days_house; out = []; six, four, eight = list(BOARDS)[:3]; post, small = (cut("lamps", "savings", six, f"up to {n} kWh a day") for n in (12, 4))
    def add(name, q, days, low=None, high=None, winter=False):
        q = q.copy(); q["days"] = days; q["low"] = q.grams * .67 if low is None else low; q["high"] = q.grams * 1.4 if high is None else high
        if winter: k = q.index.get_level_values("month").isin(DARK); a = (small if winter == "small" else post)[k]; q.loc[k, ["grams", "outside_kwh_day"]] = a[["grams", "outside_kwh_day"]]; q.loc[k, "days"] = 1.; q.loc[k, "low"], q.loc[k, "high"] = a.grams * .67, a.grams * 1.4
        out.append(q.reset_index()[["city", "month", "grams", "low", "high", "days", "outside_kwh_day"]].assign(option=name))
    day = lambda p, w=False, n="", l="savings": (lambda q: add(n, q, q.days_outside, q.grams_low, q.grams_high, w))(cut("daylight", l, p)); lamp = lambda p, w=False, n="", l="savings": (lambda q: add(n, q, X.loc[l, p].sort_index().reindex(q.index).values, winter=w))(cut("lamps", l, p))
    lamp(six, n="today: lamp garden, six roof panels, no savings", l="as now"); lamp(six, n="1. savings alone"); lamp(four, n="2a. savings and four boards on the ground"); lamp(eight, n="2b. savings and eight boards on the ground"); day(six, n="3a. daylight garden and savings"); day(four, n="3b. daylight garden, savings, four boards"); day(six, "small", "4a. daylight garden, post with small lamp garden November to February"); day(six, True, "4a with the full lamp garden standing ready in November"); lamp(eight, True, "4b. post from November to February, savings and eight boards else"); lamp(four, True, "4c. post from November to February, savings and four boards else")
    add("for comparison: always on the post, full garden", post, 1.); return pd.concat(out)


def main():
    A = "up to 12 kWh a day"; jobs = [(n, b, "none", s) for n in SETS for b in BOARDS for s in SITES] + [(n, "six roof panels", w, s) for n in SETS for w in (A, "up to 4 kWh a day") for s in SITES]; light = [(n, b, s) for n in SETS for b in BOARDS for s in SITES]
    with multiprocessing.get_context("spawn").Pool(4, maxtasksperchild=1) as pool: rows = sum(pool.map(daylight, light, 1), []) + sum(pool.map(lamps, jobs, 1), []); more = sum(pool.map(pumps, light, 1), [])
    T = pd.DataFrame(rows); T.round(3).to_csv(HERE / "own_power_food.csv", index=False, lineterminator="\n"); D = pd.Series([31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], index=range(1, 13)); T["d"] = T.month.map(D)
    O = options(T, pd.DataFrame(more)); O.round(3).to_csv(HERE / "own_power_options.csv", index=False, lineterminator="\n"); O["d"] = O.month.map(D); O = O.reset_index(drop=True)
    for c in ("grams", "low", "high", "days", "outside_kwh_day"): x = (O[c] * O.d).groupby([O.option, O.city], sort=False).sum().unstack() / (365.25 if c in ("grams", "low", "high") else 1); x["mean"] = x.mean(axis=1); print(c); print(x.round(0).to_string())
    k = ~O.month.isin(DARK); print("days outside power, March to October"); print(O[k].assign(x=O.days * O.d).groupby(["option", "city"], sort=False).x.sum().unstack().round(0).to_string()); print(O.groupby(["option", "month"], sort=False).grams.mean().unstack().round(0).to_string())
    for c, f in (("grams", lambda q: (q.grams * q.d).sum() / 365.25), ("days", lambda q: (q.days_outside * q.d).sum()), ("kwh", lambda q: (q.outside_kwh_day * q.d).sum())): x = T.groupby(["garden", "loads", "panels", "post", "city"], sort=False).apply(f, include_groups=False).unstack(); x["mean"] = x.mean(axis=1); print(c); print(x.round(0).to_string())


if __name__ == "__main__": main()
