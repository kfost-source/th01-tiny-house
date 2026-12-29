# SPDX-License-Identifier: GPL-3.0-or-later
"""Garden plumbing against the dosing machine and against the boxes of the floor plan; falls, litres and the machine's outlets. TH01_PLAN may name the plan file.   python cad/route/garden_pipes_fit.py
A box of the plan is a space kept for something, so an overlap there can be meant. Every one is printed."""
import os, sys
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build123d import Location  # noqa: E402
from models import dosing_machine as DM, garden_pipes as G  # noqa: E402
from spec import HERE  # noqa: E402
OWN = {"garden tanks", "garden tanks 2", "can for rejected batches", "stacked shelves", "root trays, vines above", "dosing machine"}      # meant for these very parts, or compared part by part


def shared(a, b):
    r = a.intersect(b); r = [] if r is None else r if isinstance(r, (list, tuple)) else [r]; return sum(getattr(q, "volume", 0) for q in r)


def near(a, b): return all(getattr(a.min, k) < getattr(b.max, k) and getattr(b.min, k) < getattr(a.max, k) for k in "XYZ")


b, said = DM.block(); home = DM.origin(b); S = [(n, w, s, s.bounding_box()) for n, w, s, *_ in G.shapes()]; bad = 0; print("place of the machine from", said, b)
out = home * Location((934.2, 175, 372)); o = G.D["outlet"]; e = out.position; gap = max(abs(e.X - o["x"]), abs(e.Y - G.D["feeds"]["root"]["y"]), abs(e.Z - o["z"])); print(f"outlet 2 is {gap:.2f} mm from where the pipes begin"); bad += gap > .5
for q in DM.D["parts"]:
    s0 = DM.shape(q)
    for c in q.get("copies", [[0, 0, 0]]):
        m = s0.moved(home * Location(tuple(c))); mb = m.bounding_box()
        for n, w, s, sb in S:
            if near(sb, mb) and (v := shared(s, m)) > 1: print(f"MACHINE  {n} {w} / {q['n']} {q['name']}: {v:.0f} mm3"); bad += 1
print("overlaps with the machine:", bad)
f = Path(os.environ.get("TH01_PLAN") or HERE / "plans/gooseneck-7400.yaml")
if f.exists():
    for q in yaml.safe_load(f.read_text(encoding="utf-8"))["blocks"]:
        if q["name"] in OWN: continue
        for x in q["boxes"]:
            m = G.box((x[0], x[2], x[4]), (x[1], x[3], x[5])); mb = m.bounding_box(); hit = [(n, w, v) for n, w, s, sb in S if near(sb, mb) and (v := shared(s, m)) > 1]
            for n, w, v in hit: print(f"PLAN  {n} {w} / {q['name']}: {v:.0f} mm3")
else: print("no plan file: not compared with the plan's blocks")
g = G.D["rings"]; keep = []
for n in G.D["tanks"]:
    q = G.D["tanks"][n]["box"]; w, h = g["strap"]
    for x in g[n]: keep += [(f"floor ring at x {x}, y {g['y']}", G.hole(x, g["y"], g["r"], 0, 60)), (f"strap over the {n} tank at x {x}", G.box((x - w / 2, q[1], q[5] + G.D["lid"]), (x + w / 2, g["y"], q[5] + G.D["lid"] + h)))]
free = 0
for k, m in keep:
    mb = m.bounding_box()
    for n, w, s, sb in S:
        if near(sb, mb) and (v := shared(s, m)) > 1: print(f"RING  {n} {w} / {k}: {v:.0f} mm3"); free += 1
print("overlaps with floor rings and straps:", free); bad += free
if (HERE / "models/garden_rack.py").exists():
    import spec; from models import garden_rack  # noqa: E702
    hits = 0; cut = G.D["trays"]["leaf"][0]      # the rack's first tray has to begin here: 40 mm shorter than it is drawn there
    for q in garden_rack.model(spec.load()).parts:
        for l in (a if a is not None else b for a, b in zip(q.at, q.states.get("home", q.at))):
            m = l * q.shape; mb = m.bounding_box()
            for n, w, s, sb in S:
                if not near(sb, mb): continue
                r = s.intersect(m); r = [] if r is None else r if isinstance(r, (list, tuple)) else [r]; v = sum(getattr(i, "volume", 0) for i in r)
                if v < 1: continue
                first = max(i.bounding_box().max.X for i in r) <= cut and q.number[5:12] == "GRW-SHV" and q.number[13:15] == "30"; hits += not first
                print(f"RACK{' (part of the first tray that goes)' if first else ''}  {n} {w} / {q.number} {q.description}: {v:.0f} mm3")
    print("overlaps with the rack, first tray shortened:", hits); bad += hits
else: print("RACK NOT RUN: models/garden_rack.py is not in this branch")
for n, q in G.D["tanks"].items(): b1 = q["box"]; print(f"{n}: overflow at {q['litres']} L with pumps stopped, so fill to at most {q['litres'] - q['flight']} L while they pulse, {q['litres'] - q['steady']} in a long run; z {G.level(n):.0f}, {b1[5] - G.level(n):.0f} mm of air under the lid; full {((b1[3]-b1[0]-10)*(b1[4]-b1[1]-10)*(b1[5]-b1[2]-5))/1e6:.1f} L")
for n in ("near", "far"):
    p = next(v for k, v in G.lines().items() if k == f"return {n}")[4]; r = [(((a[0]-c[0])**2+(a[1]-c[1])**2)**.5, a[2]-c[2]) for a, c in zip(p, p[1:])]; print(f"return {n}: least fall {min(100 * z / h for h, z in r if h > 1):.1f}%, always down {all(z >= 0 for _, z in r)}, lowest over the wheel cover (z 172) at x 2,233: {G.at(n, 2233) - 18 - 172:.0f} mm clear")
d, P = G.D["drain"], G.D["platform"]; run = ((d["edge"][0] - o["leg_x"]) ** 2 + (d["edge"][1] - d["under"][0]) ** 2) ** .5; end = d["edge"][2]
print(f"drain over the platform: falls {d['under'][1] - end} mm on {run:.0f} mm, {100 * (d['under'][1] - end) / run:.1f}%; above the platform {end - 6.35 - P['top']:.0f} mm at its lowest; on a floor 3% off level still {100 * (d['under'][1] - end) / run - 3:.1f}%")
q = G.D["can"]["box"]; print(f"can holds {(q[3]-q[0]-6)*(q[4]-q[1]-6)*(q[5]-q[2]-6)/1e6:.1f} L")
print("RESULT:", "FAIL" if bad else "PASS", bad); sys.exit(bool(bad))
