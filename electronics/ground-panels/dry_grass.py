# SPDX-License-Identifier: GPL-3.0-or-later
"""How much sun three rules for damp grass leave the ground panels, hour by hour, from data/weather (2023 to 2025). CALCULATED.
The files hold no rain, no snow and no wind. Run: python3 electronics/ground-panels/dry_grass.py   (writes dry_grass.md beside it)"""
import csv, datetime as dt, gzip, math, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
PLACE = {"Denver": (39.74, -104.99), "Minneapolis": (44.98, -93.27), "Seattle": (47.61, -122.33), "Phoenix": (33.45, -112.07), "Atlanta": (33.75, -84.39)}
WET_RH, DRY_RH, NEED, FROST, SETUP_H = 85, 80, 500, 2, 1      # ASSUMED: air this damp wets grass; sun counts only under DRY_RH; Wh/m2 on flat ground to dry it; no use under 2 C; an hour lost to setting out


def load(city):
    rows = list(csv.DictReader(gzip.open(HERE.parents[1] / f"data/weather/{city}.csv.gz", "rt"))); lat, lon = PLACE[city]; L = math.radians(lat)
    t = [dt.datetime.fromisoformat(r[""]) for r in rows]; col = lambda k: np.array([float(r[k]) for r in rows])
    n = np.array([x.timetuple().tm_yday for x in t]); B = 2 * np.pi * (n - 81) / 364
    sun = np.array([x.hour for x in t]) + .5 + lon / 15 + (9.87 * np.sin(2 * B) - 7.53 * np.cos(B) - 1.5 * np.sin(B)) / 60
    d, w = np.radians(23.45) * np.sin(2 * np.pi * (284 + n) / 365), np.radians(15 * (sun - 12)); day = np.floor((np.arange(len(t)) + lon / 15) / 24).astype(int)
    return dict(g=col("ghi"), beam=col("dni"), sky=col("dhi"), T=col("temp_air"), rh=col("relative_humidity"), month=np.array([x.month for x in t]), day=day - day.min(), hour=sun % 24,
                up=math.sin(L) * np.sin(d) + math.cos(L) * np.cos(d) * np.cos(w), south=math.sin(L) * np.cos(d) * np.cos(w) - math.cos(L) * np.sin(d))


def on(W, tilt):
    b = math.radians(tilt)
    return W["beam"] * np.clip(W["up"] * math.cos(b) + W["south"] * math.sin(b), 0, None) * (W["up"] > 0) + W["sky"] * (1 + math.cos(b)) / 2 + .1 * W["g"] * (1 - math.cos(b))


def whole_day(W):
    """The electrical study's reading: a day is lost if the air reaches 85% between midnight and 11."""
    top = np.zeros(W["day"].max() + 1); m = W["hour"] < 11; np.maximum.at(top, W["day"][m], W["rh"][m])
    return top[W["day"]] < 85


def hourly(W, wet=WET_RH, need=NEED, rain=False):
    """True while the written rule allows use. Each morning starts wet: the sun must bring need Wh/m2 while the air is under DRY_RH, then an hour to set out;
    packed for the day when the air passes DRY_RH, under 2 C, or an hour before sunset. rain: two hours running at 90% or more, day or night, count as rain
    in cloud (daylight) or, at 97%, at night, and close the next 24 hours; real rain is not in the files."""
    ok, got, shut, over, today = np.zeros(len(W["g"]), bool), 0., 0, False, -1; rh, g = W["rh"], W["g"]
    ahead = np.append(g[1:], 0) > 0
    for i in range(len(ok)):
        if W["day"][i] != today: today, got, over, out = W["day"][i], 0., False, 0
        if rain and i and min(rh[i], rh[i - 1]) >= (90 if min(g[i], g[i - 1]) > 20 else 97): shut = i + 24
        fit = rh[i] < DRY_RH and W["T"][i] >= FROST and i >= shut and g[i] > 0
        if out and not (fit and ahead[i]): over = True
        if over: continue
        if rh[i] >= wet: got = 0.
        if fit:
            if got >= need: out += 1; ok[i] = out > SETUP_H
            got += g[i]
    return ok


def report():
    L = ["# Damp grass and the sun it costs", "", "Written by `dry_grass.py`. CALCULATED from three years of weather-model hours without rain, snow or wind. South-facing, no losses.", "",
         "Share of the year's sun on ground panels at 50 degrees that each rule leaves, %. Range: 250 or 900 Wh/m2 to dry it.", "",
         "| City | sun at 50 degrees, kWh/m2 a year | flat, kWh/m2 a year | flat against 50, year / Dec, % | whole-day rule | hour rule (range) | hour rule with a guess at rain | the same, December | the same, November to February | days a year with use |", "|---|---|---|---|---|---|---|---|---|---|"]
    for c in PLACE:
        W = load(c); p, f = on(W, 50), on(W, 0); y = len(p) / 8766; k = lambda ok: 100 * p[ok].sum() / p.sum(); dec = W["month"] == 12; cold = np.isin(W["month"], [11, 12, 1, 2])
        h, r = hourly(W), hourly(W, rain=True)
        L.append(f"| {c} | {p.sum() / y / 1e3:.0f} | {f.sum() / y / 1e3:.0f} | {100 * f.sum() / p.sum():.0f} / {100 * f[dec].sum() / p[dec].sum():.0f} | {k(whole_day(W)):.0f} | {k(h):.0f} ({k(hourly(W, need=900)):.0f} to {k(hourly(W, need=250)):.0f}) | {k(r):.0f} | {100 * p[r & dec].sum() / p[dec].sum():.0f} | {100 * p[r & cold].sum() / p[cold].sum():.0f} | {len(set(W['day'][r])) / y:.0f} |")
    for name, tilt in (("Flat (tray and roof), kWh/m2 a day, nothing taken off", 0), ("Tilted 50 degrees on the ground, kWh/m2 a day, nothing taken off", 50)):
        L += ["", f"## {name}", "", "| City | " + " | ".join("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()) + " |", "|---|" + "---|" * 12]
        for c in PLACE:
            W = load(c); p = on(W, tilt); L.append(f"| {c} | " + " | ".join(f"{p[W['month'] == m].sum() / (W['month'] == m).sum() * 24 / 1e3:.1f}" for m in range(1, 13)) + " |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "dry_grass.md").write_text(text); print(text)
