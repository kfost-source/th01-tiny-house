# SPDX-License-Identifier: GPL-3.0-or-later
"""The chosen windows and doors at their real sizes: weight against the weight list, heat loss, way out, wind and height above sea on the glass.
python sim/windows/windows.py          writes results.md
python sim/windows/windows.py --check  fails when results.md is out of date"""
import csv, functools, importlib.util, sys
from pathlib import Path
import numpy as np, yaml
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "covers"))
C = yaml.safe_load((HERE / "windows.yaml").read_text(encoding="utf-8")); HOLES = yaml.safe_load((HERE.parent / "covers/covers.yaml").read_text(encoding="utf-8"))["windows"]
PICK = {k: (k, *v) for k, v in C["choice"].items()}; HOLE = {k: (HOLES[k]["wide"], HOLES[k]["high"]) for k in PICK}; NU = .22; E_GLASS = 70e9      # a pick: (opening, frame, glass)
FRAME_U = {r["window"]: float(r["U of the frame with its edges"]) for r in csv.DictReader(open(HERE / "frame.csv", encoding="utf-8")) if r["glass"] == "thin triple" and r["grid"] == "usual"}

spec = importlib.util.spec_from_file_location("covers_escape", HERE.parent / "covers/escape.py"); ESCAPE = importlib.util.module_from_spec(spec); spec.loader.exec_module(ESCAPE)      # by its path: another study has an escape.py too


def own(p): return p[1].startswith("own")
def frame(p): return C["frame"]["own frame" if own(p) else p[1]]
def outer(p): f = 0 if own(p) else 2 * C["fit"]; return HOLE[p[0]][0] - f, HOLE[p[0]][1] - f
def seen(p): (a, b), (s, h, l) = outer(p), frame(p)["sight"]; return a - 2 * s, b - h - l
def pane(p): return tuple(x + 2 * frame(p)["bite"] for x in seen(p))
def area(q): return q[0] * q[1] / 1e6
def round_m(q): return 2 * (q[0] + q[1]) / 1e3
def glass_kg_m2(name): g = C["glass"][name]; return (sum(g["outer"]) + g["thin"] + sum(g["inner"])) * C["glass_density"] / 1e3 + (len(g["inner"]) - 1) * C["interlayer"]["mm"] * C["interlayer"]["kg_m3"] / 1e3


def box_kg_m(wide, deep):
    """Bar of foam with glass-fibre strips on its four sides."""
    t, g = C["frame"]["own frame"]["wall"], C["grp"]; core = (wide - 2 * t) * (deep - 2 * t); return ((wide * deep - core) * g["kg_m3"] + core * g["foam_kg_m3"]) / 1e6


def kg(p, i=1):
    """Glass, frame, hardware."""
    f = frame(p); g = area(pane(p)) * glass_kg_m2(p[2]); h = C["hardware_kg"].get(p[1], [0] * 3)[i] + (C["release"]["kg"] if p[0].startswith("bed") else 0)
    if not own(p): return g, round_m(outer(p)) * f["kg_m"][i], h
    a, b = outer(p); s = 2 * (f["fixed"] + f["gap"])
    if p[1] == "own fixed": return g, round_m((a, b)) * (box_kg_m(f["sight"][0], f["deep"]) + f["extras_kg_m"][i]), h
    return g, round_m((a, b)) * box_kg_m(f["fixed"], f["deep"]) + round_m((a - s, b - s)) * (box_kg_m(f["leaf"], f["deep"]) + f["extras_kg_m"][i]) + strip_kg(p), h


def u(p):
    f, g = frame(p), C["glass"][p[2]]; v, a = area(seen(p)), area(outer(p))
    return (v * g["u"] + (a - v) * (FRAME_U["fixed" if p[1] == "own fixed" else "opens"] if own(p) else f["u"]) + (0 if own(p) else f["psi"] * round_m(seen(p)))) / a


def sun(p): return C["glass"][p[2]]["shgc"] * area(seen(p)) / area(outer(p))


def way(p):
    """Clear width and height with the leaf open."""
    if p[1] == "own frame": c = ESCAPE.clear(HOLES[p[0]]); return c[0] - C["latch_place"]["striker"], c[1]
    d = C["door_way"]; a, b = outer(p); return a - 2 * d["fixed_side"] - d["leaf_in_way"], b - d["fixed_side"] - d["sill"]


def passes(q): l, s = C["limits"]["oval"]; return min(q) >= max(s, C["limits"]["way"]) and max(q) >= l


def builds(p, side):
    """How the glass of one side may carry: (sheets, thickness of each). Two sheets glued together lie between sliding freely on each other and one solid pane; the glue is soft when warm and stiff in frost."""
    t = C["glass"][p[2]][("outer", "inner")[side]]; return [(1, t[0])] if len(t) == 1 else [(len(t), t[0]), (1, sum(t))]


@functools.lru_cache(None)
def curves():
    """plate.csv: for each pane the pressure, the mean bulge in m, the largest stress in MPa."""
    out = {}
    for r in csv.DictReader(open(HERE / "plate.csv", encoding="utf-8")): out.setdefault((int(r["wide"]), int(r["high"]), float(r["thick"])), [(0, 0, 0)]).append((float(r["pa"]), float(r["mean_bulge_mm"]) / 1e3, float(r["mpa"])))
    return {k: np.array(v).T for k, v in out.items()}


def curve(p, t, pa, what):
    """Bulge (1) or stress (2) of one sheet; past the table's end straight on."""
    q, *y = curves()[(*pane(p), t)]; y = y[what - 1]; x = abs(pa); v = np.interp(x, q, y) if x <= q[-1] else y[-1] + (x - q[-1]) * (y[-1] - y[-2]) / (q[-1] - q[-2]); return float(np.sign(pa) * v if what == 1 else v)


def wind_pa(p, cp=None): return .5 * 1.225 * C["wind"]["speed"] ** 2 * (C["wind"]["out"][p[0]] if cp is None else cp)
def air(h): return 101325 * (1 - 2.25577e-5 * h) ** 5.25588


def glass(p, pull=0.0, rise=0.0, warm=0.0, h=0.0):
    """Stress in outer and inner pane, MPa, worse of loose and solid glued sheets. pull: Pa outwards on the outer pane; rise: climb in m since the glass was sealed at height h; warm: gas warmer than at sealing, K.
    The gas has a fixed amount, so it couples the panes; both gaps count as one, the thin pane between them carries nothing."""
    gap = C["glass"][p[2]]["gap"] / 1e3; worst = [0, 0]; here = air(h + rise)
    for n, t in builds(p, 1):
        lo, hi = -.6 * here, 2 * here
        for _ in range(50):
            g = (lo + hi) / 2; room = gap + curve(p, builds(p, 0)[0][1], pull + g, 1) + curve(p, t, g / n, 1); lo, hi = (g, hi) if room > 0 and air(h) * (1 + warm / 293) * gap > (here + g) * room or room <= 0 else (lo, g)
        worst = [max(worst[0], curve(p, builds(p, 0)[0][1], pull + lo, 2)), max(worst[1], curve(p, t, lo / n, 2))]
    return worst


def margin(p, cp=None):
    """How many times stronger than the road wind: the lower of allowed over present stress, and of the wind that brings the glass to the limit."""
    q, top = wind_pa(p, cp), C["stress_mpa"]; lo, hi = .1, 40
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if max(glass(p, m * q)) < top else (lo, m)
    return min(top / max(glass(p, q)), lo)


def climb(p, times=0.0, warm=0.0, h=0.0):
    """Highest climb in m above the sealing height with so many times the road wind on the glass, outwards or inwards."""
    pulls = {times * wind_pa(p), -times * wind_pa(p, C["wind"]["in"])}; ok = lambda r: all(max(glass(p, q, r, warm, h)) <= C["stress_mpa"] for q in pulls); return next((r for r in range(0, 5000, 50) if not ok(r)), 5000) - 50


def valley(p, times=0.0):
    """The same glass, sealed at the factory's height, down at sea level in frost."""
    H = C["height"]; return max(max(glass(p, q, -H["factory"], -H["cold_k"], H["factory"])) for q in (times * wind_pa(p), -times * wind_pa(p, C["wind"]["in"])))


def u_air(p):
    """U of the glass once the argon has left through the tube: only the conduction in the two gaps changes."""
    g = C["glass"][p[2]]; t = C["tube"]; rest = .17 + (sum(g["outer"]) + g["thin"] + sum(g["inner"])) / 1e3; gap = 2 / (1 / g["u"] - rest); return 1 / (rest + 2 / (gap + (t["air"] - t["argon"]) / (g["gap"] / 2e3)))


def tube_w_k(names): return sum((u_air(PICK[k]) - C["glass"][PICK[k][2]]["u"]) * area(seen(PICK[k])) for k in names)


def travel():
    """Heat of the sun through garden window and skylight at noon, W, for each way of covering them."""
    x = C["travel_sun"]; g = {"garden": C["glass"][PICK["garden"][2]]["shgc"], "skylight": x["skylight"]["g"]}; m2 = {"garden": area(seen(PICK["garden"])), "skylight": x["skylight"]["seen_m2"]}; ug = {"garden": C["glass"][PICK["garden"][2]]["u"], "skylight": .7}
    bare = {k: m2[k] * g[k] * x["sun"][k] for k in g}; mat = {k: 1 - g[k] * x["mat"]["reflects"] - (1 - x["mat"]["reflects"]) / (1 / ug[k] + 1 / x["room_side"]) / x["room_side"] for k in g}; panel = (1 - x["panel"]["reflects"]) * .06 / g["garden"] + x["panel"]["leak"]; a = area(HOLE["garden"])
    hole = a + 2.0; out = lambda s, t: s * bare["garden"] + t * bare["skylight"]
    return {"nothing": (out(1, 1), 0), "reflecting mats inside": (out(mat["garden"], mat["skylight"]), hole * x["mat"]["kg_m2"]), "panels outside the garden, mat inside the skylight": (out(panel, mat["skylight"]), area(outer(PICK["garden"])) * x["panel"]["kg_m2"] + x["panel"]["rails_kg"] + 2 * x["mat"]["kg_m2"]), "our outside rollers down": (out(x["roller"], x["roller"]), .3), "rollers down and mats inside": (out(x["roller"] * mat["garden"], x["roller"] * mat["skylight"]), .3 + hole * x["mat"]["kg_m2"])}


def strip_kg(p): u, a = C["upright"], leaf_size(p)[1] / 1e3; return 2 * a * sum(w * t for w, t in (u["strips"]["out"], u["strips"]["in"])) * (u["strips"]["kg_m3"] - C["grp"]["foam_kg_m3"]) / 1e6 if p[1] == "own door" else 0
def leaf_size(p): f = frame(p); return tuple(x - 2 * (f["fixed"] + f["gap"]) for x in HOLE[p[0]])


def upright(p):
    """Leaf's upright: stiffness in kN m2, load on its side in N, how far a loose corner opens when an end latch lets go and how far the edge bows when the middle one does, mm; stress the glass gets from following the bend, MPa.
    The pane hands wind to the edges by the 45 degree rule, so the short edges put a point load on each corner; seals and sideways push are spread evenly. Twist of the leaf is left out."""
    x = C["upright"]; f = frame(p); ei = x["ei_knm2"]; a, b = (v / 1e3 for v in HOLE[p[0]]); q = wind_pa(p)
    if p[1] == "own door": ei += sum(w * t * (f["deep"] / 2 - f["wall"] - t / 2) ** 2 for w, t in (x["strips"]["out"], x["strips"]["in"])) * x["strips"]["e_gpa"] / 1e6
    y = np.linspace(0, b, 2001); dy = y[1] - y[0]; w = q * np.minimum(np.minimum(y, b - y), a / 2) + x["seals_n_m"] + x["side_g"] * 9.81 * sum(kg(p)) / 2 / b; end = (q * (a * b / 2 - np.trapezoid(np.minimum(np.minimum(y, b - y), a / 2), y)) + x["seals_n_m"] * a) / 2
    def bend(points, tip):
        """Moment and bulge of the edge held at two points, with a point load at the free tip."""
        m = np.array([(w[y > z] * (y[y > z] - z)).sum() * dy + tip * (b - z) for z in y]); far, near = points; r = m[near] / (y[far] - y[near]) if far != near else 0; m = m - np.where(y < y[far], r * (y[far] - y), 0); slope = np.cumsum(m) * dy / (ei * 1e3); v = np.cumsum(slope) * dy
        line = v[near] + (v[far] - v[near]) * (y - y[near]) / (y[far] - y[near]); return m, (v - line) * 1e3
    m1, v1 = bend((1000, 0), end); m2, v2 = bend((2000, 0), 0); thick = max(t for side in (0, 1) for _, t in builds(p, side)) / 1e3
    return ei, w.sum() * dy + 2 * end, abs(v1[-1]), abs(v2).max(), E_GLASS * max(abs(m1).max(), abs(m2).max()) / (ei * 1e3) * thick / 2 / 1e6


def least_factor(p, inwards=False):
    """Wind factor that uses up twice the strength anywhere between sea level in frost and the design height, for glass sealed at the factory's height."""
    H = C["height"]; top = C["stress_mpa"]; sign = -1 if inwards else 1; cases = ((-H["factory"], -H["cold_k"]), (H["design"] - H["factory"], H["warm_k"])); return next((c / 100 for c in range(600, 0, -1) if all(max(glass(p, sign * C["factor"] * wind_pa(p, c / 100), r, k, H["factory"])) <= top for r, k in cases)), 0)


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
    o += ["", f"Straight-fibre strips in the rear door's two uprights: {strip_kg(PICK['rear door']):.1f} kg, counted above."]
    o += ["", "## Ways out", ""]; t("Opening", "Clear way, mm", "Oval 610 x 432 passes"); t(*["---"] * 3)
    for n in C["escapes"]: q = way(PICK[n]); t(n, f"{q[0]:,.0f} x {q[1]:,.0f}", "yes" if passes(q) else "NO")
    q = way(PICK["rear door"]); o += ["", f"Rear door with the push bar in the way, door at 90°: {q[0] - C['door_way']['push_bar']:,.0f} mm at the bar's height."]
    w, H, top = C["wind"], C["height"], C["stress_mpa"]; two = C["factor"]
    o += ["", "## Wind on the road", "", f"{w['speed']} m/s (SAF-08), wind factors of the latch study. Whole-plate sum, `plate.csv`: largest stress anywhere, corners and edges too. A tempered pane may see {top} MPa.", ""]; t("Opening", "Factor outwards", "Pull, Pa", "Outer / inner pane, MPa", "Times stronger", f"{two:.0f} times (SAF-08)", "Factor at which 2 is reached", "Times stronger in the upper case"); t(*["---"] * 8)
    for n, p in PICK.items():
        m = margin(p); lim = next(c / 100 for c in range(900, 50, -5) if margin(p, c / 100) >= two); hi = w["out_high"].get(n); t(n, str(w["out"][n]), f"{wind_pa(p):,.0f}", " / ".join(f"{x:.0f}" for x in glass(p, wind_pa(p))), f"{m:.1f}", "yes" if m >= two else "NO", f"{lim:.2f}", f"{margin(p, hi):.1f} at {hi}" if hi else "")
    o += ["", f"Reserve rear door, bought: rating {w['door_rating_pa']:,} Pa, {w['door_rating_pa'] / wind_pa(PICK['rear door']):.2f} times the wind.", "", f"The outer pane alone, if a seal leaks or a tube lets the gas follow the wind: " + ", ".join(f"{n} {C['stress_mpa'] / curve(p, builds(p, 0)[0][1], wind_pa(p), 2):.1f}" for n, p in PICK.items()) + " times.", "", f"Glass sealed at {H['factory']:,} m, anywhere from sea level (gas {H['cold_k']} K colder) to {H['design']:,} m ({H['warm_k']} K warmer): the wind factor that uses up twice the strength, outwards / inwards: " + ", ".join(f"{n} {least_factor(p):.2f} / {least_factor(p, True):.2f}" for n, p in PICK.items()) + ".", "", "## Leaf with a latch or hinge open", "", "Three latches and three hinges, corners and middle. The glass is not counted as a help, the leaf's twist is left out.", ""]; t("Opening", "Upright, kN m²", "Load on the side, N", "End one open: corner moves, mm", "Middle one open: edge bows, mm", "Glass follows, MPa"); t(*["---"] * 6)
    for n, p in PICK.items():
        if own(p): e, *r = upright(p); t(n, f"{e:.1f}", *(f"{x:,.0f}" for x in r))
    o += ["", "## Height above sea", "", "The gas between sealed panes pushes them apart when the house climbs. Highest climb above the place where the glass was sealed, m, no tube; in brackets with the gas 20 K warmer too. 4,950 means no limit found.", ""]; t("Opening", "Parked, calm", "With the road wind", "With twice the road wind", f"Sealed at {H['factory']:,} m: height above sea with twice the road wind", f"the same glass at sea level, {H['cold_k']} K colder, calm / twice the wind, MPa"); t(*["---"] * 6)
    for n, p in PICK.items():
        pair = lambda x, h=0: f"{climb(p, x, 0, h) + h:,} ({climb(p, x, H['warm_k'], h) + h:,})"; t(n, pair(0), pair(1), pair(two), pair(two, H["factory"]), f"{valley(p):.0f} / {valley(p, two):.0f}")
    every = tube_w_k(PICK); some = tube_w_k(C["tube"]["rooms"]); o += ["", "## Breathing tubes", "", f"With air in place of argon the triple glass goes from {C['glass']['triple laminated']['u']:.2f} to {u_air(PICK['garden']):.2f} W/m²K. Tubes in all six: {every:.1f} W/K, {31 * every:.0f} W at -10 °C outside, average U {mean_u() + every / sum(area(outer(p)) for p in PICK.values()):.2f}. Only in {' and '.join(C['tube']['rooms'])}: {some:.1f} W/K, {31 * some:.0f} W, average {mean_u() + some / sum(area(outer(p)) for p in PICK.values()):.2f}."]
    o += ["", "## Sun cover for a hot drive", ""]; t("Garden window and skylight", "Sun let in at noon, W", "Share", "Weight, kg"); t(*["---"] * 4); base = travel()["nothing"][0]
    for n, (w, m) in travel().items(): t(n, f"{w:,.0f}", f"{w / base:.0%}", f"{m:.1f}")
    q = C["price_usd"]; o += ["", "## Price, USD", "", "No offer was asked for. " + "; ".join(f"{k} {v[1]:,} ({v[0]:,} to {v[2]:,})" for k, v in q.items()) + f". Together **{sum(v[1] for v in q.values()):,}** ({sum(v[0] for v in q.values()):,} to {sum(v[2] for v in q.values()):,}).", ""]
    return "\n".join(o)


if __name__ == "__main__":
    f = HERE / "results.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.read_text(encoding="utf-8") == s else "results.md is out of date: run python sim/windows/windows.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
