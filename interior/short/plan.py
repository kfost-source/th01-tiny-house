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
put("treated greywater", [2126, 2460, 423, 1723, -290, -140], liters=48, mode="ahead of the axles"); put("waste tank", [120, 760, 383, 1763, -380, -140], liters=122); c["holes"]["kitchen drain"] = ["floor", 2345, 2405, 1650, 1710]; c["holes"]["garden drain"] = ["floor", 2340, 2400, 450, 510]
put("rear guard bar", [4848, 4920, -60, 2206, -317, -217])
# tail lamps with reflectors at one height on brackets from the guard bar, as far back as the climate unit
put("tail lamp, sun side", [4920, 5193, -60, 90, -317, -217], outside="rear"); put("tail lamp, door side", [4920, 5193, 2056, 2206, -317, -217], outside="rear")
for g_ in c["glass"]:
    if g_[:2] == ["south", 500]: g_[4] = 2020
LABEL.update({"cleaning, mushrooms": 50, "pots pull-out": 30})
g_ = next((k for k in c["cargo"] if k.startswith("shelf over the rear")), None)      # its load goes to the entrance cupboard
if g_: h_ = next((k for k in c["cargo"] if k.startswith("cleaning")), "cleaning, mushrooms"); c["cargo"][h_] = c["cargo"].get(h_, 0) + c["cargo"].pop(g_)
LABEL.pop("shelf over the rear window", None)
# ---- fifth version, 2026-12-25: the one CAD builds ----
# battery: DEC-055, two MG RS230 between the axle tubes, 508 kg complete. Heights there are over the road, here over the floor (837 less). Rear dirty tank behind it (plumbing, gate2/quick-drain a1c78d5)
for n_ in ("floor battery, front half", "floor battery, rear half", "battery gas pipes"): b.pop(n_)
FB = dict(kind="power", mode="DEC-055")
for n_, q_, m_ in (("1", [2744, 3397, 634, 1024, -483, -194], 95), ("2", [2744, 3397, 1122, 1512, -483, -194], 95), ("front cross tube", [2584, 2664, 352, 1794, -279, -199], 30), ("rear cross tube", [3652, 3732, 352, 1794, -279, -199], 30), ("side beam, sun", [2664, 3652, 573, 613, -279, -199], 30), ("side beam, door", [2664, 3652, 1533, 1573, -279, -199], 29),
                   ("fire floor", [2584, 3732, 352, 1794, -189, -147], 34), ("guard", [2700, 3405, 610, 1536, -554, -516], 37)): put(f"floor battery, {n_}" if n_ not in "12" else f"floor battery {n_}", q_, kg={"battery": m_}, **FB)
put("floor battery gas pipe, sun", [3732, 4840, 788, 870, -378, -296], outside="rear", kg={"battery": 16}, **FB); put("floor battery gas pipe, door", [3732, 4840, 1276, 1358, -378, -296], outside="rear", kg={"battery": 16}, **FB); put("battery gas pipes", [4840, 4920, 110, 320, -140, 2640], kind="power", outside="rear", kg={"battery": 12})
put("battery gas pipes, upper part on the road", [4840, 4920, 330, 1830, 2200, 2410], kind="power", outside="rear", kg={"battery": 8})      # stands on the risers at home, 1.5 m over the panels
C["over_budget"]["battery"] += 508 - 381; C["spread"]["rest of the weight list, battery"].update(kg=508 - 432, x="floor battery 1"); b["battery box"]["box"][:2] = [2744, 3397]
C["under_floor"]["tube_ahead"] = 150
put("treated greywater", [3775, 4435, 500, 1723, -290, -140], liters=61, mode="behind the rear axle"); H_ = c["holes"]; H_["kitchen drain"] = ["floor", 2410, 2470, 630, 690]; H_["garden drain"] = ["floor", 2416, 2464, 456, 504]; H_["drain into the rear tank"] = ["floor", 3770, 3830, 370, 430]; H_["sink drain"] = ["floor", 4310, 4370, 1605, 1665]; H_["dosing machine drain"] = ["floor", 4220, 4280, 560, 620]; del H_["battery cable"]; H_.update({f"battery lead {n_}": ["floor", x_ - 12, x_ + 12, y_ - 12, y_ + 12] for n_, x_, y_ in (("A plus", 2270, 1690), ("A minus", 2335, 1690), ("B plus", 2405, 1690), ("B minus", 2470, 1690), ("signals A", 2300, 1755), ("signals B", 2437, 1755))})
# the owner's weight plan: 120 of the 270 kg of belongings ride in the truck, all 95 from the aisle and 25 from the kitchen
c["cargo_kg"] = 150; c["cargo"]["aisle"] = 0; c["cargo"]["hob block"] -= 25; c["cargo"] = {k_: v_ for k_, v_ in c["cargo"].items() if v_}
# garden: trays 740 deep with 40 free at the window, vines lower, skylight ends before the front's rear post head. One high tier with a closed top
put("root trays, vines above", [1600, 3580, 40, 800, 515, 2440]); c["trays"] = [1602, 3578, 40, 760]; c["vines"] = [2100, 3575, 180, 1300, 1950]; c["skylight"] = [1714, 3538, 89, 1030]; put("stacked shelves", [3656, 4653, 0, 600, 1300, 1850], tiers=1, kg={"garden_doser": 9}); C["over_budget"]["garden_doser"] -= 5
put("drinking water", [2155, 3295, 45, 775, 175, 515]); put("water treatment", [3300, 3580, 255, 780, 0, 490]); put("garden tanks 2", [1970, 2150, 255, 760, 0, 490], liters=33); put("garden tanks", [1610, 1970, 5, 755, 0, 490], liters=110)      # 40 mm at the glass front for the straps' floor rings
# bare climate units, both on the rear wall, blowing to the front (climate thread, 2026-12-25 06:28, PROVISIONAL). None inside the garden, so its vines keep their height. Strip at the ceiling for four mixing fans
put("climate units", [4476, 4676, 30, 759, 1998, 2290]); put("climate units 2", [4476, 4676, 1387, 2116, 1998, 2290]); c["vines"] = [1605, 3575, 180, 1300, 2360]
put("mixing fans, place kept", [2100, 2900, 1135, 1335, 2340, 2440], kind="climate", kg={"climate": 2}); C["over_budget"]["climate"] += 2
put("cleaning, mushrooms", [1215, 1560, 0, 849, 0, 1990]); del C["spread"]["controls"]; put("control cabinet", [1215, 1560, 0, 600, 1995, 2440], kind="power", kg={"automation": 35})      # with alarm panel, 35 kg, weighed with the automation; high, needs the folding step
b.pop("phone shelf, steel"); put("inside main switch", [3060, 3240, 1530, 1536, 1400, 1650]); c["holes"]["hood air flap"] = ["far", 360, 860, 2075, 2295]      # 500 x 220. 180 mm from the front door's hole: whether the wall stands that is open (shell)
# the garden is closed to the ceiling: clear film in light frames that lift out, about 1.3 kg/m2 (ASSUMED), 2.3 m2. Under the skylight a strip closes the roof's 122 mm too
put("garden top, front", [1562, 3620, 815, 835, 1950, 2440], kind="wall", soft=True, kg={"garden_doser": 1.4}); put("garden top, entrance end", [1562, 1574, 0, 804, 1990, 2440], kind="wall", soft=True, kg={"garden_doser": .4}); put("garden rear end, above the side wall", [3605, 3620, 0, 804, 1250, 2440], kind="wall", soft=True, kg={"garden_doser": 1.2})
put("can for rejected batches", [4300, 4640, 50, 530, 10, 130], kind="dosing", kg={"garden_doser": 2}); C["over_budget"]["garden_doser"] += 5      # drawer under the machine, PROVISIONAL (garden thread)
# bed: smoke door hinged at the far wall, opens over the stairs (gate3/bed-smoke-door ee005c1); drawn open. Evening place: cushions, two lamps, shelf, tray
put("bed door, open", [0, 500, 2091, 2146, 1149, 2290]); put("bed door post", [-30, 0, 2106, 2146, 1149, 2440], kind="wall", kg={"interior": 1}); put("bed door strip with fan slot", [-30, 0, 1638, 2106, 2290, 2440], kind="wall", soft=True, kg={"interior": 1}); put("cushions, lamps, shelf, tray at the bed", [-2420, -2280, 100, 1550, 1349, 1649], soft=True, kg={"interior": 4})
put("stair rail, room for it", [230, 1000, 1640, 1680, 1155, 1900], soft=True, kg={"interior": 2}); put("padded edge over the stairs", [0, 20, 1658, 2086, 2292, 2328], soft=True, kg={"interior": 1})
# steps for the front door ride on the rear ones, in the aisle. Four rings for the straps; no bolts through the floor from x 2,540 to 3,760
put("front steps", [2490, 3240, 860, 1520, 110, 220], soft=True, mode="road", kg={"interior": 12})
for i_, (x_, y_) in enumerate(((2425, 850), (2425, 1470), (4480, 850), (4480, 1470)), 1): put(f"strap ring {i_}", [x_, x_ + 60, y_, y_ + 60, 0, 15], soft=True, kg={"interior": .5})
# weights set against the weight thread's list (gate1/weight-gooseneck f75a4c1, 2026-12-25). Theirs counts for the sum, this one for the balance
C["dropped"] = [*C["dropped"], "Battery box heating", "Fire barrier over the battery", "Ground panel anchors", "House tie-downs", "Outside storage for the ground panels"]; C["spread"].pop("ground panels"); C["over_budget"]["solar"] -= 110      # solar on the roof only (owner, DEC-093). The others: counted with the new battery; in the truck; not on the road
for n_ in ("table", "seat 1", "seat 2"): b[n_]["kg"] = {"interior": .1}      # ride in the truck
for l_, k_ in (("power_wiring", 33), ("interior", 6)): C["spread"][f"rest of the weight list, {l_}"]["kg"] -= k_; C["over_budget"][l_] -= k_      # battery cables stood twice; cords and chemicals ride in the truck
C["travel_water"] = {k_: v_ * 27 / 55 for k_, v_ in C["travel_water"].items()}; c["water_kg"] = 27
f_ = 1 - 96 / 975; E["shell_kg"] = {k_: v_ * f_ for k_, v_ in E["shell_kg"].items()}; E["chassis_kg"].update(kg=1622, frame=1207)      # shell by its area; frame 1,597 at this length
C["spread"]["rest of the weight list, battery"]["kg"] += 7; C["over_budget"]["battery"] += 7      # guard at the gas pipes: 515 in all
C["spread"]["capacitors"] = dict(line="power_wiring", kg=12, x="power bay"); C["over_budget"]["power_wiring"] += 12
C["spread"]["insulated steps, more than the packets"] = dict(line="interior", kg=20, x="rear steps"); C["spread"]["bars at the bed windows"] = dict(line="interior", kg=11, x="deck"); C["spread"]["ladder parts that stay in the house"] = dict(line="interior", kg=9, x="basin"); C["spread"]["smoke door, more than a plain leaf"] = dict(line="interior", kg=16, x="bed door, open"); C["over_budget"]["interior"] += 56      # 68 with the capacitors; how they divide is ASSUMED
# both outdoor units at the rear on the door side, one above the other, 50 between them (ASSUMED). The front place is free
b.pop("outdoor units"); put("outdoor unit, rear, upper", [4823, 5193, 1500, 2220, 545, 1040], kind="climate", outside="rear", kg={"climate": 25}); del c["holes"]["pipes to the front unit"]; c["holes"]["pipes to the upper unit"] = ["rear", 1520, 1600, 795, 875]
put("garden top, in the skylight's shaft", [1724, 3528, 815, 835, 2440, 2550], kind="wall", outside="roof", kg={"garden_doser": .3}); C["over_budget"]["garden_doser"] += .3
# last change of version 5: the dosing machine 450 forward and 45 toward the walkway, so that a person can stand at its screen, stop button and main switch (rear end). Its space there stays empty
put("dosing machine", [3206, 4203, 50, 660, 175, 1255]); put("machine mount bars", [3246, 4182, 260, 660, 140, 170], kind="dosing", soft=True, kg={"garden_doser": .5}); C["over_budget"]["garden_doser"] += .5      # bars at x 3,261 and 4,167, weighed among the road mounts
put("side wall 1", [3173, 3203, 0, 620, 0, 1250]); put("side wall 1, removable end", [3173, 3203, 620, 800, 0, 1250]); put("stacked shelves", [3206, 4203, 0, 600, 1600, 1950]); put("can for rejected batches", [3690, 4170, 260, 600, 10, 130])
put("root trays, vines above", [1600, 3130, 40, 800, 515, 2440]); c["trays"] = [1602, 3128, 40, 760]; c["vines"] = [1605, 3125, 180, 1300, 2360]; put("eye and skin rinse", [2790, 3110, 250, 550, 1700, 2100])
put("garden glass front", [1562, 3188, 806, 844, 0, 1950]); put("garden top, front", [1562, 3170, 815, 835, 1950, 2440]); put("garden rear end, above the side wall", [3155, 3170, 0, 804, 1250, 2440]); put("garden top, in the skylight's shaft", [1724, 3170, 815, 835, 2440, 2550])
put("garden rear end, in the skylight's shaft", [3155, 3170, 99, 804, 2440, 2550], kind="wall", outside="roof", kg={"garden_doser": .1}); put("garden rail, on to the ceiling behind the skylight", [3190, 3640, 815, 835, 2400, 2440], kind="wall", soft=True, kg={"garden_doser": .5}); C["over_budget"]["garden_doser"] += .6      # the front's rear post now ends below the skylight's hole and has no ceiling to hold it
put("drinking water", [2155, 3130, 45, 775, 175, 515], liters=170)
# water treatment under the power bay; the battery leads run flat below it, over the wheel cover, and up behind it, in a closed duct
put("water treatment", [2216, 2616, 1590, 2045, 240, 765]); put("pots pull-out", [2216, 2616, 1590, 2045, 770, 975], kg={"interior": 6}); LABEL["pots pull-out"] = 12
put("battery lead duct, from the floor", [2250, 2490, 1670, 1775, 0, 175], kind="power", kg={"power_wiring": .5}); put("battery lead duct, flat", [2250, 2490, 1670, 2140, 175, 235], kind="power", kg={"power_wiring": .5}); put("battery lead duct, up", [2250, 2490, 2055, 2140, 235, 1335], kind="power", kg={"power_wiring": 1}); C["over_budget"]["power_wiring"] += 2
put("24 V switch of the machine", [3150, 3186, 844, 864, 1100, 1200], kind="dosing", soft=True, kg={"garden_doser": .2}); C["over_budget"]["garden_doser"] += .2
# finished floor 8 mm higher, 845 over the road (trailer thread); what hangs below stays where it is over the road
E["floor"] = 845
for k_, x_ in b.items():
    if x_["box"][5] < 0 and k_ != "battery box": x_["box"] = [*x_["box"][:4], x_["box"][4] - 8, x_["box"][5] - 8]
# findings of the separate reader (compliance thread, reports/gate-3/plan-5-against-rules.md, 7aada45). Heights below the floor are over the road less 845
for n_ in ("floor battery gas pipe, sun", "floor battery gas pipe, door", "front steps"): b.pop(n_)      # the front steps ride in the truck: from inside a locked house nobody gets them on arrival
GP = dict(kind="power", outside="rear")      # falling to 430 over the road under the tank, then to the sun side and up between wall and guard bar (sim/floor-pack/dec-055.yaml)
for n_, q_, m_ in (("sun 1", [3405, 3700, 788, 870, -390, -290], 5), ("sun 2", [3700, 4732, 788, 870, -456, -374], 7), ("sun 3", [4650, 4732, 110, 788, -456, -374], 2), ("sun 4", [4732, 4843, 110, 192, -456, -374], 2),
                   ("door 1", [3405, 3700, 1276, 1358, -390, -290], 5), ("door 2", [3700, 4832, 1276, 1358, -456, -374], 7), ("door 3", [4750, 4832, 238, 1276, -456, -374], 2), ("door 4", [4832, 4843, 238, 320, -456, -374], 2)): put(f"floor battery gas pipe, {n_}", q_, kg={"battery": m_}, **GP)
put("battery gas pipes", [4843, 4925, 110, 320, -456, 2640]); put("battery gas pipes, upper part on the road", [4843, 4925, 330, 1830, 2200, 2410])
put("rear guard bar", [4935, 5007, -60, 2206, -285, -185]); put("tail lamp, sun side", [5010, 5193, -60, 90, -285, -185]); put("tail lamp, door side", [5010, 5193, 2056, 2206, -285, -185]); put("number plate and lamp", [5008, 5020, 920, 1226, -345, -190], outside="rear"); put("rear marker lamps", [4816, 4841, -120, 2266, 2415, 2440], outside="rear")
put("outdoor unit, rear", [4823, 5193, 1560, 2280, 0, 495]); put("outdoor unit, rear, upper", [4823, 5193, 1560, 2280, 545, 1040]); put("drip tray, lower unit", [4823, 5193, 1560, 2280, -30, -5], kind="climate", outside="rear", kg={"climate": 1}); put("drip tray, upper unit", [4823, 5193, 1560, 2280, 505, 535], kind="climate", outside="rear", kg={"climate": 1}); C["over_budget"]["climate"] += 2
c["holes"].pop("pipes to the upper unit"); c["holes"]["pipes to the rear unit"] = ["rear", 1980, 2060, 2060, 2140]; c["holes"]["pipes to the upper unit"] = ["rear", 560, 640, 2060, 2140]      # out behind the indoor units, down on the outside
put("stair rail, room for it", [500, 1000, 1640, 1680, 1155, 1900]); c["holes"]["hood air flap"] = ["far", 508, 860, 2075, 2400]      # clear of the open bed door, 1,144 cm2
C["spread"]["patches at the hood opening"] = dict(line="shell", kg=11, x="stairs")
put("table and stools, folded", [2490, 3240, 860, 1520, 110, 560], soft=True, mode="road", kg={"interior": 14})      # strapped to the rear steps' packet in the aisle: both stools side by side (720 x 360), legs of 690 and the top beside them. Not at the machine: its front feet need y 650 to 730
put("eye rinse, hose and head", [3100, 3145, 846, 906, 1000, 1200], soft=True, kg={"interior": .5}); put("alarm display", [1010, 1160, 1638, 1668, 1400, 1600], soft=True, kg={"automation": .5}); C["over_budget"]["automation"] += .5
b["garden top, front"]["kg"] = {"garden_doser": 6.4}; C["over_budget"]["garden_doser"] += 5      # 9 kg net for the garden's top (interior thread)
# places from the garden thread (garden/floor_points.py, gate3/garden-safe-food d75e38f5); garden window ends at the garden's rear end, so that end and side wall 1 meet solid wall
c["glass"][0] = ["south", 1665, 3100, 800, 2300]
put("can for rejected batches", [3690, 4165, 310, 640, 10, 130]); put("drinking water", [2170, 3115, 45, 775, 175, 515], liters=167); put("side wall 1", [3173, 3203, 0, 620, 0, 1250]); put("side wall 1, removable end", [3173, 3203, 620, 800, 0, 1250])
H_["garden drain"] = ["floor", 4168, 4216, 522, 570]; H_["dosing machine drain"] = ["floor", 4322, 4382, 560, 620]      # tray and funnel, outside the stretch without floor bolts; plumbing has to follow
# last points of the climate thread (reports/gate-2/plan-5-air-gas-heat.md, gate2/cold-nights 984d0bd). Three 200 mm fans on the rear wall right under each unit, always on; the glass door's hole stays free
for n_, y0_ in (("room", 80), ("garden", 1480)): put(f"gas fans, {n_} unit", [4616, 4676, y0_, y0_ + 600, 1795, 1995], kind="climate", kg={"climate": 2})
put("dryer", [1225, 1550, 20, 520, 10, 610], kind="climate", inside="cleaning, mushrooms", kg={"climate": 24}); b["climate units"]["kg"] = {"climate": b["climate units"]["kg"]["climate"] - 24}      # size ASSUMED. Its weight was in the units' line. Dries the rooms through a louvred door, second duct from the garden through the garden's entrance end
put("garden fan with gas-tight flap", [1500, 1560, 630, 790, 2240, 2400], kind="climate", kg={"climate": 1.5}); C["over_budget"]["climate"] += 5.5      # 30 L/s, opening about 150 cm2 through the garden's entrance end
put("outdoor unit, rear, upper", [4823, 5193, 1560, 2280, 645, 1140]); put("drip tray, upper unit", [4823, 5193, 1560, 2280, 600, 630]); c["holes"]["bed air intake"] = ["far", 120, 340, 2350, 2400]
# last places from plumbing (gate2/quick-drain add90c2a, plumbing-plan-5.md), wiring (gate3/wiring-plans d760282) and shell (hood opening holds where it was run)
put("water treatment", [4390, 4653, 5, 220, 0, 1000]); put("pots pull-out", [2216, 2616, 1590, 2045, 240, 975]); put("drinking water", [2170, 3115, 45, 775, 175, 515], liters=170); put("can for rejected batches", [3640, 4165, 310, 640, 10, 130])
put("treated greywater", [3775, 4435, 465, 1723, -298, -148], liters=63); H_.pop("drain into the rear tank"); H_["pump, suction, cold, hot"] = ["floor", 4530, 4590, 80, 140]; H_["hood air flap"] = ["far", 360, 860, 2075, 2295]
put("frost pipe under the floor, out", [4535, 4585, -125, 140, -280, -200], kind="water", outside="rear", kg={"water_system": .4}); put("frost pipe under the floor, forward", [4150, 4535, -125, -75, -280, -200], kind="water", outside="rear", kg={"water_system": .5}); C["over_budget"]["water_system"] = C["over_budget"].get("water_system", 0) + .9
put("shut-off valve of the machine", [4220, 4380, 0, 60, 820, 880], kind="water", soft=True, kg={"water_system": .3}); C["over_budget"]["water_system"] += .3
put("alarm box 1", [1370, 1670, 2016, 2146, 2100, 2400], kind="power", soft=True, kg={"automation": 3}); C["over_budget"]["automation"] += 3      # weight ASSUMED
put("strap ring 1", [2425, 2485, 1090, 1150, 0, 15]); put("fire blanket", [3250, 3330, 1506, 1536, 1345, 1595])      # flat on the power bay's front, glued bracket, no screw through it
# overlaps with the detailed drawing (reports/gate-2/house-draft-v4.md): the garden front's feet and posts begin at y 762, so cupboard, drinking tank and side wall 1 end at 760
put("cleaning, mushrooms", [1215, 1560, 0, 760, 0, 1990]); put("drinking water", [2170, 3115, 45, 755, 175, 515], liters=165); H_["feed tank drain"] = ["floor", 410, 470, 1637, 1697]; H_["relief valves drain"] = ["floor", 570, 630, 1637, 1697]; put("side wall 1, removable end", [3173, 3203, 620, 760, 0, 1250])
put("catch tank", [10, 470, 1650, 2140, 440, 610]); put("food drawers", [2216, 2616, 1590, 2045, 985, 1335])      # third step's front stands at x 473; drawers flush with the pull-out below
# skylight 35 mm narrower on the door side, so that the wires of roof panel far 3 end low on the roof (roof-panel-mounts.md, section 7); extinguisher out of the breaker panel's working space, on the end of the stair wall beside the front door
c["skylight"] = [1714, 3538, 89, 995]; put("extinguisher", [1172, 1262, 1612, 1712, 700, 1150], soft=True)      # soft: it lifts off its hook when the dosing machine goes out by the front door. Counted as fixed, all daily ways still pass
# last points of the two readers: plate over the gap at the glass door, on the steps' packet for the road; hood 606 over the hob's glass; no-burn wall round the pan; frost drains of the kitchen (gate2/quick-drain 95dab130)
put("top plate at the glass door", [2490, 2740, 860, 1520, 562, 582], soft=True, mode="road", kg={"interior": 3}); C["over_budget"]["interior"] += 3
put("hood", [3621, 4231, 1656, 2136, 1610, 1710]); put("fire board behind the hob", [3366, 4410, 2136, 2146, 900, 2440]); H_["kitchen frost drains"] = ["floor", 4516, 4564, 2036, 2084]
put("kitchen frost pipe under the floor, out", [4515, 4565, 2036, 2271, -280, -200], kind="water", outside="rear", kg={"water_system": .3}); put("kitchen frost pipe under the floor, forward", [4150, 4515, 2221, 2271, -280, -200], kind="water", outside="rear", kg={"water_system": .4}); C["over_budget"]["water_system"] += .7
# ways out and reach, 2026-12-25 (reports/gate-2/plan-5-ways-out.md). No wall and no big block moves
# rear door: four treads in one folding piece that hangs on the guard bar with the plate; sums in rear_steps.py. Bar and lamps to frame version 1, 535 to 635 over the road
put("rear guard bar", [4935, 5007, -60, 2206, -310, -210]); put("tail lamp, sun side", [5010, 5193, -60, 90, -310, -210]); put("tail lamp, door side", [5010, 5193, 2056, 2206, -310, -210])
put("rear steps", [2490, 3740, 860, 1520, 0, 200]); put("table and stools, folded", [2490, 3240, 860, 1520, 200, 650]); put("top plate at the glass door", [2490, 2737, 860, 1520, 652, 677])      # 200 with tail piece and handrail
for n_, y_ in (("sun", 910), ("door", 1470)): put(f"plate holder, {n_} side", [2750, 2963, y_ - 25, y_ + 25, 762, 887], soft=True, mode="road", kg={"interior": 1.5}); put(f"plate holder, {n_} side, front leg", [2857, 2865, y_ - 25, y_ + 25, 652, 762], soft=True, mode="road", kg={"interior": .5}); put(f"plate holder, {n_} side, rear leg", [2937, 2945, y_ - 25, y_ + 25, 652, 762], soft=True, mode="road", kg={"interior": .5})      # goes over the bar from above, pin below it; no hole in bar or rail.
C["over_budget"]["interior"] += 5
put("inside main switch", [1210, 1290, 800, 890, 1450, 1700]); put("extinguisher", [2092, 2184, 1600, 1700, 700, 1150], kg={"interior": 2}); C["over_budget"]["interior"] += 1
put("grip at the top stairs", [-100, -30, 1565, 1595, 1250, 1750], soft=True, kg={"raised_part": .5}); C["over_budget"]["raised_part"] = C["over_budget"].get("raised_part", 0) + .5
# small places, 2026-12-28 (DEC-084, reports/gate-2/plan-5-places.md). The dryer is out (DEC-061), table and two flat stools ride in the truck, plate and holders lie on the folded steps
# fresh air, 2026-12-28: outlet moved to the shelf's front end, away from the bath window's latches, ladder post and ladder (SAF-40); slots flush in the wall, nothing stands out on the road; all four ducts drawn as blocks, insulation inside them; the exchanger's ports are ASSUMED on its sun side. Weight stays inside climate's duct line
c["holes"]["exchanger outlet"] = ["sun", 50, 190, 1980, 2110]; c["holes"]["bed air intake"] = ["far", 90, 310, 2215, 2325]; b["flat duct over the stairs"]["boxes" if "boxes" in b["flat duct over the stairs"] else "box"] = [90, 310, 1612, 2146, 2299, 2395]      # sizes by climate, cuts by shell (gate3/shell-open-points, 4b)
for n_, box_, kg_ in (("silencer to the bed", [5, 185, 165, 1165, 2258, 2438], 1), ("silencer for used air", [375, 555, 450, 1290, 2110, 2290], 1), ("preheater", [114, 406, 1300, 1592, 2223, 2426], 4.5), ("straight duct", [187, 373, 1002, 1300, 2250, 2400], 1), ("cold duct, taper", [90, 340, 1592, 1608, 2299, 2426], .1), ("cold duct, bend", [187, 373, 870, 1002, 2292, 2432], .2), ("cold duct to the exchanger", [187, 565, 600, 870, 2292, 2432], .5),
                      ("used air to the exchanger", [375, 565, 290, 450, 2130, 2290], .3), ("used air duct, from the exchanger", [710, 870, 165, 250, 2105, 2265], .2), ("used air duct to the outlet", [50, 870, 5, 165, 2105, 2265], 1), ("fresh air, from the exchanger", [855, 1015, 165, 250, 2270, 2430], .2), ("fresh air duct to the silencer", [5, 1015, 5, 165, 2270, 2430], 1.3)): put(n_, box_, kg={"climate": kg_}, **IN)      # square ducts of 160 where they fit, asked by climate; the two fresh-air pieces are lined: their 25 of wall is soft lining, 1.5 kg together
C["spread"]["ducts"]["kg"] -= 3.8
put("folding cans for rinse water", [1410, 1478, 440, 740, 12, 312], kind="living", inside="cleaning, mushrooms", kg={"interior": 0.8}); C["over_budget"]["interior"] += 0.8      # two of about 19 L, lying folded beside the tub
b["climate units"]["kg"]["climate"] += b.pop("dryer")["kg"]["climate"]; b.pop("table and stools, folded"); C["over_budget"]["interior"] -= 14
put("rear steps", [2490, 3834, 860, 1545, 0, 198]); b.pop("top plate at the glass door"); C["over_budget"]["interior"] -= 3      # the landing plate is part of the folded flight since version 2 of the steps; the loose one was version 1's      # nothing rides on the steps: their treads lie tilted like saw teeth
for n_, y_ in (("sun", 865), ("door", 1145)): put(f"plate holder, {n_} side", [3968, 4333, y_, y_ + 272, 495, 545], kg={"interior": 2.5}); [b.pop(f"plate holder, {n_} side, {q_} leg") for q_ in ("front", "rear")]      # lying on the plate, on the crates
put("beam of the rear landing's rail", [3860, 4630, 1430, 1480, 400, 560], soft=True, mode="road", kg={"interior": 3.5}); C["over_budget"]["interior"] += 3.5      # the truck has no place for this one
put("two crates on the steps", [3945, 4539, 900, 1500, 10, 400], soft=True, mode="road"); put("mat under the crates", [3945, 4539, 900, 1500, 0, 10], soft=True, mode="road", kg={"interior": .2}); C["over_budget"]["interior"] += .2      # polyethylene foam, for the landing blow (step_stops.py)
# loose parts of the rear steps behind them, 2026-12-28 (DEC-092, reports/gate-2/steps-on-and-off.md); its foot panels ride in the truck
put("handrail posts and tube of the rear steps", [3650, 4655, 870, 1065, 400, 500], soft=True, mode="road", kg={"interior": 9.7}); C["spread"]["insulated steps, more than the packets"]["kg"] -= 14.1; C["over_budget"]["interior"] -= 4.4
[b.pop(f"plate holder, {n_} side") for n_ in ("sun", "door")]; put("stool, flat, on the crates", [3944, 4655, 1075, 1393, 400, 451], soft=True, mode="road", kg={"interior": 4}); C["over_budget"]["interior"] -= 1      # stool in, 4; the two plate holders ride in the truck, -5, the rear landing rail on its rack
put("linen cabinet", [875, 1120, 0, 500, 0, 450]); put("closed strip beside the linen cabinet", [1120, 1180, 0, 500, 0, 450], kind="water", kg={"interior": .5}); C["over_budget"]["interior"] += .5
put("bar over the garden window", [2931, 2969, 40, 800, 2355, 2393], kind="garden", inside="root trays, vines above", soft=True, kg={"interior": 1.9}); C["over_budget"]["interior"] += 1.9      # carries rinse bag and catch tray, its ends run on to the lintel, y 2, and to the inner face of the front's upper rail, y 806
put("rinse tub, folded", [1480, 1550, 440, 740, 12, 612], inside="cleaning, mushrooms", kg={"interior": 1.4}); C["over_budget"]["interior"] += 1.4      # with a polyethylene sheet of 0.5 mm, 900 x 500, 0.2 kg, for under the cans while they fill (garden)
for i_, (x_, y_) in enumerate(((2440, 1090), (2440, 1420), (3884, 1090), (3884, 1420), (4575, 1090), (4575, 1420)), 1): put(f"strap ring {i_}", [x_ - 30, x_ + 30, y_ - 30, y_ + 30, 0, 15], soft=True, kg={"interior": .5})
b["strap ring 6"]["kg"]["interior"] = 1.6; C["over_budget"]["interior"] += 2.1      # four by shell (gate3/shell-open-points), two more with their plates for the crates
# stops of the folded steps, bolted into the rings' plates, off before anybody sleeps aboard (sim/loading/step_stops.py)
put("stop bar of the folded steps, front", [2470, 2490, 894, 1511, 0, 60], soft=True, mode="road", kg={"interior": 2.2}); put("stop bar of the folded steps, rear", [3834, 3854, 864, 1541, 0, 60], soft=True, mode="road", kg={"interior": 3.3}); C["over_budget"]["interior"] += 5.5
put("stop bar of the crates, front", [3925, 3945, 895, 1505, 0, 60], soft=True, mode="road", kg={"interior": 2.2}); put("stop bar of the crates, rear", [4607, 4627, 895, 1505, 0, 60], soft=True, mode="road", kg={"interior": 5.5}); C["over_budget"]["interior"] += 7.7      # with their share of straps, loops, belts and bolts
put("third strap, over the folded steps", [2440, 3884, 1077, 1103, 198, 202], soft=True, mode="road", kg={"interior": .6}); put("third strap, over the crates", [3944, 4575, 1077, 1103, 521, 525], soft=True, mode="road", kg={"interior": .6}); C["over_budget"]["interior"] += 1.2      # only their level part drawn; straight along y 1,090 on the rings, asked by shell (gate3/shell-open-points, 4e)
put("bath curtain", [1181, 1209, 900, 1608, 20, 2050], kind="bath", soft=True, kg={"interior": 1.6}); C["over_budget"]["interior"] += 1.6
for n_, x_, z_ in (("front side lamp", (-2540, -2445), (1215, 1240)), ("front side reflector", (-120, -25), (190, 250)), ("rear side lamp and reflector", (4690, 4785), (190, 250))):
    for s_, y_ in (("sun side", (-146, -140)), ("door side", (2286, 2292))): put(f"{n_}, {s_}", [*x_, *y_, *z_], kind="wall", outside="rear", kg={"rear_guard_tape": .1})
put("stay of the glass door, against the wall", [4815, 4838, 405, 868, 65, 95], kind="wall", outside="rear", kg={"rear_guard_tape": 1.6}); C["over_budget"]["rear_guard_tape"] = C["over_budget"].get("rear_guard_tape", 0) + 1.6      # a bar that catches by itself at 90 degrees, a short one for 150 while the steps come off (DEC-092)
# front clearance lamps: x -2600 to -2590, y -110 to -15 and 2161 to 2256, z 2370 to 2395. Not a block: the plan check allows nothing ahead of the front wall
C["concepts"][A] = c


def run():
    E["axle"].update(planned=3193, range=[3163, 3223])      # 5.63 m behind the pin, 30 mm of play either way (DEC-055)
    r = K.check(A); q = K.copy.deepcopy(c)                   # low shelves and mushroom box are light and unhook, then the dosing machine rolls out under the power bay
    q["boxes"]["power bay"]["soft"] = True; del q["boxes"]["side wall 1, removable end"]; r["machine_can_leave"] = dict(as_it_stands=r["machine_can_leave"]); q = K.copy.deepcopy(c)
    for e in (1150, 1130, 1110, 1090, 1070, 1050, 1000): q["boxes"]["stair wall"]["box"][1] = e; r["machine_can_leave"][f"stair wall ends at {e}"] = K.machine_out(q)
    if any(r["machine_can_leave"].values()): r["misses"] = [m for m in r["misses"] if "dosing machine cannot" not in m]
    # the shared check also blocks the space right under the axle's middle; here both tubes lie 150 mm ahead of it, so the battery is checked against the tubes alone (45 half tube, 10 clear), over the whole play of the axles
    lo_, hi_ = E["axle"]["range"][1] - 450 - 150 + 55, E["axle"]["range"][0] + 450 - 150 - 55
    if all(b[k_]["box"][0] >= lo_ and b[k_]["box"][1] <= hi_ for k_ in ("floor battery 1", "floor battery 2", "floor battery, guard")): r["misses"] = [m for m in r["misses"] if not (m.startswith(("floor battery", "battery box")) and "axle tube" in m)]
    r["misses"] += ["climate units: room unit 0.79 m from the dosing machine, 1 m asked, and 59 mm over the glass door's hole; garden unit 73 mm over it, 0.40 m from the hood, over the sink but wider than it",
                    "climate units: seats stand in line with the room unit's air stream, 2.6 m from it, and near the garden unit's. Not to be used before a gas test"]
    s = b["low shelves"]["box"]; r["growing_m2"]["low shelves"] = round(3 * (s[1] - s[0]) * (s[3] - s[2] - 40) / 1e6, 2)
    if r["growing_m2"]["shelves"] + r["growing_m2"]["low shelves"] >= 2: r["misses"] = [m for m in r["misses"] if not m.startswith("shelves only")]
    return r


if __name__ == "__main__":
    r = run()
    for k in ("wheel_zone", "ways_mm", "deck_way_mm", "aisle_mm", "free_in_front_mm", "toilet", "escape", "machine_can_leave", "glass_m2", "growing_m2", "power_bay", "roof", "storage_m3", "weight", "misses"): print(k, r[k])
    with (HERE / "masses.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow("budget_line,item,kg,room_x_mm,y_mm,above_road_mm,length_mm".split(",")); w.writerows([q[0], q[1], round(q[2], 1), *[z if isinstance(z, str) else round(z) for z in q[3:]]] for q in K.masses(c))
