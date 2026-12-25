# SPDX-License-Identifier: GPL-3.0-or-later
"""When is the ground wet? The eight loose panels may not be used on wet ground until the electrical design has a safer lead. python sim/twin/ground.py writes ground.csv: the sun lost, month by month.

The weather files hold no rain, dew, snow or wind, so all three are derived, hour by hour, from air temperature, humidity, pressure and sun. ASSUMED, a rough picture and no forecast of one real day:
  dew    water balance of a thin wet layer on grass: Penman's equation with the net radiation of FAO paper 56 and a guessed wind. Where it comes out negative, dew falls; where positive, the layer dries.
  rain   an hour with humid air under a dull sky (RAIN_SKY). How humid is set for each city (FIT), so that the days with rain come out near the days a year with 0.25 mm or more, 1991 to 2020 (SOURCED, currentresults.com from NOAA): Atlanta 116, Denver 84, Minneapolis 119, Phoenix 33, Seattle 156. ground.txt shows what comes out. That fits the number of days, not which days.
  snow   the same below 1 C. It lies until warm air has melted it, 3 mm per degree and day."""
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
FIT = dict(Atlanta=86.0, Denver=66.0, Minneapolis=87.0, Phoenix=52.0, Seattle=60.0)      # least humidity of a rainy hour, %
RAIN_RH, RAIN_SKY, WIND, HOLD, FALL = 84.0, .35, (1.0, 2.0), 1.0, 1.0      # %, share of a clear sky's sun, m/s by night and day, mm that grass and cloth hold, mm per hour of rain


def wet(d, rain_rh=RAIN_RH, rain_sky=RAIN_SKY, wind=WIND):
    """d: a weather frame of the house model. Returns hourly: ground wet, dew falling, rain."""
    t, rh, p, sun = (d[k].to_numpy(float) for k in ("temp_air", "relative_humidity", "pressure", "ghi")); es = .6108 * np.exp(17.27 * t / (t + 237.3)); ea = es * rh / 100; slope = 4098 * es / (t + 237.3) ** 2; gamma = .000665 * p / 1000
    top = d.ghi.groupby([d.month.values, d.hour.values]).transform(lambda x: x.quantile(.95)).to_numpy(float)      # a clear sky at this hour of this month
    sky = np.where(top > 100, np.clip(sun / np.maximum(top, 1), .3, 1.0), np.nan); sky = pd.Series(sky).ffill().bfill().to_numpy()      # at night the last look at the sky counts
    day = sun > 5; u = np.where(day, wind[1], wind[0]); out = 5.67e-8 * (t + 273.15) ** 4 * np.maximum(.05, .34 - .14 * np.sqrt(ea)) * np.clip(1.35 * sky - .35, .05, 1.0); net = .77 * sun - out
    pen = 3600 / 2.45e6 * (slope * net * np.where(day, .9, .5) + gamma * 6.43e6 / 86400 * (1 + .536 * u) * (es - ea)) / (slope + gamma)      # mm/h from a wet surface; the soil takes or gives a part of the net radiation
    rain = (rh >= rain_rh) & (sky < rain_sky); n = len(t); w = np.zeros(n, bool); layer = snow = 0.0
    for i in range(n):
        if rain[i]:
            if t[i] < 1: snow += FALL
            else: layer = HOLD
        if snow > 0: m = min(snow, max(0.0, t[i]) * 3 / 24); snow -= m; layer = HOLD if m else layer
        else: layer = min(HOLD, max(0.0, layer - pen[i]))
        w[i] = snow > 0 or layer > .02
    return w, pen < -.005, rain


def usable(d, how="day", rain_rh=RAIN_RH):
    """1 where the ground panels may work. day: not on a day whose ground was wet in any sunny hour. hour: folded out as soon as the ground is dry."""
    w = wet(d, rain_rh)[0]
    if how == "hour": return 1.0 - w
    bad = pd.Series(w & (d.ghi.to_numpy() > 50), index=d.index).groupby(d.day.values).transform("any").to_numpy(); return 1.0 - bad


if __name__ == "__main__":
    import physics as X
    import size as E
    H, I = X.H, X.S.I; rows = []; eff = H.val("power", "solar_efficiency") * E.PV["w"] / 1000; roof, ground = sum(I["solar"]["roof_panels"].values()), sum(I["solar"]["ground_panels"].values()); check = []
    for site in H.SITES:
        d = H.weather(site); w, dew, rain = wet(d, FIT[site]); years = d.day.nunique() / 365.25; days = lambda x: pd.Series(x).groupby(d.day.values).any().sum() / years; a, b = usable(d, "day", FIT[site]), usable(d, "hour", FIT[site])
        check.append(f"{site}: rain or snow on {days(rain):.0f} days a year, dew on {days(dew):.0f}, ground panels off on {days(a == 0):.0f}")
        for name, g in [*d.assign(a=a, b=b).groupby("month"), ("year", d.assign(a=a, b=b))]:
            n = g.day.nunique(); r, s = eff * roof * g.flat.sum() / 1000 / n, eff * ground * g.tilt50.sum() / 1000 / n; s1, s2 = (eff * ground * (g.tilt50 * g[k]).sum() / 1000 / n for k in "ab")
            rows.append(dict(site=site, month=name, roof_kwh_day=r, ground_kwh_day=s, days_off_pct=100 * (1 - g.groupby("day").a.max().mean()), lost_whole_day_kwh_day=s - s1, lost_whole_day_pct=100 * (s - s1) / (r + s), lost_until_dry_kwh_day=s - s2, lost_until_dry_pct=100 * (s - s2) / (r + s)))
    T = pd.DataFrame(rows).round(1); T.to_csv(HERE / "ground.csv", index=False, lineterminator="\n"); print("\n".join(check)); print(T.to_string(index=False)); (HERE / "ground.txt").write_text("\n".join(check) + "\n", encoding="utf-8", newline="\n")
