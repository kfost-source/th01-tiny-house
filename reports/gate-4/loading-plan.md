# Loading plan for moving day (2026-12-25)

**Result: the bed holds its share on paper; the cab is not checked.** With the house's spare wheel and the two window ladders in the bed of an 8 ft truck, **half of the owners' 120 kg of belongings, the table and the seats have to ride in the cab.** So only two people travel, and the belongings must be dense and in small boxes, no pillows. Nothing was tried; most sizes are ASSUMED. **Two things stop a real moving day: nobody can reach the chains by hand as drawn, and nobody has shown that the cab holds 108 kg behind the driver.**

![Truck bed](../../sim/loading/truck.svg)

Script and numbers: `sim/loading/` (`plan.yaml`, `loading.py`, `results.txt`). Owners' page: [Packing for moving day](../../handbook/routines/8-packing-the-truck.md).

## In the truck: 350 kg (772 lb)

| What | kg | Label |
| --- | --- | --- |
| Belongings, half in the bed in five boxes, half in the cab | 120 | the owner's choice |
| House anchors, straps, drive machine 46, tools for the pull test 10 | 56 | ASSUMED, from the coordinator, in review |
| Spare wheel of the house with its carrier | 44 | ASSUMED, DEC-015 |
| Table 11, two seats 10 | 21 | ASSUMED, interior list |
| Drinking water | 20 | CALCULATED |
| **Four chocks** | 16.4 | SOURCED: [9 lb each](https://www.webstaurantstore.com/wheel-chock-8x8x12-9lb/829WC689B.html), shipping weight |
| **Two ladders with arms and stand-offs** | 17.5 | SOURCED ladders 12.7, CALCULATED arms, ASSUMED stand-offs |
| **Neck prop** | 10.9 | SOURCED: [Ultra-Fab tripod, 24 lb](https://www.etrailer.com/p-UF19-950400.html) |
| Empty diesel cans, ground panel anchors | 8 + 8 | ASSUMED, DEC-028 |
| Shore cord and surge guard | 7.5 | ASSUMED, electrical list |
| **Four pads,** 305 x 305 x 19 mm of polyethylene | 6.7 | CALCULATED |
| Two ramps | 6 | ASSUMED, set-up study |
| Covers, straps, nets | 8 | ASSUMED |

- **Chocks, pads and prop: 34 kg, not the 20 guessed.**
- **Truck's sticker:** with two people 150, hitch kit 60 and this load, a sticker of 4,200 lb leaves 1,345 kg (2,965 lb) for the hitch load (CALCULATED). **4,200 lb is our wish, not a truck:** the example truck in `gooseneck.md` has 2,954 to 3,807 lb, which leaves 780 to 1,167 kg. The rear axle's own rating is not checked.
- **Tying down:** the bed's load pulls with 1.8 kN at 0.8 g forward, 1.1 at 0.5 g sideways and **6.9 at 3 g upward** (CALCULATED). SAF-08 asks for two fixings on everything over 2 kg, holding with one open. Tie points in truck and cab are not known. In a crash the boxes behind the driver pull far harder: only rated anchor points will do.

## Order of loading

Under the neck there are 150 mm over the bed's sides, and a ladder is 2.45 m long. So **ladders, cans and boxes go in and are tied before the truck backs under;** anchors, chocks, ramps and pads lie ahead of the house's front, open to the sky, with nothing on top, because arrival needs them while the house is still hitched. The first plan had the anchors under the neck, where nobody could have taken them out.

## How the room was found

- **Bed:** 98.1 x 66.9 inches, 50.5 between the wheel boxes, 21.1 deep, SOURCED from [Ford's 2025 sheet](https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Super-Duty-Technical-Specs.pdf). Length, height and place of the wheel boxes ASSUMED.
- **Height:** the neck passes 150 mm over the bed's sides when level. Tilted 6 degrees, with 75 mm of air (SAF-28) and 20 mm for cover and straps, the lowest place allows 426 mm above the floor (CALCULATED). The whole bed counts as swept: at 90 degrees the raised part covers it.
- **Kept empty:** 600 mm wide from the tailgate to 450 mm past the ball for the coupler, and 800 mm beside the ball on the curb side for work on the chains. Both ASSUMED. **From the bed's side the chain points are 1.0 to 1.2 m away and half a metre down; an arm reaches about 0.7 m** (reviewer's sum, chain points ASSUMED 130 mm beside the ball). Someone would climb under the neck. Open: longer chain points at the bed's side.
- **6 degrees both ways at once** leaves 358 mm, not 426 (reviewer's sum). The neck would already lie on the bed's sides then, so the load is not what it hits first; SAF-28's 75 mm to the truck itself is not met in that case.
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

Load: **3.34 kN,** the ladder's whole label of 750 lb. Two people of 100 kg with half a g on top are 2.94. Seventy per cent on the worse side, ladder 180 mm off the wall for toes, climbers 350 mm outside it, side wind 0.4 kN an arm. All ASSUMED. Arm: 12 x 60 mm flat bar, 1.9 kg a pair. All results CALCULATED, by hand sums:

| Case | Arm | Pull of the socket out of the wall |
| --- | --- | --- |
| Hanging free | 172 N/mm², **1.4 times to yield: not enough** | 6.2 kN |
| With stand-off legs | 58 N/mm² | 3.4 kN, and 1.3 kN push where the legs rest |
| The same with side wind | 108 N/mm², 2.2 times | not worked out |

| | **A. Drop-in arm, simply made** | **B. Arm with a pin, simply made** | Bought: [Acro swivel roof hook](https://images.thdstatic.com/catalog/pdfImages/1a/1a876941-ca81-4726-89dc-546ed04780c8.pdf) |
| --- | --- | --- | --- |
| How | The arm stays on the ladder and swings out. A hook drops 40 mm into a flush steel socket under the sill; a spring latch stops it lifting | The same arm in a flush lug with a 12 mm stainless pin and a second bearing 60 mm away | Hooks over a roof ridge |
| Weak point | **At least 10.5 kN on the hook's 40 mm;** a deeper socket helps | Pin 2.9 times to yield in shear | **300 lb label (1.33 kN): under our 1.5** |
| Hanging it, alone | Lift, drop, hear the latch | Hold 9 kg with one hand and push a pin with the other, twice, on steps | not for a wall |
| Can go wrong | Ice or dirt in the socket; latch not in | A pin lost, or left out unseen | |

**Recommended to draw: A with stand-off legs,** deeper socket, a cap on it, and a check by lifting. **Not shown for either:** hook, socket, latch, the ladder's rail at the bolts, the wall behind socket and legs (it needs the shell's frame, not foam), fatigue, folded size, whether a tired person can lift it into place from outside. A [dock ladder bracket](https://tommydocks.com/products/quick-release-ladder-bracket) that works like B gives no load.

## Problems for others

1. **Chains out of reach** (above). Trailer.
2. **The neck prop found cannot do what we want.** The shop's page gives 5,000 lb but its expert says it only steadies and cannot carry the hitch load. If the prop must hold the neck when a leg fails, it has to be designed. Trailer.
3. **Pads of 19 mm under legs of 26 kN or more:** nobody has calculated them for soft ground. Trailer.
4. **Spare wheel:** it takes a quarter of the bed. Hung under the house it would free room for boxes, for 44 kg more in the house. Weight and trailer.
5. **The cab:** measure a real one, with its anchor points.
6. **Anchors:** six assumed; the number is in review.

**Checked** by a separate reviewer: 10 findings, worst: the ladder sum above, anchors nobody could take out, ladders that could not go in last, chains out of reach. All acted on; **the corrected plan was not reviewed again.** Height, sums and sources agreed.
