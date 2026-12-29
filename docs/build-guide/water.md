# 3. Water

>!! **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** This house exists only on paper. Released drawings, a reading by licensed people, building and testing are all still to come.

Four kinds of water that must stay apart. Every pipe is tested before anything covers it.

{{BOM}}

## W1. Hang and strap the tanks {pagestep}

**Time:** 45 person-hours (25 to 80), a guess. **People:** 2. **Skill:** experienced hobby builder.

**First finish:** S10, F1.

>!! Working under the house. A full tank comes loose on the road.

* [Tanks made to size]{Qty: 3}
* [Pans with drain and sensor]{Qty: Some}
* [Common hand tools]{Qty: 1, Cat: tool}
* [Torque wrenches, 5 to 300 N·m, with a calibration paper]{Qty: 1, Cat: tool}
* [Four bottle jacks, 5 t each, and a trolley jack]{Qty: 1, Cat: tool}

1. **First, indoors, the floor under garden and drinking tank:** a sealed sheet with a rim of 140 mm, without a joint or bolt between x 2,540 and 3,760 mm, nothing electrical below the rim. Leave 150 mm of water behind a temporary edge for a day and look from below.
2. Put the tanks made to size on their brackets, each with two separate fixings.
3. Front dirty tank at x 120 to 760 mm, rear one at x 3,775 to 4,435, y 465 to 1,723, 63 L, behind the rear axle. **Nothing hangs in the battery's place, x 2,584 to 3,732.** A steel heat shield goes under the rear tank: the battery's gas pipes pass below it, 50 mm of air over their jackets. **Four inner walls in each dirty tank,** with level strips and a rinse pipe, or the water sways too hard on the road.
4. Drinking tank: 165 L, x 2,170 to 3,115 mm, with two upright ribs inside its front wall and a hollow for the valves, in a tray with sides of 350 mm whose sump lies ahead of the battery. Straps at x 2,330 and 2,430, 2,840 and 2,940, ties at 2,270, 2,590 and 2,890; **every strap bolt sized for 5 kN.**
5. The tank under the stairs on two posts, 28.7 L, drain at x 440. It rides empty.
6. **The three garden tanks stay separate below water:** so that one leak empties only one. Each gets one lift-out wall, provisional until the shaking trial.
7. Set the pan with its drain under the drinking tank.
8. Insulate and heat the tanks that hang outside.

>! **STILL TO BE DRAWN:** Tanks made to size, their brackets, and the heat shield under the rear tank.

>i **SAF-35 (a broken tank) is unmet until there is room for the tray and the trial has passed.** Places by the plumbing study (under-the-floor.md). 165 L last about 2.0 ordinary days, 2.3 with two canisters of 15 L, because the taps rest once the front dirty tank is 75% full.

**Hold point:** Fixings, fill height, and a broken tank tried with a hose before any tank is filled. **Limit:** Holds with any one fixing open. 200 L poured into the pan as through a 25 mm hole all runs outdoors. Dry below the garden floor after a day. (Source: SAF-08, SAF-35)

**Before it is covered:** Our own photograph or film. Tank straps, one opened; nothing in the battery's place. Hidden by W4.

## W2. Drains and vents {pagestep}

**Time:** 36 person-hours (20 to 60), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** W1.

>! **Licensed person:** licensed plumber. See [who must do what](licensed.md).

>!! Sewer gas in the bedroom.

* [Drain pipes, vents, dry traps]{Qty: Some}
* [Common hand tools]{Qty: 1, Cat: tool}
* [Low-pressure gauge and air pump for drains]{Qty: 1, Cat: tool}

1. **No drain through the floor between x 2,540 and 3,760 mm, none through a wheel cover.** Holes by the plumbing list: shower, toilet, basin, relief valves and garden feed to the front tank; to the rear tank the sink, the garden tray at x 4,192, y 546 and a funnel at x 4,352, y 590 with a gas-tight cap; the drinking tank's drain and its tray's at x 2,440; pump and frost drains at x 4,560, y 110; the rooms climate unit's drip water at x 4,440, y 110, a hole of 25 mm.
2. Fall of at least 1 in 50 to the tank. Vent above the roof.
3. **The dosing machine has no drain pipe.** Rejected batches go into a can in a drawer that a person empties daily; into the funnel only what has pH 7 or more.
4. The frost pipe runs under the floor from x 4,560 forward to 4,150 mm on the sun side. A hose of 1.3 m is laid out to it on arrival.
5. Level the house first: the garden tray's pipe falls only 2 in 100.
6. Dry trap at every inlet except the toilet.
7. Close the ends and do the test the inspector has named in writing.

>! **STILL TO BE DRAWN:** The heater's drain pipe to its floor hole at x 65, y 1,690; the heater stays empty until it is drawn. The way of the rear tank's roof vent, which crosses the garden's feed filter.

>i **SAF-22 (draining before frost) is unmet:** eleven frost valves must all open, and on paper they open too late when the linen cabinet's openings are covered. The front corner has to be tried in the cold.

**Witness point:** Test of the drains before anything covers them. **Limit:** Kind of test, height and time: ask the inspector first, this step waits for the answer. (Source: reports/gate-2/under-the-floor.md; code UNREAD. The NOAH guide names a 10 ft column of water, which may be a misprint for 10 inches)

## W3. Drinking water pipes and valves {pagestep}

**Time:** 60 person-hours (35 to 100), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** W1.

>! **Licensed person:** licensed plumber. See [who must do what](licensed.md).

>!! Plant food or sewage in the drinking water.

* [Drinking water pipes, valves, pump, tap switches]{Qty: Some}
* [Common hand tools]{Qty: 1, Cat: tool}
* [Line laser, long tape, and a string line]{Qty: 1, Cat: tool}

1. Colour and label the four kinds of water before the first pipe goes in.
2. Leave an open drop of 25 mm or more wherever drinking water meets anything else.
3. Slope every pipe to its frost drain. No dead end longer than 1 m.
4. Eleven frost valves, by the plumbing list: DV-110 and 111 in the box in the shower's front corner, 108 and 109 over the funnel under the sink. Both kitchen pipes run in the closed channel over the aisle (reports/gate-3/plumbing-three-points.md).
5. Fit the city inlet valve that shuts without current, and main valve, quick valve, relief valve at 4 bar and the expansion vessel.

**Witness point:** Open drops and labels, against the water diagram. **Limit:** 25 mm or more and twice the pipe bore. `python water/check_system.py` passes for the pipes as built. (Source: SAF-11, DEC-023)

## W4. Pressure test before covering {pagestep}

**Time:** 12 person-hours (6 to 25), a guess. **People:** 2. **Skill:** experienced hobby builder. **Then wait** 1 days.

**First finish:** W3, W2.

>! **Licensed person:** licensed plumber. See [who must do what](licensed.md).

>!! Testing water pipes with compressed air is forbidden: a break throws parts.

* [Water pressure pump with gauge]{Qty: 1, Cat: tool}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Fill with water, let the air out, and raise the pressure with the weaker parts left out.
2. Look at every joint with a dry paper towel.
3. Take photographs of all pipes with a ruler in the picture.

**Witness point:** Water pressure. **Limit:** 100 psi (6.9 bar) on the bare pipes, as the label scheme asks. No drop, no wet joint. (Source: NOAH inspection guide, stage 3; code UNREAD)

**Before it is covered:** **STOP 3**, state or label inspector. All pipes with slopes, vents and straps; water pressure on bare pipes; drains. NOAH fills drains 3 m high: ask. Hidden by I1.

## W5. Heater, pump, filters and light {pagestep}

**Time:** 35 person-hours (20 to 60), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** W4, I1, E8.

>! **Licensed person:** licensed plumber; licensed electrician. See [who must do what](licensed.md).

>!! Empty heater burns out. Burst heater. Ultraviolet light in the eyes.

* [Water heater, two probes, 4 bar valve, valve for temperature and pressure, cut-out, mixers]{Qty: Some}
* [Ultraviolet units with lid switch]{Qty: 2}
* [Common hand tools]{Qty: 1, Cat: tool}
* [Multimeter, insulation tester and earth resistance meter]{Qty: 1, Cat: tool}

1. Fit the heater with two water probes, each on its own relay, and the cut-out that is reset by hand.
2. Fit **both** safety valves: the one that opens at 4 bar, and a second one for temperature and pressure. Lead both to a drain that can be seen.
3. Fit the tap mixers and the shower valve.
4. Pump, filter and ultraviolet lamp stand in the rear corner on the sun side, x 4,390 to 4,653 mm, up to 1,000 high. Leaked refrigerant can gather there: **no switch, relay or brush that sparks.** Hang nothing on their side.
5. **A contact on the zone valve cuts the heater when the valve shuts:** try it.
6. Fit the lid switch of the ultraviolet lamp and try it with a paper card; looking with your eyes is forbidden.

**Hold point:** Heater locks, both valves and tap heat. **Limit:** No power with the tank empty or half full, 10 of 10 times. First valve opens at 4 bar, cut-out acts at 90 °C or less, second valve opens at 99 °C or less. 49 °C or less at every tap. Try the valves on a bench, outdoors, as the plumber decides. (Source: SAF-34, SAF-18, SAF-24)

## W6. Shower, basin, toilet and sink {pagestep}

**Time:** 36 person-hours (20 to 60), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** W5, I1.

>!! Leak behind the shower.

* [Shower, basin, toilet, sink]{Qty: Some}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Connect and leave every joint reachable.
2. Set the toilet straight over its tank and check the seal.
3. Leave the loop shower locked off.

**Record point:** Each fitting run for 10 minutes. **Limit:** No drop. Every drain empties. (Source: SYS-009)

## W7. Clean, flush and send samples {pagestep}

**Time:** 14 person-hours (8 to 25), a guess. **People:** 1. **Skill:** careful beginner. **Then wait** 21 days.

**First finish:** W6, E6, K4, C4, D3.

>! **Licensed person:** accredited water laboratory. See [who must do what](licensed.md).

>!! No chlorine near the dosing machine's acid: poisonous gas.

* [Common hand tools]{Qty: 1, Cat: tool}

1. Clean tank and pipes by the method the water specialist chose. It is still to be chosen.
2. Flush until a test strip shows no chlorine in tank, pipes and drains. **Take every chlorine product out of the house for good.** Only then may acid come in, step D4.
3. Let the house stand for 14 days with no tap opened, then take the samples in the laboratory's own bottles.
4. Nobody drinks from the taps until the results are back.

**Hold point:** Laboratory report. **Limit:** No coliform bacteria in 100 mL. Legionella under 1 colony per mL after 14 idle days. No chlorine left in the drains, no chlorine product aboard. (Source: SAF-11, SAF-12, SAF-15)


[Tanks made to size]: Parts.yaml#tanks
[Pans with drain and sensor]: Parts.yaml#pans
[Common hand tools]: Tools.yaml#hand
[Torque wrenches, 5 to 300 N·m, with a calibration paper]: Tools.yaml#torque
[Four bottle jacks, 5 t each, and a trolley jack]: Tools.yaml#jacks
[Drain pipes, vents, dry traps]: Parts.yaml#drainparts
[Low-pressure gauge and air pump for drains]: Tools.yaml#airgauge
[Drinking water pipes, valves, pump, tap switches]: Parts.yaml#freshparts
[Line laser, long tape, and a string line]: Tools.yaml#laser
[Water pressure pump with gauge]: Tools.yaml#pressure
[Water heater, two probes, 4 bar valve, valve for temperature and pressure, cut-out, mixers]: Parts.yaml#heaterparts
[Ultraviolet units with lid switch]: Parts.yaml#uv
[Multimeter, insulation tester and earth resistance meter]: Tools.yaml#meter
[Shower, basin, toilet, sink]: Parts.yaml#bathparts
