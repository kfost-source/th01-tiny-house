# SPDX-License-Identifier: GPL-3.0-or-later
"""The better short gooseneck as a real plan: takes plan A of concepts.yaml, shortens and rearranges it, and runs the same checks and weights as interior/check.py.
Power equipment and dosing machine are no longer stacked. All places ASSUMED. Writes masses.csv here."""
import csv, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import check as K  # noqa: E402

E, C = K.E, K.C; L = 4676 + int(os.environ.get("LONGER", 0)); PANELS = int(os.environ.get("PANELS", 4)); SCREENS = 36; A = "A Rear window"; c = K.get(A); b = c["boxes"]


def put(name, box=None, **more): b.setdefault(name, dict(kind="living")).update(more | ({"box": box} if box else {}))


c["length"] = L; E["length"] = [L, L]
# boxes that were under the bed deck hang outboard of the rail ahead of the wheels, opened from the side
put("outdoor units", [-487, -157, 743, 1463, -290, 205], kg={"climate": 25}); put("outdoor unit, rear", [4813, 5183, 1500, 2220, 0, 495], kind="climate", outside="rear", kg={"climate": 25})      # one ACiQ EZ-09Z each, 720 x 270 x 495, 100 mm behind
put("low power box", [100, 1100, -137, 213, -445, -145], outside="side", kg={"power_wiring": 10, "interior": 4}); put("chemical box", [100, 640, 1933, 2283, -445, -145], outside="side", kg={"trailer_extras": 2 + 15})      # 15: contents, reviewer's judgement
# door side: hob cupboard, then the power bay carried by the cupboards' end panels and the curb wall, then sink and fridge
c["door"] = [960, 1720]; put("stairs", [0, 940, 1638, 2146, 0, 1063])      # treads 250 deep, each 20 under the one above, so 230 from edge to edge; the battery stands clear of the door
put("wall heater", [1065, 1165, 1690, 1990, 2170, 2400], kind="climate", kg={"climate": 3}); C["over_budget"]["climate"] = C["over_budget"].get("climate", 0) + 10      # fixed 1 kW fan heater for deep cold, blows over the stairs into the bed space, 1.06 m to the curtain
put("kitchen", [3770, 4646, 1586, 2146, 0, 900], kg={"interior": 60, "water_system": 40}); put("hob cupboard", [1980, 2575, 1586, 2146, 0, 900], store=0.1, kg={"interior": 35}); put("wall cupboards", [1980, 2575, 1826, 2146, 1550, 2300]); put("shelf over the window", [3775, 4640, 1926, 2146, 1870, 2150])
put("power bay", [2580, 3765, 1536, 2146, 1340, 2420], open=[2640, 3440, 1450, 2350]); put("bay panel 1", [2580, 2610, 1586, 2146, 0, 1335], kind="wall", kg={"interior": 4}); put("bay panel 2", [3735, 3765, 1586, 2146, 0, 1335], kind="wall", kg={"interior": 4})
put("low shelves", [3018, 3733, 1546, 2146, 175, 1335], kind="garden", tiers=3, kg={"garden_doser": 20}); put("third mushroom box", [2612, 3012, 1590, 2140, 175, 975], kind="garden", kg={"garden_doser": 10})
put("breaker panel", [1885, 1975, 1840, 2120, 1400, 2000])      # on the end of the hob side's cupboard, facing the entrance
put("wall heater 2", [4576, 4676, 1200, 1500, 2050, 2280], kind="climate", kg={"climate": 3})      # over the rear window, blows forward along the aisle; for nights below -20 C on shore power
put("trough, room unit", [1180, 3180, 1380, 1530, 1955, 2105], kind="climate", kg={"climate": 2}); put("trough, garden unit", [1600, 4600, 815, 965, 1955, 2105], kind="climate", kg={"climate": 2})      # level metal troughs that spread leaking refrigerant: 2 m along the front edge of the cupboards, 3 m as the top rail of the garden glass
# sun side: dosing machine behind the garden, shelves above it
put("side wall 1", [3583, 3613, 0, 620, 0, 1295]); put("side wall 2", [4616, 4646, 0, 620, 0, 1295]); put("dosing machine", [3616, 4613, 5, 615, 175, 1255], front=["far", 700]); put("stacked shelves", [3613, 4613, 0, 540, 1300, 2440], tiers=3, kg={"garden_doser": 30})
# bath: low cabinet, so that the window over it is a way out
put("linen cabinet", [835, 1135, 0, 500, 0, 900])
# table and two seats that fold away
put("sun bench", [4226, 4676, 620, 1240, 0, 450], soft=True, store=0, kg={"interior": 6}); put("far bench", [3180, 3580, 805, 1205, 0, 450], soft=True, store=0, kg={"interior": 4}); put("table", [3590, 4216, 620, 1240, 710, 750], kg={"interior": 11})
# under the floor. 50 mm clear ahead of the tube (trailer thread)
C["under_floor"]["tube_ahead"] = 50; C["pack"]["size"] = [483, 442, 155]      # published sizes, bom/parts.csv
put("battery box", [1800, 2420, 370, 1776, -532, -140]); put("waste tank", [120, 740, 473, 1673, -345, -140], liters=120, kg={"water_system": 14}); put("backup heater", [3850, 4500, 373, 673, -390, -150]); put("heater fuel", [3850, 4150, 1400, 1650, -340, -150]); del b["winter fuel can"]
# the wheels move under the garden tank, so it steps round their cover: two parts, 156 L together
put("garden tanks", [1610, 1970, 5, 795, 0, 490], liters=116); put("garden tanks 2", [1970, 2162, 255, 800, 0, 490], kind="water", liters=40)
E["window_frame"] = 70      # frame of an opening window per side, from the CAD route; sizes below are the finished holes
c["glass"] = [["south", 1665, 3515, 800, 2300], ["south", 500, 1160, 940, 2100], ["south", -2050, -1100, 1390, 2190], ["rear", 300, 1450, 900, 1930], ["far", 3790, 4376, 1000, 1860], ["far", -1800, -850, 1390, 2190]]
c["escape"] = {"deck": ["far", -1800, -850], "deck second": ["south", -2050, -1100], "bath": ["south", 500, 1160], "room": ["rear", 300, 1450]}
c["life"].update(eat=[3900, 1300], cook=[2280, 1200]); c["sit"] = {"seat at the rear window": [4450, 930, 1180], "pillow": [-2200, 500, 1950]}; c["seats"] = 2; c["cargo"] = {"stairs": 45, "kitchen": 130, "aisle": 95}
# four panels: three along the door side would leave an odd number, so two each side; fan and dish behind the door-side pair
C["roof"].update(fan=[3800, 4300] if PANELS == 4 else [9000, 9001], centres={"far 1": [-1549, 1709], "far 2": [515, 1709], "sun 1": [-1549, 437], "sun 2": [515, 437]} | ({"far 3": [2579, 1709], "rear, crosswise": [4256, 1073]} if PANELS == 6 else {})); C["bigger_tanks"] = {}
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
    E["axle"].update(planned=3113, range=[3053, 3163])      # working place of the trailer thread, 5.55 m behind the pin, 5.49 to 5.60 allowed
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
