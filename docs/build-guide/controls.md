# 9. Controls module

>!! **DO NOT BUILD FROM THIS.** This house exists only on paper. No drawing is released, no licensed person has read it, and nothing here has been built or tested.

**You can build this without the house,** on a test board. It has a hard-wired layer that works with every computer off, six small controllers and a home server.

{{BOM}}

## K1. Six controllers on a test board {pagestep}

**Time:** 75 person-hours (40 to 140), a guess. **People:** 1. **Skill:** trade level.

**First finish:** P5.

>!! Software trusted too early.

* [Small controllers with watchdog relays]{Qty: 6}
* [24 V bench supply with current limit]{Qty: 1, Cat: tool}
* [Laptop with the project's test programs]{Qty: 1, Cat: tool}
* [Crimp tools matched to the lugs, with dies]{Qty: 1, Cat: tool}
* [Controls test board]{Qty: 1, Cat: tool}

1. Mount the six controllers, their watchdog relays and the 24 V supplies in one box each.
2. Load the released program. **It does not exist yet;** today there is only a model in Python.
3. Make each signal go missing, stick, come late and lie.

**Hold point:** Fault table on the board. **Limit:** Same result as the simulated house in every row. No rule broken. (Source: ICD-07; the model still breaks a rule in 56 of 30,552 cases)

## K2. Hard-wired protection {pagestep}

**Time:** 45 person-hours (25 to 80), a guess. **People:** 1. **Skill:** trade level.

**First finish:** E1, S10.

>! **Licensed person:** licensed electrician. See [who must do what](licensed.md).

>!! A dead protection that nobody notices.

* [Alarm relays, float switches, contacts]{Qty: Some}
* [Crimp tools matched to the lugs, with dies]{Qty: 1, Cat: tool}
* [Multimeter, insulation tester and earth resistance meter]{Qty: 1, Cat: tool}

1. Wire the smoke, carbon monoxide, leak, window and heat contacts to their relays without any computer.
2. Give the alarms their own battery.
3. Put every protection on the test list with its date.

**Hold point:** All of it with every controller unplugged. **Limit:** Each protection acts. The list has a test date for each. (Source: SAF-41, SYS-007)

**Before it is covered:** **STOP 3**, state or label inspector. Protection wires and contacts. Hidden by I1.

## K3. Sensors and signal wires {pagestep}

**Time:** 45 person-hours (25 to 80), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** S10.

>!! Sensor behind a lining that cannot be replaced.

* [Sensors and bus cable]{Qty: Some}
* [Crimp tools matched to the lugs, with dies]{Qty: 1, Cat: tool}
* [Multimeter, insulation tester and earth resistance meter]{Qty: 1, Cat: tool}

1. Fit sensors where they can be reached and changed.
2. Run the wired bus in one line with an end resistor at both ends.
3. Label by the names in the signal list.

**Hold point:** Every signal seen on the laptop. **Limit:** All signals of the list, right name, right sense. (Source: ICD-07)

**Before it is covered:** **STOP 3**, state or label inspector. Sensors and signal wires. Hidden by I1.

## K4. Join controls and house {pagestep}

**Time:** 75 person-hours (40 to 140), a guess. **People:** 2. **Skill:** trade level.

**First finish:** K1, K2, K3, E6, W6, C5, R4.

>!! Valve or heater starts by itself.

* [Laptop with the project's test programs]{Qty: 1, Cat: tool}
* [Multimeter, insulation tester and earth resistance meter]{Qty: 1, Cat: tool}
* [24 V bench supply with current limit]{Qty: 1, Cat: tool}

1. Connect one controller at a time and try it by hand first.
2. Pull each sensor plug and stop each supply. Compare with the test board.
3. Then pull the plugs of all six and live by hand for a day.

**Hold point:** House without computers. **Limit:** Every line of the hand-control list works. Water stops within 60 s of a 0.5 L/min leak. (Source: SYS-006, SYS-007, SYS-009)

## K5. Server, network and Starlink {pagestep}

**Time:** 26 person-hours (14 to 50), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** K4.

>!! A stranger on the control network.

* [Home server, network box, satellite dish]{Qty: Some}
* [Laptop with the project's test programs]{Qty: 1, Cat: tool}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Set up three separate networks: guest, home, control.
2. Fit the dish with a sealed cable entry.
3. Change every password. Save none of them in the project's files.

**Record point:** Server and internet unplugged. **Limit:** Nothing essential changes. The 30-day test follows. (Source: SYS-008)


[Small controllers with watchdog relays]: Parts.yaml#controllers
[24 V bench supply with current limit]: Tools.yaml#bench24
[Laptop with the project's test programs]: Tools.yaml#laptop
[Crimp tools matched to the lugs, with dies]: Tools.yaml#crimper
[Controls test board]: Tools.yaml#J11
[Alarm relays, float switches, contacts]: Parts.yaml#relays
[Multimeter, insulation tester and earth resistance meter]: Tools.yaml#meter
[Sensors and bus cable]: Parts.yaml#sensors
[Home server, network box, satellite dish]: Parts.yaml#network
[Common hand tools]: Tools.yaml#hand
