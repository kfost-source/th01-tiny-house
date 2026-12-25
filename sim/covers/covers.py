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


def rail():
    """Our own side rail: weight per metre, height, and the groove. Both skins of tape are inside the groove."""
    r = C["rail"]; c, p, t, sc = r["cover"], r["spacer"], r["tape"], r["screws"]
    kg = ((c["wide"] * c["thick"] + c["lip"] * c["thick"] + p["wide"] * p["high"]) * 2700 + t["mm"] * t["wide"] * 950) * 1e-6 + sc["kg_each"] * 1000 / sc["every"]
    return dict(kg_m=kg, high=c["thick"] + p["high"], groove=p["high"] - 2 * t["mm"], slot=p["high"] - c["lip"] - t["mm"])


def framed_kg(w, i=1):
    """A bought screen in its frame: fabric, frame all round, a cross bar when tall, corners and screws."""
    f = C["framed"]; x = f["frame"]; a, b = (w["wide"] - 2 * f["border"]) / 1e3, (w["high"] - 2 * f["border"]) / 1e3; bar = (2 * (x["wide"] + x["deep"]) + x["channel"]) * x["wall"] * 2700e-6 + x["spline_kg_m"]
    return (a * b * f["fabric"]["kg_m2"] + (2 * (a + b) + a * (w["high"] > f["bar_above"])) * bar + f["piece_kg"][i]) * (1 + S["unlisted"][i])


def screen_kg(w, i=1): return roller_kg(w, i) if w["kind"] == "roller" else framed_kg(w, i)


def roller_kg(w, i=1):
    """One of our own rollers; i: 0 low, 1 likely, 2 high."""
    t = S["tube"]; tube = np.pi * (t["od"] - t["wall"]) * t["wall"] * 2700e-6; c = S["front_cover"]
    run = tube + S["bar_kg_m"] + c["developed"] * c["mm"] * 2700e-6
    return (area(w) * S["fabric"]["share"] * S["fabric"]["kg_m2"] + w["wide"] / 1e3 * run + 2 * w["high"] / 1e3 * rail()["kg_m"] * S["rail_share"][i] + S["piece_kg"][i]) * (1 + S["unlisted"][i])


def extra_kg(name, i=1): return sum(S[name].values()) * (1 + S["unlisted"][i]) * (0.6, 1.0, 1.5)[i]
def total_kg(i=1): return sum(screen_kg(w, i) for w in W.values()) + extra_kg("extras_kg", i)
def all_framed_kg(i=1): return sum(framed_kg(w, i) for w in W.values())


def garden_in_two(): return 2 * roller_kg(W["garden"] | {"high": W["garden"]["high"] / 2}) - roller_kg(W["garden"])


def panel_kg(w):
    p = C["panel"]; a, b = (w["wide"] + p["overlap"]) / 1e3, (w["high"] + p["overlap"]) / 1e3
    return a * b * (p["foam_mm"] / 1e3 * p["foam_kg_m3"] + p["face_kg_m2"]) + 2 * (a + b) * p["rim_kg_m"] + p["dots_kg"]


def option_kg(o): return sum(area(w) * o["m2"] + w["wide"] / 1e3 * o["width"] + w["high"] / 1e3 * o["height"] + o["piece"] for w in W.values())


def saved_w_k(m2, r): return m2 * (G["u"] - 1 / (1 / G["u"] + r))


def roll_mm(w, edge): return float(np.sqrt(S["tube"]["od"] ** 2 + 4 * edge * (w["high"] + 70) / np.pi))


def depth(): return H["wall"] - H["frame_deep"]           # frame moved until it is flush with the inside of the wall
def roll_room(): return depth() + H["head_notch"] - S["clear"]      # the head of frame or sash is notched outside
def edge_limit(w): return np.pi * (roll_room() ** 2 - S["tube"]["od"] ** 2) / 4 / (w["high"] + 70)      # thickest edge, mm a turn, that still fits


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


def wind(w, speed, stiff=1):
    """Fabric held at both rails: it bulges until its curve carries the wind. The bulge comes from the play in the rails and from stretch: s2 = 3/8 w (play + w T / EA), T = p w2 / 8 s."""
    x = S["wind"]; p = 0.5 * 1.225 * speed ** 2 * x["cp"]; span = w["wide"] / 1e3; ea = x["ea_kn_m"][stiff] * 1e3; lo, hi = 1e-4, 1.0
    for _ in range(60): s = (lo + hi) / 2; pull = p * span ** 2 / (8 * s); lo, hi = (s, hi) if s * s < 3 / 8 * span * (x["play"] / 1e3 + span * pull / ea) else (lo, s)
    return dict(pa=p, pull_n_m=pull, sag=s * 1e3, fabric=S["fabric"]["weft_kn_m"] * 1e3 / pull) | hold(pull, p * span / 2)


def hold(pull, out):
    """The rail under a pull along the glass and a pull off the glass, both N/m. Screws: shear, and tension from the lever of the lip about the spacer's outer edge. Cover and lip: bending of a 2 mm strip."""
    r = C["rail"]; c, p, sc = r["cover"], r["spacer"], r["screws"]; e = p["high"] - c["lip"] / 2; a = c["wide"] - p["wide"]; half = sc["spacer_edge"]; q, o = pull / 1e3, out / 1e3
    tension = (q * e + o * (a + 2 * half)) / half; force = float(np.hypot(q, tension)) * sc["every"]; bend = 6 * (q * e + o * a) / c["thick"] ** 2
    return dict(screw_n=force, screw=S["wind"]["screw_n"] / force, cover_mpa=bend, cover=r["limit_mpa"] / bend)


def passes(kind="roller"):
    """Share of the bare glass's sun that gets in. Framed: worst case, with the maker's single clear pane behind it; behind our glass less of the fabric's own heat gets in."""
    f = C["framed"]["fabric"]; p = S["pass"]; return p["sheet"] / p["reference_glass"] + p["edges"] if kind == "roller" else f["shgc"] / f["clear_glass"]


def reel(w):
    """Flat tape wound on itself: full size in mm, turns, force at the crank, seconds."""
    r = C["reel"]; run = w["high"] - 2 * H["frame_side"] + 40; d = float(np.sqrt(r["core"] ** 2 + 4 * r["tape_mm"] * run / np.pi)); n = (d - r["core"]) / 2 / r["tape_mm"]; return d, n, r["pull_n"] * d / 2 / r["crank_arm"], n / r["turns_s"]


def weather(site):
    d = pd.read_csv(gzip.open(ROOT / "data/weather" / f"{site}.csv.gz"), index_col=0); d.index = pd.DatetimeIndex(pd.to_datetime(d.index, utc=True)); d = d.interpolate(limit_direction="both")
    lat, lon = SITES[site]; sp = pvlib.solarposition.get_solarposition(d.index + pd.Timedelta("30min"), lat, lon); sp.index = d.index
    f = lambda tilt, az: pvlib.irradiance.get_total_irradiance(tilt, az, sp.apparent_zenith, sp.azimuth, d.dni, d.ghi, d.dhi, albedo=0.2, model="isotropic").poa_global.fillna(0).clip(lower=0).values
    d["sun"], d["rear"], d["door"], d["roof"] = f(90, 180), f(90, 90), f(90, 0), f(0, 180); loc = d.index + pd.Timedelta(hours=round(lon / 15)); d["month"], d["hour"], d["day"] = loc.month, loc.hour, loc.date; return d      # sides as in house.py: sun side south, rear east


def climate():
    rows = []; k = G["shgc"] * G["angle_dirt"]; h = C["heat"]
    for s in SITES:
        d = weather(s); gain = sum(area(w) * k * d[w["side"]] for w in W.values()) / 1e3; shut = sum(area(w) * k * d[w["side"]] * passes(w["kind"]) for w in W.values()) / 1e3; july = d.month == 7; winter = d.month.isin([11, 12, 1, 2])
        night = (d.roof < h["night_sun"]) & (d.temp_air < h["off_above"]); kh = ((h["hold"] - d.temp_air) * night / 1e3); jan = d.month == 1
        by = gain[july].groupby(d.day[july]).sum(); sh = shut[july].groupby(d.day[july]).sum()
        rows.append(dict(city=s, july_mean=by.mean(), july_top=by.max(), shut_mean=sh.mean(), peak_kw=gain[july].max(), kkh_year=kh.sum() / 3, kkh_jan_day=kh[jan].sum() / d.day[jan].nunique(), winter_sun=gain[winter].sum() / d.day[winter].nunique()))
    return pd.DataFrame(rows).set_index("city")


def text():
    o = ["<!-- made by sim/covers/covers.py, do not edit -->", "# Sun screens and night covers: numbers", "", "CALCULATED from `covers.yaml`; labels of the inputs stand there. Weather: stored files for 2023 to 2025.", ""]; t = lambda *r: o.append("| " + " | ".join(r) + " |")
    lo, mid, hi = map(total_kg, range(3)); pan = sum(map(panel_kg, PANELS.values())); old = sum(C["old_list"].values())
    o += ["## Weight", ""]; t("Window", "Hole, mm", "m²", "Kind", "Screen, kg", "Inside panel, kg", "Roll, mm, at " + " / ".join(map(str, S["edge_mm"])) + " mm a turn"); t(*["---"] * 7)
    for k, w in W.items(): t(k, f"{w['wide']:,} x {w['high']:,}", f"{area(w):.2f}", w["kind"], f"{screen_kg(w):.1f}", f"{panel_kg(w):.1f}" if w["inside_panel"] else "none", " / ".join(f"{roll_mm(w, e):.0f}" for e in S["edge_mm"]) if w["kind"] == "roller" else "")
    t("skylight surround and rod", "", "", "", f"{extra_kg('extras_kg'):.1f}", "", "")
    t("**all**", "", f"**{ALL:.2f}**", "", f"**{mid:.1f}** ({lo:.0f} to {hi:.0f})", f"**{pan:.1f}**", f"room for {roll_room()}")
    o += ["", f"Chosen: two rollers and five framed screens, **{mid:.0f} kg** ({lo:.0f} to {hi:.0f}), against {old} kg for screens and shutters in the weight list: **{old - mid:.0f} kg less** ({old - hi:.0f} to {old - lo:.0f}). The four panels are an option for {pan:.1f} kg more. A garden screen in two halves would add {garden_in_two():.1f} kg.", "", f"Not in it: hinges, push bars and gas springs of three escape windows, {extra_kg('ways_out_kg'):.1f} kg ({extra_kg('ways_out_kg', 0):.0f} to {extra_kg('ways_out_kg', 2):.0f}); they belong to the windows. Together {mid + extra_kg('ways_out_kg'):.0f} kg ({lo + extra_kg('ways_out_kg', 0):.0f} to {hi + extra_kg('ways_out_kg', 2):.0f}).", "", f"If all seven were bought framed screens: {all_framed_kg():.0f} kg ({all_framed_kg(0):.0f} to {all_framed_kg(2):.0f}); garden and skylight would then stay dark all through the hot season.", "", f"Thickest edge that still fits, mm a turn: " + ", ".join(f"{k} {edge_limit(w):.1f}" for k, w in W.items() if w["kind"] == "roller") + ".", f"Room in the wall: {depth()} mm in front of a window frame that is flush inside, {depth() + H['head_notch']} at the head, where the frame is notched by {H['head_notch']}. Outside the wall only {(H['travel_width'] - H['body_width']) / 2:.0f} mm a side are left before the travel width is passed.", "", "## Options", ""]
    t("Option", "kg on all glass"); t("---", "---"); t("**chosen screens**", f"{mid:.0f}")
    for g in C["options"].values():
        for k, x in g.items(): t(k, f"{option_kg(x):.0f}")
    t("inside foam panels on all glass", f"{sum(map(panel_kg, W.values())):.1f}"); t("inside foam panels, windows without damp air, kept as an option", f"{pan:.1f}")
    D = climate(); m2p = sum(map(area, PANELS.values())); r = C["added_r"]; chosen = sum(area(w) * (G["u"] - 1 / (1 / G["u"] + r["outside screen, night"][1] + (r["inside foam panels 25 mm"][1] if w["inside_panel"] else 0))) for w in W.values())
    cases = {k: [saved_w_k(ALL, x) for x in v] for k, v in r.items()}; cases["inside foam panels 25 mm, windows without damp air"] = [saved_w_k(m2p, x) for x in r["inside foam panels 25 mm"]]; cases["screens down at night and four panels"] = [None, chosen, None]
    o += ["", "## Warmth kept at night", "", "Heat, not electricity. A January night is averaged over the month; nights only, rooms at 20.5 °C.", ""]; t("Cover", "W/K, low / likely / high", *[f"{s}, kWh a January night" for s in ("Minneapolis", "Denver", "Seattle")], "Minneapolis, kWh a year", "72 h at -20 °C, L of diesel"); t(*["---"] * 7)
    for k, v in cases.items():
        x = v[1]; t(k, " / ".join(f"{q:.1f}" for q in v if q is not None), *[f"{x * D.kkh_jan_day[s]:.2f}" for s in ("Minneapolis", "Denver", "Seattle")], f"{x * D.kkh_year['Minneapolis']:.0f}", f"{x * 40.5 * 42 / 1e3 / C['heat']['diesel_kwh_l']:.2f}")
    o += ["", f"All glass bare loses {ALL * G['u']:.1f} W/K. 72 hours are counted as three nights of 14 hours.", ""]
    sh = passes("framed"); o += ["", "## Sun kept out", "", f"Share of the bare glass's sun that gets in: roller **{passes():.2f}**, framed screen at most **{sh:.2f}**. The climate study uses 0.15 for all.", ""]
    t("City", "July day, bare, kWh", "with screens at 0.15", "with these screens", "strongest July day, bare", "peak, bare, kW", "November to February, sun a fixed louvre would halve, kWh a day"); t(*["---"] * 7)
    for s, x in D.iterrows(): t(s, f"{x.july_mean:.1f}", f"{x.july_mean * .15:.1f}", f"{x.shut_mean:.1f}", f"{x.july_top:.1f}", f"{x.peak_kw:.2f}", f"{x.winter_sun:.1f}")
    dp = dew(C["room"]["t"], C["room"]["rh"]); o += ["", "## Coldest glass", "", f"At -10 °C outside, room 21 °C and 55%: dew point {dp:.1f} °C (SYS-005). One-dimensional estimate from the shell study's bare values.", ""]; q = r["inside foam panels 25 mm"][1]; n = r["outside screen, night"][1]; f = r["outside folding foam panels"][1]
    t("Place", "bare", "screen down outside", "inside panel", "inside panel and screen", "inside blind", "outside foam panel"); t(*["---"] * 7); m = lambda v: f"{v:.1f}{'' if v > dp else ' wet'}"
    for p in C["shares"]: t(p, m(coldest(p)), m(coldest(p, 0, n)), m(coldest(p, q)), m(coldest(p, q, n)), m(coldest(p, r["inside cellular blinds"][1])), m(coldest(p, 0, f)))
    g = coldest("window edge", q, n); a, b = (wet_night(x, g) for x in C["panel"]["leak_l_s"]); o += ["", f"Water behind one inside panel in a 14-hour night: {a:.0f} g if it seals well, {b:.0f} g if it leaks.", f"Behind an inside panel the window edge stays dry down to {dry_down_to('window edge', q, .55):.0f} °C outside at 55% in the room, and to {dry_down_to('window edge', q, .40):.0f} °C at 40%.", "", "## Wind with a screen down", ""]
    t("Window", "Gust, m/s", "Pressure, Pa", "Pull at each rail, N/m, fabric soft / likely / stiff", "Fabric, times stronger", "Screws, times stronger, soft / likely / stiff", "Cover strip, MPa", "Bulge, mm"); t(*["---"] * 8)
    for k in ("garden", "skylight"):
        for v in (10, 17, 22, 26, 45): x, z, y = (wind(W[k], v, i) for i in (2, 1, 0)); t(k, str(v), f"{z['pa']:.0f}", f"{x['pull_n_m']:.0f} / {z['pull_n_m']:.0f} / {y['pull_n_m']:.0f}", f"{z['fabric']:.0f}", f"{x['screw']:.1f} / {z['screw']:.1f} / {y['screw']:.1f}", f"{z['cover_mpa']:.0f}", f"{z['sag']:.0f}")
    x = S["time_s"]; n = [w for w in W.values() if w["kind"] == "roller"]; o += ["", "## Closing", "", f"Two rollers at {x['walk']} + {x['wind_down']} s each: {len(n) * sum(x.values()) / 60:.1f} minutes (limit 5, SAF-21). The framed ones are up all through the hot season.", ""]
    t("Roller", "Full reel, mm", "Turns", "Force at the crank, N", "Seconds"); t(*["---"] * 5)
    for k, w in W.items():
        if w["kind"] == "roller": d, m, f, z = reel(w); t(k, f"{d:.0f}", f"{m:.0f}", f"{f:.0f}", f"{z:.0f}")
    o += [""]
    return "\n".join(o)


if __name__ == "__main__":
    f = HERE / "results.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.read_text(encoding="utf-8") == s else "results.md is out of date: run python sim/covers/covers.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
