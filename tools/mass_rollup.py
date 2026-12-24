# SPDX-License-Identifier: GPL-3.0-or-later
"""Add up the mass budget and compare it with the weight limit and with what the drawn frame can carry. CAD masses join when parts exist."""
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
frame = p["chassis"]["design_mass"]["value"]; mf = (frame - ready) / frame; ok = mf >= need   # the margin counts only against a frame checked for the weight
print(f"drawn frame, axles and tyres analysed at {frame} kg: margin {mf:.1%},", "10% met" if ok else f"10% NOT MET, {ready - (1 - need) * frame:.0f} kg short, needs a new frame" + (" (owed at the preliminary design gate)" if early else ""))
sys.exit(m < 0 or ((m < need or not ok) and not early))
