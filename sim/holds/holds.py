# SPDX-License-Identifier: GPL-3.0-or-later
"""What holds the escape windows shut, and panels that move out over the roof edge (SAF-08, SAF-17, SYS-011).
python sim/holds/holds.py [--write]     (seconds, plain Python)
CALCULATED by hand formulas, inputs with their source. Nothing is measured. --write renews results.csv."""
import csv, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81; q = lambda v: 0.5 * 1.225 * v * v
ROAD = 105 / 3.6 + 20; CP = {"1.7": 1.7, "2.5": 2.5}                                    # as in sim/roof-mounts/mounts.py

# escape windows: holes, leaf, spring from sim/covers/covers.yaml and escape.md on gate2/shades-shutters (b852147)
WIN = {"bed": dict(wide=0.950, high=0.800), "bath": dict(wide=0.660, high=1.160)}      # hinged at one upright side, latches at the two corners of the other
LEAF = dict(kg=23.0, spring_n=320.0, spring_arm=0.128, seal_n_m=180.0, corner=0.05)      # seal: three hollow seals pressed shut, 60 N per metre each, ASSUMED; spring's arm about the pin from its 41 N m; corner: latch and hinge from the corner
CAR = dict(shut=6670.0, second=4500.0)                                                  # N: 1,500 lbf, a seller's figure for two-stage latches sold to 49 CFR 571.206 (McMaster-Carr); second position: what that rule asks

# moving panels: versions W4, L4 and T4r from gate2/loose-panels (bf5644b), hinged.yaml and tray.yaml
PANEL = dict(long=2.054, wide=1.093, kg=7.3, backing_kg=6.45, purlins_kg=5.3, every=0.153, outer=1.24)  # outer half gets this much more than the mean; every: support spacing chosen in DEC-044, 2.0 in the upper case
INSERT_N = 3000.0; YIELD = 240.0                                                        # one M8 insert in the shell, ASSUMED and untested, shell study; aluminium 6061-T6 MPa, book value
W4 = dict(foot=0.30, low=25.0, out=0.5465, arms_kg=8.0, end_share=0.625)                # swing-over panel on two pairs of equal arms
L4 = dict(down=0.25, share=0.625)                                                       # leaf hinged on its long edge, arms press on the wall
T = dict(panels=2, rails=3, held=0.60, share=0.625, over=1.093, rail_kg=5.74)            # one short tray: tray.yaml, trays S2 and R2; rail_kg: one more rail, 1.693 m of tube and track, lock and three brackets
BARE = (23.9, 22.0)                                                                     # gust that starts to tip the bare house: panel study, SAF-17
HOUSE = {"swing or turn over": (21.5, 20.3), "trays": (21.1, 19.7)}                     # gust that starts to tip the empty, unstrapped house with four panels out: push factor 1.2, 2.0


def window(name, v, cp, side_g=0.5):
    """Pull at the latch side and at the hinges, N. Two latches and two hinges, one near each corner."""
    w = WIN[name]; a = w["wide"] * w["high"]; wind = q(v) * cp * a; mass = side_g * G * LEAF["kg"]; seals = LEAF["seal_n_m"] * (w["high"] + w["wide"])
    push = LEAF["spring_n"] * LEAF["spring_arm"] / w["wide"]; latch = wind / 2 + mass / 2 + seals + push; hinge = wind / 2 + mass / 2 + seals - push
    gap = w["high"] - 2 * LEAF["corner"]; tilt = latch / 2                                 # one latch open: the other takes the whole latch side, and the hinges take the twist
    up = 3 * G * LEAF["kg"]; along = LEAF["spring_n"] + up * w["wide"] / 2 / gap              # along the leaf at the top hinge: spring, and the leaf's weight at 3 g
    return dict(latch_side_n=round(latch), each_of_two_n=round(latch / 2), one_latch_open_n=round(latch), hinge_out_n=round(hinge / 2), hinge_out_one_latch_open_n=round(hinge / 2 + tilt), top_hinge_along_n=round(along), hinge_all_n=round(math.hypot(hinge / 2 + tilt, along, up / 2)),
                latch_factor_one_open=round(CAR["shut"] / latch, 1), second_catch_factor=round(CAR["second"] / latch, 1))


TUBE = dict(ei=14600.0, gj=8100.0)                                                      # N m2, aluminium 50 x 50 x 3 mm, bending and twist


def leaf(name, load):
    """Bare frame of the leaf, no glass. Stiffness EI (N m2) for a latch side that bows 2 mm with both latches shut; how far the loose corner of the 50 x 50 x 3 frame opens with one latch open, mm.
    One latch open is both latches shut plus half the load up at one corner and down at the other. The frame meets that by twist: each side bends in an S and is held at its ends only by the twist of its neighbours."""
    w, h = WIN[name]["wide"], WIN[name]["high"]; free = h - 2 * LEAF["corner"]; bow = 5 / 384 * (load / h) * free ** 4 / 0.002
    side = lambda a, b: a ** 3 / (12 * TUBE["ei"]) + a * a * b / (4 * TUBE["gj"]); c1, c2 = side(h, w), side(w, h)
    return dict(ei_for_2_mm_bow=round(bow), loose_corner_mm=round(2 * load / 2 * c1 * c2 / (c1 + c2) * 1000, 1))


# three latches and the frame of branch gate2/windows-door (2026-12-25): leaf 34 x 70 mm, glass fibre round foam, EI as given there; rear glass door in the same frame
FRAME_EI = 4000.0; DOOR = dict(wide=0.760, high=1.930, kg=43.0)
WALL = {"beds, bath: within 0.9 m of a sharp front corner": 1.7, "garden, kitchen": 1.3, "rear door": 1.4, "all, inwards": 1.2}      # share of the road rule's pressure. From memory of the US code's wall values (1.4 at corners and 1.1 between, 1.0 inwards, 0.18 from indoors), UNREAD; rear: 1.6 in the storm of 45 m/s, more than the wake pulls on the road
RELEASE = dict(share=0.05, spring_n=10.0)                                               # each latch's pull on its cable: share of its load (pawl takes half, friction 0.3, lever 1 to 3) and its return spring; ASSUMED, no maker's figure


def three(load, high, ei=FRAME_EI):
    """Latch side with three latches, corners and middle, load N spread along it. All shut: the middle one takes 5/8. A corner open: the load balances on the middle one, which takes all, and the loose corner opens as the edge bends over it. Middle open: half each. Frame's twist and glass left out."""
    w = load / high; half = high / 2; return dict(middle_n=round(5 / 8 * load), corner_n=round(3 / 16 * load), worst_one_open_n=round(load), loose_corner_mm=round(2 * w * half ** 4 / (8 * ei) * 1000, 1), middle_open_bow_mm=round(5 / 384 * w * high ** 4 / ei * 1000, 1), factor_one_open=round(CAR["shut"] / load, 1))


def door(cp=WALL["rear door"]):
    """Rear glass door, latch side: wind, half a g on its mass, seals; no gas spring counted."""
    return q(ROAD) * cp * DOOR["wide"] * DOOR["high"] / 2 + 0.5 * G * DOOR["kg"] / 2 + LEAF["seal_n_m"] * (DOOR["high"] + DOOR["wide"])


def strips(outer=(20.0, 8.0), inner=(27.0, 5.0), depth=70.0, sheet=3.2, gpa=40.0):
    """Straight-fibre glass strips (wide, thick, mm) under the sheet on both faces of one upright of the rear door's leaf, sizes from gate2/windows-door: stiffness with them, N m2, and weight, kg."""
    ei, area = FRAME_EI, 0
    for w, t in (outer, inner): ei += w * t * (depth / 2 - sheet - t / 2) ** 2 * gpa * 1e-3; area += w * t
    return round(ei), round(area * 1e-6 * 1900 * DOOR["high"], 2)


def release(load, n=3): return round(RELEASE["share"] * load + n * RELEASE["spring_n"])       # N at the bar, bar and cables one to one


def jerk(load, gap_mm, give_mm=10): return round(load * (gap_mm + give_mm) / give_mm)     # N: mean force on a catch that stops the leaf within give_mm after it flew gap_mm; the wind keeps pulling


def frame_kg():
    """Stiff back for one panel that is held at four corners: tubes across every 153 mm, two long beams 50 x 50 x 4, for 2.0 on yield at 2.5 on the road."""
    n = math.ceil((PANEL["long"] - 0.22) / PANEL["every"]) + 3; tube = 0.408; m = q(ROAD) * 2.5 * PANEL["wide"] / 2 * PANEL["long"] ** 2 / 8; z = 2 * m / YIELD      # tubes 1 x 1 x 1/16 in; z cm3
    beam = 1.99; kg = n * PANEL["wide"] * tube + 2 * PANEL["long"] * beam + 1.0; light = n * PANEL["wide"] * tube + 2 * PANEL["long"] * 0.8 + 1.0      # light: hinged along the long edge at five points and locked at five, beams 40 x 40 x 2
    return dict(across=n, beam_needs_cm3=round(z, 1), beam_has_cm3=10.5, kg=round(kg, 1), light_kg=round(light, 1), four_swing_more_kg=round(4 * (kg - PANEL["backing_kg"])), four_leaves_more_kg=round(4 * (light - PANEL["backing_kg"])), two_trays_more_kg=round(4 * (kg - PANEL["backing_kg"]) - 2 * PANEL["purlins_kg"]), two_trays_four_rails_more_kg=round(4 * (kg - PANEL["backing_kg"]) - 2 * PANEL["purlins_kg"] + 2 * T["rail_kg"]))


def out(v, c):
    """Forces while a panel is out in gust v with push factor c, up or down. Worst part, everything whole / one part gone, N."""
    a = PANEL["long"] * PANEL["wide"]; f = q(v) * c * a; e = (PANEL["outer"] - 1) / 4 * PANEL["wide"]; own = (PANEL["kg"] + frame_kg()["kg"]) * G
    m4 = f * (W4["out"] + e) + own * W4["out"]; arm = W4["foot"] * math.sin(math.radians(W4["low"]))
    mt = T["panels"] * (f * (T["over"] / 2 + e) + own * T["over"] / 2); ft = T["panels"] * (f + own)
    return dict(wind_per_panel=round(f), swing_arm=round(m4 * W4["end_share"] / arm), swing_one_end_gone=round(m4 / arm), leaf_arm=round(m4 * L4["share"] / L4["down"]), leaf_one_arm_gone=round(m4 / L4["down"]), tray_edge=round((mt / T["held"] + ft) * T["share"]), tray_tail=round(mt / T["held"] * T["share"]), tray_edge_one_rail_gone=round(mt / T["held"] + ft), tray4_edge=round((mt / T["held"] + ft) * 0.35), tray4_edge_one_rail_gone=round((mt / T["held"] + ft) * 0.583))      # four even rails; 0.583: worst of the other three when an end rail is gone


def shut(cp):
    """In and locked on the road, one hold open each time, N, and M8 inserts for 2.0. Leaf: five hinges and five locks, the neighbour of an open one takes half its share as well. Tray with four rails, two feet each, one foot open: the other takes the rail."""
    f = q(ROAD) * cp * PANEL["long"] * PANEL["wide"]; leaf_n = f / 2 * PANEL["outer"] / 4 * 1.5; rail = 2 * f * 0.35; m8 = lambda n: math.ceil(2 * n / INSERT_N)
    return dict(panel=round(f), swing_corner_one_open=round(f / 2), swing_inserts=m8(f / 2), leaf_lock_one_open=round(leaf_n), leaf_inserts=m8(leaf_n), tray4_foot_one_open=round(rail), tray4_inserts=m8(rail))


def limit(tips, factor=1.5): return round(tips / math.sqrt(factor), 1)                    # gust at which the unstrapped house still keeps SAF-17's 1.5 against tipping


def rows():
    r = [(f"{n} window, road, factor {c}", k, x) for n in WIN for c, cp in CP.items() for k, x in window(n, ROAD, cp).items()]
    r += [(f"{n} window, three latches, factor {c}", k, x) for n in WIN for c, cp in CP.items() for k, x in three(window(n, ROAD, cp)["latch_side_n"], WIN[n]["high"]).items()] + [("rear door, three latches", k, x) for k, x in dict(latch_side_n=round(door()), **three(door(), DOOR["high"])).items()] + [("rear door", "EI for 20 mm at a loose corner, N m2", round(FRAME_EI * three(door(), DOOR["high"])["loose_corner_mm"] / 20))]
    ei, kg = strips(); r += [("rear door, strips", k, x) for k, x in dict(ei=ei, kg=kg, **three(door(), DOOR["high"], ei)).items() if k in ("ei", "kg", "loose_corner_mm", "middle_open_bow_mm")]
    r += [("bar, three latches", f"{n}, N", release(f)) for n, f in (("calm", window("bed", 0, 0, 0)["latch_side_n"]), ("22 m/s", window("bed", 22, 1.7, 0)["latch_side_n"]), ("road, 1.7", window("bed", ROAD, 1.7)["latch_side_n"]))]
    r += [(f"{n} window, parked, 22 m/s, factor 1.7", k, x) for n in WIN for k, x in window(n, 22, 1.7, 0).items() if k in ("latch_side_n", "each_of_two_n")]
    r += [(f"{n} window's frame, factor {c}", k, x) for n in WIN for c, cp in CP.items() for k, x in leaf(n, window(n, ROAD, cp)["latch_side_n"]).items()] + [(f"{n} window, last millimetre by hand, N", "seals and spring", round(LEAF["seal_n_m"] * (WIN[n]["wide"] + WIN[n]["high"]) + LEAF["spring_n"] * LEAF["spring_arm"] / WIN[n]["wide"])) for n in WIN]
    r += [(f"bed window, catch, factor {c}", f"jerk after {g} mm, N", jerk(window("bed", ROAD, cp)["latch_side_n"], g)) for c, cp in CP.items() for g in (8, 100)] + [("panel frame", k, x) for k, x in frame_kg().items()]
    r += [(f"panel in, factor {c}", k, x) for c, cp in CP.items() for k, x in shut(cp).items()] + [(f"panel out, {v} m/s, factor {c}", k, x) for v in (10, 15, 22, 45) for c in (1.2, 2.0) for k, x in out(v, c).items()]
    return r + [(f"house with {k} out", f"keeps 1.5 up to, m/s, factor {c}, bare house tips at {b}", limit(t * b / BARE[0])) for k, ts in HOUSE.items() for c, t in zip((1.2, 2.0), ts) for b in BARE]


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
