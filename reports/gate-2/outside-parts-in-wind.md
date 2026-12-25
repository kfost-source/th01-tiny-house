# Skylight, dish, screens and stored panels in wind

**Question (SAF-08, SAF-17, VT-07):** what holds the other outside parts on the road and in a storm, and what holds them if the first fixing fails? The roof panels have their own page, `roof-panel-mounts.md`.

**Answer: not yet twice. On paper every part has a first hold that is strong enough; the second hold is worked out only for the glass of the skylight and for the ground panels on the road.** What changes:

- **The dish travels inside.** It costs nothing, and the full roof has no place for it anyway.
- **The skylight gets structural glue and a removable metal frame** in place of the fixed lip in the drawing, and **toughened glass.** It gains 2 kg, perhaps 11.
- **The two roller screens, garden window and skylight, need a latch** that holds them up on the road and works from indoors. It is still to be designed. **The five framed screens come off for the drive** until a sample is tested.
- **The ground panels** ride in the aisle under four straps and a belt. **When parked no place meets our rules yet;** the best one is flat under the raised nose.

Nothing here is built or tested, so **SAF-08 and SAF-17 are still to be shown.** CALCULATED by `sim/outside-parts/parts.py` unless marked. The wind is the rule's 49 m/s (105 km/h and 20 m/s head wind), harder than our 55 mph; 45 m/s when parked.

| Part | Weight | First hold | If the first fails | Weight against the lists |
| --- | --- | --- | --- | --- |
| Skylight, glass | 50 kg | glue all round, 25 mm wide: 2.2 | metal frame, screwed: 3.8 | 48 in the list; +2, or +11 with thicker inner glass |
| Skylight, curb on the roof | in the shell | bonded to the roof, **still to be worked out** | **none;** both holds of the glass end in it | – |
| Dish | 1.2 kg | padded slot and strap indoors | indoors; under SAF-08's 2 kg | 0 |
| Roller screens, two | 13 kg | spring and magnets: 1.9 | **latch, still to be designed** | about +0.2, ASSUMED |
| Framed screens, five | 7 kg | eight screws each: 3.0 at the worst | seven screws: 2.6. **The fabric in its groove: still to be shown** | 0 |
| Ground panels aboard, eight | 110 kg | four loops over the stack | with any one open the other three hold: 1.85 | within the 15 of the list |
| The same, parked | 110 kg | four loops to eight ground anchors | the same, **if the anchors hold: still to be shown** | the 8 kg rack is no longer needed |

## 1. Dish: inside on the road, outside when parked

| | Fixed on the roof | **Inside on the road, outside when parked** | Always inside, under the skylight |
| --- | --- | --- | --- |
| Place | **None.** Six panels and the skylight leave strips of 100 to 180 mm; the dish is 299 x 259 | shelf over the rear window; then on its own foot where the sky is clear, 15 m of cable | over the garden, in its damp air |
| Wind | maker says ["96 kph or more"](https://starlink.com/public-files/specification_sheet_mini.pdf) (SOURCED); the rule asks for 177 | no wind on the road; parked in up to 22 m/s, 79 km/h | none |
| Signal | best | best, can be set clear of trees | **metal-coated glass blocks it:** makers measured [31 dB and more](https://www.cardinalcorp.com/wp-content/uploads/2023/01/CG08_07-2022.pdf) at phone frequencies (SOURCED). At the dish's own frequencies still to be read |
| Weight | mount, about 1 kg ASSUMED | **0** | 0 |
| Price | internet while driving | about 2 minutes at each stop (ASSUMED); none while driving, the phone network stays | no internet |

**Chosen: the middle one.** The foot gets two pegs, **still to be worked out.** It comes in when a gust of 22 m/s is forecast, which is when people leave the house anyway. Its plug needs a weatherproof socket on the outer wall instead of a cable through the roof: one roof hole less. **For safety messages the house must never count on the dish.**

## 2. Skylight

**Wind.** A pull of 1.7 times the gust's pressure as for the panels; upper case 2.7, for the US code's roof edge with a window left open (from memory, UNREAD). With 3 g upwards on the glass's own weight at the same time, in every row, which is harder than the rule asks:

| | At 1.7 | Upper, 2.7 |
| --- | --- | --- |
| Pull on the skylight | 6.1 kN | 8.9 kN |
| Glue alone, 25 mm, against its design strength of [20 psi](https://www.pecora.com/wp-content/uploads/2023/12/Structural_Glazing_Appraisal_7-14.pdf) | 2.2 | 1.5 |
| Metal frame alone, a screw every 100 mm | 3.8 | 2.6 |
| Outer vacuum pane, if its two 3 mm sheets work as one | 48 MPa | 70 MPa |
| The same if they slip on each other | 79 MPa | **115 MPa** |
| Inner laminated pane, 4.4 mm | 27 MPa | 39 MPa |

- **Glass.** Allowed for a 3 second gust: [93 MPa toughened, 47 heat-strengthened, 23 plain](https://softbank.iust.ac.ir/Railway/Codes/ASTM-standard/ASTM_2004_Standards/ASTM%202004%20PART%20IB/ASTM%202004%20Volume%2004.11%20Building%20Constructions%20(I)%20E%2072%20-%20E%201670/E%201300%20-%2003%20%20_RTEZMDA_.pdf) (SOURCED, older edition). **Plain glass is not enough:** the vacuum pane must be toughened, the laminated one heat-strengthened. If the two sheets slip, the upper case is over what is allowed, so **the maker's word on the vacuum pane is a must.** The laminated pane has 2 mm sheets, and heat-strengthened glass often starts at 3 (from memory): then it is 3 + 3 mm and 9 kg heavier. Bending is counted as small, which is on the safe side.
- **First hold: structural silicone.** The glue's design strength already holds a margin of 5 or 6 to breaking. The seal between the two panes must be structural too, or the outer pane leaves alone.
- **Second hold: a flat aluminium frame, 60 x 4 mm,** screwed down into the curb's glass-fibre frame, 45 mm outside the glass edge, with a soft strip over the glass. 4.2 kg with screws. It replaces the fixed outer lip in the drawing. **As drawn that lip does hold the glass, but the pane could neither be put in nor changed.** No screw goes into the roof. One screw in 2 mm of glass fibre: 1,200 N, prying doubles its load, both ASSUMED. **The edge must be drawn anew;** that its 60 mm fit beside the visible glass is still to be shown.
- **Cold.** The frame lies on the outside. The joint's warmth was not run again.
- **Not covered:** the curb's own bond to the roof, which carries the whole 6.1 to 8.9 kN; the pressure in the sealed gap between the panes when the house climbs a pass; hail, a person on the glass (SAF-29), twist of the house on the road (VT-24).

| Other ways to hold the glass | Why not |
| --- | --- |
| Fixed lip and rubber, as drawn | Glass cannot be fitted or changed; the lip's own strength is still unknown |
| Glue alone | One hold; nobody can see it age |
| Bolts through the glass | Holes weaken it, and vacuum glass cannot be drilled |
| A net or bars over the glass | Shade and dirt; the metal frame does the same |

## 3. Sun screens (design on branch `gate2/shades-shutters`, still to be merged)

**Framed screens** on beds, bath, kitchen and rear glass door, screwed to the leaf. If the fabric let no air through, the largest, 688 x 1,858 mm, would pull with 3.2 kN at 1.7; eight M4 screws of 1,200 N (ASSUMED) hold 3.0 times that, seven 2.6 (by hand). The real pull should be far smaller, because air gets behind the fabric. **What is still to be shown is that the fabric stays in its groove at 55 mph.** So they come off for the drive until a sample has shown it.

**Hand-cranked rollers** on garden window and skylight:

- **Rolled up on the road they sit inside the wall.** Bumps and wind on the bottom bar can pull it down with about 74 N. The magnets hold 100, with the spring 1.9 times. **With a broken spring only 1.35, under the 1.5 asked.** So a latch at both ends of the bar is needed. **It must work from indoors or catch by itself:** the bars hang outside the glass, one of them on the roof. The departure check reads both ends. Still to be designed.
- **The roll:** two end brackets; if one breaks, the front strip still cradles it. Its screws, one every 250 mm, hold 12 times.
- **On the skylight** the roll lies lengthwise on the roof, out in the wind: 762 N in a gust from the side with 3 g. Held at one end only it would twist off, so it needs **a third bracket in the middle:** that one alone holds 3.2 times.
- **Down when parked:** 1.7 at 22 m/s by the screen study, so 8 at today's limit of 10 m/s and 2.8 at the 17 it aims for. Up before 22 m/s. The rail is still to be found.

## 4. Ground panels stored aboard

Eight panels with backing, 110 kg, on edge in the aisle, 360 mm thick (thickness ASSUMED). Whether loose ground panels stay in the plan at all is being checked elsewhere. No wind indoors.

| Direction | Force | One fixing open |
| --- | --- | --- |
| Up, 3 g | 3.2 kN | an inner loop open: the worst of the other three carries 74%, 1 inch strap: 1.85 on its working load of 500 lb (2.2 kN) |
| Forward, 0.8 g | 0.86 kN | belt round the front end, 5.2; behind it a floor stop 60 mm high |
| Sideways, 0.5 g | 0.54 kN | **without a loop the stack falls over at 0.33 g;** one loop holds, floor eyes 600 mm apart |

- **Two loops are not enough:** with one gone the other sits off centre and the stack tips out. With three and an end one gone, the middle strap carries all, 1.37. Hence four, 300 and 850 mm each way from the middle.
- **Six panels** would give 2.45 with the same four.
- **Each floor eye pulls with up to 1.8 kN** (1.5 included). It must go through to the frame, not into the floor's foam.
- **The stack blocks the aisle.** On the road that is allowed; nobody may sleep there before it is out.

## 5. The same panels when parked and not set out

| | **Flat on the ground under the raised nose** | In the aisle | On a rack at the wall | In the truck |
| --- | --- | --- | --- | --- |
| Ways out | free: both bed windows drop beside it | **blocked, forbidden with people inside** | free | free |
| Wind | low and flat | none | 2.2 m² against the wind | – |
| Weight | 0 more, uses the panels' own anchors | 0 | 8 kg and more | the truck drives off with them |

**Chosen: under the nose, sun side down so that they make no power,** on four feet, lengthwise, four loops, each to two anchors of its own. **Treat them as live all the same.**

| Gust | Lift, likely / upper | Pull along the strap that **each** anchor must stand with an inner loop gone and a factor of 2.0 |
| --- | --- | --- |
| 22 m/s, people leave | 0.7 / 1.0 kN, against 1.1 of weight | 0.6 / 0.7 kN |
| 45 m/s, storm of SAF-17 | 2.8 / 4.2 kN | **2.9 / 3.6 kN** |

- Lift factors 1.0 and 1.5 are ASSUMED; the air may speed up under the nose. The simulation in `sim/nose-wind/` leaves the stack out.
- **This does not meet the rules as written.** SAF-08 and SAF-17 want the stack outdoors to stand 45 m/s and every anchor tested to that load. So test each anchor to 3.6 kN in the direction of its strap. Where the ground does not give that, the house does not stay there overnight with people and panels.
- **Never spend time on the panels when a thunderstorm, tornado or hurricane watch or warning is out: leave at once, leave the stack.** Only when a storm is forecast many hours ahead may the stack go back into the aisle, on its road straps, before people leave.

## 6. The nose

`sim/nose-wind/` holds a complete input file for a flow simulation, with a hand estimate and run order. It was only tried on a coarse grid. **It is not a result.**

## Checks

- Sums: `sim/outside-parts/results.csv`, `tests/test_outside_parts.py`.
- **Review:** a separate reviewer found 12 faults, all acted on. The worst: people would have packed panels while a storm came; two loops would have let the stack tip out; the first metal frame did not fit the drawn edge; the latches could not be reached. They confirmed the wind, glue, screen and strap sums. The corrections were tested, second review still due.

## Not covered

- **Height of the nose's underside,** 1.62 m, and the room there beside legs and neck: from the first version of the plan, not checked with the trailer.
- **Bed windows:** their closed sashes sit 0.5 m behind the nose's edge, where the pull at the side is strongest, about 1.9 kN each at 1.7. Latches: `latches-and-hinges.md`. **Whether their frame and glass stand one open latch is still to be shown.**
- Front door, power bay hatch, outdoor units, fan openings, the box for diesel cans, tail lights.
- Shaking over years, ageing glue, ice.

## Who needs what

1. **Shell:** skylight edge drawn anew with 25 mm of glue and a removable metal frame; the curb's bond to the roof; socket for the dish instead of a roof opening.
2. **Layout:** eyes and floor stop in the aisle, room for the stack under the nose, a slot for the dish.
3. **Trailer:** eight points on the frame for the floor eyes, 1.8 kN each.
4. **Screens:** a latch worked from indoors for the two rollers; a middle bracket on the skylight; a road test of one framed screen.
5. **Weight:** take out the 8 kg rack (the eight anchors must fit in the 15 kg listed, still to be checked), add 2 (up to 11) for the skylight and 0.2 for latches.
6. **Owner guides, controls:** dish in, framed screens off, latches shut, stack strapped, on the departure list.
