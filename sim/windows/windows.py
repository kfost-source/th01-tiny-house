# SPDX-License-Identifier: GPL-3.0-or-later
"""The chosen windows and doors at their real sizes: weight against the weight list, heat loss, way out, wind and height above sea on the glass.
python sim/windows/windows.py          writes results.md
python sim/windows/windows.py --check  fails when results.md is out of date"""
import csv, sys
from pathlib import Path
import numpy as np, yaml
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "covers"))
C = yaml.safe_load((HERE / "windows.yaml").read_text(encoding="utf-8")); HOLES = yaml.safe_load((HERE.parent / "covers/covers.yaml").read_text(encoding="utf-8"))["windows"]
PICK = {k: (k, *v) for k, v in C["choice"].items()}; HOLE = {k: (HOLES[k]["wide"], HOLES[k]["high"]) for k in PICK}; NU = .22; E_GLASS = 70e9      # a pick: (opening, frame, glass)
FRAME_U = {r["window"]: float(r["U of the frame with its edges"]) for r in csv.DictReader(open(HERE / "frame.csv", encoding="utf-8")) if r["glass"] == "thin triple" and r["grid"] == "usual"}


def own(p): return p[1].startswith("own")
def frame(p): return C["frame"]["own frame" if own(p) else p[1]]
def outer(p): f = 0 if own(p) else 2 * C["fit"]; return HOLE[p[0]][0] - f, HOLE[p[0]][1] - f
def seen(p): (a, b), (s, h, l) = outer(p), frame(p)["sight"]; return a - 2 * s, b - h - l
def pane(p): return tuple(x + 2 * frame(p)["bite"] for x in seen(p))
def area(q): return q[0] * q[1] / 1e6
def round_m(q): return 2 * (q[0] + q[1]) / 1e3
def glass_kg_m2(name): g = C["glass"][name]; return (sum(g["outer"]) + g["thin"] + sum(g["inner"])) * C["glass_density"] / 1e3


def box_kg_m(wide, deep):
    """Bar of foam with glass-fibre strips on its four sides."""
    t, g = C["frame"]["own frame"]["wall"], C["grp"]; core = (wide - 2 * t) * (deep - 2 * t); return ((wide * deep - core) * g["kg_m3"] + core * g["foam_kg_m3"]) / 1e6


def kg(p, i=1):
    """Glass, frame, hardware."""
    f = frame(p); g = area(pane(p)) * glass_kg_m2(p[2]); h = C["hardware_kg"].get(p[1], [0] * 3)[i]
    if not own(p): return g, round_m(outer(p)) * f["kg_m"][i], h
    a, b = outer(p); s = 2 * (f["fixed"] + f["gap"])
    if p[1] == "own fixed": return g, round_m((a, b)) * (box_kg_m(f["sight"][0], f["deep"]) + f["extras_kg_m"][i]), h
    return g, round_m((a, b)) * box_kg_m(f["fixed"], f["deep"]) + round_m((a - s, b - s)) * (box_kg_m(f["leaf"], f["deep"]) + f["extras_kg_m"][i]), h


def u(p):
    f, g = frame(p), C["glass"][p[2]]; v, a = area(seen(p)), area(outer(p))
    return (v * g["u"] + (a - v) * (FRAME_U["fixed" if p[1] == "own fixed" else "opens"] if own(p) else f["u"]) + (0 if own(p) else f["psi"] * round_m(seen(p)))) / a


def sun(p): return C["glass"][p[2]]["shgc"] * area(seen(p)) / area(outer(p))


def way(p):
    """Clear width and height with the leaf open."""
    if p[1] == "own frame": import escape as X, covers as K; return X.clear(K.W[p[0]])
    d = C["door_way"]; a, b = outer(p); return a - 2 * d["fixed_side"] - d["leaf_in_way"], b - d["fixed_side"] - d["sill"]


def passes(q): l, s = C["limits"]["oval"]; return min(q) >= max(s, C["limits"]["way"]) and max(q) >= l


def plate(q, t_mm):
    """Simply supported pane under 1 Pa, Navier series: mean bulge in m, largest bending moment in the middle in N m/m."""
    a, b = (x / 1e3 for x in q); d = E_GLASS * (t_mm / 1e3) ** 3 / 12 / (1 - NU ** 2); n = np.arange(1, 60, 2); m, n = np.meshgrid(n, n); x, y = (m / a) ** 2, (n / b) ** 2
    w = 16 / (np.pi ** 6 * m * n * d * (x + y) ** 2); mid = w * np.sin(m * np.pi / 2) * np.sin(n * np.pi / 2) * d * np.pi ** 2
    return float((w * 4 / (np.pi ** 2 * m * n)).sum()), max(float((mid * (x + NU * y)).sum()), float((mid * (y + NU * x)).sum()))


def sheets(p, side): return C["glass"][p[2]][("outer", "inner")[side]]
def soft(p, side): return 1 / sum(1 / plate(pane(p), t)[0] for t in sheets(p, side))


def stress(p, side, pa):
    """MPa in one pane that carries pa alone. Glued sheets are taken as sliding on each other, bulges as small: both on the safe side."""
    ts = sheets(p, side); stiff = sum(t ** 3 for t in ts); return max(pa * t ** 3 / stiff * plate(pane(p), t)[1] * 6 / (t / 1e3) ** 2 for t in ts) / 1e6


def wind_pa(p): w = C["wind"]; return .5 * 1.225 * w["speed"] ** 2 * w["cp"]["bed" if p[0].startswith("bed") else "others"]
def wind_stress(p): s = [1 / soft(p, i) for i in (0, 1)]; return [stress(p, i, wind_pa(p) * s[i] / sum(s)) for i in (0, 1)]
def air(h): return 101325 * (1 - 2.25577e-5 * h) ** 5.25588


def inside_push(p, rise, warm=0.0, h=C["height"]["sealed_at"]):
    """Pressure left between the panes after a rise, Pa: the gas pushes the panes out until both sides balance; below zero the air pushes them in. Both gaps count as one."""
    p1, p2 = air(h), air(h + rise); s = C["glass"][p[2]]["gap"] / 1e3; c = soft(p, 0) + soft(p, 1); lo, hi = max(-p1 / 2, -.95 * s / c), p1
    for _ in range(60):
        x = (lo + hi) / 2; lo, hi = (x, hi) if p1 * (1 + warm / 293) * s / (s + c * x) > p2 + x else (lo, x)
    return lo


def valley(p):
    """Stress when glass sealed at the factory's height comes down to sea level in frost."""
    H = C["height"]; return [stress(p, i, abs(inside_push(p, -H["factory"], -H["cold_k"], H["factory"]))) for i in (0, 1)]


def climb(p, warm=0.0): return next((h for h in range(0, 5000, 50) if max(stress(p, i, inside_push(p, h, warm)) for i in (0, 1)) > C["stress_mpa"]), 5000) - 50


def bar_bend(p):
    """Far upright of our leaf under half the wind, held at its two ends only: bend in mm. The glass is not counted; 42 mm of one side is cut away for it."""
    f = frame(p); t, w, d = f["wall"], f["leaf"], f["deep"]; slot = 42; i = (w * d ** 3 - (w - 2 * t) * (d - 2 * t) ** 3) / 12 - t * slot ** 3 / 12; a, b = (x - 2 * (f["fixed"] + f["gap"]) for x in HOLE[p[0]]); return 5 * wind_pa(p) * a / 2e6 * b ** 4 / (384 * C["grp"]["e_gpa"] * 1e3 * i)


def old(k): o = C["old"]; return area(HOLE[k]) * o["glass_kg_m2"] + round_m(HOLE[k]) * o["frame_kg_m"] + o["locks"]


def front(which, i=1):
    """Front door: hole in the wall in mm, weight."""
    x = C["front"][which]; (a, b), t = C["front"]["clear"], x["hardware"][i]; s = x["face"] if which == "bought" else x["side"]; hole = a + 2 * s, b + s + x["sill"]
    if which == "bought": return hole, area((a, b)) * x["leaf_kg_m2"][i] + round_m(hole) * x["frame_kg_m"][i] + t
    f = C["frame"]["own frame"]; leaf = area((a, b)) * (x["skins_mm"] * C["grp"]["kg_m3"] + x["leaf"] * x["core_kg_m3"]) / 1e3
    return hole, leaf + round_m(hole) * box_kg_m(f["fixed"], f["deep"]) + round_m((a, b)) * (box_kg_m(f["leaf"], x["leaf"]) + f["extras_kg_m"][i]) + t


def total(i=1): return sum(sum(kg(p, i)) for p in PICK.values())
def mean_u(): return sum(u(p) * area(outer(p)) for p in PICK.values()) / sum(area(outer(p)) for p in PICK.values())


def text():
    o = ["<!-- made by sim/windows/windows.py, do not edit -->", "# Windows and doors: numbers", "", "CALCULATED from `windows.yaml`; labels of the inputs stand there. Heat through our own frame: SIMULATED, `frame.csv`.", "", "## Size, weight, heat", ""]; t = lambda *r: o.append("| " + " | ".join(r) + " |")
    t("Opening", "Hole, mm", "Glass seen, mm", "Frame", "Glass", "Glass, kg", "Frame, kg", "Hardware, kg", "All, kg", "Weight list, kg", "Change, kg", "U, whole", "Sun let in, whole"); t(*["---"] * 13); line = {}
    for n, p in [*PICK.items(), *((n, tuple(v)) for n, v in C["others"].items())]:
        g, f, h = kg(p); lo, hi = (sum(kg(p, i)) for i in (0, 2)); line[n] = [n, "{:,} x {:,}".format(*HOLE[p[0]]), "{:,} x {:,}".format(*seen(p)), p[1], p[2], f"{g:.0f}", f"{f:.0f}", f"{h:.1f}", f"{g + f + h:.0f} ({lo:.0f} to {hi:.0f})", f"{old(p[0]):.0f}", f"{g + f + h - old(p[0]):+.0f}", f"{u(p):.2f}", f"{sun(p):.2f}"]
    for n in PICK: t(*line[n])
    before = sum(map(old, PICK)); t("**all six**", "", f"{sum(area(seen(p)) for p in PICK.values()):.2f} m²", "", "", *[f"{sum(kg(p)[i] for p in PICK.values()):.0f}" for i in range(3)], f"**{total():.0f}** ({total(0):.0f} to {total(2):.0f})", f"{before:.0f}", f"**{total() - before:+.0f}** ({total(0) - before:+.0f} to {total(2) - before:+.0f})", f"**{mean_u():.2f}**", "")
    o += ["", "Not chosen:", ""]; t("Option", "Frame", "Glass", "All, kg", "Weight list, kg", "Change, kg", "U, whole", "Sun let in, whole"); t(*["---"] * 8)
    for n in C["others"]: x = line[n]; t(n, x[3], x[4], *x[8:])
    o += ["", f"The weight list's own rates, {C['old']['glass_kg_m2']} kg/m² of glass, {C['old']['frame_kg_m']} kg/m of frame and 4 kg of locks, are put on the same holes.", "", "## Front door", ""]; t("Way of building", "Hole in the wall, mm", "All, kg", "Weight list, kg"); t(*["---"] * 4)
    for w in ("bought", "own"): t(w, "{:,.0f} x {:,.0f}".format(*front(w)[0]), f"{front(w)[1]:.0f} ({front(w, 0)[1]:.0f} to {front(w, 2)[1]:.0f})", str(C["old"]["front_door"]))
    o += ["", "## Ways out", ""]; t("Opening", "Clear way, mm", "Oval 610 x 432 passes"); t(*["---"] * 3)
    for n in C["escapes"]: q = way(PICK[n]); t(n, f"{q[0]:,.0f} x {q[1]:,.0f}", "yes" if passes(q) else "NO")
    q = way(PICK["rear door"]); o += ["", f"Rear door with the push bar in the way, door at 90°: {q[0] - C['door_way']['push_bar']:,.0f} mm at the bar's height."]
    o += ["", "## Wind on the road", "", f"{C['wind']['speed']} m/s (SAF-08). The two strong panes share the load by stiffness. A tempered pane may see {C['stress_mpa']} MPa.", ""]; t("Opening", "Pressure, Pa", "Outer / inner pane, MPa", "Times stronger", f"{C['factor']:.0f} times (SAF-08)", "With 2,000 m of climb on top, MPa"); t(*["---"] * 6)
    for n, p in PICK.items(): s = wind_stress(p); t(n, f"{wind_pa(p):,.0f}", " / ".join(f"{x:.0f}" for x in s), f"{C['stress_mpa'] / max(s):.1f}", "yes" if max(s) * C["factor"] <= C["stress_mpa"] else "NO", f"{max(s[i] + stress(p, i, inside_push(p, 2000)) for i in (0, 1)):.0f}")
    o += ["", f"Rear door: the maker's rating is {C['wind']['door_rating_pa']:,} Pa, the wind {wind_pa(PICK['rear door']):,.0f}. That is {C['wind']['door_rating_pa'] / wind_pa(PICK['rear door']):.2f} times, not {C['factor']:.0f}. Garden: the formula for small bulges is far too high for so big and thin a pane, so its figure is rough. Far upright of our own leaf, held at its ends only, bends " + ", ".join(f"{bar_bend(p):.1f} mm ({n})" for n, p in PICK.items() if own(p)) + f"; of an own rear door {bar_bend(('rear door', 'own door', 'triple tempered')):.0f} mm.", "", "## Height above sea", "", "The gas between sealed panes pushes them apart when the house climbs. Stress in outer / inner pane, MPa, sealed at sea level, no valve and no thin tube.", ""]
    H = C["height"]; t("Opening", *[f"{h:,} m up" for h in H["steps_m"]], f"{H['steps_m'][-1]:,} m up, {H['warm_k']} K warmer", "Highest climb, m", f"and {H['warm_k']} K warmer", f"Sealed at {H['factory']:,} m, now at sea level and {H['cold_k']} K colder"); t(*["---"] * (len(H["steps_m"]) + 5))
    for n, p in PICK.items():
        cell = lambda h, w=0: " / ".join(f"{stress(p, i, inside_push(p, h, w)):.0f}" for i in (0, 1)); t(n, *[cell(h) for h in H["steps_m"]], cell(H["steps_m"][-1], H["warm_k"]), f"{climb(p):,}", f"{climb(p, H['warm_k']):,}", " / ".join(f"{x:.0f}" for x in valley(p)))
    q = C["price_usd"]; o += ["", "## Price, USD", "", "No offer was asked for. " + "; ".join(f"{k} {v[1]:,} ({v[0]:,} to {v[2]:,})" for k, v in q.items()) + f". Together **{sum(v[1] for v in q.values()):,}** ({sum(v[0] for v in q.values()):,} to {sum(v[2] for v in q.values()):,}).", ""]
    return "\n".join(o)


if __name__ == "__main__":
    f = HERE / "results.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.read_text(encoding="utf-8") == s else "results.md is out of date: run python sim/windows/windows.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
