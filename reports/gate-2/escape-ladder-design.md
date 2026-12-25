# Escape ladders at the bed windows and the bath window

**Question (SAF-40, SYS-011):** how do two people get from a bed window, 2.23 m above the road, to the ground: half asleep, in the dark, wet, one hand free? And what must the wall hold?

**Answer, on paper only (DEC-050), fourth version of 2026-12-25 for the sills as drawn in plan 3** (2,227 and 1,697 mm above the road). The first version's bed ladder does not fit there: it would lean at 58°, and its plates would sit on the deck's glued angle.

- **Beds: a ladder made to measure, 2.31 m, with rails of glass-fibre tube,** on pivots 0.10 m under the sill, with feet that pull out by 15 cm for lower ground. One fixed length cannot do ground 15 cm higher and lower. The foot stands on a plate 0.7 to 1.2 m from the wall; a post beside the window to hold on to.
- **Bath: a short ladder, 1.4 m, that hangs upright on the wall.** The wall is long enough there, so it needs no foot and no firm ground. **One ladder cannot do both places:** the bed's is too long for the bath, the bath's has no foot. They are marked and their hooks do not fit each other's plates.
- **SAF-40 and SYS-011 are unmet.** With a window each, both are down after about 53 s of 60. With one window jammed it takes 70, or 63 if both may be on the ladder at once. With a person who needs help it takes 83 to 98. **It is still to be climbed.**
- **Cheapest step against that: open both bed windows every evening.** A jam is then found while everybody is awake.
- **Weight:** 21.7 kg for each bed ladder with its lawn board and 10.2 for the bath, **53.6 kg in the truck,** 22 more than the metal ones; 20.5 kg in the house with strips and plates in the walls, 8.5 more than its list has for ladders at these windows. Partly ASSUMED: wall plates and arms are still to be drawn.
- **They must insulate, because the house frame may be live** ([below](#no-metal-from-the-house-to-the-ground)). 24,000 ohm are asked. **In rain the sums allow it, in dirty salty water they do not: about 12,000 at the beds for a hand 1.5 m up, 1,900 at the bath.** At all three windows a grown person on the ground can also reach metal in the wall. **So with a live frame no window is shown as a way out.** The first protection is therefore that nothing makes the frame live: [what would have to fail](#what-would-have-to-fail). **In a fire people go out all the same.**
- **The holds in the wall are not all shown, even on paper.** They need spread bolts, glued plates and a solid strip in the hole's edge. By shell's sums the beds' upper bolts hold and the bath has little to spare. **The beds' lower bolts just reach what is asked if the foot slides, with nothing to spare,** and it is still to be checked that sum. Never pulled.
- **There is no load label.** Cutting, drilling or adding feet to a bought ladder also ends its label unless the maker agrees in writing (rules study's reading, `reports/gate-3/changes-against-rules.md` on branch `compliance/floor-battery-rules`). **Condition before buying: one maker delivers it finished, with holes and feet, and states its load in writing.** Else only our own load test speaks for it.
- **A maker is to be found.** Makers of glass-fibre fixed ladders sell such tubes and made-to-measure widths ([one](https://www.strongwell.com/wp-content/uploads/2013/04/SAFRAIL-Ladder-and-Cage-Systems-Brochure.pdf), [another](https://www.creativecompositesgroup.com/products/standard-structural-products/ladder)); nobody was asked. Fallback below. The metal ladder of the earlier versions is out.

![Side view](../../sim/ladders/ladder.svg)

CALCULATED by `sim/ladders/ladders.py` unless marked. It builds on `reports/gate-4/escape-ladders.md` (branch `gate4/spare-wheel`), which chose the ladder and first had it lean. Window: `latches-and-hinges.md`.

## Three ways compared

| | **Leaning ladder on pivots** | Fold-out steps fixed on the wall | Rope or chain ladder |
| --- | --- | --- | --- |
| Reaches the ground at the beds | yes | **no: the wall ends 1.71 m above the road** | yes |
| Ready when the window opens | yes, set up on arrival | steps must be folded out, from above, in the dark | only if hung out on arrival; thrown out it costs about 25 s (fire study) |
| Under a person | stands still | stands still, upright, no rail | **swings in under you; needs both hands** |
| Holds | no label: load test needed | 500 lb a step (227 kg); wall still to be shown | 750 lb a rung (340 kg) |
| Weight, one window | 21.7 kg truck, 2.3 house | about 5 kg, all in the house (ASSUMED) | 4.0 kg |
| Can be forgotten | **yes** | no | yes |
| Road width | nothing outside | 9 mm a side are free: needs pockets in the wall | nothing outside |

**The rope ladder is about 18 kg lighter and loses for one reason: it swings.** In a test 40 young adults could pull down on a rung with [63% of their body weight on average](https://pmc.ncbi.nlm.nih.gov/articles/PMC8829586), in another study [74%](https://pmc.ncbi.nlm.nih.gov/articles/PMC6380680) (SOURCED). So a hand alone does not hold a person whose feet slip away.

**Fold-out steps plus one ground step, checked too.** (Summed for the older, higher sill; not better now.) At the beds the lowest wall step can sit at 1.75 m. One ground step half way, 0.87 m high, leaves two steps of 0.88 m each, more than twice a stair, in the dark, with the hands at the sill. Three ground steps would do, but that is a free-standing stair of about 6 kg (ASSUMED) that must stand level and in the right place, plus wall steps, pockets and holds: lighter than the insulating ladder by now, but in two pieces that can part. **At the bath the idea is right,** and the short hanging ladder is its simplest form: rungs on the wall, lowest rung 0.22 m above the ground, no pockets.

**Against stiff hooks:** hung upright on hooks that cannot turn, with no legs against the wall, the same ladder twists the wall with 1.6 kN m; on pivots 0.3. The loading plan's version with legs on the wall lies between.

## The hardest moment: from the sill to the third rung

The rails end below the sill, because the window swings over it. So on the first three or four rungs there is no ladder in front of a person's chest, and they are 2 m up. **This is where a fall is most likely.** Answer:

- **A post beside the window, held by the wall and not by the ladder:** glass-fibre tube, 38 x 6.4 mm, from just below the sill to 0.9 m above it, 0.10 m off the wall, in two flush sockets 0.8 m apart. It is put in on arrival. It stands 40 mm behind the window's rear edge, outside the path of the opening leaf (from the drawing's hinge side, not checked in CAD). A pull of 1.1 kN, as from a slipping person of 150 kg, is held 4.1 times to breaking; the sockets are still to be sized. (An earlier post on the ladder's rail would have tipped the ladder at a pull of 62 N.)
- **Beds: two grab bars inside,** upright, one each side of the window, 0.10 to 0.50 m above the sill. Room measure of the floor plan, bars 100 mm outside the hole so that their plates of 120 mm keep 40 mm from it: door side x -1,900 and -750, sun side x -2,150 and -1,000, all at z 1,490 and 1,890. Not checked against blind, flap and mattress.
- **Bath: one bar** (changed: the front one stood in the shower, the rear one in the bath wall). Upright **on the bath wall's room side,** 30 mm thick, nearest edge at 1,110 in the plan's length measure, so 40 mm are free behind it and 20 mm to the clear opening, which ends at 1,090. Its middle 165 mm in from the outer wall, clear of the small pulls; 960 to 1,460 mm above the floor. The low cabinet is the step and must carry a person. CALCULATED from plan 3; **A second, short level bar under the sill,** 0.68 m above the floor (lowered from 0.80, its plate met that of the ladder's upper bar), from 880 to 1,080. 180 mm under the sill it can still be gripped over the edge (ASSUMED). Why it is there: the upright bar and the post are on the same side, so the other hand needs something better than a flat sill while they change over. To be tried wet and in the dark.
- **The way down:** sit up, lift the flap, push the window, turn onto the belly, one hand on the post, feet out. The top rung is about 0.16 m below the sill, the others 0.32 m apart. Then down the post, and from its lower end to the ladder's rails, which begin right there.
- **Bare wet feet:** grit tape on every rung, glowing strips on the top three and on the post. Behind the top rung there is about 0.10 m, its own thickness taken off; the US standard for home escape ladders asks [91 mm at least](https://cdn.standards.iteh.ai/samples/116920/0f4f8d58505f4644aa25895ce7ab1cc0/ASTM-F2175-23.pdf), [work ladders](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.23) 180 (SOURCED).

## Parts

| Part | What | kg |
| --- | --- | --- |
| Ladder, beds | made to measure, 2.31 m: rails of glass-fibre tube 60 x 60 x 4.8 mm (a [standard ladder rail](https://www.strongwell.com/wp-content/uploads/2013/04/SAFRAIL-Ladder-and-Cage-Systems-Brochure.pdf), SOURCED), seven aluminium rungs 32 x 4 mm, 0.32 m apart, the first 0.06 m below the pivots so that rung and pin share no hole, each one alone in the rails; rails 0.45 m apart, middle to middle | 11.9 |
| Two arms, beds | stainless 50 x 5 mm, on edge, with a pin each, 0.05 m below the top of the rails and 0.10 m off the wall, **in glass-fibre sleeves, no bare metal.** STILL TO BE SIZED: a sideways push of 0.9 kN on one arm bends 5 mm steel at about 420 MPa (reviewer), so nearer 10 mm | 1.8 |
| Holds against lifting | a spring latch **and** a pin through each hook | 0.4 |
| Foot | hinged plate 300 x 600 x 4 mm | 2.2 |
| **Pull-out feet** | glass-fibre tube 44 x 44 x 6.4 mm, 0.25 m long, at least 0.10 m of it always in the rail (longer would hit the lowest rung when pushed in); steel pin of 10 mm on a cord, two holes, **an end stop so that a tube without its pin cannot slide in further than "in", or fall out.** With feet out and a pin missing the ladder still drops by 15 cm: so a second pin above it. 17 MPa in the tube, 32 at the pin, 6.4 times to breaking. **That leaves out the rail's mouth,** where 3 to 4 kN press sideways on a thin wall that is three times weaker crosswise: 50 to 125 MPa by the reviewer's estimate, 69 at breaking. **So a bonded glass-fibre collar round each rail end, not sized, to be tested** **One foot out and one in tilts the ladder by 19°: never** | 1.3 |
| Pegs | two, through the plate | 0.5 |
| Board under the foot plate | 0.6 x 0.6 m, halves the pressure on a lawn to about 12 kPa | 2.5 |
| Post, beds | glass-fibre tube 38 x 6.4 mm, see above | 1.1 |
| **Bath, all in one** | the same tubes, 1.4 m, five rungs, 0.18 m off the wall, two hooks, **arms and two legs of glass fibre with a rubber skirt each,** legs rest on the wall 0.75 m lower (0.85 would miss the wall's lower edge), two holds against lifting, post | 10.2 |
| In the wall | two flush plates with slots, inserts, stiffening 1.1; two grab bars 0.7; two sockets for the post 0.5 | 2.3 |

Weights of our own parts ASSUMED from sizes.

**If nobody makes it:** [Werner 7108-1](https://acmetools.com/werner-8-ft-fiberglass-type-iaa-straight-ladder-7108-1/051751012606.html), glass-fibre rails, 375 lb, 9.1 kg, $177 (SOURCED). It has a label and separate rungs. **It must not be cut or drilled,** so it stands only where the ground is between 0.06 m higher and 0.18 lower than level (its length, 2.44 m, ASSUMED). At 60° a person of 150 kg uses 117% of its label, at 70° 98: **for people up to about 125 kg.** One person at a time, so the jammed case stays at 70 s. And how it hangs on the pivots without holes is still to be solved.

## Where it stands: what an owner checks

**Beds. Hold a tape at the outside of the sill and measure straight down to the level where the foot will stand,** about 0.9 m out from the wall. Bridge that metre with a straight board and a level. After the house has been levelled, at both windows, every time the house moves.

| Tape says | Do |
| --- | --- |
| less than **2.08 m** | too flat. Dig, or do not sleep there |
| **2.08 to 2.24 m** (level ground is 2.23) | both feet **in** |
| **2.24 to 2.39 m** | both feet **out,** both pins through |
| more | too steep. Do not sleep there; no loose blocks under it |

These limits leave 5 cm for a foot that sinks. **On any lawn the foot plate lies on a board, 0.6 x 0.6 m.**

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

**Light and heavy.** A person of 45 kg loads plate and rail with 0.6 kN and 18 MPa, one of 150 kg with 2.1 kN and 60: the strength is set by the heavy one. **For a light, small person reach decides:** the last step of 0.41 m is about knee height, backward in the dark, and setting up needs a pull hard enough to prove the latches. Only a trial shows both.

**Bath.** Hang the ladder in and measure under it:

| Ground | Rail ends above it | Lowest rung above it |
| --- | --- | --- |
| 15 cm higher | 0.04 m | 0.07 m |
| Level | 0.19 | 0.22 |
| 15 cm lower | 0.34 | 0.37 |

**In words: a finger must fit under both rails, and the lowest rung may be no higher than your knee, 0.37 m.** Higher: a firm block to step on. Wet ground does not matter here, wet rungs do.

**If the ground does not allow it: hang the bed ladder upright as well?** Then no ground is needed. But the wall under the bed sill is only 0.52 m high, so each hook would pull with 2.9 kN and each leg push with as much, more than twice today's load, 40 mm from the edge of the hole. Only if shell can tie it to the deck floor. In reserve.

- **Ladders hang at BOTH bed windows whenever somebody sleeps in the house** (coordinator, provisional). Looked at every evening; one missing means nobody sleeps there. If a wheel burns beside the parked house, both people need the window away from it, and nobody knows beforehand which that is.
- **The ladder on the fire's side is the last resort.** Beside two burning tyres its wall warms by about 20 to 37 K before the last person is down (bed fire study, review still due). On a hot evening that passes the 66 °C at which the resin weakens. The first person goes at once, nobody waits. A flame on it: count it as lost, polyester burns.
- **Soft ground is the main danger.** The foot comes in by 0.15 m if it sinks 50 mm, by 0.38 at 100. **From about 12 to 13 cm the ladder hangs, and that is a failure, not a reserve:** it swings against the wall's lower edge, and the harder bolt gets 2.1 to 2.4 kN where 2.2 is allowed (reviewer; shell). At the very end of the range it takes less sinking. So the load must stay on the foot: the board, and a test on arrival. **Two people stand on the lowest rung and bounce; if the foot goes down by more than 5 mm, dig or do not sleep there.** The plate presses with up to 24 kPa; wet clay holds perhaps 50 to 100 (ASSUMED). Only on ground that a heel does not dent.
- **Ground that slopes along the wall:** 5% is 24 mm across the ladder. One rail then carries everything, and the rail's factor falls to 2.4 to breaking. So pack the plate level across, within 5 mm.
- **Sliding in:** on level ground the foot would have to go down to come nearer. That starts where the ground falls towards the house by more than 20°, 14 when the ladder stands steepest.

## What it must hold

Load: 150 kg, doubled for a hard step or a caught slip (ASSUMED): 2.9 kN, 70% on the worse side, the person's middle 0.35 m outside the rung. That is also two people of 100 kg with half as much again. **Two people of 150 kg at once are not covered.**

| Case | Load | Holds |
| --- | --- | --- |
| One wall plate, person on the top rung | 2.1 kN down, 0.6 kN out or in | |
| Its upper pair of M8 bolts, 120 mm above the lower | 1.4 kN pull on the harder one and 0.5 kN shear | 1.6 times, if an insert holds 3.0 kN (**ASSUMED**) far from any edge. **At the edge: 1.57 inside shell's allowed pull, bolts 250 mm apart** |
| **Bed wall plate** between those bolts | flat steel of 5 mm: 420 MPa | **fails.** 8 mm: 164, 1.25 times to yield; or folded edges. NOT SIZED |
| Bath, upper bar 50 x 16 mm glass fibre | 67 MPa | 3.1 times to breaking |
| Hook tongue | 2.3 kN | 2.3 times to yield. **Pin, arm and slot not sized** |
| Rail, person on the worst rung, 60° | 60 MPa | 3.5 times **to breaking,** 2.5 asked (ASSUMED). All on one rail: 2.4 |
| Rung, one foot in the middle | 116 MPa | 1.9 times to yield |
| Sag under 150 kg standing still | 31 mm | springy; the metal one was stiffer |
| Foot plate | 103 MPa | about 2 times. Metal, but only on the ground |
| **Person on the lowest rung** | **lifts a pivot with 0.7 kN,** 1.0 when steepest | the two holds against lifting |
| The same person pushes along the wall, foot loose | 3.7 kN more on one pivot (the push acts 1.9 m below it) | the same: **4.7 kN together. Holds for 5 kN.** The harder bolt of the lower row then gets 2.4 kN: **shell allows 2.4 on one plate of 240 x 250 mm for both rows: no spare, not checked by a second person.** Shell counted 1.0 kN upward with it; the uplift is 1.2 on each bolt if all four share it, so this is **still to be shown**, only close. The pegs in the foot plate are there so that this never happens |
| **Bath,** one plate | 2.1 kN down, 1.5 out; each leg pushes 1.5 kN in | 1.7 times far from any edge, both rows 0.60 m apart. **At the edge: 1.09 inside shell's allowed pull, the 0.4 kN of shear on each bolt included** |
| Empty, 45 m/s along the wall, foot loose | 1.9 kN up, 0.7 out, 0.8 sideways | the same; people are gone by then |

- **The holds against lifting are needed in every descent,** not only in a storm. An open one lets the ladder tip out with a person on it. So two that do not share a part, each for 3.5 kN. Pegs do not hold in rock, frost or paving, so nothing counts on them.
- **No label.** Glass fibre gives no warning before it breaks, and heat softens it; how it behaves beside a burning window is still to be shown. The resin's strength falls above about 66 °C (reviewer, from the maker's sheet). **So break one sample first,** warm and wet, feet out, 70% on one rail: it must bear 750 kg, 2.5 times. **Then load each ladder with 300 kg hung 0.35 m outside the rungs, at 60°,** before anyone uses it, and again every year with 150 kg. The 300 kg show only today's load, no reserve. The breaking figures are a maker's [least coupon values](https://www.strongwell.com/wp-content/uploads/2024/11/Section02-1124.pdf), not a ladder's.

### No metal from the house to the ground

**Asked** (electrical, passed on by the coordinator 05:18 UTC): the frame may stand at up to 122 V when people climb out. At least 24,000 ohm, wet and dirty.

**The danger is a hand and a foot,** not the ladder's whole length: somebody stands on wet ground and still holds something joined to the house. So the way that counts runs from the house's metal to the nearest place a person on the ground can reach.

| From the house to | Dirty, salty water | Rain | Through a person at 122 V, salty / rain |
| --- | --- | --- | --- |
| Bed ladder, to the ground | 39,000 ohm | 3.9 million | 3.1 / 0.0 mA |
| **Bed ladder, to a hand 1.5 m up** | **12,000** | 1.2 million | 9.1 / 0.1 |
| **Bath ladder, to a hand on the rail, over arms and legs** | **1,900** | 190,000 | **42.6** / 0.7 |
| **Door steps, to a hand on the rail, 0.5 m of side piece between** | **10,000** | 1.0 million | 10.7 / 0.1 |

A film of water of 0.1 mm all round the tubes, with about 6 g of salt a litre; both ASSUMED. **Sea water or strong road brine conducts about five times better: then the bed ladder fails down to the ground as well.** 1,000 ohm for the body. The rungs' width is taken off; water inside the tubes is left out of the count, so every tube end is capped and sealed. A ladder maker writes that [dirt gives current a path along the surface](https://punchout.acklandsgrainger.com/ec/pdf/Werner-Fiberglass-Ladder-Tech-Manual.pdf) and that moisture lowers the resistance.

**No window is shown as a way out while the frame is live.** At the beds the plates sit 2.05 to 2.20 m up, and a middle-sized man reaches 2.11 m. At the bath sill, window, post and the pads of the legs, 0.79 m up, are all within reach of somebody who already stands on the ground. The window's frame is planned in glass fibre (DEC-049), its latches, hinges and spring are metal. The wall pads and sockets must have no metal through to the frame. Telling people where to hold is no protection.

<a id="what-would-have-to-fail"></a>
**What would have to fail** (from [electrical-safety.md](../gate-3/electrical-safety.md), section 9; our reading of the sources):

| Source | At night, in a fire |
| --- | --- |
| **Solar, up to 122 V** | none: panels are dark. By day it takes a bared roof wire, or both earth links and the watch relay gone, **and** a way back through the soil |
| **Battery, 48 V** | tied to the frame at its minus side. A burnt wire is a short and blows its fuse. We see no way back through the soil without a shore cord |
| **Shore power, 120 V** | **the real case.** Either the site's earth wire is broken or wrongly wired, and nobody measured it, **and** a live wire touches the frame. **A fire can cause that second fault itself,** by burning a cable. Or the site's earth wire is itself live: then one fault is enough, and no switch in the house cuts it |

**So not every night, but fire and live frame are not independent on shore power.** What makes it unlikely: the earth of the site measured on arrival, frame to stake at most 5 V alternating and 12 V direct; the meter at the door watched all the time; **no sleeping on a site that fails this.** A smoke alarm cuts shore power in the house (electrical, 2026-12-25): right, but it stops only the second fault, not a live earth wire, **so it does not replace the caps.**

**Decided by electrical's reader (2026-12-25, passed on by the coordinator): against a live frame no window counts as a way out without the insulated ladder AND the caps, whatever the post does. Both are a must at the two beds and the bath.** As the caps are still to be drawn, no window counts today; with them, only once the wet test is passed.

**Rule for people: in a fire out, by the nearest way without smoke, whatever the meter says.** Smoke kills in minutes; the shock takes two faults or a bad site. **Without a fire and with a live frame** (over 5 V alternating or 12 V direct from frame to ground): the board opens shore power by itself. If the frame is still live, **everybody stays inside and calls the site's operator.** Nobody who lives there pulls the plug, and nobody climbs out of a window. (Electrical's rule; it replaces our earlier "insulated steps".) The fire sentence above is ours.

**Could the metal ladder stay, with insulation only at its ends?** (asked by the coordinator, 07:36 UTC) For one bed window, foot plate, arms, post and lawn board included; weights and dollars ASSUMED:

| | Dirty, salty water | Through a person at 122 V, salty / rain | kg | Dollars | |
| --- | --- | --- | --- | --- | --- |
| **Glass-fibre rails, metal rungs** | 12,000 ohm to a hand 1.5 m up | 9.1 / 0.1 mA | 21.7 | about 700 | **Kept** |
| Metal ladder, feet insulated, 0.10 m of glass fibre at the top | 2,100 | **39.7** / 0.6 | about 15 | about 500 | No: one wet film over 10 cm makes the whole ladder live. It would take 1.2 m of glass fibre in each arm. **Feet that insulate protect nobody:** the shock runs through whoever stands on the ground and holds a rail |
| Bare metal | none | **122** / 122 | about 14 | about 400 | No. It would need a frame that is never live, and on shore power a fire can cause that fault itself |

Smoke outside does not decide between them: soot is wet dirt and is in the salty figure. **Metal is better in one thing, heat:** the glass fibre weakens above about 66 °C, so people use the window away from the fire. Caps over the wall metal are needed with every one of the three.

**So the material alone falls short.** Therefore:

1. **Rails, feet, post, and at the bath arms and legs: glass fibre.** The bed's arms stay steel, in glass-fibre sleeves. Rungs may be metal: each stands alone, with 0.29 m of glass fibre to the next. The foot plate and pegs touch only the ground.
2. **Rubber skirts,** 40 mm wide, on each arm and leg, and on each rail below the arms, so that a dry ring stays under them. **Still to be tried; at the bath and the door steps everything rests on them.**
3. **All metal in the wall counts as live:** plates, sockets, pads, hooks, latches. The bed plates sit 6 mm from the deck's angle. No tie of metal to the frame; if shell needs one for strength, glass fibre. **A must: a glass-fibre cap over each plate, hook, socket and pad,** closed at the top and sides, drip edge below; the ladder's arms pass through a slot. Still to be drawn. Windows notes plastic caps on hinges and spring; the latches' strikers must stay bare.
4. **Wash with clean water after salted roads,** wax twice a year. No grit tape or glowing strip with metal in it.

**Test, unpowered house, ladders in place:** wet everything with water that holds 6 g of salt a litre (a level teaspoon) and road dirt. **Join all metal in the wall under that window with one wire,** latches and hinges too. Measure from it to wet cloths round both rails together 1.5 m above the ground, and laid on every cap, on sill and post, then to a metal plate under the feet. **24,000 ohm or more for the whole, not for each part,** else the ladder does not count as a way out with a live frame. The meter must read well near 24,000 ohm; many insulation testers do not. Electrical has to confirm voltage, meter and salt.

**Lower part of the door steps, for whoever draws them:** side pieces and handrail of the same tubes, at least 0.5 m longer than level ground needs, treads of glass-fibre grating, metal only at the hooks on the house. **The rail is fastened to the lower half of the side pieces only,** at least 0.5 m of glass fibre from the hooks, not to the door frame. Skirts under the hooks. The same test. About 16 kg a door (ASSUMED), in no list yet.

### What the wall must give (shell)

1. **For both windows the hole's edge is the open question:** the bolts sit 35 to 40 mm from it. Under each window two flush plates, 0.45 m apart, **centre 0.10 m under the sill at the beds: 1,290 in room measure, rows at 1,230 and 1,350** (bath 0.16), at the beds four M8 each, 250 mm apart sideways, 120 mm between the rows; for the bath see below. The bed plate's lower edge clears the deck's angle by **6 mm only**, and its upper row sits 40 mm from the edge of the hole. **Shell's answer, SIMULATED, never pulled:** `reports/gate-2/shell-version-1.md` on branch `gate2/shell-v1`, 427f7e2c. With the bolts spread:
   - **Shell's values for its version 1 (06:55 UTC); they count over every other figure on this page.** The bed's plate came after shell's separate reader and still needs a second reading. Allowed pull a bolt, glued aluminium plates 5 mm thick:
     - Beds, upper bolts: **2.2 kN,** asked 1.4.
     - Beds, lower bolts: **2.4 kN, asked 2.4: no spare,** on one plate of 240 x 250 a side for both rows (1.9 on the old 120 x 250). Not shorter: at 220 mm it is 2.0. Not thicker: 8 mm gave 2.1. A softer skin of 11 GPa gives somewhat less, so then it falls short. It sits behind the outer skin; the deck's glued angle is on the inner face, about 130 mm away, so they do not meet.
     - Bath, four bolts on 100 x 760: **1.55 kN, asked 1.42** since the rows stand 0.60 instead of 0.50 m apart and the hooks at 200 instead of 225 mm (adopted by the coordinator, 06:43 UTC; 1.55 was asked before). Pull and 0.4 kN down are counted together. **Without the glass-fibre strip only 0.8.**
   - **The strip is safety-critical at the bath, and a must at all three windows.** It needs its own check of the glue and its own pull test, with the strip in and once without.
   - **Beds:** the two upper bolts of a side stand 250 mm apart, at 125 and 375 mm from the window's middle, 40 mm from the edge. With the hook at 225 the harder bolt gets 1.4 kN: 1.57 times inside the 2.2 allowed.
   - **Bath:** **one frame of glass fibre:** an upper bar and a lower one 0.60 m further down, each 50 x 16 x 700 mm, **joined by two uprights that carry the hooks,** four bolts in each bar, at 100 and 300 mm from the middle, the upper row 35 mm from the edge. The hardest bolt gets **1.42 kN of 1.55:** little to spare beyond shell's own factor. The bath ladder's rails now stand 0.40 m apart, middle to middle, so 0.34 m are left for the feet.
   - **A solid glass-fibre strip, 5 mm, in the lower edge of all three holes, glued to both skins.** It is needed at the bath and helps at the beds; the window's screws bite in it too.
   - **No bolt goes right through:** water would get in, and it would be a metal path to the inside.
   - All this is built into the panels, so the places are fixed before panels are ordered. **Test: each place with its strip and all its bolts at once, three samples, to twice the asked pull:** 2.8 kN a bolt in the beds' upper row, 4.8 in the lower, 2.9 at the bath.
   - **Bolts in room measure:** beds x at 100 and 350 mm each side of the window's middle (door side -1,325, sun side -1,575), z 1,230 and 1,350, eight a window. Bath x 530, 730, 930 and 1,130, z 225 and 825, hooks at 630 and 1,030. The lower plate (z 175 to 275) then meets the linen cabinet's lower holds at z 200, which have to go down to about 110; its upper ones at 390 are free again.
2. Each plate: 2.1 kN down with 0.6 out (bath 2.1); **5 kN up** (4.7 worked out); 0.7 out and 0.8 along the wall in a storm. Solid inlay or a tie to the frame under the sill, not foam.
3. Two grab bars inside at each bed window, one on the bath wall (solid inlay, 0.9 kN at that wall's upper and lower fixing), and two sockets for the post outside, behind the window's rear edge at sill height and 0.8 m higher: 1.5 kN each in any direction (ASSUMED). At the bath two pads, 0.75 m lower, for 1.5 kN of push each.
4. **Electrics:** the ladder joins hand, wall and ground, and the house frame may stand at up to 122 V after one fault (HZ-59). So no metal path from the frame to a hand or the ground, see above; the plates must not touch the metal frame.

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
- **Truck:** 43.4 kg for the two bed ladders with their boards, where the loading plan has 18.4. With the bath ladder **35 kg more.** That one is only 1.4 m long and may ride indoors or in the bed, still to be checked. With a 4,200 lb door sticker only 41 kg are free.
- **House:** the interior list has 4 kg at each of these three windows, 12 in all. The ladders ride in the truck; plates, bars, sockets, strips, stiffer plates and the bath's frame take 20.5.

**The bath window counts as a way out in a fire** (coordinator, DEC-050): for somebody in the bath while the entrance or the battery burns. **It does not count while the meter shows a live frame** ([why](#what-would-have-to-fail)). It is not one of the bed's two ways. The bed fire study looks again once the new plan is drawn.

**One person alone (wish, still to be tried).** To lift are about 13 kg: ladder and arms. Foot on its plate, walk it up rung by rung until it leans on the wall, then the pins drop into the plates from above at about 2.2 m. That asks for funnel mouths about 60 mm wide, and holds against lifting that snap shut by themselves and show a color from the ground. Until a trial shows it: two people.

## Checks

- **This second version had its own reader, 7 findings,** worked in. The worst: a wrong setting can look right, so the foot's distance is checked too; one foot out and one in; the bath plate's upper bolts lacked a load (1.3 times instead of 1.5), then six bolts, now eight on one frame; the ladder hangs after 12 cm of sinking instead of 20. They recomputed angles, tape limits, plates and times and found them right. **These corrections still need a second reading.**
- **Third version, insulating ladders, had a separate reader:** 8 findings, worked in. The worst: at the bath live parts stay within reach from the ground; the test asked for saltier water than the sums and measured each part alone; rung and pivot pin shared a place; the rail's mouth at the pull-out feet was not summed; a load test at today's load shows no reserve. They recomputed rails, rungs, post, leak and spacing and found them right. **The corrections still need a second reading.**
- **A fresh reader of the whole page had 10 findings,** worked in. The worst: the beds were called "just enough" by letting the hand sit at hip height, with the plates in reach; a hanging ladder overloads the bolts; the push along the wall was taken too high up; the bath's two bars were not joined; the spread bolts bend a flat plate. They recomputed angles, tape limits, rails, rungs, post, bolt pulls, leak and times and found them right. **These corrections still need a second reading.**
- **Leaf of the bed window:** the rails' upper corner ends about 39 mm under the sill, their depth counted. The open leaf's lower edge stays 33 mm above the hole's edge, sag counted (window study, by drawing sizes, `gate2/wind-on-glass` 19cbf4b), so about 70 mm are free. **New there:** four flat bars on the leaf's room side; the way out is 758 mm wide instead of 774. They swing with the leaf and are nothing to hold on to: the post is, and it must be the brightest thing there.

- Sums: `sim/ladders/results.csv`, `tests/test_ladders.py`.
- **Review:** a separate reviewer found 12 faults, all acted on. The worst: nothing to hold on the first rungs, which the first draft praised; the ladder is 58 mm longer than drawn; the rails' bending without the person's overhang; a foot plate narrower than the ladder; a latch too weak; missed times not named. They recomputed the lean, sinking, wall plate and wind of the first version and found them right. **A second reviewer** looked at the bath ladder, the times and the window latches: 10 findings, all acted on. The worst: a post on the ladder that would have tipped it; a ladder that private people may not get; people letting go above a ladder; a helped person counted without the helper; the last step at the bath too high. They recomputed the main sums, still of the first version, and found them right. **The post on the wall and these last corrections still need a second review.**

## Before anyone relies on it

0. A seller who may sell it to us, or the fallback. Contacting anyone and buying need the owner's yes.
1. One ladder and one mock-up of wall and window at full height, with a rescue line: from sill to third rung first, then the trials of SAF-40 in the dark, wet, one hand (PT-06).
2. Pull test of the inserts, load test of the ladder at 60°.
3. A maker for 2.31 m and 1.4 m, rung joints without a metal link, tubes that slide in the rails. Contacting anyone needs the owner's yes.
4. Wet test of the insulation, as described above, before the first night and every spring.
