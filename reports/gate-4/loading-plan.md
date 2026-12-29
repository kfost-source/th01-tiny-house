# Loading plan for moving day (2026-12-25)

## Newest list, 2026-12-29: the entry steps stay on the house (DEC-097)

`sim/loading/turning_steps.py`, boxes only, CALCULATED from ASSUMED sizes: **no overlap, tightest 10 mm under the neck. Load 421 kg, 512 before. The truck's rear axle takes 3,858 lb with everything counted on it, 4,059 before,** and 3,659 with each thing in its place. Cab's rack 50 of 75 kg. The buying rule of 4,160 lb stays as it is. This list wins over the older ones below, whose drawing still shows the older load.

| New or moved | kg | Place (from the ball, plus is behind it) |
| --- | --- | --- |
| **Flat box H:** sport things 15, screen in padding 3, the box 6. It holds 79 L, so 10 L of soft sport clothes ride in a bag strapped to the chairs. The empty steel box, 1.5 kg, stays in the entrance cupboard | 25.5 with the steel box | on the spare wheel, x -1,310 to -525, driver's side, 135 high; stays packed in the truck |
| **Two laptops, cables, camera, in a padded bag** | 5 | **in the cab,** on the floor behind the passenger's seat, under a soft bag. Never in the bed: frost, wet, shaking |
| **Two outside chairs** | 6 | beside box H, on box B and the strap gear |
| **Table** | 6 | on edge ahead of box D, as before |
| **Two flat stools** | 8 | **each in an open slot with one rubber strap:** one on box H, one on the chairs. Both ahead of the house's front, open to the sky, so they can be reached while hitched |
| Box B, strap gear in two parts, leg pads | 34, 43, 6.7 | as before |
| **Out:** front flight, its arms, both landing rails with beams and posts, ground boards, foot panels, plate holders, the stand | | they are not needed any more |

- **Table and stools, hands of one person, minutes ASSUMED:**

| | Likely | Quick to slow |
| --- | --- | --- |
| Legs off the table, stools folded; the same with a tray in the house | 1:20 | 0:50 to 2:30 |
| Rain cover open and shut | 0:30 | 0:20 to 1:00 |
| Table: down the steps, about 8 m, over the bed's side into its slot, strap, back | 0:50 | 0:35 to 1:30 |
| Both stools the same way | 0:50 | 0:35 to 1:30 |
| **Together** | **3:30** | **2:20 to 6:30** |
| Tray in the house, for comparison | 1:50 | 1:10 to 3:30 |

  **The truck costs 1:40 more, not 12.** The 12 minutes in [the quick plan](quick-to-move-30.md) are its whole row of loose things on leaving. No tailgate is needed: the slots are filled over the driver's side. That the table goes over the side by reach alone is ASSUMED: the mock-up tries it. It has to be done before the front step turns in.
- **The price:** sport things and chairs are in the truck. When it drives away, they go with it.
- **Open:** the bag of laptops is held by the seat and the bag above only; SAF-08 asks for two fixings, as for the other bags in the cab.

### Weight toward the rear wall, for the hitch

`sim/loading/rear_load.py`, CALCULATED from the ASSUMED household. The trailer's sums ask for about 20 kg less on the hitch, by moving about 40 kg toward the rear. This moves 33 kg and takes **11 kg off the hitch.** The last row is withdrawn:

| What | kg | From | To | Off the hitch |
| --- | --- | --- | --- | --- |
| **Books** | 8 | entrance cupboard | **live in the kitchen base, x 4,456** | 4.4 |
| **Vacuum cleaner, mop, bottles** | 8 | entrance cupboard | **live there** | 4.4 |
| Papers in their locked box | 4 | stairs | ride there | 2.8 |
| Pots, pans, lids | 7 | entrance cupboard, on the road | stay in their pull-out, x 2,416 | 1.3 |
| Kettle, cooker, blender; kitchen paper | 6 | hob block | pull-out and food drawers, to make the room | -1.8 |
| **WITHDRAWN: drinking water for the road, two canisters of 10 L. It rides in the truck (SAF-43), and the weight list counts none of it in the house** | 21.6 | truck | on the floor in the rear corner, sun side: x 4,230 to 4,630, y 240 to 540, up to z 300 | none |

- **Minutes:** the things that live at the rear cost none, and pots stay where they are. Papers about half a minute more, ASSUMED.
- **Tied down, had they stayed:** the canisters with two straps to two rings, each strap alone enough (SAF-08), 1.3 kg. They stand beside the lying rear flight, 330 from its beam, outside the doorway, clear of the machine's can and the water treatment. **First thing out at a stop,** because one stands there to use the machine's screen.
- **Kitchen base and hob block then hold 130 of 131 L and 29 of 55 kg, the pull-out 70 of 100 L and 12 of 12 kg:** full. A household with more puts the rest into the truck.
- **The last metre at the rear wall:** 74 kg before, 30.5 out, about 14 in: about 58 of 134 allowed.
- Nothing goes to the raised part. **The scale decides on every trip.**

**Result: on paper nearly everything has a place, the spare wheel included. The push pole and the driver's bar of the pull test have no place yet. **The house anchors do not ride along** (coordinator, 2026-12-25, provisional): they are 1.22 or 1.52 m long and fit nowhere, so each place keeps its own set with its side plates. The rest fits, with nothing hard behind people and no kilogram more in the house, if the two window ladders ride on a rack over the truck's cab.** Hard things lie in the bed of an 8 ft truck, under a limit of 43 cm. In the cab, bench in, ride six soft bags of 7 kg and 12 L of sealed water in soft pouches. Only two people travel. Everything is still to be tried; most sizes are ASSUMED.

**What stops a real moving day:**

1. Nobody can reach the chains by hand as drawn.
2. The bed has no known tie points for SAF-08, and the bags in the cab have one belt or none where SAF-08 asks for two fixings.
3. **The steps of both doors have a place on paper since DEC-084** (`../gate-2/plan-5-places.md`). The front ones, about 80 kg, and the landing rails, 9 without the rear door's beam (CALCULATED, DEC-062 and DEC-073), belong in the truck bed (`params/th01.yaml`), and the drawing below leaves them out. With them the truck carries about 538 kg, everything of DEC-092 included, and the 4,500 lb sticker keeps about 68 kg to spare (CALCULATED). A place is proposed in `../gate-2/door-steps.md`: across the front of the bed, on the spare wheel, for about 100 litres of boxes. The rear ones, folded, lie in the aisle at x 2,490 to 3,834 (`../gate-2/door-steps.md`), where this plan has the two crates.
   **Counted again 2026-12-28 (CALCULATED):** front steps 80 kg, landing rails 9, table and two stools that fold flat 14 in the truck, boxes A and C out: the truck's rear axle takes about 4,050 lb if the whole load counts on it, 1 lb less than before; 4,100 was our rule for buying then. **The bed is full.**
   **Newest, 2026-12-28 (DEC-084):** `sim/loading/front_steps.py` places front steps, arms and table with no overlap; on the cab's rack go the front handrail's posts, the rear landing rail and the stand for the steps, 74.2 of 75 kg (DEC-092); boxes A and C go, box B is 232 high ([places](../gate-2/plan-5-places.md)). **The rear axle then takes 4,059 lb with everything named, about 4,115 with the booked 120 kg. So the buying rule is 4,160 lb since 2026-12-29** ([trucks against it](../gate-1/truck-and-licence.md#newest-load-which-trucks-still-pass)): the gas Ford F-350 has 190 to spare on paper, or misses by 5 if its published weight leaves the fuel out. The scale decides. The drawing and lists below still show the load before that and follow next.
4. **The hitch has 3 kg to spare** at 5,670 kg: 1,222 of 1,225 (CALCULATED, `../gate-2/sway-88.md`).

**Rule for the scale, from the sway study's last check (2026-12-25):** house level, hitch 1,070 to 1,225 kg (2,360 to 2,700 lb), whole house at most 5,670 kg (12,500 lb; the owners' page stops at 12,250 lb shown, because a scale may be 2% off). Outside that range the house stays parked, things are moved and it is weighed again. **Nothing at the front wall or on the bed deck.** 25 kg of the belongings there already pass the limit. The older line, half the belongings at the front wall, is withdrawn: 1,249 kg. Aim for 1,150 to 1,200 kg: 30 kg out of the stairs take 14 kg off the hitch, and the page now says so. All CALCULATED; still to be weighed.

![Truck bed](../../sim/loading/truck.svg)

Script and numbers: `sim/loading/` (`plan.yaml`, `loading.py`, `results.txt`). Owners' page: [Packing for moving day](../../handbook/routines/8-packing-the-truck.md).

## In the truck: 439 kg (968 lb)

| What | kg | Label |
| --- | --- | --- |
| Belongings: 78 hard in the bed, 42 soft in the cab | 120 | the owner's choice; the split ASSUMED |
| Battery driver with its bar 20, strap gear 23 | 43 | ASSUMED, build plan (`sim/service/anchors.yaml`, branch `gate4/anchor-stand-in-plan`). No model chosen |
| **Test gear for the anchors:** tripod 18, hoist, scale and tools 21 | 39 | ASSUMED, `reports/gate-4/anchor-stand.md`, branch `gate4/anchor-stand`. Nothing tried |
| Spare wheel of the house with its carrier | 44 | ASSUMED, DEC-015 |
| Six closed boxes, 9 mm plywood | 31.5 | ASSUMED |
| Table 11, two seats 10 | 21 | ASSUMED, interior list |
| Drinking water: 12 in the cab, 8 in the bed | 20 | CALCULATED; the 12 by SAF-43 |
| **Window ladders:** two for the bed 23.1, one short one for the bath 7.3 | 30.4 | CALCULATED in the ladder design (branch `gate2/escape-times`), partly ASSUMED. The dealer read sells this ladder to fire departments only; the fallback is 2.7 kg heavier each |
| **Four chocks** | 16.4 | SOURCED: [9 lb each](https://www.webstaurantstore.com/wheel-chock-8x8x12-9lb/829WC689B.html), shipping weight |
| **Neck prop** | 10.9 | SOURCED: [Ultra-Fab tripod, 24 lb](https://www.etrailer.com/p-UF19-950400.html) |
| Shore cord and surge guard | 7.5 | ASSUMED, electrical list |
| **Four pads,** 305 x 305 x 19 mm of polyethylene | 6.7 | CALCULATED |
| Two ramps | 6 | ASSUMED, set-up study |
| Covers, straps, nets 8, rack over the cab 10, folding step 4, jack and wrenches 10 | 32 | ASSUMED |

## The spare wheel: ways compared

Without any change, wheel, ladders and ten anchors in the bed (the older count) leave roughly 50 to 65 kg without a place, by two layouts done by hand: table 11, seats 10, water 8 and 20 to 35 of belongings.

| Way | What it does | Verdict |
| --- | --- | --- |
| **Ladders on a rack over the cab, wheel flat in the bed** | Frees 195 L over the driver's side. Everything fits. 10 kg for the rack, in the truck. Ladders can be reached while hitched, first thing on arrival. A [Thule rack for this cab](https://therackshop.com/2017-2025-f-250-350-ford-super-duty-crew-cab-thule-crossbar-complete-roof-rack/) carries 165 lb, bars 27.5 in apart, $605; the load is 88 lb with step and tripod tubes | **Recommended** |
| 1. Wheel upright at the front of the bed | It stands 25 cm above the bed's sides, 10 above the neck's underside. The house's nose comes within 75 mm at **48 degrees** of turn and hits it at **52**; SAF-28 asks for 90. On a full-lock circle of 55 to 60 ft (ASSUMED, near a [listed range](https://www.autopadre.com/turning-radius/ford-f-350/2022-super-duty-srw-limited-crew-cab-8-box-2904)) truck and house settle at 53 to 65 degrees | **No: it would be hit in a tight turn** |
| 2. Wheel at home, plug kit, pump, roadside help | Saves 44 kg. A plug helps only with a small hole in the tread: [no repair for shoulder, sidewall or holes over 1/4 in](https://www.tirerack.com/tires/tech/techpage.jsp?techid=77). A burst tyre is what strands you. A usual [roadside plan](https://roadside.goodsam.com/plan-benefits/rv/standard) fits "your good spare" or tows; its page gives no waiting time and nothing for places without a phone signal | **No.** With a spare aboard, help or the owners can fit it. On a remote road without one, two people could wait many hours beside a road, with 12 L of water and without a way to move the house |
| 3. Things stay at home | 50 to 65 kg (110 to 145 lb): table and seats first, then 8 L of water, then 20 to 35 kg of hard belongings out of the owners' 120 | Works at once, costs the owners most. **Second choice** if a rack is not wanted |
| Wheel on the trailer | Its only place is where the battery box is; 44 kg more in the house | No |
| Anchors that stay in the ground at a regular site | 118 kg and their place free on trips between such sites | Good later; the build plan thread writes it |

All CALCULATED from ASSUMED sizes; `sim/loading/` has the turn sums.

**Still open for the rack:** a 2.50 m ladder on bars 0.7 m apart reaches over the windscreen, and wind lifts it there; its load must end 20 cm ahead of the cab's back wall, because house and cab come close when both tilt; the truck maker's limit for the roof is still to be found; lifting ladders of 11.6 kg to 2.1 m needs two people and a step; the ladders need two fixings each (SAF-08) that hold in wind at 55 mph.

- **Chocks, pads and prop: 34 kg instead of the 20 guessed.**
- **Example on published figures, not a purchase tip:** Ford F-350 of 2025, single rear wheels, crew cab, 8 ft bed, 4x4, 7.3 l gas, basic trim, all-terrain tyres. Rating 11,900 lb, sticker 4,796 lb before options (SOURCED in `truck-and-licence.md`, pull request 50). With this load, two people 150 kg and hitch kit 60, that leaves 1,526 kg for the hitch load; our least sticker, now 4,300 lb, leaves 1,301 (CALCULATED). At the highest hitch load the pages allow, 1,225 kg, the need is about 4,132 lb, or 4,242 with two people of 100 kg. **4,500 lb is the least (coordinator, 2026-12-25).** It was set when anchors rode along; it now leaves about 167 kg to spare. The rear axle has its own part below. **We have seen no real label. Read the label and weigh the empty rear axle.**
- **Tying down in the bed: still to be solved.** The load pulls with 2.5 kN at 0.8 g forward, 1.6 at 0.5 g sideways and **9.5 at 3 g upward;** with SAF-08's 1.5 that is 14.3 kN, held with any one fixing open (CALCULATED). Boxes B and C and the wheel would be bolted through the bed floor into its cross members, with rails on them for the rest; where that is allowed is a question for the truck's maker. The only cleat figures found are for a [Ford F-150](https://www.manualslib.com/manual/1236711/Ford-F-150.html?page=251): 275 lb between cleats straight across, 600 lb between cleats on a slant. Four cleats cannot hold it.
- **How dense:** boxes A, B, D, E and F hold about 215 L inside beside the water can, so 78 kg must average 0.36 kg a litre (CALCULATED). Books and tins do, plates and pans do not (ASSUMED).
- **Frost:** the 12 L reserve rides in the heated cab, as SAF-43 asks. The 8 L in the bed would freeze within half a day (ASSUMED): in frost leave that can empty.

## Does the rear axle stay within its rating?

**Yes on paper for a bare truck, still to be shown for any real one. Single wheels: 1,225 kg on the ball, this load, two people and a full tank leave 311 to 654 lb. The diesel Ram is the tightest: 85 lb if its published empty weight leaves out the fuel. Nothing here was weighed.** The load adds 3,696 lb to the empty axle with each thing in its place; 3,899 if all of it counted there (CALCULATED, `sim/loading/`).

| Bare truck, crew cab, 8 ft bed, 4x4 | Rating less empty axle, lb | Left, lb | Left if the published weight leaves out the fuel |
| --- | --- | --- | --- |
| Ford F-350 2025, gas, larger tyres | 4,350 | 661 | 466 |
| The same, diesel. Empty axle is a guess | 4,180 | 491 | 264 |
| Chevrolet 3500 HD 2025, gas | 4,332 | 643 | 448 |
| Ram 3500, gas | 4,094 | 405 | 210 |
| Ram 3500, diesel | 4,007 | 318 | 91 |

- **Without the entry steps and rails.** With them the load on the axle is about 3,850 lb with each thing in its place, up to 4,050 if all of it counts there: the diesel Ram then keeps about 155 lb, is about 70 short if its published weight leaves out the fuel, and fails at 4,050. CALCULATED by hand.
- **Fuel:** US rules count [a full tank in the curb weight](https://www.govinfo.gov/content/pkg/CFR-2022-title49-vol6/pdf/CFR-2022-title49-vol6-sec571-3.pdf). That the published axle weights follow this is still to be shown, so the last column takes a full 48 gallons off again.
- **Not in the sums:** options (a bed liner, a toolbox, a richer trim), the push of a hard stop, a load that is not even left and right. Any 200 lb over the axle use up most of the Ram's reserve.
- **Rating and empty weights** are SOURCED in `truck-and-licence.md` (pull request 50), partly from car listing sites. Ford's small tyres fail there.
- **Rule for buying:** rating less the weighed empty rear axle, full tank, all options on. **4,160 lb is the rule since 2026-12-29** (4,100 before): the newest load needs 4,115, or 4,158 with two people of 100 kg, if all of it counts on the axle. By it the gas Ram (4,094) and the diesel Ram drop out, unless the scale says otherwise. The scale decides.
- **People** are counted with 75 kg each. Two of 100 kg add only 42 lb to the axle, but then the whole load is about 4,235 lb. Use your real weights.

## In the cab: 54 kg, soft only

- **Six soft bags, 7 kg (15 lb) each at most:** three on the rear bench, each under a buckled belt; three on the floor behind the front seats. Clothes and bedding, nothing hard inside, nothing above the front seats' backs. Beside them on the floor two bags of 6 L of water in soft pouches.
- **Room:** makers publish seat room only. Rear hip and leg room in a crew cab: [Ford 64.7 and 43.6 in](https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Super-Duty-Technical-Specs.pdf); from a listing site [Ram 62.7 and 40.2](https://www.iseecars.com/car/2025-ram-ram_pickup_3500-dimensions), [Chevrolet 60.2 and 43.4](https://www.iseecars.com/car/2025-chevrolet-silverado_3500hd-dimensions). A bag of about 47 L is 60 x 30 x 26 cm; that six fit is ASSUMED; three end to end on the floor are longer than the cab is wide, so they stand or stack.
- **Crash, 20 g ASSUMED:** one bag pulls 1.4 kN (CALCULATED). A belt's anchor points are tested with [22 kN for a lap belt](https://www.law.cornell.edu/cfr/text/49/571.210), but a soft bag can slip out of a belt. **SAF-08 is unmet for the bags;** soft and light is what limits the harm.
- **Looked at and dropped:** 101 kg on a cargo plate in place of the bench, with table, seats and water. It fitted a plate made for a Ram, but no page gives a load for plate or tie points, and it would have pulled 20 kN.
- **Swapped with the house, changed 2026-12-25:** books, tools, tins, pots and food ride in the truck's boxes; sport things and laptops in the house's two aisle crates (`reports/gate-2/storage.md`, branch `gate2/storage`, all weights ASSUMED). In frost tins and jars change places with the sport things. By that list the boxes reach 69 of 78 kg and the bags 41 of 42: **110 kg in the truck, because room runs out first; 120 stays the most.** The house then carries 104.5 of its 150 kg. The sums here keep the upper figures. The table of places below follows once the new layout is merged.

**Never in the cab with people:** acid, nutrient salts, cleaning acid; gas bottles; loose batteries; anchors, chocks, tools, prop, tins, hard water cans, table, seats; anything loose or higher than the front seats' backs; anything in the front footwells.

## Order of loading

Under the neck there are 150 mm over the bed's sides, so **cans, prop and boxes go in and are tied before the truck backs under.** The ladders go onto the rack once everybody is out for good. Anchors, chocks, ramps and pads lie ahead of the house's front, open to the sky, because they are in use until the last hour and needed first on arrival. Chocks and ramps lie at the curb side, within 0.6 m of the bed's outer edge (CALCULATED); an anchor longer than 85 cm would not fit. The house's front edge is taken 350 mm ahead of the ball (`params/th01.yaml`; an older drawing says 150).

The prop comes out before the truck backs under, so it can lie under the neck. The spare wheel lies ahead of the house's front, under table and box A. Two people can take it out while hitched, but on the driver's side, mostly the side of the traffic, and 44 kg over the bed's side is heavy. Nobody has tried a wheel change.

## How the room was found

- **Bed:** 98.1 x 66.9 inches, 50.5 between the wheel boxes, 21.1 deep, SOURCED from [Ford's 2025 sheet](https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Super-Duty-Technical-Specs.pdf). Length, height and place of the wheel boxes ASSUMED.
- **Height:** the neck passes 150 mm over the bed's sides when level. Tilted 6 degrees, with 75 mm of air (SAF-28) and 20 mm for cover and straps, the lowest place allows 426 mm above the floor (CALCULATED). The whole bed counts as swept: at 90 degrees the raised part covers it.
- **Kept empty:** 600 mm wide from the tailgate to 450 mm past the ball for the coupler, and 800 mm beside the ball on the curb side for work on the chains. Both ASSUMED. **From the bed's side the chain points are 1.0 to 1.2 m away and half a metre down; an arm reaches about 0.7 m** (reviewer's sum, chain points ASSUMED 130 mm beside the ball). Someone would climb under the neck. Open: longer chain points at the bed's side.
- **SAF-28's 75 mm to the truck itself are unmet:** at 6 degrees the neck comes within 27 mm of the bed's side at the tail (reviewer's sum). Tilted both ways at once it would touch the side before any load. Trailer.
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
- These belongings put 13 kg on the hitch, the older plan of 270 kg put 17 (CALCULATED). The garden's 33 kg of water add 9. By the older sway sums 135 kg at the front wall added 66 kg to the hitch, at the rear wall they took 33 off; the front wall is now forbidden.
- **Garden water:** 33 kg stay on board, 25 in the storage tanks and about 8 round the plants, as the owner chose on 2026-12-25. Provisional until the garden thread shows that the pumps can draw from tanks that low.
- **Aisle on the road, until DEC-097's steps are built:** the folded rear steps and behind them the two crates. The ground panels, 110 kg, are out (DEC-093).

## A hook for the bed ladder

> **Replaced on 2026-12-25** by the ladder design of the roof panel thread, `reports/gate-2/escape-ladder-design.md` on branch `gate2/escape-ladders`: pivots lower on the wall, a leaning ladder, no legs. The sums below stay as the comparison.

**Result: a hook alone falls short. The ladder also needs two stand-off legs that rest on the wall about 650 mm below the sill** (the wall ends at about 700). Then a simple aluminium arm holds on paper. The first version of this page gave 3.4 times to yield; that was wrong, because it left out that a free ladder swings in under the climbers.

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

**Recommended to draw: A with stand-off legs,** deeper socket, a cap on it, and a check by lifting. **The foot is always tied.** Hooks and ladder must end under the sill, or the window cannot open: so the ladder leans, foot about 0.9 m out, on hooks that pivot ([ladder page](escape-ladders.md)). The sums above are for a ladder that hangs upright, the case when the foot finds no ground. **Still to be shown for either:** hook, socket, latch, the ladder's rail at the bolts, the wall behind socket and legs (it needs the shell's frame, not foam), fatigue, folded size, whether a tired person can lift it into place from outside. A [dock ladder bracket](https://tommydocks.com/products/quick-release-ladder-bracket) that works like B gives no load.

## Problems for others

1. **Chains out of reach** (above). Trailer.
2. **The neck prop found cannot do what we want.** The shop's page gives 5,000 lb but its expert says it only steadies and cannot carry the hitch load. If the prop must hold the neck when a leg fails, it has to be designed. Trailer.
3. **Pads of 19 mm under legs of 26 kN or more:** nobody has calculated them for soft ground. Trailer.
4. **Rack over the cab:** the truck maker's roof limit; clearance to the house when both tilt. Trailer.
5. **Tie points:** boxes bolted through the bed floor, and rated rails.
6. **The cab:** try six bags in a real one.
7. **Anchors:** none carried; six stay at each place, because the house has places for only six (strap bracket study, branch `gate4/strap-bracket`; coordinator, 2026-12-25). Only two of the six work on today's frame. On wet, soft or steep ground nobody sleeps there. **Test gear for the pull test (39 kg) has a place on paper:** the tripod's pads flat on box E with 17 mm to spare under the neck, hoist and tools in a new box G beside box C, the three tubes with the ladders on the rack. All sizes are guesses. It costs 47 kg of what the truck could carry.

**Checked** by separate reviewers, twice. First: 10 findings, worst: a ladder sum that forgot the climbers' overhang, anchors nobody could take out. Second, of the corrected plan and the cab: 15 findings, worst: the prop packed while people still slept over it, the tie-down sum, hard things right behind the driver, chocks out of reach, sleeping after a broken-off hitching without ladders. All acted on. Third, of this newest layout: 12 findings, worst: the water reserve in a bed that can freeze, straps only after the neck covers the load, ladders tied before the prop was in. All acted on. Fourth, of the wheel comparison, the rack and the leaning ladder: 11 findings, worst: the ladder step tested only the foot, the table lay in the way of the wheel's bolt, no jack aboard. All acted on. **These last corrections still need a second review.**
