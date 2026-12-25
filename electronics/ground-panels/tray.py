# SPDX-License-Identifier: GPL-3.0-or-later
"""Sliding solar trays: weight, hitch, wind while out, hours they must stay in. CALCULATED from tray.yaml and on_house.yaml.
Run: python3 electronics/ground-panels/tray.py   (writes tray.md; fetches five public weather files into _scratch/ the first time)"""
import csv, datetime as dt, math, pathlib, urllib.request
import numpy as np
import yaml
import dry_grass as D
import on_house as H

HERE = pathlib.Path(__file__).parent
T = yaml.safe_load((HERE / "tray.yaml").read_text())
G, P, K, R = H.G, H.C["panel"], T["kg"], T["rail"]
AREA = P["long"] * P["wide"]


def forces(t, v, push=None):
    """Wind and own weight on the tray, kN. Own weight: panels with backs and their purlins."""
    n = t["panels"]; push = push or H.C["wing_c"]["severe"]["flat"]
    return H.q(v) * push * n * AREA, (n * P["kg"] + 2 * (t["x"][1] - t["x"][0]) * K["purlin_m"]) * G / 1e3


def moment(t, v):
    """Bending of the worst rail at the roof edge, kNm: wind down on the outer half harder, plus weight."""
    w, own = forces(t, v); return R["share"][t["rails"]] * (w * (1 + (H.C["outer_half"] - 1) / 2) + own) * t["over"] / 2


def edge(t, v):
    """Worst rail at the roof edge, kN: pressed down, pulled up."""
    w, own = forces(t, v); far, lever = 1 + (H.C["outer_half"] - 1) / 2, t["over"] / 2 / R["held"]; s = R["share"][t["rails"]]
    return s * (w * (1 + far * lever) + own * (1 + lever)), max(0, s * (w * (1 + far * lever) - own * (1 + lever)))


def tube(t):
    """Lightest tube that holds the stuck tray: size and kg/m. Joints, buckling and road life are not checked."""
    need = moment(t, T["stuck_gust"]) * 1e6 / R["strong_mpa"]
    for h, b, w in R["tubes"]:
        if (b * h ** 3 - (b - 2 * w) * (h - 2 * w) ** 3) / 6 / h >= need: return (h, b, w), 2 * w * (h + b - 2 * w) * 2.7e-3
    raise ValueError("no tube is strong enough")


def gear(t):
    """kg of rails, purlins, locks, brackets, drive and cable chain for one tray."""
    m = tube(t)[1]; reach = t["over"] + R["held"]; two = reach > 2.3                     # two stages: a middle beam as strong as the inner one
    rail = reach * m + (2.1 * m if two else 0) + min(2.3, reach) * R["track_kg_m"]
    return t["rails"] * (rail + K["lock"] + K["bracket"] * K["brackets_per_rail"]) + 2 * (t["x"][1] - t["x"][0]) * K["purlin_m"] + K["drive"] + K["chain"] + K["small"]


def weigh(v, unsure=1.0):
    """Change of the house, of the hitch load, and of the centre of gravity in mm, against today's 140 kg ground set."""
    share = lambda x: (H.C["axle_x"] - x) / (H.C["axle_x"] - H.C["pin_x"]); now = H.C["today"]
    parts = [(T["trays"][k]["panels"] * (P["kg"] + K["shutdown"]) + gear(T["trays"][k]) * unsure, sum(T["trays"][k]["x"]) / 2, 3.52) for k in v["trays"]]
    parts += [(H.C["roof_fixed"]["kg"] + K["shutdown"], x, 3.45) for x in v["fixed"]] + [(-now["kg"], now["x"], now["z"])]
    kg = sum(a for a, _, _ in parts); return kg, sum(a * share(x) for a, x, _ in parts), (sum(a * z for a, _, z in parts) - kg * 1.5) / H.C["mass_kg"]["middle"] * 1e3


def tips(v, kg, push=None, b=.75):
    """Gust at which the unstrapped house starts to tip, trays out. Trays on both sides: each taken at its worst, a little too hard."""
    k = H.house_moment("severe", b)
    for t in (T["trays"][x] for x in v["trays"]): k += (push or H.C["wing_c"]["severe"]["flat"]) * t["panels"] * AREA * (H.C["body"]["half"] + t["over"] / 2 + b)
    return math.sqrt(kg * G * b / 1e3 / k / (.5 * H.C["air"] / 1e3))


def weather(city):
    f = HERE.parents[1] / "_scratch/weather-tmy3" / (city + ".epw")
    if not f.exists():
        name = T["weather"]["files"][city]; f.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(f"{T['weather']['base']}/{name}/{name.split('/')[1]}.epw", f)
    rows = [r for r in csv.reader(f.open()) if r[0].isdigit()]
    return dict(month=np.array([int(r[1]) for r in rows]), hour=np.array([int(r[3]) - 1 for r in rows]), sun=np.array([float(r[13]) for r in rows]), wind=np.array([float(r[21]) for r in rows]),
                weekday=np.array([dt.date(2023, int(r[1]), int(r[2])).weekday() for r in rows]))


def kept_in(W, away, gust=None, factor=None, hold=0):
    """hold: hours it stays in after the wind has dropped."""
    a = T["away"][away]; windy = W["wind"] * (factor or T["gust"]) >= (gust or T["start_in"])
    for _ in range(hold): windy = windy | np.append(False, windy[:-1])
    return windy | (np.isin(W["weekday"], a["days"]) & (W["hour"] >= a["hours"][0]) & (W["hour"] < a["hours"][1]))


def window_shade(t, city, step=40):
    """Share of the year's direct sun on the garden window that a sun-side tray takes, sun side facing south, truck end west; the other way round is much the same."""
    W = D.load(city); w, z0 = H.C["garden_window"], 3.55; m = (W["up"] > .02) & (W["south"] > .02) & (W["beam"] > 0); lat = math.radians(D.PLACE[city][0])
    up, south, beam = W["up"][m], W["south"][m], W["beam"][m]; west = np.sqrt(np.clip(1 - up ** 2 - south ** 2, 0, None)) * np.where(W["hour"][m] > 12, 1, -1)
    X, Z = np.meshgrid(np.linspace(*w["x"], step), np.linspace(*w["z"], step)); lost = np.zeros(len(up))
    for i in range(len(up)):
        out = (z0 - Z) * south[i] / up[i]; x = X - (z0 - Z) * west[i] / up[i]                 # where the ray from the window to the sun crosses the tray's height
        lost[i] = ((out < t["over"]) & (x > t["x"][0]) & (x < t["x"][1])).mean()
    hit = beam * south; month = W["month"][m]
    return 100 * (hit * lost).sum() / hit.sum(), 100 * (hit * lost)[month == 12].sum() / hit[month == 12].sum()


def report():
    V, tr = T["versions"], T["trays"]; M = H.C["mass_kg"]
    L = ["# Sliding trays: results", "", "Written by `tray.py`. CALCULATED; weights of the gear, gust factor and days away ASSUMED. Nothing tested.", "", "## Trays", "",
         "| Tray | panels | rail, mm | gear, kg | worst rail at the roof edge, kN down / up, 15 m/s | the same stuck out at 22 m/s |", "|---|---|---|---|---|---|"]
    L += [f"| {k} | {t['panels']} | {' x '.join(map(str, tube(t)[0]))} | {gear(t):.0f} | " + " | ".join("{:.1f} / {:.1f}".format(*edge(t, v)) for v in (15, 22)) + " |" for k, t in tr.items()]
    L += ["", "## Versions", "", "| Version | panels out / in | skylight covered when in | house, kg (low to high) | house against a ground set of as many panels, kg | hitch, kg (low to high) | centre of gravity, mm | empty house tips, m/s, factor 1.2 / 2.0 | lived in, 1.2 / 2.0 | strapped: factor left at 22 m/s |", "|---|---|---|---|---|---|---|---|---|---|"]
    alone = H.tips(None, "severe", 0, M["lightest"], .75)
    for k, v in V.items():
        a, lo, hi = weigh(v), weigh(v, T["unsure"][0]), weigh(v, T["unsure"][1]); e = tips(v, M["lightest"])
        L.append(f"| {k} {v['name']} | {v['out']} / {v['in']} | {100 * v['dark']:.0f}% | {a[0]:+.0f} ({lo[0]:+.0f} to {hi[0]:+.0f}) | {a[0] + 17.5 * (12 - v['out']):+.0f} | {a[1]:+.0f} ({lo[1]:+.0f} to {hi[1]:+.0f}) | {a[2]:+.0f} | {e:.1f} / {tips(v, M['lightest'], 2.0):.1f} | {tips(v, M['middle']):.1f} / {tips(v, M['middle'], 2.0):.1f} | {1.5 * (e / alone) ** 2:.2f} |")
    L += ["", "Strapped: the shell study's 1.5 for the empty house with three straps a side at 22 m/s, cut in the ratio of the tipping moments. A rough scaling, not a new strap sum.", ""]
    L += ["Garden window: direct sun taken by tray S2, year / December, %: " + ", ".join("{} {:.0f} / {:.0f}".format(c, *window_shade(tr["S2"], c)) for c in D.PLACE) + ".", ""]
    W = {c: weather(c) for c in D.PLACE}
    L += ["## Daylight hours a year the trays stay in, and share of the year's sun lost to that", "", "| City | wind only, in from 10 m/s gusts | wind only, in from 15 | wind and errands (3 x 4 h a week) | wind and work (weekdays 8 to 17) |", "|---|---|---|---|---|"]
    cell = lambda w, i: f"{(i & (w['sun'] > 0)).sum()} h, {100 * w['sun'][i].sum() / w['sun'].sum():.0f}%"
    L += [f"| {c} | {cell(w, kept_in(w, 'home'))} | {cell(w, kept_in(w, 'home', T['limit']))} | {cell(w, kept_in(w, 'errands'))} | {cell(w, kept_in(w, 'work'))} |" for c, w in W.items()]
    hard = dict(factor=1.7, hold=1)
    L += ["", "Harder reading, gusts of 1.7 times the reading and one more hour in after each: share of the year's sun lost, wind only / with errands / with work, %: " + ", ".join(f"{c} " + " / ".join(f"{100 * w['sun'][kept_in(w, a, **hard)].sum() / w['sun'].sum():.0f}" for a in ("home", "errands", "work")) for c, w in W.items()) + "."]
    L += ["", f"All hours of the year with gusts of 15 m/s or more (day and night): " + ", ".join(f"{c} {(w['wind'] * T['gust'] >= 15).sum()}" for c, w in W.items()) + "."]
    head = ["| | " + " | ".join("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()) + " | year |", "|---|" + "---|" * 13]
    hold = H.q(T["stuck_gust"]) * H.C["wing_c"]["severe"]["flat"] * 1e3 / G
    L += ["", f"Snow a tray can hold when out, if the rails are sized for wind at {T['stuck_gust']} m/s: {hold:.0f} kg/m2, about {hold / 100 * 100:.0f} cm fresh (100 kg/m3) or {hold / 400 * 100:.0f} cm wet (400 kg/m3)."]
    for away in ("home", "errands", "work"):
        L += ["", f"## Sunlight, not electricity, after wind and days away ({away}): kWh a day on 1 m2 of each working panel, added up", ""] + head
        for c, w in W.items():
            N = D.load(c); i = kept_in(w, away); flat = [N["g"][N["month"] == m].sum() / (N["month"] == m).sum() * 24 / 1e3 for m in range(1, 13)]
            lost = [w["sun"][i & (w["month"] == m)].sum() / w["sun"][w["month"] == m].sum() for m in range(1, 13)]
            L.append(f"| {c}, share of sun with trays in, % | " + " | ".join(f"{100 * x:.0f}" for x in lost) + f" | {100 * w['sun'][i].sum() / w['sun'].sum():.0f} |")
            for k in V:
                v = V[k]; s = [f * (v["out"] - (v["out"] - v["in"]) * x) for f, x in zip(flat, lost)]; L.append(f"| {c} {k} | " + " | ".join(f"{x:.0f}" for x in s) + f" | {sum(s) / 12:.0f} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "tray.md").write_text(text); print(text)
