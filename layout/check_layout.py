# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Do the floor plans in layouts.yaml fit, can people move and get out, and where does the weight sit?

Run:  python layout/check_layout.py      writes layout/results.json and layout/plans.png. CALCULATED from ASSUMED places.
"""
import csv, json, sys
from pathlib import Path
import numpy as np, yaml
from scipy import ndimage as nd
from scipy.signal import fftconvolve
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "params")); sys.path.insert(0, str(HERE.parent / "sim/towing"))
from check_params import load_bumper_pull as load  # noqa: E402
P = load(); C = yaml.safe_load((HERE / "layouts.yaml").read_text(encoding="utf-8"))
v = lambda *k: __import__("functools").reduce(lambda a, b: a[b], k, P)["value"]
SK = v("shell", "wall_skin_outside") + v("shell", "wall_skin_inside"); WALL = v("shell", "wall_core") + SK
L, W = round(v("shell", "body_length") - 2 * WALL), round(v("shell", "body_width") - 2 * WALL)
H = round(v("shell", "wall_height") - WALL - v("shell", "roof_core") - SK); GRID = 10
X0 = (v("shell", "body_front_x") + WALL) / 1000                    # ball to the inside of the front wall, m
FLOOR = 0.70 + WALL / 1000                                         # finished floor above the road, m; underside at 0.70 as in sim/towing
CHOSEN = "B front bath"                                          # DEC-013
SMALL = [(float(x["likely_kg"]), float(x["ball_x_m"]), float(x["height_m"]), 0.5) for x in csv.DictReader((HERE / "uncounted.csv").open(encoding="utf-8"))]      # the small_items line, item by item
LIMIT = dict(passage=600, door_clear=700, egress_side=500, egress_sill=1120, garden_floor=0.20)
# passage and escape limits are ASSUMED design targets. NFPA 1192 and the 2024 building code are UNREAD here.


def boxes(name):
    """All boxes of a plan with the bathroom placed at the end away from the lounge."""
    p = C["plans"][name]; b = {k: dict(x) for k, x in p["boxes"].items()}; bt = C["bath"]; rear = p["lounge_end"] == "front"
    part = L - bt["length"] - bt["partition"] if rear else bt["length"]
    for k, x in bt.items():
        if isinstance(x, dict):
            q = list(x["box"]); q[:2] = [part + bt["partition"] + q[0], part + bt["partition"] + q[1]] if rear else [bt["length"] - q[1], bt["length"] - q[0]]
            b[k] = {**x, "box": q}
    for i, (y0, y1) in enumerate(((0, bt["door"][0]), (bt["door"][1], W))): b[f"partition {i + 1}"] = dict(box=[part, part + bt["partition"], y0, y1, 0, 2100], kind="wall", kg=dict(interior=bt["partition_kg"] / 2))
    return b


def openings(name):
    """Windows, skylight and door as [kg, metres behind the ball, metres above the road, length, m2]."""
    p = C["plans"][name]; kg = C["openings_kg"]; s, d = p["skylight"], p["door"]; end = dict(front=-WALL / 2, rear=L + WALL / 2)
    w = [((g[2] - g[1]) * (g[4] - g[3]) / 1e6, end.get(g[0], (g[1] + g[2]) / 2), (g[3] + g[4]) / 2, .1 if g[0] in end else (g[2] - g[1]) / 1000) for g in p["glass"]]; a = sum(x[0] for x in w)
    out = [(kg["windows"] * m / a, X0 + x / 1000, FLOOR + z / 1000, n, m) for m, x, z, n in w]
    return out + [(kg["skylight"], X0 + (s[0] + s[1]) / 2000, FLOOR + H / 1000 + .1, (s[1] - s[0]) / 1000, (s[1] - s[0]) * (s[3] - s[2]) / 1e6), (kg["door"], X0 + sum(d) / 2000, FLOOR + 1.0, (d[1] - d[0]) / 1000, (d[1] - d[0]) * 2.05 / 1000)]


def items(name, water=None, cargo=True):
    """Masses as [kg, metres behind the ball, metres above the road, length], ready for sim/towing/loads.py."""
    out = []; b = boxes(name); line = {}
    for k, x in b.items():
        q = x["box"]
        for l, m in x.get("kg", {}).items(): out.append((m, X0 + (q[0] + q[1]) / 2000, FLOOR + (q[4] + q[5]) / 2000, (q[1] - q[0]) / 1000)); line[l] = line.get(l, 0) + m
    op = openings(name); out += [o[:4] for o in op]; line["windows_doors"] = sum(o[0] for o in op)
    for n, s in C["spread"].items():
        if n in b: continue
        x = X0 + sum(C["plans"][name]["door"]) / 2000 if s["ball_x"] == "door" else s["ball_x"]
        if n == "shell": x -= sum(o[4] * (o[1] - x) for o in op) / v("shell", "opaque_area")               # panels stop at the openings
        out.append((s["kg"], x, s["z"], s["len"])); line[s["line"]] = line.get(s["line"], 0) + s["kg"]
    out += SMALL; line["small_items"] = sum(i[0] for i in SMALL)
    for l, m in P["mass_budget"].items(): assert abs(line.get(l, 0) - m["value"]) < 0.6, f"{name}: {l} is {line.get(l)} kg, budget {m['value']}"
    assert sum(C["travel_water"].values()) == v("load_budget", "travel_water")
    for k, kg in (water if water is not None else C["travel_water"]).items():
        q = b[k]["box"]; h = min(1, kg / b[k]["liters"]); out.append((kg, X0 + (q[0] + q[1]) / 2000, FLOOR + (q[4] + h * (q[5] - q[4]) / 2) / 1000, (q[1] - q[0]) / 1000))
    cg = C["cargo"][name]; assert sum(cg.values()) == v("load_budget", "cargo")
    if cargo:
        for k, kg in cg.items(): q = b[k]["box"]; out.append((kg, X0 + (q[0] + q[1]) / 2000, FLOOR + (q[4] + q[5]) / 2000, (q[1] - q[0]) / 1000))
    return out


def wheel_space(axi):
    """Lengthwise room under the wheel covers, for the whole range of the axles."""
    w, a = C["wheel"], C["under_floor"]["adjust"]; return axi - w["half_length"] - a[0], axi + w["half_length"] + a[1]


def under(b, axi):
    """What is wrong under the floor: axle tubes over their whole range, frame rails, ground clearance and battery packs."""
    u = C["under_floor"]; bad = []; half, z = u["tube"] / 2, u["tube_height"] - FLOOR * 1000; lo, hi = z - half, z + half + u["bump"] + u["clear"]
    for k, x in b.items():
        q = x["box"]
        if q[5] > 0: continue
        if q[2] < (W - u["rails_inside"]) / 2 + u["rail_gap"] or q[3] > (W + u["rails_inside"]) / 2 - u["rail_gap"]: bad.append(f"{k} does not fit between the frame rails")
        if q[4] + FLOOR * 1000 < u["road"]: bad.append(f"{k} hangs too close to the road")
        for s in (-1, 1):
            c = axi + s * u["gap"] / 2; a, e = c - u["adjust"][0] - u["tube_ahead"] - half - u["clear"], c + u["adjust"][1] + half + u["clear"]
            if q[0] < e and q[1] > a and q[4] < hi and q[5] > lo: bad.append(f"{k} is in the way of an axle tube")
    p, q = {**C["pack"], **{k: x for k, x in b["battery box"].items() if k == "wall"}}, b["battery box"]["box"]; d = [q[1] - q[0] - 2 * p["wall"], q[3] - q[2] - 2 * p["wall"], q[5] - q[4] - 2 * p["wall"]]; best = 0
    for i, j in ((0, 1), (1, 0)): best = max(best, d[i] // (p["size"][0] + p["plug"]) * (d[j] // p["size"][1]) * ((d[2] + 5) // (p["size"][2] + 5)))
    if best < p["count"]: bad.append(f"battery box takes only {best:.0f} of {p['count']} packs")
    return bad


def free(b, mode, soft=True, head=1950):
    """True where a person can stand: no box between ankle and head height."""
    g = np.ones((L // GRID, W // GRID), bool)
    for x in b.values():
        q = x["box"]
        if x.get("mode", mode) != mode or (x.get("soft") and not soft) or q[4] >= head or q[5] <= 60: continue
        g[q[0] // GRID: -(-q[1] // GRID), q[2] // GRID: -(-q[3] // GRID)] = False
    return g


def widest(g, a, b):
    """Widest round body, mm, that can go from a to b (grid search on the distance to the nearest obstacle)."""
    d = nd.distance_transform_edt(np.pad(g, 1))[1:-1, 1:-1] * GRID; best = 0
    for r in range(100, 700, 10):
        lab, _ = nd.label(d >= r); ia = near(lab, a, r); ib = near(lab, b, r)
        if ia & ib: best = 2 * r
        else: break
    return best


def near(lab, p, r):
    """Labels of the open regions that come within reach of the spot p."""
    R = 350 // GRID; i, j = p[0] // GRID, p[1] // GRID; s = lab[max(0, i - R):i + R, max(0, j - R):j + R]; return set(np.unique(s)) - {0}


def machine_out(b, name):
    """Can the dosing machine (997 x 610 mm, rolled out into the aisle) turn and leave through the door? Searches x, y and angle."""
    p = C["plans"][name]; m = b["dosing machine"]["box"]; far = m[2] > W / 2; pad = 130; q = {k: x for k, x in b.items() if k != "dosing machine"}
    g = free(q, "day", soft=False, head=1100); G = np.zeros((g.shape[0], g.shape[1] + pad), bool); G[:, :g.shape[1]] = g
    c = (LIMIT["door_clear"] // GRID); mid = sum(p["door"]) // 2 // GRID; G[mid - c // 2: mid + c // 2, g.shape[1]:] = True       # wall, then outside
    ok = []
    for t in np.radians(np.arange(0, 180, 3)):
        r = 60; X, Y = np.mgrid[-r:r + 1, -r:r + 1] * GRID; K = (abs(X * np.cos(t) + Y * np.sin(t)) <= 997 / 2 + 5) & (abs(-X * np.sin(t) + Y * np.cos(t)) <= 610 / 2 + 5)
        ok.append(fftconvolve(~np.pad(G, r), K.astype(float), mode="same")[r:-r, r:-r] < 0.5)            # no blocked cell under the machine
    A = np.array(ok); lab, _ = nd.label(np.concatenate([A, A]), structure=np.ones((3, 3, 3))); i = (m[0] + m[1]) // 2 // GRID; j = (m[2] + m[3]) // 2 // GRID
    start = set(np.unique(lab[[0, 60], i, max(0, j - 80):j + 80])) - {0}; end = set(np.unique(lab[:, mid - 5:mid + 5, g.shape[1] + 50:g.shape[1] + 70])) - {0}
    return bool(start & end)


def check(name):
    p = C["plans"][name]; b = boxes(name); bad = []; r = {}
    solid = list(b.items())
    for k, x in solid:
        q = x["box"]
        if q[0] < 0 or q[1] > L or q[2] < 0 or q[3] > W or q[5] > H: bad.append(f"{k} leaves the room")
    for i, (k, x) in enumerate(solid):
        for n, y in solid[i + 1:]:
            if n == x.get("inside") or k == y.get("inside"): continue
            if x.get("mode", 0) and y.get("mode", 0) and x["mode"] != y["mode"]: continue
            if all(x["box"][2 * a] < y["box"][2 * a + 1] and y["box"][2 * a] < x["box"][2 * a + 1] for a in range(3)): bad.append(f"{k} overlaps {n}")
        if "inside" in x and any(x["box"][i] < b[x["inside"]]["box"][i] if i % 2 == 0 else x["box"][i] > b[x["inside"]]["box"][i] for i in range(6)): bad.append(f"{k} does not fit in {x['inside']}")
    from loads import axle_for, props
    it = items(name); ax = axle_for(it, v("layout", "tongue_load") / sum(i[0] for i in it)); r["axle_m"] = ax; axi = (ax - X0) * 1000; w = C["wheel"]
    r["load"] = {k: props(items(name, wa, ca), ax) for k, wa, ca in (("travel", None, True), ("empty", {}, False), ("parked full", {k: x["liters"] for k, x in b.items() if x.get("liters")}, True))}
    r["over_wheels"] = {}; ends = wheel_space(axi)           # furniture that must be notched, for every place the axles can be moved to
    for side in ((0, w["inward"]), (W - w["inward"], W)):
        r["wheel_box_x"] = [round(z) for z in ends]; wb = [*ends, *side, 0, w["top"]]
        for k, x in solid:
            q = x["box"]; hit = lambda e: q[0] < e[1] and q[1] > e[0] and q[2] < side[1] and q[3] > side[0] and 0 <= q[4] < w["top"]
            if hit(ends): r["over_wheels"][k] = "cut around it"
            if hit(ends) and x["kind"] in ("power", "dosing", "water"): bad.append(f"{k} sits on a wheel box")
        r["door_to_wheel_space_mm"] = round(max(p["door"][0] - wb[1], wb[0] - p["door"][1]))
        if side[0] and wb[0] < p["door"][1] and wb[1] > p["door"][0]: bad.append("a wheel box blocks the door")
    r["under_floor"] = under(b, axi)
    if name == CHOSEN: bad += r["under_floor"]
    dx = sum(p["door"]) // 2; inn = (dx, W - 350); bathx = L - 450 if p["lounge_end"] == "front" else 450
    lx = 1700 if p["lounge_end"] == "front" else L - 1700
    day, night = free(b, "day", soft=False), free(b, "night")
    r["passage_mm"] = dict(door_to_lounge=widest(day, inn, (lx, 1100)), bed_to_door=widest(night, (lx, 1100), inn), bed_to_bath=widest(night, (lx, 1100), (bathx, 1200)))
    r["aisle_at_machine"] = None
    for k, x in b.items():
        if "front" in x:
            s, dep = x["front"]; q = x["box"]; o = [y["box"] for n, y in b.items() if n != k and not y.get("soft") and y.get("mode", "day") == "day" and y["box"][0] < q[1] and y["box"][1] > q[0] and y["box"][5] > 100 and y["box"][4] < 1900]
            gap = min([z[2] - q[3] for z in o if z[2] >= q[3]] + [W - q[3]]) if s == "far" else min([q[2] - z[3] for z in o if z[3] <= q[2]] + [q[2]])
            if k == "dosing machine": r["aisle_at_machine"] = gap
            if gap < dep: bad.append(f"{k}: {gap} mm free in front, {dep} asked")
    if min(r["passage_mm"].values()) < LIMIT["passage"]: bad.append(f"narrowest way {min(r['passage_mm'].values())} mm")
    way = night.copy(); q = b["battery box"]["box"]; m = np.zeros_like(way); m[q[0] // GRID:q[1] // GRID, q[2] // GRID:q[3] // GRID] = True
    r["battery_under_walkway_m2"] = round(float((way & m).sum()) * GRID ** 2 / 1e6, 2)
    r["way_out_beside_battery_mm"] = widest(night & ~m, (lx, 1100), inn)                      # bed to door without stepping over the battery
    if name == CHOSEN and r["way_out_beside_battery_mm"] < LIMIT["passage"]: bad.append("the way from bed to door crosses the battery")
    q = b["power bay"]["box"]; r["power_bay_to_bed_window_m"] = round((L - q[1] if p["lounge_end"] == "rear" else q[0]) / 1000, 2)
    tot = {k: sum(x.get("kg", {}).values()) + C["cargo"][name].get(k, 0) + C["travel_water"].get(k, 0) for k, x in b.items()}
    r["balance_to_curb_mm"] = round(sum(m_ * ((b[k]["box"][2] + b[k]["box"][3]) / 2 - W / 2) for k, m_ in tot.items()) / r["load"]["travel"]["m"])      # glass and frame taken as even
    r["machine_can_leave"] = machine_out(b, name)
    if not r["machine_can_leave"]: bad.append("the dosing machine cannot be taken out")
    if r["aisle_at_machine"] < C["panel_stack"][1] + 100: bad.append("the panel stack does not fit in the aisle")
    a = lambda f: sum((g[2] - g[1]) * (g[4] - g[3]) for g in p["glass"] if f(g[0])) / 1e6
    s = p["skylight"]; r["glass_m2"] = dict(sun=a(lambda f: f == "south"), other=a(lambda f: f != "south"), sky=(s[1] - s[0]) * (s[3] - s[2]) / 1e6)
    for k, n in (("sun", "south_glass"), ("other", "other_glass"), ("sky", "skylight")):
        if abs(r["glass_m2"][k] - v("sun", n)) > 0.05: bad.append(f"{k} glass {r['glass_m2'][k]:.2f} m2, asked {v('sun', n)}")
    vi, tr = p["vines"], p["trays"]; r["growing_m2"] = dict(sun_wall=(vi[1] - vi[0]) * (vi[4] - vi[3]) / 1e6, root_trays=(tr[1] - tr[0]) * (tr[3] - tr[2]) / 1e6, shelves=0, microgreens=0)
    for k, x in b.items():
        if x.get("tiers"): q = x["box"]; one = (q[1] - q[0]) * (q[3] - q[2] - 40) / 1e6; r["growing_m2"].update(shelves=(x["tiers"] - 1) * one, microgreens=one)
    r["garden_front_mm"] = min((x["box"][3] - tr[3] if tr[2] == 0 else 40) for k, x in b.items() if k.startswith("root trays"))
    for k, z in r["growing_m2"].items():
        if z < P["garden"]["zones"][k]["area"]["value"] - 0.011: bad.append(f"{k} only {z:.2f} m2")
    ga = [x["box"] for k, x in b.items() if x["kind"] == "garden"]; r["garden_floor_share"] = sum((q[1] - q[0]) * (q[3] - q[2]) for q in ga) / (L * W)
    if r["garden_floor_share"] > LIMIT["garden_floor"]: bad.append(f"garden takes {r['garden_floor_share']:.1%} of the floor")
    for k, x in b.items():
        if x.get("liters"):
            q = x["box"]; vol = (q[1] - q[0] - 20) * (q[3] - q[2] - 20) * (q[5] - q[4] - 20) / 1e6
            if vol < x["liters"] / 0.95: bad.append(f"{k} holds only {vol:.0f} L")
    g = next(g for g in p["glass"] if g[0] in ("front", "rear")); r["escape"] = dict(width=g[2] - g[1], height=g[4] - g[3], sill=g[3], above_mattress=g[3] - b["bed"]["box"][5], drop_to_ground_m=round(FLOOR + g[3] / 1000, 2), door_to_window_m=round((dx if g[0] == "front" else L - dx) / 1000, 2))
    if g[3] > LIMIT["egress_sill"] or min(g[2] - g[1], g[4] - g[3]) < LIMIT["egress_side"]: bad.append("escape window too small or too high")
    r["bed_floor_mm"] = [b["bed"]["box"][1] - b["bed"]["box"][0], b["bed"]["box"][3] - b["bed"]["box"][2]]; r["misses"] = bad; return r


COL = dict(living="#c9b79c", garden="#7fb069", water="#5aa9e6", power="#e07a5f", dosing="#9b72cf", bath="#b8c4cc", climate="#d9d9d9", wall="#444444")


def draw(names, R):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle as Rc, Patch
    fig, axs = plt.subplots(len(names), 1, figsize=(12, 4.9 * len(names)), squeeze=False)
    for a, n in zip(axs[:, 0], names):
        p = C["plans"][n]; b = boxes(n); a.add_patch(Rc((-WALL, -WALL), L + 2 * WALL, W + 2 * WALL, fc="#666")); a.add_patch(Rc((0, 0), L, W, fc="white"))
        s = p["skylight"]
        for k, x in sorted(b.items(), key=lambda t: t[1]["box"][5]):
            q = x["box"]
            if q[5] <= 0 or x["kind"] == "climate" or x.get("mode") == "night" or k in ("garden tanks", "drinking water", "water treatment", "water heater", "catch tank"): continue
            a.add_patch(Rc((q[0], q[2]), q[1] - q[0], q[3] - q[2], fc=COL[x["kind"]], ec="#333", lw=.8, alpha=.95 if not x.get("soft") else .5))
            if x["kind"] != "wall": a.text((q[0] + q[1]) / 2, (q[2] + q[3]) / 2, k.replace(", ", ",\n"), ha="center", va="center", fontsize=8, rotation=90 if q[1] - q[0] < 500 else 0)
        bd = b["bed"]["box"]; a.add_patch(Rc((bd[0], bd[2]), bd[1] - bd[0], bd[3] - bd[2], fill=False, ec="#7b2d26", ls="--", lw=1.5)); a.text(bd[0] + 40, bd[3] - 90, "bed at night", fontsize=7.5, color="#7b2d26")
        a.add_patch(Rc((s[0], s[2]), s[1] - s[0], s[3] - s[2], fill=False, ec="#d08c00", ls=":", lw=2))
        for f, u0, u1, z0, z1 in p["glass"]:
            r = {"south": (u0, -WALL, u1 - u0, WALL), "far": (u0, W, u1 - u0, WALL), "front": (-WALL, u0, WALL, u1 - u0), "rear": (L, u0, WALL, u1 - u0)}[f]; a.add_patch(Rc(r[:2], *r[2:], fc="#bfe8ff", ec="#1f7ab8"))
        a.add_patch(Rc((p["door"][0], W), p["door"][1] - p["door"][0], WALL, fc="white", ec="#333")); a.text(sum(p["door"]) / 2, W + WALL + 40, "door", ha="center", fontsize=8)
        for k in ("battery box", "treated greywater", "waste tank"): q = b[k]["box"]; a.add_patch(Rc((q[0], q[2]), q[1] - q[0], q[3] - q[2], fill=False, ec=COL[b[k]["kind"]], ls="-.", lw=1.2))
        ax_ = (R[n]["axle_m"] - X0) * 1000
        for t in (-450, 450):
            for y in (0, W - 230): a.add_patch(Rc((ax_ + t - 360, y), 720, 230, fill=False, ec="black", lw=1, hatch="....", alpha=.35))
        a.set_xlim(-300, L + 300); a.set_ylim(-260, W + 330); a.set_aspect("equal"); a.axis("off"); a.set_title(f"{n}    truck at the left, sun side at the bottom", loc="left", fontsize=11, fontweight="bold")
    axs[-1, 0].legend(handles=[Patch(fc=COL[k], label=t) for k, t in (("living", "living"), ("garden", "garden"), ("dosing", "dosing machine"), ("power", "power (dash-dot: under the floor)"), ("water", "water (dash-dot: under the floor)"), ("bath", "bath"))] + [Patch(fc="none", ec="#d08c00", ls=":", label="skylight"), Patch(fc="none", ec="black", hatch="....", label="wheels below")], ncol=4, loc="upper center", bbox_to_anchor=(.5, -.02), frameon=False, fontsize=9)
    fig.text(.02, .005, "Concept only. Places are ASSUMED proposals.", fontsize=8, color="#666"); fig.tight_layout(); return fig


if __name__ == "__main__":
    print(f"inside {L} x {W} x {H} mm, {L * W / 1e6:.2f} m2"); R = {}
    for n in C["plans"]:
        r = R[n] = check(n); t = r["load"]["travel"]; print(f"\n{n}\n  axle {r['axle_m']:.2f} m behind the ball, {t['m']:.0f} kg, tongue {t['tongue'] * 2.20462:.0f} lb, balance height {t['z']:.2f} m, yaw inertia {t['iz']:.0f} kg m2")
        print("  tongue empty / parked full", *(f"{r['load'][k]['frac']:.1%}" for k in ("empty", "parked full")))
        for k in ("wheel_box_x", "over_wheels", "garden_front_mm", "passage_mm", "aisle_at_machine", "machine_can_leave", "glass_m2", "growing_m2", "garden_floor_share", "escape", "battery_under_walkway_m2", "way_out_beside_battery_mm", "power_bay_to_bed_window_m", "balance_to_curb_mm", "door_to_wheel_space_mm", "under_floor"): print("  ", k, r[k])
        print("  MISSES:", r["misses"] or "none")
    q = C["plans"][CHOSEN]; b = boxes(CHOSEN); have = dict(axle_x=round(R[CHOSEN]["axle_m"] * 1000, -1), floor_above_road=round(FLOOR * 1000), bath_length=C["bath"]["length"], bed_length_x=R[CHOSEN]["bed_floor_mm"][0],
        door_x=q["door"][0], door_opening=q["door"][1] - q["door"][0], skylight_y=q["skylight"][2], machine_x=b["dosing machine"]["box"][0])
    off = {k: (x, v("layout", k)) for k, x in have.items() if x != v("layout", k)}; print("\nshared numbers that differ from the frozen bumper-pull file:", off or "none")
    (HERE / "results.json").write_text(json.dumps(R, indent=1), encoding="utf-8", newline="\n"); draw(list(C["plans"]), R).savefig(HERE / "plans.png", dpi=130, facecolor="white")
    print(f"layout {CHOSEN}:", "pass" if not off and not R[CHOSEN]["misses"] else "FAIL"); sys.exit(bool(off or R[CHOSEN]["misses"]))
