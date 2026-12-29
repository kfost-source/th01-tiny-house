# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""One command: draws the concept truck and its gooseneck mount and writes FreeCAD, STEP and Blender files with the same route and the same match and clash checks as the house.

python cad/truck/build_truck.py [--release] [--badges]     Works in _scratch/cad/th01-truck-concept. --release then sets the looks and copies the checked files to cad/ (look.py dress, look.py release). With --badges the maker's name is drawn too, and nothing is released.
CONCEPT for a future truck rated for this load. Today's R1T may not tow this house; the truck in every rule of TH-01 stays the Ford F-350. The truck is not part of the house's weight.
"""
import argparse, subprocess, shutil, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import yaml
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent / "route")]
import spec, check, build  # noqa: E402
NOTICE = ("TH-01 tiny house: CONCEPT TRUCK for a future vehicle rated for this load, with our own gooseneck mount. TODAY'S RIVIAN R1T MAY NOT TOW THIS HOUSE: it is rated 4,990 kg and 499 kg on the hitch, the house has up to 5,670 kg and about 1,160 kg. "
          "The truck in every rule of this project stays the Ford F-350. Our own drawing from published sizes and photos, not the maker's model, not checked or approved by the maker; names belong to their owners. Do not build, no warranty. License CERN-OHL-S 2.0. Source: https://github.com/kfost-source/th01-tiny-house")
ASM = dict(BDY="Painted body, doors, mirrors", LMP="Lamps", TRM="Bumpers, flares, sills", GLS="Glass and cab frame", BED="Bed and tailgate inside", INT="Cab inside", WHL="Wheels and brakes", RUN="Stand-ins under the floor", HIT="Gooseneck mount in the bed", BDG="Name of the maker")
FIXED = {"Battery pack, stand-in": 850.0, "Drive unit, rear, stand-in": 120.0, "Drive unit, front, stand-in": 120.0}; EMPTY = 3072.0      # empty weight SOURCED cars.com; the shares are ASSUMED


def finishes(): return yaml.safe_load((H / "finishes_t.yaml").read_text(encoding="utf-8"))


def model(badges=False):
    from build123d import Location, Pos, Rot
    import parts, hitch
    from shapes_t import BALL
    F = finishes(); spec.NOTICE = NOTICE; spec.STRUCTURE["TRK"] = dict(name="Concept truck and its mount", assemblies={k: dict(name=v, line="chassis") for k, v in ASM.items()})
    for k, v in F.items(): spec.FINISHES["FIN-TRK-" + k] = dict(material=v.get("material", "none"), color=v["color"], roughness=v["roughness"], metallic=v["metallic"], label="ASSUMED")
    L = parts.load(badges); raw = {q["name"]: q["shape"].volume * 1e-9 * F[q["finish"]].get("density", 1500) for q in L if q["group"] != "hitch"}; n = {q["name"]: len(q["places"]) for q in L}
    free = sum(v * n[k] for k, v in raw.items() if k not in FIXED); f = (EMPTY - sum(FIXED.values())) / free; out, count = [], {}
    down = Pos(BALL + 1100, 0, 874) * Rot(0, 90, 0) * Pos(-BALL - 1100, 0, -874); gate = lambda q: q["name"].startswith(("Tailgate", "Tail lamp in the tailgate", "Letter"))
    for q in L:
        a = q["assembly"]; count[a] = count.get(a, 0) + 1; steel = q["group"] == "hitch" and "material" in F[q["finish"]]; st = {}
        if q["moves"]: st["yard place"] = [Pos(hitch.TRAVEL, 0, 0) * x for x in q["places"]]
        if gate(q): st["tailgate down"] = [down * x for x in q["places"]]
        kg = {} if steel else dict(mass=round(.4 if q["group"] == "hitch" else FIXED.get(q["name"]) or max(raw[q["name"]] * f, .001), 4), mass_label="ASSUMED")
        out.append(spec.Part(f"TH01-TRK-{a}-{2000 + count[a]}-A", q["name"], q["shape"], "FIN-TRK-" + q["finish"], q["places"], material="steel" if steel else "", fidelity="L1", states=st, **kg))
    return spec.Model("th01-truck-concept" + ("-badges" if badges else ""), out, states=("road place", "yard place", "tailgate down"))


CURVED = ("volume, share", "box, mm", "part center, mm (own check)")


def again(rows, job, W, P):
    """The CAD programs integrate volume, center and box of thin, much cut spline panels only roughly. Where such a row misses its limit, the same solid is measured a second way, by a mesh of 0.05 mm, drawn from the source and from the file in question. Same limits; the row says so."""
    import numpy as np
    from build123d import import_brep, import_step
    from light import facemesh
    from step_job import leaves
    todo = {(k, r[1]) for k, r in rows if not r[4] and r[0] in CURVED}
    if not todo: return rows
    def size(s): v, _, f = facemesh(s, .05, .06); c = v.mean(0); a, b, d = (v[f[:, i]] - c for i in range(3)); w = np.einsum("ij,ij->i", a, np.cross(b, d)) / 6; return w.sum(), c + ((a + b + d) * w[:, None]).sum(0) / 4 / w.sum(), np.r_[v.min(0), v.max(0)]
    src = {n: size(import_brep(str(W / f"{n}.brep")).solids()[0]) for n in {n for _, n in todo}}; file = {}
    if any("STEP" in k for k, _ in todo): file["FreeCAD to STEP"] = {s.label: size(s.solids()[0]) for s, _ in leaves(import_step(str(P["STEP"])), []) if s.label in src}
    file["FreeCAD to Blender"] = {r["name"]: (r["volume"], np.array(r["cg"]), np.array(r["box"])) for r in build.read(W / "bl.json")["parts"] if r["name"] in src}; out = []
    for k, r in rows:
        if r[4] or r[0] not in CURVED: out.append((k, r)); continue
        a, b = src[r[1]], file[k][r[1]]; v = [abs(b[0] / a[0] - 1), float(np.abs(a[2] - b[2]).max()), float(np.linalg.norm(a[1] - b[1]))][CURVED.index(r[0])]; out.append((k, (r[0] + ", measured again by a fine mesh", r[1], v, r[3], bool(v <= r[3]))))
    return out


def main():
    a = argparse.ArgumentParser(); a.add_argument("--release", action="store_true"); a.add_argument("--badges", action="store_true"); a = a.parse_args()
    if a.release and a.badges: raise SystemExit("REFUSED: a file with the maker's name is not released")
    t0 = time.time(); p = spec.load(); m = model(a.badges); W = spec.ROOT / "_scratch/cad" / m.name; busy = build.alone(W); out = W / "out"; job = spec.write_job(m, p, W); P = build.paths(m.name, out); print(f"{len(job['parts'])} parts drawn, {time.time() - t0:.0f} s", flush=True)
    build.freecad(W, P, "normal"); print(f"FreeCAD done, {time.time() - t0:.0f} s", flush=True)
    with ThreadPoolExecutor(1) as ex: [f.result() for f in (ex.submit(build.blender, W, P["BL"]), ex.submit(build.step, W, P, job))]
    build.private(P); fc = build.read(W / "fc.json"); R = out / "parity" / m.name; R.mkdir(parents=True, exist_ok=True); legs = {"STEP": (build.read(W / "step.json"), "cad"), "Blender": (build.read(W / "bl.json"), "mesh")}
    rows = [(f"FreeCAD to {n}", r) for n, (leg, kind) in legs.items() for r in check.compare(job, fc, leg, kind)] + [("FreeCAD", r) for r in check.clash_rows(job, fc)]; rows = again(rows, job, W, P); check.write_csv(R / "parity.csv", rows); bad = [x for x in rows if not x[1][4]]; b = fc["boxes"]["road place"]; M = check.masses(job, fc)
    kg = {k: sum(M[n] for n, q, _ in spec.names(job) if (q["assembly"] == "HIT") == k) for k in (False, True)}; lines = [NOTICE, f"model {job['model']}, job {job['id']}, {len(job['parts'])} part numbers, {len(spec.names(job))} placed parts; {fc['tool']}; {legs['Blender'][0]['tool']}"]
    for n in legs: r = [x for k, x in rows if k == f"FreeCAD to {n}"]; lines.append(f"FreeCAD to {n:8} {'PASS' if all(x[4] for x in r) else 'FAIL'}   {sum(x[4] for x in r)} of {len(r)} checks")
    lines += [f"clash check {check.clash_count(job, fc)}", f"size over all: {b[3] - b[0]:.0f} long, {b[4] - b[1]:.0f} wide, {b[5] - b[2]:.0f} high, mm; published 5514, 2245, 1923 to 1986", f"truck {kg[False]:.0f} kg (published empty weight, shares ASSUMED), mount {kg[True]:.0f} kg (CALCULATED from the drawn steel)"]
    lines += [f"FAIL {k}: {r[0]}, {r[1]}: {r[2]:.4g}, limit {r[3]:g}" for k, r in bad]; lines.append("RESULT: " + ("FAIL" if bad else "PASS") + ", without Onshape"); (R / "summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n"); print("\n".join(lines[1:80])); print(f"{time.time() - t0:.0f} s")
    if a.release and not bad: subprocess.run([sys.executable, str(Path(__file__).with_name("look.py")), "dress"], check=True); subprocess.run([sys.executable, str(Path(__file__).with_name("look.py")), "release"], check=True)
    sys.exit(bool(bad))


if __name__ == "__main__": main()
