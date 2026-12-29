# The turning steps: remaining sums, release, parts, mock-up

> 2026-12-29. Second page to [the turning steps](quick-steps.md) (DEC-097). Design stage, on paper. Sums: `sim/quick-steps/rest.py`, sizes `rest.yaml`, results `rest.txt`, CALCULATED by hand formulas from ASSUMED sizes. mm. "Along" is the distance out of the house from the wall's outer face: front y = 2,283 + along, rear x = 4,823 + along.

**Result: with the sizes below every remaining part holds what is asked,** two people of 2 kN on the lowest edge, 890 N at the rail. **Lowest: the rear plates' rounded corner when two people and a full push on the rail come together, 2.55 where 2.5 is asked,** so a computer model of the plate comes before cutting. A flight stuck halfway has a release on paper; its trial decides. A separate reader refused the first version of this page; springs, seats, rail feet and the mock-up plan are drawn again.

## Sums

| Part | Front | Rear | Asked |
| --- | --- | --- | --- |
| **Pedestal,** two aluminium cheeks 10 x 120 on a base 240 x 80 x 12, five M10, two people and a push on the rail together | 2.0 | 1.8 | 1.5 to yield |
| Pull on one bolt then | 4.0 kN | 4.4 | for shell |
| **Handrail,** the push straight at one post or at a free end: post 50 x 50 x 6, two a flight | 3.5 | 3.0 | 2.5 to breaking |
| Two tubes 44 x 6.35 under each foot, which take the push from post to beams, through four brackets | 3.1 | 2.7 | 2.5 |
| Rail tube 38 x 5 | 9 | 12 | 2.5 |
| **Plates bent sideways** by 890 N at the rail's top, alone | 14 | 14 | 2.5 |
| **The same with two people, at the rounded corner,** radius 30 front, 40 rear | **2.66** | **2.55** | 2.5 |
| Plate as a strut | 8 | 7 | 2.5 |
| **Long life:** 120 steps a day for 20 years, wet and in the sun | 2.0 | 1.9 | ASSUMED: a fifth of the strength lasts, a quarter is lost to water |
| **Spring post,** aluminium 8 x 55, one spring jammed at 90 degrees and 135 N pushed at the foot; its base | 1.5; 1.4 | 1.5; 1.5 | 1 to yield |
| **Flight dropped with both sides unhooked:** plates' corner; the blow is about 2.8 and 2.6 times two people (rough) | 1.2 | 1.2 | 1, step counts as broken |

- **Plastic pads of 80 on both cheeks,** 0.3 play at most, keep each plate straight at its pivot. Without them the row before the strut falls below 2.5.
- **Rear corner:** the reader gave 2.6 at radius 20 and 3.0 at 30; 3.3 at 40 is carried on from there, ASSUMED; 3.1 since the load is counted at the plates.
- **The trailer's weld at the front arms has its own long-life sum,** with the trailer.

**Catches**

| | What | Holds |
| --- | --- | --- |
| Down, in use | one plastic pin 7 thick a side, through pedestal and plate, 90 from the pivot | 4.2 kN each. One alone holds somebody who lifts the lowest edge with 300 N, 1.5 times. **Both break at about 0.9 kN at the edge,** so ground that comes up under a sinking house folds the step before it props the house (asked: 1 kN at most) |
| On the road | rear: two hooks into the rings at x 3,884. Front: two hooks into plates 120 x 120 glued to the inner skin, y 1,333 | one alone 0.63 kN, SAF-08 with 1.5 |

The pins are spring-loaded bolts and click in by themselves. The switch reads their far end, so a sheared pin shows. Four spares hang at each door. **If one breaks, the other still holds.** In frost the plastic is stronger and breaks later: the load test breaks some at -20 °C.

## Release for a flight stuck halfway

![Flight in use, on its way and lying; the spring's upper end held, and let go](../../sim/quick-steps/turnover.svg)

Each spring's upper eye sits on its post with one pin. **A red strap pulls the pin out, and the spring comes off the post at any length,** so it frees the flight in both directions. One strap a spring, no cable and nothing shared. A small lever, 5 to 1, draws the pin. The strap hangs on the room side of the post with a loop at z 460 and one at z 200: the turning plate covers the upper one at 134 to 160 degrees and the lower one at 191 to 214, never both. A short cord keeps the loose spring out of the beams' way.

| Cause | Way out, from inside, one person |
| --- | --- |
| **Spring or its damper jams** | **Pull one red strap, push. Still stuck: pull the other, push.** About 20 N a strap; 110 N if somebody is already pushing, so strap first. With one side off, 97 N at the foot turn the flight, and the other damper brakes it |
| **Pivot seizes,** also by grit or ice | The pin turns in the plate and in the pedestal, each in its own plastic sleeve: if one seizes, the other turns. Grit or ice between plate and side pads binds both at once: rubber lips keep it out, push harder, then the other door |
| **Thing in the slot, stub of a broken pin** | Pull the flight back a hand's width, take it out. The slots stay open to the hand |
| **Leaf blown back against the flight** | Push the leaf out first: its stay locks again at 93 degrees |
| **Bent flight, racked doorway after a crash or a fall off the legs** | The straps do not help. The other door, then the windows, as today |

- **The flight balances 133 to 136 degrees from its place in use.** Without springs it falls to the side it is pushed to; 136 N at the foot at most.
- **With one side unhooked** the other damper has to take about 210 J, which its maker has to allow. **With both unhooked the flight lands outside with about 275 J, as if dropped from 1.1 m, and counts as broken.** So the second strap is the last resort: call out, look, strap, push, then sit down on the sill and use the step only as a hold. The other door comes first if it is free. Hands stay off the pivots.
- **A lift by a child does nothing:** each strap has a thin seal that shows if it was pulled.
- **Setting it back:** hold the flight where the spring is shortest, half way up, and push the pins in.

## Parts and places, for the house drawing

One flight a door. x and y in house axes, z from the floor. Weights as counted on the main page. Outline points of the plates and the angles stand in `sim/quick-steps/turnover.yaml`; **the drawing reads them there.**

| Part | Number a door | Size | Front | Rear |
| --- | --- | --- | --- | --- |
| Side beam, glass-fibre box, with doublers inside and outside at the joint | 2 | 80 x 40 x 6, slope of the treads' line | middles x 1,243 and 1,853 | middles y 898 and 1,381 |
| Plate over the sill, laminate, on the beam's inner face | 2 | 22 thick, outline in the file; inner corners radius 30, rear 40 | along -240 to 300 | along -240 to 410 |
| Treads, grating 30 | 3 | 240 deep; tops z front -211, -422, -633; rear -196, -412, -629 | 516, 550, 550 wide | 389 (sheet of 8 with ribs), 426 with notches 19 x 180, 426 |
| Tubes under the treads | 6 | two of 32 x 5 under the first, four of 44 x 6.35 under the others | | under the second tread behind the notch |
| Cross bar at the seats, glass-fibre box | 1 | 60 x 60 x 6 | y 2,292, z -300, behind the arm's end | x 5,043, z -300, clear of the guard bar |
| Pad at the seat, plastic | 2 | 40 x 60 | **middles x 1,274 and 1,822,** on the arms' ends, y 2,262 | **middles y 929 and 1,350,** on the guard bar's rear face, x 5,007 to 5,012 |
| Pivot pin, stainless, in two plastic sleeves | 2 | 20, 34 between the cheeks | y 2,076, z 125 | x 4,616, z 125 |
| Pedestal | 2 | base 240 x 80 x 12, from 100 on the door side of the pivot to 140 inside it, there widened outward to the spring post; fifth bolt at the inner end; cheeks 10 x 120, up to z 150 | over shell's hidden beams | the same |
| Plastic spring bolt, spares | 2 + 4 | 7 | 90 from the pivot | the same |
| Pulling gas spring with oil damping, cover | 2 | 263 to 395 between eyes, about 500 N, 28 thick at most; in the beams' strip | middles x 1,244 and 1,852; upper eye y 2,003, z 470; lower eye 90 from the pivot, in use y 2,165, z 109 | middles y 899 and 1,380; upper eye x 4,543, z 470; lower eye in use x 4,705, z 109 |
| Ear on the plate for the lower eye, not yet in the outline file | 2 | reaches 105 from the pivot, 10 degrees under level in use, corners rounded with 30 | | |
| Bracket of 12 sheet for the lower tubes | 4 | 150 x 90 | at the ends of the second and third tread, on the beams' inner faces | the same |
| Spring post on the pedestal's base | 2 | flat bar 8 x 55, top rounded, up to z 484 | x 1,216 to 1,224 and 1,872 to 1,880; middle y 2,003 | y 870 to 878 and 1,401 to 1,409; middle x 4,543 |
| Red strap with two loops, small lever 5 to 1, cord for the loose spring | 2 | loops z 460 and 200 | inner side of each post | the same |
| Handle at the sill, reached from outside, frees the road hooks | 1 | | latch side | none |
| Road hooks | 2 | | plates 90 x 160 at y 1,333, x 1,260 and 1,853, clear of the bath wall | rings at x 3,884, y 1,090 and 1,420 |
| Handrail, one piece | 1 | tube 38 x 5, posts 50 x 50 x 6, top 900 over the treads' front edges | tube x 1,940, along 60 to 700, its start in a fork on the door frame, z 860, that takes a sideways push; posts along 310 and 690 | tube y 1,480, along 392 to 740; posts along 410 and 690 |
| Rubber skirts | 6 | 40 wide | beams and rail, just past the plates | the same |
| Slots in the sill | 2 | 30 x 60 x 155, lined, draining outward | at the plates, middles x 1,274 and 1,822 | middles y 929 and 1,350 |
| Stay of the leaf | 1 | bar 20 x 2, 448 long; rail on the leaf's foot | eye x 782, z 80 | eye y 420, z 80, as today; hole at 365 |
| Red bar, in two open hooks | 1 | tube 38, z 1,250 | inside the leaf | the same |
| Switches | 5 | magnet on each bolt, one "fully down and locked" | | |

**Out of the drawing:** both old flights with arms, sleeves, holders, beams, landing rails; the stand; stop bars; the two rings at x 4,575; the crates; the glass door's short bar and stop for 150 degrees.

**Still to be placed by the drawing itself:** the front pedestals and spring posts beside the bath wall, where only 5 are free next to the beam; two canisters with their rings in the rear corner ([loading plan](../gate-4/loading-plan.md)); the rear road hooks beside the lying beam at y 1,420.

## Wooden mock-up

**Build:** one doorway in a floor 845 over the ground, first at the rear's sizes, because they are the tighter ones, then at the front's. **Beside it the real neighbours in plywood:** at the rear the kitchen's end and the outdoor units, at the front bath wall and stair wall, so that hands, springs and shoulders meet what they will meet. Plates and treads of plywood, planks for beams, real pins, real springs, a leaf with a push bar on its stay. The turning part is weighted to 24 kg.

**Safety**

- **Whenever a person is on it, the lowest tread and the sill's edge rest on solid blocks to the ground.** Wood is too weak for the plates' corner: one person already takes plywood 18 to about 22 N/mm². The plates carry nobody.
- **One person on the flight at a time.** Helper and dummy together only on the blocks, with a second helper on the ground.
- **Nobody within 1.3 m outside while it turns.** The first ten falls, and every fall without springs, run on a rope held from the side. No people on it during tests 4 and 5.
- Helmet, gloves, a soft mat outside, a second person at each try. Nobody who is pregnant, hurt or under 18.

| | Try | Passed when |
| --- | --- | --- |
| 1 | Tip out and in, from inside and at the front from outside, ten times each, by the lightest and the oldest helper | every time, at most 80 N at the foot, 180 at the lever; nobody has to lift; no finger gap over 5 or under 25 at the covers |
| 2 | **Out in the dark, step up:** find the bar, open, tip out, lock; blocks go under; then go down | 10 of 10 by each of four people up to the locked step, slowest time written down; aim 20 seconds |
| 3 | The same over the lying flight without tipping it, sitting down at the sill | nobody falls; time written down |
| 4 | **Stuck, on the rope, blindfolded:** one spring blocked at 20, 90 and 150 degrees, pushed out and pulled in; one pivot clamped; a shoe and a pin's stub in the slot; sand and ice in the side pads; the leaf against the flight; the loose spring hanging on its cord | spring, pivot, shoe, stub and leaf: free in 30 seconds, 5 of 5, straps in reach at every angle. Sand and ice: force written down; over 200 N the side pads are drawn again |
| 5 | Leaf at 93 degrees, pulled at its upper edge with the gust's 430 N, hinges packed loose by 1 | at least 10 stays free between leaf and flight; the leaf does not leave its stay |
| 6 | On blocks: a walker with one arm in a sling; then a grown dummy of 75 kg handed down by two | both reach the ground at both sizes. **If the dummy does not pass the rear's 399, the width is drawn again** |
| 7 | On blocks: floor tipped by 10 degrees, as after the front legs' fall, rear step down | two of two helpers get down seated |
| 8 | Table and stools from the house to a bed side 1.45 m high, into their slots | one person, no step, at most 6:30 in all, median written down |

**What a pass means:** sizes and handling are right and the real part can be drawn for making. **A way out it becomes only after the load test on the real part as well** (2 kN on each tread, 890 N at the rail, both with the factors above, then the wet electric test).

## Left open

- The first step's grip at both doors.
- Pulling gas springs with damping both ways, catches as real parts of a maker; the plates in a computer model.
- Fire engineer: is a release by two straps and a push enough for a second way out?
