# SPDX-License-Identifier: GPL-3.0-or-later
"""The diesel heater is out in deep frost: how fast do the rooms cool, what holds them, and how often is it that cold? python sim/moisture/second_heat.py
Steady outdoor temperature, no sun, two people, 100 W of equipment, house at 18 C at the start. SIMULATED on the old bumper-pull body from ASSUMED inputs."""
import numpy as np, pandas as pd
import house as H
import three_days as D
import unit_lost as U
PUBLISHED = [[-15.0, -8.3, 8.3], [1.82, 2.05, 2.93]]      # C, kW of heat of one EZ-09Z at 115 V, maker's sheet; COP 2.07 at -15. Colder is our own straight line
def unit_kw(t): return 1.82 + (t + 15) * (2.05 - 1.82) / 6.7
def unit_cop(t): return 2.07 + (t + 15) * .035             # our own slope, ASSUMED
USABLE = {"new, both halves": 25.0, "aged, both halves": 17.0}      # kWh; about 12 to 13 from a full half (electrical), aged ASSUMED from 1 kW for 15 h with 100 W beside it
CASES = {"both out, vent open a hand's width, 5 L/s": (0., 5.), "diesel out, 1 kW": (1000., 10.), "diesel out, 1.5 kW": (1500., 10.), "diesel out, 2.25 kW": (2250., 10.), "diesel out, 3 kW": (3000., 10.)}


def falls(t_out, watts, fresh, extra=1.0):
    d = D.forcing("Minneapolis", "winter"); d = d[d.month == 1].iloc[:72].copy(); d["temp_air"] = t_out; d["wo"] = H.wrh(t_out, .7, float(d.pressure.mean()))
    for c in ("sun_room", "sun_garden", "flat", "lamp", "vapor_kg"): d[c] = 0.0
    H.run = U.patched(*(D.SHUT + D.START(18.0, 18.0, .45) + (("mf = fresh * 1e-3 * rho", f"mf = {fresh} * 1e-3 * rho"),)))
    a = H.A | D.OFF | D.MIDDLE | dict(hp_heat_w=max(watts, .01), heat_set=18.7, heat_cold_loss=0.0, ervs=0.0, erv_moist=0.0) | {k: H.A[k] * extra for k in ("u_roof", "u_wall", "u_floor", "u_door")}
    return H.simulate("Minneapolis", opt=D.B, a=a, d=d, base_w=D.STRICT_W).t_room.values


def under(x, c, t0=18.0):
    if not (x < c).any(): return None
    i = int(np.argmax(x < c)); lo = x[i - 1] if i else t0; return round(i + (lo - c) / max(lo - x[i], 1e-6), 1)


if __name__ == "__main__":
    rows = []
    for name, (w, f) in CASES.items():
        for t in (-10., -15., -20., -25., -30., -34.):
            for extra in (1.0, 1.15): x = falls(t, w, f, extra); rows.append(dict(case=name, outdoors_c=t, shell=extra, h_to_15=under(x, 15), h_to_10=under(x, 10), h_to_5=under(x, 5), h_to_0=under(x, 0), after_8_h=x[7], after_24_h=x[23], after_72_h=x[-1]))
    T = pd.DataFrame(rows).round({k: 1 for k in ("after_8_h", "after_24_h", "after_72_h")}); T.to_csv(H.HERE / "second_heat.csv", index=False, lineterminator="\n"); print(T.to_string(index=False)); rows = []
    for t in (-10., -15., -20., -25.):       # one climate unit as the second source, on the battery
        for n in (1, 2):
            kw = n * unit_kw(t); x = falls(t, kw * 1000, 10., 1.15); g = H.geometry(); ua = g["ua"] * 1.15 + H.val("air", "leakage") * g["vol"] / 3600 * 1206 + 10 * 1.2; need = min(kw, (ua * (18 - t) - 230) / 1000); el = need / unit_cop(t) + .15
            rows.append(dict(units=n, outdoors_c=t, gives_kw=kw, room_after_72_h=x[-1], heat_used_kw=need, electricity_kw=el) | {f"hours, battery {k}": v / el for k, v in USABLE.items()})
    T = pd.DataFrame(rows).round(2); T.to_csv(H.HERE / "second_heat_units.csv", index=False, lineterminator="\n"); print(T.to_string(index=False)); rows = []
    for s in H.SITES:
        d = D.forcing(s, "winter"); low = d.groupby("day").temp_air.min(); yrs = d.year.nunique()
        rows.append(dict(site=s, lowest=d.temp_air.min()) | {f"nights_a_year_below_{-c}": (low < c).sum() / yrs for c in (-10, -15, -18, -20, -22, -25, -30)})
    T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "second_heat_nights.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
