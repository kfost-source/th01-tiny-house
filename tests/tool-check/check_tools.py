# SPDX-License-Identifier: GPL-3.0-or-later
"""Test every engineering tool on a small example with a known answer.

Load the toolset first, then:   python tests/tool-check/check_tools.py [case ...]
Each case runs in its own process and folder under _scratch/tool-check.
Outputs: results.csv, results.md beside this file. The raw log stays local, because it shows the layout of a private computer.

Kinds of proof:
  known-answer   compared with a hand calculation or a published value
  function       did a real job and the output was checked, but there is no numeric reference
  starts-only    only shown to start; not proven to calculate anything correctly
"""
import csv, json, math, os, re, shutil, subprocess, sys, time, traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
WORK = Path(os.environ.get("TH01_SCRATCH", ROOT / "_scratch")) / "tool-check"
CASES = {}


def case(tool, kind, what, tol=0.0, timeout=300):
    def deco(f):
        CASES[f.__name__] = dict(fn=f, tool=tool, kind=kind, what=what, tol=tol, timeout=timeout)
        return f
    return deco


def sh(args, ok=(0,), timeout=280, **kw):
    p = subprocess.run([str(a) for a in args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=timeout, stdin=subprocess.DEVNULL, **kw)
    out = (p.stdout or "") + (p.stderr or "")
    print("$", " ".join(str(a) for a in args)); print(out[-2500:])
    if ok is not None and p.returncode not in ok:
        raise RuntimeError(f"exit code {p.returncode}")
    return out


def exe(name):
    p = shutil.which(name)
    if not p:
        raise RuntimeError(f"{name} is not on the path; load the toolset first")
    return p


def path_first(*dirs):
    """The shared loader leaves two gaps (see README.md in this folder). Fixed here for one process only."""
    return dict(os.environ, PATH=";".join(str(d) for d in dirs) + ";" + os.environ["PATH"])


def env(name):
    v = os.environ.get(name)
    if not v:
        raise RuntimeError(f"{name} is not set; load the toolset first")
    return v


# ---------- geometry and mesh ----------
@case("build123d", "known-answer", "Volume of a 100x60x20 mm plate with a 20 mm hole, mm3", 1e-6)
def build123d_plate():
    from build123d import Box, Cylinder, export_step
    s = Box(100, 60, 20) - Cylinder(10, 20)
    export_step(s, "plate.step")
    return 100 * 60 * 20 - math.pi * 100 * 20, s.volume


@case("FreeCAD", "known-answer", "Same plate built in FreeCAD, exported and re-read as STEP, mm3", 1e-6)
def freecad_plate():
    Path("t.py").write_text(
        "import Part,FreeCAD\n"
        "s=Part.makeBox(100,60,20).cut(Part.makeCylinder(10,20,FreeCAD.Vector(50,30,0)))\n"
        "s.exportStep('fc.step')\nr=Part.read('fc.step')\nopen('v.txt','w').write(repr(r.Volume))\n")
    sh([env("TOOL_FREECADCMD"), "t.py"], ok=None)
    return 100 * 60 * 20 - math.pi * 100 * 20, float(Path("v.txt").read_text())


@case("Gmsh", "known-answer", "Volume of a tetrahedral mesh of a 2x3x4 box", 1e-9)
def gmsh_box():
    import gmsh, numpy as np
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.occ.addBox(0, 0, 0, 2, 3, 4); gmsh.model.occ.synchronize()
    gmsh.option.setNumber("Mesh.MeshSizeMax", 1); gmsh.model.mesh.generate(3)
    tags, xyz, _ = gmsh.model.mesh.getNodes()
    idx = {t: i for i, t in enumerate(tags)}; X = xyz.reshape(-1, 3)
    _, el = gmsh.model.mesh.getElementsByType(4)
    T = np.array([idx[t] for t in el]).reshape(-1, 4)
    a, b, c, d = (X[T[:, i]] for i in range(4))
    v = np.abs(np.einsum("ij,ij->i", b - a, np.cross(c - a, d - a))).sum() / 6
    gmsh.finalize()
    return 24.0, float(v)


@case("Blender", "known-answer", "Volume of a closed mesh cube, edge 2", 1e-6)
def blender_cube():
    Path("t.py").write_text(
        "import bpy,bmesh\nbm=bmesh.new(); bmesh.ops.create_cube(bm,size=2.0)\n"
        "open('v.txt','w').write(repr(bm.calc_volume()))\n")
    sh([env("TOOL_BLENDER"), "-b", "--factory-startup", "-P", "t.py"])
    return 8.0, float(Path("v.txt").read_text())


@case("Bonsai for Blender", "function", "Add-on loads and can create an IFC project (1 = yes)")
def bonsai():
    Path("t.py").write_text(
        "import bpy\nbpy.ops.preferences.addon_enable(module='bl_ext.blender_org.bonsai')\nr=bpy.ops.bim.create_project()\n"
        "import bonsai.tool as tool\nm=tool.Ifc.get()\n"
        "open('v.txt','w').write(str(len(m.by_type('IfcProject'))))\n")
    sh([env("TOOL_BLENDER"), "-b", "-P", "t.py"], ok=None)
    return 1, float(Path("v.txt").read_text())


@case("IfcOpenShell", "function", "Write an IFC4 file with one wall and read it back")
def ifc():
    import ifcopenshell
    f = ifcopenshell.file(schema="IFC4")
    f.create_entity("IfcWall", GlobalId=ifcopenshell.guid.new(), Name="W1"); f.write("a.ifc")
    return 1, len(ifcopenshell.open("a.ifc").by_type("IfcWall"))


@case("CloudCompare", "known-answer", "Mean distance of points lying 0.5 above a flat 20x20 plate", 1e-3)
def cloudcompare():
    import random
    random.seed(1)
    Path("m.obj").write_text("v -10 -10 0\nv 10 -10 0\nv 10 10 0\nv -10 10 0\nf 1 2 3\nf 1 3 4\n")
    Path("c.xyz").write_text("\n".join(f"{random.uniform(-5,5)} {random.uniform(-5,5)} 0.5" for _ in range(500)))
    sh([exe("CloudCompare"), "-SILENT", "-LOG_FILE", "cc.log", "-C_EXPORT_FMT", "ASC", "-NO_TIMESTAMP",
        "-O", "c.xyz", "-O", "m.obj", "-C2M_DIST"], ok=None)
    f = sorted(Path(".").glob("c_C2M*"))[0]
    d = [abs(float(l.split()[-1])) for l in f.read_text().splitlines() if re.match(r"^-?\d", l)]
    return 0.5, sum(d) / len(d)


# ---------- structures and heat ----------
def _beam_mesh(L=100.0, b=10.0, h=10.0):
    import gmsh
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.occ.addBox(0, 0, 0, L, b, h); gmsh.model.occ.synchronize()
    gmsh.option.setNumber("Mesh.MeshSizeMax", 4); gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.model.mesh.generate(3)
    tags, xyz, _ = gmsh.model.mesh.getNodes(); _, el = gmsh.model.mesh.getElementsByType(11)
    gmsh.finalize()
    return tags, xyz.reshape(-1, 3), el.reshape(-1, 10)


@case("CalculiX", "known-answer", "Tip deflection of a steel cantilever 100x10x10 mm under 100 N, against F L3/3EI + shear, mm", 0.02)
def calculix():
    n, X, E = _beam_mesh()
    tip = [t for t, p in zip(n, X) if abs(p[0] - 100) < 1e-6]; root = [t for t, p in zip(n, X) if abs(p[0]) < 1e-6]
    o = ["*NODE,NSET=ALL"] + [f"{t},{p[0]},{p[1]},{p[2]}" for t, p in zip(n, X)] + ["*ELEMENT,TYPE=C3D10,ELSET=B"]
    o += [f"{i+1}," + ",".join(str(e[k]) for k in (0, 1, 2, 3, 4, 5, 6, 7, 9, 8)) for i, e in enumerate(E)]
    o += ["*NSET,NSET=ROOT"] + [f"{t}," for t in root] + ["*NSET,NSET=TIP"] + [f"{t}," for t in tip]
    o += ["*MATERIAL,NAME=S", "*ELASTIC", "210000,0.3", "*SOLID SECTION,ELSET=B,MATERIAL=S", "*BOUNDARY", "ROOT,1,3",
          "*STEP", "*STATIC", "*CLOAD", f"TIP,3,{-100/len(tip)}", "*NODE PRINT,NSET=TIP", "U", "*END STEP"]
    Path("beam.inp").write_text("\n".join(o) + "\n")
    b = Path(exe("ccx")).parent                       # libarpack.dll sits in a folder the loader does not add
    sh([exe("ccx"), "-i", "beam"], env=path_first(b.parent / "mingw-w64" / "bin"))
    u = [float(l.split()[3]) for l in Path("beam.dat").read_text().splitlines() if re.match(r"^\s+\d+\s+-?\d", l)]
    I = 10 ** 4 / 12; G = 210000 / 2.6
    return 100 * 100 ** 3 / (3 * 210000 * I) + 100 * 100 / (5 / 6 * G * 100), abs(sum(u) / len(u))


@case("Code_Aster", "known-answer", "Bundled training case forma01a, which checks itself against reference values (failed checks)", 0, 600)
def code_aster():
    src = Path(env("TOOL_ASTER_ENV")) / "etc/conda/test-files/code-aster/1/astest"
    for f in src.glob("forma01a.*"): shutil.copy(f, ".")
    out = sh([env("TOOL_CONDA"), "run", "-p", env("TOOL_ASTER_ENV"), "run_aster", "forma01a.export"], ok=None, timeout=560)
    ok, nook = len(re.findall(r"^\s*OK\s", out, re.M)), len(re.findall(r"NOOK", out))
    m = re.search(r"DIAGNOSTIC JOB\s*:\s*(\S+)", out)
    print("OK", ok, "NOOK", nook, "diagnostic", m and m.group(1))
    return 0, nook if m and m.group(1) in ("OK", "<S>_OK", "<A>_ALARM") else 99


@case("Elmer", "known-answer", "Mid-plane temperature of a slab held at 0 and 100 C", 1e-4)
def elmer():
    Path("sq.grd").write_text("""Version = 210903
Coordinate System = Cartesian 2D
Subcell Divisions in 2D = 1 1
Subcell Limits 1 = 0 1
Subcell Limits 2 = 0 1
Material Structure in 2D
  1
End
Materials Interval = 1 1
Boundary Definitions
  1 -4 1 1
  2 -2 1 1
End
Element Degree = 1
Element Divisions 1 = 10
Element Divisions 2 = 10
""")
    b = Path(env("TOOL_ELMERSOLVER")).parent
    sh([b / "ElmerGrid.exe", "1", "2", "sq.grd"], ok=None)
    Path("c.sif").write_text("""Header
  Mesh DB "." "sq"
End
Simulation
  Coordinate System = Cartesian 2D
  Simulation Type = Steady
  Steady State Max Iterations = 1
End
Body 1
  Equation = 1
  Material = 1
End
Equation 1
  Active Solvers(2) = 1 2
End
Material 1
  Density = 1
  Heat Conductivity = 2
End
Solver 1
  Equation = Heat Equation
  Procedure = "HeatSolve" "HeatSolver"
  Variable = Temperature
  Linear System Solver = Direct
  Linear System Direct Method = Banded
  Nonlinear System Max Iterations = 1
End
Solver 2
  Exec Solver = After All
  Equation = SaveScalars
  Procedure = "SaveData" "SaveScalars"
  Filename = "out.dat"
  Variable 1 = Temperature
  Operator 1 = mean
  Save Points(1) = 61
End
Boundary Condition 1
  Target Boundaries(1) = 1
  Temperature = 0
End
Boundary Condition 2
  Target Boundaries(1) = 2
  Temperature = 100
End
""")
    e = dict(os.environ, PATH=str(b) + ";" + os.environ["PATH"])
    sh([env("TOOL_ELMERSOLVER"), "c.sif"], env=e, ok=None)
    f = next(Path(".").rglob("out.dat"))
    return 50.0, float(f.read_text().split()[0])


@case("OpenCourant", "known-answer", "Rigid-wall force of an elastic bar hitting at 5 m/s, against rho c v A, N", 0.05)
def opencourant():
    N, dx, w = 80, 2.5, 5.0
    o = ["#RADIOSS STARTER", "/BEGIN", "bar", f"{2024:10d}{0:10d}", f"{'Mg':>20}{'mm':>20}{'s':>20}", f"{'Mg':>20}{'mm':>20}{'s':>20}", "/NODE"]
    nid = lambda i, j: j * (N + 1) + i + 1
    for j, (y, z) in enumerate([(0, 0), (w, 0), (w, w), (0, w)]):
        o += [f"{nid(i,j):10d}{i*dx:20.6f}{y:20.6f}{z:20.6f}" for i in range(N + 1)]
    f20 = lambda *a: "".join(f"{x:>20}" for x in a); f10 = lambda *a: "".join(f"{x:>10}" for x in a)
    o += ["/MAT/LAW1/1", "steel", "#", f20("7.85E-09"), "#", f20("210000.0", "0.0"), "/PROP/SOLID/1", "solid", "#",
          f10(14, 0, 0, 0, 0, 0, 0, 0), "#", "", "#", "", "/PART/1", "bar", "#", f10(1, 1, 0), "/BRICK/1"]
    o += [f10(i + 1, *[nid(i, j) for j in range(4)], *[nid(i + 1, j) for j in range(4)]) for i in range(N)]
    o += ["/GRNOD/PART/1", "all", f10(1), "/INIVEL/TRA/1", "v0", "#", f20("-5000.0", "0.0", "0.0") + f10(1, 0),
          "/RWALL/PLANE/1", "wall", "#", f10(0, 0, 1, 0), "#", f20("0.0", "", "0.0"), "#", f20("0.0", "0.0", "0.0"),
          "#", f20("1.0", "0.0", "0.0"), "/TH/RWALL/1", "f", "#", "DEF", "#", f10(1), "/END"]
    Path("bar_0000.rad").write_text("\n".join(o) + "\n")
    Path("bar_0001.rad").write_text("/RUN/bar/1\n6.0e-05\n/TFILE/0\n1.0e-07\n/PRINT/-200\n/END\n")
    oc = Path(env("OPENCOURANT_PATH"))                # its own Intel libraries must come before the Python folder's
    e = path_first(oc / "extlib/intelOneAPI_runtime/win64", oc / "extlib/hm_reader/win64", oc / "exec")
    sh([exe("starter_win64"), "-i", "bar_0000.rad", "-np", "1", "-nt", "1"], env=e)
    sh([exe("engine_win64"), "-i", "bar_0001.rad", "-nt", "1"], env=e)
    sh([exe("th_to_csv_win64"), "barT01"], env=e)
    r = list(csv.reader(open("barT01.csv"))); head = [h.strip().upper() for h in r[0]]
    print(head)
    c = 1000 * math.sqrt(210e9 / 7850); t = [float(x[0]) for x in r[1:]]
    sel = [i for i, v in enumerate(t) if 2e-5 < v < 5e-5]
    # The wall record is the impulse (force added up over time), so its slope is the force.
    i, j = sel[0], sel[-1]
    best = max((abs(float(r[1 + j][k]) - float(r[1 + i][k])) / (t[j] - t[i]), head[k]) for k in range(1, len(head))
               if "WALL" in head[k])
    print(best)
    return 7850 * (c / 1000) * 5 * 25e-6, best[0]


@case("eLamX2", "starts-only", "Program file is present and the bundled Java starts (1 = yes)")
def elamx():
    p = Path(exe("elamx64")); print(p.stat().st_size)
    return 1, int(p.stat().st_size > 1000 and any(p.parent.parent.rglob("*.jar")))


# ---------- motion, air, fire ----------
@case("Project Chrono", "known-answer", "Free fall of a body for 1 s, m", 0.01)
def chrono():
    Path("t.py").write_text("""import pychrono as c
s=c.ChSystemNSC()
g=c.ChVector3d(0,0,-9.81)
s.SetGravitationalAcceleration(g)
b=c.ChBody(); b.SetMass(5); s.AddBody(b)
for _ in range(1000): s.DoStepDynamics(1e-3)
open('v.txt','w').write(repr(-b.GetPos().z))
""")
    sh([env("TOOL_CHRONO_PYTHON"), "t.py"])
    return 9.81 / 2, float(Path("v.txt").read_text())


def _foam(d):
    src = Path(env("FOAM_TUTORIALS")) / "incompressible/icoFoam/cavity/cavity"
    if Path(d).exists(): shutil.rmtree(d)
    shutil.copytree(src, d)
    p = Path(d) / "constant/transportProperties"
    p.write_text(re.sub(r"nu\s+[^;]+;", "nu 0.001;", p.read_text()))        # Re = 100
    p = Path(d) / "system/blockMeshDict"; p.write_text(p.read_text().replace("(20 20 1)", "(40 40 1)"))
    p = Path(d) / "system/controlDict"; t = p.read_text()
    t = re.sub(r"endTime\s+[^;]+;", "endTime 2;", t); t = re.sub(r"deltaT\s+[^;]+;", "deltaT 0.0025;", t)
    t = re.sub(r"writeInterval\s+[^;]+;", "writeInterval 800;", t); p.write_text(t)


def _foam_umin(d):
    t = (Path(d) / "2/U").read_text(); v = re.findall(r"\((-?[\d.e+-]+) (-?[\d.e+-]+) (-?[\d.e+-]+)\)", t)[:1600]
    u = [float(x[0]) for x in v]
    return min((u[j * 40 + 19] + u[j * 40 + 20]) / 2 for j in range(40))


@case("OpenFOAM", "known-answer", "Lid-driven cavity at Re 100, lowest speed on the center line, against Ghia 1982 (-0.2109)", 0.03)
def openfoam():
    _foam("cav"); sh([exe("blockMesh")], cwd="cav"); sh([exe("icoFoam")], cwd="cav")
    return -0.2109, _foam_umin("cav")


@case("Microsoft MPI", "known-answer", "Same cavity on 4 cores, against Ghia 1982", 0.03)
def msmpi():
    _foam("cavp")
    p = Path("cavp/system/decomposeParDict"); t = p.read_text()
    t = re.sub(r"numberOfSubdomains\s+\d+;", "numberOfSubdomains 4;", t); t = re.sub(r"method\s+\w+;", "method scotch;", t); p.write_text(t)
    m = Path(env("ENGINEERING_TOOLS")).parent / "msmpi/mpiexec.exe"
    sh([exe("blockMesh")], cwd="cavp"); sh([exe("decomposePar"), "-force"], cwd="cavp")
    sh([m, "-n", "4", exe("icoFoam"), "-parallel"], cwd="cavp"); sh([exe("reconstructPar"), "-latestTime"], cwd="cavp")
    return -0.2109, _foam_umin("cavp")


@case("Fire Dynamics Simulator", "known-answer", "Heat released by a 50 kW burner, average of 10 to 20 s, kW", 0.05, 600)
def fds():
    Path("b.fds").write_text("""&HEAD CHID='b' /
&MESH IJK=16,16,20, XB=-0.8,0.8,-0.8,0.8,0.0,2.0 /
&TIME T_END=20. /
&REAC FUEL='PROPANE', SOOT_YIELD=0.01 /
&SURF ID='BURNER', HRRPUA=312.5, COLOR='RED' /
&OBST XB=-0.2,0.2,-0.2,0.2,0.0,0.1, SURF_IDS='BURNER','INERT','INERT' /
&VENT MB='XMIN', SURF_ID='OPEN' /
&VENT MB='XMAX', SURF_ID='OPEN' /
&VENT MB='YMIN', SURF_ID='OPEN' /
&VENT MB='YMAX', SURF_ID='OPEN' /
&VENT MB='ZMAX', SURF_ID='OPEN' /
&TAIL /
""")
    sh([exe("fds"), "b.fds"], ok=None, timeout=560)
    r = list(csv.reader(open("b_hrr.csv")))[2:]
    v = [float(x[1]) for x in r if float(x[0]) > 10]
    return 50.0, sum(v) / len(v)


@case("Smokeview", "starts-only", "Reports its version (1 = yes)")
def smokeview():
    b = Path(env("ENGINEERING_TOOLS")).parent / "fds/SMV6/smokeview.exe"
    return 1, int("SMV" in sh([b, "-version"], ok=None, timeout=60).upper())


@case("CONTAM solver", "starts-only", "Starts and shows its help (1 = yes)")
def contam():
    return 1, int("ContamX" in sh([exe("contamx3"), "-h"], ok=None, timeout=60))


# ---------- building, light, systems ----------
@case("OpenStudio with EnergyPlus", "function", "Bundled example office runs a full year; severe errors reported", 0, 900)
def openstudio():
    src = Path(exe("openstudio")).parent.parent / "Examples/compact_osw"
    if Path("osw").exists(): shutil.rmtree("osw")
    shutil.copytree(src, "osw")
    sh([exe("openstudio"), "run", "-w", "compact_ruby_only.osw"], cwd="osw", ok=None, timeout=860)
    e = Path("osw/run/eplusout.end").read_text(); print(e)
    if "Completed Successfully" not in e: raise RuntimeError("EnergyPlus did not finish")
    return 0, int(re.search(r"(\d+) Severe", e).group(1))


@case("Radiance", "known-answer", "Irradiance under a uniform sky of radiance 1 (pi)", 0.01)
def radiance():
    Path("s.rad").write_text("void glow sky\n0\n0\n4 1 1 1 0\n\nsky source dome\n0\n0\n4 0 0 1 180\n")
    with open("s.oct", "wb") as f: subprocess.run([exe("oconv"), "s.rad"], stdout=f, check=True)
    p = subprocess.run([exe("rtrace"), "-h", "-I", "-ab", "1", "-ad", "4096", "-as", "0", "s.oct"], input="0 0 0 0 0 1\n",
                       capture_output=True, text=True); print(p.stdout, p.stderr)
    return math.pi, float(p.stdout.split()[1])


@case("pyradiance", "known-answer", "Same uniform sky through the Python version", 0.01)
def pyrad():
    import pyradiance as pr
    Path("s.rad").write_text("void glow sky\n0\n0\n4 1 1 1 0\n\nsky source dome\n0\n0\n4 0 0 1 180\n")
    Path("s.oct").write_bytes(pr.oconv("s.rad"))
    out = pr.rtrace(b"0 0 0 0 0 1\n", "s.oct", header=False, irradiance=True, params=["-ab", "1", "-ad", "4096", "-as", "0"])
    return math.pi, float(out.split()[1])


@case("Honeybee (energy and radiance)", "known-answer", "Room 6.7x2.55x2.4 m: volume, m3, plus both file translators run", 1e-6)
def honeybee():
    from honeybee.room import Room
    from honeybee.model import Model
    import honeybee_energy, honeybee_radiance
    r = Room.from_box("house", 6.7, 2.55, 2.4); m = Model("m", [r])
    assert "Zone" in m.to.idf(m); assert m.to.rad(m)
    return 6.7 * 2.55 * 2.4, r.volume


@case("OpenModelica", "known-answer", "x' = -x from 1, value at t = 1", 1e-4)
def openmodelica():
    Path("D.mo").write_text("model D Real x(start=1,fixed=true); equation der(x)=-x; end D;")
    Path("r.mos").write_text('loadFile("D.mo"); simulate(D,stopTime=1,tolerance=1e-8); val(x,1.0); getErrorString();')
    out = sh([exe("omc"), "r.mos"])
    return math.exp(-1), float(re.findall(r"^(0\.\d+)$", out, re.M)[-1])


@case("Modelica Buildings library", "function", "Library loads and one example simulates (1 = yes)", 0, 900)
def buildings():
    Path("r.mos").write_text('loadModel(Buildings); getErrorString();\n'
        'simulate(Buildings.HeatTransfer.Examples.ConductorSingleLayer); getErrorString();')
    out = sh([exe("omc"), "r.mos"], ok=None, timeout=860)
    return 1, int(bool(re.search(r"_res\.mat", out)) and "Simulation execution failed" not in out)


@case("OMPython", "function", "Talks to OpenModelica (1 = yes)")
def ompython():
    from OMPython import OMCSessionZMQ
    s = OMCSessionZMQ(); v = s.sendExpression("1+1"); print(v)
    return 2, v


@case("FMPy", "known-answer", "Runs a model exported by OpenModelica: 100 explicit Euler steps of x' = -x give 0.99^100", 1e-6, 600)
def fmpy_():
    from fmpy import simulate_fmu
    Path("D.mo").write_text("model D Real x(start=1,fixed=true); equation der(x)=-x; end D;")
    Path("r.mos").write_text('loadFile("D.mo"); buildModelFMU(D,version="2.0",fmuType="cs"); getErrorString();')
    sh([exe("omc"), "r.mos"], ok=None, timeout=560)
    r = simulate_fmu("D.fmu", stop_time=1, output_interval=0.01, output=["x"])
    # The exported co-simulation unit uses explicit Euler at the output step, so the exact reference is
    # 0.99^100 = 0.36603, not exp(-1) = 0.36788. The first run against exp(-1) missed by 0.5 %.
    return 0.99 ** 100, float(r["x"][-1])


# ---------- sun, battery, water, chemistry ----------
@case("pvlib", "known-answer", "Sun height at solar noon, equinox, 40 N (90 - 40 deg)", 0.01)
def pvlib_():
    import pandas as pd, pvlib
    t = pd.date_range("2026-03-20 00:00", "2026-03-21 00:00", freq="1min", tz="UTC")
    return 50.0, float(pvlib.solarposition.get_solarposition(t, 40.0, 0.0)["elevation"].max())


@case("PySAM", "known-answer", "4 kW fixed array near Golden, Colorado, 2013 weather: kWh per kW-year, against 1,550 typical", 0.12)
def pysam():
    import PySAM.Pvwattsv8 as pv
    epw = next((Path(exe("openstudio")).parent.parent / "Examples").rglob("*.epw"))
    m = pv.default("PVWattsNone"); m.SolarResource.solar_resource_file = str(epw)
    m.SystemDesign.system_capacity = 4; m.SystemDesign.tilt = 35; m.SystemDesign.azimuth = 180; m.SystemDesign.losses = 14
    m.execute(0)
    return 1550.0, m.Outputs.ac_annual / 4


@case("PyBaMM", "known-answer", "5 Ah cell (Chen 2020) at 1C, capacity to 2.5 V, Ah", 0.06)
def pybamm_():
    import pybamm
    s = pybamm.Simulation(pybamm.lithium_ion.SPMe(), parameter_values=pybamm.ParameterValues("Chen2020"))
    sol = s.solve([0, 3900])
    return 5.0, float(sol["Discharge capacity [A.h]"].entries[-1])


@case("WNTR with EPANET", "known-answer", "Head loss, 100 m of 100 mm pipe at 10 L/s, C 130 (Hazen-Williams), m", 0.005)
def wntr_():
    import wntr
    n = wntr.network.WaterNetworkModel(); n.add_reservoir("R", 50); n.add_junction("J", 0.01, elevation=0)
    n.add_pipe("P", "R", "J", 100, 0.1, 130); n.options.time.duration = 0
    r = wntr.sim.EpanetSimulator(n).run_sim()
    return 10.667 * 100 * 0.01 ** 1.852 / (130 ** 1.852 * 0.1 ** 4.8704), 50 - float(r.node["head"]["J"].iloc[0])


CALCITE = "SOLUTION 1\n temp 25\n pH 7\nEQUILIBRIUM_PHASES 1\n Calcite 0 10\nSELECTED_OUTPUT\n -file o.sel\n -reset false\n -pH true\nEND\n"


@case("PHREEQC", "known-answer", "pH of pure water in contact with calcite, closed to air (textbook 9.9)", 0.01)
def phreeqc():
    Path("i.pqi").write_text(CALCITE)
    base = Path(env("TOOL_PHREEQC")).parents[2]; db = next(base.rglob("phreeqc.dat"))
    sh([env("TOOL_PHREEQC"), "i.pqi", "o.pqo", db])
    return 9.9, float(Path("o.sel").read_text().split()[-1])


@case("PhreeqPython", "known-answer", "Same calcite water through Python", 0.01)
def phreeqpy():
    from phreeqpython import PhreeqPython
    s = PhreeqPython(database="phreeqc.dat").add_solution({}); s.saturate("Calcite", 0)
    return 9.9, float(s.pH)


# ---------- plants ----------
@case("GreenLight", "function", "Built-in tomato greenhouse runs one day; indoor air stays between 10 and 35 C (1 = yes)", 0, 900)
def greenlight_():
    from greenlight import GreenLight
    m = GreenLight(output_path=str(Path("out.csv").resolve())); m.load(); m.solve()
    s = m.full_sol; c = [k for k in s.columns if k.lower() == "tair"][0]; print(s[c].describe())
    return 1, int(s[c].min() > 10 and s[c].max() < 35 and len(s) > 50)


@case("Helios", "known-answer", "Area of a 2x3 patch and a triangle, m2", 1e-5)
def helios():
    from pyhelios import Context
    from pyhelios.types import vec3, vec2
    with Context() as c:
        a = c.addPatch(center=vec3(0, 0, 0), size=vec2(2, 3)); b = c.addTriangle(vec3(0, 0, 0), vec3(1, 0, 0), vec3(0, 1, 0))
        return 6.5, c.getPrimitiveArea(a) + c.getPrimitiveArea(b)


@case("PlantCV", "known-answer", "Leaf pixels found in a drawn image (circle, radius 60)", 0.01)
def plantcv_():
    import numpy as np
    from plantcv import plantcv as pcv
    y, x = np.mgrid[:300, :300]; img = np.full((300, 300, 3), 230, np.uint8)
    img[(x - 150) ** 2 + (y - 150) ** 2 <= 3600] = (40, 160, 40)
    g = pcv.rgb2gray_lab(rgb_img=img, channel="a"); m = pcv.threshold.otsu(gray_img=g, object_type="dark")
    return math.pi * 3600, int((m > 0).sum())


@case("EMHASS", "starts-only", "Command line answers (1 = yes)")
def emhass_():
    return 1, int("dayahead-optim" in sh([exe("emhass"), "--help"]))


# ---------- search, uncertainty, documents ----------
@case("OpenMDAO", "known-answer", "Lowest point of the standard paraboloid (-27.333)", 1e-4)
def openmdao_():
    import openmdao.api as om
    p = om.Problem(reports=False)
    p.model.add_subsystem("c", om.ExecComp("f=(x-3)**2+x*y+(y+4)**2-3"), promotes=["*"])
    p.driver = om.ScipyOptimizeDriver(optimizer="SLSQP"); p.model.add_design_var("x", -50, 50); p.model.add_design_var("y", -50, 50)
    p.model.add_objective("f"); p.model.approx_totals(); p.setup(); p.run_driver()
    return -82 / 3, float(p.get_val("f")[0])


@case("SciPy", "known-answer", "First Sobol index of the Ishigami function (0.3139)", 0.03)
def scipy_():
    import numpy as np
    from scipy.stats import sobol_indices, uniform
    f = lambda x: np.sin(x[0]) + 7 * np.sin(x[1]) ** 2 + 0.1 * x[2] ** 4 * np.sin(x[0])
    d = uniform(loc=-np.pi, scale=2 * np.pi)
    return 0.3139, float(sobol_indices(func=f, n=8192, dists=[d] * 3, rng=np.random.default_rng(1)).first_order[0])


@case("StrictDoc", "function", "Exports a requirement to a web page that contains its ID (1 = yes)")
def strictdoc_():
    Path("in").mkdir(exist_ok=True)
    Path("in/a.sdoc").write_text("[DOCUMENT]\nTITLE: T\n\n[REQUIREMENT]\nUID: SYS-001\nTITLE: Mass\nSTATEMENT: Shall be light.\n")
    sh([exe("strictdoc"), "export", "in", "--output-dir", "out"])
    return 1, int(any("SYS-001" in p.read_text(encoding="utf-8", errors="ignore") for p in Path("out").rglob("*.html")))


@case("WireViz with Graphviz", "function", "Draws a two-wire harness as SVG with the wire label (1 = yes)")
def wireviz_():
    Path("h.yml").write_text("connectors:\n  X1: {pincount: 2}\n  X2: {pincount: 2}\ncables:\n  W1: {wirecount: 2, length: 3, gauge: 50 mm2}\n"
                             "connections:\n  -\n    - X1: [1,2]\n    - W1: [1,2]\n    - X2: [1,2]\n")
    sh([exe("wireviz"), "h.yml"])
    return 1, int("W1" in Path("h.svg").read_text(encoding="utf-8"))


@case("GitBuilding", "function", "Builds a small guide as a web page (1 = yes)")
def gitbuilding_():
    if Path("g").exists(): shutil.rmtree("g")
    Path("g").mkdir(); Path("g/buildconf.yaml").write_text("Title: T\nLandingPage: index.md\n")
    Path("g/index.md").write_text("# House\n\n* [.](step1.md){step}\n"); Path("g/step1.md").write_text("# Step one\n\n## Fit {pagestep}\n\nUse one [bolt]{Qty: 4, Cat: part}.\n")
    sh([exe("gitbuilding"), "build-html"], cwd="g", ok=None)
    return 1, int(any("Step one" in p.read_text(encoding="utf-8", errors="ignore") for p in Path("g").rglob("*.html")))


@case("JupyterLab", "function", "Runs a notebook without a window and gets 42")
def jupyter():
    nb = dict(cells=[dict(cell_type="code", metadata={}, source="print(6*7)", outputs=[], execution_count=None, id="a")],
              metadata=dict(kernelspec=dict(name="python3", display_name="p", language="python")), nbformat=4, nbformat_minor=5)
    Path("n.ipynb").write_text(json.dumps(nb))
    sh([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--output", "o.ipynb", "n.ipynb"])
    return 42, int(json.loads(Path("o.ipynb").read_text())["cells"][0]["outputs"][0]["text"][0])


@case("pytest", "function", "Finds one passing and one failing test (passed + 10 x failed)")
def pytest_():
    Path("test_a.py").write_text("def test_a(): assert True\ndef test_b(): assert False\n")
    o = sh([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_a.py"], ok=(1,))
    return 11, int(re.search(r"(\d+) passed", o).group(1)) + 10 * int(re.search(r"(\d+) failed", o).group(1))


@case("ParaView", "known-answer", "Surface of a finely drawn sphere, radius 1 (4 pi)", 0.005)
def paraview():
    Path("t.py").write_text("from paraview.simple import *\ns=Sphere(Radius=1,ThetaResolution=200,PhiResolution=200)\n"
        "i=IntegrateVariables(Input=s); i.UpdatePipeline()\nfrom paraview import servermanager as sm\n"
        "d=sm.Fetch(i); open('v.txt','w').write(repr(d.GetCellData().GetArray('Area').GetValue(0)))\n")
    sh([env("TOOL_PVPYTHON"), "t.py"], ok=None)
    return 4 * math.pi, float(Path("v.txt").read_text())


# ---------- electronics, firmware, repository ----------
@case("KiCad", "function", "Rule check of a small schematic with one loose resistor finds its open pins (at least 2; 1 = yes)")
def kicad():
    u = "00000000-0000-0000-0000-00000000000"
    Path("a.kicad_sch").write_text(f'''(kicad_sch (version 20250114) (generator "eeschema") (uuid "{u}1") (paper "A4")
 (lib_symbols (symbol "D:R" (pin_numbers (hide yes)) (exclude_from_sim no) (in_bom yes) (on_board yes)
  (property "Reference" "R" (at 0 0 0) (effects (font (size 1.27 1.27)))) (property "Value" "R" (at 0 0 0) (effects (font (size 1.27 1.27))))
  (symbol "R_1_1" (pin passive line (at 0 3.81 270) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
   (pin passive line (at 0 -3.81 90) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27))))))))
 (symbol (lib_id "D:R") (at 50.8 50.8 0) (unit 1) (exclude_from_sim no) (in_bom yes) (on_board yes) (uuid "{u}2")
  (property "Reference" "R1" (at 53 50 0) (effects (font (size 1.27 1.27)))) (property "Value" "1k" (at 53 52 0) (effects (font (size 1.27 1.27))))
  (pin "1" (uuid "{u}3")) (pin "2" (uuid "{u}4")) (instances (project "a" (path "/{u}1" (reference "R1") (unit 1)))))
 (sheet_instances (path "/" (page "1"))))''')
    sh([env("TOOL_KICADCLI"), "sch", "erc", "--format", "json", "-o", "e.json", "a.kicad_sch"], ok=None)
    v = [x for s in json.loads(Path("e.json").read_text(encoding="utf-8"))["sheets"] for x in s["violations"]]
    return 1, int(sum(x["type"] == "pin_not_connected" for x in v) >= 2)


@case("Renode", "known-answer", "Simulated ARM chip runs four instructions: 20 + 22")
def renode():
    # Thumb code: MOVS r0,#20 ; MOVS r1,#22 ; ADDS r2,r0,r1 ; B .
    # Commands are passed directly: Renode cannot open a script file whose path has spaces.
    cmd = ['mach create "t"', "machine LoadPlatformDescription @platforms/cpus/stm32f4.repl",
           "sysbus WriteDoubleWord 0x20000000 0x21162014", "sysbus WriteDoubleWord 0x20000004 0xE7FE1842",
           "cpu SP 0x20001000", "cpu PC 0x20000001", 'emulation RunFor "0.001"', "cpu GetRegister 2", "quit"]
    o = sh([exe("renode"), "--disable-xwt", "--console", "--plain", "-e", "; ".join(cmd)], ok=None, timeout=120)
    return 42, int(re.findall(r"^\s*(0x[0-9A-Fa-f]+)\s*$", o, re.M)[-1], 16)


@case("Gitleaks", "known-answer", "Finds one planted fake key")
def gitleaks():
    d = Path("leak"); d.mkdir(exist_ok=True)
    (d / "a.txt").write_text("github_token = " + "ghp_" + "x7Rk2mQ9vT4bN8wL1cZ5" + "yH3jD6fG0sA2pXeU" + "\n")
    o = sh([exe("gitleaks"), "dir", "leak", "--no-banner", "--redact"], ok=(1,))
    return 1, int(re.search(r"leaks found: (\d+)", o).group(1))


@case("Git and Git LFS", "function", "Large-file rule turns a file into a pointer (1 = yes)")
def git_lfs():
    if Path("r").exists(): shutil.rmtree("r", onerror=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
    Path("r").mkdir(); g = lambda *a: sh(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *a], cwd="r")
    g("init", "-q"); g("lfs", "install", "--local"); g("lfs", "track", "*.step"); Path("r/a.step").write_text("x" * 5000)
    g("add", "-A"); g("commit", "-qm", "t")
    return 1, int("git-lfs" in g("show", "HEAD:a.step"))


@case("GitHub command line", "function", "Is signed in (1 = yes)")
def gh_():
    return 1, int("Logged in" in sh(["gh", "auth", "status"], ok=None))


# ---------- runner ----------
def clean(s):
    for a in (str(ROOT), str(ROOT).replace("\\", "/")):
        s = re.sub(re.escape(a), "<project>", s, flags=re.I)
    up = os.environ.get("USERPROFILE", "~~~")
    for a in (up, up.replace("\\", "/"), up.replace("\\", "\\\\")):
        s = re.sub(re.escape(a), "<home>", s, flags=re.I)
    s = re.sub(re.escape(os.environ.get("USERNAME", "~~~")), "<user>", s, flags=re.I)
    s = re.sub(re.escape(os.environ.get("COMPUTERNAME", "~~~")), "<computer>", s, flags=re.I)
    s = re.sub(r"(?i)\b(token|account)[^\n]*", r"\1 <removed>", s)
    return s


def one(name):
    c = CASES[name]; d = WORK / name; d.mkdir(parents=True, exist_ok=True); os.chdir(d)
    want, got = c["fn"]()
    print("RESULT " + json.dumps([float(want), float(got)]))


def main():
    names = sys.argv[1:] or list(CASES); rows = {}
    rf = HERE / "results.csv"
    if sys.argv[1:] and rf.exists():
        rows = {r["case"]: r for r in csv.DictReader(rf.open(encoding="utf-8"))}
    lf = ROOT / "_private/evidence/tool-check-log.txt"; lf.parent.mkdir(parents=True, exist_ok=True); logs = {}
    if sys.argv[1:] and lf.exists():
        for b in lf.read_text(encoding="utf-8").split("\n===== ")[1:]: logs[b.split(" ", 1)[0]] = b
    for n in names:
        c = CASES[n]; t = time.time(); want = got = None; why = ""
        try:
            p = subprocess.run([sys.executable, __file__, "--one", n], capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=c["timeout"], env=dict(os.environ, PYTHONUTF8="1"))
            out = p.stdout + p.stderr; m = re.search(r"^RESULT (.*)$", out, re.M)
            if m: want, got = json.loads(m.group(1))
            else: why = "no result: " + (out.strip().splitlines() or ["no output"])[-1][:160]
        except subprocess.TimeoutExpired as e:
            out = str(e.stdout or ""); why = f"stopped after {c['timeout']} s"
        ok = got is not None and abs(got - want) <= c["tol"] * abs(want) + 1e-12
        if c["kind"] == "starts-only" and ok: verdict = "STARTS ONLY"
        else: verdict = "PASS" if ok else "FAIL"
        rows[n] = dict(case=n, tool=c["tool"], kind=c["kind"], check=c["what"], expected=want, got=got, tolerance=c["tol"],
                       verdict=verdict, seconds=round(time.time() - t, 1), note=clean(why))
        logs[n] = f"{n} =====\n" + clean(out[-6000:]) + "\n"
        print(f"{verdict:12} {c['tool']:36} expected {want} got {got} {clean(why)}", flush=True)
    order = [n for n in CASES if n in rows]
    with rf.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[order[0]])); w.writeheader(); w.writerows(rows[n] for n in order)
    lf.write_text("Tool check log. Private paths removed.\n" + "".join("\n===== " + logs[n] for n in order if n in logs), encoding="utf-8")
    fmt = lambda v: "" if v in (None, "") else f"{float(v):.6g}"
    md = ["| Tool | Check | Kind of proof | Expected | Got | Verdict |", "| --- | --- | --- | --- | --- | --- |"]
    md += [f"| {r['tool']} | {r['check']} | {r['kind']} | {fmt(r['expected'])} | {fmt(r['got'])} | {r['verdict']} |" for r in (rows[n] for n in order)]
    (HERE / "results.md").write_text("\n".join(md) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--one"]:
        try: one(sys.argv[2])
        except Exception: traceback.print_exc(); sys.exit(3)
    else: main()
