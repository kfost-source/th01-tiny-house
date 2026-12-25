# SPDX-License-Identifier: GPL-3.0-or-later
"""A wheel burns beside the parked house, two people sleep: both leave by the ONE bed window on the side away from the fire. HAND SUM with the people of bed_fire.py.
  python3 sim/fire/wheel_fire.py      writes wheel_fire.txt here"""
import math, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import bed_fire as F  # noqa: E402

H = F.B["houses"]["gooseneck"]; DOWN = (H["sill"] + F.E.I["road_to_floor"]) / F.E.val(F.E.X, "ladder_speed")
FLAP, AWAY, WALK = 5, 40, .7                # s for flap and small push bar; m to be clear of the house (road study), m/s barefoot in the dark. ASSUMED
LEFT = 270                                  # s from the siren until bare cells pass 80 C, road study 62a1ce1
TIRE = {"one tire, 450 kW": 450, "two tires, 900 kW": 900}; REAR = {"sun side": -1.10, "door side": -.85}; TIRE_X = 2.42      # room x of the windows' rear edge and of the front tire's front edge, m


def ground(d, side, helped=False, both=False):
    """Seconds after the siren until the second person stands on the ground. helped: both wait for each other, the helped one goes first at half speed, the helper follows. both: a window each."""
    k = {"sun side": "sun", "door side": "far"}[side]; ways = F.paths(H)
    come = [d["wake"][i] + F.length(ways[i][k]) / d["crawl"] for i in (0, 1)]; first = np.minimum(*come); second = np.maximum(*come)
    ready = first + FLAP + d["open_window"]; down1 = ready + d["climb"][0] + DOWN
    if both: return np.maximum(down1, second + FLAP + d["open_window"] + d["climb"][1] + DOWN)
    if helped: return np.maximum(second, ready) + 2 * (d["climb"][0] + DOWN) + d["climb"][1] + DOWN
    return np.maximum(second, down1) + d["climb"][1] + DOWN      # one at a time on the ladder


def report():
    d = F.draw(2000); o = ["A wheel burns beside the parked house; both people leave by one bed window away from the fire. HAND SUM, CALCULATED from ASSUMED inputs. Nobody has tried it, nothing here is safe. Written by sim/fire/wheel_fire.py.",
        f"Seconds after the siren, 2000 random mixes. Way down {DOWN:.1f} s a person, {AWAY} m away {AWAY / WALK:.0f} s more.\n", "  case | second person on the ground, middle (8 of 10 between) | slowest 1 in 100 | " f"{AWAY} m away, slowest 1 in 100 | to spare of {LEFT}, slowest 1 in 100"]
    for n, slow, a in (("wakes as in the bed fire sums, middle 20 s", 1, {}), ("wakes twice as slowly, nearer to the fire study's middle of 35 s", 2, {}), ("second person needs help", 1, dict(helped=True)), ("needs help, and both wake twice as slowly", 2, dict(helped=True)), ("a window each, as in a bed fire", 1, dict(both=True))):
        e = dict(d); e["wake"] = [slow * w for w in d["wake"]]
        t = np.maximum(ground(e, "sun side", **a), ground(e, "door side", **a)); lo, mid, hi, end = np.percentile(t, [10, 50, 90, 99]); far = end + AWAY / WALK
        o.append(f"  {n} | {mid:.0f} ({lo:.0f} to {hi:.0f}) | {end:.0f} | {far:.0f} | {LEFT - far:.0f}")
    o.append("\nHeat on the ladder on the SAME side as the fire, kW/m2, still air, wall not burning; bare skin hurts from about 2.5")
    for n, q in TIRE.items(): o.append(f"  {n} | " + " | ".join(f"{w}, {TIRE_X - x:.1f} m: {.35 * q / 4 / math.pi / (TIRE_X - x) ** 2:.1f}" for w, x in REAR.items()))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "wheel_fire.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
