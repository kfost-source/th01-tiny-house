# SPDX-License-Identifier: GPL-3.0-or-later
"""What should spare weight buy: more shelves, more solar, more battery, or a mix? (SYS-013, SYS-014, DEC-021)

Run:  python garden/spare_weight.py      (about 3 minutes; needs _scratch/weather from reports/gate-0/budget_check.py)
Uses the crop program (crop_optimizer.py) and the house model (sim/moisture/house.py) as they are; only their inputs change.
CALCULATED from ASSUMED yields, machines and weights.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path[:0] = [str(HERE), str(ROOT / "sim/moisture")]
import crop_optimizer as C, house as H  # noqa: E402

F, G = (next(k for k in H.OPT if k.startswith(x)) for x in "FG")            # damper shut (water kept), damper in use
LAMP0, SHARE = H.val("garden", "led_efficacy"), H.val("garden", "led_on_canopy")
LAMPS = {"lamps as planned": LAMP0, "better lamps": 3.2}                     # umol/J. Philips GreenPower production module 3.1 sheet, 09/2024: up to 3.5 to 3.6, 1.25 kg per 1.2 m (SOURCED). 3.2 leaves room for whiter light: ASSUMED
KEEP = {"damper in use": G, "damper shut": F}
SHELF_MOL = 17.0                                                             # most light a shelf crop takes, mol/m2/day
FLOOR = 298.0                                                                # winter mode harvest, counted for a month that cannot run 15 crops
SITES = list(H.SITES); PANEL_KW = 0.43; N0 = 8                               # ground panels today
MACHINE = lambda add: (3500.0, 44.0) if add <= 2.5 else (4500.0, 60.0)       # coil cooling W, and L/day: worst day with thirsty plants in this model (machine_check)

# Weight of each step, kg: (low, likely, high). ASSUMED unless noted
KG = dict(
    shelf_m2=(24, 34, 48),       # frame, channels and lamps 20 (the 50 kg of today's 2.5 m2), glass front 4, wet mat 3, plants 2.5, water in channels 1.5, garden water on the road 3
    panel=(14, 17, 21),          # 13.75 with light backing (th01.yaml, 110 kg / 8), anchors and straps 1.9, rack 1, cable 0.5
    third_solar_input=(4, 6, 9), # the inverter has two solar inputs of 17 A and 480 V (EG4 6000XP sheet); a second row of ground panels needs its own charger
    battery_pack=(50, 54, 62),   # 45.2 SOURCED, box share 7.5, cable
    roof_panel=(12, 14, 17),     # only on a longer roof; th01.yaml: 70 kg for five with mounts
    second_mushrooms=(6, 10, 18),    # rack, bags, fan 6; a month of dry straw 4. The straw travels dry (coordinator, 2026-12-24); wet, each batch would weigh 16 more: 1 kg of dry straw a week makes 3 kg wet, about 7 weeks aboard
    leaves_for_roots=(-30, -20, -10),    # 1 m2 of root tray turned into thin leaf trays: 35 kg of wet clay on 1.5 m2 today, thin mats instead
    ceiling_duct=(3, 5, 8),      # garden air to and from the new shelves, which stand over the dosing machine and not in the garden (DEC-022)
    bigger_drier=(12, 20, 35))   # 4.5 instead of 3.5 kW at the coil, only above 2.5 m2 more
HOT0, HOT = 0.9, 0.8             # hot water, kWh a day: first estimate, and what the water study adds until the loop shower is used, 1.7 in all (DEC-023)
HOT_C, HOT_H = (x - HOT0 for x in (C.P["energy_full"]["hot_water"]["value"], H.val("energy_full", "hot_water")))      # what of it the crop program and the house model already count, so that nothing counts twice
FIT, FIT_PANELS = 2.3, 13        # most shelves (fit_check) and ground panels (aisle, 45 mm each) that find a place in floor plan B


def weight(shelf, panels, packs=0, k=1, roof=0, mush=0, swap=0):
    return roof * KG["roof_panel"][k] + mush * KG["second_mushrooms"][k] + swap * KG["leaves_for_roots"][k] + shelf * KG["shelf_m2"][k] + (panels - N0) * KG["panel"][k] + (KG["third_solar_input"][k] if panels > N0 else 0) + packs * KG["battery_pack"][k] + (KG["ceiling_duct"][k] if shelf > 0 else 0) + (KG["bigger_drier"][k] if shelf > 2.5 else 0)


MUSH1 = dict(C.MUSH)


def lamps(eff): H.MOLKWH = C.MOLKWH = eff * SHARE * 3.6


LEVELS = [("rest", (0., 0., 33.)), ("half", (20., 18.75, 33.)), ("full", (40., 37.5, 33.)), ("largest harvest", (56., 52.5, 33.))] + [(f"and {k} m2 of shelves", (56., 52.5, 33. + SHELF_MOL * k)) for k in (2, 4, 6)]
H.PLAN.update(dict(LEVELS))


def climate(a):
    """House model at seven growing levels for one city, lamp and damper; returns the table the crop program wants, month by month."""
    s, lamp, keep, big = a; lamps(LAMPS[lamp]); A = H.A | dict(hp_evap_w=4500. if big else 3500.); out = {}
    M = {n: H.monthly(H.simulate(s, n, KEEP[keep], a=A), s) for n, _ in LEVELS}
    ground = H.val("power", "solar_efficiency") * PANEL_KW                    # kWh a day for each kWh/m2 on the tilted panel
    d = H.weather(s); tilt, flat = (d[c].groupby(d.month).sum() / (d.groupby("month").size() / 24) / 1000 for c in ("tilt50", "flat")); sun = H.crop_sun(s)
    for m in range(1, 13):
        q = [M[n].loc[m] for n, _ in LEVELS]
        out[m] = dict(sun_wall=float(sun[0][m]), root_trays=float(sun[1][m]), shelves=0.0, microgreens=0.0, light=[sum(p) for _, p in LEVELS], kwh=[float(x.dry_kwh + x.cool_kwh + x.heat_kwh + x.fan_kwh) for x in q],
                      caught=[float(x.caught_l) for x in q], pv=float(q[0].solar_kwh) / C.LF - float(q[0].frost_kwh), panel=float(ground * tilt[m]) / C.LF, roof_panel=float(ground * flat[m]) / C.LF, winter=0.0)
    return a, out


def run(cl, lamp, shelf, panels, care, goal="grams", case="exp", min_g=0.0, roof=0, mush=0, swap=0, hot=HOT, guard=True, relax={}):
    """One city and month. care: minutes a day. No crop above 20% of the area, as the brief asks, so the cap grows with the garden."""
    lamps(LAMPS[lamp]); C.MUSH.update({k: v * (1 + mush) for k, v in MUSH1.items()})        # mush: a second batch of 1 kg of dry straw a week, 4 min and 0.2 kWh a day (ASSUMED)
    o = C.BASE | dict(area=C.BASE["area"] | {"shelves": 2.0 + shelf + swap, "root_trays": 1.5 - swap}, labor=care, mushroom_labor=4.0 * (1 + mush), energy_extra=-0.2 * mush - (hot - HOT_C), cap=0.2 * (6 + shelf), drying=MACHINE(shelf)[1]) | relax
    if swap and guard:                                                          # smaller root trays must not cost roots, fruiting crops or legumes: each keeps the light it gets with the full trays, as far as they hold it
        a = run(cl, lamp, shelf, panels, care, roof=roof, mush=mush, hot=hot, case=case, relax={k: v for k, v in relax.items() if k != "area"})
        if a:
            x = {c: q for c, q in a["mix"].items() if C.C.group[c] in ("roots", "fruiting", "legumes")}; tray = sum(q["m2"] for c, q in x.items() if C.C.zone[c] == "root_trays")
            o["least"] = {c: .97 * q["mol"] * (min(1.0, o["area"]["root_trays"] / tray) if C.C.zone[c] == "root_trays" else 1.0) for c, q in x.items()}
    cl = cl | dict(pv=cl["pv"] + (panels - N0) * cl["panel"] + roof * cl["roof_panel"]); r = C.solve(cl, case, o, goal=goal, min_g=min_g)
    return r if r or "least" not in o else C.solve(cl, case, {k: v for k, v in o.items() if k != "least"}, goal=goal, min_g=min_g)          # better fewer roots than no full garden at all


def job(a):
    T, lamp, keep, shelf, panels, care = a; rows = []
    for s in SITES:
        for m in range(1, 13):
            r = run(T[s, lamp, keep, shelf > 2.5][m], lamp, shelf, panels, 30.0 + care * shelf)
            rows.append(dict(lamps=lamp, garden=keep, shelf_m2=shelf, panels=panels, care="30 min" if care == 0 else "4 min more per m2", site=s, month=m, season=C.SEAS.get(m, "spring_fall"), kg=weight(shelf, panels), runs=r is not None, grams=r["grams"] if r else FLOOR,
                             **({k: r[k] for k in ("score", "crops", "area", "mol", "lamp_kwh", "climate_kwh", "left_kwh", "vapor", "machine_l", "care_min", "full")} if r else {})))
    return rows


def low_weight():
    """Month averages for small steps: shelves, ground panels, roof panels on a longer roof, a second batch of mushrooms, leaves in part of the root trays."""
    return [(a, n, r, u, w) for a in (0, .5, 1, 1.275, 1.5, 2, 2.3) for n in range(8, 14) for r in (0, 1, 2) for u in (0, 1) for w in (0, .5)]


def low_job(a):
    T, (add, n, roof, mush, swap) = a; g = []
    for s in SITES:
        for m in range(1, 13):
            r = run(T[s, "better lamps", "damper in use", False][m], "better lamps", add, n, 30 + 4 * add + 4 * mush, roof=roof, mush=mush, swap=swap); g.append(r["grams"] if r else FLOOR + 110 * mush)
    return dict(shelf_m2=add, panels=n, roof_panels=roof, second_mushrooms=mush, leaves_for_roots=swap, kg=weight(add, n, roof=roof, mush=mush, swap=swap), grams=np.mean(g))


def fit_check():
    """Puts the new shelves into floor plan B and runs the layout study's own checks: one unit where the desk stands, one over the dosing machine."""
    K = H.K; p = K.C["plans"][K.CHOSEN]["boxes"]; old = dict(p)
    try:
        d = p.pop("desk"); m = p["dosing machine"]["box"]
        p["shelves at the desk place"] = dict(box=[*d["box"][:4], 100, 2140], kind="garden", kg=d["kg"], front=["far", 600])          # keeps the desk's kilos, so that the mass check still adds up
        p["shelves over the machine"] = dict(box=[m[0], m[1], m[2] + 40, m[3], 1500, 2316], kind="living", front=["sun", 700])          # 310 mm free over the machine; no floor of its own
        r = K.check(K.CHOSEN); area = {n: k * (b[1] - b[0]) * (b[3] - b[2] - 40) / 1e6 for n, k in (("shelves at the desk place", 5), ("shelves over the machine", 2)) for b in (p[n]["box"],)}
    finally: p.clear(); p.update(old)
    return dict(misses=r["misses"], new_shelves_m2=area, garden_floor_share=r["garden_floor_share"], passage_mm=r["passage_mm"], machine_can_leave=r["machine_can_leave"], aisle_mm=r["aisle_at_machine"],
                panels_in_the_aisle=int((r["aisle_at_machine"] - 100) // (K.C["panel_stack"][1] / 8)))


def machine_check():
    """Largest garden with thirsty plants (0.20 L per mole): does the machine keep up?"""
    rows = []; lamps(LAMPS["better lamps"])
    for add, w in ((0, 2800.), (0, 3500.), (2.3, 3500.), (4, 3500.), (4, 4500.)):
        H.PLAN["x"] = (56., 52.5, 33. + SHELF_MOL * add)
        for s in SITES:
            r = H.simulate(s, "x", F, a=H.A | dict(hp_evap_w=w, vapor_l_mol=.20)); d = (r.cond_garden + r.cond_room).groupby(r.day).sum()
            rows.append(dict(shelf_m2=add, coil_kw=w / 1000, site=s, worst_day_l=d.max(), rh_ok_pct=r.rh_room.between(.4, .6).mean() * 100, garden_over80_pct=(r.rh_garden > .8).mean() * 100, over26_pct=(r.t_room > 26).mean() * 100))
    return pd.DataFrame(rows).round(1)


def main():
    pd.set_option("display.width", 250, "display.max_columns", 40, "display.max_rows", 400)
    X = fit_check(); print(json.dumps(X, indent=1)); json.dump(X, open(HERE / "spare_weight_fit.json", "w"), indent=1)
    MC = machine_check(); MC.to_csv(HERE / "spare_weight_machine.csv", index=False); print(MC.pivot_table(index=["shelf_m2", "coil_kw"], values=["worst_day_l", "rh_ok_pct", "garden_over80_pct", "over26_pct"], aggfunc=["min", "max"]).to_string())
    with ProcessPoolExecutor(8) as ex:
        T = {k: v for k, v in ex.map(climate, [(s, l, k, b) for s in SITES for l in LAMPS for k in KEEP for b in (False, True)])}
        grid = [(T, l, k, a, n, c) for l in LAMPS for k in KEEP for a in (0, .5, 1, 1.5, 2, 2.3, 3, 4, 6) for n in (8, 9, 10, 11, 12, 13, 16, 20) for c in ((0, 4) if a else (0,))]
        R = pd.DataFrame([r for x in ex.map(job, grid, chunksize=2) for r in x])
        L = pd.DataFrame(list(ex.map(low_job, [(T, x) for x in low_weight()], chunksize=4))).round(1); L.to_csv(HERE / "spare_weight_small.csv", index=False)
    R.round(3).to_csv(ROOT / "_scratch/spare_weight_months.csv", index=False)      # 6 MB, not kept in the repository
    for w in (0, 40, 60, 79, 95, 120, 175, 215):
        for f, lab in ((L.roof_panels == 0, "present roof"), (L.roof_panels <= 1, "one more roof panel"), (L.roof_panels <= 2, "two")):
            for g in (0, 1):
                q = L[f & (L.kg <= w) & (L.leaves_for_roots <= g)]; print(w, "kg,", lab, ", root trays may shrink" if g else "", "|", q.loc[q.grams.idxmax()].to_dict())
    K = ["lamps", "garden", "care", "shelf_m2", "panels", "kg"]
    S = R.groupby(K).agg(grams=("grams", "mean"), months_run=("runs", "sum"), months_800=("grams", lambda g: int((g >= 800).sum())), care_min=("care_min", "mean")).reset_index().round(1); S.to_csv(HERE / "spare_weight_options.csv", index=False)
    for l in LAMPS:
        for c in S.care.unique(): print("\n", l, "| damper in use |", c); print(S[(S.lamps == l) & (S.garden == "damper in use") & (S.care == c)].pivot(index="shelf_m2", columns="panels", values="grams").round(0).to_string())
    print(S[(S.shelf_m2 == 0) & (S.panels == 8)].to_string())


if __name__ == "__main__": main()
