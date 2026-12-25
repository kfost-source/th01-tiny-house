# SPDX-License-Identifier: GPL-3.0-or-later
"""Impressions of the interior schemes in Blender, from the layout's boxes in plans/. Illustration, not evidence.
  python interior/scheme/pictures.py OUT VIEW [VIEW ...]      needs the bpy package (pip install bpy) or Blender's own Python; views are listed in VIEWS. The repository holds small WebP copies"""
import json, math, random, sys
from pathlib import Path
import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
# name: plan, scheme, evening, eye, target, lens, exposure
VIEWS = {
    "A long view from the table, day": ("short", "A", 0, (4560, 1300, 1330), (0, 980, 1230), 17, .7),
    "A long view from the table, evening": ("short", "A", 1, (4560, 1300, 1330), (0, 980, 1230), 17, 2.6),
    "A towards the table, day": ("short", "A", 0, (1230, 1240, 1560), (4600, 1000, 960), 18, .8),
    "B towards the table, day": ("short", "B", 0, (1230, 1240, 1560), (4600, 1000, 960), 18, .8),
    "C towards the table, day": ("short", "C", 0, (1230, 1240, 1560), (4600, 1000, 960), 18, .8),
    "A raised bed, evening": ("short", "A", 1, (-60, 1330, 1960), (-2300, 800, 1480), 15, 3.7),
}
SCH = dict(
    A=dict(wall=(.80, .78, .71), ceil=(.86, .85, .81), floor=(.52, .48, .40), low="oak", high=(.74, .73, .66), top=(.13, .17, .15), cloth=(.10, .16, .10), cloth2=(.45, .20, .11), wood=(.50, .34, .19)),
    B=dict(wall=(.86, .87, .87), ceil=(.90, .90, .90), floor=(.36, .38, .39), low=(.82, .83, .83), high=(.86, .87, .87), top=(.62, .64, .65), cloth=(.17, .22, .27), cloth2=(.55, .57, .58), wood=(.82, .83, .83)),
    C=dict(wall=(.60, .47, .34), ceil=(.72, .67, .58), floor=(.33, .19, .10), low="oak", high="oak", top=(.10, .09, .08), cloth=(.42, .30, .17), cloth2=(.20, .22, .12), wood=(.66, .49, .30)))
WARM, AMBER = (1, .56, .22), (1, .40, .10)


def main(out, name):
    who, sch, eve, eye, to, lens, expo = VIEWS[name]; p = json.loads((HERE / "plans" / f"{who}.json").read_text()); X = SCH[sch]; random.seed(4)
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.engine = "CYCLES"; S.cycles.samples = 48 if not eve else 80; S.cycles.use_denoising = True; S.cycles.max_bounces = 8; S.cycles.sample_clamp_indirect = 6; S.render.resolution_x, S.render.resolution_y = 1200, 760; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
    M = {}

    def mat(n, c=(1, 1, 1), rough=.6, emit=0, glass=False, grain=False, speck=0, metal=0):
        m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal; N = t.nodes.new; k = t.links.new
        if glass:
            t.nodes.clear(); o, mx, tr, gl = N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeBsdfGlossy"); mx.inputs[0].default_value = .06; gl.inputs["Roughness"].default_value = .02; k(tr.outputs[0], mx.inputs[1]); k(gl.outputs[0], mx.inputs[2]); k(mx.outputs[0], o.inputs[0])
        if emit: b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = emit
        if grain or speck:
            tc, mp, nz, rp, bp = N("ShaderNodeTexCoord"), N("ShaderNodeMapping"), N("ShaderNodeTexNoise"), N("ShaderNodeValToRGB"), N("ShaderNodeBump")
            mp.inputs["Scale"].default_value = (2.2, 46, 46) if grain else (speck, speck, speck); nz.inputs["Detail"].default_value = 9; nz.inputs["Scale"].default_value = 1; lo, hi = (.74, 1.16) if grain else (.86, 1.1); e = rp.color_ramp.elements; e[0].position, e[1].position = .32, .68; e[0].color = (*[x * lo for x in c], 1); e[1].color = (*[min(1, x * hi) for x in c], 1)
            k(tc.outputs["Object"], mp.inputs[0]); 
            if grain:      # the fibres run along x, and across the panel on faces that look along x, so no panel shows end grain on its face
                m2, ge, sp, ab, gt, mx = N("ShaderNodeMapping"), N("ShaderNodeNewGeometry"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeMath"), N("ShaderNodeMath"), N("ShaderNodeMix"); m2.inputs["Scale"].default_value = (46, 2.2, 46); ab.operation, gt.operation, mx.data_type = "ABSOLUTE", "GREATER_THAN", "VECTOR"; gt.inputs[1].default_value = .7
                k(tc.outputs["Object"], m2.inputs[0]); k(ge.outputs["Normal"], sp.inputs[0]); k(sp.outputs[0], ab.inputs[0]); k(ab.outputs[0], gt.inputs[0]); k(gt.outputs[0], mx.inputs[0]); k(mp.outputs[0], mx.inputs[4]); k(m2.outputs[0], mx.inputs[5]); k(mx.outputs[1], nz.inputs["Vector"])
            else: k(mp.outputs[0], nz.inputs["Vector"])
            k(nz.outputs[0], rp.inputs[0]); k(rp.outputs[0], b.inputs["Base Color"]); bp.inputs["Strength"].default_value = .05; k(nz.outputs[0], bp.inputs["Height"]); k(bp.outputs[0], b.inputs["Normal"])
        M[n] = m

    wood = X["wood"]; mat("wall", X["wall"], .92, speck=5 if sch == "C" else 0); mat("ceil", X["ceil"], .95); mat("foam", tuple(min(.93, z * 1.03) for z in X["ceil"]), 1, speck=60); mat("floor", X["floor"], .45, speck=9 if sch != "C" else 38); mat("oak", wood, .5, grain=True)
    for q in ("low", "high"): M[q] = M["oak"] if X[q] == "oak" else (mat(q, X[q], .55) or M[q])
    mat("top", X["top"], .4); mat("cloth", X["cloth"], 1, speck=90); mat("cloth2", X["cloth2"], 1, speck=90); mat("linen", (.74, .70, .61), 1, speck=70); mat("dark", (.035, .04, .038), .45); mat("metal", (.62, .63, .62), .28, metal=1); mat("bath", (.62, .70, .64), .4); mat("leaf", (.07, .22, .04), .55); mat("leaf2", (.16, .34, .06), .55); mat("tomato", (.72, .05, .02), .25); mat("glass", glass=True); mat("blind", (.80, .78, .71), .95); mat("ground", (.24, .29, .13) if not eve else (.03, .035, .03), 1); mat("grow", (1, .90, .80), emit=2.5); mat("strip", WARM, emit=26 if eve else 4); mat("path", AMBER, emit=5 if eve else 0.6); mat("shade", (.80, .74, .60), .9)

    def box(q, m, bev=4):
        q = [z / 1000 for z in q]
        if min(q[1] - q[0], q[3] - q[2], q[5] - q[4]) <= 0: return None
        bpy.ops.mesh.primitive_cube_add(size=1, location=[(q[i] + q[i + 1]) / 2 for i in (0, 2, 4)]); o = bpy.context.object; o.scale = [q[i + 1] - q[i] for i in (0, 2, 4)]; bpy.ops.object.transform_apply(location=False, scale=True); o.data.materials.append(M[m] if isinstance(m, str) else m)
        if bev: b = o.modifiers.new("b", "BEVEL"); b.width = bev / 1000; b.segments = 3
        return o

    def strip(q, m="strip"): box(q, m, 0)

    W, H, F0, L, Z = p["W"], p["H"], p["F0"], p["length"], p["Z"]; T = 137; B = {k: v["box"] for k, v in p["boxes"].items()}

    def wall(face, u0, u1, v0, v1, holes, m="wall"):
        us, vs = sorted({u0, u1, *[z for h in holes for z in h[:2]]}), sorted({v0, v1, *[z for h in holes for z in h[2:4]]}); f = lambda a, b, c, e, t0=0, t1=T: dict(south=(a, b, -t1, -t0, c, e), far=(a, b, W + t0, W + t1, c, e), rear=(L + t0, L + t1, a, b, c, e), front=(F0 - t1, F0 - t0, a, b, c, e), roof=(a, b, c, e, H + t0, H + t1))[face]
        for a, b in zip(us, us[1:]):
            for c, e in zip(vs, vs[1:]):
                if not any(h[0] < (a + b) / 2 < h[1] and h[2] < (c + e) / 2 < h[3] for h in holes): box(f(a, b, c, e), m, 0)
        for a, b, c, e in holes:
            box(f(a, b, c, e, 100, 110), "glass", 0)
            if face != "roof": [box(f(*z, 85, 118), "dark", 2) for z in ((a, b, c, c + 32), (a, b, e - 32, e), (a, a + 32, c, e), (b - 32, b, c, e))]
    g = lambda f: [z[1:] for z in p["glass"] if z[0] == f]; d = p["door"]; dk = lambda z: z[1] < 0
    lo, hi = lambda f: [z for z in g(f) if not dk(z)], lambda f: [z for z in g(f) if dk(z)]
    wall("south", 0, L + T, -T, H, lo("south")); wall("far", 0, L + T, -T, H, lo("far") + [[d[0], d[1], 0, 2000]]); wall("rear", -T, W + T, -T, H, g("rear")); s = p["skylight"]; wall("roof", F0 - T, L + T, -T, W + T, [s], "ceil"); box((0, L, 0, W, -140, 0), "floor", 0); box((d[0], d[1], W + 40, W + 90, 0, 2000), "high"); box((d[0] + 60, d[0] + 95, W + 10, W + 40, 900, 1200), "dark")
    if F0: wall("south", F0 - T, 0, Z - 160, H, hi("south")); wall("far", F0 - T, 0, Z - 160, H, hi("far")); wall("front", -T, W + T, Z - 160, H, []); box((F0, 0, 0, W, Z - 160, Z), "floor", 0); box((-40, 0, 0, W, 0, Z - 160), "wall", 0)
    else: wall("front", -T, W + T, -T, H, [])
    a = max(s[1] + 330, 0); box((a, L - 300, 300, W - 330, H - 40, H - 15), "foam", 6) if sch != "A" else None      # A has no sound patch: no bare foam inside

    def plant(x, y, z, r, h, m, n):
        v, f = [], []
        for _ in range(n):
            a, e, l = random.uniform(0, 6.283), random.uniform(.2, 1.3), r * random.uniform(.6, 1.15); c = Vector((x, y, z + h * random.uniform(0, .75))); t = c + Vector((math.cos(a) * l * math.cos(e), math.sin(a) * l * math.cos(e), l * math.sin(e) * .8)); sd = Vector((-math.sin(a), math.cos(a), .15)) * l * .24; i = len(v)
            for k, wd in ((0, .15), (.35, 1), (.7, .75)): c2 = c.lerp(t, k) + Vector((0, 0, l * .14 * math.sin(k * 3.1))); v += [c2 + sd * wd, c2 - sd * wd]
            v.append(t); f += [(i, i + 2, i + 3, i + 1), (i + 2, i + 4, i + 5, i + 3), (i + 4, i + 6, i + 5)]
        me = bpy.data.meshes.new("p"); me.from_pydata(v, [], f); me.shade_smooth(); o = bpy.data.objects.new("p", me); o.data.materials.append(M[m]); S.collection.objects.link(o)

    def cabinet(q, m, side=-1, doors=2, plinth=True):
        """Carcass with proud fronts, shadow gaps and a finger groove along the top edge. side: -1 opens to the sun side, +1 to the far side"""
        z0 = q[4] + (75 if plinth else 0); y0, y1 = (q[2] + 18, q[3]) if side < 0 else (q[2], q[3] - 18); box((q[0], q[1], y0, y1, z0, q[5]), "high" if m == "high" else "low", 2); plinth and box((q[0], q[1], y0 + (50 if side < 0 else 0), y1 - (0 if side < 0 else 50), q[4], z0), "dark", 0); w = (q[1] - q[0]) / doors; f = (q[2], q[2] + 17) if side < 0 else (q[3] - 17, q[3])
        for i in range(doors): box((q[0] + i * w + 2, q[0] + (i + 1) * w - 2, *f, z0 + 3, q[5] - 26), m, 3)

    def top(q): box((q[0], q[1], q[2] - 8, q[3], q[5], q[5] + 22), "top", 3)

    k = B["kitchen"]; cabinet([*k[:5], k[5] - 22], "low", doors=3); top([*k[:5], k[5] - 22]); h = B["hob cupboard"]; cabinet([*h[:5], h[5] - 22], "low", doors=1); top([*h[:5], h[5] - 22]); box((h[0] + 60, h[1] - 60, h[2] + 80, h[3] - 80, 900, 905), "dark", 2); box((k[0] + 40, k[0] + 420, k[2] + 90, k[3] - 130, 899, 903), "metal", 2)
    box((k[0] + 215, k[0] + 239, k[3] - 95, k[3] - 71, 900, 1160), "dark", 8); box((k[0] + 217, k[0] + 237, k[3] - 270, k[3] - 71, 1145, 1163), "dark", 8); box((h[0], h[1], W - 6, W, 922, 1550), "metal" if sch != "C" else "wall", 0); strip((h[0] + 40, h[1] - 40, h[2] + 262, h[2] + 270, 1546, 1549)); w = B["wall cupboards"]; cabinet(w, "high", doors=2, plinth=False)
    y = B["power bay"]; box((*y[:4], y[4], y[5]), "high", 6); [box((u, u + 3, y[2] - 1, y[2] + 2, y[4] + 25, y[5] - 25), "dark", 0) for u in ((y[0] + y[1]) / 2,)]; strip((y[0] + 60, y[1] - 60, y[2] + 26, y[2] + 34, y[4] - 5, y[4] - 1)); n = B["shelf over the window"]; box((n[0], n[1], n[2], n[3], n[4], n[4] + 18), "low"); strip((n[0] + 30, n[1] - 30, n[2] + 22, n[2] + 30, n[4] - 5, n[4] - 1))
    [box((n[0] + 40 + i * 98, n[0] + 118 + i * 98, n[2] + 50, n[2] + 128, n[4] + 18, n[4] + 130 + 25 * (i % 3)), ("linen", "cloth2", "glass")[i % 3], 8) for i in range(8)]; box((n[0], n[1], n[2], n[2] + 10, n[4] + 60, n[4] + 72), "dark", 3)
    for q in ("bay panel 1", "bay panel 2"): box(B[q], "low", 2)
    if sch != "C": box((h[1] - 4, h[1], h[2], W, 922, B["bay panel 1"][5]), "metal", 0)      # steel beside the hob, no oak
    lo_ = B["low shelves"]; mb = B["third mushroom box"]; cabinet([*mb[:4], 0, mb[5]], "low", doors=1); st = B["stacked shelves"]; r = B["root trays, vines above"]
    for z in range(3):
        zz = lo_[4] + z * 385; box((lo_[0], lo_[1], lo_[2] + 40, lo_[3], zz, zz + 40), "linen"); eve or box((lo_[0] + 30, lo_[1] - 30, lo_[2] + 160, lo_[3] - 160, zz + 350, zz + 358), "grow", 0); [plant((lo_[0] + 90 + a * 175) / 1000, (lo_[2] + b) / 1000, (zz + 40) / 1000, .09, .12, "leaf2" if (a + z) % 2 else "leaf", 26) for a in range(4) for b in (140, 360)]
        h3 = (st[5] - st[4]) / 3; zz = st[4] + z * h3; box((st[0], st[1], 0, st[3], zz - 8, zz + 14), "low" if sch != "B" else "high", 2); box((st[0] + 20, st[1] - 20, 30, st[3] - 25, zz + 14, zz + 60), "linen"); eve or box((st[0] + 40, st[1] - 40, 150, 380, zz + h3 - 24, zz + h3 - 16), "grow", 0); [plant((st[0] + 100 + a * 160) / 1000, (150 + b * 220) / 1000, (zz + 60) / 1000, .09, .06 if z == 0 else .13, "leaf2" if (a + z) % 2 else "leaf", 26) for a in range(6) for b in range(2)]
    [box((u, u + 15, 0, st[3], st[4], st[5]), "high", 2) for u in (st[0], st[1] - 15)]; box((st[0] + 15, st[1] - 15, st[3] - 5, st[3] - 2, st[4] + 14, st[5]), "glass", 0)
    cabinet([r[0], r[1], 0, r[3], 0, 500], "low", side=1, doors=3); box((r[0] + 5, r[1] - 5, 40, r[3] - 25, 500, 690), "dark", 6); [plant((r[0] + 120 + i * (r[1] - r[0] - 240) / 9) / 1000, (240 + j * 190) / 1000, .68, .14, .24, "leaf2" if (i + j) % 3 else "leaf", 40) for i in range(10) for j in range(3)]
    for i in range(11):
        x = p["vines"][0] + 80 + i * (p["vines"][1] - p["vines"][0] - 160) / 10; box((x - 1.5, x + 1.5, 158, 161, 700, 2400), "linen", 0); [plant(x / 1000, .16, .8 + j * .15, .11, .13, "leaf", 16) for j in range(7 + i % 4)]
        for j in range(3 if i % 2 else 0): bpy.ops.mesh.primitive_uv_sphere_add(radius=.023, location=(x / 1000 + .03, .25, 1.0 + j * .3 + random.random() * .1)); bpy.context.object.data.materials.append(M["tomato"]); bpy.ops.object.shade_smooth()
    [box((r[0] + (r[1] - r[0]) * i / 3 - 7, r[0] + (r[1] - r[0]) * i / 3 + 7, r[3] - 14, r[3], 690, 2000), "dark", 2) for i in range(4)]; box((r[0] + 7, r[1] - 7, r[3] - 7, r[3] - 3, 690, 2000), "glass", 0); box((r[0], r[1], r[3] + 3, r[3] + 75, 1880, 1953), "ceil", 4); box((r[0], r[1], r[3] - 6, r[3] - 3, 2000, H), "ceil", 0); box((r[1] - 3, r[1], st[3], r[3], 2000, H), "ceil", 0)      # cassette of the garden blind
    if eve: box((r[0] + 6, r[1] - 6, r[3] + 4, r[3] + 7, 520, 1880), "blind", 0); box((r[1] + 2, r[1] + 5, st[3], r[3] + 7, 690, 2000), "blind", 0); box((r[0] + 4, r[1] - 4, r[3] - 2, r[3] + 14, 505, 525), "dark", 3); box((st[0], st[1], st[3] + 4, st[3] + 7, st[4] + 5, st[5]), "blind", 0); box((lo_[0], lo_[1], lo_[2] - 8, lo_[2] - 5, 175, 1330), "blind", 0)
    dm = B["dosing machine"]; cabinet([dm[0] - 25, dm[1] + 25, 0, dm[3] + 8, 0, 1290], "low", side=1, doors=2); m = B["cleaning, mushrooms"]; cabinet([*m[:4], 0, 2100], "high", side=1, doors=1)
    for q in ("bath wall", "stair wall", "bath side wall", "bed wall"): q in B and box(B[q], "wall", 3)
    bd = p["bath_door"]; box((bd[0], bd[1], bd[2], bd[3], 0, 2100), "high", 3); box((bd[1], bd[1] + 6, bd[3] - 120, bd[3] - 90, 850, 1250), "dark", 3); strip((bd[1] + 2, bd[1] + 6, bd[2] + 20, bd[3] - 20, 12, 18), "path")
    for q in ("climate units", "climate units 2"): box(B[q], "ceil", 8)
    t = B["trough, garden unit"]; box((t[0], t[1], t[2] + 60, t[3], 2085, 2105), "ceil", 2); strip((k[0] + 20, k[1] - 20, k[2] + 30, k[2] + 38, 872, 876)); strip((h[0] + 20, h[1] - 20, h[2] + 30, h[2] + 38, 872, 876))
    # table and seats; the shade hangs above the seated eye, so that the long view stays free
    t = B["table"]; box((*t[:4], t[5] - 25, t[5]), "oak" if sch != "B" else "high", 10); cx, cy = (t[0] + t[1]) / 2, (t[2] + t[3]) / 2; box((cx - 35, cx + 35, cy - 35, cy + 35, 0, t[5] - 25), "dark", 8)
    for q in ("sun bench", "far bench"):
        q_ = B[q]; sd = 1 if q_[2] < 700 else -1; cabinet([*q_[:5], q_[5] - 82], "low", side=sd, doors=2 if q_[1] - q_[0] > 700 else 1); box((q_[0] + 3, q_[1] - 3, q_[2] + 3, q_[3] - 3, q_[5] - 82, q_[5]), "cloth", 24)
    cups = ((-170, -120), (120, 80))
    for a, b in cups: bpy.ops.mesh.primitive_cylinder_add(radius=.115, depth=.012, location=((cx + a) / 1000, (cy + b) / 1000, t[5] / 1000 + .006), vertices=48); bpy.context.object.data.materials.append(M["linen"]); bpy.ops.mesh.primitive_cylinder_add(radius=.034, depth=.085, location=((cx + a) / 1000 + .16, (cy + b) / 1000, t[5] / 1000 + .043), vertices=32); bpy.context.object.data.materials.append(M["cloth2"])
    plant(cx / 1000, cy / 1000, t[5] / 1000 + .04, .11, .07, "leaf2", 46); bpy.ops.mesh.primitive_cylinder_add(radius=.09, depth=.06, location=(cx / 1000, cy / 1000, t[5] / 1000 + .03), vertices=48); bpy.context.object.data.materials.append(M["oak"])
    lx, ly, lz = cx / 1000, cy / 1000, 1.64; bpy.ops.mesh.primitive_cone_add(radius1=.07, radius2=.045, depth=.10, location=(lx, ly, lz), end_fill_type="NOTHING", vertices=48); o = bpy.context.object; o.data.materials.append(M["shade"]); o.modifiers.new("s", "SOLIDIFY").thickness = .003; bpy.ops.object.shade_smooth(); bpy.ops.mesh.primitive_uv_sphere_add(radius=.022, location=(lx, ly, lz + .015)); bpy.context.object.data.materials.append(M["strip"])
    box((cx - 7, cx + 7, st[3], cy, 1690, 1704), "dark", 4); box((cx - 20, cx + 20, st[3], st[3] + 14, 1660, 1735), "dark", 4)
    # bed
    b = B["bed"]; bz = b[4]; mt = b[5]; box((*b[:4], bz, bz + 60), "low", 6); box((b[0] + 10, b[1] - 10, b[2] + 10, b[3] - 10, mt - 130, mt + 20), "linen", 40)
    for q, mm, z in (((b[0] + 560, b[1] + 4, b[2] - 4, b[3] + 12), "linen", 45), ((b[0] + 1250, b[1] + 8, b[2] - 6, b[3] + 16), "cloth", 62)): box((*q, mt - 95, mt + z), mm, 28)
    for yy in (b[2] + 80, b[2] + 800): o = box((b[0] + 70, b[0] + 450, yy, yy + 640, mt + 20, mt + 140), "linen", 0); bv = o.modifiers.new("b", "BEVEL"); bv.width = .055; bv.segments = 6; bpy.ops.object.shade_smooth()
    x0 = F0; box((x0, x0 + 18, b[2] + 0, b[3], mt + 20, mt + 330), "oak" if sch != "B" else "high", 6)
    for yy in (b[2] + 400, b[2] + 1120): box((x0 + 18, x0 + 90, yy - 12, yy + 12, mt + 300, mt + 316), "dark", 4); bpy.ops.mesh.primitive_cylinder_add(radius=.032, depth=.06, location=((x0 + 100) / 1000, yy / 1000, (mt + 292) / 1000), vertices=32); bpy.context.object.data.materials.append(M["dark"]); bpy.ops.mesh.primitive_cylinder_add(radius=.027, depth=.004, location=((x0 + 100) / 1000, yy / 1000, (mt + 260) / 1000), vertices=32); bpy.context.object.data.materials.append(M["strip"])
    strip((b[0] + 100, b[1] - 60, b[3] - 40, b[3] - 32, bz + 8, bz + 12), "path")
    if F0:
        c = B["clothes shelf"]; [box((*c[:4], z, z + 15), "low", 2) for z in (c[4], c[4] + 440, c[5] - 15)]; [box((c[0] + 8, c[1] - 8, 15 + i * 310, 305 + i * 310, z, z + 330), "linen" if (i + z) % 2 else "cloth", 14) for i in range(3) for z in (c[4] + 18, c[4] + 458)]; s_ = B["stairs"]; w5 = (s_[1] - s_[0]) / 4
        for i in range(1, 5): e = s_[1] - (i - 1) * w5; zt = Z / 5 * i; box((e - w5, e, s_[2], s_[3], 0, zt - 22), "low", 2); box((e - w5, e + 18, s_[2], s_[3], zt - 22, zt), "floor", 3); strip((e + 1, e + 4, s_[2] + 40, s_[3] - 40, zt - 40, zt - 34), "path")
    # outside world
    box((-60000, 60000, -60000, 60000, -900, -840), "ground", 0)
    for i in range(46): a_, D = random.uniform(0, 6.28), random.uniform(18, 48); [plant(D * math.cos(a_) + 3, D * math.sin(a_), random.uniform(-.5, 1.2), 2.6, 3.4, "leaf", 60)]
    wd = bpy.data.worlds.new("w"); S.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.62, .76, 1, 1) if not eve else (.05, .09, .22, 1); bg.inputs[1].default_value = 1.7 if not eve else .10
    if not eve: sn = bpy.data.lights.new("sun", "SUN"); sn.energy = 4.2; sn.angle = .012; sn.color = (1, .92, .80); so = bpy.data.objects.new("sun", sn); so.rotation_euler = Vector((-.45, 1, -1.05)).to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(so)
    cd = bpy.data.cameras.new("c"); cd.lens = lens; cd.clip_start = .03; c = bpy.data.objects.new("c", cd); e, to = Vector(eye) / 1000, Vector(to) / 1000; c.location = e; c.rotation_euler = (to - e).to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(c); S.camera = c; S.view_settings.exposure = expo; S.render.filepath = str(Path(out) / f"{name}.png"); bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    for v in sys.argv[2:] or VIEWS: main(sys.argv[1], v)
