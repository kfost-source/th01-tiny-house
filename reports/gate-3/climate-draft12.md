# Climate after house draft 12: electric boxes, foot stud, boot, pipe bends, funnel

2026-12-27, on `gate3/wiring-hot-lock` with house draft 12. Answers [wiring's question](wiring-hot-lock.md), climate's points in [draft 12](../gate-2/house-draft-v12.md) and the open point of the control program's seventh round. Wins over [tray-fit.md](tray-fit.md) where they differ. Sizes for CAD in `cad/route/climate_draft12.yaml`, sums in `sim/moisture/climate_draft12.py`. **Design stage: CALCULATED from mostly ASSUMED inputs, trials on real parts still to come. SAF-22 and SAF-25 stay unmet.**

| Asked | Answer |
| --- | --- |
| Boxes over the rear door, 240 mm from the rooms unit's pipe hole | **Yes to drawing and building them there.** The hole itself leaks nothing; the screwed joint can, and it stays about 400 from each box. **A unit is filled only after the test with a heavy gas,** boxes in place |
| Cables beside and under the units | **Yes,** in one piece, without any joint between box and outdoors |
| Lock of the foot's nut | The bent washer drawn has nothing to hold on to. **Glue in the thread and a split pin over the nut** |
| Low nut's strength | Holds: 12.8 kN by its class, at most 9.4 kN on it |
| Boot's open end | **As drawn it freezes with the outdoor air.** Boot, cable and an aluminium sleeve become one piece that slides together, with one turn of cable at the end |
| Start of the lower tray's cord | **As drawn it costs 1.3 °C at the coldest spot.** Round two sides of the sump instead |
| Refrigerant bends of 30 mm | **Yes, even tighter: 24 and 14 mm, the lever benders' own radius, on bare soft copper cut to length.** Filled sets that ask for 100 mm are out |
| Rooms unit's funnel beside a live frame | **It is indoors and can be cleared from indoors,** with a tube and a syringe, rooms unit off and gas fans running |
| Weight | **1.0 kg less** than before |

## 1. Electric boxes and cables

**Where gas can come out.** Copper runs through the wall in one piece, so the hole is no source. Sources are the unit's coil, over its tray, and the two screwed joints behind each unit. **So the rule goes to the joint, and gets a number:** rooms unit at y 480 or less (sun side of its hole, 399 from the box), garden unit at y 1,670 to 1,900 (403 and more). Both then stand over their own leak tray.

| Way of the gas | At the boxes |
| --- | --- |
| Unit's fan off, gas fans running | falls into the tray; its fans blow it down from z 1,870, and the boxes start at 1,936, over 200 beside |
| Unit's own fan on | leaves ahead of the unit's front; the boxes' faces stand 95 behind that line. What comes back round is the room's mixture, thinner than the stream |
| All fans dead | the tray empties through its fan openings, 66 under the boxes. What runs over its end falls 70 beside a box: **here the closed box is the only thing that counts** |

**What may spark in them.** At 3% of the burnable limit for a minute, or at 10%, both boxes lose their power, because the units' contactors in the power bay open (lines 507 to 517, by the plan). **A leak that is over in a minute can be faster than that: until then the closed box has to hold alone.** In it:

| | In the boxes | Limit for R-454B |
| --- | --- | --- |
| Load that is switched | 2.4 kVA (20 A at 120 V); relay KYR 0.1 | [6.89 kVA, one phase](https://www.wko.at/sbg/gewerbe-handwerk/sanitaer-heizung-lueftung/info-nr.-46c-2--iec-60335-2-40-rlv--formeluebersicht--03.12..pdf) (SOURCED: a trade chamber's table of IEC 60335-2-40, clause 22.116; for 230 V, read as a summary, the standard itself is still to be read) |
| Openings, so that a flame inside stays inside | none planned, soft seal | 3.70 mm (same source) |
| Hot surface | a loose terminal can glow | 700 °C (same source, clause 22.117). Wires lit such gases at [about 790 °C and more](https://www.ahrinet.org/system/files/2023-08/AHRI-8017_Final_Report.pdf) in one series, at 740 in another ([gas-leak-fix.md](gas-leak-fix.md)): **we plan with 740, only 40 over the limit.** Plugs, a light switch and a toaster failed to light them |

A short circuit is the exception: the 5 mA switch then opens far more than 6.89 kVA. It needs a leak and a short in the same minute, and the box is closed. A box holds 2.5 L and breathes 0.08 L when it cools by 10 K, so in a leak of a minute hardly any gas gets in.

**So the danger is a loose, glowing terminal more than a switch.** That gives the conditions:

1. Joints of the refrigerant pipes where the table in `climate_draft12.yaml` puts them; none in the wall, none over the door, none beside a box.
2. **Each cable runs in one piece from box to outdoors.** Splices and plugs over the trays and behind the units are forbidden.
3. Boxes closed on all sides, each gland and seal without a gap a 1 mm wire gets through; terminals tightened to their figure and looked at once a year.
4. Cables clipped flat on the strip z 1,955 to 1,990, 5 over the tray's lip, the four beside each other. They take 0.3 L/s of the rooms tray's 134; with the box beside its end 3.6 at most.
5. **Smoke test with both boxes and all cables in place:** smoke let out at each joint and at the coil, unit's fan off, slow and high, louvre in its steepest place, one gas fan dead, all dead. Looked for at the boxes' lid, glands and undersides. Smoke that stands at a seam with the gas fans running: the boxes go to the power bay.
6. **Smoke can only fail the place.** It weighs about what air weighs, R-454B twice as much. So the yes comes from the gas test of SAF-25, with a harmless gas of the same weight let out in a minute and read at lids, glands and **inside** both boxes, the all-fans-dead case included.

**What this leaves as it was:** SAF-25 is judged with every fan off. The smell of burnt dust, a fire in a box over the way out and the switches themselves are for the electrician and the fire engineer.

## 2. Foot: stud, nut, lock

The load up on a nut is 1.06 kN with one post open; shell's 1.4 kN press down, onto the rubber (1.2 N/mm²).

| Lock | Holds by | |
| --- | --- | --- |
| Bent washer, as drawn | the washer of 40 under it can turn with it | **out** |
| Pair of wedge washers | the same loose washer turns; 2.5 high | out |
| Second low nut | works, but both can walk off | possible |
| **Glue in the thread, and a split pin 1.6 through the stud over the nut** | two different ways; the pin alone keeps nut and unit in place when the glue fails | **chosen** |

- **Nut:** M8, 4 high, stainless class 035: 350 N/mm² ([table](https://media.bossard.com/-/media/bossard-group/website/documents/technical-resources/en/f_021_en.pdf), SOURCED) give 12.8 kN. Tightened with 10 Nm it carries 5 to 8.3 kN by itself, 9.4 with the pull added in full: 1.4 to spare. The stud (A4-70, 450 N/mm²) stands at 228, washer at 171.
- **Sideways** 0.69 kN bend stud and sleeve with 8.3 Nm. At the least tightening the sleeve lifts on one side at 8.6: 4% to spare, on an ASSUMED friction of 0.15 to 0.25. With 0.30 it would lift at about 6.8. The joint still holds then (up to about 17 Nm), the stud bends with it (294 N/mm² of its 450) and tires sooner. **So 10 Nm is a starting figure: the real torque comes from a measured clamping force of 5 to 8 kN, read again after PT-55.** Sleeve: 210 N/mm², up to about 306 on one side; so it is turned from cold-drawn A4 bar, 450 or more, and washer and post plate are cold-rolled sheet of 350 or more, because soft stainless (205) would settle under it.
- **The sleeve gets 2 shorter,** so that each rubber is squeezed by 1. As drawn the squeeze is 0.1, and the foot would rattle as soon as the rubber settles.
- **Glue:** medium strength for the nut ([20 Nm to break loose on M10 steel](https://datasheets.tdx.henkel.com/LOCTITE-243-SG-en_GL.pdf), less on stainless and on a low nut: ASSUMED 5), with activator, a day at room temperature before the road. Strong glue for the stud's 20 mm in the post's plug, so that the nut comes off first. New glue and pin each time. **A paint line from nut to stud's tip** shows any turn (washers may turn with the nut). The pin keeps nut and unit in place, but lets the nut back off by about half a turn, so it saves the unit and loses the clamp: look at the lines after each drive.
- **Room:** stud's tip at 33 over the post, housing at 39. Pin out, nut off with 2 to spare, unit up. A flat 13 mm wrench comes in from the unit's front or rear, 30 from its edge: try it on the real foot.
- The shaker trial PT-55 runs with this joint; before it the house travels without the units.

## 3. Boot and cord

Lower end of the boot, no help from the water counted. The pipe is open at both ends, so outdoor air rises in it: 0.2 to 0.4 m/s by its own warmth, 1 with some wind (ASSUMED):

| 0 °C held down to | Moving air outside, 0.4 / 1 m/s inside | Strong wind outside, 0.4 / 1 m/s inside |
| --- | --- | --- |
| **As drawn,** cable ends 76 over the end | **0 °C: first ice here** | **0 °C** |
| New, with the straight cable only | -6.7 / -5.4 °C | -5.3 / -4.4 °C |
| **New, with one turn of cable round the sleeve's end** | **-16.8 / -13.2 °C** | **-15.5 / -12.4 °C** |

The trays hold their floor to -8.4 and -3.0 °C, so the new end lasts longer than they do, on paper. **The cold test puts a thermometer on this end.** The 32 mm of older drawings would have frozen as well: that was this thread's own mistake.

**New:** boot, sleeve and cable are one piece. It slides up 20 on the pipe, with both clips opened, when the lower tray comes out.

| | Drawn | New |
| --- | --- | --- |
| Boot z | 325 to 885 | **310 to 884** |
| Cable's warm end, along the outside of the sleeve under aluminium tape | 374 | **317** |
| Cable's end | straight | **one turn round the sleeve, z 317 to 323,** 20 from the pipe's middle; the maker has to allow that bend |
| Its other end | up beside the pipe into the tray, undrawn | **a plain lead leaves the boot's side at z 850 and hangs in an open loop of 60:** between boot and tray only 1 mm is left when the boot is up |
| Sleeve | plastic, 36 across, z 298 to 352 | **aluminium, 32.2 inside, wall 1, z 298 to 372, taped to the boot, touches the cable** |
| Over the boot | 20 of bare pipe | **soft split foam ring z 884 to 905, comes out first** |

It clears the lower tray's rim and foam (304 to 306 there) by 4. The sleeve is touched by nobody in use, but it is metal beside a cable: the cable's earthed braid and its 5 mA switch stay the protection.

**Lower tray's cord.** The draft starts it at y 1,880, beside the sump. The coldest spot of the floor then stands at 1.8 °C instead of 3.1 at -5 °C, and at -0.6 at -3 °C in strong wind, where the page promised no ice. **New start: (4,869 / 1,831), (4,869 / 1,875), (4,843 / 1,875), then (4,843 / 2,078) as before.** It touches two sides of the sump: 3.1 and 0.2 °C again, sump itself 5 or more. 3.34 m, 90 W; both trays with tails at most 185 W, wiring drew 186. Its two new corners have a radius of 13 at most: the cord's maker has to allow that.

## 4. Refrigerant bends

One pair has five bends, the other six, and more indoors. The filled set's [manual](https://hvacdirect.com/media/pdf/Infinity-DIYC-LS-R454B-im-en-01-080725.pdf) wants 100 mm and three bends.

| Way | Room | Leaks | |
| --- | --- | --- | --- |
| Filled set, bends of 100 | on the rooms' way bends would overlap by 71; behind the indoor unit there are perhaps 45 to 60 of depth | as the maker planned | **no room** |
| **Plain soft copper cut to length, bent with a lever bender** | bends of 24 and 14; at least 44 straight between two | joints only at both ends | **chosen** |
| Formed elbows, soldered | fits | two joints an elbow, some over the rear door, and a flame on the finished wall | out: no joint near the door |
| Filled set, other holes | new holes in a glued wall; still no room indoors | as the first | out |

- **Bender's own radius:** 24 mm for 3/8 in ([15/16 in](https://factorysupplyoutlet.com/imperial-stride-tool-364-fha-lever-type-tube-benders-3-8-in-o-d)) and 14 for 1/4 in ([9/16 in, annealed copper](https://www.pelicansalessupply.com/products/imperial-stride-tool-364-fha-lever-type-tube-bender-9-16-in-radius-1-4-in-od)), SOURCED. **Such a tool makes its own radius only, so CAD draws 24 and 14 in place of 30.** The 100 is a rule for bending by hand, with foam on, a pipe that already holds gas.
- **Order:** bends outdoors on the bench, bare; foam on, the last 300 at the indoor end left bare; pair through the hole from outside; last bend indoors in place, unit off the wall; then the rest of the foam, nuts on, ends flared; nitrogen, vacuum, gas. All of it by the certified technician.
- **Behind the indoor unit** the bend needs about 60 of depth with thin foam: the first thing to measure on the real unit, and to try with a dummy wall, because the lever needs room of its own.
- **Buying rule:** a unit with plain flared joints whose maker allows cut pipes and bends made with a tool. **The example so far belongs to a family with filled sets,** so its maker has to say yes or another model takes its place. The garden pair is 3.0 m with its coil. Recorded in [DEC-075](../../decisions/DEC-075.md).

## 5. The rooms unit's funnel beside a live frame

**The funnel stands indoors,** in the water bay (4,440 / 110, rim z 150), and so does the flap under it. Under the floor the water falls through open air into the hose. A blocked hose therefore spills under the house and leaves the funnel free. **What fills the funnel is the flap or the short stub, and both are reached from above.**

- **Tool:** a soft tube 8 mm, 0.9 m, and a syringe of 100 mL, hung in the water bay. Push first: a tube's end in the stub opens a stuck flap at about 20 mbar (ASSUMED). Then suck the rest into a cup.
- **Sucking alone helps for 7 to 23 minutes** (0.13 L, 1.06 to 0.33 L an hour). The flap has to open; else it is lifted out by hand.
- **The place is under the rooms unit's leak tray.** The standing rule holds here: **rooms unit off, its gas fans seen running, no gas alarm, no flame.** A placard says so beside the tool.
- **Beside a live frame** all metal indoors has the frame's voltage as long as every part is still joined to it; after a slide or with a broken earth wire that can fail. So: dry hands, and only the plastic tube, funnel and flap are touched. The way to the ground is a thread of water behind an open drop: in a full hose of 1.2 m about 0.3 MΩ for tap water, 0.08 for dirty water, less than 2 mA at 120 V (CALCULATED). **Hose, stub's end and steps stay untouched.** The text goes live only after the electrician has agreed.
- **Nothing presses:** heating goes on with a full funnel, and the garden unit cools on. Clearing it matters when it is hot and the garden unit rests too, because its rear tank is emptied outdoors.
- **For the control program:** beside a live frame, strong wind or ice, say this for the rooms unit in place of holding it back: **"Rooms unit's funnel is full. Switch that unit off, see its gas fans turn, then clear it from inside, at the water bay, with tube and syringe. Touch no metal. Stay away from the hose outside."** At fire, gas or a call to leave it stays held back. The rear tank's text stays held back in all of them.
- **Condition:** the reach to z 150 is still to be tried in plumbing's mock-up. The tube is there because a hand may fail.

## 6. Smaller points of draft 12

- **Garden flap 0.47 mm deeper in its lip:** fine. The lip is 7 high and pressed by 2.
- **Fan box's strip bears on 2 mm at x 1,605:** too little. At least 8 are asked: a wider strip or a folded edge there.
- **Drain of the rooms unit:** done by plumbing's dry flap.

## 7. Weight

| Against the weight list and draft 12 | kg |
| --- | --- |
| Copper cut to length, 7.0 m with 0.2 indoors, in place of two filled sets, 9.8 m (0.39 kg/m, CALCULATED) | -1.08 |
| Eight bent washers out | -0.02 |
| Eight split pins, longer studs | +0.02 |
| Aluminium sleeve for the plastic one | +0.01 |
| Boot's foam, 57 of cable and one turn, soft ring | +0.02 |
| Lower cord 0.07 m longer | +0.01 |
| Tube and syringe | +0.08 |
| **Together** | **-0.96** |

The list's line of 6 kg for pipes was a guess that covered both filled sets ([tray-fit.md](tray-fit.md), section 7). **With this the likely sum goes from 5,669.9 to 5,668.9 of 5,670,** before the entry steps. Wiring's open 0.4 kg of cables to the trays would make it 5,669.3. Up to 3.5 kg more are probably booked twice; they stay in until the parts are weighed.

## 8. For the others

- **CAD:** `climate_draft12.yaml`: boot, sleeve, ring, turn of cable and its lead in both positions, cord's start, bends of 24 and 14, foot joint (sleeve 2 shorter, pin, longer stud, bent washer out, unit 1 lower), joints of the pipes, fan box's strip, tube and syringe.
- **Wiring:** yes to `rear_boxes.yaml` with the conditions of section 1; no splice over the trays; cables in one piece.
- **Control program:** the text in section 5.
- **Plumbing:** try the reach; a flap that lifts out by hand.
- **Shell:** stud glued in the plug; washer and sleeve as in section 2.
- **Shared numbers:** -1.0 kg; buying rule for plain flared units.
- **Technician and maker:** cut pipes, bends of 24 and 14, depth behind the unit, place of the joints.

## 9. Fresh reader

One fresh separate reader (Claude), twelve findings, all worked in above. The worst: air that rises through the boot's open pipe was left out of the sum; the raised boot would have crushed its cable; the funnel's text lacked the rule for people under the rooms unit; smoke alone was to clear the boxes. **These mends are read by their author only.**
