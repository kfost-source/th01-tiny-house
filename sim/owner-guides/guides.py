# SPDX-License-Identifier: GPL-3.0-or-later
"""Numbers behind the owner's guides: when the outside screens are down, how high the sun stands, how far trees must be, and what a shaded place costs.

Reads the hourly weather of 2023 to 2025 (NASA POWER, in _scratch/weather) through sim/moisture/house.py. The screen rule is the one of the control draft (branch gate1/controls): hot season = more than
25 C outdoors within the last 7 days; then down above 22 C. The files hold no wind, so the rule "in above 10 m/s" is left out. CALCULATED from ASSUMED limits.    python sim/owner-guides/guides.py
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, pvlib
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent; sys.path.insert(0, str(ROOT / "sim/moisture"))
import house as H  # noqa: E402
OUT_C, SEASON_C, SEASON_H = 22.0, 25.0, 7 * 24
GROUND_KW, ROOF_KW, EFF, TILT = 8 * .43, 6 * .43, .78, 50      # eight ground and six roof panels of 430 W; 78% from params/th01.yaml; ground panels at 50 degrees as in the house model
SEASON = {12: "winter", 1: "winter", 2: "winter", 3: "spring", 4: "spring", 5: "spring", 6: "summer", 7: "summer", 8: "summer", 9: "autumn", 10: "autumn", 11: "autumn"}
clock = lambda h: f"{int(h):02d}:00"


def screens(site):
    """One line for each month: on how many days the screens go down in daylight, and between which hours on the middle one of those days (standard time)."""
    d = H.weather(site); hot = (d.temp_air > SEASON_C).rolling(SEASON_H, min_periods=1).max() > 0
    d["down"] = hot & (d.temp_air > OUT_C); d["sun"] = d.ghi > 20; d["both"] = d.down & d["sun"]; rows = []
    g = d[d.both].groupby("day").hour.agg(["min", "max"]); g["month"] = g.index.month
    for m, x in d.groupby("month"):
        k = g[g.month == m]; days = x.day.nunique(); q = len(k) / days
        rows.append(dict(city=site, month=m, days_with_screens_pct=round(100 * q), down_from=clock(k["min"].median()) if q >= .1 else "", up_after=clock(k["max"].median() + 1) if q >= .1 else "", daylight_hours_down=round(x.both.sum() / days, 1), night_hours_over_22=round((x.down & ~x["sun"]).sum() / days, 1)))
    return rows


def noon(lat, decl): return 90 - abs(lat - decl)


def height(lat, decl, hour):
    """Height of the sun in degrees by the plain sphere formula; hour is solar time."""
    a, b, w = np.radians(lat), np.radians(decl), np.radians(15 * (hour - 12)); return np.degrees(np.arcsin(np.sin(a) * np.sin(b) + np.cos(a) * np.cos(b) * np.cos(w)))


def heights():
    rows = []
    for lat in (30, 35, 40, 45, 50):
        r = dict(latitude=lat, noon_21_dec=noon(lat, -23.44), noon_21_mar_sep=noon(lat, 0), noon_21_jun=noon(lat, 23.44), at_10_and_14_on_21_dec=height(lat, -23.44, 10))
        r["tree_distance_noon"] = 1 / np.tan(np.radians(r["noon_21_dec"])); r["tree_distance_10_to_14"] = np.cos(np.radians(azimuth(lat, -23.44, 10))) / np.tan(np.radians(r["at_10_and_14_on_21_dec"]))
        rows.append({k: round(float(v), 1) for k, v in r.items()})
    return rows


def azimuth(lat, decl, hour):
    """Degrees east or west of due south. A tree line running east-west shades by the part of the sun's direction that points south."""
    h = np.radians(height(lat, decl, hour)); return np.degrees(np.arcsin(np.cos(np.radians(decl)) * np.sin(np.radians(15 * (12 - hour))) / np.cos(h)))


def shaded(site):
    """Solar power with a clear sky line and with a row of trees that hides everything lower than 15, 30 or 45 degrees between southeast and southwest. The bright sky behind the trees is left in, so the loss is a little too small."""
    d = H.weather(site); lat, lon = H.SITES[site]; p = pvlib.solarposition.get_solarposition(d.index + pd.Timedelta("30min"), lat, lon); p.index = d.index; rows = []
    def kwh(dni, ground=GROUND_KW):
        f = lambda tilt: pvlib.irradiance.get_total_irradiance(tilt, 180, p.apparent_zenith, p.azimuth, dni, d.ghi - (d.dni - dni) * np.cos(np.radians(p.apparent_zenith)).clip(lower=0), d.dhi, albedo=.2, model="isotropic").poa_global.fillna(0).clip(lower=0)
        return EFF * (ground * f(TILT) + ROOF_KW * f(0)) / 1000
    days = d.groupby(d.month.map(SEASON)).day.nunique(); s = d.month.map(SEASON); free = kwh(d.dni).groupby(s).sum() / days; roof = kwh(d.dni, 0).groupby(s).sum() / days
    for up in (0, 15, 30, 45):
        hid = (p.apparent_elevation < up) & p.azimuth.between(135, 225); k = kwh(d.dni.where(~hid, 0.0)).groupby(s).sum() / days
        rows += [dict(city=site, season=n, trees_hide_below_deg=up, solar_kwh_day=round(k[n], 1), left_pct=round(100 * k[n] / free[n]), roof_only_open_kwh_day=round(roof[n], 1)) for n in ("winter", "spring", "summer", "autumn")]
    return rows


if __name__ == "__main__":
    S = pd.DataFrame([r for c in H.SITES for r in screens(c)]); S.to_csv(HERE / "screens.csv", index=False)
    pd.DataFrame(heights()).to_csv(HERE / "sun_heights.csv", index=False); T = pd.DataFrame([r for c in H.SITES for r in shaded(c)]); T.to_csv(HERE / "shaded_place.csv", index=False)
    pd.set_option("display.width", 200); print(S.to_string(index=False)); print(pd.DataFrame(heights()).to_string(index=False)); print(T.pivot_table(index=["city", "season"], columns="trees_hide_below_deg", values=["solar_kwh_day", "left_pct"]).to_string())
