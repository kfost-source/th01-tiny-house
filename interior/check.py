# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Do the gooseneck interiors in concepts.yaml fit, how do two people live and get out, and where does the weight sit?

Run with the toolset loaded:  python interior/check.py      writes results.json, masses.csv and plans.png here. CALCULATED from ASSUMED places.
"""
import copy, csv, json, sys
from pathlib import Path
import numpy as np, yaml
from scipy import ndimage as nd
from scipy.signal import fftconvolve
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path[:0] = [str(ROOT / "params"), str(ROOT / "layout")]
from check_params import load_long_gooseneck as load  # noqa: E402
P = load(); C = yaml.safe_load((HERE / "concepts.yaml").read_text(encoding="utf-8")); E = C["envelope"]; D = E["deck"]; W, H, F0 = E["width"], E["height"], D["front"]; G = 10; LB = 2.20462
v = lambda *k: __import__("functools").reduce(lambda a, b: a[b], k, P)["value"]
WALL = 137; CHOSEN = "A Rear window"
LIM = dict(way=600, passing=890, stair_riser=305, stair_width=508, sit_up=1030, escape_width=508, escape_height=610, escape_m2=.53, escape_sill=1118, toilet_side=381, toilet_front=533, guard=689)     # sources and which of these are code text: reports/gate-2/interior.md


def get(name, length=None):
    """A concept with everything behind its stretch line moved to the rear wall."""
    c = copy.deepcopy(C["concepts"][name]); d = (length or c["length"]) - c["length"]; c["length"] += d; s = c["stretch"]
    if d:
        for k, b in c["boxes"].items():
            q = b["box"]
            if q[4] < 0: continue
            if q[0] >= s: q[0] += d
            if q[1] >= s: q[1] += d
        for g in c["glass"]:
            if g[0] in ("south", "far") and g[1] >= s: g[1] += d; g[2] += d
        for p in c["sit"].values(): p[0] += d * (p[0] >= s)
        for p in c["life"].values(): p[0] += d * (p[0] >= s)
        if c["bath_door"][0] >= s - 30: c["bath_door"][0] += d; c["bath_door"][1] += d
    return c


def cells(q): return slice((q[0] - F0) // G, -(-(q[1] - F0) // G)), slice(max(0, q[2] // G), -(-q[3] // G))


def free(c, level, mode="day", soft=False, skip=()):
    """Floor where a body fits, on the lower floor or the deck: nothing between ankle and head."""
    g = np.zeros(((c["length"] - F0) // G, W // G), bool); base, top = (0, 1950) if level == "room" else (D["floor"], D["floor"] + 1000)
    i = -F0 // G; g[i:] = level == "room"; g[:i] = level == "deck"
    for k, x in c["boxes"].items():
        q = x["box"]
        if k in skip or x.get("outside") or x.get("mode", mode) != mode or (x.get("soft") and not soft) or q[4] >= top or q[5] <= base + 60: continue
        if level == "deck" and x["kind"] == "stairs": continue
        g[cells(q)] = False
    return g


def widest(g, a, b):
    d = nd.distance_transform_edt(np.pad(g, 1))[1:-1, 1:-1] * G; best = 0
    def near(lab, p, R=30):
        i, j = (p[0] - F0) // G, p[1] // G; return set(np.unique(lab[max(0, i - R):i + R, max(0, j - R):j + R])) - {0}
    for r in range(100, 700, 10):
        lab, _ = nd.label(d >= r)
        if near(lab, a) & near(lab, b): best = 2 * r
        else: break
    return best


def machine_out(c):
    m = c["boxes"]["dosing machine"]["box"]; q = copy.deepcopy(c); del q["boxes"]["dosing machine"]; pad = 130; g = free(q, "room")
    A = np.zeros((g.shape[0], g.shape[1] + pad), bool); A[:, :g.shape[1]] = g; mid = (sum(c["door"]) // 2 - F0) // G; A[mid - 35:mid + 35, g.shape[1]:] = True; ok = []
    for t in np.radians(np.arange(0, 180, 3)):
        r = 60; X, Y = np.mgrid[-r:r + 1, -r:r + 1] * G; K = (abs(X * np.cos(t) + Y * np.sin(t)) <= 503.5) & (abs(-X * np.sin(t) + Y * np.cos(t)) <= 310); ok.append(fftconvolve(~np.pad(A, r), K.astype(float), mode="same")[r:-r, r:-r] < .5)
    B = np.array(ok); lab, _ = nd.label(np.concatenate([B, B]), structure=np.ones((3, 3, 3))); i = ((m[0] + m[1]) // 2 - F0) // G; j = (m[2] + m[3]) // 2 // G
    return bool((set(np.unique(lab[[0, 60], i, max(0, j - 80):j + 80])) - {0}) & (set(np.unique(lab[:, mid - 5:mid + 5, g.shape[1] + 50:g.shape[1] + 70])) - {0}))


def seen(c, p):
    """What an eye at this spot sees in plan: floor area, longest line, and whether garden and sky are in view. Garden glass is clear."""
    x0, y0, z = p; g = np.ones(((c["length"] - F0) // G, W // G), bool); i0 = -F0 // G
    if z < D["floor"]: g[:i0] = False
    for k, b in c["boxes"].items():
        q = b["box"]
        if q[4] < z < q[5] and b["kind"] not in ("garden", "rail") and not b.get("outside"): g[cells(q)] = False
    hit = np.zeros_like(g); far = 0; glass = set(); gar = 0; rays = 720
    for a in np.linspace(0, 2 * np.pi, rays, endpoint=False):
        s = np.arange(0, 9500, G / 2); x, y = x0 + s * np.cos(a), y0 + s * np.sin(a); i, j = ((x - F0) // G).astype(int), (y // G).astype(int); inn = (i >= 0) & (i < g.shape[0]) & (j >= 0) & (j < g.shape[1]); stop = np.argmin(inn) if not inn.all() else len(s); n = stop
        bl = np.argmax(~g[i[:n], j[:n]]) if n and (~g[i[:n], j[:n]]).any() else n; hit[i[:bl], j[:bl]] = True; far = max(far, s[max(bl - 1, 0)])
        if bl == stop and stop < len(s):
            f = "south" if y[stop] < 0 else "far" if y[stop] >= W - G else "front" if x[stop] < F0 else "rear"; u = x[stop] if f in ("south", "far") else y[stop]
            for w in c["glass"]:
                if w[0] == f and w[1] < u < w[2]: glass.add(tuple(w[:2])); break
        q = c["boxes"]["root trays, vines above"]["box"]; gar += bool(((x[:bl] > q[0]) & (x[:bl] < q[1]) & (y[:bl] > q[2]) & (y[:bl] < q[3])).any())
    return dict(area_m2=round(float(hit.sum()) * G * G / 1e6, 1), longest_m=round(float(far) / 1000, 1), windows=len(glass), garden=gar > rays * .02)


def masses(c):
    """[line, item, kg, room x mm, y mm, height above the road mm, length mm]."""
    b = c["boxes"]; n = c["length"]; o = []; fl = E["floor"]; box = lambda k: b[next(x for x in b if x.startswith(k))]["box"]; aisle = (sum(b["root trays, vines above"]["box"][:2]) / 2, (800 + 1526) / 2, 600)
    def at(k):
        if k == "aisle": return (*aisle, 2050)
        if k == "roof": return (n / 2 - 300, W / 2, 1900, n)
        if k == "door": return (sum(c["door"]) / 2, W - 300, 200, 700)
        if isinstance(k, list): return (*k, H + 150, C["roof"]["panel"][0])
        if k == "rear": return (n + 100, W / 2, -330, 200)
        if k == "step": return (100, W / 2, 1200, 600)
        if k == "axle": return (E["axle"]["planned"], W / 2, -200, 1800)
        if k == "deck": return (-1300, W - 200, D["floor"] + 100, 500)
        q = box(k); return ((q[0] + q[1]) / 2, (q[2] + q[3]) / 2, (q[4] + q[5]) / 2, q[1] - q[0])
    for k, x in b.items():
        for l, m in x.get("kg", {}).items(): o.append([l, k, m, *at(k)])
    for k, s in C["spread"].items(): o.append([s["line"], k, s["kg"], *at(s["x"])])
    for r in csv.DictReader((ROOT / "layout/uncounted.csv").open(encoding="utf-8")):
        if not r["item"].startswith(tuple(C["dropped"])): o.append(["small_items", r["item"], float(r["likely_kg"]), *at(next(p for k, p in C["small_items"].items() if r["item"].startswith(k)))])
    A = sum((g[2] - g[1]) * (g[4] - g[3]) for g in c["glass"]); kg = C["openings_kg"]; end = dict(front=F0, rear=n); side = dict(south=0, far=W)
    for g in c["glass"]: m = (g[1] + g[2]) / 2; o.append(["windows_doors", f"window {g[0]} {g[1]}", kg["windows"] * (g[2] - g[1]) * (g[4] - g[3]) / A, end.get(g[0], m), side.get(g[0], m), (g[3] + g[4]) / 2, g[2] - g[1]])
    s = c["skylight"]; o += [["windows_doors", "skylight", kg["skylight"], (s[0] + s[1]) / 2, (s[2] + s[3]) / 2, H, s[1] - s[0]], ["windows_doors", "door", kg["door"], sum(c["door"]) / 2, W, 1000, 760]]
    for k, m in C["travel_water"].items(): o.append(["water", k + " on the road", m, *at(k)])
    for k, m in c["cargo"].items(): o.append(["cargo", "belongings in " + k, m, *at(k)])
    S, body = E["shell_kg"], (n + 2 * WALL) / 1000; w, h = 2.42, 2.7; f = body / 6.7; dl = -F0 / 1000; dh = 1.677
    o += [["shell", "lower shell", S["lower_6700"] * (f + (1 - f) * 2 * w * h / (2 * w * h + 2 * (w + h) * 6.7)), n / 2, W / 2, 1240, n], ["shell", "deck shell", (2 * dl * w + 2 * dl * dh) * S["deck_per_m2"], F0 / 2, W / 2, D["floor"] + 650, -F0]]
    q = E["chassis_kg"]; m = q["kg"] + q["per_m"] * (n - q["at"]) / 1000; fr = m - (q["kg"] - q["frame"]); o += [["chassis", "neck", fr * q["frame_deck_share"], -1150, W / 2, 900, 2300], ["chassis", "lower frame", fr * (1 - q["frame_deck_share"]), n / 2, W / 2, -290, n], ["chassis", "axles and wheels", m - fr, "axle", W / 2, -440, 900]]
    return [[*r[:5], r[5] + fl, r[6]] for r in o]


def weight(c):
    o = masses(c); pin = E["pin"]; M = sum(r[2] for r in o); run = o[-1][2]; Sx = sum(r[2] * (r[3] - pin) for r in o if r[3] != "axle"); ax = lambda s: Sx / (M * (1 - s) - run) + pin; a = E["axle"]["planned"]
    full = o + [["water", k, x["liters"] - C["travel_water"].get(k, 0), sum(x["box"][:2]) / 2] for k, x in c["boxes"].items() if x.get("liters")]; share = lambda o_, a_: 1 - (sum(r[2] * (r[3] - pin) for r in o_ if r[3] != "axle") + run * (a_ - pin)) / (a_ - pin) / sum(r[2] for r in o_)
    lo, hi = E["hitch_share"]["range"]; base = {k: x["value"] for k, x in P["mass_budget"].items()}; line = {}
    for r in o: line[r[0]] = line.get(r[0], 0) + r[2]
    for k in base:
        if k not in ("chassis", "shell", "interior", "small_items", "raised_part", "rear_guard_tape"): assert abs(line[k] - base[k] - C["over_budget"].get(k, 0)) < 1, (k, line[k], base[k])
    assert abs(line["cargo"] - c.get("cargo_kg", 270)) < .1 and abs(line["water"] - c.get("water_kg", 55)) < .1
    deck = sum(r[2] * min(1, max(0, (r[6] / 2 - r[3]) / r[6])) if r[1].startswith("roof panel") else r[2] for r in o if r[3] != "axle" and (r[3] < 0 or r[1].startswith("roof panel")) and r[5] > E["floor"] + D["floor"] and r[1] not in ("wiring", "ducts") and r[0] not in ("shell", "chassis", "windows_doors"))
    return dict(kg=round(M), over_the_truck_kg=round(deck), lb=round(M * LB), margin=round(1 - M / E["cap"], 3), room_to_10pct_kg=round(E["cap"] * (1 - E["margin"]) - M), interior_kg=round(line["interior"]), hitch_lb_as_planned=round(M * E["hitch_share"]["planned"] * LB), axle_for_19pct=round(ax(E["hitch_share"]["planned"])), axle_for_17_to_21pct=[round(ax(lo)), round(ax(hi))], share_at_planned_axle=round(share(o, a), 3), parked_full_kg=round(sum(r[2] for r in full)), side_mm_to_curb=round(sum(r[2] * (r[4] - W / 2) for r in o) / M), height_m=round(sum(r[2] * r[5] for r in o) / M / 1000, 2))


def check(name, length=None):
    c = get(name, length); b = c["boxes"]; n = c["length"]; bad = []; r = dict(length=n); L0, L1 = E["length"]
    if not L0 <= n <= L1: bad.append("room length outside the trailer's range")
    U = C["under_floor"]
    for k, x in b.items():
        q = x["box"]; lo = F0 if q[4] >= D["floor"] - 1 else 0
        if x.get("outside") == "side":                       # hung outboard of the rail, clear of wheels and of the 102 mm flange
            if (q[2] < W - 221 and q[3] > 221) or q[2] < -WALL or q[3] > W + WALL or q[4] + E["floor"] < 392 or q[5] > -140 or (q[1] > E["axle"]["range"][0] - E["wheel_cover"]["reach"] and q[0] < E["axle"]["range"][1] + E["wheel_cover"]["reach"]): bad.append(f"{k} does not fit beside the rail")
            continue
        if x.get("outside") in ("rear", "roof"): continue
        if x.get("outside"):
            if q[0] < -WALL - 350 or q[5] > 787 or q[2] < 323 or q[3] > W - 323 or q[4] < U["lowest"]: bad.append(f"{k} does not fit between truck, neck and front wall")
            continue
        if q[0] < lo or q[1] > n or q[2] < 0 or q[3] > W or q[5] > H: bad.append(f"{k} leaves the room")
        if "inside" in x and any(q[i] < b[x["inside"]]["box"][i] if i % 2 == 0 else q[i] > b[x["inside"]]["box"][i] for i in range(6)): bad.append(f"{k} does not fit in {x['inside']}")
        for m, y in b.items():
            if m <= k or x.get("inside") == m or y.get("inside") == k or (x.get("mode") and y.get("mode") and x["mode"] != y["mode"]): continue
            if all(q[2 * i] < y["box"][2 * i + 1] and y["box"][2 * i] < q[2 * i + 1] for i in range(3)): bad.append(f"{k} overlaps {m}")
    # wheels, axles, rails
    A, WC, U = E["axle"], E["wheel_cover"], C["under_floor"]; w0, w1 = A["range"][0] - WC["reach"], A["range"][1] + WC["reach"]; r["wheel_zone"] = [w0, w1]; r["cut_around_wheels"] = []
    if c["door"][0] < w1 and c["door"][1] > w0: bad.append("the door is in the wheel zone")
    for k, x in b.items():
        q = x["box"]
        if 0 <= q[4] < WC["top"] and q[0] < w1 and q[1] > w0 and (q[2] < WC["inward"] or q[3] > W - WC["inward"]) and not x.get("outside"):
            (bad.append(f"{k} sits on a wheel cover") if x["kind"] in ("power", "dosing", "water", "bath") else r["cut_around_wheels"].append(k))
        if q[4] < 0 and not x.get("outside"):
            if q[2] < (W - U["rails_inside"]) / 2 + U["rail_gap"] or q[3] > (W + U["rails_inside"]) / 2 - U["rail_gap"]: bad.append(f"{k} does not fit between the rails")
            if q[4] < U["lowest"]: bad.append(f"{k} hangs too low")
            for s in (-1, 1):
                a0, a1 = A["range"][0] + s * A["gap"] / 2 - U["tube_ahead"] - U["tube"] / 2 - U["clear"], A["range"][1] + s * A["gap"] / 2 + U["tube"] / 2 + U["clear"]
                if q[0] < a1 and q[1] > a0 and q[4] < 360 + U["tube"] / 2 + 100 + U["clear"] - E["floor"]: bad.append(f"{k} is in the way of an axle tube")
    p, q = C["pack"], b["battery box"]["box"]; d = [q[2 * i + 1] - q[2 * i] - 2 * p["wall"] for i in range(3)]
    if max(d[i] // (p["size"][0] + p["plug"]) * (d[j] // p["size"][1]) for i, j in ((0, 1), (1, 0))) * ((d[2] + 5) // (p["size"][2] + 5)) < p["count"]: bad.append("the battery box is too small for the packs")
    # moving about
    room, deck = free(c, "room"), free(c, "deck"); door = (sum(c["door"]) // 2, W - 350); st = b["stairs"]["box"]; foot = (st[1] + 250, (st[2] + st[3]) // 2); lf = c["life"]
    L_ = lambda q_, g: g[(max(q_[0], F0) - F0) // G, q_[1] // G]
    r["ways_mm"] = {f"door to {k}": widest(room, door, p_) for k, p_ in lf.items() if p_[0] >= 0} | {"door to stairs": widest(room, door, foot)}
    top = (-200, (st[2] + st[3]) // 2); q = c["escape"]["deck"]; win = ((q[1] + q[2]) // 2, W - 250); r["deck_way_mm"] = widest(deck, top, win)
    if min(r["ways_mm"].values()) < LIM["way"]: bad.append(f"narrowest way {min(r['ways_mm'].values())} mm")
    if r["deck_way_mm"] < 500: bad.append(f"way on the deck {r['deck_way_mm']} mm")
    k = -F0 // G; dist = nd.distance_transform_edt(np.pad(room, 1))[1:-1, 1:-1][k:] * G; lane = np.array([max((len(z) for z in "".join("#" if o else " " for o in row).split()), default=0) * G for row in room[k:]]); u = np.arange(len(lane)) * G; seat = min([x["box"][0] for m, x in b.items() if (x.get("seat") or m == "bed") and x["box"][4] < 100 and x["box"][0] > 3000] + [n]); on = (u > st[1]) & (u < seat) & (lane > 0); on &= ~((u > n - 1240) & (c["bath_door"][0] > 3000))
    r["aisle_mm"] = dict(narrowest=int(lane[on].min()), metres_where_two_can_pass=round(float((lane[on] >= LIM["passing"]).sum()) * G / 1000, 1), metres=round(float(on.sum()) * G / 1000, 1))
    for k, x in b.items():
        if "front" in x:
            s, dep = x["front"]; q = x["box"]; o = [y["box"] for m, y in b.items() if m != k and not y.get("soft") and min(q[1], y["box"][1]) - max(q[0], y["box"][0]) > .2 * min(q[1] - q[0], 2000) * (m == "breaker panel") and y["box"][5] > 100 and 0 <= y["box"][4] < 1890]
            gap = min([z[2] - q[3] for z in o if z[2] >= q[3]] + [W - q[3]]) if s == "far" else min([q[2] - z[3] for z in o if z[3] <= q[2]] + [q[2]]); r.setdefault("free_in_front_mm", {})[k] = gap
            if gap < dep: bad.append(f"{k}: {gap} mm free in front, {dep} asked")
    n_ = st and b["stairs"]["steps"]; r["stairs"] = dict(riser=round(D["floor"] / n_), riser_range=[round(z / n_) for z in D["floor_low_high"]], tread=round((st[1] - st[0]) / (n_ - 1)), width=st[3] - st[2], headroom_on_each_step=[round(H - D["floor"] / n_ * i) for i in range(1, n_)])
    if r["stairs"]["riser_range"][1] > LIM["stair_riser"] or r["stairs"]["tread"] < 508 - 4 / 3 * r["stairs"]["riser"] or r["stairs"]["width"] < LIM["stair_width"]: bad.append("stairs too steep or narrow")
    if min(r["stairs"]["headroom_on_each_step"]) < 1880: bad.append(f"stair headroom {min(r['stairs']['headroom_on_each_step'])} mm, 1880 asked")
    q = b["bed"]["box"]; r["bed"] = dict(size=[q[1] - q[0], q[3] - q[2]], headroom_over_mattress=H - q[5]); 
    if r["bed"]["headroom_over_mattress"] < LIM["sit_up"]: bad.append("no room to sit up in bed")
    t = b["toilet"]["box"]; cy = (t[2] + t[3]) / 2; near = [z["box"] for m, z in b.items() if m != "toilet" and z["box"][0] < t[1] and z["box"][1] > t[0] and z["box"][5] > 300 and 0 <= z["box"][4] < 1000 and not z.get("outside")]
    sd = min(min([z[2] - cy for z in near if z[2] >= cy] + [W - cy]), min([cy - z[3] for z in near if z[3] <= cy] + [cy])); wl = [z["box"] for m, z in b.items() if m.startswith("bath wall")]; ft = min([abs(e - z) for e in ((t[1],) if t[0] < 500 else (t[0],)) for w_ in wl for z in w_[:2]]); r["toilet"] = dict(centre_to_side=round(sd), front=round(ft))
    if b["deck guard"]["box"][5] - D["floor"] < LIM["guard"]: bad.append("guard at the deck edge too low")
    if sd < LIM["toilet_side"] or ft < LIM["toilet_front"]: bad.append("toilet too tight")
    # two ways out
    es = {}
    for k, (f, u0, u1) in c["escape"].items():
        g = next(z for z in c["glass"] if z[0] == f and z[1] <= u0 and z[2] >= u1 or z[0] == f and z[1] == u0); base = D["floor"] if "deck" in k else 0; fr = 2 * E["window_frame"]; es[k] = dict(width=min(g[2], u1) - max(g[1], u0) - fr, height=g[4] - g[3] - fr, sill=g[3] + fr // 2 - base, drop_m=round((E["floor"] + g[3] + fr // 2) / 1000, 2))
        if es[k]["sill"] > LIM["escape_sill"] or es[k]["width"] < LIM["escape_width"] or es[k]["height"] < LIM["escape_height"] or es[k]["width"] * es[k]["height"] < LIM["escape_m2"] * 1e6: bad.append(f"escape window at the {k} too small or high")
    r["escape"] = es; r["machine_can_leave"] = machine_out(c)
    if not r["machine_can_leave"]: bad.append("the dosing machine cannot be taken out")
    # wall left standing between and beside openings
    Sx = E["strips"]
    for f in ("south", "far", "front", "rear"):
        g = sorted([z[1:3] for z in c["glass"] if z[0] == f] + ([c["door"]] if f == "far" else [])); gap = [b_[0] - a_[1] for a_, b_ in zip(g, g[1:])]; side = f in ("south", "far")
        if gap and min(gap) < Sx["between_openings"]: bad.append(f"only {min(gap)} mm of wall between openings, {f}")
        ends = [abs(e) for z in g for e in z] if side else []; edge = [e for z in g for e in (z[0] - (F0 if side else 0), (n if side else W) - z[1])]
        if ends and min(ends) < Sx["to_step_corner"]: bad.append(f"opening {min(ends)} mm from the step corner, {f}")
        if edge and min(edge) < Sx["to_end_corner"]: bad.append(f"opening {min(edge)} mm from the end corner, {f}")
    # garden, glass, water, storage
    a = lambda f: sum((g[2] - g[1]) * (g[4] - g[3]) for g in c["glass"] if f(g[0])) / 1e6; s = c["skylight"]; r["glass_m2"] = dict(sun=round(a(lambda f: f == "south"), 2), other=round(a(lambda f: f != "south"), 2), sky=round((s[1] - s[0]) * (s[3] - s[2]) / 1e6, 2))
    for k, m in (("sun", "south_glass"), ("other", "other_glass"), ("sky", "skylight")):
        if abs(r["glass_m2"][k] - v("sun", m)) > .06: bad.append(f"{k} glass {r['glass_m2'][k]} m2")
    vi, tr = c["vines"], c["trays"]; sh = b["stacked shelves"]; q = sh["box"]; one = (q[1] - q[0]) * (q[3] - q[2] - 40) / 1e6; gr = r["growing_m2"] = dict(sun_wall=round((vi[1] - vi[0]) * (vi[4] - vi[3]) / 1e6, 2), root_trays=round((tr[1] - tr[0]) * (tr[3] - tr[2]) / 1e6, 2), shelves=round((sh["tiers"] - 1) * one, 2), microgreens=round(one, 2))
    for k, z in gr.items():
        if z < P["garden"]["zones"][k]["area"]["value"] - .011: bad.append(f"{k} only {z} m2")
    p = b["power bay"]; q, h, m = p["box"], p["open"], b["dosing machine"]["box"]; r["power_bay"] = dict(clear_after_lining=[q[1] - q[0] - 108, q[3] - q[2] - 90, q[5] - q[4] - 100], opening=[h[1] - h[0], h[3] - h[2]], opening_above_road_m=[round((z + E["floor"]) / 1000, 2) for z in h[2:]], over_the_machine=q[4] - m[5], strip_to_window=min([h[0] - g[2] for g in c["glass"] if g[0] == "far" and g[2] <= h[0]] + [g[1] - h[1] for g in c["glass"] if g[0] == "far" and g[1] >= h[1]] + [n - h[1]]))
    if r["power_bay"]["strip_to_window"] < Sx["between_openings"]: bad.append("power bay door too near an opening")
    if any(q[0] < C["roof"]["fan"][1] and q[1] > C["roof"]["fan"][0] for _ in "1"): bad.append("roof fan over the power bay")
    if q[1] - q[0] - 108 < 2 * 148 + 300 + 186 + 100 or q[5] - q[4] - 100 < 3 * 130 + 4 * 100: bad.append("fuses and three small controllers do not fit on the back wall of the power bay")
    if q[1] - q[0] - 108 < 2 * 148 + 580 or q[3] - q[2] - 90 < 277 + 200 or q[5] - q[4] - 100 < 578 + 200: bad.append("power bay too small for two inverters on its side walls and 580 of back wall")
    s = c["skylight"]; r["roof"] = roof(c)
    fl = (n * W - F0 * W) / 1e6; r["floor_m2"] = round(fl, 1); r["garden_floor_share"] = round(sum((x["box"][1] - x["box"][0]) * (x["box"][3] - x["box"][2]) for x in b.values() if x["kind"] == "garden" and not x.get("later")) / 1e6 / fl, 3)
    for k, x in b.items():
        if x.get("liters"):
            q = x["box"]; vol = (q[1] - q[0] - 20) * (q[3] - q[2] - 20) * (q[5] - q[4] - 20) / 1e6
            if vol < x["liters"] / .95: bad.append(f"{k} holds only {vol:.0f} L")
    r["storage_m3"] = round(sum(x["store"] * np.prod([(x["box"][2 * i + 1] - x["box"][2 * i]) / 1000 for i in range(3)]) for x in b.values() if "store" in x), 2)
    r["seen_from"] = {k: seen(c, p_) for k, p_ in c["sit"].items()}; r["seats"] = c["seats"]
    # daily walks, m: bed to bath at night, kitchen to table
    S = (np.array(foot), np.array(top)); dst = lambda p_, q_: (np.linalg.norm(np.subtract(p_, q_)) if (p_[0] >= 0) == (q_[0] >= 0) else (np.linalg.norm(np.subtract(p_ if p_[0] >= 0 else q_, S[0])) + 1300 + np.linalg.norm(np.subtract(q_ if p_[0] >= 0 else p_, S[1])))) / 1000
    r["walk_m"] = {"bed to bath": round(float(dst(lf["sleep"], lf["bath"])), 1), "kitchen to table": round(float(dst(lf["cook"], lf["eat"])), 1)}; r["steps_climbed"] = {"bed to bath": 5 * ((lf["sleep"][0] < 0) != (lf["bath"][0] < 0)), "kitchen to table": 5 * ((lf["cook"][0] < 0) != (lf["eat"][0] < 0))}
    r["weight"] = weight(c); w = r["weight"]; w["kg_heavy_chassis"] = w["kg"] + 286
    if w["over_the_truck_kg"] > E["deck_limit_kg"]: bad.append(f"{w['over_the_truck_kg']} kg travels over the truck, {E['deck_limit_kg']} allowed")
    if w["room_to_10pct_kg"] < 0: bad.append(f"{-w['room_to_10pct_kg']} kg over the 10% margin")
    if not (A["range"][0] <= w["axle_for_19pct"] <= A["range"][1]): r["note"] = "axles for 19% stand outside the trailer's present range"
    r["score"] = round(sum(C["score_weights"][k] * z for k, z in C["scores"][name].items()) / 100, 2); r["misses"] = bad; return r


COL = dict(living="#c9b79c", garden="#7fb069", water="#5aa9e6", power="#e07a5f", dosing="#9b72cf", bath="#b8c4cc", climate="#d9d9d9", wall="#444444", stairs="#a9896a", rail="#444444")


def draw(R):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle as Rc, Patch
    fig, axs = plt.subplots(len(R), 1, figsize=(14.5, 4.6 * len(R)), squeeze=False)
    for a, k in zip(axs[:, 0], R):
        c = get(k); n = c["length"]; T = WALL; a.add_patch(Rc((F0 - T, -T), n - F0 + 2 * T, W + 2 * T, fc="#666")); a.add_patch(Rc((F0, 0), -F0, W, fc="#eef3f8")); a.add_patch(Rc((0, 0), n, W, fc="white")); a.plot([0, 0], [0, W], color="#333", lw=2.5)
        for m, x in sorted(c["boxes"].items(), key=lambda t: t[1]["box"][5]):
            q = x["box"]
            if x["kind"] == "climate" or q[5] <= 0 or x.get("outside") or x.get("later") or m in ("garden tanks", "drinking water", "water treatment", "wall cupboards", "shelf over the window", "shelf over the bath", "bedroom curtain") or "inside" in x or (m == "catch tank"): continue
            a.add_patch(Rc((q[0], q[2]), q[1] - q[0], q[3] - q[2], fc=COL[x["kind"]], ec="#333", lw=.8, alpha=.5 if x.get("soft") else .95))
            if x["kind"] not in ("wall", "rail") and m != "dosing machine": a.text((q[0] + q[1]) / 2, (q[2] + q[3]) / 2, m.replace(", ", ",\n").replace("power bay", "power bay above\ndosing machine"), ha="center", va="center", fontsize=8, rotation=90 if q[1] - q[0] < 520 else 0)
        s = c["boxes"]["stairs"]["box"]
        for i in range(1, 4): a.plot([s[0] + i * (s[1] - s[0]) / 4] * 2, s[2:4], color="#333", lw=.7)
        a.annotate("", (s[0] + 60, s[2] + 90), (s[1] - 60, s[2] + 90), arrowprops=dict(arrowstyle="->"))
        for g in c["glass"]:
            u0, u1 = g[1:3]; q = {"south": (u0, -T, u1 - u0, T), "far": (u0, W, u1 - u0, T), "front": (F0 - T, u0, T, u1 - u0), "rear": (n, u0, T, u1 - u0)}[g[0]]; a.add_patch(Rc(q[:2], *q[2:], fc="#bfe8ff", ec="#1f7ab8"))
        s = c["skylight"]; a.add_patch(Rc((s[0], s[2]), s[1] - s[0], s[3] - s[2], fill=False, ec="#d08c00", ls=":", lw=2)); d = c["door"]; a.add_patch(Rc((d[0], W), d[1] - d[0], T, fc="white", ec="#333")); a.text(sum(d) / 2, W + T + 40, "door", ha="center", fontsize=8)
        for m in ("battery box", "treated greywater", "waste tank"): q = c["boxes"][m]["box"]; a.add_patch(Rc((q[0], q[2]), q[1] - q[0], q[3] - q[2], fill=False, ec=COL[c["boxes"][m]["kind"]], ls="-.", lw=1.2))
        for t in (-450, 450):
            for y in (0, W - 230): a.add_patch(Rc((E["axle"]["planned"] + t - 395, y), 790, 230, fill=False, ec="black", lw=1, hatch="....", alpha=.35))
        a.text(F0 / 2, W + T + 40, "deck over the truck, 1.06 m higher", ha="center", fontsize=8); a.set_xlim(F0 - 250, 6350); a.set_ylim(-260, W + 330); a.set_aspect("equal"); a.axis("off"); a.set_title(f"{k}: {c['idea']}", loc="left", fontsize=10.5, fontweight="bold")
    axs[-1, 0].legend(handles=[Patch(fc=COL[k], label=t) for k, t in (("living", "living"), ("stairs", "stairs with storage"), ("garden", "garden"), ("dosing", "dosing machine"), ("power", "power (dash-dot: under the floor)"), ("water", "water (dash-dot: under the floor)"), ("bath", "bath"))] + [Patch(fc="none", ec="#d08c00", ls=":", label="skylight"), Patch(fc="none", ec="black", hatch="....", label="wheels below")], ncol=5, loc="upper center", bbox_to_anchor=(.5, -.02), frameon=False, fontsize=9)
    fig.text(.02, .004, "Truck at the left, sun side at the bottom. Concept only: places are ASSUMED proposals, the trailer is provisional.", fontsize=8, color="#666"); fig.tight_layout(); return fig


def bigger_tanks():
    """Do the larger tanks of the water study fit in the chosen plan? Volume, neighbours, wheels, rails and axle tubes."""
    b = get(CHOSEN)["boxes"]; A, U, out = E["axle"], C["under_floor"], {}; w0, w1 = A["range"][0] - E["wheel_cover"]["reach"], A["range"][1] + E["wheel_cover"]["reach"]
    for k, t in C["bigger_tanks"].items():
        vol = sum((p[1] - p[0] - 20) * (p[3] - p[2] - 20) * (p[5] - p[4] - (20 if i == 0 else 10)) for i, p in enumerate(t["parts"])) / 1e6; bad = [] if vol >= t["liters"] / .95 else [f"holds only {vol:.0f} L"]
        for p in t["parts"]:
            bad += [f"overlaps {m}" for m, x in b.items() if m not in t["instead_of"] and "inside" not in x and all(p[2 * i] < x["box"][2 * i + 1] and x["box"][2 * i] < p[2 * i + 1] for i in range(3))]
            if p[4] >= 0 and p[4] < E["wheel_cover"]["top"] and p[0] < w1 and p[1] > w0 and p[2] < E["wheel_cover"]["inward"]: bad.append("sits on a wheel cover")
            if p[4] < 0 and (p[2] < (W - U["rails_inside"]) / 2 + U["rail_gap"] or p[3] > (W + U["rails_inside"]) / 2 - U["rail_gap"] or p[4] < U["lowest"]): bad.append("does not fit between the rails")
            for s in (-1, 1):
                if p[4] < 0 and p[0] < A["range"][1] + s * A["gap"] / 2 + 55 and p[1] > A["range"][0] + s * A["gap"] / 2 - 205 and p[4] < 515 - E["floor"]: bad.append("is in the way of an axle tube")
        out[k] = dict(liters=t["liters"], holds=round(vol), misses=bad)
    return out


def roof(c):
    """Do six panels lie on this roof beside the skylight? Smallest gaps, mm, after 10 mm between panels."""
    q = C["roof"]; l, w = q["panel"]; s = c["skylight"]; m = q["skylight_margin"]; box = {k: (x - l / 2, x + l / 2, y - w / 2, y + w / 2) for k, (x, y) in q["centres"].items()}; x0, x1, y0, y1 = F0 - WALL, c["length"] + WALL, -WALL, W + WALL; bad = []
    edge = min(min(b[0] - x0, x1 - b[1], b[2] - y0, y1 - b[3]) for b in box.values()); v = list(box.items())
    for i, (k, a) in enumerate(v):
        for g, b in v[i + 1:] + [("skylight", (s[0] - m, s[1] + m, s[2] - m, s[3] + m)), ("fan", (*q["fan"], 1163, 2256))]:
            if a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3]: bad.append(f"{k} on {g}")
    if edge < q["edge"]: bad.append(f"only {edge:.0f} mm to the roof edge")
    return dict(panels_drawn=len(box), to_roof_edge_mm=round(edge), misses=bad)


def cad_blocks():
    """[name, block, box in mm, kg, state] of the chosen plan, for the drawing. x from the truck-end wall of the lower room, y from the sun side, z from the lower floor, all inside faces."""
    c = get(CHOSEN); n = c["length"]; out = []; num = {}; T = WALL; T_ = {k: sum(x["kg"].values()) if "kg" in x else 0 for k, x in c["boxes"].items()}
    def add(code, name, q, kg, st): num[code] = num.get(code, 0) + 1; out.append([f"TH01-{C['cad_names'][code] if code in C['cad_names'] else code}", name, *q, round(kg, 1), st])
    for k, x in c["boxes"].items(): add(k, k, x["box"], T_[k], "reserved, not fitted" if x.get("later") else "leaves fold up at work" if k == "table" else "always")
    m = {r[1]: r[2] for r in masses(c)}
    for g in c["glass"]:
        u = (g[1], g[2]); q = dict(south=(*u, -T, 0), far=(*u, W, W + T), front=(F0 - T, F0, *u), rear=(n, n + T, *u))[g[0]]; add("window", f"window {g[0]} {g[1]}", (*q, g[3], g[4]), m[f"window {g[0]} {g[1]}"], "always")
    s, d = c["skylight"], c["door"]; add("skylight", "skylight", (*s, H, H + 122), m["skylight"], "always"); add("door", "door", (*d, W, W + T, 0, 2000), m["door"], "always"); l, w = C["roof"]["panel"]
    for k, (x, y) in C["roof"]["centres"].items(): add("roof panel", f"roof panel {k}", (x - l // 2, x + l // 2, y - w // 2, y + w // 2, H + 150, H + 185), m.get(f"roof panel {k}", 0), "always" if f"roof panel {k}" in m else "reserved, not fitted")
    seen_ = {}
    for r in out: seen_[r[0]] = seen_.get(r[0], 0) + 1; r[0] += f"-{seen_[r[0]]:04d}-A"
    return out


def section(name):
    """Cut along the house, looking at the far side: the way through, the stairs, heads and eyes."""
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle as Rc, Ellipse, Polygon
    c = get(name); n = c["length"]; b = c["boxes"]; T = WALL; Z = D["floor"]; r0 = -E["floor"]; fig, a = plt.subplots(figsize=(15, 6.4)); R = lambda q, **k: a.add_patch(Rc((q[0], q[2]), q[1] - q[0], q[3] - q[2], **k))
    R((F0 - T, n + T, H, H + 122), fc="#666"); R((F0 - T, F0, Z - 276, H), fc="#666"); R((n, n + T, -140, H), fc="#666"); R((0, n + T, -140, 0), fc="#666"); R((-T, 0, -140, Z), fc="#666"); R((F0, 0, Z - 276, Z), fc="#888"); R((0, n, 0, H), fc="#fbfaf6"); R((F0, 0, Z, H), fc="#fbfaf6"); s = c["skylight"]; R((s[0], s[1], H, H + 122), fc="#bfe8ff", ec="#d08c00")
    for k, x in sorted(b.items(), key=lambda t: t[1]["kind"] == "stairs"):
        q = x["box"]
        if "inside" in x or q[2] < 600 and q[3] < 1000 and q[5] > 0 and not x.get("outside") and k not in ("bed", "clothes shelf") or x["kind"] in ("wall", "stairs", "bath") and q[5] > 0 or k in ("bedroom curtain", "shelf over the bath"): continue
        R((q[0], q[1], q[4], q[5]), fc="none" if x.get("later") else COL[x["kind"]], ec="#333", lw=.8, ls=":" if x.get("later") else "-", alpha=.9)
        if q[1] - q[0] > 420 and q[5] - q[4] > 120: a.text((q[0] + q[1]) / 2, (q[4] + q[5]) / 2, k.replace("wall cupboards", "cupboards"), ha="center", va="center", fontsize=8)
    q = b["stairs"]["box"]; m = b["stairs"]["steps"]; w = (q[1] - q[0]) / (m - 1); a.add_patch(Polygon([(q[0], 0), (q[1], 0)] + [p for i in range(1, m) for p in ((q[1] - (i - 1) * w, Z / m * i), (q[1] - i * w, Z / m * i))], fc=COL["stairs"], ec="#333"))
    for g in c["glass"]:
        if g[0] == "far": R((g[1], g[2], g[3], g[4]), fc="#d8f0ff", ec="#1f7ab8", zorder=0.9 if False else 2)
        if g[0] in ("front", "rear"): R((F0 - T, F0, g[3], g[4]) if g[0] == "front" else (n, n + T, g[3], g[4]), fc="#bfe8ff", ec="#1f7ab8")
    d = c["door"]; R((d[0], d[1], 0, 2000), fc="#efe6d6", ec="#333", ls="--"); a.text(sum(d) / 2, 1150, "door", ha="center", fontsize=8)
    def person(x, z, h, sit=False):
        o = dict(fc="#3b4a54", alpha=.8, zorder=9); top = z + h; a.add_patch(Ellipse((x, top - 115), 165, 230, **o)); R((x - 130, x + 130, z + (0 if sit else .47 * h), top - 260), **o)
        if not sit: R((x - 95, x + 95, z, z + .47 * h), **o)
        a.text(x, top + 25, f"{h} mm" + (" seated" if sit else ""), ha="center", fontsize=7.5, zorder=10)
    person(1630, 0, 1870); person(3300, 0, 1525); person(-2250, b["bed"]["box"][5] if b["bed"]["box"][0] < 0 else Z + 200, 977, True); person(n - 260, 460, 977, True)
    for t in (-450, 450): a.add_patch(Ellipse((E["axle"]["planned"] + t, r0 + 388), 776, 776, fc="#222", zorder=1.5))
    R((0, n, -445, -140), fc="none", ec="#777"); R((E["pin"] - 50, E["pin"] + 50, 1050 + r0, Z - 276), fc="#777"); a.axhline(r0, color="#444", lw=1.5); a.text(-1450, 330, "truck bed below", ha="center", fontsize=8, color="#555")
    for x, z0, z1, t in ((-1150, Z, H, "1,377"), (2300, 0, H, "2,440"), (-60, 0, Z, "1,063")): a.annotate("", (x, z0), (x, z1), arrowprops=dict(arrowstyle="<->", color="#a33"), zorder=11); a.text(x + 30, (z0 + z1) / 2, t, color="#a33", fontsize=8, zorder=11)
    a.set_xlim(F0 - 250, n + 300); a.set_ylim(r0 - 60, H + 260); a.set_aspect("equal"); a.axis("off"); a.set_title(f"{name}: cut along the house, looking at the door side", loc="left", fontweight="bold"); fig.text(.02, .02, "People: tall man (95 of 100 are shorter) and short woman (5 of 100 are shorter), sizes from ANSUR II. Places ASSUMED.", fontsize=8, color="#666"); fig.tight_layout(); return fig


if __name__ == "__main__":
    R = {k: check(k) for k in C["concepts"]}
    for k, r in R.items():
        print(f"\n{k}")
        for a, b in r.items(): print("  ", a, b)
    R["bigger tanks later"] = bigger_tanks(); print("\nbigger tanks later", R["bigger tanks later"])
    (HERE / "results.json").write_text(json.dumps(R, indent=1, default=float) + "\n", encoding="utf-8", newline="\n"); draw({k: R[k] for k in C["concepts"]}).savefig(HERE / "plans.png", dpi=120, facecolor="white"); section(CHOSEN).savefig(HERE / "section.png", dpi=120, facecolor="white")
    with (HERE / "masses.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow("concept,budget_line,item,kg,room_x_mm,y_mm,above_road_mm,length_mm".split(",")); [w.writerow([k, *q[:2], round(q[2], 1), *[z if isinstance(z, str) else round(z) for z in q[3:]]]) for k in C["concepts"] for q in masses(get(k))]
    with (HERE / "cad_blocks.csv").open("w", encoding="utf-8", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow("part,block,x0,x1,y0,y1,z0,z1,kg,state".split(",")); w.writerows(cad_blocks())
