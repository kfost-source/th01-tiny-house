# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Pictures of one interior, built from concepts.yaml: eye-height views and the outside. Illustration, not evidence.

  python interior/render.py "A Rear window"      with the toolset loaded; starts Blender and writes view_*.png here
"""
import json, os, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent


def scene(d, out, only):
    import bpy, math
    from mathutils import Vector
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.engine = "CYCLES"; S.cycles.samples = 140; S.cycles.use_denoising = True; S.cycles.max_bounces = 9; S.render.resolution_x, S.render.resolution_y = 1500, 950; S.view_settings.view_transform = "AgX"
    try:
        p = bpy.context.preferences.addons["cycles"].preferences; got = False
        for t in ("OPTIX", "CUDA", "HIP", "ONEAPI"):
            try: p.compute_device_type = t
            except TypeError: continue
            p.get_devices(); dv = [x for x in p.devices if x.type == t]
            if dv: [setattr(x, "use", True) for x in dv]; S.cycles.device = "GPU"; got = t; break
        print("device", got)
    except Exception as e: print("cpu", e)
    def mat(n, c, rough=.6, glass=False, emit=0, grain=0):
        m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = rough
        if glass: t.nodes.clear(); o = t.nodes.new("ShaderNodeOutputMaterial"); mx = t.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = .06; tr = t.nodes.new("ShaderNodeBsdfTransparent"); gl = t.nodes.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = .02; t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(gl.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], o.inputs[0])
        if emit: b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = emit
        if grain:
            w = t.nodes.new("ShaderNodeTexNoise"); w.inputs["Scale"].default_value = 3; mp = t.nodes.new("ShaderNodeMapping"); tc = t.nodes.new("ShaderNodeTexCoord"); mp.inputs["Scale"].default_value = (grain, 14, 14); r = t.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = (*[x * .72 for x in c], 1); r.color_ramp.elements[1].color = (*[min(1, x * 1.15) for x in c], 1)
            for a, z in ((tc.outputs["Object"], mp.inputs[0]), (mp.outputs[0], w.inputs["Vector"]), (w.outputs["Fac"], r.inputs[0]), (r.outputs[0], b.inputs["Base Color"])): t.links.new(a, z)
        return m
    M = dict(wall=mat("limewash", (.80, .77, .70), .9), ceil=mat("ceiling", (.86, .84, .79), .95), floor=mat("cork", (.42, .27, .15), .55, grain=1.5), wood=mat("birch", (.68, .49, .30), .5, grain=1.2), top=mat("worktop", (.16, .19, .17), .35), cloth=mat("wool", (.13, .22, .17), .95), linen=mat("linen", (.78, .73, .64), .95), dark=mat("frame", (.05, .055, .05), .4),
             leaf=mat("leaf", (.09, .26, .05), .6), leaf2=mat("leaf2", (.17, .36, .07), .6), tomato=mat("tomato", (.75, .06, .03), .3), glass=mat("glass", (1, 1, 1), glass=True), lamp=mat("lamp", (1, .72, .42), emit=5), grow=mat("grow", (1, .86, .72), emit=2.2), metal=mat("metal", (.55, .56, .55), .3), skin=mat("cladding", (.18, .24, .20), .6), ground=mat("ground", (.23, .27, .12), 1), solar=mat("solar", (.02, .03, .07), .15), tyre=mat("tyre", (.02, .02, .02), .9), bath=mat("bath", (.72, .75, .72), .4))
    def box(n, q, m, bev=.006):
        q = [z / 1000 for z in q]; bpy.ops.mesh.primitive_cube_add(size=1, location=((q[0] + q[1]) / 2, (q[2] + q[3]) / 2, (q[4] + q[5]) / 2)); o = bpy.context.object; o.name = n; o.scale = (q[1] - q[0], q[3] - q[2], q[5] - q[4]); bpy.ops.object.transform_apply(location=False, scale=True); o.data.materials.append(M[m])
        if bev: b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = 2
        return o
    W, H, F0, L, Z, T = d["W"], d["H"], d["F0"], d["length"], d["Z"], 137; B = {k: x["box"] for k, x in d["boxes"].items()}
    shell = []
    def wall(face, u0, u1, v0, v1, holes, m):
        us = sorted({u0, u1, *[h[i] for h in holes for i in (0, 1)]}); vs = sorted({v0, v1, *[h[i] for h in holes for i in (2, 3)]})
        for a, b in zip(us, us[1:]):
            for c, e in zip(vs, vs[1:]):
                if any(h[0] < (a + b) / 2 < h[1] and h[2] < (c + e) / 2 < h[3] for h in holes): continue
                q = dict(south=(a, b, -T, 0, c, e), far=(a, b, W, W + T, c, e), front=(F0 - T, F0, a, b, c, e), rear=(L, L + T, a, b, c, e), roof=(a, b, c, e, H, H + 122))[face]; o = box("shell_" + face, q, m, 0); shell.append((face, o))
        for h in holes:
            q = dict(south=(h[0], h[1], -T + 10, -T + 30, h[2], h[3]), far=(h[0], h[1], W + T - 30, W + T - 10, h[2], h[3]), front=(F0 - T + 10, F0 - T + 30, h[0], h[1], h[2], h[3]), rear=(L + T - 30, L + T - 10, h[0], h[1], h[2], h[3]), roof=(h[0], h[1], h[2], h[3], H + 100, H + 115))[face]; box("pane", q, "glass", 0)
            f = 28; u, v = (0, 2) if face in ("south", "far") else (2, 4) if face in ("front", "rear") else (0, 2)
            if face in ("south", "far"): fr = [(q[0], q[1], q[2], q[3] + 8, q[4], q[4] + f), (q[0], q[1], q[2], q[3] + 8, q[5] - f, q[5]), (q[0], q[0] + f, q[2], q[3] + 8, q[4], q[5]), (q[1] - f, q[1], q[2], q[3] + 8, q[4], q[5])]
            elif face in ("front", "rear"): fr = [(q[0], q[1] + 8, q[2], q[3], q[4], q[4] + f), (q[0], q[1] + 8, q[2], q[3], q[5] - f, q[5]), (q[0], q[1] + 8, q[2], q[2] + f, q[4], q[5]), (q[0], q[1] + 8, q[3] - f, q[3], q[4], q[5])]
            else: fr = [((q[0] + q[1]) / 2 - 20, (q[0] + q[1]) / 2 + 20, q[2], q[3], q[4], q[5])]
            for k in fr: box("fr", k, "dark", 0)
    g = lambda f: [z[1:] for z in d["glass"] if z[0] == f]
    dr = d["door"]; wall("south", F0 - T, L + T, Z - 180, H, g("south"), "wall"); wall("far", F0 - T, L + T, Z - 180, H, g("far") + [[dr[0], dr[1], Z - 180, 2000]], "wall")
    for f in ("south", "far"): wall(f, 0 - T, L + T, -140, Z - 180, [[dr[0], dr[1], 0, Z - 180]] if f == "far" else [], "wall")
    box("door", (dr[0], dr[1], W + 50, W + 100, 0, 2000), "wood"); box("doorhandle", (dr[1] - 110, dr[1] - 60, W + 20, W + 50, 950, 1090), "dark")
    wall("front", -T, W + T, Z - 180, H, g("front"), "wall"); wall("rear", -T, W + T, -140, H, g("rear"), "wall"); shell.append(("front", box("frontlow", (-T, 0, -T, W + T, -140, Z - 180 if not F0 else Z), "wall", 0))); s = d["skylight"]; wall("roof", F0 - T, L + T, -T, W + T, [s], "ceil")
    box("floor", (0, L, 0, W, -140, 0), "floor", 0)
    for q in d.get("units", []): box("unit", q, "metal", .01); box("fan", (q[0] - 6 if q[0] < 0 else q[1] - 6, q[0] + 6 if q[0] < 0 else q[1] + 6, q[2] + 60, q[3] - 260, q[4] + 60, q[5] - 60), "dark", 0)
    if F0: box("deck", (F0, 0, 0, W, Z - 180, Z), "wood", 0)
    import random; random.seed(4)
    def plant(x, y, z, r, h, m="leaf", n=34):
        vs, fs = [], []
        for _ in range(n):
            a = random.uniform(0, 6.283); e = random.uniform(.25, 1.35); l = r * random.uniform(.6, 1.1); c = Vector((x, y, z + h * random.uniform(0, .75))); t = c + Vector((math.cos(a) * l * math.cos(e), math.sin(a) * l * math.cos(e), l * math.sin(e) * h / r * .5)); sd = Vector((-math.sin(a), math.cos(a), .15)) * l * .28; mid = (c + t) / 2 + Vector((0, 0, l * .12)); i = len(vs); vs += [c, mid + sd, t, mid - sd]; fs.append((i, i + 1, i + 2, i + 3))
        me = bpy.data.meshes.new("p"); me.from_pydata(vs, [], fs); o = bpy.data.objects.new("p", me); o.data.materials.append(M[m]); S.collection.objects.link(o)
    for k, q in B.items():
        x = d["boxes"][k]; kd = x["kind"]
        if q[5] <= 0 or x.get("outside") or "inside" in x or x.get("later") or k in ("garden tanks", "drinking water", "water treatment", "catch tank", "garden tanks 2"): continue
        if k == "root trays, vines above":
            box("bench", (q[0], q[1], q[2], q[3], 0, 500), "wood"); [box("line", (q[0] + (q[1] - q[0]) * i / 3 - 2, q[0] + (q[1] - q[0]) * i / 3 + 2, q[3], q[3] + 3, 20, 480), "dark", 0) for i in (1, 2)]; box("tray", (q[0] + 10, q[1] - 10, 60, q[3] - 30, 505, 700), "dark")
            for i in range(9):
                for j in range(3): plant((q[0] + 130 + i * (q[1] - q[0] - 260) / 8) / 1000, (240 + j * 210) / 1000, .69, .13, .26, "leaf2" if (i + j) % 3 else "leaf")
            v = d["vines"]
            for i in range(11):
                xx = (v[0] + 80 + i * (v[1] - v[0] - 160) / 10) / 1000; box("string", (xx * 1000 - 2, xx * 1000 + 2, 158, 162, 700, 2400), "linen", 0)
                for z in range(7 if i % 4 else 10): plant(xx, .16, .82 + z * .155, .10, .13, "leaf", 14)
                for z in range(3 if i % 2 else 0): bpy.ops.mesh.primitive_uv_sphere_add(radius=.024, location=(xx + .04, .24, 1.0 + z * .3 + random.random() * .1)); bpy.context.object.data.materials.append(M["tomato"]); bpy.ops.object.shade_smooth()
            for a, b in ((0, 1 / 3), (1 / 3, 2 / 3), (2 / 3, 1)): u = q[0] + (q[1] - q[0]) * a; box("gl", (u, q[0] + (q[1] - q[0]) * b, q[3] - 6, q[3] - 2, 720, 2400), "glass", 0); box("gf", (u - 8, u + 8, q[3] - 14, q[3], 700, 2430), "dark", 0)
        elif k == "stacked shelves":
            n = x["tiers"]; h = (q[5] - q[4]) / n; box("back", (q[0], q[1], q[2], q[2] + 15, q[4], q[5]), "wall", 0); box("plinth", (q[0], q[1], q[2], q[3], 0, q[4]), "wood"); [box("side", (a, a + 18, q[2], q[3], q[4], q[5] + 20), "wood") for a in (q[0], q[1] - 18)]
            for i in range(n + 1): box("sh", (q[0], q[1], q[2], q[3], q[4] + i * h - 12, q[4] + i * h + 12), "wood")
            for i in range(n):
                z = q[4] + i * h; box("lp", (q[0] + 40, q[1] - 40, 150, 380, z + h - 24, z + h - 16), "grow", 0); box("ch", (q[0] + 25, q[1] - 25, 40, q[3] - 25, z + 12, z + 60), "linen")
                for a in range(6):
                    for c in range(2): plant((q[0] + 110 + a * (q[1] - q[0] - 220) / 5) / 1000, (170 + c * 220) / 1000, (z + 60) / 1000, .085, .05 if i == 0 else .14, "leaf2" if (a + i) % 2 else "leaf", 24)
            box("sg", (q[0] + 18, q[1] - 18, q[3] - 5, q[3] - 1, q[4], q[5]), "glass", 0)
        elif k == "kitchen":
            box("cab", (q[0], q[1], q[2] + 20, q[3], 80, 865), "wood"); box("kick", (q[0], q[1], q[2] + 70, q[3], 0, 80), "dark", 0); box("top", (q[0], q[1], q[2], q[3], 865, 900), "top"); w = (q[1] - q[0]) / 3
            for i in range(1, 3): box("gap", (q[0] + i * w - 2, q[0] + i * w + 2, q[2] + 18, q[2] + 21, 90, 860), "dark", 0)
            for i in range(3): box("pull", (q[0] + i * w + 120, q[0] + (i + 1) * w - 120, q[2] + 8, q[2] + 20, 800, 815), "dark", 2e-3)
            box("sink", (q[0] + 90, q[0] + 530, q[2] + 90, q[3] - 120, 898, 903), "metal"); "hob cupboard" in B or box("hob", (q[1] - 480, q[1] - 160, q[2] + 60, q[3] - 60, 900, 906), "dark"); box("tap", (q[0] + 300, q[0] + 322, q[3] - 90, q[3] - 68, 900, 1150), "dark"); box("tap2", (q[0] + 300, q[0] + 322, q[3] - 250, q[3] - 68, 1135, 1155), "dark")
            box("board", (q[0] + 640, q[0] + 960, q[2] + 90, q[2] + 330, 900, 918), "wood"); [box("jar", (q[0] + 640 + i * 95, q[0] + 705 + i * 95, q[3] - 90, q[3] - 25, 900, 1010 + 20 * (i % 2)), "linen", .012) for i in range(4)]
        elif k == "hob cupboard":
            box("cab", (q[0], q[1], q[2] + 20, q[3], 80, 865), "wood"); box("kick", (q[0], q[1], q[2] + 70, q[3], 0, 80), "dark", 0); box("top", (q[0], q[1], q[2], q[3], 865, 900), "top"); box("pull", (q[0] + 120, q[1] - 120, q[2] + 8, q[2] + 20, 800, 815), "dark", 2e-3); box("hob", (q[0] + 220, q[0] + 520, q[2] + 60, q[3] - 60, 900, 906), "dark")
        elif k in ("low shelves", "third mushroom box"):
            if k[0] == "t": box("mush", q, "wood"); continue
            for z in range(int(q[4]), int(q[5]) - 100, (q[5] - q[4]) // x["tiers"]):
                box("sh", (*q[:4], z, z + 20), "wood"); box("lp", (q[0] + 40, q[1] - 40, q[2] + 150, q[3] - 150, z + 350, z + 358), "grow", 0)
                for a in range(4):
                    for y in (110, 330): plant((q[0] + 90 + a * (q[1] - q[0] - 180) / 3) / 1000, (q[2] + y) / 1000, (z + 40) / 1000, .085, .13, "leaf2" if a % 2 else "leaf", 24)
        elif k == "stairs":
            n = x["steps"]; w = (q[1] - q[0]) / (n - 1)
            for i in range(1, n): e = q[1] - (i - 1) * w; box("step", (e - w, e, q[2], q[3], 0, Z / n * i - 28), "wood"); box("tread", (e - w - 5, e + 18, q[2], q[3], Z / n * i - 28, Z / n * i), "floor"); box("glow", (e + 1, e + 3, q[2] + 60, q[3] - 60, Z / n * i - 45, Z / n * i - 38), "lamp", 0)
        elif k == "bed":
            box("base", (q[0], q[1], q[2], q[3], q[4], q[4] + (90 if q[4] > 500 else 400)), "wood"); t = q[5]; box("mattress", (q[0] + 10, q[1] - 10, q[2] + 10, q[3] - 10, q[4] + (90 if q[4] > 500 else 400), t), "linen", .04); box("quilt", (q[0] + 560, q[1], q[2] - 5, q[3] + 5, t - 60, t + 45), "cloth", .04); [box("pillow", (q[0] + 60, q[0] + 460, a, a + 620, t, t + 120), "linen", .05) for a in (q[2] + 90, q[2] + 800)]
        elif x.get("seat"):
            box("bench", (*q[:4], q[4], q[5] - 70), "wood"); box("cushion", (*q[:4], q[5] - 70, q[5] + 10), "cloth", .03)
            if q[2] < 10 and q[1] - q[0] > q[3] - q[2]: box("cush2", (q[0] + 30, q[0] + 430, q[2] + 20, q[2] + 140, q[5] + 10, q[5] + 390), "linen", .05)
        elif k == "clothes shelf":
            [box("sh", (*q[:4], z, z + 15), "wood") for z in (q[4] + 20, q[4] + 440, q[5] - 15)]; [box("cassette", (q[0] + 10, q[1] - 10, q[2] + 15 + i * 310, q[2] + 305 + i * 310, z, z + 350), "linen" if (i + z) % 2 else "cloth", .02) for i in range(int((q[3] - q[2]) // 310)) for z in (q[4] + 36, q[4] + 456)]
        elif k == "table":
            box("table", (*q[:4], q[5] - 28, q[5]), "wood", .012); cx, cy = (q[0] + q[1]) / 2, (q[2] + q[3]) / 2; box("leg", (cx - 40, cx + 40, cy - 40, cy + 40, 0 if q[4] < Z else Z, q[5] - 28), "dark"); [box("cup", (cx + a, cx + a + 75, cy + b, cy + b + 75, q[5], q[5] + 85), "linen", .015) for a, b in ((-250, -180), (180, 90))]; box("bowl", (cx - 70, cx + 90, cy - 80, cy + 80, q[5], q[5] + 60), "metal", .03); plant(cx / 1000 + .01, cy / 1000, q[5] / 1000 + .05, .1, .08, "leaf2", 26)
        elif k == "dosing machine" and q[2] < 100: box("dose", q, "dark"); box("dosefront", (q[0] + 10, q[1] - 10, q[3], q[3] + 4, 185, q[5] - 10), "wood"); box("screen", (q[0] + 380, q[0] + 600, q[3] + 4, q[3] + 8, 1010, 1130), "lamp", 0)
        elif k == "dosing machine": box("dose", (*q[:4], q[4], q[5]), "dark"); box("dosefront", (q[0] + 10, q[1] - 10, q[2] - 14, q[2], 20, q[5] - 10), "wood"); box("screen", (q[0] + 380, q[0] + 600, q[2] - 18, q[2] - 13, 1010, 1130), "lamp", 0); [box("sh", (q[0], q[1], q[2] + 250, q[3], z, z + 22), "wood") for z in (1420, 1760)]; [box("jar", (q[0] + 60 + i * 115, q[0] + 145 + i * 115, q[3] - 200, q[3] - 110, 1442, 1590 + 25 * (i % 3)), "linen", .01) for i in range(8)]; [box("book", (q[0] + 60 + i * 42, q[0] + 96 + i * 42, q[3] - 260, q[3] - 60, 1782, 1960 + 20 * (i % 3)), ("cloth", "linen", "wood")[i % 3], .002) for i in range(16)]
        elif kd == "rail": [box("bal", (q[0], q[1], y, y + 24, q[4], q[5]), "wood") for y in range(int(q[2]), int(q[3]) - 20, 95)] if k == "deck guard" else box("rod", q, "dark")
        elif kd == "bath": box(k, q, "bath", .02)
        elif kd == "climate": box(k, q, "ceil")
        elif k == "shelf over the bath": box(k, (*q[:5], q[4] + 25), "wood"); [box("basket", (q[0] + 60 + i * 380, q[0] + 380 + i * 380, 200, 560, q[4] + 25, q[4] + 185), "linen", .03) for i in range(3)]
        elif kd == "wall": box(k, q, "wall")
        else: box(k, q, "wood")
    bd = d["bath_door"]; box("bathdoor", (bd[0], bd[1], bd[2], bd[3], 0, 2100), "wood"); box("bathpull", (bd[0] - 12, bd[1] + 12, bd[2] + 60, bd[2] + 80, 900, 1150), "dark")
    for x0, x1, y, z in d["lamps"]: box("led", (x0, x1, y, y + 12, z, z + 8), "lamp", 0)
    for f, o in shell:                                                   # outside skin
        v = o.dimensions; q = (o.location.x, o.location.y, o.location.z)
        if f in ("south", "far", "front", "rear"):
            t = .008; a = [q[0] - v.x / 2, q[0] + v.x / 2, q[1] - v.y / 2, q[1] + v.y / 2, q[2] - v.z / 2, q[2] + v.z / 2]; a = [1000 * z for z in a]
            i, s_ = dict(south=(2, -1), far=(3, 1), front=(0, -1), rear=(1, 1))[f]; e = a[i]; a[i - i % 2], a[i - i % 2 + 1] = sorted((e, e + s_ * 8)); box("skin", a, "skin", 0)
    r = -d["floor"]; box("ground", (-60000, 60000, -60000, 60000, r - 50, r), "ground", 0)
    for y in (180, W - 400):
        for a in (-450, 450): bpy.ops.mesh.primitive_cylinder_add(radius=.385, depth=.235, location=((d["axle"] + a) / 1000, (y + 110) / 1000, (r + 385) / 1000), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(M["tyre"])
    for y in (250, W - 340): box("rail", (-100, L, y, y + 90, -445, -140), "metal"); box("jack", (-60, 20, y, y + 90, r, -140), "metal"); F0 and box("nk", (F0 + 100, 0, y, y + 90, Z - 460, Z - 185), "metal")
    if F0: box("pin", (-2500, -2380, W / 2 - 60, W / 2 + 60, 500, Z - 200), "metal")
    else:                                                                # tongue: two legs to the ball
        for y in (295, W - 295): p0, p1 = Vector((d["ball"], W / 2, -360)) / 1000, Vector((100, y, -300)) / 1000; bpy.ops.mesh.primitive_cube_add(size=1, location=(p0 + p1) / 2); o = bpy.context.object; o.scale = ((p1 - p0).length, .09, .2); o.rotation_euler = (p1 - p0).to_track_quat("X", "Z").to_euler(); o.data.materials.append(M["metal"])
        box("coupler", (d["ball"] - 90, d["ball"] + 200, W / 2 - 60, W / 2 + 60, -420, -260), "dark"); box("tjack", (d["ball"] + 350, d["ball"] + 420, W / 2 - 35, W / 2 + 35, r, 50), "dark")
    [box("pv", (x - 1027, x + 1027, y - 546, y + 546, H + 150, H + 185), "solar") for x, y in d["pv"]]; [box("st", (dr[0], dr[1], W + T + 20 + i * 260, W + T + 280 + i * 260, r, r + 600 - i * 200), "wood") for i in range(3)]
    for i in range(60): a = random.uniform(0, 6.28); D_ = random.uniform(14, 45); bpy.ops.mesh.primitive_ico_sphere_add(radius=random.uniform(1.2, 3), subdivisions=2, location=(D_ * math.cos(a) + 2, D_ * math.sin(a), random.uniform(.3, 1.6))); bpy.context.object.data.materials.append(M["leaf"])
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.62, .76, 1, 1); bg.inputs[1].default_value = 1.6
    sn = bpy.data.lights.new("sun", "SUN"); sn.energy = 5; sn.angle = .01; sn.color = (1, .91, .78); so = bpy.data.objects.new("sun", sn); so.rotation_euler = Vector((-.45, 1, -.85)).to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(so)
    for n, v in d["views"].items():
        if only and n not in only: continue
        cd = bpy.data.cameras.new(n); cd.lens_unit = "MILLIMETERS"; cd.sensor_width = 36; cd.lens = v["lens"]; cd.clip_start = .03; c = bpy.data.objects.new(n, cd); a, b = (Vector([z / 1000 for z in v[k]]) for k in ("eye", "to")); c.location = a; c.rotation_euler = (b - a).to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(c); S.camera = c; S.view_settings.exposure = v.get("exposure", 1.0); S.render.filepath = str(Path(out) / f"view_{n}.png"); bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    if "--" in sys.argv: a = sys.argv[sys.argv.index("--") + 1:]; scene(json.loads(Path(a[0]).read_text()), a[1], a[2:])
    else:
        import check as K; n = sys.argv[1]; c = K.get(n); c |= dict(W=K.W, H=K.H, F0=K.F0, Z=K.D["floor"], floor=K.E["floor"], axle=K.E["axle"]["planned"], pv=[v for k, v in K.C["roof"]["centres"].items()]); f = Path(os.environ["TEMP"]) / "th01_view.json"; f.write_text(json.dumps(c))
        subprocess.run([os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", str(Path(__file__).resolve()), "--", str(f), str(HERE), *sys.argv[2:]], check=True)
