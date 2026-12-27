# Three plumbing points: kitchen water, walls in the garden tanks, water from the air

2026-12-26, version 3, floor plan 5, shared numbers revision 22. Design stage: CALCULATED on paper and tried in the 3D model of the house, trial with water still to come. Decision: [DEC-066](../../decisions/DEC-066.md). **Newer: [six open points](plumbing-open-points.md) (2026-12-27) counts before this page on frost, front valve box, leak tapes, drains and places; the frost figures here (0.9, -2.1, -0.6 °C) are replaced there.** Where it differs, this page counts before [plumbing in floor plan 5](../gate-2/plumbing-plan-5.md), [quick frost drain](../gate-2/quick-frost-drain.md) and [water off-grid](../gate-2/water-off-grid.md).

**Result:**

1. **Both drinking water pipes go over the aisle, in a closed channel under the ceiling.** 43 °C stays the hottest water in them. The far wall is closed (battery leads, low shelves, front door), and so is the older crossing over the rear door (climate units). Tried against the drawn house: free, once the linen cabinet gives 60 mm at its end.
2. **New: the two front frost valves sit in the coldest corner of the shower,** over its tray. On paper they now open while every pipe there is still at 0.9 °C or more, by themselves and without power, **as long as the linen cabinet's two openings stay open and its air is as warm as the bath's. With the openings covered it is -2.1 °C.** On the bath wall, as first drawn, the pipes could have been at -5 °C by then. **SAF-22 stays unmet:** a trial in real cold has to measure it, one stuck valve still leaves about 1 L, and slow hands need 11.9 of 10 minutes.
3. **New: each climate unit has its own way for its water.** Rooms unit: outdoors on the sun side. Garden unit: into the rear dirty tank. **On paper one leak, one blocked drain, one full tank or one lost supply takes the cooling of one unit at most (SAF-21);** the other goes on cooling, **and both go on heating.** The can under the sink stays out until a laboratory has cleared the water.
4. **One lift-out wall in each garden tank, provisional until a shaking trial.**
5. **Weight: 6.8 kg come in, 5.8 go out, 1.0 kg more against the plumbing's own list, and 1 to 5 kg more for the whole house,** because the shared list may hold less of what goes out. Its likely sum becomes 5,665 to 5,669 kg, 5,670 allowed. **Matched line by line since (revision 22): 4.4 kg more, sum 5,668; about 5,670 if the lighter flush pump is refused.**
   The 8 L pressure tank stays, 2 kg heavier than the small one tried before: it keeps the pump calm. The scald sums model steady flow and hold no pressure tank at all, so they are as good as before and still prove nothing about swinging.
6. **The house's water lasts 2.0 days on a normal day; 2.3 stood in the pages before.** Without a separate dryer the plants' water is no longer given back.

**Read by fresh separate readers:** 15 and 8 findings on version 1, see the changelog; 11 on version 2, 14 more on its mended state. This version answers them: heating goes on in every stop, the 5 °C rule limits drying only, hard frost cases printed, 8 L tank back, honest weight. What stays open is named below. **A fourth fresh reader went over those mends,** repeated the frost sums and named 11 points more, worked in on 2026-12-26 by the shared numbers' thread and read by their author only.

x from the front wall, y from the sun wall, z over the lower floor, middle of each pipe, all in mm. `water/plumbing/plumbing.yaml` holds everything; `empties.py`, `ceiling_fit.py`, `frost_grid.py` (in place of `frost_corner.py`, which made the tables below), `garden_walls.py`, `caught_water.py` and `weight_change.py` repeat the sums.

## 1. Drinking water to the kitchen, basin, shower and heater

It is more than the kitchen: the strip along the sun wall also carried the cold pipe from the water bay at the rear to basin, shower, toilet and heater at the front.

| Way | Frost and draining | In the way | Weight | Verdict |
| --- | --- | --- | --- | --- |
| Sun wall, as planned | Empties | Garden tanks, both returns, three feeds, root trays, vine gutter | 0 | Closed |
| **Far wall, low** (garden's proposal) | Would empty | Battery lead duct x 2,250 to 2,490, z 235 to 1,335: water over live leads; low shelves, refrigerator, front door x 1,040 to 1,946 | – | **Closed** |
| Far wall, high | Would empty | Power bay's equipment z 1,385 to 2,375, hood duct; water above the inverters | – | Closed |
| Under the floor | Pipes stand in the frost, full | Battery x 2,540 to 3,760 | about +3 kg with foam and heat cable (ASSUMED) | Out |
| Cold pipe only, small heater under the sink | The cold pipe still needs a way | A second hot tank with its own scald guards | about +8 kg (ASSUMED) | Out |
| **Ceiling over the aisle** | **Falls to both ends, 2.5% or more, also with the house 1° out of level** | Linen cabinet's end, 60 mm. Water passes above the battery's floor and 98 mm beside the power bay's closed housing, so the channel is closed | **+4.6 kg** | **Chosen** |

### Coordinates for CAD

| Pipe | Points x / y / z |
| --- | --- |
| **Cold, 1/2 in** (15.9 outside, 27.9 with foam) | 4,400/20/70 up to 4,400/20/2,305, 4,250/20/2,309, **highest point 4,250/1,385/2,345,** 1,182/1,385/2,264, 1,182/884/2,251, 1,165/884/2,250, down to 1,165/884/**355**; along the bath wall to 1,165/20/**330**, along the sun wall to the corner 20/20/**300**. From the heater it comes along the front wall and falls to the same corner |
| **Cold to the sink, 3/8 in** (12.7 outside, 24.7 with foam) | 4,250/1,385/2,345, 4,250/2,097/2,320, 4,378/2,097/2,316, 4,378/2,123/2,315, down to 4,378/2,123/470 |
| **Hot, 43 °C, 3/8 in** (foam over the aisle only, from y 960) | from the corner 20/20/**335** along the sun wall to 1,147/20/**365**, along the bath wall to 1,147/873/**390**, up to 1,147/873/2,250, 1,147/899/2,251, 1,154/960/2,253, 1,154/1,415/2,265, **highest point 4,150/1,415/2,345,** 4,220/1,415/2,343, 4,220/2,123/2,320, 4,354/2,123/2,315, down to 4,354/2,123/470 |
| Channel over the aisle, closed | 75 wide, 40 high round the pipes' middle: along y 1,362 to 1,438; across at x 4,197 to 4,273. End pieces, x / y / z: bath 1,141 to 1,199 / 899 to 1,438 / 2,230 to 2,284; kitchen 4,273 to 4,344 / 2,084 to 2,136 / 2,296 to 2,338; water bay 4,273 to 4,384 / 4 to 36 / 2,285 to 2,328 |
| Air inlets, under one raised lid | cold 4,250/1,385, hot 4,150/1,415; lid x 4,117 to 4,283, y 1,352 to 1,448, up to z 2,427, open to the channel, so drips stay inside |
| Covers | bath wall x 1,140 to 1,180, y 866 to 899, from z 460; water bay x 4,384 to 4,415, y 4 to 72, from z 1,000, also round the rooms unit's hose; kitchen x 4,344 to 4,413, y 2,108 to 2,136, from z 900 |
| Hole through the worktop | x 4,344 to 4,413, y 2,108 to 2,136, one hole with a collar 10 high |
| **Front frost drains DV-110 and 111** | **box x 43 to 138, y 43 to 128, z 130 to 370, over the shower tray (rim z 60), outlets z 110.** Two short pipes go through the shower's sheets from the corner. The box is open to the gap behind the sheets, sealed against the shower, with 15 mm of foam on the shower's side; knobs on the front |
| Kitchen frost drains DV-108 and 109 | at 4,380/2,065, outlets z 375; funnel x 4,355 to 4,440, y 2,045 to 2,085, rim z 310 |
| Line behind the kitchen funnel, 32 to 40 mm, with a lying dry trap and a backwater valve | 4,380/2,065/265, 4,300/2,040/257, 4,300/1,790/230, 4,398/1,743/156 into D3 |
| Linen cabinet | end panel moves from x 1,160 to about 1,105, so a closed strip of 60 mm stays for both pipes; door and floors shorter by the same |

**Tight places:** the kitchen cover ends 3 mm before the climate unit's leak tray (x 4,416) and touches the enamelled sheet (y 2,136). The hot pipe on the bath wall passes 0.6 mm beside the shelf over the bath (x 1,140) up to y 899, so the shelf needs a notch there; farther on it has room for its foam. At 1,165/884 it passes the cold pipe so closely that the cold foam thins to about 3 mm. The bath door's opening begins at y 900.

**What the try holds and leaves out** (`ceiling_fit.py`, 72 new pieces, 1,596 parts in the house): pipes with foam, channel with its three ends and lid, covers, gutter, hoses, air inlets, frost valves, corner box, funnel, trap line, tray and walls, tried against the drawn house, climate's fan box and 250 mm of free air ahead of its grille. **Compared with version 1, which CAD's draft 10 has drawn:** the way over the aisle is the same. Different are the low pipes between bath wall and front corner (75 to 105 mm higher), the corner box instead of the basin's funnel, the rooms unit's hose, and the can that goes. **Still missing in the model:** real sizes of valves and trap. The tray under the exchanger lies in the shelf's outline on purpose; the shelf has to make room.

### Checks

| | Result |
| --- | --- |
| **Empties** | All 9 sections, each foot has its own drain: cold DV-102, 108, 110; hot DV-109, 111. 2.1 L cold and 0.9 L hot run out in under half a minute a section. The high point leaves 18 mm between the air inlets and the ceiling, counted with a tee of 27 mm (ASSUMED) and a valve of [50 mm](https://www.gtsanders.com/userfiles/ad/documents/WATTS_0556031_Specification_Sheet.pdf) (SOURCED) |
| **Frost** | See [the front corner](#the-front-corner-in-frost). The two rear risers run behind thin covers, their valves stand in shut cupboards on the same walls. By the same sum the coldest riser is at 1.7 °C (kitchen) and 2.4 °C (water bay) when its valve opens; thermometers there belong to the trial. The heater bay stands in [the table of hard cases](#the-front-corner-in-frost). Over the aisle: whichever valve opens first takes the pressure away, and both mains run down to their feet |
| **Frost water near the doors** | The kitchen's and the front's water now stays in the house. **The outlet and hose on the door side go,** and with them the ice there. The rear corner's outlet stays, 2.1 m from the rear door with its hose |
| **Scalding** | The sums stand as they were, with the same pump and the same 8 L pressure tank (SAF-18 as a whole stays unmet until tested, no hot water at people before that): one mixer at 43 °C, two trips at 46 °C, heater and mixer where they were. All single faults stay at 49 °C or less. 1.75 L behind the mixer, 3.0 allowed |
| **Flow at the sink** | 5.1 L a minute hot, 5.8 cold, as before; 4 asked |
| **Germs** | Hot water still stands in less than 3 L. **The cold pipe over the aisle takes on warmth from the ceiling,** 24 to 27 °C in damp weather (ASSUMED), **and from the hot pipe beside it,** 2 to 4 °C more after a long draw (reader's estimate), both above the 25 °C of SAF-12. That rule is already unmet in a hot summer. Foam on both pipes, the daily purge of all three taps, and the first cup after a night goes into the sink |
| **Dirty water kept out** | Each frost drain ends in open air, 50 mm above the shower tray's rim and 65 above the kitchen funnel's. The garden unit's hose ends on its own side of that funnel, lower than the drinking valves' outlets by only 10 mm, so the splash plate between them has to be there. Behind the funnel a backwater valve and a dry trap, joined behind the sink's own trap. A level contact high in the funnel. A blocked sink then stops at the valve |
| **A leak over the aisle** | The closed channel falls to both sides. Water comes out at the foot of the bath cover, the water bay's tray or the sink cupboard. A tape at each shuts the pump and both main valves by wire. Joints stand at the highest point, at the ends and at the tight corners 1,182/884 to 1,165/884 and 4,378/2,097 to 2,123, all inside channel or cover. **Open:** the seams of channel and lid against a spraying pinhole (SAF-35 speaks of a cracked tank; this is its neighbour); the way passes above the battery's floor, which has no hole there, and beside the power bay |
| **Hob** | The pipes pass about 130 mm behind the hob's edge and above the hood. Water on burning oil is the danger: steel of 0.4 mm instead of aluminium on the last 2.1 m, and **a hob or smoke alarm should shut XV-102 and the pump** |
| **Climate units** | The crossing is about 200 mm ahead of their fronts (60 mm at the two corners), so their air intake stays open; climate should confirm it. **The hoses no longer cross in front of the rear door** |
| **Garden's fan** | Its grille ends at y 955. The channel begins 407 mm ahead of it, close under the ceiling, and part of the damp stream touches it. Foam and closed channel keep sweat off the aisle; the smoke test for the fins looks at it too. The two mixing fans' space, y 1,135 to 1,335, is 27 mm away; their blowing direction is still to be fixed |
| **Way C** | The round air duct over the aisle, climate's way back, y 1,000 to 1,150, z 2,241 to 2,391, stays free along the aisle. **At the bath end pipes and channel now take up to 35 mm of its height,** just where it enters the exchanger's shelf: there it has to go higher or be flattened. Climate relies on this way if the garden turns out too damp |
| **Warmth** | 3 m of plastic pipe grow about 15 mm from cold to 43 °C. They lie loose in the channel and bend at both ends |

**For every day:** heads clear 2,235 mm in the aisle. Draining by hand: the two front knobs are now in the shower. One person, single knobs, warm hands 8.0 minutes, in gloves 14.5. With linked handles 5.0, in gloves 8.9, **with slower hands 11.9, over the 10 of SAF-22.**

### The front corner in frost

A pipe between outer wall and inner sheet is colder than the room. How much, is a fixed share of the difference between room and outdoors (CALCULATED by the older sum, replaced by [the grid](plumbing-open-points.md#1-frost); wall U 0.30, the target; air films and corner effects ASSUMED).

| Place | Share |
| --- | --- |
| Bath wall, inside, where version 1 had both valves | 0 |
| Behind the shower's sheets, plain wall / front corner | 0.07 / 0.10 to 0.13 |
| Pipes' strip in the linen cabinet, with two openings of 60 cm² / shut | 0.13 to 0.18 / 0.19 |
| **New valve box in the front corner, behind 15 mm of foam, wherever in it the valve hangs** | **0.16 to 0.23** |

A frost valve opens near 3 °C, taken as 2 °C at the latest.

| Outdoors | Version 1: coldest pipe when the valve opens | **New: coldest pipe when the valve opens** | New: room then |
| --- | --- | --- | --- |
| -10 °C | -0.2 °C | **1.7 °C** | 4 to 7 °C |
| -20 °C | -1.9 °C | **1.4 °C** | 6 to 10 °C |
| -37 °C | **-5.0 °C** | **0.9 °C** | 9 to 15 °C |

**The hard cases,** each with the valve 1 °C late and hanging in the warmest place of its box:

| Coldest pipe when the valve opens | -10 °C outdoors | -20 °C | -37 °C |
| --- | --- | --- | --- |
| Linen cabinet, openings open, as warm as the bath (table above) | 1.7 | 1.4 | 0.9 |
| **Linen cabinet, openings covered** | 0.7 | **-0.3** | **-2.1** |
| **Linen cabinet 2 °C colder than the bath, openings open** | 0.0 | **-0.2** | **-0.7** |
| Heater bay, between front wall, far wall and floor: better corner | 2.3 | 2.5 | 3.0 |
| **Heater bay, worst corner** (ASSUMED) | 1.2 | 0.5 | **-0.6** |

A pipe a little under 0 °C takes hours to freeze hard (3.6 hours at -5 °C, bare), and the open valve empties it in under a minute. SAF-22 asks for more than that: open before any part reaches 0 °C.

- **So the valves have to feel the corner, and nothing there may be colder than they are.** The linen cabinet's strip gets two openings of 60 cm², top and bottom, or the pipes there freeze first: next table.
- **The price:** they open early. In a heated room of 18 °C it would take -46 °C outdoors; in a room of 15 °C, -37. Then 1 L runs into the shower, if the alarm sensor below has stopped the pump first; else 3 to 4 L, until the low-pressure guard stops it (reader's estimate).
- **A warm shower warms the box and delays the valve.** Foam shields it only for a while; the trial tries a shower in a cold house too.
- **The alarm sensor (TS-107) sits in the same box:** 5 °C there means a room of 10 °C at -10 °C outdoors, 13 at -20 and **18 at -37, so in such cold the heating has to hold more than 18 °C.** It stops heater, pump and house valve until a person resets them, before the valves open. **An earlier warning at 8 °C,** message only, is asked of the control program. The valves need neither it nor any power.
- **Unmet or open:** draughts, wet foam and metal in the wall are outside these sums, and 0.9 °C is a thin margin. **Trial: five thermometers along the pipes, one in the heater bay, one in the box, the heating off on a cold night, once with the linen cabinet full; the box has to stay the coldest.** One stuck valve leaves about 1 L in the front pipes.
- **Shower spray and cleaner can reach the two outlets under the box.** They get a small shield, open below, and are wiped at every cleaning; the first water after a drain is thrown away anyway.
- **Germs and leaks:** the box is sealed against the shower, its outlets end in open air. Two holes in the shower's sheets are two places that can leak behind them.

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

**How much:** the two climate units take out 2.4 L a day on average in Denver, 6.4 in Minneapolis and Phoenix, 7.4 in Seattle, 11.1 in Atlanta, **at most 13 to 23 on one day** (SIMULATED, climate). One unit gives 1.06 L an hour at most.

| Way | Rear dirty tank lasts, year's mean / worst day | One fault stops | Verdict |
| --- | --- | --- | --- |
| Both into the rear dirty tank, stop at 90% (version 1) | 2.0 to 2.7 / 1.4 to 1.9 days | **Both units: against SAF-21** | Out |
| Both into the tank, only a warning at 90% | the same, then dirty water stands in the pipes up to the cap in the floor | Nothing, but it floods | Out |
| Both outdoors | 3.0 / 3.0 | Both, if the outlet is blocked; trickle near 0 °C ices the frost drain's pipe | Out |
| **Each unit its own way** | **2.4 to 2.8 / 1.9 to 2.3** (half each, ASSUMED) | **One unit** | **Chosen** |

"Lasts" takes 21 L a day of other water into that tank and 63 L to its stop.

### Where it runs

Hose 14 outside, 10 inside, in a small gutter ahead of the leak trays; falls 2.8% or more; the top of each drop stays open.

- **Rooms unit, outdoors:** 4,485/770/1,998, 4,406/770/1,994, 4,406/62/1,972, down beside the cold riser inside its cover to 4,406/62/250, 4,440/110/200. **It has its own small funnel (rim z 120), its own hole of 25 mm at 4,440/110 and its own 14 mm hose** beside the frost water's hose, to the sun side, 2.1 m from the glass door. Under the floor the stub ends at z -170 in an open drop. So this water and the pump's frost drains share no pipe, and a blocked hose drips under the house.
- **Garden unit, into the rear dirty tank:** 4,485/2,123/1,998, 4,406/2,123/1,960, down inside the kitchen cover to 4,406/2,123/480, 4,424/2,063/365, 48 mm over the kitchen funnel's rim.

### Which fault stops which cooling

**Answered by wiring on 2026-12-26: [wiring-frost-flap.md](wiring-frost-flap.md).** By wire the stop takes a unit's whole power, and only while it is over 10 °C outdoors; under 10 °C no drain takes it, so heating stays and the program alone ends cooling and drying. The two stops share one supply bar, fed from both battery halves. Where the table below says otherwise, that page counts.

**"Stops" means cooling and drying. Heating goes on in both units in every row:** it makes no water indoors, and the rooms unit is the heat that counts in frost (FM-C01).

| Fault | Rooms unit cools | Garden unit cools | Heating |
| --- | --- | --- | --- |
| Rooms unit's funnel or hose blocked | stops | **cools on** | both |
| Sink drain or kitchen funnel blocked, rear dirty tank at 90% | **cools on** | stops | both |
| **Drinking pipe leaks over the aisle,** any or all leak tapes wet | **cools on** | **cools on** | both |
| A level contact's wire cut (counts as full) | its unit only | its unit only | both |
| One 24 V supply lost | its unit only | its unit only | both, once wiring has shown that the lost relay leaves the heating call alone |
| Outdoor sensor reads falsely cold on a hot day | **cools on;** only its drying rests | **cools on** | both |
| Outdoor sensor dead, jumping or doubtful | counts as cold: **cools on,** only its drying rests | **cools on,** dries | both |
| Outdoor sensor reads falsely warm in frost | dries, up to 1.06 L an hour onto a freezing outlet; ice can reach the frost drain's hose beside it | dries | both |
| **A block fails: contact stuck dry or relay welded** | full funnel runs over in the water bay, its tape shuts the water, **the unit drips on until a person switches it off** | sink cupboard the same | both |

- **A level contact high in each funnel blocks its own unit's cooling and drying when the funnel stands full;** running water passes below it. **The leak tapes stop pump and main valves only,** because one leak over the aisle can run down all three covers.
- **By wire: own contact, own relay, own fuse, own 24 V supply, one from each battery half.** Wiring has to confirm that two such supplies exist. Every stop sounds "one climate unit is out".
- **Answered since by the wiring (DEC-067): over 10 °C outdoors a full drain cuts its unit's power, heating too; under 10 °C it cuts nothing and the program has to end the cooling.** So the column "heating" above holds in the cold only. Written before that: **How to block only cooling and drying is still open.** The contact goes to the unit's call for cooling, its power stays on. Wiring and climate have to show it with the chosen unit.
- **A full rear tank is an everyday event, every 1.9 to 2.8 days.** Until it is emptied the garden unit is out of cooling, and the next single fault ends all of it. So the 90% message asks for emptying the same day.
- **Shown so far by a list of names only** (`caught_water.py`); the circuit itself is still to be drawn and tried.
- **SAF-21 stays unmet for its older reasons:** with one unit left, Phoenix still reaches 32 °C in the hard case. This change only keeps the plumbing from making it worse.
- **After the stop at 90%** the tank has 7 L left. The unit's last drops need under 1 L.

- **Tape still wet with the water shut: switch off the climate unit above it.** This line belongs on the panel.
- **Defrost:** in heating the indoor coil runs cold for minutes, so "no water indoors" is still to be shown then. Trial 5 tries a defrost with a full funnel.

### In frost

- **Under 5 °C outdoors the rooms unit is asked for no drying,** so its outlet stays free of ice, and the frost drains' pipe too, as long as the outdoor sensor tells the truth. **A lost or doubtful sensor counts as cold:** that costs only the rooms unit's drying. The garden unit dries alone; it can take out 25 L a day, more than the wettest day gave both. Climate has to confirm the hours. **The rule limits drying only; a call for cooling or heating always passes,** also when the one outdoor sensor is wrong.
- **Empty house:** the hoses hang indoors, fall all the way and hold only drops.
- **Where a place forbids drips on the ground,** the outlet's hose goes to that place's drain or into a can that is emptied by hand.
- **The exchanger's core has no drain.** In everyday air at 0 °C outdoors up to 0.2 L an hour can stay in it. **After a shower, at 85% in the bath, 0.4 to 0.9 L an hour at 0 °C and 0.3 to 0.7 at 5 °C,** depending on how much moisture the core hands back (CALCULATED). **A tray under it, aluminium 0.5, with 2% of fall to one point,** x 560 to 1,140, y 245 to 858, z 2,123 to 2,148 (16 mm of fall, 9 of rim), drips from 700/500 into the shower pan, where it is seen at once. The shelf over the bath has to make room for it.
- **For climate:** in heating the two outdoor units melt their own frost and [let the water out below](https://www.daikin.co.uk/en_gb/faq/the-outdoor-unit-discharges-water-or-steam.html). They hang beside the rear door, so **ice can form on a way out.** [Plan 5 against the rules](plan-5-against-rules.md) names it and asks for trays; those need a drain that is kept warm, or another place for the water to fall.

### May it be used again?

| Use | Answer |
| --- | --- |
| Drinking, cooking, dishes, washing hands, shower | **Forbidden** |
| Shoots, sprouts, leaves, spray | **Forbidden** |
| **Toilet flush** | **Waits for a decision.** SAF-13 says "to the garden only". It would save up to 8 L of drinking water a day. The rule's owner may allow it, or the test makes it unnecessary |
| **Plant roots, through the feed tank's filter and lamp, within 24 hours** | **After one laboratory test** of our own units' water: copper under 0.2 mg/L in the mix, zinc under 0.3, lead under 0.015, no *E. coli*, no Legionella ([why](../gate-2/dryer-water-and-acid.md)). It would be over half of the plants' water in Atlanta, and in a loop copper builds up, so the loops are tested too. **Before any sample goes out the owner is asked** |
| On the ground outside | Only where the place allows it, and 2 m from every door |

**The 9 L can comes back after that test:** under the sink, on a coupling, 0.75 kg, poured out by hand once a day. It would bring 0.1 to 0.2 days. Its place, x 4,497 to 4,637, y 1,740 to 2,025, z 90 to 370, stays free. No pipe joins this water to the drinking water.

**Drinking water, corrected:** 81.1 L a day instead of 71.5, because the plants' 12 L (SIMULATED, year's mean) now come out of the tank; the pages before counted 2.4. 165 L last 2.0 days, 1.9 on a hot bright day, 2.4 with the two carried canisters.

## Weight of every change

| Comes in | kg |
| --- | --- |
| Closed channel over the aisle, 6.0 m, aluminium 0.5 (was 0.7) | +1.95 |
| Covers of the three drops 0.85, steel of 0.4 near the hob 0.85, raised lid 0.1 | +1.8 |
| Clips, pads, screws, foam | +0.6 |
| Kitchen funnel with trap and backwater valve 0.35, corner box 0.15, two leak tapes 0.1 | +0.6 |
| Frost valves: two new, one gone | +0.3 |
| Handle, switch and frost sensor in the shower's corner | +0.25 |
| Two air inlets at the sink, kitchen outlet and hose under the floor go | -1.1 |
| Longer pipes, 3.76 to 4.02 | +0.25 |
| **1. Kitchen water** | **+4.6** |
| **2. Three tank walls** | **+0.9** |
| Two hoses, gutter 0.4; two level contacts 0.1; own funnel, stub and hose of the rooms unit 0.25; tray under the exchanger 0.55 | +1.3 |
| **3. Water from the air** | **+1.3** |
| **Together** | **+6.8** |

| Goes out of the plumbing | kg | What it costs |
| --- | --- | --- |
| **Front dirty tank: floor, sides and inner walls 4 mm instead of 5,** like the rear tank; lid stays 5 | **-2.0** (CALCULATED) | Lid 12 MPa and inner wall 3 with a full tank at 3 g and factor 1.5; end wall about 11 at 0.8 g forward and 1.5 (reader's sum); the material gives way at about 20. Weld strength and cold are open. The frost and drop trial decides, as for the rear tank |
| **Flush pump of 2.2 kg instead of 3.6** ([Shurflo 2088-474-144](https://asset.conrad.com/media10/add/160267/c1/-/en/001602698DS01/datasheet-1602698-shurflo-2088-474-144-1602698-low-voltage-pressure-water-pump-690-lh-30-m.pdf)) | **-1.4** (SOURCED) | Slower: the toilet's own 8 L tank gives the flush, the pump refills it in about half a minute. It has brushes that spark, so its place needs climate's yes, or a sealed pump of 1.7 to 2.7 kg |
| **Thin drain pipe, 1.8 mm,** for basin, sink, small tank and can funnel | **-1.0** (CALCULATED) | Pushed joints, only where a hand reaches. The plumber has to accept it. Toilet, shower, garden tray and relief funnel stay heavy |
| Drinking tank: floor 5 mm instead of 6 | -0.6 (CALCULATED) | It lies on its tray everywhere; walls and lid stay |
| Two capped parts for a later shower loop | -0.45 (ASSUMED) | Fitting the loop later means opening the shower's wall; the empty conduit stays |
| Heater's vessel: [the maker says 2.0 kg](https://bim.reflex-winkelmann.com/Reflex/CZ/en_GB/library/product/Refix-DD/7381500), a shop 2.7; with a T-piece 2.3 | -0.4 (SOURCED) | Only the figure changes |
| **Together** | **-5.8** | |

**Net 1.0 kg more against the plumbing's own list** (`weight_change.py`), 7.8 kg less than version 1 of this page.

**For the whole house, as written before the match** ([result](../gate-1/gooseneck-weight.md): 4.4 kg more, sum 5,668)**.** The shared list has one line of 181 kg for all water parts. It took in 7 of the 11 kg the plumbing had grown by, part of the rest stands in another line. So up to 4 kg of what goes out here may be missing there, and taking them off would count them twice.

| | Net for the house | Likely sum, 5,664 before | Limit 5,670 |
| --- | --- | --- | --- |
| As planned | +1 to +5 kg | 5,665 to 5,669 | Under |
| Flush pump and thin drain pipe refused | +3.4 to +7.4 | 5,667 to **5,671** | **Over at the upper end** |

- **Still missing in these sums:** roof pads, splash plate, shield, relays and their wire, under 1 kg together (a guess), and 0.5 kg of water in longer pipes if the house travels with full pipes. **With them the planned case ends at about 5,670, with no room left.**
- The middle of 5,747 kg became 5,752, 82 over the limit (revision 22).
- **Put aside: a pressure tank of 0.71 L,** 2 kg lighter. It would start the pump every 4 to 8 seconds at the basin, and with under a second of water in reserve the mixer and the hot valves could swing. The scald sums hold no pressure tank at all; swinging has to be tried with the 8 L tank too.

**Further steps, kept in hand:** an American shower valve instead of the Rada, about 1.4 kg, if a plumber finds one for our low pressure; no walls in the garden tanks, 0.9 kg, but then sway has 4.9 of 5% used.

## For the other threads

**Shared numbers and rules** (done with revision 22, 2026-12-26)

- Water system -0.5 kg (4.6 for the pipes, 0.75 for hoses and drain, less 5.8), garden +0.9, climate +0.55 (tray), against the plumbing's own list; up to 4 more against yours.
- Rows for the failure table: level contact stuck dry or wet, outdoor sensor false, corner valve opening early.
- Water in pipes +0.5. The flush pump may stand in the bathroom's line.
- `tank_fresh`, basis: 2.0 days of everyday use, 2.4 with two canisters. `units_water`: half outdoors, half into the rear dirty tank.
- **DEC-066** is written on this branch. DEC-041 names the older way.
- SAF-22: frost valves in the corner, trial wanted; it stays unmet. SAF-21: each climate unit has its own drain and its own stop. SAF-12 stays unmet: cold pipe under the ceiling beside the hot one. **SAF-13: may the water from the air flush the toilet?** Hazards: water pipe near the hob; ice below the outdoor units at the rear door; waves in the garden tanks from bouncing.
- Hitch: channel and hoses lie near and behind the axles, the bath's parts and the front tank ahead of them; under 2 kg by estimate, still to be weighed in.

**Wiring**

- Leak tapes: foot of the bath cover, sink cupboard floor, water bay floor. All into the chain that shuts pump, XV-101 and XV-102.
- **Each climate unit's stop by its own signals: rooms unit from the level contact in its funnel; garden unit from the level contact in the kitchen funnel and the rear tank's 90% mark. Two relays, two fuses, two 24 V supplies, one from each battery half. The stop blocks the call for cooling and drying; power and the call for heating stay: please confirm how.**
- A switch on the new drain handle in the shower's corner, in the same line as the others. DV-105 goes. Extra-low voltage only there.
- TS-107: the kitchen's sensor moves from the rear door into the sink cupboard, at the outer wall; a fourth one in the corner box.
- Channel, steel cover and trays are bonded to the frame (SAF-09).
- Hob or smoke alarm shuts XV-102 and the pump, by wire.

**Control program**

- Under 5 °C outdoors only the garden unit dries; a call for cooling passes, and a lost or doubtful outdoor sensor counts as cold, which rests the rooms unit's drying only. A stop of one unit: message "one climate unit is out of cooling", the other cools on, both heat. Warning at 8 °C in the shower's corner, ahead of the stop at 5.
- Departure check: tank walls in, lids strapped.
- Garden level marks read the pump's half.

**CAD and layout**

- What changed since draft 10: the fourth paragraph of [Coordinates for CAD](#coordinates-for-cad). The hole in the floor at 4,540/2,060 goes, one of 25 mm at 4,440/110 comes.
- Twelve small pads for screws in the roof panel along the channel, each for 40 N.
- Kitchen: hole and collar in the worktop. The shelf over the bath gives 27 mm to the exchanger's tray and a notch at x 1,140, y 866 to 899. The linen cabinet gives 60 mm at its end, with two openings of 60 cm² **that nothing can cover: a raised grille with a 20 mm rail ahead of it,** top and bottom. The shower's sheets get two holes in the corner.

**Garden:** the three walls, pegs, level mark in the pump's half, scrubbing steps; add 0.3 kg for each tank. **Climate:** drying under 5 °C outdoors by the garden unit alone; way C at the bath end, up to 35 mm less height; gutters ahead of the gas trays may narrow their gap (118 L/s against 110 asked), now only beside the units, no longer between them; the exchanger's tray; meltwater of the outdoor units; the flush pump's place. **Interior:** the linen cabinet, the channel's look, the corner box.

## Owner pages: new wording, all changed with revision 22

| Page | Now | New |
| --- | --- | --- |
| `handbook/guides/5-without-a-hookup.md`, line 30 | "a full tank lasts 2.4 days, 2.8 with two full canisters of 4 gal (15 L); with care nearly 3" | "a full tank lasts 2.0 days, 1.9 in great heat, 2.4 with two full canisters of 4 gal (15 L)" |
| `handbook/guides/2-where-to-park.md`, line 53 | "drinking water, and a place to empty the waste tank, within two days" | "drinking water every second day, and a place to empty the waste tanks within two days. **The rooms' climate unit drips water on the ground on the sun side, unfit for drinking: ask whether the place allows it, else lead its hose to a drain**" |
| `handbook/cards/4-heating-lost.md`, line 37 | "one lever, eight knobs, the taps" | "one lever, **nine** knobs, the taps" |
| `handbook/routines/3-every-day.md`, line 17 | "In damp summers the rear dirty tank fills in about two days" | "In damp summers the rear dirty tank fills in about two days. **At 90% the garden's climate unit stops, the rooms' unit cools on: empty the tank the same day**" |
| `handbook/routines/1-arriving.md`, line 28 | "Frost water hose (planned): lay it from behind the rear tyre, away from the glass door. Else ice there" | "**Two water hoses (planned), every time, also in summer:** lay them from behind the rear tyre, away from the glass door. **The wide one is for frost water, the thin one for the rooms' climate unit.** Else ice there" |
| `reports/gate-4/handbook-pictures.md`, line 41 | "eight knobs by number, two of them under the sink" | "nine knobs by number, two of them in the shower's corner, two under the sink" |
| `docs/build-guide/water.md`, by `manufacturing/plan.yaml`: W1, W2, W3 | "about 2.3 ordinary days, 2.7 with two canisters"; "ten frost valves must all open"; "Ten frost valves, by the plumbing list" | "about 2.0 ordinary days, 2.4 with two canisters"; "**eleven** frost valves must all open, **and the shower's corner has to be the coldest place of the front pipes: trial**"; "Eleven frost valves. **DV-110 and 111 in the box in the shower's front corner, 108 and 109 over the funnel under the sink**" |

| `docs/build-guide/water.md` line 54, `manufacturing/plan.yaml` line 192 | "pump and frost drains at x 4,560, y 110" | "pump and frost drains at x 4,560, y 110; **the rooms unit's drip water at x 4,440, y 110, a hole of 25 mm**" |
| `manufacturing/order-sheets/04-tanks.md`, line 19 | Front dirty tank 230 mm high | **240 mm high; floor, sides and inner walls 4 mm, lid 5** |
| A card or a line on card 3 | nothing yet | "**One climate unit is out of cooling:** empty the rear dirty tank. Look whether the thin hose outside or the sink is blocked. The other unit cools on, both heat. Shut the shades until it is back" |

**Already changed on this branch:** [the draining page](../../handbook/routines/11-water.md): three knobs in the water bay, two in the shower's front corner, two under the sink. Line numbers as on this branch. **[Card 3](../../handbook/cards/3-cooling-lost.md) can stay:** it speaks of all cooling lost. The parking page, the picture list, the order sheet and the missing card are new against the first count of seven.

## Still to be shown

1. **A cold night with thermometers in the front corner,** the linen cabinet's strip and the valve box, before anybody trusts the valves.
2. A bench trial: 3 m of pipe with 2.5% fall and the real frost valves, does it empty, and how much stays.
3. The high point's air inlets with real tee and valve, 18 mm to the ceiling.
4. The dry trap under a trickle of 1 L an hour, and the backwater valve with a blocked sink.
5. **Each unit's stop tried alone:** fill each funnel, cut each wire, take each supply away, wet all tapes, and see that the other unit cools on.
6. One tank with its wall on a shaking table or on the trailer.
7. Real sizes of trap and backwater valve in the kitchen's 270 mm under the funnel; real frost valves in the corner box, 95 x 85 x 240 mm outside, 15 of it foam.
8. Heating in both units while a funnel stands full; cooling in both with the outdoor sensor held in ice water.
9. A laboratory test of the units' water.
