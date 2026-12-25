# SPDX-License-Identifier: GPL-3.0-or-later
"""Sun screens and night covers: weight, heat, wet glass, wind, room in the wall, time to close.
python sim/covers/covers.py          writes results.md
python sim/covers/covers.py --check  fails when results.md is out of date"""
import gzip, sys
from pathlib import Path
import numpy as np, pandas as pd, pvlib, yaml

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
C = yaml.safe_load((HERE / "covers.yaml").read_text(encoding="utf-8")); W, G, S, H = C["windows"], C["glass"], C["screen"], C["house"]
SITES = {"Seattle": (47.61, -122.33), "Minneapolis": (44.98, -93.27), "Denver": (39.74, -104.99), "Atlanta": (33.75, -84.39), "Phoenix": (33.45, -112.07)}
area = lambda w: w["wide"] * w["high"] / 1e6
ALL = sum(map(area, W.values())); PANELS = {k: w for k, w in W.items() if w["inside_panel"]}


def screen_kg(w, i=1):
    """One screen; i: 0 low, 1 likely, 2 high."""
    t = S["tube"]; tube = np.pi * (t["od"] - t["wall"]) * t["wall"] * 2700e-6; c = S["front_cover"]
    run = tube + S["bar_kg_m"] + c["developed"] * c["mm"] * 2700e-6
    return (area(w) * S["fabric"]["share"] * S["fabric"]["kg_m2"] + w["wide"] / 1e3 * run + 2 * w["high"] / 1e3 * S["rail_kg_m"][i] + S["piece_kg"][i]) * (1 + S["unlisted"][i])


def total_kg(i=1): return sum(screen_kg(w, i) for w in W.values()) + sum(S["extras_kg"].values()) * (1 + S["unlisted"][i]) * (0.6, 1.0, 1.5)[i]


def garden_in_two(): return 2 * screen_kg(W["garden"] | {"high": W["garden"]["high"] / 2}) - screen_kg(W["garden"])


def swing(wide, high):
    """Sash hinged at the side, line at the wall's outer edge, everything on it as deep as the wall. How far its far inner corner reaches past its closed place while it is still inside the frame, and the clear way at 90 degrees."""
    length = wide - H["fixed_side"] - H["sash_gap"]; a = np.radians(np.linspace(0, 30, 3001)); side = length * np.cos(a) + H["wall"] * np.sin(a); deep = H["wall"] * np.cos(a) - length * np.sin(a)
    return float(side[deep >= depth()].max() - length), wide - H["fixed_side"] - H["wall"], high - 2 * H["fixed_side"]


def panel_kg(w):
    p = C["panel"]; a, b = (w["wide"] + p["overlap"]) / 1e3, (w["high"] + p["overlap"]) / 1e3
    return a * b * (p["foam_mm"] / 1e3 * p["foam_kg_m3"] + p["face_kg_m2"]) + 2 * (a + b) * p["rim_kg_m"] + p["dots_kg"]


def option_kg(o): return sum(area(w) * o["m2"] + w["wide"] / 1e3 * o["width"] + w["high"] / 1e3 * o["height"] + o["piece"] for w in W.values())


def saved_w_k(m2, r): return m2 * (G["u"] - 1 / (1 / G["u"] + r))


def roll_mm(w, edge): return float(np.sqrt(S["tube"]["od"] ** 2 + 4 * edge * (w["high"] + 70) / np.pi))


def depth(): return H["wall"] - H["frame_deep"]           # frame moved until it is flush with the inside of the wall


def psat(t): return 611.2 * np.exp(17.62 * t / (243.12 + t))
def dew(t, rh): x = np.log(rh * psat(t) / 611.2); return 243.12 * x / (17.62 - x)


def coldest(place, inside=0.0, outside=0.0, out=None):
    """Coldest glass, C. A place that keeps the share f of the difference has 0.13/(1-f) of resistance; the cover adds its own. One-dimensional: rough at corners."""
    r, o = C["room"], C["room"]["out"] if out is None else out; k = G["r_inside"] / (1 - C["shares"][place])
    return r["t"] - (r["t"] - o) * (G["r_inside"] + inside) / (k + inside + outside)


def dry_down_to(place, inside, rh):
    """Coldest outdoor air at which the glass behind an inside cover stays dry."""
    r = C["room"]; k = G["r_inside"] / (1 - C["shares"][place]); return r["t"] - (r["t"] - dew(r["t"], rh)) * (k + inside) / (G["r_inside"] + inside)


def wet_night(q_l_s, t_glass, hours=14):
    """Grams of water a night when q litres a second of room air pass behind the cover and leave at the glass's dew point."""
    r = C["room"]; v = lambda p, t: p / (461.5 * (t + 273.15)) * 1e3; return max(0.0, q_l_s / 1e3 * (v(r["rh"] * psat(r["t"]), r["t"]) - v(psat(t_glass), r["t"])) * hours * 3600)


def wind(w, speed):
    x = S["wind"]; p = 0.5 * 1.225 * speed ** 2 * x["cp"]; span = w["wide"] / 1e3
    pull = p * span / (8 * x["sag_share"])                # N per metre along the rail, shallow arc held at both rails only
    return dict(pa=p, pull_n_m=pull, fabric=S["fabric"]["weft_kn_m"] * 1e3 / pull, screw=x["screw_n"] / (float(np.hypot(pull, p * span / 2)) * x["screw_every"] / 1e3), sag=x["sag_share"] * w["wide"])


def passes(): p = S["pass"]; return p["sheet"] / p["reference_glass"] + p["edges"]


def weather(site):
    d = pd.read_csv(gzip.open(ROOT / "data/weather" / f"{site}.csv.gz"), index_col=0); d.index = pd.DatetimeIndex(pd.to_datetime(d.index, utc=True)); d = d.interpolate(limit_direction="both")
    lat, lon = SITES[site]; sp = pvlib.solarposition.get_solarposition(d.index + pd.Timedelta("30min"), lat, lon); sp.index = d.index
    f = lambda tilt, az: pvlib.irradiance.get_total_irradiance(tilt, az, sp.apparent_zenith, sp.azimuth, d.dni, d.ghi, d.dhi, albedo=0.2, model="isotropic").poa_global.fillna(0).clip(lower=0).values
    d["sun"], d["rear"], d["door"], d["roof"] = f(90, 180), f(90, 90), f(90, 0), f(0, 180); loc = d.index + pd.Timedelta(hours=round(lon / 15)); d["month"], d["hour"], d["day"] = loc.month, loc.hour, loc.date; return d      # sides as in house.py: sun side south, rear east


def climate():
    rows = []; k = G["shgc"] * G["angle_dirt"]; h = C["heat"]
    for s in SITES:
        d = weather(s); gain = sum(area(w) * k * d[w["side"]] for w in W.values()) / 1e3; july = d.month == 7; winter = d.month.isin([11, 12, 1, 2])
        night = (d.roof < h["night_sun"]) & (d.temp_air < h["off_above"]); kh = ((h["hold"] - d.temp_air) * night / 1e3); jan = d.month == 1
        by = gain[july].groupby(d.day[july]).sum()
        rows.append(dict(city=s, july_mean=by.mean(), july_top=by.max(), peak_kw=gain[july].max(), kkh_year=kh.sum() / 3, kkh_jan_day=kh[jan].sum() / d.day[jan].nunique(), winter_sun=gain[winter].sum() / d.day[winter].nunique()))
    return pd.DataFrame(rows).set_index("city")


def text():
    o = ["<!-- made by sim/covers/covers.py, do not edit -->", "# Sun screens and night covers: numbers", "", "CALCULATED from `covers.yaml`; labels of the inputs stand there. Weather: stored files for 2023 to 2025.", ""]; t = lambda *r: o.append("| " + " | ".join(r) + " |")
    lo, mid, hi = map(total_kg, range(3)); pan = sum(map(panel_kg, PANELS.values())); old = sum(C["old_list"].values())
    o += ["## Weight", ""]; t("Window", "Hole, mm", "m²", "Screen, kg", "Inside panel, kg", "Roll, mm, at 0.9 / 1.2 / 1.8 mm a turn"); t(*["---"] * 6)
    for k, w in W.items(): t(k, f"{w['wide']:,} x {w['high']:,}", f"{area(w):.2f}", f"{screen_kg(w):.1f}", f"{panel_kg(w):.1f}" if w["inside_panel"] else "none", " / ".join(f"{roll_mm(w, e):.0f}" for e in S["edge_mm"]))
    t("hinges, skylight surround and tube", "", "", f"{sum(S['extras_kg'].values()) * (1 + S['unlisted'][1]):.1f}", "", "")
    t("**all**", "", f"**{ALL:.2f}**", f"**{mid:.1f}** ({lo:.0f} to {hi:.0f})", f"**{pan:.1f}**", f"room for {depth() - S['clear']}")
    o += ["", f"Chosen: the screens alone, **{mid:.0f} kg** ({lo:.0f} to {hi:.0f}), against {old} kg for screens and shutters in the weight list: **{old - mid:.0f} kg less** ({old - hi:.0f} to {old - lo:.0f}). The four panels are an option for {pan:.1f} kg more. A garden screen in two halves would add {garden_in_two():.1f} kg.", f"Room in the wall: {depth()} mm in front of a window frame that is flush inside. Outside the wall only {(H['travel_width'] - H['body_width']) / 2:.0f} mm a side are left before the travel width is passed.", "", "## Options", ""]
    t("Option", "kg on all glass"); t("---", "---"); t("**chosen screens**", f"{mid:.0f}")
    for g in C["options"].values():
        for k, x in g.items(): t(k, f"{option_kg(x):.0f}")
    t("inside foam panels on all glass", f"{sum(map(panel_kg, W.values())):.1f}"); t("inside foam panels, four windows, kept as an option", f"{pan:.1f}")
    D = climate(); m2p = sum(map(area, PANELS.values())); r = C["added_r"]; chosen = sum(area(w) * (G["u"] - 1 / (1 / G["u"] + r["outside screen, night"][1] + (r["inside foam panels 25 mm"][1] if w["inside_panel"] else 0))) for w in W.values())
    cases = {k: [saved_w_k(ALL, x) for x in v] for k, v in r.items()}; cases["inside foam panels 25 mm, four windows"] = [saved_w_k(m2p, x) for x in r["inside foam panels 25 mm"]]; cases["screens down at night and four panels"] = [None, chosen, None]
    o += ["", "## Warmth kept at night", "", "Heat, not electricity. A January night is averaged over the month; nights only, rooms at 20.5 °C.", ""]; t("Cover", "W/K, low / likely / high", *[f"{s}, kWh a January night" for s in ("Minneapolis", "Denver", "Seattle")], "Minneapolis, kWh a year", "72 h at -20 °C, L of diesel"); t(*["---"] * 7)
    for k, v in cases.items():
        x = v[1]; t(k, " / ".join(f"{q:.1f}" for q in v if q is not None), *[f"{x * D.kkh_jan_day[s]:.2f}" for s in ("Minneapolis", "Denver", "Seattle")], f"{x * D.kkh_year['Minneapolis']:.0f}", f"{x * 40.5 * 42 / 1e3 / C['heat']['diesel_kwh_l']:.2f}")
    o += ["", f"All glass bare loses {ALL * G['u']:.1f} W/K. 72 hours are counted as three nights of 14 hours.", "", "## Sun kept out", "", f"Share of the bare glass's sun that a closed screen lets in: **{passes():.2f}**; the climate study uses 0.15.", ""]
    t("City", "July day, bare, kWh", "with screens at 0.15", "strongest July day, bare", "peak, bare, kW", "November to February, sun a fixed louvre would halve, kWh a day"); t(*["---"] * 6)
    for s, x in D.iterrows(): t(s, f"{x.july_mean:.1f}", f"{x.july_mean * .15:.1f}", f"{x.july_top:.1f}", f"{x.peak_kw:.2f}", f"{x.winter_sun:.1f}")
    dp = dew(C["room"]["t"], C["room"]["rh"]); o += ["", "## Coldest glass", "", f"At -10 °C outside, room 21 °C and 55%: dew point {dp:.1f} °C (SYS-005). One-dimensional estimate from the shell study's bare values.", ""]; q = r["inside foam panels 25 mm"][1]; n = r["outside screen, night"][1]; f = r["outside folding foam panels"][1]
    t("Place", "bare", "screen down outside", "inside panel", "inside panel and screen", "inside blind", "outside foam panel"); t(*["---"] * 7); m = lambda v: f"{v:.1f}{'' if v > dp else ' wet'}"
    for p in C["shares"]: t(p, m(coldest(p)), m(coldest(p, 0, n)), m(coldest(p, q)), m(coldest(p, q, n)), m(coldest(p, r["inside cellular blinds"][1])), m(coldest(p, 0, f)))
    g = coldest("window edge", q, n); a, b = (wet_night(x, g) for x in C["panel"]["leak_l_s"]); o += ["", f"Water behind one inside panel in a 14-hour night: {a:.0f} g if it seals well, {b:.0f} g if it leaks.", f"Behind an inside panel the window edge stays dry down to {dry_down_to('window edge', q, .55):.0f} °C outside at 55% in the room, and to {dry_down_to('window edge', q, .40):.0f} °C at 40%.", "", "## Wind with a screen down", ""]
    t("Window", "Gust, m/s", "Pressure, Pa", "Pull at each rail, N/m", "Fabric, times stronger", "Screws, times stronger", "Bulge, mm"); t(*["---"] * 7)
    for k in ("garden", "skylight", "rear", "bed, sun"):
        for v in (10, 22, 45): z = wind(W[k], v); t(k, str(v), f"{z['pa']:.0f}", f"{z['pull_n_m']:.0f}", f"{z['fabric']:.0f}", f"{z['screw']:.1f}", f"{z['sag']:.0f}")
    x = S["time_s"]; b = W["bed, sun"]; add = screen_kg(b); gl = (b['wide'] - 140) * (b['high'] - 140) / 1e6 * G['kg_m2']; o += ["", "## Closing and escape", "", f"Seven screens at {x['walk']} + {x['wind_down']} s each: {len(W) * sum(x.values()) / 60:.1f} minutes (limit 5, SAF-21).", f"A bed window's sash carries {add:.1f} kg of screen and about {gl:.0f} kg of glass. Hinged at the top without gas springs it would need up to {(add + gl) * 9.81 / 2:.0f} N of the 89 N allowed, before frame, seals and ice. So: hinged at the side.", ""]
    t("Way out, hinged at the side", "Room the far edge needs while it swings, mm", "Clear way at 90°, mm"); t(*["---"] * 3)
    for k, w in W.items():
        if w["escape"]: z = swing(w["wide"], w["high"]); t(k, f"{z[0]:.0f}", f"{z[1]:,} x {z[2]:,}")
    o += [""]
    return "\n".join(o)


if __name__ == "__main__":
    f = HERE / "results.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.read_text(encoding="utf-8") == s else "results.md is out of date: run python sim/covers/covers.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
