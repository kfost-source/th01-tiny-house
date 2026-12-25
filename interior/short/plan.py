# SPDX-License-Identifier: GPL-3.0-or-later
"""The better short gooseneck as a real plan: takes plan A of concepts.yaml, shortens and rearranges it, and runs the same checks and weights as interior/check.py.
Power equipment and dosing machine are no longer stacked. All places ASSUMED. Writes masses.csv here."""
import csv, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import check as K  # noqa: E402

E, C = K.E, K.C; L = 4676 + int(os.environ.get("LONGER", 0)); PANELS = int(os.environ.get("PANELS", 4)); SCREENS = 36; A = "A Rear window"; c = K.get(A); b = c["boxes"]


def put(name, box=None, **more): b.setdefault(name, dict(kind="living")).update(more | ({"box": box} if box else {}))


D = E["deck"]; D.update(floor=1149, headroom=1291); K.D.update(D)      # neck 86 mm higher so that it clears the truck bed on uneven ground; the roof stays. Over the mattress 1,091 mm stay
for n_ in b: b[n_]["box"][4:] = [z + 86 if z == 1063 or (z in (1263, 1963, 1993) and b[n_]["box"][0] < 0) else z for z in b[n_]["box"][4:]]
b["stairs"]["box"][5] = 1149
c["length"] = L; E["length"] = [L, L]
# boxes that were under the bed deck hang outboard of the rail ahead of the wheels, opened from the side
put("outdoor units", [-487, -157, 743, 1463, -290, 205], kg={"climate": 25}); put("outdoor unit, rear", [4823, 5193, 1500, 2220, 0, 495], kind="climate", outside="rear", kg={"climate": 25})      # one ACiQ EZ-09Z each, 720 x 270 x 495, 100 mm behind.
put("low power box", [100, 1100, -137, 213, -445, -145], outside="side", kg={"power_wiring": 10, "interior": 4}); put("chemical box", [100, 640, 1933, 2283, -445, -145], outside="side", kg={"trailer_extras": 2 + 15})      # 15: contents, reviewer's judgement
# door side: power bay on two end panels and the curb wall, then the kitchen in one row of 1,300 x 560 (order agreed between interior and fire)
c["door"] = [1040, 1946]; C["openings_kg"]["door"] = 33; C["over_budget"]["windows_doors"] += 5      # 813 x 1,981 mm clear, hole 906 x 2,050 (DEC-049); the leaf must open past 90 degrees
put("water heater", [10, 640, 1642, 2142, 100, 380]); put("catch tank", [10, 490, 1650, 2140, 390, 560]); put("stairs", [0, 1000, 1638, 2146, 0, 1149], store=0.45)      # four treads of 250 from edge to edge; drawers in the lower steps
# bed door that shuts itself: a fixed wall in place of the guard, the leaf slides along it on the bed side
put("deck guard", [-30, 0, 0, 1638, 1149, 2440], kind="wall", kg={"interior": 16}); put("bed door, open", [-80, -40, 1078, 1638, 1149, 2440], kind="wall", kg={"interior": 6}, mode="open")
put("wall heater", [2080, 2180, 1750, 2000, 250, 650], kind="climate", kg={"climate": 3}); C["over_budget"]["climate"] = C["over_budget"].get("climate", 0) + 7      # 1 kW wall type on the end panel of the power bay, faces the entrance: 1.08 m free to the stairs
# from the front: panel 15, free worktop 390, hob 310, worktop 170, sink with lid 400, panel 15. Middle of the pan x 3,926, 560 from the power bay. The hob (310 x 429 x 104, single, 120 V) stands on the worktop; no cupboard or shelf over it
put("worktop over the fridge", [3366, 3866, 1586, 2146, 832, 900], kg={"interior": 11}); put("hob block", [3866, 4246, 1586, 2146, 0, 900], store=0.4, kg={"interior": 22}); put("kitchen", [4246, 4666, 1586, 2146, 0, 900], front=["sun", 400], store=0.3, kg={"interior": 22, "water_system": 40})
put("fridge", [3384, 3864, 1588, 2116, 182, 827], kg={"interior": 20})      # Dometic CRX 80, 475 x 528 x 640 mm, 78 L, 20 kg (shops and maker, SOURCED), over the wheel cover; 30 mm of air behind it ASSUMED
for n_ in ("wall cupboards", "shelf over the window"): b.pop(n_, None)
put("power bay", [2184, 3366, 1536, 2146, 1340, 2420], open=[2246, 3046, 1450, 2350]); put("bay panel 1", [2184, 2214, 1586, 2146, 0, 1335], kind="wall", kg={"interior": 4}); put("bay panel 2", [3336, 3366, 1586, 2146, 0, 1335], kind="wall", kg={"interior": 4})
put("low shelves", [2619, 3334, 1546, 2146, 175, 1335], kind="garden", tiers=3, kg={"garden_doser": 20}); put("third mushroom box", [2216, 2616, 1590, 2140, 175, 975], kind="garden", kg={"garden_doser": 10})
put("breaker panel", [2089, 2179, 1840, 2120, 1400, 2000])      # on the end of the power bay, facing the entrance
put("trough, room unit", [1180, 3180, 1380, 1530, 1955, 2105], kind="climate", kg={"climate": 2}); put("trough, garden unit", [1600, 4600, 850, 1000, 1955, 2105], kind="climate", kg={"climate": 2})      # level metal troughs that spread leaking refrigerant
# sun side: dosing machine behind the garden, shelves above it
put("side wall 1", [3583, 3613, 0, 620, 0, 1295]); put("side wall 2", [4616, 4646, 0, 620, 0, 1295]); put("dosing machine", [3616, 4613, 5, 615, 175, 1255], front=["far", 700]); put("stacked shelves", [3613, 4613, 0, 600, 1330, 2440], tiers=3, kg={"garden_doser": 30})
put("garden glass front", [1600, 3580, 801, 831, 0, 1950], kind="wall", soft=True)      # own posts on floor and ceiling, three sliding leaves (gate2/garden-front)
# bath: low cabinet, so that the window over it is a way out
put("shower", [0, 860, 0, 846, 0, 2050]); put("linen cabinet", [875, 1175, 0, 500, 0, 450]); put("basin", [875, 1175, 505, 865, 750, 900]); put("bath wall", [1180, 1210, 0, 900, 0, 2100]); c["bath_door"] = [1180, 1210, 900, 1608]; put("cleaning, mushrooms", [1215, 1595, 0, 600, 0, 2100])      # 860 x 846: 800 mm clear with 40 for pipes at two walls; 14 more across and the toilet has less than 381 mm to each side. The cabinet under the window is only 450 high: it is the step to climb out
E["chassis_kg"].update(kg=1645, frame=1230)      # 1,620 kg at this length, 1,225 before: trailer thread, 2026-12-25, before its lighter legs. PROVISIONAL
# skylight: its curb (102) and the flange on the roof (166) need room beside the roof edge and the panels; found by the first CAD drawing. 1.74 m2 between six panels moved in from the roof edges (DEC-044); the owner asked for 2.0
c["skylight"] = [1714, 3562, 89, 1030]
# table and two seats that fold away. The rear seat hangs in front of the dosing machine and springs up when nobody sits on it; the table drops when its latch is pushed: then the way to the glass door is clear
put("sun bench", [4283, 4670, 640, 1040, 0, 450], soft=True, store=0, kg={"interior": 4}); put("far bench", [3180, 3580, 840, 1240, 0, 450], soft=True, store=0, kg={"interior": 4}); put("table", [3650, 4276, 620, 1120, 710, 750], kg={"interior": 10}); put("shelf over the rear window", [4426, 4676, 620, 1450, 2110, 2400], kind="living", store=0.8, kg={"interior": 3})
# under the floor. 50 mm clear ahead of the tube (trailer thread)
C["under_floor"]["tube_ahead"] = 50; C["pack"]["size"] = [483, 442, 155]      # published sizes, bom/parts.csv
put("battery box", [3857, 4477, 370, 1776, -532, -140]); b["battery box"]["mode"] = "place open"; put("treated greywater", [3760, 4435, 820, 1723, -290, -140], liters=71, mode="right below the sink"); put("waste tank", [120, 760, 383, 1763, -345, -140], liters=110, kg={"water_system": 14}); put("backup heater", [1950, 2600, 373, 673, -390, -150]); put("heater fuel", [1950, 2250, 700, 950, -340, -150]); del b["winter fuel can"]
# the wheels move under the garden tank, so it steps round their cover: two parts, 156 L together
put("garden tanks", [1610, 1970, 5, 795, 0, 490], liters=116); put("garden tanks 2", [1970, 2162, 255, 800, 0, 490], kind="water", liters=40)
E["window_frame"] = 70      # frame of an opening window per side, from the CAD route; sizes below are the finished holes
c["glass"] = [["south", 1665, 3515, 800, 2300], ["south", 500, 1160, 920, 2100], ["south", -2050, -1100, 1390, 2190], ["rear", 700, 1460, 0, 1930], ["far", 3790, 4376, 1000, 1860], ["far", -1800, -850, 1390, 2190]]
c["escape"] = {"deck": ["far", -1800, -850], "deck second": ["south", -2050, -1100], "bath": ["south", 500, 1160], "room": ["rear", 700, 1460]}
# holes that hold with four and with six roof panels: hood and bath fan leave through walls, not through the roof
c["holes"] = {"bed air intake": ["far", 200, 300, 2250, 2350], "bath fan outlet": ["sun", 640, 740, 2250, 2350], "hood outlet": ["far", 3866, 3986, 2270, 2390], "mushroom outlet": ["sun", 1360, 1460, 2150, 2250], "toilet drain": ["floor", 250, 360, 1170, 1280], "shower drain": ["floor", 400, 460, 420, 480], "kitchen drain": ["floor", 4400, 4460, 1690, 1750],
              "pipes to the front unit": ["step", 1500, 1580, 500, 580], "pipes to the rear unit": ["rear", 1520, 1600, 250, 330], "battery cable": ["floor", 3790, 3850, 1500, 1560]}
c["life"].update(eat=[3900, 1300], cook=[3926, 1250]); c["sit"] = {"seat at the rear window": [4450, 930, 1180], "pillow": [-2200, 500, 1950]}; c["seats"] = 2; c["cargo"] = {"stairs": 60, "cleaning": 20, "shelf over the rear window": 5, "hob block": 50, "kitchen": 40, "aisle": 95}      # what rides in each place on the road; nothing over 135 kg at either end, balance rule of the sway work
LABEL = {"stairs": 60, "shelf over the bath": 25, "clothes shelf": 10, "linen cabinet": 15, "cleaning, mushrooms": 20, "hob block": 50, "kitchen": 40, "shelf over the rear window": 10}      # most kilograms that each place may ever hold, on its label
# four panels: three along the door side would leave an odd number, so two each side; fan and dish behind the door-side pair
C["roof"].update(fan=[9000, 9001], centres={"far 1": [-1489, 1689], "far 2": [575, 1689], "sun 1": [-1489, 482], "sun 2": [575, 482]} | ({"far 3": [2639, 1689], "rear, crosswise": [4221, 1073]} if PANELS == 6 else {})); C["bigger_tanks"] = {}
for k in [k for k in C["spread"] if k.startswith("roof panel")]: del C["spread"][k]
for k, x in C["roof"]["centres"].items(): C["spread"]["roof panel " + k] = dict(line="solar", kg=14, x=x)
C["spread"]["escape ladder at the bath window"] = dict(line="trailer_extras", kg=4, x="basin")
del C["spread"]["second way out, beyond its ladder"]      # both deck windows are weighed as windows already
C["spread"]["box for two diesel cans"] = dict(line="trailer_extras", kg=3, x="dosing machine")      # hangs on the sun-side wall, x 3,620 to 4,120, 1.0 m above the road, only when parked; empty in the truck on the road
C["spread"]["screens closed by hand"]["kg"] = SCREENS      # middle of the reviewer's 27 to 45
C["over_budget"] = C["over_budget"] | {"trailer_extras": C["over_budget"].get("trailer_extras", 0) - 11 + 4 + 2 + 15 + SCREENS - 10, "solar": 14 * (PANELS - 5), "water_system": 6, "garden_doser": 10}      # the 10 is the third mushroom box
C["small_items"] = {k: ("kitchen" if v in ("sun bench", "far bench") else v) for k, v in C["small_items"].items()}
C["concepts"][A] = c


def run():
    E["axle"].update(planned=3233, range=[3173, 3293])      # 5.67 m behind the pin, from the sway work with the battery behind the wheels; 60 mm of play
    r = K.check(A); q = K.copy.deepcopy(c)                   # low shelves and mushroom box are light and unhook, then the dosing machine rolls out under the power bay
    q["boxes"]["power bay"]["soft"] = True; r["machine_can_leave"] = dict(as_it_stands=r["machine_can_leave"]); q = K.copy.deepcopy(c)
    for e in (1150, 1130, 1110, 1090, 1070, 1050, 1000): q["boxes"]["stair wall"]["box"][1] = e; r["machine_can_leave"][f"stair wall ends at {e}"] = K.machine_out(q)
    if any(r["machine_can_leave"].values()): r["misses"] = [m for m in r["misses"] if "dosing machine cannot" not in m]
    s = b["low shelves"]["box"]; r["growing_m2"]["low shelves"] = round(3 * (s[1] - s[0]) * (s[3] - s[2] - 40) / 1e6, 2)
    if r["growing_m2"]["shelves"] + r["growing_m2"]["low shelves"] >= 2: r["misses"] = [m for m in r["misses"] if not m.startswith("shelves only")]
    return r


if __name__ == "__main__":
    r = run()
    for k in ("wheel_zone", "ways_mm", "deck_way_mm", "aisle_mm", "free_in_front_mm", "toilet", "escape", "machine_can_leave", "glass_m2", "growing_m2", "power_bay", "roof", "storage_m3", "weight", "misses"): print(k, r[k])
    with (HERE / "masses.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow("budget_line,item,kg,room_x_mm,y_mm,above_road_mm,length_mm".split(",")); w.writerows([q[0], q[1], round(q[2], 1), *[z if isinstance(z, str) else round(z) for z in q[3:]]] for q in K.masses(c))
