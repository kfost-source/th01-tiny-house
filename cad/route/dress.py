# SPDX-License-Identifier: GPL-3.0-or-later
"""Real-looking materials, plants, cloth and light for a built part group, and one picture. No part is moved or reshaped; everything added here stands in the collection "TH01 visual only".

python cad/route/dress.py JOBFOLDER SHOTS.yaml OUT.blend PICTURES [--draft HOUSEDRAFT] [--only B] [--samples 128]
JOBFOLDER: _scratch/cad/<model> after build.py. With --plan PLAN.yaml --surfaces SURFACES.yaml it is the whole house, and its shell and plain blocks get the colors of the interior plan. HOUSEDRAFT: job folder of a built house draft (job.json, mesh, plan.yaml), only read; its shell and plain blocks stand around our parts as background. One render at a time.
"""
import json, math, os, random, subprocess, sys
from pathlib import Path
# blocks of the house draft that our groups replace, by part number without TH01- and revision
REPLACED = {"kitchen": ["INT-KIT-20", "INT-STR-2005", "INT-STR-2008", "PWR-INV-2001"], "garden_fittings": ["GRW-LED-3301", "GRW-SHV-3", "GRW-SUN-3"], "living": ["INT-LNG-20"], "bed": ["INT-BED-2001", "INT-STR-2004"], "bath": ["BTH-", "INT-STR-2001", "INT-LIN-2001"], "stairs": ["INT-STP-2001"]}
REPLACED["kitchen_garden"] = REPLACED["kitchen"] + REPLACED["garden_fittings"]


def main():
    import argparse, yaml
    sys.path.insert(0, str(Path(__file__).resolve().parent)); from models import garden_fittings, shapes
    a = argparse.ArgumentParser(); [a.add_argument(n, type=Path) for n in ("job", "shots", "out", "pictures")]; a.add_argument("--draft", type=Path); a.add_argument("--plan", type=Path); a.add_argument("--surfaces", type=Path); a.add_argument("--only", default=""); a.add_argument("--samples", type=int, default=128); a.add_argument("--size", type=int, default=1600); a = a.parse_args()
    J = json.loads((a.job / "job.json").read_text(encoding="utf-8")); C = yaml.safe_load(a.shots.read_text(encoding="utf-8")); a.pictures.mkdir(parents=True, exist_ok=True); a.out.parent.mkdir(parents=True, exist_ok=True); from spec import FINISHES, NOTICE
    move = [0, 0, 0]; back = []
    if a.draft:
        plan = yaml.safe_load((a.draft / "plan.yaml").read_text(encoding="utf-8")); move = [-plan["coupler_x"], -plan["body"]["width"] / 2, plan["body"]["floor_above_road"]]
        for q in json.loads((a.draft / "job.json").read_text(encoding="utf-8"))["parts"]:
            if q["number"][5:].startswith(tuple(REPLACED.get(J["model"], []))) or q["system"] == "CHA" or q["props"]["Description"].startswith(("stool", "seat", "table", "rear steps", "catch tank")): continue
            back.append(dict(number=q["number"], mesh=str((a.draft / "mesh" / f"{q['number']}.npz").resolve()), at=[m for m in q["at"] if m], text=q["props"]["Description"], system=q["system"], assembly=q["assembly"], material=str(q["look"]["material"])))
    whole = {}
    if a.plan:                             # JOBFOLDER is the whole house: its plain blocks and shell get the interior plan's surfaces
        import looks
        plan, S = (yaml.safe_load(f.read_text(encoding="utf-8")) for f in (a.plan, a.surfaces)); move = [-plan["coupler_x"], -plan["body"]["width"] / 2, plan["body"]["floor_above_road"]]; names = {x["name"] for x in plan["blocks"]}
        F = {k: [v["color"], v["roughness"], v["metallic"], v["see_through"]] for k, v in S["finishes"].items()} | looks.EXTRA; whole = {q["number"]: [k, *F[k]] for q in J["parts"] if not q["props"]["FinishID"].startswith("FIN-QO-") for k in [looks.choose(q, names, F, S)]}
    todo = dict(whole=whole, shift=[0, 0, 0] if whole or J["model"] == "kitchen_garden" else move, notice=NOTICE, blend=str((a.job / "out/blender" / f"{J['model']}.blend").resolve()), out=str(a.out.resolve()), pictures=str(a.pictures.resolve()), looks={k: v for k, v in FINISHES.items()}, home={q["number"]: q["states"].get("home", q["at"]) for q in J["parts"]}, move=move, back=back, spots=garden_fittings.spots() if whole or J["model"] in ("kitchen_garden", "garden_fittings") else {}, gutter=garden_fittings.D["rack"]["gutter"] | {"x": shapes.places(garden_fittings.D)[0]["root trays, vines above"][0], "strings": garden_fittings.D["string"]["n"]}, pan=[(v - 2 * garden_fittings.D["clay"]["basket"][3]) / 1000 for v in garden_fittings.D["clay"]["basket"][:2]], tilt=garden_fittings.D["rack"]["root_tray"]["tilt"], shots={k: v for k, v in C["shots"].items() if not a.only or k[0] in a.only.split(",")}, frame=C["frame"], samples=a.samples, size=a.size, model=J["model"], names={q["number"]: q["props"]["Description"] for q in J["parts"]})
    t = a.job / "dress.json"; t.write_text(json.dumps(todo), encoding="utf-8"); p = subprocess.run([os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", __file__], env={**os.environ, "TH01_DRESS": str(t.resolve())}, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=3000); (a.job / "dress.log").write_text(p.stdout + p.stderr, encoding="utf-8")
    if "DRESS DONE" not in p.stdout: raise SystemExit("not finished, see dress.log in the job folder\n" + (p.stdout + p.stderr)[-2500:])
    stamp(a.pictures, todo["shots"]); print("\n".join(l for l in p.stdout.splitlines() if l.startswith("DRESS")))


def stamp(folder, shots):
    """The words that must stand on every picture."""
    from PIL import Image, ImageDraw, ImageFont
    for k, s in shots.items():
        f = folder / f"{k.split()[0]}.png"; im = Image.open(f).convert("RGB"); h = max(18, im.height // 42); bar = Image.new("RGB", (im.width, im.height + h * 2), (246, 244, 238)); bar.paste(im, (0, 0)); font = ImageFont.load_default(size=int(h * .85)); ImageDraw.Draw(bar).text((h // 2, im.height + h // 2), f"Design draft, still to be built. Impression for looking only. Lens {s['lens']} mm. {s.get('words', '')}".strip(), fill=(50, 60, 55), font=font); bar.save(f)


def scrub(f):
    """As in blender_job.py: no private folder may stay in the file."""
    import re, zstandard
    d = f.read_bytes(); d = zstandard.ZstdDecompressor().stream_reader(d, read_across_frames=True).read() if d[:4] == b"\x28\xb5\x2f\xfd" else d; home = os.path.basename(os.path.expanduser("~")).encode(); d = re.sub(rb"(?i)(?:[a-z]:[\\/]+users|/home|/users)[\\/][^\0]*", lambda m: b"\0" * len(m[0]), d)
    if len(home) > 3 and home.lower() in d.lower(): raise RuntimeError("a private folder name is still in the .blend file")
    f.write_bytes(zstandard.ZstdCompressor(level=9).compress(d))


# ---------------------------------------------------------------- inside Blender
def blender():
    import bpy, numpy as np
    from mathutils import Matrix, Vector
    J = json.loads(Path(os.environ["TH01_DRESS"]).read_text(encoding="utf-8")); bpy.ops.wm.open_mainfile(filepath=J["blend"]); sc = bpy.context.scene; rnd = random.Random(1); at = lambda q: Vector([(a + b) / 1000 for a, b in zip(q, J["move"])]); dark = lambda s: s["light"] in ("evening", "dusk")
    vis = bpy.data.collections["TH01 visual only"]; glow = []

    def nodes(m): t = m.node_tree; return t, next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"), t.links.new
    def new(name, c, rough=.5, metal=0):
        m = bpy.data.materials.new(name); m.use_nodes = True; m.diffuse_color = (*c, 1); t, n, _ = nodes(m); n.inputs["Base Color"].default_value = (*c, 1); n.inputs["Roughness"].default_value = rough; n.inputs["Metallic"].default_value = metal; return m

    def surface(m, c, rough, pattern, bevel=0):
        """Texture by formula in the part's own axes, meters; no picture files."""
        t, n, link = nodes(m); add = lambda k, **v: (lambda x: ([setattr(x, a, b) for a, b in v.items()], x)[1])(t.nodes.new(k)); co = add("ShaderNodeTexCoord").outputs["Object"]; mp = add("ShaderNodeMapping"); link(co, mp.inputs[0]); noise = add("ShaderNodeTexNoise"); link(mp.outputs[0], noise.inputs["Vector"]); bump = add("ShaderNodeBump")
        scale, size, detail, strength, dist = {"brushed": ((3, 900, 900), 1, 3, .06, .0002), "oak": ((2.2, 38, 38), 1.6, 8, .10, .0004), "enamel": ((1, 1, 1), 90, 1, .04, .0004), "sand": ((1, 1, 1), 700, 4, .05, .0002), "wool": ((1, 1, 1), 900, 5, .6, .0012), "linen": ((1, 1, 1), 1200, 3, .45, .0006)}.get(pattern, ((1, 1, 1), 450, 2, .03, .0002))
        mp.inputs["Scale"].default_value = scale; noise.inputs["Scale"].default_value = size; noise.inputs["Detail"].default_value = detail; bump.inputs["Strength"].default_value = strength; bump.inputs["Distance"].default_value = dist; link(noise.outputs[0], bump.inputs["Height"]); link(bump.outputs[0], n.inputs["Normal"])
        if bevel: b = add("ShaderNodeBevel"); b.inputs["Radius"].default_value = bevel; link(b.outputs[0], bump.inputs["Normal"])
        r = add("ShaderNodeMapRange"); r.inputs["To Min"].default_value = max(0, rough - .08); r.inputs["To Max"].default_value = min(1, rough + .08); link(noise.outputs[0], r.inputs[0]); link(r.outputs[0], n.inputs["Roughness"])
        if pattern == "cells":                 # rows of half cells with thin light lines between them
            br = add("ShaderNodeTexBrick"); br.offset = 0; br.inputs["Scale"].default_value = 1; br.inputs["Brick Width"].default_value = .0838; br.inputs["Row Height"].default_value = .0880; br.inputs["Mortar Size"].default_value = .0011; br.inputs["Mortar Smooth"].default_value = 0; br.inputs["Color1"].default_value = (*c, 1); br.inputs["Color2"].default_value = (*[x * 1.5 for x in c], 1); br.inputs["Mortar"].default_value = (.16, .17, .18, 1); link(co, br.inputs["Vector"]); link(br.outputs[0], n.inputs["Base Color"])
        spread = {"oak": (.62, 1.18), "sand": (.86, 1.10), "wool": (.75, 1.2), "linen": (.9, 1.06)}.get(pattern)
        if spread:
            ramp = add("ShaderNodeValToRGB"); e = ramp.color_ramp.elements; e[0].position, e[1].position = .32, .68; e[0].color, e[1].color = [(*[min(1, x * k) for x in c], 1) for k in spread]; link(noise.outputs[0], ramp.inputs[0]); link(ramp.outputs[0], n.inputs["Base Color"])

    def clear(name, c, rough, through):
        m = new(name, c, rough); t, n, link = nodes(m); a, b, mix = (t.nodes.new("ShaderNode" + k) for k in ("BsdfTransparent", "BsdfGlossy", "MixShader")); b.inputs["Roughness"].default_value = rough; mix.inputs[0].default_value = 1 - through; link(a.outputs[0], mix.inputs[1]); link(b.outputs[0], mix.inputs[2]); link(mix.outputs[0], next(x for x in t.nodes if x.type == "OUTPUT_MATERIAL").inputs[0]); m.diffuse_color = (*c, .2); return m

    def smooth(me): me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(32))
    for m in list(bpy.data.materials):
        k = J["looks"].get(m.name)
        if not k: continue
        if k.get("glow"): t, n, _ = nodes(m); warm = k["glow"] == "warm"; n.inputs["Emission Color"].default_value = (1, .62, .32, 1) if warm else (1, .93, .88, 1); n.inputs["Emission Strength"].default_value = 0; glow.append((n, 14 if warm else 0))
        else: surface(m, k["color"], k["roughness"], k.get("pattern", "paint"))
        if k.get("see_through"): t, n, _ = nodes(m); n.inputs["Transmission Weight"].default_value = k["see_through"]; n.inputs["IOR"].default_value = 1.5
    ours = [o for o in bpy.data.objects if o.type == "MESH"]; film = clear("LOOK clear film", (.95, .96, .95), .08, .94); pane = clear("LOOK window glass", (.95, .97, .96), .02, .96)
    def house(k, c, rough, metal):
        n = "HOUSE " + k
        if n not in bpy.data.materials: surface(new(n, c, rough, metal), c, rough, {"FIN-QO-FLOOR": "sand", "FIN-QO-STEEL": "brushed", "FIN-QO-OAK": "oak", "FIN-QO-LINEN": "linen", "FIN-QO-MOSS": "wool"}.get(k, "paint"))
        return bpy.data.materials[n]
    for me in {o.data for o in ours}: smooth(me)
    for o in ours:
        d = str(o.get("Description", ""))
        if "ilm 0.1" in d: o.data.materials.clear(); o.data.materials.append(film)
        if (J["looks"].get(o.data.materials[0].name if o.data.materials else "") or {}).get("see_through"): o.data.materials.clear(); o.data.materials.append(pane)
        if w := J["whole"].get(o.name.split("#")[0]):
            k, c, rough, metal, through = w; o.data.materials.clear()
            o.data.materials.append(film if k == "FIN-QO-FILM" else pane if through > .3 else house(k, c, rough, metal))

    # ---- the rest of the house as background, from the draft
    bg = bpy.data.collections.new("TH01 background, plain blocks of the draft"); vis.children.link(bg); B = {}
    def back(name, c, rough=.6, pattern="paint", metal=0):
        if name not in B: B[name] = new("LOOK " + name, c, rough, metal); surface(B[name], c, rough, pattern, .002)
        return B[name]
    for q in J["back"]:
        t = q["text"].lower(); white = (.80, .78, .71)
        if q["material"] == "glass": m = pane
        elif q["material"] == "rubber": m = back("rubber", (.05, .05, .05), .8)
        elif t == "roof inside skin": m = back("ceiling", (.86, .85, .81), .95)
        elif t in ("floor top skin", "deck top skin"): m = back("linoleum", (.52, .48, .40), .45, "sand")
        elif q["system"] == "SHL": m = back("frames", (.86, .86, .84), .5) if q["assembly"] in ("WIN", "DOR", "SKY") else back("wall", white, .92)
        elif t == "stairs": m = back("oak", (.50, .34, .19), .5, "oak")
        elif t == "extinguisher": m = back("red", (.6, .04, .03), .35)
        elif "climate unit" in t or t in ("basin", "toilet"): m = back("white plastic", (.84, .84, .81), .3)
        elif q["material"] in ("steel", "aluminium", "stainless"): m = back("metal", (.62, .63, .62), .35, "brushed", 1)
        else: m = back("fronts", (.845, .82, .75), .55)
        z = np.load(q["mesh"]); me = bpy.data.meshes.new("BG " + q["number"]); me.from_pydata((z["v"] / 1000).tolist(), [], z["f"].tolist()); me.materials.append(m); smooth(me)
        for w in q["at"]: o = bpy.data.objects.new("BG " + q["number"], me); o.matrix_world = Matrix([[*r[:3], r[3] / 1000] for r in w] + [[0, 0, 0, 1]]); bg.objects.link(o)

    # ---- plants: leaves are bent sheets with a middle rib; each kind has four shapes, used again and again
    def leafmat(name, c, vein, split=.35):
        m = new("LEAF " + name, c, .45); t, n, link = nodes(m); uv = t.nodes.new("ShaderNodeTexCoord").outputs["UV"]; sep = t.nodes.new("ShaderNodeSeparateXYZ"); link(uv, sep.inputs[0]); w = t.nodes.new("ShaderNodeTexWave"); w.wave_type = "BANDS"; w.bands_direction = "DIAGONAL"; w.inputs["Scale"].default_value = 5; w.inputs["Distortion"].default_value = 1.5; link(uv, w.inputs["Vector"])
        mid = t.nodes.new("ShaderNodeMath"); mid.operation = "SUBTRACT"; mid.inputs[1].default_value = .5; link(sep.outputs[0], mid.inputs[0]); ab = t.nodes.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; link(mid.outputs[0], ab.inputs[0]); rib = t.nodes.new("ShaderNodeMapRange"); rib.inputs[1].default_value, rib.inputs[2].default_value, rib.inputs[3].default_value, rib.inputs[4].default_value = .0, .07, 1, 0; link(ab.outputs[0], rib.inputs[0])
        info = t.nodes.new("ShaderNodeObjectInfo"); hsv = t.nodes.new("ShaderNodeHueSaturation"); vr = t.nodes.new("ShaderNodeMapRange"); vr.inputs[3].default_value, vr.inputs[4].default_value = .8, 1.25; link(info.outputs["Random"], vr.inputs[0]); link(vr.outputs[0], hsv.inputs["Value"]); hsv.inputs["Color"].default_value = (*c, 1); mix = t.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; ins = [i for i in mix.inputs if i.type == "RGBA"]; link(hsv.outputs[0], ins[0]); ins[1].default_value = (*vein, 1); link(rib.outputs[0], mix.inputs[0]); col = next(o for o in mix.outputs if o.type == "RGBA"); link(col, n.inputs["Base Color"])
        bump = t.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = .25; bump.inputs["Distance"].default_value = .001; link(w.outputs[0], bump.inputs["Height"]); link(bump.outputs[0], n.inputs["Normal"]); tr = t.nodes.new("ShaderNodeBsdfTranslucent"); tr.inputs[0].default_value = (min(1, c[0] * 2.2), min(1, c[1] * 1.8), c[2] * .8, 1); ms = t.nodes.new("ShaderNodeMixShader"); ms.inputs[0].default_value = split; link(n.outputs[0], ms.inputs[1]); link(tr.outputs[0], ms.inputs[2]); link(ms.outputs[0], next(x for x in t.nodes if x.type == "OUTPUT_MATERIAL").inputs[0]); return m

    class Plant:
        """Collects leaves and stalks of one plant as one mesh, meters, root at the origin."""
        def __init__(s): s.v, s.f, s.u, s.m = [], [], [], []
        def leaf(s, foot, turn, rise, long, wide, bend=1.0, ruffle=0.0, shape=.55, mat=0, nx=6, ny=10, lobes=0):
            i0 = len(s.v); ph = rnd.random() * 6; z = foot[2]; y = 0; a = rise
            for j in range(ny + 1):
                k = j / ny; w = wide * (math.sin(math.pi * min(1, k ** shape)) ** .8 if 0 < k < 1 else .04) * (1 - lobes * .5 * (math.sin(k * math.pi * 5) ** 2)); da = bend / ny
                for i in range(nx + 1):
                    c = i / nx - .5; r = ruffle * abs(c) * 2 * math.sin(k * 23 + ph + i) * wide; cup = abs(c) ** 1.6 * wide * .5; px, py, pz = c * w, y - math.sin(a) * (cup + r), z + math.cos(a) * (cup + r); ct, st = math.cos(turn), math.sin(turn); s.v.append((foot[0] + px * ct - py * st, foot[1] + px * st + py * ct, pz)); s.u.append((i / nx, k))
                y += math.cos(a) * long / ny; z += math.sin(a) * long / ny; a -= da
            for j in range(ny):
                for i in range(nx): q = i0 + j * (nx + 1) + i; s.f.append((q, q + 1, q + nx + 2, q + nx + 1)); s.m.append(mat)
        def broad(s, foot, turn, size, sag=.5, lobes=5, cut=.22, mat=0, rings=6, n=40):
            """Broad leaf on a stalk, as cucumber, bean or sweet potato has it: heart-shaped foot, `lobes` soft points, sagging rim, raised between the veins. Its texture coordinate runs across the middle rib."""
            i0 = len(s.v); ph = rnd.random() * 6; ct, st = math.cos(turn), math.sin(turn); tilt = rnd.uniform(.1, .5) + sag * .5
            for j in range(rings + 1):
                q = j / rings
                for i in range(n):
                    a = 2 * math.pi * i / n; tip = abs((a * lobes / (2 * math.pi)) % 1 - .5) * 2; R = size * (.62 + .38 * math.cos(a / 2) ** 2) * (1 - cut * (1 - tip) ** 1.5 + .015 * math.sin(a * 23)); R *= 1 - .75 * math.exp(-((a - math.pi) / .28) ** 2)
                    x, y = R * q * math.sin(a), R * q * math.cos(a) + size * .12; z = -sag * size * .55 * q ** 2 * (1 + .25 * math.sin(2 * a + ph)) + size * .05 * math.sin(a * lobes) ** 2 * q * (1 - q) * 4 + size * .025 * math.sin(a * 9 + ph) * q ** 3
                    y, z = y * math.cos(tilt) + z * math.sin(tilt), z * math.cos(tilt) - y * math.sin(tilt); s.v.append((foot[0] + x * ct - y * st, foot[1] + x * st + y * ct, foot[2] + z)); s.u.append((.5 + (.5 * tip * q + .08 if q else 0), q))
            for j in range(rings):
                for i in range(n): a, b = i0 + j * n + i, i0 + j * n + (i + 1) % n; s.f.append((a, b, b + n, a + n)); s.m.append(mat)
        def fruit(s, top, long, r, mat, belly=.5):
            """Hanging fruit with round ends, its stalk end at `top`."""
            k = 9; s.tube([(top[0], top[1], top[2] - long * (1 - math.cos(math.pi * i / k)) / 2) for i in range(k + 1)], [max(.0008, r * math.sin(math.pi * i / k) ** belly) for i in range(k + 1)], mat, 14)
        def tube(s, pts, r, mat=1, n=6):
            i0 = len(s.v)
            for k, q in enumerate(pts):
                d = (Vector(pts[min(k + 1, len(pts) - 1)]) - Vector(pts[max(k - 1, 0)])).normalized(); a = d.cross(Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))).normalized(); b = d.cross(a); rr = r[k] if isinstance(r, list) else r
                for i in range(n): w = 2 * math.pi * i / n; s.v.append(tuple(Vector(q) + a * rr * math.cos(w) + b * rr * math.sin(w))); s.u.append((i / n, k / len(pts)))
            for k in range(len(pts) - 1):
                for i in range(n): a, b = i0 + k * n + i, i0 + k * n + (i + 1) % n; s.f.append((a, b, b + n, a + n)); s.m.append(mat)
        def mesh(s, name, mats):
            me = bpy.data.meshes.new(name); me.from_pydata(s.v, [], s.f); uv = me.uv_layers.new(); [setattr(uv.data[l.index], "uv", s.u[l.vertex_index]) for l in me.loops]; [me.materials.append(x) for x in mats]; me.polygons.foreach_set("material_index", s.m); me.shade_smooth(); return me

    G = dict(green=leafmat("lettuce green", (.16, .34, .045), (.50, .62, .25)), red=leafmat("lettuce red", (.17, .045, .035), (.30, .30, .10)), dark=leafmat("kale", (.035, .115, .040), (.25, .40, .16)), basil=leafmat("basil", (.07, .23, .025), (.18, .36, .08)), vine=leafmat("vine", (.06, .19, .03), (.20, .36, .10)), leaf=leafmat("potato", (.07, .20, .045), (.20, .36, .12)), stalk=new("STALK green", (.20, .32, .09), .5), chard=new("STALK chard", (.55, .06, .10), .4), fruit=new("FRUIT cucumber", (.035, .11, .02), .35), tomato=new("FRUIT tomato", (.55, .035, .015), .2), yellow=new("FLOWER", (.85, .55, .03), .6))
    def lettuce(m, r=.105, n=26):
        p = Plant()
        for i in range(n): k = i / n; p.leaf((0, 0, .004), i * 2.4 + rnd.random() * .3, .35 + 1.05 * k, r * (1.12 - .45 * k) * rnd.uniform(.9, 1.1), r * .95 * (1 - .3 * k), .5 + .5 * k, .16, .75)
        return p.mesh("lettuce", [G[m], G["stalk"]])
    def upright(m, stalk, h=.22, n=9, ruffle=.12, wide=.075):
        p = Plant()
        for i in range(n):
            a = i * 2.4 + rnd.random() * .5; l = h * rnd.uniform(.35, .5); lean = rnd.uniform(.15, .45); top = (-math.sin(a) * l * math.sin(lean), math.cos(a) * l * math.sin(lean), l * math.cos(lean)); p.tube([(0, 0, 0), (top[0] * .4, top[1] * .4, top[2] * .5), top], [.004, .0035, .0025]); p.leaf(top, a, 1.35 - lean, h * rnd.uniform(.5, .65), wide * rnd.uniform(.85, 1.15), .9, ruffle, .6)
        return p.mesh("upright", [G[m], G[stalk]])
    def herb(m, h=.15, stems=5, wide=.03):
        p = Plant()
        for s in range(stems):
            a = s * 1.3 + rnd.random(); lx, ly = math.cos(a) * .028, math.sin(a) * .028; hh = h * rnd.uniform(.7, 1); p.tube([(lx * .2, ly * .2, 0), (lx * .7, ly * .7, hh * .5), (lx, ly, hh)], .0014)
            for k in range(1, 6):
                z = hh * k / 5; q = k / 5
                for o in (0, math.pi): p.leaf((lx * q, ly * q, z), a + k * 1.57 + o, .5, .045 * (1.15 - .35 * q), wide * (1.15 - .3 * q), .8, .03, .7, nx=4, ny=6)
        return p.mesh("herb", [G[m], G["stalk"]])
    def micro():
        p = Plant()
        for i in range(60):
            x, y = rnd.uniform(-.045, .045), rnd.uniform(-.055, .055); h = rnd.uniform(.035, .06); p.tube([(x, y, 0), (x, y, h)], .0006, n=3)
            for o in (0, math.pi): p.leaf((x, y, h), rnd.random() * 6 + o, .3, .012, .009, .3, 0, .7, nx=2, ny=2)
        return p.mesh("micro", [G["green"], G["stalk"]])
    def onion():
        p = Plant()
        for i in range(9): a = i * 2.4; l = rnd.uniform(.16, .26); b = rnd.uniform(.06, .3); x, y = math.cos(a) * .006, math.sin(a) * .006; p.tube([(x, y, 0), (x + math.cos(a) * l * b * .35, y + math.sin(a) * l * b * .35, l * .55), (x + math.cos(a) * l * b, y + math.sin(a) * l * b, l)], [.0030, .0026, .0006], 0, 8)
        return p.mesh("green onion", [G["stalk"]])
    def bush(m, h=.26, stems=5, size=.032):
        """Upright stems with leaves of five to seven leaflets, as a young potato plant has them."""
        p = Plant()
        for s in range(stems):
            a = s * 6.28 / stems + rnd.uniform(-.4, .4); lean = rnd.uniform(.12, .42); hh = h * rnd.uniform(.75, 1.05); at_ = lambda q: (math.cos(a) * lean * hh * q ** 1.4, math.sin(a) * lean * hh * q ** 1.4, hh * q); p.tube([at_(q / 5) for q in range(6)], [.0045, .0042, .0038, .0034, .003, .0022])
            for k in range(2, 8):
                o = at_(k / 7); t = a + k * 2.4; l = .085 * (1.2 - .08 * k); d = (-math.sin(t), math.cos(t)); end = (o[0] + d[0] * l, o[1] + d[1] * l, o[2] + l * .35); p.tube([o, end], .0013)
                for i, w in ((0, 0), (1, 1), (1, -1), (2, 1), (2, -1)): c = 1 - .36 * i; p.leaf(tuple(u + (v - u) * c for u, v in zip(o, end)), t + w * 1.25, .25, size * (1.6 - .3 * i), size * (1.0 - .18 * i), .7, .05, .7, nx=4, ny=7)
        return p.mesh("bush", [G[m], G["stalk"]])
    def trailing():
        """Sweet potato: runners along the bed, heart-shaped leaves standing on stalks."""
        p = Plant()
        for s in range(5):
            a = s * 1.257 + rnd.uniform(-.3, .3); l = rnd.uniform(.10, .17); at_ = lambda q: (math.cos(a + q * .7) * l * q, math.sin(a + q * .7) * l * q, .012 + .035 * math.sin(q * 3)); p.tube([at_(q / 6) for q in range(7)], .0026, 2)
            for k in range(1, 6): o = at_(k / 5); t = a + k * 2.1; z = rnd.uniform(.05, .11); e = (o[0] - math.sin(t) * z * .5, o[1] + math.cos(t) * z * .5, o[2] + z); p.tube([o, ((o[0] + e[0]) / 2, (o[1] + e[1]) / 2, o[2] + z * .7), e], .0014); p.broad(e, t, rnd.uniform(.034, .05), .5, 3, .12, rings=4, n=26)
        return p.mesh("sweet potato", [G["vine"], G["stalk"], G["chard"]])
    def vine(h, fruit):
        """Climbs the string from its foot to the top rail: a broad leaf at every joint, turned to the window or to the walkway, fruit hanging below some."""
        p = Plant(); lean = -.0405; n = int(h / .068); line = lambda k: (math.sin(k * 1.9) * .008, lean * k / n, h * k / n); p.tube([line(k / 3) for k in range(3 * n + 1)], .0032)
        for k in range(1, n + 1):
            x, y, z = line(k); a = (0, 2.0, -2.0, math.pi)[k % 4] + rnd.uniform(-.5, .5); young = max(0, k / n - .75) * 2.4; s = (.065 + .045 * min(1, k / 4)) * (1 - young); e = (x - math.sin(a) * s, y + math.cos(a) * s * .8, z + s * .55); p.tube([(x, y, z), (x - math.sin(a) * s * .45, y + math.cos(a) * s * .36, z + s * .42), e], [.0022, .0019, .0016])
            p.broad(e, a, (.082 if fruit == "cucumber" else .066) * (1 - young) * rnd.uniform(.85, 1.12), .65, 5, .20 if fruit == "cucumber" else .42)
            if k % 4 == 2 and k > 3:
                for j in range(1 if fruit == "cucumber" else 3): c = (x + rnd.uniform(-.03, .03) + .022 * (j - 1) * (fruit != "cucumber"), y + .045, z - .015 - .028 * j); p.tube([(x, y, z), (c[0], c[1], c[2] + .012), c], .0012); p.fruit(c, *((.17, .017, 2, .45) if fruit == "cucumber" else (.031, .0175, 2, .5)))
            if k % 5 == 3: [p.leaf((x, y + .012, z + .01), a + 1.257 * j, .5, .018, .014, .3, 0, .8, mat=3, nx=3, ny=3) for j in range(5)]
        return p.mesh("vine", [G["vine"], G["stalk"], G["fruit"] if fruit == "cucumber" else G["tomato"], G["yellow"]])
    def pebbles(l, w, n=1500):
        """Round clay pebbles strewn over a bed, one mesh."""
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); ball = [v.co.copy() for v in bm.verts]; faces = [[v.index for v in q.verts] for q in bm.faces]; bm.free(); v, f = [], []
        for _ in range(n): r = rnd.uniform(.0045, .0085); o = Vector((rnd.uniform(.012, l - .012), rnd.uniform(.012, w - .012), rnd.uniform(-.003, .002))); i0 = len(v); k = Vector((rnd.uniform(.85, 1.15), rnd.uniform(.85, 1.15), rnd.uniform(.75, 1))); v += [tuple(o + Vector((c.x * k.x, c.y * k.y, c.z * k.z)) * r) for c in ball]; f += [[i0 + i for i in q] for q in faces]
        me = bpy.data.meshes.new("clay pebbles"); me.from_pydata(v, [], f); me.materials.append(back("clay pebbles", (.33, .15, .08), .95, "sand")); me.shade_smooth(); return me
    plants = bpy.data.collections.new("TH01 plants, only a picture"); vis.children.link(plants)
    def put(me, q, s=1, turn=None): o = bpy.data.objects.new("plant " + me.name, me); o.location = at(q); o.rotation_euler = (rnd.uniform(-.06, .06), rnd.uniform(-.06, .06), rnd.random() * 6.28 if turn is None else turn); o.scale = (s, s, s * rnd.uniform(.92, 1.08)); plants.objects.link(o)
    if J["spots"]:
        four = lambda f, *a, **k: [f(*a, **k) for _ in range(4)]; kinds = dict(lg=four(lettuce, "green"), lr=four(lettuce, "red"), kale=four(upright, "dark", "stalk", ruffle=.2), chard=four(upright, "dark", "chard", .24), basil=four(herb, "basil"), parsley=four(herb, "dark", .13, 7, .02), micro=four(micro), onion=four(onion), potato=four(bush, "leaf"), sweet=four(trailing))
        # crops of garden/calendar.md: leaves in the first tray, potato and sweet potato in the clay, herbs and leaves on the shelves
        rows = {"trays": [["lg", "chard", "lr"], ["potato"], ["potato"], ["sweet"], ["sweet"]], "high": [["basil", "lg", "onion", "lr"]], "low": [["micro"], ["micro", "parsley"], ["basil", "lr"]]}; small = {"micro": (1, 1), "potato": (.9, 1.15), "sweet": (.95, 1.2), "onion": (.6, .8)}
        for k, pans in J["spots"].items():
            for i, (o, pots) in enumerate(pans):
                kk = rows[k][i % len(rows[k])]; step = 4 if k == "trays" else 6 if k == "high" else 4
                for n, q in enumerate(pots): name = kk[(n // step) % len(kk)]; put(rnd.choice(kinds[name]), q, rnd.uniform(*small.get(name, (.85, 1.1) if k == "trays" else (.62, .78))))
                if k == "trays" and i: l, w = J["pan"]; b = bpy.data.objects.new("plant bed, clay pebbles", pebbles(l, w)); b.location = at(o); b.rotation_euler = (-J["tilt"], -J["tilt"], 0); plants.objects.link(b)
        g = J["gutter"]; n = g["strings"]
        for i in range(n): put(vine(1.34 + .10 * rnd.random(), "cucumber" if i % 3 else "tomato"), (g["x"] + g["from"] + (i + .5) * g["length"] / n, 70, g["z"] + 58), 1, 0)

    # ---- a few things in use on the worktop: a pan, a board with leaves, two cups
    def lathe(name, prof, m, q, n=48):
        v = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in prof for i in range(n)]; f = [(a * n + i, a * n + (i + 1) % n, (a + 1) * n + (i + 1) % n, (a + 1) * n + i) for a in range(len(prof) - 1) for i in range(n)]; me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.materials.append(m); smooth(me); o = bpy.data.objects.new(name, me); o.location = at(q); vis.objects.link(o); return o
    if J["whole"] or J["model"].startswith("kitchen"):
        steel = back("pan steel", (.55, .56, .56), .25, "brushed", 1); terra = back("terracotta", (.45, .20, .11), .8, "sand"); oak = back("board oak", (.42, .27, .14), .5, "oak")
        lathe("pan", [(0, .001), (.085, .001), (.098, .012), (.105, .05), (.103, .05), (.096, .013), (.084, .004), (0, .004)], steel, (3926, 1744, 1004.5)); h = Plant(); h.tube([(0, .10, .042), (0, .16, .06), (0, .29, .066)], [.008, .009, .011], 0, 12); o = bpy.data.objects.new("pan handle", h.mesh("pan handle", [back("handle", (.03, .03, .03), .4)])); o.location = at((3926, 1744, 1004.5)); o.rotation_euler = (0, 0, 2.2); vis.objects.link(o)
        for x, y in ((3420, 1990), (3510, 2040)): lathe("cup", [(0, .001), (.032, .001), (.038, .012), (.04, .085), (.0375, .085), (.035, .013), (0, .006)], terra, (x, y, 900.3))
        b = bpy.data.meshes.new("board"); import bmesh; bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); [setattr(v, "co", Vector((v.co.x * .26, v.co.y * .36, v.co.z * .02))) for v in bm.verts]; bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.004, segments=3, affect="EDGES"); bm.to_mesh(b); b.materials.append(oak); smooth(b); o = bpy.data.objects.new("cutting board", b); o.location = at((3560, 1745, 910.5)); o.rotation_euler = (0, 0, .12); vis.objects.link(o)
        if J["spots"]: put(kinds["lg"][0], (3560, 1745, 929), .95); [lathe("tomato", [(0, 0), (.014, .002), (.022, .012), (.024, .022), (.02, .034), (.01, .04), (0, .038)], G["tomato"], (3500 + 48 * i, 1640 + 9 * i, 920.6), 24) for i in range(3)]

    if J["whole"] or J["model"] == "bed":                                  # a duvet over the foot half, turned back at its upper edge
        from mathutils import noise
        nx, ny = 90, 110; v = []; x0, x1, y0, y1, top = -1560, -330, -10, 1660, 1351
        for i in range(nx + 1):
            for j in range(ny + 1):
                x, y = x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny; over = max(60 + 22 - y, y - (1590 - 22), 0) + max(x - (-390 - 22), 0); n = noise.noise(Vector((x / 210, y / 150, 0))) * 9 + noise.noise(Vector((x / 75, y / 260, 4))) * 5; fold = 34 * math.exp(-((x - x0 - 70) / 75) ** 2)
                v.append(tuple(at((x if x < -368 else -368 + (x + 368) * .15, min(max(y, 36), 1614), top + 30 + n + fold - min(1.0, over / 24) * 26 - max(0, over - 20) * 1.35))))
        w = ny + 1; me = bpy.data.meshes.new("duvet"); me.from_pydata(v, [], [(i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1) for i in range(nx) for j in range(ny)]); me.materials.append(back("duvet", (.80, .77, .69), .95, "linen")); me.shade_smooth(); o = bpy.data.objects.new("duvet", me); vis.objects.link(o); m = o.modifiers.new("thick", "SOLIDIFY"); m.thickness = .022; m.offset = -1; m = o.modifiers.new("soft", "SUBSURF"); m.levels = m.render_levels = 1

    sc["Notice"] = J["notice"]
    for o in ours:                     # parked at home; the file on the road stays as build.py made it
        n, i = (o.name.split("#") + ["1"])[:2]; m = J["home"][n][int(i) - 1]
        if m is None: o.hide_render = True
        else: o.matrix_world = Matrix([[*r[:3], (r[3] + d) / 1000] for r, d in zip(m, J["shift"])] + [[0, 0, 0, 1]])
    bpy.context.preferences.filepaths.save_version = 0

    # ---- ground, sky, sun, camera
    g = bpy.data.meshes.new("ground"); g.from_pydata([(-80, -80, 0), (80, -80, 0), (80, 80, 0), (-80, 80, 0)], [], [(0, 1, 2, 3)]); g.materials.append(back("grass", (.10, .14, .05), 1, "wool")); vis.objects.link(bpy.data.objects.new("ground", g)); w = bpy.data.worlds.new("sky"); sc.world = w; w.use_nodes = True; sky = next(x for x in w.node_tree.nodes if x.type == "BACKGROUND")
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.angle = .009; e = math.radians(40); sun.rotation_euler = Vector((-.35 * math.cos(e), -.94 * math.cos(e), math.sin(e))).to_track_quat("Z", "Y").to_euler(); vis.objects.link(sun)
    sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; used = "CPU"
    for kind in ("OPTIX", "CUDA"):
        try: pr.compute_device_type = kind; pr.get_devices(); d = [x for x in pr.devices if x.type == kind]
        except Exception: d = []
        if d: [setattr(x, "use", x.type == kind) for x in pr.devices]; sc.cycles.device = "GPU"; used = kind; break
    cy = sc.cycles; cy.samples = J["samples"]; cy.use_denoising = True; cy.max_bounces = 12; cy.transparent_max_bounces = 32; cy.sample_clamp_indirect = 8; cy.caustics_reflective = cy.caustics_refractive = False; sc.view_settings.view_transform = "AgX"; sc.render.threads_mode, sc.render.threads = "FIXED", 4; F = J["frame"]; sc.render.resolution_x, sc.render.resolution_y = J["size"], round(J["size"] * F["height"] / F["width"]); sc.render.filepath = "//"
    cams = {}
    for k, s in J["shots"].items():
        cam = bpy.data.objects.new("camera " + k.split()[0], bpy.data.cameras.new("camera " + k.split()[0])); vis.objects.link(cam); cam.data.sensor_width = F["sensor"]; cam.data.lens = s["lens"]; cam.data.clip_start = .03; cam.data.clip_end = 300; cam.location = at(s["eye"]); cam.rotation_euler = (at(s["target"]) - cam.location).to_track_quat("-Z", "Y").to_euler(); cams[k] = cam; sc.camera = sc.camera or cam
    def light(s): d = dark(s); sky.inputs[0].default_value = (.10, .16, .32, 1) if d else (.78, .87, 1, 1); sky.inputs[1].default_value = .7 if d else 2.0; sun.data.energy = 0 if d else 5.0; sun.data.color = (1, .90, .76); sc.view_settings.exposure = s.get("exposure", 2.6 if d else 1.9); sc.view_settings.look = "AgX - Medium High Contrast"; [setattr(n.inputs["Emission Strength"], "default_value", v * 12 if d else v * .6) for n, v in glow]
    light(next(iter(J["shots"].values())))
    for a in (a for x in bpy.data.screens for a in x.areas if a.type == "VIEW_3D"): v = a.spaces.active; v.shading.type = "MATERIAL"; v.clip_end = 1000; v.region_3d.view_location, v.region_3d.view_distance = at((3000, 1100, 1100)), 5
    bpy.data.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath=J["out"], compress=True); scrub(Path(J["out"])); print("DRESS saved", len(ours), "pieces of parts,", len(plants.objects), "plants,", len(bg.objects), "background pieces", flush=True)
    for k, s in J["shots"].items():
        gone = [o for o in ours if not o.hide_render and any(J["names"][o.name.split("#")[0]].lower().startswith(x.lower()) or o.name.startswith(x) for x in s.get("without", []))]; light(s); sc.camera = cams[k]
        for o in gone: o.hide_render = True
        sc.render.filepath = str(Path(J["pictures"]) / f"{k.split()[0]}.png"); bpy.ops.render.render(write_still=True); print("DRESS picture", k, "with", used, flush=True); [setattr(o, "hide_render", False) for o in gone]
    print("DRESS DONE")


if __name__ == "__main__":
    if "TH01_DRESS" in os.environ:
        try: blender()
        except Exception: import traceback; traceback.print_exc(); sys.exit(1)
    else: main()
