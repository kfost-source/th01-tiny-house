# SPDX-License-Identifier: GPL-3.0-or-later
"""The weight study must start from the figures in params/ and layout/, its parts counts must add up (weigh.py stops otherwise),
and the stored results must be those of the present inputs."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def test_stored_results_are_current():
    r = subprocess.run([sys.executable, "sim/weight/weigh.py", "--no-sway"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr[-800:]
    new = r.stdout.splitlines(); old = (ROOT / "sim/weight/results.txt").read_text(encoding="utf-8").splitlines()
    assert len(new) > 20 and old[:len(new)] == new
    assert any(l.startswith("old chassis | nothing changed") and " 4432 kg" in l for l in new)
