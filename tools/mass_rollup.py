# SPDX-License-Identifier: GPL-3.0-or-later
"""Add up the mass budget and compare it with the weight limit and with what a frame has been checked for. CAD masses join when parts exist."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "params"))
from check_params import load  # noqa: E402

p = load(); s = lambda k: sum(x["value"] for x in p[k].values())
dry, ready, cap = s("mass_budget"), s("mass_budget") + s("load_budget"), p["limits"]["loaded_mass"]["value"]
m = (cap - ready) / cap; need = p["limits"]["mass_margin_pdr"]["value"]
print(f"mass roll-up (ASSUMED budget): dry {dry} kg, ready to tow {ready} kg ({ready * 2.20462:.0f} lb), margin {cap - ready} kg ({m:.1%})")
# The cap is a hard limit at every stage. The 10% margin is owed at the preliminary design gate, so before that it is reported, not enforced.
early = p["meta"]["stage"] == "Concept"
print("limit:", "pass" if m >= 0 else "FAIL", "| 10% margin to the limit:", "met" if m >= need else f"NOT MET, {(need - m) * cap:.0f} kg short" + (" (owed at the preliminary design gate)" if early else ""))
frame = p["chassis"]["design_mass"]["value"]; ok = ready <= (1 - need) * frame   # the margin counts only against a frame checked for the weight
print(f"frame checked in detail for {frame} kg, less 10%: enough" if ok else f"frame NOT CHECKED FOR THIS HOUSE: {ready} kg, the detailed check was for {frame} kg less 10%")
sys.exit(1 if m < 0 or ((m < need or not ok) and not early) else 0 if ok else 3)      # 3: nothing wrong with the sum, but the frame is not checked for this weight; rebuild.py never calls that a pass
