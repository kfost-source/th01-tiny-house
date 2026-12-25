# SPDX-License-Identifier: GPL-3.0-or-later
"""Spends the same spare weight in different ways and runs each garden hour by hour against sun and battery. (DEC-021)

Run:  python garden/spare_weight_days.py      (after spare_weight.py, about 2 minutes)
The mix the crop program picked for each month goes back into the house model, so its climate electricity is checked too. Lamps are cut first when the
battery runs low; the lost light costs food in proportion and is not made up later. Winter mode may use outside power, as the brief allows. CALCULATED."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import spare_weight as W
from spare_weight import C, H, LAMPS, KEEP, SITES, PANEL_KW, HERE, FIT_PANELS

PACK, USABLE, RESERVE = 5.12, 0.95 * 0.90, 0.25                              # kWh, share that can be used (as in th01.yaml), share kept for the house before lamps
ROOF = H.val("power", "solar_roof"); EFF = H.val("power", "solar_efficiency"); LF = H.val("energy_common", "loss_fraction")
ROOM = 0.95                                                                  # m2 of new shelves that find a place in the gooseneck floor plan, over the dosing machine (DEC-022)
P0, B = "lamps as planned", "better lamps"


def case(lamp=B, add=0, panels=8, packs=6, care=4, roof=0, mush=0, swap=0, reserve=RESERVE, hot=W.HOT, guard=True, **relax): return dict(lamp=lamp, add=add, panels=panels, packs=packs, care=care if add else 0, roof=roof, mush=mush, swap=swap, reserve=reserve, hot=hot, guard=guard, relax=relax)


# the ranked steps, each on top of the one before: 1 to 3 now, 4 when weight allows. The shelves of 5 and 6 have no room: power equipment took their place over the dosing machine
STEP3 = dict(swap=.5, mush=1); STEP4 = dict(**STEP3, roof=1); STEP5 = dict(**STEP4, add=ROOM); STEP6 = dict(**STEP5, panels=FIT_PANELS); LEAF = dict(swap=1, guard=False)
CASES = {
    "today": case(P0), "1 better lamps": case(), "2 and 0.5 m2 of roots to leaves": case(swap=.5), "3 and second mushrooms": case(**STEP3), "4 and a sixth roof panel": case(**STEP4), "5 and 0.95 m2 of shelves": case(**STEP5), "6 and five ground panels": case(**STEP6),
    "step 3 and 0.95 m2 of shelves": case(**STEP3, add=ROOM), "step 3, four roof panels": case(**STEP3, roof=-1), "step 4 and five ground panels": case(**STEP4, panels=FIT_PANELS), "step 2, 1 m2 to leaves": case(**LEAF), "step 3, 1 m2 to leaves": case(**LEAF, mush=1), "step 3, roots kept": case(mush=1), "step 3 without mushrooms, sixth panel and shelves": case(swap=.5, add=ROOM, roof=1),
    "alone: second mushrooms": case(mush=1), "alone: roof panel": case(roof=1), "alone: 0.95 m2 of shelves": case(add=ROOM), "as in the crop study, 0.9 kWh for hot water": case(P0, hot=0),
    "step 3, planned lamps": case(P0, **STEP3), "step 3, loop shower": case(**STEP3, hot=1.3), "step 3, third mushrooms": case(swap=.5, mush=2), "step 3, 45% kept for the house": case(**STEP3, reserve=.45), "step 3, 75% kept for the house": case(**STEP3, reserve=.75),
    "step 5, no extra care": case(**STEP5, care=-4 / ROOM),
    "limit: 1 m2 more shelves": case(**STEP3, add=1), "limit: 10 more minutes": case(**STEP3, add=1e-9, care=1e10), "limit: no 20% cap": case(**STEP3, cap=9.0),
    "limit: 1 m2 more sun wall": case(**STEP3, area=C.BASE["area"] | dict(shelves=2.5, root_trays=1.0, sun_wall=3.0)), "limit: one more battery pack": case(**STEP3, packs=7)}
MAIN = tuple(list(CASES)[:1] + list(CASES)[2:7])
MOVE = 28 / 365                                                              # share of a year without mushrooms after each move, because the straw travels dry (ASSUMED four weeks)


def kilos(c, k=1): return W.weight(c["add"], c["panels"], c["packs"] - 6, k, c["roof"], c["mush"], c["swap"])


def dispatch(r, winter, panels, packs, roof=0, more_w=0.0, start=0.5, reserve=RESERVE, battery_first=False):
    """Hourly books. winter: True where outside power may run the lamps. Returns lamp kWh lost, outside kWh and sun not used.
    battery_first: lamps get power only from what the battery holds above its reserve. Without it they take all spare sun, even when the battery is low, and the house then draws more at night: too kind to the lamps, kept so that the older studies can be repeated."""
    cap = packs * PACK * USABLE; soc = start * cap; sun = EFF * ((ROOF + PANEL_KW * roof) * r.flat.values + PANEL_KW * panels * r.tilt50.values) / 1000
    lamp = r.lamp.values * (1 + LF) / 1000; rest = r.total_w.values / 1000 - lamp + more_w * (1 + LF) / 1000; lost, out, spill, bat = (np.zeros(len(r)) for _ in range(4))
    for h in range(len(r)):
        free = sun[h] - rest[h]; give = lamp[h] if winter[h] else min(lamp[h], max(0.0, soc + min(free, 0.0) - reserve * cap)) if battery_first else min(lamp[h], max(0.0, soc + free - reserve * cap) if free < 0 else free + max(0.0, soc - reserve * cap)); lost[h] = lamp[h] - give
        x = soc + free - give; out[h] = max(0.0, -x); spill[h] = max(0.0, x - cap); soc = min(cap, max(0.0, x)); bat[h] = soc
    return lost / (1 + LF), out, spill, bat


def one(a):
    name, c, s, keep = a; lamp, add, n, packs, care, roof, mush, swap, reserve, hot, guard, relax = c.values(); W.lamps(LAMPS[lamp]); cl = W.climate((s, lamp, keep, add > 2.5))[1]; R = {}
    for m in range(1, 13):
        r = W.run(cl[m], lamp, add, n, 30 + care * add + 4 * mush, roof=roof, mush=mush, swap=swap, hot=hot, guard=guard, relax=relax); z = dict(sun_wall=0., root_trays=0., shelves=0., microgreens=0.)
        if r:
            for q, x in r["mix"].items(): z[C.C.zone[q]] += x["mol"]
        R[m] = r; H.PLAN[f"m{m}"] = (z["sun_wall"], z["root_trays"], z["shelves"] + z["microgreens"]) if r else H.PLAN["winter"]
    A = H.A | dict(hp_evap_w=W.MACHINE(add)[0]); d = H.forcing(s, {m: f"m{m}" for m in R}, A); rest = [m for m in R if R[m] is None]
    q = H.simulate(s, opt=KEEP[keep], a=A, d=d); w = H.simulate(s, opt=KEEP[keep], a=A, d=d, winter_base=True); num = [k for k in q if k != "plan"]
    q[num] = q[num].where(~q.month.isin(rest), w[num]); q["mol"] = d.mol.values
    q["lost"], q["out"], q["spill"], soc = dispatch(q, q.month.isin(rest).values, n, packs, roof, (200 * mush + 1000 * (hot - W.HOT_H)) / 24, reserve=reserve); g = q.groupby("month"); days = g.size() / 24; mm = H.monthly(q, s); rows = []
    dl = q.groupby("day")[["lost", "lamp"]].sum(); dark = (dl.lost * 1000 > .5 * dl.lamp) & (dl.lamp > 0); run_ = dark.groupby((~dark).cumsum()).sum().max()        # days on which the lamps lose more than half
    for m in R:
        r = R[m]; k = lambda c_: float(g[c_].sum()[m] / days[m]); share = k("lost") * H.MOLKWH / k("mol"); caps = 110 * (1 + mush); base = r["grams"] if r else W.FLOOR + 110 * mush
        rows.append(dict(case=name, kg=kilos(c), garden=keep, site=s, month=m, season=C.SEAS.get(m, "spring_fall"), runs=r is not None, grams_month_average=base, mushrooms_g=caps, grams=caps + (base - caps) * (1 - share), lamp_kwh=k("lamp") / 1000, lamp_lost_kwh=k("lost"), outside_kwh=k("out"), dark_days_a_year=dark.mean() * 365, longest_dark_run=int(run_), sun_wasted_kwh=k("spill"),
            climate_gap_kwh=(k("dry_w") + k("cool_w") + k("heat_w") + k("fan_w")) / 1000 - r["climate_kwh"] if r else np.nan, **{x: mm[x][m] for x in ("plant_vapor_l", "caught_l", "plant_fill_l", "fresh_l", "days_on_200l", "room_rh_ok_pct", "over26_pct")}, total_kwh=mm["total_kwh"][m] + (hot - W.HOT_H + .2 * mush) * (1 + LF), care_min=r["care_min"] if r else np.nan, full=r["full"] if r else "winter mode", mix=json.dumps({q: (x["m2"], x["g"], x["mol"]) for q, x in r["mix"].items()}) if r else ""))
    return rows


def budgets():
    """The same spare weight spent in one way only, or in the best mix with the second mushrooms, chosen by month averages."""
    S = pd.read_csv(HERE / "spare_weight_options.csv"); S = S[(S.garden == "damper in use") & (S.lamps == B) & ((S.shelf_m2 == 0) | S.care.str.startswith("4"))]; out = {}
    for w in (60, 100, 200, 300, 450):
        for k, x, u in (("shelves only", S[(S.kg <= w) & (S.panels == 8)], 0), ("solar only", S[(S.kg <= w) & (S.shelf_m2 == 0)], 0), ("shelves and solar", S[S.kg <= w], 0), ("shelves, solar, second mushrooms", S[S.kg <= w - W.KG["second_mushrooms"][1]], 1)): b = x.loc[x.grams.idxmax()]; out[f"{w} kg, {k}"] = case(add=float(b.shelf_m2), panels=int(b.panels), mush=u)
        out[f"{w} kg, battery only"] = case(packs=6 + w // W.KG["battery_pack"][1])
    return out


def crops(T):
    """Which crops the program grows in each garden: share of the full-garden months, area and harvest in the months it is grown."""
    q = T[(T.garden == "damper in use") & T.runs & T["case"].isin(CASES)]; rows = [dict(case=a, crop=c, group=C.C.group[c], m2=x[0], g=x[1]) for a, m in zip(q["case"], q.mix) for c, x in json.loads(m).items()]; n = q.groupby("case").size()
    R = pd.DataFrame(rows).groupby(["case", "group", "crop"], sort=False).agg(months=("g", "size"), m2=("m2", "sum"), g=("g", "sum")).reset_index(); k = R["case"].map(n)
    R["months_pct"] = (100 * R.months / k).round(0); R["m2_mean"] = (R.m2 / k).round(3); R["g_mean"] = (R.g / k).round(1); R[["case", "group", "crop", "months_pct", "m2_mean", "g_mean"]].to_csv(HERE / "spare_weight_crops.csv", index=False)


def show(T, col="grams"): return T.pivot_table(index="case", columns=["site", "season"], values=col, sort=False).round(0).astype(int).to_string()


def main():
    pd.set_option("display.width", 260, "display.max_columns", 40, "display.max_rows", 400)
    bud = budgets(); jobs = [(n, c, s, k) for n, c in CASES.items() for s in SITES for k in (KEEP if n in MAIN else ["damper in use"])] + [(n, c, s, "damper in use") for n, c in bud.items() for s in SITES]
    with ProcessPoolExecutor(8) as ex: T = pd.DataFrame([r for x in ex.map(one, jobs) for r in x])
    T.drop(columns="mix").round(2).to_csv(HERE / "spare_weight_days.csv", index=False); crops(T)
    v = ["kg", "grams_month_average", "grams", "lamp_kwh", "lamp_lost_kwh", "outside_kwh", "sun_wasted_kwh", "plant_vapor_l", "caught_l", "fresh_l", "room_rh_ok_pct", "over26_pct", "total_kwh", "care_min"]
    A = T.groupby(["garden", "case"], sort=False)[v].mean().round(1); A["months_800"] = T.assign(x=T.grams >= 800).groupby(["garden", "case"], sort=False).x.sum()
    A["outside_full_months"] = T[T.runs].groupby(["garden", "case"], sort=False).outside_kwh.mean().round(2); A["outside_winter_months"] = T[~T.runs].groupby(["garden", "case"], sort=False).outside_kwh.mean().round(2)
    A["grams_four_moves_six_weeks"] = (A.grams - 4 * 1.5 * MOVE * T.groupby(["garden", "case"], sort=False).mushrooms_g.mean()).round(1); A["grams_four_moves"] = (A.grams - 4 * MOVE * T.groupby(["garden", "case"], sort=False).mushrooms_g.mean()).round(1); A["shelf_m2"] = [round((CASES | bud)[c]["add"], 2) for _, c in A.index]; A["panels"] = [(CASES | bud)[c]["panels"] for _, c in A.index]; A["packs"] = [(CASES | bud)[c]["packs"] for _, c in A.index]
    A.to_csv(HERE / "spare_weight_summary.csv"); print(A.to_string())
    q = T.climate_gap_kwh.dropna(); print("house model less crop program, climate kWh/day: mean %.2f, from %.2f to %.2f, within 0.4 for %d of %d" % (q.mean(), q.min(), q.max(), (q.abs() <= .4).sum(), len(q)))
    u = T[T["case"].isin(CASES)]; print(show(u[u.garden == "damper in use"])); print(show(u[(u.garden == "damper shut") & u["case"].isin(list(MAIN))]))
    k = u[u["case"].isin(list(MAIN))]; print(k.pivot_table(index=["garden", "case", "site"], values=["grams", "outside_kwh", "fresh_l", "plant_fill_l", "days_on_200l", "room_rh_ok_pct", "total_kwh", "over26_pct", "dark_days_a_year", "longest_dark_run"], sort=False).round(1).to_string())
    for z in MAIN: print("what is full,", z, "months:", u[(u["case"] == z) & (u.garden == "damper in use")].full.str.split(r" \+ ").explode().value_counts().to_dict())
    # low and high yields, and nutrition, for the mix: month averages, scaled by the hour-by-hour loss
    y = {}
    for name in MAIN:
        q = CASES[name]; lamp, add, n, mush = q["lamp"], q["add"], q["panels"], q["mush"]; o = dict(roof=q["roof"], mush=mush); care = 30 + q["care"] * add + 4 * mush; o["swap"] = q["swap"]
        for s in SITES:
            cl = W.climate((s, lamp, "damper in use", False))[1]; f = u[(u["case"] == name) & (u.garden == "damper in use") & (u.site == s)].set_index("month")
            for m in range(1, 13):
                r = {k_: W.run(cl[m], lamp, add, n, care, case=k_, **o) for k_ in ("low", "exp", "high")}; best = W.run(cl[m], lamp, add, n, care, goal="nutrition", **o); z = f.grams[m] / f.grams_month_average[m]
                y[name, s, m] = dict(season=C.SEAS.get(m, "spring_fall"), **{k_: (r[k_]["grams"] if r[k_] else dict(low=213., exp=298., high=413.)[k_] + W.MUSH1[k_] * mush) * z for k_ in r}, score_of_largest=r["exp"]["score"] if r["exp"] else np.nan, nutrition_score=best["score"] if best else np.nan, best_nutrition_g=best["grams"] * z if best else np.nan, **(r["exp"]["cover"] if r["exp"] else {}))
    Y = pd.DataFrame(y).T.infer_objects(); Y.index.names = ["case", "site", "month"]; Y = Y.reset_index(); num = ["low", "exp", "high", "score_of_largest", "nutrition_score", "best_nutrition_g", *C.NEED]; Y[num] = Y[num].astype(float); Y.round(3).to_csv(HERE / "spare_weight_range.csv", index=False)
    print(Y.groupby(["case", "site"], sort=False)[num].mean().round(2).to_string()); print(Y.groupby("case", sort=False)[num].mean().round(3).T.to_string())


if __name__ == "__main__": main()
