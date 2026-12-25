# SPDX-License-Identifier: GPL-3.0-or-later
"""One command that rebuilds and checks everything that exists so far. Add --quick to skip the weather budgets.
--skip-cad-build "reason" leaves out the three steps that need Blender's drawing; they are printed as SKIPPED with the reason, never as a pass."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
STEPS = [("parameters", ["params/check_params.py"]), ("tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_params.py", "tests/test_requirements.py", "tests/test_controls.py"]),
         ("mass roll-up", ["tools/mass_rollup.py"]), ("power", ["electronics/power/size.py", "--quick"]), ("power tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_power.py"])]
if "--quick" not in sys.argv:
    STEPS += [("layout", ["layout/check_layout.py"]), ("space model", ["layout/model.py"]), ("layout tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_layout.py"]), ("frame loads", ["chassis/frame_loads.py"]), ("frame mass", ["chassis/frame_mass.py"]), ("frame 3D", ["chassis/frame3d.py"]), ("chassis model", ["chassis/chassis_model.py"]), ("frame joints", ["chassis/joints.py"]),
              ("chassis tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_chassis.py"]), ("budgets", ["reports/gate-0/budget_check.py"]), ("CAD route rules", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_cad_route.py"]), ("CAD route test parts", ["cad/route/build.py", "test_rig"]), ("CAD equipment", ["cad/route/build.py", "equipment"]), ("CAD joints", ["cad/route/build.py", "joints"]), ("CAD equipment weights", ["cad/route/equipment_weights.py"]), ("CAD equipment rules", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_equipment_cad.py"]),
              ("requirements", ["-m", "strictdoc.cli.main", "export", "requirements", "--output-dir", "_scratch/requirements"])]
    STEPS += [("build plan", ["manufacturing/plan.py", "--check"]), ("inspection plan", ["manufacturing/inspection.py", "--check"]), ("savings page", ["manufacturing/savings.py", "--check"]), ("service and set-up", ["sim/service/service.py", "--check"]), ("build plan tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_build_plan.py"]), ("sleeves", ["climate/sleeves/sleeves.py", "--check"]), ("sleeve tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_sleeves.py"]), ("fast set-up", ["sim/service/fast.py", "--check"]), ("service access", ["sim/service/access.py", "--check"]), ("quicker anchors", ["sim/service/anchors.py", "--check"]), ("sun screens", ["sim/covers/covers.py", "--check"]), ("sun screens, ways out", ["sim/covers/escape.py", "--check"]), ("sun screen tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_covers.py"]), ("plumbing", ["water/plumbing/empties.py"]), ("scalding", ["water/plumbing/scald.py"]), ("tanks in frost", ["water/plumbing/freeze.py"]), ("tank straps", ["water/plumbing/supports.py"]), ("shower loop, later", ["water/plumbing/loop.py"]), ("tank table", ["water/plumbing/tanks.py"]), ("hot water power", ["water/hotwater/heat_use.py"]), ("plumbing tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_plumbing.py"]), ("network plan", ["software/network/firewall.py", "--check"]), ("network tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_network.py", "tests/test_update.py"]), ("home server", ["software/server/make.py", "--check"]), ("home server tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_server.py"]), ("window glass sums", ["sim/windows/plate.py"]), ("windows and doors", ["sim/windows/windows.py", "--check"]), ("windows, what moves past what", ["sim/windows/clash.py", "--check"]), ("bed windows, handle for a jam", ["sim/windows/release.py", "--check"]), ("window tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_windows.py"]), ("peroxide", ["water/plumbing/disinfect.py"]), ("garden window, side wind", ["sim/windows/side_wind.py", "--check"])]
CAD = ("CAD route test parts", "CAD equipment", "CAD joints"); why = sys.argv[sys.argv.index("--skip-cad-build") + 1] if "--skip-cad-build" in sys.argv else ""
left_out = [n for n, _ in STEPS if why and n in CAD]; STEPS = [x for x in STEPS if x[0] not in left_out]
for n in left_out: print(f"{n:14} SKIPPED   {why}")
run = lambda a: subprocess.run([sys.executable, *a], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
bad = 0
with ThreadPoolExecutor(4) as ex:                                       # no step needs another step's output
    for (name, _), r in zip(STEPS, ex.map(lambda x: run(x[1]), STEPS)):
        ok = r.returncode == 0; bad += not ok
        print(f"{name:14} {'pass' if ok else 'FAIL'}   {(r.stdout.strip().splitlines() or [''])[-1][:110]}")
        if not ok: print(r.stdout[-1500:], r.stderr[-1500:])
print(f"{len(STEPS) - bad} passed, {bad} failed, {len(left_out)} skipped" + (". NOT a full rebuild" if left_out else ""))
sys.exit(bool(bad))
