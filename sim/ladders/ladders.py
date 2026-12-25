# SPDX-License-Identifier: GPL-3.0-or-later
"""Escape ladders at the bed windows and the bath window (SAF-40, SYS-011): a straight ladder that leans out from two pivots under the sill.
python sim/ladders/ladders.py [--write]     (seconds, plain Python; --write renews results.csv and ladder.svg)
CALCULATED by hand formulas, inputs with their source. Nothing is measured."""
import csv, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81; q = lambda v: 0.5 * 1.225 * v * v
PERSON = 150.0; HARD = 2.0; WORSE = 0.7                       # kg, asked; times weight for a hard step or a caught slip, ASSUMED; share on the worse side, ASSUMED
PULL = 0.3                                                    # sideways, in or out, of the same load, ASSUMED
# heights above the road, m: floor 0.837 and sills 1.390 and 0.860 over it, plan version 3 as drawn, gate2/interior-short d357b2d (before: 2.386 and 1.777)
WAY = {"bed": dict(sill=2.227, wall_end=1.706, length=2.31, below=0.10, kg=11.9)}      # made to measure since 05:20 UTC: glass-fibre tubes as rails, seven aluminium rungs that touch nothing metal; kg: rails 1.84 each metre, rungs 0.48
FIRST, STEP, BATHSTEP = 0.06, 0.32, 0.315                    # m along the rail: first rung below the pivot; from rung to rung, beds and bath
LONG = 0.15                                                   # m, the feet pull out of both rails by this much, one pin hole each: second setting for lower ground
DECK = 2.046                                                  # m above the road: top of the glued angle outside the deck floor, 1.209 in room measure; a plate must end above it
BATH = dict(sill=1.697, wall_end=0.70, length=1.40, below=0.16, off=0.18, legs=0.75, rows=0.60, rungs=5, upper=(0.1, 0.3), hook=0.200, bolts=8, kg_m=5.13, kg=dict(arms=1.0, holds=0.4, legs=0.5, post=1.1))      # hangs upright, two legs on the wall this far under the pivots; the same tubes, 1.40 m, arms and legs of glass fibre too, kg ASSUMED
REACH = {"small woman": 1.808, "middle woman": 1.945, "middle man": 2.106, "tall man": 2.260}      # m, standing grip height, 5th, 50th, 50th, 95th percentile, NC State tables, SOURCED
RULE = dict(wake=20.0, crawl=1.2 / 0.5, open=10.0, flap=3.0, climb=10.0, speed=0.3, jam=5.0, cross=2.146 / 0.5, limit=60.0)      # s and m/s: fire study's inputs; flap and reach: bed fire study; jam: s until somebody gives up on a stuck window, ASSUMED; cross: from one window to the other
QUICK = 5.0                                                                             # s, slowest single push in the bed fire study, ASSUMED
DRAW = dict(open=(3.0, 14.0), climb=(7.6, 13.0), slow_climb=(5.0, 30.0), speed=(0.15, 0.5))      # window and climb from bus trials in the dark, SOURCED in the bed fire study; slow climb and ladder: first fire study, ASSUMED
OUT = 0.35                                                    # m, a person's middle outside the rung they stand on: the most, for someone who leans back, ASSUMED
TOP = 0.05; OFF = 0.10                                        # m: rail above the pivot; pivot from the wall's face
ANGLE = (60.0, 75.5)                                          # degrees: flattest we accept, ASSUMED; the usual pitch of a leaning ladder, one out to four up
LABEL = 375 * 0.4536 * G                                      # N, label of the bought fibreglass ladder kept as fallback, Werner 7108-1; ours has no label at all
RAIL = dict(high=60.3, t=4.76, limit=207.0, E=11000.0)          # mm, square tube 2 3/8 x 3/16 in, a standard rail of a fixed-ladder maker (SOURCED); 207 MPa is BREAKING in bending lengthwise, coupons (30,000 psi, SOURCED for EXTREN); glass fibre does not yield first; E: lowest value of the same sheet, bending
ASK = 2.5                                                     # times to breaking for glass fibre, short load, ASSUMED
ALU = 215.0                                                   # MPa, yield, 6061-T6
RUNG = dict(od=31.75, wall=4.0, span=0.39, foot=0.10)        # aluminium tube between the rails; width of a foot, m; rails 0.45 apart, middle to middle, as the wall plates
FOOTTUBE = dict(high=44.45, t=6.35, pin=10.0, edge=40.0)      # pull-out foot, square tube 1 3/4 x 1/4 in inside the rail (50.8 clear), shimmed; pin, and its distance from the tube's end, mm. 0.25 m long: 0.10 stay in the rail when out; pushed in it must end below the lowest rung, whose tube crosses the rail
WET = dict(film=1e-4, salt=1.0, rain=0.01, volts=122.0, ask=24000.0)      # m; S/m of dirty salty water, about 6 g of salt a litre, and of rain; sea water has about 5; film and both ASSUMED; ask: electrical
BREAKS = dict(bearing=207.0, shear=31.0)                      # MPa, pultruded, from memory, ASSUMED
PLATE = dict(rows=0.120, bolts=4, insert=3000.0, edge=0.015)              # wall plate: distance between its two rows of M8, four in all; one insert in the shell, N, ASSUMED and untested
EDGE_KG = {"glued plates and solid strips, three windows": 3.0, "frame of two bars and two uprights at the bath": 3.2, "stiffer wall plates at two bed windows": 7.4}      # shell study; bath frame of glass fibre 50 x 16; bed plates 300 x 160 x 5 steel with folded edges instead of flat ones; ASSUMED
SHELL = dict(bed=2050.0, bed_low=1900.0, bath=1550.0)         # N a bolt, allowed pull, corrected by the shell study's reader 2026-12-25, passed on by the coordinator, never pulled: beds upper row; beds lower row on a plate 120 x 250; bath four bolts on 100 x 760 with the glass-fibre strip in the hole's edge (800 without it)
TONGUE = dict(wide=50.0, t=5.0, arm=8.0, limit=205.0)         # stainless hook tongue behind the plate, mm, MPa
WIND = dict(area=0.44, drag=1.5)                              # gate4/loading-plan, for 8 ft
FOOT = (0.30, 0.60, 0.004)                                    # m, aluminium plate under both rails (0.51 wide), and its thickness
POST = dict(od=38.0, wall=6.4, pull=1100.0, span=0.80)        # mm; two wall sockets this far apart, m; a hand that catches 150 kg pulls with up to 74% of body weight, SOURCED for a rung
KG = {"arms with pivots, steel in glass-fibre sleeves": 1.8, "two holds against lifting on each arm": 0.4, "foot plate, hinged": 2.2, "two pull-out feet with pins, collars on the rails": 1.3, "two pegs": 0.5, "post": 1.1, "board under the foot plate": 2.5}; WALL_KG = {"two wall plates, inserts, stiffening": 1.1, "two grab bars inside": 0.7, "two sockets for the post": 0.5}      # ASSUMED from sizes


def reach(way, long=False): return WAY[way]["length"] - TOP + (LONG if long else 0.0)      # pivot to foot, m


def lean(way, ground=0.0, long=False):
    """Angle in degrees and foot distance from the pivot, m; ground: how much higher (+) or lower the ground is. None if the ladder does not reach."""
    w = WAY[way]; free = reach(way, long); h = w["sill"] - w["below"] - ground
    return (round(math.degrees(math.asin(h / free)), 1), round(math.sqrt(free ** 2 - h ** 2), 2)) if h < free else None


def ground_range(way, long=False):
    """Ground lower / higher than the road by this much still gives an angle inside ANGLE, m."""
    w = WAY[way]; h = w["sill"] - w["below"]; free = reach(way, long); return tuple(round(h - free * math.sin(math.radians(a)), 2) for a in ANGLE[::-1])


def tape(way, long=False, sink=0.0):
    """What an owner measures: sill down to the ground where the foot will stand, least and most, m; sink: how far a wet lawn may give."""
    lo, hi = ground_range(way, long); return round(WAY[way]["sill"] - hi, 2), round(WAY[way]["sill"] - lo - sink, 2)


def last_step(way, ground=0.0, long=False):
    """Lowest rung above the ground, m; seven rungs, the first FIRST below the pivot, so that rung and pin do not share a hole."""
    return round((reach(way, long) - FIRST - 6 * STEP) * math.sin(math.radians(lean(way, ground, long)[0])), 2)


def pull_out():
    """Pull-out foot in the rail, worse side, hard step: bending where it leaves the rail, pin's bearing on two walls of the rail, tear-out behind the pin: MPa, MPa, times to breaking of the worst."""
    f = FOOTTUBE; z = tube(f["high"], f["t"])[1]; push = lowest_rung("bed", ANGLE[1])[1] * WORSE; b = lowest_rung("bed", ANGLE[0], True)[1] * WORSE * math.cos(math.radians(ANGLE[0])) * LONG * 1000 / z; bear = push / (f["pin"] * 2 * RAIL["t"]); tear = push / (4 * f["edge"] * RAIL["t"])
    return round(b), round(bear), round(min(RAIL["limit"] / b, BREAKS["bearing"] / bear, BREAKS["shear"] / tear), 1)


def foot_range():
    """Foot from the wall that is right in both settings, m."""
    d = [reach("bed", l) * math.cos(math.radians(a)) + OFF for l in (False, True) for a in ANGLE]; return round(max(d[1], d[3]), 2), round(min(d[0], d[2]), 2)


def upright_bed():
    """The other way for the beds: hung upright, legs on the wall just above its lower end; what each hook pulls and each leg pushes, N."""
    w = WAY["bed"]; arm = w["sill"] - w["below"] - w["wall_end"] - 0.05; return round(PERSON * G * HARD * WORSE * (OUT + BATH["off"]) / arm)


def pivots(way):
    """One wall plate, N. Person on the top rung, worse side: all weight on the pivots, none on the foot. Bolts: two rows; the upper row takes the pull of the weight's lever and the pull outward."""
    load = PERSON * G * HARD; v = load * WORSE; h = load * PULL * WORSE; row = v * OFF / PLATE["rows"] + h; pull = row / 2; shear = v / PLATE["bolts"]
    z = TONGUE["wide"] * TONGUE["t"] ** 2 / 6; return dict(load_n=round(load), down_n=round(v), out_or_in_n=round(h), upper_row_n=round(row), pull_per_bolt_n=round(pull), shear_per_bolt_n=round(shear), insert_factor=round(PLATE["insert"] / (pull + shear), 2), tongue_factor=round(TONGUE["limit"] / (row * TONGUE["arm"] / z), 1))


def bed_plate(t=5.0, high=80.0):
    """Upper half of a flat bed plate between its two bolts 250 mm apart, hook 100 mm from one: bending, MPa."""
    return round(pivots("bed")["upper_row_n"] * 100 * 150 / 250 / (high * t * t / 6))


def bath_bar(t=16.0, high=50.0):
    """Upper bar of the bath frame, simply on its outer bolts' side: largest bending under a hook between the bolts at 100 and 300 mm, MPa and times to breaking."""
    r, b = bath(), BATH; m = r["pull_per_bolt_n"] * (max(b["upper"]) - b["hook"]) * 1000; s = m / (high * t * t / 6); return round(s), round(RAIL["limit"] / s, 1)


def lower_row():
    """Beds: the holds pull a plate up when somebody on the lowest rung pushes along the wall and the foot slides: that uplift, and the pull on the harder bolt of the lower row, N."""
    up = lowest_rung("bed", ANGLE[1])[0] + shove(); return up, round(up * OFF / PLATE["rows"] * 0.6)


def edge():
    """Shell's simulation of an insert near the hole's edge, 2026-12-25, not reviewed, never pulled: each upper row's pull, N, against the figure for one bolt. Beds with the row's two bolts 250 mm apart, hook 100 mm from the inner one. Bath: four bolts 200 mm apart on one bar."""
    bed = pivots("bed")["upper_row_n"]; bath_bolt = bath()["pull_per_bolt_n"]
    return dict(bed_apart_n=round(bed * 0.6), bed_apart=round(SHELL["bed"] / (bed * 0.6), 2), bed_low=round(SHELL["bed_low"] / lower_row()[1], 2), bath_n=bath_bolt, bath=round(SHELL["bath"] / bath_bolt, 2))


def lever(way, angle, out=OUT):
    """Largest bending moment in the ladder per newton of person, m: rung at t from the pivot, person `out` metres outside it, foot on ice."""
    free = reach(way, True); c = math.cos(math.radians(angle)); return max((t * c + out) * (1 - t / free) for t in (i * free / 400 for i in range(400)))


def tube(high, wall):
    """Square tube: second moment, mm4, and section modulus, mm3."""
    i = (high ** 4 - (high - 2 * wall) ** 4) / 12; return i, i / (high / 2)


def bend(way, angle):
    """Bending in the worse rail with the hard step, MPa, and times to breaking; sag under 150 kg standing still, mm; the bought fallback: the same person against its 375 lb label at the usual pitch."""
    i = tube(RAIL["high"], RAIL["t"])[0] - 2 * RAIL["t"] * RUNG["od"] ** 3 / 12; z = i / (RAIL["high"] / 2); m = PERSON * G * lever(way, angle); hard = m * HARD * WORSE * 1000 / z; free = reach(way, True) * 1000; steep = ANGLE[1]
    return dict(rail_mpa=round(hard), rail_factor=round(RAIL["limit"] / hard, 1), all_on_one_rail_factor=round(RAIL["limit"] / hard * WORSE, 1), sag_mm=round(m * 1000 / 2 * free ** 2 / 12 / RAIL["E"] / i), fallback_share_of_label=round(m / (LABEL * lever(way, steep)), 2))


def rung():
    """Aluminium rung, ends free to turn, one foot in the middle, hard step: MPa and times to yield."""
    r = RUNG; z = math.pi * (r["od"] ** 4 - (r["od"] - 2 * r["wall"]) ** 4) / 32 / r["od"]; m = PERSON * G * HARD * (r["span"] / 4 - r["foot"] / 8) * 1000; return round(m / z), round(ALU / (m / z), 1)


def leak(length, tubes=2, water="salt", high=None):
    """Ohm along a wet film on the outside of that many tubes, m of length."""
    return length / (WET[water] * WET["film"] * tubes * 4 * (high or RAIL["high"]) / 1000)


def shock(length, tubes=2, water="salt"):
    """mA through somebody who stands on wet ground and holds the tubes this far from live metal; 1,000 ohm for the body."""
    return round(1000 * WET["volts"] / (leak(length, tubes, water) + 1000), 1)


def side_wind(v, wide=0.45):
    """Empty 8 ft ladder, wind along the wall, foot free: everything ends in the two pivots. Up or down, and in or out, per pivot, N."""
    f = q(v) * WIND["area"] * WIND["drag"]; h = WAY["bed"]["sill"] - WAY["bed"]["below"]; own = WAY["bed"]["kg"] * G / 4
    return dict(force_n=round(f), lifts_n=round(f * h / 2 / wide - own), pulls_n=round(f * lean("bed")[1] / 2 / wide), side_n=round(f))


def hanging():
    """The same ladder hung upright on hooks that cannot turn, climber 0.35 m outside the rungs, 0.18 m from the wall, no legs on the wall: moment in the two hooks, N m, against ours."""
    load = PERSON * G * HARD; return round(load * (OUT + 0.18)), round(load * OFF)


def lowest_rung(way, angle=None, long=False):
    """Person on the lowest rung, past the foot: the ladder tips about its foot and pulls the worse pivot up; and the foot's push on the ground, N."""
    free = reach(way, long); a = math.radians(angle or lean(way)[0]); d = free * math.cos(a); x = d - 0.28 * math.cos(a) + OUT; load = PERSON * G * HARD; return round(load * (x / d - 1) * WORSE), round(load * x / d)


def shove(way="bed", wide=0.45):
    """The same person pushes along the wall, 1.9 m below the pivots, on the lowest rung, foot not held: one pivot up, one down, N."""
    return round(PERSON * G * HARD * PULL * 1.9 / wide)


def plate_mpa():
    """Foot plate, foot in the middle of its short side: ground pushes the two halves up."""
    push = lowest_rung("bed", ANGLE[1])[1] / (FOOT[0] * FOOT[1]); return round(push * (FOOT[0] / 2) ** 2 / 2 / (FOOT[2] ** 2 / 6) / 1e6)


def post_factor():
    d, w = POST["od"], POST["wall"]; z = math.pi * (d ** 4 - (d - 2 * w) ** 4) / (32 * d); return round(RAIL["limit"] / (POST["pull"] * POST["span"] / 4 * 1000 / z), 1)


def sinks(way, by, long=False):
    """The foot comes this much nearer to the house when it sinks by that much, m; or it hangs free."""
    new = lean(way, -by, long); return round(lean(way, 0.0, long)[1] - new[1], 2) if new else "hangs"


def drop(sill): return {k: round(max(0.0, sill - r), 2) for k, r in REACH.items()}      # m under the feet of somebody who hangs from the sill at full length


def bath():
    """Upright ladder on hooks and two legs: weight, and forces for the hard step on the worse side, N. The climber's lever is held by the hooks pulling out and the legs pushing in."""
    b = BATH; load = PERSON * G * HARD; out = load * (OUT + b["off"]) / b["legs"] * WORSE; v = load * WORSE; row = v * b["off"] / b["rows"] + out + v * PULL; both = row / WORSE; tilt = both * (2 * WORSE - 1) * b["hook"]; pull = both / 4 + tilt * max(b["upper"]) / (2 * sum(x * x for x in b["upper"])); shear = load / b["bolts"]      # one stiff bar over both hooks, four bolts in the upper row at these places each side of the middle
   
    return dict(pull_per_bolt_n=round(pull), kg=round(b["length"] * b["kg_m"] + sum(b["kg"].values()), 1), down_n=round(v), out_n=round(out), leg_pushes_n=round(out), insert_factor=round(PLATE["insert"] / (pull + shear), 2), lowest_rung_m=round(b["sill"] - b["below"] - (FIRST + (b["rungs"] - 1) * BATHSTEP), 2), lowest_end_m=round(b["sill"] - b["below"] - b["length"] + TOP, 2))


def seconds(jammed=False, together=False, quick=False, helped=False, r=RULE):
    """From the alarm until the second person's head is out / until they stand on the ground. Each goes to their own window. jammed: one gives up and crosses over, and waits there for the other. together: the second starts when the first stands on the ladder.
    helped: two people by one window, the first needs help (three times the climb, twice the ladder), the helper follows."""
    down = WAY["bed"]["sill"] / r["speed"]; ready = r["wake"] + r["crawl"] + r["flap"]; first = ready + (QUICK if quick else r["open"]) + r["climb"] * (3 if helped else 1); down1 = down * (2 if helped else 1)
    if not (jammed or helped): return first, first + down
    here = ready + r["jam"] + r["cross"] if jammed else 0; head = max(here, first + (0 if together else down1)) + r["climb"]; return head, head + down


def share(climb="climb", n=20000):
    """Each at their own window, both drawn apart: share of mixes with both on the ground in time, %. Shares of guesses, not chances."""
    import random
    g = random.Random(50); lo, hi = DRAW["open"]; one = lambda: RULE["wake"] + RULE["crawl"] + RULE["flap"] + lo * (hi / lo) ** g.random() + g.uniform(*DRAW[climb]) + WAY["bed"]["sill"] / g.uniform(*DRAW["speed"]) <= RULE["limit"]
    return round(100 * sum(one() and one() for _ in range(n)) / n)


CASES = {"each at their own window": {}, "one jammed, one after the other": dict(jammed=True), "one jammed, both on the ladder": dict(jammed=True, together=True), "one needs help, helper after them": dict(helped=True), "one needs help, both on the ladder": dict(helped=True, together=True)}


def slide_slope(way): return round(90 - lean(way)[0], 1)       # degrees: the foot moves on a circle about the pivot; only ground that falls towards the house more steeply than this lets it slip in


# length of glass fibre in between, m, metal rungs taken off; tubes side by side
PLACES = (("bed ladder, hooks to the ground", 1.88, 2), ("bed ladder, hooks to a hand 1.5 m up", 0.60, 2), ("bath ladder, wall to a hand on the rail, over two arms and two legs", 0.18, 4), ("door steps, hook to a hand on the rail, over 0.5 m of two side pieces", 0.50, 2))


def rows():
    r = [(w, "angle and foot distance on level ground", " / ".join(map(str, lean(w)))) for w in WAY] + [(w, "ground lower and higher that still works, m", " / ".join(map(str, ground_range(w)))) for w in WAY] + [(w, "ground falling to the house that lets the foot slip, degrees", slide_slope(w)) for w in WAY]
    r += [(f"bed, feet {'out' if l else 'in'}", "sill to ground, least / most / most on a wet lawn, m", " / ".join(f"{x:.2f}" for x in (*tape("bed", l), tape("bed", l, 0.05)[1]))) for l in (False, True)]
    r += [(f"bed, ground {g:+.2f} m, feet {'out' if l else 'in'}", "angle / foot from the pivot / last step, m", " / ".join(map(str, (*lean("bed", g, l), last_step("bed", g, l))))) for g, l in ((0.15, False), (0.0, False), (-0.15, True), (-0.20, True))]
    r += [("bed", "foot from the wall, right in both settings, m", " / ".join(f"{x:.2f}" for x in foot_range())), ("bed", "foot sinks until the ladder hangs: feet in on level ground / feet out at the wet limit, m", f"{reach('bed') - 2.127:.2f} / {reach('bed', True) - tape('bed', True, 0.05)[1] + 0.10:.2f}"), ("bed", "one foot out, one in: tilt sideways, degrees", round(math.degrees(math.asin(LONG / 0.45))))]
    r += [("inserts at the hole's edge", k, x) for k, x in edge().items()] + [("bed plate, flat, 5 / 8 / 10 mm", "bending, MPa", " / ".join(str(bed_plate(t)) for t in (5., 8., 10.))), ("bath frame, upper bar", "bending, MPa / times to breaking", " / ".join(map(str, bath_bar()))), ("bed, foot slides", "plate pulled up / harder bolt of the lower row, N", " / ".join(map(str, lower_row())))]
    r += [("rung", "bending, MPa / times to yield", " / ".join(map(str, rung())))] + [(f"{n}", "ohm in dirty salty water / in rain; mA through a person at 122 V", f"{leak(l, k):,.0f} / {leak(l, k, 'rain'):,.0f}; {shock(l, k)} / {shock(l, k, 'rain')}") for n, l, k in PLACES]
    r += [("pull-out foot", "bending / pin bearing, MPa / times to breaking", " / ".join(map(str, pull_out()))), ("beds, upright instead", "each hook pulls, each leg pushes, N", upright_bed()), ("bed, wall plate", "lower edge above the deck's angle, m", round(WAY["bed"]["sill"] - WAY["bed"]["below"] - PLATE["rows"] / 2 - PLATE["edge"] - DECK, 3))]
    r += [(f"person of {p} kg", "worse plate down / worst rail at 60 degrees, N and MPa", f"{pivots('bed')['down_n'] * p / PERSON:.0f} / {bend('bed', ANGLE[0])['rail_mpa'] * p / PERSON:.0f}") for p in (45, 150)]
    r += [("wall plate", k, x) for k, x in pivots("bed").items()] + [(f"{w}, rails at {a} degrees", k, x) for w in WAY for a in (ANGLE[0], lean(w)[0]) for k, x in bend(w, a).items()]
    r += [(f"empty, {v} m/s along the wall", k, x) for v in (22, 45) for k, x in side_wind(v).items()] + [("hung stiffly / pivots", "moment on both, N m", " / ".join(map(str, hanging())))]
    r += [(f"{w}, {n}", "person on the lowest rung lifts one pivot with / foot pushes, N", " / ".join(map(str, lowest_rung(w, a)))) for w in WAY for n, a in (("level", None), ("steepest", ANGLE[1]))] + [("bed", "person pushes along the wall, foot not held, one pivot up, N", shove()), ("foot plate", "bending, MPa", plate_mpa()), ("post", "factor", post_factor())] + [(w, f"foot sinks {round(1000 * b)} mm: comes in by, m", sinks(w, b)) for w in WAY for b in (0.05, 0.10, 0.20)] + [("foot plate", "pressure on the ground, kPa", round(lowest_rung("bed", ANGLE[1])[1] / (FOOT[0] * FOOT[1]) / 1000))]
    aboard = {w: round(WAY[w]["kg"] + sum(KG.values()), 1) for w in WAY}; r += [("bath, upright", k, x) for k, x in bath().items()] + [(f"hang from the {n} sill", f"drop, {k}, m", x) for n, z in (("bed", WAY["bed"]["sill"]), ("bath", BATH["sill"])) for k, x in drop(z).items()]
    r += [(n, f"head out / on the ground, s, {w}", " / ".join(f"{t:.0f}" for t in seconds(quick=q, **c))) for n, c in CASES.items() for w, q in (("window 10 s", False), ("window 5 s", True))] + [("each at their own window", f"mixes in time, {c}, %", share(c)) for c in ("climb", "slow_climb")]
    return r + [(w, "in the truck, kg", x) for w, x in aboard.items()] + [("each window", "in the wall, kg", round(sum(WALL_KG.values()), 1)), ("three windows", "truck / house, kg", f"{2 * (WAY['bed']['kg'] + sum(KG.values())) + bath()['kg']:.1f} / {3 * sum(WALL_KG.values()) + sum(EDGE_KG.values()):.1f}")]


def svg():
    """Side view of bed and bath window with the ladder, 1:10 in mm on the page."""
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -40 520 385" font-family="sans-serif" font-size="9"><rect y="-40" width="520" height="385" fill="#fff"/>']; Y = lambda z: 300 - 100 * z
    line = lambda x1, z1, x2, z2, c="#222", w=1, d="": o.append(f'<line x1="{x1:.1f}" y1="{Y(z1):.1f}" x2="{x2:.1f}" y2="{Y(z2):.1f}" stroke="{c}" stroke-width="{w}" {d}/>'); text = lambda x, z, s, a="start": o.append(f'<text x="{x:.1f}" y="{Y(z):.1f}" text-anchor="{a}">{s}</text>')
    for x0, w in ((60, "bed"),):
        W = WAY[w]; a, d = lean(w); top = W["sill"] + 0.45; o.append(f'<rect x="{x0 - 14}" y="{Y(W["sill"]):.1f}" width="14" height="{100 * (W["sill"] - W["wall_end"]):.1f}" fill="#cfd8dc" stroke="#222"/>'); line(x0 - 14, W["sill"], x0 - 14, top, d='stroke-dasharray="4 3"'); line(x0, W["sill"], x0, top, d='stroke-dasharray="4 3"')
        line(x0 - 20, W["sill"] + 0.1, x0 - 20, W["sill"] + 0.5, "#c62828", 3); px, pz = x0 + 100 * OFF, W["sill"] - W["below"]; c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); free = W["length"] - TOP
        line(x0, pz, px, pz, "#c62828", 3); line(px - 100 * TOP * c, pz + TOP * s, px + 100 * d, 0, "#1565c0", 3); o.append(f'<circle cx="{px:.1f}" cy="{Y(pz):.1f}" r="3" fill="#c62828"/>')
        line(px, W["sill"] - 0.05, px, W["sill"] + 0.9, "#c62828", 2); line(x0, W["sill"], px, W["sill"], "#c62828", 1); line(x0, W["sill"] + 0.8, px, W["sill"] + 0.8, "#c62828", 1); n = FIRST
        while n < free - 0.1: x, z = px + 100 * n * c, pz - n * s; o.append(f'<circle cx="{x:.1f}" cy="{Y(z):.1f}" r="2.4" fill="#fff" stroke="#1565c0"/>'); n += STEP
        line(px + 100 * d - 15, 0, px + 100 * d + 15, 0, "#c62828", 4); text(px + 6, W["sill"] + 0.05, f"sill {W['sill']:.2f} m"); text(px + 100 * d - 10, -0.14, f"foot {d + OFF:.2f} m from the wall"); text(px + 60 * d + 14, pz * 0.45, f"{a:.0f}°"); text(x0 - 26, W["sill"] + 0.3, "bar", "end"); text(x0 - 40, 3.3, f"{w.capitalize()} window")
    x0 = 340; b = BATH; px, pz = x0 + 100 * b["off"], b["sill"] - b["below"]; end = pz + TOP - b["length"]; o.append(f'<rect x="{x0 - 14}" y="{Y(b["sill"]):.1f}" width="14" height="{100 * (b["sill"] - b["wall_end"]):.1f}" fill="#cfd8dc" stroke="#222"/>')
    for x in (x0 - 14, x0): line(x, b["sill"], x, b["sill"] + 0.45, d='stroke-dasharray="4 3"')
    line(x0 - 20, b["sill"] + 0.1, x0 - 20, b["sill"] + 0.5, "#c62828", 3); line(x0 + 10, b["sill"] - 0.05, x0 + 10, b["sill"] + 0.9, "#c62828", 2); line(x0, b["sill"], x0 + 10, b["sill"], "#c62828", 1); line(x0, b["sill"] + 0.8, x0 + 10, b["sill"] + 0.8, "#c62828", 1); line(px, pz + TOP, px, end, "#1565c0", 3); line(x0, pz, px, pz, "#c62828", 3); line(x0, pz - b["legs"], px, pz - b["legs"], "#c62828", 3)
    for n in range(b["rungs"]): o.append(f'<circle cx="{px:.1f}" cy="{Y(pz - FIRST - BATHSTEP * n):.1f}" r="2.4" fill="#fff" stroke="#1565c0"/>')
    for z in (b["sill"] - 0.035, b["sill"] - 0.035 - b["rows"]): o.append(f'<rect x="{x0 - 3}" y="{Y(z + 0.025):.1f}" width="4.6" height="5" fill="#c62828"/>')      # the two bars with their bolt rows
    text(px + 8, b["sill"] + 0.05, f"sill {b['sill']:.2f} m"); text(px + 8, end - 0.02, f"ends {end:.2f} m above the ground"); text(px + 8, pz - b["legs"] + 0.05, "leg on the wall"); text(x0 - 26, b["sill"] + 0.3, "bar", "end"); text(x0 - 40, 3.3, "Bath window")
    line(5, 0, 515, 0, "#5d4037", 1.5); text(5, -0.24, "Side view, not a build drawing. Rung places ASSUMED. Blue: glass-fibre ladder."); text(5, -0.35, "Red: our parts (grab bar inside, arm with pivot, post on the wall beside the window, foot plate)."); return "\n".join(o + ["</svg>", ""])


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
        (HERE / "ladder.svg").write_text(svg(), encoding="utf-8", newline="\n")
