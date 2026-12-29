# A light rack for the garden

2026-12-25, version for floor plan 5. Design stage: hand sums, FEM and trial still to come. `python garden/rack.py` gives every number, [garden/rack_parts.csv](../../garden/rack_parts.csv) is the parts list, `python garden/rack_drawing.py` makes the drawing.

**Result: about 96 kg dry, without a mushroom box** (98 with liners of 1.6 mm, until 2026-12-27). The longer rack of plan 4 had 114 kg by the same count, so 18 kg less. Range about 85 to 110 kg. Price about 4,500 USD. **SAF-08 is still to be shown,** so this list is for drawing and weighing; buying waits.

![The rack from the walkway](garden-rack.svg)

## The rack on floor plan 5

| Part | Size and place, mm | kg |
| --- | --- | --- |
| Tray rack | x 1,600 to 3,130; front rail and back rail 1,530 long; feet at x 2,165 and 2,901 | |
| Leaf tray | x 1,668 to 2,118, y 0 to 780, level, 0.35 m² | 2.9 |
| **Root tray, one piece** | x 2,123 to 3,098, y 0 to 780, 0.76 m², tilted 4% both ways to its front corner on the walkway side ([why](garden-open-points.md)) | 5.4 |
| End frames, z 543 to 2,425 | x 1,600 to 1,625 and 3,105 to 3,130 | 8.9 |
| Rails, feet, gutter, outlets, packers, baskets, net | | 12.9 |
| High shelf, **one** | x 3,206 to 4,203, pan at z 1,655, four loose trays | 8.0 |
| Low shelves, three | as before | 14.6 |
| Lamps | 28 light strips at 28 V, four supplies | 17.3 |
| Fixings, and 12% for what is still unlisted | | 25.8 |
| **Together** | | **96 kg** |

Wet clay and roots, mats, plants and water come on top, as before.

**Growing area:** leaves and shoots 1.79 m² (high shelf 0.44, low shelves 1.00, leaf tray 0.35), root tray 0.76, vines 1.55: **4.1 m²** (4.11 in the food count).

**Does it hold on the road?** 3 g up and down, 0.8 g forward, 0.5 g sideways; 1.5 is asked; one fixing open. CALCULATED by hand.

| Part | Times what the road asks |
| --- | --- |
| **End frame's middle tie, with a whole foot gone** | **1.5,** the least |
| Vines' top rail, lamp rods hung on it | 1.7 |
| Root tray in one piece, rims included | 1.7 |
| Rear end frame between its wide wall bolts | 1.9 |
| Front rail with a whole foot gone | 2.5 |
| Clips of the root tray | 2.6 |
| All others | 3.1 and more |

**Wall and floor, each insert, 1.5 included and one open:**

| Insert | Force | Before |
| --- | --- | --- |
| Floor, under a front foot, pulled up | 1,124 N | 1,117 |
| Back rail, up or down, six fixings | 670 N | 674 |
| **Front end frame,** pulled out | 1,046 N | 1,042 |
| **Rear end frame,** pulled out | 604 N | 1,042 |
| High shelf, pulled out / up or down | 411 N / 199 N | 650 / 412 |
| Low shelves, each wall nut | 853 N | 871 |
| Back rail, pulled out when braking | 282 N | 284 |
| Vine gutter | 155 N | 155 |
| Vines' top rail, each end, on the end frames | 467 N | 365 |

**Places of the wall bolts,** sun wall:

| Part | x | z |
| --- | --- | --- |
| Front end frame | 1,585 | 1,000 and 1,950, beside the window |
| **Rear end frame** | **3,117,** through the upright | **690 and 2,335,** below and above the window's hole ([garden page](garden-draft12.md), section 6). The upper one shares a plate with the garden front's rail B: x 3,085 to 3,235, z 2,305 to 2,425 |
| Back rail | **1,640, 1,922, 2,204, 2,486, 2,768, 3,050** (282 apart; the last one 40 forward, so that its plate x 2,990 to 3,110, z 485 to 585 stays under the rack's lower plate) | 530 |
| High shelf | 3,219 and 4,190 | 1,630 and 1,920 |
| Vine gutter | 1,700, 2,150, 2,600, 3,050 | 705 |

**The rear plate stays above the window:** hole to z 2,300, plate from 2,305.

**Still to come:** joints, twist, loads in two directions at once, FEM, the pull test of an insert, the damp test of the light strips.

## The longer rack of plan 4: how the design came about

**From here on lengths, weights and forces belong to plan 4** (trays to x 3,580, two high shelves, `garden/rack_plan4.py`). The way it is built still holds.

**Result: about 130 kg instead of the 155 kg in the weight list, 26 kg (57 lb) less.** The range is about 113 to 146 kg, so the goal of 135 kg is met at the likely value. **It has two high shelves, not three** (adopted provisionally, 2026-12-25, because nobody reaches a third); that also takes up to 10 kg of wet mats and leaves off the wall on the road. How much of that leaves the weight list is still to be settled, perhaps 3 to 6 kg. Weights of tube and sheet are SOURCED; lamps, clips, gutters, inserts and "not listed" are ASSUMED. Price about 5,100 USD, 2,050 of it lamps.

**It may go to CAD as a starting point. It is still to be shown to meet SAF-08, and nothing should be bought from it.** This is the third version. Two separate reviews found that posts stood in the trays, wall forces were too low, thin rims buckled, nothing held the plants down, and joints would work loose. The corrections are in; the last ones are still to be reviewed again.

## What the 155 kg were

| In the weight list | kg | This design | kg |
| --- | --- | --- | --- |
| Root trays with vines above | 90 | Trays, rails, end frames, lamp rails, vine gutter | 36.7 |
| High shelves | 30 | Two shelves with gutters, 600 mm deep, eight loose trays | 17.3 |
| Low shelves | 20 | Three shelves, watered by hand | 15.4 |
| Lamps, fixings | in the above | 10 strips of 23 W, 6 bars of 70 W, supplies, clips; joints, ledges, bars, inserts, bonding | 32.4 |
| First mushroom box | 15.5 | Unchanged, not designed here | 15.5 |
| Not listed | 0 | 12% | 12.2 |
| **Together** | **155.5** | | **130 kg** |

**Not in either number, and still in the weight list on their own:** wet clay and roots 35 kg, other wet mats 10, plants 15, water in channels 8, the garden's glass front 30 (taken to include the front of the high shelves), tanks 25, return pipes, third mushroom box 10. **The rack must not carry the glass front;** nobody has drawn how that is held.

## Three ways compared

| | Weight of frames and trays | For | Against |
| --- | --- | --- | --- |
| Slotted aluminium profile | about 10 kg more (ASSUMED) | Easy to change | Slots hold wet dirt and slime |
| Stainless wire shelves | about 25 kg more (ASSUMED) | Bought ready | Water drips through; trays still needed |
| **Closed tube and pans that carry themselves** | as above | Smooth, few parts, light | Pans must be folded by a shop |

## How it is built

- **Pans:** folded aluminium 1.27 mm, 35 or 60 mm rim with a 15 mm lip on top against buckling, three thin ribs below (two in the low shelves). They carry themselves from end to end, so shelves need no beams. Without ribs the floor of a tray would sag 21 mm and hold a puddle; with them 0.2.
- **Liner:** food-contact HDPE, 1.0 mm (1.6 before), supplier still to be found; it lies on the pan and carries nothing by itself. **The plant food water is meant never to touch metal, and the liner lifts out for scrubbing.** How liner, gutter and outlet join is still to be drawn. Aluminium anodised, tube ends capped. Copper in the plant food eats bare aluminium, so a scratched pan has to be looked at.
- **Gutters:** at both ends of each high shelf and at the front and back of each tray, an outlet of 25 mm in each corner. **Water enters in the middle of a shelf and runs both ways.**
- **Frame:** tube of 1 inch, front rail and its feet 1 1/2 inch, wall 1/8 inch.
- **What holds the plants down:** two cross bars over each pan, each with two fixings. Without them 3 g would throw liner and plants out, beside the walkway.
- **What carries the shelves:** a ledge angle on each rung. The clips only stop a pan from lifting or sliding; they are bolted low through the rim with a second strip behind it, never over the thin lip.
- **Bolts:** stainless M6 with lock nuts and a stated torque, metal spacers inside the tube. **Plastic only under heads and plates, never where a bolt presses on its hole:** there it would creep and the joint would loosen. The end frames beside the window have four bolts to a joint, pairs 60 mm apart, a plate on both sides. **A bonding strap on each frame,** as SAF-09 asks.
- **End frames** stand beside the window and are bolted to the solid wall there. They carry the ends of the front rail, both lamp rails and the vines' top rail. Nothing stands in front of the trays.
- **Two front feet** at x = 2,165 and 3,245 mm, in front of the drinking water tank. The rail runs at 505 mm, just above the tanks. **The drinking tank, 1,110 mm long, cannot come out between them (1,042 mm):** one foot has to be unbolted.
- **Low shelves** have six fixings: four nuts on the wall and one floor bolt at each front foot. All six come off so that the dosing machine can roll out. Their back hangs on the wall and does not stand on the wheel cover. They stay off the nutrient loop: water cannot run back from there across the walkway. **An option, not counted:** the cabinet study's bay panel can replace one of their end frames, 3.6 kg less.
- **The far drain of the high shelves** must cross above the dosing machine; behind it and beside it there is no room. The lowest shelf stands at 1,505 mm. **For one pipe without a joint, in an open sleeve with 15% fall, two things must change: side wall 1 beside the machine is notched from 1,295 down to 1,250 mm, and the lowest rungs go up to 1,315.** Otherwise the shelf has to rise by 80 mm. This section is to be drawn first. The sleeve ends past the machine's edge over the floor tray, where the leak sensor feels a drip (plumbing thread's proposal). The shelves stand 310 mm apart; about 220 mm are left for plants.
- **Heights for CAD (ASSUMED):** low shelves' pans at 230, 600 and 970 mm, lamps 270 above each. High shelves' pans at 1,505 and 1,815, lamps 255 above; above 2,090 the room stays empty. Lamp bars over the trays hang with their undersides at 1,320 and 1,820 mm, in the middle of the tray's depth (y 400), never nearer to the front than y 500.
- **No shelf behind the slot** (climate thread, 2026-12-25). A light shield there only if a measurement in the dark asks for it, and only if 1,120 cm² stay free all along the gas's way.
- **Lamps:** on the shelves coated strips of 480 mm on an open anodised rail, two to a shelf, from a separated 28 V supply with a cut-off at 30 V. Over root trays and vines six finished 120 V bars of 1.2 m with IP66, on two 5 mA switches. See [garden-lamps.md](garden-lamps.md).

**Growing area 2.28 m² for leaves and shoots, 24% less than the 3.0 the food plan counts on.** High shelves 0.88 in loose trays, low shelves 1.0, one leaf tray 0.4. The two root trays and the vines come on top. Gutters, frames and rims take the difference.

## Fit to the third floor plan (gate2/interior-short d357b2d)

`python garden/fit_plan.py` lays the rack's and the garden front's real parts over the plan's boxes. CALCULATED.

**Result: the rack fits, but nobody can reach the back of the high shelves, and the top one hardly at all. So the top shelf is out.** Proposed with the interior thread, adopted by the coordinator, provisionally. Growing area for leaves and shoots then **2.28 m² instead of 2.79, all of it within reach.** Trays and low shelves stand where they stood; the high shelves moved 23 mm to the rear with the dosing machine.

| Hand gets in from the shelf's front, of 600 mm (person of 1.65 m, arm 650, bent over the rim, ASSUMED) | Lowest, plants at 1,580 | Middle, 1,890 | Top, 2,200 |
| --- | --- | --- | --- |
| Standing against the leaves, table away | 392 | 114 | **not at all** |
| The same on a step of 200 | 477 | 302 | not at all |
| The same on a step of 400 | 455 | 449 | 201 |
| At the table with its flap down, no step | 166 | not at all | not at all |

**The two shelves that stay get four loose trays each, 400 x 275 mm, in two rows,** in place of plants on one large mat. Water drips in at the middle, each tray runs out over its open end into the gutter, the pan below stays as the catch. The front tray lifts out (about 2.5 kg wet), the back one is drawn forward by its rim. A step of 200 is enough. How water spreads in them is still to be tried.

| Three ways | High shelves | Leaves and shoots in all | Rack, dry | Pull on one wall insert, 3 g up and 0.5 g outward together | Lamps and their cooling | Food |
| --- | --- | --- | --- | --- | --- | --- |
| Three shelves, loose trays | 1.32 m² | 2.72 | 3 kg more | **1,349 N** | 2.8 kWh/day | 92 g/day |
| Half a top shelf | 1.10 | 2.50 | 2 kg less | 1,160 N | 2.3 | 77 |
| **No top shelf** | **0.88** | **2.28** | **6.5 kg less, and up to 10 kg of wet mats and leaves** | **970 N** | **1.9** | **62** |

Leaves at 14 mol/m² a day, yields ASSUMED. **The top shelf gives about 31 g a day for 0.9 kWh, a climb of 400 mm beside the hob, and pushes the wall past its target of 1.1 kN.** It is the easiest thing to give up. The room above stays empty: nothing may be stored there without new sums.

- **The table has to be put away for harvesting the high shelves.** A folding step of 200 mm, about 2 kg (ASSUMED). The seats are 450 high and soft: nobody stands on them.
- **The small off-grid garden loses nothing:** its one lit shelf is the lowest.
- **Clear width between the front uprights: 949 mm;** outside 1,000 (x 3,636 to 4,636). The two leaves, about 497 wide, run in front of the uprights. **They may weigh 5.2 kg in all with tracks and foot rail.** If 2.8 kg of blind hang there too, the pull rises to about 1,080 N.
- **For the food sums: 2.28 m²,** of it 0.88 on the high shelves, 1.00 on the low ones, 0.40 in the leaf tray.
- **The low shelves and trays were not checked for reach;** both are low and open to the walkway. Parts list, drawing and the 130 kg show two high shelves.

### Corrections for version 4

| | Now | Wanted | Why |
| --- | --- | --- | --- |
| 1 | Dosing machine from x 3,639 | **from 3,646,** side wall 1 and shelves with it | 1 mm to the front's rear post at 3,638 is no clearance. 33 mm stay to the rear wall |
| 2 | Foot of that post: an angle on its rear side to x 3,689, 51 high | Wheels clear of it. **Both angles and both bolts have to stay,** the post needs them | The machine's front wheels roll out at about x 3,680. The interior thread asks for the machine 17 mm further back; then about 23 mm stay to the rear wall |
| 3 | Shelf over the rear window from y 620 | **from y 660** | It cuts 22 mm into the leaves of the high shelves, x 4,426 to 4,636. It also blocks the hand to the top shelf there |
| 4 | Garden trough to x 4,600 | to 3,600 | Settled with climate; else it hangs before the machine and the leaves |
| 5 | Far bench x 3,260 to 3,620, y 870 on | A place away from the front, or gone | Under the trough, 26 mm before the garden front and its lower opening; 316 mm of way left to the low shelves |
| 6 | Side wall 1 straight at z 1,295 | Notch to 1,250 for the drain; removable gas-tight piece from y 620 to 806 | Drain of the high shelves; gas |
| 7 | Climate box at the front post | Notch 40 x 45 mm from z 2,110, and 100 x 180 at the ceiling for the post's plate | Overlap 28 mm; the plate meets both climate boxes |
| 8 | Third mushroom box; 15.5 kg for the first | **Both out of the first build** (coordinator, 2026-12-25) | **About 25 kg less.** The space of 400 x 550 x 800 mm is free: seed, mats and pots, no salts, because the inverters are above |
| 9 | Nothing | A folding step of 200, 2 kg; sun bench (x 4,300 to 4,660) and stowed table out of the place where one stands to harvest | Reach |
| 10 | Dosing machine base: nothing drawn; sun bench from y 640 and stowed table from y 620 stand in it on the road | Two end bars, two wall shoes, two front legs on a foot each, y 650 to 730 free for the road at the machine's new place; about 22 kg in place of 20 | [garden-dosing-base.md](garden-dosing-base.md); the wall section comes after this plan |

Still true: 702 mm of walkway between front and low shelves; the low shelves unhook before the machine rolls out; tanks of 43 L stand 324 and 442 mm high in their boxes.

**Are 156 L enough for a day?** Two different questions:

- **No new water from the dosing machine for a day: yes.** From its lowest level before a refill (21 L) each loop lasts at least 40 hours on a normal day and 30 in July, lamps on.
- **Circulation pumps off for a day: no, and more water would not help.** What counts is the water in mats and clay: about 24 hours for leaves, 12 for vines, 6 for sweet potatoes on film, with the lamps off and no heat; less than half of that with lamps on. After one hour without pumps the lamps should go off.

## Gas under the trays

A leak of the garden climate unit could collect under the trays. The climate study accepts an always-open slot 612 to 674 mm high in the glass front (the pans' rims end at 603) if nothing below it can light gas. **SAF-25 stays unmet until a test.**

| Below the slot, behind the glass front | What it must be |
| --- | --- |
| Three circulation pumps | Low voltage, brushless, potted, no switch or plug at the pump; to be chosen |
| Level switches in the tanks | Sealed reed contacts at signal current only |
| Loop valves | Potted coil, no contact inside. Their relays sit above the slot, outside |
| Level unit, lamp supplies, all relays, all plugs | **Not here:** above 700 mm and outside the front |
| Water treatment and drinking water pump, x 3,290 to 3,570 | **Usual pumps of this kind have brushes and a pressure switch: both can spark.** To be settled by the plumbing thread: brushless and an electronic switch, or outside |
| Leak sensors on the floor | Signal current only |

**The dosing machine does not stand under the trays.** It stands beside them, behind side wall 1, and reaches from 175 to 1,255 mm, so most of it is lower than the slot. It has pump motors, relays, two contactors and a fan, was not made for gas, and is not changed. So:

1. Side wall 1 is gas-tight from the floor to 1,250 mm, 576 above the slot, every hose and cable through it sealed. Only the drain's notch from 1,250 to 1,295 is open. It ends at y 620, the glass front begins at 801: **the end between them has to be closed too,** gas-tight but removable, because the machine rolls out past it.
2. The "refrigerant" signal cuts the machine's power by a relay outside the garden and keeps it off. **For the water this is believed harmless, still to be shown:** its slow valves need a minute of power before they can close by themselves, and VT-17 did not try a power cut in the middle of a batch. After such a cut the machine sends 16 to 33 L to the drain once somebody presses OK (interface study, simulated), so drain, tray and waste tank are looked at first. **It is not proof against a spark:** the machine's own contactors drop out and its valve motors run on for seconds just then. So the signal must come early, at a small part of the burnable limit. The same relay could serve the acid alarm of VT-17; that signal is still to come.
3. The same signal cuts everything under the trays. Roots then last as above.

4. The slot begins only 9 mm above the trays' rims: **no plants, clay or bars in the strip behind it.**
5. **A gas sensor near the floor under the trays.** Below the slot stands about 0.45 m³ of free air; about 0.14 kg of the refrigerant would fill it to the burnable limit (limit from memory, 0.31 kg/m³). A dead sensor counts as gas. Power comes back only after that space is aired and somebody has looked.

**The larger danger is not under the trays.** The garden unit's trough, x 1,600 to 4,600, is meant to let leaked gas down as a thin curtain **outside** the glass front. A third of it would hang 235 mm in front of the dosing machine, which has a fan that draws in air. **Decided with the climate thread, 2026-12-25 (calculated, in review):**

- The trough ends at x 3,600. A sensor near the floor, an early cut-off, and the cut-off relay outside the machine and away from both troughs.
- Gas that has mixed on its way out of the garden is no danger to the machine. **Gas from under the trays is: up to 147% of the burnable limit.** So the gap at the floor opens only at the front door's end, 1 m or more from the machine, x 2,600 or less.
- The slot stays at 612 to 674 mm.


## Does it hold on the road?

Loads of SAF-08: 3 g up and down, 0.8 g forward, 0.5 g sideways, 1.5 times on yield, one of two fixings open.

| Part | Times what the road asks (1.5 needed) |
| --- | --- |
| **Front rail with a whole foot gone** | **1.9** |
| **End frame's middle tie, with a whole foot gone** | **1.5** |
| Its joint, tube wall at the bolts | 2.0 |
| Pan of the high shelves / of the trays, rims included | 3.1 / 3.7 |
| Front rail as built | 4.6 |
| Clip that holds a tray down | 2.8 |
| Rung joints of the high shelves, bolts and tube wall | 4.7 |
| All other parts | 5.1 and more |

Hand sums; twist and loads in two directions at once are still to be checked. A rung joint with one of its two bolts open turns like a hinge; the other two rungs then hold the shelf's front (5.4).

**The weak point is not the rack but the house wall,** a thin skin on foam. Each insert must hold, 1.5 times included and one open:

| Insert | Force |
| --- | --- |
| Floor, under a front foot, pulled up | 1,117 N |
| Wall, back rail, up or down | 674 N |
| Wall, back rail, pulled out when braking | 284 N |
| Wall, high shelves, pulled out | 650 N |
| Wall, high shelves, up or down | 412 N |
| Low shelves, each wall nut | 871 N |
| Wall, end frame beside the window, pulled out, a whole foot gone | 1,042 N |
| Wall, vine gutter | 155 N |
| Vines' top rail, on the end frames since 25 December, each end | 365 N |

**The two leaves in front of the high shelves may hang on the shelves' end frames,** plates bolted to the front uprights near the rungs, latched on the road; nobody leans on an open leaf. **With three shelves that is too much for the wall once 0.5 g outward acts at the same moment, 1.35 kN; with two it is 0.97** (table above). The front's large leaves stay off the rack.

It is still to be shown that wall or floor hold this. **First targets for the shell study, rounded up: 1.5 kN pull in the floor; 1.1 kN pull and 0.7 kN sideways together in the wall.** The strip between window and high shelves gets two pulls at once; its plates must be staggered or narrower, because 100 mm reaches the window hole. Potted inserts with a 100 x 100 x 2 mm plate behind the skin, and a pull test.

### Places in the walls, for the list of fixing points (2026-12-25)

Room measure of floor plan 3. Plates by the shell thread, 120 x 120 mm.

| Part | Place | Change |
| --- | --- | --- |
| End frames beside the window | sun wall, x **1,585 and 3,595,** z 1,000 and 1,950, plate **80 wide, 180 high** | The bolt sits on a tab 23 mm outside the frame, so 35 mm stay to the window's hole. About 1.4 kN with the vines' rail, perhaps 2.3 on the bolt because the tab pries (reviewer). **Shell has given no value for this plate** |
| **Top rail of the vines** | **No wall plates.** It hangs between the two end frames, 40 mm or more off the wall | **Two bolts at each end.** Free span 1.98 m, 1.7 times what the road asks (1.5 needed); it sags about 9 mm. The end frame's middle tie has no reserve left with it (1.5). Leaves room for a fire curtain's roll |
| Vine gutter | sun wall, x 1,700, 2,300, 2,880, 3,480, z 705 | New; 35 mm under the window's hole |
| Side wall 1 | sun wall x 3,621, z 800 and 1,180; floor x 3,621, y 355 and 450 | New. A soft seal all round; bolts sealed, because gas must not pass |

## What is still to be shown

- Years of shaking: only single hard bumps are checked. Bolts can work loose; look at them before each move.
- Joints, holes, the way of the drains, and a section through gutter and rung.
- **The shelf lamps are our own build,** not a listed product: damp test, heat and safety approval are open. All lamps together give about 2.8 µmol per joule from the battery; the food plan counts on 3.2.
- That the pans work as one stiff deck when braking: only if their clips pass the force on low at the rim.
- Aluminium in warm wet garden air for years. The liner and the washers are the answer on paper only.
- The two plates of 80 x 180 mm: shell gave a value only for 120 x 120.
- The floor plan is a third version, review still due. The weights are not put into `params/th01.yaml`; that is for the requirements and weight threads.

**Fit and reach were checked** by a separate reviewer, five findings: the arm went through the rim, the wall got only one direction, both feet of the front's post are needed. Acted on, second review still due.

## Next

CAD of the rack on Kurt's computer; pull test of an insert; a damp test of the lamp strip; the third mushroom box and the glass front.

**Sources, read 2026-12-25:** [1 in tube](https://speedymetals.com/p-4681-1-sq-wall-sq-tube-6063-t52-aluminum.aspx), [1 1/2 in tube](https://speedymetals.com/p-4678-1-12-sq-wall-sq-tube-6063-t52-aluminum.aspx), [thin tube, weight only](https://www.metalsdepot.com/aluminum-products/aluminum-square-tube), [aluminium sheet](https://speedymetals.com/p-1938-005-5052-h32-aluminum-sheet.aspx), [HDPE sheet](https://www.usplastic.com/product/1-16-x-48-x-96-hdpe-sheet/46010), [LED strip](https://www.digikey.co.uk/en/products/detail/bridgelux/BXEB-L0560Z-30E4000-C-D3/13181791). **Ready-made fallback for the shelves:** [AC Infinity S16](https://acinfinity.com/hydroponics-growers/ionbeam-s16-full-spectrum-led-grow-light-bars-samsung-lm301h-evo-16-inch/), four bars of 406 mm, 42 W, splash-proof, 90 USD, 1.6 kg ([weight](https://hydrobuilder.com/products/ac-infinity-ionbeam-s16-full-spectrum-led-grow-light-bars-4-bar-kit-16-inch)); one kit a shelf, about 3 kg more in all, but on house voltage. Yield strengths are usual handbook values, not read off a data sheet.
