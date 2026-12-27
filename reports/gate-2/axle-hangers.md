# Axle hangers: long life misses on paper; lighter frame; two holes in the floor

> **WAITS FOR A REDESIGN. Drawing or building from this page is forbidden for now.** A fresh reader found the wheel's straight push missing in the sum at the bolts: the life there is **1.02 of the limit, over it,** where 0.96 stood (CALCULATED). The rear tank's vent of section "Two holes" is withdrawn too. 2026-12-27, shared numbers.

2026-12-27, trailer. Design stage: SIMULATED on the computer and CALCULATED by hand from ASSUMED sections; a shaker test of one real hanger comes next. Decision: [DEC-074](../../decisions/DEC-074.md).

## In short

1. **The clamp round the axle tube is withdrawn.** Real tubes have round corners. A shoe can only stand on the flat between them, about 10 mm inside the walls, so tight bolts bend the tube to its yield, by hand. The bolts lose their pull there, and the long life rested on that pull.
2. **New: each hanger plate is welded all round the axle tube by the axle's maker,** before the rubber goes in, and bolts to the rail as before. The axle tube's wall grows from 6.4 to 9.5 mm.
3. **Life on paper misses: 1.02 of the limit at the bolts to the rail, a hand sum, and 0.79 beside the weld when its edges are ground.** With the weld's edges left as welded it is 1.03, over the limit. So grinding is part of the design.
4. **These numbers have no safety factor.** The code asks 1.35 where a crack would endanger people; with it they become 1.37 and 1.07, over the limit, and 1.39 beside a weld left as welded. **A shaker test of a real hanger decides, before anybody rides on it.**
5. **The hangers save no weight:** 101 kg with the thicker tubes, 97 before. The first model promised 23 kg less and was wrong.
6. **47 kg come out of the frame's list,** 42 of them booked for parts that neither the drawing nor a strength sum has.
7. **The house's likely sum falls to 5,639 kg of 5,670, 31 under** (revision 29, with plumbing, wiring, garden and climate in). The middle of the estimates stays over the limit; the shared numbers set both.
8. **The heater's floor hole has a place, and every beam stays whole.** The rear tank's two holes wait, see below.

## Cures compared

Stress at 1 g in MPa against what lasts 80,000 km three times. Weight for all four, against the drawing of 2026-12-26 (97 kg).

| Cure | Stress of limit | Use, 1 allowed | kg |
| --- | --- | --- | --- |
| 0. As drawn, clamp with shoes and strap | 74 of 67 | 1.10 | 0 |
| 1. Same shape in 16 mm plate | 51 of 67 | 0.75 | +23 |
| 2. Rib welded across over the notch | 39 of 43 | 0.90 | +6 |
| 3. Tube free to lean in its clamp | small | rails fall to 1.26 of 1.5 in a 0.5 g side push | about -4 |
| 4. Bolts press the tube against a wide seat | tube 513 of 317, elastic, when tightened | withdrawn | -17 to -23 |
| 5a. Plate welded only along the tube's sides | about 3 times the limit in the model | 3 (side run, outside the evidence file) | about -30 |
| **5b. Plate welded all round the tube, edges ground** | **50 of 63 in the model** | **0.79** | **+4** |

- Rows 0 to 2 are hand sums of the plate alone, with the loads of the thicker tube. Their clamps stand on the tube's round corners too, so they are only as good as a clamp still to be found. Shoes shaped to hold the corners are one way, still to be looked at.
- The earlier 0.25 came from adding moments without their signs.

## The welded plate

- **Shape:** 12 mm steel of 460 yield, 450 wide at the bolts, 340 beside the tube, closing under it at z 195. Fillet weld of 10 on both faces, all round, both edges ground.
- **Why the thicker tube:** the wheel bends the tube, and the weld holds the tube's top stiff there, which more than doubles the stress. With a wall of 7.9 the edge stands at 1.26 as welded (side run, by author and reader), with 9.5 at 1.03.

| Plate, weld and tube as one solid | Result |
| --- | --- |
| Life, tube beside the weld, rear: as welded; ground | 1.03 (0.99 finer mesh); 0.79 |
| The same at the front | 0.91; 0.70 |
| Life, plate beside the weld as welded; its cut edge; through the weld by hand | 0.80; 0.39; 0.26 |
| Life at the bolts to the rail, by hand: bending 46.1 and straight push 2.6 of 48 MPa | **1.02, misses** |
| Tube by hand: plain bending 18 of 27, the code's class for welded brackets | 0.67 |
| Strength, worst case: plate; plate at the weld; tube at the weld, 1.5 asked | 1.92; 1.90; 2.00 |
| The same with 60% on one axle | 1.60; 1.58; 1.66 |

**What it rests on:**

- **The bolts to the rail,** the hardest place. It is a hand sum; the solid is held stiffly there, so its stresses at the bolts are left out.
- **Grinding.** Each edge gets a round groove about 0.5 mm deep, and a coating that keeps road salt off for good; rust takes the gain away. The factor of 1.3 for it stands outside the Eurocode and comes from the recommendations of the International Institute of Welding, read second-hand ([one paper that quotes them](https://link.springer.com/article/10.1007/s40194-020-00914-2)). Every edge has to be ground and looked at with dye or magnetic powder.
- **A maker who builds this axle.** A seller writes that the factory welds before the rubber goes in, because heat harms it ([etrailer](https://www.etrailer.com/question-837613.html)); axles are sold with brackets welded to the tube's side ([Dexter's glossary](https://dexteraxle.com/Resources/Glossary/Suspension)). This plate, this weld and a 9.5 mm wall are a special order. Nobody has been asked; that waits until the simulations are done.
- **The rubber's push on the tube from inside is outside the model.** It acts close to the weld. It goes in once a maker's numbers are known.
- **Sum of loads:** 5,670 kg, 60% on one axle, 55 mph roads at 0.20 g rms.
- **Repair:** a cracked hanger means a new axle. Three of its bolt columns also carry the battery's cross tubes, so the battery comes out or stands propped first.

## Weight that carries little

| Row of the frame's list | kg, likely | Why |
| --- | --- | --- |
| Outriggers under the lower floor | -22 | Drawn nowhere; the house model that proved floor and walls stands on rails and cross-members alone |
| Edge beams and outriggers of the raised part | -15 | The same; the deck brackets have a row of their own |
| Doubled angles at the axles | -5 | Their cross-members are gone; the battery's tubes bring their own angles, in the battery's weight |
| Crossed flats of the neck, 40 x 6 instead of 50 x 8 | -5.5 | 8.5 to yield, 1.5 asked; every other part changes by less than 1% |
| Hangers, against 97.2 with clamps | -31.4 | 65.8 for four plates with their welds; 21.2 against the 87 in the list |
| Axle tubes, 9.5 mm wall | +35.1 | Above |

**Looked at and kept:** cross-members (the bolts at their ends carry 1.67 of 1.5), foot tube, neck and corner pieces (0.8 to 0.95 of their life). Steps, rails and guard are untouched.

## Two holes in the floor

House axes: x from the front wall, y from the sun wall. Frame axes in `chassis/frame-v1.yaml`, `floor_holes`.

- **Heater's drains:** hole of 45 at **x 65, y 1,690**, straight down between front wall and front dirty tank (it starts at x 120), 81 inside the rail. The pipe ends below the tank, at 440 over the road or lower. 16 L of up to 65 °C come out there: the page's rule that everybody stands 2 m away stays.
- **WITHDRAWN, both lines about the rear tank's vent below.** With its crest at z 350 a full tank would come up at the trays' notch, z 285, beside the rear door. Plumbing's overflow with its crest at z 181 takes its place, holes at **x 4,330, y 500 and x 4,330, y 180**, with a roof vent of its own ([page](../gate-3/plumbing-open-points.md)). Trailer and shell still have to look at both holes.
- *Withdrawn:* **Rear tank's vent, way down:** hole of 36 at **x 4,608, y 45** in the water bay, outside the rail, between lamp, filter and corner. The place beside the rooms unit's own hole lies under the pump.
- *Withdrawn:* **Rear tank's vent, way up:** the tank lies inside the rail and the water bay outside it. A pipe under the floor would have to dip below the rail and would stand full of water. So the vent rises from the tank's lid through the floor at **x 4,290, y 535**, inside the tank's walls and with 35 mm of floor to the dosing can's funnel, and runs indoors to its crest at z 350. **Layout and plumbing have to say how it stands beside the way to the rear door.**
- For shell: the floor keeps 42 mm beside the front hole and 27 beside the rear one. A sleeve glued through both skins, as at the battery leads. Its own check comes next.

A separate reader found the round corners missing in the first model and the weld itself missing in the second; both would have hidden a hanger that cracks too early.

## Open

- **Shaker test of one hanger with a piece of tube,** three times the road life.
- **Axle maker's word** on plates, weld, grinding and tube wall with its rubber.
- Bolts of the plate as a solid model; the rubber's push from inside.
- **Hitch load and the axles' place:** the weight that goes stands partly over the neck; the shared numbers work it out.
- Crash simulation of the rear guard and press test of a crush tube, as before.
- Floor's strength at the holes: shell.

## Evidence

`sim/gooseneck/axle_hanger.py` and `.txt` (CalculiX, 48,063 small solids of ten nodes, 134,135 for the check; the line for the bolts was run again alone on 2026-12-27 with the straight push, the coarse solid as well with the same results, the finer one ran out of its 25 minutes and stands from the first run), `light_parts.py` and `.txt`, `guard_and_clamps.py` for the guard alone.
