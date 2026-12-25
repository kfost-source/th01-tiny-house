# SPDX-License-Identifier: GPL-3.0-or-later
"""Kitchen fire at the hob beside the front door, two people at the table of the shorter gooseneck: seconds until both are outside, for each possible change.
Times per step are those of sim/fire/inputs.yaml on gate3/bed-fire (ASSUMED or SOURCED there), distances from plan.py. Time left, 34 s and 20 s in a fast fire, is the fire thread's sum.
Hand sum, no fire model. The low way out is ASSUMED to take 3 s a person, like the front door there."""
REACT, CRAWL, OPEN, LADDER_OUT, CLIMB, DOWN, STEP = 5, .5, 10, 5, 10, .3, 3; LEFT = dict(medium=34, fast=20)
NEAR, FAR = .5, 1.6        # m from the rear seat and from the stool to the rear wall


def window(near=NEAR, far=FAR, drop=1.8, ways=1):
    """Over a sill of 0.96 m and down a ladder. One way: the second waits until the first is off the ladder."""
    first = REACT + near / CRAWL + OPEN + LADDER_OUT + CLIMB; return max(REACT + far / CRAWL + OPEN * (ways > 1), first + drop / DOWN if ways == 1 else REACT + far / CRAWL + OPEN + LADDER_OUT) + CLIMB


def door(near=NEAR, far=FAR, open_=OPEN):
    """A leaf down to the floor, a step behind it: walk out one after the other."""
    return max(REACT + near / CRAWL + open_ + STEP, REACT + far / CRAWL) + STEP


CASES = {"as drawn, rear window over a sill": window(), "wider way past the table": window(far=1.3), "stool 0.6 m nearer to the window": window(far=1.0), "second escape window beside the first": window(ways=2),
         "rear window becomes a glass door, handle needs 10 s": door(), "the same with a handle that opens in 3 s": door(open_=3)}

if __name__ == "__main__":
    for k, t in CASES.items(): print(f"{k:55} {t:4.0f} s ", {f: "in time" if t <= s else f"{t - s:.0f} s late" for f, s in LEFT.items()})
