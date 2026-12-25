# SPDX-License-Identifier: GPL-3.0-or-later
"""The table at the front end of the rooms (reports/gate-2/table-place.md on gate2/plan-2-check, 3706b05): two people, second floor plan. Seat B moved to x 1.70 m; the wall heater is gone. HAND SUM, as new_plan.py.
  python3 sim/fire/table_place.py        writes table_place.txt here. Run it alone, as new_plan.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import new_plan as N  # noqa: E402

A, B, COOK, DOOR, GAP = (1.45, 1.08), (1.70, 1.50), (3.926, 1.20), (1.49, 2.05), [(2.05, 1.40), (2.35, 1.20), (3.9, 1.1)]      # GAP: 256 mm free, counted as if one got through
N.WAYS.update({("A", "front"): [A, (1.49, 1.45), DOOR], ("B", "front"): [B, (1.60, 1.70), DOOR], ("A", "rear"): [A, (1.55, 1.45), *GAP, *N.REAR], ("B", "rear"): [B, *GAP, *N.REAR], ("cook2", "rear"): [COOK, *N.REAR]})
FIRES = {"hob": N.HOB, "power bay, front end": (2.30, 1.70, 1.34), "power bay behind a closed front, x 2.45": (2.45, 1.70, 1.34), "the same, x 2.60": (2.60, 1.70, 1.34), "power bay, middle": (2.775, 1.70, 1.34), "power bay, rear end": (3.20, 1.70, 1.34), "garden, x 2.20, low": (2.20, .70, .50), "garden lamps, x 2.60": (2.60, .60, 1.90), "refrigerator, front": (3.62, 1.65, .50), "breaker panel": (2.13, 1.98, 1.40)}
WHO = {"both at the table, front door": (("A", "front"), ("B", "front")), "both glass door": (("A", "rear"), ("B", "rear")), "B front door, cook glass door": (("B", "front"), ("cook2", "rear"))}


def report():
    d = N.K.draw(); o = ["Table at the front end. HAND SUM, CALCULATED from ASSUMED inputs; every fire as big as a pan of oil, ASSUMED. Shares of our guesses, NOT chances of survival, awake, bent low. Written by sim/fire/table_place.py.", "  fire at | " + " | ".join(WHO)]
    for k, f in FIRES.items(): o.append(f"  {k} | " + " | ".join(f"{N.leave(d, f, w)['safe'].mean():.0%}" for w in WHO.values()))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "table_place.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
