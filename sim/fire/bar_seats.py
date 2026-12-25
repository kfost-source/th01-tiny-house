# SPDX-License-Identifier: GPL-3.0-or-later
"""Two seats side by side at a bar along the dosing machine's cover, both by the glass door (question of the interior thread, 2026-12-25). HAND SUM, as new_plan.py.
  python3 sim/fire/bar_seats.py        writes bar_seats.txt here. Run it alone, as new_plan.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import new_plan as N  # noqa: E402

FAR, NEAR = (3.75, 1.19), (4.40, 1.19)      # middle of each seat; the bar runs from x 3.64 to 4.64 m
N.WAYS.update({("far seat", "rear"): [FAR, *N.REAR], ("near seat", "rear"): [NEAR, *N.REAR], ("far seat", "front"): [FAR, *N.FRONT], ("near seat", "front"): [NEAR, *N.FRONT]})
FIRES = {"power bay, rear end": (3.20, 1.70, 1.34), "power bay, last 0.1 m": (3.30, 1.70, 1.34), "refrigerator, front": (3.62, 1.65, .50), "dosing machine, middle": (4.11, .60, .70), "dosing machine, by the door": (4.50, .60, .70), "hob, if it is on after all": N.HOB}
WHO = {"both glass door": ("rear", "rear"), "both front door": ("front", "front")}
HOW = {"": {}, ", upright": dict(upright=True), ", glass door blocked 5 s": dict(stuck=5.)}


def report():
    d = N.K.draw(); o = ["Two seats at the rear bar. HAND SUM, CALCULATED from ASSUMED inputs; every fire as big as a pan of oil, ASSUMED. Shares of our guesses, NOT chances of survival, awake, bent low. Written by sim/fire/bar_seats.py.", "  fire at | " + " | ".join(w + h for w in WHO for h in HOW)]
    for n, f in FIRES.items(): o.append(f"  {n} | " + " | ".join(f"{N.leave(d, f, (('near seat', a), ('far seat', b)), **k)['safe'].mean():.0%}" for a, b in WHO.values() for k in HOW.values()))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "bar_seats.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
