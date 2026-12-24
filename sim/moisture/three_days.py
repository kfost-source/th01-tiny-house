# SPDX-License-Identifier: GPL-3.0-or-later
"""72 hours in the strict power mode of the electrical design: no cooling, no dehumidifier, no lamps, no hot water, one hot meal a day; only the diesel heater warms. python sim/moisture/three_days.py
Every 72-hour stretch of the month is run on its own, starting at midnight from a normal house. Two people and the garden stay in. "expected" has the shades closed in the sun; "hard" is the safety case: shades open, wilted plants, sun on the skin, more body heat, more sweat."""
import numpy as np, pandas as pd
import house as H
import unit_lost as U
from garden_dry import SPOT
H.OPT["Bs"] = dict(vent=0, split=0, cold=0, erv=1); B = "Bs"; STRICT_W = 100.0            # everything still on: fridge, fans, controls. ASSUMED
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


HARD = dict(people_heat_w=150.0)
def forcing(site, plan, hard=False):
    d = H.forcing(site, plan)
    if hard:      # the plants' water stays as with shades, then drops because they wilt
        v = d.vapor_kg.values * .4; d = H.forcing(site, plan, H.A | dict(shade_pass=1.0)); d["vapor_kg"] = v; g = H.geometry()
        d["sun_room"] += .6 * .04 * (H.A["u_roof"] * g["roof"] * d.flat + H.A["u_wall"] * (13.0 * d.south + 6.0 * d.east + 18.0 * d.north))      # sun on roof and walls: absorbs 0.6, outside film 0.04 m2K/W; wall areas about right
    d = strict(d); d["src"] += (2.5 / 24 if hard else 0.0); return d


def strict(d):
    d = d.copy(); d["lamp"] = 0.0; d["vapor_kg"] = d.vapor_kg * np.where(d.flat > 20, .5, .25); d["src"] = SRC[0] + np.where(d.hour == 18, SRC[1], 0.0); return d     # half the plant vapor by day, a quarter by night: ASSUMED


OFF = dict(coil_fan_w=0.0, hp_evap_w=1.0, dehum_w=.01, garden_heat_w=0.0, garden_max_t=99.0)
SUMMER = {"shut, fresh-air fan only": (SHUT, dict(garden_leak_l_s=15.0)), "windows open when it is cooler outside, 150 L/s": (OPEN_COOL, dict(window_flow_l_s=150.0)), "the same, garden doors open": (OPEN_COOL, dict(window_flow_l_s=150.0, garden_leak_l_s=70.0)),
          "the same, 300 L/s": (OPEN_COOL, dict(window_flow_l_s=300.0, garden_leak_l_s=70.0)),
          "shut, room unit cools only above 28 C": (SHUT + (("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - 28.0, 0.0, 1.0) * qmax"),), dict(coil_fan_w=50.0, hp_evap_w=U.COOL_W)),
          "windows open when it is cooler outside, room unit cools above 28 C": (OPEN_COOL + (("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - 28.0, 0.0, 1.0) * qmax"),), dict(coil_fan_w=50.0, hp_evap_w=U.COOL_W, window_flow_l_s=150.0))}
COLDER = {k: H.A[k] * 1.15 for k in ("u_roof", "u_wall", "u_floor", "u_door")}
WINTER = {"shut, fresh-air fan": (SHUT, {}), "shut, shell loses 15% more": (SHUT, COLDER), "garden doors open": (SHUT, dict(garden_leak_l_s=70.0)), "garden doors open, 10 L/s of extra air when damp": (OPEN_DAMP, dict(garden_leak_l_s=70.0, window_flow_l_s=10.0))}
if __name__ == "__main__":
    rows = []; every = []
    for site, mo, cases, hard in (("Phoenix", 7, SUMMER, False), ("Phoenix", 7, SUMMER, True), ("Atlanta", 7, SUMMER, False), ("Atlanta", 7, SUMMER, True), ("Minneapolis", 1, WINTER, False)):
        cold = mo == 1; full = forcing(site, "winter" if cold else "full", hard); full = full[full.month == mo]; days = list(full.groupby("day")); one = START(20.0, 21.0, .50) if cold else START(25.0, 26.0, .55)
        for name, (sw, ch) in cases.items():
            H.run = U.patched(*(sw + one)); out = []
            for i in range(len(days) - 2):
                if (days[i + 2][0] - days[i][0]).days != 2: continue
                d = pd.concat([days[i + k][1] for k in range(3)])
                if len(d) != 72: continue
                a = H.A | OFF | (HARD if hard else {}) | (dict(hp_heat_w=3000.0, heat_set=18.7, heat_cold_loss=0.0) if cold else dict(hp_heat_w=0.0)) | ch
                r = H.simulate(site, opt=B, a=a, d=d, base_w=STRICT_W); hi = heat_index(r.t_room, r.rh_room); dew = np.array([H.dewpoint(H.wrh(t, min(x, 1.0), p), p) for t, x, p in zip(r.t_room, r.rh_room, r.pressure)])
                heat = (r.heat_w * np.clip(.40 * 318 / (45 - r.temp_air + 8), 1.3, 4.5)).sum() / 1000 if cold else 0.0
                out.append(dict(start=str(days[i][0].date()), out_mean=d.temp_air.mean(), sun=d.flat.sum() / 3000, room_mean=r.t_room.mean(), room_high=r.t_max.max(), room_low=r.t_room.min(), night_low=r.t_room.groupby(r.day).min().max(), feels_high=float(hi.max()), feels_over_39_pct=100 * float((hi > 39.4).mean()), first_h_over_32=float(np.argmax(r.t_room.values > 32)) if (r.t_room > 32).any() else np.nan,
                                rh_mean=100 * r.rh_room.mean(), rh_end=100 * r.rh_room.iloc[-12:].mean(), over60_pct=100 * (r.rh_room > .6).mean(), over80_pct=100 * (r.rh_room > .8).mean(), garden_high=r.t_garden.max(), garden_low=r.t_garden.min(), garden_rh=100 * r.rh_garden.mean(), window_corner_wet_pct=100 * float(np.mean(r.temp_air + SPOT["window corner"] * (r.t_room - r.temp_air) < dew)), diesel_l=heat * DIESEL, cooling_kwh_day=(r.cool_w + r.fan_w).sum() / 3000, house_kwh_day=(r.total_w - r.frost_w * (1 + H.val("energy_common", "loss_fraction"))).sum() / 3000, frost_kwh_day=r.frost_w.sum() / 3000))
            T = pd.DataFrame(out); every += [dict(site=site, inputs="hard" if hard else "expected", case=name) | q for q in out] if "28 C" in name else []; key = "diesel_l" if cold else "room_high"; worst = T.loc[T.diesel_l.idxmax() if cold else T.room_high.idxmax()]; dark = T.loc[T.sun.idxmin()]; mid = T.loc[(T[key] - T[key].median()).abs().idxmin()]
            for lab, q in (("worst", worst), ("darkest", dark), ("middle", mid)): rows.append(dict(site=site, inputs="hard" if hard else "expected", case=name, stretch=lab, stretches=len(T)) | q.to_dict())
    T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "three_days.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
    pd.DataFrame(every)[["site", "inputs", "case", "start", "out_mean", "sun", "cooling_kwh_day", "house_kwh_day", "room_high", "rh_mean"]].round(2).to_csv(H.HERE / "three_days_cooling.csv", index=False, lineterminator="\n")     # every stretch, for sizing the battery
    leave = []     # cooling lost at a given hour (standard time): hours until the rooms pass 30 and 32 C, everything shut, from a house held at 25 or 28 C
    def passed(x, c, t0):
        if t0 > c: return 0.0
        if not (x > c).any(): return 99.0
        i = int(np.argmax(x > c)); lo = x[i - 1] if i else t0; return i + max(0.0, (c - lo) / max(x[i] - lo, 1e-6))     # between the hourly highs
    for site in ("Phoenix", "Atlanta"):
        for hard in (False, True):
            full = forcing(site, "full", hard); full = full[full.month == 7].reset_index()
            for t0 in (25.0, 28.0):
                H.run = U.patched(*(SHUT + START(t0, t0 + 1, .55)))
                for hour in (0, 6, 12, 18):
                    at = [i for i in full.index[full.hour == hour] if i + 48 <= len(full) and full.year[i] == full.year[i + 47]]; t = [H.simulate(site, opt=B, a=H.A | OFF | (HARD if hard else {}) | dict(hp_heat_w=0.0), d=full.iloc[i:i + 48], base_w=STRICT_W).t_max.values for i in at]
                    leave.append(dict(site=site, inputs="hard" if hard else "expected", start_c=t0, cooling_lost_at=hour) | {f"{k}_h_to_{c}C": f([passed(x, c, t0) for x in t]) for c in (30, 32) for k, f in (("shortest", min), ("middle", np.median))})
    L = pd.DataFrame(leave).round(1); L.to_csv(H.HERE / "three_days_leave.csv", index=False, lineterminator="\n"); print(L.to_string(index=False))
    V = H.geometry()["vol"] * 1000; leak = H.val("air", "leakage") * V / 3600; fill = lambda c, q, g=.0104: -V / q / 3600 * np.log((g / q * 1e6 + 420 - c) / (g / q * 1e6 + 420 - 1113)); print("fan stopped, hours to 2500 and 5000 ppm: leaks", fill(2500, leak), fill(5000, leak), "half the leaks", fill(2500, leak / 2), fill(5000, leak / 2), "end", .0104 / leak * 2e6 + 420)
    co2 = {f"{q} L/s": round(420 + 2 * .0052 / q * 1e6) for q in (15, 5, H.val("air", "leakage") * H.geometry()["vol"] / 3.6)}; print("carbon dioxide for two people at rest, ppm in the end:", co2)
