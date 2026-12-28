#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Garden after house draft 12: places and sums of the 25 L feed tank in the rear corner, the floor tray with its leak tape, the root tray's lip and room, the catch tray, and the weight line by line (reports/gate-3/garden-draft12.md).   python garden/feed_tank.py
mm; x from the front wall, y from the sun wall, z over the lower floor. CALCULATED from ASSUMED sizes unless a line says otherwise. feed_tank_fit.py tries the places in the 3D model."""
from math import pi, radians, sin, sqrt, tan
import rack
G, PE, AL = 9.81, .94e-6, 2.7e-6                                                # m/s2; kg per mm3 of polyethylene (from memory) and aluminium

# 1. Feed tank T-501, upright in the rear corner over the water bay, beside the dosing machine
TANK = {"box": (4423, 4633, 10, 230, 923, 1580), "wall": 5}                    # stands flat on its spill pan; walls and floor 5, an opaque lid in two halves lies on the rim; 10 off the sun wall, for bolt heads and straps
PAN = (4419, 4635, 9, 231, 922, 954)                                            # spill pan of 1 mm aluminium, rim 30, outlet of its own into the down pipe
# stand, second version (DEC-079): hangs on both walls, nothing of it below z 880. The pan lies on a ledge at the sun wall and on a front rail; the rail ends in a plate on the rear wall and hangs at its other end on a flat tie to the sun wall
RAIL = (4419, 4673, 221, 241, 902, 922)                                         # square tube 20 x 1.5, welded to its plate
PLATE = (4673, 4676, 211, 251, 872, 952)                                        # on the rear wall, two bolts above each other at y 231, z 887 and 937, bushes in a plate behind the skin (shell, DEC-083)
LEDGE = [(4419, 4635, 1, 4, 897, 922), (4419, 4635, 4, 14, 919, 922)]           # angle 25 x 13 x 3, four bolts
CROSS = [(4490, 4505, 14, 221, 907, 922), (4565, 4580, 14, 221, 907, 922)]      # two square tubes 15 x 1.5 from ledge to rail, under the pan's floor; ledge, tubes, rail, strut and plate are ONE welded frame, so that the pan can never slip off the rail; slots in the plate take up the building's error
STRUT = (4416, 4419, 1, 241, 902, 922)                                          # flat bar 20 x 3 from the ledge's end to the rail's end: takes the push of the tie
TIE = [(4417, 231, 912), (4417, 6, 1250)]                                       # flat bar 20 x 2 on edge, 5 from the tank's side; tab on the wall, bolts at x 4,427, z 1,225 and 1,275
TAB = (4417, 4437, 1, 3, 1210, 1290)
STRAPS = (1020, 1160, 1350)                                                     # z of three straps round the tank; screwed to the sun wall behind it at x 4,445 and 4,610, flat heads, 5 are free there; buckle in front
DOWN = [(4452, 36, 922), (4452, 36, 885), (4431, 50, 862), (4431, 101, 845), (4431, 101, 548), (4470, 101, 536), (4470, 101, 446), (4515, 101, 400), (4515, 101, 210), (4515, 122, 180), (4515, 122, 112), (4556, 122, 88), (4556, 122, -60)]      # down pipe 22 outside, 19 inside, for overflow, spill pan and both drain valves: through the frost drains' hole of 60 at 4,560/110, ends under every frost valve's mouth
FLAP = (4448, 4492, 79, 123, 450, 530)                                          # dry flap in it, as in the rooms unit's drain: keeps cold air and insects out, opens under a few mm of water
OVER = [(4452, 36, 1547), (4452, 36, 924)]                                      # standpipe of the overflow in the corner at the sun wall, 22 outside, in two pieces with a push coupling; beside the pressure tank's round, straight into the down pipe; basket of mesh round its top
HIGH = (4492, 36, 1552)                                                         # x, y, z at which the high float LS502 opens: 5 over the overflow's edge, close beside the standpipe, so that a lean moves it by less than 1
COLLAR = 20                                                                     # radius of the sealed collars at both holes in the floor of tank and pan
HOLES = [(4452, 36), (4452, 202)]                                               # overflow; drain
FROST = [(4540, 90), (4600, 150), (4560, 170)]                                # DV-102, 104, 106 of plumbing: bodies 24 round, z 40 to 90, ASSUMED
DRAIN = (4418, 4444, 182, 208, 834, 876)                                        # hand valve HV-106 of 12 bore, its handle toward the aisle; joins the down pipe at z 790. The pan's own outlet, 12, joins there too
FEEDDRAIN = (4330, 4356, 85, 111, 838, 880)                                     # hand valve HV-107 at the feed line's lowest point, 16 over the machine's shut-off valve: empties filter, lamp and line, air comes in at VB-501
TAILS = [(4452, 202, 921), (4452, 202, 908), (4431, 195, 896), (4431, 195, 877)], [(4431, 195, 833), (4431, 195, 808), (4431, 101, 790)], [(4343, 46, 897), (4343, 98, 890), (4343, 98, 881)], [(4343, 98, 837), (4343, 98, 828), (4343, 150, 823), (4431, 150, 806)]
SWITCH = (4420, 4442, 160, 181, 840, 870), (4307, 4329, 87, 109, 844, 874)      # end switches of HV-106, behind it, and HV-107, beside it, in series on wire HV6: "shut" only with the handle fully shut; signal current only
# what has to stay free for hands and parts, x, y, z (plumbing, 2026-12-28)
FREE = {"way to the rooms unit's funnel": (4392, 4465, 85, 320, 100, 205), "pump P-101 comes out forward": (4422, 4528, 118, 320, 215, 445), "bowl and body of filter F-101 come out forward": (4529, 4651, 93, 320, 118, 457), "pressure tank AC-101 comes out forward, from its widest line on": (4444, 4650, 75, 320, 560, 895), "hand to HV-106, 90 x 100": (4387, 4477, 218, 340, 800, 900), "hand to HV-107, 90 x 100": (4286, 4376, 113, 340, 834, 934), "filter F-501 comes out forward": (4308, 4378, 81, 300, 1290, 1490), "tank vent (plumbing)": (4378, 4410, 88, 120, 260, 1720)}
FEED = {"pump P-501": (4225, 4305, 5, 105, 1580, 1760), "air inlet VB-501": (4320, 4370, 15, 65, 1710, 1770), "filter F-501": (4308, 4378, 5, 80, 1290, 1490), "lamp UV-501": (4313, 4373, 5, 65, 1040, 1220), "hand valve HV-105": (4418, 4453, 4, 36, 1670, 1720), "top-up valve XV-104": (4456, 4511, 4, 44, 1665, 1725)}
LINES = {"suction": [(4500, 180, 936), (4500, 180, 1636), (4306, 180, 1646), (4306, 106, 1650)], "feed": [(4306, 40, 1700), (4343, 40, 1700), (4343, 40, 1495)], "link": [(4343, 40, 1289), (4343, 40, 1221)], "last piece": [(4343, 40, 1039), (4343, 40, 881)], "top-up": [(4400, 20, 1684), (4500, 20, 1690), (4500, 70, 1690), (4500, 70, 1640)]}      # the pump stands over the water and the suction line only climbs to it; behind it everything falls, so one valve empties it; an air inlet valve at the top of the feed line. So neither a torn suction hose nor a torn feed hose lets the tank run out by itself. The top-up branch falls 6% back to the riser
SUCK = 8                                                                        # mm from the tank's floor to the strainer's slots; as much water again before it draws air (ASSUMED)
STOP, START, EDGE = 25.0, 24.0, 26.0                                           # L: top-up shuts; a batch may begin; overflow edge
BATCH = 22.5                                                                    # L that a delivery of 20 L draws, SIMULATED (garden-interfaces.md)


def prime(l_min=5.0, part=.5): d = 10; w = LINES["suction"]; litres = pi * d * d / 4 * sum(sqrt(sum((a - b) ** 2 for a, b in zip(p, q))) for p, q in zip(w, w[1:])) / 1e6; return dict(suction_litres=round(litres, 2), primes_s=round(litres / (l_min * part) * 60, 1))      # a diaphragm pump on air at half its flow, ASSUMED; the machine waits 8 s


def hang(f):
    """Rail, tie, strut and plate under f newtons on the pan, half of it on the rail."""
    q = f / 2; span = RAIL[1] - TIE[0][0]; end = q / 2; dy, dz = TIE[0][1] - TIE[1][1], TIE[1][2] - TIE[0][2]; z20 = (20 ** 4 - 17 ** 4) / 12 / 10; pull = end * sqrt(dy ** 2 + dz ** 2) / dz; push = end * dy / dz; euler = pi ** 2 * 69000 * (20 * 3 ** 3 / 12) / (STRUT[3] - STRUT[2]) ** 2
    return dict(rail_mpa=round(q * span / 8 / z20), tie_n=round(pull), tie_mpa=round(pull / ((20 - 7) * 2), 1), wall_down_n=round(end), wall_out_n=round(push), strut_n=round(push), strut_buckles_n=round(euler), rear_plate_n=round(end), tie_gone_nm=round(q / 4.5 * (RAIL[1] - (TANK["box"][0] + TANK["box"][1]) / 2) / 1000, 1))


def tank():
    x0, x1, y0, y1, z0, z1 = TANK["box"]; w = TANK["wall"]; a = (x1 - x0 - 2 * w) * (y1 - y0 - 2 * w); high = z1 - z0 - w; z = lambda l: round(z0 + w + l * 1e6 / a)
    shell = ((x1 - x0) * (y1 - y0) * 2 + 2 * (x1 - x0 + y1 - y0) * (z1 - z0)) * w * PE; full = EDGE + shell; b = (y1 - y0) - 2 * w; p = 1e-9 * 1000 * G * EDGE * 1e6 / a * 1e0      # N/mm2 at the floor
    bend = lambda b, e: .0284 * p * b ** 4 / (e * w ** 3)                         # clamped strip between the edges, middle, all at the floor's pressure
    dead = 2 * SUCK * a / 1e6; f = full * G * 3 * 1.5; z15 = (15 ** 4 - 12 ** 4) / 12 / 7.5; m = .4 * 207 / 8 / z15      # the two tubes under the pan, .4 of all on each, ASSUMED; the pan's rims take the rest
    return dict(litres_to_the_rim=round(a * high / 1e6, 1), z_start=z(START), z_stop=z(STOP), z_edge=z(EDGE), cannot_be_drawn=round(dead, 2), left_after_a_batch=round(START - dead - BATCH, 1), shell_kg=round(shell, 2), bulge_mm=round(bend(b, 800) / 2, 1), bulge_in_years_mm=round(bend(b, 300) / 2, 1), wall_mpa=round(.5 * p * (b / w) ** 2, 1),      # bulge halved for the three straps, ASSUMED: a filled trial decides
                full_kg=round(full, 1), tube_mpa_road_full=round(f * m), tube_mpa_standing=round(full * G * m), **hang(f), ledge_screw_n=round(f / 2 / 2), top_under_fan_mm=1870 - (z1 + 3))


def pipe_flow(head, d=19): return .6 * pi * d * d / 4 * sqrt(2 * G * 1000 * head) * 60e-6      # L/min through an opening under a head in mm
def overflow(): mesh = pi * 40 * 25 * .5; return dict(basket_times_the_pipe=round(mesh / (pi * 19 ** 2 / 4), 1), comes_l_min=6.7, head_mm=round((6.7 / (pipe_flow(1))) ** 2, 1), to_rim_mm=TANK["box"][5] - tank()["z_edge"], empties_min=round(sum(1 / pipe_flow(h * 23.1 + 60, 12) for h in range(0, 26)), 1))      # 23.1 mm a litre


def weir(l_min): return round(1000 * (l_min / 60000 / (1.84 * pi * .019)) ** (2 / 3), 1)      # mm of water over the free edge of the standpipe, the basket's own loss left out
def hitch(kg=7.5, a=(240, 0), b=4470, pin=-2437, axle=3193): return round(kg * (a[0] - b) / (axle - pin), 1)      # kg less on the hitch; 7.5 kg: tank, pump, filter, lamp in water/parts.yaml


# 2. Floor tray under the garden: one welded sheet, turned up all round
TRAY = {"x": (1603, 3150), "y": (2, 801), "front": (1655, 3095, 846), "wheel": (2292, 253), "rim": 100, "t": .75}      # front: between the glass front's foot angles the tray reaches y 846, under the beam and round the middle foot. Along the sun wall it lies over the floor's inside angle (y 0 to 40, x to 2,293), 2 higher
TANKS = [(1612, 1782, 8, 748, 8), (1796, 1966, 8, 748, 8), (1978, 2150, 258, 755, 16)]      # garden tanks as drawn: x, y, height of the floor
SLEEVES = [(2440, 660, 30), (2440, 480, 24)]                                    # drinking tank's drains go through in sleeves as high as the rim
ENDS = 115                                                                      # overflows 3541 to 3543 and hose 3560 end here instead of 60, over the full tray's water
NEED = 45                                                                       # L, garden-interfaces.md
TAPE = [(1610, 795), (1610, 46), (2285, 46)], [(1660, 838), (3090, 838)], [(3142, 260), (3142, 790)]      # leak tape on the tray, x, y: along the front, along the front end and beside side wall 1


def cells(step=5):
    x0, x1 = TRAY["x"]; y0, y1 = TRAY["y"]; fx0, fx1, fy = TRAY["front"]; wx, wy = TRAY["wheel"]
    for x in range(x0, x1, step):
        for y in range(y0, fy if fx0 <= x < fx1 else y1, step):
            if not (x >= wx and y < wy): yield x + step / 2, y + step / 2, next((z for a, b, c, d, z in TANKS if a <= x < b and c <= y < d), 1e9)


def litres(rim, lean=1.0, step=5):
    """The least the tray holds with the house lean degrees out of level along and across, before water passes the rim at any edge."""
    k = tan(radians(lean)); C = list(cells(step)); worst = 1e9
    for sx in (-1, 1):
        for sy in (-1, 1):
            low = lambda x, y: k * (sx * x + sy * y); top = min(low(x, y) for x, y, _ in C) + rim; worst = min(worst, sum(min(max(top - low(x, y), 0), z) for x, y, z in C) * step * step / 1e6)
    return round(worst, 1)


def tray():
    x0, x1 = TRAY["x"]; y0, y1 = TRAY["y"]; fx0, fx1, fy = TRAY["front"]; wx, wy = TRAY["wheel"]; a = (x1 - x0) * (y1 - y0) + (fx1 - fx0) * (fy - y1) - (x1 - wx) * (wy - y0); u = 2 * (x1 - x0 + fy - y0); kg = (a + u * TRAY["rim"]) * TRAY["t"] * PE
    return dict(area_m2=round(a / 1e6, 2), round_mm=u, sheet_kg=round(kg, 2), front_angle_kg=round((2600 - fx0) * (TRAY["rim"] + 15) * .8 * AL, 2), level=litres(TRAY["rim"], 0), one_degree=litres(TRAY["rim"], 1), one_and_a_half=litres(TRAY["rim"], 1.5), three_percent=litres(TRAY["rim"], 1.72), rim_35=litres(35, 0))


# 3. Root tray: 3 mm to the rear, its lip folded down
SHIFT = 3                                                                       # everything of the root tray: pan, liner, bar, ribs, packers, spout, baskets, both outlets' heads
LEAF_END, REAR_POST = 2118.0, 3104.6                                            # drawn: leaf pan's rear face; rack's rear uprights and tie
PAN_AS_DRAWN = (2119.4, 3097.2)                                                 # drawn: the leaning pan from end to end
LIP = {"x": (2128, 2208), "y": (802, 803), "z": (535, 600)}                     # sheet of 1 at the spout, turned straight down between front rail (y 800) and beam (y 806)


def room(): a, b = PAN_AS_DRAWN; return round(a + SHIFT - LEAF_END, 1), round(REAR_POST - b - SHIFT, 1)
def film(l_min=3, wide=80): q = l_min * 1e6 / 60 / wide; return dict(film_mm=round((3 * 1.0 * q / 9810) ** (1 / 3), 1), brim_m_s=round((q * 9810) ** (1 / 3) / 1000, 2))      # mm2/s; water that runs down the lip


# 4. Catch tray under the rinse bag
BAG, CATCH = (2790, 3110, 250, 550), (2775, 3122, 235, 565, 1655, 1690)
HOSE = {"x": 3142, "y": 560, "r": 9.5, "way": [(3084, 549, 1655), (3084, 549, 1630), (3142, 560, 1600), (3142, 560, 500), (3128, 560, 440), (3128, 560, ENDS)]}                                          # 16 inside, 19 outside, thin wall
def catch(): x0, x1, y0, y1, z0, z1 = CATCH; return dict(past_the_bag=(BAG[0] - x0, x1 - BAG[1]), to_the_hose=round(HOSE["x"] - HOSE["r"] - x1, 1), litres=round((x1 - x0 - 4) * (y1 - y0 - 4) * 33 / 1e6, 1), kg=round(((x1 - x0) * (y1 - y0) + 2 * (x1 - x0 + y1 - y0) * (z1 - z0)) * 2 * PE + 1.75 * pi * 17.5 * 1.5 * 1.2e-3, 2))


# 5. Weight against house draft 12, kg
def weight():
    """In; out for certain, from lines the garden summed itself; out likely, plumbing's drains, which the weight list names nowhere by themselves; out if the list ever held it."""
    f, c = tray(), catch(); bar = lambda b: (b[1] - b[0]) * (b[3] - b[2]) * (b[5] - b[4]) * AL; stand = (RAIL[1] - RAIL[0]) * 4 * 18.5 * 1.5 * AL + sum(bar(b) for b in [PLATE, TAB, STRUT, *LEDGE]) + 2 * 207 * 4 * 13.5 * 1.5 * AL + 430 * 20 * 2 * AL + 7 * .02      # seven bolts; bushes and plates in the wall are shell's
    # leak tape and the feed tank's spill pan stand in water/parts.yaml already ("leak sensors, drip pans, ... spill pan of the feed tank: 5.0"); tank, pump, filter and lamp too (7.5)
    inn = {"floor tray, sheet welded": f["sheet_kg"], "its front angle, x 1,655 to 2,600": f["front_angle_kg"], "seals at its bolts, two sleeves": .35, "hand pump with flat foot and hose": .50, "feed tank's stand: rail, plate, ledge, two tubes, strut, tie, seven bolts": round(stand, 2), "three straps, six screws": .22, "down pipe, overflow, collars": .25, "dry flap, insect screen": .08, "suction and feed line, air inlet valve, hand valve HV-107, plug": .42, "root tray: lip folded down, four soft pads": .04}
    sure = {"rack: liners 1.0 mm instead of 1.59 (rack.py: 98.45 before)": round(98.45 - rack.total(), 2), "covers before the tanks 0.6 mm instead of 1": round(3 * 516 * 415 * .4 * AL, 2), "catch tray and hose, summed instead of about 1": round(1 - c["kg"], 2)}
    likely = {"garden drain D5: 1.7 m of heavy pipe": round(1.7 * .655, 2), "its hand valve, trap and backwater valve": .70, "small tank's old drain D8: pipe, trap, backwater valve": .50}
    return inn, sure, likely, {"two posts with rail under the small tank": 1.40}


if __name__ == "__main__":
    print("feed tank", tank(), overflow()); print("over the edge, mm: valve open", weir(6.7), "drip of 36 L a day", weir(.025), "L/min that lift LS502", round(6.7 * ((HIGH[2] - OVER[0][2]) / weir(6.7)) ** 1.5, 1)); print("suction", prime()); print("hitch", hitch(), "kg"); print("floor tray", tray()); print("root tray, room at both ends", room(), film()); print("catch tray", catch()); W = weight()
    for n, q in zip(("in", "out for certain", "out likely", "out if the list ever held it"), W): print(n, round(sum(q.values()), 2)); [print(f"   {v:5.2f}  {k}") for k, v in q.items()]
    a, b, c, _ = (sum(q.values()) for q in W); print("difference, kg: certain", round(a - b, 2), "likely", round(a - b - c, 2))
