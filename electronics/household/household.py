# SPDX-License-Identifier: GPL-3.0-or-later
"""The renewed household list (loads.yaml), and what it means off the grid with 23.6 kWh of battery (DEC-055) and six roof panels, no garden.
    python electronics/household/household.py          (about 6 minutes; needs _scratch/weather, see sim/twin)
writes list.csv, days.csv, levers.csv, steps.csv, months.csv
Three cases: no hookup; 4 kWh a day at the plug, 93% of it reaches the battery; hookup. Climate loads come from the house of floor plan 5 (sim/moisture/air_dryer.py: two climate units and the exchanger, "none" = no plants), hour by hour for 2023 to 2025 in five cities.
The battery's books, temperatures and limits are the twin's (sim/twin/final_table.py). SIMULATED from ASSUMED inputs, nothing measured."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.argv = sys.argv[:1]; sys.path[:0] = [str(ROOT / p) for p in ("sim/twin", "sim/moisture", "electronics/power")]
D = yaml.safe_load((HERE / "loads.yaml").read_text(encoding="utf-8")); LINES, BUS, LOSS = D["lines"], {k: v["eff"] for k, v in D["bus"].items()}, 1 - D["wire_loss"]
B_REST = 11.      # W, S
MODES = ("normal", "saving", "hookup")
SAVE = dict(cool_from=28.0, heat_set=17.0, rset=.65, warm=0.0, start=.65)      # the twin's saving mode, on this house; the exchanger's fast step waits for 65% too
CHARGER = .93; POST_KW, TOP = 1.0, .80                                             # 4 kWh case: 1 kW into the emptier half while it is under 80%, A


def parts(lever): return [D["levers"][k] for k in D["sets"][lever]] if lever in D["sets"] else [D["levers"][lever]] if lever else []


def changed(lever):
    """The lines with one lever or one set of levers pulled, and the house settings that go with it."""
    L = {n: dict(x) for n, x in LINES.items()}; house = {}
    for v in parts(lever):
        for n, w in v.get("cut", {}).items():
            for m in MODES: L[n][m] = L[n][m] - w * .024
            assert L[n]["saving"] >= 0, n
        for n, (a, b) in v.get("kwh", {}).items(): L[n].update(normal=a, saving=b)
        house |= v.get("house", {})
    return L, house


def total(mode, garden=False, battery=False, L=LINES):
    """kWh a day, at the machine or from the battery. Without climate and frost."""
    return sum(x[mode] / (BUS[x["bus"]] * LOSS if battery else 1) for x in L.values() if garden or not x.get("garden"))


def halves(mode, L=LINES, garden=False):
    k = {n: x[mode] / BUS[x["bus"]] / 24 / LOSS for n, x in L.items() if garden or not x.get("garden")}; return np.array([[sum(v * L[n]["a"] for n, v in k.items())], [sum(v * (1 - L[n]["a"]) for n, v in k.items())]])


def warmth(mode, L=LINES): return sum(x[mode] * x["warm"] for x in L.values() if not x.get("garden")) * 1000 / 24


_air = {}
def air(site, warm_w, cool_from=25.0, **house):
    """The house of floor plan 5 for three years. warm_w: heat of all machines in the rooms."""
    import air_dryer as G, unit_lost as U
    k = (site, round(warm_w), cool_from, tuple(sorted(house.items())))
    if k in _air: return _air[k]
    H, S = G.H, G.S; old = "clip(tr - 25.0, 0.0, 1.0) * qmax"; keep = U.body; share = H.A["base_heat_share"]
    assert keep.count(old) == 1; U.body = keep.replace(old, old.replace("25.0", str(cool_from))); G._run.clear()
    way = G.P | dict(rooms=True, hush=(.4, .5), watts=110) | house; sim = H.simulate
    H.simulate = lambda *a, **q: sim(*a, **q, base_w=warm_w / share)      # the house model keeps `share` of base_w in the rooms; here the list has done that already
    try: r = G.simulate(site, d=S.forcing(site, "none"), **way)
    finally: U.body, H.simulate = keep, sim; G._run.clear()
    _air[k] = r; return r


def frost(t):
    out = np.zeros((2, len(t)))
    for x in D["frost"].values(): w = np.where(t < x["only_under_c"], np.clip(x["w_per_k"] * (x["holds_c"] - t), 0, x["most_w"]), 0.) / 1000 / BUS[x["bus"]] / LOSS; out += np.array([[x["a"]], [1 - x["a"]]]) * w
    return out


def load(site, mode, lever=None):
    """kW from each half, hour by hour, and the house's run."""
    L, house = changed(lever)
    if mode == "saving": house = SAVE | {k: v for k, v in house.items() if k != "heat_set"}
    r = air(site, warmth(mode, L), **house); x = halves(mode, L) + frost(r.temp_air.values)
    for c in D["climate"].values(): x = x + np.array([[c["a"]], [1 - c["a"]]]) * r[c["column"]].values / 1000 / BUS[c["bus"]] / LOSS
    if mode != "hookup": x[1] += B_REST / 1000 / LOSS * ((r.dry_w.values > 1) | (r.cool_w.values > 1) | (r.temp_air.values < D["frost"]["trays"]["only_under_c"]))      # inverter B is on whenever a unit or a tray hangs on it
    return (np.vstack([x.mean(0)] * 2) if any(v.get("even") for v in parts(lever)) else x), r


def books(roof, t, hr, day, normal, saving, full, mohm, feed=0., boards=None):
    """final_table.year() with power from outside. feed 0: outside power fills what is missing and those days count as "needs a hookup". feed 4: that many kWh a day may come at 1 kW, into the emptier half, while it is under 80%; what is missing after that counts. feed None: plugged in for good, always the first load, sun first, the rest from the post, no limit. boards: kW from panels on the ground, shared evenly."""
    import final_table as F
    n = len(roof); soc = [.8 * full] * 2; floor = F.O.RESERVE * full; pair = mode = 0; N = int(day[-1]) + 1; state = np.zeros(N, int); short, fed = np.zeros(N), np.zeros(N); hot, cold = [15.] * 2, [10.] * 2; no, off, ice = [False] * 2, [False] * 2, [False] * 2; k1 = np.exp(-3.6 * F.UA / F.KJ_K); R = F.RULE
    for i in range(n):
        d = day[i]
        if hr[i] in (6, 14): pair = 0 if soc[0] < soc[1] else 1
        m = min(soc) / full; mode = 0 if feed is None else 1 if m < F.O.LOW else 0 if m >= F.O.HIGH else mode; use2 = saving if mode else normal; k = mode; more = [0., 0.]
        if feed: h = 0 if soc[0] < soc[1] else 1; more[h] = min(POST_KW, max(0., feed - fed[d])) if soc[h] < TOP * full else 0.
        for h in (0, 1):
            sun = roof[i] * (2 / 3 if h == pair else 1 / 3) + (0. if boards is None else boards[i] / 2); use = use2[h][i]
            no[h] = hot[h] > R["hot"][1] if no[h] else hot[h] >= R["hot"][0]; off[h] = hot[h] > R["dead"][1] if off[h] else hot[h] >= R["dead"][0]; ice[h] = cold[h] < R["frost"][1] if ice[h] else cold[h] < R["frost"][0]
            if no[h] or ice[h]: sun = 0.; more[h] = min(more[h], use)      # no charging: outside power may still carry the load itself
            if off[h] or cold[h] < R["cold"]: gap = max(0., use - sun - more[h]); short[d] += gap; k = 2; use = min(use, sun + more[h])
            old = soc[h]; x = soc[h] + sun + more[h] - use; fed[d] += more[h]
            if x > full: fed[d] -= min(more[h], x - full); x = full
            if x < floor: short[d] += floor - x; x = floor; k = 2
            soc[h] = x; warm = (F.OWN_W + (abs(x - old) * 1000 / F.VOLT) ** 2 * mohm / 1000) / F.UA
            hot[h] = (q := t[i] + F.HEAT_K + warm) + (hot[h] - q) * k1; cold[h] = (q := t[i] + warm) + (cold[h] - q) * k1
        state[d] = max(state[d], k)
    return state, short, fed


def place(site):
    import final_table as F
    w = F.Z.house()[0].weather(site); days = w.day.values; day = ((days - days.min()) / np.timedelta64(1, "D")).astype(int); roof = F.Z.P["power"]["solar_efficiency"]["value"] * .98 / 1000 * F.O.ROOF * w.flat.values
    return dict(roof=roof, t=w.temp_air.values, hr=w.hour.values, day=day), w.groupby("day").month.first().values


def count(p, a, b, aged=False, feed=0., boards=None):
    import final_table as F
    return books(p["roof"] * (.9 if aged else 1), p["t"], p["hr"], p["day"], a, b, F.FULL * (.8 if aged else 1), F.MOHM[aged], feed, boards)


def days(state): y = len(state) / 365.25; return dict(normal_days=round((state == 0).sum() / y), saving_days=round((state == 1).sum() / y), short_days=round((state == 2).sum() / y))


def main():
    import final_table as F
    L = pd.DataFrame([dict(line=n, garden=bool(x.get("garden")), food_model_books_it=bool(x.get("food")), bus=x["bus"], half_A=x["a"], warm=x["warm"], source=x["src"], **{f"{m}_kwh": x[m] for m in MODES}, **{f"{m}_battery_kwh": round(x[m] / BUS[x["bus"]] / LOSS, 3) for m in MODES}, where=x["where"]) for n, x in LINES.items()]); L.to_csv(HERE / "list.csv", index=False, lineterminator="\n")
    rows, lev, mon, step = [], [], [], []
    F.O.BOX_W = 0.; H0, A0 = F.O.house(False); H1, A1 = F.O.house(True); old_n = F.O.loads(H0, dict(A0, battery_own_w=1e4), False, None, None); old_s = F.O.loads(H1, dict(A1, battery_own_w=1e4), True, None, {"hot water": 1.6}); add = F.standing()[:, None]
    for s in F.O.Z.house()[0].SITES:
        p, m = place(s); y = len(m) / 365.25; N, r = load(s, "normal"); V, rs = load(s, "saving"); K, rh = load(s, "hookup"); q0 = None
        for aged in (False, True):
            gn, gs = (halves(q, garden=True) - halves(q) for q in ("normal", "saving"))
            for name, a, b, feed in (("no hookup", N, V, 0.), ("4 kWh a day from outside", N, V, 4. * CHARGER), ("hookup", K, V, None), ("no hookup, with the garden's pumps, dosing machine and fan", N + gn, V + gs, 0.), ("4 kWh a day, with the garden's pumps, dosing machine and fan", N + gn, V + gs, 4. * CHARGER)):
                st, short, fed = count(p, a, b, aged, feed); out = short + fed / (CHARGER if feed else 1); month = pd.Series(out).groupby([m, np.arange(len(m)) // 366]).mean().groupby(level=0).mean()
                rows.append(dict(case=name, worn=aged, city=s, **(days(st) if feed is not None else dict(normal_days=365, saving_days=0, short_days="")), outside_kwh_year=round(out.sum() / y), outside_kwh_worst_day=round(out.max(), 1), outside_kwh_day_worst_month=round(month.max(), 1), short_kwh_year=round(short.sum() / y) if feed is not None else "", days_with_frost_under_3c=round((pd.Series(p["t"]).groupby(p["day"]).min() <= 3).sum() / y), use_kwh_day=round(a.sum() / len(m), 1), saving_use_kwh_day=round(b.sum() / len(m), 1)))
                if not aged: mon += [dict(case=name, city=s, month=k, normal=round((st[m == k] == 0).mean(), 2), saving=round((st[m == k] == 1).mean(), 2), short=round((st[m == k] == 2).mean(), 2), outside_kwh_day=round(out[m == k].mean(), 2), use_kwh_day=round(a.sum(0)[np.isin(p["day"], np.flatnonzero(m == k))].sum() / (m == k).sum(), 1)) for k in range(1, 13)]
                if not aged and name == "no hookup": q0 = rows[-1]
        print(s, rows[-6:], "rooms", [round(float(z), 2) for q in (r, rs) for z in (q.t_room.min(), (q.rh_room > .6).mean(), (q.rh_room > .7).mean())], flush=True)
        for n in list(D["levers"]) + list(D["sets"]):
            a, x = load(s, "normal", n); b, _ = load(s, "saving", n); kw = sum(v.get("boards", 0) for v in parts(n)); st, short, fed = count(p, a, b, boards=kw * .93 * F.O.tilted(s) / 1000 if kw else None); z = days(st); lev.append(dict(change=n, city=s, use_kwh_day_less=round((N - a).sum() / len(m), 2), **z, normal_won=z["normal_days"] - q0["normal_days"], short_won=q0["short_days"] - z["short_days"], rooms_over_60pct_h_year=round((x.rh_room > .6).sum() / 3)))
        # from the older table to this one, one change at a time
        o_n, o_s = old_n[1][s] + add, old_s[1][s] + add; cl = lambda x, r_, md, L_=LINES: x - halves(md, L_) - frost(r_.temp_air.values)      # climate of the new house alone
        c_n, c_s = cl(N, r, "normal"), cl(V, rs, "saving");
        old_cl = lambda run: sum(np.array([[a_], [1 - a_]]) * run[s][c].values / 1000 / F.Z.EFF[b_] / .98 for n_, (c, b_, a_) in F.O.CLIMATE.items())
        oc_n, oc_s = old_cl(old_n[2]), old_cl(old_s[2]); rel = np.array([[.8], [.2]]) * (73.8 - 12) / 1000 / BUS["coils"] / LOSS
        for name, a, b in (("table of 25 December", o_n, o_s), ("and the relays, 73.8 W for the 12 W of contactors", o_n + rel, o_s + rel), ("and the rest of the new list", oc_n + halves("normal"), oc_s + halves("saving")), ("and the shorter house with today's climate machines", c_n + halves("normal"), c_s + halves("saving")), ("and warm trays and tank mats: this table", N, V)): st, *_ = count(p, a, b); step.append(dict(step=name, city=s, **days(st), use_kwh_day=round(a.sum() / len(m), 1)))
    for f, x in (("days", rows), ("levers", lev), ("months", mon), ("steps", step)): pd.DataFrame(x).to_csv(HERE / f"{f}.csv", index=False, lineterminator="\n")
    print({(m, g, b): round(total(m, g, b), 2) for m in MODES for g in (False, True) for b in (False, True)}); pd.set_option("display.width", 220, "display.max_colwidth", 70)
    for x, k in ((step, "step"), (lev, "change")): print(pd.DataFrame(x).pivot_table(index=k, columns="city", values=["short_days", "normal_days"], sort=False).to_string())


if __name__ == "__main__": main()
