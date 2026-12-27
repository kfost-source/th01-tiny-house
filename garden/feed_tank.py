#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Garden after house draft 12: places and sums of the 25 L feed tank in the rear corner, the floor tray with its leak tape, the root tray's lip and room, the catch tray, and the weight line by line (reports/gate-3/garden-draft12.md).   python garden/feed_tank.py
mm; x from the front wall, y from the sun wall, z over the lower floor. CALCULATED from ASSUMED sizes unless a line says otherwise. feed_tank_fit.py tries the places in the 3D model."""
from math import pi, radians, sin, sqrt, tan
import rack
G, PE, AL = 9.81, .94e-6, 2.7e-6                                                # m/s2; kg per mm3 of polyethylene (from memory) and aluminium

# 1. Feed tank T-501, upright in the rear corner over the water bay, beside the dosing machine
TANK = {"box": (4420, 4632, 6, 226, 955, 1610), "wall": 5}                      # stands on its spill pan; walls and floor 5, an opaque lid lies on the rim
PAN = (4417, 4635, 5, 227, 922, 954)                                            # spill pan of 1 mm aluminium, rim 30, outlet of its own into the down pipe
# stand: two posts in front down to the floor, a rail across them, a ledge angle on the sun wall; the pan lies on rail and ledge. Under the tank all stays open between the posts
POSTS = [(4417, 4437, 221, 241, 4, 902), (4614, 4634, 221, 241, 4, 902)]        # square tube 20 x 1.5, feet of 4 on the floor
RAIL = (4417, 4634, 221, 241, 902, 922)
LEDGE = [(4417, 4635, 1, 4, 897, 922), (4417, 4635, 4, 14, 919, 922)]           # angle 25 x 13 x 3
STRAPS = (1020, 1160, 1350)                                                     # z of three straps round the tank, each end on an insert of its own in the sun wall, x 4,411 and 4,641
DOWN = [(4429, 101, 922), (4429, 101, 505), (4515, 101, 420), (4515, 101, 210), (4515, 122, 180), (4515, 122, 112), (4556, 122, 88), (4556, 122, -60)]      # down pipe 22 outside, 19 inside, for overflow, spill pan and drain valve: through the frost drains' hole of 60 at 4,560/110, ends under every frost valve's mouth
OVER = [(4436, 101, 1573), (4436, 101, 922)]                                    # standpipe of the overflow, 22 outside, through the floors of tank and pan in sealed collars, then 7 to the front into the down pipe
FROST = [(4540, 90), (4600, 150), (4560, 170)]                                # DV-102, 104, 106 of plumbing: bodies 24 round, z 40 to 90, ASSUMED
DRAIN = (4416, 4442, 137, 163, 878, 920)                                        # hand valve HV-106 of 12 bore with its switch, under a second collar at 4,429/150; joins the down pipe at z 860. The pan's own outlet, 12, joins there too
FEED = {"pump P-501": (4225, 4305, 5, 105, 1580, 1760), "air inlet VB-501": (4320, 4370, 15, 65, 1710, 1770), "filter F-501": (4310, 4380, 5, 80, 1290, 1490), "lamp UV-501": (4225, 4285, 5, 65, 1290, 1470), "hand valve HV-105": (4422, 4457, 4, 36, 1670, 1720), "top-up valve XV-104": (4462, 4517, 4, 44, 1665, 1725)}
LINES = {"suction": [(4520, 180, 968), (4520, 180, 1650), (4306, 180, 1650), (4306, 106, 1650)], "feed": [(4306, 40, 1700), (4345, 40, 1700), (4345, 40, 1495)], "link": [(4345, 40, 1285), (4345, 40, 1275), (4255, 35, 1275), (4255, 35, 1285)], "last piece": [(4255, 35, 1480), (4297, 20, 1490), (4297, 20, 885)], "top-up": [(4400, 20, 1684), (4540, 20, 1692), (4540, 80, 1692), (4540, 80, 1640)]}      # the pump stands over the water and the suction line only climbs to it, with a foot valve; an air inlet valve at the top of the feed line. So neither a torn suction hose nor a torn feed hose lets the tank run out by itself. The top-up branch falls 6% back to the riser
SUCK = 8                                                                        # mm from the tank's floor to the strainer's slots; as much water again before it draws air (ASSUMED)
STOP, START, EDGE = 25.0, 24.0, 26.0                                           # L: top-up shuts; a batch may begin; overflow edge
BATCH = 22.5                                                                    # L that a delivery of 20 L draws, SIMULATED (garden-interfaces.md)


def tank():
    x0, x1, y0, y1, z0, z1 = TANK["box"]; w = TANK["wall"]; a = (x1 - x0 - 2 * w) * (y1 - y0 - 2 * w); high = z1 - z0 - w; z = lambda l: round(z0 + w + l * 1e6 / a)
    shell = ((x1 - x0) * (y1 - y0) * 2 + 2 * (x1 - x0 + y1 - y0) * (z1 - z0)) * w * PE; full = EDGE + shell; b = (y1 - y0) - 2 * w; p = 1e-9 * 1000 * G * EDGE * 1e6 / a * 1e0      # N/mm2 at the floor
    bend = lambda b, e: .0284 * p * b ** 4 / (e * w ** 3)                         # clamped strip between the edges, middle, all at the floor's pressure
    dead = 2 * SUCK * a / 1e6; f = full * G * 3 * 1.5; z_pan = 1.6 * 30 ** 2 / 6; m = 220 / 8 / 2 / z_pan      # pan: two side rims with a strip of floor, ASSUMED 1.6 times the bare rim, span 220 between ledge and front rail
    return dict(litres_to_the_rim=round(a * high / 1e6, 1), z_start=z(START), z_stop=z(STOP), z_edge=z(EDGE), cannot_be_drawn=round(dead, 2), left_after_a_batch=round(START - dead - BATCH, 1), shell_kg=round(shell, 2), bulge_mm=round(bend(b, 800) / 2, 1), bulge_in_years_mm=round(bend(b, 300) / 2, 1), wall_mpa=round(.5 * p * (b / w) ** 2, 1),      # bulge halved for the three straps, ASSUMED: a filled trial decides
                full_kg=round(full, 1), pan_mpa_road_full=round(f * m), pan_mpa_standing=round(full * G * m), post_mpa=round(f / 2 / (4 * 18.5 * 1.5), 1), ledge_screw_n=round(f / 2 / 2), top_under_fan_mm=1870 - (z1 + 3))


def pipe_flow(head, d=19): return .6 * pi * d * d / 4 * sqrt(2 * G * 1000 * head) * 60e-6      # L/min through an opening under a head in mm
def overflow(): return dict(comes_l_min=6.7, head_mm=round((6.7 / (pipe_flow(1))) ** 2, 1), to_rim_mm=TANK["box"][5] - tank()["z_edge"], empties_min=round(sum(1 / pipe_flow(h * 23.1 + 60, 12) for h in range(0, 26)), 1))      # 23.1 mm a litre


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
    f, c = tray(), catch(); tube = 4 * 18.5 * 1.5 * AL; stand = (sum(q[5] - q[4] for q in POSTS) + 217) * tube + 218 * 35 * 3 * AL + .10
    # leak tape and the feed tank's spill pan stand in water/parts.yaml already ("leak sensors, drip pans, ... spill pan of the feed tank: 5.0"); tank, pump, filter and lamp too (7.5)
    inn = {"floor tray, sheet welded": f["sheet_kg"], "its front angle, x 1,655 to 2,600": f["front_angle_kg"], "seals at its bolts, two sleeves": .35, "hand pump with flat foot and hose": .50, "feed tank's stand: posts, rail, ledge, feet": round(stand, 2), "three straps, six inserts": .22, "down pipe, overflow, collars": .25, "suction and feed line, foot valve, air inlet valve, plugs": .40, "root tray: lip folded down, four soft pads": .04}
    sure = {"rack: liners 1.0 mm instead of 1.59 (rack.py: 98.45 before)": round(98.45 - rack.total(), 2), "covers before the tanks 0.6 mm instead of 1": round(3 * 516 * 415 * .4 * AL, 2), "catch tray and hose, summed instead of about 1": round(1 - c["kg"], 2)}
    likely = {"garden drain D5: 1.7 m of heavy pipe": round(1.7 * .655, 2), "its hand valve, trap and backwater valve": .70, "small tank's old drain D8: pipe, trap, backwater valve": .50}
    return inn, sure, likely, {"two posts with rail under the small tank": 1.40}


if __name__ == "__main__":
    print("feed tank", tank(), overflow()); print("hitch", hitch(), "kg"); print("floor tray", tray()); print("root tray, room at both ends", room(), film()); print("catch tray", catch()); W = weight()
    for n, q in zip(("in", "out for certain", "out likely", "out if the list ever held it"), W): print(n, round(sum(q.values()), 2)); [print(f"   {v:5.2f}  {k}") for k, v in q.items()]
    a, b, c, _ = (sum(q.values()) for q in W); print("difference, kg: certain", round(a - b, 2), "likely", round(a - b - c, 2))
