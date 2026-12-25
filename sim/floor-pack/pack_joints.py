# SPDX-License-Identifier: GPL-3.0-or-later
"""Frame of DEC-055 against SAF-08 and the crash loads: tubes, side beams, crossbars, plates, bolts. Hand formulas, CALCULATED; strengths and bolt numbers ASSUMED. Prints used / allowed.
  python sim/floor-pack/pack_joints.py"""
import pack_ways as W
G, X0, X1 = 9.81, 2624, 3692                                            # cross tubes' middles, room x
BARS, HALF, RAIL = (2702, 3461), 480, 750                              # crossbars' middles; side beams' and rail webs' distance from the middle
M10, M12 = (22.3, 33.4), (32.4, 48.6)                                  # kN shear, tension of one bolt 8.8, factor 1.25
WEB = 27.7                                                             # kN one M12 against the edge of its hole in the 7.4 mm aluminium web, 260 N/mm2, no weld near
M16, WEB16 = (60.3, 90.4), 36.9                                         # the same for M16
STRIP_I, STRIP_E = 268000, 31.6                                         # mm4, mm: strip 75 x 8 with two ribs 40 x 8
WELD = 510 / .9 / 1.25                                                 # N/mm2 for the combined stress in a weld by Eurocode 3's direction method, strength 510 of the weaker 355 steel; formula from memory, ASSUMED
STEEL, TUBE = 355, 700                                                 # crossbars and side beams like the cross tubes in the strong steel. Stiff corners of the welded ring are not in it: by the anchor thread's reading of 759e124 weld about 90%, side beam about 480 N/mm2 at the front corner
# g down, along, across, all with gravity in "down" where it adds. SAF-08 times 1.5; crash values are ultimate and stand alone
CASES = {"bump 3 g": (1.5 * 4, 0, 0), "forward 0.8 g": (1.5, 1.2, 0), "sideways 0.5 g": (1.5, 0, .75), "rearward 0.5 g": (1.5, .75, 0), "all at 60%": (1.5 * 2.8, 1.5 * .48, 1.5 * .3), "crash along 20 g": (1, 20, 0), "crash across 8 g": (1, 0, 8), "crash upward 4.5 g": (4.5, 0, 0)}
# rail angle: 340 N/mm2 at 6 mm for 25 kN, 150 mm of its height working (now 64, where both legs meet; the 40 x 8 rib between the bolt rows makes the leg 4 to 5 times as strong, counted as 3), from the anchor thread's reading of 472c301


def second(b, h, t): return (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12


def used(case):
    down, along, across = CASES[case]; q = W.one_place_tubes(); w = q["kg"] * G / 1000; mid = W.middle("together"); front = (X1 - mid) / (X1 - X0); f, a, s = w * down, w * along, w * across; arm = RAIL - HALF; pitch = a * (598 - 489) / (X1 - X0)
    tube = second(80, 80, 4); up = f * front + pitch; one_tube = lambda n: n / 2 * 1000 * arm * 40 / tube
    beam = second(40, 80, 4); p = f / 4; pf = p + a * (621 - 498) / (BARS[1] - BARS[0]) / 2; right = (p * (BARS[0] - X0) + pf * (BARS[1] - X0)) / (X1 - X0); left = p + pf - right
    bar_v, bar_h = second(68, 50, 5), second(50, 68, 5); bend = HALF - 244.5
    ab = a * (q["kg"] - W.SIDE_BEAMS - 37) / q["kg"]; twist = ab * (621 - 498) / 2                                      # kN along through one crossbar alone; kN mm of twist at each of its ends, because the battery pulls 123 under it
    end = {"shear": ((max(up / 2, 0)) ** 2 + (a * front / 2) ** 2) ** .5, "pull": s / 2 / 1 + a * front / 2 * 50 / 140}                 # one tube end on the web, kN; across: one side pulls, two tubes share
    three = lambda shear, pull, bolt, hole: shear / 3 / min(bolt[0], hole) + pull / 3 / 1.4 / bolt[1]                               # four bolts, one missing
    return {"cross tube": (one_tube(up) + a * front / 2 * 1000 * arm * 40 / tube) / TUBE, "side beam": (right * (X1 - BARS[1]) * 40 / beam * 1000 + twist * 1000 * 40 / beam * .93 + s / 4 * 1000 * 200 * 20 / second(80, 40, 4)) / TUBE,
            "crossbar": (pf * 1000 * bend * 25 / bar_v + ab / 2 * 1000 * bend * 34 / bar_h + 3 ** .5 * twist * 1000 / (2 * 63 * 45 * 5)) / TUBE, "rear strips, two ribs each, one missing": 2 * 109.7 * G * along / 2 * (596 - 509) * STRIP_E / STRIP_I / STEEL,
            "weld of bar to side beam, throat 4 mm all round": ((3 ** .5 * (twist * 1000 / (2 * 64 * 46 * 4) + ((pf ** 2 + (ab / 2) ** 2) ** .5) * 1000 / (2 * 50 * 4))) ** 2) ** .5 / WELD, "side beam to tube, 4 M10": three((max(left, right) ** 2 + (s / 4) ** 2) ** .5, a / 2, M10, 99),
            "tube to angles, 2 M12, one missing": (end["shear"] ** 2 + (s / 2) ** 2) ** .5 / (2 * M12[0]), "rail angle 100 x 50 x 8": (((up / 2) ** 2 + (a * front / 2) ** 2) ** .5 / 25) * 340 * (6 / 8) ** 2 * 150 / 64 / 3 / STEEL, "angles to rail web, 4 M16": three(end["shear"], end["pull"], M16, WEB16)}


FRAME_V1 = {"grip used": .41, "kN across, brakes 0.8 g": 8.9, "wear of the rail's web": .49, "wear of the hanger": .63}      # hanger bolts shared with this frame's ends, M16, counted by the trailer study with 524 kg: chassis/frame-v1.yaml, gate1/neck-frame ca3e7963


def shared():
    """Those shared bolts at 20 g, which the trailer study leaves open: whole battery frame on the front tube, one of four bolts missing, and 265 kg of axle and wheels, ESTIMATE by the last reader, on two hangers. Share of 39 kN, what web and plate take."""
    pull = 265 * G * 20 / 2 / 1000; crash = pull * 325 * 202 / 200000 + pull / 10; ring = W.one_place_tubes()["kg"] * G * 20 / 1000 / 2 / 3      # hanger's five columns by two rows: sum of the squared distances 0.2 m2, farthest 202 mm
    return {"shared bolt, grip used in SAF-08 (trailer study)": FRAME_V1["grip used"], "shared bolt at 20 g": (crash + ring) / 39}


def pipe_guard(kn=10.):
    """Bars of the guard under the gas pipes, 10 kN (the road thread's choice) upward at the worst place, shares of strength. Rail's lower flange: aluminium 11.9 mm, 240 N/mm2, y 250 to 344.6 (frame-v1).
    Front and middle bar: 104 high at the flange, press on it beside the web, hook over its outer edge. Rear bar: flange beside the web and a post to the cross-member."""
    f = kn * 1000; out = 440 - 344.6; edge = f * out / 94.6; root = 8 * 104 ** 2 / 6; scrape = kn / 2 * 1000 * (394.5 - 290)      # and half as much along the road at the underside, ASSUMED
    return {"bar at the flange": f * out / root / STEEL, "bar 60 from its end, 60 high": f * 60 / (8 * 60 ** 2 / 6) / STEEL, "rail flange under the hook": edge * 90 / (2 * 94.6 * 11.9 ** 2 / 6) / 240, "hook's M12": (edge + scrape / 52) / 1000 / M12[1], "front foot, two gussets": scrape / 80 * 40 / (124 * 8 ** 2 / 6) / STEEL / 2, "post 8 x 40, buckling": 1.28 * f / (3.14159 ** 2 * 210000 * 40 * 8 ** 3 / 12 / 235 ** 2), "post's cap": 1.28 * f * 93 / 4 / (60 * 12 ** 2 / 6) / STEEL}



def report():
    parts = list(used("bump 3 g")); return "\n".join(f"{c:20s}" + "; ".join(f"{p} {used(c)[p]:.2f}" for p in parts) for c in CASES) + "\nlargest: " + ", ".join(f"{p} {max(used(c)[p] for c in CASES):.2f}" for p in parts) + "\n"


if __name__ == "__main__": print(report() + str({k: round(v, 2) for k, v in {**shared(), **pipe_guard()}.items()}))
