# 8. Dosing bay module

>!! **DO NOT BUILD FROM THIS.** This house exists only on paper. No drawing is released, no licensed person has read it, and nothing here has been built or tested.

**You can build this without the house.** The Nutrient Dosing Machine is its own project and is used unchanged. This page covers the bay around it.

{{BOM}}

## D1. Get the dosing machine {pagestep}

**Time:** 15 person-hours (8 to 30), a guess. **People:** 1. **Skill:** experienced hobby builder. **Then wait** 30 days.

**First finish:** P5.

>!! 162 kg on casters.

* [Nutrient Dosing Machine, version 3.11]{Qty: 1}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Build or buy one from [its own project](https://github.com/kfost-source/nutrient-dosing-machine). Its hours are not counted here, only its price.
2. It is a design on paper too: nobody has built one yet.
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
2. Set the tray, then roll the machine in over the ramp.
3. Bolt the road mounts. **The machine has no mounting points yet,** so this step cannot be finished today.
4. Roll it out again once, to prove that it can leave.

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

1. Fill the machine through an open drop, never through a joined pipe.
2. Connect the outlets to the three loops and the drain to the waste tank.
3. Fit the small unit between the level sensors and the unchanged machine.

**Hold point:** Dye test. **Limit:** Dye at ten times strength, pressure lost: none at any tap after 24 h. (Source: SAF-11, ICD-02)

## D4. Water run, then chemicals {pagestep}

**Time:** 18 person-hours (10 to 32), a guess. **People:** 2. **Skill:** experienced hobby builder. **Then wait** 3 days.

**First finish:** D3, E6, K4, W7, R4.

>!! Acid. Acid with any chlorine product makes poisonous gas.

* [Plant food stocks, pH down, pH up]{Qty: Some}
* [Laptop with the project's test programs]{Qty: 1, Cat: tool}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Run three days with plain water. Cut the power in the middle of a batch.
2. Goggles, gloves and running water ready. Only then fill the stocks and the acid.
3. Feed one loop, measure by hand, then the others.

**Hold point:** Stop on fault and a second measurement. **Limit:** Everything off within 1 s of a power cut. Hand meter agrees within the machine's own limits. (Source: ICD-01)


[Nutrient Dosing Machine, version 3.11]: Parts.yaml#doser
[Common hand tools]: Tools.yaml#hand
[Bay walls, locked door, tray, ramp, road mounts]: Parts.yaml#bayparts
[Torque wrenches, 5 to 300 N·m, with a calibration paper]: Tools.yaml#torque
[Glue roller, notched spreader, scales and a timer]: Tools.yaml#roller
[Level unit between sensors and machine]: Parts.yaml#levelunit
[24 V bench supply with current limit]: Tools.yaml#bench24
[Laptop with the project's test programs]: Tools.yaml#laptop
[Plant food stocks, pH down, pH up]: Parts.yaml#stocks
