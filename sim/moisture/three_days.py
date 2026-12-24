# SPDX-License-Identifier: GPL-3.0-or-later
"""72 hours in the strict power mode of the electrical design: no cooling, no dehumidifier, no lamps, no hot water, one hot meal a day; only the diesel heater warms. python sim/moisture/three_days.py
Every 72-hour stretch of the month is run on its own, starting at midnight from a normal house. Two people and the garden stay in."""
import numpy as np, pandas as pd
import house as H
import unit_lost as U
from garden_dry import SPOT
B = "Bd"; STRICT_W = 100.0            # everything still on: fridge, fans, controls. ASSUMED
SRC = 2.5 / 1.0 / 24, 0.4             # kg/h from two people day and night, kg from the one hot meal at 18 h; no shower
DIESEL = .49 / 4.0                    # L per kWh of heat, maker's sheet, as in backup_heat.py
WINDOW = "if tr > 24.0 and to < tr - 1 and wo < wrh(tr, 0.57, p): mw = clip(tr - 24.0, 0.0, 1.0) * winflow * 1e-3 * rho * max(clip((rhr - 0.40) / 0.05, 0.0, 1.0), clip(tr - 25.5, 0.0, 1.0))"
OPEN_COOL = ((WINDOW, "if tr > 22.0 and to < tr: mw = winflow * 1e-3 * rho"),); SHUT = ((WINDOW, "mw = 0.0"),)
OPEN_DAMP = ((WINDOW, "if rhr > 0.60 and wo < wr: mw = winflow * 1e-3 * rho"),)
START = lambda r, g, h: (("tr, tm, tg = 21.0, 21.0, 22.0; wr = wrh(21.0, 0.5, Pa[0])", f"tr, tm, tg = {r}, {r}, {g}; wr = wrh({r}, {h}, Pa[0])"),)


def heat_index(t, rh):      # NOAA, C and 0..1; shade, light wind
    f = np.asarray(t) * 1.8 + 32; r = np.asarray(rh) * 100; s = .5 * (f + 61 + (f - 68) * 1.2 + r * .094)
    x = -42.379 + 2.04901523 * f + 10.14333127 * r - .22475541 * f * r - .00683783 * f * f - .05481717 * r * r + .00122874 * f * f * r + .00085282 * f * r * r - .00000199 * f * f * r * r
    return (np.where((s + f) / 2 < 80, s, x) - 32) / 1.8


def strict(d):
    d = d.copy(); d["lamp"] = 0.0; d["vapor_kg"] = d.vapor_kg * np.where(d.flat > 20, .5, .25); d["src"] = SRC[0] + np.where(d.hour == 18, SRC[1], 0.0); return d     # half the plant vapor by day, a quarter by night: ASSUMED


OFF = dict(hp_evap_w=1.0, dehum_w=.01, garden_heat_w=0.0, garden_max_t=99.0)
SUMMER = {"shut, fresh-air fan only": (SHUT, dict(garden_leak_l_s=15.0)), "windows open when it is cooler outside, 150 L/s": (OPEN_COOL, dict(window_flow_l_s=150.0)), "the same, garden doors open": (OPEN_COOL, dict(window_flow_l_s=150.0, garden_leak_l_s=70.0)),
          "the same, 300 L/s": (OPEN_COOL, dict(window_flow_l_s=300.0, garden_leak_l_s=70.0)),
          "shut, room unit cools only above 28 C": (SHUT + (("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - 28.0, 0.0, 1.0) * qmax"),), dict(hp_evap_w=U.COOL_W)),
          "windows open when it is cooler outside, room unit cools above 28 C": (OPEN_COOL + (("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - 28.0, 0.0, 1.0) * qmax"),), dict(hp_evap_w=U.COOL_W, window_flow_l_s=150.0))}
WINTER = {"shut, fresh-air fan": (SHUT, {}), "garden doors open": (SHUT, dict(garden_leak_l_s=70.0)), "garden doors open, 10 L/s of extra air when damp": (OPEN_DAMP, dict(garden_leak_l_s=70.0, window_flow_l_s=10.0))}
if __name__ == "__main__":
    rows = []; every = []
    for site, mo, cases in (("Phoenix", 7, SUMMER), ("Atlanta", 7, SUMMER), ("Minneapolis", 1, WINTER)):
        cold = mo == 1; full = strict(H.forcing(site, "winter" if cold else "full")); full = full[full.month == mo]; days = list(full.groupby("day")); one = START(20.0, 21.0, .50) if cold else START(25.0, 26.0, .55)
        for name, (sw, ch) in cases.items():
            H.run = U.patched(*(sw + one)); out = []
            for i in range(len(days) - 2):
                if (days[i + 2][0] - days[i][0]).days != 2: continue
                d = pd.concat([days[i + k][1] for k in range(3)])
                if len(d) != 72: continue
                a = H.A | OFF | (dict(hp_heat_w=3000.0, heat_set=18.7, heat_cold_loss=0.0) if cold else dict(hp_heat_w=0.0)) | ch
                r = H.simulate(site, opt=B, a=a, d=d, base_w=STRICT_W); hi = heat_index(r.t_room, r.rh_room); dew = np.array([H.dewpoint(H.wrh(t, min(x, 1.0), p), p) for t, x, p in zip(r.t_room, r.rh_room, r.pressure)])
                heat = (r.heat_w * np.clip(.40 * 318 / (45 - r.temp_air + 8), 1.3, 4.5)).sum() / 1000 if cold else 0.0
                out.append(dict(start=str(days[i][0].date()), out_mean=d.temp_air.mean(), sun=d.flat.sum() / 3000, room_mean=r.t_room.mean(), room_high=r.t_max.max(), room_low=r.t_room.min(), night_low=r.t_room.groupby(r.day).min().max(), feels_high=float(hi.max()), feels_over_39_pct=100 * float((hi > 39.4).mean()), first_h_over_32=float(np.argmax(r.t_room.values > 32)) if (r.t_room > 32).any() else np.nan,
                                rh_mean=100 * r.rh_room.mean(), rh_end=100 * r.rh_room.iloc[-12:].mean(), over60_pct=100 * (r.rh_room > .6).mean(), over80_pct=100 * (r.rh_room > .8).mean(), garden_high=r.t_garden.max(), garden_low=r.t_garden.min(), garden_rh=100 * r.rh_garden.mean(), window_corner_wet_pct=100 * float(np.mean(r.temp_air + SPOT["window corner"] * (r.t_room - r.temp_air) < dew)), diesel_l=heat * DIESEL, cooling_kwh_day=(r.cool_w + r.fan_w).sum() / 3000, window_h=float((r["window"] > 0).sum())))
            T = pd.DataFrame(out); every += [dict(site=site, case=name) | q for q in out] if "28 C" in name else []; key = "room_low" if cold else "room_high"; worst = T.loc[T.diesel_l.idxmax() if cold else T.room_high.idxmax()]; dark = T.loc[T.sun.idxmin()]; mid = T.loc[(T[key] - T[key].median()).abs().idxmin()]
            for lab, q in (("worst", worst), ("darkest", dark), ("middle", mid)): rows.append(dict(site=site, case=name, stretch=lab, stretches=len(T)) | q.to_dict())
    T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "three_days.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
    pd.DataFrame(every)[["site", "case", "start", "out_mean", "sun", "cooling_kwh_day", "room_high", "rh_mean"]].round(2).to_csv(H.HERE / "three_days_cooling.csv", index=False, lineterminator="\n")     # every stretch, for sizing the battery
    leave = []     # cooling lost at a given hour of the day: hours until the rooms pass 28, 30 and 32 C, everything shut
    for site in ("Phoenix", "Atlanta"):
        full = strict(H.forcing(site, "full")); full = full[full.month == 7].reset_index(); H.run = U.patched(*(SHUT + START(25.0, 26.0, .55)))
        for hour in (0, 6, 12, 18):
            at = [i for i in full.index[full.hour == hour] if i + 48 <= len(full) and full.year[i] == full.year[i + 47]]; t = [H.simulate(site, opt=B, a=H.A | OFF | dict(hp_heat_w=0.0), d=full.iloc[i:i + 48], base_w=STRICT_W).t_max.values for i in at]
            leave.append(dict(site=site, cooling_lost_at=hour) | {f"{k}_h_to_{c}C": f([(np.argmax(x > c) + 1 if (x > c).any() else 99) for x in t]) for c in (28, 30, 32) for k, f in (("shortest", min), ("middle", np.median))})
    L = pd.DataFrame(leave); L.to_csv(H.HERE / "three_days_leave.csv", index=False, lineterminator="\n"); print(L.to_string(index=False))
    co2 = {f"{q} L/s": round(420 + 2 * .0052 / q * 1e6) for q in (15, 5, H.val("air", "leakage") * H.geometry()["vol"] / 3.6)}; print("carbon dioxide for two people at rest, ppm in the end:", co2)
