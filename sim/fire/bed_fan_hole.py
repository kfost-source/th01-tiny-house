# SPDX-License-Identifier: GPL-3.0-or-later
"""The bed fan's hole in the bed wall: what does it cost when it stays open behind the shut bed door, and what does a leaf that covers it need? HAND SUM on the second floor plan.
  python3 sim/fire/bed_fan_hole.py        writes bed_fan_hole.txt here. Run it alone, as new_plan.py"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import new_plan as N  # noqa: E402

F, D = N.F, N.D; HOLE = (.25, .06); DOORWAY = (.508, D.TOP - D.DECK)      # m, slot in the strip over the doorway, ASSUMED; the doorway of the plan
AREA = HOLE[0] * HOLE[1]; LEAK = .001      # m2; 10 cm2 of cracks for door and hole together, SAF-14


def report():
    o = ["The bed fan's hole. HAND SUM, CALCULATED from ASSUMED inputs. Shares are shares of our guesses, NOT chances of survival. Written by sim/fire/bed_fan_hole.py.", "", "1 FIRE IN THE ROOMS, door shuts at the alarm, with failures; sleepers go out by their windows"]; e = D.draw()
    for n, a in (("door and hole leak 10 cm2 together", LEAK), ("16 cm2, a new sliding door with seals", .0016), ("30 cm2", .003), ("92 cm2, the same door worn", .0092), (f"door 10 cm2, hole of {AREA * 1e4:.0f} cm2 stays open, fan off", LEAK + AREA), ("round duct of 125 mm stays open", LEAK + np.pi * .125 ** 2 / 4)):
        r = D.compare("A", e, leak=a); o.append(f"  {n} | out in time {r['rooms']:.0%} | s until the first limit, middle {r['left_rooms']:.0f}")
    ok = e | dict(sticks=np.ones(e["n"])); o.append("  the same when nothing fails: " + ", ".join(f"{a * 1e4:.0f} cm2 {D.compare('A', ok, leak=a, fails=0, sticks=0)['rooms']:.0%}" for a in (LEAK, .003, LEAK + AREA)))
    b = F.draw(); b = b | dict(push_window=b["push_window"] + 3); full = DOORWAY[0] * DOORWAY[1]; o += ["", "2 FIRE IN THE BED, wool, push windows with flap; the open hole counts as a slot of the doorway's height, but a slot at the ceiling lies wholly in smoke and lets out more"]
    for n, k in (("wool", dict(bedding="legal, wool", push=True)), ("hard start", dict(bedding="hard start", push=True))):
        shut = F.simulate("gooseneck", d=b, shut_at=np.zeros(b["n"]), **k); slot = F.simulate("gooseneck", d=b | dict(drape=AREA / full), door="open", **k); normal = F.simulate("gooseneck", d=b, **k); o.append(f"  {n} | door shuts 10 s after the alarm {normal['safe'].mean():.0%} | shut from the start {shut['safe'].mean():.0%} | shut from the start, hole open {slot['safe'].mean():.0%}")
    o += ["", "3 THE LEAF OVER THE HOLE"]; round_ = lambda a, b_: 2 * (a + b_); pd, ph = round_(*DOORWAY), round_(*HOLE)
    o.append(f"  edges to seal: doorway {pd:.2f} m, hole {ph:.2f} m. 10 cm2 over both is a mean gap of {LEAK / (pd + ph) * 1e3:.2f} mm; the hole's part {LEAK * ph / (pd + ph) * 1e4:.1f} cm2")
    for q in (10, 20, 30): v = q / 1000 / AREA; o.append(f"  {q} L/s through the slot: {v:.1f} m/s, {1.5 * .6 * v * v:.1f} Pa")
    o.append(f"  push on the leaf by the fan at 40 Pa {40 * AREA:.1f} N, by hot smoke 1.29 m deep at 300 C {(1.2 - 1.2 * 293 / 573) * 9.81 * DOORWAY[1] * AREA:.2f} N; a seal that rubs with 5 N a metre (ASSUMED) adds {5 * ph:.1f} N to the slide")
    o.append("  push on the whole shut leaf by a fire in the rooms, fire-options.md: " + ", ".join(f"{p_} Pa {p_ * full:.0f} N" for p_ in (6, 46, 107)) + f"; seals of doorway and slot at 5 N a metre {5 * (pd + ph):.0f} N, 22 allowed at the handle")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "bed_fan_hole.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
