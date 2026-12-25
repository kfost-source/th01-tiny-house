# SPDX-License-Identifier: GPL-3.0-or-later
"""Days a year off the grid that ground panels win, and what a day costs. SIMULATED hour by hour with a small battery balance, fitted to the whole-house
twin's days in 15 cases (six roof panels; eight ground panels every day; the same on dry days only) and used only to read between them. The twin's rerun with these boards (sim/twin/boards.csv on gate5/digital-twin) is what the report uses.
Run: python3 electronics/ground-panels/worth.py [file.csv.gz]   (writes worth.md; with a name also the hourly output of one board, for the twin)"""
import gzip, importlib.util, pathlib, sys
import numpy as np
from scipy.optimize import differential_evolution

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    s = importlib.util.spec_from_file_location("gp_" + name, HERE / f"{name}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


D, W = _load("dry_grass"), _load("wet"); CITY = list(D.PLACE); P, M, I = W.P, W.M, W.I
# Twin, days a year normal / saving / hookup, 27 kWh, no garden, water valves at 0.24. SIMULATED there, 2026-12-25 04:33 UTC
TWIN = {"six": [(192, 65, 108), (90, 108, 168), (122, 67, 177), (121, 143, 102), (75, 151, 140)], "eight": [(295, 42, 29), (229, 40, 96), (231, 53, 81), (361, 4, 0), (322, 36, 7)],
        "dry": [(283, 45, 37), (130, 87, 149), (130, 64, 172), (348, 16, 1), (116, 142, 107)]}
KWH, LOW, SAVE, BACK = 27.0, .20, .50, .65          # S  the twin's: hookup under a fifth, saving mode under half, normal again over 65%
ROOF_KW, PR, TILT = 2.58, .78, 30                   # S  six panels of 430 W, flat; share that arrives (electrical); tilt of the ground boards in the twin
AC_SHARE = .75                                      # A  share of the use on the 120 V side
INV = I["eff"]["inverter"]; DIRT = .93              # A  dirt, mismatch, heat beyond the volts: as in the 78%


def sun(c, tilt): return D.on(WX[c], tilt) / 1000


def board_ac(key, g, T, lead="house"):
    """W on the 120 V side from one board. g in kW/m2, T outdoors. Current goes with the sun; over the converter's limit the panel moves up its curve."""
    p = P[key]; cell = T + 28 * g; hot = 1 - .0038 * (cell - 25); imp = p["imp"] * g; a = np.minimum(imp, M["amax"]); vt = 1 - p["tc"] * (cell - 25)
    v = vt * (p["vmp"] + (p["voc"] - p["vmp"]) * np.where(imp > 0, (imp - a) / np.maximum(imp, 1e-9), 0)); w = np.minimum(p["w"] * g * hot, a * v) * DIRT
    ohm = I["wire"]["dc6" if P[key]["imp"] > 12 else "dc4"]["ohm_km"]; loss = 2 * I["lead_m"] * ohm / 1000 * a / np.maximum(v, 1)
    return np.minimum(M["w"], np.clip(w * (1 - loss), 0, None) * I["eff"]["micro"]) * (v * (1 - loss) > M["vmin"])


def run(par, dc, ac=None, months=None):
    """Days a year (normal, saving, hookup) for many cases at once. par[..., k]: base use kWh a day; kWh a day for each kelvin under 15 C and over 22 C; what saving mode leaves of it;
    share of the 27 kWh that counts, because one half empties first. dc, ac: kW from the ground, [hour, case, city]. par: [..., city, 5]. Gives [3, ..., case, city]."""
    par = np.asarray(par)[..., None, :, :]; base, cold, hot, left, part = np.moveaxis(par, -1, 0); full = KWH * part; ac = np.zeros_like(dc) if ac is None else ac
    shape = np.broadcast_shapes(base.shape, dc.shape[1:]); soc = np.broadcast_to(.7 * full, shape).copy(); mode = np.zeros(shape, bool); n = len(dc); state = np.zeros((n, *shape), np.int8)
    for i in range(n):
        u = base / 24 + cold / 24 * COLD[i] + hot / 24 * HOT[i]; u = np.where(mode, u * left, u); d = np.minimum(ac[i], u * AC_SHARE * INV)      # d: 120 V power used at once, which spares the battery d / INV; the rest is charged with the inverter's loss
        soc = np.minimum(full, soc + ROOF[i] + dc[i] - u + d / INV + (ac[i] - d) * INV); empty = soc < LOW * full; soc = np.where(empty, LOW * full, soc)
        mode = np.where(mode, soc <= BACK * full, soc < SAVE * full); state[i] = np.where(empty, 2, mode)
    worst = np.maximum.reduceat(state, STARTS, axis=0)
    if months: worst = np.where(np.isin(MONTH[STARTS], months).reshape(-1, *[1] * len(shape)), worst, -1)
    return np.stack([(worst == k).sum(0) / (n / 8766) for k in (0, 1, 2)])


WX = {c: D.load(c) for c in CITY}; N = min(len(WX[c]["g"]) for c in CITY); T = np.stack([WX[c]["T"][:N] for c in CITY], 1); COLD, HOT = np.clip(15 - T, 0, None), np.clip(T - 22, 0, None); MONTH = WX[CITY[0]]["month"][:N]
STARTS = np.arange(7, N, 24)                          # days run from 7:00 UTC, about midnight in the five cities
ROOF = ROOF_KW * PR * np.stack([sun(c, 0)[:N] for c in CITY], 1); G = {t: np.stack([sun(c, t)[:N] for c in CITY], 1) for t in (30, 50)}
DRY = np.stack([D.whole_day(WX[c])[:N] for c in CITY], 1); TODAY = 8 * .430 * PR      # kW into the battery at 1 kW/m2, today's wiring, as the twin counts it
FIT = np.stack([0 * G[30], TODAY * G[30], TODAY * G[30] * DRY], 1); AIM = np.moveaxis(np.array([TWIN[k] for k in TWIN], float), -1, 0)


def spread(x):                                        # x: base use of each city, then cold, hot, left, part shared by all
    x = np.atleast_2d(np.asarray(x).T); return np.stack([x[:, :5]] + [np.repeat(x[:, k:k + 1], 5, 1) for k in (5, 6, 7, 8)], -1)


def miss(x): r = run(spread(x), FIT); return ((r[1:] - AIM[1:, None]) ** 2).sum((0, 2, 3))


def fit(): return differential_evolution(miss, [(3, 13)] * 5 + [(0, .9), (0, 1.2), (.4, .98), (.4, 1)], seed=1, maxiter=60, popsize=6, tol=1e-3, vectorized=True, updating="deferred", polish=False)


def today_dc(g, t):
    """kW into the battery from one of today's boards by the same chain as board_ac, to bring that chain to the flat 78% the twin uses, hour by hour, so that both sets are judged alike."""
    p = P["today"]; return p["w"] / 1000 * g * (1 - .0038 * (t + 28 * g - 25)) * DIRT * I["eff"]["controller"] * .98


def boards(n, key, tilt, on=1.):
    """kW on the 120 V side, [hour, city], from n boards."""
    g = G[tilt]; level = .430 * PR * g / np.maximum(today_dc(g, T), 1e-9); return n * board_ac(key, g, T) / 1000 * level * on


LIGHT, SOLD = "two", "two200"                         # lightest panels, no US seller found; panels on sale
CASES = {"no ground panels": (0, None), "today's eight, dry days only": (TODAY * G[30] * DRY, None), "today's eight, every day": (TODAY * G[30], None)}
CASES |= {f"wet grass way, {n} boards": (0, boards(n, SOLD, 30)) for n in (8, 6, 4, 2)}
CASES |= {"8 boards, lighter panels": (0, boards(8, LIGHT, 30)), "4 boards, lighter panels": (0, boards(4, LIGHT, 30)), "8 boards, propped at 50 degrees": (0, boards(8, SOLD, 50)), "4 boards, propped at 50 degrees": (0, boards(4, SOLD, 50)),
          "8 boards, off under 0 C": (0, boards(8, SOLD, 30, T >= 0)), "4 boards, off under 0 C": (0, boards(4, SOLD, 30, T >= 0)), "8 boards, a fifth less sun (wind, late set-out, dirt)": (0, boards(8, SOLD, 30, .8)), "4 boards, a fifth less sun": (0, boards(4, SOLD, 30, .8)), "8 boards, a fifth less sun and off under 0 C": (0, boards(8, SOLD, 30, .8 * (T >= 0))), "4 boards, a fifth less sun and off under 0 C": (0, boards(4, SOLD, 30, .8 * (T >= 0)))}


def stack(k): return np.stack([np.broadcast_to(np.asarray(v[k] if v[k] is not None else 0., float), G[30].shape) for v in CASES.values()], 1)


GEAR_KG, BACK_USD, LEAD_USD = 20, 60, 4               # A  pegs, props, covers of eight boards; one back with feet; a metre of 2 x 6 mm2 outdoor lead with its plugs


def bill(n, key=SOLD):
    """kg aboard and dollars, low and high, for n boards on the wet grass way."""
    kg = n * (P[key]["kg"] + M["kg"] + I["lead_m"] * I["wire"]["dc6"]["kg_m"]) + (I["box_kg"]["dc"] if n > 4 else 5) + GEAR_KG * n / 8
    lo, hi = I["box_usd"]["dc"][0], I["box_usd"]["dc"][2]; share = .5 + n / 16; usd = n * (P[SOLD]["usd"] + M["usd"] + BACK_USD + I["lead_m"] * LEAD_USD); return kg, usd + lo * share, usd + hi * share      # A  half of the box is the same for any number


if __name__ == "__main__":
    f = fit(); par = spread(f.x)[0]; dc, ac = stack(0), stack(1); r = run(par, dc, ac); cold = run(par, dc, ac, [11, 12, 1, 2])
    base = run(par, FIT); err = AIM - base; k = np.clip((r[2, :1] - r[2]) / (base[2, 0] - base[2, 1]), 0, 1)[None]      # the misses of the fit are taken off, in proportion to the days already won
    names = list(CASES); fix = r + err[:, :1] * (1 - k) + err[:, 1:2] * k; fix[:, names.index("today's eight, dry days only")] = AIM[:, 2]; fix = np.clip(fix, 0, 365); y = N / 8766
    L = ["# Are the ground panels worth it: results", "", "Written by `worth.py`. SIMULATED with a small balance fitted to the whole-house twin; typical miss " + f"{(f.fun / 30) ** .5:.0f} days, largest {abs(err[2]).max():.0f} hookup days, before the misses are taken off. No garden, 27 kWh, no snow, no wind. The twin's own rerun (twin_boards.csv) counts.", "",
         "Days a year: normal / saving mode / hookup needed. Boards propped at 30 degrees unless told.", "", "| Case | " + " | ".join(CITY) + " |", "|---" * 6 + "|"]
    for i, n in enumerate(names): L.append(f"| {n} | " + " | ".join("/".join(f"{x:.0f}" for x in fix[:, i, j]) for j in range(5)) + " |")
    L += ["", "Days with a need for a hookup that each case saves, against none:", "", "| Case | " + " | ".join(CITY) + " | mean |", "|---" * 7 + "|"]
    for i, n in enumerate(names[1:], 1): d = fix[2, 0] - fix[2, i]; L.append(f"| {n} | " + " | ".join(f"{x:.0f}" for x in d) + f" | {d.mean():.0f} |")
    L += ["", "Hookup days left in November to February (of 120), as the balance gives them:", "", "| Case | " + " | ".join(CITY) + " |", "|---" * 6 + "|"]
    for i in (0, 1, 2, 3, 5): L.append(f"| {names[i]} | " + " | ".join(f"{x:.0f}" for x in cold[2, i]) + " |")
    L += ["", "Energy into the battery, kWh a day over the year, before any is thrown away:", "", "| Case | " + " | ".join(CITY) + " |", "|---" * 6 + "|"]
    for i in (1, 2, 3, 4, 5, 6, 7, 8): L.append(f"| {names[i]} | " + " | ".join(f"{x:.1f}" for x in (dc + ac * INV)[:, i].sum(0) / y / 365.25) + " |")
    L += ["", "Weight aboard with leads, box and gear, and price of the parts (ASSUMED in part, nothing bought):", "", "| Boards | kg | $ |", "|---|---|---|", "| today's eight | 140 | 3,500 |"]
    for n in (8, 6, 4, 2): kg, lo, hi = bill(n); L.append(f"| {n}, panels on sale ({bill(n, LIGHT)[0]:.0f} kg with the lighter ones) | {kg:.0f} | {round(lo, -2):,.0f} to {round(hi, -2):,.0f} |")
    L += ["", "Fit: base use " + ", ".join(f"{c} {x:.1f}" for c, x in zip(CITY, f.x)) + f" kWh a day; {f.x[5]:.2f} for each kelvin under 15 C, {f.x[6]:.2f} over 22 C; saving mode leaves {f.x[7]:.0%}; {f.x[8]:.0%} of the battery counts."]
    text = "\n".join(L) + "\n"; (HERE / "worth.md").write_text(text); print(text)
    if len(sys.argv) > 1:
        with gzip.open(sys.argv[1], "wt") as o:
            o.write("hour," + ",".join(f"{c}_{k}_{t}" for c in CITY for k in ("sold", "light") for t in (30, 50)) + "\n"); cols = [boards(1, k, t)[:, j] * 1000 for j in range(5) for k in (SOLD, LIGHT) for t in (30, 50)]
            for i, row in enumerate(np.stack(cols, 1).round().astype(int)): o.write(f"{i}," + ",".join(map(str, row)) + "\n")
