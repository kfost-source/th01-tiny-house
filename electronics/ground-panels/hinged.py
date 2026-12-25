# SPDX-License-Identifier: GPL-3.0-or-later
"""Solar leaves hinged at the roof edge: sun, weight, wind, width. CALCULATED from hinged.yaml, on_house.yaml and tray.yaml.
Run: python3 electronics/ground-panels/hinged.py   (writes hinged.md beside it; weather files as in tray.py)"""
import math, pathlib
import numpy as np
import yaml
import dry_grass as D
import on_house as H
import tray as T

HERE = pathlib.Path(__file__).parent
I = yaml.safe_load((HERE / "hinged.yaml").read_text()); P, G = H.C["panel"], H.G
AREA = P["long"] * P["wide"]; OUT = P["wide"]
PRESS = H.C["wing_c"]["severe"]["flat"]


def panels(v): return len(v["leaves"]) + len(v["double"])


def working_in(v): return 6 if v.get("swing") else 6 - len(v["leaves"])             # a folded leaf lies face down on its fixed panel; a swing-over panel lies face up on it


def width():
    """Body with a leaf folded against one wall, mm: low, high."""
    s = I["stack_mm"]; return [I["width_mm"]["body"] + s["panel"] + s["board"][k] + s["hinge_and_gap"][k] for k in (0, 1)]


def gear(unsure=1.0): return sum(x for k, x in I["leaf_kg"].items() if k != "shutdown") * unsure + I["leaf_kg"]["shutdown"]


def weigh(v, unsure=1.0):
    """kg added to six fixed panels and no loose ones; change of the hitch load."""
    share = lambda x: (H.C["axle_x"] - x) / (H.C["axle_x"] - H.C["pin_x"]); kg = hitch = 0
    for k in v["leaves"]:
        if v.get("swing"): u = {I["unsure"][0]: I["swing_unsure"][0], I["unsure"][1]: I["swing_unsure"][1]}.get(unsure, 1)
        m = P["kg"] + (sum(I["swing_kg"].values()) * u + I["leaf_kg"]["shutdown"] if v.get("swing") else gear(unsure))
        if k in v["double"]: m = 2 * (P["kg"] + gear(unsure) * I["second_leaf_gear"])
        kg += m; hitch += m * share(I["places"][k]["x"])
    return kg, hitch


def tips(v, kg, push=None, b=.75):
    """Gust at which the unstrapped house starts to tip over one long side, all leaves out and flat, each at its worst."""
    k = H.house_moment("severe", b); c = push or PRESS
    for p in v["leaves"]:
        n = 2 if p in v["double"] else 1; side = I["places"][p]["side"]
        k += c * n * AREA * ((H.C["body"]["half"] + n * OUT / 2 if side != "rear" else 0) + b)
    return math.sqrt(kg * G * b / 1e3 / k / (.5 * H.C["air"] / 1e3))


def tips_turning(v, kg, b=.75):
    """The same while one leaf stands upright at the roof edge and the others are out."""
    k = H.house_moment("severe", b); done = False
    for p in v["leaves"]:
        side = I["places"][p]["side"]; n = 2 if p in v["double"] else 1
        if side != "rear" and not done and not v.get("swing"): k += I["upright"] * n * AREA * (H.C["body"]["roof"] + n * OUT / 2); done = True
        else: k += PRESS * n * AREA * ((H.C["body"]["half"] + n * OUT / 2 if side != "rear" else 0) + b)
    return math.sqrt(kg * G * b / 1e3 / k / (.5 * H.C["air"] / 1e3))


def swing(v):
    """Swing-over panel: arm length m, height over its feet when at rest and at the top, and the worst arm at rest at gust v, kN (one end takes 0.625)."""
    a = math.radians(I["swing"]["low_deg"]); r = OUT / 2 / math.cos(a); far = 1 + (H.C["outer_half"] - 1) / 2
    M = (H.q(v) * PRESS * AREA * far + (P["kg"] + 14) * G / 1e3) * OUT / 2 * I["arm"]["share"]
    return r, r * math.sin(a), r, M / (I["swing"]["foot"] * math.sin(a))


def hold(v, n=1, push=PRESS):
    """Worst arm on the wall top, kN, down-wind and up-wind; and torque on the drive with the leaf upright, kNm. n leaves in a row."""
    a, far = I["arm"], 1 + (H.C["outer_half"] - 1) / 2; r = n * OUT / 2
    wind, own = H.q(v) * push * n * AREA * far * r, n * (P["kg"] + 3) * G / 1e3 * r
    return (wind + own) * a["share"] / a["down"], max(0, wind - own) * a["share"] / a["down"], H.q(v) * I["upright"] * n * AREA * r


def sun(v, W, slope, away="home", gust=None, turn=0, **hard):
    """kWh a year: 430 W panels at label_share. Leaves out unless the wind or the days away keep them in. turn: degrees the sun wall looks away from south."""
    N, k = D.load(W["city"]), I["label_share"] * P["w"] / 1e6; out = 0; years = len(N["g"]) / 8766
    lost = [W["sun"][T.kept_in(W, away, gust, **hard) & (W["month"] == m)].sum() / W["sun"][W["month"] == m].sum() for m in range(1, 13)]
    flat = N["g"]; hang = plane(N, slope, turn); total = np.zeros(12)
    down = 0 if v.get("swing") else sum(I["places"][p]["side"] == "sun" for p in v["leaves"]); level = panels(v) - down
    for m in range(12):
        i = N["month"] == m + 1; f, h = flat[i].sum() * k / years, hang[i].sum() * k / years
        c = len(v["leaves"]) / 4 * f if v.get("swing") else 0; s = I["swing_shade"]
        total[m] = -c * ((s["december_out"] if m == 11 else s["year_out"]) * (1 - lost[m]) + s["in"] * lost[m]) + ((6 + level) * f + down * h) * (1 - lost[m]) + working_in(v) * f * lost[m]
    return total


def tray_sun(W, away="home", gust=None, **hard):
    """The same for the two short sliding trays T4r of tray.yaml, which lie flat and still work when they are in."""
    v = T.T["versions"]["T4r"]; N, k = D.load(W["city"]), I["label_share"] * P["w"] / 1e6; keep = T.kept_in(W, away, gust, **hard); years = len(N["g"]) / 8766; out = np.zeros(12)
    for m in range(12):
        i, lost = N["month"] == m + 1, W["sun"][keep & (W["month"] == m + 1)].sum() / W["sun"][W["month"] == m + 1].sum()
        out[m] = N["g"][i].sum() * k / years * (v["out"] - (v["out"] - v["in"]) * lost)
    return out


def plane(N, slope, turn=0):
    """W/m2 on a leaf that hangs down by slope from the roof edge. Sun from behind the house is under the leaf's plane, so the house adds no shade of its own; trees are not counted."""
    b, t = math.radians(slope), math.radians(turn); west = np.sqrt(np.clip(1 - N["up"] ** 2 - N["south"] ** 2, 0, None)) * np.where(N["hour"] > 12, 1, -1)
    face = N["south"] * math.cos(t) + west * math.sin(t)
    return N["beam"] * np.clip(N["up"] * math.cos(b) + face * math.sin(b), 0, None) * (N["up"] > 0) + N["sky"] * (1 + math.cos(b)) / 2 + .1 * N["g"] * (1 - math.cos(b))


def report():
    V, M = I["versions"], H.C["mass_kg"]; W = {c: dict(T.weather(c), city=c) for c in D.PLACE}; lo, hi = width()
    L = ["# Leaves hinged at the roof edge: results", "", "Written by `hinged.py`. CALCULATED; weights, push factors and losses ASSUMED. Nothing tested.", "",
         f"A leaf folded against a side wall: {lo:.0f} to {hi:.0f} mm wide, limit {I['width_mm']['limit']}.", "", "## Versions", "",
         "| Version | panels out / in | kg added to six fixed (low to high) | house against today's 140 kg loose set, kg | hitch, kg | tips, empty / lived in, factor 1.2 | factor 2.0 | while one leaf turns, empty / lived in |", "|---|---|---|---|---|---|---|---|"]
    for k, v in V.items():
        a, l, h = weigh(v), weigh(v, I["unsure"][0]), weigh(v, I["unsure"][1]); e, m = M["lightest"], M["middle"]
        L.append(f"| {k} {v['name']} | {6 + panels(v)} / {working_in(v)} | {a[0]:.0f} ({l[0]:.0f} to {h[0]:.0f}) | {a[0] - 140:+.0f} ({l[0] - 140:+.0f} to {h[0] - 140:+.0f}) | {a[1]:+.0f} | {tips(v, e):.1f} / {tips(v, m):.1f} | {tips(v, e, 2.0):.1f} / {tips(v, m, 2.0):.1f} | " + (f"{tips_turning(v, e):.1f} / {tips_turning(v, m):.1f} |" if v["leaves"] else "- |"))
    t = T.weigh(T.T["versions"]["T4r"])[0] + 140 - 2 * (H.C["roof_fixed"]["kg"] + H.C["roof_fixed"]["unit_kg"]); L += ["", f"T4r, the two short sliding trays, on the same scale: {t:.0f} kg added to six fixed panels, 10 panels out, 5 in."]
    L += ["", "## Forces on one leaf: worst arm on the wall top, kN down / up; torque to hold it upright, kNm", "", "| | 10 m/s | 15 m/s | 22 m/s |", "|---|---|---|---|"]
    L += [f"| {t} | " + " | ".join("{:.1f} / {:.1f}; {:.2f}".format(*hold(s, n)) for s in (10, 15, 22)) + " |" for t, n in (("single leaf", 1), ("double leaf", 2))]
    L += ["| single leaf, push factor 2.0 | " + " | ".join("{:.1f} / {:.1f}; {:.2f}".format(*hold(s, 1, 2.0)) for s in (10, 15, 22)) + " |", "", "Swing-over panel: arms {:.2f} m, rides {:.2f} m over its feet at rest, {:.2f} at the top; worst arm at 22 m/s {:.1f} kN.".format(*swing(22))]
    L += ["", "## Sun leaves hanging down: year / December, % of a flat leaf", "", "| City | " + " | ".join(f"{s} degrees, wall to the south | {s}, turned 45" for s in I["slope"][1:]) + " |", "|---|" + "---|" * 4]
    for c in W:
        N = D.load(c); d = N["month"] == 12; g = N["g"]
        L.append(f"| {c} | " + " | ".join(f"{100 * p.sum() / g.sum():.0f} / {100 * p[d].sum() / g[d].sum():.0f}" for s in I["slope"][1:] for p in (plane(N, s), plane(N, s, 45))) + " |")
    for title, kw in (("wind only, in from 10 m/s gusts", {}), ("wind only, in from 15 m/s", dict(gust=15)), ("harder wind reading: 1.7 times, one more hour in", dict(factor=1.7, hold=1)), ("wind from 10, and away 3 x 4 hours a week", dict(away="errands")), ("wind from 10, and at work on weekdays", dict(away="work"))):
        L += ["", f"## Electricity, kWh a year ({title}); sun leaves hang 20 degrees", "", "| City | " + " | ".join([*V, "T4r trays"]) + " | extra against R6, % | December, kWh a day: " + " / ".join([*V, "T4r"]) + " |", "|---|" + "---|" * (len(V) + 3)]
        for c, w in W.items():
            s = {k: sun(v, w, 20, **kw) for k, v in V.items()} | {"T4r": tray_sun(w, **kw)}; r = s["R6"].sum()
            L.append(f"| {c} | " + " | ".join(f"{x.sum():.0f}" for x in s.values()) + " | " + " / ".join(f"{100 * (x.sum() / r - 1):+.0f}" for x in list(s.values())[1:]) + " | " + " / ".join(f"{x[11] / 31:.1f}" for x in s.values()) + " |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "hinged.md").write_text(text); print(text)
