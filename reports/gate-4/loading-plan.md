# Loading plan for moving day (2026-12-25)

**Result: on paper everything has a place with nothing hard or heavy behind people, if the house's spare wheel leaves the truck bed.** Hard things lie in the bed of an 8 ft truck: 125 of its 274 kg in five closed boxes, three of them bolted down, the rest strapped. In the cab, bench in, ride six soft bags of 7 kg and 12 L of sealed water in soft pouches. Only two people travel. **If the wheel must stay in the bed, 47 kg have no place:** table 11, seats 10, water 8, hard belongings 18. Nothing was tried; most sizes are ASSUMED.

**What stops a real moving day:**

1. Nobody can reach the chains by hand as drawn.
2. The spare wheel has no place on the trailer yet.
3. The bed has no known tie points for SAF-08, and the bags in the cab have one belt or none where SAF-08 asks for two fixings.

![Truck bed](../../sim/loading/truck.svg)

Script and numbers: `sim/loading/` (`plan.yaml`, `loading.py`, `results.txt`). Owners' page: [Packing for moving day](../../handbook/routines/8-packing-the-truck.md).

## In the truck: 336 kg (740 lb)

| What | kg | Label |
| --- | --- | --- |
| Belongings: 78 hard in the bed, 42 soft in the cab | 120 | the owner's choice; the split ASSUMED |
| House anchors, straps, drive machine 46, tools for the pull test 10 | 56 | ASSUMED, from the coordinator, in review |
| Five closed boxes, 9 mm plywood | 29 | ASSUMED |
| Table 11, two seats 10 | 21 | ASSUMED, interior list |
| Drinking water: 12 in the cab, 8 in the bed | 20 | CALCULATED; the 12 by SAF-43 |
| **Two ladders with arms and stand-offs** | 18.4 | SOURCED ladders 12.7, CALCULATED arms, ASSUMED stand-offs |
| **Four chocks** | 16.4 | SOURCED: [9 lb each](https://www.webstaurantstore.com/wheel-chock-8x8x12-9lb/829WC689B.html), shipping weight |
| **Neck prop** | 10.9 | SOURCED: [Ultra-Fab tripod, 24 lb](https://www.etrailer.com/p-UF19-950400.html) |
| Empty diesel cans, ground panel anchors | 8 + 8 | ASSUMED, DEC-028 |
| Shore cord and surge guard | 7.5 | ASSUMED, electrical list |
| **Four pads,** 305 x 305 x 19 mm of polyethylene | 6.7 | CALCULATED |
| Two ramps | 6 | ASSUMED, set-up study |
| Covers, straps, nets | 8 | ASSUMED |

**What frees room in the bed**

| Step | Frees | Costs | Verdict |
| --- | --- | --- | --- |
| **Spare wheel to the trailer** | 145 L in the best place, open to the sky | 44 kg more in the house: 5,502 of 5,670 kg instead of 5,458 | **Frees most; everything then fits** |
| Table and seats stay in the house | about 70 L | 21 kg more in the house | Alone not enough: 26 kg still without a place |
| Four anchors instead of six | about 25 L | the number is in review; **ten would be about 23 kg more and need more room** | Too little |
| Flat boxes along the bed's sides, above them | nothing | | The neck leaves 150 mm level and 27 when tilted |
| Truck's own spare place | nothing | the truck loses its own spare | A different wheel. No |

- **Chocks, pads and prop: 34 kg, not the 20 guessed.**
- **Example on published figures, not a purchase tip:** Ford F-350 of 2025, single rear wheels, crew cab, 8 ft bed, 4x4, 7.3 l gas, basic trim, all-terrain tyres. Rating 11,900 lb, sticker 4,796 lb before options (SOURCED in `truck-and-licence.md`, pull request 50). With this load, two people 150 kg and hitch kit 60, that leaves 1,629 kg for the hitch load; our least sticker of 4,200 lb leaves 1,359 (CALCULATED). At the highest hitch load the pages allow, 1,225 kg, the need is about 3,900 lb. **We have seen no real label. Read the label and weigh the empty rear axle.**
- **Tying down in the bed: not solved.** The load pulls with 2.1 kN at 0.8 g forward, 1.3 at 0.5 g sideways and **8.1 at 3 g upward;** with SAF-08's 1.5 that is 12.1 kN, held with any one fixing open (CALCULATED). Boxes A, B and C would be bolted through the bed floor into its cross members, with rails on them for the rest; where that is allowed is a question for the truck's maker. The only cleat figures found are for a [Ford F-150](https://www.manualslib.com/manual/1236711/Ford-F-150.html?page=251): 275 lb between cleats straight across, 600 lb between cleats on a slant. Four cleats cannot hold it.
- **How dense:** boxes A, B, D and E hold about 190 L inside beside the water can, so 78 kg must average 0.41 kg a litre (CALCULATED). Books and tins do, plates and pans do not (ASSUMED).
- **Frost:** the 12 L reserve rides in the heated cab, as SAF-43 asks. The 8 L in the bed would freeze within half a day (ASSUMED): in frost leave that can empty.

## In the cab: 54 kg, soft only

- **Six soft bags, 7 kg (15 lb) each at most:** three on the rear bench, each under a buckled belt; three on the floor behind the front seats. Clothes and bedding, nothing hard inside, nothing above the front seats' backs. Beside them on the floor two bags of 6 L of water in soft pouches.
- **Room:** makers publish seat room only. Rear hip and leg room in a crew cab: [Ford 64.7 and 43.6 in](https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Super-Duty-Technical-Specs.pdf); from a listing site [Ram 62.7 and 40.2](https://www.iseecars.com/car/2025-ram-ram_pickup_3500-dimensions), [Chevrolet 60.2 and 43.4](https://www.iseecars.com/car/2025-chevrolet-silverado_3500hd-dimensions). A bag of about 47 L is 60 x 30 x 26 cm; that six fit is ASSUMED; three end to end on the floor are longer than the cab is wide, so they stand or stack.
- **Crash, 20 g ASSUMED:** one bag pulls 1.4 kN (CALCULATED). A belt's anchor points are tested with [22 kN for a lap belt](https://www.law.cornell.edu/cfr/text/49/571.210), but a soft bag can slip out of a belt. **SAF-08 is not met for the bags;** soft and light is what limits the harm.
- **Looked at and dropped:** 101 kg on a cargo plate in place of the bench, with table, seats and water. It fitted a plate made for a Ram, but no page gives a load for plate or tie points, and it would have pulled 20 kN.
- **Swapped with the house:** the soft things leave the house's aisle crates; books, tools and tins go into them, low and near the axles. No weight changes.

**Never in the cab with people:** diesel cans, also empty ones; acid, nutrient salts, cleaning acid; gas bottles; loose batteries; anchors, chocks, tools, prop, tins, hard water cans, table, seats; anything loose or higher than the front seats' backs; anything in the front footwells.

## Order of loading

Under the neck there are 150 mm over the bed's sides, and a ladder is 2.45 m long. So **ladders, cans and boxes go in and are tied before the truck backs under.** Anchors, chocks, ramps and pads lie ahead of the house's front, open to the sky, because they are in use until the last hour and needed first on arrival. Chocks and ramps lie at the curb side, within 0.6 m of the bed's outer edge (CALCULATED); an anchor longer than 85 cm would not fit. The house's front edge is taken 350 mm ahead of the ball (`params/th01.yaml`; an older drawing says 150).

The prop comes out before the truck backs under, so it can lie under the neck.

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
- These belongings put 13 kg on the hitch, the older plan of 270 kg put 17 (CALCULATED). The garden's 33 kg of water add 9. By the sway study 135 kg at the front wall add 66 kg to the hitch, at the rear wall they take 33 off.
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
4. **Spare wheel: a place on the trailer decides this plan.** With carrier 44 kg, 785 x 785 x 235 mm (ASSUMED), reachable while hitched. Trailer; weight for the 44 kg and what it does to the hitch load.
5. **Tie points:** boxes bolted through the bed floor, and rated rails.
6. **The cab:** try six bags in a real one.
7. **Anchors:** six assumed; the number is in review.

**Checked** by separate reviewers, twice. First: 10 findings, worst: a ladder sum that forgot the climbers' overhang, anchors nobody could take out. Second, of the corrected plan and the cab: 15 findings, worst: the prop packed while people still slept over it, the tie-down sum, hard things right behind the driver, chocks out of reach, sleeping after a broken-off hitching without ladders. All acted on. Third, of this newest layout: 12 findings, worst: the water reserve in a bed that can freeze, straps only after the neck covers the load, ladders tied before the prop was in. All acted on. **These last corrections were not reviewed again.**
