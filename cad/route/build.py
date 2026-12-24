# SPDX-License-Identifier: GPL-3.0-or-later
"""One command from params/th01.yaml to FreeCAD, STEP, Blender and (with keys) Onshape, then the match, mass and clash checks.

Load the toolset, then:  python cad/route/build.py test_rig [--detail light|normal|full] [--onshape] [--out FOLDER] [--set hole_shift=1]
Writes cad/freecad, cad/step, cad/blender and cad/parity/<model>. Ends with an error if anything does not match.
"""
import argparse, importlib, json, os, subprocess, sys, time
from pathlib import Path
import spec, check
ROOT = spec.ROOT


def tool(cmd, env, want, err, log):
    """Run a CAD program. Both can end with code 0 after a crash, so only the file it had to write counts."""
    for f in (want, err): f.unlink(missing_ok=True)
    r = subprocess.run(cmd, env={**os.environ, **env}, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=1800); log.write_text(r.stdout + r.stderr, encoding="utf-8")
    if err.exists() or not want.exists(): raise SystemExit(f"FAILED {Path(cmd[0]).name}\n" + (err.read_text() if err.exists() else (r.stdout + r.stderr)[-2000:]))


def private(P):
    """No private folder may be inside a file that gets published. The .blend file is packed, so blender_job.py cleans and checks that one itself."""
    import re, zipfile
    z = zipfile.ZipFile(P["FC"]); d = P["STEP"].read_bytes() + b"".join(z.read(n) for n in z.namelist())
    if re.search(rb"(?i)[a-z]:[\\/]+users[\\/]", d): raise SystemExit("REFUSED: a private folder is written inside the FreeCAD or STEP file")


def paths(job_name, out): return dict(FC=out / f"freecad/{job_name}.FCStd", STEP=out / f"step/{job_name}.step", BL=out / f"blender/{job_name}.blend")


def freecad(W, P, detail):
    W = W.resolve(); cfg = W / "user.cfg"        # own settings file, so the owner's FreeCAD settings are neither used nor changed
    cfg.write_text('<?xml version="1.0" encoding="UTF-8" standalone="no" ?>\n<FCParameters><FCParamGroup Name="Root"><FCParamGroup Name="BaseApp"><FCParamGroup Name="Preferences"><FCParamGroup Name="Mod"><FCParamGroup Name="Part"><FCParamGroup Name="STEP"><FCText Name="Scheme">AP242DIS</FCText></FCParamGroup></FCParamGroup></FCParamGroup></FCParamGroup></FCParamGroup></FCParamGroup></FCParameters>\n')
    tool([os.environ["TOOL_FREECADCMD"], "-u", str(cfg), str(spec.HERE / "freecad_job.py")], dict(TH01_JOB=str(W), TH01_FCSTD=str(P["FC"]), TH01_STEP=str(P["STEP"]), TH01_DETAIL=detail), W / "fc.json", W / "fc.err", W / "freecad.log")


def blender(W, blend, fault="", out=None):
    out = out or W / "bl.json"
    tool([os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", str(spec.HERE / "blender_job.py")], dict(TH01_JOB=str(W), TH01_BLEND=str(blend), TH01_BL_OUT=str(out), TH01_FAULT=fault), out, out.with_suffix(".err"), out.with_suffix(".log"))


def step(W, P, job): subprocess.run([sys.executable, str(spec.HERE / "step_job.py"), str(P["STEP"]), str(W / "step.json")], check=True)


read = lambda f: json.loads(f.read_text(encoding="utf-8"))


def make(name, out, W, detail="normal", **options):
    p = spec.load(); job = spec.write_job(importlib.import_module(f"models.{name}").model(p, **options), p, W); P = paths(job["model"], out); freecad(W, P, detail); return p, job, P


def main():
    a = argparse.ArgumentParser(); a.add_argument("model"); a.add_argument("--detail", default="normal", choices=("light", "normal", "full")); a.add_argument("--onshape", action="store_true"); a.add_argument("--out", type=Path, default=ROOT / "cad"); a.add_argument("--set", nargs="*", default=[]); a.add_argument("--accept-list", action="store_true", help="make the present parts the released list"); a = a.parse_args()
    if a.set and a.out.resolve() == (ROOT / "cad").resolve(): raise SystemExit("REFUSED: --set is for trials; give --out a scratch folder")
    from concurrent.futures import ThreadPoolExecutor
    t0 = time.time(); a.out = a.out.resolve(); W = ROOT / "_scratch/cad" / a.model; R = a.out / "parity" / a.model.replace("_", "-"); R.mkdir(parents=True, exist_ok=True)
    for f in ("parity.csv", "mass.json", "overlay.png"): (R / f).unlink(missing_ok=True)
    (R / "summary.txt").write_text("RESULT: NOT FINISHED. The last build stopped before the checks.\n", encoding="utf-8", newline="\n")      # so an old PASS never stands beside new files
    p, job, P = make(a.model, a.out, W, a.detail, **{k: float(v) for k, v in (s.split("=") for s in a.set)}); t1 = time.time()
    with ThreadPoolExecutor(2) as ex: [f.result() for f in (ex.submit(blender, W, P["BL"]), ex.submit(step, W, P, job))]
    private(P); fc = read(W / "fc.json"); legs = {"STEP": (read(W / "step.json"), "cad"), "Blender": (read(W / "bl.json"), "mesh")}
    if a.onshape:
        import onshape; legs["Onshape"] = (onshape.run(job, P["STEP"], a.out / "onshape"), "cad")
    rows = [(f"FreeCAD to {n}", r) for n, (leg, kind) in legs.items() for r in check.compare(job, fc, leg, kind)] + [("FreeCAD", r) for r in check.clash_rows(job, fc) + check.road_rows(job, fc, p)]; m = check.rollup(job, fc, p)
    L = a.out / "parts" / f"{job['model']}.csv"; spec.save_list(job, L) if a.accept_list else None; rows += [("parts list", ("differs from the released list", d, 1, 0, False)) for d in spec.list_differences(job, L)]; check.write_csv(R / "parity.csv", rows); (R / "mass.json").write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8", newline="\n")
    import overlay; overlay.draw(W, R / "overlay.png", {n: leg for n, (leg, kind) in legs.items() if kind == "cad"}); bad = [x for x in rows if not x[1][4]]
    lines = [f"model {job['model']}, parameters revision {job['revision']}, job {job['id']}, {len(job['parts'])} part numbers, {len(spec.names(job))} placed parts, mesh detail {a.detail}" + (f", TRIAL with {' '.join(a.set)}" if a.set else ""), f"{fc['tool']}; STEP {legs['STEP'][0]['schema']}; {legs['Blender'][0]['tool']}"]
    for n in legs:
        r = [x for k, x in rows if k == f"FreeCAD to {n}"]; lines.append(f"FreeCAD to {n:8} {'PASS' if all(x[4] for x in r) else 'FAIL'}   {sum(x[4] for x in r)} of {len(r)} checks")
        for c in ("volume, share", "box, mm", "interface point, mm", "center of gravity, mm"): v = max((x for x in r if x[0] == c), key=lambda x: x[2], default=None); lines.append(f"    worst {c}: {v[2]:.3g} (limit {v[3]:g})" if v else f"    {c}: nothing to compare")
    if "Onshape" not in legs: lines.append("FreeCAD to Onshape  NOT RUN")
    cl = check.clash_rows(job, fc); lines += [f"clash check {'PASS' if all(x[4] for x in cl) else 'FAIL'}   {fc['pairs']} close pairs in {len(job['states'])} states and {len(fc['boxes']) - len(job['states'])} steps of movement, {sum(x[0] == 'clash, mm3' for x in cl)} unplanned", f"mass drawn {m['drawn']:.3f} kg, center {', '.join(f'{x:.1f}' for x in m['center'])} mm (drawn parts only, {job['states'][0]} state)" + (f"; house with undrawn budget lines and load {m['house']:.0f} of {m['cap']:.0f} kg, {'PASS' if m['ok'] else 'FAIL'}, margin {1 - m['house'] / m['cap']:.1%} of {p['limits']['mass_margin_pdr']['value']:.0%} wanted" if job["whole_house"] else "")]
    lines += [f"FAIL {k}: {r[0]}, {r[1]}: {r[2]:.4g}, limit {r[3]:g}" for k, r in bad]; ok = not bad and m["ok"]; lines.append("RESULT: " + ("PASS" if ok else "FAIL") + ("" if "Onshape" in legs else ", without Onshape"))
    (R / "summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n"); print("\n".join(lines)); print(f"time: FreeCAD {t1 - t0:.0f} s, all {time.time() - t0:.0f} s"); sys.exit(not ok)


if __name__ == "__main__": main()
