# SPDX-License-Identifier: GPL-3.0-or-later
"""When a ground strap lets go: can a slack strap warn early enough, and what must give when the house slides (SAF-17, SAF-40).
python sim/slide-out/slide.py [--write]     (seconds, plain Python; --write renews results.csv)
CALCULATED by hand formulas, inputs with their source. Nothing is measured. Forces in N, lengths in m, wind in m/s."""
import csv, importlib.util, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


N = load("night", "night-wind/night.py"); B = load("bracket", "strap-bracket/bracket.py")
TYRE = 180000.0                                               # N/m each, four: sim/road-and-parking/checks.yaml; front legs (less lean) and rubber axles (more lean) left out
BAR = dict(y=0.774, z=0.615); ANGLE = math.radians(40)        # strap's upper end and slope, strap-bracket.md
TIGHT, OPENS = 1000.0, 500.0                                  # pull at which the loop is straight; pull at which the switch opens, proposed
HOLD = 10.0                                                   # seconds a strap must stay slack before the alarm; a gust lasts about 3, proposed
ONE_LOST = {"dry, up to 4 degrees": 18.0, "wet, level": 16.0, "wet, 2 degrees": 15.0}      # real gust with one strap lost and 1.5 kept: shell study's first sums, WAITING FOR REVIEW
ALARM, GROWS = 15.0, 1.2                                      # wind alarm with six straps; how much stronger a gust may come while people leave, ASSUMED
LOOP = dict(free=0.60, slide=0.40)                            # free length in hose and cord, proposed; shell's slide with 1.5 and a strap lost is over 0.40, m
DROP, TREAD = 0.60, 1.00                                      # front falls off its legs, m, ASSUMED; steps reach this far behind the rear wall, ASSUMED


def give(): p = B.SPRING; return p["G"] * p["d"] ** 4 / (8 * p["D"] ** 3 * p["n"]) * 1000      # spring across the chain's loop, N/m


def travel(): return round((TIGHT - OPENS) / give() * 1000, 1)      # how far an anchor creeps or a strap slackens before the switch opens, mm


def slack(gust, mean=True):
    """Slack in a strap on the far side while the house leans on its tyres, mm; in the mean wind (gust / 1.86) or in the gust itself."""
    a, z, _, _ = N.area(); v = gust / (N.ERROR["gust"] if mean else 1.0); lean = N.AIR / 2 * v ** 2 * N.CD * a * z / (4 * TYRE * N.WHEEL["y"] ** 2)
    return round(lean * (BAR["y"] * math.sin(ANGLE) + BAR["z"] * math.cos(ANGLE)) * 1000, 1)


def reserve(ground, wind): return round(N.SAFE * (ONE_LOST[ground] / wind) ** 2, 1)      # what is left of the 1.5 with one strap lost


def along(run, side): return round(math.hypot(run, side) - run, 2)      # length a sideways slide draws out of a cord that lies straight, m


def rear_up():
    """Front drops, the house turns over its wheels: degrees, rise of the rear wall and of the steps' outer end, m."""
    w, f = N.WHEEL["x"], N.LEG["x"]; k = DROP / (w - f); return round(math.degrees(math.atan(k))), round(k * (N.LOW["x"][1] - w), 2), round(k * (N.LOW["x"][1] + TREAD - w), 2)


def rows():
    r = [("spring across the loop", "N/mm / slack until the switch opens, mm", f"{give() / 1000:.0f} / {travel()}")] + [(f"far strap at a gust of {g:.0f} m/s", "slack in the mean wind / in the gust, mm", f"{slack(g)} / {slack(g, False)}") for g in (10.0, 15.0, 22.0)]
    r += [("slide of 0.40 m sideways", "drawn out of a cord of 3 m, m", along(3.0, LOOP["slide"])), ("front falls 0.60 m", "degrees / rear wall / outer end of the steps, m", "{} / {} / {}".format(*rear_up()))]
    return r + [(f"one strap lost, {k}", f"reserve at {ALARM:.0f} / {ALARM * GROWS:.0f} m/s; no reserve left at, m/s", f"{reserve(k, ALARM)} / {reserve(k, ALARM * GROWS)}; {ONE_LOST[k] * math.sqrt(N.SAFE):.1f}") for k in ONE_LOST]


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
