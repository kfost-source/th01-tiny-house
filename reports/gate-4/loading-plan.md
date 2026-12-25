# Loading plan for moving day (2026-12-25)

**Result: on paper everything has a place, but it cannot be tied down well enough yet.** The bed of an 8 ft truck takes its share, both window ladders included. A crew cab takes the rest **only with its rear bench out**. Only two people travel. Half of the owners' 120 kg of belongings goes into the bed as hard things in small boxes, half into the cab as soft bags. Nothing was tried; most sizes are ASSUMED.

**What stops a real moving day:**

1. Nobody can reach the chains by hand as drawn.
2. The bed has no known tie points for SAF-08.
3. Nobody shows that 101 kg behind the driver stay there in a crash.

![Truck bed](../../sim/loading/truck.svg)

Script and numbers: `sim/loading/` (`plan.yaml`, `loading.py`, `results.txt`). Owners' page: [Packing for moving day](../../handbook/routines/8-packing-the-truck.md).

## In the truck: 351 kg (774 lb)

| What | kg | Label |
| --- | --- | --- |
| Belongings: 60 in the bed in five boxes, 60 in the cab in four soft bags | 120 | the owner's choice |
| House anchors, straps, drive machine 46, tools for the pull test 10 | 56 | ASSUMED, from the coordinator, in review |
| Spare wheel of the house with its carrier | 44 | ASSUMED, DEC-015 |
| Table 11, two seats 10 | 21 | ASSUMED, interior list |
| Drinking water | 20 | CALCULATED |
| **Four chocks** | 16.4 | SOURCED: [9 lb each](https://www.webstaurantstore.com/wheel-chock-8x8x12-9lb/829WC689B.html), shipping weight |
| **Two ladders with arms and stand-offs** | 18.4 | SOURCED ladders 12.7, CALCULATED arms, ASSUMED stand-offs |
| **Neck prop** | 10.9 | SOURCED: [Ultra-Fab tripod, 24 lb](https://www.etrailer.com/p-UF19-950400.html) |
| Empty diesel cans, ground panel anchors | 8 + 8 | ASSUMED, DEC-028 |
| Shore cord and surge guard | 7.5 | ASSUMED, electrical list |
| **Four pads,** 305 x 305 x 19 mm of polyethylene | 6.7 | CALCULATED |
| Two ramps | 6 | ASSUMED, set-up study |
| Covers, straps, nets | 8 | ASSUMED |

- **Chocks, pads and prop: 34 kg, not the 20 guessed.**
- **Example on published figures, not a purchase tip:** Ford F-350 of 2025, single rear wheels, crew cab, 8 ft bed, 4x4, 7.3 l gas, basic trim, all-terrain tyres. Rating 11,900 lb, sticker 4,796 lb before options (SOURCED in `truck-and-licence.md`, pull request 50). With this load, two people 150 kg and hitch kit 60, that leaves 1,614 kg for the hitch load; our least sticker of 4,200 lb leaves 1,344 (CALCULATED). At the present hitch limit of 1,276 kg the need is about 4,050 lb. About 510 lb stay free on its rear axle, 255 on a gas Ram, 170 on a diesel Ram; a diesel Ford with 18 in all-season tyres falls short (CALCULATED by the reviewer, everything counted on that axle). **We have seen no real label. Read the label and weigh the empty rear axle.** The first version of this page compared with 2,954 to 3,807 lb, which already leave the people out: wrong.
- **Tying down in the bed: not solved.** The load pulls with 1.9 kN at 0.8 g forward, 1.2 at 0.5 g sideways and **7.1 at 3 g upward;** with SAF-08's 1.5 that is 10.7 kN, held with any one fixing open (CALCULATED). The only cleat figures found are for a [Ford F-150](https://www.manualslib.com/manual/1236711/Ford-F-150.html?page=251): 275 lb between cleats straight across, 600 lb between cleats on a slant, so for a strap over a pair. Four cleats cannot hold 15 pieces with two straps each. **Needed: rated rails along both sides of the bed floor.**

## In the cab: 101 kg

![Truck cab](../../sim/loading/cab.svg)

- **Room:** for cargo, makers publish nothing we found, only seat room. Rear hip and leg room in a crew cab: [Ford 64.7 and 43.6 in](https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Super-Duty-Technical-Specs.pdf); from a listing site [Ram 62.7 and 40.2](https://www.iseecars.com/car/2025-ram-ram_pickup_3500-dimensions), [Chevrolet 60.2 and 43.4](https://www.iseecars.com/car/2025-chevrolet-silverado_3500hd-dimensions).
- **The one floor with a size:** a [bolted plate in place of the bench, **for a Ram, not our example truck**](https://www.goose-gear.com/products/ram-2500-3500-2009-present-4th-5th-gen-crew-cab-second-row-seat-delete-plate-system), 1,572 x 1,003 mm, back wall 638 high and narrower at the top, $2,490 for both halves. A dealer gives it 42 in deep, not 39 1/2; the smaller figure is used. The plan fits on it, 54 cm high at most. The same maker has a [plate for Ford's crew cab](https://www.goose-gear.com/products/ford-superduty-f150-2017-present-4th-gen-crew-cab-second-row-seat-delete-plate-system) without giving its size. **So the fit in a Ford is ASSUMED.**
- **On a folded bench: not planned.** Ram says "Do not operate the vehicle with loose items stored on the load floor" ([manual](https://vehicleinfo.mopar.com/assets/publications/en-us/Ram/2022/2500_3500/om_html/GUID-65D404A3-6B87-495E-9AE2-DEDC2504B5FB.html)); neither size nor load limit was found.
- **What goes where:** table, seats and two sealed 10 L water cans low against the back wall, four soft bags of 15 kg in front of them, everything below the front seats' backs.
- **Swapped with the house:** clothes and bedding move from the house's aisle crates to the cab; the same weight of books, tools and tins goes into those crates, low and near the axles. No weight changes.
- **Hard braking, 0.8 g:** 0.8 kN in all (CALCULATED).
- **Crash, 20 g ASSUMED:** 20 kN in all; water 3.9, one bag 2.9, table 2.2 (CALCULATED). **No page gives a load for plate, bolts or tie points, so nothing shows that it holds.** Needed: a barrier behind the front seats and tie points, both with a crash rating.
- **Without the bench** there are no rear belts: nobody rides there until it is back.

**Never in the cab with people:** diesel cans, also empty ones; acid, nutrient salts, cleaning acid; gas bottles; loose batteries; anchors, chocks, tools, prop, tins; anything loose or higher than the front seats' backs; anything in the front footwells.

**If the cab stays as it is:** its 60 kg of belongings need the spare wheel's place in the bed. The wheel would hang under the house, 44 kg more there, or the belongings go in a second trip.

## Order of loading

Under the neck there are 150 mm over the bed's sides, and a ladder is 2.45 m long. So **ladders, cans and boxes go in and are tied before the truck backs under.** Anchors, prop, chocks, ramps and pads lie ahead of the house's front, open to the sky, because they are in use until the last hour and needed first on arrival. Chocks and ramps lie at the curb side, within 0.6 m of the bed's outer edge (CALCULATED); an anchor longer than 85 cm would not fit. The house's front edge is taken 350 mm ahead of the ball (`params/th01.yaml`; an older drawing says 150).

**A flat tyre while hitched** cannot be mended by the owners: the spare lies under the ladders, and more than half of their length is under the neck.

## How the room was found

- **Bed:** 98.1 x 66.9 inches, 50.5 between the wheel boxes, 21.1 deep, SOURCED from [Ford's 2025 sheet](https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Super-Duty-Technical-Specs.pdf). Length, height and place of the wheel boxes ASSUMED.
- **Height:** the neck passes 150 mm over the bed's sides when level. Tilted 6 degrees, with 75 mm of air (SAF-28) and 20 mm for cover and straps, the lowest place allows 426 mm above the floor (CALCULATED). The whole bed counts as swept: at 90 degrees the raised part covers it.
- **Kept empty:** 600 mm wide from the tailgate to 450 mm past the ball for the coupler, and 800 mm beside the ball on the curb side for work on the chains. Both ASSUMED. **From the bed's side the chain points are 1.0 to 1.2 m away and half a metre down; an arm reaches about 0.7 m** (reviewer's sum, chain points ASSUMED 130 mm beside the ball). Someone would climb under the neck. Open: longer chain points at the bed's side.
- **SAF-28's 75 mm to the truck itself are not met:** at 6 degrees the neck comes within 27 mm of the bed's side at the tail (reviewer's sum). Tilted both ways at once it would touch the side before any load. Trailer.
- **Rain:** a normal stiff or roll-up bed cover sits on the bed's sides and closes the coupler's way. Two loose low covers, one each side.

## In the house: 150 kg

| Place | kg | Height |
| --- | --- | --- |
| Aisle by the wheels, two crates on the floor | 50 | low, 0.4 m ahead of the axles |
| Kitchen drawers | 45 low, 10 high | in the last metre |
| Stairs, lowest two steps | 20 | low |
| Hob cupboard, linen cabinet | 10 + 10 | low |
| Wall cupboard | 5 | high |

- **Last metre at the rear wall: 55 kg,** 130 before, 134 allowed (provisional). "At the rear wall" is read as the last metre, ASSUMED.
- **Over the truck: nothing.**
- These belongings put 13 kg on the hitch, the older plan of 270 kg put 17 (CALCULATED). The garden's 33 kg of water add 9.
- **Garden water:** 33 kg stay on board, 25 in the storage tanks and about 8 round the plants, as the owner chose on 2026-12-25. Provisional until the garden thread shows that the pumps can draw from tanks that low.
- **To check by layout:** crates and the ground panels both stand in the aisle; the interior list has them there, no drawing shows both.

## A hook for the bed ladder

**Result: a hook alone is not enough. The ladder also needs two stand-off legs that rest on the wall about 650 mm below the sill** (the wall ends at about 700). Then a simple aluminium arm holds on paper. The first version of this page gave 3.4 times to yield; that was wrong, because it left out that a free ladder swings in under the climbers.

Load: **3.34 kN,** the ladder's whole label of 750 lb. Two people of 100 kg with half a g on top are 2.94. Seventy per cent on the worse side, ladder 180 mm off the wall for toes, climbers 350 mm outside it. Side wind 0.8 kN, 1.1 m below the hooks when the foot is not tied. All ASSUMED. Arm: 15 x 60 mm flat bar, 2.3 kg a pair. CALCULATED by hand sums:

| Case | Arm, N/mm² | Aluminium to yield |
| --- | --- | --- |
| Hanging free | 138 | 1.7 times |
| Hanging free, side wind | 277 | **0.9: it bends** |
| Stand-off legs on the wall | 47 | 5.1 |
| The same, side wind, foot tied | 79 | 3.0 |
| The same, side wind, foot not tied | 115 | 2.1 |

In the last case a socket pulls 6.0 kN out of the wall and the legs push 2.2 kN on it; an empty ladder's far hook wants to lift, so the latch must hold too.

| | **A. Drop-in arm, simply made** | **B. Arm with a pin, simply made** | Bought: [Acro swivel roof hook](https://images.thdstatic.com/catalog/pdfImages/1a/1a876941-ca81-4726-89dc-546ed04780c8.pdf) |
| --- | --- | --- | --- |
| How | The arm stays on the ladder and swings out. A hook drops 40 mm into a flush steel socket under the sill; a spring latch stops it lifting | The same arm in a flush lug with a 12 mm stainless pin and a second bearing 60 mm away | Hooks over a roof ridge |
| Weak point | **At least 19 kN on the hook's 40 mm:** the socket must be deeper | Pin 1.6 times to yield in shear: thicker | **300 lb label (1.33 kN): under our 1.5** |
| Hanging it, alone | Lift, drop, hear the latch | Hold 9 kg with one hand and push a pin with the other, twice, on steps | not for a wall |
| Can go wrong | Ice or dirt in the socket; latch not in | A pin lost, or left out unseen | |

**Recommended to draw: A with stand-off legs,** deeper socket, a cap on it, and a check by lifting. **The foot is always tied.** The ladder reaches down to road level: snow or high ground stops the hook dropping in, so it needs a foot that can be shortened. **Not shown for either:** hook, socket, latch, the ladder's rail at the bolts, the wall behind socket and legs (it needs the shell's frame, not foam), fatigue, folded size, whether a tired person can lift it into place from outside. A [dock ladder bracket](https://tommydocks.com/products/quick-release-ladder-bracket) that works like B gives no load.

## Problems for others

1. **Chains out of reach** (above). Trailer.
2. **The neck prop found cannot do what we want.** The shop's page gives 5,000 lb but its expert says it only steadies and cannot carry the hitch load. If the prop must hold the neck when a leg fails, it has to be designed. Trailer.
3. **Pads of 19 mm under legs of 26 kN or more:** nobody has calculated them for soft ground. Trailer.
4. **Spare wheel:** it takes a quarter of the bed. Hung under the house it would free room for boxes, for 44 kg more in the house. Weight and trailer.
5. **Tie points:** rated rails in the bed; barrier and tie points with a crash rating in the cab.
6. **The cab:** measure a real one.
7. **Anchors:** six assumed; the number is in review.

**Checked** by separate reviewers, twice. First: 10 findings, worst: a ladder sum that forgot the climbers' overhang, anchors nobody could take out. Second, of the corrected plan and the cab: 15 findings, worst: the prop packed while people still slept over it, the tie-down sum, hard things right behind the driver, chocks out of reach, sleeping after a broken-off hitching without ladders. All acted on. **The last corrections were not reviewed again.**
