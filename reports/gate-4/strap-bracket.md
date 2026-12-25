# The bracket between house and ground anchor

> **On paper only. DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** Nothing was made, pulled or tried. The frame it bolts to is not approved yet.

**Question (SAF-17):** each ground anchor is pulled with 14 kN along its strap before people sleep in the house. What holds that strap on the aluminium rail, how does one person tighten it, and how do they see that it is tight?

**Answer:**

- **Two aluminium ears on the rail with a steel bar between them, exactly where a cross-member already joins the rail from inside.** They use its four bolts, only longer. No new hole, no weld, nothing under the rail. The pull goes into the cross-member instead of bending the rail sideways.
- **It is ready on paper for only two of the six places, the two in the middle.** The two rear ones need the rear cross-member 100 mm further forward. The two front ones need a part of their own on the neck's steel, still to be drawn. **Ten places do not exist on this house.**
- **Bought turnbuckle, short chain, and a spring across a loop of the chain. Loop straight means tight.**
- **Weight for six: about 20 kg on the house, 23 in the truck. Price about $1,900,** plus about $660 for hoist, scale and meter.
- **Unmet: letting go.** Six straps take one person 3 to 4 minutes, SAF-17 allows 2.
- **Pulling the anchors against the house, as the anchor report plans it, is still to be shown to be safe for the legs.** We advise a stand over the anchor.

![Cut across the house, and the bracket from outside](../../sim/strap-bracket/bracket.svg)

CALCULATED by `sim/strap-bracket/bracket.py` unless marked. The frame is the shorter gooseneck of the trailer study (`gate1/neck-frame`), the boxes and doors come from the interior's plan (`gate2/interior-short`). **Both are being redrawn, so the places must be checked again.**

## What it must hold

| Pull along the strap | From |
| --- | --- |
| 7 kN | hardest at a gust of 22 m/s, shell study, passed on |
| 14 kN | the test of each anchor. Asked: 1.5 or more to yield |
| 21 kN | without breaking: US rule for the anchoring of manufactured homes, [3,150 lb and half as much again](https://www.law.cornell.edu/cfr/text/24/3280.306) (SOURCED) |

So the sums use 21 kN, and 1.0 or more to yield there is 1.5 or more at the test. **The storm of 45 m/s is not covered.** An earlier shell study had 9 to 28 kN upward at one strap for it.

## Three ways to grip the rail

| | **Ears on a cross-member's bolts** | Fin with its own bolts, anywhere on the web | Clamp on the bottom flange |
| --- | --- | --- | --- |
| New holes | none | four in the web | none |
| Weakest spot at 21 kN, factor to yield | **1.1,** the frame's own angle behind the web; our parts 1.6 | **0.6:** the rail bends sideways if the floor's glue has let go | **0.4:** the web bends, 3.6 kN m of twist |
| Free choice of place | **no** | yes | yes |
| Anchor on level ground | 30 cm outside the wall | the same | right under the wall, cannot be driven |
| Verdict | **chosen** | no: was our first choice, the reviewer turned it down | no |

## Factors to yield at 21 kN

| Strap above the ground | 35° | **40°, drawn** | 45° |
| --- | --- | --- | --- |
| Anchor outside the wall, level ground | 44 cm | **30 cm** | 18 cm |
| Holds against lifting, of 14 kN | 8.0 | **9.0** | 9.9 |
| Upper bolts, M12 stainless, with full levering | 1.7 | 1.7 | 1.8 |
| Ear's leg between bolt and ear | 1.6 | 1.7 | 1.8 |
| The same, bar pressing on the ear's inner edge | 1.5 | 1.6 | 1.7 |
| **The frame's own 12.7 mm angle behind the web** | 1.0 | **1.1** | 1.1 |
| Steel bar | 1.7 | 1.7 | 1.7 |

- **The frame's own angle is the weakest part.** At the 14 kN test it has 1.6 to yield, where 1.5 is asked. A 16 mm one, or a thick washer plate at the two upper bolts, would lift it: trailer thread.
- **40 degrees instead of 45:** the driver gets more room beside the wall, and the line gets long enough for its parts.
- **An upright auger is pulled as hard sideways as upward.** It needs a plate beside its shaft, 3 kg each, and even so the shaft may bend: [anchor-stand.md](anchor-stand.md). Not in the weight here.

## Parts for one place

| Part | What | kg |
| --- | --- | --- |
| Two ears | 6061-T6 angle 4 x 3 x 5/8 in, 230 mm long, corners cut, 102 mm apart. **Ask if this size is sold;** else cut from a thicker one | 2.9 |
| Bar | steel, 1 in, yield 655 (ASSUMED), head and nut, two spacer tubes that keep the strap in the middle | 0.8 |
| Link plate | steel, 10 mm, turns on the bar; one hole for the turnbuckle | 0.4 |
| Longer bolts, tape, paste, bonding wire | four M12 A4-70 at 456 and 638 mm above the road, 192 mm apart | 0.4 |
| **On the house** | | **4.5** |
| Turnbuckle | [5/8 x 6 in, jaw and jaw](https://www.uscargocontrol.com/cdn/shop/files/crosby-HG-228-jaw-jaw-turnbuckle-specs.pdf), 3,500 lb, breaks at five times that, [$148](https://zoro.com/crosby-hg-228-turnbuckle-jawjaw-58-in-thread-3500-lb-working-6-in-take-up-1582-in-l-close-steel-1032616/i/G808745452) (SOURCED) | 1.5 |
| Chain with [grab hook](https://www.lawsonproducts.com/products/grade-43-clevis-grab-hook-5-16-3-900-lb-wll-1424847) | 5/16 in, grade 43, 0.45 m, 3,900 lb (SOURCED) | 1.1 |
| Two shackles, spring, turning bar with clip | ASSUMED. One shackle joins turnbuckle and chain. Whether the other fits the anchor's head: **ask or try** | 1.3 |
| **In the truck** | | **3.8** |

The chassis list has 23 kg for sixteen strap points on this house, the small-items list 20 for tie-downs, and the anchor report 8 for straps. **The line is short.** At 40 degrees about 28 cm are left for hook, chain and spring; 43 when the ground is 10 cm lower, **only 12 when it is 10 cm higher, and then the spring does not fit.** On such ground the anchor goes further out. Most lengths ASSUMED.

**Cheaper turnbuckles without a maker's test paper cost far less. We advise against them:** this part holds everything.

## Tight, and how one sees it

A polyester ratchet strap is lighter and cheaper, but gives. [Up to 7% at its rated load, against about 2% for chain](https://tatasteeluk.com/sites/default/files/tis-0003-webbing-straps-and-ratchets.pdf) (SOURCED). Here that is about 25 mm between 1 and 7 kN, against about 3 for the chain. The shell study wants less than 10 mm of slack. So: chain.

1. Hook the chain to the anchor as short as it goes.
2. Turn the turnbuckle by its bar until **the loop under the spring is straight.** That is about 1 kN, about 21 N at the end of the 30 cm bar.
3. Clip the bar to the link plate, so that nothing can turn.

**A straight loop shows about 1 kN, not that the anchor is good.** If the soil gives way the loop sags, at most 9 mm of slack before the chain holds. **Any sag: tighten now.** The spring only shows. If it breaks, the chain still holds, but loose.

**Mornings and before wind: look at all loops.** A sag of a few millimetres is hard to see: the loop needs paint. Six straps at 1 kN press the house down with about 4 kN.

## The pull test

> **Electricity, newest order. The electrical thread's reviewer has confirmed the limits; the order itself is judgement, still to be calculated:** [faster-anchors.md](faster-anchors.md), branch gate4/buying-order. It replaces the shorter order here. New: the limit is **12 V direct, but only 5 V alternating,** and being under it is no proof, only no alarm. If it is still high after switching off: stay inside, call the electrician, **and the site operator, because the post's breaker does not open its earth wire.** Nobody on the grass touches plug, cord or house. If the battery gas alarm has sounded, nobody goes in, whatever the carbon monoxide meter says. **The plug alone brings the post's earth to the frame, even with its breaker off.** So whoever holds the test line: post breaker off first, then the plug out, and that person keeps the plug. Every new post is tested too. The voltage from frame to soil has to show inside and outside, with a test button, because a broken wire to the stake reads zero. The step up from the grass must be insulated; metal joined to the frame protects nobody.

**Before the first strap, and a check afterwards** (electrical thread, corrected 2026-12-25; still to be calculated):

1. Test the post before plugging in on arrival.
2. For the straps: breaker off at the post, then unplug, roof solar off, ground panels unplugged. Wait one minute. Hook up the straps.
3. Post and solar on again. **Before anybody touches the house from the ground,** measure between frame and a metal stake in the soil about 1 m away, direct and alternating current. **Over 12 V: touch nothing, call an electrician. A low reading is no proof that all is well.**

The straps come off in the same order: power off first. Never in a thunderstorm. **Withdrawn:** measuring with the power off as a proof. The sources are gone then, so a low reading says almost nothing. About 8 minutes and half a kilogram (ASSUMED), not yet in the arrival times.

**What we advise: test each anchor with a tripod over it, before its strap is hooked to the house.** A line from the anchor on the other side runs round a block and up to the hoist, so the house is not part of the test: [anchor-stand.md](anchor-stand.md). About 13 minutes for each anchor, 138 for six (ASSUMED).

**Why not against the house:**

- **Nothing on the house may take the sideways 10.7 kN.** Legs and jacks may not (trailer thread). Chocks and brakes stop a wheel from rolling, not from being pushed sideways. The tyres alone would need a friction of about 0.6 with the house full and 0.9 with it light. **Wet grass gives perhaps 0.2 to 0.4 (ASSUMED): the house slides.**
- **The strap across can hold it, but only after its own anchor has moved.** Until then the house leans on its loaded legs. For 25 mm of creep a front leg could see about 7 kN sideways at its foot (reviewer, ASSUMED).
- The anchor across gets almost the full test load too, before anyone knows whether it holds. And the two middle places are 62 cm out of line, so the pull also turns the house.

If it has to be done against the house: legs not yet loaded, both straps of a pair tight, front and rear pairs before the middle one, everybody out from under and away from the wall, slowly. Down go about 10 kN: front leg 23 kN of 44, rear jack 16 of 28 (trailer thread, hand sum at 45 degrees).

14 kN needs about [210 N at the lever](https://tractel.com/us/product/bravo-lever-hoist-1.5t/10708) (SOURCED for one hoist). A [scale costs about $200](https://www.vevor.com/crane-scale-c_10459/3000kg-3t-crane-scale-high-precision-weighing-scale-digital-hanging-scale-p_010753043386), a [hoist about $420](https://www.tractorsupply.com/tsc/product/jet-jlp-a-series-1-1-2-ton-lever-hoist-5-ft-lift-shipyard-hooks-287700-1893672). **The hoist is within arm's reach of a line at 14 kN.** It needs a longer handle, a shield or a second person. Still to be solved.

## Letting go

Two actions: take the clip off, then turn. About 6 turns free the hook; at 7 kN that asks for about 150 N at the bar, under the floor's edge and with several grips a turn. About 36 s each: six straps 3 to 4 minutes for one person, about 2 for two. All ASSUMED, nothing iced or stuck. **SAF-17's 2 minutes for one person are missed clearly.** A quick hook that opens under load would do it, but one wrong move opens it. Whoever flees a fire leaves the straps alone.

## Where they fit

Joints of rail and cross-member, axles at 5.67 m, mm behind the hitch pin:

| Joint | Sun side | Door side |
| --- | --- | --- |
| Front, 2,345 | **own part,** still to be drawn: the neck's steel covers the rail | the same |
| End of the overlap, 3,265 | no: low power box | **yes,** 21 cm from the door |
| Ahead of the axles, 3,890 | **yes** | no: front door |
| Behind the axles, 6,380 | no: tyres | no: tyres |
| Between, 6,815 | free outside, see below | the same |
| Rear, 7,200 | **no: the rail ends at 7,230,** 10 cm too early | the same |
| *Rear cross-member moved to 7,100* | *yes* | *yes* |

- **Asked of the trailer thread:** rear cross-member at 7,100 or less, or a longer rail. Its own angle does not fit there today either. And a steel ear on the neck's foot at each side, for 21 kN.
- **More than six:** a further cross-member at 4,560 runs into the backup heater. At 6,815 the battery box and the cross-member want the same space, and the place is close to the rear one. So on wet or soft ground, where ten are asked for, **nobody sleeps in this house** until the shell thread shows that six are enough or somebody finds four more places. **Its own sum used other places; it must be run again with these.**
- **Changed frame of 2026-12-25** (trailer study, simulated, review still due): cross-members at 2,675, 3,265, 3,890, 4,970, 6,140 and 7,100. The places at 3,265, 3,890 and 7,100 stay. **The new one at 4,970 cannot carry a strap: the front tyre is in the way.** The strap would cross it 0.32 to 0.52 m above the ground, where the tyre reaches 0.69. Led past it, the anchor would stand 0.93 m further forward, at 52 degrees, nearly on the sun-side middle anchor. The backup heater is gone, so 4,560 is worth asking for again: [a fourth pair](way-out-after-slide.md#a-fourth-pair-of-straps).
- The steel web plates that the shorter house needs at the overlap and ahead of the axles make those bolts longer still.
- **Every anchor head is something to trip over and to fall on.** A soft bright cap on each, none in front of a way out.

## Steel on aluminium

The ears are aluminium like the rail, so the big faces do not eat each other. Bolts are stainless and small beside the aluminium, which is the kinder way round. [A trailer trade guide](https://www.trailer-bodybuilders.com/fabrication/article/21741366/how-to-deal-with-dissimilar-metals) (SOURCED) wants paint on both metals, a tape that does not soak up water between them, paste under bolt heads, and water able to run off. All of that here. The steel bar is galvanized and greased; its holes wear and corrode first, so look at them yearly. Turnbuckle and chain ride in the truck, away from road salt.

## Stray voltage (HZ-59)

With one fault in the solar wiring the frame can stand at up to 122 V. **First judgement of the electrical thread, still to be calculated, review still due: let the chain conduct,** so that the voltage between frame and soil is smaller for somebody outside. How much smaller depends on the soil, and further from the anchors less so. The anchors never count as the house's earth. Two side effects: on shore power a small current can run through the soil and eat at anchors and aluminium; and somebody who touches a bared solar wire on wet grass gets more current, so **the 30 mA sensor is a must: without it no anchors and no sleeping.** On tyres and insulating pads the chains bring a path that was not there before.

**Tape, paint and grease make the bracket a poor conductor.** So a wire joins rail and link plate; the electrical thread sets its size. With glass-fibre bushes at the bar and without that wire, the same bracket would be insulated instead.

## Checks

- **A separate reviewer turned the first design down: 12 findings.** The worst: places taken from the older, 1 m longer house; a turnbuckle that could not be put on its hole; a rail that bends too far between cross-members. The design here is a new one because of it.
- **A second reviewer** looked at this design: 8 findings, all worked in. The worst: the rail ends before the rear places; the front ones do not exist as a part; pulling against the house loads the legs; ears too thin. They found the idea, the path of the pull and the other sums right. **The thicker ears, the length of the line and these last texts still need a second review.**

## Still to be shown

Everything by test: one bracket on a real joint pulled to 21 kN; 10,000 load cycles; the anchor's head with a shackle; the stand for the pull test; one person doing six in the dark; the front part and the rear joint. The strap forces themselves, which are the shell thread's and not merged. A structural engineer has to approve it all.
