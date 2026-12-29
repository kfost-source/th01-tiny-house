# SPDX-License-Identifier: GPL-3.0-or-later
"""Files that show house and truck coupled. They hold no shapes, only links to the house file and the truck file beside them, so they are always as new as those two.

python cad/truck/with_house.py HOUSE [CADFOLDER]      HOUSE: file name without ending, such as th01-house-draft-v12; both cad/blender and cad/freecad under CADFOLDER must hold it and th01-truck-concept
"""
import json, os, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; TRUCK = "th01-truck-concept"; OUT = "th01-house-with-truck"


def main():
    house, cad = sys.argv[1], Path(sys.argv[2] if len(sys.argv) > 2 else H.parent).resolve(); sys.path[:0] = [str(H), str(H.parent / "route")]; from build_truck import NOTICE
    env = {**os.environ, "TH01_PAIR": json.dumps(dict(house=house, cad=cad.as_posix(), notice=NOTICE))}; cfg = H.parents[1] / "_scratch/truck/user.cfg"
    for name, cmd in (("blend", [os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", __file__]), ("FCStd", [os.environ["TOOL_FREECADCMD"], "-u", str(cfg), __file__])):
        r = subprocess.run(cmd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace"); print("\n".join(x for x in r.stdout.splitlines() if x.startswith("PAIR")))
        if f"PAIR DONE {name}" not in r.stdout: raise SystemExit((r.stdout + r.stderr)[-2500:])
    import re, zipfile; z = zipfile.ZipFile(cad / f"freecad/{OUT}.FCStd")
    if re.search(rb"(?i)[a-z]:[\\/]+users[\\/]", b"".join(z.read(n) for n in z.namelist())): raise SystemExit("REFUSED: a private folder is written inside the FreeCAD file")


def blender(J):
    import bpy
    d = Path(J["cad"]) / "blender"; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.unit_settings.length_unit = "MILLIMETERS"; sc["Notice"] = J["notice"]; bpy.context.preferences.filepaths.save_version = 0; f = d / f"{OUT}.blend"; bpy.ops.wm.save_as_mainfile(filepath=str(f))
    for n, name in ((J["house"], "House"), (TRUCK, "Concept truck")):
        with bpy.data.libraries.load(str(d / f"{n}.blend"), link=True, relative=True) as (src, dst): dst.collections = [c for c in src.collections if c in ("TH01", "TH01 visual only")]
        c = bpy.data.collections.new(name); sc.collection.children.link(c); [c.children.link(x) for x in dst.collections if x]
    bpy.ops.wm.save_as_mainfile(filepath=str(f), compress=True, relative_remap=True); sys.path.insert(0, str(H.parent / "route")); from dress import scrub; scrub(f); bpy.ops.wm.open_mainfile(filepath=str(f)); print("PAIR", [(x.filepath) for x in bpy.data.libraries], {c.name: len([o for o in c.all_objects if o.type == "MESH"]) for c in bpy.context.scene.collection.children}); print("PAIR DONE blend")


def freecad(J):
    import FreeCAD as App
    d = Path(J["cad"]) / "freecad"; f = d / f"{OUT}.FCStd"; p = App.newDocument("pair"); p.Comment = J["notice"]; p.License, p.LicenseURL = "CERN-OHL-S-2.0", "https://ohwr.org/cern_ohl_s_v2.txt"; p.saveAs(str(f))
    for n, name in ((J["house"], "House"), (TRUCK, "Concept truck")): q = App.openDocument(str(d / f"{n}.FCStd")); o = p.addObject("App::Link", name.replace(" ", "_")); o.LinkedObject = q.getObject("TH01"); o.Label = name
    p.recompute(); p.save(); names = list(App.listDocuments()); [App.closeDocument(n) for n in names]; p = App.openDocument(str(f)); import Part
    for o in p.Objects:
        if o.TypeId == "App::Link": b = Part.getShape(o).BoundBox; print("PAIR", o.Label, [round(x) for x in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)])
    print("PAIR DONE FCStd", flush=True)


if "TH01_PAIR" in os.environ:
    J = json.loads(os.environ["TH01_PAIR"])
    try: import bpy  # noqa: F401
    except ImportError: freecad(J)
    else: blender(J)
elif __name__ == "__main__": main()
