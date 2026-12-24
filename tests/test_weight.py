# SPDX-License-Identifier: GPL-3.0-or-later
"""The weight study must match the figures in params/ and layout/, its parts counts must add up (weigh.py stops otherwise),
and the stored results must be those of the present inputs."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def test_stored_results_are_current():
    r = subprocess.run([sys.executable, "sim/weight/weigh.py", "--no-sway"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr[-800:]
    new = r.stdout.splitlines(); old = (ROOT / "sim/weight/results.txt").read_text(encoding="utf-8").splitlines()
    assert len(new) > 20 and old[:len(new)] == new
    assert new[0].startswith("shared numbers 4328 kg, before this study 4518 kg")


def test_stored_sway_rows_belong_to_the_present_masses():
    import json
    sys.path[:0] = [str(ROOT / "layout"), str(ROOT / "sim/towing")]
    import check_layout as K
    from loads import axle_for, props
    it = K.items(K.CHOSEN); m = sum(i[0] for i in it); ax = axle_for(it, K.v("layout", "tongue_load") / m); t = props(it, ax)
    r = next(v for k, v in json.loads((ROOT / "sim/weight/results.json").read_text(encoding="utf-8"))["sway"].items() if k.startswith("as in the shared numbers") and "planned" in k)
    assert abs(r["axle"] - ax) < 1e-3 and abs(r["kg"] - t["m"]) < .1 and abs(r["height"] - t["z"]) < 1e-3
    line = next(l for l in (ROOT / "sim/towing/results/layout_sway.txt").read_text(encoding="utf-8").splitlines() if l.startswith("B front bath") and "planned" in l); assert f"axle {ax:.2f} m  {m:.0f} kg" in line and f"yaw inertia {t['iz']:.0f}" in line
