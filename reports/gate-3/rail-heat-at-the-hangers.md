# Fire heat through the axle hangers into the rail and the floor's glue

2026-12-29, floor battery. Design stage: CALCULATED on a coarse grid from partly ASSUMED inputs, for comparing cures; a burn test comes with PT-45. Continues [the fire floor at the knees](fire-floor-at-the-knees.md); belongs to [DEC-055](../../decisions/DEC-055.md). Heat only: gas, smoke and flame through gaps are outside this page. **The sleeping ban and the ban on starting a battery half stay as they are.**

**No minute on this page is time to stay in the house, stand near it or go back in. Everybody leaves at the first alarm, smell, hiss or smoke.**

## In short

1. **As drawn, the floor's underside over the hangers passes 75 °C after about 6 minutes at 800 °C and 5 at 1,000.** 30 are asked. The 9 minutes named before left out the worst way: the bare ends of the battery's steel cross tubes, bolted to the hangers just under the floor.
2. **Recommended: cure 3, covers on every way the heat takes,** about 24 kg. It brings 19 and 14 minutes. **At these temperatures the 30 minutes stay unmet with every cure here.**
3. **A cover on the hangers alone brings nothing** as long as the tube ends stay bare.
4. **Weak spot: gaps.** With 3 of 100 of the covers open, 19 and 14 minutes become 10 and 7.
5. **So covers alone are too weak a promise.** The floor also has to stay up when glue and foam over the hangers are lost. The shell has a run for that; it comes next.

## What the 30 minutes protect

The house, against a floor that loosens and burning gas that comes through where the foam has gone. People have to be out far sooner:

| From the start of the fire | Minutes | Kind |
| --- | --- | --- |
| Two sleepers out by one bed window | 1.2, harsh case 1.9 | CALCULATED, times ASSUMED ([fire study](fire-options.md)) |
| One of them helped, harsh case | 2.5 | the same ([barrier](fire-barrier.md)) |
| **Hot day, some gaps, as drawn: the floor's foam over a hanger starts to soften** | **4** | CALCULATED here, 800 and 1,000 °C |
| As drawn, mild day | 6 at 800 °C, 5 at 1,000 | CALCULATED here |
| Slowest way out times three, as SAF-10 asks | 7.5 | our rule |
| Cure 3, hot day, 3 of 100 open | 7 at 800 °C, 5 at 1,000 | CALCULATED here |
| The same with 5 minutes for a late alarm | 12.5 | ASSUMED |
| Cure 3, whole covers, mild day | 19 at 800 °C, 14 at 1,000 | CALCULATED here |

- **As drawn there is no margin for a late alarm,** and the threefold margin is missed in both fires. Cure 3 passes 12.5 only with whole covers.
- **"Starts to soften" comes before "loosens".** By the shell's hand sum (by message, still without a file) the strip of floor between the rails can carry itself over the stretch where foam and glue may be lost, as long as its own lower skin stays cool; about 1.9 kN then sit on each end. That is unproven, so **no escape time is built on it.**
- **What holds beside the glue:** back-up bolts through brackets on the rail's web, already in the design, at house x 1,123 to 1,931 and from 3,868 (`chassis/frame-v1.yaml`). Between them, over the hangers (2,394 to 3,744), there are none. Bolts whose foam gets hot count as lost, the first ones behind the hangers from x 3,896 on. Parked, the floor's weight rests on the rail by contact; the bolts matter in wind.

**What stands on ASSUMED fire temperatures: every minute in this page.** 800 and 1,000 °C are steady, from the first second, round the whole stretch behind the rail's boards. A real fire grows, and jets of single cells last tens of seconds; burning gas can also be hotter at one spot. The order of the cures is firmer than their minutes: it is the same at 600, 800 and 1,000.

## The limits

| What | Limit | Kind |
| --- | --- | --- |
| Floor's underside, skin and foam | 75 °C, 30 min (ICD-14, provisional) | XPS 75 °C SOURCED by the shell (Ravatherm XPS LB). The skin's epoxy may soften from 55 to 80 °C, from memory, still to be sourced |
| Elastic glue strip | 90 °C for long, 150 for an hour | SOURCED for [one glue of this kind](https://industry.sika.com/content/dam/dms/us01/o/sikaflex-252.pdf); ours is still to be chosen. So the foam gives way before the glue |
| Rail, 6061-T6 | 250 °C keeps 0.38 of the strength, 300 °C 0.20 | SOURCED for the sister alloy 6082-T6, [test and Eurocode 9](https://eprints.whiterose.ac.uk/114499/3/metals-07-00126.pdf) |

**The rail itself is in danger too.** Parked it carries at most 41 N/mm² on its wheels; the trailer says reckon with 50 (by message). That is about 0.21 of a yield of 240, so it would give way near 300 °C; at 250 it has about 1.8 times what it needs. Roof snow is outside that figure. The hottest spot of its web passes 250 °C after **15 minutes at 800 °C and 9 at 1,000 as drawn,** 51 and 34 with cure 3.

## The cures

Minutes, cut to whole ones, until the floor's skin over the rail passes 75 °C, then the rail's web 250. Fire below and at the rail's outer face, which has its 25 mm of board. Weights ESTIMATED.

| Cure | Skin, 800 / 1,000 °C | Rail's web, 800 / 1,000 | kg more | Weak spot |
| --- | --- | --- | --- | --- |
| 0. As drawn: jackets on the knees, caps | 6 / 5 | 15 / 9 | 0 | bare hangers, bare tube ends |
| 1. Wool 25 on the hangers below the rail | 6 / 5 | 19 / 10 | 4 | tube ends |
| 2. The same and the axle tube, 69 outside, 150 inside | 6 / 5 | 21 / 10 | 8 | tube ends |
| 2b. As 2, and the battery's tube ends with angles and shoe, 200 long | 14 / 11 | 42 / 28 | 13 | rail's 10 mm board, knee bars |
| **3. As 2b, rail's inner board 25 instead of 10, knee bars wrapped over 200** | **19 / 14** | **51 / 34** | **24** | **gaps, bolt heads, water in the wool, a loose jacket at a wheel** |
| 3b. As 3, swelling paint on the axle tube between | 19 / 14 | 56 / 37 | 28 | brings the floor nothing: out |
| 3c. As 3, wool 50 and board 40 | 23 / 18 | 60 / 40 | 37 | room: hardly fits beside knees and gas pipes |
| 4. Insulating layer, 3 mm, between hanger and rail, alone | 10 / 8 | 29 / 19 | 3 | the bolted joint lives by friction, a soft layer lets it slip: out, trailer agrees |
| 5. Swelling paint on hangers and axle tube, alone | 6 / 5 | 21 / 10 | 6 | must stay off welds and joints; reckoned kindly, as if swollen from the first second |
| 6. Carrying fire board 10 under the glue, alone | 13 / 10 | 15 / 9 | 4 | a brittle layer where the floor pulls, whole floor 5 to 10 higher: shell advises against it |
| 7. 3 and 6 together | 29 / 24 | 51 / 34 | 28 | as 6. The longest here, still short of 30 |
| 8. More back-up bolts beside the hangers | as 0 | as 0 | without a sum | their bushes sit in the same foam and soften with it: out |

- **Why no single cure does it:** the heat comes by five ways: hanger, axle tube, the battery's tube ends, the rail's thin board, the knee bars. The tube ends hide the gain of the others until they are covered.
- **How firm is cure 3?** Skin, 800 / 1,000 °C:

| Case | As drawn | Cure 3 |
| --- | --- | --- |
| 3 of 100 of every cover open | 6 / 4 | 10 / 7 |
| 10 of 100 open | 5 / 4 | 6 / 4 |
| Hot day, start at 50 °C instead of 35 | 5 / 4 | 13 / 10 |
| Hot day and 3 of 100 open | 4 / 4 | 7 / 5 |
| Rail's outer face stays cool | 6 / 5 | 21 / 16 |

- **Five bare bolt heads on one hanger** are about 0.7 of 100 (the reader's count), so each wants its insulated cap.
- **If the fire is longer than the rail's boards,** heat runs in along the bare rail: by the reader's own model the skin over the hangers then has 12 minutes at 800 °C with an earlier form of cure 3, and the skin over bare rail about 2. A burning battery alone is shorter than the boards; a fire under the whole house is outside every cure here.

## How cure 3 would be built

For CAD: `sim/floor-pack/dec-055.yaml`, `rail_heat_covers`, PROPOSED. The trailer agreed to the jackets on hanger and axle tube within these limits (by message):

- **Hanger jacket:** 25 mm wool, both faces, from z 230 up. The lowest edge, z 195 to 230, is the lowest part of the house and stays bare; this is in the sum.
- **Axle tube:** 69 outside the hanger, where the suspension arm begins, and 150 inboard. Between its top and the rail only 12.5 mm are free: one thin packing there, reckoned as 6 mm on each.
- **Battery's tube ends:** angles, shoe and 200 mm of tube, 25 mm wool; only 17 fit above the tube, under the fire floor. Three millimetres are free at the front knees, so wool from the knee's jacket has to close that place.
- **Inner board 25:** on web, hangers and under the rail's lower flange, up to the fire floor, along the 2.0 m of the outer boards; its x place follows them.
- **Stay bare:** swinging arm and its sweep, tire, brake hose and wires with 25 mm round them at full travel, the way down of the road guard.
- **Off by hand,** captive fasteners, for the yearly look at the welds and after any scrape. Drain at the lowest point, no wool on a weld's edge, a coating that takes standing salt water.
- **Before use: a shake test.** A jacket that works loose beside a wheel is a danger of its own.

## Rule proposed

**After any fire, or when a rail may have been hotter than 150 °C, nobody tows the house or sleeps in it until an engineer has looked at the rails.** This aluminium stays weaker after it has cooled. From the trailer; the requirements thread decides where it goes.

## Open

- **Does the floor stay up without glue and foam over the hangers?** Shell's run. If yes, the danger left is burning gas through softened foam; if no, the joint over the hangers needs another design.
- **About 24 kg, more than the 14 to 20 kg the likely house had left under 5,670.** The ground panels, about 135 kg, are to go; until that is in the shared numbers cure 3 stays a proposal.
- The trailer wants the knee's bolts bare; the knee jacket drawn before covers the upper one. Off by hand it may do: trailer to confirm.
- The fire study has to read this page and count the bay's open area again with the jackets in it.
- Left out: moving gas, melting or shrinking covers, wet wool. The swinging arm is reckoned as 0.5 m of bare tube, which is careful. Contacts between steel and aluminium and at the tube ends are ASSUMED. A grid twice as fine took 2 minutes off in the reader's model, so read every figure as "a few minutes more or less".

## Evidence

`sim/floor-pack/rail_heat.py` and `.txt`: one rail with hangers every 900 mm as two flat layers in 25 mm squares, half a pitch, axle tube on both sides, the battery's tube end as a rod, glue, skin and foam on top. It replaces the slice in `knee_notch.py`, whose 9 and 19 minutes left out both tubes. Test: `tests/test_floor_pack.py`.

**A separate reader** built an own model on 2026-12-29. It gave the same minutes for our first version, and the reader found twelve things, all worked in: the battery's tube ends left out, an escape sentence that was too kind, covers that clashed over the axle tube, the knee jackets and the rail's outer face left out. The first version had said 31 minutes for cure 3. The new sums and wording are read by the author only.
