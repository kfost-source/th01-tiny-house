# SPDX-License-Identifier: GPL-3.0-or-later
"""Eight ground panels carried on the parked house instead: wind, shade, sun, weight. CALCULATED from on_house.yaml.
Run: python3 electronics/ground-panels/on_house.py   (writes on_house.md beside it)"""
import csv, math, pathlib
import yaml

HERE = pathlib.Path(__file__).parent
C = yaml.safe_load((HERE / "on_house.yaml").read_text())
G = 9.81


def q(v): return .5 * C["air"] * v * v / 1e3            # kN/m2


def push(kind, tilt):
    c = C["wing_c"][kind]
    return c["flat"] + (c["at30"] - c["flat"]) * min(tilt, 30) / 30


def house_moment(kind, b):
    """kNm for each kN/m2 that tips the house about the legs or wheels on the lee side."""
    B, w = C["body"], C["house_wind"][kind]
    parts = [(B["x"][1] - B["step_x"], B["low_foot"]), (B["step_x"] - B["x"][0], B["deck_foot"])]
    side = sum(l * (B["roof"] - z) * (B["roof"] + z) / 2 for l, z in parts)
    return w["side"] * side + w["lift"] * (B["x"][1] - B["x"][0]) * 2 * B["half"] * b


def wing_moment(o, kind, tilt, b):
    """Largest moment of a push square to the wing, up or down, about the supports on either side, for each kN/m2.
    Wind always takes the direction that is worst for the house: a little too hard on the awnings, right for the wing."""
    if "both" in o: return sum(wing_moment(C["options"][k], kind, tilt and C["options"][k]["tilt"], b) for k in o["both"])     # both at their worst together: hard
    p, r, u = C["panel"], math.radians(tilt), 1 if o["up"] else -1
    F = push(kind, tilt) * o["n"] * p["long"] * p["wide"]
    out, high = C["body"]["half"] + p["long"] / 2 * math.cos(r), o["hinge"] + u * p["long"] / 2 * math.sin(r)
    return F * max(abs(math.cos(r) * (out + foot) + u * math.sin(r) * high) for foot in (b, -b))


def tips(o, kind, tilt, kg, b):
    """Gust in m/s at which the unstrapped house starts to lift its windward legs. o None: nothing out."""
    k = house_moment(kind, b) + (wing_moment(o, kind, tilt, b) if o else 0)
    return math.sqrt(kg * G * b / 1e3 / k / (.5 * C["air"] / 1e3))


def strut(o, v, tilt, kind="severe"):
    """Worst strut in kN, for a strut from the wall below the hinge to a point along the wing."""
    s, p, r = C["strut"], C["panel"], math.radians(tilt) * (1 if o["up"] else -1)
    F = q(v) * push(kind, tilt) * o["n"] * p["long"] * p["wide"]
    M = F * p["long"] / 2 * (1 + (C["outer_half"] - 1) / 2)
    x, z = s["along"] * math.cos(r), s["along"] * math.sin(r)
    arm = abs(x * s["down"]) / math.hypot(x, z + s["down"])
    n = max(2, round(s["count"] * o["n"] / 6))
    return M / arm / n * s["share"] * s["count"]


def slide(o, v, kind="severe"):
    """Worst rail, tray out and flat, kN at the roof edge: pressed down (wind down plus weight) and pulled up (wind up less weight)."""
    p, s = C["panel"], C["rails"]
    wind, own, arm = q(v) * push(kind, 0) * o["n"] * p["long"] * p["wide"], (o["n"] * p["kg"] + o["gear"][1] / 2) * G / 1e3, p["long"] / 2
    far = 1 + (C["outer_half"] - 1) / 2
    at_edge = lambda F, k: s["share"] * (F + F * k * arm / s["held"])                 # direct load plus the couple of the held part
    return at_edge(wind, far) + at_edge(own, 1), max(0, at_edge(wind, far) - at_edge(own, 1))


def shade(o, lat, decl, tilt):
    """Share of the garden window in shadow at solar noon, sun side facing south."""
    w, p, e = C["garden_window"], C["panel"], math.radians(90 - lat + decl)
    if o["side"] > 0: return 0.0
    across = max(0, min(o["x"][1], w["x"][1]) - max(o["x"][0], w["x"][0])) / (w["x"][1] - w["x"][0])
    r = math.radians(tilt)
    edges = [o["hinge"], o["hinge"] - p["long"] * math.sin(r) - p["long"] * math.cos(r) * math.tan(e)]
    return across * max(0, min(max(edges), w["z"][1]) - max(min(edges), w["z"][0])) / (w["z"][1] - w["z"][0])


def sun():
    """Year and December sun by tilt, kWh/m2 a day: a fit through flat, 50 degrees and upright from the climate table."""
    out = {}
    for row in csv.DictReader((HERE.parents[1] / "reports/gate-0/climate_monthly.csv").open()):
        g, t, w = (float(row[k]) for k in ("sun_flat_kwh_m2", "sun_tilt50", "sun_south_wall"))
        # a cos + b sin + D (1 + cos)/2 + ground 0.2 g (1 - cos)/2 ; flat: a + D = g ; upright: b + D/2 + .1 g = w
        c, s = math.cos(math.radians(50)), math.sin(math.radians(50))
        D = (t - g * c - (w - .1 * g) * s - .1 * g * (1 - c)) / ((1 + c) / 2 - c - s / 2)
        out.setdefault(row["site"], {})[int(row["month"])] = (g, g - D, w - D / 2 - .1 * g, D)
    return out


def tilted(m, deg):
    g, a, b, D = m; c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return a * c + b * s + D * (1 + c) / 2 + .1 * g * (1 - c)


def catch(o, months, fit):
    """Sun of the option against eight ground panels at 50 degrees, same months."""
    s = lambda d: sum(tilted(fit[m], d) for m in months)
    if "both" in o: return catch(dict(n=3, tilt=20, fixed=o["fixed"]), months, fit) + catch(dict(n=3, tilt=40, fixed=0), months, fit)
    return (o["n"] * s(o["tilt"]) + o["fixed"] * s(0)) / (8 * s(C["tilt_ground"]))


def weight(o):
    """kg change of the house, change on the hitch, change of mass moment in kg m; low, middle, high. Panels that find no place are counted as left as today."""
    p, f, t = C["panel"], C["roof_fixed"], C["today"]
    left = 8 - o["n"] - o["fixed"]
    share = lambda x: (C["axle_x"] - x) / (C["axle_x"] - C["pin_x"])
    out = []
    for gear in o["gear"]:
        wing, roof = o["n"] * (p["kg"] + f["unit_kg"]) + gear, [(f["kg"] + f["unit_kg"], x) for x in f["x"][:o["fixed"]]]
        gone = t["kg"] * (1 - left / 8)
        kg = wing + sum(k for k, _ in roof) - gone
        hitch = wing * share(sum(o["x"]) / 2) + sum(k * share(x) for k, x in roof) - gone * share(t["x"])
        out.append((kg, hitch, wing * 3.5 + sum(k * 3.45 for k, _ in roof) - gone * t["z"]))
    return out


def report():
    S, L = C["stand_y"], ["# Panels on the house: results", "", "Written by `on_house.py`. All CALCULATED, many inputs ASSUMED.", ""]
    L += ["## Gust that starts to tip the unstrapped house, m/s", "", "| Version | tilt | severe, empty, legs | severe, middle weight, legs | severe, middle weight, wheels | milder, empty, legs | milder, middle weight, legs |", "|---|---|---|---|---|---|---|"]
    cases = [("severe", "lightest", "legs"), ("severe", "middle", "legs"), ("severe", "middle", "wheels"), ("milder", "lightest", "legs"), ("milder", "middle", "legs")]
    rows = [("house alone", None, 0)] + [(o["name"], o, t) for o in C["options"].values() for t in ([0] if o.get("slide") else [1] if "both" in o else sorted({0, o["tilt"]} | ({20, 50, 60, 75, 90} if o["up"] else set())))]
    for n, o, t in rows: L.append(f"| {n} | {'as drawn' if o and 'both' in o else t if o else ''} | " + " | ".join(f"{tips(o, k, t, C['mass_kg'][m], S[b]):.1f}" for k, m, b in cases) + " |")
    C["wing_c"]["severe"]["flat"], keep = 2.0, C["wing_c"]["severe"]["flat"]
    L += ["", f"Tray S6 out, if the wind at the wall top pushes with factor 2.0 instead of {keep}: empty {tips(C['options']['S6'], 'severe', 0, C['mass_kg']['lightest'], S['legs']):.1f}, middle weight {tips(C['options']['S6'], 'severe', 0, C['mass_kg']['middle'], S['legs']):.1f} m/s."]
    C["wing_c"]["severe"]["flat"] = keep
    L += ["", "## Worst strut, kN (severe)", "", "| Version | tilt | 10 m/s | 15 m/s | 22 m/s |", "|---|---|---|---|---|"]
    L += [f"| {o['name']} | {t} | " + " | ".join(f"{strut(o, v, t):.1f}" for v in (10, 15, 22)) + " |" for o in C["options"].values() if "tilt" in o and not o.get("slide") for t in (0, o["tilt"])]
    L += ["", "## Worst slide rail at the roof edge, kN pressed down / pulled up (severe, tray out, 4 rails, 0.6 m held)", "", "| Version | 10 m/s | 15 m/s | 22 m/s |", "|---|---|---|---|"]
    L += [f"| {o['name']} | " + " | ".join("{:.1f} / {:.1f}".format(*slide(o, v)) for v in (10, 15, 22)) + " |" for o in C["options"].values() if o.get("slide")]
    L += ["", "## Garden window in shadow at noon, %", "", "| Version | city | 21 Dec | equinox | 21 June |", "|---|---|---|---|---|"]
    L += [f"| {o['name']} | {c} | " + " | ".join(f"{100 * shade(o, C['latitude'][c], d, o['tilt']):.0f}" for d in (-23.44, 0, 23.44)) + " |" for o in C["options"].values() if "side" in o for c in ("Phoenix", "Denver", "Seattle")]
    fit = sun()
    L += ["", "## Sun caught against eight ground panels at 50 degrees, %", "", "Sun side facing south, no shading counted. Versions with fewer than eight panels leave the rest out.", "", "| Version | panels | " + " | ".join(f"{c} year / Dec" for c in fit) + " |", "|---|---|" + "---|" * len(fit)]
    L += [f"| {o['name']} | {o['n'] + o['fixed']} | " + " | ".join(f"{100 * catch(o, range(1, 13), f):.0f} / {100 * catch(o, [12], f):.0f}" for f in fit.values()) + " |" for o in C["options"].values()]
    flat = [dict(n=8, fixed=0, tilt=0)]
    L += [f"| wing flat, six, and two on the roof | 8 | " + " | ".join(f"{100 * catch(dict(n=6, fixed=2, tilt=0), range(1, 13), f):.0f} / {100 * catch(dict(n=6, fixed=2, tilt=0), [12], f):.0f}" for f in fit.values()) + " |"]
    L += [f"| eight flat on the ground | 8 | " + " | ".join(f"{100 * catch(o, range(1, 13), f):.0f} / {100 * catch(o, [12], f):.0f}" for f in fit.values()) + " |" for o in flat]
    L += ["", "Panels still working when the version is folded or pushed in, of those on the house: " + ", ".join(f"{k} {n}" for k, n in C["working_when_in"].items()) + "."]
    L += ["", "## Weight, low / middle / high", "", "| Version | house, kg | hitch, kg | centre of gravity up, mm |", "|---|---|---|---|"]
    M = C["mass_kg"]["middle"]
    for o in C["options"].values():
        w = weight(o); L.append(f"| {o['name']} | " + " | ".join(" / ".join(f"{x:+.0f}" for x in v) for v in ([a[0] for a in w], [a[1] for a in w], [(a[2] - a[0] * 1.5) / M * 1e3 for a in w])) + " |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "on_house.md").write_text(text); print(text)
