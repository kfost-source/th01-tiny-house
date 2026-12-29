# SPDX-License-Identifier: GPL-3.0-or-later
"""How much food without a hookup, or with one only in the dark months?   python garden/own_power_food.py   (about 10 minutes, 4 processes)
Lamp garden: the food model of new_household_food.py, choice "none" of dark_spells.py (lamps last in line for the battery, beds die after more than four dark days), month by month, on the renewed household list with or without its savings (electronics/household), and with the battery of DEC-055 (18.9 kWh between full and 20%).
  hookup from November to February: those months are taken from the run in which the post carries everything, the others from the run without; while beds grow in, November counts half with ground boards, 20 and 60% in November and December on six panels, where the beds are dead by autumn (ASSUMED).
Small garden: one shelf of pea shoots under a lamp (51 g on a lit day, mostly from the seed; garden/smallest-garden.md), dark on days on which the house needs outside power; and hardy leaves (lettuce, spinach, chard, kale) in the 0.77 m2 of root trays by daylight alone. The climbing wall at the window is an upright plane for vines and stays empty.
  leaves = daylight of floor plan 5 (plan5_light.csv after the screens' loss, 3% less for the fan box) x trays x the crop table's LOW yields, as plants in dim light give less; "high" its expected ones. Under 5 mol/m2 a day nothing is counted (ASSUMED; "low" takes the crop table's 10). 15% is trimmed or spoiled.
  its power: the house of floor plan 5 with that vapour, in the battery's books of electronics/household/household.py.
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
        d = got[-1].sort_index(); dark = d.lost * 1000 > .5 * d.lamp; food = (d.shoots * fed(dark, Q.WAIT["shoots"]) + d.rest * fed(dark, Q.WAIT["rest"])) * d.part; assert abs(food.mean() - q["dead_after_dark_lamps"]) < .01; food = (d.shoots * grown(dark, 10) + d.rest * grown(dark, 49)) * d.part; grams = food.groupby(d.month).mean(); t = seen[2]
        out = t.out.groupby(t.month)
        return [dict(garden="lamps", loads=name, panels=place, post=power, city=site, month=m, grams=grams[m], outside_kwh_day=out.mean()[m], days_outside=(t.out > .05).groupby(t.month).mean()[m]) for m in range(1, 13)]
    t = pd.DataFrame(F.one(("six", 0, power, 2.8, H.SKY_M2, g["leaf"], site))).set_index("month")
    return [dict(garden="lamps", loads=name, panels=place, post=power, city=site, month=m, grams=t.grams[m] - F.LEAF_LOSS * t.leafy[m], outside_kwh_day=t.outside[m], days_outside=1.0) for m in range(1, 13)]


def house(job):
    """The house of floor plan 5 with a small garden, or with the lamp garden's pumps only: by month g a day, days and kWh from outside.
    bare: no garden. pumps: garden pumps, dosing machine and fan at full, lamps left out (days for the lamp garden are "at least" these). shoots: one lit shelf of pea shoots, no loop, no dosing machine. small: that shelf, and hardy leaves in the root trays by daylight, pumps and dosing machine at a quarter."""
    sys.path[:0] = [str(HERE), str(ROOT / "electronics/household")]
    kind, name, place, site = job; import household as h, final_table as F, air_dryer as G, plan5_food as P
    O = F.O; O.BOX_W = 0.; H, S = G.H, G.S; p, mon = h.place(site); L, _ = h.changed(SETS[name]); force, area = S.forcing, dict(S.AREA); trays = P.light(P.P5, site)[1] * .97; bed = P.NEW["roots"]
    def forcing(s, plan, **k): d = force(s, "full", lamps=0.0); d["plan"] = "none"; return d
    if kind == "small": S.forcing = forcing; S.AREA.update(vines=0., leaves=0.)
    h._air.clear()
    try: a, b = (h.load(site, m, SETS[name])[0] for m in ("normal", "saving"))
    finally: S.forcing = force; S.AREA.update(area)
    if kind in ("small", "pumps"): a, b = (x + h.halves(m if kind == "pumps" else "saving", L, True) - h.halves(m if kind == "pumps" else "saving", L) for x, m in ((a, "normal"), (b, "saving")))
    g = O.SHELF["shoots only"]
    if kind in ("small", "shoots"): w = np.array([[.4], [.6]]) * O.shelves(p["hr"], g) / 1000 / .98; a, b = a + w, b + w      # lit in both modes; dark on days on which outside power is needed, whose lamp power is left in (careful)
    panels = BOARDS[place]; boards = panels * .43 * .78 * O.tilted(site, 50) / 1000 if panels else None      # as the food model has them
    st, short, _ = h.count(p, a, b, boards=boards); q = pd.DataFrame(dict(m=mon, s=st, k=short, g=0., lo=0., hi=0.))
    if kind in ("small", "shoots"):
        lit = st < 2; dark = ~lit; ok = grown(dark, 10); q["g"] = 51 * (lit & ok); q["lo"], q["hi"] = 47 / 51 * q.g, 62 / 51 * q.g
    if kind == "small":
        C = pd.read_csv(HERE / "crops.csv").set_index("crop"); mol = trays.reindex(mon).values
        for c, least, y in (("g", LEAST_MOL, "low"), ("lo", 10., "low"), ("hi", LEAST_MOL, "exp")): q[c] += .85 * C.loc[list(KINDS), f"yield_{y}"].mean() * bed * mol * (mol >= least)
    m = q.groupby("m"); return [dict(garden=kind, loads=name, panels=place, post="none", city=site, month=k, grams=m.g.mean()[k], low=m.lo.mean()[k], high=m.hi.mean()[k], outside_kwh_day=m.k.mean()[k], days_outside=m.s.apply(lambda x: (x == 2).mean())[k]) for k in range(1, 13)]


def grown(dark, wait):
    """dark_spells.fed(), but every bed starts from seed on the first day."""
    n, run, out = 0, 0, []
    for d in dark: run = run + 1 if d else 0; n = 0 if run > 4 else n + (not d); out.append(n > wait)
    return np.array(out)


def options(T):
    """The ways side by side: one row for each city and month."""
    cut = lambda g, l, p, o="none": T[(T.garden == g) & (T.loads == l) & (T.panels == p) & (T.post == o)].set_index(["city", "month"]).sort_index(); out = []; six, four, eight = list(BOARDS)[:3]; full, part = (cut("lamps", "savings", six, f"up to {n} kWh a day") for n in (12, 4))
    def add(name, q, days=None, start=None, winter=None):
        """start: share of the winter garden's food in November and December, while its beds grow in."""
        q = q.copy(); q["days"] = q.days_outside if days is None else days.days_outside.values
        if q.low.isna().all(): q["low"], q["high"] = q.grams * .67, q.grams * 1.4
        if winter is not None:
            m = q.index.get_level_values("month"); k = m.isin(DARK); f = np.array([start.get(x, 1.) for x in m[k]]); q.loc[k, "grams"] = winter.grams[k].values * f; q.loc[k, "outside_kwh_day"] = winter.outside_kwh_day[k].values; q.loc[k, "days"] = 1.; q.loc[k, "low"], q.loc[k, "high"] = q.grams[k] * .67, q.grams[k] * 1.4
        out.append(q.reset_index()[["city", "month", "grams", "low", "high", "days", "outside_kwh_day"]].assign(option=name))
    lamp = lambda p, l="savings": (cut("lamps", l, p), cut("pumps", l, p)); seed = {11: .2, 12: .6}; alive = {11: .5}
    add("house without a garden, savings", cut("bare", "savings", six)); add("today", *lamp(six, "as now")); add("1", *lamp(six)); add("2a", *lamp(four)); add("2b", *lamp(eight))
    add("3a", cut("shoots", "savings", six)); add("3b", cut("small", "savings", six)); add("3c", cut("small", "savings", four))
    add("4a", *lamp(six), seed, full); add("4b", *lamp(four), alive, full); add("4c", *lamp(eight), alive, full); add("part garden, post all year", part); add("full garden, post all year", full); return pd.concat(out, ignore_index=True)


def main():
    A = "up to 12 kWh a day"; jobs = [(n, b, "none", s) for n in SETS for b in BOARDS for s in SITES] + [(n, "six roof panels", w, s) for n in SETS for w in (A, "up to 4 kWh a day") for s in SITES]; homes = [(k, n, b, s) for k in ("bare", "pumps", "shoots", "small") for n in SETS for b in list(BOARDS)[:3] for s in SITES if n == "savings" or (b == "six roof panels" and k in ("bare", "pumps"))]
    with multiprocessing.get_context("spawn").Pool(4, maxtasksperchild=1) as pool: rows = sum(pool.map(house, homes, 1), []) + sum(pool.map(lamps, jobs, 1), [])
    T = pd.DataFrame(rows); T.round(3).to_csv(HERE / "own_power_food.csv", index=False, lineterminator="\n"); D = pd.Series([31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], index=range(1, 13)); T["d"] = T.month.map(D)
    O = options(T); O.round(3).to_csv(HERE / "own_power_options.csv", index=False, lineterminator="\n"); O["d"] = O.month.map(D)
    for c in ("grams", "low", "high", "days", "outside_kwh_day"): x = (O[c] * O.d).groupby([O.option, O.city], sort=False).sum().unstack() / (365.25 if c in ("grams", "low", "high") else 1); x["mean"] = x.mean(axis=1); print(c); print(x.round(0).to_string())
    k = ~O.month.isin(DARK); print("days outside power, March to October"); print(O[k].assign(x=O.days * O.d).groupby(["option", "city"], sort=False).x.sum().unstack().round(0).to_string()); print(O.groupby(["option", "month"], sort=False).grams.mean().unstack().round(0).to_string())
    for c, f in (("grams", lambda q: (q.grams * q.d).sum() / 365.25), ("days", lambda q: (q.days_outside * q.d).sum()), ("kwh", lambda q: (q.outside_kwh_day * q.d).sum())): x = T.groupby(["garden", "loads", "panels", "post", "city"], sort=False).apply(f, include_groups=False).unstack(); x["mean"] = x.mean(axis=1); print(c); print(x.round(0).to_string())


if __name__ == "__main__": main()
