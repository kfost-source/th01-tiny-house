# SPDX-License-Identifier: GPL-3.0-or-later
"""Is the assumed wind factor of the garden window high enough? Published pressures on box shapes against what the glass can carry in real air.
python sim/windows/side_wind.py            writes side-wind.md, about 10 s
python sim/windows/side_wind.py --check    says whether side-wind.md is up to date"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import windows as W
OUT = Path(__file__).with_name("side-wind.md"); RULE, STORM, HEAD = W.C["wind"]["speed"], 45.0, 20.0      # m/s: SAF-08 on the road; SAF-17 parked; head wind inside the rule speed
ZONES = {"A": (1.2, 1.4), "B": (.8, 1.1), "C": (.5, .5), "D": (.8, 1.0)}      # EN 1991-1-4 table 7.1, h/d = 1, SOURCED: 10 m2 and more, 1 m2 and less; A to C pull, D push
INSIDE = (.2, .3)      # EN 1991-1-4 7.2.9, from memory: pressure inside pushes out, suction inside pulls in. Windows shut
BODY = dict(wide=2.42, long=4.676, start=1.665, end=3.100)      # lower body and garden window in m from its front step, floor plan 5 (fffbbb7e)
TRUCK = {"a lane apart (a blunt nose at 1.0 m)": .3, "very close (train windows, 0.76 m gap)": .8 * 2 / 3}      # FRA ORD-99-11 p. 20 and 25, SOURCED; of the largest swing of 0.8, two thirds pull as that report assumes; 0.3 was read for people beside the track
AIR = [("sea level, -10 °C", 0, -30, -10), ("sea level, -20 °C", 0, -40, -20), ("sea level, -30 °C", 0, -50, -30), ("sea level, mild", 0, 0, 20), ("2,600 m, 0 °C, sun on the glass", 2600, 20, 0), ("2,600 m, 10 °C, strong sun on the glass", 2600, 40, 10), ("3,300 m, 0 °C, sun on the glass", 3300, 20, 0)]      # height, gas against the day of sealing in K, air in C


def share(speed): return (speed / RULE) ** 2
def zone(z, area): big, small = ZONES[z]; return small - (small - big) * min(1, max(0, math.log10(area)))
def pull(start, end, area):      # wind along the wall; the front strip as wide as the body counts as zone B, the rest as C; zone A ends before the window
    assert start >= BODY["wide"] / 5; near = max(0, min(end, BODY["wide"]) - start) / (end - start); return near * zone("B", area) + (1 - near) * zone("C", area)
def density(h, t): return 101325 * (1 - 2.25577e-5 * h) ** 5.25588 / 287.05 / (273.15 + t)
def limit(h, warm, t, sign, pick=None):
    """Wind factor at which twice the wind of this air brings the garden glass to its limit."""
    q = .5 * density(h, t) * RULE ** 2; f = W.C["height"]["factory"]; lo, hi = 0, 8
    for _ in range(14): m = (lo + hi) / 2; ok = max(W.glass(pick or W.PICK["garden"], sign * W.C["factor"] * m * q, h - f, warm, f)) <= W.C["stress_mpa"]; lo, hi = (m, hi) if ok else (lo, m)
    return lo


def cases():
    w, h = (v / 1e3 for v in W.HOLE["garden"]); a = w * h; b = BODY; road = pull(b["start"], b["end"], a) + INSIDE[0]; worst = zone("B", a) + INSIDE[0]; passing = share(33.5 + HEAD)      # truck at 75 mph, 33.5 m/s, in the same head wind
    back = pull(b["long"] - b["end"], b["long"] - b["start"], a) + INSIDE[0]; near, close = TRUCK.values()
    front = pull(b["start"], b["end"], a) + INSIDE[0]; leak = .75 * ZONES["B"][1]      # a window left open in a wall with suction: EN 1991-1-4 7.2.9
    outwards = [("Road, rule speed, torn-off air lies down at 2.4 m", road), ("Road, the whole window in the strong strip", worst), ("Road, strong strip, a truck overtakes at 75 mph a lane apart", worst + near * passing), ("Road, strong strip, a truck overtakes very close", worst + close * passing), ("Road, strong strip, a window or door left open towards the wind", worst - INSIDE[0] + .75 * ZONES["D"][1]), ("Parked, storm of 45 m/s from the front", front * share(STORM)), ("Parked, storm of 45 m/s from the rear", back * share(STORM))]
    return outwards, [("Parked, storm of 45 m/s straight on the window", (zone("D", a) + INSIDE[1]) * share(STORM)), ("the same with a window left open on the pulling side", (zone("D", a) + leak) * share(STORM))]


def report():
    out, inn = cases(); o = ["# Side wind on the garden window", "", "Written by `python sim/windows/side_wind.py`. CALCULATED from published pressures (SOURCED); places from floor plan 5 (fffbbb7e). All as a share of the rule's wind pressure (49.2 m/s).", "", "| Case | Share |", "| --- | --- |"]
    o += [f"| Outwards: {n} | {v:.2f} |" for n, v in out] + [f"| Inwards: {n} | {v:.2f} |" for n, v in inn] + ["", "Wind factor at which twice the wind brings the glass to its limit, outwards / inwards; glass sealed at 1,600 m, real weight of the air.", "", "| Air | kg/m³ | Outer pane 3.9 mm, chosen | Outer pane 3.2 mm, before |", "| --- | --- | --- | --- |"]; thin = ("garden", *W.C["others"]["garden, thinner outer pane, 3.2 mm"][1:])
    o += [f"| {n} | {density(h, t):.2f} | " + " | ".join(f"{limit(h, k, t, 1, p):.2f} / {limit(h, k, t, -1, p):.2f}" for p in (None, thin)) + " |" for n, h, k, t in AIR]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report()
    if "--check" in sys.argv: ok = OUT.read_text(encoding="utf-8") == text; print("side-wind.md ok" if ok else "side-wind.md is old"); sys.exit(not ok)
    OUT.write_text(text, encoding="utf-8", newline="\n"); print(text)
