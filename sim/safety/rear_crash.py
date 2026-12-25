# SPDX-License-Identifier: GPL-3.0-or-later
"""How fast may a car run into the back of the standing house before the crash reaches the battery box? HAND SUM: work = force x way, no crash model.
  python3 sim/safety/rear_crash.py      writes rear_crash.txt. Inputs, labels, sources: rear_crash.yaml"""
import math
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent; I = yaml.safe_load((HERE / "rear_crash.yaml").read_text(encoding="utf-8"))


def work(kmh, striker):
    """Work left to deform both, J: two free bodies that move on together."""
    a, b = I["striker_kg"][striker], I["truck_and_house_kg"]; return .5 * a * b / (a + b) * (kmh / 3.6) ** 2 * (1 - I["push_back"] ** 2)


def speed(room, striker, force=None):
    """Closing speed, km/h, at which the house end has used up its room, with an even force over the whole way."""
    a, b = I["striker_kg"][striker], I["truck_and_house_kg"]; e = (force or I["guard_n"]) * room / (1 - I["striker_share"])
    return 3.6 * math.sqrt(2 * e * (a + b) / a / b)


def report():
    o = ["Rear crash and the battery box. HAND SUM, CALCULATED from ASSUMED and SOURCED inputs. Not a crash simulation, not a proof.", "Work to be taken by both vehicles, kJ: " + ", ".join(f"{s} at {v} km/h {work(v, s) / 1000:.0f}" for s in I["striker_kg"] for v in (30, 50, 80))]
    o += ["A guard that just takes its 20 kJ is used up at " + ", ".join(f"{s} {speed(I['guard_j'] / I['guard_n'], s):.0f} km/h" for s in I["striker_kg"]) + ". Beyond that nothing is proven"]
    o += ["63 mm, force rising evenly to 350 kN at 125 mm: " + ", ".join(f"{s} {speed(.063, s, I['guard_n'] * .063 / .125 / 2):.0f} km/h" for s in I["striker_kg"])]
    o += [f"{n}: room used up at " + ", ".join(f"{s} {speed(r, s):.0f} km/h" for s in I["striker_kg"]) + " with an even 350 kN; with half that force " + ", ".join(f"{s} {speed(r, s, I['guard_n'] / 2):.0f}" for s in I["striker_kg"]) for n, r in I["room_m"].items()]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "rear_crash.txt").write_text(report(), encoding="utf-8", newline="\n"); print(report())
