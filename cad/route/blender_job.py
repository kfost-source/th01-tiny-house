# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Runs inside Blender. Builds the visual twin from the master's meshes, saves it, opens it again and measures what was saved. Started by build.py.
Scripted transform: millimeters to meters, same origin and axes. TH01_FAULT plants one fault in the saved file, for prove.py."""
import json, os, re, sys, traceback
from pathlib import Path
import bpy, numpy as np
from mathutils import Matrix
W = Path(os.environ["TH01_JOB"]); BL = Path(os.environ["TH01_BLEND"]); OUT = Path(os.environ.get("TH01_BL_OUT", W / "bl.json")); FAULT = os.environ.get("TH01_FAULT", "")
job = json.loads((W / "job.json").read_text(encoding="utf-8")); fc = json.loads((W / "fc.json").read_text())


def m4(m):
    a = np.eye(4); a[:3] = m; a[:3, 3] /= 1000; return Matrix(a.tolist())


def coll(name, parent):
    c = bpy.data.collections.get(name)
    if not c: c = bpy.data.collections.new(name); parent.children.link(c)
    return c


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.unit_settings.system = "METRIC"; sc.unit_settings.length_unit = "MILLIMETERS"; sc["JobID"] = job["id"]; sc["Notice"] = job.get("notice", "")
    root = coll("TH01", sc.collection); ifs = coll("TH01 interfaces", sc.collection); coll("TH01 visual only", sc.collection); mass = {r["name"]: r["mass_property"] for r in fc["parts"]}
    for q in job["parts"]:
        z = np.load(W / "mesh" / f"{q['number']}.npz"); me = bpy.data.meshes.new(q["number"]); me.from_pydata((z["v"] / 1000).tolist(), [], z["f"].tolist()); me.update()
        f, k = q["props"]["FinishID"], q["look"]; mt = bpy.data.materials.get(f)
        if not mt:
            mt = bpy.data.materials.new(f); mt.use_nodes = True; mt.diffuse_color = (*k["color"], 1); n = next(x for x in mt.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
            n.inputs["Base Color"].default_value = (*k["color"], 1); n.inputs["Roughness"].default_value = k["roughness"]; n.inputs["Metallic"].default_value = k["metallic"]; mt["MaterialID"] = k["material"]
        me.materials.append(mt); c = coll(f"TH01-{q['system']}-{q['assembly']}", coll(f"TH01-{q['system']}", root))
        for i, m in enumerate(q["at"]):
            if m is None: continue
            nm = q["number"] + (f"#{i + 1}" if i else ""); o = bpy.data.objects.new(nm, me); o.matrix_world = m4(m); c.objects.link(o)
            for a, b in q["props"].items(): o[a] = b
            o["MassKg"] = mass[q["number"]]
            for a, v in q["points"].items():
                e = bpy.data.objects.new(f"IF {nm} {a}", None); e.empty_display_size = .02; e.matrix_world = m4(m) @ Matrix.Translation([x / 1000 for x in v]); e["Interface"] = f"{nm}|{a}"; ifs.objects.link(e)


def scrub():
    """Blender writes the owner's folders into the saved file. Blank them, same length, before the file can be published."""
    import zstandard
    d = zstandard.ZstdDecompressor().stream_reader(BL.read_bytes(), read_across_frames=True).read(); home = os.path.basename(os.path.expanduser("~")).encode()
    d = re.sub(rb"(?i)(?:[a-z]:[\\/]+users|/home|/users)[\\/][^\0]*", lambda m: b"\0" * len(m[0]), d)
    if len(home) > 3 and home.lower() in d.lower(): raise RuntimeError("a private folder name is still in the .blend file")
    BL.write_bytes(zstandard.ZstdCompressor(level=9).compress(d))


def fault():
    o = bpy.data.objects; b = o["TH01-CHA-FRM-9001-A"]; flap = o["TH01-SHL-WIN-9001-A"]
    if FAULT == "renamed": flap.name = "TH01-SHL-WIN-9001-B"
    elif FAULT == "missing": o.remove(flap)
    elif FAULT == "duplicated": x = flap.copy(); flap.users_collection[0].objects.link(x)
    elif FAULT == "scaled 0.3%": flap.scale = (1.003, 1, 1)
    elif FAULT == "open mesh":
        import bmesh; bm = bmesh.new(); bm.from_mesh(flap.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.faces[0]], context="FACES_ONLY"); bm.to_mesh(flap.data); bm.free()
    elif FAULT == "moved 1 mm": b.location.y += .001
    elif FAULT == "mirrored": flap.matrix_world = flap.matrix_world @ Matrix.Diagonal((1, -1, 1, 1))
    elif FAULT == "extra piece":
        import bmesh; bm = bmesh.new(); bm.from_mesh(flap.data); bmesh.ops.create_cube(bm, size=.004, matrix=Matrix.Translation((.2, .0015, .1))); bm.to_mesh(flap.data); bm.free()
    elif FAULT == "hole moved, marker right":
        import math
        for v in b.data.vertices:
            if math.hypot(v.co.y - .038, v.co.z) < .0066: v.co.y += .001
    elif FAULT == "wrong assembly": bpy.data.collections["TH01-SHL-WLL"].objects.link(flap); bpy.data.collections["TH01-SHL-WIN"].objects.unlink(flap)
    elif FAULT == "wrong mass": flap["MassKg"] = flap["MassKg"] * 1.02
    elif FAULT == "wrong units": bpy.context.view_layer.update(); [setattr(x, "matrix_world", Matrix.Scale(1.001, 4) @ x.matrix_world) for x in o]
    elif FAULT: raise ValueError(FAULT)


def measure(o):
    me = o.data; n = len(me.vertices); v = np.empty(n * 3); me.vertices.foreach_get("co", v); M = np.array(o.matrix_world); v = (v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]) * 1000
    me.calc_loop_triangles(); t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get("vertices", t); t = t.reshape(-1, 3)
    a, b, c = (v[t[:, i]] - v.mean(0) for i in range(3)); d = np.einsum("ij,ij->i", a, np.cross(b, c)) / 6; vol = d.sum()
    e = np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]); k = set(map(tuple, e.tolist())); closed = len(k) == len(e) and all((y, x) in k for x, y in k)      # every edge used once in each direction
    lo, hi = v.min(0), v.max(0); up = list(range(n))
    def top(i):
        while up[i] != i: up[i] = up[up[i]]; i = up[i]
        return i
    for x, y in k: up[top(x)] = top(y)
    return dict(name=o.name, volume=float(vol), cg=(v.mean(0) + ((a + b + c) * d[:, None]).sum(0) / 4 / vol).tolist() if vol else [0, 0, 0], box=[*lo.tolist(), *hi.tolist()], closed=bool(closed and vol > 0), solids=1, shells=len({top(i) for i in range(n)}), assembly=[c.name for c in o.users_collection], triangles=len(t), vertices=v.tolist(),
                props={k: o.get(k) for k in job["parts"][0]["props"]}, mass_property=o.get("MassKg"))


def picture():
    """Flat view along a slanted direction, for the overlay. The camera goes to JSON so that the edges of the other models can be drawn with it."""
    sc = bpy.context.scene; pts = np.array([r["box"][:3] for r in res["parts"]] + [r["box"][3:] for r in res["parts"]]) / 1000; mid = (pts.min(0) + pts.max(0)) / 2; size = float(np.linalg.norm(pts.max(0) - pts.min(0)))
    from mathutils import Vector
    look = Vector((.55, -.75, -.40)).normalized(); cam = bpy.data.objects.new("overlay", bpy.data.cameras.new("overlay")); sc.collection.objects.link(cam); cam.data.type = "ORTHO"; cam.data.ortho_scale = size * 1.05; cam.data.clip_end = 1000
    q = look.to_track_quat("-Z", "Y"); cam.matrix_world = Matrix.Translation(Vector(mid) - look * (size + 5)) @ q.to_matrix().to_4x4(); sc.camera = cam; sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.color_type = "MATERIAL"
    sc.render.resolution_x = sc.render.resolution_y = 1600; sc.render.film_transparent = True; sc.render.filepath = str(W / "blender_view.png"); bpy.ops.render.render(write_still=True)
    R = np.array(q.to_matrix()); (W / "camera.json").write_text(json.dumps(dict(right=R[:, 0].tolist(), up=R[:, 1].tolist(), mid=(mid * 1000).tolist(), span=size * 1050)))


try:
    build(); fault() if FAULT else None; BL.parent.mkdir(parents=True, exist_ok=True); bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=str(BL), compress=True); scrub()
    bpy.ops.wm.open_mainfile(filepath=str(BL)); vis = {o.name for o in bpy.data.collections["TH01 visual only"].all_objects}
    res = dict(tool="Blender " + bpy.app.version_string, job=bpy.context.scene["JobID"], parts=[measure(o) for o in bpy.data.objects if o.type == "MESH" and o.name not in vis], points={o["Interface"]: [x * 1000 for x in o.matrix_world.translation] for o in bpy.data.objects if "Interface" in o})
    if not FAULT: picture()
    OUT.write_text(json.dumps(res))
except Exception: OUT.with_suffix(".err").write_text(traceback.format_exc()); print(traceback.format_exc()); sys.exit(1)
