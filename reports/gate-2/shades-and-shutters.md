# Sun screens and night shutters

**Question:** what covers the glass against the sun by day and the cold at night, for how much weight? (brief 4.13; SAF-21, SAF-40, SYS-005, SYS-016)

**Answer, provisional: one light screen per window, outside the glass, for both jobs. About 28 kg (23 to 37) in place of the 68 kg in the weight list** (CALCULATED, about half of it from ASSUMED parts). The list has 32 kg for night shutters and 36 for screens, the middle of a reviewer's 27 to 45. No motor, no power: a cord pulled in the room brings the screen down, a spring lifts it. The screens sit in the depth of the wall, on the window's moving part, so that an escape window can open with its screen down. **That is not shown yet.**

**No separate night shutters.** Inside ones make the glass behind them wet, outside foam ones weigh 35 kg, and 32 kg of shutters would keep in only about 1.3 kWh of heat in an average January night in Minneapolis.

**Not proven:** nothing is built or tested. No escape window with this screen has been drawn in full or tried. The side rail is not found as a loose part, the spring is made for indoors, and the shell must move the window frames 37 mm inwards.

![Drawing](../../sim/covers/screen.svg)

Numbers: `sim/covers/results.md`, CALCULATED by `sim/covers/covers.py` from `covers.yaml`, where every input has its label. For the shorter gooseneck, 8.75 m² of glass in seven holes.

## The house sets three limits

1. **Nothing may stick out.** The body is 2,420 mm wide and `th01.yaml` allows 2,438 on the road, so 9 mm a side. Boxes of finished screens are 85 to 150 mm deep. So the screen goes into the wall: with the frame flush inside, 67 mm are free in front of it. The shell study's run with a frame 50 mm in (lined opening) is as warm as with a flush one, 14.5 °C against a dew point of 11.6; the chosen frame has not been run there.
2. **Anything inside the glass makes it colder.** At -10 °C, 21 °C and 55% in the room the bare window edge has 15.2 °C. Behind a foam panel it has about 4, behind a cellular blind about 7: wet, which SYS-005 forbids. The US lab PNNL [saw the same](https://pnnldoc.pnnl.gov/main/publications/external/technical_reports/PNNL-33380.pdf): with a closed cellular shade and only 25% humidity, water appeared from -4 °C (25 °F) down, and later ice (as read by a page reader).
3. **Four of the seven windows are ways out.** What covers them must move with them, without a second action.

## Screens against the sun

| | Chosen: roller screen in the wall, by cord | Finished zip screen, bought | Loose fabric on rods, clipped on | Fixed louvre |
| --- | --- | --- | --- | --- |
| Weight | **28 kg** (23 to 37) | about 50 | about 12 | about 52 |
| Sun let in, of what bare glass lets in | about 0.14 | the same | 0.15 to 0.25, ASSUMED | 0.2 to 0.5, by sun height, ASSUMED |
| Price, all windows | about $3,500, rough | $7,000 to 14,000, ASSUMED | about $1,200, ASSUMED | $5,000 or more, ASSUMED |
| Power, who closes it | none; one person from the room, about 4 minutes (times ASSUMED) | motor or crank | none; from outside, on a ladder, roof too | none, always closed |
| Wind | edges held; see below | tested, [35 m/s at 3 x 3 m](https://architectureanddesign.com.au/getattachment/9bb7f9c8-7d3e-4d94-88d5-4dda746a2ac1/attachment.aspx) | off above about 10 m/s, ASSUMED | stays |
| Rain, ice | open weave dries; may freeze in its rails | the same | taken off | snow and leaves lie on the roof one |
| On the road | rolled up inside the wall line | sticks out 85 mm or more | in a bag | sticks out |
| Escape | opens with the window | on the wall: blocks the window | must be knocked off | blocks the window |
| When it fails | both cords break: it goes up. One breaks: the bar may stick aslant. Pull it by hand from outside | dead motor: crank, if fitted | lost in wind | nothing to fail |
| Main reason against | parts must be proven together | weight and width | misses SAF-21: roof, ladder, 5 minutes | halves the free winter sun, 5 to 13 kWh a day |

## Covers against the cold

| | The same screen, down at night | Inside foam panels, 25 mm | Inside cellular blinds | Outside folding foam panels, one part for sun and cold | Outside roller shutters, one part for both |
| --- | --- | --- | --- | --- | --- |
| Weight, all glass | **0 more** | 5 kg; four windows 2 | about 14 | about 35 | about 58 |
| Heat loss saved, of 7.9 W/K | 0.6 (0.3 to 0.9) | 2.8 (2.1 to 3.5); four windows 1.0 | 1.9 | 2.4 | 1.2 |
| Average January night, Minneapolis | 0.3 kWh | 1.3; four windows 0.5 | 0.9 | 1.1 | 0.6 |
| Glass at -10 °C | dry, 0.6 to 1.4 °C warmer | **wet** | **wet** | dry, 2 to 4 °C warmer | dry |
| Price | none | about $400 for four, rough | from [$53 a window](https://www.homedepot.com/p/Perfect-Lift-Window-Treatment-Latte-Cordless-Light-Filtering-Eco-Polyester-Cellular-Shades-36-in-W-x-60-in-L-QNLT360600/331437404) without side tracks | about $3,000, ASSUMED | $4,000 or more, ASSUMED |
| Closed by | cord | hand, stored by day | hand | from outside; the roof one hardly at all | strap or motor |
| Escape | opens with the window | pressed into the sash, opens with it | must be raised first | in the way | in the way |
| Wind and road | as above | inside | inside | big leaves; stick out | roll box about 137 mm |
| When it fails | stays up: a little more heat lost | falls off | stays up | swings loose | **stuck shut over a way out** |

- **What is lost by this choice:** about 2.2 W/K against shutters on all glass, 1 kWh of heat in that January night and 0.45 L of diesel in three days at -20 °C. That is about 0.4 kWh of electricity a night at a heat pump's factor of 2.5 (ASSUMED), against about 19 kWh a day the house uses then.
- **The brief is met only in part:** it asks for insulated shutters or shades that cut heat loss and protect the glass on the road. The screens cut 7% of the glass's loss and protect nothing on the road.
- **Do not count the night saving** when sizing heat. In frost with rain, snow or fog the screens stay up.
- **The option on the shelf:** four foam panels, 2 kg, for beds, kitchen and rear window. They make sense if a real winter shows a need. The glass behind them is wet below about 4 °C outside at 55% in the room, -4 °C at 40%; 4 to 19 g of water a night and window, to be wiped. Never leave one in place in the sun: the glass gets hot. Not for the garden window, bath or skylight, where the air is dampest.
- **A bedroom blind is still needed for darkness;** the weight list has one.

## The chosen screen

| Part | What | Size |
| --- | --- | --- |
| Fabric | [Soltis Perform 92](https://marketcorner.trivantage.com/itemfiles/pdfs/samples/Serge_Ferrari_Soltis_Perform_92_Sample_Card.pdf), white: 4% open, one can see out; 7% of the sun's heat through it and the reference glass; NFPA 701, ASTM E84 class A (SOURCED) | hole less 40 mm wide |
| Roll | 38 mm aluminium tube with a [spring made for shades](https://www.arcat.com/datasheets/rollease/srg_easy-spring-air_us-_1_.pdf) | 53 to 62 mm rolled up, 63 free |
| Side rails | flat channel that holds a zip on the fabric's edge | about 8 x 26 mm |
| Cords | two, from the ends of the bottom bar over pulleys, through one sleeve in the sash, wound together on a [winder that clamps](https://www.hornbach.at/p/schnurwickler-inkl-rollladenschnur-5-m-weiss/6761656/) in the room, on the side of the sash; it folds flat | 2 mm each; winder 24 x 166 x 130 |
| Holding magnets, contact | hold the bar up on the road; the departure check reads the contact and blocks when a screen is down (SAF-05) | two and one each |
| Front strip | aluminium, hides and shields the roll | 1 mm |

| Window | Hole, mm | Screen, kg | Fixed to |
| --- | --- | --- | --- |
| Garden | 1,850 x 1,500 | 5.4 | frame |
| Bath, way out | 660 x 1,160 | 2.8 | sash |
| Bed, sun side, way out | 950 x 800 | 2.9 | sash |
| Bed, door side, way out | 950 x 800 | 2.9 | sash |
| Kitchen | 586 x 860 | 2.4 | sash, or frame if it stays shut |
| Rear, way out | 1,150 x 1,030 | 3.5 | sash |
| Skylight | 1,870 x 1,070 | 4.8 | curb; cords led to the wall in a tube |
| Hinges that reach round the roll, deeper skylight surround, cord tube | | 3.4 | |

Full parts list with prices and links: `sim/covers/parts.csv`. Rough sum $3,500, of it $985 for fabric (SOURCED price) and most of the rest ASSUMED; $2,000 to 6,500 by judgement.

- **Without 1 m² of glass** in kitchen and at the table, about 3 to 4 kg of screen go too, not the 5 kg of shutter and shade in the list. If the whole kitchen window goes, 2.4 kg.
- **Ways out.** The sash must open **outwards and at the side**, with its hinge line at the outer edge of the wall. Hinged at the top, a bed window with glass and screen alone would need up to 88 N of the 89 allowed. The open window stands 137 mm into the way out. **With a plain straight frame the sash jams after about a degree,** because its far inner edge swings outwards first: the frame's far side needs a taper of at least 12 mm. No cord may cross from sash to frame. Which way the windows open is not decided anywhere.
- **What the escape windows need**, for layout and shell; the clear sizes are CALCULATED for a window open at 90°:

| Way out | Clear way, mm | Far edge of the frame must give way by |
| --- | --- | --- |
| Bath | 493 x 1,100 | 11 mm |
| Bed windows | 783 x 740 | 8 mm |
| Rear | 983 x 970, less what the dosing machine's wall covers | 6 mm |

- **Children and cords.** US rules for stock indoor shades allow [no more than 8 inches](https://www.cpsc.gov/business--manufacturing/business-education/business-guidance/window-coverings-15j) of free cord. Our aim is the same, less than 200 mm outside the winder. While someone pulls, there is a loop.
- **Skylight.** Lying flat, the spring pulls the bar home and the cord pulls it out. Up in snow. It adds about 70 mm to the curb's height; the roof is about 3.4 m above the road and the limit is 4.11.
- **Daylight.** Closed or open, no glass is covered by the roll. The deeper frame and the front strip shade the top of the garden window by about 190 mm more at a July noon in Denver, 12% of its height, and by 40 mm, 3%, in December (CALCULATED, sun at 73° and 27°). The garden's light has not been run again.

## Wind: the open point M-44

Today's rule pulls the screens in above 10 m/s, so a hot windy day leaves the glass bare. With held edges they could stay down longer:

- **By hand sum at 22 m/s,** when people leave the house: garden and skylight pull with 2.7 kN per metre at each rail. The fabric is 15 times stronger, screws every 250 mm 1.7 times. Bulge of 3% of the width ASSUMED; a flatter fabric pulls harder. The weld of the zip, the lips of the rail and prying on the screws are not checked. Gusts also press the fabric onto the glass: it can move 56 mm and hangs about 30 mm away.
- **At 45 m/s the screws fail.** Screens go up before a forecast of 22 m/s or more. **Empty house: leave them down only if the forecast stays under the limit the whole time; otherwise up, and the house gets hot.** A thunderstorm nobody forecast stays an open gap.
- **Makers differ.** Renson had 35 m/s in the wind tunnel, [Draper](https://blog.draperinc.com/2018/09/zip-wind-tunnel-test/) names 45 (100 mph), Roma allows only 17 m/s with a slim rail like ours.
- **Proposal to climate and controls: 17 m/s (38 mph) as the design aim, and 10 m/s stays the rule until a sample has been tested.** Then the gap shrinks to days that are hot and very windy.

## Checks

- **Hand sums:** 8.75 m² x (0.9 - 1/(1.11 + 0.60)) = 2.8 W/K, as the script. x 33 K x 14 h = 1.3 kWh. Fabric 8.75 x 1.15 x 0.434 = 4.4 kg.
- **Against the climate study:** it lets 0.15 of the sun through closed screens; ours come to 0.14, so its runs hold for these screens. They were not run again.
- **Tests:** `tests/test_covers.py`.
- **Review:** a separate reviewer found 12 faults, all acted on: a sash that jammed as drawn, a top hinge that left no force to spare, cords that could not run, no lock or sensor for the road, parts left out of the weight (24 became 28 kg), an empty-house rule that contradicted itself. They confirmed the heat, glass temperature, wind and roll sums. The corrections were tested, not reviewed again.

## Not covered

- **The rail.** No maker found who sells one this flat on its own.
- **The garden roll fits with 1 mm to spare.** How much the welded zip edge adds is a guess: 1.2 mm a turn. Above that the garden needs two half screens, one from the top and one from the bottom, 2.9 kg more. At 1.8 mm bath and skylight do not fit either.
- Spring and winder outdoors, in dust, salt and frost; whether the spring overcomes the friction of rails, pulleys and cords, above all in the skylight.
- Hinges, seals, ice and real opening force of the escape windows with everything on them; road shake; hail; noise in wind.
- Who closes the screens when nobody is home: nobody. See the wind rule above.

## Next

1. **Shell:** window frame flush inside, heat run at that place, screws in 2 mm glass fibre.
2. **Layout:** escape windows hinged at the side and opening outwards, tapered frame, place of the winders, skylight cords.
3. **Weight:** take out 32 kg of shutters and 36 kg of screens, put in 28 (23 to 37), 3.4 of them hinges and skylight surround.
4. **Climate and controls:** wind limit, M-44. **Owner guides:** no night shutters; screens may go down on dry nights.
5. **With the owner's yes:** one bed-window sample, about $400 (ASSUMED), closed and opened 1,000 times and tried in wind, before the other six. Also: the thickness of the roll, pull-out of the zip, contact with the glass, and the escape.
