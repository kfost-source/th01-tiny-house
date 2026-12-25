# SPDX-License-Identifier: GPL-3.0-or-later
"""One of six ground straps gone: what test pull is enough, up to what wind, and what the slide does to the parts (SAF-17).
python sim/strap-lost/lost.py [--write]     (seconds, plain Python; --write renews results.csv)
CALCULATED by hand formulas on top of the shell study's pulls and slides, which WAIT FOR THEIR REVIEW. Forces in kN, lengths in m, wind in m/s."""
import csv, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
GUST, SAFE, FORECAST = 22.0, 1.5, 7.0                     # real gust of shell's sums, factor on the wind force, taken off for a wrong forecast
# shell study, passed on 2026-12-25 05:01: empty house, four legs, wet ground 0.2, the named strap gone: next hardest pull and largest slide in mm, at the plain gust and with 1.5 on the wind force
SHELL = {"front, sun side": (8.4, 16.0, 43, 84), "front, door side": (7.2, 14.0, 31, 59), "middle, either side": (5.8, 11.0, 20, 38), "rear, sun side": (3.9, 12.0, 13, 121), "rear, door side": (4.8, 18.0, 58, 310)}
TYRE_AT = dict(x=5.22, y=(0.89, 1.13), r=0.39)             # front tyre: middle, width, radius
ALL_SIX = 3.9                                             # kN, hardest strap at 22 m/s with six, empty house: shell
OLDER = {"dry": 18.0, "wet, level": 16.0, "wet, 2 degrees": 15.0}      # shell's first table: real gust that keeps 1.5 with one strap lost
STRAP = dict(anchor_y=1.507, bar_y=0.774, bar_z=0.615)    # strap-bracket.md
REAR, TURNS, TYRES, WALL = 7.10, 2.70, (4.83, 6.51), 1.21 # rear strap; the house turns about its front straps, 1.97 and 3.265, middle taken; reach of the tyres; wall from the middle
PAD, TYRE, FREE = 0.25, 0.24, 0.60                        # half a front pad, width of a tyre, free length in hose and cord


def line(case):
    """Pull = a * (wind force as a share of the one at 22) - b, through shell's two points. ASSUMED shape. If the pull grows ever faster the line lies too high between the points; if a leg lifts or the house slips at once, too low."""
    one, more = SHELL[case][:2]; a = (more - one) / (SAFE - 1); return a, a - one


def left(case, test, gust=GUST): a, b = line(case); return min((test + b) / a, SAFE) / (gust / GUST) ** 2      # wind force may grow this many times before the next strap passes its test pull; nothing is read beyond shell's last point
def gust(case, test, keep=SAFE): a, b = line(case); return min(GUST, GUST * math.sqrt((test + b) / a / keep))      # real gust at which `keep` is left
def worst(test, g=GUST): return min(left(c, test, g) for c in SHELL)
def limit(test, keep=SAFE): return min(gust(c, test, keep) for c in SHELL)


def slide(s):
    """A slide s at the rear, m: slack in the straps on the side it goes to, turn in degrees, sideways at the tyres' far end, rear wall beyond the anchor."""
    dy = STRAP["anchor_y"] - STRAP["bar_y"]; old = math.hypot(dy, STRAP["bar_z"]); arm = REAR - TURNS
    return round((old - math.hypot(dy - s, STRAP["bar_z"])) * 1000), round(math.degrees(math.atan(s / arm)), 1), round(s * (TYRES[1] - TURNS) / arm * 1000), round((WALL + s - STRAP["anchor_y"]) * 1000)


def past_tyre(x):
    """A strap straight out from the rail at x meets the front tyre? Height of the strap and of the tyre's top there, m, over the tyre's width."""
    w = TYRE_AT; h = lambda y: STRAP["bar_z"] * (STRAP["anchor_y"] - y) / (STRAP["anchor_y"] - STRAP["bar_y"]); dx = abs(x - w["x"])
    return dict(strap=(round(h(w["y"][0]), 2), round(h(w["y"][1]), 2)), tyre_top=round(w["r"] + math.sqrt(w["r"] ** 2 - dx ** 2), 2) if dx < w["r"] else None)


def slanted(x, clear=0.03):
    """How far ahead of x the anchor must stand so that the strap passes the front tyre, m; angle from straight out, degrees."""
    w = TYRE_AT; y = w["y"][0]; z = past_tyre(x)["strap"][0]; edge = w["x"] - math.sqrt(w["r"] ** 2 - (z - w["r"]) ** 2) - clear; k = (x - edge) / (y - STRAP["bar_y"]); return round(k * (STRAP["anchor_y"] - STRAP["bar_y"]), 2), round(math.degrees(math.atan(k)))


def fourth(x):
    """A fourth pair at x shares the load with the next strap, by its distance from the end that still holds: rigid house, equal straps, no friction. With 1.5 on the wind at 22, kN: {gone: (next strap now, with the pair, the pair's own)}"""
    out = {}
    for gone, at, hold in (("front, sun side", 3.89, REAR), ("front, door side", 3.265, REAR), ("rear, door side", 3.265, 1.97)):
        a, b = abs(at - hold), abs(x - hold); t = SHELL[gone][1]; out[gone] = (t, round(t * a * a / (a * a + b * b), 1), round(t * a * b / (a * a + b * b), 1))
    return out


def jerk():
    """Upper guess: the next strap's jump from its pull with all six holding (3.9) to its pull with five, counted twice."""
    return round(ALL_SIX + 2 * (max(v[0] for v in SHELL.values()) - ALL_SIX), 1)


def rows():
    r = [(f"gone: {c}", "reserve on the wind force at 22 m/s, tested to 9 / 14 kN; real gust with 1.5 left", f"{left(c, 9):.2f} / {left(c, 14):.2f}; {gust(c, 9):.1f} / {gust(c, 14):.1f}") for c in SHELL]
    r += [("worst strap gone", f"reserve at {g:.0f} m/s, tested to 9 / 14 kN", f"{worst(9, g):.2f} / {worst(14, g):.2f}") for g in (15.0, 18.0, 22.0)]
    return r + [(f"rear slides {s} mm", "slack on the far side, mm / turn, degrees / sideways at the tyres, mm / rear wall beyond the anchor, mm", " / ".join(map(str, slide(s / 1000)))) for s in (58, 310, 400)] + [(f"older table, one lost, {k}", "reserve at 22 m/s; forecast that keeps 1.5", f"{SAFE * (v / GUST) ** 2:.2f}; {v - FORECAST:.0f}") for k, v in OLDER.items()] + [("strap goes at 22 m/s, sudden load counted twice", "worst next strap, plain wind, kN", jerk())] + [(f"bracket at {x}", "strap over the front tyre's width / top of the tyre there, m", "{strap} / {tyre_top}".format(**past_tyre(x))) for x in (4.56, 4.70, 4.97)] + [("bracket at 4.97", "anchor this far ahead, m / angle, degrees", "{} / {}".format(*slanted(4.97)))] + [(f"fourth pair at 4.56, gone: {k}", "next strap now / with the pair / the pair, kN", " / ".join(map(str, v))) for k, v in fourth(4.56).items()]


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
