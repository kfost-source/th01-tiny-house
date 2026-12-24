# SPDX-License-Identifier: GPL-3.0-or-later
"""Gate 1 job 1a: which crop mix gives the best nutrition, and what stops it from growing larger? (SYS-013, SYS-014)

Run:  python garden/crop_optimizer.py      (after sim/daylight and sim/roof)
Mixed-integer linear program (SciPy, HiGHS). Harvest is proportional to the light a crop receives. CALCULATED from ASSUMED yields.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import LinearConstraint, Bounds, milp

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(ROOT / "params"))
from check_params import load  # noqa: E402
P = load(); Z = P["garden"]["zones"]; val = lambda *k: __import__("functools").reduce(lambda d, x: d[x], k, P)["value"]
C = pd.read_csv(HERE / "crops.csv").set_index("crop"); N = pd.read_csv(HERE / "nutrients_usda.csv").set_index("food").fillna(0)
# Two adults, one woman and one man aged 19 to 50, per day. US dietary reference intakes; from memory, to be checked against the tables.
NEED = dict(kcal=4400, protein_g=102, fiber_g=63, vit_a_ug=1600, vit_c_mg=165, vit_k_ug=210, folate_ug=800, vit_e_mg=30, vit_b6_mg=2.6,
            potassium_mg=6000, magnesium_mg=730, calcium_mg=2000, iron_mg=26, zinc_mg=19)
MOLKWH = val("garden", "led_efficacy") * val("garden", "led_on_canopy") * 3.6
WARM = 14.0                                     # above this month average the shades are used and surplus heat needs the cooler, ASSUMED
CAP_M2 = 1.2                                    # no crop above 20% of 6 m2, held in square meters
BASE = dict(area={z: Z[z]["area"]["value"] for z in ("sun_wall", "shelves", "root_trays", "microgreens")}, min_crops=15, cap=CAP_M2,
            min_patch=0.10, vapor_l_mol=0.17, people_vapor=val("moisture", "people") + val("moisture", "shower_cooking"), drying=val("moisture", "removal_capacity"),
            labor=30.0, mushroom_labor=4.0, energy_extra=0.0, groups=("leaves", "herbs", "fruiting", "roots", "legumes"))
# winter mode from the brief: shelves at half area, microgreens, mushrooms; fruiting and root crops rest
WINTER = BASE | dict(area=dict(sun_wall=0.0, shelves=1.0, root_trays=0.0, microgreens=0.5), min_crops=6, cap=0.5, groups=("leaves",))
MUSH = dict(low=80, exp=110, high=160)          # g/day from 1 kg of dry straw a week, SOURCED range in the brief
USED = {f.split(":")[0] for r in C.foods for f in r.split(";")}
food = lambda c: sum(float(w) * N.loc[f, list(NEED)].astype(float) for f, w in (x.split(":") for x in C.foods[c].split(";"))) / 100   # per gram
F = {c: food(c) for c in C.index}
SEAS = {12: "winter", 1: "winter", 2: "winter", 6: "summer", 7: "summer", 8: "summer"}
EXTRA = 0.5                                     # light above the planned level is worth half as much, ASSUMED
LF = 1 + val("energy_common", "loss_fraction"); COOL, HEAT = 3.5, 2.5      # units of heat moved per unit of electricity, ASSUMED


def climate(closed=False):
    """Each city and month: sun on the crops, solar power, and the terms of a simple heat and moisture balance."""
    D = pd.read_csv(ROOT / "sim/daylight/crop_light.csv"); D = D[(D.layout == "A block of vines") & (D.shades == "managed shades")]
    G = pd.read_csv(ROOT / "reports/gate-0/climate_monthly.csv"); R = pd.read_csv(ROOT / "sim/roof/roof_monthly.csv"); R = R[R.layout_r.str.startswith("R1")]
    fo = json.load(open(ROOT / "sim/roof/roof_results.json"))["foldouts"]["F1 loose panels on ground frames, sun side"]["kw"]
    ua = json.load(open(ROOT / "reports/gate-0/budget_results.json"))["energy"]["ua_w_k"]; out = {}
    for r in D.merge(G, on=["site", "month"]).merge(R[["site", "month", "roof_kwh"]], on=["site", "month"]).itertuples():
        w = pd.read_csv(ROOT / "_scratch/weather" / f"{r.site}.csv", index_col=0).dropna() if r.month == 1 or "w" not in dir() else w
        m = pd.to_datetime(w.index, utc=True).month == r.month; q = w[m]; pw = 611.2 * np.exp(17.62 * q.temp_air / (243.12 + q.temp_air)) * q.relative_humidity / 100
        wo = float((622 * pw / (q.pressure - pw)).mean())             # outdoor moisture, g/kg
        T = r.t_avg_c; gain = val("sun", "shgc_south") * val("sun", "south_glass") * r.sun_south_wall
        machine = 1.0 if closed else min(1.0, r.water_left_for_machine_l / 23)           # share of indoor vapor the machine must take; the rest leaves with outdoor air
        damp = max(0.0, r.water_left_for_machine_l - 23)              # L/day that humid outdoor air brings in on top
        air = 1000 / max(3.0, 13.2 - wo) * 1.006 * (24 - T) / 3600    # kWh of heat lost per liter carried out by air (negative: brought in)
        out[r.site, r.month] = dict(sun_wall=r.vines_mol, root_trays=r.trays_mol, shelves=0.0, microgreens=0.0, T=T, hot=T > WARM, share=machine, damp=damp, pv=(r.roof_kwh + val("power", "solar_efficiency") * fo * r.sun_tilt50) / LF,
            dry=machine / 2.8, base=2.0 + gain * (0.25 if T > WARM else 1.0) - ua * (21 - T) * .024, vent=(1 - machine) * (0.68 + air))
    return out


def solve(cl, case="exp", o=BASE, min_g=0.0, goal="nutrition", grid=False, extra=True, winter=False):
    crops = list(C.index); n = len(crops); nu = list(NEED); m = len(nu); y = C[f"yield_{case}"].values
    # variables: area, light at plan level, extra light, lamp light (mol/day), on/off, nutrient cover, heating or cooling electricity
    ia, il, ix, ip, ib = (k * n + np.arange(n) for k in range(5)); is_ = 5 * n + np.arange(m); ih = 5 * n + m; nv = ih + 1
    A, lo, hi, tag = [], [], [], []
    def add(coef, l, h, t):
        r = np.zeros(nv)
        for k, v in coef: r[k] += v
        A.append(r); lo.append(l); hi.append(h); tag.append(t)
    V = o["vapor_l_mol"]; fixed_l = cl["share"] * o["people_vapor"] + cl["damp"]; fixed_kwh = fixed_l / 2.8     # water and power of the dryer before any plant
    light = lambda f: [(il[i], f) for i in range(n)] + [(ix[i], f) for i in range(n)]
    for z, lim in o["area"].items(): add([(ia[i], 1) for i, c in enumerate(crops) if C.zone[c] == z], 0, lim, f"area {z}")
    for i, c in enumerate(crops):
        add([(il[i], 1), (ia[i], -C.light_plan[c])], -np.inf, 0, "plan light"); add([(ix[i], 1), (ia[i], -(C.light_max[c] - C.light_plan[c]) * extra)], -np.inf, 0, "extra light")
        add([(il[i], 1), (ia[i], -C.light_min[c])], 0, np.inf, "least light"); add([(ip[i], 1), (il[i], -1), (ix[i], -1), (ia[i], cl[C.zone[c]])], 0, np.inf, "lamps")
        add([(ia[i], 1), (ib[i], -o["cap"])], -np.inf, 0, "20% cap"); add([(ia[i], 1), (ib[i], -o["min_patch"])], 0, np.inf, "smallest patch")
    e = P["energy_winter" if winter else "energy_full"]; keep = sum(x["value"] for k, x in e.items() if k not in ("garden_lights", "dehumidify", "heat_cool"))
    lamps = [(ip[i], 1 / MOLKWH) for i in range(n)]
    if not grid: add(lamps + light(V * cl["dry"]) + [(ih, 1)], 0, cl["pv"] - keep - fixed_kwh + o["energy_extra"], "energy")
    # heat balance: surplus = sources - losses; cooling takes a surplus in warm months, heating fills a shortage
    h = LF * .95; surplus = [(k, v * h) for k, v in lamps] + light(V * cl["dry"] * h - V * cl["vent"]); s0 = cl["base"] + h * (keep + fixed_kwh)
    if cl["hot"]: add([(ih, COOL)] + [(k, -v) for k, v in surplus], s0, np.inf, "cooling")
    add([(ih, HEAT)] + surplus, -s0, np.inf, "heating")
    add(light(V), 0, o["drying"] - o["people_vapor"], "drying"); add(light(V * cl["share"]), 0, o["drying"] - fixed_l, "drying")
    add([(ia[i], C.labor_min_m2_day[c]) for i, c in enumerate(crops)], 0, o["labor"] - o["mushroom_labor"], "care time")
    add([(ib[i], 1) for i in range(n)], o["min_crops"] - 1, np.inf, "15 crops")             # mushrooms are one more
    for g_ in o["groups"]: add([(ib[i], 1) for i, c in enumerate(crops) if C.group[c] == g_], 1, np.inf, "food groups")
    mu = N.loc["oyster_mushroom", nu].astype(float).values / 100 * MUSH[case]; w = lambda i, f: [(il[i], f), (ix[i], f * EXTRA)]
    for k, u in enumerate(nu): add([(is_[k], 1)] + [t for i, c in enumerate(crops) for t in w(i, -y[i] * F[c][u] / NEED[u])], -np.inf, mu[k] / NEED[u], "nutrient")
    if min_g: add([t for i in range(n) for t in w(i, y[i])], min_g - MUSH[case], np.inf, "harvest")
    cost = np.zeros(nv); cost[is_] = -1 / m if goal == "nutrition" else -1e-4; f = 1e-6 if goal == "nutrition" else 1e-3
    cost[il] = -y * f; cost[ix] = -y * EXTRA * f; cost[ih] = 1e-6; cost[ip] = 1e-7
    ub = np.full(nv, np.inf); ub[ib] = 1; ub[is_] = 1; integ = np.zeros(nv); integ[ib] = 1
    A = np.array(A); r = milp(cost, constraints=LinearConstraint(A, lo, hi), bounds=Bounds(0, ub), integrality=integ, options=dict(mip_rel_gap=1e-4, time_limit=20))
    if r.x is None: return None
    # lamps and heating or cooling are only lower bounds inside the program; set them to exactly what is needed before reporting
    r.x[ip] = np.maximum(0, r.x[il] + r.x[ix] - r.x[ia] * np.array([cl[C.zone[c]] for c in crops])); r.x[ih] = 0
    net = s0 + sum(v * r.x[k] for k, v in surplus); r.x[ih] = max(0.0, net / COOL if cl["hot"] else 0.0, -net / HEAT)
    a, l, p = r.x[ia], r.x[il] + r.x[ix], r.x[ip]; g = y * (r.x[il] + EXTRA * r.x[ix]); cov = (mu + sum(g[i] * F[c].values for i, c in enumerate(crops))) / np.array(list(NEED.values()))
    use = A @ r.x; full = [t for t in ("energy", "drying", "care time", *[f"area {z}" for z in o["area"]]) if any(t2 == t and h_ > 0 and h_ - u_ < 1e-3 * h_ for h_, u_, t2 in zip(hi, use, tag))]
    return dict(score=float(np.minimum(cov, 1).mean()), grams=float(g.sum() + MUSH[case]), crops=int((a > 1e-6).sum()) + 1, area=float(a.sum()), mol=float(l.sum()), lamp_kwh=float(p.sum() / MOLKWH), dry_kwh=float(l.sum() * V * cl["dry"] + fixed_kwh), machine_l=float(l.sum() * V * cl["share"] + fixed_l), water_lost_l=float(l.sum() * V * (1 - cl["share"])),
                heat_cool_kwh=float(r.x[ih]), left_kwh=float(cl["pv"] - keep), vapor=float(l.sum() * V + o["people_vapor"]), care_min=float((a * C.labor_min_m2_day.values).sum() + o["mushroom_labor"]), full=" + ".join(full),
                cover=dict(zip(nu, cov.round(3).tolist())), mix={c: dict(m2=round(a[i], 2), mol=round(l[i], 1), g=round(g[i])) for i, c in enumerate(crops) if a[i] > 1e-6})


KEYS = ("score", "grams", "crops", "area", "mol", "lamp_kwh", "dry_kwh", "heat_cool_kwh", "left_kwh", "vapor", "machine_l", "water_lost_l", "care_min", "full")


def main():
    CL = climate(); rows, wm = [], []; keepres = {}
    for (s, m), cl in CL.items():
        for goal, case, extra in [(g, c, True) for g in ("nutrition", "grams") for c in ("low", "exp", "high")] + [("nutrition", "exp", False), ("grams", "exp", False)]:
            r = solve(cl, case, goal=goal, extra=extra); keepres[s, m, goal, case, extra] = r
            rows.append(dict(site=s, month=m, season=SEAS.get(m, "spring_fall"), goal=goal, yields=case, light="plan and extra" if extra else "plan only", **({k: r[k] for k in KEYS} if r else {})))
        r = solve(cl, "exp", goal="nutrition", min_g=800); rows.append(dict(site=s, month=m, season=SEAS.get(m, "spring_fall"), goal="nutrition with 800 g", yields="exp", light="plan and extra", **({k: r[k] for k in KEYS} if r else {})))
        for case in ("low", "exp", "high"):
            r = solve(cl, case, WINTER, goal="grams", grid=True, winter=True, extra=False)
            wm.append(dict(site=s, month=m, yields=case, grams=r["grams"], crops=r["crops"], garden_and_climate_kwh=r["lamp_kwh"] + r["dry_kwh"] + r["heat_cool_kwh"], left_kwh=r["left_kwh"], outside_power_kwh=max(0, r["lamp_kwh"] + r["dry_kwh"] + r["heat_cool_kwh"] - r["left_kwh"])))
    T = pd.DataFrame(rows).round(3); T.to_csv(HERE / "crop_results.csv", index=False); W = pd.DataFrame(wm).round(2); W.to_csv(HERE / "winter_mode.csv", index=False)
    e = T[(T.yields == "exp") & (T.light == "plan and extra")]
    b = e[e.goal == "grams"]; print("months with 15 crops on the sun:", b.groupby("site").grams.count().to_dict(), " and at least 4.5 of 6 m2 planted:", b.groupby("site").area.apply(lambda a: int((a >= 4.5).sum())).to_dict())
    print(b[["site", "month", "grams", "area", "lamp_kwh", "dry_kwh", "heat_cool_kwh", "left_kwh", "machine_l", "water_lost_l", "care_min", "full"]].round(1).to_string(index=False))
    print("months that reach 800 g:", e[e.goal == "grams"].groupby("site").grams.apply(lambda g: int((g >= 800).sum())).to_dict(), " with best nutrition above 800 g:", e[e.goal == "nutrition with 800 g"].groupby("site").grams.count().to_dict())
    print(T.pivot_table(index=["goal", "light", "yields"], columns=["site", "season"], values="grams").round(0).to_string())
    print(e[e.goal != "nutrition with 800 g"].pivot_table(index=["goal", "site", "month"], values=["grams", "score", "mol", "lamp_kwh", "dry_kwh", "heat_cool_kwh", "left_kwh", "care_min", "vapor"]).round(2).to_string())
    print(e[e.goal == "grams"].groupby("site").full.apply(lambda f: f.value_counts().to_dict()).to_string())
    x = W[W.month.isin([12, 1, 2])]; print(x.pivot_table(index=["site", "month"], columns="yields", values=["grams", "outside_power_kwh"]).round(1).to_string())

    # closed garden (DEC-007, damper shut): the machines catch all vapor and nothing is vented
    cr = []
    for (s, m), cl in climate(closed=True).items():
        r = solve(cl, "exp", goal="grams"); a = keepres[s, m, "grams", "exp", True]
        cr.append(dict(site=s, month=m, grams_vented=a and a["grams"], **({k: r[k] for k in KEYS} if r else {})))
    K = pd.DataFrame(cr).round(2); K.to_csv(HERE / "closed_garden.csv", index=False); print(K.to_string(index=False))

    # what limits it: relax one limit at a time
    more = []; ar = lambda z: dict(area=BASE["area"] | {z: BASE["area"][z] + 1})
    var = {"1 kWh/day more electricity": dict(energy_extra=1), "1 m2 more shelves": ar("shelves"), "1 m2 more sun wall": ar("sun_wall"), "10 min/day more care": dict(labor=40),
           "1 m2 more shelves and 4 min more care": ar("shelves") | dict(labor=34), "10% more drying": dict(drying=BASE["drying"] * 1.1), "12 crops instead of 15": dict(min_crops=12), "no 20% cap": dict(cap=9.0)}
    for city, m in (("Denver", 4), ("Seattle", 4), ("Atlanta", 6)):
        cl = CL[city, m]; b, bg = keepres[city, m, "nutrition", "exp", True], keepres[city, m, "grams", "exp", True]
        if not b: continue
        for k, d in var.items():
            z, zg = solve(cl, o=BASE | d), solve(cl, o=BASE | d, goal="grams"); more.append(dict(site=city, month=m, change=k, score_change=z["score"] - b["score"], best_grams_change=zg["grams"] - bg["grams"], electricity_change=sum(zg[q] - bg[q] for q in ("lamp_kwh", "dry_kwh", "heat_cool_kwh"))))
    M = pd.DataFrame(more).round(3); M.to_csv(HERE / "what_limits_it.csv", index=False); print(M.to_string(index=False))

    # spread: keep the Denver April mixes, draw every yield between low and high; half of the doubt is shared by all crops
    rng = np.random.default_rng(1); sp = {}
    for goal in ("nutrition", "grams"):
        g = rng.triangular(80, 110, 160, 5000); common = rng.triangular(-1, 0, 1, 5000)
        for c, d in keepres["Denver", 4, goal, "exp", True]["mix"].items():
            lo_, ex, hi_ = C.loc[c, ["yield_low", "yield_exp", "yield_high"]].astype(float); u = np.clip((common + rng.triangular(-1, 0, 1, 5000)) / 2 * 1.4, -1, 1); g = g + d["g"] * np.where(u < 0, 1 + u * (1 - lo_ / ex), 1 + u * (hi_ / ex - 1))
        sp[goal] = dict(p10=round(np.percentile(g, 10)), p50=round(np.percentile(g, 50)), p90=round(np.percentile(g, 90)), chance_800=round(float((g >= 800).mean()), 2))
    print("spread, Denver April, g/day:", sp)
    ex = {g_: keepres["Denver", 4, g_, "exp", True] for g_ in ("nutrition", "grams")}
    for g_ in ex: print(g_, json.dumps(ex[g_]))
    hand = dict(lettuce_2m2_14mol_g=[round(28 * float(C.loc["lettuce", k])) for k in ("yield_low", "yield_exp", "yield_high")], brief=[330, 575], lamp_kwh=round(28 / MOLKWH, 2), tomato_kg_m2_year_at_20mol=round(20 * float(C.loc["tomato", "yield_exp"]) * .365, 1))
    print("hand check", hand); json.dump(dict(denver_april=ex, spread=sp, hand_check=hand), open(HERE / "crop_summary.json", "w"), indent=1)


if __name__ == "__main__": main()
