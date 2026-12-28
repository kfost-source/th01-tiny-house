# 8. Dosing bay module

>!! **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** This house exists only on paper. Released drawings, a reading by licensed people, building and testing are all still to come.

**You can build this without the house.** The Nutrient Dosing Machine is its own project and is used unchanged. This page covers the bay around it.

{{BOM}}

## D1. Get the dosing machine {pagestep}

**Time:** 15 person-hours (8 to 30), a guess. **People:** 1. **Skill:** experienced hobby builder. **Then wait** 30 days.

**First finish:** P5.

>!! 162 kg on casters.

* [Nutrient Dosing Machine, version 3.11]{Qty: 1}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Build or buy one from [its own project](https://github.com/kfost-source/nutrient-dosing-machine). Only its price is counted here, its hours are left out.
2. It is a design on paper too, the first one is still to be built.
3. Pass its own bench tests before it comes near this house.

**Hold point:** The machine's own test list. **Limit:** All of its bench tests passed, with water. (Source: ICD-01)

## D2. Bay, tray, lock and road mounts {pagestep}

**Time:** 45 person-hours (25 to 80), a guess. **People:** 2. **Skill:** experienced hobby builder.

**First finish:** I1, D1.

>!! Acid on skin and in eyes. Machine breaks loose.

* [Bay walls, locked door, tray, ramp, road mounts]{Qty: Some}
* [Common hand tools]{Qty: 1, Cat: tool}
* [Torque wrenches, 5 to 300 N·m, with a calibration paper]{Qty: 1, Cat: tool}
* [Glue roller, notched spreader, scales and a timer]{Qty: 1, Cat: tool}

1. Build the side walls, the locked door and the vent to outdoors.
2. The machine stands at x 3,206 to 4,203 mm; screen, stop and main switch are on its rear end and stay in reach. The can for rejected batches gets a drawer under it, x 3,640 to 4,165, that slides out to the walkway.
3. Set the tray, then roll the machine in over the ramp.
4. Bolt the road mounts. **The machine still lacks mounting points,** so finishing this step has to wait.
5. Roll it out again once, to prove that it can leave.

>! **STILL TO BE DRAWN:** The machine's mounting points for the road.

**Hold point:** Tray, distance and way out. **Limit:** Tray holds 110% of the largest bottle. 0.5 m or more from the power bay. The machine passes with 10 mm each side. (Source: SAF-15, SAF-39)

## D3. Water, drain and level unit {pagestep}

**Time:** 26 person-hours (14 to 45), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** D2, G5, W5.

>! **Licensed person:** licensed plumber. See [who must do what](licensed.md).

>!! Plant food in the drinking water.

* [Level unit between sensors and machine]{Qty: 1}
* [Common hand tools]{Qty: 1, Cat: tool}
* [24 V bench supply with current limit]{Qty: 1, Cat: tool}
* [Laptop with the project's test programs]{Qty: 1, Cat: tool}

1. Fill the machine through an open drop only; a joined pipe is forbidden.
2. Connect the outlets to the three loops and the drain hose to the can under the machine, **a tank is forbidden for it**.
3. Fit the small unit between the level sensors and the unchanged machine.

**Hold point:** Dye test. **Limit:** Dye at ten times strength, pressure lost: none at any tap after 24 h. (Source: SAF-11, ICD-02)

## D5. Eye and skin rinse, before any acid {pagestep}

**Time:** 6 person-hours (3 to 12), a guess. **People:** 2. **Skill:** experienced hobby builder.

**First finish:** D2, G5.

>!! Acid in an eye with no water within reach.

* [Eye and skin rinse, 15 minutes without power]{Qty: 1}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Its place by floor plan 5: in front of the garden glass, 27 kg when full, empty on the road.
2. Its place by floor plan 5 is in front of the garden's glass. Hang the rinse that works without power, about 27 kg full, on two fixings, with the raised grate below it. It gets its own clean water and joins no pipe of the house.
3. Fill it. Water of 16 to 38 °C, changed as its maker asks.
4. Start it with one hand and let it run for 15 minutes with all power off. The water goes into its own catch of 25 L or more, the dirty tanks are forbidden for it.
5. Walk to it from the machine with eyes shut.
6. For every drive: acid locked away first, then empty the rinse. At the new place fill and try it first, then open the acid.

>! **STILL TO BE DRAWN:** Its fixing. No product chosen.

>i **Open: how it hangs there and whether the way to it is free;** floor plan 5 gives only the place. Until this step has passed, **no acid container is opened or brought aboard.** The bottle station of under 1 L is too small to count.

**Hold point:** The rinse itself, with water, no power. **Limit:** 15 minutes at 1.5 L/min or more, both eyes, hands free after one movement; reached from the machine in 10 s with eyes shut (ASSUMED); nothing in the way. (Source: SAF-15, M-55, PT-09)

## D4. Water run, then chemicals {pagestep}

**Time:** 18 person-hours (10 to 32), a guess. **People:** 2. **Skill:** experienced hobby builder. **Then wait** 3 days.

**First finish:** D3, D5, E6, K4, W7, R4.

>!! Acid. Acid with any chlorine product makes poisonous gas.

* [Plant food stocks, pH down, pH up]{Qty: Some}
* [Laptop with the project's test programs]{Qty: 1, Cat: tool}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Run three days with plain water. Cut the power in the middle of a batch.
2. **No acid before the rinse of step D5 has passed.** Fill and try it again the same day, with a second person beside it. Goggles and gloves on. Only then fill the stocks and the acid.
3. Feed one loop, measure by hand, then the others.
4. **A climate unit with gas that can burn hangs over the machine's screen.** Before work there: both climate units off, gas sensor quiet, gas fans of both seen running (one stands still: no work), glass door open, no flame, short visits. Hiss, smell of oil or alarm: out by the front door, touch nothing. A sign says so at the screen, at the water pump and on the glass door (DEC-088).

**Hold point:** Stop on fault and a second measurement. **Limit:** Everything off within 1 s of a power cut. Hand meter agrees within the machine's own limits. (Source: ICD-01)


[Nutrient Dosing Machine, version 3.11]: Parts.yaml#doser
[Common hand tools]: Tools.yaml#hand
[Bay walls, locked door, tray, ramp, road mounts]: Parts.yaml#bayparts
[Torque wrenches, 5 to 300 N·m, with a calibration paper]: Tools.yaml#torque
[Glue roller, notched spreader, scales and a timer]: Tools.yaml#roller
[Level unit between sensors and machine]: Parts.yaml#levelunit
[24 V bench supply with current limit]: Tools.yaml#bench24
[Laptop with the project's test programs]: Tools.yaml#laptop
[Eye and skin rinse, 15 minutes without power]: Parts.yaml#eyerinse
[Plant food stocks, pH down, pH up]: Parts.yaml#stocks
