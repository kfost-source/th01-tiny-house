# SPDX-License-Identifier: GPL-3.0-or-later
"""Picture and weights of the truck bed with the front steps in it, for the owners' packing page: plan.yaml with the changes of front_steps.py (DEC-084). Rear axle counted on 2026-12-28, 4,046 of 4,160 lb (reports/gate-4/loading-plan.md); heights stay provisional until measured on a real truck.
  python sim/loading/truck_with_steps.py
Writes truck-with-steps.svg."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import front_steps as F  # noqa: E402
L = F.L; OUT = L.HERE / "truck-with-steps.svg"


def items():
    """The load as plan.yaml writes it, with what front_steps.py takes out and puts in."""
    old = {k: v for k, v in L.P["truck_items"].items() if k not in F.GONE}
    old = {{"closed box D, on box C": "closed box D, on the rest of the strap gear"}.get(k, k): v for k, v in old.items()}
    return {k: {"kg": kg, "at": at, "size": size} for k, (at, size, kg) in F.NEW.items()} | {k: {"kg": kg, "place": "roof"} for k, kg in F.RACK.items()} | old


def total(): return sum(v["kg"] for v in items().values())


def draw():
    keep = L.P["truck_items"]; L.P["truck_items"] = items()
    try: return L.draw_truck().replace("Nothing higher than 41 cm (16 in). DRAFT, never tried", "Provisional load with the front steps (DEC-084, DEC-092). DRAFT, trial still to come").replace('viewBox="0 0 1420 760"', f'viewBox="0 0 1420 {260 + 22 * len(L.P["truck_items"])}"')      # the list is longer than the bed
    finally: L.P["truck_items"] = keep


if __name__ == "__main__": OUT.write_text(draw(), encoding="utf-8", newline="\n"); print(f"truck load {total():.0f} kg = {total() * L.LB:.0f} lb, was {sum(v['kg'] for v in L.P['truck_items'].values()):.0f} kg without the steps")
