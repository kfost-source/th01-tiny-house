# Frame version 1.1: steps, storm and floor bolts

> 2026-12-25. Status: Concept, for layout and CAD; cutting steel from it is forbidden. Data: `chassis/frame-v1.yaml`. Sums: `sim/gooseneck/fittings.py`, results in `fittings.txt`. CALCULATED by hand unless marked; sections ASSUMED. Everything is still to be built and tried, an engineer still has to see it.

**Result: the guard bar and its arms carry the rear steps, and the front door now has steps that hang on the frame.** The weak cross-member behind the neck is twice as strong. The new parts weigh 83 kg, more than hoped. Of what CAD drew, only that cross-member moves, 43 mm forward and 20 down.

**One separate reviewer: eight findings.** Their yes to layout and CAD was tied to repairing five of them with every sum above 1.5. They are repaired and the lowest is 1.6. The repairs still need a second reading.

| Asked | Answer | Lowest, times to yield, 1.5 asked |
| --- | --- | --- |
| Do bar and arms carry the rear steps? | Yes. Tube 100 x 72 x 6 and arms of 12 x 100 | bar 7.7, arms 2.7 with all of it on one arm |
| Holder, pin, hook at the rear | Sizes below | 2.1, the pin in bending |
| Front door | Two sleeves stay under the floor on the door side, two arms slide in, then the same flight as at the rear | 1.6, the rail's web beside the bolts |
| Cross-member behind the neck, 45 m/s storm, all glue gone | Tube 4 x 4 x 3/16 in instead of the 4 in channel, with ribs behind the web it stands on | **2.13, before 1.05,** SIMULATED in the shell's model with the 11 GPa skin (`storm_neck_tube.txt`); ribs 1.80 |
| Brackets for the floor bolts | Aluminium angles on the rails, bent plates on the neck, no hole in any flange | 1.9 |

## Load for the steps

**2 kN on the lowest tread, lower end in the air, all of it on one of two holders.** That is 1.5 times one heavy person, 1.9 kNm at the bar. Somebody jumping is left out of the sums. A load test decides, in both directions.

- **One person at a time while the lower end hangs.** Two would bring about 2.2 kNm (reviewer).
- **The lower end has to slide and give way.** If the house sinks onto a flight that stands locked on the ground, the flight props it up. For layout: still to be solved.

## Rear

- **Holder:** two flat bars 50 x 8, each in one piece from 49 under the bar to the plate. **The legs must reach 49 below the bar instead of 10:** the pin sees about 29 kN and needs metal under its hole.
- **Pin** 25 mm, steel of 640 yield, through both legs. The first one, 20 mm of plain steel, would have bent (reviewer). **Hook** over a 16 mm pin between two lugs, 11 kN; a 10 mm safety pin under it. The flight's foot presses where the guard bar stands behind the leg, so the hook sees less than at the plate's height.
- **Flight:** the two tubes of a side at least 110 apart, lock pins of 16 through aluminium cores, 13 kN.
- **The arm plates run 265 forward on the rails' webs.** The last cross-member gets 24 shorter for them, and its four bolts become M16. Whoever draws the storm strap's ears there needs the larger holes.

## Front

- **Sleeves:** steel tube 75 x 75 x 6 on a base plate of 15, outer face of the rail's web, middles at x 3,650 and 4,210, height 547, the web's middle. Higher up the base plate had only 1.1 (reviewer). They end 259 inside the house's side.
- **Arms:** 60 x 60 x 6 (5 before 2026-12-26), with plastic shims, locked by a pin of 16. About 12 kg each with post and top. **Arms, plate and flight ride in the truck,** as layout decided for the front steps, so that somebody can get in on arrival.
- The strap at 3,305 stands about 21 cm from the door, as before.

## Floor bolts

- Loads from the shell's model, storm with all glue gone: up to 1.3 kN sideways and 1.0 up for each floor bolt, neck 1.6 and 0.9.
- **At the neck the brackets lean on the edge of the upper flange.** Bolted to the web alone, they would bend it.
- The brackets behind the axles have a short leg because of the dirty tank.
- **Found on the way:** holes at x 3,560 to 3,770 in the bare web would have used 1.14 of the wear limit. The 12.7 mm plate there is now 258 longer; the worst new hole uses 0.87 (SIMULATED).

## Neck with the stiffer tube

SIMULATED, frame alone and with the shell on stiff and soft joints: lowest on yield 2.8 at the neck, life use at most 0.90. Before 2.7 and 0.92. The rail's 1.72 and 1.30 are as before; the plate model decides there, see [neck-frame.md](../gate-1/neck-frame.md).

## Weight

**83 kg more: 1,693 kg, range 1,550 to 1,880.** The arms in the truck are left out. Plan 5 had 5,547 kg of 5,670; **with this about 5,630, only about 40 kg under the limit.** The frame alone could turn out almost 190 heavier than its likely value, and then the house is over. Weighing the bare house decides. What gives way first is cargo. **The weight study's newer count with this frame: 5,747 kg in the middle, 77 over the limit** ([gooseneck-weight.md](../gate-1/gooseneck-weight.md)).

| | kg |
| --- | --- |
| Rail brackets, less 6 counted before | 13 |
| Neck brackets | 15 |
| Tube behind the neck with ribs | 14.5 |
| Longer web plates | 5 |
| Front sleeves | 17 |
| Arm plates of the guard; up to 8 may be counted already | 17 |

## Rear guard in a crash and axle clamps, hand sums (2026-12-26)

`sim/gooseneck/guard_and_clamps.py`, results in `guard_and_clamps.txt`. CALCULATED, sections ASSUMED.

| Rear guard, 350 kN spread over the bar | Times | Asked |
| --- | --- | --- |
| **Bar as drawn, steel of 345, all of it yielding** | **0.67** | 1.0 |
| Same box in steel of 700; to first yield | 1.36; 1.14 | 1.0 |
| Over an arm, beside a weld | 1.76 | 1.0 |
| 50 kN in the middle; at 850 | 1.66; 3.5 | 1.0 |
| Two crush tubes 80 x 80 x 3.5, folding: force; work in 63 mm, 24 of 20 kJ | 1.10; 1.21 | 1.0 |
| **A plain crush tube starts to fold at up to 380 kN; the bar holds 238 a tube** | **0.62** | 1.0 |
| First peak held to 215 kN a tube, ASKED: bar; four bolts M16; rail's web, aluminium, at a bolt; end plate | 1.11; 1.15; 1.19; 1.44 | 1.0 |

- **Change:** the bar in 700 steel, same outside. Between each rail's end and the bar a crush tube 112 long takes the place of the 12 x 100 plate, with end plates 100 x 100, 20 thick at the rail and 10 at the bar. **3.9 kg more, 5 booked.** The steps' load on it: 2.2 to yield.
- **The order is what counts: the tube has to fold before the bar bends or a bolt breaks.** So its first fold is pressed in when it is made, and a press has to show 215 kN or less at the start. **Until then the guard holds on paper under that condition only.** The folding force comes from a formula remembered, and speed raises it, perhaps by a fifth (ESTIMATED). The sums stand for the rule's slow test only.

| Clamp of an axle tube, worst of six load cases | Times | Asked |
| --- | --- | --- |
| Hanger's leg beside the notch, twist of 7.8 kNm | 3.3 to yield | 1.5 |
| Hanger bent across its plate | 3.2 to yield | 1.5 |
| Strap bent by its studs; its end beyond the slot; tube's walls; tube sliding along | 1.75; 8.6; 3.7; 3.5 | 1.5 |
| **Long life at 1 g: twist and bending across, in the notch's corner** | **0.25** | 1.0 |

- **Idea:** the hanger's plate reaches down on both sides of the tube to z 212. Grooved aluminium shoes sit on top and at both sides, a strap with four M12 studs pulls the tube up from below. It is the same on both faces, so the plate is pulled in its middle, and the axle tube stays free of welds.
- **The long life fails by hand.** The plate bends across where the notch narrows it. Two cures for the plate model: shoes that let the tube lean a little, or a rib across the notch. **Hanger steel is cut only after that.**
- **Weight:** hangers with clamps 97 kg, 87 booked (range 70 to 112): 10 more.

## Open

- **Clamp of axle tube to hanger:** hand sums done, above. Plate model of two cures comes before hanger steel is cut.
- The guard's crash load: hand sums done, above. Press test of a crush tube first, then the crash simulation.
- Slack: 1 mm of play in the front sleeves lets the lowest tread sink by about 7 mm; without the shims 2 cm.
- Rubber skirts, door stay, handrail feet, a load test, and somebody hanging the steps up in the dark.
- Neck brackets: the shell's model takes all brackets as stiff.
