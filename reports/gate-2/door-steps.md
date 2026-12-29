# Steps at both doors, version 2

> 2026-12-25, open points worked on 2026-12-26 (section below). Status: Concept, for layout and CAD. Sizes: `sim/door-steps/steps.yaml`. Sums: `sim/door-steps/steps.py`, results in `results.txt`. CALCULATED by hand and with a small beam model; sections ASSUMED. Building, load test and trials with people are still ahead. **Until they are passed the rear door stays outside the count of ways out.** mm unless stated.

> **Replaced, 2026-12-29:** the outdoor units now begin at y 1,500 and stand in the way of these parts at the rear door (19 into the landing's rail, 35 into the stand). They stay out of use. [Two flights that turn over into the house](quick-steps.md) take their place, once drawn and tried.

**Result: one flight, the same at both doors, hinged like a ship's boarding ladder.** Its treads stay level while the lower end moves up and down. So a sinking house presses it flatter, a rising house makes it steeper, and it carries two people on paper, with the lower end in the air too. **It costs weight: 42 kg more in the house, 51 more in the truck, the landing's handrails with it.** Separate readers' lists with the answers are at the end; **the handrail's mount now has its sizes and sums, and pull tests come before anybody leans on it.**

## Open points, worked on 2026-12-26

| Point | Now |
| --- | --- |
| **Landing plate without a handrail** | A rail of its own, 919 over the plate, on the same side as the stair's rail. Sizes and sums in the next section |
| **Handrail 851 over the treads' front edges** | **869.** US house stairs ask 864 to 965 (34 to 38 in), measured straight up from the line through the front edges: IRC R311.7.8.1, read in guides of US cities and counties, for example [Boise](https://www.cityofboise.org/media/3926/436_handrails_dec2022.pdf) (SOURCED). Posts and knees go up by 18; knee 1.54 to yield, 1.5 asked |
| **Two people squeezed onto one side of the lowest tread** | **2.9 to breaking, 2.5 asked,** 2.2 before. An aluminium bar 37 x 12 is glued into each link, 180 up and 80 down from the first tread's pivot; the plate's front crossbar gets a bar as well, the first tread's rear one had it already |
| **Folded steps with 2 sideways in the aisle** | **52 in all, 26 a side,** once the packet lies 25 nearer to the low shelves: middle at y 1,217.5 on the plan. **Since 2026-12-28: middle at y 1,202.5 and 11 a side,** because the refrigerator's front stands at y 1,556 beside the packet's last part (DEC-084). Table and stools move with it. The room lies between the cover of the garden's floor gap, y 849, and the shelves' uprights, y 1,586 |
| **Battery's cross tubes 8 lower** | Followed: z 550 to 630 in the frame's data and models. Bolts run again: at most 55% of the grip; wear of the rail's web 0.87 of the limit, 0.85 before |
| **Rear guard's 350 kN, axle clamps** | Hand sums, on [frame-v1-1.md](frame-v1-1.md): with stronger steel and crush tubes the guard holds the load, **if a test shows that the tubes start to fold at 215 kN each.** **The clamp holds, but the hanger's long life falls short by hand** |

**What the links' figure leans on:** the plastic sleeve between pivot and link lets the link lean a little, which takes twist out of it. Counted with 1,200 MPa for the sleeve, polyethylene (ASSUMED). Its edges are pressed past yield, so it creeps and wears. **From 300 to 2,000 MPa every part holds: link 3.0 to 2.6.** It is looked at every year; at 0.5 of play a new one goes in, because without a stiff sleeve the flight sways sideways. **A hard one, bronze, steel or acetal, falls short (2.2 to 2.5) and is forbidden here.** The link needs 1 of play along its pivot. The bar is counted as one piece with the tube, 110 of 250 MPa in it, so the glue has to hold: 50 degrees of warming or cooling alone put about 6 kN between the two, 4 to 10 MPa in the glue at the bar's ends (ESTIMATED). Pull test 1 below covers it, hot and cold.

**Read by a fresh reader, then mended:** bar thinner than its hollow; sleeve looked at from soft to hard; twisting shaft counted round, the link's bored faces deducted; both people on one side in the holders' sums too, so the front arms are 6 thick; the landing's rail for a person's weight on its end; shims, stops and finger room. The rear guard's and the clamp's points stand on the frame's page.

## Handrail of the landing plate

Walking surfaces more than 762 (30 in) over the ground need a guard in US house rules, 914 (36 in) high; ours stands 785 over it. **Top of the rail: 919.** CALCULATED by hand, `steps.py`, 890 N at the rail in every direction.

- **Beam:** steel tube 40 x 40 x 3, lies across under the plate in a square sleeve 50 x 50 x 4 through the inner end of each holder's arm, 116 inside the holder's outer face, middle at z 674. A 10 pin with a clip locks it.
- **Post:** aluminium 40 x 40 x 4, 1.0 m, stands in a socket on the beam's end, pinned, in a sleeve of plastic. It stands 420 off the flight's middle at the rear door, 530 at the front one. Plastic shims in socket and sleeves: without them the rail's top would swing about 50.
- **Rail:** glass-fibre tube 38 x 5, 365 long, in a saddle with two clamp rings, 160 inside and 41 inside the holder's outer face. **One of its two pins out, and it folds down along the post.**
- **Other side:** the open door leaf, held at 90 degrees by a stay, closes it ([its sizes](steps-on-and-off.md#the-glass-doors-stay)). **Below the rail it stays open: a small child can pass. A net, about 0.3 kg, is the next thing to draw.**

| Part | Times to yield, rear; front | Asked |
| --- | --- | --- |
| Beam, push sideways; along the flight with its twist; its weld | 2.0; 1.6; 2.2 | 1.5 |
| The same with 1,334 N down on the rail's end | 3.3; 3.0 | 1.5 |
| Post at the socket's mouth, with twist | 1.8 | 1.5 |
| Rail beyond its clamp rings, 1,334 N down on its end | 2.6 to breaking | 2.5 |
| Socket on the beam; sleeves in the arms | 2.3; 4.4 | 1.5 |
| Three people of 300 lb and that push at once: guard bar's arm; front arm | 2.1; 1.8 | 1.5 |

- **Rear door:** 21 between the open leaf's edge and the rail, about 15 at its rings: a place to pinch fingers, for the trial.
- **Steel stops on the guard bar** beside both rear holders take a push along the wall. The hand screw alone was to do it before.

The rail's top moves about 43 sideways under 890 N (post, beam and nothing else), so the trial decides whether that feels firm.

**Place on the road:** both doors' sets ride in the truck beside the front arms, tied: post with rail 1,010 x 90 x 45, beam with socket 770 or 880 x 160 x 50, 5.9 and 6.3 kg. **On arrival the landing's rail goes on right after its flight hangs, before anybody uses the door; on leaving it comes off right before its flight.** The rear set is carried round to the truck.

## Four ways compared

| | A. Version 1: locked bracket | **B. Level treads on hinged links (chosen)** | C. Bought folding step, rated 500 lb | D. Steps standing on the ground |
| --- | --- | --- | --- | --- |
| House sinks | Props it up: fails | Gives way for 288, as long as its wheels can roll | Stands on its legs: props it up | Stands free, gap opens |
| House rises or slides | Stays with the house, lowest tread about 0.65 m up | Stays, reaches 280 deeper | Bolted to the doorway, legs lift off | Stays behind: ruled out by the slide study |
| Two people, lower end in the air | Up to 2.2 kNm by the reader of frame 1.1, joint missing | On paper 2.5 times to breaking or better, 1.5 to yield or better, at 2 kN each, both squeezed onto one side of the lowest tread too. **A maker's rating is what it lacks** | **Tested and rated by a maker,** standing on its legs | Outside its use |
| Live frame | Glass fibre between house and ground | Same when dry; wet with salt it **fails today** too, see below | **Metal from house to ground: forbidden by the electric rule,** with no repair known | Free of the house |
| Place on the road | Treads stand on edge, 255 deep: too big | 1,344 x 685 x 198 | Stands upright inside the doorway, needs about 8 in there; our sill and floor plan have no such place | Loose |
| Weight a door | about 23 kg plus holders | 54.6 plus holders, 66.5 at the rear | 14 to 33, by shop pages | about 15, ASSUMED |

C was looked at closely: [MORryde StepAbove](https://www.rvupgradestore.com/MORryde-StepAbove-3-Step-RV-Entry-Steps-26-p/00-2791.htm) (500 lb, 8 in deep treads) and [Lippert Solid Step](https://www.lippert.com/lippert-solid-step-40-premium-rv-steps-with-lift-assist-triple-26in-2024056998-2024056998) (500 lb, 8 in rise, triple 73 lb as shipped); read as search summaries. A rating by a maker is worth a lot, and B has to earn its own by test. **B's principle is old and common:** treads that stay level at any angle are how [ships' accommodation ladders](https://en.wikipedia.org/wiki/Accommodation_ladder) work.

## The flight

- **Three treads and the landing plate,** glass-fibre grating, 25 thick, 605 wide between the links. **Four equal rises of 196 (7¾ in), each tread 255 (10 in) deep and free over its whole depth.** Version 1 had five rises of 157. One tread less brings the folded length down; 196 is about the most US house stairs may have (from memory).
- **Plate and flight are one piece.** The plate is 372 deep, 60 under the floor, clipped to its two crossbars.
- **Two crossbars under plate and each tread,** glass-fibre tube 38 x 38 x 6.35, 180 apart.
- **Two links a side,** glass-fibre tube 50 x 25 x 6, one on the rear crossbars, one on the front ones. Pivots 18, smooth stainless shafts with 600 yield and flat heads, in aluminium plugs, with a sleeve of 26 in the link. Rubber pads keep the links 5 apart when folded.
- **Tie bars,** aluminium 40 x 5, join the two pivots of every level. The links pull the two crossbars apart with up to 2 kN a side, in everyday use too; the bars take it instead of the grating's clips.
- **Slings:** two on each side, each strong enough alone, round the plate's front crossbar and the first tread's rear one, inside the holders. Slack on level ground, tight at 65 degrees. Each at most 10 thick with its sleeve (ASSUMED). Framed notches, 94 deep and 85 wide clear, in the first tread let them rise free: 15 of air at the stop, 12 with the slings stretched. **They are a hole at the step's back edge: the trial looks at feet there.**
- **Foot:** two panels of 13 at the lowest tread, outside the links, pinned to the heads of its pivots, each on **two nylon wheels of 80 x 24 that roll outward.** The wheels sit on the panel's inner face, right under the links and pivots, so the weight goes straight up. Two captive screws hold a panel. The four lowest pivots are of a harder stainless steel (860 yield, ASSUMED). Board: 1.2 m along the flight, 0.8 across, 60 past the wheels on each side; made as two lanes of 200 x 15 birch plywood with two flat bars between them, 5.6 kg ([why](steps-on-and-off.md#ground-boards)). If a wheel sticks, the panel's smooth lower edge slides.
- **Handrail** on treads 1 and 3. A steel knee, tube 38 x 38 x 3 in a plastic sleeve, stands upright in the socket and past the links, steps outward 221 to 259 above the tread and goes on 220 deep into the hollow glass-fibre post of 50, glued in. Two steel bands, 60 high and 4 thick, sit tight round the post, at its foot and round the knee's upper end, so the tube is kept from splitting. The rail's tube turns in clamp rings on the posts, so it swings with the links. It stands 410 off the flight's middle at the rear door, 530 at the front one. **That leaves a gap of 80 or 200 between tread and post foot,** a point for the trial with small children in mind. Flights are the same at both doors, knees differ.
- **Socket** of 50 outside, in an aluminium cage between the two crossbars: front cheek 12, rear cheek 22 thick, a plate of 10 round the socket's mouth, a collar at its lower end. The grating has a framed opening of 50 x 50 for the knee. Two sockets a flight, on the side away from the door's hinge; so each flight is made left-handed or right-handed.
- **Cage's bolts:** four of 16, stainless of class 109, level through the crossbars at half height, 20 and 249 from the flight's middle. Hexagon heads on washer plates 24 x 38, whose tab bends up against a flat of the head as the lock; thread in steel inserts in the cage, greased, thread glue forbidden. **28 Nm gives 10.9 to 15.9 kN of pull (friction ASSUMED). That keeps the joint shut, and each bolt is thick enough to hold when it has come loose.** Tightened again after a day and a week, looked at at every hanging. The front cheek lies flat on its crossbar, so nothing stands in the socket's way; the rear cheek reaches its crossbar over welded blocks of 28 x 38 x 24. The outer bolts pass through the pivots' plugs, the inner ones through a glued aluminium filler. The two slings lie between the bolts, at 177 and 215.

## How it hangs on the house

| | |
| --- | --- |
| **Holder** | At each door two, at the places frame 1.1 gave them. On top a steel arm 12 x 72, z 638 to 710, with a rubber-lined **jaw** for each of the plate's two crossbars, mouth outward: floor, back, upper lip |
| **Hanging** | Set the plate on the arms, push it towards the house, it clicks. **Fully seated, the lips hold it against tipping up; the latch keeps it seated** |
| **Latch** | A spring latch a holder falls shut behind the rear crossbar and stops the plate sliding out; 30 x 8, made for 1 kN, with a hand pin of 10 as second catch. **While it is open a flag, red and glowing in the dark, stands up through the plate** |
| **Rear** | Holder over the guard bar with its pin of 25 below, as in frame 1.1. Hook lugs and foot pad fall away |
| **Front** | Sleeves and arms as in frame 1.1, with the same top. **New: base plates 20 thick instead of 15, and an aluminium plate 300 x 280 x 10 between base plate and rail at x 4,210** |

The links pass the guard bar's upper corner with 49 to spare on level ground, 14 at the stop, 10 with the slings stretched by 3%.

## What it holds

Two people, 2 kN each (1.5 times 300 lb), on the front edges, both 165 to the same side; worse holder 79%. **On the lowest tread in the air both may stand squeezed to one side.** **At both doors a third person of 300 lb stands on the plate as well.**

| Part | Times | Asked |
| --- | --- | --- |
| Link, worst of the twenty-eight cases, with twist | 2.9 to breaking | 2.5 |
| Link, both squeezed onto one side of the lowest tread, lower end in the air; the same with that side's outer sling gone; crossbar then | 3.2; 2.9; 3.6 to breaking | 2.5 |
| Link at its pivot, pressed | 4.2 to breaking | 2.5 |
| Crossbars: a person's edge; over the jaw with the sling's pull; at the sling | 4.1; 2.6; 4.8 (aluminium filler inside) to breaking | 2.5 |
| Handrail post, 890 N sideways; **crossbar with that push and a person on the tread** | 2.8; **2.5** to breaking | 2.5 |
| Post's steel knee, at the socket and at the weld; cage's front and rear cheek with twist, worst push | 1.54 and 2.4; 1.58 and 1.85 to yield | 1.5 |
| Foot, both people on the lowest tread, one wheel carrying all of a side, 3.2 kN, and dragged sideways with 0.4 of it: axle; its boss; panel; pivot | 1.8; 1.9; 1.6; 1.9 to yield | 1.5 |
| Sling notch's frame, a heel of 2 kN right on it | 2.7 to breaking | 2.5 |
| Pivot | 1.9 to yield | 1.5 |
| Cage's bolts, rail pushed along the flight: pull given against pull needed; crossbar's walls against the bolt | 2.5; 4.2 to breaking | 1.5; 2.5 |
| The same bolt come loose, working alone | 2.2 to yield | 1.5 |
| Thread insert at the highest pull; socket's mouth sideways and along the flight; its lower end; band round the post | 1.7; 2.0 and 3.4; 2.1; 2.5 to yield | 1.5 |
| Post's wall across its fibres above the band (strength 70 MPa ASSUMED), knee pressing near the corners | 2.8 to breaking | 2.5 |
| **The same if the knee pressed evenly** | **1.2, so the glue has to fill the post solid; pull test first** | 2.5 |
| One of a side's slings gone: the other sling; the crossbar it hangs on | 1.3 times inside its working load; 3.5 to breaking | 1.0; 2.5 |
| Rear: guard bar; arm alone; pin under the bar; jaw's lip | 4.8; 1.6; 1.6; 2.1 to yield | 1.5 |
| **Front: arm at the sleeve's mouth,** now 6 thick | **1.7 to yield** | 1.5 |
| Front: base plate; rail's web with the new plate; rail's flanges | 2.0; 3.4; 1.9 to yield | 1.5 |

Glass fibre: 207 MPa in bending and a factor of 2.5, as [Strongwell](https://www.strongwell.com/wp-content/uploads/2013/05/Section07.pdf) gives for beams; 90 MPa against a pin, the lower class of EN 13706, both read as search summaries. **Still without a sum: the glued plug, the grating's clips, the glued ends of the notches' frames and the frame round the knee's opening.** Twist in glass fibre counts against 31 MPa of shear (ASSUMED), added to the bending.

## A house that moves

Force up on both holders together; 1,000 N allowed.

| Ground under the flight | Angle | Person on the lowest tread, wheels turning (0.2) | Wheels stuck, sliding (0.4) | Empty, sliding (0.6) |
| --- | --- | --- | --- | --- |
| As drawn | 38 | 273 | 668 | 144 |
| 50 lower | 42 | 323 | 823 | 190 |
| 100 lower | 46 | 387 | **1,043** | 268 |
| 200 lower | 55 | 608 | **2,041** | **1,068** |

This table and the room for sinking hold **on the board only.** If the house slides and drags the wheels onto grass or gravel, count them as stuck or caught.

- **Everyday rule: the board lies at most 50 lower than drawn.** Pack it up from there.
- **House sinks:** the foot rolls out 67 for the first 100. Room for 288. The board reaches 0.3 m past the wheels, clear of stones and ice.
- **A wheel or edge caught fast: the flight props the house, as version 1 did.** Open. The trial with a lowered stand decides.
- **House rises, ground drops:** the lower end follows for 280. Rises are then 292 and steps 136: down backwards, like a ladder. Ships' ladders are held to 55 degrees; past that, 200 lower, ours is for getting out only.
- **Front falls off its legs,** rear rises 290 and tips 10 degrees: at the rear door the lower end hangs about 140 over the ground, last step about 0.34 m. **At the front door the house drops about 295 to 345, more than the flight can give: count the front steps as lost,** the rear ones are the way out.

## Road

- **Folded: 1,344 x 685 x 198,** the rail tube flat under it, at the rear flight the two posts with their glued knees too, to be drawn in CAD; its foot panels with wheels (80 thick) go in a crate; 2 to spare in the plan's 200 of height. The plan's packet is 1,250 long; the floor behind it is free on the drawing, to x 3,834.
- **Rear flight in the aisle,** x 2,490 to 3,834, 26 of width free on each side once it lies at y 1,217.5, with table and stools on it as before. **The two crates fit on it behind the table,** if each is 560 x 320 at most. Straps for about 70 kg at 3 g are still to be sized.
- **Front flight in the truck, across the front of the bed on the spare wheel,** about 380 high without its rail, 427 allowed. It lies ahead of the house's front, so it can be reached while hitched. By the loading program's own check it fits, once table and seats ride in the house (they do since floor plan 5) and three boxes change. **Price: about 100 litres of boxes, box A with 15 kg of belongings among them.** The loading thread settles it.
- Its rail tube, posts with their glued knees, foot panels with wheels (80 thick) and both arms, each 0.7 m long, need a tied place there as well.

## Who takes them in, and in what order

> **Overtaken on 2026-12-28 by [steps-on-and-off.md](steps-on-and-off.md):** a stand on wheels carries the flight while latches are opened. Folded in the truck the front flight is 188 high, 235 to 423 over the bed.

**Leaving, two people, truck still in front of the house**

1. Rear door first. One inside, one outside: rail off, foot panels off. **Lower end up and folded while the plate still hangs latched. Two people hold it, latches last.** In by the glass door, into the aisle. Holders after it.
2. The one inside straps it down, shuts and latches the glass door from inside.
3. **The last person leaves by the front door, down the front steps, which still hang and are locked.** Shuts and locks the door from the ground or the plate.
4. Both take the front steps off from the ground the same way, then the arms. Into the truck, tied.
5. Only then the truck backs under.

**Arriving:** truck pulled clear, front arms and front steps first, from the truck. One goes in, hands the rear flight out. Both hung, clicked in, flags down, then stepped on. **A bar with a red tag stays across a doorway until its flight hangs. While only one flight hangs, that door alone counts, and nobody sleeps, cooks or plugs in.**

The links close like scissors: fold by the marked handles on the treads' front edges, fingers and bare feet clear. One person lifts about half of 55 kg at a time. One person alone: still to be tried.

## Front door

**The door may stay hinged at its front edge,** so that road wind presses it shut, as the window study wants. For that the rail goes on the rear side of the flight and stands farther out than at the rear door, 530 off the flight's middle. As the flight gets steeper the rail's upper end moves towards the wall, so the open leaf was checked at every angle, slings stretched too: **23 to spare at the front with a leaf 835 wide (ASSUMED), 98 at the rear.** 835 is the most that may be built; the window thread settles the width. Hinged at the rear edge also works, with the rail on the other side.

## Electric

Wet with salty water, by the ladder study's method, 24,000 ohm asked: 35,000 to a hand on the rail's post 0.6 m above the knee, **5,400 to a hand on the first tread or on the steel knee, 16,900 from house to ground through the whole flight. Two of three fail today.** Dry rings under rubber skirts have to give the rest. The wet test decides, as for the ladders. The slings must be plain polyester, and the plate's pivots count as house metal.

## Weight

| kg | |
| --- | --- |
| One flight with plate and rail | 54.6 |
| Two rear holders; two front arms | 10.8; 23.9 |
| New plate on the rail; thicker base plates | 2.3; 3.4 |
| Sleeves and deeper arm ends for the landing's rail, a door | 1.1 |
| Landing's rail, loose, rear; front | 5.9; 6.3 |
| **House: 72.1 instead of 30** | **3.2 more than version 2 had** (68.9). With the frame's clamps and guard, 9.1 more, the likely sum goes from 5,666 to about 5,678 of 5,670: **8 over** |
| Truck: 79.7 instead of 41, and 12.2 for both landing rails | |

**Change against version 2, line by line (CALCULATED from ASSUMED sections):**

| kg | House | Truck |
| --- | --- | --- |
| Bars in the four links; bar in the plate's front crossbar | 1.2; 0.8 | 1.2; 0.8 |
| Handrail 18 higher | 0.1 | 0.1 |
| Sleeves and deeper arm ends for the landing's rail | 1.1 | 1.1 |
| Front arms 6 thick | | 2.1 |
| Landing's rails, both sets | | 12.2 |
| Rear guard: crush tubes and end plates, against 5 booked | -1.1 | |
| Axle hangers with clamps, against 87 booked | 10.2 | |
| **Sum** | **12.3** | **17.6** |

Counted on draft 12's 5,668 kg the house comes to about 5,680, 10 over.

**What could come out:** a bore of 8 in the upper pivots, 0.5 kg; shorter pivots; arm tops in aluminium, about 2 with sums still to do; front arms (truck).

## Changes for others

- **CAD:** `sim/door-steps/steps.yaml` replaces `cad/route/door_steps.yaml` for flight, plate, rail, head, tail, lugs and pads. The tail falls away.
- **Frame 1.1,** `steps_at_the_doors`: jaws, latch, base plates and new plate as above.
- **Shared numbers:** rear steps 66.5, frame 5.7 more, front steps in the truck 79.7, landing rails in the truck 12.2. SAF-40: "gives way" now has a design; "one person at a time" stays until 4 kN have hung on the real thing for a test.
- **Loading:** three boxes; **layout:** packet 1,344 long, middle at y 1,217.5, crates on it.

## Simulated on the computer

Two programs with the same beams, twenty-eight cases, the flight's own weight in all: our own frame program (CALCULATED, `flight3d.py`, results in `flight3d.txt`), in which feet only press and slings only pull, and CalculiX (SIMULATED, `ccx_flight.py`, `simulated.txt`). **They agree within about 12% on every bending stress above 20 MPa, the links' new bars included.** Twist is added in the frame program alone. The table takes the frame program.

| Times to breaking (glass fibre) or yield (metal) | Hand | Frame program | Asked |
| --- | --- | --- | --- |
| Link, two people of 2 kN on the lowest tread, lower end in the air; both squeezed to one side | 4.4; none | 4.0; 3.2 | 2.5 |
| Crossbar, push on the rail and people of 1,334 N | 2.5 | 4.5 | 2.5 |
| **Knee, 890 N on the rail, steep flight** | 1.8 | **1.54** | 1.5 |
| Post, the same | 3.5 | 2.8 | 2.5 |
| Pivot, two people and the push | 3.0 | 4.6 | 1.5 |
| Cage's bolts, 890 N along the flight: least pull given against pull needed | 2.5 | 2.6 | 1.5 |
| House slides sideways, two people on the steps, wheels dragged: link; pivot | none; 1.9 | 3.4; 2.6 | 2.5; 1.5 |
| Fault, one of a side's two slings gone, with and without push on the rail: link; crossbar; pivot; cage's cheek | none; 3.5; none; none | 3.4; 4.2; 2.8; 1.78 | 2.5; 2.5; 1.5; 1.5 |
| Fault, one side of the foot over a hole 50 deep: link; crossbar; pivot | none | 3.4; 5.5; 5.3 | 2.5; 2.5; 1.5 |

- **In the faults every part keeps its everyday factor, with two people as in the twenty-eight cases.**
- **Play:** about 2 mm in each socket lets the rail's top move about 12 to 25 freely, on top of its bending.
- **Both slings of one side gone, or a hole deeper than 50: outside the design.** The flight then hangs crooked, a bolt of 16 reached 0.8 to yield in the first case, and a person would fall. So: two slings a side, looked at at every hanging, and a board on filled ground.
- **The rail's upper end moves 52 to 61 sideways under 890 N,** and with one person alone on the first tread the far foot lifts about 30. The trial decides whether that is stiff enough.
- **Outside these runs:** glue, clips, local pressing, play at the pivots. The grating's stiffness is ASSUMED.

## Open

- **Landing's rail:** the door maker's word on the leaf's stay, a net below the rail, and a second program's look at beam and post.
- **Real parts for the cage's bolts are still to be named:** head, lock and thread insert. The insert drawn here leaves only 1 mm of wall for its two threads. A bolt that turned out by itself would let the rail fall.
- **Posts with their glued knees** still have to be drawn into the folded packet; 2 to spare in height.

## Before anybody relies on it

1. One crossbar end with plug, pivot and link pulled to breaking; one crossbar with sling and jaw; one with its socket.
2. Whole flight on a stand: 4 kN on treads 2 and 3 in the air, 890 N on the rail, 2 kN on every edge, the same with one sling off and with one side of the foot 50 lower.
3. Stand lowered by 100, with and without a person, wheels free and stuck: 1 kN at most at the holders. Raised by 280.
4. Wet test, 24,000 ohm. Ice on latches, wheels and pivots.
5. Dark, wet, barefoot: each adult three times, both doors; hanging and folding by two people, then by one; one latch left open on purpose.

## What the separate reader found

First look: ten faults. Second look, at the mended design: rail, slings, packet, front plate and guard bar held; five more faults, the last rows. The third and fourth looks follow below the table.

| Fault in the first draft | Now |
| --- | --- |
| With the house raised, the handrail stopped the door leaf: rear door only about 31 degrees open | Rail stands farther out; checked at every angle, with a test |
| Slings pulled on the pivots' ends: 0.8 to yield | Slings lie round the crossbars, inside the holders |
| Lock pin and pivot shared one place | Pin gone, jaws and a latch behind the crossbar |
| Folded packet about 710 wide and 225 high in truth | Narrower treads, flat bolt heads, shorter sockets; every corner in the sum |
| Front plate 1.3 to yield with a third person on it | 20 thick; the third person counts at both doors |
| Pushing force only at one height | Table above, wheels, 50 at most |
| Plate tipped off its rests with a pin forgotten | Lips hold it by themselves |
| 7 of room at the guard bar | 14, stop at 65 degrees |
| Front steps when the front falls | Said openly: lost |
| Page kinder to B than to C | Table and electric part mended |
| **Leaning posts stood in the links' way: the flight jammed on ground 100 lower** | Upright post with a knee, 13 clear of the link at the worst angle, with a test |
| Links pull the plate's crossbars apart, only clips held them | Tie bars |
| Latch without a size | 1 kN, second catch, side stop by the tie bar |
| First step 15 shorter than the others | Plate ends 15 earlier: all 255 |
| Wheels counted as turning on any ground | Said openly: on the board only |

**Third and fourth reader.** The third held the design back. The fourth looked twice; the second time it found the handrail's strength, hinges, sling room and load cases mended, and asked for the last five rows here. **Those five were mended after its last look and are covered by sums and tests.**

| Fault | Now |
| --- | --- |
| Third: aluminium knee 1.31 to yield, too thick for its post | Steel tube 38 x 38 x 3, 1.57 at the worst |
| Third: crossbar 2.44 to 2.53 | Wall 6.35, longer cage: 2.6 by hand, with the lever rule's share |
| Third: post 4.6 from the link | 13 at the worst angle, slings stretched |
| Third: socket touched a crossbar | Socket in a cage between them |
| Fourth: simulation read too low; feet pulled, slings pushed | Read from the middle of each piece, second program beside it; both let go |
| Fourth: rail welded to its posts would lock the moving flight | Clamp rings that turn on a bolt; links thicker, 50 x 25 x 6 |
| Fourth: missing load cases | Two people and the push together, a sling gone, holes on either side |
| Fourth, last look: pivot 1.2 to yield with a side's sling gone | Two slings a side, bolts of 18 with 600 yield: 1.9 |
| Fourth, last look: knee without play in its socket | Hollow of 42; at the post's end filled with glue since |
| Fourth, last look: front leaf 5 over the knee | Leaf 835 at most: 23 to spare |
| Fourth, last look: hole case proved less than the page said | Hole of 50 calculated, deeper ones outside the design |
| Fourth, last look: the cage's straps have no way past the front cheek | Straps gone; four bolts through the crossbars, welded blocks at the rear cheek |

**Fifth reader, on the bolted cage and the last changes.** Pivots, slings, socket play and the front leaf of 835 hold. It asked for 2.5 on glass fibre in the fault cases too, instead of the 1.5 chosen before: done. Its second look found the mends holding, and asked for the last four rows. The sixth reader checked those four.

| Fifth reader | Now |
| --- | --- |
| Foot of the glass-fibre post would split across its fibres, about 1 to breaking | Knee 220 deep and glued, two steel bands |
| Cage's bolts are safe only while clamped; true distance to the cheeks missing in the model | Pull written down, higher class, larger since, washer plates, true distances in the model |
| Rear cheek 1.4 to 1.5 with its twist | Thicker, mended again below |
| Socket's mouth without a sum, about 0.65 to first yield | Top plate, web and collar, 2.1 |
| Grating without an opening for the knee | Framed opening 50 x 50 |
| Insert at the front cheek | 8 long, 1.7 at the highest pull; a real part still to be named |
| Door leaf 23 to spare instead of 26 | Finer steps in the sum |
| Second look: sling's front strand would saw on the grating | Notch, framed; its depth mended again below |
| Second look: disc springs too wide beside the sling | Springs left out, sizes given, tightening again by rule |
| Second look: foot panels without a place; inside the links they meet the cage | Outside the links, on the pivots' heads; wheels mended again below |
| Second look: socket's rear wall along the flight about 0.9 to yield | 8 thick over the upper 60 |

**Sixth reader, before merging.** Bolts, socket's wall and weights held; notch and foot fell short.

| Sixth reader | Now |
| --- | --- |
| Notch of 72 left 3.4 to the sling, 0.8 stretched; sling's thickness written nowhere | 94 clear, sling 10 at most, a test of the notch itself; rear cheek 28 off the crossbar, so 9 of air there too |
| Wheel axle counted with half the load: 1.0 to 1.26 to yield | Wheel moved under the link, lever 15 instead of 30; one wheel takes all, table below |
| Pivot counted with the force at the panel instead of the wheel: 1.30 | Wheel right under it: 3.3, with drag 1.9 |
| Floor of the bolts' pull and grease left open | Greased, 28 Nm; holds when loose too |
| Cheek's hole for the insert left out | Taken off |
| Board barely wider than the wheels | Wheels moved in: 60 to spare |

**Seventh reader, on the state with every size set.** Notch, straight load on the foot, front cheek, weights and packet held. Its three main points and the smaller ones are mended here; its second look found the sizes holding and said yes to the design stage; two last points in the final rows.

| Seventh reader | Now |
| --- | --- |
| Twist missing in the frame program; rear cheek with it 1.24 to yield | Twist counts in every part; rear cheek 22 thick: 1.9 |
| Foot dragged sideways: panel 0.66, axle 0.91; both people on the lowest tread give 3,031 N | Panel 13, axle 16 in a boss of 34, harder lowest pivots; both cases among the runs: 1.6 to 1.9 |
| Bolts of 12 lose their pull after 0.012 mm of settling, 0.87 to yield when loose; grease and thread glue work against each other | Bolts of 16, 2.2 when loose; locked by a bent tab |
| Heel right on the notch's frame | 2.7, now the printed figure |
| Flight's own weight missing in some sums | In the sums of links, slings and foot, and in both programs |
| Landing plate without a rail | Named as open above |
| Second look: tab against a round head cannot stop it from turning | Hexagon head, tab against its flat |
| Second look: both people on the lowest tread in the air, missing | Two cases more, one at the side and one in the middle; worse place named as open |

**Eighth reader, before merging,** on the bolts' lock, the two last cases and the weights. Sizes and weights held; the squeezed case was written too well.

| Eighth reader | Now |
| --- | --- |
| Two people squeezed to one side: checked on the rail's side alone, 2.4; away from the rail 2.25 and 2.17 | Written as unmet here, in DEC-062 and STATUS; five cases in the frame program, a test keeps them named |
| The bent tab can let the head turn up to 30 degrees before it stops it, 0.17 mm on the thread | The tab keeps a bolt from falling out; the pull can still be lost. Loose the bolt has 2.2 |
| The washer's lip can bend over the crossbar's lower edge alone, because the grating lies on the top | For the drawing |
