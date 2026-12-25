# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""The match check of section 5.6, the clash check and the mass roll-up. Pass or fail comes only from here.

compare(job, master, leg, kind) returns rows (check, part, measured, limit, ok). kind is "cad" (Onshape or STEP, tight limits) or "mesh" (Blender).
"""
import collections, csv, math
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial import cKDTree
from spec import CLASH, names
LIMITS = {"cad": dict(box=0.1, point=0.05, volume=0.001, mass=0.001, cg=1.0), "mesh": dict(box=0.5, point=0.5, volume=0.005, mass=0.0, cg=2.0)}      # section 5.3: mm, share, mm


def masses(job, leg):
    """kg of every copy, from the leg's own volume, or the typed mass of a bought item."""
    by = {n: q for n, q, _ in names(job)}
    return {r["name"]: (by[r["name"]]["mass"] if by[r["name"]]["mass"] is not None else r["volume"] * 1e-9 * by[r["name"]]["density"]) for r in leg["parts"] if r["name"] in by}


def center(job, leg):
    off = {n: q["cg_offset"][i] for n, q, i in names(job)}; m = masses(job, leg); t = sum(m.values()); rows = {r["name"]: r for r in leg["parts"]}
    return [sum(m[n] * (rows[n]["cg"][k] + off[n][k]) for n in m) / t for k in range(3)] if t else [math.nan] * 3


def pair_copies(job, fc, leg):
    """STEP carries one name for all copies of a part. Give each found solid the copy it lies nearest to; what is left over is named extra, so the count check sees it."""
    A = {r["name"]: r for r in fc["parts"]}; groups = collections.defaultdict(list); found = collections.defaultdict(list); out = []
    for n, *_ in names(job):
        if n in A: groups[n.split("#")[0]].append(n)
    for r in leg["parts"]: found[r["name"].split("#")[0]].append(r)
    for num, rs in found.items():
        want = groups.get(num, []); got = {}
        if want: i, j = linear_sum_assignment([[math.dist(r["cg"], A[n]["cg"]) for n in want] for r in rs]); got = dict(zip(i.tolist(), j.tolist()))
        out += [{**r, "name": want[got[k]] if k in got else (f"{num} extra" if want else r["name"])} for k, r in enumerate(rs)]
    return {**leg, "parts": out}


def far(a, b):
    """Largest distance from a point of a to the nearest point of b."""
    if not a: return 0.0
    return float(cKDTree(b).query(a)[0].max()) if b else math.inf


def compare(job, fc, leg, kind):
    leg = pair_copies(job, fc, leg) if kind == "cad" else leg; lim = LIMITS[kind]; rows = []; want = collections.Counter(n for n, *_ in names(job))

    def add(check, part, value, limit): rows.append((check, part, value, limit, bool(value <= limit)))      # nan fails
    add("made from the same parameters", "whole model", 0 if leg.get("job") == fc["job"] == job["id"] else 1, 0)
    for who, x in (("FreeCAD", fc), (leg["tool"], leg)):
        have = collections.Counter(r["name"] for r in x["parts"])
        for n in sorted(set(want) | set(have)):
            if want[n] != have[n]: add(f"part count, {who}: {'missing or renamed' if have[n] < want[n] else 'extra, duplicated or renamed'}", n, abs(want[n] - have[n]), 0)
    A = {r["name"]: r for r in fc["parts"]}; B = {r["name"]: r for r in leg["parts"]}; ma, mb = masses(job, fc), masses(job, leg); part = {n: q for n, q, _ in names(job)}; where = {n: i for n, _, i in names(job)}; props = {n: q["props"] for n, q in part.items()}
    for n, q in part.items():
        if n not in A or n not in B: continue
        a, b = A[n], B[n]
        for w, x in (("FreeCAD", a), (leg["tool"], b)): add(f"one closed solid, {w}", n, 0 if x["solids"] == 1 and x["closed"] else 1, 0)
        src = q["source"][where[n]]; add("source to FreeCAD volume, share", n, abs(a["volume"] / q["source_volume"] - 1), 1e-6); add("source to FreeCAD center, mm", n, math.dist(a["cg"], src["cg"]), 0.001); add("source to FreeCAD box, mm", n, max(abs(x - y) for x, y in zip(a["box"], src["box"])), 0.01)
        if "assembly" in b: add("in its assembly", n, 0 if b["assembly"] == [f"TH01-{q['system']}-{q['assembly']}"] else 1, 0)
        if "shells" in b: add("closed pieces of the mesh", n, abs(a["shells"] - b["shells"]), 0)
        add("volume, share", n, abs(b["volume"] / a["volume"] - 1), lim["volume"]); add("box, mm", n, max(abs(x - y) for x, y in zip(a["box"], b["box"])), lim["box"])
        add("part center, mm (own check)", n, math.dist(a["cg"], b["cg"]), lim["point"])
        if kind == "cad": add("mass, share", n, abs(mb[n] / ma[n] - 1), lim["mass"]); add("corners and circle centers, mm (own check)", n, max(far(a[k], b[k]) for k in ("corners", "centers")) if not (b["corners"] or b["centers"]) else max(far(x, y) for k in ("corners", "centers") for x, y in ((a[k], b[k]), (b[k], a[k]))), lim["point"])
        else:
            add("mass stored as a property, kg", n, abs((b["mass_property"] if b["mass_property"] is not None else math.nan) - ma[n]), 1e-9 + 1e-9 * ma[n]); add("corners on the mesh, mm (own check)", n, far(a["corners"] + a["seam"], b["vertices"]), lim["point"])
            m = np.array(q["at"][where[n]]); v = (np.array(fc["mesh"][q["number"]]) @ m[:, :3].T + m[:, 3]).tolist(); add("surface points both ways, mm (own check)", n, max(far(v, b["vertices"]), far(b["vertices"], v)), lim["point"])
        for w, x in ((("FreeCAD", a), (leg["tool"], b)) if "props" in b else (("FreeCAD", a),)): add(f"part properties, {w}", n, sum(x["props"].get(k) != v for k, v in props[n].items()), 0)
    for n, q, i in names(job):                       # interface points: where the parameters put them, against each program
        m = np.array(q["at"][i])
        for k, v in q["points"].items():
            w = (m[:, :3] @ v + m[:, 3]).tolist(); key = f"{n}|{k}"
            if n in A: add("interface point is on the solid, FreeCAD, mm", key, far([w], A[n]["corners"] + A[n]["centers"]), 0.001); add("interface marker, FreeCAD, mm", key, math.dist(w, fc["points"].get(key, [math.nan] * 3)), 0.001)
            if n in B: add("interface point, mm", key, far([w], B[n]["corners"] + B[n]["centers"]) if kind == "cad" else math.dist(w, leg["points"].get(key, [math.nan] * 3)), lim["point"])
    allbox = lambda x: [f(r["box"][i] for r in x["parts"]) for i, f in enumerate((min,) * 3 + (max,) * 3)] if x["parts"] else [math.nan] * 6
    add("overall box, mm", "whole model", max(abs(x - y) for x, y in zip(allbox(fc), allbox(leg))), lim["box"]); add("center of gravity, mm", "whole model", math.dist(center(job, fc), center(job, leg)), lim["cg"])
    return rows


def clash_rows(job, fc):
    """Every overlap above 1 mm3 must be planned, have the planned size, and the planned number of them must really be there in the drawn state."""
    rule = {frozenset((a, b)): (k, lo, hi) for a, b, k, lo, hi, _ in job["allow"]}; count = collections.Counter(); rows = []
    for c in fc["clashes"]:
        if c["mm3"] <= CLASH: continue
        pair = frozenset(x.split("#")[0] for x in (c["a"], c["b"])); r = rule.get(pair); where = f"{c['a']} / {c['b']} in {c['state']}"; count[pair] += c["state"] == job["states"][0]
        rows.append(("planned overlap, mm3", where, c["mm3"], r[2], r[1] <= c["mm3"] <= r[2]) if r else ("clash, mm3", where, c["mm3"], CLASH, False))
    rows += [("planned overlaps that are there", " / ".join(sorted(p)), count[p], k, count[p] == k) for p, (k, _, _) in rule.items()]
    return rows + [("places tried for clashes", f"{fc['pairs']} close pairs, {len(fc['boxes'])} views", 0, 0, True)]


def clash_count(job, fc):
    """Each state counted on its own: overlapping placed parts, and how many pairs of part numbers these are. Then how many remain when the same overlap in two states counts once."""
    q = [(x[1].rsplit(" in ", 1)) for x in clash_rows(job, fc) if x[0] == "clash, mm3"]; kinds = lambda v: len({frozenset(n.split("#")[0] for n in w.split(" / ")) for w in v})
    each = [(s, {w for w, t in q if t == s}) for s in fc["boxes"]]; once = {w for w, _ in q}
    return "; ".join(f"{s}: {len(v)} overlaps of {kinds(v)} kinds" for s, v in each) + f"; each counted once: {len(once)} of {kinds(once)} kinds"


def road_rows(job, fc, p):
    """Width, height and length in the drawn (travel) state. Only for the whole house."""
    if not job["whole_house"]: return []
    b = fc["boxes"][job["states"][0]]; L = p["limits"]; r = job["road"]; f, e = min(b[0], r["ends"][0]), max(b[3], r["ends"][1]); lo, hi = L["tongue_fraction_min"]["value"], p["layout"]["tongue_load"]["max"] / L["loaded_mass"]["value"]      # the frame is not drawn, so the ends come from the plan
    hitch = [(f"hitch share, {k}, {w}", "whole model", s, lim, ok) for k, s in r["hitch"].items() for w, lim, ok in (("least", lo, s >= lo), ("most", hi, s <= hi))]
    return [(f"travel {n}, mm", "whole model", v, L[k]["max"], v <= L[k]["max"]) for n, v, k in (("width", 2 * max(-b[1], b[4]), "travel_width"), ("height", b[5], "travel_height"), ("length, coupler to rearmost point", e - f, "overall_length"))] + hitch


def rollup(job, fc, p):
    """Mass from the drawn parts, per budget line, beside the budget. Lines with no drawn part keep their budget value in the total for the house."""
    m = masses(job, fc); by = collections.defaultdict(float); lab = collections.defaultdict(lambda: collections.defaultdict(float))
    for n, q, _ in names(job): by[q["line"]] += m[n]; lab[q["line"]][q["props"]["MassLabel"]] += m[n]
    B = {k: v["value"] for k, v in p["mass_budget"].items()}; assert set(by) <= set(B), f"budget lines unknown: {set(by) - set(B)}"
    rows = [dict(line=k, drawn_kg=round(by.get(k, 0), 3), budget_kg=B[k], labels=" ".join(f"{a} {b:.3f}" for a, b in lab[k].items()) if k in lab else "") for k in B]; drawn = sum(by.values())
    said = job.get("road", {}).get("lines", {}); B2 = {**B, **{k: x["value"] for k, x in p["load_budget"].items()}}; assert set(said) <= set(B2), f"budget lines unknown: {set(said) - set(B2)}"
    full = sum(max(by.get(k, 0), said.get(k, 0), v) for k, v in B2.items()); cap = p["limits"]["loaded_mass"]["value"]            # nothing half drawn may look light: the largest of drawn, plan and budget counts, line by line
    return dict(rows=rows, drawn=drawn, center=center(job, fc), house=full, cap=cap, ok=full <= cap or not job["whole_house"])


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(("pair", "check", "part", "measured", "limit", "verdict")); w.writerows((a, b, c, f"{v:.6g}", f"{l:.6g}", "PASS" if ok else "FAIL") for a, (b, c, v, l, ok) in rows)
