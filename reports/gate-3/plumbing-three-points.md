# Three plumbing points: kitchen water, walls in the garden tanks, water from the air

2026-12-26, floor plan 5, main fc810bab. Design stage: CALCULATED on paper and tried in the 3D model of the house, trial with water still to come. Where it differs, this page counts before [plumbing in floor plan 5](../gate-2/plumbing-plan-5.md), [quick frost drain](../gate-2/quick-frost-drain.md) and [water off-grid](../gate-2/water-off-grid.md).

**Result:**

1. **Both drinking water pipes go over the aisle, in a closed channel under the ceiling.** On paper every pipe falls to a drain and empties once its valve opens, and 43 °C stays the hottest water in them. Tried in the 3D model against 1,446 placed parts and climate's new fan box: free, once the linen cabinet gives 60 mm at its end. The far wall, as the garden page proposed, is closed: battery leads, low shelves and the front door stand there. **The older crossing over the rear door has to go too,** because the climate units now hang there. **Still unmet: opening by itself in time at the cold front corner (SAF-22),** see Frost below. 5.9 kg more.
2. **One lift-out wall in each garden tank, provisional until a shaking trial.** The water then swings at 1.07 to 1.48 times a second instead of 0.55 to 0.79, inside the range that the sway study found harmless. It still drains, fills and lifts out for scrubbing. **The price: bouncing on rough roads can now feed the waves,** see below. 0.9 kg.
3. **The water from the air runs into a 9 L can under the sink; what the can cannot take runs over into the rear dirty tank.** SAF-13 lets such water go to the garden only, and only when it is fit for food plants. So until a laboratory has tested it, it goes down the drain. 2.0 kg.
4. **The house's water lasts 2.0 days on a normal day; 2.3 stood in the pages before.** With the separate dryer gone, the plants' water leaves through the climate units and the fresh air and is no longer given back. After the test the can brings 0.1 to 0.3 days back.

**Together about 8.8 kg more, 9.3 with the water that now stands in the longer pipes.** The house is already 75 kg over its limit in the middle estimate; this makes it about 84.

**A fresh separate reader** found 15 points in the first version. The largest: the pipes hung in the stream of the garden's new fan, ran through the linen cabinet untried, and a full can would have spilled into the cupboard. All 15 are worked in below or stand as open. **A second fresh reader** went over the mended places and found 8 more: missing pieces of the channel, a spout for untested water above the drinking valves, two air inlets in one spot, a blocked trap that nothing noticed. Those are mended too, and tried again in the model; the promise about frost is worded more carefully. These last mendings have been checked by the programs and the author only.

x from the front wall, y from the sun wall, z over the lower floor, middle of each pipe, all in mm. `water/plumbing/plumbing.yaml` holds everything; `empties.py`, `ceiling_fit.py`, `garden_walls.py` and `caught_water.py` repeat the sums.

## 1. Drinking water to the kitchen, basin, shower and heater

It is more than the kitchen: the strip along the sun wall also carried the cold pipe from the water bay at the rear to basin, shower, toilet and heater at the front.

| Way | Frost and draining | In the way | Weight | Verdict |
| --- | --- | --- | --- | --- |
| Sun wall, as planned | Empties | Garden tanks, both returns, three feeds, root trays, vine gutter | 0 | Closed |
| **Far wall, low** (garden's proposal) | Would empty | Battery lead duct x 2,250 to 2,490, z 235 to 1,335: water over live leads; low shelves, refrigerator, front door x 1,040 to 1,946 | – | **Closed** |
| Far wall, high | Would empty | Power bay's equipment z 1,385 to 2,375, hood duct; water above the inverters | – | Closed |
| Under the floor | Pipes stand in the frost, full | Battery x 2,540 to 3,760 | about +3 kg with foam and heat cable (ASSUMED) | Out |
| Cold pipe only, small heater under the sink | The cold pipe still needs a way | A second hot tank with its own scald guards | about +8 kg (ASSUMED) | Out |
| **Ceiling over the aisle** | **Falls to both ends, 2.5% or more, also with the house 1° out of level** | Linen cabinet's end, 60 mm. Water passes above the battery's floor and 98 mm beside the power bay's closed housing, so the channel is closed | **+5.9 kg** | **Chosen** |

### Coordinates for CAD

| Pipe | Points x / y / z |
| --- | --- |
| **Cold, 1/2 in** (15.9 outside, 27.9 with foam) | 4,400/20/70 up to 4,400/20/2,305, 4,250/20/2,309, **highest point 4,250/1,385/2,345,** 1,182/1,385/2,264, 1,182/884/2,251, 1,165/884/2,250, down to 1,165/884/255; along the bath wall to 1,165/20/280, then forward along the sun wall as before |
| **Cold to the sink, 3/8 in** (12.7 outside, 24.7 with foam) | 4,250/1,385/2,345, 4,250/2,097/2,320, 4,378/2,097/2,316, 4,378/2,123/2,315, down to 4,378/2,123/470 |
| **Hot, 43 °C, 3/8 in** (foam over the aisle only, from y 960) | from the shower along the sun wall to 1,147/20/320, along the bath wall to 1,147/873/285, up to 1,147/873/2,250, 1,147/899/2,251, 1,154/960/2,253, 1,154/1,415/2,265, **highest point 4,150/1,415/2,345,** 4,220/1,415/2,343, 4,220/2,123/2,320, 4,354/2,123/2,315, down to 4,354/2,123/470 |
| Channel over the aisle, closed | 75 wide, 40 high round the pipes' middle: along y 1,362 to 1,438; across at x 4,197 to 4,273. End pieces, x / y / z: bath 1,141 to 1,199 / 899 to 1,438 / 2,230 to 2,284; kitchen 4,273 to 4,344 / 2,084 to 2,136 / 2,296 to 2,338; water bay 4,273 to 4,384 / 4 to 36 / 2,285 to 2,328 |
| Air inlets, under one raised lid | cold 4,250/1,385, hot 4,150/1,415; lid x 4,117 to 4,283, y 1,352 to 1,448, up to z 2,427, open to the channel, so drips stay inside |
| Covers | bath wall x 1,140 to 1,180, y 866 to 899, from z 460; water bay x 4,384 to 4,415, y 4 to 36, from z 1,000; kitchen x 4,344 to 4,413, y 2,108 to 2,136, from z 900 |
| Hole through the worktop | x 4,344 to 4,413, y 2,108 to 2,136, one hole with a collar 10 high |
| Frost drains and funnels | basin DV-110 and 111, at 1,150/865, outlets z 160, funnel x 1,130 to 1,180, y 845 to 899, rim z 120; kitchen DV-108 and 109 at 4,380/2,065, outlets z 375, funnel x 4,355 to 4,440, y 2,045 to 2,085, rim z 310 |
| Lines behind the funnels, 32 to 40 mm, with a lying dry trap and a backwater valve | basin 1,150/865/80 to 700/865/66 into D2; kitchen 4,380/2,065/265, 4,300/2,040/257, 4,300/1,790/230, 4,398/1,743/156 into D3 |
| Linen cabinet | end panel moves from x 1,160 to about 1,105, so a closed strip of 60 mm stays for both pipes; door and floors shorter by the same |

**Tight places:** the kitchen cover ends 3 mm before the climate unit's leak tray (x 4,416) and touches the enamelled sheet (y 2,136). The hot pipe on the bath wall passes 0.6 mm beside the shelf over the bath (x 1,140) up to y 899, so the shelf needs a notch there; farther on it has room for its foam. At 1,165/884 it passes the cold pipe so closely that the cold foam thins to about 3 mm. The bath door's opening begins at y 900.

**What the try holds and leaves out** (`ceiling_fit.py`, 75 new pieces): pipes with foam, channel with its three ends and lid, covers, gutter, air inlets, frost valves, funnels, trap lines, can, cup, spout, tray and walls, tried against the drawn house, climate's fan box and 250 mm of free air ahead of its grille. **Still missing in the model:** the garden's tilted root tray, the inner box in the leaf tank, and the real sizes of valves and traps. The tray under the exchanger lies in the shelf's outline on purpose; the shelf has to make room.

### Checks

| | Result |
| --- | --- |
| **Empties** | All 9 sections, each foot has its own drain: cold DV-102, 108, 110; hot DV-109, 111. 2.0 L cold and 0.9 L hot run out in under half a minute a section. The high point leaves 18 mm between the air inlets and the ceiling, counted with a tee of 27 mm (ASSUMED) and a valve of [50 mm](https://www.gtsanders.com/userfiles/ad/documents/WATTS_0556031_Specification_Sheet.pdf) (SOURCED) |
| **Frost** | The kitchen's valves sit low at the outer wall and open near 3 °C. **The basin's two valves sit at an inner wall, warmer than the pipes they empty** at the front and sun wall. So a fourth sensor of TS-107 goes to the front corner (x 40, y 40, z 340): at 5 °C it shuts the pump and sounds, and a person opens the drains by hand. **Unmet under SAF-22: opening by itself, without power, before the front corner reaches 0 °C.** In an empty house, or with the sensor's supply dead, about 1 L can freeze there with both valves in order; one stuck valve, DV-110 or 111, does the same. Way out: a frost valve that feels the cold at the front corner itself, or a second one there; still to be found. The older way had one valve for each pipe too. Under a clear night sky the ceiling's inside is about 0.6 °C colder than the room (10 °C colder skin, 0.5 of 8 W/m²K, by hand), so the pipe up there is still above 2 °C when a valve opens |
| **Frost water near the doors** | The kitchen's and basin's water now stays in the house. **The outlet and hose on the door side go,** and with them the ice there. The rear corner's outlet stays, 2.1 m from the rear door with its hose |
| **Scalding** | Unchanged by this way (SAF-18 as a whole stays unmet until tested): one mixer at 43 °C, two trips at 46 °C, heater and mixer where they were. All single faults stay at 49 °C or less. 1.75 L behind the mixer, 3.0 allowed |
| **Flow at the sink** | 5.1 L a minute hot, 5.8 cold, as before; 4 asked |
| **Germs** | Hot water still stands in less than 3 L. **The cold pipe over the aisle takes on warmth from the ceiling,** 24 to 27 °C in damp weather (ASSUMED), **and from the hot pipe beside it,** 2 to 4 °C more after a long draw (reader's estimate), both above the 25 °C of SAF-12. That rule is already unmet in a hot summer. Foam on both pipes, the daily purge of all three taps, and the first cup after a night goes into the sink |
| **Dirty water kept out** | Each frost drain ends in open air above its funnel, 40 mm at the basin, 65 in the kitchen. The can's overflow ends on its own side of the kitchen funnel, behind a splash plate and lower than the drinking valves' outlets. Behind the funnel a backwater valve and a dry trap, joined behind the fixture's own trap. A leak tape on each rim. A blocked sink then stops at the valve |
| **A leak over the aisle** | The closed channel falls to both sides. Water comes out at the basin's funnel, the water bay's tray or the sink cupboard, where a tape shuts the pump and both main valves by wire. Joints stand at the highest point, at the ends and at the tight corners 1,182/884 to 1,165/884 and 4,378/2,097 to 2,123, all inside channel or cover. **Open:** the seams of channel and lid against a spraying pinhole (SAF-35 speaks of a cracked tank; this is its neighbour); the way passes above the battery's floor, which has no hole there, and beside the power bay |
| **Hob** | The pipes pass about 130 mm behind the hob's edge and above the hood. Water on burning oil is the danger: steel instead of aluminium on the last 2.1 m, and **a hob or smoke alarm should shut XV-102 and the pump** |
| **Climate units** | The crossing is about 200 mm ahead of their fronts (60 mm at the two corners), so their air intake stays open; climate should confirm it |
| **Garden's fan** | Its grille ends at y 955. The channel begins 407 mm ahead of it, close under the ceiling, and part of the damp stream touches it. Foam and closed channel keep sweat off the aisle; the smoke test for the fins looks at it too. The two mixing fans' space, y 1,135 to 1,335, is 27 mm away; their blowing direction is still to be fixed |
| **Way C** | The round air duct over the aisle, climate's way back, y 1,000 to 1,150, z 2,241 to 2,391, stays free along the aisle. **At the bath end pipes and channel now take up to 35 mm of its height,** just where it enters the exchanger's shelf: there it has to go higher or be flattened. Climate relies on this way if the garden turns out too damp |
| **Warmth** | 3 m of plastic pipe grow about 15 mm from cold to 43 °C. They lie loose in the channel and bend at both ends |

**For every day:** heads clear 2,235 mm in the aisle; the gutter over the rear glass door hangs at z 1,930 and higher, the door's opening ends at 1,930. Draining by hand gets one more handle, in the bath. One person, single knobs, warm hands 8.0 minutes, in gloves 14.5. With linked handles 5.0, in gloves 8.9 (8.7 before), **with slower hands 11.9, over the 10 of SAF-22.**

## 2. One wall in each garden tank

| | Sun wall tank | Leaf tank | Root tank |
| --- | --- | --- | --- |
| Wall stands across the house's length at y (5 thick) | 378 | 378 | 506.5 |
| x | 1,618 to 1,776 | 1,802 to 1,960 | 1,984 to 2,144 |
| z | 13 to 330 | 13 to 330 | 21 to 330 |
| Notches at the floor, 30 wide, 15 high | 1 | 2 | 1 |
| Water on the road | 8 L, 68 mm deep | 12 L, 103 mm | 5 L, 63 mm |
| **Swings a second, without / with wall** | **0.55 / 1.07** | **0.67 / 1.24** | **0.79 / 1.48** |
| Above 0.8 down to | 4.1 L | 4.1 L | 1.2 L |
| Swings a second, full and parked | 1.46 | 1.46 | 1.80 |
| Push on the wall on the road / one side full, 0.5 g, twice for the slap, 1.5 | 5.6 / 11.3 MPa | 6.4 / 11.3 | 4.3 / 10.0 |
| Weight | 0.31 kg | 0.31 kg | 0.30 kg |

- **Range that the sway study tried:** 0.8 to 1.75, "swing as if there were no water in them". The three tanks move their water's middle by a third of what they do today (0.59 instead of 1.79 kg m at 0.15 g).
- **Material:** the tanks' own polyethylene, which gives way at about 20 MPa (from memory; the bought sheet decides).
- **Drains and pumps:** the notches let both halves empty and stand level. While the leaf pump runs, its half stands 2 mm lower. Each pump now sits near the middle of its own half, which helps it in bends.
- **Fills:** the wall ends at z 330, below the overflow. If roots block a notch, water flows over the wall to the other half. **The level mark belongs in the pump's half.**
- **First wave on the road:** climbs to z 306 at most (twice the 95 mm of the moving-day page), below the wall's top.
- **Lifts out:** the wall stands between twelve pegs of 10 x 10, welded in pairs, three heights at each edge. Its edges have three notches that sit 30 mm under the pegs: lift it 30 mm and the pegs pass through. Two ears reach up to the lid, so it cannot rise on the road. To scrub: pump low, pull the tray's drain ends at the walkway side, lid off, lift 30 mm, tip the wall and draw it out slantwise to the walkway. Over the sun wall and leaf tank 74 mm are free, over the root tank 38, and about 66 with the garden's tilted tray. Worst peg with one side full: 169 N, 3 MPa. Smooth wall, no foam, no groove. **Trial still to come: one dummy tank with the tray in place.**
- **Still uncovered, and worse with the wall: bouncing.** Up and down shaking feeds such a wave at twice its own rate: 2.14 a second in the sun wall tank, **2.48 in the leaf tank,** 2.96 in the root tank. The trailer on its springs bounces at 2.0 to 2.5 (ASSUMED, `sim/towing/ride.py`). **Two of three tanks lie inside that range;** without walls they are at 1.1 to 1.6, below it. At 0.3 g of shaking the band is about 7% wide to each side. Such waves throw the water up, side against side; lids and wall have to hold it, and the sideways sway gains nothing from it. Sway at speed is the greater danger, so the wall stays in the plan, **provisional until a tank with colored water has been shaken at 2 to 3 a second.** Way back: pumps emptied lower, or two walls. Waves along the house's length, 2.0 to 2.2 a second, are there with or without this wall.

**Other ways:** no wall, 4.9% of the allowed 5% swing left, no room to spare; two walls, faster still and clear of the bounce range, twice the scrubbing and the weight; foam, home for slime. **One wall is chosen.**

## 3. Water from drying the air

**How much:** the two climate units take out 2.4 L a day on average in Denver, 6.4 in Minneapolis and Phoenix, 7.4 in Seattle, 11.1 in Atlanta, **at most 13 to 23 on one day** (SIMULATED, climate, branch gate3/drying-duct ec82be3).

| Way | Rear dirty tank lasts, year's mean / worst day | Drinking water lasts | For and against | Verdict |
| --- | --- | --- | --- | --- |
| All into the rear dirty tank (climate's plan) | 2.0 to 2.7 / **1.4 to 1.9 days** | 2.0 | Simplest, wastes the water | Way back |
| Outdoors through the wall or the rear corner's hose | 3.0 / 3.0 | 2.0 | Free. A trickle at 0 °C can freeze in the pipe that the pump's frost drain needs; many places forbid drips | Out |
| Small pump to the feed tank under the stairs | 3.0 / 3.0 | 2.1 to 2.4 | By itself, 0.9 kg (ASSUMED). A pipe of 5 m, a pump that can fail, and the water needs its test first | Later, after the test |
| **Can under the sink, runs over into the dirty tank** | 2.0 to 2.7 / 1.4 to 1.9 before the test; **2.6 to 3.0 / 1.8 to 2.5 after it** | 2.0; **2.1 to 2.3 after the test** | Works without power, also when forgotten. Somebody pours it out once a day, twice on damp days | **Chosen** |

"Lasts" takes 21 L a day of other water into that tank, 63 L to its stop, and 12 L a day for the plants (20 on the worst day).

### Where it runs

- **One hose, 14 outside and 10 inside, in a small gutter ahead of both leak trays:** 4,485/770/1,998, 4,406/770/1,994, 4,406/1,330/1,960, 4,406/2,104/1,938, 4,406/2,123/1,936, down inside the kitchen cover to 4,406/2,123/480, 4,520/2,060/460. The garden's unit joins from 4,485/2,123/1,998 at 4,406/2,123/1,960. Falls 2.8% or more. The drop's top stays open.
- **Fixed cup** x 4,495 to 4,570, y 2,030 to 2,085, z 385 to 440; the hose ends 20 mm above it. **Can** x 4,497 to 4,637, y 1,740 to 2,025, z 90 to 370, 9 L. From the cup's floor a bend, 4,540/2,050/385 to 4,540/2,050/340, meets a coupling in the can's end at 4,540/2,025/340; the can slides away along y. **Coupling and air hose have to shut themselves on both sides when parted; the parts are still to be chosen.** **The can's air leaves through a hose from its top to z 455, over the cup.**
- **Can full, or away:** the cup fills to z 410 and runs over through a 19 mm spout, 4,495/2,058/410 to 4,424/2,063/362, through 40 mm of air into the kitchen's funnel, dry trap and backwater valve, and on into the rear dirty tank. The can's air hose ends 45 mm higher than the overflow, so the full can stays shut in. Sewer gas stays behind the trap.
- **Dirty tank at its stop (90%):** only 7 L are left, 3.3 hours of both units. **The tank's 90% mark has to stop drying and cooling of both units by wire,** with a heat warning, because cooling makes the same water. Warming may go on.
- **Trap or sink drain blocked:** the water would come over the funnel's rim into the cupboard, up to 2.1 L an hour. **So the two tapes in the sink cupboard stop drying and cooling of both units as well,** by wire, with the same heat warning.

### In frost

- **Units rest below 0 °C outdoors, so no water comes.** The hose hangs indoors, falls all the way and holds only drops.
- **Empty house:** pour out the can, leave it off. One line for the frost card.
- **Driving:** can empty and strapped. One line for the departure check.
- **The exchanger's core has no drain.** In everyday air at 0 °C outdoors up to 0.2 L an hour can stay in it. **After a shower, at 85% in the bath, 0.4 to 0.9 L an hour at 0 °C and 0.3 to 0.7 at 5 °C,** depending on how much moisture the core hands back (CALCULATED). **A tray under it with 2% of fall to one point,** x 560 to 1,140, y 245 to 858, z 2,123 to 2,148 (16 mm of fall, 9 of rim), drips from 700/500 into the shower pan, where it is seen at once. The shelf over the bath has to make room for it.
- **For climate:** in heating the two outdoor units melt their own frost and [let the water out below](https://www.daikin.co.uk/en_gb/faq/the-outdoor-unit-discharges-water-or-steam.html). They hang beside the rear door, so **ice can form on a way out.** [Plan 5 against the rules](plan-5-against-rules.md) names it and asks for trays; those need a drain that is kept warm, or another place for the water to fall.

### May it be used again?

| Use | Answer |
| --- | --- |
| Drinking, cooking, dishes, washing hands, shower | **Forbidden** |
| Shoots, sprouts, leaves, spray | **Forbidden** |
| **Toilet flush** | **Waits for a decision.** SAF-13 says "to the garden only". Poured in by hand, low, within a day, it would save up to 8 L of drinking water a day. The rule's owner may allow it, or the test makes it unnecessary |
| **Plant roots, through the feed tank's filter and lamp, within 24 hours** | **After one laboratory test** of our own units' water: copper under 0.2 mg/L in the mix, zinc under 0.3, lead under 0.015, no *E. coli*, no Legionella ([why](../gate-2/dryer-water-and-acid.md)). It would be over half of the plants' water in Atlanta, and in a loop copper builds up, so the loops are tested too. **Before any sample goes out the owner is asked** |
| On the ground outside | Only where the place allows it, and 2 m from every door |

The can's water stands at room temperature: empty it every day, rinse it weekly, plastic only on its way. No pipe joins it to the drinking water.

**Drinking water, corrected:** 81.1 L a day instead of 71.5, because the plants' 12 L (SIMULATED, year's mean) now come out of the tank; the pages before counted 2.4. 165 L last 2.0 days, 1.9 on a hot bright day, 2.4 with the two carried canisters.

## Weight of every change

| Change | kg |
| --- | --- |
| Pipes, 3.76 to 4.02 | +0.25 |
| Closed channel over the aisle, 6.0 m | +2.7 |
| Covers of the three drops | +1.1 |
| Steel near the hob | +0.9 |
| Raised lid over the air inlets | +0.15 |
| Clips, pads, screws; foam | +0.6 |
| Two funnels with trap and backwater valve, two leak tapes | +0.8 |
| Frost valves: two new, one gone | +0.3 |
| Handle and switch in the bath, frost sensor | +0.25 |
| Two air inlets at the sink go | -0.2 |
| Kitchen outlet and hose under the floor go | -0.9 |
| **1. Kitchen water** | **+5.9** |
| **2. Three tank walls** | **+0.9** |
| Hose, gutter, cup, can, leak tape | +1.2 |
| Tray under the exchanger | +0.75 |
| **3. Water from the air** | **+2.0** |
| **Together** | **+8.8** |
| Water standing in the longer pipes | +0.5 |

Mostly ASSUMED, sheets CALCULATED. The can's 9 kg of water are aboard only when parked.

## For the other threads

**Shared numbers and rules** (`params/th01.yaml` is as it was)

- Water +6.7 kg, garden +0.9, climate +1.2 (hose, gutter, tray) or all under water; water in pipes +0.5.
- `tank_fresh`, basis: 2.0 days of everyday use, 2.4 with two canisters. Pages for owners that name days without a hookup.
- New decision wanted for the way over the ceiling and the can (number from the rules thread); DEC-041 names the older way.
- SAF-22: the kitchen's frost outlet is gone. **Draining by itself at the front corner is unmet:** the basin's valves feel a warmer place than the pipes they empty. SAF-12: cold pipe under the ceiling beside the hot one. **SAF-13: may the water from the air flush the toilet?** SAF-35: pipes above the battery's floor and beside the power bay. Hazards: water pipe near the hob; ice below the outdoor units at the rear door; waves in the garden tanks from bouncing.
- Hitch: channel and can lie near and behind the axles, the bath's parts ahead of them; under 1 kg by estimate, still to be weighed in.

**Wiring**

- Three new leak tapes: basin funnel, kitchen funnel, sink cupboard floor. Into the chain that shuts pump, XV-101 and XV-102. **The two in the sink cupboard also stop drying and cooling of both climate units.**
- A switch on the new drain handle in the bath, in the same line as the others. DV-105 goes.
- TS-107: the kitchen's sensor moves from the rear door into the sink cupboard, at the outer wall; a fourth one at the front corner.
- Rear dirty tank at 90% stops drying and cooling of both climate units, by wire.
- Channel, steel cover and trays are bonded to the frame (SAF-09).
- Hob or smoke alarm shuts XV-102 and the pump, by wire.

**Control program**

- "Empty the can" by counted drying hours (up to 1.06 L an hour for each unit), a text only.
- Departure check: can empty, tank walls in, lids strapped. Frost card: can out.
- Garden level marks read the pump's half.

**CAD and layout**

- The coordinates above; the pipes along the sun wall between x 1,190 and 4,390 and the riser over the rear door go. The hole in the floor at 4,540/2,060 goes.
- Twelve small pads for screws in the roof panel along the channel, each for 40 N. Climate's fan box is still missing in the model.
- `cad/route/models/floor_battery.py` stops with KeyError 'rear': its guard is drawn as version 2, its sizes are version 3. `ceiling_fit.py` leaves that part out.
- Kitchen: hole and collar in the worktop, can's place in the sink cupboard. The shelf over the bath gives 27 mm to the exchanger's tray and a notch at x 1,140, y 866 to 899. The linen cabinet gives 60 mm at its end.

**Garden:** the three walls, pegs, level mark in the pump's half, scrubbing steps; add 0.3 kg for each tank. **Climate:** way C at the bath end, up to 35 mm less height; both units stop on the cupboard's tapes; the hose's way; its gutter stands ahead of the gas trays and may narrow their gap (118 L/s against 110 asked); the exchanger's tray, meltwater of the outdoor units, room in front of the units, the fan's stream at the channel. **Interior:** the linen cabinet, the channel's look.

## Still to be shown

1. A bench trial: 3 m of pipe with 2.5% fall and the real frost valves, does it empty, and how much stays.
2. The high point's air inlets with real tee and valve, 18 mm to the ceiling.
3. The dry trap under a trickle of 1 L an hour, and the backwater valve with a blocked sink.
4. One tank with its wall on a shaking table or on the trailer.
5. Real sizes of trap and backwater valve in the kitchen's 270 mm and the basin's 80 mm under the funnels. The can's coupling and air hose: can on, off, full.
6. A frost valve that opens by the cold of the front corner.
7. A laboratory test of the units' water.
