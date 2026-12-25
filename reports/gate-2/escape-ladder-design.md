# Escape ladders at the bed windows and the bath window

**Question (SAF-40, SYS-011):** how do two people get from a bed window, 2.39 m above the road, to the ground: half asleep, in the dark, wet, one hand free? And what must the wall hold?

**Answer, on paper only: a bought 8 ft fire-service ladder that leans out from two pivots 0.19 m under the sill, foot on a plate about 1 m from the wall, with a post beside the window to hold on to.** At the bath window the same in 6 ft.

- **SAF-40 and SYS-011 are missed on paper.** With a window each, both are down after about 54 s of 60. With one window jammed it is 69 to 71 s, and a person who needs help takes about 80. **Nobody has climbed it.**
- **The wall holds little:** 2.1 kN down on each of two plates, and 3.2 kN up at worst. Pivots do not twist it.
- **Weight:** 11.6 kg for each bed ladder and 10.2 for the bath, **33.3 kg in the truck;** 5.4 kg in the house, which is 6.6 less than its list has for ladders at these windows.

![Side view](../../sim/ladders/ladder.svg)

CALCULATED by `sim/ladders/ladders.py` unless marked. It builds on `reports/gate-4/escape-ladders.md` (branch `gate4/spare-wheel`), which chose the ladder and first had it lean. Window: `latches-and-hinges.md`.

## Three ways compared

| | **Leaning ladder on pivots** | Fold-out steps fixed on the wall | Rope or chain ladder |
| --- | --- | --- | --- |
| Reaches the ground at the beds | yes | **no: the wall ends 1.71 m above the road** | yes |
| Ready when the window opens | yes, set up on arrival | steps must be folded out, from above, in the dark | only if hung out on arrival; thrown out it costs about 25 s (fire study) |
| Under a person | stands still | stands still, upright, no rail | **swings in under you; needs both hands** |
| Holds | label 750 lb (340 kg) | 500 lb a step (227 kg); wall not shown | 750 lb a rung (340 kg) |
| Weight, one window | 11.6 kg truck, 1.8 house | about 5 kg, all in the house (ASSUMED) | 4.0 kg |
| Can be forgotten | **yes** | no | yes |
| Road width | nothing outside | 9 mm a side are free: needs pockets in the wall | nothing outside |

**The rope ladder is 7 kg lighter and loses for one reason: it swings.** In a test 40 young adults could pull down on a rung with [63% of their body weight on average](https://pmc.ncbi.nlm.nih.gov/articles/PMC8829586), in another study [74%](https://pmc.ncbi.nlm.nih.gov/articles/PMC6380680) (SOURCED). So a hand alone does not hold a person whose feet slip away.

**Fold-out steps would work at the bath window,** where the wall reaches down to 0.70 m. They need three pockets in the insulated wall and somebody must fold them out from above. Not chosen.

**Against stiff hooks:** hung upright on hooks that cannot turn, with no legs against the wall, the same ladder twists the wall with 1.6 kN m; on pivots 0.3. The loading plan's version with legs on the wall lies between.

## The hardest moment: from the sill to the third rung

The rails end below the sill, because the window swings over it. So on the first three or four rungs there is no ladder in front of a person's chest, and they are 2 m up. **This is where a fall is most likely.** Answer:

- **A post beside the window:** aluminium tube, 38 x 3 mm, on the ladder's rear rail, bent upright, up to 0.9 m above the sill. It stands 40 mm behind the window's rear edge, outside the path of the opening leaf (from the drawing's hinge side, not checked in CAD). One hand never has to let go of post or rail. 500 N at arm height: 1.9 times to yield.
- **Two grab bars inside,** upright, one each side of the window, 0.10 to 0.50 m above the sill. At the bath they may stand at most 40 mm into the opening.
- **The way down:** sit up, lift the flap, push the window, turn onto the belly, feet out. The top rung is about 0.19 m below the sill (rung spacing is on no page: **ask**). Then hand over hand down the post.
- **Bare wet feet:** grit tape on every rung, glowing strips on the top three and on the post. Behind the top rung there is about 0.10 m; the US standard for home escape ladders asks [91 mm at least](https://cdn.standards.iteh.ai/samples/116920/0f4f8d58505f4644aa25895ce7ab1cc0/ASTM-F2175-23.pdf), [work ladders](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.23) 180 (SOURCED).

## Parts

| Part | What | kg |
| --- | --- | --- |
| Ladder, beds | [Duo-Safety 750-A, 8 ft](https://cdn.shopify.com/s/files/1/0565/0720/3649/files/750A.pdf), 14 lb, rails 2.75 in high. [A dealer](https://fire-end.com/products/duo-safety-750-a-wall-ladders) gives 8 ft 2.25 in long, 19 in wide (SOURCED) | 6.4 |
| Ladder, bath | the same in 6 ft. **Not on the maker's sheet:** ask | 5.0 ASSUMED |
| Two arms | stainless 50 x 5 mm, on edge, with a pin each, 0.10 m below the top of the rails and 0.10 m off the wall | 0.8 |
| Holds against lifting | a spring latch **and** a pin through each hook | 0.4 |
| Foot | hinged plate 300 x 600 x 4 mm | 2.2 |
| Pegs | two, through the plate | 0.5 |
| Post | see above | 1.3 |
| In the wall | two flush plates with slots, inserts, stiffening 1.1; two grab bars 0.7 | 1.8 |

Weights of our own parts ASSUMED from sizes.

## Where it stands

| | Bed | Bath |
| --- | --- | --- |
| Sill above the road | 2.39 m, with the neck 86 mm higher | 1.78 |
| Angle on level ground | 66° | 65° |
| Foot from the wall | 1.06 m | 0.86 |
| **Ground may be lower / higher by** | **0.12 / 0.12 m** | **0.11 / 0.07** |

Outside that range the ladder is steeper than 75° or flatter than 60 (limits ASSUMED). Then dig, or put blocks under the plate. **If neither works, nobody sleeps there.** Levelling the house can use up most of it. In snow: clear the ground first.

- **Soft ground is the main danger.** The foot comes in by 0.13 m if it sinks 50 mm, by 0.28 at 100. At 200 the ladder hangs. The plate presses with up to 24 kPa; wet clay holds perhaps 50 to 100 (ASSUMED). Only on ground that a heel does not dent.
- **Ground that slopes along the wall:** 5% is 24 mm across the ladder. One rail then carries everything, and the rail's factor falls to 1.1. So pack the plate level across, within 5 mm.
- **Sliding in:** on level ground the foot would have to go down to come nearer. That starts where the ground falls towards the house by more than 24°, 14 when the ladder stands steepest.

## What it must hold

Load: 150 kg, doubled for a hard step or a caught slip (ASSUMED): 2.9 kN, 70% on the worse side, the person's middle 0.35 m outside the rung. That is also two people of 100 kg with half as much again. **Two people of 150 kg at once are not covered.**

| Case | Load | Holds |
| --- | --- | --- |
| One wall plate, person on the top rung | 2.1 kN down, 0.6 kN out or in | |
| Its upper pair of M8 bolts, 120 mm above the lower | 1.2 kN pull and 0.5 kN shear each | 1.8 times, if an insert holds 3.0 kN (**ASSUMED, untested**) |
| Hook tongue | 2.3 kN | 2.3 times to yield. **Pin, arm and slot not sized** |
| Rail, person on the worst rung, 60° | 135 MPa | 1.6 times to yield, rail wall of 3 mm ASSUMED |
| Foot plate | 100 MPa | about 2 times |
| **Person on the lowest rung** | **lifts a pivot with 0.5 kN,** 0.9 when steepest; bath 0.6 and 1.2 | the two holds against lifting |
| The same person pushes along the wall, foot loose | 2.0 kN more on one pivot | the same: **3.2 kN together** |
| Empty, 45 m/s along the wall, foot loose | 2.0 kN up, 0.9 out, 0.8 sideways | the same; people are gone by then |

- **The holds against lifting are needed in every descent,** not only in a storm. An open one lets the ladder tip out with a person on it. So two that do not share a part, each for 3.5 kN. Pegs do not hold in rock, frost or paving, so nothing counts on them.
- **The label and our angle:** flatter means more bending. For the same person climbing at the usual 75.5°, ours uses 59% of what the label allows. Against a bare bench test at that angle it would be 1.5 times too much. The sheet does not say which. **Ask the maker, and load one with 300 kg hung 0.35 m outside the rungs, at 60°,** before anyone uses it.

### What the wall must give (shell)

1. Under each window two flush plates, 0.45 m apart, centre 0.19 m under the sill (bath 0.16), four M8 each, 120 mm between the rows.
2. Each plate: 2.1 kN down with 0.6 out; **3.2 kN up;** 0.9 out and 0.8 along the wall in a storm. Solid inlay or a tie to the frame under the sill, not foam.
3. Two grab bars inside: 1.5 kN each in any direction (ASSUMED).
4. **Electrics:** the ladder joins hand, wall and ground, and the house frame may stand at up to 122 V after one fault (HZ-59). The plates must not touch the metal frame, or the bond must be shown first.

## Time

From the ladder page's ASSUMED times, with 3 s added for the flap and the bar at the rear half (bed fire study). SYS-011 allows 60 s from the alarm.

| | Second person on the ground |
| --- | --- |
| Each at their own window | about 54 s |
| One window jammed, one after the other | **69 to 71 s: missed** |
| One person who needs help | **79 to 81 s: missed** |

SAF-40 wants both adults to get out by *each* way, and once with one helping the other. So it is missed on paper, with every ladder here. Faster: two people on the ladder at once saves 6 to 9 s.

## Setting up and carrying

- **Before the first night:** lay the plate, lift the ladder into the slots, hear two latches, put in two pins, **pull up hard at both rails,** pack the plate level, peg it. Climb it once by day. About 5 minutes a window (ASSUMED).
- **Truck:** 23.1 kg for the two bed ladders, where the loading plan has 18.4. With the bath ladder **15 kg more.** The rack over the cab carries it; room for a third ladder is not checked. With a 4,200 lb door sticker only 41 kg are free.
- **House:** the interior list has 4 kg at each of these three windows, 12 in all. The ladders ride in the truck, plates and bars take 5.4.

**Is the bath ladder needed?** SAF-40 asks for two ways out of the *bed*, and the two bed windows are those. The bath window is an extra, for someone caught in the bath. Leaving it out saves 10.2 kg in the truck and 1.8 in the house, but then the emergency card may not name that window. **Kept until safety decides.**

## Checks

- Sums: `sim/ladders/results.csv`, `tests/test_ladders.py`.
- **Review:** a separate reviewer found 12 faults, all acted on. The worst: nothing to hold on the first rungs, which the first draft praised; the ladder is 58 mm longer than drawn; the rails' bending without the person's overhang; a foot plate narrower than the ladder; a latch too weak; missed times not named. They recomputed the lean, sinking, wall plate and wind and found them right. **The post, the new sizes and these corrections were not reviewed again.**

## Before anyone relies on it

1. One ladder and one mock-up of wall and window at full height, with a rescue line: from sill to third rung first, then the trials of SAF-40 in the dark, wet, one hand (PT-06).
2. Pull test of the inserts, load test of the ladder at 60°.
3. Maker: label at our angle, 6 ft length, rung spacing, holes in the rails for the arms.
