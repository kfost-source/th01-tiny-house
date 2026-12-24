# SPDX-License-Identifier: GPL-3.0-or-later
"""Savings plan for the shorter gooseneck and the bumper-pull with the longer tongue: what each step does to the middle of the draws. CALCULATED from ASSUMED weights.
Run:  python sim/weight/gooseneck/plan.py [interior folder]       writes plan.txt here"""
import numpy as np, yaml
from scipy.stats import triang
from trailers import BASE_ROWS, CAP, CASES, D, HERE, ends, rest
from weigh import GOAL, ranges
P = yaml.safe_load((HERE / "plan.yaml").read_text(encoding="utf-8")); AIM = CAP * .93; N = 200_000
SIDE = {"short": "gooseneck 1.0 m shorter", "tongue": "bumper-pull, tongue 0.5 m longer"}; GROUPS = {1: "counted twice, too generously, or carried without need", 2: "design changes", 3: "only the owner can decide"}


def spread(side):
    """200,000 draws of the house as it stands, and the same with one step after another."""
    n = SIDE[side]; c = D["reviewed"][n]; r = np.random.default_rng(1); draw = lambda t: np.zeros(N) + t[1] if t[0] == t[2] else triang.ppf(r.random(N), (t[1] - t[0]) / (t[2] - t[0]), t[0], t[2] - t[0])
    mid = rest + sum(CASES[n].values()) + c[1]; tot = mid + sum(draw(x) - x[1] for x in ranges(BASE_ROWS, ends(*c)).values()) + r.standard_normal(N) * D["shared"] * mid; like = mid
    for x in P["since_table"].values(): tot = tot + draw(x); like += x[1]
    yield "as it stands today", None, like, tot
    for k, s in P["steps"].items():
        if s[side] != "none": tot = tot + draw(s[side]); like += s[side][1]; yield k, s, like, tot


def main():
    out = [f"aim {AIM:.0f} kg = 7% under the limit of {CAP:.0f}, on the middle of the draws; 10% rule {GOAL:.0f}"]; say = out.append
    for side, n in SIDE.items():
        say(f"\n{n}\n{'':84}{'saves':>7}{'likely':>8}{'middle':>8}{'margin of middle':>18}{'7%':>6}{'10%':>6}{'cap':>6}"); g = moved = 0
        for k, s, like, tot in spread(side):
            if s and s["group"] != g: g = s["group"]; say(f"  {g}. {GROUPS[g]}")
            if s and s.get("moved"): moved += -s[side][1]
            m = np.median(tot); say(f"    {k[:68]:69}{s['state'] if s else '':11}{s[side][1] if s else 0:7}{like:8.0f}{m:8.0f}{1 - m / CAP:17.1%} {(tot <= AIM).mean():6.0%}{(tot <= GOAL).mean():6.0%}{(tot <= CAP).mean():6.0%}")
        say(f"    of it {moved} kg only moves into the truck")
    print("\n".join(out)); (HERE / "plan.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
