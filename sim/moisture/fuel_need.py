# SPDX-License-Identifier: GPL-3.0-or-later
"""Diesel for the worst 72 hours in which people may be inside: forecast low not under -20 C, unless on shore power. python sim/moisture/fuel_need.py
No heat recovery, shell 15% leakier, with sun and without any, plus warm air for the water tanks. SIMULATED on the old bumper-pull body."""
import numpy as np, pandas as pd
import house as H
import three_days as D
import unit_lost as U
JACKET_W = 210.0
if __name__ == "__main__":
    print("under the floor, UA W/K and part facing the rooms:", H.geometry()["under"], "hold", H.A["tank_hold"], H.A["battery_hold"]); rows = []
    for site in ("Minneapolis", "Denver"):
        full = D.forcing(site, "winter"); full = full[full.month.isin([1, 2, 12])]; days = list(full.groupby("day"))
        for sun in (True, False):
            for fresh in (10.0, 15.0):
                H.run = U.patched(*(D.SHUT + D.START(20.0, 21.0, .50) + (("mf = fresh * 1e-3 * rho", f"mf = {fresh} * 1e-3 * rho"),))); o = []
                for i in range(len(days) - 2):
                    if (days[i + 2][0] - days[i][0]).days != 2: continue
                    d = pd.concat([days[i + k][1] for k in range(3)])
                    if len(d) != 72: continue
                    if not sun:
                        d = d.copy()
                        for c in ("sun_room", "sun_garden", "flat"): d[c] = 0.0
                    r = H.simulate(site, opt=D.B, a=H.A | D.OFF | D.MIDDLE | D.COLDER | dict(hp_heat_w=3000.0, heat_set=18.7, heat_cold_loss=0.0, ervs=0.0, erv_moist=0.0), d=d, base_w=D.STRICT_W)
                    q = (r.heat_w * np.clip(.40 * 318 / (45 - r.temp_air + 8), 1.3, 4.5)).sum() / 1000; o.append((days[i][0], d.temp_air.min(), d.temp_air.mean(), (q + JACKET_W * .072) * D.DIESEL, r.t_room.min()))
                o = pd.DataFrame(o, columns="start low mean litres room_low".split())
                for lab, x in (("every stretch", o), ("low not under -20 C", o[o.low >= -20]), ("low not under -25 C", o[o.low >= -25])): w = x.loc[x.litres.idxmax()]; rows.append(dict(site=site, sun=sun, fresh_l_s=fresh, stretches=lab, start=w.start, low=w.low, mean=w["mean"], litres=w.litres, times_1_5=1.5 * w.litres, room_low=w.room_low))
    T = pd.DataFrame(rows).round({k: 1 for k in ("low", "mean", "litres", "times_1_5", "room_low")}); T["start"] = T.start.astype(str).str[:10]; T.to_csv(H.HERE / "fuel_need.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
