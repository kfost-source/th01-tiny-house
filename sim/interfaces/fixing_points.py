# SPDX-License-Identifier: GPL-3.0-or-later
"""The list of fixing points: load on each, plate, distance to holes, corners and wheel covers.   python sim/interfaces/fixing_points.py [--write]
Reads interfaces/fixing-points.yaml, writes interfaces/fixing-points.md and .csv. CALCULATED by hand formulas from mostly ASSUMED places."""
import csv, itertools, math, sys
from pathlib import Path
import numpy as np, yaml
ROOT = Path(__file__).resolve().parents[2]; SRC = ROOT / "interfaces" / "fixing-points.yaml"; G = 9.81; SF = 1.5
CASES = [(0, 0, -4), (0, 0, 2), (-.8, 0, -1), (.5, 0, -1), (0, .5, -1), (0, -.5, -1)]      # SAF-08 as settled on 2026-12-25: g towards the rear, the door wall, up; gravity is in it: 3 g bump, 0.8 forward, 0.5 rearward, 0.5 sideways, each by itself
CASES += [(a, b, c) for a in (-.48, .3) for b in (.3, -.3) for c in (-2.8, .8)]             # and all at once at 60%
AXES = dict(sun="xz", door="xz", rear="yz", front="yz", floor="xy", deck="xy", ceiling="xy")


def solve(P, at, kg):
    """kN on the hardest point of a stiff body on equal springs, for every case of SAF-08 with 1.5 and each point open in turn. None: what is left cannot hold it."""
    P = np.array(P, float); at = np.array(at, float); worst = 0.0
    for out in [None] if len(P) < 2 else range(len(P)):
        Q = np.array([p for k, p in enumerate(P) if k != out]) - at; A = np.zeros((6, 3 * len(Q)))
        for k, (x, y, z) in enumerate(Q): A[:3, 3 * k:3 * k + 3] = np.eye(3); A[3:, 3 * k:3 * k + 3] = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]) / 1000
        for case in CASES:
            want = np.array([*(-g for g in case), 0, 0, 0]) * SF * G * kg / 1000; f = np.linalg.pinv(A) @ want
            if np.abs(A @ f - want).max() > 1e-6: return None
            worst = max(worst, np.linalg.norm(f.reshape(-1, 3), axis=1).max())
    return float(worst)


def load(i, D):
    """kN on the hardest point with one of them open. Without a place there is no lever: then only an even share, a lower bound."""
    if "kn" in i: return i["kn"]
    mates = [j for j in D["items"] if i.get("body") and j.get("body") == i["body"]] or [i]; m = next((j for j in mates if "kg" in j), None)
    if not m: return None
    if m["place"] == "open": return SF * 4 * G * m["kg"] / 1000 / max(m["count"] - 1, 1)
    return solve([whole(p, j, D) for j in mates for p in points(j)], m["at"], m["kg"])


def points(i):
    if i["wall"] == "any" or i["place"] == "open": return []
    if "pts" in i: return [tuple(p) for p in i["pts"]]
    a, b = AXES[i["wall"]]; return list(itertools.product(i[a], i[b]))


def plate(i, D): return i.get("plate") or dict(floor="floor", deck="floor", ceiling="roof").get(i["wall"], "wall")


def box(p, size): return p[0] - size[0] / 2, p[0] + size[0] / 2, p[1] - size[1] / 2, p[1] + size[1] / 2


def gap(a, b): return max(max(a[0] - b[1], b[0] - a[1]), max(a[2] - b[3], b[2] - a[3]))      # under zero: they overlap


def whole(p, i, D):
    """x, y, z of a point."""
    H = D["house"]; w = i["wall"]; a, b = p
    return dict(sun=(a, 0, b), door=(a, H["width"], b), rear=(H["length"], a, b), front=(0, a, b), floor=(a, b, 0), deck=(a, b, H["deck"]), ceiling=(a, b, H["height"]))[w]


def clashes(D):
    H = D["house"]; out = []; all_ = [(i, p, box(p, D["plates"][plate(i, D)]["size"])) for i in D["items"] for p in points(i) if "stands" not in i]
    for i, p, q in all_:
        w = i["wall"]; say = lambda t: out.append((i["n"], w, p, t))
        for h in D["holes"]:
            if h[0] == w and gap(q, h[1:5]) < 20: g = gap(q, h[1:5]); say(f"plate lies {-g:.0f} mm in the hole of the {h[5]}" if g < 0 else f"plate ends {g:.0f} mm from the hole of the {h[5]}")
        lim = dict(x=(H["nose"], H["length"]) if w in ("sun", "door", "ceiling") else (0, H["length"]) if w == "floor" else (H["nose"], 0), y=(0, H["width"]), z=(0, H["height"])); a, b = AXES[w]
        for v, lo, hi in ((lim[a], q[0], q[1]), (lim[b], q[2], q[3])):
            if lo < v[0] or hi > v[1]: say("plate reaches into the corner")
        if w == "floor" and q[1] > H["wheel_x"][0] and q[0] < H["wheel_x"][1] and (q[2] < H["wheel_y"][0] or q[3] > H["wheel_y"][1]): say("plate lies in the wheel cover, not in the floor")
        if w in ("sun", "door") and q[1] > H["wheel_x"][0] and q[0] < H["wheel_x"][1] and q[2] < H["wheel_z"]: say("behind the wheel cover")
    for (i, p, q), (j, r, s) in itertools.combinations(all_, 2):
        if i["wall"] == j["wall"] and gap(q, s) < 0 and i.get("shares") != j["n"] and j.get("shares") != i["n"] and not (i is j and "ladder" in i["n"]): out.append((i["n"], i["wall"], p, f"plate meets that of: {j['n']}" if i is not j else "its own plates meet: one longer plate"))
    return list(dict.fromkeys(out))


def table(D):
    rows = []; all_ = [(i, p, box(p, D["plates"][plate(i, D)]["size"])) for i in D["items"] for p in points(i) if "stands" not in i]; loads = {i["n"]: load(i, D) for i in D["items"] if i["place"] != "gone"}
    for k, i in enumerate(D["items"], 1):
        if i["place"] == "gone": continue      # keeps the other numbers where they are
        P = D["plates"][plate(i, D)]; f = load(i, D); n = len(points(i)) or i["count"]; a = P["kn"] if "stands" in i else allowed(i, D, all_, loads)
        rows.append(dict(id=f"FP-{k:02d}", item=i, n=n, plate=plate(i, D) if i["wall"] != "any" else "wall, if it is one", f=f, limit=a, kg=0 if "stands" in i else n * P["kg"], over=i.get("fails", False) or "stands" not in i and (f is None or a is None or f > a + 1e-9)))
    return rows


def left(steps, g):
    """Share of a plate's value that is left at g mm of free distance."""
    return float(np.interp(g, *zip(*steps)))


def allowed(i, D, all_, loads):
    """kN the worst placed plate of this thing may carry: less near a hole, and less near another plate in proportion to that plate's load (ASSUMED: a neighbour with half the load takes half of it away)."""
    P = D["plates"][plate(i, D)]; low = 1.0; own = loads[i["n"]] or 1
    if P["kn"] is None: return None
    if P.get("edge"): return P["kn"]
    for p in points(i):
        q = box(p, P["size"]); share = left(D["near"]["hole"], max(min([gap(q, h[1:5]) for h in D["holes"] if h[0] == i["wall"]], default=999), 0)); side = 1.0
        for j, o, r in all_:
            if j["wall"] == i["wall"] and not (j is i and o == p) and j.get("shares") != i["n"] and i.get("shares") != j["n"]: side = min(side, 1 - (1 - left(D["near"]["plate"], max(gap(q, r), 0))) * min(1, (loads[j["n"]] or own) / own))
        low = min(low, share * side)
    return P["kn"] * low


def text(D):
    R = table(D); C = clashes(D); f = lambda v: "**does not hold with one open**" if v is None else f"{v:.2f}"; cr = lambda v: ", ".join(f"{x:,}" for x in v)
    over = [r for r in R if r["over"]]; opened = [r for r in R if r["item"]["place"] == "open"]; n = sum(r["n"] for r in R)
    o = ["<!-- made by sim/interfaces/fixing_points.py from fixing-points.yaml, do not edit -->", "# Every fixing point in walls, floor and roof", "",
         "2026-12-28. **FIRST LIST, on paper only. Plates are glued in while the panels are made, so nothing on this list can be added later.** Loads CALCULATED by hand sums or taken from the owners' pages; plates from the shell thread, CALCULATED, not reviewed, never pulled. Places from their owners or set here, **checked one by one against floor plan 5. What later decisions withdrew or moved is corrected; the full check against house draft 12 is still to come.**", "",
         f"**{len(R)} things, {n} points, about {sum(r['kg'] for r in R):.0f} kg of plates. {len(opened)} things have no place at all, {len(over)} ask more than their plate may carry, {len(C)} plates meet a hole, a corner, a wheel cover or each other.** Do not order panels before these three lists are empty.", "",
         "x runs from the inside of the front wall to the rear, y from the sun wall to the door wall, z up from the house floor, mm. Load: kN on one point, 1.5 counted in, one neighbour open. Allowed: shell's table with a factor of 2 inside, less near a hole, and less near another plate by how hard that one is pulled.", ""]
    o += ["## Asks more than the plate may carry", "", "| | Thing | Load | Plate | Allowed |", "| --- | --- | --- | --- | --- |"] + [f"| {r['id']} | {r['item']['n']} | {f(r['f'])} | {r['plate']} | {f(r['limit']) if r['limit'] else 'no value'} |" for r in over] + ["",
          "**Three ways out, for the owners to choose:** a larger plate from shell's table; plates further apart; or, behind power bay, kitchen, hob, fridge and food drawers, **one continuous plate instead of single ones,** for which shell has no value yet. The floor under the garden has two long plates of 6 mm in Garden's drawing. **Plate 1 misses by 6 and 8% at two spots; at 8 mm, about 9 kg more, nothing misses if the middles of the bolt groups count. If the nearest bolts count, 8 mm fails too, at seven groups, the worst 10.2 kN.** Weakening by holes is not in the sum for these two plates. Loads along the floor are not in these numbers. **The ladders:** the bath holds only with the glass-fibre strip in the hole's edge; without it 0.8 kN is left of 1.55. The beds' lower bolts do not hold yet if the foot slides: **until they do, a bed ladder is not shown as a way out in that case.**", ""]
    o += ["## No place yet", "", "| | Thing | Owner | Points | Load | Why open |", "| --- | --- | --- | --- | --- | --- |"] + [f"| {r['id']} | {r['item']['n']} | {r['item']['by']} | {r['n']} | {f(r['f'])} | {r['item']['why']} |" for r in opened] + [""]
    o += ["## Plates that meet something", "", "Under 20 mm to a hole is listed: there a plate loses up to a fifth of its value, and in a hole it cannot be (shell, 06:04 UTC).", "", "| Thing | Where | What |", "| --- | --- | --- |"]; seen = {}
    for a, w, p, t in C: seen.setdefault((a, w, t), []).append(p)
    o += [f"| {a} | {w}, {' and '.join('/'.join(f'{x:,}' for x in p) for p in ps)} | {t} |" for (a, w, t), ps in seen.items()] + [""]
    B = D["battery"]; over_b = {}
    for r in R:
        for p in points(r["item"]):
            if r["item"]["wall"] == "floor" and "stands" not in r["item"] and gap(box(p, D["plates"][plate(r["item"], D)]["size"]), (*B["x"], *B["y"])) < 0: over_b.setdefault((r["id"], r["item"]["n"]), []).append("/".join(f"{c:,}" for c in p))
    o += ["## Above the battery", "", f"The battery's fire floor lies under x {B['x'][0]:,} to {B['x'][1]:,}, from rail to rail (DEC-055). **These {sum(map(len, over_b.values()))} plates are glued in from above and stay blind: no bolt, screw or drill goes through the panel here, nor within 0.6 m of it.** A bolt's length has to be fixed for it.", "", "| | Thing | x/y |", "| --- | --- | --- |"] + [f"| {a} | {b} | {', '.join(v)} |" for (a, b), v in over_b.items()] + [""]
    o += ["## The whole list", "", "| | Thing | Owner | In | x | y | z | Points | Load | Plate, allowed | Place | From |", "|" + " --- |" * 12]
    for r in R:
        i = dict(r["item"]); i.update(zip(AXES.get(i["wall"], ()), zip(*i.get("pts", [])))); v = lambda a: cr(i[a]) if a in i and i["place"] != "open" else {"sun": {"y": "0"}, "door": {"y": "2,146"}, "rear": {"x": "4,676"}, "floor": {"z": "0"}, "deck": {"z": "1,149"}, "ceiling": {"z": "2,440"}}.get(i["wall"], {}).get(a, "?")
        o.append(f"| {r['id']} | {i['n']} | {i['by']} | {'open' if i['wall'] == 'any' else i['wall']} | {v('x')} | {v('y')} | {v('z')} | {r['n']} | {f(r['f'])} | {'shared ' + str(i['stands']) if 'stands' in i else r['plate'] + ', ' + (f(r['limit']) if r['limit'] else 'no value')} | {i['place']} | {i['why']} |")
    o += ["", "## Outside: no plate and no value yet", "", "**Shell, 06:04 UTC: the standard plate glued behind the outer skin holds 2.6 kN of straight pull,** 3 kN along the wall if it acts at most 30 mm off the skin. CALCULATED, not reviewed. Places below are still open.", "", "| Thing | Owner | Where |", "| --- | --- | --- |"] + [f"| {a} | {b} | {c} |" for a, b, c in D["outside"]]
    o += ["", "## Holes that are known to be missing here", ""] + [f"- {s}." for s in D["floor_later"]]
    o += ["", "## Small things, a nut without a plate", ""] + [f"- {s}." for s in D["small"]]
    o += ["", "## How it was counted, and what is not in it", "", "- A stiff body on equal springs, SAF-08 as settled on 2026-12-25: 3 g bump, 0.8 g forward, 0.5 g rearward, 0.5 g sideways, each by itself and always with gravity (so 4 g down, 2 g up), then all together at 60%; times 1.5, each point open in turn. **The rule is passed on by the coordinator; the requirements file does not have it yet.** Loads taken from Garden's shelf page still add all three in full, the careful side. Real things bend and rest on the floor or wall, which mostly helps. **Things without a place are counted as an even share: a lower bound.** Loads taken from owners' pages follow their rules.", "- The weight list has no line of its own for the plates; a cupboard's plate takes two nuts 50 mm apart; small screw nuts, glue and the panels' foam that falls away are not counted.",
          "- **Not in it:** windows and doors (own frames), glue and bolts between house and frame (ICD-09), tanks and battery under the floor (on the frame), wall cupboards that plan 3 no longer has, " + "; ".join(D["left_out"]) + ", the outdoor unit and boxes hung on the neck.", "- Every plate is aluminium in a glass-fibre wall. **Whether one that joins hand and frame counts as live metal is for electrical** (the ladder plates do)."]
    return "\n".join(o) + "\n"


def main():
    D = yaml.safe_load(SRC.read_text(encoding="utf-8")); t = text(D)
    if "--write" in sys.argv:
        (ROOT / "interfaces" / "fixing-points.md").write_text(t, encoding="utf-8", newline="\n")
        with (ROOT / "interfaces" / "fixing-points.csv").open("w", encoding="utf-8", newline="") as h:
            w = csv.writer(h, lineterminator="\n"); w.writerow("id,thing,owner,in,x_mm,y_mm,z_mm,load_kn,plate,plate_mm,thick_mm,allowed_kn,place".split(","))
            for r in table(D):
                i, P = r["item"], D["plates"][plate(r["item"], D)]; ps = [whole(p, i, D) for p in points(i)] or [("", "", "")] * r["n"]
                own = ["shared " + str(i["stands"]), "", "", ""] if "stands" in i else [r["plate"], "x".join(map(str, P["size"])), P["thick"], P["kn"]]
                w.writerows([r["id"], i["n"], i["by"], i["wall"], *p, "" if r["f"] is None else round(r["f"], 2), *own, i["place"]] for p in ps)
    print("\n".join(t.split("\n")[2:60])); return D


if __name__ == "__main__": main()
