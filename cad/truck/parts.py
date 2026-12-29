# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""All parts of the concept truck and its mount as one list. The groups are drawn side by side and kept in _scratch until a source file changes.

load() -> [dict(name, shape, finish, group, places, moves)]    places: one Location per copy, house axes; moves: rides on the trolley. python parts.py GROUP draws one group."""
import hashlib, json, subprocess, sys
from pathlib import Path
from build123d import Location, Pos, Rot, export_brep, import_brep
H = Path(__file__).resolve().parent; W = H.parents[1] / "_scratch/truck/parts"
GROUPS = ("paint", "lamps", "plastic", "cab", "gear", "hitch", "badges")
SOURCES = {"gear": ("gear.py", "skin.py", "shapes_t.py"), "hitch": ("hitch.py", "shapes_t.py"), "badges": ("badges.py", "skin.py", "shapes_t.py")}


def draw(g):
    """[(name, shape, finish, mirrored as well, moves with the trolley, assembly)]"""
    if g == "hitch": import hitch; return [(n, s, f, b, m, "HIT") for n, (s, f, b, m) in hitch.parts().items()]
    if g == "badges": import badges; return [(n, s, f, b, 0, "BDG") for n, (s, f, b) in badges.parts().items()]
    if g != "gear": import body; return [(n, s, f, b, 0, {"paint": "BDY", "lamps": "LMP", "plastic": "TRM", "cab": "GLS"}[g]) for n, (s, f, b) in body.body((g,)).items()]
    import gear as G; o = [(n, s, f, "wheels", 0, "WHL") for n, (s, f) in G.wheel().items()]
    for fn, a in ((G.mirror_, "BDY"), (G.bed, "BED"), (G.cab, "INT"), (G.under, "RUN")): o += [(n, *(*v, 1)[:3], 0, a) for n, v in fn().items()]
    return o + [(f"Door handle, {n}", G.handle(f, z), "PAINT", 1, 0, "BDY") for n, f, z in (("rear", 1040, 1183), ("front", 2100, 1166))]


def key(g): return hashlib.sha256(b"".join((H / f).read_bytes() for f in ("parts.py", *SOURCES.get(g, ("body.py", "skin.py", "shapes_t.py"))))).hexdigest()[:12]


def write(g):
    d = W / g; d.mkdir(parents=True, exist_ok=True); (d / "list.json").unlink(missing_ok=True); L = []
    for i, (n, s, f, b, m, a) in enumerate(draw(g)):
        s = s.solids()[0]; s = s if s.is_valid else s.fix(); assert s.is_valid, n; export_brep(s, str(d / f"{i:03d}.brep")); L.append(dict(name=n, file=f"{i:03d}.brep", finish=f, both=b, moves=m, assembly=a))
    (d / "list.json").write_text(json.dumps(dict(key=key(g), parts=L)))


def load(badges=False):
    from gear import TRACK, WHEELS, HUB, BALL; gs = GROUPS if badges else GROUPS[:-1]
    fresh = lambda g: (W / g / "list.json").exists() and json.loads((W / g / "list.json").read_text())["key"] == key(g)
    run = [subprocess.Popen([sys.executable, str(H / "parts.py"), g]) for g in gs if not fresh(g)]
    if any([p.wait() for p in run]): raise SystemExit("a group could not be drawn")
    out = []
    for g in gs:
        for q in json.loads((W / g / "list.json").read_text())["parts"]:
            s = import_brep(str(W / g / q["file"])).solids()[0]; base = dict(finish=q["finish"], group=g, moves=q["moves"], assembly=q["assembly"])
            if q["both"] == "wheels": out.append(dict(base, name=q["name"], shape=s, places=[Pos(BALL - f, k * TRACK, HUB) * (Location() if k > 0 else Rot(0, 0, 180)) for f in WHEELS for k in (1, -1)])); continue
            out.append(dict(base, name=q["name"] + (", right" if q["both"] else ""), shape=s, places=[Location()]))
            if q["both"]: from build123d import Plane; out.append(dict(base, name=q["name"] + ", left", shape=s.mirror(Plane.XZ).solids()[0], places=[Location()]))
    return out


if __name__ == "__main__": write(sys.argv[1])
