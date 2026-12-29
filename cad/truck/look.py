# SPDX-License-Identifier: GPL-3.0-or-later
"""Paint, glass and lamps for the built truck, and the pictures with the house coupled. No part is moved or reshaped: the points of every mesh are compared before and after.

python cad/truck/look.py dress                       gives _scratch/cad/th01-truck-concept/out/blender/th01-truck-concept.blend its materials and true surface directions
python cad/truck/look.py shots HOUSE.blend OUTFOLDER [name ...] [--samples 96]      renders; the house file is only read
"""
import json, math, os, shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; JOB = H.parents[1] / "_scratch/cad/th01-truck-concept"; BL = Path(os.environ.get("TH01_TRUCK_BLEND", JOB / "out/blender/th01-truck-concept.blend"))
SHOTS = {  # camera, target, lens, turn of the truck in degrees, place
    "front-left": ((-10.6, -6.2, 1.75), (.3, 0, 1.55), 34, 0, "road"), "side": ((.9, -17.5, 1.6), (.9, 0, 1.75), 36, 0, "road"), "coupling": ((-.75, -3.9, 2.35), (.15, 0, 1.45), 32, 0, "road"),
    "rear-right": ((5.6, 6.0, 2.6), (-1.4, 0, 1.0), 33, 0, "alone"), "front-alone": ((-9.4, -4.4, 1.35), (-2.0, 0, .92), 48, 0, "alone"), "mount": ((1.9, -1.35, 2.45), (.12, .02, .98), 40, 0, "alone"), "turn-90": ((-7.6, -8.6, 5.2), (.8, 1.2, 1.0), 34, 90, "yard"), "cab": ((-1.05, .02, 1.60), (-2.45, -.12, 1.18), 19, 0, "alone")}


def corner_normals(shape, v, f):
    """The direction of the CAD surface at every corner of every triangle. Each point is laid back on the CAD faces near it; a triangle belongs to the face that carries all three of its points."""
    import numpy as np
    from scipy.spatial import cKDTree
    from nanocct.BRep import BRep_Tool
    from nanocct.BRepLProp import BRepLProp_SLProps
    from nanocct.BRepAdaptor import BRepAdaptor_Surface
    from nanocct.ShapeAnalysis import ShapeAnalysis_Surface
    from nanocct.gp import gp_Pnt
    from light import facemesh
    F = shape.faces(); P, _, _, tag = facemesh(shape, .6, .12, True); surf = getattr(BRep_Tool, "Surface_s", None) or BRep_Tool.Surface; S = [(ShapeAnalysis_Surface(surf(q.wrapped)), BRepAdaptor_Surface(q.wrapped)) for q in F]
    near = cKDTree(P).query(v, k=min(10, len(P)))[1].reshape(len(v), -1); at = []
    for p, i in zip(v, near):
        d = {}; g = gp_Pnt(*map(float, p))
        for k in dict.fromkeys(tag[i].tolist()):
            a, b = S[k]; uv = a.ValueOfUV(g, 1e-3)
            if a.Gap() > .02: continue
            q = BRepLProp_SLProps(b, uv.X(), uv.Y(), 1, 1e-6)
            if q.IsNormalDefined(): n = q.Normal(); d[k] = (n.X(), n.Y(), n.Z())
        at.append(d)
    c = v[f]; flat = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); flat /= np.maximum(np.linalg.norm(flat, axis=1), 1e-12)[:, None]; out = np.repeat(flat[:, None], 3, 1); lost = 0
    for t, (x, y, z) in enumerate(f):
        both = at[x].keys() & at[y].keys() & at[z].keys(); best = max(((abs(sum(np.dot(at[m][k], flat[t]) for m in (x, y, z))), k) for k in both), default=(0, None))
        if best[0] < 2.4: lost += 1; continue
        for m, w in enumerate((x, y, z)): n = np.array(at[w][best[1]]); out[t, m] = n if n @ flat[t] > 0 else -n
    return out, lost


def directions():
    import numpy as np
    from build123d import import_brep
    from concurrent.futures import ProcessPoolExecutor
    job = json.loads((JOB / "job.json").read_text(encoding="utf-8")); d = JOB / "normals"; d.mkdir(exist_ok=True); L = sorted((q["number"] for q in job["parts"]), key=lambda n: -(JOB / "mesh" / f"{n}.npz").stat().st_size)
    with ProcessPoolExecutor(5) as ex: r = list(ex.map(one_part, L))
    print(f"surface directions: {sum(a for a, _ in r)} triangles, {sum(b for _, b in r)} kept flat")


def one_part(n):
    import numpy as np
    from build123d import import_brep
    z = np.load(JOB / "mesh" / f"{n}.npz"); (JOB / "normals" / f"{n}.npy").unlink(missing_ok=True)
    if len(z["f"]) > 90000: return 0, 0          # the hidden inner body and the tread: Blender's own smoothing will do
    o, lost = corner_normals(import_brep(str(JOB / f"{n}.brep")).solids()[0], z["v"], z["f"]); np.save(JOB / "normals" / f"{n}.npy", o.astype("f4")); return len(o), lost


def main():
    a = sys.argv[1:]; todo = dict(do=a[0])
    if a[0] == "release":          # only a passed build whose Blender file has been dressed after it
        out = JOB / "out"; s = (out / "parity/th01-truck-concept/summary.txt"); assert "RESULT: PASS" in s.read_text(encoding="utf-8"), "the build did not pass"; assert BL.stat().st_mtime > s.stat().st_mtime, "run look.py dress first"
        for f in [q for d in ("freecad", "step", "blender", "parity") for q in (out / d).rglob("th01-truck-concept*") if q.suffix in (".FCStd", ".step", ".blend")] + list(s.parent.iterdir()): d = H.parent / f.relative_to(out); d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(f, d); print("copied", d.relative_to(H.parent).as_posix(), round(d.stat().st_size / 1e6, 1), "MB")
        return
    if a[0] == "dress":
        import yaml; "--keep" in a or directions(); todo["looks"] = yaml.safe_load((H / "finishes_t.yaml").read_text(encoding="utf-8"))
    else: n = int(a[a.index("--samples") + 1]) if "--samples" in a else 96; names = [x for x in a[3:] if x in SHOTS] or list(SHOTS); todo.update(house=str(Path(a[1]).resolve()), out=str(Path(a[2]).resolve()), names=names, samples=n); Path(a[2]).mkdir(parents=True, exist_ok=True)
    p = subprocess.run([os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", __file__], env={**os.environ, "TH01_LOOK": json.dumps(todo)}, capture_output=True, text=True, encoding="utf-8", errors="replace"); (JOB / f"look-{a[0]}.log").write_text(p.stdout + p.stderr, encoding="utf-8")
    if "LOOK DONE" not in p.stdout: raise SystemExit((p.stdout + p.stderr)[-3000:])
    print("\n".join(x for x in p.stdout.splitlines() if x.startswith("LOOK")))
    if a[0] == "dress": print(round(BL.stat().st_size / 1e6, 1), "MB")
    else:
        from PIL import Image, ImageDraw, ImageFont
        for k in todo["names"]:
            f = Path(a[2]) / f"{k}.png"; im = Image.open(f).convert("RGB"); h = im.height // 36; bar = Image.new("RGB", (im.width, im.height + 2 * h), (246, 244, 238)); bar.paste(im, (0, 0)); ImageDraw.Draw(bar).text((h // 2, im.height + h // 2), "Concept: a future truck rated for this load. Today's R1T may not tow this house. Our own drawing, not the maker's model. Design draft.", fill=(40, 40, 40), font=ImageFont.load_default(size=int(h * .82))); bar.save(f)


def blender():
    import bpy, numpy as np
    from mathutils import Matrix, Vector
    T = json.loads(os.environ["TH01_LOOK"]); bpy.ops.wm.open_mainfile(filepath=str(BL)); sc = bpy.context.scene
    if T["do"] == "dress":
        pts = lambda: {o.name: (hash(np.array([c for v in o.data.vertices for c in v.co], "f4").tobytes()), len(o.data.polygons), tuple(map(tuple, o.matrix_world))) for o in bpy.data.objects if o.type == "MESH"}
        before = pts()
        for m in bpy.data.materials:
            k = T["looks"].get(m.name.replace("FIN-TRK-", ""))
            if not k: continue
            m.use_nodes = True; n = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); s = n.inputs; s["Base Color"].default_value = (*k["color"], 1); s["Roughness"].default_value = k["roughness"]; s["Metallic"].default_value = k["metallic"]; s["Coat Weight"].default_value = k.get("coat", 0); s["Coat Roughness"].default_value = .04
            if "glow" in k: s["Emission Color"].default_value = (*k["color"], 1); s["Emission Strength"].default_value = k["glow"]
            if "see" in k:          # thin tinted glass: light passes straight, the surface mirrors a little
                t = m.node_tree; [t.nodes.remove(x) for x in list(t.nodes) if x.type in ("BSDF_TRANSPARENT", "BSDF_GLOSSY", "MIX_SHADER", "FRESNEL", "NEW_GEOMETRY", "MAP_RANGE")]; a, b, mix, fr = (t.nodes.new("ShaderNode" + x) for x in ("BsdfTransparent", "BsdfGlossy", "MixShader", "Fresnel")); a.inputs[0].default_value = (*[c * k["see"] / max(k["color"]) for c in k["color"]], 1); b.inputs["Roughness"].default_value = .01; fr.inputs[0].default_value = 1.6
                geo, way = t.nodes.new("ShaderNodeNewGeometry"), t.nodes.new("ShaderNodeMapRange"); way.inputs["To Min"].default_value = 1.6; way.inputs["To Max"].default_value = 1 / 1.6; t.links.new(geo.outputs["Backfacing"], way.inputs["Value"]); t.links.new(way.outputs["Result"], fr.inputs[0])          # the light passes straight, so the inner face must not mirror it back
                t.links.new(fr.outputs[0], mix.inputs[0]); t.links.new(a.outputs[0], mix.inputs[1]); t.links.new(b.outputs[0], mix.inputs[2]); t.links.new(mix.outputs[0], next(x for x in t.nodes if x.type == "OUTPUT_MATERIAL").inputs[0]); m.diffuse_color = (*k["color"], .35)
        for me in {o.data for o in bpy.data.objects if o.type == "MESH"}:
            f = JOB / "normals" / f"{me.name}.npy"
            if not f.exists(): me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(30))
            if f.exists(): N = np.load(f).reshape(-1, 3); me.shade_smooth(); assert len(N) == len(me.loops), me.name; me.normals_split_custom_set(N.tolist())
        same = before == pts(); print("LOOK every point, face and place unchanged:", same, len(before), "objects"); assert same
        bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=str(BL), compress=True); sys.path.insert(0, str(H.parent / "route")); from dress import scrub; scrub(BL); print("LOOK private folders blanked"); print("LOOK DONE"); return
    # ---- pictures
    truck = [o for o in bpy.data.objects if o.type == "MESH"]; moves = {q["number"] for q in json.loads((JOB / "job.json").read_text(encoding="utf-8"))["parts"] if "yard place" in q["states"]}; start = {o.name: o.matrix_world.copy() for o in truck}
    [setattr(o, "hide_render", True) for o in bpy.data.objects if o.type != "MESH"]; house = []
    if any(SHOTS[n][4] != "alone" for n in T["names"]):
        with bpy.data.libraries.load(T["house"], link=False) as (src, dst): dst.objects = [n for n in src.objects if n.startswith("TH01-")]
        c = bpy.data.collections.new("house"); sc.collection.children.link(c); house = [o for o in dst.objects if o and o.type == "MESH"]; [c.objects.link(o) for o in house]; print("LOOK house objects", len(house))
        for me in {o.data for o in house}: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(30))
        for m in {s.material for o in house for s in o.material_slots if s.material}:
            if "GLASS" in m.name and m.node_tree: n = next((x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"), None); n and (setattr(n.inputs["Base Color"], "default_value", (.05, .07, .07, 1)), setattr(n.inputs["Roughness"], "default_value", .03), setattr(n.inputs["Transmission Weight"], "default_value", 0))
    if T["samples"] <= 8: sc.render.engine = "BLENDER_EEVEE"
    else: sc.render.engine = "CYCLES"; sc.cycles.samples = T["samples"]; sc.cycles.use_denoising = True; sc.cycles.device = "CPU"; sc.render.threads_mode = "FIXED"; sc.render.threads = 6; sc.cycles.max_bounces = 7
    w = bpy.data.worlds.new("sky"); sc.world = w; w.use_nodes = True; t = w.node_tree; sky = t.nodes.new("ShaderNodeTexSky"); bg = next(x for x in t.nodes if x.type == "BACKGROUND")
    sky.sun_elevation = math.radians(34); sky.sun_rotation = math.radians(-125); sky.sun_size = math.radians(2.5); sky.sun_intensity = .5; t.links.new(sky.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .085
    g = bpy.data.meshes.new("ground"); R = 3000; g.from_pydata([(-R, -R, 0), (R, -R, 0), (R, R, 0), (-R, R, 0)], [], [(0, 1, 2, 3)]); go = bpy.data.objects.new("ground", g); sc.collection.objects.link(go); m = bpy.data.materials.new("ground"); m.use_nodes = True; t = m.node_tree; n = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"); n.inputs["Roughness"].default_value = .9; tex = t.nodes.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value = 260; tex.inputs["Detail"].default_value = 8; ramp = t.nodes.new("ShaderNodeValToRGB"); e = ramp.color_ramp.elements; e[0].position, e[1].position = .3, .7; e[0].color, e[1].color = (.13, .13, .13, 1), (.24, .235, .23, 1); co = t.nodes.new("ShaderNodeTexCoord"); t.links.new(co.outputs["Object"], tex.inputs["Vector"]); tex.inputs["Scale"].default_value = 60; t.links.new(tex.outputs[0], ramp.inputs[0]); t.links.new(ramp.outputs[0], n.inputs["Base Color"]); g.materials.append(m)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_width = 36; cam.data.clip_start = .05; cam.data.clip_end = 500; sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = 0
    for k in T["names"]:
        p, to, lens, turn, place = SHOTS[k]
        for o in truck: o.matrix_world = Matrix.Rotation(math.radians(turn), 4, "Z") @ (Matrix.Translation((-.430, 0, 0)) if place == "yard" and o.name.split("#")[0] not in moves else Matrix()) @ start[o.name]
        for o in house: o.hide_render = place == "alone"
        cam.location = p; cam.rotation_euler = (Vector(to) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens; sc.render.filepath = str(Path(T["out"]) / f"{k}.png"); bpy.ops.render.render(write_still=True); print("LOOK", k, flush=True)
    print("LOOK DONE")


if __name__ == "__main__": blender() if "TH01_LOOK" in os.environ else main()
