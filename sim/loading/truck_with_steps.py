# SPDX-License-Identifier: GPL-3.0-or-later
"""Picture and weights of the truck bed with the front steps in it, for the owners' packing page: plan.yaml with the changes of front_steps.py (DEC-084). Provisional until the shared numbers have counted the truck's rear axle again.
  python sim/loading/truck_with_steps.py
Writes truck-with-steps.svg."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import front_steps as F  # noqa: E402
L = F.L; OUT = L.HERE / "truck-with-steps.svg"


def items():
    """The load as plan.yaml writes it, with what front_steps.py takes out, puts in and moves."""
    old = {k: v for k, v in L.P["truck_items"].items() if k not in F.GONE}
    b = F.boxes()["four pads, flat on the blankets"]
    old[F.PADS] = old[F.PADS] | {"at": [a for a, _ in b], "size": [z - a for a, z in b]}
    old = {{"closed box D, on box C": "closed box D, on the rest of the strap gear", F.PADS: "four pads, flat on the bag of blankets"}.get(k, k): v for k, v in old.items()}
    return {k: {"kg": kg, "at": at, "size": size} for k, (at, size, kg) in F.NEW.items()} | old


def total(): return sum(v["kg"] for v in items().values())


def draw():
    keep = L.P["truck_items"]; L.P["truck_items"] = items()
    try: return L.draw_truck().replace("Nothing higher than 41 cm (16 in). DRAFT, never tried", "Provisional load with the front steps (DEC-084). DRAFT, trial still to come")
    finally: L.P["truck_items"] = keep


if __name__ == "__main__": OUT.write_text(draw(), encoding="utf-8", newline="\n"); print(f"truck load {total():.0f} kg = {total() * L.LB:.0f} lb, was {sum(v['kg'] for v in L.P['truck_items'].values()):.0f} kg without the steps")
