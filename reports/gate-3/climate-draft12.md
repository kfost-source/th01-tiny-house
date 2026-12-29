# Climate after house draft 12: electric boxes, foot stud, drain, refrigerant pipes, funnel, garden's tank and floor gap

2026-12-27, second state, with house draft 12 and the newest wiring, plumbing and garden. Answers [wiring's question](wiring-hot-lock.md), climate's points in [draft 12](../gate-2/house-draft-v12.md) the open point of the control program's seventh round and [the garden's questions](garden-draft12.md). Wins over [tray-fit.md](tray-fit.md) where they differ. Sizes for CAD in `cad/route/climate_draft12.yaml`, sums in `sim/moisture/climate_draft12.py`. **Design stage: CALCULATED from mostly ASSUMED inputs, trials on real parts still to come. SAF-22 and SAF-25 stay unmet.**

**2026-12-29, sums run again on house draft 13** (units 60 nearer to the sun side, `python sim/moisture/climate_draft12.py`, CALCULATED). Draft 13 draws boot, cord and pipes as this page asks, and every limit holds. The tables below keep draft 12's places; these figures changed:

| | On draft 12's places | On draft 13 |
|---|---|---|
| Drain ice-free in the worst draught, lower / upper part, 12 W/m²K | -11.4 / -9.7 °C | -11.4 / -11.1 °C |
| The same in strong wind, 25 W/m²K | -8.0 / -5.7 °C | -8.0 / -6.6 °C |
| Lower tray's coldest floor at -5 °C / at -3 °C in strong wind | 3.1 / 0.2 °C | 3.1 / 0.2 °C: **thin, 0.15 to spare** |
| Foot: sideways moment, the sleeve lifts at 8.6 Nm | 8.3 Nm | 7.6 Nm, because the squeezed ring is 9 high |
| Room left when the foot's nut comes off | 1.5 mm | 1.5 mm, just the limit set |
| Shortest straight pipe between bends | 50 mm | 50 mm |
| Refrigerant pipes, rooms pair / garden's last part | 3.44 / 1.17 m | 3.39 / 1.14 m; weight line kept |

| Asked | Answer |
| --- | --- |
| Boxes over the rear door, 240 mm from the rooms unit's pipe hole | **Yes to drawing and building them there.** The hole itself leaks nothing; a joint can, and each stays about 400 from the boxes. **The gas valves stay shut and no gas is added until every condition of step C5 is met: heavy-gas test passed, SAF-25 accepted in writing (today unmet), second high-voltage test, every alarm and protection tried, gas fans at both units running with the space round them free, wired alarm working.** The heavy-gas test runs with boxes in place |
| Cables beside and under the units | **Yes,** in one piece, without any joint between box and outdoors |
| Lock of the foot's nut | The bent washer drawn has nothing to hold on to. **Glue in the thread and a split pin over the nut** |
| Low nut's strength | Holds: 12.8 kN by its class, at most 9.4 kN on it |
| **Refrigerant joints indoors** | **Screwed ones stay forbidden there (DEC-035).** Garden pair: screwed joint outdoors. Rooms pair: pressed, permanent joint over its leak tray. **Open until a technician and the units' maker agree** |
| Drain of the upper tray | **As drawn its lower end freezes with the outdoor air.** Warm cable along its whole length with a turn at the end, a longer collar at the top |
| Start of the lower tray's cord | **As drawn it costs 1.3 °C at the coldest spot.** Round two sides of the sump instead |
| Refrigerant bends of 30 mm | **Yes, even tighter: 24 and 14 mm, the lever benders' own radius, on bare soft copper cut to length.** Filled sets that ask for 100 mm are out |
| Rooms unit's funnel beside a live frame | **It is indoors and can be cleared from indoors,** with a tube and a syringe, rooms unit off and gas fans running |
| Garden's 25 L tank under a leak fan | **Yes, provisional;** the gas test decides, with the tank in place |
| Garden's floor gap | **Closed along its whole length** |
| Weight | **0.8 kg less** than before |

## 1. Electric boxes and cables

**Where gas can come out.** Copper runs through the wall in one piece, so the hole is no source. Sources indoors are the unit's coil with its soldered bends, over the unit's tray, and any joint behind it. **Joints get a number:** rooms unit at y 480 or less (sun side of its hole, 399 from the box); garden unit outdoors, or, if that fails, at y 1,670 to 1,900 (403 and more). Indoors both stand over their own leak tray. **The coil's end is nearer: the unit's body ends 120 from its box,** so there only tray, fans and the closed box help, and both tests let gas out at that end too.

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
5. **Smoke test with both boxes and all cables in place:** smoke let out at each joint, along the coil **and at the coil's end nearest the box,** unit's fan off, slow and high, louvre in its steepest place, one gas fan dead, all dead. Looked for at the boxes' lid, glands and undersides. Smoke that stands at a seam with the gas fans running: the boxes go to the power bay.
6. **Smoke can only fail the place.** It weighs about what air weighs, R-454B twice as much. So the yes comes from the gas test of SAF-25, with a harmless gas of the same weight let out in a minute at the same places and read at lids, glands and **inside** both boxes, the all-fans-dead case included.

**What this leaves as it was:** SAF-25 is judged with every fan off. The smell of burnt dust, a fire in a box over the way out and the switches themselves are for the electrician and the fire engineer.

## 2. Foot: stud, nut, lock

The load up on a nut is 1.06 kN with one post open; shell's 1.4 kN press down, onto the rubber (1.2 N/mm²).

| Lock | Holds by | |
| --- | --- | --- |
| Bent washer, as drawn | the washer of 40 under it can turn with it | **out** |
| Pair of wedge washers | the same loose washer turns; 2.5 high | out |
| Second low nut | works, but both can walk off | possible |
| **Glue in the thread, and a split pin 2.0 through the stud over the nut** | two different ways; the pin alone keeps nut and unit in place when the glue fails | **chosen** |

- **Nut:** M8, 4 high, stainless class 035: 350 N/mm² ([table](https://media.bossard.com/-/media/bossard-group/website/documents/technical-resources/en/f_021_en.pdf), SOURCED) give 12.8 kN. Tightened with 10 Nm it carries 5 to 8.3 kN by itself, 9.4 with the pull added in full: 1.4 to spare. The stud (A4-70, 450 N/mm²) stands at 228, washer at 171.
- **Sideways** 0.69 kN bend stud and sleeve with 8.3 Nm. At the least tightening the sleeve lifts on one side at 8.6: 4% to spare, on an ASSUMED friction of 0.15 to 0.25. With 0.30 it would lift at about 6.8. The joint still holds then (up to 17 Nm at that friction, 22 at 0.25), the stud bends with it (294 N/mm² of its 450) and tires sooner. **So 10 Nm is a starting figure: the real torque comes from a measured clamping force of 5 to 8 kN, read again after PT-55.** Sleeve: 210 N/mm², up to about 306 on one side; so it is turned from cold-drawn A4 bar, 450 or more, and washer and post plate are cold-rolled sheet of 350 or more, because soft stainless (205) would settle under it.
- **The sleeve gets 2 shorter,** so that each rubber is squeezed by 1. As drawn the squeeze is 0.1, and the foot would rattle as soon as the rubber settles.
- **Glue:** medium strength for the nut ([20 Nm to break loose on M10 steel](https://datasheets.tdx.henkel.com/LOCTITE-243-SG-en_GL.pdf), less on stainless and on a low nut: ASSUMED 5), with activator, a day at room temperature before the road. Strong glue for the stud's 20 mm in the post's plug, so that the nut comes off first. New glue and pin each time. **A paint line from nut to stud's tip** shows any turn (washers may turn with the nut). The pin keeps nut and unit in place, but lets the nut back off by most of a turn, so it saves the unit and loses the clamp: look at the lines after each drive.
- **Room:** stud's tip at 33.5 over the post, housing at 39. Pin out, nut off with 1.5 to spare, unit up. A flat 13 mm wrench comes in from the unit's front or rear, 30 from its edge: try it on the real foot.
- The shaker trial PT-55 runs with this joint; before it the house travels without the units.

## 3. Upper tray's drain, and the lower tray's cord

The pipe from the upper tray into the lower one is the upper tray's only drain. It is open at both ends, so outdoor air moves in it: up by its own warmth at 0.2 to 0.4 m/s, or down with wind (to 1 m/s, ASSUMED). The sum now runs from the open end (z 298) up to the tray's sheet (z 924), with air both ways and the sheet's own warmth from the tray's model.

| 0 °C held down to, worst way of the air | Lower end, moving air / strong wind | Top, z 850 to 924 |
| --- | --- | --- |
| **As drawn** | **0 / 0 °C: first ice here** | -6.7 / -3.9 °C |
| This page's first state (cable cold above z 870) | -11.4 / -8.0 °C | **-2.6 / -1.8 °C: a plug of ice there spills the tray near the steps.** Found by the second reader |
| **New** | **-11.4 / -8.0 °C** | **-9.7 / -5.7 °C** |
| Trays' own limit, for comparison | -8.4 / -3.0 °C | the same |

The sleeve counts as a loose body with 0.5 of still air to the pipe. So on paper the drain outlasts the trays. **The cold test puts one thermometer on the lower end and one at z 850.** With the cable dead the pipe freezes at any frost; the upper tray then holds water for 4 to 12 hours, and the contact 5 under its notch calls.

**New:** boot, sleeve and cable slide up 20 as one piece on the pipe, both clips opened, when the lower tray comes out.

| | Drawn | New |
| --- | --- | --- |
| Boot z | 325 to 885 | **310 to 884** |
| Thin cable, 10 W/m | 374 to the tray, beside the pipe | **317 to the tray's sheet at 924, warm all the way,** under aluminium tape; at its lower end **one turn round the sleeve, z 317 to 323,** 20 from the pipe's middle (the maker has to allow that bend) |
| **Upper tray's collar in the pipe** | 14 long, to z 911 | **85 long, to z 840:** the tray's own warmth reaches down into the pipe |
| **Slot in the boot's upper end** | none | **12 wide, z 844 to 884, on the side away from the wall, with a loose foam plug.** The cable lies in it with 25 of slack and bulges out when the boot is up: between boot and tray only 1 mm is left then. It counts as no heat |
| Sleeve | plastic, 36 across, z 298 to 352 | **aluminium, 33 inside, wall 1, z 298 to 372, taped to the boot.** At 40 K more the plastic pipe grows by about 0.23 (from memory), 1.0 is free; tried warm before it is built in |
| Over the boot | 20 of bare pipe | **soft split foam ring z 884 to 905, comes out first** |

It clears the lower tray's rim and foam (304 to 306 there) by 4. The sleeve is metal beside a cable: the cable's earthed braid and its 5 mA switch stay the protection. To lift the upper tray off the pipe takes 85 of height now: the unit is off then, and the posts come out first.

**Lower tray's cord.** The draft starts it at y 1,880, beside the sump. The coldest spot of the floor then stands at 1.8 °C instead of 3.1 at -5 °C, and at -0.6 at -3 °C in strong wind, where the page promised no ice. **New start: (4,869 / 1,831), (4,869 / 1,875), (4,843 / 1,875), then (4,843 / 2,078) as before.** It touches two sides of the sump: 3.1 and 0.2 °C again, sump itself 5 or more. 3.34 m, 90 W; both trays with tails at most 185 W, wiring drew 186. Its two new corners have a radius of 13 at most: the cord's maker has to allow that.

## 4. Refrigerant pipes: joints, bends, the garden pair's loop

**Which rule holds.** [DEC-035](../../decisions/DEC-035.md) puts pipe joints outdoors, and build guide and plan allow only permanent joints indoors. This page's first state asked for flared, screwed joints indoors and named neither: that was wrong. **DEC-035 and the guide stand. Whatever can be unscrewed stays outdoors.**

| Joint | Leak indoors | Way out | |
| --- | --- | --- | --- |
| Screwed, behind the indoor unit | the likeliest place of all, on a house that shakes | far | **forbidden** |
| **Screwed, outdoors, right behind the wall, on the unit's own pipe ends** | the unit's coil only | garden pair: 557 beside the rear door's opening. Rooms pair: its hole lies beside the door | **garden pair** |
| **Pressed, permanent, indoors over the leak tray** ([RLS](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/RLS-RPCP025-Brochure.pdf): 1/4 and 3/8 in, soft copper, R-454B, UL 207 and ISO 14903, "permanent"; SOURCED) | possible, caught by the tray | far | **rooms pair** |
| Brazed, indoors | possible | far | second choice: a flame on a finished wall |

- **OPEN until a certified technician and the units' maker agree, and marked so on every drawing.** To press, the unit's flared end is cut off, and that may end its guarantee. **The garden unit's own pipe ends** go out through the hole and turn down once, 90°, about 80 outside the wall; the technician bends them there with the same bender, if the maker allows it. They have to reach about 300 to 360 beyond the wall's inner face for a joint at z 1,990 to 1,930. If they are shorter, that pair is pressed indoors as well.
- **A leak at the outdoor joint falls on the outdoor units and their trays,** whose drain runs through the kitchen to the dirty tank in a closed pipe. Same open question as in [meltwater.md](meltwater.md), for the technician.
- **Another open point: the wall itself.** DEC-035 asks for one glued tube and a two-half seal for each pipe; draft 12 draws one hole of 80 x 80 filled with foam. The two still have to be brought together (CAD, shell, technician).

**Bends.** The filled set's [manual](https://hvacdirect.com/media/pdf/Infinity-DIYC-LS-R454B-im-en-01-080725.pdf) wants 100 mm and three bends.

| Way | Room | |
| --- | --- | --- |
| Filled set, bends of 100 | on the rooms' way bends would overlap by 71; behind the indoor unit there are perhaps 45 to 60 of depth | **no room** |
| **Plain soft copper cut to length, bent with a lever bender** | bends of 24 and 14 | **chosen** |
| Formed elbows, soldered | fits; two joints an elbow, some over the rear door | out |
| Filled set, other holes | new holes in a glued wall; still no room indoors | out |

- **Bender's own radius:** 24 mm for 3/8 in ([15/16 in](https://factorysupplyoutlet.com/imperial-stride-tool-364-fha-lever-type-tube-benders-3-8-in-o-d)) and 14 for 1/4 in ([9/16 in, annealed copper](https://www.pelicansalessupply.com/products/imperial-stride-tool-364-fha-lever-type-tube-bender-9-16-in-radius-1-4-in-od)), SOURCED. Such a tool makes its own radius only. The 100 is a rule for bending by hand, with foam on, a pipe that already holds gas.
- **Straight pipe between two bends, each pipe by itself:** draft 12's rooms pair kept 34 on its first outdoor leg. The corner moves to (4,838 / 650 / 2,012): **now 50 at least;** the garden pair 60 on its last leg, 70 and more before it. The tool's shortest leg is still to be read from its sheet (25 to 35 ASSUMED).
- **The garden's coil becomes one long loop.** Draft 12's coil lay off its own pipe's way, and a round coil of 1.75 turns, this page's second state, ran through its own pipe at the joint (found by the third reader). New: out of the hole to x 4,894, down at y 2,020, a quarter turn of 111 radius, 230 straight toward the door, a half turn that comes 28 nearer to the wall, back over the top to y 2,249 and down to the valves as before. It crosses its own way in once, 28 behind it, foam to foam 0.5 mm: **a clip or spacer goes there, and where it passes the rooms pair,** because the house shakes. Its foam ends 77 beside the rear door's opening, one piece there. 2.66 m as drawn, 3.06 with the loose loop; a sister unit's maker asks for 3. The rooms pair has six bends outdoors and one indoors.
- **Tried in the house's 3D model** (`sim/moisture/climate_draft12_fit.py`, pipes in their foam with sharp corners): 2,000 parts of the house and 58 new ones of the garden, and each pair against itself: **0 overlaps** but for those on purpose (pipe ends inside the valves' cover, the ring on its pipe).
- **Order:** bends outdoors on the bench, bare; foam on, the last 300 at the indoor end left bare; pair through the hole from outside; rooms pair: last bend indoors in place, unit off the wall, then pressed; garden pair: unit's own ends out through the hole, bent down once, screwed there; nitrogen test, vacuum. **STOP.** **The gas valves stay shut and no gas is added until every condition of step C5 is met: heavy-gas test passed, SAF-25 accepted in writing (today unmet), second high-voltage test, every alarm and protection tried, gas fans at both units running with the space round them free, wired alarm working.** All of it by the certified technician.
- **Behind the rooms unit** the bend needs about 60 of depth with thin foam, and the press tool room of its own: the first thing to measure on the real unit, and to try with a dummy wall.
- **Buying rule:** a unit whose maker allows cut pipes, bends made with a tool and pressed joints. **The example so far belongs to a family with filled sets,** so its maker has to say yes or another model takes its place. Recorded in [DEC-075](../../decisions/DEC-075.md).

## 5. The rooms unit's funnel beside a live frame

**The funnel stands indoors,** in the water bay (4,440 / 110, rim z 150), and so does the flap under it. Under the floor the water falls through open air into the hose. A blocked hose therefore spills under the house and leaves the funnel free. **What fills the funnel is the flap or the short stub, and both are reached from above.**

- **Reach, by plumbing's drawing:** with the bay's front open, a tube or two flat fingers pass under the pump to the rim. Funnel and flap are two push-in pieces that lift out one after the other, **if the flap is at most 82 tall; 3 mm are to spare.** A whole hand is too thick. So the tube comes first, the flap second, and a mock-up decides both.
- **Tool:** a soft tube 8 mm, 0.9 m, and a syringe of 100 mL, hung in the water bay. Push first: a tube's end in the stub opens a stuck flap at about 20 mbar (ASSUMED). Then suck the rest into a cup.
- **Sucking alone helps for 5 to 16 minutes** (0.09 L, 1.06 to 0.33 L an hour). The flap has to open; else it is lifted out.
- **The place is under the rooms unit's leak tray.** The standing rule holds here: **rooms unit off, its gas fans seen running, no gas alarm, no flame.** A placard says so beside the tool.
- **Beside a live frame** all metal indoors has the frame's voltage as long as every part is still joined to it; after a slide or with a broken earth wire that can fail. So: dry hands, and only the plastic tube, funnel and flap are touched. The way to the ground is a thread of water behind an open drop: in a full hose of 1.2 m about 0.3 MΩ for tap water, 0.08 for dirty water, less than 2 mA at 120 V (CALCULATED). **Hose, stub's end and steps stay untouched.** The text goes live only after the electrician has agreed.
- **Nothing presses:** heating goes on with a full funnel, and the garden unit cools on. Clearing it matters when it is hot and the garden unit rests too, because its rear tank is emptied outdoors.
- **For the control program:** beside a live frame, strong wind or ice, say this for the rooms unit in place of holding it back: **"Rooms unit's funnel is full. Switch that unit off at the screen, see its gas fans turn, then clear it from inside, at the water bay, with tube and syringe. Touch no metal. Stay away from the hose outside."** At fire, gas or a call to leave it stays held back. The rear tank's text stays held back in all of them.

## 6. The garden's 25 L tank under a leak fan, and the floor gap

**Tank: yes, provisional.** Its lid (z 1,613) lies 257 below the first of the rooms unit's four leak fans, 1.8 times the fan's width.

| | |
| --- | --- |
| Air of that fan | the ring between fan and lid is 7 times the fan's own opening; loss 0.4 to 1.2 Pa of the 20 it can press (CALCULATED, 0.1 to 0.3 velocity heads ASSUMED): within 6% of one fan |
| Leak, fans running | the stream turns sideways over the lid, at the height of a face, instead of falling to the floor. If half of it went straight back into the tray: **47% of the burnable limit in the middle instead of 41; 67 with one fan dead instead of 56.** This counts on an even share among the fans; if one fan gets all the gas, its stream can burn ([newer page](rear-wall-leak.md), section 7) |
| All fans dead | the gas falls 257 instead of 870 before it meets something: **about 2.5 times the burnable limit on the lid if four holes share it, 4.3 times from one place, which is the figure that counts** ([newer page](rear-wall-leak.md), section 7). **Pump P-501, lamp and valve are off then:** wiring draws them on KSPK1 and KSPK2, which want proven air (lines 440 and 910); to be tried |
| Person at the screen | the rule stays: a service place only, unit off, gas fans seen running |

Conditions: P-501, UV-501 and XV-104 on KSPK1 and KSPK2, as wiring now draws them, tried before the gas test; the gas test reads on the lid, at P-501, at XV-104 and at a face in front of the machine, tank in place, also with all fans dead, and with the gas let out over each fan in turn and the tray leaning 3°; the space between fan and lid stays empty; that fan's own air contact is tried with the tank there. **Over 75% anywhere with the fans running, and the tank goes under the stairs** or gets a sloping lid that turns the stream to the wall. **That 75% decides the tank's place only; it is no pass for SAF-25, whose limit is 25% with every fan off.** After any leak the tank is emptied and rinsed. SAF-25 stays unmet.

**Floor gap: closed, along the whole front.** All sums of climate's count it as closed, and the [garden front's page](../gate-2/garden-front.md) closed it; the drawing left it open ahead of x 2,600. The garden's tray closes 100 of its 130 mm there; 30 stayed open over 0.94 m, about 280 cm². Heavy gas from the rooms runs along the floor, so **the tray's front angle rises from 100 to 130, x 1,656 to 2,600, and meets the covers with a soft strip.** The air the garden needs comes through the slot at z 612 (727 cm² free, 430 are the least). The price stays: gas that does get in has no low way out; the sensor at the garden's floor is there for that.

## 7. Smaller points of draft 12

- **Garden flap 0.47 mm deeper in its lip:** fine. The lip is 7 high and pressed by 2.
- **Fan box's strip bears on 2 mm at x 1,605:** too little. At least 8 are asked: a wider strip or a folded edge there.
- **Drain of the rooms unit:** done by plumbing's dry flap.

## 8. Weight

| Against the weight list and draft 12 | kg |
| --- | --- |
| Copper cut to length, 7.1 m (garden 2.65, rooms 3.45, two loose loops of 0.4, 0.2 indoors), in place of two filled sets, 9.8 m (0.39 kg/m, CALCULATED) | -1.03 |
| Two pressed couplings | +0.05 |
| Eight bent washers out | -0.02 |
| Eight split pins, longer studs | +0.02 |
| Aluminium sleeve for the plastic one | +0.01 |
| Longer collar | +0.01 |
| Boot's foam, 57 of cable and one turn, soft ring | +0.02 |
| Lower cord 0.07 m longer | +0.01 |
| Tube and syringe | +0.08 |
| Garden tray's front angle 30 higher over 0.94 m, with strip | +0.07 |
| **Together** | **-0.78** |

The list's line of 6 kg for pipes was a guess that covered both filled sets ([tray-fit.md](tray-fit.md), section 7), so 1.03 of it is a saving against a guess. **Likely sum, before the entry steps: 5,669.8 with plumbing's newest state, -0.78 here, +0.02 garden: 5,669.1 of 5,670.** Wiring's open 0.4 kg of cables to the trays would make it 5,669.5. Up to 3.5 kg more are probably booked twice; they stay in until the parts are weighed.

## 9. For the others

- **CAD:** `climate_draft12.yaml`: boot with slot, sleeve, ring, collar, cable, cord's start; ways of both pipe pairs with the garden's loop; joints, marked open; foot joint (sleeve 2 shorter, pin, longer stud, bent washer out, unit 1 lower); fan box's strip; floor gap; tube and syringe.
- **Wiring:** yes to `rear_boxes.yaml` with the conditions of section 1; no splice over the trays; cables in one piece. P-501, UV-501 and XV-104 go on KSPK1 and KSPK2. The tail is warm up to the tray's sheet; both trays together at most 185 W, 186 drawn.
- **Garden:** yes to the tank with the conditions of section 6; front angle 130 high.
- **Control program:** the text in section 5.
- **Plumbing:** the reach and a flap of 82 at most, by mock-up.
- **Shell:** stud glued in the plug; washer and sleeve as in section 2; wall holes against DEC-035.
- **Build guide and plan (steps C6, C2, C5):** they stand. To add: the garden's joint outdoors at y 2,020, the rooms' pressed joint at y 480 or less, both open; smoke and gas also at the coil's end; the tank in place for the gas test.
- **Shared numbers:** -0.78 kg; buying rule for units that may be cut and pressed.
- **Technician and maker:** joints, cut pipes, bends of 24 and 14, depth behind the unit, length of the unit's own pipe ends, wall holes.

## 10. Readers

First fresh reader (Claude): twelve findings, worked in. Second: "not yet", seven findings; the worst were the screwed joints indoors against DEC-035 and the cold top of the upper tray's drain. Third, on those mends: "not yet", seven findings, worked in; the worst were a stop before the gas valves that named only one of step C5's conditions, and a coil that ran through its own pipe. Fourth, on the third's mends: geometry, sums and weight right; three texts mended since (free space round the fans in the stop, the loop's direction, one line of the inspection plan), read by their author only. The run against the whole house model is the author's.
