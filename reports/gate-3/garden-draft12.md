# Garden after house draft 12: feed tank, floor tray, spout, trays, floor

> **SECOND VERSION OF THE FEED TANK'S STAND, 2026-12-28 ([DEC-079](../../decisions/DEC-079.md)), on main c2ab1f71.** The first one, on two posts, stood in the way of plumbing's newest pipes: its 3D check said FAIL, 3 overlaps, on the joined design. The PASS this page gave before counted 109 older pieces of plumbing. The tank now hangs on two walls, nothing of the stand lies below z 872, and lamp, valves and drain have new places. Floor tray, liners, floor plates and trays stand as written.

2026-12-27, floor plan 5, on `gate3/climate-draft12` 5734a516 (house draft 12, newest plumbing, wiring, climate). Design stage: CALCULATED from mostly ASSUMED sizes and tried in the house's own 3D model; water, shaking and hands come next. `python garden/feed_tank.py` gives every number, `python garden/feed_tank_fit.py` repeats the try (needs build123d), `python garden/floor_points.py` the floor. Where it differs it counts before [the garden's open points](garden-open-points.md) and plumbing's proposal for the small tank. CAD files, plan and `params/th01.yaml` are as they were. **Climate has answered since ([its page](climate-draft12.md), section 6): yes to the tank under the fan, provisional, with conditions; the floor gap is closed, so the tray's front angle rises from 100 to 130; likely sum 5,669.1.**

**Result:**

1. **Proposed place for the 25 L tank: the rear corner on the sun side,** upright, above the water pumps and beside the dosing machine it feeds ([DEC-076](../../decisions/DEC-076.md)). Mixer, hot valves and coil get the whole place over the water heater. Stairs and rear door stay clear. The tank hangs on the sun wall and the rear wall; the floor below stays free for the drinking pump.
2. **The garden's floor gets its tray:** one welded sheet with a rim of 100 mm. It holds 60 L with the house 1° out of level and 46 L at 3%; 45 are asked. A leak tape in it stops pumps and valves.
3. **The root tray's spout** gets a lip folded straight down, and the floor tray reaches 45 mm further than the spout. **The catch tray** ends 12 mm past the rinse bag. **The root tray** moves 3 mm to the rear: 4.4 mm of room at both ends in place of 1.4 at one.
4. **The floor holds with the thinner plates:** 5.5 kN at the hardest pair, 6.3 allowed.
5. **Weight: 0.16 kg less** than before the garden's round, if the thinner liners can be bought: 3.68 kg in, 3.84 out. Against the shared list of revision 29 (3.86 for this line) it is 0.18 less; shell's plates inside the walls come on top. About 2.3 kg more go out if the weight list held the two drains that leave.

**Conditions:** climate agrees to the tank's lid 287 mm under one of its four leak fans (smoke and gas test with the tank in place), a shutdown by gas is wired for its pump, lamp and valve, and the reach in that corner is tried with a cardboard mock-up.

Measure: x from the front wall, y from the sun wall, z over the lower floor, mm.

**Tried in the house's 3D model:** joined with plumbing's newest branch (44308753, with the front tank's vent under the ceiling): 1,891 parts of the house, 148 pieces of plumbing, 94 pieces of ours, the rack's two wall bolts among them: **PASS, 0 overlaps; all eight ways for hands and parts free.** The bolts are in it as block, tube and the way for the key. Both know house draft 12 only.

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
| **Tank,** polyethylene 5 mm, opaque, warm white, loose lid of 3 in two halves, split at the suction line | x 4,423 to 4,633, y 10 to 230, z 923 to 1,580, flat on its pan; 3.1 kg empty |
| Spill pan, aluminium 1 mm, rim 30, clipped to the frame | x 4,419 to 4,635, y 9 to 231, z 922 to 954 |
| **Stand, one welded frame:** ledge on the sun wall, angle 25 x 13 x 3, four bolts | x 4,419 to 4,635, y 1 to 14, z 897 to 922 |
| Two square tubes 15 x 1.5 under the pan, from ledge to rail | x 4,490 to 4,505 and 4,565 to 4,580, y 14 to 221, z 907 to 922 |
| Front rail, square tube 20 x 1.5, welded to a plate 40 x 80 x 3 on the rear wall, slots in it take up the building's error | x 4,419 to 4,673, y 221 to 241, z 902 to 922; plate y 211 to 251, z 872 to 952, bolts at y 231, z 887 and 937 |
| Flat tie 20 x 2 on edge from the rail's free end up to the sun wall, with a tab there | (4,417, 231, 912) to (4,417, 6, 1,250); tab x 4,417 to 4,437, z 1,210 to 1,290, bolts at x 4,427, z 1,225 and 1,275 |
| Flat strut 20 x 3 from the ledge's end to the rail's end, takes the tie's push | x 4,416 to 4,419, y 1 to 241, z 902 to 922 |
| Three straps, screwed to the sun wall behind the tank with flat heads, buckle in front | z 1,020, 1,160, 1,350; screws at x 4,445 and 4,610 |
| Overflow: standpipe 22 outside, 19 inside, in two pieces, at 4,452/36; basket of mesh round its top, 40 across, 25 high | edge at z 1,547, down through sealed collars of 40 in tank and pan |
| Down pipe, 22 outside | (4,452, 36, 922), (4,452, 36, 885), (4,431, 50, 862), (4,431, 101, 845), (4,431, 101, 548), (4,470, 101, 536), dry flap, (4,470, 101, 446), (4,515, 101, 400), (4,515, 101, 210), (4,515, 122, 180), (4,515, 122, 112), (4,556, 122, 88), (4,556, 122, -60): through the frost drains' hole of 60, ends below their mouths; plumbing finds the hole large enough |
| Dry flap in it, against cold air and insects | x 4,448 to 4,492, y 79 to 123, z 450 to 530 |
| Hand valve HV-106, 12 bore, empties the tank, handle toward the aisle | from a second collar at 4,452/202 by (4,452, 202, 908) and (4,431, 195, 896); valve x 4,418 to 4,444, y 182 to 208, z 834 to 876; joins the down pipe at z 790, as does the pan's own outlet of 12 |
| Hand valve HV-107, empties feed line, filter and lamp | from the feed line at z 897; valve x 4,330 to 4,356, y 85 to 111, z 838 to 880; on by (4,343, 98, 828) and (4,343, 150, 823) to HV-106's tail at (4,431, 150, 806) |
| End switch of each valve, both in series on wire HV6, "shut" only with the handle fully shut | behind HV-106: x 4,420 to 4,442, y 160 to 181, z 840 to 870; beside HV-107: x 4,307 to 4,329, y 87 to 109, z 844 to 874 |
| Top-up branch, 13 outside, falls 6 mm back to the cold riser, coupling before the mouth | (4,400, 20, 1,684), (4,500, 20, 1,690), (4,500, 70, 1,690), mouth at z 1,640, **60 above the rim** |
| On it: hand valve HV-105, then valve XV-104 | x 4,418 to 4,453, y 4 to 36, z 1,670 to 1,720; x 4,456 to 4,511, y 4 to 44, z 1,665 to 1,725 |
| Suction line, 13 outside, flat strainer 8 above the tank's floor, coupling over the lid | (4,500, 180) up through the lid to z 1,636, then rising 10 toward the pump: (4,306, 180, 1,646), (4,306, 106, 1,650) |
| Pump P-501 | x 4,225 to 4,305, y 5 to 105, z 1,580 to 1,760: **over the water** |
| Air inlet valve VB-501 at the top of the feed line | x 4,320 to 4,370, y 15 to 65, z 1,710 to 1,770 |
| Filter F-501; lamp UV-501 straight under it | x 4,308 to 4,378, y 5 to 80, z 1,290 to 1,490; x 4,313 to 4,373, y 5 to 65, z 1,040 to 1,220 |
| Feed line, 16 outside, falls all the way from VB-501 | pump (4,306, 40, 1,700), (4,343, 40, 1,700), filter, lamp, (4,343, 40, 881), the machine's shut-off valve |

- **What carries it:** 29.1 kg full. The tank stands flat on the pan, the pan on two tubes, ledge and rail; half goes to the sun wall, half to the front rail. At 3 g with factor 1.5: tubes 40 MPa (0.4 of all on each, ASSUMED), rail 32, tie 386 N and 15 MPa, strut 214 N of the 532 at which it buckles, 321 N on each of the ledge's bolts with two of four working, 321 N on the plate at the rear wall. **The inner skin holds no insert by itself: shell sizes a plate behind the skin at each place (DEC-083).** Straps only hold it against tipping. It rides empty.
- **With the tie gone** and the tank parked and full, rail and rear plate would have to carry 21 Nm alone; shell checks that. Pan and ledge help, uncounted.
- **What stays free, in the 3D model** (`FREE` in `feed_tank.py`): against the garden's own parts the way to the rooms unit's funnel, drinking pump, drinking water filter, pressure tank, filter F-501 and plumbing's tank vent; against everything a hand of 90 x 100 from the aisle to each of HV-106 and HV-107. Real hands decide at the mock-up.
- **In and out:** frame, straps and down pipe first, then pan, then the tank, tilted in from the aisle; standpipe last, its upper piece through the open tank. Out the other way: lift the lid's front half, undo both couplings, draw suction line and standpipe, lift the tank 35 over the pan's rim; 57 are free under the top-up mouth. **For cleaning a hand reaches in from the top: 287 to the fan, tried at the mock-up.**
- **Levels:** a batch may begin at 24 L (z 1,499), top-up stops at 25 (z 1,523), overflow at 26 (z 1,547), rim 27.4. The gap between 24 and 25 L is 24 mm of height, so both floats need to repeat within 5 mm.
- **The leaf tank's fill limits hold.** The feed tank keeps its 25 L, a delivery stays at 20: leaves are filled from 18.9 to 38.9 L with their pump at rest, second float 39.9, overflow 41.3. Sun wall 40 and roots 30.5 L stay too.
- **Top-up valve stuck open:** 6.7 L a minute come, the overflow carries them with 22 mm of water over its edge, 33 are free; the basket's mesh is 5.5 times the pipe, half of it open (ASSUMED), so slime has to be brushed off at each cleaning. **Left alone, up to 165 L of drinking water would run outdoors in about 25 minutes. Wiring has drawn two stops** (`reports/gate-3/wiring-last-points.md`, branch gate3/wiring-last-points): a top-up ends after 5 minutes, latches and calls (25 L take 3.7); and a **high float LS502 shuts pump, main valve and house valve,** which also catches a valve stuck open. **LS502 opens at z 1,552, 5 mm over the overflow's edge, beside the standpipe at 4,492/36:** a wide open valve stands 10 mm over the edge at least, a drip of 36 L a day 0.2 (CALCULATED as a weir). A leak of less than 2.3 L a minute passes below it; the house's own flow meter has to notice that one. A dead float keeps all taps dry until repaired.
- **A torn hose loses only what the pump sends,** 5 L a minute until the tape stops it. The pump stands over the water, the suction line only climbs, and the air inlet valve breaks the siphon behind the pump.
- **The pump lifts the water 0.7 m** and the machine waits 8 s for flow. The suction line holds 0.08 L; a diaphragm pump at half its flow on air fills it in about 2 s (ASSUMED). So the foot valve is out, and the line empties itself once the pump's plug lets air in. **After a frost drain filter, lamp and line are empty too, 0.6 to 0.9 L: 7 to 11 s more, so the first delivery stops with "no flow" and a person starts it a second time.** A bench trial shows both cases; if the pump misses after days of rest, a foot valve with a lifting cord comes back.
- **A split tank** leaks into its pan and on down the pipe outdoors. The house then loses drinking water unseen: the control program calls when the top-up runs twice without a delivery.
- **Frost, one stop for one person, about 0.65 minutes** (plumbing's count): open HV-106, open HV-107, undo the plug of P-501. The tank empties in about 3 minutes through the hole in the floor; filter, lamp and feed line fall empty with air from VB-501; 16 mm of pipe over the machine's shut-off valve stay full and have room to rise. **The cold trial shows that pump, lamp and that valve are empty enough.** A valve left open rests pump and top-up by wire (both switches in a row on HV6, drawn by wiring); the control program says "garden drain open". **The dry flap keeps cold air out; a flap stuck shut fills the down pipe, then the pan, and shows on the water bay's leak tape.** Top-up branch and HV-105 are in plumbing's list.
- **Walls:** the 210 mm wide sides bulge about 2 mm at first and 4 after years if the straps carry half (ASSUMED); without that twice as much, and 5 mm are free toward the tie, 3 toward the inside corner angle and the bolt heads at the sun wall. **A filled trial decides.**
- **Ways out:** 459 mm from the stand to the rear door's opening. Under the stairs nothing of the garden is left. The climb from the bed keeps its 508 mm.
- **Person at the machine's screen:** the stand is 21 mm deeper than the cabinet beside it. Pump and filter hang above the machine's top (z 1,255), at most 105 deep; the lamp hangs behind its rear end, 65 deep.
- **Climate has the last word.** The lid lies 287 mm (257 when climate said its provisional yes) below the first of the rooms unit's four leak fans and covers most of its stream. That air then turns sideways over the lid instead of falling to the floor. Says climate no, the tank goes under the stairs as plumbing proposed, and the line over the aisle has to be designed. **All of climate's conditions count** ([section 6](climate-draft12.md)): gas test with readings on the lid too, over 75% anywhere with the fans running means another place, after any leak the tank is emptied and rinsed, the space between fan and lid stays empty. For that last one top-up mouth, valve and suction line now keep to x 4,511 at most, ahead of the fan box at x 4,516; **climate said a provisional yes on 2026-12-28** (`reports/gate-3/rear-wall-leak.md`, section 7, branch gate3/climate-leak-paper), by judgment; the fan's own air contact has to show it. **Valve and suction line move neither rearward nor higher, and x 4,516 to 4,676, y 80 to 660 stays free between lid and fans.** With every fan off the lid still sees about 215% of the burnable limit in a one-minute leak (246 at 257 mm).
- **Refrigerant, to be wired:** P-501, UV-501 and XV-104 go through KSPK1 and KSPK2, the contacts that switch off machines that spark. The switches of HV-106 and HV-107 and the floats carry signal current only. Parts are sealed and without brushes, joints stay clear of the pan. **The gas test reads at P-501, at XV-104 and at a face in front of the machine, also with all leak fans dead.** SAF-25 stays unmet.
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
- **Emptying it: a hand pump with a flat foot and a hose into the port of the loops' own way outdoors**, because the wet tape holds every garden pump off. **Water that ran out of a loop is loop water: every drain of the house is forbidden for it** (SAF-46, HZ-77, 2026-12-29; the kitchen sink stood here before). Until that way is built and tried no loop is filled. The last litres go with a sponge into a labelled can. The can's hand pump and its port serve for this. **A strip first, every time:** under pH 5 it follows [acid on the garden's floor](dosing-rejects.md#acid-in-a-loop-or-on-the-gardens-floor). **The pump of 0.5 kg stays aboard for the eye rinse alone, labelled:** the other one's end opens only in the port, and an unknown chemical stays out of it.

## 3. Root tray, spout, catch tray

- **Spout.** At 3 L a minute water leaves the notch at 0.18 m/s and would fly about 9 mm: onto the front's lower beam. **The lip is folded straight down, x 2,128 to 2,208, y 802 to 803, z 600 to 535,** between front rail (y 800) and beam (y 806). The film on it is 0.6 mm thick. What still reaches the beam drips off its underside, and the floor tray lies below both, to y 846. The sliding leaf keeps its 1 mm.
- **Root tray 3 mm to the rear,** x 2,126 to 3,101: pan, liner, flat bar, ribs, eight packers, baskets, hold-down bars and both outlets. Then 4.4 mm to the leaf tray and 4.4 to the rack's rear uprights, drawn sizes. Two soft pads of 3 mm at each end, at y 80 and 700, keep the pans apart on the road.
- **Catch tray x 2,775 to 3,122:** 15 and 12 mm past the bag. Hose 16 inside, 19 outside, 10 mm clear of it: (3,084, 549, 1,630), (3,142, 560, 1,600), (3,142, 560, 500), (3,128, 560, 440), down to z 115, so that it ends inside the floor tray. 3.7 L, 0.5 kg with the hose, summed.

**What holds rinse bag and catch tray:** the interior thread's bar over the garden window, one end on the sun wall, the other in a shoe on the garden front's upper rail (`reports/gate-2/plan-5-places.md`, branch gate2/plan-5-places). **Yes from the garden, with conditions:**

- **The front goes from 1.71 to 1.66 times to yield, 1.5 asked.** Our two runs of the frame gave 1.71 with 7.3 kg on the rail and 1.55 with 13.7; 1.9 kg more lie between them (CALCULATED by a straight line, the frame still to be run again). The front post's floor bolt pulls about 0.1 kN more: the hardest pair in the floor comes to about 5.6 of 6.3 kN. Full, only when parked, the rail carries 155 N.
- **That uses up what the rail may take on the road:** the next thing hung on it needs a new run. Bag empty and strapped up, as the interior thread asks.
- **The way is free past our parts in the model:** the vines' top rail lies 7 above the bar, the lift-out panel's channel 5 ahead of its end. Strings and the lamps' rods keep clear of x 2,900 to 3,000.
- Until the front has been weighed, 1.66 is a figure on paper: a front 6 kg heavier on its rail would use up the rest.

**Where the caught rinse water goes: into closed cans, and with them to a collection point for chemicals** (water's decision, 2026-12-28, SAF-46). The folding tub of 36 L catches the 22.5 L; no pipe leads from it anywhere. The rear dirty tank stays closed to it: a splash can come from any bottle, and 22.5 L are a third of that tank. The way of the [can for rejected plant food](dosing-rejects.md) holds for the machine's own water only.

1. **The person comes first:** rinse for 15 minutes, get medical help. The tub can wait. Everybody else stays off, window open or fan on.
2. Goggles and gloves on. If the bottle was our acid of 1 N: **strew 120 g of dry baking soda in slowly, a spoon at a time, and stir,** face away. The whole bottle needs 84 g; up to 24 L of carbon dioxide come out. Any other bottle: nothing is added. **After our acid, once the hour of step 3 is over, a pH strip has to read 6 or more; about 8 is usual with spare soda and fine.** Under 6: another 60 g, wait until it stops foaming, test again. A bottle marked "1 M" can hold twice the acid.
3. Wait an hour, until nothing foams, or the closed can could swell. Then pump it with the hand pump of section 2 into two folding cans, unfolded on a sheet with raised edges beside the tub, **at most 12.5 L in each of 19.** Rinse tub and pump twice with half a litre of clean water, into the cans too: that brings what the pump leaves (0.4 L, ASSUMED) down to a fifth. **As soon as the tub is empty, lift both cans into it, one at a time, 13 kg each, caps shut:** the tub is their second wall, because a folding can may leak at a fold. Outdoors: tub first, then one can at a time, caps shut on the way. There a quarter turn loose for a day, then shut. **A can that bulges is opened and left loose for another day.**
4. Write on the cans: what bottle, date, "rinse water, may hold acid, only for the collection point". Tub and cans stand outdoors in the shade, away from the doors, under a loose cover against rain, open at the sides; in frost they go to the collection point first or stand where it stays over 0 °C.
5. **To the collection point:** upright in the tub, strapped, in the truck's bed, away from people and food; the house stays parked while they are in it. Ask there first whether folding cans are taken; if only rigid ones are, buy a rigid one with a lid and set the can inside it.
6. While the tub stands full, the bottle stays shut and the machine off. The tub leaves 386 mm of the aisle: nobody sleeps aboard with it full. **Acid comes aboard again only with a tub and two new, empty cans in place:** each can is used once.

**Folding cans: yes, with these conditions** (the interior thread's proposal, `reports/gate-2/plan-5-places.md`, 0.8 kg for two, kept beside the folded tub). Polyethylene bears our acid of 1 N, and the rinse thins it to 0.04 N at most even without soda (CALCULATED: 1 mole in 23.5 L). A cube is 287 wide, two are 574 long, the tub 600 x 300: 26 and 13 mm to spare on paper. **To ask for when buying:** can, cap and seal all of polyethylene or another plastic that bears acid, no metal; the kind of plastic is still ASSUMED. **The sheet under the cans** is polyethylene of 0.5 mm, about 900 x 500, edges clipped up, 0.2 kg (ASSUMED, in no list), kept inside the folded tub. The drinking canisters are forbidden for this, and folding cans look different and carry the label from the first day.

**Still to be tried:** each can filled to 12.5 L, folded and unfolded ten times before, a day with thinned acid and a day with thinned, neutralised acid, lying on its side for an hour, dry outside; both cans in the tub; bar, tub, blind walk, 15 minutes of water from a 22.5 L bag (1.5 L a minute), and these steps. **Until then acid aboard is forbidden (SAF-46).**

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
| Feed tank's stand: rail, plate, ledge, two tubes, strut, tie, seven bolts | 0.49 |
| Three straps, six screws | 0.22 |
| Down pipe, overflow, collars | 0.25 |
| Dry flap, insect screen | 0.08 |
| Suction and feed line, air inlet valve, HV-107, plug | 0.42 |
| Root tray's lip, four pads | 0.04 |
| **Together** | **3.68** |

| Out, from lines the garden summed itself | kg |
| --- | --- |
| Rack: the trays' and gutter's plastic liners 1.0 mm instead of 1.6, with the list's 12% ([rack](garden-rack.md), 98.45 before) | 2.63 |
| Covers before the garden tanks 0.6 mm instead of 1 | 0.69 |
| Catch tray with hose, summed, in place of "about 1" | 0.52 |
| **Together** | **3.84** |

**Difference -0.16 kg;** the first stand gave +0.02. **2.63 of it hangs on the thinner liners: if nobody sells them, the round adds 2.5 kg.** Metal and sheet CALCULATED, small parts ASSUMED. The liners lie in metal pans and carry nothing by themselves; a supplier of food-contact sheet of 1.0 mm still has to be found.

**Likely out as well, 2.31 kg:** the garden drain D5 (1.7 m of heavy pipe 1.11; valve, trap and backwater valve 0.70) and the small tank's drain D8 (0.50). The water list has one line of 11 kg for all drains and traps, and what stands behind it is unnamed. Likewise 1.40 for two posts under the small tank. Shared numbers decides; until then they count as zero.

**In the water list already:** tank, pump, filter, lamp (7.5), leak tape and spill pan (part of 5.0). The plates inside the two walls are shell's line (DEC-083).

**Balance:** 7.5 kg move from x 240 to 4,470: 5.6 kg less on the hitch.

## 6. Rack's rear frame: bolts straight through the upright

**Both wall bolts of the rear end frame now pass through the middle of the wall upright, x 3,117: the lower one at z 690 carries the weight, the upper one at z 2,335 holds against pulling only.** Before, the bolts stood at x 3,145 on a tab, 28 mm beside the pull, and could see 2.3 kN where the frame pulls with 1.4. Shell asked for a bracket that pulls straight ([its page](https://github.com/kfost-source/th01-tiny-house/blob/gate3/shell-open-points/reports/gate-3/shell-open-points.md), section 4).

| Way | Pull on the upper bolt | Verdict |
| --- | --- | --- |
| Tab with the bolt at x 3,145, as before | 1.4, up to 2.3 kN by prying | at shell's limit |
| Stiff angle along the top tie, bolt at x 3,145 | 1.4 if the tie takes 39 Nm; 1.8 to 2.4 by a rough sum | uncertain |
| **Bolt through the upright, x 3,117** | **1.4 kN straight** | **taken** |

**Parts:** M6 stainless A4-70, locked against shaking, wide washers, about 0.5 kg in all, inside the rack's spare.

- **Lower bolt:** aluminium block 25 wide, 120 high, 40 deep between wall and upright, z 630 to 750, the bolt in its middle; a sleeve inside the upright; 8 Nm.
- **Upper bolt:** round tube 20 x 5, 40 long, between wall and upright. The upright has upright slots 10.5 x 20; a sleeve 10 round and 26 long passes through them, so the bolt is tight and the upright still slides 5 mm up and down. All weight goes to the lower bolt.
- **The frame's own joint bolts** run crosswise through the upright at z 2,310 and 2,375. **Rail B goes on first:** its bolt at x 3,129 lies behind the upright, later reached only with an open wrench through the 40 mm gap. Reach is tried on the mock-up.

**Loads (CALCULATED):**

- Pull from the frame: 0.61 kN, about 0.85 with the vines' rail, now that the bolts stand 1,645 apart. Shell's 1.4 comes from plan 4's 950 and stays as the upper bolt's figure.
- Up and down with a foot gone, 3 g: 1.78 kN, 53 mm off the wall, all on the lower bolt: 1.84 kN more pull. The bolt sees 2.7 kN, 134 of 450 N/mm², as long as it is tight. A loose one bends: a yearly check with the torque wrench.
- Braking: about 0.15 kN at a bolt, 0.8 kN more pull at the upper one, one direction at a time. All together at 60% (SAF-08): 1.3 kN, below 1.4.
- Upright over the upper bolt: 10 of 110 N/mm², about 15 beside the slot.

**What the wall says** (SIMULATED, CalculiX 2.21, `garden/rack_wall_check.py` on shell's own model; share of what is allowed; bag, rail B and vine gutter pull too):

| Case | Mesh 20 | 14 | 10 mm |
| --- | --- | --- | --- |
| Shell's case again: bolt x 3,145, plate from 3,105 | 0.55, as on shell's page | | |
| Upper bolt x 3,117, plate from 3,105 | **1.01 FAIL** | | |
| **Upper bolt x 3,117, plate from 3,085,** 1.4 kN | **0.57** | **0.61** | **0.66** |
| The same with up and down load as well, 0.85 kN | **1.09 FAIL** | | **1.23 FAIL,** hence the slots |
| Lower bolt z 700, plate 177 x 120, all up and down load | **1.16 FAIL** | | **1.46 FAIL** |
| **Lower bolt z 690, plate 235 x 200,** all up and down load | | **0.70** | **0.74** |

**For shell:**

- **The shared upper plate begins at x 3,085 instead of 3,105,** 5 thick, z 2,305 to 2,425: 0.03 kg more. It lies above the window's hole (z 2,300), inside the block of strong foam.
- **A new lower plate: x 3,000 to 3,235, z 590 to 790, 5 thick, 0.63 kg,** in plain foam, under the hole's corner (x 3,100, z 800). It takes the vine gutter's bolt at 3,050 / 705 too. This weight stands in no list yet.
- **The shared list still has plan 4's rear frame:** `interfaces/fixing-points.yaml`, FP-03, x 3,595, z 1,000 and 1,950. Those two go, 3,117 / 690 and 3,117 / 2,335 come. The front frame's two at x 1,585 stay, counted with 2.3 kN.
- **Rail B's end plate** gets 2 mm of packing, 100 x 36, from z 2,364 to 2,400. The strip above the garden's rear end is closed round the rail with the foam strips drawn there (3178, 3180) and a bead round the plate.

**Shell has said yes to both plates** (gate3/shell-open-points 69d45555): 0.61 and at most 0.80 of the allowed with the dosing machine's shoe beside it. **The back rail's six bolts move for it** to x 1,640, 1,922, 2,204, 2,486, 2,768 and 3,050, z 530. Beyond the last one the rail reaches 80 mm: 3 Nm, 2 of 110 N/mm² (CALCULATED); the last bolt carries 0.33 kN up or down, 0.73 counted.

**Side wall 1's two bolts move with the wall** (plan 4 had x 3,621): M6 through its fold toward the garden, **x 3,188, z 750** into the rack's lower plate, 93 from the rack's bolt, **and x 3,188, z 1,180** in a plate of its own, x 3,138 to 3,238, z 1,130 to 1,230, 38 from the window's hole. 0.17 kN each (3 g, 1.5, on 4 kg, CALCULATED), sealed, because gas must stay out. Both go in from the garden's side with the root tray out; the fold and its bolts are still to be drawn. On the floor: heads at x 3,184, y 355 and 450.

**To be shown:** pull test of the insert, shaking, reach. **A separate fresh reader** found the up and down load missing in the first state, the lower plate over the gutter's, and rail B's hidden bolt; the mends, block, slots and larger plate, are read by their author only.

## 7. Does the dosing machine's finished mount suit the garden?

Looked at `gate3/machine-hold` a5ed6229 ([DEC-089](https://github.com/kfost-source/th01-tiny-house/blob/gate3/machine-hold/reports/gate-3/dosing-hold.md)) in the 3D model, mm. **Yes for side wall 1, combs and can.** Three points found here were mended there at 609c2e44: support for the drain valve, place for the leak tray, the pipe over the front shoe. **Still missing: a leak stop in that tray.**

| What | In the model | Verdict |
| --- | --- | --- |
| Side wall 1, x 3,173 to 3,203 | foot 8 away, shoe and turned wheel 16 | fits; its removable end at y 620 to 760 leaves foot and leg within reach |
| Combs | the rear one 0.5 from the shoe, 0.4 from the head of a wall screw | fits; it covers that screw |
| **Return pipe 3532** | **1.0 over the top front corner of the front shoe** (6.8 to the old one) | mended at 609c2e44: corner cut, 1 mm sleeve of polyethylene, 1.3 free; a look at the sleeve once a year |
| Can, x 3,640 to 4,165, z 10 to 130 | slides out under the sheet (from z 185); 18 to the rear leg; over the rear foot 2 high | fits, if its runners stay ahead of x 4,117 |
| Drain valve 3553 and the hose | stood on the old platform, which is gone | bracket drawn at 609c2e44 |
| Leak tray | 830 x 393 x 25 above the can, on two rails (609c2e44): 7.8 L level, 5.4 L at 1° | **enough with the leak stop below** |

**What can reach that tray (CALCULATED from the machine's papers):**

| Leak | Litres | Where it goes |
| --- | --- | --- |
| Any tank or bottle inside the machine | up to 25 | the machine's own tray, 28.6 L |
| A bottle that is spilled while it is changed | 4.5 | leak tray, 5.4: fits |
| **Drain hose torn while the machine rejects a batch** | **16 to 26, worst 33, at 7.5 L a minute** | **leak tray full after 43 seconds at 1°** |

**So 5.4 L are enough only with a leak stop, and none is drawn yet:** the garden's leak tape stops the loop pumps, P-501 and XV-104; the machine's own drain pump runs on.

1. **A leak tape along the whole leak tray, in the wire of the can's 13 L float,** on the house's power: it cuts the machine's 24 V and the drain valve and stays off until somebody resets it by hand. A cut tape counts as wet. Wet at 0.5 L (ASSUMED) and valves shut within 15 seconds (ASSUMED, to be measured): about 2.5 L in the tray.
2. **The hose's upper part, from the elbow at x 3,224, hangs outside the tray, which begins at x 3,300.** It goes inside a second, wider hose that ends over the tray, so that a tear there is caught and seen by the tape too.
3. **Left over:** hose torn and the machine's own motor valve stuck open as well: up to 19 L run out of the mixing tank, over the tray to the floor. Two faults at once; the trial shows how far that valve closes.

**No tape and second hose, no batch with acid aboard** (with SAF-46). The tray is aluminium, coated: a scratch lets acid at the metal, so a sheet of polyethylene in it would be better.

**By hand, on paper:**

- **Can:** from the walkway, kneeling, under the sheet: open the coupling (100 x 100 clear), lift off drip cup and funnel, pull. Two hands.
- **Leak tray:** comes out the same way after coupling and funnel. Its short hose goes down a slot of 38 between machine and sheet: feed it from above, catch it from below.
- **Drain valve:** from below, behind the sheet.
- **Pipes behind the machine: only with the machine rolled out,** as before. The front shoe's outer screws lie behind comb and pipes. Order: shoe and screws, paint marks, comb, pipes, then the machine. A yearly look at those marks needs a mirror; tightening needs machine and comb out.

Reach comes from the model, a mock-up still has to show it.

## 8. For the drawing and the others

- **CAD:** all places of sections 1 to 3; rack liners 1.0 mm; covers before the garden tanks 0.6 mm. Out: the block "catch tank" under the stairs, D5 with its passage, D8 and its floor hole at 440/1,667, plate 3's hole. The plan's block "water treatment" ends at z 1,000 as before, tank and pump come above it.
- **Drawn in the trial as plain blocks or left out:** straps in front, elbows, the strainer, wires, the seals at the bolts; frost valves DV-102, 104 and 106 as rods 24 round.
- **Plumbing** has taken over (DEC-080): vent of the rear tank clear of filter and tie, top-up branch, D5 and D8 out, frost steps, `empties.py`. The heater's bay is free (x 10 to 470, z 385 to 665), so is the hole at 440/1,667.
- **Climate:** the fan over the lid; the gas test's points; the floor gap ahead of x 2,600: drawn open, while the [gas page](gas-leak-fix.md) says closed. The tray's rim leaves 30 mm of it open.
- **Wiring:** line 910 and P-501 to the rear corner, P-501, UV-501 and XV-104 on KSPK1 and KSPK2, tape in the common wire, the switches of HV-106 and HV-107 in series on wire HV6; second float and 5 minute timer: drawn by wiring on 2026-12-28, still to be joined.
- **Control program:** a delivery begins at 24 L instead of 23; top-up twice without a delivery: call.
- **Shell:** plates with threaded bushes behind the inner skin for ledge, rear plate, tie and straps, sizes in DEC-083. **New: the plate shared by rail B and the rack begins at x 3,085, and one more plate for the rack's lower bolt, section 6.** The floor needs no spreader any more.
- **Interior:** yes to the shoe on the upper rail, section 3. The rinse tub needs a line on the acid card.
- **Layout and interior:** a white column 220 wide, 235 deep up to z 1,583 beside the glass door, on top of the water cabinet; reach by mock-up.
- **Shared numbers:** line "garden floor tray, feed tank's stand, hand pump" 3.68 instead of 3.86 kg, and whether the list held D5, D8 and the two posts; rack 95.8 kg; feed tank at x 4,526, y 116, z 1,280; floor tray 60 L at 1°; `tank_catch` is a feed tank for drinking water until a laboratory clears the water from the air.
- **Trials to come:** tank filled for a week, tray filled for 24 hours, pump priming, one litre a minute over the lip, reach.

**Second look:** first version one fresh separate reader, 14 points; the joined design another, findings 4 to 6; for the second version a third one, 15 points. The largest: drain and overflow stood in the tank's own side wall, nothing filled 32 mm between tank and pan, baking soda was given too little water. All worked in or named; these mends are read by their author only.
