# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Meshes with the true surface directions of the CAD faces, and the light file of truck and mount for the web page.

python cad/truck/light.py OUT.glb     glTF: meters, Y up. Its origin is the origin of the house: on the road below the hitch ball. x = X, y = Z, z = -Y of the house (X to the rear, Y to the right, Z up).
Nodes under "TH01 concept truck": "truck" (with four wheels), "mount, fixed", "mount, moves". For the yard place move "truck" and "mount, fixed" by -0.430 m along x and leave "mount, moves".
Positions are 16 bit and normals 8 bit (KHR_mesh_quantization, which three.js reads by itself).
"""
import json, struct, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent / "route")]
SKIP = ("Bolt", "Thrust", "Nut under", "Frame rail", "Rear cross-member", "Rod ", "Air spring", "Drive shaft", "Lower arm", "Hub", "Foot of", "Nut of", "Tow receiver", "Wheel well wall", "Lid of", "Foot ", "Steering column", "Screw that")

COARSE = {"Tyre": (3, .22), "Inner body": (12, 1.6), "Grille mesh": (3, 1.3), "Rim": (3, .8), "Tie-down": (3, 1.0), "Door handle": (2, .8)}        # mm, rad


def facemesh(shape, tol, ang, tags=False):
    """points mm, normals, triangles. Every CAD face has its own points, so edges stay sharp and round faces stay smooth. tags: also the number of the face of every point."""
    from nanocct.BRepMesh import BRepMesh_IncrementalMesh
    from nanocct.BRepTools import BRepTools
    from nanocct.BRep import BRep_Tool
    from nanocct.TopLoc import TopLoc_Location
    from nanocct.BRepAdaptor import BRepAdaptor_Surface
    from nanocct.BRepLProp import BRepLProp_SLProps
    BRepTools.Clean_s(shape.wrapped) if hasattr(BRepTools, "Clean_s") else BRepTools.Clean(shape.wrapped); BRepMesh_IncrementalMesh(shape.wrapped, tol, False, ang, False); V, N, F, G, k = [], [], [], [], 0; get = getattr(BRep_Tool, "Triangulation_s", None) or BRep_Tool.Triangulation
    for j, f in enumerate(shape.faces()):
        l = TopLoc_Location(); t = get(f.wrapped, l)
        if t is None: continue
        tr = l.Transformation(); n = t.NbNodes(); v = np.array([[p.X(), p.Y(), p.Z()] for p in (t.Node(i).Transformed(tr) for i in range(1, n + 1))]); tri = np.array([t.Triangle(i).Get() for i in range(1, t.NbTriangles() + 1)]) - 1; rev = "REVERSED" in str(f.wrapped.Orientation())
        if rev: tri = tri[:, ::-1]
        c = np.cross(v[tri[:, 1]] - v[tri[:, 0]], v[tri[:, 2]] - v[tri[:, 0]]); flat = np.zeros_like(v); [np.add.at(flat, tri[:, i], c) for i in range(3)]; s = BRepAdaptor_Surface(f.wrapped); nn = []
        for i in range(1, n + 1):
            uv = t.UVNode(i); q = BRepLProp_SLProps(s, uv.X(), uv.Y(), 1, 1e-6); d = [0, 0, 0]
            if q.IsNormalDefined(): d = q.Normal(); d = [d.X(), d.Y(), d.Z()]
            nn.append(d)
        nn = np.array(nn, float); nn[np.einsum("ij,ij->i", nn, flat) < 0] *= -1; bad = np.linalg.norm(nn, axis=1) < .5; nn[bad] = flat[bad]; nn /= np.maximum(np.linalg.norm(nn, axis=1), 1e-12)[:, None]; V.append(v); N.append(nn); F.append(tri + k); k += n; G.append(np.full(n, j))
    return (np.vstack(V), np.vstack(N), np.vstack(F), *([np.concatenate(G)] if tags else []))


class Glb:
    def __init__(s): s.b = bytearray(); s.d = dict(asset=dict(version="2.0", generator="TH-01 cad/truck/light.py"), extensionsUsed=["KHR_mesh_quantization"], extensionsRequired=["KHR_mesh_quantization"], scene=0, scenes=[dict(nodes=[0])], nodes=[], meshes=[], materials=[], accessors=[], bufferViews=[])
    def acc(s, a, kind, typ, target, **k):
        while len(s.b) % 4: s.b.append(0)
        o = len(s.b); raw = a.tobytes(); s.b += raw; view = dict(buffer=0, byteOffset=o, byteLength=len(raw), target=target); view.update(dict(byteStride=a.shape[1] * a.itemsize) if a.ndim == 2 else {}); s.d["bufferViews"].append(view)
        s.d["accessors"].append(dict(bufferView=len(s.d["bufferViews"]) - 1, componentType=kind, count=len(a), type=typ, **k)); return len(s.d["accessors"]) - 1
    def mesh(s, name, prims, mats):
        """prims {finish: (v, n, f)} in glTF axes, meters -> node fields"""
        al = np.vstack([p[0] for p in prims.values()]); mid = (al.min(0) + al.max(0)) / 2; sc = float((al.max(0) - al.min(0)).max() / 2); P = []
        for fin, (v, n, f) in prims.items():
            q = np.zeros((len(v), 4), "<i2"); q[:, :3] = np.round((v - mid) / sc * 32767); m = np.zeros((len(v), 4), "i1"); m[:, :3] = np.round(n * 127); q3 = q[:, :3]
            a = s.acc(q, 5122, "VEC3", 34962, normalized=True, min=q3.min(0).tolist(), max=q3.max(0).tolist()); b = s.acc(m, 5120, "VEC3", 34962, normalized=True); i = s.acc(f.reshape(-1).astype("<u2" if len(v) < 65535 else "<u4"), 5123 if len(v) < 65535 else 5125, "SCALAR", 34963); P.append(dict(attributes=dict(POSITION=a, NORMAL=b), indices=i, material=mats[fin]))
        s.d["meshes"].append(dict(name=name, primitives=P)); return dict(mesh=len(s.d["meshes"]) - 1, translation=mid.tolist(), scale=[sc] * 3)
    def node(s, **k): s.d["nodes"].append(k); return len(s.d["nodes"]) - 1
    def save(s, f):
        while len(s.b) % 4: s.b.append(0)
        s.d["buffers"] = [dict(byteLength=len(s.b))]; j = json.dumps(s.d, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4); f.write_bytes(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(s.b)) + struct.pack("<II", len(j), 0x4E4F534A) + j + struct.pack("<II", len(s.b), 0x004E4942) + bytes(s.b))


def main(out):
    import parts, build_truck
    F = build_truck.finishes(); T = lambda a: np.c_[a[:, 0], a[:, 2], -a[:, 1]]; g = Glb(); mats = {}; groups = {"truck": {}, "wheel": {}, "mount, fixed": {}, "mount, moves": {}}; places = []
    for q in parts.load():
        if q["name"].startswith(SKIP): continue
        if q["name"].startswith("Tyre"):          # plain tread: the 80 side cuts per tyre are left out
            from shapes_t import closed, revolve, Plane, Axis; w = 137.5; axis = lambda p: revolve(Plane.XY * closed(p, 0), Axis.Y); t = axis([(273, 12 - w), (305, 2 - w), (345, -w), (385, 3 - w), (420, 20 - w), (432, 42 - w), (432, w - 42), (420, w - 20), (385, w - 3), (345, w), (305, w - 2), (273, w - 12), (273, w - 40), (273, 40 - w)])
            for y in (-52, 0, 52): t = t - axis([(423, y - 5), (437, y - 5), (437, y + 5), (423, y + 5)])
            q = dict(q, shape=t)
        k = "wheel" if q["assembly"] == "WHL" else "truck" if q["group"] != "hitch" else "mount, moves" if q["moves"] else "mount, fixed"; big = q["assembly"] in ("BDY", "GLS"); inside = q["assembly"] in ("INT", "BED", "RUN") or "Wheel well" in q["name"]
        tol, ang = (1.2, .3) if big else (4, .7) if inside else (1.5, .5) if k != "wheel" else (2.5, .4); tol, ang = next((x for k2, x in COARSE.items() if q["name"].startswith(k2)), (tol, ang)); v, n, f = facemesh(q["shape"], tol, ang); "-v" in sys.argv and print(len(f) * len(q["places"]), len(v), q["name"]); groups[k].setdefault(q["finish"], []).append((T(v) / 1000, T(n), f))
        if k == "wheel" and not places: places = q["places"]
    for fin in sorted({x for v in groups.values() for x in v}):
        c = F[fin]; m = dict(name="truck " + fin.lower(), pbrMetallicRoughness=dict(baseColorFactor=[*(x * (.12 if "see" in c else 1) for x in c["color"]), 1.15 - c["see"] if "see" in c else 1], roughnessFactor=c["roughness"], metallicFactor=c["metallic"]))
        if "see" in c: m["alphaMode"] = "BLEND"
        if "glow" in c: m["emissiveFactor"] = [min(1, x * .55) for x in c["color"]]
        mats[fin] = len(g.d["materials"]); g.d["materials"].append(m)
    root = g.node(name="TH01 concept truck", children=[], extras=dict(notice=build_truck.NOTICE)); tris = 0; at = {}
    for k, prims in groups.items():
        merged = {}
        for fin, L in prims.items(): off = np.cumsum([0] + [len(x[0]) for x in L[:-1]]); merged[fin] = (np.vstack([x[0] for x in L]), np.vstack([x[1] for x in L]), np.vstack([x[2] + o for x, o in zip(L, off)])); tris += len(merged[fin][2]) * (4 if k == "wheel" else 1)
        at[k] = g.mesh(k, merged, mats)
        if k != "wheel": parent = g.node(name=k, children=[g.node(name=k + ", shape", **at[k])]); g.d["nodes"][root]["children"].append(parent); at[k] = parent
    for i, p in enumerate(places):
        x, y, z = p.position; left = abs(abs(p.orientation.Z) - 180) < 1; g.d["nodes"][at["truck"]]["children"].append(g.node(name=f"wheel {i + 1}", translation=[x / 1000, z / 1000, -y / 1000], rotation=[0, 1, 0, 0] if left else [0, 0, 0, 1], children=[g.node(name="wheel shape", **at["wheel"])]))
    out.parent.mkdir(parents=True, exist_ok=True); g.save(out); print(f"{out.name}: {out.stat().st_size / 1e6:.2f} MB, {tris} triangles drawn, {len(mats)} materials, {len(g.d['nodes'])} nodes")


if __name__ == "__main__": main(Path(sys.argv[1]).resolve())
