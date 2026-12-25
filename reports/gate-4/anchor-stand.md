# Testing a ground anchor without pulling on the house

> **On paper only. DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** Nothing was made, pulled or tried, and nothing here is called safe.

**Question (SAF-17):** each ground anchor is pulled before people sleep in the house. Pulling against the house pushes its legs and tyres sideways ([bracket report](strap-bracket.md)). What can one person carry that does it alone?

**Answer:**

- **One line does it: from the anchor on the other side, level under the house, round a block on the tested anchor, then straight up to a hand hoist under a tripod.** The anchor feels up and sideways at once. House, legs and tyres feel nothing.
- **To carry: about 57 kg.** Tripod 18 kg in pieces, tools 21, six side plates 18. **About $1,100,** of which $620 for hoist and scale is already in the bracket report, and $120 for the plates.
- **Minutes, one person: 13 for each anchor.** Six anchors about 138 in all, ten 226. Before: 108 and 176.
- **Nothing ready-made fits.** What reaches 14 kN is either 125 kg and $5,000, or small, for bolts in concrete.
- **The stand works on paper. The anchor is now the weak link:** its shaft would probably bend in this test, and just the same in a storm. So using the same six anchors again at every stop is still to be shown to work.
- **Not a job for one person alone,** because a tight line ends on the side they cannot see.

![One line pulls up and sideways](../../sim/anchor-stand/stand.svg)

CALCULATED by `sim/anchor-stand/stand.py` unless marked. The rule is 14 kN along the strap; at 40 degrees that is 9.0 kN up and 10.7 sideways.

## Ready-made testers (SOURCED, read 2026-12-25)

| Tester | Pull | Weight | Price | Why not |
| --- | --- | --- | --- | --- |
| [American Earth Anchors AL9000](https://americanearthanchors.com/al9000-electric-hydraulic-120v-anchor-locker-and-pull-tester/), tripod | 40 kN | 125 kg | $5,000, page says sold out | too heavy, needs 120 V |
| [MacLean load locker](https://www.macleancivilproducts.com/product/manta-ray/manta-ray-installation-equipment/manta-ray-load-locker) | 178 kN | 68 to 72 kg | still to be shown | too heavy |
| Same, by hand (LL-2) | 36 kN | 35 kg | still to be shown | closest; no page says that it pulls at a slant |
| [Hydrajaws 2000, for hire in Britain](https://ashsafety.com/anchorTest.htm) | 20 kN | 8 kg packed | £160 a week | legs 13 cm apart, straight pull only |

None is described as pulling at a slant. We found none for hire in the USA that does; we did not ask anybody.

## Ways compared

| | On wet grass | Tests the real pull | Verdict |
| --- | --- | --- | --- |
| **One line round a block, tripod** | stands: pressed down | up and sideways at once | **chosen** |
| Free stand that pulls along the strap | **slides:** 8.0 kN missing | yes | no. A [test series for mobile homes](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience142.pdf) held its tripod with two stakes at each foot: more to carry and drive |
| Straight up, then level, one after the other | stands | **no:** proves only 8.5 to 11.8 kN at a slant | no |
| Two anchors against each other only | nothing to stand | no: an anchor could pass and still lift out | no |
| Through the strap, against the house | **house slides or leans on its legs** | yes | no ([bracket report](strap-bracket.md)) |

> **Correction, 2026-12-25: the tripod as drawn does not fit beside the wheels.** At the rear anchors one foot would stand 30 cm deep in a tyre, at the middle one on the sun side 6 cm. That foot has to turn outward; the legs then carry 37, 25 and 38%. Rear anchors ahead of the wheels are now proposed, because the batteries take the old place: [battery-and-straps.md](battery-and-straps.md).

> **Electricity, newest order. The electrical thread's reviewer has confirmed the limits; the order itself is judgement, still to be calculated:** [faster-anchors.md](faster-anchors.md), branch gate4/buying-order. It replaces the shorter order here. New: the limit is **12 V direct, but only 5 V alternating,** and being under it is no proof, only no alarm. If it is still high after switching off: stay inside, call the electrician, **and the site operator, because the post's breaker does not open its earth wire.** Nobody on the grass touches plug, cord or house. If the battery gas alarm has sounded, nobody goes in, whatever the carbon monoxide meter says. **The plug alone brings the post's earth to the frame, even with its breaker off.** So whoever holds the test line: post breaker off first, then the plug out, and that person keeps the plug. Every new post is tested too. The voltage from frame to soil has to show inside and outside, with a test button, because a broken wire to the stake reads zero. The step up from the grass must be insulated; metal joined to the frame protects nobody.

> **The pull stays at 14 kN along the strap.** 9 kN, asked for a while, is enough only as long as all six hold; with a rear one lost the next gets 14.8 with 1.3 on the wind (shell, reviewed; [more](way-out-after-slide.md#one-strap-gone-the-next-one-and-the-slide)). Shell has withdrawn the 9.

## How it goes

1. **Before the entry steps, hoses and cables are in place.** Nobody in or under the house. House power off first, in the order of the [bracket report](strap-bracket.md), because the line could touch the frame.
2. Both anchors of a line are in, plates beside their shafts, towards the house.
3. Push the rope under the house with a pole and hook it to the far anchor. Block on the near one. Blankets over the line.
4. Tripod over the rope: two feet on the house's side, one outside. Scale on top, hoist below, lever pointing along the wall. Ground no steeper than 5 degrees.
5. Pull lightly first, until the shaft touches its plate, and let off. Mark the head. Then pull slowly to the number on the card, hold one minute, read, let off.

| Line | Scale shows, which is the pull up | Sideways | Together | Off the strap |
| --- | --- | --- | --- | --- |
| Rear to rear | 11.3 kN, 1,150 kg | 10.7 | 15.6 kN | 0 |
| Middle to middle | 11.5 kN, 1,170 kg | 11.0 | 15.9 kN | 12 degrees |
| Front sun side, from the middle door side | 11.8 kN, 1,200 kg | 11.2 | 16.3 kN | 17 degrees |
| Front door side, from the middle sun side | 12.7 kN, 1,290 kg | 12.0 | 17.5 kN | 27 degrees |

- **Never pull until the scale shows 14 kN.** That would put about 19 kN on the anchor. The numbers in the table go on a card at the hoist.
- **Only the anchor under the tripod is tested.** The far one gets the level part only. The front ones are pulled from the middle ones, because the landing legs stand in the straight way. The line passes 21 cm from the nearest leg's middle, so perhaps 9 cm from its foot.
- **This test is harder upward than the strap: 11.3 to 12.7 kN instead of 9.0.** So a good anchor may fail. At 17.5 kN only 1.2 is left to the 21 kN it must hold. A smaller number may be used if the engineer agrees.
- **The scale does not see the sideways part.** We count 5% lost in the block (ASSUMED). At 10% it would be 10.2 kN instead of 10.7. Measure it once, with a second scale at the far end.
- **Passed means (shell, 2026-12-25, stricter than the 50 mm before):** pull to about 1 kN and mark; then the head moves **30 mm at most along the strap** at the full number, and stands still at the end of the minute. It is the first pull that counts. Along the strap = 0.64 x up + 0.77 x sideways (strap at 40 degrees). How to read it: [forecast-and-leaving.md](forecast-and-leaving.md#3-can-35-mm-be-measured-at-the-test-pull). The [federal rule](https://www.law.cornell.edu/cfr/text/24/3285.402) allows 50 mm up and 75 sideways at this pull.

**News from the trailer study (2026-12-25, not in our sums):** the front places may move about 38 cm forward, to x 1.97 m. If the landing legs stay, the front line can then run straight across too, about 38 cm from the legs' middle.

## The anchor itself

- **Every anchor needs a plate beside its shaft,** 46 x 34 cm, 7.5 cm from the shaft on the side of the pull, top level with the grass ([rule](https://www.law.cornell.edu/cfr/text/24/3285.402), [Florida's list](https://www.flhsmv.gov/pdf/dealerservices/anchlist.pdf)). Without one the shaft bends right through at about 2 kN sideways. In the test series a bare one gave only about 5 kN at 40 degrees after moving 10 cm.
- **With the plate our sum still says it bends:** 2,370 N m against 400 for a 3/4 inch shaft. Yet approved pairs of anchor and plate of this size hold 14 kN with 21 in reserve, by pull tests. They may move 7.5 cm sideways while doing so. **So: buy only a listed pair, for the soil class, and expect bending.**
- **Nobody tested them for being screwed out and used again.** A bent shaft, a gap that stays or a cracked weld means that anchor is not used again. This hits the plan to carry anchors from place to place.
- **Front anchors:** the test line runs 17 and 27 degrees off the strap, and a flat plate is weak edge-on. Set it halfway between the two. Still to be shown to be enough; a plate that works both ways would be better.
- **No part is chosen yet between block and anchor head.** The usual head has slots for a steel band, no eye. The joint must sit low, use both slots and hold 21 kN. The strap's shackle has the same gap.

## The parts of the stand

- **Tripod:** aluminium tubes 44.5 x 3.2 mm, 1.4 m high, feet 0.9 m from the anchor, a chain round the feet under the rope. A leg carries 5.0 kN and would buckle at 2.9 times that, half as much again for rough ground already counted.
- **Pads:** plywood, 45 x 45 cm, with a steel plate under each foot. On rough ground up to 31 kPa. The [federal soil table](https://www.law.cornell.edu/cfr/text/24/3285.202) gives 48 for loose sand or firm clay. It gives no number for peat or loose fill: no test and no sleeping there.
- **Feet hold down soil that is being tested.** Good practice asks for 81 cm or more between feet and anchor ([federal notice](https://regulations.justia.com/regulations/fedreg/2014/09/10/2014-21431.html)); ours stand at 90. Still, if a wide cone of soil lifts, all three feet stand on it, and the false help could reach about a third (the reviewer's sum).
- **Clear of the wall by about 5 cm.** Pads reach under the edge of the house.
- **Height:** about 1.09 m of head, block, hoist, scale and hook in 1.40. **All lengths ASSUMED.** The rope needs a set length for each of the four lines.

## If something lets go

A tight line flies towards the end that still holds. If the far anchor pulls out, rope and shackle come towards the person at the hoist. So these are conditions, not advice:

- a longer lever or a shield, because the hand is only about 40 cm from the line;
- stand beside the wall on the side of the tripod that is **towards the far anchor:** to the rear of a front anchor, to the front of a middle one. Never behind the anchor or over the block;
- blankets over the line on both sides of the house;
- a second person who keeps the other side clear, and nobody under the house.

## Minutes

| Step, one person working, all ASSUMED | min |
| --- | --- |
| Plate beside the shaft | 2 |
| Tripod over the rope, level the pads | 2 |
| Line under the house, round the block | 2.5 |
| Hook up, pull slowly, hold one minute, let off | 4 |
| Blankets, fence, mark and read the movement | 2.5 |
| **For each anchor** | **13** |

| Whole job with a battery driver | Six | Ten |
| --- | --- | --- |
| Test by a frame, as counted so far | 108 | 176 |
| **This way, plates included** | **138** | **226** |

Switching the power off and measuring it again afterwards comes on top, about 8 minutes (ASSUMED). The build plan counts 150 minutes for six with one working and one watching, 114 when two share the work, because it adds fetching and hooking the straps. Ten places do not exist on this house today, so **no sleeping on wet or soft ground.**

## Checks

- **Two separate reviews.** The first turned our first design down with 9 findings; the line round a block is that reviewer's idea. The second, 6 findings: the shaft bends even with a plate, plates face wrong on crosswise lines, no joint for the block, stronger upward pull, feet on the soil cone, places to stand. All are written in or listed as open. **The last corrections, the middle-to-middle line among them, still need a second review.**

## Still to be shown

The anchor with its plate, bent, unscrewed and used again; the joint at its head; the tripod loaded above its test; hoist and scale in this height; the block's loss; false help from the feet. One real anchor in wet soil would answer most of it. A structural engineer has to accept the way of testing.
