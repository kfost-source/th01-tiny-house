# SPDX-License-Identifier: GPL-3.0-or-later
"""Frame of DEC-055 against SAF-08 and the crash loads: tubes, side beams, crossbars, plates, bolts. Hand formulas, CALCULATED; strengths and bolt numbers ASSUMED. Prints used / allowed.
  python sim/floor-pack/joints.py"""
import ways as W
G, X0, X1 = 9.81, 2624, 3692                                            # cross tubes' middles, room x
BARS, HALF, RAIL = (2702, 3439), 480, 750                              # crossbars' middles; side beams' and rail webs' distance from the middle
M10, M12 = (22.3, 33.4), (32.4, 48.6)                                  # kN shear, tension of one bolt 8.8, factor 1.25
WEB = 27.7                                                             # kN one M12 against the edge of its hole in the 7.4 mm aluminium web, 260 N/mm2, no weld near
M16, WEB16 = (60.3, 90.4), 36.9                                         # the same for M16
WELD = 510 / .9 / 1.25                                                 # N/mm2 for the combined stress in a weld by Eurocode 3's direction method, strength 510 of the weaker 355 steel; formula from memory, ASSUMED
STEEL, TUBE = 355, 700                                                 # crossbars and side beams like the cross tubes in the strong steel. Stiff corners of the welded ring are not in it: by the anchor thread's reading of 759e124 weld about 90%, side beam about 480 N/mm2 at the front corner
# g down, along, across, all with gravity in "down" where it adds. SAF-08 times 1.5; crash values are ultimate and stand alone
CASES = {"bump 3 g": (1.5 * 4, 0, 0), "forward 0.8 g": (1.5, 1.2, 0), "sideways 0.5 g": (1.5, 0, .75), "rearward 0.5 g": (1.5, .75, 0), "all at 60%": (1.5 * 2.8, 1.5 * .48, 1.5 * .3), "crash along 20 g": (1, 20, 0), "crash across 8 g": (1, 0, 8), "crash upward 4.5 g": (4.5, 0, 0)}
# rail angle: 340 N/mm2 at 6 mm for 25 kN, 150 mm of its height working (now 108), from the anchor thread's reading of 472c301


def second(b, h, t): return (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12


def used(case):
    down, along, across = CASES[case]; q = W.one_place_tubes(); w = q["kg"] * G / 1000; mid = W.middle("together"); front = (X1 - mid) / (X1 - X0); f, a, s = w * down, w * along, w * across; arm = RAIL - HALF; pitch = a * (598 - 489) / (X1 - X0)
    tube = second(80, 80, 4); up = f * front + pitch; one_tube = lambda n: n / 2 * 1000 * arm * 40 / tube
    beam = second(40, 80, 4); p = f / 4; pf = p + a * (621 - 498) / (BARS[1] - BARS[0]) / 2; right = (p * (BARS[0] - X0) + pf * (BARS[1] - X0)) / (X1 - X0); left = p + pf - right
    bar_v, bar_h = second(68, 50, 5), second(50, 68, 5); bend = HALF - 244.5
    ab = a * (q["kg"] - W.SIDE_BEAMS - 37) / q["kg"]; twist = ab * (621 - 498) / 2                                      # kN along through one crossbar alone; kN mm of twist at each of its ends, because the battery pulls 123 under it
    rib = (389 - 120) * 8 ** 3 / 12 + 2152 * 5.5 ** 2 + 2 * 8 * 40 ** 3 / 12 + 640 * 18.5 ** 2                                     # plate 8 with a hole of 120 and two ribs 40 x 8 a battery, mm4
    end = {"shear": ((max(up / 2, 0)) ** 2 + (a * front / 2) ** 2) ** .5, "pull": s / 2 / 1 + a * front / 2 * 50 / 140}                 # one tube end on the web, kN; across: one side pulls, two tubes share
    three = lambda shear, pull, bolt, hole: shear / 3 / min(bolt[0], hole) + pull / 3 / 1.4 / bolt[1]                               # four bolts, one missing
    return {"cross tube": (one_tube(up) + a * front / 2 * 1000 * arm * 40 / tube) / TUBE, "side beam": (right * (X1 - BARS[1]) * 40 / beam * 1000 + twist * 1000 * 40 / beam * .93 + s / 4 * 1000 * 200 * 20 / second(80, 40, 4)) / TUBE,
            "crossbar": (pf * 1000 * bend * 25 / bar_v + ab / 2 * 1000 * bend * 34 / bar_h + 3 ** .5 * twist * 1000 / (2 * 63 * 45 * 5)) / TUBE, "end plate with ribs": 190 * G / 1000 * along / 2 * 1e3 * (596 - 498) * 38.5 / rib / STEEL,
            "weld of bar to side beam, throat 4 mm all round": ((3 ** .5 * (twist * 1000 / (2 * 64 * 46 * 4) + ((pf ** 2 + (ab / 2) ** 2) ** .5) * 1000 / (2 * 50 * 4))) ** 2) ** .5 / WELD, "side beam to tube, 4 M10": three((max(left, right) ** 2 + (s / 4) ** 2) ** .5, a / 2, M10, 99),
            "tube to angles, 2 M12, one missing": (end["shear"] ** 2 + (s / 2) ** 2) ** .5 / (2 * M12[0]), "rail angle 100 x 50 x 8": (((up / 2) ** 2 + (a * front / 2) ** 2) ** .5 / 25) * 340 * (6 / 8) ** 2 * 150 / 108 / STEEL, "angles to rail web, 4 M16": three(end["shear"], end["pull"], M16, WEB16)}


def shared():
    """Worst M16 that holds the axle hanger and an end of the battery's frame together, share of what web and plate take. The hanger's load is the older frame's
    (chassis/joints.txt: 14.7 kN a bolt at 3 g, safety 2.65), raised from 4,536 to 5,670 kg, NOT yet frame-v1's. Crash: 200 kg of axle and wheels, ASSUMED, on two hangers of 5 x 2 bolts."""
    can = 14.7 * 2.65; own = 14.7 * 5670 / 4536; q = W.one_place_tubes(); front = (X1 - W.middle("together")) / (X1 - X0); bump = 1.5 * 4 * q["kg"] * G / 1000 * front / 2 / 3
    pull = 200 * G * 20 / 2 / 1000; crash = pull * 317 * 182.6 / (162000 + 9610) + pull / 10; ring = (q["kg"] * G * 20 / 1000) / 2 / 3                    # whole frame on the front tube, one of four bolts missing
    return {"bump 3 g times 1.5, hanger alone": 1.5 * own / can, "with the frame": (1.5 * own + bump) / can, "crash 20 g, with the frame": (crash + ring) / can, "grip at 3 g, hanger alone": own / 22, "grip with the frame": (own + bump / 1.5) / 22}


def report():
    parts = list(used("bump 3 g")); return "\n".join(f"{c:20s}" + "; ".join(f"{p} {used(c)[p]:.2f}" for p in parts) for c in CASES) + "\nlargest: " + ", ".join(f"{p} {max(used(c)[p] for c in CASES):.2f}" for p in parts) + "\n"


if __name__ == "__main__": print(report() + str({k: round(v, 2) for k, v in shared().items()}))
