# SPDX-License-Identifier: GPL-3.0-or-later
"""Light model of the whole house for the web demo, from the dressed Blender file at home: one mesh a group and look, doors apart, plants in.

python cad/route/light_model.py DRESSED.blend OUT.glb [--small 12] [--angle 6]
Units metres, axes as in the demo: x from the front, y from the house's middle, z up over the road = plan mm + (2437, -1073, 845). glTF is written WITHOUT turning z to y; the node "TH01 axes" says so. Parts smaller than --small mm in every direction and the ground stay out; flat faces are joined up to --angle degrees. Looks are plain colors; for looks only, nothing to measure from.
"""
import json, math, os, subprocess, sys
from pathlib import Path


def main():
    import argparse
    a = argparse.ArgumentParser(); a.add_argument("blend", type=Path); a.add_argument("out", type=Path); a.add_argument("--small", type=float, default=12); a.add_argument("--angle", type=float, default=6); o = a.parse_args()
    env = {**os.environ, "TH01_LIGHT": json.dumps([str(o.out.resolve()), o.small, o.angle])}; o.out.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.run([os.environ["TOOL_BLENDER"], "-b", str(o.blend.resolve()), "-P", __file__], env=env, capture_output=True, text=True, encoding="utf-8", errors="replace"); print("\n".join(l for l in p.stdout.splitlines() if l.startswith("LIGHT")))
    if "LIGHT DONE" not in p.stdout: raise SystemExit((p.stdout + p.stderr)[-2500:])
    d = o.out.read_bytes(); me = os.path.basename(os.path.expanduser("~")).encode().lower()
    if len(me) > 3 and me in d.lower(): raise SystemExit("a private folder name stands in the file")


def blender():
    import bpy, bmesh
    out, small, angle = json.loads(os.environ["TH01_LIGHT"]); sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get(); G = {}; left = 0; before = after = 0; box = {}
    # leaf: moves with its door. The doors' frames, strikers and hinge halves on the frame stay with the house
    def leaf(d):
        d = d.lower()
        for name, key in (("front_door", "front door"), ("rear_glass_door", "rear glass door"), ("bath_door", "bath door"), ("bed_door", "bed door")):
            if key in d and not any(w in d for w in ("fixed frame", "frame of", "frame in", "striker", "stay", "steps", "handrail", "post", "sill", "over the", "beside", "in the wall", "bracket on the")): return name
        return ""
    for o in sc.objects:
        if o.type != "MESH" or o.hide_render or o.name in ("ground", "sky"): continue
        if max(o.dimensions) * 1000 < small: left += 1; continue
        name = o.name.split("#")[0]; d = str(o.get("Description", "")); plant = o.name.startswith("plant"); bits = name.split("-"); g = leaf(d) or ("plants" if plant else "-".join(bits[1:3]).lower() if name.startswith("TH01-") else "cloth_and_things")
        me = o.evaluated_get(dg).to_mesh(); bm = bmesh.new(); bm.from_mesh(me); before += sum(len(f.verts) - 2 for f in bm.faces)
        if not plant: bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(angle), verts=bm.verts, edges=bm.edges, delimit={"MATERIAL"})
        bmesh.ops.triangulate(bm, faces=bm.faces); bm.transform(o.matrix_world); after += len(bm.faces)
        mats = [s.material for s in o.material_slots]; c = [v.co for v in bm.verts]
        for f in bm.faces: m = mats[f.material_index] if f.material_index < len(mats) else None; G.setdefault((g, m.name if m else "plain"), [[], [], m]); q = G[g, m.name if m else "plain"]; n = len(q[0]); q[0].extend(tuple(v.co) for v in f.verts); q[1].append((n, n + 1, n + 2))
        lo, hi = (([fn(v[i] for v in c) for i in range(3)]) for fn in (min, max)) if c else ([9e9] * 3, [-9e9] * 3); b = box.setdefault(g, [list(lo), list(hi)]); b[0] = [min(x, y) for x, y in zip(b[0], lo)]; b[1] = [max(x, y) for x, y in zip(b[1], hi)]
        bm.free(); o.to_mesh_clear()
    new = bpy.data.collections.new("light"); sc.collection.children.link(new); roots = {}
    for g in sorted({k[0] for k in G}): r = bpy.data.objects.new(g, None); new.objects.link(r); roots[g] = r
    note = bpy.data.objects.new("TH01 axes", None); new.objects.link(note); note["units"] = "metres"; note["axes"] = "x from the front, y from the middle, z up over the road; plan mm + (2437, -1073, 845)"; note["license"] = "CERN-OHL-S-2.0"
    for (g, look), (v, f, m) in G.items():
        me = bpy.data.meshes.new(f"{g} {look}"); me.from_pydata(v, [], f); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(32))
        name = "light " + look; k = bpy.data.materials.get(name)
        if not k:                          # plain color of the look; patterns stay behind
            k = bpy.data.materials.new(name); k.use_nodes = True; n = next(x for x in k.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); src = next((x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"), None) if m and m.use_nodes else None; col = tuple(m.diffuse_color) if m else (.7, .7, .7, 1)
            if src and not src.inputs["Base Color"].is_linked: col = tuple(src.inputs["Base Color"].default_value)
            n.inputs["Base Color"].default_value = col
            if src: n.inputs["Roughness"].default_value = src.inputs["Roughness"].default_value; n.inputs["Metallic"].default_value = src.inputs["Metallic"].default_value
            if "film" in look or "glass" in look.lower() or (m and not src): n.inputs["Alpha"].default_value = .12; k.surface_render_method = "BLENDED"
        me.materials.append(k); o = bpy.data.objects.new(f"{g} | {look}", me); new.objects.link(o); o.parent = roots[g]
    for o in sc.objects: o.select_set(o.name in new.objects)
    bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", use_selection=True, export_yup=False, export_extras=True, export_texcoords=False, export_animations=False)
    print("LIGHT", len(roots), "groups,", len(G), "meshes,", before, "triangles before,", after, "after,", left, "small parts left out")
    for g, (lo, hi) in sorted(box.items()): print("LIGHT", g, [round(x, 3) for x in lo], [round(x, 3) for x in hi])
    print("LIGHT DONE", Path(out).stat().st_size)


if __name__ == "__main__":
    if "TH01_LIGHT" in os.environ:
        try: blender()
        except Exception: import traceback; traceback.print_exc(); sys.exit(1)
    else: main()
