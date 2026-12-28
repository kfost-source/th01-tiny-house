# Everything that protects people, and how to find a dead one

**DRAFT for a house that is still to be built. No test here has been tried, no time measured.** Made from [protections.csv](protections.csv) by `python safety/protections.py --write`; change the CSV, not this page.

**In short:** 73 protections that can fail without anybody noticing. **For 47 of them no part is chosen or designed,** so today nothing could be tested. 37 belong in the monthly round, together about 101 minutes if each takes what we ASSUME. 3 cannot be tested at all, or are still to be built.

- **What to look for first:** [the protections without a part, most dangerous first](missing-parts.md), with examples and prices for ten.
- **Why:** SAF-41 asks for a list with a test, an interval and an end date for each. A smoke alarm chirps when its battery is empty; most of the others say nothing.
- **A monthly round of more than an hour will not be done for long** (our judgement). Whatever can test itself or tell when it is dead should: valves and the second fan by a plain weekly timer, contactors by a linked lamp. The rest should shrink to one walk of 15 minutes; that is a goal, not yet a design.
- **First to design:** how the hard-wired relays get their power and where they fall without it (P-53). Many protections hang on them, and no drawing shows it.
- **One round, not many tests:** pressing the smoke alarm's button should also stop the fans and shut the bed door. The alarm's test signal must therefore work the relays too. Not every alarm does that: a condition for choosing one.
- **A test must not take protection away.** Alarms, lights and the bed's air stay on while something else is tested, and every test ends with a look at "all back on automatic" (P-52).
- **A test button is not a full test.** On a smoke or gas alarm it checks horn, battery and electronics, not whether the sensor still smells anything. That is why these parts also have an end date.

Labels: intervals for alarms and ground-fault breakers and the 12 months for the rest are the limits of SAF-41 (ASSUMED there). SOURCED: S1 to S5 below. All other tests, times and intervals are ASSUMED.

## Before every trip

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-48 | **Latches, jacks and READY loop** (SAF-05; SAF-08) | Something open or loose on the road | Open one latch: READY goes dark. Another one each trip | owner, 2 | every trip | none known | **none** | Loop still to be drawn |
| P-49 | **Breakaway brake and its battery** (SAF-04; SAF-32) | Trailer gets loose | Chock the wheels, unplug the trailer cable, pull the pin, try to roll gently, refit the pin. Once a year hold it for 15 minutes | owner, 2 | every trip | Battery date | **none** | Still to be chosen; charge lamp |

## On every arrival

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-14 | **Tester for the shore power post and the lost-earth cut-off** (SAF-09; FM-P25) | A live house frame from a bad post | BEFORE plugging in: prove a non-contact voltage pen on a socket known to be live, then hold it to the post's metal and its earth contact. Any signal: do not plug in. Then plug in and read the box | owner, 2 | every arrival, at least every month while plugged in | still to be chosen | **none** | Tester and cut-off still to be chosen. Many lamp testers miss a post with live and earth both swapped (ASSUMED, no source read): specify one that sees it. The cut-off needs its own test; the earth wire itself: an electrician once a year |
| P-29 | **Escape windows, their screens and ladders** (SAF-40; FM-C26) | Way out stuck | Open each, screen shut, hang the ladder | owner, 5 | every arrival, before frost, at least every 12 months | Ladder: look every 12 months | type known | Only one ladder type found |
| P-50 | **Tie-down anchors and straps** (SAF-17) | House tips in wind | Look, tighten; pull test of each anchor on the spot | owner, 5 | every arrival, before a storm, at least every 12 months | Straps: look every 12 months, date not known | **none** | No anchor designed in the merged files |
| P-54 | **Vents and shutters shut for the road** (SAF-14; FM-P10) | Vent left shut after the road | Look: vent shows open | owner, 2 | every arrival, and every month | none | type known | Indicator on each vent |

## Every month, and after every move

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-01 | **Smoke alarms, linked: room, over the bed, bath, power bay, entrance** (SAF-10; FM-K15) | Fire found late | Ear protection on. Press each alarm in turn: every time all the others must sound. Count them | owner, 2 | month, move; the maker of the example says every week, and that wins (S1) | 10 years from first power (S1) | type known | Five places chosen; a type for a cold power bay; the model found says it is not made for recreational vehicles (S1) |
| P-02 | **Listed carbon monoxide alarms, two places** (SAF-23; FM-K16; FM-C09) | Engine, grill or fire fumes, a failing battery, a burner somebody brought in | Test button | owner, 2 | month, move | Date on the alarm, 10 years at most (S1) | type known | Button tests horn and battery, not the gas sensor. A yearly test with test gas is not described anywhere |
| P-03 | **Two low-level carbon monoxide sensors, 10 ppm for an hour and 35 ppm at once, one in the air supply of the bed** (SAF-23; FM-C27) | Slow leak the listed alarm ignores | Test input of each: it wakes people and the fans stop. Once a year test gas, by a professional | owner, 2 | month, move | Date on the sensor; still to be chosen | **none** | No sensor chosen |
| P-04 | **Carbon dioxide alarm at every bed, own battery** (SAF-14; FM-K14) | Sleeping on in stale air | Breathe on it: the number climbs and it sounds at 2,000 | owner, 2 | month, move | Date on the alarm; still to be chosen | **none** | The monitor found does not state 75 dBA |
| P-05 | **Stopped-fan alarm and the airflow switch of fan 1** (SAF-14; FM-K24) | No fresh air at night | Switch fan 1 off: within about 60 s it sounds and fan 2 starts. Then the bed's own fan by itself. Both back to automatic | owner, 5 | month, move | none known | **none** | Airflow switch on the bed's own fan as well (FM-C30) |
| P-06 | **Fresh-air fan 2, waiting** (SAF-14; FM-C05) | Fan 1 stops | Same test as P-05, counted there | owner | month | none known | type known | Swap the fans every week by a plain timer, so that a dead one is found |
| P-07 | **'House power is off' sounder, own battery** (SAF-14; FM-K26) | Everything stops while people sleep | Pull its plug: it sounds and shows why | owner, 2 | month, move | Battery date | **none** | Nothing designed |
| P-08 | **First heat alarm, 28 °C, with phone message** (SAF-21; FM-K19) | Heat with nobody there | Test button; message arrives on the phone | owner, 2 | month, move | Battery date | **none** | No unit with test button chosen |
| P-09 | **Second heat alarm, 30 °C, own sensor and battery** (SAF-21; FM-K19) | The first one is dead | Warm its sensor in the hand or with warm water in a bag | owner, 2 | month, move | Battery date | **none** | Still to be chosen |
| P-10 | **Frost alarm, 4 °C at the coldest water part** (SAF-22; FM-C07) | House freezes unseen | Test button; before winter its sensor into ice water in its sleeve | owner, 2 | month, move | Battery date | **none** | Still to be chosen |
| P-11 | **The house's own refrigerant sensors, 'gas, get out', and the relay that stops the compressors** (SAF-25; FM-C19) | Gas that burns collects | Test input of each sensor: it sounds, both compressors stop, the gas fans at the units go on, all others in rooms and garden stop, and everything in the table 'Refrigerant leak' of ICD-07 follows, once that table is switched on. Pulling its plug must warn too | owner, 2 | month, move | Maker: over 15 years (S2) | **none** | No product. Three places: at each unit's drip tray, with the maker's yes, and at the garden's floor. No test input known; sensing itself cannot be tested by the owner. Relay outside the garden |
| P-12 | **Gas detector in the battery box and its fan** (SAF-01; FM-K17) | Battery gas | Test button; fan runs | owner, 2 | month, move | still to be chosen | **none** | Type, place and test gas not chosen |
| P-13 | **Ground-fault breakers and sockets, 120 V** (SAF-09; FM-P25; FM-P27) | Shock | Test button: power goes off. Then reset | owner, 5 | month, move, after a power cut (S3) | When the test fails | type known | Which ones and where: not listed |
| P-15 | **Solar earth-fault device** (SAF-09; FM-P15) | Hidden fault to the frame | Test button that makes a small fault: solar goes off. Reset | owner, 2 | month, move | still to be chosen | **none** | The device needs a test button; none specified |
| P-18 | **Frost cut-off for charging, both loops** (SAF-02; FM-P17) | Battery damaged, later fire | Probe in its sleeve into ice water: **every** charger stops and that loop's lamp goes dark. Then the other loop | owner, 2 | month in winter, and before winter | none known | **none** | Second loop not adopted; sleeve and lamps not designed (charge-faults.md) |
| P-20 | **Voltage relay and clamps on the 48 V bus** (SAF-02; FM-P19) | Voltage peak breaks parts | Button that puts a small test voltage on the sensing wire | owner, 2 | month | still to be chosen | **none** | Test button and lamp; no clamp found |
| P-23 | **Surge arresters, sun and shore** (SAF-09; FM-P20) | Lightning | Look at its window: green | owner, 2 | month, after a storm | When the window changes | type known | A type with a window |
| P-25 | **Smoke stop of the fresh-air fans and bed fan** (SAF-14; FM-C28) | Fans feed a fire or draw in smoke | With the smoke alarm test: every fan and the bed fan stop. Then reset, and **feel air from each one again** | owner, 2 | month, move | none known | **none** | Kidde relay box fits not (no power cut, no latch). Must act on the test signal too; reset at the house. Without the reset people sleep without fresh air |
| P-26 | **Bed door that shuts itself (proposed)** (SAF-10) | Smoke reaches sleepers | With the smoke alarm test, doorway clear: door shuts fully, sounder and shaker work. Push it open, then **latch it open** | owner, 2 | month, move | Seals: look every 12 months | **none** | Only a proposal, fire-options.md. Sounder with its own battery; magnet battery that warns early |
| P-27 | **Extinguisher** (SAF-10; FM-C25) | Small fire grows | Needle in the green, pin and seal there | owner, 2 | month (S4) | 12 years from its date (S4) | example found | Place by the door still to be drawn |
| P-28 | **Exit lights, two each way** (SYS-006; FM-P21) | Dark way out | Test button; full 90 minutes once a year | owner, 2 | month; year | Battery date | **none** | Still to be chosen |
| P-30 | **Hood and shower fan run only with a window or flap open** (SAF-23; FM-C16; FM-C17) | Engine exhaust, battery gas or sewer air drawn in | All shut, switch the hood on, then the shower fan: nothing may happen. Then with the opening open: each runs | owner, 5 | month | none known | **none** | Contact and relay still to be chosen |
| P-39 | **Main water valve and quick valve behind the pump** (SYS-009; FM-W05) | Flood, damp | Press 'water off' with the pump held on: valve alone must stop the tap within 60 s. Then the pump alone | owner, 2 | month | none known | type known | Weekly by a plain timer would be better. Pump stop hides a stuck valve |
| P-45 | **Water traps and vacuum breakers** (SAF-41; SAF-11; FM-W28) | Sewer gas, dirty water sucked back | Look and smell; pour half a litre | owner, 2 | month, after standing empty | none known | type known | Dry type chosen as an example |
| P-46 | **Dose limit and tray of the dosing machine** (SAF-15; FM-W27; FM-W26) | Acid, salt | Built-in safety test; look into the tray | owner, 2 | month | not stated here | **none** | Hardware limit for the day still to be designed |
| P-47 | **Eye rinse and running water at the bay** (SAF-15; FM-W31) | Acid in the eye | Run it for a moment; date on the bottles | owner, 2 | month | Date on the bottle | type known | 15 minutes that no limit stops |
| P-51 | **Watchdog relays of six controllers** (SYS-006; FM-K10; FM-K27) | Frozen controller keeps its last command | Test at every start; button stops one controller at a time | owner, 2 | month | still to be chosen | **none** | Relays still to be chosen. A controller that restarts again and again passes this test: each has to count its restarts, and the panel names the third within an hour |
| P-52 | **Hand switches on automatic** (SYS-007; FM-K21) | A repair is forgotten | Lamp that says 'something is not on automatic' | owner, 2 | every day at a glance | none | **none** | Lamp still to be designed |
| P-55 | **Power bay fan and heat alarm** (SAF-21; SYS-006; FM-P10) | Bay overheats | Hand at the outlet; alarm's test button | owner, 2 | month, move | none known | **none** | Second fan and alarm still to be designed |
| P-56 | **Drinking tank thermometer and alarm, 25 °C** (SAF-12; FM-W23) | Germs in summer | Test button; before summer compare with a second thermometer | owner, 2 | month, move | none known | **none** | Not in the signal list |
| P-61 | **Arc-fault breakers** (SAF-09) | Fire from a loose wire | Test button, then reset | owner, 5 | month | When the test fails | type known | Which ones: not listed |
| P-65 | **Smoke relay of the room unit** (SAF-14; FM-C28) | Room unit spreads smoke | With the smoke alarm test: it stops, later comes back | owner, 2 | month | none known | **none** | Timer relay still to be chosen |
| P-68 | **Way out for battery gas** (SAF-01; SAF-41) | Gas of a failing pack stays under the floor or enters the rooms | Look at the end from outside, then blow it through from the inlet: air comes out | owner, 5 | month, move, snowfall | none known | **none** | It can block at night after the look: a second way out or a check through the night is still to be designed (HZ-72) |
| P-69 | **Alarm that wakes people in the cold: battery at 80% on shore power, at 40% on the battery, shore power lost, a unit stopped, 16 °C at the bed** (SYS-006; SAF-22) | People sleep on while the last heat goes | Test button, then pull the shore plug on a mild evening: it sounds at the pillow | owner, 5 | month, move; every evening with frost in the forecast | Battery date | **none** | Still to be chosen; must work without software |
| P-70 | **Airflow contacts of the gas fans at the climate units** (SAF-25; SAF-41; FM-C32; FM-C38) | Fans stand still unnoticed; leaked refrigerant lies on the floor | Hold a card before each fan in turn: the compressors stop and it warns. Take it away: air is felt again | owner, 2 | month, move | none known | **none** | Still to be chosen. One contact for each fan; a dead one must read as "no air". Before the first gas: every other alarm shown blind to it (PT-74) |
| P-71 | **Carbon monoxide stop: every fan that moves room air and both climate units off** (SAF-23; SAF-14; FM-K16) | Fans draw exhaust in while the alarm sounds | With the test of the carbon monoxide alarms and sensors, one at a time: everything stops. Then reset, and **feel air from each fan again** | owner, 5 | month, move | none known | **none** | Relay still to be chosen; the control draft still runs the fans at full. Only a person resets it |
| P-73 | **Two scald trips at 46 °C, with their probes** (SAF-18; SAF-41; FM-W15) | Water over 49 °C at the tap | **First everybody 2 m away from the outlets under the house: up to 0.6 L at 65 °C comes out at the reset.** Test plug in place of each probe plays 47 °C: its valve shuts within 2 s, measured, and the panel names it. Then the reset in its order | owner, 5 | month | yearly with real warm water | **none** | Test plug, controller of a second make and the program's part are still to be designed; the 1 s of the probes is still to be measured. The rinse may take longer than the 5 minutes counted |
| P-74 | **Rear dirty tank's way over: overflow, dry flap, 4 W cord, and the tank's vent** (SAF-46; SAF-22; SAF-41; FM-W44; FM-W47; FM-W49) | Sewage indoors or by the rear door; traps pulled empty | Gloves. Cleaning cap off, flap out, rinsed and back; a cup of water runs out below. Cord warm with its probe in ice water. Look at the vent's end from outside | owner, 5 | month, snowfall, frost drain | none known | **none** | No flap chosen. Size and end of the vent to be judged by a plumber and a fire engineer |

## Every season

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-16 | **Red switch and both battery contactors** (SAF-09; FM-P08) | Power cannot be cut | **Only with no charging current: after dark, shore and truck unplugged.** Press: a lamp at the switch shows both halves dead. Turn back and feel that both fresh-air fans run | owner, 5 | each season | Counted switchings; still to be chosen | type known | Lamp at the switch. **Alarms and lights must stay on during the test.** With sun or shore on, the bus could jump to 79 to 99 V (charge-faults.md) |
| P-17 | **Shore and solar contactors** (SAF-09; FM-P26) | Source stays live | At low sun: shore and solar off by their own switches, lamps go dark. Not by the red switch | owner, 2 | each season | still to be chosen | **none** | A linked contact on each |
| P-60 | **Sensor in the power bay that opens both battery halves** (SAF-02; FM-P07) | Battery fire grows | **Only with no charging current: after dark, shore and truck unplugged.** Test input: lamps of both halves go dark, alarms stay on. Then see that both fans run | owner, 2 | each season | still to be chosen | **none** | Still to be chosen; the red switch's test covers the contactors only |

## Before winter

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-21 | **Hand-reset cut-outs of battery, tank and pipe warmers** (SAF-02; FM-P18) | Warmer stuck on | Probe into 45 °C water: it trips | owner, 2 | before winter | none known | **none** | No second cut-out designed |
| P-44 | **Frost drain valves, tank and pipes** (SAF-22; FM-W20) | Pipes burst | Test in ice water, or let them drain once before winter | owner, 2 | before winter | unstated | type known | How to test each type without waiting for frost |
| P-64 | **Plain 5 °C thermostats of tank, pipe and battery warmers** (SAF-22) | Freezing without the controller | Probe into ice water: warmer's lamp lights | owner, 5 | before winter | none known | **none** | Sleeves and lamps still to be designed |
| P-67 | **Garden vent's frost thermostat and wax opener** (SAF-21; SAF-22) | Frost or heat in the garden | Ice pack: vent shuts; warm water: opener moves | owner, 5 | before winter | Wax opener: look every 12 months | **none** | Parts still to be chosen |

## Twice a year

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-37 | **Mixing valves at shower, basin, kitchen** (SAF-18; FM-W15) | Scalding | Two tests with their limits in tap-temperature.md: tank mixer and tap mixer apart, because each hides the other. Open the cold again after | owner, 5 | 6 months | Not stated by the maker read | type known | Lever on the cold pipe (tap-temperature.md) |
| P-38 | **Hot-water lock (shut until 60 minutes at 60 °C) and its thermometer** (SAF-12; FM-W12) | Germs | Second thermometer at the tap; and with the tank cold the lock must stay shut | owner, 2 | 6 months | none known | **none** | Still to be designed |
| P-72 | **Hot water waits for cold: PS-102, PS-104, PS-101, relays KHW and KZS** (SAF-18; SAF-41; FM-W39; FM-W40; FM-W41) | Hot water runs alone at the tap | Thermometer under the tap, hands away. Switches stay plugged in: a stuck one shows only so. (1) House valve unplugged, cold tap open until dry, then a hot tap: it stays dry. (2) Plug of PS-102 off: cold runs, hot rests. Then the same with PS-104. (3) Taps shut: lights HOUSE VALVE SHUT and HOT SHUT burn, NO PUMP PRESSURE is dark; after the pressure is let off it burns. Tap open: HOUSE VALVE SHUT goes dark | owner, 5 | 6 months | none known | type known | Only after hot water is released (SAF-18). Bought only with forcibly guided contacts (KHW, KZS). A switch stuck on "there" while the other is well shows only in step 2 |
| P-75 | **Gas in the four water vessels, metal at the seven frost valves** (SAF-34; SAF-22; SAF-41; FM-W45; FM-W46; FM-W50) | Pressure with no room to grow; frost valve opens late | Water heater off and cooled, everybody 2 m from the outlets, water let off. Gauge on each vessel: 0.3 bar in the two small ones (a gauge of 0 to 1 bar; a tire gauge starts too high), the others by the value on their label. Pull at each piece of metal, look at its clamp | owner, 5 | 6 months; the metal after every move too | none known | type known | Gauge plate drawn on paper (DEC-080), to be tried |
| P-77 | **Heater's drain: dry flap, funnel tape with its own buzzer, two levers** (SAF-18; SAF-22; SAF-41; FM-W48) | 18 L of up to 65 °C under the stairs instead of outdoors | Everybody 2 m from the outlet. A cup of water through the tube into the funnel: seen arriving below. Tape wetted: it buzzes | owner, 5 | 6 months; and at every set-up | Battery date | **none** | Pipe, flap, hose and levers still to be built and tried; the heater stays empty until then |

## Once a year

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-24 | **Main fuses (Class T)** (SAF-09; FM-P08) | Short circuit | Cannot be tested without blowing it | electrician | 12 months: look and torque | After any short | type known | Spare fuses aboard |
| P-33 | **Two empty-tank probes and their relays** (SAF-34; FM-W13) | Water heater burns dry | Test switch for each probe, heater calling for heat: it goes off each time. **Never lift a wire: 120 V beside it** | owner, 2 | 12 months, after draining | none known | **none** | Test switches still to be designed |
| P-34 | **Relief valve, 4 bar** (SAF-34; FM-W14) | Water system bursts | Look that its drain pipe is free, stand clear, lift the lever: water, 60 °C or hotter, comes and stops. No water: heater off, call a plumber | owner, 2 | 12 months | still unknown; the source read is for heat and pressure valves | type known | The lever shows a free path, not the opening pressure |
| P-35 | **Heat and pressure valve of the water heater** (SAF-34; FM-W11) | Tank bursts | Same as P-34 | owner, 2 | 12 months (S5) | Taken out and inspected by a plumber every 2 to 4 years (S5) | type known | The lever shows a free path, not the opening point |
| P-36 | **Heat cut-out of the water heater** (SAF-34; SAF-18; FM-W11) | Water above 85 °C | Test button, if the part has one | owner, 2 | 12 months | Replacement date if it has none | **none** | 80 or 90 °C is still to be settled |
| P-40 | **Floor strips and pans with sensors, six places** (SYS-009; FM-W09) | Leak not felt | Wet cloth on each: water goes off, it sounds | owner, 5 | 12 months, each season better | none known | type known | Reachable from above |
| P-41 | **Level switches of open drops and waste tank** (SAF-11; FM-W18) | Dirty water reaches drinking water | Lift the float: top-up stops | owner, 2 | 12 months | none known | type known | Reachable float |
| P-42 | **Ultraviolet lamp sensor of the drinking water** (SAF-11; FM-W17) | Lamp dead, sensor says good | Lid shut, switch the lamp off: water must stop. Laboratory test of the water | owner and laboratory, 2 | 12 months | Lamp's hours | type known | Lamp switch still to be designed |
| P-43 | **Lid switches of the ultraviolet lamps** (SAF-24; FM-W29) | Eyes and skin | **Lid stays shut.** Test key opens the switch loop: lamp's repeater light goes dark. Never test by opening the lid | owner, 2 | 12 months | none known | **none** | Test key, repeater light and second switch |
| P-53 | **Supply of the hard-wired relays** (SYS-006; FM-K23) | Many protections lost at once | A test switch for each feed: every relay falls to its rest side | owner, 5 | 12 months | none | **none** | Test switches and drawing. Still to be drawn. **Comes before all others** |
| P-62 | **Insulation of the solar wires** (SAF-09; FM-P22) | Hidden fault before it burns | Insulation meter, panels covered | electrician | 12 months | none | **none** | Limits not written |
| P-63 | **Low-voltage relays and the relay at 5% charge** (SAF-02) | Battery run flat, lamps never shed | Test knob or small test supply: bank goes off and comes back | owner, 5 | 12 months | still to be chosen | **none** | Test input still to be designed |
| P-66 | **Water heater off when its zone valve shuts** (SAF-34; FM-W30) | Water boils in a shut zone | Shut the zone valve: the water heater's lamp goes dark | owner, 2 | 12 months | none known | **none** | Contact on the valve still to be designed |
| P-76 | **Both lockable switches of the boxes over the rear door, with the bar over them** (SAF-09; SAF-41; FM-P35) | Units or trays live while somebody works on them | Tester proven on a live socket. Both units called on: both lines live. Lock both by the bar, test at each box ahead of contactor and thermostat: dead. Prove the tester again. The point at KYR by an electrician only: it has a fuse and no 5 mA switch | owner, 5 | 12 months; and before every work there | none known | type known | Bar still to be tried on a mock-up, labels still to be made. **Work inside the boxes: both feeds locked at the power bay;** an electrician judges it |

## No test possible, or not built

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-19 | **Battery's own cut-offs** (SAF-02; FM-P17) | Overheating, over-charge | Cannot be tested without harm | nobody | with the pack | Pack's end date, to be written on it; still unknown, so this misses SAF-41 | type known | Never count on it alone |
| P-22 | **Heat fuses of the warmers** (SAF-02; FM-P18) | The cut-out fails too | Cannot be tested without using it up | nobody | replaced on its date | Date to be written on it; years still unknown, so this misses SAF-41 | type known | Interval to be asked from the maker |
| P-57 | **Loop shower lock, flow switch and 45 °C cut-out** (SAF-33; SAF-18; FM-W25) | Scald, germs | Leave the heater out until proven | nobody | still to be built | none | **none** | Module for later |
## Sources

- **S1** [Kidde 30CUA10-V guide](https://manuals.plus/m/c27adb2e5734dbb64f8af252f30f63d8eb8436e6a19fc698991b30a3ae5d3e4d): the maker says **test weekly**, replace ten years after first power, use between 4 and 38 °C, and "not designed for use in a recreational vehicle or boat". So this example does not fit the house, and SAF-41's month is longer than the maker's week.
- **S2** [Sensirion SGD43S-M3-S5](https://cdn.soselectronic.com/productdata/34/5e/0a8dff9c/sgd43s-m3-s5.pdf): over 15 years, watches itself, made for R-32 and R-454B.
- **S3** [CPSC on ground-fault breakers](https://www.cpsc.gov/s3fs-public/099_0.pdf): after installing, at least once a month, and after a power failure.
- **S4** [Minnesota fire marshal on extinguishers](https://dps.mn.gov/divisions/sfm/services/inspections/hotels-and-motels/hotel-fire-extinguishers): look monthly; types that cannot be refilled leave service 12 years after they were made. Written for hotels.
- **S5** [Watts relief valve sheet](https://www.watts.com/dfsmedia/0533dbba17714b1ab581ab07a4cbb521/22372-source): work the lever at least once a year; a licensed plumber takes the valve out and inspects it every 2 to 4 years.

All read through a page reader that summarises.

## What this list does not show

- That a test finds the fault. SAF-41 asks for a trial with one dead protection of each kind; it needs a house.
- That nothing is missing. A test in the repository only checks that every row of the failure table that names a hidden protection is answered here.
- A paper copy for the emergency folder and the reminder in the house are still to be made.
