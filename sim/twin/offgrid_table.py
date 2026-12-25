# SPDX-License-Identifier: GPL-3.0-or-later
"""The one off-grid table: six roof panels, no garden, five cities; normal, saving and hookup days, allowed nights, and hours without sun in January.
    python offgrid_table.py [folder electronics/power, as offgrid.py]   writes offgrid_table.csv and prints it as tables.
Water stays hot all day in the saving mode too, because the germ rule does not allow heating it once a day yet. Fresh air 15 L/s (exchanger 16 W) and the bed fan 20 L/s (0.05 kWh a night) always run. The third panel pair goes to the emptier half.
Habits (reports/gate-2/more-normal-days.md): half the warm water at the sinks and showers of 10 L; dish 5 h a day; a shower every second day in the saving mode; empty garden corner 15 to 30 C (at 12 it drips); in the saving mode the air dried to 53% as in normal living, for SYS-004."""
import numpy as np, pandas as pd
import offgrid as O
Z, HOT, DISH = O.Z, "hot water", {"dish and server": .20}
BATTERY = {"28.6 kWh": dict(full=14.3), "23.6 kWh": dict(full=11.8), "14.3 kWh, one store": dict(full=14.3, joined=True), "28.6 kWh, one store": dict(full=28.6, joined=True)}      # the last two only to compare half with whole: one store never empties unevenly


def why(w, bed, out, full, joined, aged):
    """Nights a year not allowed, by the first reason that holds: forecast low under the limit; already on outside power that night; the charge asked for is more than the battery holds; battery not full enough."""
    t = w.temp_air.values; i = np.flatnonzero(w.hour.values == 22); i = i[(i > 0) & (i + 9 < len(t))]; low = np.array([t[k:k + 10].min() for k in i]); y = len(t) / 8766
    a = np.where(low > 24, O.HOT_A, np.interp(low, O.NEED[0], O.NEED[1])) + O.STOP; b = np.interp(low, O.NEED[0], O.NEED[2]) + O.STOP; hold = full * np.where(aged & (low < 10), O.AGED["cold"], 1.)
    c = bed[i - 1] * np.where(aged & (low < 10), O.AGED["cold"], 1.)[:, None]; plugged = np.array([out[k:k + 9].any() for k in i]); cold = low < (O.AGED["limit"] if aged else 0); never = a + b > 2 * hold if joined else a > hold; short = c.sum(axis=1) < a + b if joined else (c[:, 0] < a) | (c[:, 1] < b)
    left = np.ones(len(i), bool); r = {}
    for n, q in (("too_cold", cold), ("battery_too_small", never), ("plugged_in", plugged), ("not_full_enough", short)): r["no_" + n] = round((left & q).sum() / y); left &= ~q
    return r | {"allowed_check": round(left.sum() / y)}


if __name__ == "__main__":
    plain, corner, save, dry = O.house(False), O.house(False, True, 15.), O.house(True), O.house(True, False, 15., .53); L = lambda h, saving, use: O.loads(*h, saving, None, use)[1]
    SETS = {"plan": (L(plain, False, None), L(save, True, {HOT: 1.6})), "five habits": (L(corner, False, {HOT: 1.2} | DISH), L(dry, True, {HOT: .95} | DISH)),
            "plan, 2.1 kWh of hot water a day: cold tap water or no jacket": (L(plain, False, {HOT: 2.1}), L(save, True, {HOT: 2.1})),
            "plan, water heated once a day when saving (not allowed yet)": (L(plain, False, None), L(save, True, None)), "five habits, water heated once a day when saving (not allowed yet)": (L(corner, False, {HOT: 1.2} | DISH), L(dry, True, {HOT: .7} | DISH))}
    rows = []
    for s in plain[0].SITES:
        w = Z.house()[0].weather(s); days = w.day.values; day = ((days - days.min()) / np.timedelta64(1, "D")).astype(int); mon = w.groupby("day").month.first().values; roof = Z.P["power"]["solar_efficiency"]["value"] * .98 / 1000 * O.ROOF * w.flat.values
        for name, (n, v) in SETS.items():
            for size, k in BATTERY.items():
                for aged in (False, True):
                    q = dict(k, full=k["full"] * (.8 if aged else 1.)); j = k.get("joined", False)
                    if j: q["full"] /= 2
                    o, state, bed, out = O.year(roof * (.9 if aged else 1.), 0. * roof, w.hour.values, day, n[s], v[s], **q); plug = state == 2
                    rows.append(dict(loads=name, battery=size, aged=aged, city=s, **o, **O.nights(w, bed, out, j, aged), **O.bridge(v[s], w, q["full"], j), **why(w, bed, out, q["full"], j, aged), hookup_days_nov_to_feb=round(plug[np.isin(mon, (11, 12, 1, 2))].sum() / 3), hookup_days_jun_to_sep=round(plug[np.isin(mon, (6, 7, 8, 9))].sum() / 3)))
    r = pd.DataFrame(rows); assert (abs(r.allowed_check - r.nights_off_grid) <= 1).all(); r.drop(columns="allowed_check").to_csv(O.HERE / "offgrid_table.csv", index=False, lineterminator="\n")
    for (name, size, aged), g in r.groupby(["loads", "battery", "aged"], sort=False): print(f"| {name}, {size}, {'worn' if aged else 'new'} | " + " | ".join(f"{a} / {b} / {c}; **{d}** ({e})" for a, b, c, d, e in zip(g.normal_days, g.saving_days, g.hookup_days, g.nights_at_10_or_warmer, g.nights_off_grid)) + " |")
