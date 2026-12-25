# SPDX-License-Identifier: GPL-3.0-or-later
"""Outside power a year with panels on the sun wall, turned, shaded, at real losses. SIMULATED with the electrical study's hourly run (no garden, all savings).
Needs electronics/power/roof_only.py and no_garden.py of gate2/roof-only-power (f4a1bc2) and the unpacked weather.
Run: python3 electronics/ground-panels/wall_year.py   (writes wall_year.csv beside it)"""
import csv, math, pathlib, sys
import numpy as np, pandas as pd, pvlib

HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "power"))
import roof_only as R, size as Z, no_garden as N      # noqa: E402

H = Z.house()[0]; S = list(H.SITES); BASE = N.loads("saving")[1]; EFF = Z.P["power"]["solar_efficiency"]["value"]
LOOKS = {"south, electrical's way": ([0], False, 0), "south": ([0], True, 0), "turned 45": ([-45, 45], True, 0), "turned 90": ([-90, 90], True, 0), "turned 180": ([180], True, 0),
         "south, trees to 20 degrees": ([0], True, 20), "turned 45, trees to 20 degrees": ([-45, 45], True, 20)}


def wall(s, kw, turn=0, real=False, trees=0):
    """kW each hour before the 78%. real: flat angles (ASHRAE, 0.05), sky light 5% less, heat with 15 W/m2K from the front only. trees: no direct sun under this height, some sky lost. ASSUMED."""
    d = R.wx(s); lat, lon = H.SITES[s]; sp = pvlib.solarposition.get_solarposition(d.index + pd.Timedelta("30min"), lat, lon); z, a = sp.apparent_zenith.values, sp.azimuth.values
    t = pvlib.irradiance.get_total_irradiance(90, 180 + turn, z, a, d.dni.values, d.ghi.values, d.dhi.values, albedo=.2, model="isotropic"); b, sky = (np.nan_to_num(np.asarray(t[k])) for k in ("poa_direct", "poa_diffuse"))
    if trees: b = b * (90 - z > trees); sky = sky * (1 - .5 * math.sin(math.radians(trees)))
    if real: b = b * np.nan_to_num(pvlib.iam.ashrae(pvlib.irradiance.aoi(90, 180 + turn, z, a), .05)).clip(0, 1); sky = sky * .95
    g = np.clip(b + sky, 0, None)
    if real: g = g * (1 - .0038 * (d.temp_air.values + .75 * g / 15 - 25)).clip(0, 1.1)
    return kw * g / 1000


def outside(kw, turn=0, real=False, trees=0, half=None):
    """kWh a year from outside, five cities. half: all of the wall on that battery half, else shared evenly."""
    if half is None: c = Z.energy(6, 0, own=BASE, roof_size=R.ROOF, swing=True, more_sun=(lambda s: wall(s, kw, turn, real, trees)) if kw else None)
    else:
        own = {s: tuple(BASE[s][i] - (EFF * wall(s, kw, turn, real, trees) * .98 ** 2 if h == half else 0) for i, h in enumerate("AB")) for s in S}; c = Z.energy(6, 0, own=own, roof_size=R.ROOF, swing=True)
    return np.array([c[s]["outside_kwh_year"] for s in S])


if __name__ == "__main__":
    rows = [["none", 0, "", *(round(x) for x in outside(0))]]
    for kw in (.4, 1.0, 1.5):
        for n, (turns, real, trees) in LOOKS.items(): rows.append([n, kw, "shared", *(round(x) for x in np.mean([outside(kw, t, real, trees) for t in turns], axis=0))])
    rows.append(["south, behind a clear sheet that takes 10%", .4, "shared", *(round(x) for x in outside(.36, 0, True))])
    for h in "AB": rows.append(["south", .4, "all on " + h, *(round(x) for x in outside(.4, 0, True, 0, h))])
    for n, (turns, real, trees) in LOOKS.items():
        for m in ("year", "December"):
            r = []
            for s in S: mo = R.wx(s).month.values; g = np.mean([wall(s, .4, t, real, trees) for t in turns], axis=0); r.append(round(24 * EFF * (g if m == "year" else g[mo == 12]).mean(), 2))
            rows.append([n, .4, f"wall brings, kWh a day, {m}", *r])
    with open(HERE / "wall_year.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(["wall faces", "kW", "battery half", *S]); w.writerows(rows)
    print((HERE / "wall_year.csv").read_text())
