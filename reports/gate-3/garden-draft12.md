# Garden after house draft 12: feed tank, floor tray, spout, trays, floor

> **SECOND VERSION OF THE FEED TANK'S STAND, 2026-12-28 ([DEC-079](../../decisions/DEC-079.md)), on main c2ab1f71.** The first one, on two posts, stood in the way of plumbing's newest pipes: its 3D check said FAIL, 3 overlaps, on the joined design. The PASS this page gave before counted 109 older pieces of plumbing. The tank now hangs on two walls, nothing of the stand lies below z 872, and lamp, valves and drain have new places. Floor tray, liners, floor plates and trays stand as written.

2026-12-27, floor plan 5, on `gate3/climate-draft12` 5734a516 (house draft 12, newest plumbing, wiring, climate). Design stage: CALCULATED from mostly ASSUMED sizes and tried in the house's own 3D model; water, shaking and hands come next. `python garden/feed_tank.py` gives every number, `python garden/feed_tank_fit.py` repeats the try (needs build123d), `python garden/floor_points.py` the floor. Where it differs it counts before [the garden's open points](garden-open-points.md) and plumbing's proposal for the small tank. CAD files, plan and `params/th01.yaml` are as they were. **Climate has answered since ([its page](climate-draft12.md), section 6): yes to the tank under the fan, provisional, with conditions; the floor gap is closed, so the tray's front angle rises from 100 to 130; likely sum 5,669.1.**

**Result:**

1. **Proposed place for the 25 L tank: the rear corner on the sun side,** upright, above the water pumps and beside the dosing machine it feeds ([DEC-076](../../decisions/DEC-076.md)). Mixer, hot valves and coil get the whole place over the water heater. Stairs and rear door stay clear. The tank hangs on the sun wall and the rear wall; the floor below stays free for the drinking pump.
2. **The garden's floor gets its tray:** one welded sheet with a rim of 100 mm. It holds 60 L with the house 1° out of level and 46 L at 3%; 45 are asked. A leak tape in it stops pumps and valves.
3. **The root tray's spout** gets a lip folded straight down, and the floor tray reaches 45 mm further than the spout. **The catch tray** ends 12 mm past the rinse bag. **The root tray** moves 3 mm to the rear: 4.4 mm of room at both ends in place of 1.4 at one.
4. **The floor holds with the thinner plates:** 5.5 kN at the hardest pair, 6.3 allowed.
5. **Weight: 0.25 kg less** than before the garden's round: 3.59 kg in, 3.84 out for certain. Against the shared list of revision 29 (3.86 for this line) it is 0.27 less; shell's plates inside the walls come on top. About 2.3 kg more go out if the weight list held the two drains that leave.

**Conditions:** climate agrees to the tank's lid 255 mm under one of its four leak fans (smoke and gas test with the tank in place), a shutdown by gas is wired for its pump, lamp and valve, and the reach in that corner is tried with a cardboard mock-up.

Measure: x from the front wall, y from the sun wall, z over the lower floor, mm.

**Tried in the house's 3D model:** joined with plumbing's newest branch (c4c540ad): 1,891 parts of the house, 134 pieces of plumbing, 73 pieces of ours: **PASS, 0 overlaps; all eight ways for hands and parts free.** Plumbing's own check on the same state, without our tank: PASS, 0 overlaps. Both know house draft 12 only.

## 1. The 25 L tank

It is the garden's feed tank, T-501: drinking water falls into it through open air, a pump takes it to the dosing machine. A delivery of 20 L draws 22.5, and about 0.7 L at the bottom stay out of the pump's reach. So 24 L have to stand in it before a delivery begins (23 before; for the control program).

| Place | Litres to the brim, 24 needed with room above | For | Against |
| --- | --- | --- | --- |
| Upright against the front wall under the stairs (plumbing's proposal), x 10 to 223 | about 27, outline fits | Low, beside the mixer and coil | About 8.5 m of pipe over the aisle to the machine, which no drawing or list holds yet; its drain D8 ends under the coil; no way for its overflow |
| Flat under the lowest step, x 697 to 969 | 24, outline fits | Low, no legs | No room above a full batch |
| Under the dosing machine, beside the can | 18, outline fits | Short pipe | Too small |
| No tank, pump straight from the drinking tank | none | About 5 kg less | One open drop fewer between garden and drinking water, and a torn hose could lose 165 L instead of 25 |
| **Rear corner above the water pumps** | **27.4, outline fits** | Machine 0.2 m away, drinking water pipe beside it, an open drain below it; 5.6 kg less on the hitch | 29 kg hang 1 m high when full, on plates built into two walls; lid blown on by a leak fan; pump and lamp near the rooms unit's gas; poor reach |

| Part | Place, mm |
| --- | --- |
| **Tank,** polyethylene 5 mm, opaque, warm white, loose lid of 3 | x 4,423 to 4,633, y 6 to 226, z 955 to 1,612; 3.1 kg empty |
| Spill pan, aluminium 1 mm, rim 30 | x 4,419 to 4,635, y 5 to 227, z 922 to 954 |
| **Stand:** ledge on the sun wall, angle 25 x 13 x 3, four bolts | x 4,419 to 4,635, y 1 to 14, z 897 to 922 |
| Front rail, square tube 20 x 1.5, welded to a plate 40 x 80 x 3 on the rear wall | x 4,419 to 4,673, y 221 to 241, z 902 to 922; plate y 211 to 251, z 872 to 952, bolts at y 231, z 887 and 937 |
| Flat tie 20 x 2 on edge from the rail's free end up to the sun wall, with a tab there | (4,417, 231, 912) to (4,417, 6, 1,250); tab x 4,417 to 4,437, z 1,210 to 1,290, bolts at x 4,427, z 1,225 and 1,275 |
| Flat strut 20 x 3 from the ledge's end to the rail's end, takes the tie's push | x 4,416 to 4,419, y 1 to 241, z 902 to 922 |
| Three straps, screwed to the sun wall behind the tank with flat heads, buckle in front | z 1,020, 1,160, 1,350; screws at x 4,445 and 4,610 |
| Overflow: standpipe 22 outside, 19 inside, at 4,440/101, insect screen at its top | edge at z 1,579, down through sealed collars in tank and pan |
| Down pipe, 22 outside | (4,431, 101, 922), (4,431, 101, 548), (4,470, 101, 536), dry flap, (4,470, 101, 446), (4,515, 101, 400), (4,515, 101, 210), (4,515, 122, 180), (4,515, 122, 112), (4,556, 122, 88), (4,556, 122, -60): through the frost drains' hole of 60, ends below their mouths; plumbing finds the hole large enough |
| Dry flap in it, against cold air and insects | x 4,448 to 4,492, y 79 to 123, z 450 to 530 |
| Hand valve HV-106, 12 bore, empties the tank | under a collar at 4,431/150, z 834 to 876; joins the down pipe at z 795, as does the pan's own outlet of 12 |
| Hand valve HV-107, empties feed line, filter and lamp | x 4,330 to 4,356, y 85 to 111, z 845 to 887; from the feed line at z 915, on by (4,343, 98, 832) and (4,343, 150, 826) to HV-106's tail at (4,431, 150, 812) |
| End switch in front of each valve, both in series on wire HV6, "shut" only with the handle fully shut | x 4,420 to 4,442, y 166 to 188, z 840 to 870; x 4,332 to 4,354, y 114 to 134, z 852 to 882 |
| Top-up branch, 13 outside, falls 8 mm back to the cold riser | (4,400, 20, 1,684), (4,540, 20, 1,692), (4,540, 80, 1,692), mouth at z 1,640, **28 above the rim** |
| On it: hand valve HV-105, then valve XV-104 | x 4,422 to 4,457, y 4 to 36, z 1,670 to 1,720; x 4,462 to 4,517, y 4 to 44, z 1,665 to 1,725 |
| Suction line, 13 outside, flat strainer 8 above the tank's floor | (4,520, 180) up through the lid to z 1,650, then level: (4,306, 180), (4,306, 106) |
| Pump P-501 | x 4,225 to 4,305, y 5 to 105, z 1,580 to 1,760: **over the water** |
| Air inlet valve VB-501 at the top of the feed line | x 4,320 to 4,370, y 15 to 65, z 1,710 to 1,770 |
| Filter F-501; lamp UV-501 straight under it | x 4,308 to 4,378, y 5 to 80, z 1,290 to 1,490; x 4,313 to 4,373, y 5 to 65, z 1,040 to 1,220 |
| Feed line, 16 outside, falls all the way from VB-501 | pump (4,306, 40, 1,700), (4,343, 40, 1,700), filter, lamp, (4,343, 40, 881), the machine's shut-off valve |

- **What carries it:** 29.1 kg full, half on the ledge, half on the front rail. At 3 g with factor 1.5: rail 32 MPa, tie 386 N and 15 MPa, strut 214 N of the 532 at which it buckles, 321 N on each of the ledge's bolts with two of four working, 321 N on the plate at the rear wall; the pan 74 MPa by a rough formula. **The inner skin holds no insert by itself: shell sizes a plate behind the skin at each place (DEC-083).** Straps only hold it against tipping. It rides empty.
- **With the tie gone** and the tank parked and full, rail and rear plate would have to carry 18 Nm alone; shell checks that. Pan and ledge help, uncounted.
- **What stays free for hands and parts,** checked in the 3D try (`FREE` in `feed_tank.py`): the way to the rooms unit's funnel; drinking pump, drinking water filter and pressure tank come out forward; a hand to HV-106 and HV-107; filter F-501 comes out forward; plumbing's tank vent at 4,394/104.
- **Levels:** a batch may begin at 24 L (z 1,531), top-up stops at 25 (z 1,555), overflow at 26 (z 1,579), rim 27.4. The gap between 24 and 25 L is 24 mm of height, so both floats need to repeat within 5 mm.
- **The leaf tank's fill limits hold.** The feed tank keeps its 25 L, a delivery stays at 20: leaves are filled from 18.9 to 38.9 L with their pump at rest, second float 39.9, overflow 41.3. Sun wall 40 and roots 30.5 L stay too.
- **Top-up valve stuck open:** 6.7 L a minute come, the overflow carries them with 22 mm of water over its edge, 33 are free.
- **A torn hose loses only what the pump sends,** 5 L a minute until the tape stops it. The pump stands over the water, the suction line only climbs, and the air inlet valve breaks the siphon behind the pump.
- **The pump lifts the water 0.7 m** and the machine waits 8 s for flow. The suction line holds 0.08 L; a diaphragm pump at half its flow on air fills it in about 2 s (ASSUMED). So the foot valve is out, and the line empties itself once the pump's plug lets air in. **A bench trial shows that the pump primes in time after days of rest;** if it misses, a foot valve with a lifting cord comes back.
- **A split tank** leaks into its pan and on down the pipe outdoors. The house then loses drinking water unseen: the control program calls when the top-up runs twice without a delivery.
- **Frost, one stop for one person, about 0.65 minutes** (plumbing's count): open HV-106, open HV-107, undo the plug of P-501. The tank empties in about 3 minutes through the hole in the floor; filter, lamp and feed line fall empty with air from VB-501. **The dry flap keeps cold air out; a flap stuck shut fills the down pipe, then the pan, and shows on the water bay's leak tape.** Top-up branch and HV-105 are in plumbing's list.
- **Walls:** the 210 mm wide sides bulge about 2 mm at first and 4 after years if the straps carry half (ASSUMED); without that twice as much, and 5 mm are free toward the tie, 3 toward the inside corner angle. **A filled trial decides.**
- **Ways out:** 459 mm from the stand to the rear door's opening. Under the stairs nothing of the garden is left. The climb from the bed keeps its 508 mm.
- **Person at the machine's screen:** the stand is 21 mm deeper than the cabinet beside it. Pump and filter hang above the machine's top (z 1,255), at most 105 deep; the lamp hangs behind its rear end, 65 deep.
- **Climate has the last word.** The lid lies 255 mm (257 when climate said its provisional yes) below the first of the rooms unit's four leak fans and covers most of its stream. That air then turns sideways over the lid instead of falling to the floor. Says climate no, the tank goes under the stairs as plumbing proposed, and the line over the aisle has to be designed.
- **Refrigerant, to be wired:** P-501, UV-501 and XV-104 go through KSPK1 and KSPK2, the contacts that switch off machines that spark. The switch of HV-106 and the floats carry signal current only. Parts are sealed and without brushes, joints stay clear of the pan. **The gas test reads at P-501, at XV-104 and at a face in front of the machine, also with all leak fans dead.** SAF-25 stays unmet.
- **Line 910 and P-501's wire pass the water bay's leak tape and the garden's.**

## 2. Floor tray with leak tape

| Ways | Against |
| --- | --- |
| Loose pan under everything | Rack, drinking tank and glass front are bolted to the floor through it |
| Tub round the three tanks | Walls of 390 mm for 45 L, and spout, hose and drinking tank stay outside |
| Rim of 35 mm, as climate once named | 30 L on a level floor |
| **Sheet on the whole garden floor, rim 100** | Every bolt goes through the sheet and needs a seal |

- **Sheet of polyethylene 0.75 mm, welded in one piece, 1.09 m²:** x 1,603 to 3,150, y 2 to 801; between the glass front's foot angles, **x 1,655 to 3,095, on to y 846,** round the middle foot, with short returns at both ends; cut back at the wheel cover (x from 2,292, y from 253). Along the sun wall it steps over the floor's inside angle (y 0 to 40, 2 mm thick, x to 2,293).
- **Rim 100 high all round,** in front held by an angle of 0.8 mm from x 1,655 to 2,600; behind that the cover of the floor gap holds it. The rim also keeps heavy gas on its side.
- **At each of about 20 bolts** a hole of 20 with a metal washer 0.75 thick inside, so that metal carries the foot; on it a soft ring 40 outside, 2 thick, pressed by a second washer. Feet stand 0.75 mm higher than drawn. **The whole tray stands filled to 80 mm for 24 hours before the tanks go in.**
- **The drinking tank's two drains** (2,440/660 and 2,440/480) pass in welded sleeves as high as the rim.
- **It holds 78 L on a level floor, 60 L at 1°, 50 L at 1.5° and 46 L at 3% of lean,** the garden tanks standing in it. The largest single loss is a full tank of 41 L. **With the floor sensor failed as well, one more batch makes 61 L** ([interfaces](garden-interfaces.md)): that fits on a floor within about 0.9°, beyond that the rest runs over the rim.
- **Overflows 3541 to 3543 end at z 115** instead of 60, above the water of a full tray; so does hose 3560.
- **Leak tape, 3 m,** flat on the sheet: (1,610, 795) to (1,610, 46) to (2,285, 46); (1,660, 838) to (3,090, 838); (3,142, 260) to (3,142, 790). At any lean one of them lies in or beside the lowest corner; the strip over the floor's angle stands 2 mm higher. A cut tape counts as wet. It stands in the common wire of all loop pumps and feed valves, P-501 and XV-104. **No loop runs before that is built and tried.**
- **The garden's floor drain D5 goes,** with its hand valve, trap, backwater valve, the hole at 4,192/546 and its passage through side wall 1. It lay at 2% of fall, at 1° of lean 0.25%, and was one more way for smell and refrigerant.
- **Emptying it: a hand pump with a flat foot and a hose of 5 m to the kitchen sink** (0.5 kg, ASSUMED), because the wet tape holds every garden pump off. First read the rear dirty tank: it holds 61 to 63 L and needs the room. The last litres go with a sponge, then the sink is rinsed. **Water with acid in it follows the acid card and stays out of the sink.**

## 3. Root tray, spout, catch tray

- **Spout.** At 3 L a minute water leaves the notch at 0.18 m/s and would fly about 9 mm: onto the front's lower beam. **The lip is folded straight down, x 2,128 to 2,208, y 802 to 803, z 600 to 535,** between front rail (y 800) and beam (y 806). The film on it is 0.6 mm thick. What still reaches the beam drips off its underside, and the floor tray lies below both, to y 846. The sliding leaf keeps its 1 mm.
- **Root tray 3 mm to the rear,** x 2,126 to 3,101: pan, liner, flat bar, ribs, eight packers, baskets, hold-down bars and both outlets. Then 4.4 mm to the leaf tray and 4.4 to the rack's rear uprights, drawn sizes. Two soft pads of 3 mm at each end, at y 80 and 700, keep the pans apart on the road.
- **Catch tray x 2,775 to 3,122:** 15 and 12 mm past the bag. Hose 16 inside, 19 outside, 10 mm clear of it: (3,084, 549, 1,630), (3,142, 560, 1,600), (3,142, 560, 500), (3,128, 560, 440), down to z 115, so that it ends inside the floor tray. 3.7 L, 0.5 kg with the hose, summed.

**What holds rinse bag and catch tray:** the interior thread's bar over the garden window, one end on the sun wall, the other in a shoe on the garden front's upper rail (`reports/gate-2/plan-5-places.md`, branch gate2/plan-5-places). **Yes from the garden, with conditions:**

- **The front goes from 1.71 to 1.66 times to yield, 1.5 asked.** Our two runs of the frame gave 1.71 with 7.3 kg on the rail and 1.55 with 13.7; 1.9 kg more lie between them (CALCULATED by a straight line, the frame still to be run again). The front post's floor bolt pulls about 0.1 kN more: the hardest pair in the floor comes to about 5.6 of 6.3 kN. Full, only when parked, the rail carries 155 N.
- **That uses up what the rail may take on the road:** the next thing hung on it needs a new run. Bag empty and strapped up, as the interior thread asks.
- **The way is free past our parts in the model:** the vines' top rail lies 7 above the bar, the lift-out panel's channel 5 ahead of its end. Strings and the lamps' rods keep clear of x 2,900 to 3,000.
- Until the front has been weighed, 1.66 is a figure on paper: a front 6 kg heavier on its rail would use up the rest.

**Where the caught rinse water goes.** It may hold the whole bottle: 1 L of 1 N acid, 1 mole. The folding tub of 36 L catches the 22.5 L. It follows the same rule as the [can for rejected plant food](dosing-rejects.md): **only at pH 7 or more, by hand, into the rear dirty tank.**

1. **The person comes first:** rinse for 15 minutes, get medical help. The tub can wait. Everybody else stays off, window open or fan on.
2. Goggles and gloves on. **120 g of baking soda, dissolved in half a litre of water, slowly into the tub.** The whole bottle needs 84 g. Up to 24 L of carbon dioxide come out: face away, air moving.
3. Stir, wait an hour, stir, dip a clear cup, test with a strip. **Under 7: once more 120 g and an hour. Under 7 again: it stays in the tub, lid of the bottle shut, and nobody pours it anywhere;** then it goes into closed cans for a collection point for chemicals.
4. **7 or more:** read the rear dirty tank, 25 L have to be free. Pump it with the hand pump of section 2 through the capped funnel beside the dosing machine, 1.4 m away. Close the cap. Rinse tub and pump with clean water, the same way.
5. While the tub stands full, the bottle stays shut and the machine off.

The soda goes in after the rinse, so nobody rinses in soda water. **Still to be tried: bar, tub, blind walk, 15 minutes of water from a 22.5 L bag (1.5 L a minute), and these steps with thinned acid. Until then acid aboard is forbidden (SAF-46).**

## 4. Floor under the garden

[The floor page](floor-under-garden.md) and its drawing now have plates of 6, 6 and 4 mm, 25.4 kg with bushes and the strip of stronger foam. Limits from [shell](../gate-2/shell-rear-units.md): 6.3 kN for a near pair, 7.3 for a group (every pull at once uses 0.89 of what shell allows, the hardest group is 6.55).

| Hardest | kN | Allowed |
| --- | --- | --- |
| Front post and tank ring, 86 mm apart | 5.5 | 6.3 |
| Rear post and dosing machine's foot, 116 mm | 5.1 | 6.3 |
| Garden foot, narrow tank, long tank, drinking tank | 6.55 | 7.3 |

Plate 3 needs its drain hole no longer; a plate already drawn with it holds as well.

## 5. Weight

| In | kg |
| --- | --- |
| Floor tray: sheet | 1.10 |
| Its front angle | 0.23 |
| Seals at the bolts, two sleeves | 0.35 |
| Hand pump with flat foot and hose | 0.50 |
| Feed tank's stand: rail, plate, ledge, strut, tie, seven bolts | 0.40 |
| Three straps, six screws | 0.22 |
| Down pipe, overflow, collars | 0.25 |
| Dry flap, insect screen | 0.08 |
| Suction and feed line, air inlet valve, HV-107, plug | 0.42 |
| Root tray's lip, four pads | 0.04 |
| **Together** | **3.59** |

| Out for certain, from lines the garden summed itself | kg |
| --- | --- |
| Rack: the trays' and gutter's plastic liners 1.0 mm instead of 1.6, with the list's 12% ([rack](garden-rack.md), 98.45 before) | 2.63 |
| Covers before the garden tanks 0.6 mm instead of 1 | 0.69 |
| Catch tray with hose, summed, in place of "about 1" | 0.52 |
| **Together** | **3.84** |

**Difference -0.25 kg;** the first stand gave +0.02. Metal and sheet CALCULATED, small parts ASSUMED. The liners lie in metal pans and carry nothing by themselves; a supplier of food-contact sheet of 1.0 mm still has to be found.

**Likely out as well, 2.31 kg:** the garden drain D5 (1.7 m of heavy pipe 1.11; valve, trap and backwater valve 0.70) and the small tank's drain D8 (0.50). The water list has one line of 11 kg for all drains and traps, and what stands behind it is unnamed. Likewise 1.40 for two posts under the small tank. Shared numbers decides; until then they count as zero.

**In the water list already:** tank, pump, filter, lamp (7.5), leak tape and spill pan (part of 5.0). The plates inside the two walls are shell's line (DEC-083).

**Balance:** 7.5 kg move from x 240 to 4,470: 5.6 kg less on the hitch.

## 6. For the drawing and the others

- **CAD:** all places of sections 1 to 3; rack liners 1.0 mm; covers before the garden tanks 0.6 mm. Out: the block "catch tank" under the stairs, D5 with its passage, D8 and its floor hole at 440/1,667, plate 3's hole. The plan's block "water treatment" ends at z 1,000 as before, tank and pump come above it.
- **Drawn in the trial as plain blocks or left out:** straps, collars, elbows, the strainer, wires, the seals at the bolts; frost valves DV-102, 104 and 106 as rods 24 round.
- **Plumbing** has taken over (DEC-080): vent of the rear tank clear of filter and tie, top-up branch, D5 and D8 out, frost steps, `empties.py`. The heater's bay is free (x 10 to 470, z 385 to 665), so is the hole at 440/1,667.
- **Climate:** the fan over the lid; the gas test's points; the floor gap ahead of x 2,600: drawn open, while the [gas page](gas-leak-fix.md) says closed. The tray's rim leaves 30 mm of it open.
- **Wiring:** line 910 and P-501 to the rear corner, P-501, UV-501 and XV-104 on KSPK1 and KSPK2, tape in the common wire, the switches of HV-106 and HV-107 in series on wire HV6.
- **Control program:** a delivery begins at 24 L instead of 23; top-up twice without a delivery: call.
- **Shell:** plates with threaded bushes behind the inner skin for ledge, rear plate, tie and straps, sizes in DEC-083. The floor needs no spreader any more.
- **Interior:** yes to the shoe on the upper rail, section 3. The rinse tub needs a line on the acid card.
- **Layout and interior:** a white column 220 wide, 235 deep up to z 1,615 beside the glass door, on top of the water cabinet; reach by mock-up.
- **Shared numbers:** line "garden floor tray, feed tank's stand, hand pump" 3.59 instead of 3.86 kg, and whether the list held D5, D8 and the two posts; rack 95.8 kg; feed tank at x 4,526, y 116, z 1,280; floor tray 60 L at 1°; `tank_catch` is a feed tank for drinking water until a laboratory clears the water from the air.
- **Trials to come:** tank filled for a week, tray filled for 24 hours, pump priming, one litre a minute over the lip, reach.

**Second look:** first version one fresh separate reader, 14 points; the joined design another, findings 4 to 6; @@READER@@
