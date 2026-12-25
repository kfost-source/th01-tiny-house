# 9. Controls module

>!! **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** This house exists only on paper. Released drawings, a reading by licensed people, building and testing are all still to come.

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
2. Load the released program. **It is still to be written;** today there is only a model in Python.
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

1. Only from a bench supply of 24 V with limited current, taken away again before step E11.
2. Wire the smoke, carbon monoxide, leak, refrigerant, window and heat contacts to their relays without any computer.
3. Lead the contacts of every smoke alarm and of the wheel fire siren, the watchdog, the red button at the bed and the melting link one after the other into the line of the bed door's magnet. All closed while all is well: a broken wire shuts the door. The same line stops the bed fan.
4. Give the alarms their own battery.
5. Put every protection on the test list with its date.
6. Three refrigerant sensors: at each climate unit's drip tray and at the garden's floor. Warning at 3% of what burns, alarm at 10%. A dead sensor or a gas fan without air stops both compressors, and the hob works only with quiet sensors and running gas fans.
7. The water stop by wire: city inlet valve shut without current, pump and valves in one chain of contacts that a person resets.

**Hold point:** Wiring and signals, every controller unplugged. **Limit:** Each contact moves its relay. The equipment itself is tried in step K6. (Source: SAF-41, SYS-007)

**Before it is covered:** **STOP 3**, state or label inspector. Protection wires and contacts. Hidden by I1.

## K3. Sensors and signal wires {pagestep}

**Time:** 45 person-hours (25 to 80), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** S10.

>!! Sensor behind a lining, out of reach for a replacement.

* [Sensors and bus cable, three refrigerant sensors among them]{Qty: Some}
* [Crimp tools matched to the lugs, with dies]{Qty: 1, Cat: tool}
* [Multimeter, insulation tester and earth resistance meter]{Qty: 1, Cat: tool}

1. Read them from a bench supply of 24 V with limited current, taken away before step E11.
2. Fit sensors where they can be reached and changed.
3. Run the wired bus in one line with an end resistor at both ends.
4. Label by the names in the signal list.

**Hold point:** Every signal seen on the laptop. **Limit:** All signals of the list, right name, right sense. (Source: ICD-07)

**Before it is covered:** **STOP 3**, state or label inspector. Sensors and signal wires. Hidden by I1.

## K6. Every protection acts {pagestep}

**Time:** 14 person-hours (8 to 25), a guess. **People:** 2. **Skill:** trade level.

**First finish:** K2, E5, I4.

>! **Licensed person:** licensed electrician. See [who must do what](licensed.md).

>!! A dead protection that nobody notices.

* [24 V bench supply with current limit]{Qty: 1, Cat: tool}
* [Multimeter, insulation tester and earth resistance meter]{Qty: 1, Cat: tool}
* [Carbon monoxide and carbon dioxide meters with a log]{Qty: 1, Cat: tool}

1. On the temporary supply, before refrigerant and battery. Every controller stays unplugged.
2. Give each smoke, carbon monoxide, refrigerant, leak, window and heat contact its real cause or its maker's test gas. See the right fan, valve and alarm act.
3. Try each with the 120 V side dead, on the alarms' own battery.

**Hold point:** All of it with every controller unplugged. **Limit:** Each protection acts, 10 of 10 times. The list has a test date for each. What needs the battery or real sun follows in E9, E10 and R6. (Source: SAF-41, SYS-007)

**Before it is covered:** Our own photograph or film. Every protection acting, on film with the date. Hidden by C5, E6.

## K4. Join controls and house {pagestep}

**Time:** 75 person-hours (40 to 140), a guess. **People:** 2. **Skill:** trade level.

**First finish:** K1, K2, K3, E6, W6, C5, R4, E9.

>!! Valve or heater starts by itself.

* [Laptop with the project's test programs]{Qty: 1, Cat: tool}
* [Multimeter, insulation tester and earth resistance meter]{Qty: 1, Cat: tool}
* [24 V bench supply with current limit]{Qty: 1, Cat: tool}

1. Connect one controller at a time and try it by hand first.
2. Pull each sensor plug and stop each supply. Compare with the test board.
3. Then pull the plugs of all six and live by hand for a day.
4. Every 120 V wire added since step E5 gets its earth and insulation test before it is switched on.

**Hold point:** House without computers. **Limit:** Every line of the hand-control list works. Water stops within 60 s of a 0.5 L/min leak. (Source: SYS-006, SYS-007, SYS-009)

## K5. Server, network and Starlink {pagestep}

**Time:** 26 person-hours (14 to 50), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** K4.

>!! A stranger on the control network.

* [Home server, network box, satellite dish]{Qty: Some}
* [Laptop with the project's test programs]{Qty: 1, Cat: tool}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Set up three separate networks: guest, home, control.
2. Fit the dish from a platform with a rail. Its cable uses the entry made in step E12: no new hole.
3. Change every password. Save none of them in the project's files.
4. Every 120 V wire added since step E5 gets its earth and insulation test before it is switched on.

**Record point:** Server and internet unplugged. **Limit:** Nothing essential changes. The 30-day test follows. (Source: SYS-008)


[Small controllers with watchdog relays]: Parts.yaml#controllers
[24 V bench supply with current limit]: Tools.yaml#bench24
[Laptop with the project's test programs]: Tools.yaml#laptop
[Crimp tools matched to the lugs, with dies]: Tools.yaml#crimper
[Controls test board]: Tools.yaml#J11
[Alarm relays, float switches, contacts]: Parts.yaml#relays
[Multimeter, insulation tester and earth resistance meter]: Tools.yaml#meter
[Sensors and bus cable, three refrigerant sensors among them]: Parts.yaml#sensors
[Carbon monoxide and carbon dioxide meters with a log]: Tools.yaml#co
[Home server, network box, satellite dish]: Parts.yaml#network
[Common hand tools]: Tools.yaml#hand
