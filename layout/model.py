# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Space model of the chosen floor plan: the shell with its openings and one block per item. Rebuilds from the shared files.

Run with the toolset loaded:  python layout/model.py     writes cad/envelopes/layout.step, reads it back and looks for clashes.
Blocks reserve space. They are not parts.
"""
import itertools, sys
from pathlib import Path
from build123d import Box, Compound, Pos, export_step, import_step
import check_layout as K
NAME = K.CHOSEN; OUT = K.HERE.parent / "cad/envelopes/layout.step"; T, L, W, H = K.WALL, K.L, K.W, K.H; R = K.v("shell", "wall_height") - T - H
blk = lambda q: Pos((q[0] + q[1]) / 2, (q[2] + q[3]) / 2, (q[4] + q[5]) / 2) * Box(q[1] - q[0], q[3] - q[2], q[5] - q[4])
p = K.C["plans"][NAME]; b = K.boxes(NAME)
shell = blk([-T, L + T, -T, W + T, -T, H + R]) - blk([0, L, 0, W, 0, H]); s = p["skylight"]
cut = [[p["door"][0], p["door"][1], W - 1, W + T + 1, 0, 2050], [*s, H - 1, H + R + 1]]
for f, u0, u1, z0, z1 in p["glass"]: cut.append({"south": [u0, u1, -T - 1, 1, z0, z1], "far": [u0, u1, W - 1, W + T + 1, z0, z1], "front": [-T - 1, 1, u0, u1, z0, z1], "rear": [L - 1, L + T + 1, u0, u1, z0, z1]}[f])
for c in cut: shell = shell - blk(c)
w, t = K.C["wheel"], K.C["wheel"]["cover"]; mid = K.v("layout", "axle_x") - K.X0 * 1000; e = list(K.wheel_space(mid)); covers = {}
for n, y0, y1, o in (("wheel cover, sun side", 0, w["inward"], -1), ("wheel cover, far side", W - w["inward"], W, 1)):      # open below and outward, through the floor and the foot of the wall
    hole = [e[0] + t, e[1] - t, y0 - (T + 1 if o < 0 else -t), y1 + (T + 1 if o > 0 else -t), -T - 1, w["top"] - t]; shell = shell - blk(hole); covers[n] = blk([*e, y0, y1, 0, w["top"]]) - blk(hole)
    covers[n].space = blk([*e, y0, y1, 0, w["top"]])
parts = {"shell": shell, **{k: blk(x["box"]) for k, x in b.items()}}; notched = []
for k, x in b.items():                                          # cupboards, benches and walls are cut around the covers; tanks, power and the machine may not be
    if x["kind"] in ("living", "garden", "bath", "wall"):
        v0 = parts[k].volume
        for c in covers.values(): parts[k] = parts[k] - c.space
        if parts[k].volume < v0 - 1: notched.append(k)
    if "inside" in x: parts[x["inside"]] = parts[x["inside"]] - parts[k]
parts.update(covers)
night = {k for k, x in b.items() if x.get("mode") == "night"}; day = {k for k, x in b.items() if x.get("mode") == "day"}; bad = []
for (n, a), (m, c) in itertools.combinations(parts.items(), 2):
    if (n in night and m in day) or (n in day and m in night): continue
    i = a & c; vol = sum(z.volume for z in i.solids()) if i else 0
    if vol > 1: bad.append((n, m, round(vol)))
for k, x in parts.items(): x.label = k
OUT.parent.mkdir(parents=True, exist_ok=True); export_step(Compound(label="TH-01 layout, concept", children=list(parts.values())), str(OUT))
back = import_step(str(OUT)); v0, v1 = sum(x.volume for x in parts.values()), back.volume; bb = back.bounding_box().size
print(f"{len(parts)} blocks written, {len(back.solids())} read back, volume {v0 / 1e9:.4f} and {v1 / 1e9:.4f} m3, size {bb.X:.0f} x {bb.Y:.0f} x {bb.Z:.0f} mm"); print("cut around the wheel covers:", ", ".join(notched)); print("clashes:", bad or "none")
sys.exit(bool(bad) or len(back.solids()) != len(parts) or abs(v1 / v0 - 1) > 1e-6)
