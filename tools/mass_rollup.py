# SPDX-License-Identifier: GPL-3.0-or-later
"""Add up the mass budget and compare it with the 10,000 lb cap. CAD masses join when parts exist."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "params"))
from check_params import load  # noqa: E402

p = load(); s = lambda k: sum(x["value"] for x in p[k].values())
dry, ready, cap = s("mass_budget"), s("mass_budget") + s("load_budget"), p["limits"]["loaded_mass"]["value"]
m = (cap - ready) / cap; need = p["limits"]["mass_margin_pdr"]["value"]
print(f"mass roll-up (ASSUMED budget): dry {dry} kg, ready to tow {ready} kg ({ready * 2.20462:.0f} lb), margin {cap - ready} kg ({m:.1%})")
print("mass gate:", "pass" if m >= need else "FAIL", f"(needs {need:.0%})")
sys.exit(m < need)
