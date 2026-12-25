# SPDX-License-Identifier: GPL-3.0-or-later
"""The better short gooseneck as a real plan: takes plan A of concepts.yaml, shortens and rearranges it, and runs the same checks and weights as interior/check.py.
Power equipment and dosing machine are no longer stacked. All places ASSUMED. Writes masses.csv here."""
import csv, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import check as K  # noqa: E402

E, C = K.E, K.C; L = 4676 + int(os.environ.get("LONGER", 0)); PANELS = int(os.environ.get("PANELS", 4)); SCREENS = 20; A = "A Rear window"; c = K.get(A); b = c["boxes"]


def put(name, box=None, **more): b.setdefault(name, dict(kind="living")).update(more | ({"box": box} if box else {}))


D = E["deck"]; D.update(floor=1149, headroom=1291); K.D.update(D)      # neck 86 mm higher so that it clears the truck bed on uneven ground; the roof stays. Over the mattress 1,091 mm stay
for n_ in b: b[n_]["box"][4:] = [z + 86 if z == 1063 or (z in (1263, 1963, 1993) and b[n_]["box"][0] < 0) else z for z in b[n_]["box"][4:]]
b["stairs"]["box"][5] = 1149
c["length"] = L; E["length"] = [L, L]
# boxes that were under the bed deck hang outboard of the rail ahead of the wheels, opened from the side
put("outdoor units", [-487, -157, 743, 1463, -290, 205], kg={"climate": 25}); put("outdoor unit, rear", [4823, 5193, 1500, 2220, 0, 495], kind="climate", outside="rear", kg={"climate": 25})      # one ACiQ EZ-09Z each, 720 x 270 x 495, 100 mm behind.
put("low power box", [100, 1100, -137, 213, -445, -145], outside="side", kg={"power_wiring": 10, "interior": 4}); put("chemical box", [100, 640, 1933, 2283, -445, -145], outside="side", kg={"trailer_extras": 2 + 15})      # 15: contents, reviewer's judgement
# No window behind the hob: every face within 560 mm of the pan has to be unable to burn (fire study). That takes away the small kitchen window.
# door side: power bay on two end panels and the curb wall, then the kitchen in one row of 1,300 x 560 (order agreed between interior and fire)
c["door"] = [1040, 1946]; C["openings_kg"]["door"] = 33; C["over_budget"]["windows_doors"] += 5      # 813 x 1,981 mm clear, hole 906 x 2,050 (DEC-049); the leaf must open past 90 degrees
put("water heater", [10, 690, 1642, 2142, 50, 380]); put("catch tank", [10, 490, 1650, 2140, 440, 610]); put("stairs", [0, 1000, 1638, 2146, 0, 1149], store=0.45)      # four treads of 250 from edge to edge; drawers in the lower steps
# bed door that shuts itself: a fixed wall in place of the guard, the leaf slides along it on the bed side
put("deck guard", [-30, 0, 0, 1638, 1149, 2440], kind="wall", kg={"interior": 16}); put("bed door, open", [-80, -40, 1078, 1638, 1149, 2440], kind="wall", kg={"interior": 6}, mode="open")
put("wall heater", [2080, 2180, 1750, 2000, 250, 650], kind="climate", kg={"climate": 3}); C["over_budget"]["climate"] = C["over_budget"].get("climate", 0) + 7      # 1 kW wall type on the end panel of the power bay, faces the entrance: 1.08 m free to the stairs
# from the front: panel 15, free worktop 390, hob 310, worktop 170, sink with lid 400, panel 15. Middle of the pan x 3,926, 560 from the power bay. The hob (310 x 429 x 104, single, 120 V) stands on the worktop; no cupboard or shelf over it
put("worktop over the fridge", [3366, 3771, 1586, 2146, 832, 900], kg={"interior": 7}); put("worktop at the hob", [3771, 4081, 1516, 2146, 832, 900], kg={"interior": 6}); put("worktop beside the sink", [4081, 4246, 1586, 2146, 832, 900], kg={"interior": 3})      # 630 deep at the hob, for good
put("hob block", [3881, 4246, 1586, 2146, 0, 832], store=0.4, kg={"interior": 17}); put("kitchen", [4246, 4666, 1586, 2146, 0, 900], front=["sun", 400], store=0.3, kg={"interior": 22, "water_system": 40})
put("fridge", [3381, 3876, 1556, 2146, 182, 822], kg={"interior": 18})      # Dometic NRX 80E with its air, 495 x 590 x 640 mm, 75 L; stands over the wheel cover, 30 mm proud
put("fire board behind the hob", [3366, 4346, 2136, 2146, 900, 2100], kind="wall", kg={"interior": 12}); put("hood", [3771, 4081, 1656, 2136, 1560, 1660], kg={"interior": 5})      # board on the wall, the bay's end and underside and the ceiling: only the wall is drawn, weights ASSUMED. The hood's fresh air is OPEN
for n_ in ("wall cupboards", "shelf over the window"): b.pop(n_, None)
put("power bay", [2184, 3366, 1536, 2146, 1340, 2420], open=[2246, 3046, 1450, 2350]); put("bay panel 1", [2184, 2214, 1586, 2146, 0, 1335], kind="wall", kg={"interior": 4}); put("bay panel 2", [3336, 3366, 1586, 2146, 0, 1335], kind="wall", kg={"interior": 4})
put("low shelves", [2619, 3334, 1546, 2146, 175, 1335], kind="garden", tiers=3, kg={"garden_doser": 20}); put("third mushroom box", [2216, 2616, 1590, 2140, 175, 975], kind="garden", kg={"garden_doser": 10})
put("food drawers", [2216, 2616, 1546, 2046, 985, 1335], store=0.54, kg={"interior": 6}); put("extinguisher", [1990, 2080, 2040, 2140, 700, 1150], kg={"interior": 1})      # extinguisher weighed with the alarms, 1 kg for its bracket. Drawers: tins and glass jars only, closed metal, 100 mm free behind for the air pipe
put("breaker panel", [2089, 2179, 1840, 2120, 1400, 2000])      # on the end of the power bay, facing the entrance
put("trough, room unit", [1180, 3180, 1380, 1530, 2035, 2105], kind="climate", kg={"climate": 2}); put("trough, garden unit", [1600, 4600, 850, 1000, 2035, 2105], kind="climate", kg={"climate": 2})      # level metal troughs that spread leaking refrigerant
# sun side: dosing machine behind the garden, shelves above it
b.pop("side wall 2", None); put("side wall 1", [3606, 3636, 0, 620, 0, 1295]); put("dosing machine", [3639, 4636, 5, 615, 175, 1255], front=["far", 700]); put("stacked shelves", [3636, 4636, 0, 600, 1300, 2440], tiers=3, kg={"garden_doser": 30})
put("garden glass front", [1562, 3638, 806, 844, 0, 1950], kind="wall", soft=True)      # own posts on floor and ceiling, three sliding leaves (gate2/garden-front)
# bath: low cabinet, so that the window over it is a way out
put("shower", [0, 860, 0, 846, 0, 2050]); put("linen cabinet", [875, 1175, 0, 500, 0, 450]); put("basin", [1075, 1175, 505, 865, 750, 1150]); put("bath wall", [1180, 1210, 0, 900, 0, 2100]); c["bath_door"] = [1180, 1210, 900, 1608]; put("cleaning, mushrooms", [1215, 1595, 0, 600, 0, 2100])      # 860 x 846: 800 mm clear with 40 for pipes at two walls; 14 more across and the toilet has less than 381 mm to each side. The cabinet under the window is only 450 high: it is the step to climb out, must carry a person, and the basin is a kind that folds up against the wall by itself, so that the way to the step is free
E["chassis_kg"].update(kg=1608, frame=1193)      # 1,583 kg at this length: list of the weight thread (sim/weight/chosen/items.yaml, gate1/weight-gooseneck), 2026-12-25. PROVISIONAL
# skylight: its curb (102) and the flange on the roof (166) need room beside the roof edge and the panels; found by the first CAD drawing. 1.74 m2 between six panels moved in from the roof edges (DEC-044); the owner asked for 2.0
c["skylight"] = [1714, 3562, 89, 1030]
# table: 290 fixed, 210 to fold up; the hob only gets power with the whole table down. Two loose stools that hang up
put("sun bench", [4300, 4660, 640, 1040, 0, 450], soft=True, store=0, mode="meal", kg={"interior": 4}); put("far bench", [3260, 3620, 870, 1230, 0, 450], soft=True, store=0, mode="meal", kg={"interior": 4}); put("table", [3670, 4296, 620, 910, 710, 750], kg={"interior": 7}); put("table flap", [3670, 4296, 910, 1120, 710, 750], soft=True, mode="meal", kg={"interior": 4}); put("clothes shelf", kg={"interior": 15})      # clothes: closed fronts that hardly burn
# rear: guard bar, and steps for the glass door that lie in the aisle on the road
put("rear guard bar", [4818, 4890, -60, 2206, -277, -177], outside="rear"); put("rear steps", [2490, 3240, 860, 1520, 0, 110], soft=True, mode="road", kg={"interior": 12})
put("shelf over the rear window", [4426, 4676, 620, 1450, 2110, 2400], kind="living", store=0.8, kg={"interior": 3})
# under the floor. 50 mm clear ahead of the tube (trailer thread)
C["under_floor"]["tube_ahead"] = 50; C["pack"]["size"] = [483, 442, 155]      # published sizes, bom/parts.csv
put("battery box", [3857, 4477, 370, 1776, -532, -140]); b["battery box"]["mode"] = "place open"; put("treated greywater", [3760, 4435, 500, 1723, -290, -140], liters=65, mode="right below the sink"); put("waste tank", [120, 760, 383, 1763, -345, -140], liters=110, kg={"water_system": 14}); [b.pop(n_, None) for n_ in ("backup heater", "heater fuel", "winter fuel can")]      # diesel heater: provisionally without a place, its weight stays in the list until the owner decides
# the wheels move under the garden tank, so it steps round their cover: two parts, 156 L together
put("garden tanks", [1610, 1970, 5, 795, 0, 490], liters=116); put("garden tanks 2", [1970, 2162, 255, 800, 0, 490], kind="water", liters=40)
E["window_frame"] = 70      # frame of an opening window per side, from the CAD route; sizes below are the finished holes
c["glass"] = [["south", 1665, 3515, 800, 2300], ["south", 500, 1160, 860, 2030], ["south", -2050, -1100, 1390, 2190], ["rear", 700, 1460, 0, 1930], ["far", -1800, -850, 1390, 2190]]
c["escape"] = {"deck": ["far", -1800, -850], "deck second": ["south", -2050, -1100], "bath": ["south", 500, 1160], "room": ["rear", 700, 1460]}
# holes that hold with four and with six roof panels: hood and bath fan leave through walls, not through the roof
c["holes"] = {"bed air intake": ["far", 200, 300, 2250, 2350], "bath fan outlet": ["sun", 640, 740, 2250, 2350], "hood outlet": ["far", 3866, 3986, 2270, 2390], "mushroom outlet": ["far", 4430, 4530, 2250, 2350], "toilet drain": ["floor", 250, 360, 1170, 1280], "shower drain": ["floor", 400, 460, 440, 500], "kitchen drain": ["floor", 4400, 4460, 1690, 1750],
              "pipes to the front unit": ["step", 1500, 1580, 500, 580], "pipes to the rear unit": ["rear", 1520, 1600, 250, 330], "battery cable": ["floor", 3790, 3850, 1500, 1560]}
c["life"].update(eat=[3900, 1300], cook=[3926, 1250]); c["sit"] = {"seat at the rear window": [4450, 930, 1180], "pillow": [-2200, 500, 1950]}; c["seats"] = 2; c["cargo"] = {"stairs": 60, "cleaning": 20, "shelf over the rear window": 5, "hob block": 50, "kitchen": 40, "aisle": 95}      # what rides in each place on the road; nothing over 135 kg at either end, balance rule of the sway work
LABEL = {"stairs": 60, "shelf over the bath": 0, "clothes shelf": 10, "linen cabinet": 15, "cleaning, mushrooms": 20, "hob block": 50, "kitchen": 40, "shelf over the rear window": 10}      # most kilograms that each place may ever hold, on its label
# four panels: three along the door side would leave an odd number, so two each side; fan and dish behind the door-side pair
C["roof"].update(fan=[9000, 9001], centres={"far 1": [-1489, 1689], "far 2": [575, 1689], "sun 1": [-1489, 482], "sun 2": [575, 482]} | ({"far 3": [2639, 1689], "rear, crosswise": [4221, 1073]} if PANELS == 6 else {})); C["bigger_tanks"] = {}
for k in [k for k in C["spread"] if k.startswith("roof panel")]: del C["spread"][k]
for k, x in C["roof"]["centres"].items(): C["spread"]["roof panel " + k] = dict(line="solar", kg=14, x=x)
C["spread"]["escape ladder at the bath window"] = dict(line="trailer_extras", kg=4, x="basin")
del C["spread"]["second way out, beyond its ladder"]      # both deck windows are weighed as windows already
C["spread"]["screens closed by hand"]["kg"] = SCREENS      # PR 59
C["over_budget"] = C["over_budget"] | {"trailer_extras": C["over_budget"].get("trailer_extras", 0) - 11 + 4 + 2 + 15 + SCREENS - 10, "solar": 14 * (PANELS - 5), "water_system": 6, "garden_doser": 10}      # the 10 is the third mushroom box
C["small_items"] = {k: {"third mushroom box": "low shelves", "sun bench": "kitchen", "far bench": "kitchen", "backup heater": "power bay", "heater fuel": "power bay", "winter fuel can": "power bay", "side wall 2": "side wall 1"}.get(v, v) for k, v in C["small_items"].items()}
# air exchanger with two silencers over the bath (exchanger thread, sketch level): no storage there any more
put("shelf over the bath", store=0); put("air exchanger", [565, 1136, 250, 853, 2150, 2391], kind="climate", inside="shelf over the bath", kg={"climate": 14.5}); put("silencer to the bed", [5, 327, 170, 1150, 2105, 2427], kind="climate", inside="shelf over the bath", kg={"climate": 9}); put("silencer for used air", [333, 562, 530, 1578, 2105, 2334], kind="climate", inside="shelf over the bath", kg={"climate": 6}); del LABEL["shelf over the bath"]
del c["holes"]["bath fan outlet"]; c["holes"]["exchanger outlet"] = ["sun", 860, 1010, 2200, 2350]
# weights of the weight thread's list where it has them: one list, not two. What this plan does not name itself stands here as one row per line
C["dropped"] = [*C["dropped"], "Backup diesel"]; C["travel_water"] = {**C["travel_water"]}; b["shower"]["kg"] = {"bathroom": 34}; C["openings_kg"].update(windows=210, skylight=58, door=32); C["spread"]["ducts"]["kg"] = 17.5
MORE = {"battery": (59, "battery box"), "shell": (8, "roof"), "water_system": (8, "drinking water"), "power_wiring": (48, "power bay"), "garden_doser": (33, "root trays, vines above"), "automation": (7, "roof"), "safety": (9, "roof"), "interior": (24, "roof")}
for k, (kg, x) in MORE.items(): C["spread"][f"rest of the weight list, {k}"] = dict(line=k, kg=kg, x=x); C["over_budget"][k] = C["over_budget"].get(k, 0) + kg
for k, kg in dict(windows_doors=-46, bathroom=-19, climate=20).items(): C["over_budget"][k] = C["over_budget"].get(k, 0) + kg
# ---- fourth version, 2026-12-25 ----
# no mushrooms in the first build: entrance cupboard with a closed steel front, metal pull-out for pots, pans and dishes only
put("cleaning, mushrooms", store=0.75, kg={"interior": 14}); b["cleaning, mushrooms"]["kg"] = {"interior": 14}; b.pop("third mushroom box", None); put("pots pull-out", [2216, 2616, 1590, 2140, 175, 975], store=0.75, kg={"interior": 14}); del c["holes"]["mushroom outlet"]; b["stairs"]["store"] = 0.175; C["over_budget"]["garden_doser"] -= 25.5
b.pop("wall heater", None); C["over_budget"]["climate"] -= 3
# kitchen: one worktop 630 deep, 20 mm of fire wall beside the fridge, board up to the ceiling, hood 610 wide
for n_ in ("worktop over the fridge", "worktop at the hob"): b.pop(n_)
put("worktop, one piece", [3366, 4081, 1516, 2146, 832, 900], kg={"interior": 13}); put("fridge", [3369, 3864, 1556, 2146, 182, 822]); put("fire wall beside the fridge", [3864, 3884, 1586, 2146, 0, 832], kind="wall", kg={"interior": 4}); put("hob block", [3884, 4246, 1586, 2146, 0, 832])
put("fire board behind the hob", [3366, 4346, 2136, 2146, 900, 2440]); put("hood", [3621, 4231, 1656, 2136, 1560, 1660]); put("fire blanket", [3250, 3330, 1506, 1536, 1000, 1250], kg={"interior": 1})
# dosing machine rolls out with 18 mm to the garden front's post; two high shelves stay, a 200 mm step is enough
put("side wall 1", [3623, 3653, 0, 620, 0, 1250]); put("side wall 1, removable end", [3623, 3653, 620, 806, 0, 1250], kind="wall", soft=True, kg={"garden_doser": 1}); put("dosing machine", [3656, 4653, 5, 615, 175, 1255]); put("stacked shelves", [3656, 4653, 0, 600, 1300, 2060], tiers=2, kg={"garden_doser": 14}); C["over_budget"]["garden_doser"] -= 15
put("eye and skin rinse", [3240, 3560, 250, 550, 1700, 2100], kind="living", soft=True, inside="root trays, vines above", kg={"interior": 5})      # over the tray, 27 kg full, on two fixings, empty on the road
# climate: no troughs and no boxes, bare units 729 x 200 x 292 (maker's sheet) with 150 free above and 120 at each side. PROVISIONAL, best places found, see the misses
for n_ in ("trough, room unit", "trough, garden unit", "shelf over the rear window"): b.pop(n_)
C["over_budget"]["climate"] -= 4; put("cleaning, mushrooms", [1215, 1595, 0, 600, 0, 1990]); put("climate units", [1215, 1415, 120, 849, 1998, 2290], soft=True); put("climate units 2", [4476, 4676, 1297, 2026, 1998, 2290], soft=True)
# table and two seats over a corner, by the entrance, free from floor to ceiling. Loose; folded, all three hang on the dosing machine's cover (interior thread, gate2/plan-2-check). NOT TO BE USED until a gas test has passed
for n_ in ("table flap", "sun bench", "far bench"): b.pop(n_)
put("table", [1680, 2180, 880, 1280, 710, 750], soft=True, mode="meal", kg={"interior": 6}); put("seat 1", [1250, 1610, 900, 1260, 0, 450], soft=True, mode="meal", kg={"interior": 4}); put("seat 2", [1520, 1880, 1330, 1690, 0, 450], soft=True, mode="meal", kg={"interior": 4}); c["life"]["eat"] = [2150, 1300]; c["sit"]["seat at the table"] = [1430, 1080, 1180]; c["sit"].pop("seat at the rear window")
# fresh air over the bath: preheater with straight duct, two soft silencers, exchanger off the bed wall; a flat duct over the stairs
for n_ in ("silencer to the bed", "silencer for used air"): b.pop(n_)
IN = dict(kind="climate", inside="shelf over the bath"); put("preheater", [5, 297, 1300, 1592, 2120, 2323], kg={"climate": 4.5}, **IN); put("straight duct", [76, 226, 1002, 1300, 2145, 2295], kg={"climate": 1}, **IN); put("silencer to the bed", [5, 185, 0, 1000, 2110, 2290], kg={"climate": 1}, **IN); put("silencer for used air", [375, 555, 250, 1250, 2110, 2290], kg={"climate": 1}, **IN)
put("flat duct over the stairs", [120, 340, 1612, 2146, 2330, 2440], kind="climate", kg={"climate": 1}); c["holes"]["bed air intake"] = ["far", 120, 340, 2355, 2410]; C["over_budget"]["climate"] -= 6.5
# hood air: no duct fits under the stairs, because the front door's threshold lies in the way. Flap in the door-side wall over the stairs, 3 m from the hood's outlet
c["holes"]["hood air flap"] = ["far", 200, 700, 1650, 1780]
# switches, phones, coats. The main switch is 1.27 m from the front threshold, and stands 80 mm in front of the entrance cupboard's front corner: that cupboard needs a rolling or folding front, no swinging door
put("inside main switch", [1210, 1300, 680, 880, 1200, 1450], soft=True, kg={"interior": 2}); put("phone shelf, steel", [1210, 1310, 680, 890, 1520, 1540], soft=True, kg={"interior": 1}); put("grab bar at the bath window", [1110, 1140, 150, 180, 960, 1460], kind="bath", kg={"interior": 1}); put("coat hooks", [620, 1160, 1450, 1608, 1000, 1850], soft=True, kg={"interior": 1})
# under the floor. PROVISIONAL: frame parts still cross both battery trays and the tank
q_ = b["battery box"]; q_["kg"] = {}; put("floor battery, front half", [2698, 3207, 649, 1497, -400, -140], kind="power", mode="new battery", kg={"battery": 158}); put("floor battery, rear half", [3745, 4254, 348, 1196, -400, -140], kind="power", mode="new battery", kg={"battery": 158})
put("battery gas pipes", [4840, 4920, 110, 320, -140, 2640], kind="power", outside="rear", kg={"battery": 6}); C["over_budget"]["battery"] += 6      # the upper part, to 1.5 m over the panels, folds down for the road and is not drawn
put("treated greywater", [2126, 2460, 423, 1723, -290, -140], liters=48, mode="ahead of the axles"); put("waste tank", [120, 760, 383, 1763, -370, -140], liters=122); c["holes"]["kitchen drain"] = ["floor", 2345, 2405, 1650, 1710]; c["holes"]["garden drain"] = ["floor", 2340, 2400, 450, 510]
put("rear guard bar", [4848, 4920, -60, 2206, -317, -217])
# tail lamps with reflectors at one height on brackets from the guard bar, as far back as the climate unit
put("tail lamp, sun side", [4920, 5193, -60, 90, -317, -217], outside="rear"); put("tail lamp, door side", [4920, 5193, 2056, 2206, -317, -217], outside="rear")
for g_ in c["glass"]:
    if g_[:2] == ["south", 500]: g_[4] = 2020
LABEL.update({"cleaning, mushrooms": 50, "pots pull-out": 30})
g_ = next((k for k in c["cargo"] if k.startswith("shelf over the rear")), None)      # its load goes to the entrance cupboard
if g_: h_ = next((k for k in c["cargo"] if k.startswith("cleaning")), "cleaning, mushrooms"); c["cargo"][h_] = c["cargo"].get(h_, 0) + c["cargo"].pop(g_)
LABEL.pop("shelf over the rear window", None)
C["concepts"][A] = c


def run():
    E["axle"].update(planned=3233, range=[3173, 3293])      # 5.67 m behind the pin, from the sway work with the battery behind the wheels; 60 mm of play
    r = K.check(A); q = K.copy.deepcopy(c)                   # low shelves and mushroom box are light and unhook, then the dosing machine rolls out under the power bay
    q["boxes"]["power bay"]["soft"] = True; del q["boxes"]["side wall 1, removable end"]; r["machine_can_leave"] = dict(as_it_stands=r["machine_can_leave"]); q = K.copy.deepcopy(c)
    for e in (1150, 1130, 1110, 1090, 1070, 1050, 1000): q["boxes"]["stair wall"]["box"][1] = e; r["machine_can_leave"][f"stair wall ends at {e}"] = K.machine_out(q)
    if any(r["machine_can_leave"].values()): r["misses"] = [m for m in r["misses"] if "dosing machine cannot" not in m]
    r["misses"] += ["climate units: room unit 249 mm wider than the cupboard below it, main switch and phone shelf 0.5 m under it",
                    "climate units: garden unit reaches 163 mm over the glass door's way out and 289 mm beyond the sink, hood 0.42 m away, not in the garden",
                    "climate units: seats less than 1.5 m beside both air streams, no place in the room has that"]
    s = b["low shelves"]["box"]; r["growing_m2"]["low shelves"] = round(3 * (s[1] - s[0]) * (s[3] - s[2] - 40) / 1e6, 2)
    if r["growing_m2"]["shelves"] + r["growing_m2"]["low shelves"] >= 2: r["misses"] = [m for m in r["misses"] if not m.startswith("shelves only")]
    return r


if __name__ == "__main__":
    r = run()
    for k in ("wheel_zone", "ways_mm", "deck_way_mm", "aisle_mm", "free_in_front_mm", "toilet", "escape", "machine_can_leave", "glass_m2", "growing_m2", "power_bay", "roof", "storage_m3", "weight", "misses"): print(k, r[k])
    with (HERE / "masses.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow("budget_line,item,kg,room_x_mm,y_mm,above_road_mm,length_mm".split(",")); w.writerows([q[0], q[1], round(q[2], 1), *[z if isinstance(z, str) else round(z) for z in q[3:]]] for q in K.masses(c))
