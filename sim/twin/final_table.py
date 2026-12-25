# SPDX-License-Identifier: GPL-3.0-or-later
"""The off-grid table for the chosen battery (DEC-055): two MG RS230, 23.6 kWh in two halves. It replaces offgrid_table.py for quoting.
    python final_table.py [folder electronics/power, as offgrid.py]   writes final_table.csv
As offgrid_table.py (six roof panels, no garden, water hot all day), and besides:
  standing loads of electronics/standing-loads/loads.yaml (branch gate2/standing-loads, da74dde7): the forgotten ones, the better figures, MG's own use, and the savings the coordinator has decided for now. Their warmth in the rooms is left as it was. No heaters for the batteries: DEC-055 has a bare frame, and its pads run on outside power only.
  each battery's temperature, hour by hour, from the air and its own current (sim/battery-box/mg_heat.py, branch gate2/battery-on-board): no charging from 42 C until 40, nor under 0 C; no power from 55 until 53 C, nor under -20 C. Air under the house as in the weather file for frost, HEAT_K warmer for heat (ASSUMED, unmeasured).
  While charging is stopped that half's sun is lost, because it is open whether it may go on feeding the house (N-53). "sun feeds on" shows the other answer.
A night counts if the charge at 22 h is enough and no outside power is needed; whether anyone may sleep over this battery is not decided by it."""
import numpy as np, pandas as pd
import offgrid as O
Z, HOT, DISH = O.Z, "hot water", {"dish and server": .20}
FULL, HEAT_K = 11.8, 3.
UA, KJ_K, OWN_W, VOLT = 3.76, 95., 12., 51.2      # one battery bare in the frame, 6 mm under the fire floor: W/K, kJ/K, W, V (mg_heat.py; paths() gives 3.76)
STOP = {False: .2 * 11.8 - 2.1, True: 0.}      # kWh on top of the bedtime table of offgrid.py: it already holds 2.1 kWh that stay untouched; new 20% is 2.36, worn 1.89
MOHM = {False: 12., True: 18.}      # new, worn out (maker's table 11)
RULE = dict(hot=(42., 40.), frost=(0., 0.), dead=(55., 53.), cold=-20.)
CHANGE = {      # W at the machine, bus, share on half A
    "forgotten: climate units waiting": (6.25, "120 V", .8), "forgotten: bed door holder": (3., "24 V", .5), "forgotten: earth-leak sensors": (3., "24 V", .5),
    "better figure: solar controllers": (-4.5, "48 V", .5), "better figure: drinking pump": (-3., "24 V", .5), "MG's two boxes in place of the old packs": (25.1 - 15., "48 V", .5), "bed fan on half B, not A": (0., "24 V", 0.),
    "decided: travel and garden controllers asleep": (-4., "24 V", .5), "decided: relay coils": (-2.5, "24 V", .5), "decided: inverters' economy setting": (-2.75, "48 V", .5), "decided: smaller home server": (-3.8, "24 V", 1.)}


def standing(skip=()):
    """kW more on each half, all day."""
    x = np.zeros(2)
    for n, (w, bus, a) in CHANGE.items():
        if not n.startswith(tuple(skip) or ("-",)): x += np.array([a, 1 - a]) * w / 1000 / Z.EFF[bus] / .98
    fan = O.MORE["bed fan"] / 24 / Z.EFF["24 V"] / .98; return x + np.array([-fan, fan])


def year(roof, air, hr, day, normal, saving, full, mohm, heat_k=HEAT_K, feeds=False, thermal=True, rule=RULE):
    """offgrid.year() with the batteries' temperature. Two temperatures each: one in the warmer air for the heat limits, one in the reported air for the frost limits."""
    n = len(roof); soc = [.8 * full] * 2; floor = O.RESERVE * full; pair = mode = 0; state = np.zeros(int(day[-1]) + 1, int); bought = lost = 0.; bed = np.zeros((n, 2)); out = np.zeros(n, bool); hot, cold = [15.] * 2, [10.] * 2; no, off, frozen = [False] * 2, [False] * 2, [False] * 2; k1 = np.exp(-3.6 * UA / KJ_K); stopped = np.zeros(int(day[-1]) + 1, bool); why = np.zeros(int(day[-1]) + 1, bool); top = -99.; low = 99.
    for i in range(n):
        if hr[i] in (6, 14): pair = 0 if soc[0] < soc[1] else 1
        m = min(soc) / full; mode = 1 if m < O.LOW else 0 if m >= O.HIGH else mode; load = saving if mode else normal; k = mode
        for h in (0, 1):
            sun = roof[i] * (2 / 3 if h == pair else 1 / 3); use = load[h][i]
            if thermal:
                no[h] = hot[h] > rule["hot"][1] if no[h] else hot[h] >= rule["hot"][0]; off[h] = hot[h] > rule["dead"][1] if off[h] else hot[h] >= rule["dead"][0]; frozen[h] = cold[h] < rule["frost"][1] if frozen[h] else cold[h] < rule["frost"][0]
                if no[h] or frozen[h]:
                    s = min(sun, use) if feeds else 0.; lost += sun - s; stopped[day[i]] |= sun > .05; sun = s
                if off[h] or cold[h] < rule["cold"]: gap = max(0., use - sun); bought += gap; k = 2; why[day[i]] = True; use = min(use, sun)      # the battery gives nothing: outside power or dark
            old = soc[h]; soc[h] = min(full, soc[h] + sun - use)
            if soc[h] < floor: bought += floor - soc[h]; soc[h] = floor; k = 2
            amps = abs(soc[h] - old) * 1000 / VOLT; warm = (OWN_W + amps ** 2 * mohm / 1000) / UA
            hot[h] = (t := air[i] + heat_k + warm) + (hot[h] - t) * k1; cold[h] = (t := air[i] + warm) + (cold[h] - t) * k1; top = max(top, hot[h]); low = min(low, cold[h])
        state[day[i]] = max(state[day[i]], k); bed[i] = soc; out[i] = k == 2
    y = n / 8766; return dict(normal_days=round((state == 0).sum() / y), saving_days=round((state == 1).sum() / y), hookup_days=round((state == 2).sum() / y), hookup_kwh=round(bought / y), charge_stopped_days=round(stopped.sum() / y), sun_lost_kwh=round(lost / y), battery_without_power_days=round(why.sum() / y), battery_highest_c=round(top, 1), battery_lowest_c=round(low, 1)), state, bed, out


def january(load, w, full):
    """Hours a full battery lasts without sun in the saving mode, from every midnight in January: median and bad tenth."""
    return O.bridge(load, w, full)


if __name__ == "__main__":
    O.BOX_W = 0.; plain, corner, save, dry = ((H, dict(A, battery_own_w=1e4)) for H, A in (O.house(False), O.house(False, True, 15.), O.house(True), O.house(True, False, 15., .53)))      # no warm box round these batteries: its heaters are out, the tanks' stay
    L = lambda h, saving, use: O.loads(*h, saving, None, use)[1]
    LIVE = {"plan": (L(plain, False, None), L(save, True, {HOT: 1.6})), "five habits": (L(corner, False, {HOT: 1.2} | DISH), L(dry, True, {HOT: .95} | DISH))}; rows = []
    old = dict(O.CLIMATE); Z.EFF["a fifth less"] = Z.EFF["120 V"] / .8; O.CLIMATE.update({k: (c, "a fifth less", a) for k, (c, b, a) in old.items() if k in ("heating", "cooling")})
    frugal = {"plan": (L(plain, False, None), L(save, True, {HOT: 1.6})), "five habits": (L(corner, False, {HOT: 1.2} | DISH), L(dry, True, {HOT: .95} | DISH))}; O.CLIMATE.update(old); water = {"plan": (L(plain, False, {HOT: 2.1}), L(save, True, {HOT: 2.1})), "five habits": (L(corner, False, {HOT: 2.1 * .75} | DISH), L(dry, True, {HOT: 2.1 * .95 / 1.6} | DISH))}; other = dict(frugal=frugal, water=water)
    cases = [("table", a, {}) for a in (False, True)] + [("sun feeds the house while charging is stopped", a, dict(feeds=True)) for a in (False, True)] + [("air under the house 8 K warmer", a, dict(heat_k=8.)) for a in (False, True)] + [("charging stops at 45 C, back at 43", False, dict(rule=RULE | dict(hot=(45., 43.)))), ("charging stops under 4 C, back at 6", False, dict(rule=RULE | dict(frost=(4., 6.)))), ("no temperature limits", False, dict(thermal=False)), ("without the decided savings", False, dict(skip=("decided",))), ("climate units that use a fifth less for heating and cooling", False, dict(live="frugal")), ("cold tap water of 8 C, or a tank without its jacket", False, dict(live="water"))]
    for s in plain[0].SITES:
        w = Z.house()[0].weather(s); days = w.day.values; day = ((days - days.min()) / np.timedelta64(1, "D")).astype(int); mon = w.groupby("day").month.first().values; roof = Z.P["power"]["solar_efficiency"]["value"] * .98 / 1000 * O.ROOF * w.flat.values; t = w.temp_air.values
        noon = w.groupby("day").temp_air.max(); i22 = np.flatnonzero(w.hour.values == 22)
        for name in LIVE:
            for case, aged, q in cases:
                q = dict(q); O.STOP = STOP[aged]; (n, v) = other.get(q.pop("live", None), LIVE)[name]; more = standing(q.pop("skip", ()))[:, None]; full = FULL * (.8 if aged else 1.); a, b = n[s] + more, v[s] + more
                o, state, bed, out = year(roof * (.9 if aged else 1.), t, w.hour.values, day, a, b, full, MOHM[aged], **q); plug = state == 2; high = noon.values; shut = out.copy(); shut[[i for i in i22 if max(high[day[i]:day[i] + 2]) > 35]] = True
                rows.append(dict(loads=name, case=case, worn=aged, city=s, **o, **O.nights(w, bed, out, False, aged), nights_at_10_and_days_to_35=O.nights(w, bed, shut, False, aged)["nights_at_10_or_warmer"], **january(b, w, full), hookup_days_nov_to_feb=round(plug[np.isin(mon, (11, 12, 1, 2))].sum() / 3), hookup_days_jun_to_sep=round(plug[np.isin(mon, (6, 7, 8, 9))].sum() / 3), days_over_35=round((noon > 35).sum() / 3), normal_use_kwh_day=round(float(a.sum() / len(state)), 1)))
    r = pd.DataFrame(rows); r.to_csv(O.HERE / "final_table.csv", index=False, lineterminator="\n")
    for (name, case, aged), g in r.groupby(["loads", "case", "worn"], sort=False): print(f"| {name}, {'worn' if aged else 'new'}, {case} | " + " | ".join(f"{a} / {b} / {c}; **{d}** ({e}) [{f} stop, {k} dead, {x}/{y} C]" for a, b, c, d, e, f, k, x, y in zip(g.normal_days, g.saving_days, g.hookup_days, g.nights_at_10_or_warmer, g.nights_off_grid, g.charge_stopped_days, g.battery_without_power_days, g.battery_highest_c, g.battery_lowest_c)) + " |")
    print(r[(r.case == "table")][["loads", "worn", "city", "hookup_days_nov_to_feb", "hookup_days_jun_to_sep", "days_over_35", "january_no_sun_h", "january_no_sun_bad_tenth_h", "normal_use_kwh_day", "hookup_kwh"]].to_string()); print("standing loads, kWh a day more:", standing().sum() * 24)
