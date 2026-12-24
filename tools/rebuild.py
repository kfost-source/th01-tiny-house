# SPDX-License-Identifier: GPL-3.0-or-later
"""One command that rebuilds and checks everything that exists so far. Add --quick to skip the weather budgets."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
STEPS = [("parameters", ["params/check_params.py"]), ("tests", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_params.py"]),
         ("mass roll-up", ["tools/mass_rollup.py"])]
if "--quick" not in sys.argv:
    STEPS += [("budgets", ["reports/gate-0/budget_check.py"]),
              ("requirements", ["-m", "strictdoc.cli.main", "export", "requirements", "--output-dir", "_scratch/requirements"])]
bad = 0
for name, args in STEPS:
    r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    ok = r.returncode == 0; bad += not ok
    print(f"{name:14} {'pass' if ok else 'FAIL'}   {(r.stdout.strip().splitlines() or [''])[-1][:110]}")
    if not ok: print(r.stdout[-1500:], r.stderr[-1500:])
sys.exit(bool(bad))
