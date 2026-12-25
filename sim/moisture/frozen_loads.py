# SPDX-License-Identifier: GPL-3.0-or-later
"""FROZEN 2026-12-24 for the battery hours of DEC-029 and the electrical study: hourly loads in an outage, no lamps, everything the house still needs on 100 W. SIMULATED, not reviewed.
April to October at 27 C (rooms 26.5 to 27.5) for Phoenix and Atlanta, with and without outside screens; November to March heating at 18 C for Minneapolis. python sim/moisture/frozen_loads.py"""
import numpy as np, pandas as pd
import garden_screens as S
import house as H
import three_days as D
import unit_lost as U
COLD = [k for k in D.WINTER if k.startswith("shut, fresh-air fan")][0], "no heat recovery at all"


def check(site, plan_file, F):      # the same three days at 27 C must need more than at 28 C with the same sun, people and shades
    q = pd.read_csv(H.HERE / "three_days_cooling.csv"); q = q[(q.site == site) & q.case.str.startswith("shut")]; o = []
    for inp, col in (("automatic", "inside_shades"), ("hard", "no_shades_hard")):
        a = q[q.inputs == inp].set_index("start").cooling_kwh_day; b = F.groupby(["year", "day"])[f"cool_{col}_w"].sum() / 1000; b.index = [str(d.date()) for _, d in b.index]; b = b.rolling(3).mean().shift(-2)
        x = pd.DataFrame(dict(at28=a, at27=b)).dropna(); o.append((inp, len(x), round((x.at27 - x.at28).min(), 2), round((x.at27 - x.at28).mean(), 2), round(x.at28.max(), 1), round(x.at27.max(), 1)))
    print(site, "27 C less 28 C, kWh/day (inputs, stretches, least, mean, most at 28, most at 27):", o)


if __name__ == "__main__":
    hold = ("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - 26.5, 0.0, 1.0) * qmax"); H.run = U.patched(*(D.SHUT + (hold,) + D.START(26.8, 27.5, .55)))
    for site in ("Phoenix", "Atlanta"):
        d = H.weather(site); p = S.passes(d, "above 22 C, garden window always open"); up, dn = S.sun(site, 1.0, 1.0, 1.0), S.sun(site, 1.0, S.DENSE, S.DENSE); scr = up.copy()
        for k in ("sun_room", "sun_garden"): scr[k] = np.where(p["sky"] < 1, dn[k], up[k])
        cases = dict(inside_shades=(D.forcing(site, "full"), D.MIDDLE), no_shades_hard=(D.forcing(site, "full", True), D.HARD), screens_hard=(scr, D.HARD), all_screens_shut_hard=(S.sun(site, S.DENSE, S.DENSE, S.DENSE), D.HARD)); F = None
        for name, (f, people) in cases.items():
            f = f[f.month.between(4, 10)]; parts = [H.simulate(site, opt=D.B, a=H.A | D.OFF | people | dict(hp_heat_w=0.0, coil_fan_w=50.0, hp_evap_w=U.COOL_W), d=q, base_w=D.STRICT_W) for _, q in f.groupby("year")]; r = pd.concat(parts)
            if F is None: F = pd.DataFrame(dict(year=r.year, day=r.day, month=r.month, hour=r.hour, out_c=r.temp_air.round(1), sun_w_m2=r.flat.round(0)))
            F[f"cool_{name}_w"] = (r.cool_w + r.fan_w).round(0); F[f"house_{name}_w"] = (r.total_w - r.frost_w * (1 + H.val("energy_common", "loss_fraction"))).round(0); F[f"room_{name}_c"] = r.t_max.round(1)
        check(site, None, F); G = F.copy(); G["day"] = [str(x.date()) for x in F.day]; G.to_csv(H.HERE / f"frozen_cooling_{site.lower()}.csv", index=False, lineterminator="\n")
        day = F.groupby(["year", "day"]).agg({"sun_w_m2": "sum"} | {c: "sum" for c in F if c.endswith("_w")}) / 1000; day["month"] = [x.month for _, x in day.index]; three = day.drop(columns="month").groupby("year").rolling(3).mean().droplevel(0).dropna()
        for name in cases: h = three[f"house_{name}_w"]; c = three[f"cool_{name}_w"]; dk = three.sun_w_m2.idxmin(); hot = (h / three.sun_w_m2.clip(lower=.5)).idxmax(); print(site, name, "| most in 3 days, kWh/day cooling/house:", round(c.max(), 1), round(h.max(), 1), "ending", h.idxmax()[1].date(), "| August mean", round(day[day.month == 8][f"cool_{name}_w"].mean(), 1), round(day[day.month == 8][f"house_{name}_w"].mean(), 1), "| most for its sun", hot[1].date(), round(three.sun_w_m2[hot], 1), round(c[hot], 1), round(h[hot], 1))
    site = "Minneapolis"; f = D.forcing(site, "winter") ; f = f[(f.month <= 3) | (f.month >= 11)]; F = None
    for name, key in (("exchanger_working", COLD[0]), ("no_exchanger", COLD[1])):
        sw, ch = D.WINTER[key]; H.run = U.patched(*(sw + D.START(18.7, 19.0, .4))); parts = [H.simulate(site, opt=D.B, a=H.A | D.OFF | D.MIDDLE | dict(hp_heat_w=3000.0, heat_set=18.7, heat_cold_loss=0.0) | ch, d=q, base_w=D.STRICT_W) for _, q in f.groupby(["year", f.month > 6])]; r = pd.concat(parts)
        if F is None: F = pd.DataFrame(dict(year=r.year, day=[str(x.date()) for x in r.day], month=r.month, hour=r.hour, out_c=r.temp_air.round(1), sun_w_m2=r.flat.round(0), frost_heaters_battery_and_tanks_w=pd.concat([D.frost(q.temp_air) * 1.0 for _, q in f.groupby(["year", f.month > 6])]).values.round(0)))
        F[f"heat_{name}_w"] = (r.heat_w * np.clip(.40 * 318 / (45 - r.temp_air + 8), 1.3, 4.5)).round(0)
    F.to_csv(H.HERE / "frozen_heating_minneapolis.csv", index=False, lineterminator="\n"); print(F[F.month == 1].groupby("year").mean(numeric_only=True).round(0).to_string()); print("worst 72 h mean W", F.filter(like="_w").rolling(72).mean().max().round(0).to_dict())
