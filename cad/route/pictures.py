# SPDX-License-Identifier: GPL-3.0-or-later
"""Pictures of a house that build.py has built: outside, inside and a cut from above, with the names of the blocks.

python cad/route/pictures.py gooseneck-7400 [--state home] [--only bed,cut]        writes _scratch/cad/<plan>/pictures/*.png
For looking only: colors show what a block is for, not a material, and nothing is measured here. Eyes and views come from the plan's own places. The same file runs a second time inside Blender.
"""
import json, math, os, sys
from pathlib import Path
COLOR = dict(INT=(.62, .42, .24), GRW=(.22, .45, .16), WAT=(.13, .33, .60), CLI=(.55, .62, .66), PWR=(.80, .52, .10), BTH=(.45, .68, .68), SHL=(.86, .84, .79), CHA=(.2, .2, .22), SAF=(.7, .1, .08), CTL=(.5, .3, .6))


def views(plan):
    """name: eye, target (plan axes, mm), lens in mm, words. Cuts look straight along an axis and take away what is before the plane."""
    b = plan["body"]; L, W = b["length"], b["width"]; d = b.get("deck"); front = d["front"] if d else 0; mid = (front + L) / 2; blocks = {x["name"]: x for x in plan["blocks"]}
    door = next(o for o in plan["openings"] if o["kind"] == "door"); u = sum(door["u"]) / 2; v = dict(
        outside_door_side=([front - 3800, W + 7200, 2600], [mid + 200, W / 2, 900], 40, "from the front, door side"), outside_sun_side=([L + 3600, -7000, 2700], [mid, W / 2, 900], 40, "from the rear, sun side"),
        inside_from_the_door=([u, W - 60, 1600], [L * .72, 350, 1350], 15, "standing in the front door"), inside_from_the_table=([L - 180, W * .47, 1180], [0, W * .52, 1150], 16, "sitting at the rear window"),
        inside_hob=([L * .60, W * .47, 1600], [L * .45, W, 1300], 13, "standing in the aisle, looking at hob and front door"), inside_kitchen=([L * .62, W * .56, 1600], [L * .92, W * .92, 1150], 15, "standing in the aisle, looking at sink and refrigerator"), cut_from_above=(None, (None, None, 1600), 0, "cut 1.6 m above the lower floor"), cut_from_the_sun_side=(None, (None, 1000, None), 0, "cut along the house, seen from the sun side"))
    if d: v["inside_bed"] = ([front + 230, W * .30, d["floor"] + 870], [200, W * .80, d["floor"] + 500], 14, "sitting up in bed")
    return v


def main():
    import argparse, subprocess
    import yaml; from PIL import Image, ImageDraw, ImageFont
    import plan as PL, spec
    a = argparse.ArgumentParser(); a.add_argument("plan"); a.add_argument("--state", default="home"); a.add_argument("--only", default=""); a = a.parse_args(); P = PL.load(a.plan); W = spec.ROOT / "_scratch/cad" / P["name"]; out = W / "pictures"; out.mkdir(exist_ok=True)
    todo = {k: v for k, v in views(P).items() if not a.only or any(w in k for w in a.only.split(","))}; blend = W / "out/blender" / f"{P['name']}.blend"
    (W / "pictures.json").write_text(json.dumps(dict(views=todo, state=a.state, blend=str(blend), out=str(out), move=[-P["coupler_x"], -P["body"]["width"] / 2, P["body"]["floor_above_road"]], size=[P["ends"]["rear"] - P["ends"]["front"], P["body"]["width"]], ends=[P["ends"]["front"], P["ends"]["rear"]], width=P["body"]["width"], top=P["body"]["height"])))
    log = W / "pictures.log"; r = subprocess.run([os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", __file__], env={**os.environ, "TH01_PICTURES": str(W)}, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=3000); log.write_text(r.stdout + r.stderr, encoding="utf-8")
    if not (W / "labels.json").exists() or "PICTURES DONE" not in r.stdout: raise SystemExit("no pictures, see " + str(log))
    labels = json.loads((W / "labels.json").read_text(encoding="utf-8")); font = ImageFont.load_default(26); small = ImageFont.load_default(22)
    for k, v in todo.items():
        f = out / f"{k}.png"; im = Image.open(f).convert("RGB"); dr = ImageDraw.Draw(im, "RGBA"); taken = []
        for t, x, y in labels[k]:
            w, h = dr.textbbox((0, 0), t, font=small)[2:]; x, y = min(max(x * im.width - w / 2, 6), im.width - w - 6), min(max((1 - y) * im.height - h / 2, 6), im.height - h - 60)
            for _ in range(12):
                if not any(x < c and x + w > a_ and y < d and y + h > b for a_, b, c, d in taken): break
                y += h + 6
            taken.append((x - 5, y - 4, x + w + 5, y + h + 6)); dr.rectangle(taken[-1], fill=(255, 255, 255, 205)); dr.text((x, y), t, fill=(25, 25, 25), font=small)
        words = f"TH-01 {P['name']}, {'final' if PL.final(P) else 'TRIAL, not final'}: {v[3]}. Blocks only reserve space. Frame, wheels and truck not drawn."; dr.rectangle((0, im.height - 46, im.width, im.height), fill=(255, 255, 255, 230)); dr.text((14, im.height - 38), words, fill=(25, 25, 25), font=font); im.save(f); print(f.relative_to(spec.ROOT).as_posix())


def blender():
    import bpy; from mathutils import Matrix, Vector; from bpy_extras.object_utils import world_to_camera_view as project
    W = Path(os.environ["TH01_PICTURES"]); J = json.loads((W / "pictures.json").read_text()); job = json.loads((W / "job.json").read_text(encoding="utf-8")); (W / "labels.json").unlink(missing_ok=True); at = lambda q: Vector([(a + b) / 1000 for a, b in zip(q, J["move"])])
    bpy.ops.wm.open_mainfile(filepath=J["blend"]); sc = bpy.context.scene; parts = {q["number"]: q for q in job["parts"]}; mats, named = {}, []
    for o in [o for o in bpy.data.objects if o.type == "MESH"]:
        q = parts[o.name.split("#")[0]]; i = int(o.name.split("#")[1]) - 1 if "#" in o.name else 0; m = q["states"].get(J["state"], q["at"])[i]
        if m is None: o.hide_render = True; continue
        o.matrix_world = Matrix([[*r[:3], r[3] / 1000] for r in m] + [[0, 0, 0, 1]]); kind = o.data.materials[0].name; glass = "GLA" in kind.upper() or "glass" in str(q["look"]["material"]).lower(); space = q["props"]["FinishID"].startswith("FIN-SPACE") or q["props"]["MaterialID"] == "bought"
        c = COLOR.get(q["system"], (.5, .5, .5)) if space else tuple(q["look"]["color"]); key = "glass" if glass else str(c)
        if key not in mats:
            mt = mats[key] = bpy.data.materials.new(key); mt.use_nodes = True; n = next(x for x in mt.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); n.inputs["Base Color"].default_value = (*c, 1); n.inputs["Roughness"].default_value = .75
            if glass: n.inputs["Base Color"].default_value = (.75, .9, .95, 1); n.inputs["Alpha"].default_value = .18; n.inputs["Roughness"].default_value = .05; mt.surface_render_method = "BLENDED"
        o.data.materials.clear(); o.data.materials.append(mats[key])
        if space: named.append((o, q["props"]["Description"].split(", closed")[0]))
    bpy.context.view_layer.update(); world = sc.world or bpy.data.worlds.new("sky"); sc.world = world; world.use_nodes = True; bg = next(x for x in world.node_tree.nodes if x.type == "BACKGROUND"); bg.inputs[0].default_value = (.80, .88, .97, 1); bg.inputs[1].default_value = .75
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 3; sun.data.angle = .05; sun.rotation_euler = (.75, .25, .5); sc.collection.objects.link(sun); road = bpy.data.meshes.new("road"); road.from_pydata([(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [], [(0, 1, 2, 3)]); ro = bpy.data.objects.new("road", road); sc.collection.objects.link(ro); mt = bpy.data.materials.new("road"); mt.use_nodes = True; next(x for x in mt.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.35, .38, .33, 1); road.materials.append(mt)
    lamps = []
    for x in [k * 1000 + 700 for k in range(int(J["ends"][0] / 1000), int(J["ends"][1] / 1000))]:
        l = bpy.data.objects.new("lamp", bpy.data.lights.new("lamp", "POINT")); l.data.energy = 18; l.data.shadow_soft_size = .25; l.location = at((x, J["width"] * .5, J["top"] - 420)); sc.collection.objects.link(l); lamps.append(l)
    cam = bpy.data.objects.new("eye", bpy.data.cameras.new("eye")); sc.collection.objects.link(cam); sc.camera = cam; sc.render.engine = next(e for e in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT") if e in {x.identifier for x in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items} or e == "BLENDER_EEVEE_NEXT")
    sc.eevee.taa_render_samples = 48; sc.view_settings.view_transform = "Standard"; sc.render.resolution_x, sc.render.resolution_y = 1920, 1200; sc.render.film_transparent = False; labels = {}
    if hasattr(sc.eevee, "use_raytracing"): sc.eevee.use_raytracing = True
    for name, (eye, to, lens, _) in J["views"].items():
        inside = name.startswith("inside"); ro.hide_render = eye is None; c = cam.data; c.clip_start, c.clip_end, c.type = .03, 200, "PERSP"
        for l in lamps: l.hide_render = not inside
        bg.inputs[1].default_value = 1.1 if "door_side" in name else .75
        if eye is None:
            c.type = "ORTHO"; ax = next(i for i in range(3) if to[i] is not None); mx = sum(J["ends"]) / 2; c.ortho_scale = J["size"][0] / 1000 * 1.06; e = at((mx, J["width"] / 2, to[2]) if ax == 2 else (mx, to[1], J["top"] / 2 - 100)); far = Vector((0, 0, 20)) if ax == 2 else Vector((0, -20, 0)); cam.location = e + far; look = -far; c.clip_start = 20
        else: cam.location = at(eye); look = at(to) - cam.location; c.lens = lens
        cam.matrix_world = Matrix.Translation(cam.location) @ look.to_track_quat("-Z", "Y").to_matrix().to_4x4() @ Matrix.Rotation(math.pi if eye is None and ax == 2 else 0, 4, "Z"); bpy.context.view_layer.update(); sc.render.filepath = str(Path(J["out"]) / f"{name}.png"); bpy.ops.render.render(write_still=True)
        dg = bpy.context.evaluated_depsgraph_get(); labels[name] = []
        for o, words in named:                 # a block is named where a ray from the eye really meets it
            hit = []
            box = [o.matrix_world @ Vector(v) for v in o.bound_box]; lo, hi = (Vector([f(v[i] for v in box) for i in range(3)]) for f in (min, max))
            for i in range(5):
                for j in range(5):
                    for k in range(5):
                        p = Vector([lo[n] + (hi[n] - lo[n]) * (t + .5) / 5 for n, t in enumerate((i, j, k))])
                        if eye is None: s = project(sc, cam, p); d = look.normalized(); start = p - d * d.dot(p - e); start = start if d.dot(p - e) > 0 else None
                        else: s, start, d = project(sc, cam, p), Vector(cam.location), (p - cam.location).normalized()
                        if start is None or s.z < 0 or not (.03 < s.x < .97 and .08 < s.y < .97): continue
                        for _ in range(4):     # through panes
                            ok, where, _, _, ob, _ = sc.ray_cast(dg, start, d)
                            if not ok or ob.data.materials[0] != mats.get("glass"): break
                            start = where + d * .002
                        if ok and ob.name == o.name: hit.append((s.x, s.y))
            if len(hit) >= 4: mx_, my_ = (sum(h[i] for h in hit) / len(hit) for i in (0, 1)); near = min(hit, key=lambda h: (h[0] - mx_) ** 2 + (h[1] - my_) ** 2); labels[name].append((words, *near))
    (W / "labels.json").write_text(json.dumps(labels), encoding="utf-8"); print("PICTURES DONE")


if __name__ == "__main__":
    if "TH01_PICTURES" in os.environ:
        try: blender()
        except Exception: import traceback; traceback.print_exc(); sys.exit(1)
    else: main()
