# Escape ladders at the bed windows and the bath window

**Question (SAF-40, SYS-011):** how do two people get from a bed window, 2.23 m above the road, to the ground: half asleep, in the dark, wet, one hand free? And what must the wall hold?

**Answer, on paper only (DEC-050), second version of 2026-12-25 for the sills as drawn in plan 3** (2,227 and 1,697 mm above the road). The first version's bed ladder does not fit there: it would lean at 58°, and its plates would sit on the deck's glued angle.

- **Beds: the same bought ladder, cut to 2.31 m, on pivots 0.10 m under the sill, with feet that pull out by 15 cm for lower ground.** One fixed length cannot do ground 15 cm higher and lower. The foot stands on a plate 0.7 to 1.2 m from the wall; a post beside the window to hold on to.
- **Bath: a short ladder, 1.4 m, that hangs upright on the wall.** The wall is long enough there, so it needs no foot and no firm ground. **One ladder cannot do both places:** the bed's is too long for the bath, the bath's has no foot. They are marked and their hooks do not fit each other's plates.
- **SAF-40 and SYS-011 are not met.** With a window each, both are down after about 53 s of 60. With one window jammed it takes 70, or 63 if both may be on the ladder at once. With a person who needs help it takes 83 to 98. **Nobody has climbed it.**
- **Cheapest step against that: open both bed windows every evening.** A jam is then found while everybody is awake.
- **Weight:** 12.2 kg for each bed ladder and 7.0 for the bath, **31.4 kg in the truck;** 6.9 kg in the house, 5.1 less than its list has for ladders at these windows.
- **The cut and the holes need the maker's word.** Without it there is no label at all.
- **It may not be for sale to us.** The one dealer whose page we read [sells it to fire departments only](https://fire-end.com/products/duo-safety-750-a-wall-ladders). Fallback below.

![Side view](../../sim/ladders/ladder.svg)

CALCULATED by `sim/ladders/ladders.py` unless marked. It builds on `reports/gate-4/escape-ladders.md` (branch `gate4/spare-wheel`), which chose the ladder and first had it lean. Window: `latches-and-hinges.md`.

## Three ways compared

| | **Leaning ladder on pivots** | Fold-out steps fixed on the wall | Rope or chain ladder |
| --- | --- | --- | --- |
| Reaches the ground at the beds | yes | **no: the wall ends 1.71 m above the road** | yes |
| Ready when the window opens | yes, set up on arrival | steps must be folded out, from above, in the dark | only if hung out on arrival; thrown out it costs about 25 s (fire study) |
| Under a person | stands still | stands still, upright, no rail | **swings in under you; needs both hands** |
| Holds | label 750 lb (340 kg) | 500 lb a step (227 kg); wall not shown | 750 lb a rung (340 kg) |
| Weight, one window | 12.2 kg truck, 2.3 house | about 5 kg, all in the house (ASSUMED) | 4.0 kg |
| Can be forgotten | **yes** | no | yes |
| Road width | nothing outside | 9 mm a side are free: needs pockets in the wall | nothing outside |

**The rope ladder is 8 kg lighter and loses for one reason: it swings.** In a test 40 young adults could pull down on a rung with [63% of their body weight on average](https://pmc.ncbi.nlm.nih.gov/articles/PMC8829586), in another study [74%](https://pmc.ncbi.nlm.nih.gov/articles/PMC6380680) (SOURCED). So a hand alone does not hold a person whose feet slip away.

**Fold-out steps plus one ground step, checked too.** (Summed for the older, higher sill; not better now.) At the beds the lowest wall step can sit at 1.75 m. One ground step half way, 0.87 m high, leaves two steps of 0.88 m each, more than twice a stair, in the dark, with the hands at the sill. Three ground steps would do, but that is a free-standing stair of about 6 kg (ASSUMED) that must stand level and in the right place, plus wall steps, pockets and holds: about as heavy as the ladder, and in two pieces that can part. **At the bath the idea is right,** and the short hanging ladder is its simplest form: rungs on the wall, lowest rung 0.22 m above the ground, no pockets.

**Against stiff hooks:** hung upright on hooks that cannot turn, with no legs against the wall, the same ladder twists the wall with 1.6 kN m; on pivots 0.3. The loading plan's version with legs on the wall lies between.

## The hardest moment: from the sill to the third rung

The rails end below the sill, because the window swings over it. So on the first three or four rungs there is no ladder in front of a person's chest, and they are 2 m up. **This is where a fall is most likely.** Answer:

- **A post beside the window, held by the wall and not by the ladder:** aluminium tube, 38 x 3 mm, from just below the sill to 0.9 m above it, 0.10 m off the wall, in two flush sockets 0.8 m apart. It is put in on arrival. It stands 40 mm behind the window's rear edge, outside the path of the opening leaf (from the drawing's hinge side, not checked in CAD). A pull of 1.1 kN, as from a slipping person of 150 kg, is held 2.6 times to yield; the sockets are not sized. (An earlier post on the ladder's rail would have tipped the ladder at a pull of 62 N.)
- **Two grab bars inside,** upright, one each side of the window, 0.10 to 0.50 m above the sill. At the bath the bar on the latch side stands outside the opening, or it keeps the hand from the small pulls; the other one may stand at most 40 mm into it.
- **The way down:** sit up, lift the flap, push the window, turn onto the belly, one hand on the post, feet out. The top rung is about 0.10 m below the sill (rung spacing is on no page: **ask**). Then down the post, and from its lower end to the ladder's rails, which begin right there.
- **Bare wet feet:** grit tape on every rung, glowing strips on the top three and on the post. Behind the top rung there is about 0.10 m; the US standard for home escape ladders asks [91 mm at least](https://cdn.standards.iteh.ai/samples/116920/0f4f8d58505f4644aa25895ce7ab1cc0/ASTM-F2175-23.pdf), [work ladders](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.23) 180 (SOURCED).

## Parts

| Part | What | kg |
| --- | --- | --- |
| Ladder, beds | [Duo-Safety 750-A, 8 ft](https://cdn.shopify.com/s/files/1/0565/0720/3649/files/750A.pdf), 14 lb, **cut to 2.31 m,** rails 2.75 in high. [A dealer](https://fire-end.com/products/duo-safety-750-a-wall-ladders) gives 8 ft 2.25 in long, 19 in wide, 20 to 22 weeks, and **sells to fire departments only** (SOURCED) | 5.9 |
| Two arms, beds | stainless 50 x 5 mm, on edge, with a pin each, 0.05 m below the top of the rails and 0.10 m off the wall | 0.8 |
| Holds against lifting | a spring latch **and** a pin through each hook | 0.4 |
| Foot | hinged plate 300 x 600 x 4 mm | 2.2 |
| **Pull-out feet, new** | alloy tube 60 x 25 x 3 mm, 0.35 m long, at least 0.20 m of it always in the rail; pin of 8 mm on a cord, two holes, **an end stop so that a tube without its pin cannot slide in further than "in", or fall out.** With feet out and a pin missing the ladder still drops by 15 cm: so a second pin above it. 27 MPa in the tube, 126 at the pin, of 215; if one foot takes it all 180, only 1.2 times. **One foot out and one in tilts the ladder by 19°: never** | 1.1 |
| Pegs | two, through the plate | 0.5 |
| Post, beds | see above | 1.3 |
| **Bath, all in one** | the same rails cut to 1.4 m with five rungs (**ask the maker**), 0.18 m off the wall, two hooks, two legs that rest on the wall **0.75 m lower (0.85 would miss the wall's lower edge now),** two holds against lifting, post | 7.0 |
| In the wall | two flush plates with slots, inserts, stiffening 1.1; two grab bars 0.7; two sockets for the post 0.5 | 2.3 |

Weights of our own parts ASSUMED from sizes.

**If it cannot be bought:** [Werner 7108-1](https://acmetools.com/werner-8-ft-fiberglass-type-iaa-straight-ladder-7108-1/051751012606.html), fibreglass, 8 ft, 375 lb, 9.1 kg, $177 (SOURCED on the ladder page). It holds SAF-40's 1.5 kN and does not conduct, which also answers HZ-59 at the ladder. **It must not be cut,** so it stands only where the ground is between 0.06 m higher and 0.18 lower than level (its length, 2.44 m, ASSUMED). It weighs about 3 kg more each, its label carries one person at a time, and so the jammed case stays at 70 s.

## Where it stands: what an owner checks

**Beds. Hold a tape at the outside of the sill and measure straight down to the level where the foot will stand,** about 0.9 m out from the wall. Bridge that metre with a straight board and a level. After the house has been levelled, at both windows, every time the house moves.

| Tape says | Do |
| --- | --- |
| less than **2.06 m** | too flat. Dig, or do not sleep there |
| **2.06 to 2.24 m** (level ground is 2.23) | both feet **in** |
| **2.24 to 2.44 m,** on a lawn that is wet or may get wet **2.39** | both feet **out,** both pins through |
| more | too steep. Do not sleep there; no loose blocks under it |

On a wet lawn feet in end at 2.24, so the table holds there too.

**Then check what stands there, because a wrong setting can look right.** The middle of the foot plate must be **0.70 to 1.20 m from the wall.** Nearer or farther: wrong setting, do not use. Feet in at 2.35 m would stand at 85°, almost upright; feet out at 2.10 m would lie at 56°. **Both feet show the same color,** green for in, yellow for out. **The feet are set once, by daylight on arrival, as part of this check, and pinned. Nobody touches them at night or on the way out.** Set and checked, a tag with the tape's figure and the date hangs at the inside of each bed window; no tag, nobody sleeps there. When the house moves, the tag comes off with the ladder.

| Ground | Feet | Angle | Foot from the wall | Last step down |
| --- | --- | --- | --- | --- |
| 15 cm higher | in | 61° | 1.20 m | 0.24 m |
| Level | in | 70° | 0.86 m | 0.26 m |
| 15 cm lower | out | 71° | 0.89 m | 0.41 m |
| 15 cm lower, foot sunk 5 cm in wet lawn | out | 75° | 0.73 m | 0.42 m |

- **One length for everything? No.** Between 60 and 75.5° (limits ASSUMED) one length covers only 23 cm; asked are 30, and 5 more for wet ground.
- **More limits:** heel test, the ground must not dent. Across the ladder the plate level within 5 mm, by a small level. Pull up hard at both rails: nothing may lift.
- **Wet:** the foot need not grip, because the pivots hold the ladder; it can only sink. Wet rungs are the climber's danger: grit tape, unproven.

**Light and heavy.** A person of 45 kg loads plate and rail with 0.6 kN and 40 MPa, one of 150 kg with 2.1 kN and 135: the strength is set by the heavy one. **For a light, small person reach decides:** the last step of 0.41 m is about knee height, backward in the dark, and setting up needs a pull hard enough to prove the latches. Only a trial shows both.

**Bath.** Hang the ladder in and measure under it:

| Ground | Rail ends above it | Lowest rung above it |
| --- | --- | --- |
| 15 cm higher | 0.04 m | 0.07 m |
| Level | 0.19 | 0.22 |
| 15 cm lower | 0.34 | 0.37 |

**In words: a finger must fit under both rails, and the lowest rung may be no higher than your knee, 0.37 m.** Higher: a firm block to step on. Wet ground does not matter here, wet rungs do.

**If the ground does not allow it: hang the bed ladder upright as well?** Then no ground is needed. But the wall under the bed sill is only 0.52 m high, so each hook would pull with 2.9 kN and each leg push with as much, more than twice today's load, 40 mm from the edge of the hole. Only if shell can tie it to the deck floor. In reserve.

- **Soft ground is the main danger.** The foot comes in by 0.15 m if it sinks 50 mm, by 0.38 at 100. **From about 12 to 13 cm the ladder hangs** and holds by its hooks alone. The plate presses with up to 24 kPa; wet clay holds perhaps 50 to 100 (ASSUMED). Only on ground that a heel does not dent.
- **Ground that slopes along the wall:** 5% is 24 mm across the ladder. One rail then carries everything, and the rail's factor falls to 1.1. So pack the plate level across, within 5 mm.
- **Sliding in:** on level ground the foot would have to go down to come nearer. That starts where the ground falls towards the house by more than 20°, 14 when the ladder stands steepest.

## What it must hold

Load: 150 kg, doubled for a hard step or a caught slip (ASSUMED): 2.9 kN, 70% on the worse side, the person's middle 0.35 m outside the rung. That is also two people of 100 kg with half as much again. **Two people of 150 kg at once are not covered.**

| Case | Load | Holds |
| --- | --- | --- |
| One wall plate, person on the top rung | 2.1 kN down, 0.6 kN out or in | |
| Its upper pair of M8 bolts, 120 mm above the lower | 1.2 kN pull and 0.5 kN shear each | 1.8 times, if an insert holds 3.0 kN (**ASSUMED, untested**) |
| Hook tongue | 2.3 kN | 2.3 times to yield. **Pin, arm and slot not sized** |
| Rail, person on the worst rung, 60° | 135 MPa | 1.6 times to yield, rail wall of 3 mm ASSUMED |
| Foot plate | 102 MPa | about 2 times |
| **Person on the lowest rung** | **lifts a pivot with 0.6 kN,** 1.0 when steepest | the two holds against lifting |
| The same person pushes along the wall, foot loose | 2.0 kN more on one pivot | the same: **2.9 kN together** |
| **Bath,** one plate | 2.1 kN down, 1.5 out; each leg pushes 1.5 kN in | 2.0 times, rows of bolts 250 mm apart |
| Empty, 45 m/s along the wall, foot loose | 1.9 kN up, 0.7 out, 0.8 sideways | the same; people are gone by then |

- **The holds against lifting are needed in every descent,** not only in a storm. An open one lets the ladder tip out with a person on it. So two that do not share a part, each for 3.5 kN. Pegs do not hold in rock, frost or paving, so nothing counts on them.
- **The label and our angle:** flatter means more bending. For the same person climbing at the usual 75.5°, ours uses 59% of what the label allows. Against a bare bench test at that angle it would be 1.5 times too much. The sheet does not say which. **Ask the maker, and load one with 300 kg hung 0.35 m outside the rungs, at 60°,** before anyone uses it.

### What the wall must give (shell)

1. **For both windows the hole's edge is the open question:** the inserts' figures below do not count that they sit 35 to 40 mm from it. Under each window two flush plates, 0.45 m apart, **centre 0.10 m under the sill at the beds: 1,290 in room measure, rows at 1,230 and 1,350** (bath 0.16), four M8 each, 120 mm between the rows (bath 250, **six M8, three of them in the upper row, 1.2 kN of pull each, 35 mm from the hole's edge**). The bed plate's lower edge clears the deck's angle by **6 mm only**, and its upper row sits 40 mm from the edge of the hole. **The 1.8 for the inserts does not count that edge: shell must say whether 1.2 kN of pull holds there,** or tie the plates to the deck floor.
2. Each plate: 2.1 kN down with 0.6 out (bath 1.5); **3.2 kN up** (2.9 worked out); 0.7 out and 0.8 along the wall in a storm. Solid inlay or a tie to the frame under the sill, not foam.
3. Two grab bars inside and two sockets for the post outside, behind the window's rear edge at sill height and 0.8 m higher: 1.5 kN each in any direction (ASSUMED). At the bath two pads, 0.75 m lower, for 1.5 kN of push each.
4. **Electrics:** the ladder joins hand, wall and ground, and the house frame may stand at up to 122 V after one fault (HZ-59). The plates must not touch the metal frame, or the bond must be shown first.

## Winning seconds

SYS-011 allows 60 s from the alarm, 20 of them for waking. Times CALCULATED from the fire study's inputs, most ASSUMED: crawl 2 s, flap and reach 3, window 10 as the rule allows, through it 10, ladder at 0.3 m/s. **Jammed:** each goes to their own window; one gives up after 5 s, crosses over in 4 and waits there. If both first try the jammed one together, it takes longer than any row here.

| Second person, s | Head out of the window | **On the ground** | On the ground, if the window takes 5 s |
| --- | --- | --- | --- |
| Each at their own window | 45 | **53** | 48 |
| One jammed, one after the other | 63 | **70** | 65 |
| One jammed, both on the ladder | 55 | **63** | 58 |
| One needs help, helper after them | 90 | **98** | 93 |
| One needs help, both on the ladder | 75 | **83** | 78 |

In smoke the second column counts; for SYS-011 the third. **The last column counts only after a trial in the dark with the flap.** The first row has 7 s to spare: a climb through the window of more than 17 s misses. With the times of bus trials in the dark (window 3 to 14 s, climb 7.6 to 13), 95% of random mixes are in time; if the climb may take 5 to 30 s, only 35%. Shares of guesses, not chances. **So the trial decides, not this table.**

| Idea | What it gives | Verdict |
| --- | --- | --- |
| **Each person at their own window, a ladder at both** | 18 s against one window | **already the design; the biggest step** |
| **Try both windows each evening,** a push and shut again | finds a jam while awake. Not one that comes later from ice or a twisted frame | **do it, on three conditions:** soft seals and a pull handle (shutting takes 360 N now), and a light at the bed that shows "fully shut" |
| **Second person starts when the first stands on the ladder** | 8 s | **do it, once a test has shown it.** The sums hold two people of 100 kg, one of them stepping hard. Two of 150 are not covered |
| Hang from the sill and let go | nothing here: the ladder is in the way | **only where no ladder hangs.** See below |
| Landing mat | 0 s | **no.** 5 to 8 kg (ASSUMED), wet and in the wind, and the ladder's foot needs firm ground in the same place |
| Window faster than 10 s | up to 5 s | measure in the mock-up |

### Is the ladder needed at all?

**The drop is small.** Somebody who hangs from the bed sill at full length has the ground this far under the feet ([standing grip reach](https://multisite.eos.ncsu.edu/www-ergocenter-ncsu-edu/wp-content/uploads/sites/18/2016/06/Anthropometric-Detailed-Data-Tables.pdf), SOURCED):

| | Small woman | Middle woman | Middle man | Tall man |
| --- | --- | --- | --- | --- |
| Bed window, 2.23 m | 0.42 m | 0.28 | 0.12 | 0.0 |
| Bath window, 1.70 m | stands | stands | stands | stands |

**Yes, it is needed.** Getting into that hang is the hard part: from lying on the sill the arms must let the whole body down about 1.5 m, wet, on a sill 137 mm deep, not a bar. Whoever slips there falls from 2 m or more. Half asleep, hurt, older or heavier people may not manage it. SAF-40 asks for a ladder above 1.0 m. Fire services name [lowering oneself from the sill](https://www.firescotland.gov.uk/at-home/in-an-emergency) only when there is no other choice (SOURCED). So **a missing ladder is not a dead end** for an able adult. With a ladder below, even a broken one, nobody may let go: they would fall onto it.

### What stays unmet

- **One jammed window:** 63 s at best by the rule's own window time, 3 too many.
- **A person who needs help: 83 s at best.** Even a window that opened in no time would leave 73. No ladder solves that. **Proposal, for the owner to decide:** such a person does not sleep in the raised bed. **There is no other bed, so they could not sleep in the house at all.** The bed fire study sees it the same way.
- **The bath:** no time worked out. Its sill is now 860 mm above the floor; the code draft behind our rule asks 914 at most: met.

## Setting up and carrying

- **Before the first night, beds:** measure (above), set the feet, lay the plate, lift the ladder into the slots, hear two latches, put in two pins, **pull up hard at both rails,** pack the plate level, peg it. Climb it once by day. About 5 minutes a window (ASSUMED). The bath ladder: hooks, latches, pins, pull.
- **Truck:** 24.4 kg for the two bed ladders, where the loading plan has 18.4. With the bath ladder **13 kg more.** That one is only 1.4 m long and may ride indoors or in the bed, not checked. With a 4,200 lb door sticker only 41 kg are free.
- **House:** the interior list has 4 kg at each of these three windows, 12 in all. The ladders ride in the truck; plates, bars and sockets take 6.9.

**The bath window counts as a way out** (coordinator, DEC-050): for somebody in the bath while the entrance or the battery burns. It is not one of the bed's two ways. The bed fire study looks again once the new plan is drawn.

**One person alone (wish, not tried).** To lift are only about 7 kg: ladder and arms. Foot on its plate, walk it up rung by rung until it leans on the wall, then the pins drop into the plates from above at about 2.2 m. That asks for funnel mouths about 60 mm wide, and holds against lifting that snap shut by themselves and show a color from the ground. Until a trial shows it: two people.

## Checks

- **This second version had its own reader, 7 findings,** worked in. The worst: a wrong setting can look right, so the foot's distance is checked too; one foot out and one in; the bath plate's upper bolts lacked a load (1.3 times instead of 1.5), now six bolts; the ladder hangs after 12 cm of sinking, not 20. They recomputed angles, tape limits, plates and times and found them right. **These corrections were not read again.**
- **Leaf of the bed window:** the rails' upper corner ends about 39 mm under the sill, their depth counted. The open leaf's lower edge stays 33 mm above the hole's edge, sag counted (window study, by drawing sizes, `gate2/wind-on-glass` 19cbf4b), so about 70 mm are free. **New there:** four flat bars on the leaf's room side; the way out is 758 mm wide instead of 774. They swing with the leaf and are nothing to hold on to: the post is, and it must be the brightest thing there.

- Sums: `sim/ladders/results.csv`, `tests/test_ladders.py`.
- **Review:** a separate reviewer found 12 faults, all acted on. The worst: nothing to hold on the first rungs, which the first draft praised; the ladder is 58 mm longer than drawn; the rails' bending without the person's overhang; a foot plate narrower than the ladder; a latch too weak; missed times not named. They recomputed the lean, sinking, wall plate and wind of the first version and found them right. **A second reviewer** looked at the bath ladder, the times and the window latches: 10 findings, all acted on. The worst: a post on the ladder that would have tipped it; a ladder that private people may not get; people letting go above a ladder; a helped person counted without the helper; the last step at the bath too high. They recomputed the main sums, still of the first version, and found them right. **The post on the wall and these last corrections were not reviewed again.**

## Before anyone relies on it

0. A seller who may sell it to us, or the fallback. Contacting anyone and buying need the owner's yes.
1. One ladder and one mock-up of wall and window at full height, with a rescue line: from sill to third rung first, then the trials of SAF-40 in the dark, wet, one hand (PT-06).
2. Pull test of the inserts, load test of the ladder at 60°.
3. Maker: label at our angle, a piece of 1.4 m, **the cut to 2.31 m, tubes in the rails**, rung spacing, holes in the rails for the arms.
