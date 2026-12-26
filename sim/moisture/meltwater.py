# SPDX-License-Identifier: GPL-3.0-or-later
"""Meltwater of the two outdoor units: how much, where it may fall (2 m from the rear door's opening and its steps), what keeps the way warm, weight. And the garden's slot as house draft 11 draws it: air through what the root tray leaves free.
Report: reports/gate-3/slot-and-meltwater.md. python sim/moisture/meltwater.py   (1 second). CALCULATED by hand from ASSUMED inputs; nothing measured. mm, plan axes; the road lies at z -845."""
import math

DOOR = [(4823, y) for y in (700, 1460)]                     # corners of the rear glass door's opening, outside of the wall
STEPS = [(4953, 1412), (4953, 1457), (5324, 1519), (6021, 1519)]        # outermost points of the steps toward the far side, measured in draft 11, home
FRONT = [(1946, 2283), (1040, 2283)]                        # front door's opening, far side
SPOUT, END, ROAD = (4850, 2255, -60), (4850, 4500, -725), -845          # the lower tray's spout; the hose's end, on a stake; straight out, so that it stays beside the rear anchor at x 4,663
SLOT = {"slot in the three leaves, stiles taken off": 868, "straight past the root tray's rim": 727, "smallest way over the rim, turning upward": 789}     # cm2, measured in the drawing's solids every 10 mm

near = lambda p, q: min(math.dist(p[:2], r) for r in q)


def frost(heat=2600.0, cop=2.0, share=.30):
    """L/h of water that one unit takes out of outdoor air as frost: share of the coil's cold that makes frost."""
    return heat * (1 - 1 / cop) * share / 2.834e6 * 3600


if __name__ == "__main__":
    print(f"end of the hose: {near(END, DOOR):.0f} from the rear door's opening, {near(END, STEPS):.0f} from its steps, {near(END, FRONT):.0f} from the front door; falls {SPOUT[2] - END[2]} over {math.dist(SPOUT[:2], END[:2]):.0f} level, {math.dist(SPOUT, END):.0f} long, ends {END[2] - ROAD} over the ground")
    print("other ends, distance to the door:", {k: round(near(p, DOOR)) for k, p in {"tray's end as drawn": (4850, 2280), "fixed pipe under the floor to just behind the rear wheel": (4150, 2250), "the same on the sun side, without a hose": (4150, -100)}.items()}, "steps:", round(near((4850, 2280), STEPS)))
    q = frost(); print(f"frost: {q:.2f} L/h a unit at 2.6 kW and COP 2, 30% of the cold into frost; both all day {48 * q:.0f} L; planned for 1 L/h each")
    v = 48 * q
    for d in (1, 3, 7): print(f"  ice after {d} days, 50 and 10 thick: {math.sqrt(v * d / 1000 / .917 / .05 / math.pi):.2f}, {math.sqrt(v * d / 1000 / .917 / .01 / math.pi):.2f} m round the hose's end; 10 thick it comes to {min(near(END, DOOR), near(END, STEPS)) / 1000 - math.sqrt(v * d / 1000 / .917 / .01 / math.pi):.1f} m from door or steps")
    print(f"  dead cable: the lower tray holds {.368 * .718 * 1000 * (.015 - .0144 / 2):.1f} L up to its overflow at the far rim, about; then water falls 0.8 m from the door")
    ua = 2 * math.pi * .036 / math.log(37 / 19); hose = math.dist(SPOUT, END) / 1000; long = 2 * .75 + .6 + hose
    print(f"hose 19 with 9 of foam loses {ua:.2f} W/m K, at -25 C {25 * ua:.0f} W/m; cable {long:.1f} m at 15 W/m {15 * long:.0f} W, {15 * long / 24:.1f} A at 24 V: over the 2 A fuse of line 458; {15 * long * 24 / 1000:.1f} kWh a day all day long; from -25 C the empty hose with its cable needs about {670 * 25 / (15 - 4) / 60:.0f} min to 0 C")
    s = 2.7; tray = s * (.37 * .72 + 2 * .72 * .03 + 2 * .37 * .03) * .8; parts = {"upper sloping tray": tray, "lower tray: closed end and spout": .1, "down pipe 25, 0.6 m, with foam": .2, "hose 2.3 m with foam, coupling, stake": .95, "cable, %.1f m more" % (long - 1): .1 * (long - 1), "contacts, two thermometers, thermostat": .2, "packers for level arms": .1, "lip on the lower lid, out": -.1}
    print({k: round(x, 2) for k, x in parts.items()}, f"together {sum(parts.values()):.2f} kg")
    for k, a in SLOT.items(): print(f"{k}: {a} cm2;", ", ".join(f"{l} L/s {.6 * (l / 1000 / (.6 * a / 1e4)) ** 2:.1f} Pa" for l in (30, 60)))
    print("60 L/s through 430 cm2:", round(.6 * (.06 / (.6 * .043)) ** 2, 1), "Pa; plants may cover", round(100 * (1 - 430 / 727)), "% of what is free")
    print("gaps beside the posts, cm2:", [round(43 * h / 100) for h in (1990, 1250)], "; they reach from the floor to z 1,990 and 1,250")
