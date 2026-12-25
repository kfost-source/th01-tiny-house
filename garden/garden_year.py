# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden's year: harvest by crop, zone and season (VT-21), a 52-week calendar for each study city and a menu check. (SYS-013, SYS-014)

Run:  python garden/garden_year.py      (about 1 minute; needs pandas, SciPy, numba, pvlib and matplotlib, no weather download)
No crop model of its own. The mixes come from garden/spare_weight.py, unchanged; the grams of each city and month from garden/spare_weight_days.csv
and spare_weight_range.csv (DEC-021). If garden/spare_weight_mix.csv exists (asked of the food study), it is used instead of solving the mixes again.
What this file adds is time: when to sow, when a plot is ready, and what a rest in winter costs. CALCULATED from ASSUMED yields and growing times."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; OUT = HERE / "year"; sys.path.insert(0, str(HERE))
CASE, KEEP = "4 and a sixth roof panel", "damper in use"                       # the plan of DEC-021
S = pd.read_csv(HERE / "crop_calendar.csv").set_index("crop"); C = pd.read_csv(HERE / "crops.csv").set_index("crop")
SEASON = {12: "winter", 1: "winter", 2: "winter", 3: "spring", 4: "spring", 5: "spring", 6: "summer", 7: "summer", 8: "summer", 9: "autumn", 10: "autumn", 11: "autumn"}
SITES = ["Denver", "Phoenix", "Atlanta", "Minneapolis", "Seattle"]
BAG = dict(first=40, last=49)                                                  # days from filling a straw bag to its first flush and to the end. First flush on straw alone after 40.0 days (35.3 with half spent straw mixed in): SOURCED PMC7253906, table 2; end: seven weeks aboard, garden/spare_weight.py
BUY = dict(soy_drink=1200.0, baby_carrot=130.0, pepper=80.0)                   # bought each day for two, g; the soy drink fortified, per 100 g in SOY: SOURCED foodstruct.com copy of USDA data
SOY = dict(kcal=33, protein_g=2.9, calcium_mg=124, potassium_mg=120)
TRAY_M2, SEED = 0.13, dict(pea_shoot=150.0, radish_microgreen=42.0)            # one 10 x 20 in tray; grams of dry seed a tray, SOURCED Utah State University
RESTART = 14                                                                   # days between plots of one crop after a start or a winter rest, at most; empty beds cost more than uneven picking. ASSUMED
TURN = 14                                                                      # a plot that would get less than this many days of harvest before a winter rest is not planted
CELL = dict(small=25e-4, big=100e-4)                                           # m2 a seedling needs: leaves 5 x 5 cm, fruiting and root crops 10 x 10 cm. ASSUMED


def books():
    d = pd.read_csv(HERE / "spare_weight_days.csv"); d = d[(d["case"] == CASE) & (d.garden == KEEP)].set_index(["site", "month"])
    r = pd.read_csv(HERE / "spare_weight_range.csv"); r = r[r["case"] == CASE].set_index(["site", "month"])[["low", "exp", "high"]]
    return d, r


def one(k):
    import spare_weight as W
    cl = W.C.climate()[k]; q = pd.read_csv(ROOT / "reports/gate-0/climate_monthly.csv").set_index(["site", "month"])
    cl = cl | dict(panel=0.0, roof_panel=float(W.H.val("power", "solar_efficiency") * W.PANEL_KW * q.sun_flat_kwh_m2[k]) / W.C.LF)
    full = W.run(cl, "better lamps", 0, W.N0, 34, roof=1, mush=1, swap=.5); W.C.MUSH.update(W.MUSH1)
    rest = W.C.solve(cl, "exp", W.C.WINTER, goal="grams", grid=True, winter=True, extra=False); return k, full, rest


def mixes(d):
    """Area and grams of each crop in each city and month."""
    f = HERE / "spare_weight_mix.csv"
    if f.exists():
        m = pd.read_csv(f); m = m[m["case"] == CASE] if "case" in m else m; return m.rename(columns=dict(g_exp="g"))[["site", "month", "crop", "m2", "g"]], "the food study's own export"
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: R = {k: (a, b) for k, a, b in ex.map(one, list(d.index), chunksize=5)}
    return pd.DataFrame([dict(site=k[0], month=k[1], crop=c, m2=x["m2"], g=x["g"]) for k, (a, b) in R.items() for c, x in (a if d.runs[k] else b)["mix"].items()]), "spare_weight.run() on the stored climate tables"


def vt21(mix, d, r):
    """Steady harvest by crop: the mix scaled to the food study's own total for that city and month, dark spells taken off, for low, expected and high yields."""
    rows = []
    for (s, m), q in mix.groupby(["site", "month"]):
        for y in ("low", "exp", "high"):
            mush = {"low": 160.0, "exp": 220.0, "high": 320.0}[y]; g = q.g * (C.loc[q.crop, f"yield_{y}"] / C.loc[q.crop, "yield_exp"]).values; k = (r.loc[(s, m), y] - mush) / g.sum()
            rows += [dict(site=s, month=m, season=SEASON[m], full_garden=bool(d.runs[s, m]), zone=C.zone[c], crop=c, yields=y, g_day=x * k) for c, x in zip(q.crop, g)]
            rows.append(dict(site=s, month=m, season=SEASON[m], full_garden=bool(d.runs[s, m]), zone="mushrooms", crop="oyster_mushroom", yields=y, g_day=mush))
    return pd.DataFrame(rows)


def month_of(day): return (np.datetime64("2027-01-01") + np.timedelta64(int(day) % 365, "D")).astype("datetime64[M]").astype(int) % 12 + 1


MONTH = np.array([month_of(i) for i in range(365)])


def year(s, mix, V, d, start=0, years=3):
    """Plots of one city, day by day. A plot's harvest is what its bed days earn at the food study's grams per m2 and day, handed over in its harvest window.
    Returns grams per day and crop, and the list of tasks."""
    q = mix[mix.site == s].pivot(index="crop", columns="month", values="m2").fillna(0); g = V[(V.site == s) & (V.yields == "exp")].pivot(index="crop", columns="month", values="g_day").fillna(0)
    full = np.array([bool(d.runs[s, m]) for m in range(1, 13)]); n = 365 * years; H, tasks = {}, []; wmix = ~full
    use = lambda c, mm: [m for m in mm if q.loc[c, m] > 0]
    area, rate = (pd.DataFrame(0.0, q.index, range(1, 13)) for _ in range(2))
    for c in q.index:                                                           # beds cannot change every month as the mixes do: each crop keeps its mean area through the full-garden months, and another through winter mode
        for sel in (full, wmix):
            mm = [m for m in range(1, 13) if sel[m - 1]]
            if mm and use(c, mm):
                rr = np.mean([g.loc[c, m] / q.loc[c, m] for m in use(c, mm)]); area.loc[c, mm] = q.loc[c, mm].mean(); rate.loc[c, mm] = [g.loc[c, m] / q.loc[c, m] if q.loc[c, m] > 0 else rr for m in mm]
    rate = rate * (g.drop("oyster_mushroom").sum() / (area * rate).sum())       # lamps dimmed or raised together, so that the beds of a month never earn more than the food study's total for it
    for c in q.index:
        z = S.loc[c]; h = np.zeros(n); first, win, plots = int(z.first_harvest_days), int(z.harvest_days), int(z.plots); cyc = first + win; A, Q = area.loc[c].to_dict(), rate.loc[c].to_dict(); gap = min(cyc / plots, RESTART)
        for p in range(plots):
            t = start + int(round(p * gap)); rested = False
            while t < n:
                m0 = MONTH[t % 365]
                if A[m0] <= 0: t += 1; rested = True; continue
                if rested: t += int(round(p * gap)); rested = False; continue
                end = next((u for u in range(t, min(t + cyc, n + cyc)) if A[MONTH[u % 365]] <= 0), t + cyc)
                if end - t < first + min(win, TURN) and end < t + cyc: t = end; continue
                a = A[m0] / plots; grams = sum(Q[MONTH[u % 365]] * a for u in range(t, end)); w0, w1 = t + first, end
                for u in range(w0, min(w1, n)): h[u] += grams / (w1 - w0)
                tasks.append(dict(site=s, crop=c, plot=p + 1, m2=a, sow=t - int(z.nursery_days), bed=t, harvest_from=w0, harvest_to=w1 - 1, g=grams, plants=0 if z.loop == "water" else max(1, int(np.ceil(a * z.plants_m2 - 1e-9))), seed_g=a / TRAY_M2 * SEED.get(c, 0)))
                t = end
        H[c] = h
    m = np.zeros(n)
    for t in range(start, n, 7):                                                # two bags of 1 kg of dry straw a week, together 220 g a day once running
        for u in range(t + BAG["first"], min(t + BAG["last"], n)): m[u] += 7 * 220 / (BAG["last"] - BAG["first"])
    H["oyster_mushroom"] = m
    return pd.DataFrame(H), pd.DataFrame(tasks)


def nursery(T):
    """Most seedlings waiting at once, and the area they need."""
    a = np.zeros(365 * 3 + 60); n = np.zeros_like(a)
    for x in T.itertuples():
        cell = CELL["small"] if S.loop[x.crop] == "leaves" else CELL["big"]
        for u in range(max(0, x.sow), x.bed): a[u] += x.plants * cell; n[u] += x.plants
    return a[365:730].max(), n[365:730].max()


def menu(V):
    """Share of two adults' daily needs: garden, dry store, both, and both with the bought food. Losses in cooking are not taken off.
    The crop program counts pea shoots as edible pods (60 mg of vitamin C in 100 g); 'careful' counts them as sprouted peas (10.4 mg, no vitamin A listed)."""
    import crop_optimizer as K
    D = pd.read_csv(HERE / "dry_store.csv").set_index("food"); need = pd.Series(K.NEED); rows = []
    fo = {c: K.food(c) for c in K.C.index} | dict(oyster_mushroom=K.N.loc["oyster_mushroom", list(need.index)].astype(float) / 100)
    raw = lambda f: K.N.loc[f, list(need.index)].astype(float).fillna(0) / 100
    bought = pd.Series(SOY).reindex(need.index).fillna(0) / 100 * BUY["soy_drink"] + raw("baby_carrot") * BUY["baby_carrot"] + raw("pepper") * BUY["pepper"]
    store = (D[list(need.index)].mul(D.g_day, axis=0) / 100).sum()
    V = V[V.yields == "exp"]; cases = {"full garden": V.full_garden, "winter mode": ~V.full_garden}; months = V.groupby("full_garden")[["site", "month"]].apply(lambda x: len(x.drop_duplicates()))
    for name, sel in cases.items():
        g = V[sel].groupby("crop").g_day.sum() / months[name == "full garden"]
        for w in (True, False):
            x = g if w else g.drop("oyster_mushroom"); got = sum(fo[c] * k for c, k in x.items())
            low = got + (raw("pea_shoot") - fo["pea_shoot"]) * x["pea_shoot"]; dry = D.g_day.sum(); shop = sum(BUY.values())
            for part, v, grams in (("garden", got, x.sum()), ("dry store", store, dry), ("both", got + store, x.sum() + dry), ("both, careful", low + store, x.sum() + dry), ("with bought food, careful", low + store + bought, x.sum() + dry + shop)):
                rows.append(dict(case=name, mushrooms="with" if w else "without", part=part, grams=grams, **(v / need).round(3)))
    return pd.DataFrame(rows)


GROUPS = dict(leaves=["lettuce", "chard", "kale", "spinach", "basil", "parsley", "green_onion"], fruiting=["cucumber", "tomato", "pepper", "climbing_bean", "strawberry"], roots=["potato", "sweet_potato", "beet", "radish"], microgreens=["pea_shoot", "radish_microgreen"], mushrooms=["oyster_mushroom"])
SIX = dict(leaves=["lettuce", "chard", "kale", "spinach"], herbs=["basil", "parsley", "green_onion"], fruiting=["cucumber", "tomato", "pepper", "strawberry"], roots=["potato", "sweet_potato", "beet", "radish", "baby_carrot"], legumes=["climbing_bean", "bush_pea", "pea_shoot"])  # groups of SYS-013; mushrooms are the sixth
NAME = lambda c: c.replace("_", " ")
OFTEN = ("lettuce", "pea_shoot", "radish_microgreen", "radish")                 # sown so often that a rhythm says more than a list


def page(s, T, wk, live, d):
    """The city's calendar as a page a person can hang up."""
    t = T[(T.harvest_to >= 365) & (T.sow < 730)]; day = lambda i: (np.datetime64("2027-01-01") + np.timedelta64(int(i), "D")).astype(object).strftime("%-d %b") if sys.platform != "win32" else (np.datetime64("2027-01-01") + np.timedelta64(int(i), "D")).astype(object).strftime("%#d %b")
    rest = [m for m in range(1, 13) if not d.runs[s, m]]; L = [f"# {s}: planting and harvest calendar", "", "Made by `garden/garden_year.py`; do not edit by hand. CALCULATED from ASSUMED yields and growing times, not grown. A settled year, no moves. How to read it: [calendar.md](../calendar.md).", ""]
    if rest: L += ["**Winter mode in " + ", ".join(np.datetime64(f"2027-{m:02d}").astype(object).strftime("%B") for m in rest) + ":** fruiting and root crops rest; lettuce, chard, basil, microgreens and mushrooms go on.", ""]
    spans = [("full garden", [m for m in range(1, 13) if m not in rest])] + ([("winter mode", rest)] if rest else []); L += ["| Again and again | " + " | ".join(n for n, _ in spans) + " |", "| --- |" + " --- |" * len(spans)]
    rows = {}
    for n_, mm in spans:
        days = sum((MONTH == m).sum() for m in mm)
        for c in OFTEN:
            q = t[(t.crop == c) & (t.bed >= 365) & (t.bed < 730) & t.bed.map(lambda b: MONTH[b % 365] in mm)]
            if len(q) == 0: rows.setdefault(NAME(c), []).append("none"); continue
            if S.loop[c] == "water": x = q.seed_g.sum() / SEED[c]; rows.setdefault(NAME(c), []).append(f"a tray ({SEED[c]:.0f} g of seed) every {days / x:.0f} days")
            else: rows.setdefault(NAME(c), []).append(f"about {q.plants.sum() / days * 7:.0f} plants a week")
        rows.setdefault("mushrooms, if chosen", []).append("two bags a week, 1 kg of dry straw each")
    L += [f"| {k} | " + " | ".join(v) + " |" for k, v in rows.items()] + ["", "| Week | From | Sow in the nursery | Plant into the garden | First picking | Crops alive | g/day | Without mushrooms |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    r = t[~t.crop.isin(OFTEN)]; cell = lambda q: ", ".join(f"{NAME(c)} {int(n)}" for c, n in q.groupby("crop", sort=False).plants.sum().items()) or "-"
    for w in range(1, 53):
        a, b = 365 + 7 * (w - 1), 365 + (7 * w if w < 52 else 365); x = lambda col: r[(r[col] >= a) & (r[col] < b)]
        sow = x("sow"); sow = sow[sow.sow < sow.bed]; bed = x("bed"); first = ", ".join(NAME(c) for c in x("harvest_from").crop.unique()) or "-"; g = wk.loc[w]
        L.append(f"| {w} | {day(7 * (w - 1))} | {cell(sow)} | {cell(bed)} | {first} | {live[7 * (w - 1)]} | {g.sum():.0f} | {g.sum() - g.oyster_mushroom:.0f} |")
    (OUT / f"calendar-{s.lower()}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def picture(P):
    """Weekly harvest by food group, two cities: one that grows all year and one that rests in winter."""
    import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"; import matplotlib.pyplot as plt
    col = dict(leaves="#257de0", fruiting="#f47230", roots="#00b894", microgreens="#f2a600", mushrooms="#ee7fac"); fig, ax = plt.subplots(1, 2, figsize=(12, 4.8), sharey=True, facecolor="#ffffff")
    for x, s in zip(ax, ("Denver", "Minneapolis")):
        b = np.zeros(52); x.set_facecolor("#ffffff")
        for k, cs in GROUPS.items():
            y = P[s].reindex(columns=cs).fillna(0).sum(axis=1).values; x.bar(np.arange(1, 53), y, bottom=b, width=.86, color=col[k], label=k, edgecolor="#ffffff", linewidth=.6); b += y
        x.axhline(800, color="#52514e", lw=1, ls=(0, (4, 3))); x.set_ylim(0, 1000); x.text(52.4, 905, "- - goal of the brief at full growing, 800", ha="right", va="bottom", fontsize=9, color="#52514e")
        x.set_title(s, loc="left", fontsize=13, color="#0b0b0b"); x.set_xlabel("week of the year", color="#52514e"); x.set_xlim(0, 53); x.tick_params(colors="#52514e", length=0)
        for z in ("top", "right", "left"): x.spines[z].set_visible(False)
        x.grid(axis="y", color="#e1e0d9", lw=.7); x.set_axisbelow(True)
    ax[0].set_ylabel("fresh food for two people, g/day", color="#52514e"); h, l = ax[0].get_legend_handles_labels(); fig.legend(h[::-1], l[::-1], loc="upper right", ncol=5, frameon=False, fontsize=10)
    fig.text(.01, .01, "CALCULATED from assumed yields, nothing grown yet. Settled year, no moves. Expected yields.", fontsize=9, color="#52514e"); fig.tight_layout(rect=(0, .04, 1, .93)); fig.savefig(OUT / "harvest-by-week.svg", metadata={"Date": None}); plt.close(fig)


def recipes():
    """Strength of each loop with the dosing machine's own stocks, and the lamp light that each zone needs on top of the sun."""
    # mmol in 1 mL of stock A, B and C together, from the machine's stock list (v3/calcs/v3_stock_packs.py, 3.11.0); its rule of 0.144 + 0.072 + 0.132 mS/cm for 1 mL/L of each
    ion = dict(N=(2.44, 14.007), P=(.228, 30.974), K=(1.228, 39.098), Ca=(.6, 40.078), Mg=(.242, 24.305), S=(.242, 32.06), Fe=(.004, 55.845)); R = []
    for loop, ec in (("leaves", 1.6), ("fruit", 2.0), ("roots", 1.8), ("seedlings", 1.0)):
        ml = ec / .348; R.append(dict(loop=loop, ec_ms_cm=ec, ml_per_l_of_each_stock=round(ml, 2), **{f"{k}_mg_l": round(ml * a * b, 1) for k, (a, b) in ion.items()}))
    pd.DataFrame(R).to_csv(OUT / "nutrients.csv", index=False)
    D = pd.read_csv(ROOT / "sim/daylight/layout_crop_light.csv"); D = D[(D.layout == "B front bath") & (D.shades == "managed shades")]; D["season"] = D.month.map(SEASON)
    q = D.groupby(["site", "season"], sort=False)[["vines_mol", "trays_mol"]].mean(); q["lamp_sun_wall"] = (20 - q.vines_mol).clip(lower=0); q["lamp_root_trays"] = (25 - q.trays_mol).clip(lower=0); q["umol_s_sun_wall_16h"] = q.lamp_sun_wall / 16 / .0036; q["umol_s_root_trays_12h"] = q.lamp_root_trays / 12 / .0036; q.round(1).to_csv(OUT / "lamp_light.csv")
    return pd.DataFrame(R), q.round(1)


def main():
    pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 400); OUT.mkdir(exist_ok=True)
    d, r = books(); mix, src = mixes(d); print("mixes:", src); mix.round(3).to_csv(OUT / "mix.csv", index=False)
    chk = mix.groupby(["site", "month"]).g.sum() + 220; k = (chk / d.grams_month_average - 1) * 100; print("mix total against the food study, month averages, %:", k.min().round(1), "to", k.max().round(1))
    V = vt21(mix, d, r); days = pd.Series({m: int((MONTH == m).sum()) for m in range(1, 13)}); V["days"] = V.month.map(days); V["g"] = V.g_day * V.days
    n = V.drop_duplicates(["site", "month"]).groupby(["site", "season"]).days.sum(); A = V.groupby(["site", "season", "zone", "crop", "yields"], sort=False).g.sum().unstack("yields"); A = A.div(A.index.map(lambda i: n[i[0], i[1]]).values, axis=0)
    A.round(1).reset_index().to_csv(OUT / "vt21_crops.csv", index=False)
    Z = A.groupby(["site", "season", "zone"], sort=False).sum(); T = A.groupby(["site", "season"], sort=False).sum(); print(Z.xs("Denver").round(0).to_string()); print(T.round(0).to_string())
    B = A.drop("oyster_mushroom", level="crop").groupby(["site", "season"], sort=False).sum(); pd.concat([T, B.add_suffix("_without_mushrooms")], axis=1).round(0).to_csv(OUT / "vt21_seasons.csv")
    allc = V.groupby(["zone", "crop", "yields"]).g.sum().unstack("yields") / (5 * 365); print(allc.round(1).to_string()); allc.round(2).to_csv(OUT / "vt21_mean.csv")
    W, X, L, P = [], [], [], {}
    for s in SITES:
        h, T0 = year(s, mix, V, d); t = T0; y = h.iloc[365:730].reset_index(drop=True); steady = V[(V.site == s) & (V.yields == "exp")].g.sum() / 365
        wk = y.groupby(np.minimum(np.arange(365) // 7, 51)).mean(); wk.index += 1; wk.index.name = "week"; a = wk.reset_index().melt("week", var_name="crop", value_name="g_day"); a.insert(0, "site", s); W.append(a[a.g_day > 0.05]); t = t[(t.harvest_to >= 365) & (t.bed < 730)].copy()
        for col in ("sow", "bed", "harvest_from", "harvest_to"): t[f"{col}_week"] = np.minimum((t[col] - 365) % 365 // 7, 51) + 1
        X.append(t); na, nn = nursery(T0); tot = wk.sum(axis=1); eat = (wk.drop(columns="oyster_mushroom") > 0).sum(axis=1)
        h1, t1 = year(s, mix, V, d, start=59); b = h1.sum(axis=1).values                             # first year, starting empty on 1 March
        live = np.zeros(365, int); six = {k: np.zeros(365, bool) for k in SIX}
        for c in t.crop.unique():
            on = np.zeros(365 * 3 + 400, bool)
            for x in t[t.crop == c].itertuples(): on[max(0, x.bed):x.harvest_to + 1] = True
            live += on[365:730]
            for k, cs in SIX.items():
                if c in cs: six[k] |= on[365:730]
        weeks = range(63, 304, 7); good = [live[u] + 1 >= 15 and all(v[u] for v in six.values()) for u in weeks]     # SYS-013: one count a week from March to October, mushrooms as the 15th crop and the sixth group
        page(s, T0, wk, live, d); P[s] = wk
        L.append(dict(site=s, steady=steady, calendar=y.sum().sum() / 365, without_mushrooms=y.drop(columns="oyster_mushroom").sum().sum() / 365, worst_week=tot.min(), worst_week_no=int(tot.idxmin()), best_week=tot.max(), worst_week_without=wk.drop(columns="oyster_mushroom").sum(axis=1).min(), crops_picked_min=int(eat.min()), crops_picked_mean=eat.mean(),
                      crops_alive_min=int(live.min()), sys013_counts=len(good), sys013_counts_met=int(sum(good)), crops_least_mar_oct=int(min(live[u] for u in weeks)), leanest_month_without=int(y.drop(columns="oyster_mushroom").sum(axis=1).groupby(MONTH).mean().idxmin()), five_groups_all_year=int(sum(all(v[u] for v in six.values()) for u in range(0, 364, 7))), mar_oct=y.sum(axis=1)[59:304].mean(), nov_feb=pd.concat([y.sum(axis=1)[:59], y.sum(axis=1)[304:]]).mean(), nursery_m2=na, seedlings=int(nn), pea_seed_kg=t[(t.crop == "pea_shoot") & (t.bed >= 365)].seed_g.sum() / 1000, radish_seed_kg=t[(t.crop == "radish_microgreen") & (t.bed >= 365)].seed_g.sum() / 1000,
                      start_weeks_1_4=b[59:87].mean(), weeks_5_8=b[87:115].mean(), weeks_9_12=b[115:143].mean(), weeks_13_16=b[143:171].mean(), weeks_17_26=b[171:241].mean()))
    pd.concat(W).round(1).to_csv(OUT / "weeks.csv", index=False); X = pd.concat(X)
    X[["site", "crop", "plot", "m2", "plants", "seed_g", "sow_week", "bed_week", "harvest_from_week", "harvest_to_week", "g"]].round(3).to_csv(OUT / "plots.csv", index=False)
    L = pd.DataFrame(L).set_index("site").round(2); L.to_csv(OUT / "calendar_check.csv"); print(L.T.to_string())
    picture(P); N, Q = recipes(); print(N.to_string()); print(Q.to_string())
    M = menu(V); M.to_csv(OUT / "menu.csv", index=False); print(M.round(2).T.to_string())


if __name__ == "__main__": main()
