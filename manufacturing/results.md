# Tables of the build plan

Made by `python manufacturing/plan.py` from `plan.yaml` and `cost.yaml`. Do not edit by hand. **DO NOT BUILD FROM THIS.** Hours ASSUMED, sums CALCULATED.

## Hours and calendar

| | Shorter gooseneck | 8.0 m bumper-pull |
| --- | --- | --- |
| Builders' own hours | 2,385 (1,321 to 4,198) | 2,339 (1,295 to 4,113) |
| Of these, hours of a third and fourth person, likely | 142 on about 15 days | 114 on about 12 days |
| Paid professionals' hours | 662 (348 to 1,240) | 584 (304 to 1,104) |
| Calendar, two builders, five days a week, months | 19.1 (14.1 to 28.1) | 18.3 (13.6 to 27.4) |

| Module, builders' own hours | Shorter gooseneck | 8.0 m bumper-pull |
| --- | --- | --- |
| house | 1,830 (1,017 to 3,202) | 1,784 (991 to 3,117) |
| garden | 204 (112 to 355) | 204 (112 to 355) |
| dosing | 101 (56 to 181) | 101 (56 to 181) |
| controls | 250 (136 to 460) | 250 (136 to 460) |

## Where the money goes, US dollars

Each amount is the average over the draws near the middle total, so the columns add up.

| | Gooseneck, two owners do all work that needs no licence | Gooseneck, everybody is paid | Bumper-pull, two owners | Bumper-pull, everybody is paid |
| --- | --- | --- | --- | --- |
| parts and materials | $181,900 | $182,200 | $187,500 | $187,900 |
| chassis | $31,300 | $31,300 | $27,000 | $27,000 |
| tools and jigs | $14,300 | $14,300 | $14,300 | $14,300 |
| tests, inspections and engineers' reviews | $35,000 | $35,000 | $32,600 | $32,800 |
| licensed trades | $66,000 | $65,900 | $58,800 | $59,000 |
| hall rent | $48,400 | $48,400 | $46,500 | $46,600 |
| shipping and tax | $25,700 | $25,800 | $25,800 | $25,800 |
| reserve for forgotten things | $38,400 | $38,800 | $38,500 | $38,900 |
| building work without a licence | $0 | $159,300 | $0 | $155,800 |
| **total, middle and range** | $440,800 ($333,700 to $575,900) | $601,100 ($437,000 to $812,000) | $430,700 ($327,000 to $562,600) | $588,100 ($429,200 to $793,300) |
| two owners with a hall of their own | $392,900 ($295,900 to $515,200) |  | $384,500 ($290,600 to $503,500) |  |

Largest guesses, by how far each alone moves the bills between its low and high end (8 of 10 draws): Things forgotten so far $44,100; Paid: electrician $34,000; Hall rent $28,300; Paid: trailer engineer $26,400; Shipping and tax $23,300 (bumper-pull).

## Cost, US dollars

Middle value, and the range that holds 8 of 10 draws.

| | Shorter gooseneck | 8.0 m bumper-pull |
| --- | --- | --- |
| parts | $234,500 ($193,200 to $282,000) | $234,800 ($193,800 to $282,200) |
| shipping, tax, forgotten things | $64,200 ($37,600 to $100,900) | $64,300 ($37,700 to $101,000) |
| paid professionals | $93,500 ($60,900 to $137,600) | $84,900 ($54,900 to $125,700) |
| workshop rent | $47,800 ($35,200 to $64,100) | $46,100 ($33,700 to $62,000) |
| **All bills** | $440,800 ($333,700 to $575,900) | $430,700 ($327,000 to $562,600) |
| builders' own hours, if they were paid | $158,000 ($95,200 to $248,000) | $154,300 ($93,600 to $242,500) |

| One module alone, parts with shipping and forgotten things | |
| --- | --- |
| garden | $11,800 ($8,400 to $16,500) |
| dosing | $26,000 ($20,300 to $32,700) |
| controls | $9,100 ($6,400 to $12,700) |

### Every cost line

Likely (low to high), before shipping and tax.

| Line | Module | Shorter gooseneck | 8.0 m bumper-pull | Label | Basis |
| --- | --- | --- | --- | --- | --- |
| Parts already priced in the parts list, without lamps and controls | house | $22,600 ($20,300 to $29,400) | same | SOURCED | bom/parts.csv, without the stock tanks, which do not fit |
| Lamps already priced | garden | $1,600 ($1,500 to $2,300) | same | SOURCED | bom/parts.csv |
| Controllers, server, dish, already priced | controls | $1,400 ($1,200 to $1,800) | same | SOURCED | bom/parts.csv |
| 14 solar panels | house | $6,200 ($4,500 to $9,500) | same | ASSUMED | 9,366 Australian dollars in bom/parts.csv at 0.66, the exchange rate from memory; no US seller found |
| Parts in the list without a price | house | $5,800 ($3,500 to $9,000) | same | ASSUMED | fuses, contactors, frost valves, spring valves, water lamps, refrigerator, hob, ladders |
| Frame metal, plates and bolts | house | $18,000 ($11,000 to $33,000) | $15,000 ($9,000 to $28,000) | ASSUMED | about 810 to 1,040 kg without axles. One 25 ft length of 10 in channel costs $2,333 for 136 lb in a web shop, $17 a pound, https://www.onlinemetals.com/en/buy/aluminum/10-x-2-6-x-0-24-aluminum-channel-6061-t6-extruded-american-standard/pid/14708; trade price ASSUMED at about half |
| Axles, brakes, wheels, lamps | house | $6,000 ($3,200 to $10,000) | same | ASSUMED | a stock pair of 7,000 lb axles with brakes, wheels and lamps is $3,187, https://farmwheel.com/p-2284-14000-lb-brake-torsion-axle-trailer-kit-both-axles-with-brakes.aspx; ours need a thicker tube and a side bracket |
| Anti-lock for the brakes | house | $1,600 ($700 to $3,500) | same | ASSUMED | brakes made for it are $224 an axle, https://www.etrailer.com/Trailer-Brakes/Lippert/LC83PX%20.html; hubs, sensors and control unit not priced |
| Coupler, chains, legs and jacks | house | $2,300 ($1,200 to $4,200) | $1,300 ($700 to $2,500) | ASSUMED | judgment |
| Flat body panels, bought cut to size | house | $31,600 ($21,600 to $49,900) | $36,100 ($24,700 to $57,000) | ASSUMED | area from plan.py times the panel price |
| Angles, patches, glue, inserts, wheel covers, curb | house | $5,500 ($3,000 to $10,000) | $4,500 ($2,500 to $8,000) | ASSUMED | judgment; the gooseneck has the step |
| Windows and skylight | house | $20,600 ($14,000 to $32,700) | $22,300 ($15,200 to $35,500) | ASSUMED | glass area times the glass price |
| Door, outside screens, gutters | house | $5,500 ($3,000 to $11,000) | same | ASSUMED | judgment |
| Tanks made to size, pipes, fittings, sensors | house | $4,500 ($2,500 to $8,000) | same | ASSUMED | judgment; stock tanks are $305 to 508 each in bom/parts.csv and do not fit |
| Cables, breakers, switches, ducts | house | $7,000 ($4,000 to $12,000) | same | ASSUMED | judgment, 63 kg of wiring |
| Battery box, power bay, fire barriers | house | $3,500 ($1,800 to $7,000) | same | ASSUMED | judgment; fire parts may grow |
| Air ducts, fans, dampers, line sets | house | $2,000 ($1,000 to $4,000) | same | ASSUMED | judgment |
| Kitchen, bath, furniture, linings, bed | house | $15,000 ($8,000 to $30,000) | same | ASSUMED | judgment; light boards cost more than plywood |
| Extinguishers, more alarms, anchors, straps, panel store | house | $2,500 ($1,200 to $5,000) | same | ASSUMED | judgment; anchors are not designed |
| Racks, trays, pumps, garden front, mushroom boxes | garden | $6,500 ($3,500 to $13,000) | same | ASSUMED | judgment |
| Nutrient Dosing Machine | dosing | $18,400 ($13,000 to $26,000) | same | SOURCED | its own project estimates about $18,450 for one prototype, work included, https://github.com/kfost-source/nutrient-dosing-machine |
| Dosing bay, tray, mounts, level unit, first chemicals | dosing | $1,100 ($500 to $2,500) | same | ASSUMED | judgment |
| Sensors, load cells, relays, boxes, test board | controls | $5,000 ($2,500 to $10,000) | same | ASSUMED | judgment; load cells not chosen |
| Jigs | house | $5,000 ($2,500 to $9,000) | same | ASSUMED | J1 to J9; without the glue table |
| Tools bought or hired, glue and paint supplies | house | $8,000 ($4,000 to $15,000) | same | ASSUMED | judgment |
| Test pieces, cold box, laboratory | house | $3,000 ($1,200 to $7,000) | same | ASSUMED | judgment |
| Outside weld inspector with dye test | chassis | $700 ($300 to $1,500) | $0 ($0 to $0) | ASSUMED | one visit |
| Inspection label, plate, title, carrier to the scale | house | $1,800 ($700 to $5,000) | same | ASSUMED | Washington names about $200 a visit |

| Rate per hour | | Label | Basis |
| --- | --- | --- | --- |
| electrician | $110 ($75 to $150) | SOURCED | $75 to 150, https://www.consumeraffairs.com/homeowners/hourly-rate-for-electricians.html; middle ASSUMED |
| plumber | $110 ($80 to $200) | SOURCED | $45 to 200, master $80 to 200, https://angi.com/articles/plumber-cost.htm; middle ASSUMED |
| welder | $95 ($60 to $125) | SOURCED | $60 to 125, https://www.angi.com/articles/welding-cost.htm; middle ASSUMED |
| trailer engineer | $165 ($100 to $230) | SOURCED | structural engineer $100 to 230, https://homeadvisor.com/cost/architects-and-engineers/hire-an-engineer; a trailer engineer is ASSUMED the same |
| other | $140 ($90 to $220) | ASSUMED | refrigeration, burner, inspector, laboratory |
| own | $60 ($35 to $90) | ASSUMED | what a small workshop might charge for the builder's own hours |

## Every inspection point

Hold: work stops until someone other than the worker signs. Witness: an outside inspector should see it before it is covered. Record: write it down.

| Step | Kind | What | Limit | Source |
| --- | --- | --- | --- | --- |
| P1 | hold | A name for each field, and the agreed list of test pieces | Frame, brakes and hitch; body; fire; electricity; water: all five named | SAFETY.md; brief 1.6 |
| P2 | hold | Visits agreed before anything is closed | At least: frame, open pipes and wires, finished house | reports/gate-1/legal-path.md; requirements/compliance-matrix.csv |
| P3 | record | Jig sizes, hoist test and floor | As in the jig table | this plan, ASSUMED |
| P4 | hold | Glue, inserts, slip and cold corners against the values used in the models | Glue breaks in the foam, not at the skin. Insert 3.0 kN with the engineer's reserve. Friction 0.25 or more. Coldest surface above 11.6 °C at 21 °C and 55% inside | deck-shell.md, chassis.md, shell-joints.md, SYS-005 |
| P6 | hold | Written acceptance for frame, brakes and hitch; body; fire; electricity; water | All five signed. One missing means no build | SAFETY.md; brief 1.6 |
| P5 | hold | Running weight list | If the sum is more than 1% over the plan, stop and solve it before the next page | SYS-001; 1% is ASSUMED |
| T1 | record | Length, hole size and hole places | Within 1 mm, holes within 0.3 mm (ASSUMED until there are drawings) | chassis.md |
| T2G | hold | Every weld seen, and dye test of the corner, gussets and pin | No crack, no undercut beyond the engineer's welding plan. Pin within 3 mm of the middle line | neck-frame.md; welding plan does not exist yet |
| T2B | record | Coupler on the middle line | Within 3 mm (ASSUMED) | chassis.md. The longer tongue is not drawn yet |
| T3 | hold | Square, straight, torque, isolation | Diagonals within 3 mm. Every bolt marked by a second person. More than 1 megohm between steel and aluminium before the bonding strap goes on (ASSUMED) | chassis.md, neck-frame.md |
| T4 | record | Each wire and the earth | 0.1 ohm or less from any metal part to the earth point | SAF-09 |
| S1 | hold | Size, weight, sound and test strip | No dull place larger than a hand (ASSUMED). The strip breaks in the foam. Weight within 5% | wall-core study, DEC-005 |
| S2 | hold | Openings, wall strips, inserts | Within 2 mm. Strips 300 mm or more, and no opening within 500 mm of the step. Pull one insert in twenty to the test load the engineer gives | DEC-027, DEC-031 |
| S3 | hold | Strip width and thickness, bolts, place of the panel | Strip 5 mm within 0.5 and at least 50 mm wide all along, seen from the side. Panel within 2 mm of its marks. Every bolt can be seen from below | DEC-027, DEC-031, SAF-37 |
| S11 | hold | Strip, bolts, height, front legs | Strip 5 mm within 0.5. Height within 2 mm (ASSUMED). Front legs locked, rated 52 kN each or more: 2.0 times the 26 kN of the worst case, full house, one leg 20 mm low | DEC-027, SAF-16, neck-frame.md |
| S4 | hold | Upright, square, angles | 2 mm over the height, diagonals within 4 mm (ASSUMED). No gap in any glue line | DEC-027 |
| S5 | record | List of parts that can no longer be taken out | None, or a written reason | brief 9.1, replaceable |
| S8 | hold | Step corner | Doublers without a dull place. No opening within 500 mm | DEC-027, deck-shell.md |
| S6 | hold | Glue lines, sag, anchor | No gap. Roof back within 1 mm after sandbags of 200 kg on boards, laid from the scaffold (ASSUMED). Nobody walks on it. Anchor pulled on this roof to the load the structural engineer writes down, no movement. Label beside it: leash only, one person, everyday ground straps on | shell study; SAF-29. SAF-26 asks for 22 kN when a harness is used: the leash does not reach that, so no roof task may count on it |
| S12 | hold | Bars and bolts | 8 bolts a bar, 10 for the severest storm. Torque marked by a second person | deck-shell.md, DEC-031 |
| S7 | record | Foam thickness and the cut skins | 40 mm at the wheels, 50 plus 25 mm at the bay | shell-joints.md |
| S9 | hold | Ways out | Each opens in 10 s with 89 N or less, passes an oval of 610 x 432 mm, screen included | SYS-011, SAF-40 |
| S10 | hold | Dry and tight before pipes and wires | No drop inside. Leakage written down; the climate model counts 0.2 house volumes an hour in use | params/th01.yaml, air.leakage |
| W1 | hold | Fixings, fill height, and a broken tank tried with a hose before any tank is filled | Holds with any one fixing open. 200 L poured into the pan as through a 25 mm hole all runs outdoors | SAF-08, SAF-35 |
| W2 | witness | Test of the drains before anything covers them | Kind of test, height and time: ask the inspector first, this step waits for the answer | code UNREAD. The NOAH guide names a 10 ft column of water, which may be a misprint for 10 inches |
| W3 | witness | Open drops and labels, against the water diagram | 25 mm or more and twice the pipe bore. `python water/check_system.py` passes for the pipes as built | SAF-11, DEC-023 |
| W4 | witness | Water pressure | 100 psi (6.9 bar) on the bare pipes, as the label scheme asks. No drop, no wet joint | NOAH inspection guide, stage 3; code UNREAD |
| W5 | hold | Heater locks, both valves and tap heat | No power with the tank empty or half full, 10 of 10 times. First valve opens at 4 bar, cut-out acts at 90 °C or less, second valve opens at 99 °C or less. 49 °C or less at every tap. Try the valves on a bench, outdoors, as the plumber decides | SAF-34, SAF-18, SAF-24 |
| W6 | record | Each fitting run for 10 minutes | No drop. Every drain empties | SYS-009 |
| W7 | hold | Laboratory report | No coliform bacteria in 100 mL. Legionella under 1 colony per mL after 14 idle days. No chlorine left in the drains, no chlorine product aboard | SAF-11, SAF-12, SAF-15 |
| E1 | witness | Open cables | As the wire schedule. Insulation 1 megohm or more, tested before devices are connected | DEC-024; electronics/power/; code UNREAD |
| E2 | hold | Frost lock and warmer | No charging below 3 °C or from 44 °C on, with any one part stuck and no computer. Voltage peak 3 V or more below the lowest rating. The design does not pass all of this yet | SAF-02, reports/gate-3/charge-faults.md |
| E3 | hold | Torque marks, clearances, one-line diagram as built | All marked by a second person. The electrician signs the diagram | DEC-024 |
| E8 | hold | Earth, insulation, high-voltage test and breaker of each circuit before it gets power | 0.1 ohm or less to earth, 1 megohm or more, breaker trips at 6 mA or less | SAF-09; code UNREAD |
| E4 | hold | Polarity, joints and tightness of the wires. The shutdown itself is tried in the sun, step E10 | Every string with the right polarity and near its drawn voltage under a lamp or in daylight. No drop at a cable entry | SAF-09, SAF-26 |
| E5 | witness | Electrical test report | 0.1 ohm or less. Ground-fault breakers trip at 6 mA or less. Solar earth fault found and cut off | SAF-09. The solar device is not chosen yet |
| E6 | hold | Each half alone | No lug more than 30 °C above the air (ASSUMED). The red switch opens both halves | DEC-024, SAF-02 |
| E9 | hold | Shore inlet, earth links, miswired post, red switch | The house takes no power from a miswired post. One earth link at a time. The red switch opens the shore contactor. No charge current with cold sensors | electrical.md, SAF-09, SAF-02 |
| E10 | hold | Shutdown, frost lock and peak voltage with real sun | 30 s after the red switch: 30 V or less inside, 80 V or less at the panels. No charge current with cold sensors. Peak 3 V or more below the lowest rating on that half. No charging from 44 °C on | SAF-09, SAF-26, SAF-02 |
| E7 | hold | A wet, damaged lead | The protection cuts it off. Tried by the electrician with a test resistor, never with a person | HZ-50, SAF-09 |
| C1 | hold | Distances, slopes and sleeves, before the linings | 3 m or more. No low point without a drain. No bubble at any sleeve | SAF-14, SAF-23, SAF-25 |
| C2 | hold | Leak test and vacuum report | As the unit's maker asks. Gas valves shut and tagged | SAF-25 is NOT met, DEC-029 |
| C5 | hold | Openings, alarm, joints with gas in | Two openings of 1,000 cm² each, free. Alarm 10 of 10 times, doorway fan stays off. No leak found | SAF-25, SAF-44 |
| C3 | hold | Carbon monoxide and stop loop | 9 ppm or less at the pillow over 8 h. Burner off within 60 s of 35 ppm. It never restarts by itself | SAF-23, DEC-017 |
| C4 | hold | Fresh air at the bed | 10 L/s or more at the bed, 1,500 ppm or less over 8 h, 7.5 L/s with one fan stopped | SAF-14 |
| I1 | witness | Signed open-wall visit | Every earlier witness point has a name and a date | P2 |
| I2 | record | Fixings, gaps and latches | Every item over 2 kg holds with one fixing open. 20 mm of gap | SAF-08, DEC-027 |
| I3 | hold | Getting out in the dark | Each person on the ground within 60 s from the bed. Guard holds 0.9 kN. The present study says the second person needs 68 to 71 s | SYS-011, SAF-36, fire-and-escape.md |
| I4 | hold | Alarm at the pillow | 75 dBA or more, power off. 10 of 10 calls understood | SAF-10, SAF-44 |
| G1 | record | Rack under load | Twice the wet weight for 24 h, no lasting bend (ASSUMED) | SAF-08 |
| G2 | hold | 48 hours and a power cut | No drop outside the pans | SYS-009 |
| G3 | record | Light and heat | Light map saved. Lamp cases as hot as their maker allows, no more | DEC-021 |
| G4 | hold | Suction with the door shut | 5 Pa or more below the room | SAF-20 |
| G5 | hold | Fixings, leaks, openings | Two fixings an item. No drop. Openings clear with grown plants | SAF-08, SAF-25 |
| G6 | record | Harvest weights and water use | Written down every day: they replace the assumed yields | SAF-19, tests/grow-trial |
| D1 | hold | The machine's own test list | All of its bench tests passed, with water | ICD-01 |
| D2 | hold | Tray, distance and way out | Tray holds 110% of the largest bottle. 0.5 m or more from the power bay. The machine passes with 10 mm each side | SAF-15, SAF-39 |
| D3 | hold | Dye test | Dye at ten times strength, pressure lost: none at any tap after 24 h | SAF-11, ICD-02 |
| D4 | hold | Stop on fault and a second measurement | Everything off within 1 s of a power cut. Hand meter agrees within the machine's own limits | ICD-01 |
| K1 | hold | Fault table on the board | Same result as the simulated house in every row. No rule broken | ICD-07; the model still breaks a rule in 56 of 30,552 cases |
| K2 | hold | All of it with every controller unplugged | Each protection acts. The list has a test date for each | SAF-41, SYS-007 |
| K3 | record | Every signal seen on the laptop | All signals of the list, right name, right sense | ICD-07 |
| K4 | hold | House without computers | Every line of the hand-control list works. Water stops within 60 s of a 0.5 L/min leak | SYS-006, SYS-007, SYS-009 |
| K5 | record | Server and internet unplugged | Nothing essential changes. The 30-day test follows | SYS-008 |
| R1 | hold | Weight, middle, and axle place | The two readings agree within 0.5%, which leaves the hitch load about 15 to 30 kg unsure. Total with axles, water and cargo 5,670 kg or less, with 3% to spare. The trailer engineer signs the axle place | SYS-001, chassis.md |
| R2 | hold | Axles square to the hitch, bolts, wheel nuts | Left and right distance from hitch to axle within 3 mm (ASSUMED). Torque marked by a second person. Anti-lock ring and sensor on every wheel. Every wheel holds the engineer's torque for 15 minutes after the breakaway pull | DEC-018, SAF-04 |
| R3 | hold | Hanger bolts before the tray hides them | Every paint mark photographed. Tray bolts at torque | chassis.md, what others must know, point 5 |
| R4 | hold | Legs, jacks, chains | Rated 2.0 times the worst calculated load, full tanks and four guests, not what the scale read in step R1. Front legs 52 kN each or more | SAF-16, SAF-32 |
| R5 | witness | Lamps and rear bar | All lamps of FMVSS 108. Lower edge of the bar 560 mm or less above the road | LEG-03, SAF-07 |
| R6 | hold | Test list | Every rule of `interfaces/safety-coverage.md` has a passed test on real parts. Today 31 of 49 have not even a written one | interfaces/test-plan.md, SAF-41 |
| R7 | hold | Scale ticket | 12,500 lb or less with the scale's error. Hitch share inside the limits of your trailer. No tyre, axle or truck rating passed | SYS-001, SAF-05, SAF-38, LEG-01 |
| R8 | hold | Brakes, turn, bolts | Stops from 32 km/h in 12.2 m. No paint mark has moved. The mark between body and frame has not moved | SAF-04, SAF-27, SAF-31, SAF-37 |

## Every step

Skill: 1 careful beginner, 2 experienced hobby builder, 3 trade level. Own and paid hours are the likely ones.

| Step | Title | Trailer | After | People | Skill | Own hours | Paid hours | Licensed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | Give the design to the professionals | both | none | 1 | 3 | 0 | 40 | Licensed engineer for trailers, Licensed structural engineer, Fire engineer, Licensed electrician, Licensed plumber |
| P2 | Agree on the legal path and the inspection visits | both | P1 | 1 | 2 | 20 | 0 | State or label inspector |
| P3 | Set up the workshop | both | P1 | 2 | 2 | 60 | 0 | no |
| P4 | Make and break test pieces | both | P3 | 1 | 2 | 80 | 4 | Licensed structural engineer |
| P6 | Release to build | both | P1, P2, P4 | 1 | 3 | 0 | 120 | Licensed engineer for trailers, Licensed structural engineer, Fire engineer, Licensed electrician, Licensed plumber |
| P5 | Order, receive and weigh the parts | both | P6 | 1 | 1 | 70 | 0 | no |
| T1 | Cut and drill the frame parts | both | P5 | 2 | 2 | 45 | 0 | no |
| T2G | Weld the steel neck | shorter gooseneck | P5 | 1 | 3 | 0 | 70 | Welder qualified to a structural welding code |
| T2B | Bolt up the tongue | 8.0 m bumper-pull | T1 | 2 | 2 | 24 | 0 | no |
| T3 | Put the frame together | both | T1, T2G, T2B | 2 | 2 | 70 | 0 | no |
| T4 | Lay brake wire, light wire and earth points | both | T3 | 1 | 2 | 18 | 4 | Licensed electrician |
| S1 | Get the flat panels | both | P5 | 2 | 2 | 30 | 0 | no |
| S2 | Cut openings and set patches and inserts | both | S1 | 2 | 2 | 90 | 0 | no |
| S3 | Glue and bolt the floor to the frame | both | T4, S2 | 4 | 3 | 45 | 4 | Licensed structural engineer |
| S11 | Lay the raised floor over the truck | shorter gooseneck | S3 | 4 | 3 | 30 | 4 | Licensed structural engineer |
| S4 | Stand up the walls | both | S3, S11 | 4 | 2 | 70 | 0 | no |
| S5 | Bring in what will not fit later | both | S4 | 2 | 1 | 18 | 0 | no |
| S8 | Join and strengthen the step | shorter gooseneck | S4 | 3 | 3 | 40 | 4 | Licensed structural engineer |
| S6 | Set the roof and the skylight curb | both | S5, S8 | 4 | 3 | 60 | 4 | Licensed structural engineer |
| S12 | Rear hold-down bars | both | S6 | 2 | 2 | 12 | 0 | no |
| S7 | Wheel covers, power bay walls and gutters | both | S12 | 2 | 2 | 55 | 0 | no |
| S9 | Fit windows, skylight and door | both | S7 | 3 | 2 | 80 | 0 | no |
| S10 | Rain and air test | both | S9 | 2 | 2 | 20 | 0 | no |
| W1 | Hang and strap the tanks | both | S10 | 2 | 2 | 45 | 0 | no |
| W2 | Drains and vents | both | W1 | 1 | 2 | 20 | 16 | Licensed plumber |
| W3 | Drinking water pipes and valves | both | W1 | 1 | 2 | 40 | 20 | Licensed plumber |
| W4 | Pressure test before covering | both | W3, W2 | 2 | 2 | 8 | 4 | Licensed plumber |
| W5 | Heater, pump, filters and light | both | W4, I1, E8 | 1 | 2 | 23 | 12 | Licensed plumber, Licensed electrician |
| W6 | Shower, basin, toilet and sink | both | W5, I1 | 1 | 2 | 36 | 0 | no |
| W7 | Clean, flush and send samples | both | W6, E6, K4, C4, D3 | 1 | 1 | 14 | 2 | Accredited water laboratory |
| E1 | Run cables before the linings | both | S10 | 1 | 3 | 25 | 55 | Licensed electrician |
| E2 | Build the battery box on the bench | both | P5 | 1 | 3 | 29 | 16 | Licensed electrician, Fire engineer |
| E3 | Fit out the power bay | both | E1, S7 | 1 | 3 | 0 | 70 | Licensed electrician |
| E8 | Temporary supply for tests | both | E3 | 1 | 3 | 0 | 8 | Licensed electrician |
| E4 | Roof panels and roof shutdown | both | S6, E1, E3 | 2 | 3 | 10 | 26 | Licensed electrician |
| E5 | Earth, breakers and insulation test | both | E8, E4 | 1 | 3 | 0 | 14 | Licensed electrician |
| E6 | Battery in, first power | both | E5, E2, R3 | 2 | 3 | 0 | 22 | Licensed electrician |
| E9 | First shore power | both | E6 | 2 | 3 | 0 | 8 | Licensed electrician |
| E10 | First sun on the battery | both | E6, R4 | 2 | 3 | 0 | 9 | Licensed electrician |
| E7 | Ground panels, leads and sockets | both | E10 | 1 | 2 | 16 | 8 | Licensed electrician |
| C1 | Air ducts, exchanger, hood and fans | both | S10 | 1 | 2 | 53 | 2 | Technician with EPA 608 certificate |
| C2 | Set and connect the climate units | both | C1, E3 | 2 | 3 | 8 | 20 | Technician with EPA 608 certificate, Licensed electrician |
| C5 | Let the refrigerant in | both | C2, K2, G5 | 2 | 3 | 3 | 4 | Technician with EPA 608 certificate |
| C3 | Diesel backup heater | both | R3, E3 | 1 | 3 | 14 | 12 | Technician trained on the diesel heater |
| C4 | Measure the air | both | C2, C3, E6, I3, K4, I4, R4 | 1 | 2 | 18 | 0 | no |
| I1 | Close linings and lay the floor covering | both | W4, E1, C1, K2, K3 | 2 | 2 | 90 | 4 | State or label inspector |
| I2 | Kitchen and storage | both | I1 | 2 | 2 | 110 | 0 | no |
| I3 | Bed, guards, rails and ladders | both | I1 | 2 | 2 | 55 | 0 | no |
| I4 | Labels, alarms and handbook | both | I2, I3, K2 | 1 | 1 | 14 | 0 | no |
| G1 | Build racks and trays on the wet bench | both | P5 | 1 | 2 | 55 | 0 | no |
| G2 | Three water loops, leak-tested | both | G1 | 1 | 2 | 45 | 0 | no |
| G3 | Lamps | both | G1 | 1 | 2 | 15 | 5 | Licensed electrician |
| G4 | Mushroom boxes with suction | both | G1 | 1 | 2 | 26 | 0 | no |
| G5 | Put the garden into the house | both | G2, G3, G4, I1 | 2 | 2 | 45 | 0 | no |
| G6 | First planting | both | G5, D4, K4, W7 | 1 | 1 | 18 | 0 | no |
| D1 | Get the dosing machine | both | P5 | 1 | 2 | 15 | 0 | no |
| D2 | Bay, tray, lock and road mounts | both | I1, D1 | 2 | 2 | 45 | 0 | no |
| D3 | Water, drain and level unit | both | D2, G5, W5 | 1 | 2 | 23 | 3 | Licensed plumber |
| D4 | Water run, then chemicals | both | D3, E6, K4, W7, R4 | 2 | 2 | 18 | 0 | no |
| K1 | Six controllers on a test board | both | P5 | 1 | 3 | 75 | 0 | no |
| K2 | Hard-wired protection | both | E1, S10 | 1 | 3 | 29 | 16 | Licensed electrician |
| K3 | Sensors and signal wires | both | S10 | 1 | 2 | 45 | 0 | no |
| K4 | Join controls and house | both | K1, K2, K3, E6, W6, C5, C3, R4 | 2 | 3 | 75 | 0 | no |
| K5 | Server, network and Starlink | both | K4 | 1 | 2 | 26 | 0 | no |
| R1 | Weigh the house on its stands | both | I2, I3, I4, W6, G5, D2, E4, C2, K3 | 2 | 2 | 16 | 6 | Licensed engineer for trailers |
| R2 | Drill the webs and hang the axles | both | R1 | 2 | 3 | 70 | 6 | Licensed engineer for trailers |
| R3 | Hang the battery tray and box | both | R2, E2 | 2 | 2 | 18 | 0 | no |
| R4 | Hitch, legs, jacks and chains | both | R2, R3 | 2 | 2 | 26 | 4 | Licensed engineer for trailers |
| R5 | Lights, tape, rear guard and labels | both | R2 | 1 | 2 | 26 | 0 | no |
| R6 | Try every protection and every mode | both | C4, E7, E9, K5, D4, W7, I4, R4, R5 | 2 | 3 | 90 | 20 | Licensed electrician, Licensed plumber |
| R7 | Certified scale | both | R4, R5, R6 | 2 | 1 | 10 | 0 | no |
| R8 | Papers, and the first tow | both | R7 | 2 | 3 | 30 | 16 | Licensed engineer for trailers, State or label inspector |

## Jigs

| Jig | What it does | How good it must be | Trailer |
| --- | --- | --- | --- |
| J1. Level build stands | Six steel stands under the rails carry the house until the axles go on, with a load cell in each. The gooseneck also stands on its own two front legs under the risers, with a cell under each | Tops level within 2 mm over the whole length. Each stand and cell rated for the worst uneven load the engineer finds, 2,500 kg or more | both |
| J2. Frame squaring fixture | Stops on the floor or on two straight beams hold the rails parallel while bolts are set | Diagonals within 3 mm, rails straight within 2 mm | both |
| J3. Neck weld fixture | Holds neck beams, risers and pin plate while they are welded, with room to turn them | Pin centre within 3 mm of the frame's middle line | shorter gooseneck |
| J4. Flat glue table with vacuum bag | Presses skins and foam together. Needed only if the panels are made at home | Flat within 1 mm in any 2 m. At least 2.6 x 8.2 m, or panels are made in halves with a joint that is not designed yet | both |
| J5. Cutting templates for windows and door | One rounded template for each opening, made from the released drawing | Within 1 mm. Corner radius as drawn | both |
| J6. Insert drilling block | Sets depth and angle of every blind insert, so that none reaches the outer skin | Depth stop within 0.5 mm. Try it on scrap first | both |
| J7. Wall props and corner clamps | Hold walls upright while the angles cure | Upright within 2 mm over the height. At least two props a wall | both |
| J8. Axle hanger drill template | Steel plate with hardened bushes, clamped on the rail web, one for left and right | Hole places within 0.3 mm. Position is set after the weighing, never before | both |
| J9. Glue strip spacers | Hard rubber blocks that keep the elastic strip 5 mm thick | 5.0 mm within 0.3 mm | both |
| J10. Wet bench for the garden | A frame with the garden's real outside size, a drain pan and lamps, to run the garden before the house exists | Same bolt places as the house | both |
| J11. Controls test board | Switches, dials and lamps in place of the real sensors, valves and fans | Every signal of ICD-07 can be made wrong by hand | both |
