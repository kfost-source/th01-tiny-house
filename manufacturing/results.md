# Tables of the build plan

Made by `python manufacturing/plan.py` from `plan.yaml` and `cost.yaml`. Edit those two only. **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** For the shorter gooseneck. Hours ASSUMED, sums CALCULATED.

## Hours and calendar

| | Likely (low to high) |
| --- | --- |
| Builders' own hours | 2,598 (1,434 to 4,572) |
| Of these, hours of a third and fourth person, likely | 146 on about 16 days |
| Paid professionals' hours | 739 (389 to 1,384) |
| Calendar, two builders, five days a week, months | 20.6 (14.8 to 30.8) |

| Module, builders' own hours | Likely (low to high) |
| --- | --- |
| house | 2,029 (1,122 to 3,551) |
| garden | 204 (112 to 355) |
| dosing | 107 (59 to 193) |
| controls | 258 (141 to 473) |

## Where the money goes, US dollars

Each amount is the average over the draws near the middle total, so the columns add up.

| | Two owners do all work that needs no licence | Everybody is paid |
| --- | --- | --- |
| parts and materials | $178,500 | $178,900 |
| chassis | $31,500 | $31,500 |
| tools and jigs | $14,400 | $14,400 |
| tests, inspections and engineers' reviews | $39,200 | $39,500 |
| licensed trades | $72,800 | $73,200 |
| hall rent | $52,400 | $52,200 |
| shipping and tax | $25,700 | $25,600 |
| reserve for forgotten things | $38,300 | $38,700 |
| building work without a licence | $0 | $172,100 |
| **total, middle and range** | $452,600 ($338,100 to $598,100) | $625,800 ($451,800 to $855,600) |
| two owners with a hall of their own | $400,300 ($297,800 to $531,200) |  |

Largest guesses, by how far each alone moves the bills between its low and high end (8 of 10 draws): Things forgotten so far $44,600; Paid: electrician $37,200; Hall rent $32,200; Paid: trailer engineer $30,500; Shipping and tax $23,700.

## Cost, US dollars

Middle value, and the range that holds 8 of 10 draws.

| | |
| --- | --- |
| parts | $233,200 ($189,300 to $283,800) |
| shipping, tax, forgotten things | $63,700 ($37,000 to $101,300) |
| paid professionals | $102,800 ($67,300 to $151,400) |
| workshop rent | $51,800 ($37,800 to $70,000) |
| **All bills** | $452,600 ($338,100 to $598,100) |
| builders' own hours, if they were paid | $171,600 ($104,400 to $269,800) |

| One module alone, parts with shipping and forgotten things | |
| --- | --- |
| garden | $11,800 ($8,400 to $16,500) |
| dosing | $26,000 ($20,300 to $32,700) |
| controls | $9,100 ($6,400 to $12,700) |

### Every cost line

Likely (low to high), before shipping and tax.

| Line | Module | Dollars | Label | Basis |
| --- | --- | --- | --- | --- |
| Parts already priced in the parts list, without lamps and controls | house | $10,100 ($9,100 to $13,100) | SOURCED | bom/parts.csv, without the stock tanks, which do not fit |
| Lamps already priced | garden | $1,600 ($1,500 to $2,300) | SOURCED | bom/parts.csv |
| Controllers, server, dish, already priced | controls | $1,400 ($1,200 to $1,800) | SOURCED | bom/parts.csv |
| Two floor batteries, 23.6 kWh | house | $11,600 ($6,400 to $22,000) | ASSUMED | working design is two MG RS230, no public price; this is the price of others. Prices read by the battery studies for others: eight Expion360 $6,400 to 22,000; four Epoch 48 V 150 Ah $11,596 at $2,899 each. reports/gate-3/floor-pack.md |
| 6 solar panels | house | $2,700 ($1,900 to $4,100) | ASSUMED | 6 of the 14 of before (DEC-093); 9,366 Australian dollars for 14 in bom/parts.csv at 0.66, the exchange rate from memory; no US seller found |
| Parts in the list without a price | house | $5,800 ($3,500 to $9,000) | ASSUMED | fuses, contactors, frost valves, spring valves, water lamps, refrigerator, hob; the old rope ladders, not the glass-fibre ones |
| Frame metal, plates and bolts | house | $18,000 ($11,000 to $33,000) | ASSUMED | about 1,040 kg without axles, before the neck joint is redesigned. One 25 ft length of 10 in channel costs $2,333 for 136 lb in a web shop, $17 a pound, https://www.onlinemetals.com/en/buy/aluminum/10-x-2-6-x-0-24-aluminum-channel-6061-t6-extruded-american-standard/pid/14708; trade price ASSUMED at about half |
| Axles, brakes, wheels, lamps | house | $6,000 ($3,200 to $10,000) | ASSUMED | a stock pair of 7,000 lb axles with brakes, wheels and lamps is $3,187, https://farmwheel.com/p-2284-14000-lb-brake-torsion-axle-trailer-kit-both-axles-with-brakes.aspx; ours need a thicker tube and a side bracket |
| Anti-lock for the brakes | house | $1,600 ($700 to $3,500) | ASSUMED | brakes made for it are $224 an axle, https://www.etrailer.com/Trailer-Brakes/Lippert/LC83PX%20.html; hubs, sensors and control unit not priced |
| Coupler, chains, legs, jacks, neck prop | house | $2,500 ($1,300 to $4,600) | ASSUMED | judgment; hand-cranked legs of 52 kN, jacks of 28 kN, levelling ramps |
| Flat body panels, bought cut to size | house | $31,600 ($21,600 to $49,900) | ASSUMED | area from plan.py times the panel price |
| Angles, patches, glue, inserts, wheel covers, curb | house | $5,500 ($3,000 to $10,000) | ASSUMED | judgment; the step in the body is in it |
| Skylight | house | $4,700 ($3,200 to $7,500) | ASSUMED | 2 m² times the glass price |
| Four windows and rear glass door | house | $9,800 ($5,900 to $15,400) | ASSUMED | window study (DEC-049): garden $1,900, two bed windows $1,400 each, bath $1,400, rear door $2,200, freight $1,500; from owners' old forum posts. Thin triple glass in glass-fibre frames instead of vacuum glass |
| Door, outside screens, gutters | house | $5,500 ($3,000 to $11,000) | ASSUMED | judgment |
| Tanks made to size, pipes, fittings, sensors | house | $4,500 ($2,500 to $8,000) | ASSUMED | judgment; stock tanks are $305 to 508 each in bom/parts.csv and do not fit |
| Cables, breakers, switches, ducts | house | $7,000 ($4,000 to $12,000) | ASSUMED | judgment, 63 kg of wiring |
| Battery ring, cross tubes, fire floor, guard, gas pipes, control boxes | house | $8,000 ($4,500 to $15,000) | ASSUMED | rough sum, no quote: about 170 kg of worked steel at $18 a kg $3,100, two stainless gas pipes with folding tops $2,000, fire floor $900, two control boxes at $849 (SOURCED, https://bluemarine.com/products/mg-master-lv-24-48v) $1,700, contactors and small parts $300. Rail shields, jackets, splash cover and pads (about 32 kg) are not in it; cables and the bay's breakers are in the cable line |
| Smoke door of the bed with fixed wall | house | $1,100 ($500 to $2,500) | ASSUMED | judgment: leaf and wall of light board, soft seal, hinges, springs, holding magnet with its own battery. No part chosen |
| Climate units over fixed furniture: brackets, gas fans, contacts, sensors | house | $800 ($300 to $2,000) | ASSUMED | judgment, kept from the closed boxes that were turned down on 2026-12-25; everything is still to be drawn. Two trays with seven quiet fans of 140 mm take the place of the covers |
| Air ducts, fans, dampers, line sets | house | $2,000 ($1,000 to $4,000) | ASSUMED | judgment |
| Kitchen, bath, furniture, linings, bed | house | $15,000 ($8,000 to $30,000) | ASSUMED | judgment; light boards cost more than plywood |
| Extinguishers, more alarms, anchors, straps | house | $2,500 ($1,200 to $5,000) | ASSUMED | judgment; anchors are still to be designed. Holds one set of six anchors; every further place where the house stays needs its own, about $300, ASSUMED |
| Racks, trays, pumps, garden front, mushroom boxes | garden | $6,500 ($3,500 to $13,000) | ASSUMED | judgment |
| Nutrient Dosing Machine | dosing | $18,400 ($13,000 to $26,000) | SOURCED | its own project estimates about $18,450 for one prototype, work included, https://github.com/kfost-source/nutrient-dosing-machine |
| Dosing bay, tray, mounts, level unit, first chemicals | dosing | $1,100 ($500 to $2,500) | ASSUMED | judgment |
| Sensors, load cells, relays, boxes, test board | controls | $5,000 ($2,500 to $10,000) | ASSUMED | judgment; load cells not chosen |
| Jigs | house | $5,000 ($2,500 to $9,000) | ASSUMED | J1 to J9; without the glue table |
| Tools bought or hired, glue and paint supplies | house | $8,000 ($4,000 to $15,000) | ASSUMED | judgment |
| Test pieces, cold box, laboratory | house | $3,000 ($1,200 to $7,000) | ASSUMED | judgment |
| Outside weld inspector with dye test | chassis | $700 ($300 to $1,500) | ASSUMED | one visit |
| Inspection label, plate, title, carrier to the scale | house | $3,500 ($1,500 to $8,000) | ASSUMED | one label scheme read asks about $1,800 to 2,500; Washington names about $200 a visit, and up to nine stops are planned; plate, title and carrier on top. No inspector was asked |

| Rate per hour | | Label | Basis |
| --- | --- | --- | --- |
| electrician | $110 ($75 to $150) | SOURCED | $75 to 150, https://www.consumeraffairs.com/homeowners/hourly-rate-for-electricians.html; middle ASSUMED |
| plumber | $110 ($80 to $200) | SOURCED | $45 to 200, master $80 to 200, https://angi.com/articles/plumber-cost.htm; middle ASSUMED |
| welder | $95 ($60 to $125) | SOURCED | $60 to 125, https://www.angi.com/articles/welding-cost.htm; middle ASSUMED |
| trailer engineer | $165 ($100 to $230) | SOURCED | structural engineer $100 to 230, https://homeadvisor.com/cost/architects-and-engineers/hire-an-engineer; a trailer engineer is ASSUMED the same |
| other | $140 ($90 to $220) | ASSUMED | refrigeration, inspector, laboratory |
| own | $60 ($35 to $90) | ASSUMED | what a small workshop might charge for the builder's own hours |

## Every inspection point

Hold: work stops until someone other than the worker signs. Witness: an outside inspector should see it before it is covered. Record: write it down.

| Step | Kind | What | Limit | Source |
| --- | --- | --- | --- | --- |
| P1 | hold | A name for each field, and the agreed list of test pieces | Frame, brakes and hitch; body; fire; electricity; water: all five named | SAFETY.md; brief 1.6 |
| P2 | hold | Visits agreed before anything is closed | At least: bare frame, shell, power bay lining, open pipes and wires with both high-voltage tests, battery, lamps and rear bar, first night, finished house | reports/gate-1/legal-path.md; requirements/compliance-matrix.csv |
| P3 | record | Jig sizes, hoist test and floor | As in the jig table | this plan, ASSUMED |
| P4 | hold | Glue, inserts, slip and cold corners against the values used in the models | Glue breaks in the foam, the skin's face holds. Insert 3.0 kN with the engineer's reserve. Friction 0.25 or more. Coldest surface above 11.6 °C at 21 °C and 55% inside | deck-shell.md, chassis.md, shell-joints.md, SYS-005 |
| P6 | hold | Written acceptance for frame, brakes and hitch; body; fire; electricity; water | All five signed, and every line of that table. One missing means no build | SAFETY.md; brief 1.6 |
| P5 | hold | Running weight list | If the sum is more than 1% over the plan, stop and solve it before the next page | SYS-001; 1% is ASSUMED |
| T1 | record | Length, hole size and hole places | Within 1 mm, holes within 0.3 mm (ASSUMED until there are drawings) | chassis.md; chassis/frame-v1.yaml and DEC-055, still to be released |
| T2G | hold | Trial corner; every weld seen, butt joints by ultrasound and magnetic powder, dye on the rest | No crack, no undercut beyond the engineer's welding plan. Pin within 3 mm of the middle line | chassis/frame-v1.yaml; welding plan is still to be written |
| F4 | hold | The real plug measured; every weld seen bare, dye test of corners and legs, the broken sample | Plug 140 mm or less ahead of the box, by plug, loose socket and the maker's drawing, written down before the first weld. No crack. Sizes as the released drawing; it is open. The welder confirms in writing that the seams are as strong as the wall | sim/floor-pack/dec-055.yaml, reports/gate-3/floor-pack.md |
| T3 | hold | Square, straight, torque, isolation; battery frame and cross tubes | Shim tight at each tube end, no gap. Rear M10 bolts marked. Battery frame level within 2 mm (ASSUMED). Diagonals within 3 mm. Every bolt marked by a second person. Neck joint made and inspected to its released drawing; its limits are open. More than 1 megohm between steel and aluminium before the bonding strap goes on (ASSUMED) | chassis/frame-v1.yaml, chassis.md; sim/floor-pack/dec-055.yaml, reports/gate-3/floor-pack.md |
| T4 | witness | Bare frame, each wire and the earth | 0.1 ohm or less from any metal part to the earth point | SAF-09 |
| S1 | hold | Size, weight, sound and test strip | Every plate of the list within 5 mm (ASSUMED). No dull place larger than a hand (ASSUMED). The strip breaks in the foam. Weight within 5% | wall-core study, DEC-005; interfaces/fixing-points.md |
| S2 | hold | Openings, wall strips, inserts | Within 2 mm. Strips 300 mm or more, and no opening within 500 mm of the step. Pull one insert in twenty to the test load the engineer gives | DEC-027, DEC-031, reports/gate-2/escape-ladder-design.md |
| S3 | hold | Strip width and thickness, bolts, place of the panel | Strip 5 mm within 0.5 and at least 50 mm wide all along, seen from the side. Panel within 2 mm of its marks. Every bolt can be seen from below; there is none over the fire floor. The 10 mm gap is free from end to end | DEC-027, DEC-031, SAF-37 |
| S11 | hold | Strip, bolts, height, front legs | Strip 5 mm within 0.5. Height within 2 mm (ASSUMED). Front legs locked. Their rating is open: 52 kN (11,700 lb) each by the frame study, which no engineer has read | DEC-027, SAF-16, chassis/frame-v1.yaml |
| S4 | hold | Upright, square, angles | 2 mm over the height, diagonals within 4 mm (ASSUMED). No gap in any glue line | DEC-027 |
| S5 | record | List of parts that can no longer be taken out | None, or a written reason | brief 9.1, replaceable |
| S8 | hold | Step corner | Doublers without a dull place. No opening within 500 mm | DEC-027, deck-shell.md |
| S6 | hold | Glue lines, sag, anchor | No gap. Roof back within 1 mm after sandbags of 200 kg on boards, laid from the scaffold (ASSUMED). Nobody walks on it. Anchor pulled on this roof to 22 kN from the scaffold, with the structural engineer's yes, no movement. Label beside it: leash only, one person, everyday ground straps on | shell study; SAF-29. SAF-26 asks for a railed platform for every roof task and for 22 kN at the leash's anchor. Whether plate and roof carry 22 kN is still to be calculated; without the pull the leash stays unused |
| S12 | hold | Bars and bolts | 8 bolts a bar, 10 for the severest storm. Torque marked by a second person | deck-shell.md, DEC-031 |
| S7 | hold | Foam thickness, the cut skins, the bay's fire lining | 40 mm at the wheels, 50 plus 25 mm at the bay | shell-joints.md |
| S9 | hold | Ways out | Each opens in 10 s with 89 N or less, passes an oval of 610 x 432 mm, screen included | SYS-011, SAF-40 |
| S10 | hold | Dry and tight before pipes and wires | No drop inside. Leakage written down; the climate model counts 0.2 house volumes an hour in use | params/th01.yaml, air.leakage |
| W1 | hold | Fixings, fill height, and a broken tank tried with a hose before any tank is filled | Holds with any one fixing open. 200 L poured into the pan as through a 25 mm hole all runs outdoors. Dry below the garden floor after a day | SAF-08, SAF-35 |
| W2 | witness | Test of the drains before anything covers them | Kind of test, height and time: ask the inspector first, this step waits for the answer | reports/gate-2/under-the-floor.md; code UNREAD. The NOAH guide names a 10 ft column of water, which may be a misprint for 10 inches |
| W3 | witness | Open drops and labels, against the water diagram | 25 mm or more and twice the pipe bore. `python water/check_system.py` passes for the pipes as built | SAF-11, DEC-023 |
| W4 | witness | Water pressure | 100 psi (6.9 bar) on the bare pipes, as the label scheme asks. No drop, no wet joint | NOAH inspection guide, stage 3; code UNREAD |
| W5 | hold | Heater locks, both valves and tap heat | No power with the tank empty or half full, 10 of 10 times. First valve opens at 4 bar, cut-out acts at 90 °C or less, second valve opens at 99 °C or less. 49 °C or less at every tap. Try the valves on a bench, outdoors, as the plumber decides | SAF-34, SAF-18, SAF-24 |
| W6 | record | Each fitting run for 10 minutes | No drop. Every drain empties | SYS-009 |
| W7 | hold | Laboratory report | No coliform bacteria in 100 mL. Legionella under 1 colony per mL after 14 idle days. No chlorine left in the drains, no chlorine product aboard | SAF-11, SAF-12, SAF-15 |
| E1 | witness | Open cables | As the wire schedule. Insulation 1 megohm or more, tested before devices are connected | DEC-024; electronics/power/; code UNREAD |
| E2 | hold | Frost lock, heat lock, brackets on the cradle | No charging below 3 °C or from 44 °C on, with any one part stuck and no computer. Voltage peak 3 V or more below the lowest rating. The design still fails part of this | SAF-02, reports/gate-3/charge-faults.md, reports/gate-3/floor-pack.md |
| E3 | hold | Torque marks, clearances, one-line diagram as built | All marked by a second person. The electrician signs the diagram | DEC-024 |
| F1 | hold | Layers, joints, air gap, water test, before the house floor hides them | Two boards, no joint over a joint, 10 mm of air within 2 mm to the house floor's drawn underside (ASSUMED), no hole over a battery. Dry below it | sim/floor-pack/dec-055.yaml, reports/gate-3/floor-pack.md, reports/gate-3/before-the-build.md |
| E11 | witness | Earth, insulation and high-voltage test before the linings | 0.1 ohm or less to earth, 1 megohm or more, no breakdown | SAF-09; model 24 CFR 3280.810; code UNREAD |
| E8 | hold | Earth and breaker of each circuit before it gets power | 0.1 ohm or less to earth, breaker trips at 6 mA or less | SAF-09; code UNREAD |
| E12 | witness | Cable entries through the roof | Not one drop inside | SAF-09; rain test as in step S10 |
| E4 | hold | Polarity, joints and tightness of the wires. The shutdown itself is tried in the sun, step E10 | Every string with the right polarity and near its drawn voltage under a lamp or in daylight | SAF-09, SAF-26 |
| E5 | witness | Electrical test report | 0.1 ohm or less. No breakdown. Ground-fault breakers trip at 6 mA or less. Solar earth fault found and cut off | SAF-09. The solar device is still to be chosen |
| E6 | hold | Each half alone; frame, gas joint and locks | Frame on stands, house empty. Temporary leads gone, circuits measured dead before the first fuse. Cradle bolts and stops at torque. Pipe with its joint passes as in step F2. No bubble at any of the four lead pipes. The gap between the batteries is empty, both ends of the bay are open. Frost lock and heat lock each stop charging from a bench supply with limited current. No lug more than 30 °C above the air (ASSUMED). The red switch opens both halves | DEC-024, SAF-02, reports/gate-3/floor-pack.md |
| F3 | hold | Guard, open sides, contacts | Slots and ends free. Each contact and each cut wire sounds both sirens, each heat sensor the bedroom siren within 30 s, and the bed's smoke door falls shut. Height above the road is measured in step R4 | reports/gate-3/floor-pack.md, reports/gate-3/floor-pack-road.md |
| E9 | hold | Shore inlet, earth links, miswired post, red switch | 12 V direct or less and 5 V alternating or less between frame and stake, read first, before anybody touches the house from the ground. The house takes no power from a miswired post. One earth link at a time. The red switch opens the shore contactor. No charge current with cold sensors | electrical.md, SAF-09, SAF-02 |
| E10 | hold | Shutdown, frost lock and peak voltage with real sun | 12 V direct or less and 5 V alternating or less between frame and stake, read first, before anybody touches the house from the ground. 30 s after the red switch: 30 V or less inside, 80 V or less at the panels. No charge current with cold sensors. Peak 3 V or more below the lowest rating on that half. No charging from 44 °C on | SAF-09, SAF-26, SAF-02 |
| C1 | hold | Distances, slopes and sleeves, before the linings | 3 m or more. 110 L/s at each group of gas fans, measured. No low point without a drain. No bubble at any sleeve | SAF-14, SAF-23, SAF-25 |
| C6 | witness | Every pipe joint in sight, nitrogen test, vacuum | As the unit's maker asks | SAF-25, DEC-035 |
| C2 | hold | Leak test, vacuum report, places of the indoor units | As the unit's maker asks. Gas valves shut and tagged. Smoke is drawn into the fans at every place under both units. Nothing loose and no seat within 1.5 m. The released drawing is open | SAF-25 is UNMET, DEC-029, DEC-035 |
| C5 | hold | Gas fans, alarm, joints with gas in | 110 L/s at each unit. Alarm 10 of 10 times, garden fan off, flap shut. No air: compressors off, 10 of 10. No leak found | SAF-25, SAF-44 |
| C4 | hold | Fresh air at the bed | 10 L/s or more of room air at the bed (20 with a bed door), 1,500 ppm or less over 8 h; with one fan stopped 7.5 L/s of outdoor air into the house and 1,800 ppm or less | SAF-14 |
| I1 | witness | Signed open-wall visit | Every earlier witness point has a name and a date | P2 |
| I2 | record | Fixings, gaps and latches | Every item over 2 kg holds with one fixing open. 20 mm of gap | SAF-08, DEC-027 |
| I3 | hold | Getting out in the dark | Bed windows 24,000 ohm or more, wet and dirty. Bath window: about 1,900 by calculation, so it is left out as a way out while the frame may be live. No point moves under 300 kg. Each person on the ground within 60 s from the bed. Guard holds 0.9 kN. The present study says the second person needs 68 to 71 s | SYS-011, SAF-36, fire-and-escape.md, reports/gate-2/escape-ladder-design.md |
| I5 | hold | Shutting, forces, cracks | Shut within 10 s, 10 of 10 times for each contact, also 2 degrees out of level. 22 N or less at the handle from both sides. Cracks 10 cm² or less when new. About 60 N push over the last 25 mm is accepted and guarded | SAF-14, reports/gate-3/bed-smoke-door.md |
| I4 | hold | Alarm at the pillow | 75 dBA or more, power off. 10 of 10 calls understood | SAF-10, SAF-44 |
| G1 | record | Rack under load | Twice the wet weight for 24 h, no lasting bend (ASSUMED) | SAF-08 |
| G2 | hold | 48 hours and a power cut | No drop outside the pans | SYS-009 |
| G3 | record | Light and heat | Light map saved. Lamp cases as hot as their maker allows, no more | DEC-021 |
| G4 | hold | Suction with the door shut | 5 Pa or more below the room | SAF-20 |
| G5 | hold | Fixings, leaks, openings | Two fixings an item. No drop. Slot clear with grown plants, flap tight | SAF-08, SAF-25 |
| G6 | record | Harvest weights and water use | Written down every day: they replace the assumed yields | SAF-19, tests/grow-trial |
| D1 | hold | The machine's own test list | All of its bench tests passed, with water | ICD-01 |
| D2 | hold | Tray, distance and way out | Tray holds 110% of the largest bottle. 0.5 m or more from the power bay. The machine passes with 10 mm each side | SAF-15, SAF-39 |
| D3 | hold | Dye test | Dye at ten times strength, pressure lost: none at any tap after 24 h | SAF-11, ICD-02 |
| D5 | hold | The rinse itself, with water, no power | 15 minutes at 1.5 L/min or more, both eyes, hands free after one movement; reached from the machine in 10 s with eyes shut (ASSUMED); nothing in the way | SAF-15, M-55, PT-09 |
| D4 | hold | Stop on fault and a second measurement | Everything off within 1 s of a power cut. Hand meter agrees within the machine's own limits | ICD-01 |
| K1 | hold | Fault table on the board | Same result as the simulated house in every row. No rule broken | ICD-07; the model still breaks a rule in 56 of 30,552 cases |
| K2 | hold | Wiring and signals, every controller unplugged | Each contact moves its relay. The equipment itself is tried in step K6 | SAF-41, SYS-007 |
| K3 | hold | Every signal seen on the laptop | All signals of the list, right name, right sense | ICD-07 |
| K6 | hold | All of it with every controller unplugged | Each protection acts, 10 of 10 times. The list has a test date for each. What needs the battery or real sun follows in E9, E10 and R6 | SAF-41, SYS-007 |
| K4 | hold | House without computers | Every line of the hand-control list works. Water stops within 60 s of a 0.5 L/min leak | SYS-006, SYS-007, SYS-009 |
| K5 | record | Server and internet unplugged | Nothing essential changes. The 30-day test follows | SYS-008 |
| R1 | hold | Weight, middle, and axle place | The two readings agree within 0.5%, which leaves the hitch load about 15 to 30 kg unsure. Total with axles, garden water and cargo 5,670 kg or less, with 3% to spare. The trailer engineer signs the axle place | SYS-001, chassis.md |
| R2 | hold | Axles square to the hitch, bolts, wheel nuts | Axles 900 mm apart. Left and right distance from hitch to axle within 3 mm (ASSUMED). Torque marked by a second person. Anti-lock ring and sensor on every wheel. Every wheel holds the engineer's torque for 15 minutes after the breakaway pull | DEC-018, SAF-04 |
| R3 | hold | Hanger bolts before they are hidden; boards; both dummies up and down | Every paint mark photographed. Each dummy passes without touching anything, with shims of about 3 mm at each end | chassis.md, what others must know, point 5; sim/floor-pack/dec-055.yaml |
| F2 | hold | Both pipes, joints, slope, mouths, plug test and blow test | Air taken at 0.3 kPa under the released figure; it is open. No bubble at any joint. 72 mm of air over the axle tube as drawn, 65 with the axles 20 mm back; 50 between jacket and dirty tank less its heat shield; more than 18 in the direction the pipe slides, 9 under the rail (ASSUMED). Falls 5 mm a metre or more all the way. 20 L/s at about 50 Pa (CALCULATED). Each blocked, folded or broken state gives the alarm | reports/gate-3/floor-pack.md, reports/gate-3/gas-pipe-decision.md |
| R4 | hold | Chocks, level, legs, jacks, neck prop, second latch, chains | Battery guard 280 mm or more above the road, 284 drawn (300 was asked, UNMET). Chocks in before the first stand is lowered. At most 1 degree out of level (ASSUMED). Rated 2.0 times the worst calculated load, full tanks and four guests; the scale's reading in step R1 is lower. Open until reviewed: front legs 52 kN (11,700 lb) each, rear jacks 28 kN (6,300 lb) each, tyres carry 54% or more | SAF-16, SAF-32, chassis/frame-v1.yaml |
| R12 | hold | Steps and meter | 24,000 ohm or more from house to lowest step and rail, wet and dirty. Test button and broken wire both seen | reports/gate-3/night-and-touch.md, HZ-59, SAF-40 |
| R9 | hold | Moving list, then level, chocks and legs | Every line signed before the wheels turn. Afterwards as in step R4 | SAF-16, SAF-27, SAF-28, SAF-32 |
| R10 | hold | Every anchor and strap | 14 kN along the strap for a minute (the scale shows 11.3 to 12.7), head moves 30 mm at most along the strap; open until the shell study is reviewed. Every strap opens by hand, with two actions, without whipping | SAF-17, SAF-40, reports/gate-4/faster-anchors.md |
| R13 | hold | The practice, both doors | Each person out by both doors in the dark, 3 times, without touching house and ground at once. Both out and clear within 3 minutes in all five night trials (numbers ASSUMED) | reports/gate-3/night-and-touch.md, HZ-59, SAF-40 |
| R11 | hold | Voltage frame to stake with post, sun and battery on, one after the other | 12 V direct or less and 5 V alternating or less, each time; the 30 mA sensor trips on its test button. Limits are electrical's judgement, read by its reviewer | HZ-59, SAF-17, reports/gate-4/faster-anchors.md |
| R5 | witness | Lamps and rear bar | All lamps of FMVSS 108. Lower edge of the bar 560 mm or less above the road | LEG-03, SAF-07 |
| R6 | hold | Test list | Every rule of `interfaces/safety-coverage.md` has a passed test on real parts. Today 29 of 51 lack even a written one | interfaces/test-plan.md, SAF-41 |
| R7 | hold | Scale ticket | 12,500 lb or less with the scale's error. Hitch share inside the limits the sway study sets. No tyre, axle or truck rating passed | SYS-001, SAF-05, SAF-38, LEG-01 |
| R8 | hold | Brakes, turn, bolts | Stops from 32 km/h in 12.2 m. No paint mark has moved. The mark between body and frame is where it was | SAF-04, SAF-27, SAF-31, SAF-37 |

## What must be seen before it is covered

From the [list before the build](../reports/gate-3/before-the-build.md). The chosen inspector's own list replaces it; nobody was asked. Doing all of it does not make the house certified, safe or road legal.

| Step | Who looks | What must be open to see | Hidden by step |
| --- | --- | --- | --- |
| T1 | Our own photograph or film | Metal marks and mill papers, before paint | T3 |
| T2G | **STOP 1a**, licensed engineer for trailers | Trial corner, each weld of the neck bare, ultrasound, magnetic powder and dye, sizes | T3 |
| F4 | Our own photograph or film | The real plug measured, every weld of the battery frame bare, dye test, the broken sample corner | T3 |
| T3 | **STOP 1b**, licensed engineer for trailers | Neck joint before its last plate: faces, isolation, bolts marked | T4 |
| T4 | **STOP 1c**, state or label inspector | Bare frame: number, cross-members, papers of axles, coupler and brakes, brake and light wires, clips, earth point; the four cross-members and both cross tubes of the battery with their welded frame, x 2,584 to 3,732, rear bolts marked | S3 |
| S1 | Our own photograph or film | Every plate mark against the fixing list, panel maker's batch record, coin test, broken strip, one cut edge | S2 |
| S2 | Our own photograph or film | Openings with foam edges, patches, inserts, the pulled ones | S3, S4 |
| S3 | Our own photograph or film | Glue faces and the whole lowering on film; every bolt between floor and frame | S4 |
| S11 | Our own photograph or film | The same for the raised floor | S4 |
| S4 | Our own photograph or film | Inside angles and floor edge | S5 |
| S12 | **STOP 2**, state or label inspector | The shell: step doublers, roof joints, hold-down bars, floor bolts from below | S7 |
| S7 | **STOP 2b**, state or label inspector | Power bay's fire lining layer by layer, seams, cable passages; wheel covers; gutters. Photographs may do | E3 |
| S9 | Our own photograph or film | Ladder plates and bars before the trim; window beds and flashing before the trim, each way out opened, glass marks | S10 |
| S10 | Our own photograph or film | Rain and air test, on film | W1, I1 |
| W1 | Our own photograph or film | Tank straps, one opened; nothing in the battery's place | W4 |
| W4 | **STOP 3**, state or label inspector | All pipes with slopes, vents and straps; water pressure on bare pipes; drains. NOAH fills drains 3 m high: ask | I1 |
| E1 | **STOP 3**, state or label inspector | Every cable, support, bend, passage and label | I1 |
| E3 | **STOP 3**, state or label inspector | Power bay with covers off: lugs marked, clearances, fuses, the diagram beside it | I1 |
| F1 | **STOP 1d**, fire engineer | Fire floor over the battery: layers, joints, air gap, water test from above | S3 |
| E11 | **STOP 3**, state or label inspector | First high-voltage test | I1, E8 |
| E12 | **STOP 3**, state or label inspector | Roof cable entries, tried with water | E4, I1 |
| E4 | Our own photograph or film | Brackets and shutdown units before the panels lie | E5 |
| E5 | **STOP 3**, state or label inspector | Second high-voltage test, earth, breakers | E6 |
| E6 | **STOP 3b**, state or label inspector | Battery papers and numbers, battery frame, cradle plates with sleeves, blocks and shims, joint to the gas pipe with its second air test, cut-off, frost and heat lock | F3 |
| F3 | Our own photograph or film | Guard, open sides, water contacts | R4 |
| C1 | **STOP 3**, state or label inspector | Ducts, slopes, dampers, sleeves | I1 |
| C6 | **STOP 3**, state or label inspector | Every refrigerant joint, nitrogen test, vacuum | I1, C2 |
| I1 | Our own photograph or film | Fire lining before the next layer | I2 |
| K2 | **STOP 3**, state or label inspector | Protection wires and contacts | I1 |
| K3 | **STOP 3**, state or label inspector | Sensors and signal wires | I1 |
| K6 | Our own photograph or film | Every protection acting, on film with the date | C5, E6 |
| R2 | Our own photograph or film | Axle holes, hangers, torque marks, breakaway test | R3 |
| R3 | Our own photograph or film | Hanger bolts by photograph, boards on the rails, both battery dummies up and down | E6 |
| F2 | **STOP 3a**, state or label inspector | Gas pipe of each battery: joints, slope, mouths above the roof, plug test | E6 |
| R12 | Our own photograph or film | Insulated steps at both doors, their measured values, the meter tried | E9 |
| R9 | Our own photograph or film | Glue strip, neck and doors before the first move and after it | E10 |
| R11 | **STOP 3c**, state or label inspector | Before the first night: alarms and ways out tried | C4 |
| R5 | **STOP 3b**, state or label inspector | Lamps, tape, rear bar, labels | R9 |
| R6 | **STOP 4**, state or label inspector | Final visit: everything working | R7 |

## Steps whose drawing is still to come

No drawing of the whole house is released, so no step may be built. In these steps something has not even been drawn, or only in a study's sketch.

| Step | Title | What is missing |
| --- | --- | --- |
| F4 | Weld the steel frame that holds the two batteries | A sketch and a list of positions exist. No released drawing, no welding plan |
| T3 | Put the frame together | Neck joint, cross tubes, shoes and battery frame have sizes and positions on paper, no released drawing. Lowering the frame between the rails is still to be tried in CAD |
| S1 | Get the flat panels | The plate list is a first one, on paper. Its values are calculated, review still due, and the first pull on a plate is still to come |
| S2 | Cut openings and set patches and inserts | The ladder points have a study's sketch with sizes, no released drawing. That the wall's edge holds them is still to be shown. Drawing missing completely: the plate for the cupboards, fixings for gas pipes and entry steps. The size of the lead holes with their sleeves is missing too |
| S3 | Glue and bolt the floor to the frame | Floor bolts on brackets at the rails' webs instead of through the flanges |
| S11 | Lay the raised floor over the truck | Bolts of the raised floor on brackets at the neck's webs |
| S9 | Fit windows, skylight and door | Outside screens and the skylight's frame are still to be drawn. Ladder points: a study's sketch only |
| W1 | Hang and strap the tanks | Tanks made to size, their brackets, and the heat shield under the rear tank |
| W2 | Drains and vents | The heater's drain pipe to its floor hole at x 65, y 1,690; the heater stays empty until it is drawn. The way of the rear tank's roof vent, which crosses the garden's feed filter |
| E1 | Run cables before the linings | Sleeves and seals of the lead holes |
| E2 | Prepare the two batteries on the bench | **The cradle.** Plug covers, fuse case, and how a hand reaches the fuse past the guard. The control box's own manual was closed to us |
| E3 | Fit out the power bay | Contactor box, inside main switch with its two start buttons, and the meter between frame and stake |
| F1 | Fire floor over the battery's place | A layer sketch exists. Still to be drawn: the loose edge strips, hangers, hold-downs, the watertight sheet with its edges, the swelling strip (no product chosen) |
| E6 | Battery in, first power | The splash cover, and the flange joint: its size is still unknown. Whether the battery's own valve stands test air from outside is still to be asked |
| F3 | Guard under the battery, water and heat sensors | The opening for a hand at the fuse, sensor holders. The guard as drawn now still has to be simulated |
| C1 | Air ducts, exchanger, hood and fans | Trays, gas fans, their contacts and grilles: sketch in reports/gate-3/gas-leak-fix.md, still to be drawn, products still to be chosen. The garden's fan box with its flap still has to be drawn, sizes in reports/gate-3/drying-duct.md |
| C2 | Set and connect the climate units | Brackets, drip trays and pipes: places in floor plan 5 only. Person, water pump and lamp stand close under the rooms' unit; still to be solved |
| I2 | Kitchen and storage | The plates behind kitchen, hob, fridge, food drawers and power bay carry less than is asked; one long plate is proposed, without a value. Cupboards themselves only as a layout plan |
| I3 | Bed, guards, rails and ladders | Ladders and points: a study's sketch, no maker found, no label. No window is shown as a way out while the frame is live |
| I5 | Smoke door of the bed | Sketch only. Seal, lever, springs and magnet are still to be chosen; stairs and leaf still to be tried in cardboard |
| G5 | Put the garden into the house | The rear post of the garden front stands under the skylight's hole: what holds it there is still to be calculated. Film frames are a study's idea |
| D2 | Bay, tray, lock and road mounts | The machine's mounting points for the road |
| D5 | Eye and skin rinse, before any acid | Its fixing. No product chosen |
| R2 | Drill the webs and hang the axles | The axle hangers: plates welded round the tube by the axle's maker miss their long life on paper (DEC-074), a redesign and a shaker test come first; the order of this step with axles that arrive with their plates. The axle maker's chart is missing |
| R3 | Fire boards on the rails, and the batteries' way up | Fixing of the boards |
| F2 | Gas pipes of the battery, with their leak test | Route and heights are in a study. How much air a tight pipe may take is still to be set. Still to be drawn: folding joint, wall fixing, membranes, blow fan, cover at the rear steps, and a free place for the tail lamp |
| R4 | Hitch, legs, jacks and chains | Ratings and drawings of legs, rear jacks and neck prop |
| R12 | Entry steps that carry no current, and the meter to the ground stake | Entry steps for both doors, covers for door edge and handle (about 16 kg a door, ASSUMED, in no weight list) |
| R10 | Set and pull-test the ground anchors | Anchor kind, number and the frame's places for the straps |
| R5 | Lights, tape, rear guard and labels | The arms of the rear bar are still to be calculated on this frame. The lamps have to move behind or beside the bar; no place is drawn |

## Every step

Skill: 1 careful beginner, 2 experienced hobby builder, 3 trade level. Own and paid hours are the likely ones.

| Step | Title | After | People | Skill | Own hours | Paid hours | Licensed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | Give the design to the professionals | none | 1 | 3 | 0 | 40 | Licensed engineer for trailers, Licensed structural engineer, Fire engineer, Licensed electrician, Licensed plumber |
| P2 | Agree on the legal path and the inspection visits | P1 | 1 | 2 | 20 | 0 | State or label inspector |
| P3 | Set up the workshop | P1 | 2 | 2 | 60 | 0 | no |
| P4 | Make and break test pieces | P3 | 1 | 2 | 88 | 4 | Licensed structural engineer |
| P6 | Release to build | P1, P2, P4 | 1 | 3 | 0 | 120 | Licensed engineer for trailers, Licensed structural engineer, Fire engineer, Licensed electrician, Licensed plumber |
| P5 | Order, receive and weigh the parts | P6 | 1 | 1 | 70 | 0 | no |
| T1 | Cut and drill the frame parts | P5 | 2 | 2 | 45 | 0 | no |
| T2G | Weld the steel neck | P5 | 1 | 3 | 0 | 70 | Welder qualified to a structural welding code |
| F4 | Weld the steel frame that holds the two batteries | P5 | 1 | 3 | 0 | 40 | Welder qualified to a structural welding code |
| T3 | Put the frame together | T1, T2G, F4 | 2 | 2 | 84 | 0 | no |
| T4 | Lay brake wire, light wire and earth points | T3 | 1 | 2 | 18 | 4 | Licensed electrician |
| S1 | Get the flat panels | P5 | 2 | 2 | 30 | 0 | no |
| S2 | Cut openings and set patches and inserts | S1 | 2 | 2 | 100 | 0 | no |
| S3 | Glue and bolt the floor to the frame | T4, F1, S2 | 4 | 3 | 45 | 4 | Licensed structural engineer |
| S11 | Lay the raised floor over the truck | S3 | 4 | 3 | 30 | 4 | Licensed structural engineer |
| S4 | Stand up the walls | S3, S11 | 4 | 2 | 70 | 0 | no |
| S5 | Bring in what will be too big later | S4 | 2 | 1 | 18 | 0 | no |
| S8 | Join and strengthen the step | S4 | 3 | 3 | 40 | 4 | Licensed structural engineer |
| S6 | Set the roof and the skylight curb | S5, S8 | 4 | 3 | 60 | 4 | Licensed structural engineer |
| S12 | Rear hold-down bars | S6 | 2 | 2 | 12 | 0 | no |
| S7 | Wheel covers, power bay walls and gutters | S12 | 2 | 2 | 55 | 0 | no |
| S9 | Fit windows, skylight and door | S7 | 3 | 2 | 90 | 0 | no |
| S10 | Rain and air test | S9 | 2 | 2 | 20 | 0 | no |
| W1 | Hang and strap the tanks | S10, F1 | 2 | 2 | 45 | 0 | no |
| W2 | Drains and vents | W1 | 1 | 2 | 20 | 16 | Licensed plumber |
| W3 | Drinking water pipes and valves | W1 | 1 | 2 | 40 | 20 | Licensed plumber |
| W4 | Pressure test before covering | W3, W2 | 2 | 2 | 8 | 4 | Licensed plumber |
| W5 | Heater, pump, filters and light | W4, I1, E8 | 1 | 2 | 23 | 12 | Licensed plumber, Licensed electrician |
| W6 | Shower, basin, toilet and sink | W5, I1 | 1 | 2 | 36 | 0 | no |
| W7 | Clean, flush and send samples | W6, E6, K4, C4, D3 | 1 | 1 | 14 | 2 | Accredited water laboratory |
| E1 | Run cables before the linings | S10, F1 | 1 | 3 | 27 | 59 | Licensed electrician |
| E2 | Prepare the two batteries on the bench | P5, F4 | 1 | 3 | 39 | 16 | Licensed electrician, Fire engineer |
| E3 | Fit out the power bay | E1, E2, S7 | 1 | 3 | 0 | 78 | Licensed electrician |
| F1 | Fire floor over the battery's place | T4 | 2 | 2 | 26 | 2 | Fire engineer |
| E11 | First high-voltage test, no supply on | E3, E12, K2, K3, W4, C1, C6 | 1 | 3 | 0 | 6 | Licensed electrician |
| E8 | Temporary supply for tests | E11, I1 | 1 | 3 | 0 | 4 | Licensed electrician |
| E12 | Roof cable entries | S6, E1 | 2 | 3 | 2 | 4 | Licensed electrician |
| E4 | Roof panels and roof shutdown | E12, E3, E11 | 2 | 3 | 8 | 22 | Licensed electrician |
| E5 | Earth, breakers and insulation test | E8, E4, I2, I3, I5, W5, W6, G5, D2, C2, R2, R5 | 1 | 3 | 0 | 20 | Licensed electrician |
| E6 | Battery in, first power | E5, E2, R3, F2, K6 | 2 | 3 | 0 | 26 | Licensed electrician |
| F3 | Guard under the battery, water and heat sensors | E6 | 2 | 3 | 11 | 4 | Licensed electrician |
| E9 | First shore power | E6, R4, R12 | 2 | 3 | 0 | 8 | Licensed electrician |
| E10 | First sun on the battery | E6, R9, E9 | 2 | 3 | 0 | 9 | Licensed electrician |
| C1 | Air ducts, exchanger, hood and fans | S10 | 1 | 2 | 53 | 2 | Technician with EPA 608 certificate |
| C6 | Lay and test the refrigerant pipes | C1, S7 | 2 | 3 | 4 | 10 | Technician with EPA 608 certificate |
| C2 | Set and connect the climate units | C6, E3, I1, E8, I2, G5 | 2 | 3 | 4 | 10 | Technician with EPA 608 certificate, Licensed electrician |
| C5 | Let the refrigerant in | C2, K2, G5, E5, K6 | 2 | 3 | 3 | 4 | Technician with EPA 608 certificate |
| C4 | Measure the air | C2, E6, I3, K4, I4, R4, R11 | 1 | 2 | 18 | 0 | no |
| I1 | Close linings and lay the floor covering | W4, E1, C1, C6, E11, E12, K2, K3 | 2 | 2 | 90 | 4 | State or label inspector |
| I2 | Kitchen and storage | I1 | 2 | 2 | 110 | 0 | no |
| I3 | Bed, guards, rails and ladders | I1 | 2 | 2 | 66 | 0 | no |
| I5 | Smoke door of the bed | I2, I3, K2 | 2 | 3 | 34 | 0 | no |
| I4 | Labels, alarms and handbook | I2, I3, I5, K2 | 1 | 1 | 14 | 0 | no |
| G1 | Build racks and trays on the wet bench | P5 | 1 | 2 | 55 | 0 | no |
| G2 | Three water loops, leak-tested | G1 | 1 | 2 | 45 | 0 | no |
| G3 | Lamps | G1 | 1 | 2 | 15 | 5 | Licensed electrician |
| G4 | Mushroom boxes with suction | G1 | 1 | 2 | 26 | 0 | no |
| G5 | Put the garden into the house | G2, G3, G4, I1, E8 | 2 | 2 | 45 | 0 | no |
| G6 | First planting | G5, D4, K4, W7 | 1 | 1 | 18 | 0 | no |
| D1 | Get the dosing machine | P5 | 1 | 2 | 15 | 0 | no |
| D2 | Bay, tray, lock and road mounts | I1, D1 | 2 | 2 | 45 | 0 | no |
| D3 | Water, drain and level unit | D2, G5, W5 | 1 | 2 | 23 | 3 | Licensed plumber |
| D5 | Eye and skin rinse, before any acid | D2, G5 | 2 | 2 | 6 | 0 | no |
| D4 | Water run, then chemicals | D3, D5, E6, K4, W7, R4 | 2 | 2 | 18 | 0 | no |
| K1 | Six controllers on a test board | P5 | 1 | 3 | 75 | 0 | no |
| K2 | Hard-wired protection | E1, S10 | 1 | 3 | 29 | 16 | Licensed electrician |
| K3 | Sensors and signal wires | S10 | 1 | 2 | 45 | 0 | no |
| K6 | Every protection acts | K2, E5, I4 | 2 | 3 | 8 | 6 | Licensed electrician |
| K4 | Join controls and house | K1, K2, K3, E6, W6, C5, R4, E9 | 2 | 3 | 75 | 0 | no |
| K5 | Server, network and Starlink | K4 | 1 | 2 | 26 | 0 | no |
| R1 | Weigh the house on its stands | I2, I3, I4, W6, G5, D2, E4, C2, K3 | 2 | 2 | 16 | 6 | Licensed engineer for trailers |
| R2 | Drill the webs and hang the axles | R1 | 2 | 3 | 70 | 6 | Licensed engineer for trailers |
| R3 | Fire boards on the rails, and the batteries' way up | R2, E2, F1 | 2 | 2 | 18 | 2 | Licensed engineer for trailers |
| F2 | Gas pipes of the battery, with their leak test | R3, R5 | 2 | 3 | 30 | 4 | Fire engineer, State or label inspector |
| R4 | Hitch, legs, jacks and chains | R2, R3, E6, F3 | 2 | 2 | 26 | 4 | Licensed engineer for trailers |
| R12 | Entry steps that carry no current, and the meter to the ground stake | R4, I4, E3 | 2 | 2 | 18 | 4 | Licensed electrician |
| R9 | Move the house out of the hall and set it up again | R4, R5, E9 | 2 | 2 | 16 | 3 | Licensed engineer for trailers |
| R10 | Set and pull-test the ground anchors | R9, E9, E10 | 2 | 2 | 16 | 4 | Licensed structural engineer |
| R13 | Practise leaving a live house | R10, R12, I3, I4 | 2 | 1 | 13 | 0 | no |
| R11 | First switching on with ground straps on | R10, R13, I4 | 2 | 3 | 0 | 4 | Licensed electrician |
| R5 | Lights, tape, rear guard and labels | R2 | 1 | 2 | 26 | 0 | no |
| R6 | Try every protection and every mode | C4, E9, K5, D4, W7, I4, R4, R5, R11 | 2 | 3 | 90 | 20 | Licensed electrician, Licensed plumber |
| R7 | Certified scale | R4, R5, R6, G6 | 2 | 1 | 10 | 0 | no |
| R8 | Papers, and the first tow | R7 | 2 | 3 | 30 | 16 | Licensed engineer for trailers, State or label inspector |

## Jigs

| Jig | What it does | How good it must be |
| --- | --- | --- |
| J1. Level build stands | Six steel stands under the rails carry the house until the axles go on, with a load cell in each. Two more stands hold the neck under the risers until its own two front legs take over in step S11, with a cell under each | Tops level within 2 mm over the whole length. Each stand and cell rated for the worst uneven load the engineer finds, 2,500 kg or more |
| J2. Frame squaring fixture | Stops on the floor or on two straight beams hold the rails parallel while bolts are set | Diagonals within 3 mm, rails straight within 2 mm |
| J3. Neck weld fixture | Holds neck beams, risers and pin plate while they are welded, with room to turn them | Pin centre within 3 mm of the frame's middle line |
| J4. Flat glue table with vacuum bag | Presses skins and foam together. Needed only if the panels are made at home | Flat within 1 mm in any 2 m. At least 2.6 x 8.2 m, or panels are made in halves with a joint that is still to be designed |
| J5. Cutting templates for windows and door | One rounded template for each opening, made from the released drawing | Within 1 mm. Corner radius as drawn |
| J6. Insert drilling block | Sets depth and angle of every blind insert, so that none reaches the outer skin | Depth stop within 0.5 mm. Try it on scrap first |
| J7. Wall props and corner clamps | Hold walls upright while the angles cure | Upright within 2 mm over the height. At least two props a wall |
| J8. Axle hanger drill template | Steel plate with hardened bushes, clamped on the rail web, one for left and right | Hole places within 0.3 mm. Position is set after the weighing, never before |
| J9. Glue strip spacers | Hard rubber blocks that keep the elastic strip 5 mm thick | 5.0 mm within 0.3 mm |
| J10. Wet bench for the garden | A frame with the garden's real outside size, a drain pan and lamps, to run the garden before the house exists | Same bolt places as the house |
| J11. Controls test board | Switches, dials and lamps in place of the real sensors, valves and fans | Every signal of ICD-07 can be made wrong by hand |
