# SPDX-License-Identifier: GPL-3.0-or-later
"""Air over the house: how hard does it pull on the roof panels, skylight and upper walls? Writes an OpenFOAM case and reads its result (VT-07, DEC-044).
python sim/nose-wind/case.py NAME          writes _scratch/nose-wind/NAME; names are in RUNS
then, in that folder:  blockMesh; surfaceFeatureExtract; snappyHexMesh -overwrite; checkMesh; potentialFoam; simpleFoam     (parallel: see README.md)
python sim/nose-wind/case.py NAME --read   the patches' coefficients from the last stored surface
Steady flow (RANS, k-omega SST). It gives MEAN pull. Short peaks under the edge are higher and need a time-dependent run."""
import math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; OUT = ROOT / "_scratch/nose-wind"
# speed m/s over the ground's air, angle of the wind off the nose in degrees (90 = from the sun side), truck in front, radius of the nose's edges in m, cell of the outer box in m, steps
RUNS = {"smoke": (49.17, 0, True, 0.0, 1.0, 20), "ahead": (49.17, 0, True, 0.0, 0.5, 2500), "ahead-fine": (49.17, 0, True, 0.0, 0.36, 3000), "ahead-round": (49.17, 0, True, 0.3, 0.5, 2500),
        "gust-from-side": (31.7, 39, True, 0.0, 0.5, 2500), "parked-side": (45.0, 90, False, 0.0, 0.5, 2500), "parked-corner": (45.0, 45, False, 0.0, 0.5, 2500)}
# House in the axes of cad/route/plans/gooseneck-7400.yaml (gate2/interior-short): x to the rear from the inside of the lower front wall, y from the inside of the sun wall. Here in m, y from the middle, z from the road.
W = 1.210; TOP = 3.437; NOSE = -2.587; STEP = -0.137; REAR = 4.813; UNDER_NOSE = 1.624; UNDER = 0.700      # 837 + 2,440 + 160 roof; wheels, legs and panels are left out
side = [(NOSE, UNDER_NOSE), (STEP, UNDER_NOSE), (STEP, UNDER), (REAR, UNDER), (REAR, TOP), (NOSE, TOP)]
TRUCK = [("cab", -5.90, -3.60, 1.00, 0.45, 1.95), ("hood", -7.60, -5.90, 0.95, 0.45, 1.25), ("bed", -3.60, -1.60, 1.00, 0.60, 1.40)]      # x from, x to, half width, z from, z to; a full-size pickup, ASSUMED; cab 1.0 m ahead of the nose, reports/gate-2/towing-range.md
Y0 = -1.073      # y of the plan at the middle of the house, so plan y - 1.073
PATCH = {"far 1": (-2.576, -0.522, 1.163, 2.255), "sun 1": (-2.576, -0.522, -0.109, 0.983), "far 2": (-0.512, 1.542, 1.163, 2.255), "sun 2": (-0.512, 1.542, -0.109, 0.983),
         "far 3": (1.552, 3.606, 1.163, 2.255), "rear, crosswise": (3.710, 4.802, 0.046, 2.100), "skylight": (1.654, 3.597, 0.092, 1.058)}      # x from, to, plan y from, to


def tri(f, name, tris):
    f.write(f"solid {name}\n")
    for t in tris: f.write("facet normal 0 0 0\nouter loop\n" + "".join("vertex %.5f %.5f %.5f\n" % p for p in t) + "endloop\nendfacet\n")
    f.write(f"endsolid {name}\n")


def box(x0, x1, w, z0, z1):
    p = lambda a, b, c: ((x0, x1)[a], (-w, w)[b], (z0, z1)[c]); o = []
    for a, b, c, d in (((0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0)), ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), ((0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0)), ((0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0)), ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))):
        o += [(p(*a), p(*b), p(*c)), (p(*a), p(*c), p(*d))]
    return o


def house(r):
    """Outline from the side, drawn out over the width; with r > 0 the nose is an added cap: rounded top, bottom and side edges, r long, in slices."""
    rings = [(NOSE, W, UNDER_NOSE, TOP)]
    if r: rings = [(NOSE - r * math.cos(a), W - r * (1 - math.sin(a)), UNDER_NOSE + r * (1 - math.sin(a)), TOP - r * (1 - math.sin(a))) for a in (i * math.pi / 24 for i in range(13))]
    t = []; quad = lambda a, b, c, d: t.extend([(a, b, c), (a, c, d)]); c4 = lambda g: [(g[0], -g[1], g[2]), (g[0], g[1], g[2]), (g[0], g[1], g[3]), (g[0], -g[1], g[3])]
    f = c4(rings[0]); quad(f[0], f[3], f[2], f[1])
    for g, h in zip(rings, rings[1:]):
        a, b = c4(g), c4(h)
        for i in range(4): quad(a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i])
    for y, flip in ((-W, False), (W, True)):              # side walls as two boxes: raised part and lower body
        for x0, x1, z0 in ((NOSE, STEP, UNDER_NOSE), (STEP, REAR, UNDER_NOSE), (STEP, REAR, UNDER)):
            z1 = UNDER_NOSE if z0 == UNDER else TOP; q = [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)]; quad(*(q[::-1] if flip else q))
    for x0, x1, z, up in ((NOSE, STEP, UNDER_NOSE, 0), (STEP, REAR, UNDER, 0), (NOSE, STEP, TOP, 1), (STEP, REAR, TOP, 1)):
        q = [(x0, -W, z), (x1, -W, z), (x1, W, z), (x0, W, z)]; quad(*(q if up else q[::-1]))
    for z0, z1 in ((UNDER_NOSE, TOP), (UNDER, UNDER_NOSE)): quad((REAR, -W, z0), (REAR, W, z0), (REAR, W, z1), (REAR, -W, z1))
    quad((STEP, -W, UNDER), (STEP, -W, UNDER_NOSE), (STEP, W, UNDER_NOSE), (STEP, W, UNDER)); return t


HEAD = "FoamFile {{ version 2.0; format ascii; class {c}; object {o}; }}\n"
def write(name):
    v, ang, truck, r, cell, steps = RUNS[name]; d = OUT / name; a = math.radians(ang); u = (v * math.cos(a), v * math.sin(a), 0.0); smoke = name == "smoke"
    def put(p, text, c="dictionary"): f = d / p; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(HEAD.format(c=c, o=f.name) + text + "\n", newline="\n")
    (d / "constant/triSurface").mkdir(parents=True, exist_ok=True); names = ["house"] + ([t[0] for t in TRUCK] if truck else [])
    with (d / "constant/triSurface/house.stl").open("w", newline="\n") as f: tri(f, "house", house(r))
    if truck:
        for n, *b in TRUCK:
            with (d / f"constant/triSurface/{n}.stl").open("w", newline="\n") as f: tri(f, n, box(*b))
    k = 1.5 * (0.05 * v) ** 2; om = k ** 0.5 / (0.09 ** 0.25 * 0.3); vec = "(%.4f %.4f 0)" % u[:2]      # 5% turbulence, eddies of 0.3 m, ASSUMED
    X, Y, Z = (-25, 45), (-30, 30), (0, 25); n = [round((b - a_) / cell) for a_, b in (X, Y, Z)]; e = lambda i: "(%g %g %g)" % (X[i in (1, 2, 5, 6)], Y[i in (2, 3, 6, 7)], Z[i > 3])
    put("system/blockMeshDict", f"scale 1; vertices ({' '.join(e(i) for i in range(8))}); blocks (hex (0 1 2 3 4 5 6 7) ({n[0]} {n[1]} {n[2]}) simpleGrading (1 1 1)); edges ();\n"
        "boundary ( air { type patch; faces ((0 4 7 3) (1 2 6 5) (0 1 5 4) (3 7 6 2) (4 5 6 7)); } road { type wall; faces ((0 3 2 1)); } );")
    put("system/surfaceFeatureExtractDict", "\n".join(f"{x}.stl {{ extractionMethod extractFromSurface; extractFromSurfaceCoeffs {{ includedAngle 150; }} writeObj no; }}" for x in names))
    lv = 2 if smoke else 4; near = lv + (1 if smoke else 2)      # 0.5 m / 2^5 = 16 mm on the roof's front edge
    geo = "".join(f"{x}.stl {{ type triSurfaceMesh; name {x}; }}\n" for x in names) + f"edge {{ type searchableBox; min ({NOSE - .35} {-W - .15} {TOP - .35}); max ({NOSE + 2.4} {W + .15} {TOP + .35}); }}\nroof {{ type searchableBox; min ({NOSE - .4} {-W - .3} {TOP - .4}); max ({REAR + .3} {W + .3} {TOP + .6}); }}\nround {{ type searchableBox; min (-9 -3 0); max (12 3 5); }}\n"
    put("system/snappyHexMeshDict", f"castellatedMesh true; snap true; addLayers {'false' if smoke else 'true'};\ngeometry {{\n{geo}}}\n"
        f"castellatedMeshControls {{ maxLocalCells 4000000; maxGlobalCells 20000000; minRefinementCells 10; maxLoadUnbalance 0.1; nCellsBetweenLevels 3; resolveFeatureAngle 30; allowFreeStandingZoneFaces true; locationInMesh (-12.123 7.117 6.131);\n features ({' '.join(f'{{ file \"{x}.eMesh\"; level {lv + (x == "house")}; }}' for x in names)});\n"
        f" refinementSurfaces {{ {' '.join(f'{x} {{ level ({lv} {lv + (x == "house")}); patchInfo {{ type wall; }} }}' for x in names)} }}\n refinementRegions {{ edge {{ mode inside; levels ((1e15 {near - (0 if smoke else 1)})); }} roof {{ mode inside; levels ((1e15 {lv})); }} round {{ mode inside; levels ((1e15 {lv - 2})); }} }} }}\n"
        "snapControls { nSmoothPatch 3; tolerance 2.0; nSolveIter 50; nRelaxIter 5; nFeatureSnapIter 10; implicitFeatureSnap false; explicitFeatureSnap true; multiRegionFeatureSnap false; }\n"
        "addLayersControls { relativeSizes true; layers { house { nSurfaceLayers 4; } } expansionRatio 1.2; finalLayerThickness 0.4; minThickness 0.05; nGrow 0; featureAngle 120; slipFeatureAngle 30; nRelaxIter 5; nSmoothSurfaceNormals 1; nSmoothNormals 3; nSmoothThickness 10; maxFaceThicknessRatio 0.5; maxThicknessToMedialRatio 0.3; minMedialAxisAngle 90; nBufferCellsNoExtrude 0; nLayerIter 50; }\n"
        "meshQualityControls { maxNonOrtho 65; maxBoundarySkewness 20; maxInternalSkewness 4; maxConcave 80; minVol 1e-13; minTetQuality 1e-15; minArea -1; minTwist 0.02; minDeterminant 0.001; minFaceWeight 0.05; minVolRatio 0.01; minTriangleTwist -1; nSmoothScale 4; errorReduction 0.75; relaxed { maxNonOrtho 75; } }\nmergeTolerance 1e-6;")
    put("system/controlDict", f"application simpleFoam; startFrom latestTime; stopAt endTime; endTime {steps}; deltaT 1; writeControl timeStep; writeInterval {steps if smoke else 500}; purgeWrite 2; writeFormat ascii; writePrecision 7; timeFormat general; runTimeModifiable true;\n"
        f"functions {{ skin {{ type surfaces; libs (sampling); writeControl writeTime; interpolationScheme cell; surfaceFormat raw; fields (pMean); surfaces ( house {{ type patch; patches (house); interpolate false; triangulate false; }} ); }}\n"
        f" average {{ type fieldAverage; libs (fieldFunctionObjects); timeStart {steps // 2}; writeControl writeTime; fields ( p {{ mean on; prime2Mean off; base time; }} ); }} yPlus {{ type yPlus; libs (fieldFunctionObjects); writeControl writeTime; }}\n"
        f" force {{ type forceCoeffs; libs (forces); patches (house); rho rhoInf; rhoInf {1.225}; magUInf {v}; lRef 1; Aref {2 * W * (TOP - UNDER):.3f}; liftDir (0 0 1); dragDir ({u[0] / v:.5f} {u[1] / v:.5f} 0); CofR (0 0 0); pitchAxis (0 1 0); writeControl timeStep; writeInterval 10; }} }}")
    put("system/fvSchemes", "ddtSchemes { default steadyState; } gradSchemes { default cellLimited Gauss linear 1; } divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div(phi,k) bounded Gauss upwind; div(phi,omega) bounded Gauss upwind; div((nuEff*dev2(T(grad(U))))) Gauss linear; div(div(phi,U)) Gauss linear; }\nlaplacianSchemes { default Gauss linear limited corrected 0.5; } interpolationSchemes { default linear; } snGradSchemes { default limited corrected 0.5; } wallDist { method meshWave; }")
    put("system/fvSolution", "solvers { p { solver GAMG; smoother GaussSeidel; tolerance 1e-7; relTol 0.05; } Phi { solver GAMG; smoother DICGaussSeidel; tolerance 1e-6; relTol 0.01; } \"(U|k|omega)\" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-8; relTol 0.1; } }\n"
        "SIMPLE { nNonOrthogonalCorrectors 1; consistent yes; } potentialFlow { nNonOrthogonalCorrectors 5; } relaxationFactors { equations { U 0.8; k 0.7; omega 0.7; } fields { p 0.9; } }")
    put("system/decomposeParDict", "numberOfSubdomains 8; method scotch;")
    put("constant/transportProperties", "transportModel Newtonian; nu 1.5e-05;"); put("constant/turbulenceProperties", "simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs on; }")
    walls = names; wall = lambda s, extra="": "".join(f" {x} {{ {s} }}" for x in walls) + (extra or f" road {{ {s} }}")
    road = " road { type fixedValue; value uniform %s; }" % (f"({29.17 if v > 40 else 24.6} 0 0)" if truck else "(0 0 0)")      # on the road the ground runs past, at SAF-08's 105 km/h or our 55 mph; parked it stands
    put("0/U", f"dimensions [0 1 -1 0 0 0 0]; internalField uniform {vec}; boundaryField {{ air {{ type freestreamVelocity; freestreamValue uniform {vec}; value uniform {vec}; }}{wall('type noSlip;', road)} }}", "volVectorField")
    put("0/p", f"dimensions [0 2 -2 0 0 0 0]; internalField uniform 0; boundaryField {{ air {{ type freestreamPressure; freestreamValue uniform 0; value uniform 0; }}{wall('type zeroGradient;')} }}", "volScalarField")
    put("0/k", f"dimensions [0 2 -2 0 0 0 0]; internalField uniform {k:.5g}; boundaryField {{ air {{ type inletOutlet; inletValue uniform {k:.5g}; value uniform {k:.5g}; }}{wall(f'type kqRWallFunction; value uniform {k:.5g};')} }}", "volScalarField")
    put("0/omega", f"dimensions [0 0 -1 0 0 0 0]; internalField uniform {om:.5g}; boundaryField {{ air {{ type inletOutlet; inletValue uniform {om:.5g}; value uniform {om:.5g}; }}{wall(f'type omegaWallFunction; value uniform {om:.5g};')} }}", "volScalarField")
    put("0/nut", f"dimensions [0 2 -1 0 0 0 0]; internalField uniform {k / om:.5g}; boundaryField {{ air {{ type calculated; value uniform {k / om:.5g}; }}{wall('type nutkWallFunction; value uniform 0;')} }}", "volScalarField")
    print("written:", d.relative_to(ROOT))


def read(name):
    """Mean and lowest pressure coefficient on the roof under each part: an even 25 mm grid takes the nearest stored face, so small faces do not count more."""
    import numpy as np
    from scipy.spatial import cKDTree
    v = RUNS[name][0]; f = sorted((OUT / name / "postProcessing/skin").glob("*/*house.raw"), key=lambda p: float(p.parent.name))[-1]; a = np.loadtxt(f, comments="#"); a = a[a[:, 2] > TOP - 0.01]; t = cKDTree(a[:, :2])
    out = {}
    for n, (x0, x1, y0, y1) in PATCH.items():
        g = np.stack(np.meshgrid(np.arange(x0 + .0125, x1, .025), np.arange(y0 + Y0 + .0125, y1 + Y0, .025), indexing="ij"), -1); i = t.query(g.reshape(-1, 2))[1]; cp = a[i, 3].reshape(g.shape[:2]) / (0.5 * v * v)
        w = 6; s = np.lib.stride_tricks.sliding_window_view(cp, (min(w, cp.shape[0]), cp.shape[1])).mean((2, 3)); out[n] = (cp.mean(), s.min(), cp.min())      # whole part; hardest 150 mm wide strip across it; hardest spot
        print(f"{n:16} mean {out[n][0]:6.2f}   hardest 150 mm strip {out[n][1]:6.2f}   hardest spot {out[n][2]:6.2f}")
    return out


if __name__ == "__main__":
    n = sys.argv[1] if len(sys.argv) > 1 else sys.exit("name one of: " + ", ".join(RUNS))
    read(n) if "--read" in sys.argv else write(n)
