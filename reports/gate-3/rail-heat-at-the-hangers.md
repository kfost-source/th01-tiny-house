# Fire under the floor: rail, hangers, wheel boxes

2026-12-29, floor battery. Design stage: CALCULATED on coarse models from partly ASSUMED inputs, for comparing cures; a burn test comes with PT-45 and PT-49. Continues [the fire floor at the knees](fire-floor-at-the-knees.md); belongs to [DEC-055](../../decisions/DEC-055.md). Heat only: battery gas is outside this page. **The sleeping ban and the ban on starting a battery half stay as they are.**

**No minute on this page is time to stay in the house, stand near it or go back in. Everybody leaves at the first alarm, smell, hiss or smoke.**

## In short

1. **As the house is drawn, the floor over the rails has about 2 minutes in a full fire, and the bare rail loses most of its strength in 0.5 to 1.5. It may melt within 2 to 4.** The slowest way out takes 2.5. SAF-10 (7.5 minutes) and the 30 minutes stay unmet.
2. **Why: the fire boards on the rails are in the design and missing in the drawing.** DEC-055 books 19 kg for them, ICD-14 names them, the build plan fits them. `dec-055.yaml` left them out, and draft 13 draws none. Our earlier 7, 12 and 19 minutes assumed a board that closes the rail's channel.
3. **Proposed: draw both boards.** Inside, 10 mm, first against a battery fire. Outside, 25 mm, closing the rail's channel from flange to flange and at both ends, against a tire or grass fire. About 27 kg, 19 of them booked. **The trailer has it fitting on paper, with four changes. They hold only with wool pads on the hanger plates and on one floor bracket: the floor then has about 6 minutes at 800 °C and 4.5 to 5 at 1,000.** Without the pads 3.5 to 4.5 and 2.5 to 3.5; soaked boards and pads cost about 1 minute, a hot day 1.5. A board on the web alone gives 3 and 2.
4. **The 11 kg of covers rest.** They need the rail's boards first, and the floor's rear end stays open because the dirty tank stands there.
5. **Wheel boxes, tire or brake fire:** flame could enter the room 0.6 to 4 minutes after a full fire starts, 4 to 7 if it grows over 5. People awake need about 1 minute from the first hot air at a sensor by a door, 2 to 3 by a bed window. **In the harsh case that is no margin.**
6. **What helps there, lightest first:** a wheel check after every drive before anybody goes in, 0 kg. After that the first thing that buys real time is a steel liner with 13 mm of wool, about 8 kg a side, door side first. Bare steel with an air gap, 5 kg, buys about 1 minute.

## Is the board part of the design?

| Where | What it says |
| --- | --- |
| [Road study](floor-pack-road.md), third state | 25 mm on the outer face of each rail along 2.0 m at the wheels, 10 on the inner, in thin steel |
| [ICD-14](../../interfaces/ICD-14-floor-battery.md) | the same |
| DEC-055 weight list; `manufacturing/parts.yaml`, "Fire boards for the frame rails" | 19 kg: 12.8 outside, 6 inside |
| Build guide, road page | fitted after the hangers' bolts are photographed |
| `sim/floor-pack/dec-055.yaml`, the file CAD reads; draft 13 | **nothing until today: our gap** |

**The sources disagree on its shape.** The build plan says "with a skirt", the road study's newest state "no skirt". Its 12.8 kg are 305 mm high, the rail's full height; such a board stands outside the flanges, 25 mm nearer to the tire. None says whether it closes the channel, and that decides everything. Steady fire from the first second, minutes at 800 / 1,000 °C:

| Rail | Floor over the hangers passes 75 °C | Rail's web passes 250 °C | 580 °C, near melting |
| --- | --- | --- | --- |
| **Fire below and beside, as at a tire or in grass** | | | |
| **As drawn, no board** | **2 / 2** | **1.5 / 1** | **3.5 / 2** |
| The same behind x 3,803, where the web is only 7.4 thick | 2 / 1.5 | 0.5 / 0.5 | 1.5 / 1 |
| 25 on the web outside, 10 inside, flanges bare | 3 / 2 | 2 / 1 | |
| **Both boards, channel closed** | **7 / 5.5** | **13 / 7.5** | over 30 |
| The same behind x 3,803 | 6.5 / 5 | 7.5 / 4.5 | over 30 / 16.5 |
| **Fire between the rails only, as from the battery** | | | |
| As drawn | 4.5 / 3.5 | 2.5 / 1.5 | 8.5 / 3.5 |
| **Inner board 10 alone, 6 kg, booked** | **7.5 / 5.5** | 16.5 / 9.5 | over 30 |
| Inner board and the battery's tube ends covered | 13 / 10.5 | 21.5 / 11.5 | over 30 |

At 250 °C the alloy keeps 0.38 of its strength, at 300 °C 0.20 (SOURCED for the sister alloy 6082-T6, [test and Eurocode 9](https://eprints.whiterose.ac.uk/114499/3/metals-07-00126.pdf)). Parked on its four legs the rail carries little there and passes at 300 °C, calm and at 15 m/s (shell). Bare it goes far beyond 300 within minutes. Then only the shell's last reserve is left, walls that bridge the gap with no rail at all: "nothing to build on".

## The board as a proposal

For CAD: `sim/floor-pack/dec-055.yaml`, `rail_fire_boards`. House axes, sun side; the door side mirrored at y 1,073.

| | Size |
| --- | --- |
| Outer board | 25 mm microporous board in stainless, 0.5 outside, 0.1 inside. x 2,158 to 4,158, y 250 to 276, z 409.5 to 684.5: it stands **inside** the channel, its face level with the flanges' edges, sealed round with a strip that swells. In 2 or 3 pieces with stepped joints, so that it comes out past the tires |
| **End caps** | the same board across the channel at x 2,158 and 4,158. **With open ends flame runs in behind it and the outside is as good as bare: 2.5 / 2 minutes** |
| Lip | the same board, 25 high and 25 thick, close under the house floor before the upper flange's edge: y 224 to 250, z 675 to 700 |
| Inner board | 10 mm in foil on the web's inner face and under the lower flange. Top at z 648 beside the fire floor (x 2,584 to 3,732); ahead of it and behind it up to the house floor. It stops at hanger plates, knees' feet, rail angles and floor bracket c |
| Hanger pads | 13 mm wool in foil on the inner face of the four hanger plates, z 400 to 648, over the bolt heads too, off by hand, one small drain, lower edge clear of the axle tube's weld. **Front hangers, x 2,394 to 2,584: up to the house floor,** because the fire floor begins only at 2,584 |
| Bracket pads | the same wool over floor bracket c, legs and bolt heads, x 3,868 to 4,158, z 548 to 699: its bare aluminium leads heat straight to the floor |
| Tube wraps | 6 mm of soft wool under the lower flange over the axle tubes, x 2,529 to 2,704 and 3,429 to 3,604, where only 12.5 mm are free |
| Weight | outside with end caps 19, inside 5, pads and wraps 3: **about 27 for both rails,** ESTIMATED; 19 are booked, so about 8 more |

**The trailer's four changes** (by hand from the drawn places, without a separate reader; tire, arm and hoses ASSUMED until an axle maker's drawing is there):

1. **Water can leave:** the joint to the lower flange stays open for 30 mm every 500, and 5 mm under both end caps. The strip that swells sits only on the upper side of each gap. The web is coated first; the boards are looked at for water every year. No hole in the flange.
2. **At the axle tubes** the soft wrap takes the board's place, and within 180 mm of a tube's middle it comes off by hand for the welds.
3. **At hanger plates and knees' feet the board stops,** nothing lies under a foot or between plate and web. The pad sits on the plate's open face. Behind the knees' ears about 18 mm are free by the drawn places, so 13 pass on paper; the trailer has to confirm.
4. **Held by clips over the lower flange's edge,** with a heat-proof insulating layer, because the rail is aluminium; over the upper flange only 0.5 mm are free, so the top hangs on brackets under bolts already there. Shake test. Behind the outer board are about 52 mm at the axles, about 28 behind a nut (trailer to confirm), so long bolt ends are cut. Hoses and wires stay out of the channel.

**What they cost.** Minutes until the floor passes 75 °C, then the rail's web 250, 800 / 1,000 °C, fire below and beside. This table reads between the half minutes; the other tables round up to the next half, so their 7 / 5.5 is the 6.8 / 5.3 here.

| Boards | Floor | Rail's web |
| --- | --- | --- |
| Everywhere, as reckoned before | 6.8 / 5.3 | 12.5 / 7.1 |
| The four changes alone: hanger plates and tube stretches bare | **4.4 / 3.6** | **3.1 / 1.5** |
| Pads on the hangers, tube stretches bare | 6.4 / 5.1 | 5.6 / 2.4 |
| Front hanger, pad only up to z 648 | **4 / 3** | 8.9 / 4.7 |
| Floor bracket c bare | **3.4 / 2.6** | 3.8 / 1.6 |
| **Proposed, rear hanger** | **6.6 / 5.2** | **10.8 / 6.1** |
| **Proposed, front hanger, pad up to the floor** | **6.4 / 5.1** | **10.8 / 6.1** |
| **Proposed, at floor bracket c, web 7.4 thick** | **5.9 / 4.7** | **6.5 / 3.9** |
| Front hanger, strips fail, five times the gas through the drains | 6.1 / 4.8 | 10 / 5.8 |
| Front hanger, strips fail, boards, pads and wraps spoiled by water | 5.6 / 4.5 | 7.5 / 4.4 |
| And 3 of 100 of the covers open as well | 5.1 / 4.1 | 6.8 / 4 |
| Front hanger on a hot day, 50 °C at the start | 5.1 / 4.1 | 9.9 / 5.6 |
| Proposed, fire between the rails only | 6.6 / 5.2 | 13.4 / 7.7 |

- **So the result holds with pads and wraps, less about half a minute to one, and falls without them.** It stays under the 7.5 minutes of SAF-10 in every line. Spoiled boards at bracket c have no line of their own and would be the shortest.
- **Drain gaps:** four slots 30 x 3 and two of 5 x 70 a rail, hot gas at 1 m/s through them (ASSUMED); the strips shut after 2 minutes (ASSUMED). A jet or strong wind is outside the sum.
- **Wet boards, pads and wraps:** three times worse for good (ASSUMED, no source). Water that boils away would help a little and is left out. A board that has crumbled counts as missing.
- **Bracket c:** its short leg under the floor and the clips are outside the sum; both make it a little worse.
- **Legs and steps:** the front steps' sleeves (house x 1,213 and 1,773) and the legs (house x -87 and 4,293) stand outside the board's length.
- **The channel's lower edge stays bare** and is in the sum. The lip reaches 26 further out than the flange, at z 675 to 700; about 45 stay to the tire.

## The 11 kg of covers

Tube ends 3 kg, floor ahead of the fire floor 5, floor behind it 3 (`fire_covers_smallest`). 800 / 1,000 °C, minutes; "gaps" means 3 of 100 of every cover open.

| Place and limit | Without cover | Cover whole | With gaps |
| --- | --- | --- | --- |
| Over the hangers, underside 75 °C, **both rail boards on** | 7 / 5.5 | 12 / 9.5 | 9 / 7 |
| Over the hangers, underside 75 °C, **as drawn** | 2 / 2 | 2 / 2 | 2 / 2 |
| Floor ahead, x 2,150 to 2,584, underside 75 °C: its lower skin goes | 0 | 4.7 / 3.7 | 1 / 0.5 |
| The same, inner skin 75 °C: all its foam is gone | 2.1 / 1.6 | 14.4 / 11 | 9.1 / 6.7 |
| **Floor behind, x 3,732 to 3,990,** the same two limits | **0 and 2.1 / 1.6** | **stays open: the rear dirty tank stands there** | |

**They make sense only after two things: the rail's boards, and a closed rear end.** The tank stays as drawn, so they rest. If fire stands at the wheels too, the wheel boxes are through before any of these places. The middle strip's foam over the fire floor stays cool for over 30 minutes while the board is whole.

**The shell's answer** (`reports/gate-3/floor-after-fire.md`, branch gate3/shell-open-points c455389e, SIMULATED) that an empty house on four legs may stay up without foam over the rails needs the middle strip's both ends whole. With the rear end bare that is open again.

## A tire or brake fire at a wheel box

**Which material goes first,** seen from the tire: 1.2 mm of glass-epoxy, then 40 mm of foam, then 0.8 mm of glass-epoxy, then the back of the furniture. The outer skin is at flame heat within seconds and burns; the foam shrinks or chars away; the inner skin is the last thing between fire and room.

- **75 °C on the inner skin means:** the foam is gone and flame may follow within seconds. It is no warning to wait for.
- **300 °C on the inner skin means:** it may light, and smoke comes off it shortly before. That is the first moment flame can stand in the room. 300 °C is ASSUMED, as in the road study.

| Minutes | 800 °C at once | 1,000 °C at once | Grows evenly to 800 °C over 5 minutes |
| --- | --- | --- | --- |
| Foam gone | 0.6 | 0.5 | 2.8 |
| **Flame may enter, box as drawn** | **0.8 to 4.3** | **0.6 to 3** | **3.7 to 7.4** |
| With a steel liner, 0.4 mm and 15 mm of air | 1.8 to 5.7 | 1.1 to 3.8 | 5.3 to 9.1 |
| With a steel liner and 13 mm of wool | 11 to 27 | 6.3 to 12 | 14 to over 30 |

First figure: melted foam leaves an open hollow (XPS, as in the shell's file). Second: it chars and still insulates a little (PVC, as DEC-027 has it), ten times worse than foam. **Smoke may come sooner than flame,** along joints and past furniture; that has no sum.

**The other way in:** over the sun-side wheels the garden window. Its strong panes can be gone 1.2 to 2.1 minutes after full flames, and it counts as open after 1 ([window page](window-over-wheels.md)). The door side has no window over the wheels (floor plan 5), so there box and wall come first. In the bus fires the flames came in by the windows, long before the floor ([NIST](https://www.nist.gov/publications/motorcoach-flammability-project-final-report-tire-fires-passenger-compartment)); after that nobody could have survived 7 minutes near the fire, 11 anywhere.

**Where it stands to the ways out** (house x; the wheel boxes run from 2,293 to 4,093, both sides, 252 into the room):

| Way out | Place | Door-side wheels burn | Sun-side wheels burn |
| --- | --- | --- | --- |
| Front door, door side | x 1,040 to 1,946, 0.35 m ahead of the box | **lost** | the way out |
| Rear glass door | rear wall, x about 4,820, 0.7 m behind the boxes | for people already behind the wheels | the same |
| Bed windows | 3 m and more ahead of the wheels, both sides | sun-side window, for everybody ahead of the wheels | door-side window, if the front door is blocked |
| Bath window, sun side | x 500 to 1,160 | does not count: its ladder has no proven hold | does not count |

- **Nobody goes past a burning side while any other way is left,** and nobody goes back for a thing.
- **From the rear door: straight back from the house, then in a wide arc upwind, 40 m.** Never round the corners: the battery's gas pipes stand at the sun-side rear corner, the fire at the wheels.
- **Indoors nobody can tell which side burns.** SAF-49's lit window, the one away from the fire, has to work by day too and be seen from the rooms.
- **The bed windows need their ladders hanging whenever anybody is inside,** by day as well. Today that is asked only for sleeping.

**Time people need, awake, by day:**

| | Minutes | Kind |
| --- | --- | --- |
| Siren after hot air at a wheel sensor | 0.5 at most | SAF-49, ASSUMED, no sensor chosen |
| Two people by a door: react 5 s, 4 m, open, step down | 0.5, with help 1.5 | [barrier page](fire-barrier.md), ASSUMED times |
| Two people by one bed window | 1.2 to 1.9, with help 1.7 to 2.5 | the same, counted for sleepers |
| **By a door, siren included** | **1, with help 2** | |
| **By a bed window, siren included: a door-side fire with people ahead of the wheels** | **1.7 to 2.4, with help 2.2 to 3** | |

- **Harsh case, full fire at once: flame after 0.6 to 0.8 against 1 to 3. No margin.** Growing fire: 3.7 against 1 to 3, little more than enough for one who is helped through a window.
- **Without a siren there is no time to speak of.** SAF-49 asks it at the pillow only. **By day it has to be heard in the whole house and outside too:** proposed.

## What buys minutes at the wheel boxes

First flame, minutes, harsh end: 800 °C at once / 1,000 °C at once / growing.

| Way | First flame | kg | Against it |
| --- | --- | --- | --- |
| As drawn | 0.8 / 0.6 / 3.7 | 0 | |
| **1. Wheel check after every drive, before anybody goes in** | takes away the start of the fire that comes from our own wheels | 0 | nothing against dry grass, a neighbour's fire or arson |
| 2. Steel liner, 0.4 stainless, 15 mm of air | 1.8 / 1.1 / 5.3 | 5 a side | buys about 1 minute, still no margin |
| 3. Fire paint that swells, 3 mm | roughly 1.5 to 2.5 more in a [laboratory test](https://pmc.ncbi.nlm.nih.gov/articles/PMC5455531) at 50 kW/m², a milder fire: back of a glass-epoxy sheet at 180 °C after 166 to 222 s instead of 76 | about 5 a side | one of three coats lost its effect after a day in water; spray and stones untried |
| **4. Steel liner with 13 mm of wool** | **11 / 6.3 / 14** | **8 a side** | about 16 mm stay beside the tire and 100 above it (trailer, ASSUMED sizes): one piece without loose edges, wool in closed foil with a drain, at least 15 measured on the real wheel, no tire chains |

**Recommended: 1 as a rule now. 4 on the door side when the weight allows it, 8 kg; the trailer has said yes with the limits above.** On the sun side the window breaks first, so a liner makes sense there only with the window's curtain.

**Rule proposed, "wheels first":** after every drive, before anybody goes in, one person walks round the wheels and reads the hub, tire and wheel-air sensors from outside. Go in only when all of this is true, twice, 15 minutes apart:

- every hub at most 30 °C above the outdoor air and at most 20 above the coolest,
- the second reading no higher than the first,
- a hand held near each hub, clear of it, finds none hotter than the others; no smoke, no smell, no flat or rubbed tire.

**Anything else, or a silent sensor: nobody inside,** the work outside goes on away from that wheel, and the double check starts again until it passes. **Smoke or smell of burning rubber: 40 m away, call 911.** For sleeping the hour of SAF-49 stays on top.

Why these figures: rubber gives off gas that burns from about 260 to 290 °C, burns with a flame near it from 340 to 370, and lights by itself from about 455 to 480 (SOURCED, [a tire maker's engineer in a trade paper](https://www.truckinginfo.com/340034/how-to-prevent-wheel-end-fires)). The cause is a dragging brake or a failing bearing, and a driver may notice neither. By hand, a hub and drum of 25 kg cool with a time constant of about 40 minutes (ASSUMED): from 300 °C to about 160 in half an hour and 90 in one hour; from 500 it takes nearly two hours. Heat moves outward after the stop, so a rising reading counts as hot. Limits above the outdoor air catch four equally hot wheels in frost. 30, 20 and 15 are ASSUMED; if normal braking trips them often, a logger has to give better ones, because a rule that cries wolf is soon ignored. **The price is 15 minutes on arrival,** which the work outside can fill.

## The limits used

| What | Limit | Kind |
| --- | --- | --- |
| Floor's underside, skin and foam | 75 °C, 30 min (ICD-14, provisional) | XPS 75 °C SOURCED by the shell (Ravatherm XPS LB). The skin's epoxy may soften from 55 to 80 °C, from memory |
| Elastic glue strip | 90 °C for long, 150 for an hour | SOURCED for [one glue of this kind](https://industry.sika.com/content/dam/dms/us01/o/sikaflex-252.pdf); ours is still to be chosen |
| Rail, 6061-T6 | 250 °C; near melting 580 (from memory) | see above; at most 41 N/mm² on its wheels, the trailer says reckon with 50 (by message) |

**What stands on ASSUMED fire temperatures: every minute in this page.** 800 and 1,000 °C are steady, from the first second, on every place at once, unless a growing fire is named. The order of the ways is firmer than their minutes; read each figure as "a few minutes more or less", the short ones as "at once".

## Cures at the hangers, once the rail's board is closed

A record of the comparison. Minutes at 800 / 1,000 °C until the floor's skin over the rail passes 75 °C. Weights ESTIMATED, beyond the board.

| Cure | Skin | kg more | Verdict |
| --- | --- | --- | --- |
| 0. Jackets on the knees, caps | 7 / 5.5 | 0 | as designed |
| E. The battery's tube ends, 100 long | 12 / 9.5 | 3 | best for its weight; rests |
| E2. The same, wool on hangers and knee bars | 14 / 11 | 10 | little more |
| 1. Wool 25 on the hangers below the rail | 7 / 5.5 | 4 | nothing while the tube ends are bare |
| 2. The same and the axle tube | 7 / 5.5 | 8 | the same |
| 2b. As 2, and the tube ends, 200 long | 13.5 / 11 | 13 | |
| 3. As 2b, inner board 25, knee bars wrapped over 200 | 16.5 / 12.5 | 24 | too heavy; 10 / 7.5 with gaps |
| 3c. As 3, wool 50 and board 40 | 19 / 14.5 | 37 | no room |
| 4. Insulating layer between hanger and rail | 11 / 9 | 3 | the bolted joint lives by friction: out, trailer agrees |
| 5. Swelling paint on hangers and axle tube | 7 / 5.5 | 6 | out |
| 6. Fire board under the glue | 13.5 / 11 | 4 | brittle where the floor pulls: shell advises against it |
| 7. 3 and 6 together | 25.5 / 21 | 28 | the longest, short of 30 |

Limits from the trailer (by message) for covers on the tube ends, if they come back: shared bolts free by hand with 30 mm round them, the hanger's weld edges and the gap to the axle tube free (axles 20 forward, 15 back), nothing between tube, angle, hanger and web, a drain at the lowest point, foil all round, a coated web. The knee's upper bolt may sit under its jacket with captive fasteners, tightened again after about 100 km; the lower bolt stays bare. Every cover near a wheel needs a shake test.

## Rules proposed

- **Wheels first,** above.
- **Whenever anybody is inside: both bed-window ladders hang, and the wheel siren is heard in the whole house and outside.**
- **After any fire, or when a rail may have been hotter than 150 °C, nobody tows the house or sleeps in it until an engineer has looked at the rails.** This aluminium stays weaker after it has cooled (trailer).
- **A battery half is live only with all four legs down and loaded** (shell). On its wheels the house stands on the hangers, in the middle of the fire.

## Open

- **Trailer:** pads beside the knee bars; tire, arm and hoses on an axle maker's drawing. **CAD:** draw the rail's boards. **Shell:** which foam the wheel boxes have; fixing of the liner; the floor with a bare rear end. **Weight:** about 8 kg for the boards beyond the 19 booked, 8 for one liner. **Build plan:** "with a skirt" is outdated. **Fire study:** has to read this page. **Requirements:** the four rules.
- **The rear dirty tank stays as drawn;** whether it can hang lower rests as an open question.
- Left out: moving gas, melting or shrinking covers, wet wool, a bursting tire, wind. If the fire is longer than the rail's boards, heat runs in along the bare rail (12 minutes at 800 °C in the first reader's model of a better covered rail).

## Next tasks for whoever picks this up

The project is being archived (2026-12-29). Floor battery, in this order. **Until 1 is done nobody sleeps aboard with this battery, and starting a battery half stays forbidden.**

1. **A fire engineer judges the battery's gas and this page.** Before buying: the maker's written yes and test report for this use. Contacting anyone needs Kurt's yes.
2. **Draw the rail's fire boards** (`rail_fire_boards` in `sim/floor-pack/dec-055.yaml`): boards, end caps, lip, pads on hangers and bracket c, tube wraps. Run the clash check again.
3. **Trailer confirms** the 13 mm pad beside the knees, the space behind the outer board, clips on the lower flange, and tire, arm and hoses on an axle maker's drawing.
4. **Book the weight:** 8 kg more for the boards, 5 kg for jackets and caps at the knees if still missing; 8 kg for the door-side wheel box liner if it is chosen.
5. **Decide the four rules** above and put them into the requirements and the owner guides.
6. **Find a way past SAF-10:** 7.5 minutes are asked, about 6 are reckoned. First candidates: covers on the battery's tube ends (`fire_covers_smallest`, 11 kg) and a rear dirty tank that leaves room for a cover.
7. **Wheel boxes and floor ends, after the shell's last answer** (`reports/gate-3/floor-after-fire.md`, gate3/shell-open-points a2a51d81, SIMULATED, foam limit 0.20 N/mm²):
   - Ends of the middle strip, lower skin whole in the gap: 110 mm of foam left holds with the house empty (0.13) and is over with people in it (0.27). 70 mm is over both ways (0.26 and 0.57). With that skin gone too, 110 gives 0.21 empty, a hair over. **Plan for at least 110 mm left and nobody inside.**
   - Fire sheets hang from the frame's rails or cross tubes. **Hanging them from the floor is forbidden:** its lower skin goes first.
   - The boxes' foam is the 40 mm PVC of DEC-027, so the second, longer figure in the wheel box table is the likelier one; the first stays as the careful one. The floor stands without the boxes' outer skin and foam. Heat into the room through the inner skin stays open.
   - Still to be summed: a thinner cover inside the box's wall, and the liner's fixing.
8. **Burn tests PT-45 and PT-49,** with soaked boards, drain gaps and swelling strips; a shake test for clips and pads.
9. **Before welding the front cross tube:** measure the battery's plug and socket on a real unit; the 135 mm are scaled from a picture. A welder confirms the seams in the 700 steel.

Read by the author only: the mends after the fourth reader. Everything here is on branch gate2/battery-notch until it is collected into main.

## Evidence

`sim/floor-pack/rail_heat.py` and `.txt`: one rail with hangers every 900 mm as two flat layers in 25 mm squares, axle tube, the battery's tube end as a rod, glue, skin and foam on top. `floor_spots.py` and `.txt`: wheel box, floor ahead and middle as one line of layers; hub cooling as one lump. Tests: `tests/test_floor_pack.py`.

**Separate readers, 2026-12-29:** the first found twelve things (the battery's tube ends left out), the second ten (twice the steel in a sum, bare floor and breaking window left out; the question whether the rail's board closes the channel), the third ten on this text (the thin liner's minutes twice too long by a wrong gap, the channel's open ends, the thin web behind the wheels, ways out that led round the wrong corner, a hub rule that let a warming wheel pass). All worked in. **A fourth read the board as the trailer lets it fit** and found six: the front hangers bare above the pad, bracket c, dry pads in the wet case, clips on aluminium, end caps left out of the weight, two clearances. Worked in; the last corrections are read by the author only.
