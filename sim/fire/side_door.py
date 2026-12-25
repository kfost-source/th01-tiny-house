# SPDX-License-Identifier: GPL-3.0-or-later
"""Second floor plan without the rear glass door (the batteries hang on that wall): which side way out can replace it? Two people, hob and power bay fires. HAND SUM, as new_plan.py.
  python3 sim/fire/side_door.py        writes side_door.txt here. Run it alone, as new_plan.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import new_plan as N  # noqa: E402

COOK, OTHER, REAR_HOB = (3.926, 1.20), (3.20, 1.05), (4.45, 1.40, .9)      # table folded away; hob moved to the rear wall
N.WAYS.update({("cook", "none"): [COOK, *N.FRONT], ("other", "none"): [OTHER, *N.FRONT], ("cook", "sun"): [COOK, (3.2, 1.0), (3.2, .1)], ("other", "sun"): [OTHER, (3.2, .1)],
               ("cook", "none, kitchen at the rear"): [(3.95, 1.3), *N.FRONT], ("cook", "far"): [(3.95, 1.3), (3.75, 2.05)], ("other", "far"): [OTHER, (3.6, 1.5), (3.75, 2.05)]})
SETS = {"no side way out, both front door": (N.HOB, "none", "none"), "sun side, x 2.83 to 3.59 m, kitchen as drawn": (N.HOB, "sun", "sun"), "kitchen at the rear wall, both front door": (REAR_HOB, "none, kitchen at the rear", "none"), "far side, x 3.4 to 4.1 m, kitchen at the rear wall": (REAR_HOB, "far", "far")}


def report():
    d = N.K.draw(); o = ["Side way out instead of the rear glass door. HAND SUM, CALCULATED from ASSUMED inputs. Shares of our guesses, NOT chances of survival, awake, bent low. The door's own hatch and the step over the wheel box count as the rear door's. Written by sim/fire/side_door.py.", "  way out | hob fire | power bay fire at x " + " | ".join(f"{x:.2f} m" for x in N.BAY_X)]
    for n, (hob, c, t) in SETS.items():
        who = (("other", t), ("cook", c)); o.append(f"  {n} | " + " | ".join(f"{N.leave(d, f, who)['safe'].mean():.0%}" for f in [hob, *((x, 1.70, 1.34) for x in N.BAY_X)]))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "side_door.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
