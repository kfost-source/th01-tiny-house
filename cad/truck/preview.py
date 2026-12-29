# SPDX-License-Identifier: GPL-3.0-or-later
"""Quick grey-box pictures of the STL files in _scratch/truck/view while drawing. blender -b -P preview.py -- OUT [views]"""
import bpy, json, math, sys
from pathlib import Path
from mathutils import Vector
W = Path(__file__).resolve().parents[2] / "_scratch/truck/view"; out = str((W.parent / sys.argv[sys.argv.index("--") + 1]).resolve()); views = sys.argv[sys.argv.index("--") + 2:] or ["frontq", "rearq", "side", "front"]
C = dict(PAINT=(.10, .19, .16), GLOSS=(.01, .01, .012), PLASTIC=(.05, .052, .055), GLASS=(.12, .16, .17), GLASSDARK=(.03, .04, .045), LAMPWHITE=(.9, .92, .95), LED=(.75, .8, .9), LAMPRED=(.7, .02, .02), REDGLASS=(.12, .01, .01), SILVER=(.6, .61, .62), STEEL=(.45, .46, .48), TYRE=(.02, .02, .02), ALLOY=(.18, .19, .2), ORANGE=(.8, .3, .02), SEAT=(.25, .2, .15), DARK=(.03, .03, .03), YELLOW=(.8, .55, .05), BLACK=(.02, .02, .02))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
for j in sorted(W.glob("*.json")):
    for f, fin in json.loads(j.read_text()):
        bpy.ops.wm.stl_import(filepath=str(W / f)); o = bpy.context.object; m = bpy.data.materials.get(fin) or bpy.data.materials.new(fin); m.diffuse_color = (*C.get(fin, (.5, .5, .5)), 1); m.roughness = .3; o.data.materials.clear(); o.data.materials.append(m); o.scale = (.001,) * 3
        with bpy.context.temp_override(object=o, active_object=o, selected_editable_objects=[o]): bpy.ops.object.shade_auto_smooth(angle=math.radians(28))
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; sc.render.engine = "BLENDER_WORKBENCH"; s = sc.display.shading; s.light = "STUDIO"; s.color_type = "MATERIAL"; s.show_cavity = True; s.show_specular_highlight = True; sc.display.render_aa = "8"; sc.render.resolution_x, sc.render.resolution_y = 1500, 760
w = bpy.data.worlds.new("w"); sc.world = w; w.color = (.55, .57, .6); s.background_type = "WORLD"
V = dict(frontq=((-9.2, -5.2, 1.75), 48), rearq=((5.6, 5.2, 2.2), 45), side=((-1.6, -30, 1.0), 0), front=((-30, 0, 1.0), 0), rear=((30, 0, 1.0), 0), top=((-1.6, 0, 30), 0), bed=((2.6, 1.6, 3.2), 35), cab=((-5.2, -2.6, 2.1), 40), below=((-1, -5, -3), 40), nose=((-6.8, -2.2, 1.2), 50))
for v in views:
    p, l = V[v]; mid = Vector((-1.6, 0, .9)) if v != "bed" else Vector((.3, 0, 1)); mid = Vector((-4.0, -.3, .8)) if v == "nose" else mid; cam.location = p; cam.rotation_euler = (mid - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    if l: cam.data.type = "PERSP"; cam.data.lens = l
    else: cam.data.type = "ORTHO"; cam.data.ortho_scale = 6 if v in ("side", "top") else 4.2
    sc.render.filepath = f"{out}_{v}.png"; bpy.ops.render.render(write_still=True)
