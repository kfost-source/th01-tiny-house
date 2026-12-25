# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""One command from params/th01.yaml to FreeCAD, STEP, Blender and (with keys) Onshape, then the match, mass and clash checks.

Load the toolset, then:  python cad/route/build.py test_rig | house --plan FILE [--detail light|normal|full] [--onshape] [--release] [--out FOLDER] [--set hole_shift=1]
Builds and checks in _scratch/cad/<model>/out and leaves the released files in cad/ alone, so it runs in any checkout. Ends with an error if anything does not match.
--release then takes the Git LFS locks and copies the files to cad/freecad, cad/step, cad/blender and cad/parity/<model>, only after every check has passed.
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


def git(*a):
    try: r = subprocess.run(["git", *a], cwd=ROOT, env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)
    except subprocess.TimeoutExpired: raise RuntimeError(f"git {' '.join(a)} did not answer within 90 s") from None
    if r.returncode: raise RuntimeError(f"git {' '.join(a)} failed with code {r.returncode}. {(r.stderr + r.stdout).strip()}")
    return r.stdout


INPUTS = ("cad", "params", "interior", "layout", "electronics/power")      # what a released model may be built from


def release(job_name, src, call=git, dst=None):
    """Replace the files in cad/ by the checked ones: all of them or none. FreeCAD and Blender files cannot be merged, so Git LFS keeps them read-only until this clone holds their lock."""
    import shutil, tempfile
    dst = dst or ROOT / "cad"; new, old = paths(job_name, src), paths(job_name, dst); rel = {k: old[k].relative_to(dst.parent).as_posix() for k in ("FC", "BL")}; taken, done = [], []
    todo = [(new[k], old[k]) for k in new] + [(f, dst / f.relative_to(src)) for f in sorted((src / f"parity/{job_name}").iterdir())]
    if (src / f"parts/{job_name}.csv").exists(): todo.append((src / f"parts/{job_name}.csv", dst / f"parts/{job_name}.csv"))
    def lock(r): call("lfs", "lock", r); taken.append(r)
    tmp = Path(tempfile.mkdtemp(prefix="release-", dir=src.parent))            # same disk, so a swap is one step
    try:
        call("fetch", "-q", "origin", "main")
        if late := call("diff", "--name-only", "HEAD...origin/main", "--", *INPUTS).split(): raise RuntimeError(f"main has newer {', '.join(late[:4])}{' and more' if len(late) > 4 else ''}. Merge main and build again")
        held = json.loads(call("lfs", "locks", "--verify", "--json")); who = {o: {x["path"] for x in held.get(o) or []} for o in ("ours", "theirs")}; here = {x["path"] for x in json.loads(call("lfs", "locks", "--local", "--json") or "[]") or []}
        if x := [r for r in rel.values() if r in who["theirs"]]: raise RuntimeError(f"locked by someone else: {', '.join(x)}")
        if x := [r for k, r in rel.items() if r in who["ours"] and (r not in here or not old[k].exists())]: raise RuntimeError(f"locked by another checkout of the same account: {', '.join(x)}. Release there, or unlock there first")
        fresh = [k for k in rel if not old[k].exists()]
        for k, r in rel.items():
            if k not in fresh and r not in who["ours"]: lock(r)
        if x := [rel[k] for k in rel if k not in fresh and not os.access(old[k], os.W_OK)]: raise RuntimeError(f"still read-only: {', '.join(x)}. The lock belongs to another checkout")      # never cleared here
        for i, (a, b) in enumerate(todo): shutil.copyfile(a, tmp / f"{i}.new"); b.parent.mkdir(parents=True, exist_ok=True)
        for i, (a, b) in enumerate(todo):
            had = b.exists()
            if had: os.replace(b, tmp / f"{i}.old")
            done.append((i, b, had)); os.replace(tmp / f"{i}.new", b)
        for k in fresh: lock(rel[k])                                           # Git LFS can only lock a file that is there
    except (RuntimeError, OSError) as e:
        stuck = []
        for i, b, had in reversed(done):
            try: os.replace(tmp / f"{i}.old", b) if had else b.unlink(missing_ok=True)
            except OSError: stuck.append(f"{b} (its old version is {tmp / f'{i}.old'})" if had else str(b))
        if not stuck: shutil.rmtree(tmp, ignore_errors=True)
        raise SystemExit(f"NOT RELEASED: {e}\n" + (f"NOT PUT BACK, do this by hand: {'; '.join(stuck)}" if stuck else "The files in cad/ are as they were.") + (f"\nLocks taken on the way and still held: {', '.join(taken)}" if taken else "")) from None
    shutil.rmtree(tmp, ignore_errors=True); return list(rel.values())


def alone(W):
    """Only one build per model at a time, because they share a work folder. The system drops this mark when the program ends, also after a crash."""
    W.mkdir(parents=True, exist_ok=True); h = open(W / "busy", "a+b"); h.seek(0)
    try:
        if os.name == "nt": import msvcrt; msvcrt.locking(h.fileno(), msvcrt.LK_NBLCK, 1)
        else: import fcntl; fcntl.flock(h, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: h.close(); raise SystemExit(f"REFUSED: another build of {W.name} is running") from None
    return h


def main():
    a = argparse.ArgumentParser(); a.add_argument("model"); a.add_argument("--detail", default="normal", choices=("light", "normal", "full")); a.add_argument("--onshape", action="store_true"); a.add_argument("--release", action="store_true", help="after a pass, lock and replace the files in cad/"); a.add_argument("--out", type=Path); a.add_argument("--plan", help="for the house model: a file in cad/route/plans"); a.add_argument("--set", nargs="*", default=[]); a.add_argument("--accept-list", action="store_true", help="with --release: make the present parts the released list"); a = a.parse_args()
    opts, trial, name = {}, False, a.model
    if a.model == "house" or a.plan:
        import plan as PL
        if a.model != "house" or not a.plan: raise SystemExit("REFUSED: house needs --plan, other models take none")
        pl = PL.load(a.plan); opts, name = dict(plan=pl), str(pl.get("name")); trial = not PL.may_leave(pl)
        if trial and (a.release or a.onshape): raise SystemExit("REFUSED: this plan is not final. A house is only released or uploaded when its plan says final, with date and decision number")
    if a.set and (a.release or a.accept_list or not a.out): raise SystemExit("REFUSED: --set is for trials; give --out a scratch folder, without --release or --accept-list")
    if a.out and (a.release or (ROOT / "cad").resolve() in (a.out.resolve(), *a.out.resolve().parents)): raise SystemExit("REFUSED: files in cad/ are only replaced by --release, without --out")
    if a.accept_list and not a.release: raise SystemExit("REFUSED: --accept-list changes a released file; use it together with --release")
    if a.release and a.detail != "normal": raise SystemExit("REFUSED: released models use the normal mesh detail")
    from concurrent.futures import ThreadPoolExecutor
    t0 = time.time(); W = ROOT / "_scratch/cad" / name; busy = alone(W); a.out = (a.out or W / "out").resolve(); R = a.out / "parity" / name.replace("_", "-"); R.mkdir(parents=True, exist_ok=True)
    for f in ("parity.csv", "mass.json", "overlay.png"): (R / f).unlink(missing_ok=True)
    (R / "summary.txt").write_text("RESULT: NOT FINISHED. The last build stopped before the checks.\n", encoding="utf-8", newline="\n")      # so an old PASS never stands beside new files
    p, job, P = make(a.model, a.out, W, a.detail, **{k: float(v) for k, v in (s.split("=") for s in a.set)}, **opts); t1 = time.time()
    with ThreadPoolExecutor(1) as ex: [f.result() for f in (ex.submit(blender, W, P["BL"]), ex.submit(step, W, P, job))]
    private(P); fc = read(W / "fc.json"); legs = {"STEP": (read(W / "step.json"), "cad"), "Blender": (read(W / "bl.json"), "mesh")}
    rows = [(f"FreeCAD to {n}", r) for n, (leg, kind) in legs.items() for r in check.compare(job, fc, leg, kind)] + [("FreeCAD", r) for r in check.clash_rows(job, fc) + check.road_rows(job, fc, p)]; m = check.rollup(job, fc, p)
    
    L = ROOT / "cad/parts" / f"{job['model']}.csv"; N = a.out / "parts" / L.name; N.unlink(missing_ok=True); spec.save_list(job, N) if a.accept_list else None; rows += [("parts list", ("differs from the released list", d, 1, 0, False)) for d in ([] if trial else spec.list_differences(job, N if a.accept_list else L))]
    if a.onshape and m["ok"] and all(r[4] for _, r in rows):                    # it is public the moment it is up, so everything else has to pass first
        import onshape; legs["Onshape"] = (onshape.run(job, P["STEP"], a.out / "onshape"), "cad"); rows += [("FreeCAD to Onshape", r) for r in check.compare(job, fc, *legs["Onshape"])]
    check.write_csv(R / "parity.csv", rows); (R / "mass.json").write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8", newline="\n")
    import overlay; overlay.draw(W, R / "overlay.png", {n: leg for n, (leg, kind) in legs.items() if kind == "cad"}); bad = [x for x in rows if not x[1][4]]
    lines = [f"model {job['model']}, parameters revision {job['revision']}, job {job['id']}, {len(job['parts'])} part numbers, {len(spec.names(job))} placed parts, mesh detail {a.detail}" + (f", TRIAL with {' '.join(a.set)}" if a.set else ""), f"{fc['tool']}; STEP {legs['STEP'][0]['schema']}; {legs['Blender'][0]['tool']}"]
    if trial: lines.append("TRIAL PLAN, not final: parts not compared with a released list, cannot be released")
    for n in legs:
        r = [x for k, x in rows if k == f"FreeCAD to {n}"]; lines.append(f"FreeCAD to {n:8} {'PASS' if all(x[4] for x in r) else 'FAIL'}   {sum(x[4] for x in r)} of {len(r)} checks")
        for c in ("volume, share", "box, mm", "interface point, mm", "center of gravity, mm"): v = max((x for x in r if x[0] == c), key=lambda x: x[2], default=None); lines.append(f"    worst {c}: {v[2]:.3g} (limit {v[3]:g})" if v else f"    {c}: nothing to compare")
    if "Onshape" not in legs: lines.append("FreeCAD to Onshape  NOT RUN")
    cl = check.clash_rows(job, fc); lines += [f"clash check {'PASS' if all(x[4] for x in cl) else 'FAIL'}   {fc['pairs']} close pairs in {len(job['states'])} states and {len(fc['boxes']) - len(job['states'])} steps of movement, {sum(x[0] == 'clash, mm3' for x in cl)} unplanned", "    " + check.clash_count(job, fc), f"mass drawn {m['drawn']:.3f} kg, center {', '.join(f'{x:.1f}' for x in m['center'])} mm (drawn parts only, {job['states'][0]} state)" + (f"; house with undrawn budget lines and load {m['house']:.0f} of {m['cap']:.0f} kg, {'PASS' if m['ok'] else 'FAIL'}, margin {1 - m['house'] / m['cap']:.1%} of {p['limits']['mass_margin_pdr']['value']:.0%} wanted" if job["whole_house"] else "")]
    lines += [f"FAIL {k}: {r[0]}, {r[1]}: {r[2]:.4g}, limit {r[3]:g}" for k, r in bad]; ok = not bad and m["ok"]; lines.append("RESULT: " + ("PASS" if ok else "FAIL") + ("" if "Onshape" in legs else ", without Onshape"))
    (R / "summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n"); print("\n".join(lines)); print(f"time: FreeCAD {t1 - t0:.0f} s, all {time.time() - t0:.0f} s")
    if a.release and ok: print("released to cad/, locks held:", ", ".join(release(job["model"], a.out)))
    elif a.release: print("NOT RELEASED: the checks failed, cad/ is unchanged")
    sys.exit(not ok)


if __name__ == "__main__": main()
