# SPDX-License-Identifier: GPL-3.0-or-later
"""Proposal: the batteries in one tall, narrow locker in the sun-side rear corner, opened only from outdoors. Changes plan.py's house, runs the same checks and draws it.
Garden and dosing machine move forward, the mushroom cabinet goes over the locker, all windows keep their size. CALCULATED from ASSUMED places. Not checked: strength, heat, blast, fire.
Size: six packs of 483 x 442 x 155 mm on top of each other in two halves. Barriers and frame as in reports/gate-2/battery-places.md, 65 mm at each end and 46 mm between the halves."""
import math
import plan as P, sketch as S

b, c, K = P.b, P.c, P.K; put = P.put
X = (3939, 4511); Y = (-137, 523); Z = (180, 1330)      # 300 mm to the outer rear edge; the outer wall of the locker is the house wall there, so the room keeps 97 mm of air and lining behind it
GLASS = [1460, 3310]                                     # the garden window keeps 1,850 mm, 205 mm further forward, 300 mm of wall to the bath window


def change():
    put("battery box", [*X, Y[0], Y[1], *Z], outside="side", kg={"battery": 333}); P.C["over_budget"]["battery"] = 17      # 370 kg with packs, the light version of the battery thread, less the 37 kg of barrier and heating in small_items
    put("locker lining", [3939, 4511, 528, 620, 0, 1330], kind="wall")
    d = 3935 - 4646
    for n in ("side wall 1", "dosing machine", "side wall 2", "stacked shelves"): q = b[n]["box"]; q[0] += d; q[1] += d
    b["stacked shelves"]["box"][:2] = [2902, 3902]
    put("cleaning, mushrooms", [3939, 4511, 0, 600, 1335, 2440]); put("broom slot", [4515, 4646, 0, 600, 0, 2100], store=.5)
    put("root trays, vines above", [1600, 2866, 0, 800, 500, 2440], kg={"garden_doser": 69}); put("root trays, front", [1200, 1596, 0, 800, 500, 2105], kind="garden", kg={"garden_doser": 21})      # the front part stands under the garden's climate unit
    c["trays"] = [1202, 2864, 0, 760]; c["vines"] = [1205, 2861, *c["vines"][2:]]; c["glass"][0][1:3] = GLASS
    # ahead of the wheel cover the tanks may be deeper, so less length holds the same water and 240 mm are left for strainers and filters. 90 mm stay open at the floor
    put("garden tanks", [1200, 1690, 5, 795, 0, 490], liters=176); del b["garden tanks 2"]; put("drinking water", [1700, 2325, 5, 795, 95, 490], liters=185); put("strainers and filters", [2342, 2580, 255, 795, 95, 490], kind="water"); put("water treatment", [2585, 2865, 255, 780, 0, 490])
    P.C["cad_names"] |= {"locker lining": "INT-LIN", "broom slot": "INT-STR", "root trays, front": "GRW-SUN", "strainers and filters": "WAT-FRS"}


def distances():
    """From the edge of the wall that blows out, m, straight lines along or round the outside."""
    y = lambda a, z0, z1: max(z0 - Z[1], Z[0] - z1, 0); g = c["glass"]; flat = lambda x0, x1, z0, z1: math.hypot(max(x0 - X[1], X[0] - x1, 0), y(0, z0, z1)) / 1000
    bath = next(q for q in g if q[1] == 500 and q[0] == "south"); return {"garden window": flat(*g[0][1:]), "bath window": flat(*bath[1:]), "rear window, round the corner": (P.L + 137 - X[1] + 137 + 300) / 1000, "bed window, sun side": flat(-2050, -1100, 1390, 2190), "diesel exhaust": flat(2100, 2100, -340, -330), "fresh air for the bed": flat(200, 300, 2250, 2350), "outer rear edge": (P.L + 137 - X[1]) / 1000}


if __name__ == "__main__":
    P.run(); before = (P.run()["growing_m2"], P.run()["weight"]); change(); r = P.run()
    for k in ("ways_mm", "aisle_mm", "free_in_front_mm", "machine_can_leave", "glass_m2", "growing_m2", "storage_m3", "weight", "misses"): print(k, r[k])
    print("before", before[0], {k: before[1][k] for k in ("kg", "share_at_planned_axle", "side_mm_to_curb", "height_m")}); print("m from the wall that blows out", {k: round(v, 2) for k, v in distances().items()})
    v = K.copy.deepcopy(S.V["1 - table at the rear window"]); v["fixed"] = S.bed + S.bath + [("garden", "garden", 1200, 2868, 0, 800), ("dosing machine,\nplant shelves above", "dose", 2905, 3902, 5, 615), ("BATTERY\nLOCKER,\nopens only\noutdoors", "power", 3939, 4511, 0, 620), ("brooms", "living", 4515, 4646, 0, 600), S.bay, S.hob, S.kitchen]
    v["glass"] = [("sun", *GLASS, 1500, 0) if g[:2] == ("sun", 1665) else g for g in v["glass"]]; v["battery"] = False; v["note"] = "Battery proposal: one stack of six packs, 572 mm wide, 1.02 to 2.17 m above the road, nothing but a cabinet above it. Its outer wall blows out to the sun side.\nAll windows keep their size. Garden and dosing machine move forward."
    print(S.check(v)); S.draw("battery locker", v)
