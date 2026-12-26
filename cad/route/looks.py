# SPDX-License-Identifier: GPL-3.0-or-later
"""Dress a built house in the interior plan's colors and take pictures of it. Nothing is measured or judged here, and no part is moved or reshaped in the file.

python cad/route/looks.py JOBFOLDER PLAN.yaml SURFACES.yaml SHOTS.yaml OUT.blend PICTUREFOLDER [--only B,C] [--samples 96]
JOBFOLDER is _scratch/cad/<model> after build.py. OUT.blend is the checked Blender file with other materials, its parts where they stand on the road; the pictures show the house parked.
"""
import json, math, os, sys
from pathlib import Path
EXTRA = {"OUTSIDE": [[.82, .80, .74], .5, 0, 0], "FRAME-GREY": [[.12, .13, .13], .5, .6, 0], "LOW": [[.60, .585, .53], .5, 0, 0], "PANEL": [[.012, .016, .03], .15, 0, 0]}
INSIDE_OF = {"Roof inside skin": "FIN-QO-CEILING", "Floor top skin": "FIN-QO-FLOOR", "Deck top skin": "FIN-QO-FLOOR"}


def choose(q, blocks, F, S):
    """The finish of one part of the job: plan blocks by their name, the shell by which side it faces, the rest by what it is."""
    d, look = q["props"]["Description"], q["look"]; code = f"{q['system']}-{q['assembly']}"; kind = str(look["material"]).lower()
    if q["props"]["FinishID"].startswith("FIN-QO-"): return q["props"]["FinishID"]      # the realistic groups know their own
    if code == "PWR-SOL": return "PANEL"
    if q["system"] == "CHA" and "mast" not in d.lower(): return "FRAME-GREY"
    if d in blocks and d in S["parts"]: k = S["parts"][d][0]; return "LOW" if k == "FIN-QO-HIDDEN" else k
    if "glass" == kind: return "FIN-QO-GLASS"
    if kind == "rubber": return "FIN-QO-BLACK"
    if "film" in d.lower(): return "FIN-QO-FILM"
    if d in INSIDE_OF: return INSIDE_OF[d]
    if q["system"] == "SHL": return "OUTSIDE" if "outside" in d.lower() else "FIN-QO-FRAME" if q["assembly"] in ("WIN", "DOR", "SKY") else "FIN-QO-WALL"
    if code == "PWR-BAT": return "FRAME-GREY"
    if code == "GRW-SUN" and q["number"][13:15] == "31": return "FIN-QO-PALE"
    if code == "GRW-LED": return "FIN-QO-DARK"
    if q["props"]["FinishID"] == "FIN-LINER-WHITE": return "FIN-QO-CERAMIC"
    return "FIN-QO-STEEL" if kind in ("aluminium", "steel", "stainless") else "FIN-QO-PALE" if "SPACE" not in q["props"]["FinishID"] else "FIN-QO-HIDDEN"


def main():
    import argparse, subprocess, yaml
    sys.path.insert(0, str(Path(__file__).resolve().parent)); from spec import FINISHES
    a = argparse.ArgumentParser(); [a.add_argument(n, type=Path) for n in ("job", "plan", "surfaces", "shots", "out", "pictures")]; a.add_argument("--only", default=""); a.add_argument("--samples", type=int, default=96); a = a.parse_args(); r = lambda f: yaml.safe_load(f.read_text(encoding="utf-8"))
    P, S, C = r(a.plan), r(a.surfaces), r(a.shots); J = json.loads((a.job / "job.json").read_text(encoding="utf-8")); b = P["body"]; a.pictures.mkdir(parents=True, exist_ok=True); a.out.parent.mkdir(parents=True, exist_ok=True)
    F = {k: [v["color"], v["roughness"], v["metallic"], v["see_through"]] for k, v in S["finishes"].items()}; F = {k: [v["color"], v["roughness"], v["metallic"], v.get("see_through", 0)] for k, v in FINISHES.items() if k.startswith("FIN-QO-")} | F; F |= EXTRA
    names = {x["name"] for x in P["blocks"]}; shots = {k: v for k, v in C["shots"].items() if not a.only or k[0] in a.only.split(",")}
    todo = dict(blend=str(next((a.job / "out/blender").glob(f"{J['model']}.blend")).resolve()), out=str(a.out.resolve()), pictures=str(a.pictures.resolve()), look={q["number"]: choose(q, names, F, S) for q in J["parts"]}, finishes=F, states={q["number"]: [q["at"], q["states"].get("home", q["at"])] for q in J["parts"]}, names={q["number"]: q["props"]["Description"] for q in J["parts"]},
                move=[-P["coupler_x"], -b["width"] / 2, b["floor_above_road"]], shots=shots, frame=C["frame"], samples=a.samples, body=b)
    t = a.job / "looks.json"; t.write_text(json.dumps(todo), encoding="utf-8"); log = a.job / "looks.log"; p = subprocess.run([os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", __file__], env={**os.environ, "TH01_LOOKS": str(t.resolve())}, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=3000); log.write_text(p.stdout + p.stderr, encoding="utf-8")
    if "LOOKS DONE" not in p.stdout: raise SystemExit("not finished, see " + str(log) + "\n" + (p.stdout + p.stderr)[-1500:])
    print("\n".join(l for l in p.stdout.splitlines() if l.startswith(("LOOKS", "picture"))))


def scrub(f):
    """As in blender_job.py: no private folder may stay in the file."""
    import re, zstandard
    d = f.read_bytes(); d = zstandard.ZstdDecompressor().stream_reader(d, read_across_frames=True).read() if d[:4] == b"\x28\xb5\x2f\xfd" else d; home = os.path.basename(os.path.expanduser("~")).encode()
    d = re.sub(rb"(?i)(?:[a-z]:[\\/]+users|/home|/users)[\\/][^\0]*", lambda m: b"\0" * len(m[0]), d)
    if len(home) > 3 and home.lower() in d.lower(): raise RuntimeError("a private folder name is still in the .blend file")
    f.write_bytes(zstandard.ZstdCompressor(level=9).compress(d))


def blender():
    import bpy; from mathutils import Matrix, Vector
    J = json.loads(Path(os.environ["TH01_LOOKS"]).read_text(encoding="utf-8")); bpy.ops.wm.open_mainfile(filepath=J["blend"]); sc = bpy.context.scene; mats = {}; b_mid = J["body"]["width"] / 2; at = lambda q: Vector([(a + b) / 1000 for a, b in zip(q, J["move"])])
    def mat(k):
        if k not in mats:
            c, rough, metal, through = J["finishes"][k]; m = mats[k] = bpy.data.materials.new(k); m.use_nodes = True; m.diffuse_color = (*c, .25 if through else 1); t = m.node_tree; n = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"); n.inputs["Base Color"].default_value = (*c, 1); n.inputs["Roughness"].default_value = rough; n.inputs["Metallic"].default_value = metal
            if through:                       # clear pane: mostly straight through, a little mirror
                clear, mirror, mix = (t.nodes.new(x) for x in ("ShaderNodeBsdfTransparent", "ShaderNodeBsdfGlossy", "ShaderNodeMixShader")); mirror.inputs["Roughness"].default_value = rough; mix.inputs[0].default_value = 1 - through; t.links.new(clear.outputs[0], mix.inputs[1]); t.links.new(mirror.outputs[0], mix.inputs[2]); t.links.new(mix.outputs[0], next(x for x in t.nodes if x.type == "OUTPUT_MATERIAL").inputs[0])
        return mats[k]
    parts = [o for o in bpy.data.objects if o.type == "MESH"]
    for o in parts: o.data.materials.clear(); o.data.materials.append(mat(J["look"][o.name.split("#")[0]]))
    sc["Note"] = "Design draft, still to be built. Impression for looking only."
    for a in (a for x in bpy.data.screens for a in x.areas if a.type == "VIEW_3D"):      # opens with the house in view and in its colors
        v = a.spaces.active; v.shading.type, v.shading.color_type = "SOLID", "MATERIAL"; v.clip_end = 1000; v.region_3d.view_location, v.region_3d.view_distance = at((1300, b_mid, 700)), 14
    bpy.context.preferences.filepaths.save_version = 0; bpy.data.orphans_purge(do_recursive=True); sc.render.filepath = "//"; bpy.ops.wm.save_as_mainfile(filepath=J["out"], compress=True); scrub(Path(J["out"])); print("LOOKS saved", len(parts), "pieces,", len(mats), "materials", flush=True)

    for o in parts:                            # from here on nothing is saved: the house parked, a ground, sky and lamps
        n, i = (o.name.split("#") + ["1"])[:2]; m = J["states"][n][1][int(i) - 1]
        if m is None: o.hide_render = True
        else: o.matrix_world = Matrix([[*r[:3], r[3] / 1000] for r in m] + [[0, 0, 0, 1]])
    g = bpy.data.meshes.new("ground"); g.from_pydata([(-80, -80, 0), (80, -80, 0), (80, 80, 0), (-80, 80, 0)], [], [(0, 1, 2, 3)]); gm = bpy.data.materials.new("ground"); gm.use_nodes = True; next(x for x in gm.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.13, .16, .08, 1); g.materials.append(gm); sc.collection.objects.link(bpy.data.objects.new("ground", g))
    w = bpy.data.worlds.new("sky"); sc.world = w; w.use_nodes = True; bg = next(x for x in w.node_tree.nodes if x.type == "BACKGROUND"); sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.angle = .02; sun.rotation_euler = Vector((-.35, -.76, .64)).to_track_quat("Z", "Y").to_euler(); sc.collection.objects.link(sun)
    lamps = []; b = J["body"]
    for x, z in [(700, 2050), (2000, 2300), (3300, 2300), (4300, 2300), (-900, 2150)]:
        l = bpy.data.objects.new("lamp", bpy.data.lights.new("lamp", "AREA")); l.data.shape, l.data.size, l.data.size_y = "RECTANGLE", .9, .08; l.data.color = (1, .76, .52); l.data.energy = 6; l.location = at((x, b["width"] * .5, z)); sc.collection.objects.link(l); lamps.append(l)
    sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; used = "CPU"
    for kind in ("OPTIX", "CUDA"):
        try: pr.compute_device_type = kind; pr.get_devices(); d = [x for x in pr.devices if x.type == kind]
        except Exception: d = []
        if d: [setattr(x, "use", x.type == kind) for x in pr.devices]; sc.cycles.device = "GPU"; used = kind; break
    sc.cycles.samples = J["samples"]; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 10; sc.cycles.transparent_max_bounces = 24; sc.view_settings.view_transform = "AgX"; sc.render.threads_mode, sc.render.threads = "FIXED", 4; print("LOOKS renders with", used, flush=True)
    cam = bpy.data.objects.new("eye", bpy.data.cameras.new("eye")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_width = J["frame"]["sensor"]; cam.data.clip_start = .03; cam.data.clip_end = 300; sc.render.resolution_x, sc.render.resolution_y = J["frame"]["width"], J["frame"]["height"]
    for k, s in J["shots"].items():
        dark = s["light"] in ("evening", "dusk"); bg.inputs[0].default_value = (.10, .16, .32, 1) if dark else (.62, .76, 1, 1); bg.inputs[1].default_value = .9 if dark else 1.4; sun.data.energy = 0 if dark else 4.5; hidden = []
        for l in lamps: l.hide_render = not dark
        for o in parts:                        # "without": beginnings of part names or numbers that this picture leaves out, such as the roof
            if any(J["names"][o.name.split("#")[0]].lower().startswith(x.lower()) or o.name.startswith(x) for x in s.get("without", [])) and not o.hide_render: o.hide_render = True; hidden.append(o)
        cam.location = at(s["eye"]); look = at(s["target"]) - cam.location; cam.data.lens = s["lens"]; cam.rotation_euler = look.to_track_quat("-Z", "Y").to_euler(); sc.view_settings.exposure = s.get("exposure", 1.5 if dark or s["eye"][2] < 3000 and 0 < s["eye"][1] < b["width"] else 0)
        sc.render.filepath = str(Path(J["pictures"]) / (k.split()[0] + "-" + "-".join(k.split()[1:]).lower() + ".png")); bpy.ops.render.render(write_still=True); print("picture", k, flush=True)
        for o in hidden: o.hide_render = False
    print("LOOKS DONE")


if __name__ == "__main__":
    if "TH01_LOOKS" in os.environ:
        try: blender()
        except Exception: import traceback; traceback.print_exc(); sys.exit(1)
    else: main()
