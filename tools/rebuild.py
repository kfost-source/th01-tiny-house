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
    STEPS += [("build plan", ["manufacturing/plan.py", "--check"]), ("inspection plan", ["manufacturing/inspection.py", "--check"]), ("savings page", ["manufacturing/savings.py", "--check"]), ("service and set-up", ["sim/service/service.py", "--check"]), ("build plan tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_build_plan.py"]), ("sleeves", ["climate/sleeves/sleeves.py", "--check"]), ("sleeve tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_sleeves.py"]), ("fast set-up", ["sim/service/fast.py", "--check"]), ("service access", ["sim/service/access.py", "--check"]), ("quicker anchors", ["sim/service/anchors.py", "--check"])]
