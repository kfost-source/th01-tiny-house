# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Full version of the Nutrient Dosing Machine at its place in the house: copies of the machine project's own matched FreeCAD and Blender files, every part as it is, moved as one piece.

python cad/route/dosing_machine_full.py FOLDER        FOLDER is the machine's repository. It is only read. TH01_PLAN may name another plan file
Writes _scratch/cad/dosing_machine_full/: the two files, places.json of each and summary.txt. They are large and can be made again, so they are not in the repository. Design: Copyright 2026 Kurt Foster, CERN-OHL-P-2.0; its licence and notices are copied beside them.
The same file runs a second time inside FreeCAD, which only reads, and inside Blender, which moves and saves.
"""
import json, os, sys
from pathlib import Path
SRC, OUT, NAME = "v3/cad/matched-pair/NDM-V3_machine", Path(os.environ.get("TH01_FULL", ".")), "dosing_machine_full"


def in_freecad():
    import FreeCAD as App
    d = App.openDocument(str(OUT / f"{NAME}.FCStd")); root = d.getObject("Machine"); r = {}; todo = []
    for g in root.Group:
        for o in g.Group:
            m = root.Placement.toMatrix() * g.Placement.toMatrix() * o.Placement.toMatrix(); r[o.Label] = [list(m.A)[4 * i:4 * i + 4] for i in range(3)]
            if o.TypeId == "App::Link": s = o.LinkedObject.Shape.copy(); s.Placement = App.Placement(m); todo.append(s)
            else: c = m.multVec(App.Vector()); r[o.Label] = [[c.x], [c.y], [c.z]]      # the picture on the screen: the two files keep its zero point in different places, so its middle is compared
    ends = lambda b: [b.XMin, b.YMin, b.ZMin, -b.XMax, -b.YMax, -b.ZMax]; rough = [ends(s.BoundBox) for s in todo]; best = [9e9] * 6
    for k in range(6):                                                              # exact boxes only for shapes whose rough box, which is never smaller, reaches past the best so far
        for i in sorted(range(len(todo)), key=lambda i: rough[i][k]):
            if rough[i][k] >= best[k]: break
            best = [min(x, y) for x, y in zip(best, ends(todo[i].optimalBoundingBox(False, False)))]
    (OUT / "freecad.json").write_text(json.dumps(dict(places=r, box=best[:3] + [-v for v in best[3:]], tool=".".join(App.Version()[:3]))))


def in_blender():
    import bpy; from mathutils import Matrix, Vector
    m = json.loads(os.environ["TH01_MATRIX"]); bpy.ops.wm.open_mainfile(filepath=os.environ["TH01_BLEND"]); top = bpy.data.collections["NDM Version 3"]
    e = bpy.data.objects.new("Place in the house", None); top.objects.link(e); own = [o for o in top.all_objects if o is not e and o.parent is None]
    for o in own: o.parent = e; o.matrix_parent_inverse = Matrix()
    e.matrix_world = Matrix([[*q[:3], q[3] / 1000] for q in m] + [[0, 0, 0, 1]]); bpy.context.view_layer.update(); r, lo, hi = {}, [9e9] * 3, [-9e9] * 3; dg = bpy.context.evaluated_depsgraph_get()
    for o in top.all_objects:
        if o is e: continue
        r[o.name] = [[*q[:3], q[3] * 1000] for q in o.matrix_world][:3]
        import numpy as np; v = np.empty(len(o.data.vertices) * 3, "f4"); o.data.vertices.foreach_get("co", v); w = np.array(o.matrix_world); q = (v.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]) * 1000
        if 'picture' in o.name: r[o.name] = [[float(c)] for c in (q.min(0) + q.max(0)) / 2]; continue
        lo, hi = [min(a, float(b)) for a, b in zip(lo, q.min(0))], [max(a, float(b)) for a, b in zip(hi, q.max(0))]
    bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=str(OUT / f"{NAME}.blend"), compress=True); (OUT / "blender.json").write_text(json.dumps(dict(places=r, box=lo + hi, tool=bpy.app.version_string)))


def move_freecad(src, dst, place):
    """Only the place of the one object that holds the whole machine is changed, in the file's own text. FreeCAD without its window would drop all colors when saving."""
    import re, zipfile
    with zipfile.ZipFile(src) as a, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as z:
        for i in a.infolist():
            b = a.read(i)
            if i.filename == "Document.xml":
                t = b.decode("utf-8"); s = t.index('<Object name="Machine"', t.index("<ObjectData")); e = t.index("</Object>", s); part = t[s:e]
                new, n = re.subn(r'(<Property name="Placement"[^>]*>\s*)<PropertyPlacement [^>]*/>', lambda m: m[1] + place, part)
                if n != 1: raise SystemExit("the machine's file is built in another way than expected")
                b = (t[:s] + new + t[e:]).encode("utf-8")
            z.writestr(i, b)


def main():
    import shutil, subprocess
    sys.path.insert(0, str(Path(__file__).resolve().parent)); from models import dosing_machine as DM; from spec import ROOT
    src = Path(sys.argv[1]).resolve(); out = ROOT / "_scratch/cad" / NAME; out.mkdir(parents=True, exist_ok=True); b, said = DM.block(); L = DM.origin(b); p = L.position; t = L.wrapped.Transformation()
    m = [[t.Value(i, j) for j in range(1, 5)] for i in range(1, 4)]; h = t.GetRotation(); import math; n = math.sqrt(h.X() ** 2 + h.Y() ** 2 + h.Z() ** 2); ax = [v / n for v in (h.X(), h.Y(), h.Z())] if n > 1e-12 else [0, 0, 1]
    place = f'<PropertyPlacement Px="{p.X:.10f}" Py="{p.Y:.10f}" Pz="{p.Z:.10f}" Q0="{h.X():.16f}" Q1="{h.Y():.16f}" Q2="{h.Z():.16f}" Q3="{h.W():.16f}" A="{2 * math.atan2(n, h.W()):.16f}" Ox="{ax[0]:.16f}" Oy="{ax[1]:.16f}" Oz="{ax[2]:.16f}"/>'
    for f in ("freecad.json", "blender.json", "summary.txt"): (out / f).unlink(missing_ok=True)
    move_freecad(src / f"{SRC}.FCStd", out / f"{NAME}.FCStd", place)
    for f in src.glob("LICEN*"): shutil.copy(f, out) if f.is_file() else None
    env = {**os.environ, "TH01_FULL": str(out), "TH01_MATRIX": json.dumps(m), "TH01_BLEND": str(src / f"{SRC}.blend")}
    for n, c in (("freecad", [os.environ["TOOL_FREECADCMD"], __file__]), ("blender", [os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", __file__])):      # one after the other, to spare memory
        r = subprocess.run(c, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=1200); (out / f"{n}.log").write_text(r.stdout + r.stderr, encoding="utf-8")
        if not (out / f"{n}.json").exists(): raise SystemExit(f"{n} did not finish:\n" + (r.stdout + r.stderr)[-1500:])
    f, g = (json.loads((out / f"{n}.json").read_text()) for n in ("freecad", "blender")); both = set(f["places"]) & set(g["places"])
    flat = lambda q: [v for r in q for v in r]; far = max(max(abs(a - c) for a, c in zip(flat(f["places"][k]), flat(g["places"][k]))) for k in both); gap = [round(a - c, 2) for a, c in zip(f["box"], g["box"])]
    light = [min(b[0], b[1]), min(b[2], b[3]), b[4], max(b[0], b[1]), max(b[2], b[3]), b[5]]; ok = len(both) == len(f["places"]) == len(g["places"]) and far < .01 and max(map(abs, gap)) < .3
    s = [f"place from {said}: {b}", f"FreeCAD {f['tool']}: {len(f['places'])} objects, Blender {g['tool']}: {len(g['places'])}, in both {len(both)}", f"largest difference in place or turn: {far:.5f} (limit 0.01 mm)", f"outside in FreeCAD {[round(v, 1) for v in f['box']]}, Blender differs by {gap} mm (limit 0.3)",
         f"past the plan's block: {[round(v, 1) for v in (light[0] - f['box'][0], light[1] - f['box'][1], light[2] - f['box'][2], f['box'][3] - light[3], f['box'][4] - light[4], f['box'][5] - light[5])]} mm (more than 0 is outside; x0 y0 z0 x1 y1 z1)", "RESULT: " + ("MATCH" if ok else "NO MATCH")]
    (out / "summary.txt").write_text("\n".join(s) + "\n", encoding="utf-8", newline="\n"); print("\n".join(s)); sys.exit(not ok)


if "bpy" in sys.modules: in_blender()
elif "FreeCAD" in sys.modules: in_freecad()
elif __name__ == "__main__": main()
