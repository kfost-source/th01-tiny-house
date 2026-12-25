# SPDX-License-Identifier: GPL-3.0-or-later
"""July cooling with the rooms held near 27 C, with and without outside screens, for sizing the battery. python sim/moisture/july_27.py"""
import numpy as np, pandas as pd
import garden_screens as S
import house as H
import three_days as D
import unit_lost as U
if __name__ == "__main__":
    hold = ("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - 26.5, 0.0, 1.0) * qmax"); H.run = U.patched(*(D.SHUT + (hold,) + D.START(26.8, 27.5, .55))); rows = []
    for site in ("Phoenix", "Atlanta"):
        d = H.weather(site); ok = "above 22 C, garden window always open"; p = S.passes(d, ok); up, dn = S.sun(site, 1.0, 1.0, 1.0), S.sun(site, 1.0, S.DENSE, S.DENSE); scr = up.copy(); m = p["sky"] < 1
        for k in ("sun_room", "sun_garden"): scr[k] = np.where(m, dn[k], up[k])
        mid = D.forcing(site, "full"); allscr = S.sun(site, S.DENSE, S.DENSE, S.DENSE)
        for name, f, people in (("inside shades on automatic", mid, D.MIDDLE), ("no shades, hard case", D.forcing(site, "full", True), D.HARD), ("outside screens above 22 C, garden window open, hard case", scr, D.HARD), ("outside screens on all glass, hard case", allscr, D.HARD)):
            f = f[f.month == 7]; days = list(f.groupby("day")); o = []
            for i in range(len(days) - 2):
                if (days[i + 2][0] - days[i][0]).days != 2: continue
                q = pd.concat([days[i + k][1] for k in range(3)]); r = H.simulate(site, opt=D.B, a=H.A | D.OFF | people | dict(hp_heat_w=0.0, coil_fan_w=50.0, hp_evap_w=U.COOL_W), d=q, base_w=D.STRICT_W); o.append((str(days[i][0].date()), q.flat.sum() / 3000, (r.cool_w + r.fan_w).sum() / 3000, (r.total_w - r.frost_w).sum() / 3000, r.t_max.max(), r.cool_w.max()))
            o = pd.DataFrame(o, columns=["start", "sun", "cooling_kwh_day", "house_kwh_day", "room_high", "peak_w"])
            for lab, i in (("darkest", o.sun.idxmin()), ("most for its sun", (o.house_kwh_day / o.sun).idxmax()), ("most", o.cooling_kwh_day.idxmax()), ("middle", (o.cooling_kwh_day - o.cooling_kwh_day.median()).abs().idxmin())): rows.append(dict(site=site, case=name, stretch=lab) | o.loc[i].to_dict())
    R = pd.DataFrame(rows).round(2); R.to_csv(H.HERE / "july_27.csv", index=False, lineterminator="\n"); print(R.to_string(index=False))
