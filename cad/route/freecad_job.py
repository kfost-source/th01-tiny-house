# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Runs inside FreeCAD (freecadcmd). Builds the master from job.json, saves it, opens it again and measures what was saved.
Then: clash check in every state, STEP AP242, meshes for Blender, edges for the overlay picture. Started by build.py."""
import json, os, sys, traceback
from pathlib import Path
import FreeCAD as App, Part
W = Path(os.environ["TH01_JOB"]); FC = Path(os.environ["TH01_FCSTD"]); STEP = Path(os.environ["TH01_STEP"])
DETAIL = {"light": (1.0, 0.25), "normal": (0.1, 0.12), "full": (0.03, 0.06)}[os.environ.get("TH01_DETAIL", "normal")]      # largest gap in mm, largest turn in rad
mat = lambda m: App.Matrix(*m[0], *m[1], *m[2], 0, 0, 0, 1)
vec = lambda v: [v.x, v.y, v.z]


def load(q):
    """The part's shape in its own axes. build123d stores a moved box as shape plus place; FreeCAD would drop that place when the part is positioned, so it is worked into the geometry here."""
    sh = Part.Shape(); sh.importBrep(str(W / q["brep"])); sh = sh.Solids[0]; m = sh.Placement.Matrix; sh = sh.copy(); sh.Placement = App.Placement(); return sh.transformShape(m, True) or sh


def measure(sh):
    b = sh.optimalBoundingBox(False, False); corners, centers = [], []; seam = []
    for e in sh.Edges:
        (seam if e.isClosed() else corners).extend(vec(v.Point) for v in e.Vertexes)
        if not e.Degenerated and isinstance(e.Curve, Part.Circle): centers.append(vec(e.Curve.Center))
    uniq = lambda q: [list(t) for t in sorted({tuple(round(c, 6) for c in v) for v in q})]
    return dict(volume=sh.Volume, cg=vec(sh.CenterOfMass), box=[b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax], solids=len(sh.Solids), shells=len(sh.Shells), closed=bool(sh.isValid() and all(s.isClosed() for s in sh.Shells)), corners=uniq(corners), centers=uniq(centers), seam=uniq(seam))


def build(job):
    d = App.newDocument("th01"); d.addProperty("App::PropertyString", "JobID", "TH01"); d.JobID = job["id"]
    d.License, d.LicenseURL = "CERN-OHL-S-2.0", "https://ohwr.org/cern_ohl_s_v2.txt"      # DEC-051; FreeCAD presets "All rights reserved"
    d.Comment = job.get("notice", "")
    root = d.addObject("App::Part", "TH01"); root.Label = f"TH01 job {job['id']}"; nodes = {}
    def node(sy, asm):
        if sy not in nodes: nodes[sy] = d.addObject("App::Part", sy); nodes[sy].Label = f"TH01-{sy}"; root.addObject(nodes[sy])
        k = sy + asm
        if k not in nodes: nodes[k] = d.addObject("App::Part", k); nodes[k].Label = f"TH01-{sy}-{asm}"; nodes[sy].addObject(nodes[k])
        return nodes[k]
    ifs = d.addObject("App::DocumentObjectGroup", "Interfaces")
    for q in job["parts"]:
        sh = load(q); g = node(q["system"], q["assembly"]); base = None
        for i, m in enumerate(q["at"]):
            if m is None: continue
            pl = App.Placement(mat(m)); lab = q["number"] + (f"#{i + 1}" if i else ""); safe = lab.replace("-", "_").replace("#", "_n")
            if base is None:
                o = base = d.addObject("Part::Feature", safe); o.Shape = sh
                for k, v in q["props"].items(): o.addProperty("App::PropertyString", k, "TH01"); setattr(o, k, v)
                o.addProperty("App::PropertyFloat", "MassKg", "TH01"); o.MassKg = q["mass"] if q["mass"] is not None else sh.Volume * 1e-9 * q["density"]
            else: o = d.addObject("App::Link", safe); o.LinkedObject = base
            o.Placement = pl; o.Label = lab; g.addObject(o)
            for k, v in q["points"].items():
                x = d.addObject("Part::Feature", "IF"); x.Shape = Part.Vertex(pl.multVec(App.Vector(*v))); x.addProperty("App::PropertyString", "Interface", "TH01"); x.Interface = f"{lab}|{k}"; x.Label = f"IF {lab} {k}"; ifs.addObject(x)
    d.recompute(); FC.parent.mkdir(parents=True, exist_ok=True); d.saveAs(str(FC)); App.closeDocument(d.Name)


def line(e):
    """Points along an edge for the overlay picture only. A few very short curved edges cannot be divided; their two ends will do."""
    try: return [vec(x) for x in (e.discretize(2) if isinstance(e.Curve, Part.Line) else e.discretize(40))]
    except (Part.OCCError, TypeError): return [vec(v.Point) for v in (e.Vertexes[0], e.Vertexes[-1])]


def leaves(d):
    return [o for o in d.Objects if o.TypeId in ("Part::Feature", "App::Link") and not hasattr(o, "Interface")]


def clashes(job, local):
    """Shared volume of every pair whose boxes touch, in every state and at every step of every move. check.py decides what is a clash."""
    out = []; boxes = {}; by = {}; views = [(s, s, None, None) for s in job["states"]] + [(f"{k} {n + 1}/{len(st)}", b, q["number"], at) for q in job["parts"] for k, (b, st) in q["moves"].items() for n, at in enumerate(st)]
    for label, st, moving, there in views:
        S = []
        for q in job["parts"]:
            for i, m in enumerate(there if q["number"] == moving else q["states"].get(st, q["at"])):
                if m is None: continue
                n = q["number"] + (f"#{i + 1}" if i else ""); s = local[q["number"]].copy(); s.Placement = App.Placement(mat(m))
                S.append((n, q["number"], s, s.optimalBoundingBox(False, False), m))
        b = App.BoundBox()
        for x in S: b.add(x[3])
        boxes[label] = [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]; S.sort(key=lambda x: x[3].XMin)
        for i, (n, a, s, bb, m) in enumerate(S):
            for n2, a2, s2, b2, m2 in S[i + 1:]:
                if b2.XMin >= bb.XMax: break
                if min(bb.YMax, b2.YMax) <= max(bb.YMin, b2.YMin) or min(bb.ZMax, b2.ZMax) <= max(bb.ZMin, b2.ZMin): continue
                key = json.dumps([n, m, n2, m2])
                if key not in by: by[key] = s.common(s2).Volume
                v = by[key]
                if v > .01: out.append(dict(state=label, a=n, b=n2, mm3=v))
    return out, boxes, len(by)


def main():
    job = json.loads((W / "job.json").read_text(encoding="utf-8")); build(job)
    d = App.openDocument(str(FC)); L = leaves(d); shapes = {}; inst = []
    for o in L:
        s = Part.getShape(o); r = measure(s); r["name"] = o.Label; src = o.LinkedObject if o.TypeId == "App::Link" else o
        r["props"] = {k: getattr(src, k) for k in job["parts"][0]["props"]}; r["mass_property"] = src.MassKg; shapes[o.Label] = s; inst.append(r)
    pts = {o.Interface: vec(o.Shape.Vertexes[0].Point) for o in d.Objects if hasattr(o, "Interface")}
    local = {}
    for q in job["parts"]:
        n = next((o for o in L if o.TypeId == "Part::Feature" and o.PartNumber == q["number"]), None)
        if n: s = n.Shape.copy(); s.Placement = App.Placement()
        local[q["number"]] = s if n else load(q)
    bad, boxes, tried = clashes(job, local)
    import Import; STEP.parent.mkdir(parents=True, exist_ok=True); Import.export([d.getObject("TH01")], str(STEP))
    import MeshPart, numpy as np
    (W / "mesh").mkdir(exist_ok=True); edges = {}; points = {}
    for q in job["parts"]:
        m = MeshPart.meshFromShape(Shape=local[q["number"]], LinearDeflection=DETAIL[0], AngularDeflection=DETAIL[1], Relative=False); v, f = m.Topology
        np.savez(W / "mesh" / f"{q['number']}.npz", v=np.array([vec(x) for x in v], float), f=np.array(f, int)); points[q["number"]] = [vec(x) for x in v]
    for n, s in shapes.items(): edges[n] = [line(e) for e in s.Edges]
    (W / "edges_fc.json").write_text(json.dumps(edges))
    (W / "fc.json").write_text(json.dumps(dict(tool="FreeCAD " + ".".join(App.Version()[:3]), job=d.JobID, detail=DETAIL, parts=inst, points=pts, mesh=points, clashes=bad, pairs=tried, boxes=boxes), indent=1))


try: main()
except Exception: (W / "fc.err").write_text(traceback.format_exc()); print(traceback.format_exc())
