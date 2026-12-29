# SPDX-License-Identifier: GPL-3.0-or-later
"""The fresh-air exchanger with the ducts interior could fit (gate2/plan-5-places 018b0330): pressure at 45 L/s piece by piece, dirty filters, the highest flow left, noise at the bed with the used-air silencer 840 long.
Report: reports/gate-3/rear-wall-leak.md, section 5. python sim/air-exchanger/real_ducts.py (1 second). CALCULATED by hand formulas; the fan's and sound tables are SOURCED, loss factors and rooms ASSUMED, nothing measured."""
import math

import quiet as Q

TABLE = ((56, 1.2), (74, 1.0), (83, .9), (91, .8), (97, .7), (106, .6), (112, .5), (119, .4), (125, .3), (131, .2))      # CFM, inches of water outside the box, highest speed, clean MERV 8 filters: maker's submittal, SOURCED
COLD, WARM = 1.35, 1.2                                                        # kg/m3
CORE_PA = 95 / 183 * 249.1                                                    # Pa over core and clean filters at 95 CFM, maker's formula CFM = 183 x inches, SOURCED
DIRTY = 35.                                                                   # Pa more at 45 L/s for filters due for a change, ASSUMED: a quarter of CORE_PA is the filter, and it doubles


def fan(q):
    """Pa the exchanger can press outside itself at q L/s."""
    c = q * 2.11888
    for (a, x), (b, y) in zip(TABLE, TABLE[1:]):
        if a <= c <= b: return (x + (y - x) * (c - a) / (b - a)) * 249.1
    raise ValueError("outside the maker's table")


def head(q, mm2, rho): return .5 * rho * (q / 1000 / (mm2 * 1e-6)) ** 2


def pieces(q, wool=25, room=25, k=1.):
    """Pa of each piece of both streams. Outside sizes from the plan less insulation on every side: `wool` on the cold side, `room` on the room side; silencers 125 round inside. k scales every loss factor."""
    def way(w, h, t, bends, m, rho): a, b = w - 2 * t, h - 2 * t; return (1.2 * bends + .03 * m / (2 * a * b / (a + b) / 1000)) * head(q, a * b, rho)
    s, port, small = (q / 45) ** 2, 2 * .5 * head(q, math.pi / 4 * 150 ** 2, WARM), math.pi / 4 * 125 ** 2; quiet = lambda m: (1.5 + .03 * m / .125) * head(q, small, WARM) + 5 * s
    used = {"way into the bath": 4 * s, "grille and silencer": quiet(.84), "bend, 190 x 160": way(190, 160, room, 1, .35, WARM), "two ports": port, "160 x 160, two bends": way(160, 160, wool, 2.25, 1., COLD), "two turns in the wall": way(136 + 2 * wool, 115, wool, 2, .2, COLD), "slot": 1.8 * head(q, 136 * 126 * .55, COLD)}
    fresh = {"slot": 1.8 * head(q, 216 * 106 * .55, COLD), "two turns in the wall": way(216 + 2 * wool, 115, wool, 2, .2, COLD), "flat, 220 x 96": way(220, 96, wool, .2, .55, COLD), "preheater": 10 * s, "186 x 150, 186 x 140": way(186, 150, wool, 0, .3, COLD) + way(186, 140, wool, 2, .7, COLD), "two ports": port, "160 x 160, two bends": way(160, 160, room, 2, 1.2, WARM), "silencer and grille": quiet(1.)}
    return [{a: k * b for a, b in x.items()} for x in (used, fresh)]


def need(q, **kw): return [sum(x.values()) for x in pieces(q, **kw)]


def most(dirty=DIRTY, **kw):
    """Highest flow, L/s, with this much more for dirty filters (Pa at 45 L/s, straight with the flow)."""
    return max(q / 10 for q in range(270, 610) if max(need(q / 10, **kw)) + dirty * q / 450 <= fan(q / 10))


# Sound power by band, 63 to 8000 Hz, behind 1 m of hard duct: maker's sound sheet of February 2026, SOURCED. 38 CFM for the night, 126 and 132 for the day
HARD = dict(night=((69, 67, 68, 68, 69, 66, 62, 58), (56, 49, 49, 50, 51, 49, 44, 38)), day=((78, 76, 76, 70, 69, 64, 64, 65), (59, 57, 55, 55, 55, 55, 54, 55)))
FLEX = dict(night=(Q.SUPPLY, Q.RETURN), day=((55, 54, 51, 50, 47, 47, 46, 46), (54, 53, 53, 52, 52, 53, 53, 51))); BOX = dict(night=Q.CASE, day=(72, 58, 55, 56, 44, 36, 26, 20))


def bed(used_m=.84, lined=1.2, when="night", cap=99., skin=None):
    """dBA at the pillow by its ways. Used air: hard duct, then a soft silencer of used_m metres (its sheet's 1 m scaled by length). Fresh air: `lined` metres of soft lining ahead of the 1 m silencer, by share of the 1.5 m the maker measured with."""
    soft = Q.SILENCERS["soft, 25 mm wool"]; Q.SILENCERS["short"] = (tuple(used_m * x for x in soft[0]), 180, 1000 * used_m, used_m); s = min(1., lined / 1.5); keep = Q.SUPPLY, Q.RETURN, Q.CASE
    try: Q.SUPPLY = tuple(h - s * (h - f) for h, f in zip(HARD[when][0], FLEX[when][0])); Q.RETURN = HARD[when][1]; Q.CASE = BOX[when]; return Q.pillow(used="short", cap=cap, skin=skin)
    finally: Q.SUPPLY, Q.RETURN, Q.CASE = keep; del Q.SILENCERS["short"]


if __name__ == "__main__":
    for x, n in zip(pieces(45), ("used", "fresh")): print(n, {a: round(b) for a, b in x.items()}, "sum", round(sum(x.values())))
    print("fan at 45 / 40 L/s", round(fan(45)), round(fan(40)), "core and clean filters", round(CORE_PA))
    for n, kw in (("as fitted", {}), ("every loss a third higher", dict(k=1.33)), ("20 of insulation", dict(wool=20, room=20))): print(n, [round(v) for v in need(45, **kw)], "most L/s clean / dirty / very dirty", most(0, **kw), most(**kw), most(70, **kw))
    r = lambda d: {a: round(b, 1) for a, b in d.items()}
    for n, kw in (("night, 840", {}), ("night, 1,000", dict(used_m=1.)), ("night, 840, fresh duct bare", dict(lined=0)), ("day, 126 to 132 CFM", dict(when="day"))): print(n, r(bed(**kw)), "careful 15 / 10 dB", [round(bed(cap=c, skin=15, **kw)["all"], 1) for c in (15, 10)])
