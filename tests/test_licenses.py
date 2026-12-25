# SPDX-License-Identifier: GPL-3.0-or-later
"""License lines match LICENSES/README.md, and the list for all other files names every kind once (DEC-051)."""
import sys, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "tools"))
import license_check as L  # noqa: E402


def test_programs_carry_the_right_line():
    assert not L.wrong(), "run: python tools/license_check.py --fix"


def test_drawing_programs_are_free_either_way():
    assert L.wanted("cad/route/spec.py") == L.EITHER and L.wanted("sim/air-and-gas/air_gas.py") == L.SOFT


def test_helpers_of_drawing_programs_are_found():
    assert {"params/check_params.py", "sim/towing/loads.py", "chassis/frame_loads.py", "sim/shell-joints/joints.py"} <= L.drawing()
    assert "chassis/rail_shell.py" not in L.drawing()


def test_correcting_a_line():
    for old in ("# SPDX-License-Identifier:  X-1\nimport os\n", "#!/usr/bin/env python3\nimport os\n", "import os\n"):
        new = L.fixed(old, L.SOFT); assert L.line_of(new)[1] == L.SOFT and new.endswith("import os\n") and new.startswith("#!") == old.startswith("#!")


def test_list_for_other_files_uses_our_three_licenses_only():
    d = tomllib.loads((ROOT / "REUSE.toml").read_text(encoding="utf-8"))
    ours = {"CERN-OHL-S-2.0", "GPL-3.0-or-later", "CC-BY-SA-4.0"}
    for a in d["annotations"]:
        used = set(a["SPDX-License-Identifier"].split(" OR "))
        assert used <= ours or a["precedence"] == "override", a   # override: material of others
        for lic in used & ours: assert (ROOT / "LICENSES" / f"{lic}.txt").exists()
