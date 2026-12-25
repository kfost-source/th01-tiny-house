# Sun screens and night shutters

**Question:** what covers the glass against the sun by day and the cold at night, for how much weight? (brief 4.13; SAF-21, SAF-40, SYS-005, SYS-016)

**Answer, provisional: one light screen per window, outside the glass, for both jobs. About 35 kg (27 to 45) in place of the 68 kg in the weight list** (CALCULATED, more than half of it from ASSUMED parts). The first version said 28; push bars, latches and gas springs for the four ways out and a real side rail add the rest. No motor, no power: a flat crank in the room brings the screen down, a spring lifts it. The screens sit in the depth of the wall, on the window's moving part, so that an escape window opens with its screen on it.

**Escape windows: worked out on paper, not proven.** One push frees the window and a gas spring swings it open, in calm air and in gusts of up to about 10 m/s on that side, with the screen up, down or stuck half way. By hand it starts to open up to 15 to 20 m/s. **A thick ice crust is not shown to break,** and nothing has been built or tried.

**No separate night shutters.** Inside ones make the glass behind them wet, outside foam ones weigh 35 kg, and 32 kg of shutters would keep in only about 1.3 kWh of heat in an average January night in Minneapolis.

**Not proven:** nothing is built or tested. How thick the fabric's edge rolls up is a guess, the spring is made for indoors, and the shell must move the window frames 37 mm inwards.

![Drawing of the screen](../../sim/covers/screen.svg)

![Drawing of the way out and the rail](../../sim/covers/escape.svg)

Numbers: `sim/covers/results.md` and `escape.md`, CALCULATED by `covers.py` and `escape.py` from `covers.yaml`, where every input has its label. For the shorter gooseneck, 8.75 m² of glass in seven holes.

## The house sets three limits

1. **Nothing may stick out.** The body is 2,420 mm wide and `th01.yaml` allows 2,438 on the road, so 9 mm a side. Boxes of finished screens are 85 to 150 mm deep. So the screen goes into the wall: with the frame flush inside, 67 mm are free in front of it. Run with the shell study's own program at -10 °C outside, against a dew point of 11.6 °C: the frame of a fixed window has 15.5 °C at its coldest spot inside, **that of a window that opens 13.4 with three hollow seals, but 8.0 and wet with one** (SIMULATED, `sim/covers/frame_notch.csv`; corners and hinges not run).
2. **Anything inside the glass makes it colder.** At -10 °C, 21 °C and 55% in the room the bare window edge has 15.2 °C. Behind a foam panel it has about 4, behind a cellular blind about 7: wet, which SYS-005 forbids. The US lab PNNL [saw the same](https://pnnldoc.pnnl.gov/main/publications/external/technical_reports/PNNL-33380.pdf): with a closed cellular shade and only 25% humidity, water appeared from -4 °C (25 °F) down, and later ice (as read by a page reader).
3. **Four of the seven windows are ways out.** What covers them must move with them, without a second action.

## Screens against the sun

| | Chosen: roller screen in the wall, by crank | Finished zip screen, bought | Loose fabric on rods, clipped on | Fixed louvre |
| --- | --- | --- | --- | --- |
| Weight | **35 kg** (27 to 45) | about 50 | about 12 | about 52 |
| Sun let in, of what bare glass lets in | about 0.14 | the same | 0.15 to 0.25, ASSUMED | 0.2 to 0.5, by sun height, ASSUMED |
| Price, all windows | about $3,500, rough | $7,000 to 14,000, ASSUMED | about $1,200, ASSUMED | $5,000 or more, ASSUMED |
| Power, who closes it | none; one person from the room, about 4 minutes (times ASSUMED) | motor or crank | none; from outside, on a ladder, roof too | none, always closed |
| Wind | edges held; see below | tested, [35 m/s at 3 x 3 m](https://architectureanddesign.com.au/getattachment/9bb7f9c8-7d3e-4d94-88d5-4dda746a2ac1/attachment.aspx) | off above about 10 m/s, ASSUMED | stays |
| Rain, ice | open weave dries; may freeze in its rails | the same | taken off | snow and leaves lie on the roof one |
| On the road | rolled up inside the wall line | sticks out 85 mm or more | in a bag | sticks out |
| Escape | opens with the window | on the wall: blocks the window | must be knocked off | blocks the window |
| When it fails | both tapes break: it goes up. One breaks: the bar may stick aslant; the window still opens | dead motor: crank, if fitted | lost in wind | nothing to fail |
| Main reason against | parts must be proven together | weight and width | misses SAF-21: roof, ladder, 5 minutes | halves the free winter sun, 5 to 13 kWh a day |

## Covers against the cold

| | The same screen, down at night | Inside foam panels, 25 mm | Inside cellular blinds | Outside folding foam panels, one part for sun and cold | Outside roller shutters, one part for both |
| --- | --- | --- | --- | --- | --- |
| Weight, all glass | **0 more** | 5 kg; four windows 2 | about 14 | about 35 | about 58 |
| Heat loss saved, of 7.9 W/K | 0.6 (0.3 to 0.9) | 2.8 (2.1 to 3.5); four windows 1.0 | 1.9 | 2.4 | 1.2 |
| Average January night, Minneapolis | 0.3 kWh | 1.3; four windows 0.5 | 0.9 | 1.1 | 0.6 |
| Glass at -10 °C | dry, 0.6 to 1.4 °C warmer | **wet** | **wet** | dry, 2 to 4 °C warmer | dry |
| Price | none | about $400 for four, rough | from [$53 a window](https://www.homedepot.com/p/Perfect-Lift-Window-Treatment-Latte-Cordless-Light-Filtering-Eco-Polyester-Cellular-Shades-36-in-W-x-60-in-L-QNLT360600/331437404) without side tracks | about $3,000, ASSUMED | $4,000 or more, ASSUMED |
| Closed by | crank | hand, stored by day | hand | from outside; the roof one hardly at all | strap or motor |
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
| Fabric | [Soltis Perform 92](https://marketcorner.trivantage.com/itemfiles/pdfs/samples/Serge_Ferrari_Soltis_Perform_92_Sample_Card.pdf), white: 4% open, one can see out; 7% of the sun's heat through it and the reference glass; NFPA 701, ASTM E84 class A (SOURCED) | hole less about 120 mm wide |
| Roll | 38 mm aluminium tube with a [spring made for shades](https://www.arcat.com/datasheets/rollease/srg_easy-spring-air_us-_1_.pdf) | 60 to 74 mm rolled up, 79 free |
| Side rails | our own, see below | 30 mm wide, 6 high |
| Reel and crank | flat reel in the recess outside, turned through the sash by a crank that folds flat on the room side and locks there; two flat tapes, 6 mm wide, run to it from the bottom bar. Shaft of glass fibre, against cold | reel 25 to 29 mm when full; 10 to 18 turns with about 13 N |
| Holding magnets, contact | hold the bar up on the road; the departure check reads the contact and blocks when a screen is down (SAF-05) | two and one each |
| Front strip | aluminium, hides and shields the roll | 1 mm |

| Window | Hole, mm | Screen, kg | Fixed to |
| --- | --- | --- | --- |
| Garden | 1,850 x 1,500 | 5.6 | frame |
| Bath, way out | 660 x 1,160 | 3.0 | sash |
| Bed, sun side, way out | 950 x 800 | 3.0 | sash |
| Bed, door side, way out | 950 x 800 | 3.0 | sash |
| Kitchen | 586 x 860 | 2.5 | sash, or frame if it stays shut |
| Rear, way out | 1,150 x 1,030 | 3.6 | sash |
| Skylight | 1,870 x 1,070 | 4.9 | curb; crank eye turned with a pole |
| For four ways out: hinges 1.6, push bars and latches 2.8, gas springs 1.8; skylight surround and pole 1.9; reserve | | 8.9 | |

Full parts list with prices and links: `sim/covers/parts.csv`. Rough sum $3,500, of it $985 for fabric (SOURCED price) and most of the rest ASSUMED; $2,000 to 6,500 by judgement.

- **Without 1 m² of glass** in kitchen and at the table, about 3 to 4 kg of screen go too, not the 5 kg of shutter and shade in the list. If the whole kitchen window goes, 2.5 kg.
- **Skylight.** Lying flat, the spring pulls the bar home and the tape pulls it out. Up in snow. It adds about 70 mm to the curb's height; the roof is about 3.4 m above the road and the limit is 4.11.
- **Daylight.** Closed or open, no glass is covered by the roll. The deeper frame and the front strip shade the top of the garden window by about 190 mm more at a July noon in Denver, 12% of its height, and by 40 mm, 3%, in December (CALCULATED, sun at 73° and 27°). The garden's light has not been run again.

## The ways out: one push, screen and all

SYS-011 asks for 10 seconds, 89 N, no key; SAF-40 for a screen that opens with the window, also in frost. The bed fire study asks for one push and a ladder on hooks.

**How it opens.** Hinges at the side, near the outer face of the wall; the window swings outwards. A bar on the far half of the room side frees both latches and lifts the far edge by 2 mm. A gas spring at the head then swings the window to 100° and holds it there. Roll, rails, tapes and reel all ride on the window; nothing of the screen touches the fixed frame.

| Way out | Room at the far edge while it turns, after 3 mm of sag | Way out at 100° | Wide enough from | Spring opens it fully in gusts up to | Hand starts it, 89 N at the middle, up to | Spring dead: push in calm air |
| --- | --- | --- | --- | --- | --- | --- |
| Bath | 2.8 mm | 480 x 1,072 mm | 91° | 13 m/s | 20 m/s | 45 N |
| Bed windows | 2.9 mm | 770 x 712 | 70° | 11 | 18 | 32 N |
| Rear | 2.9 mm | 786 x 942, beside the dosing machine's wall | 61° | 10 | 15 | 29 N |

Needed is an oval of 432 x 610 mm. Wind is counted square on the window, with suction in the room, spring at -20 °C.

| What goes wrong | What happens | How far shown |
| --- | --- | --- |
| Screen down, or stuck half way | opens the same: the sum counts the screen as a solid block | geometry of a simplified outline; latch bolts, soft seals and handles are not in it |
| Tape or lifting spring broken | opens the same; the loose tape hangs outside, on the window's far side | drawing |
| Power cut | nothing uses power | drawing |
| Someone caught in a cord | no cord in the room, none in the way out. The old cord winder is gone | drawing |
| Gas spring dead | opens by hand, but the person must push the window all the way, at the beds over a 2.3 m drop | weak: test it |
| Frozen seam | the bar presses with about 930 N at the edge: breaks a seam of ice about 0.9 mm wide on bare aluminium ([487 kPa](https://www.nature.com/articles/srep42181), SOURCED), 4.6 mm on a face that sheds ice at 100 kPa (ASSUMED) | **only this far.** A glazed crust over the window is not shown |
| Snow on the sill | 27 mm free below the reel; more must be pushed off | not shown |
| Strong gusts on that side | above 15 to 20 m/s more than 89 N. The other bed window lies in the lee. People leave before 22 m/s (SAF-17), so a gap remains | sum |

- **Without a taper it jams:** the far side of frame and window must open outwards by 14 mm.
- **Against ice:** a soft silicone lip covers the seam from outside, the seals sit behind it, the sill slopes.
- **A ladder can block the window.** The reel passes 27 mm above the sill, less when the hinges sag. **Hooks, ladder and anything else outside must end at the sill or below,** at beds, bath and rear. The 8 ft ladder proposed in `reports/gate-4/escape-ladders.md` (branch `gate4/handbook-gooseneck`) ends about 70 mm above it and would stop the window. Then there is nothing to hold on to above the sill: grab handles must stand clear of the swing.
- **Falling out.** A bar beside a bed, 2.3 m above the road, can be pushed in sleep or by a child. So it lies between two ribs as deep as the bar, at mid height of the window, and needs about 50 N (ASSUMED): a hand reaches it, a flat back does not. No child alone in that bed. This is a proposal; **safety must decide it before the window counts as an escape.**
- **On the road** the same two latches hold the window, each strong enough alone. No separate travel lock: one that is forgotten would lock people in. A contact in the frame reads a magnet on the raised bottom bar and so reports both, window shut and screen up, to the departure check (SAF-05).
- **If the freezer trial fails:** bath, bed and rear windows get no roller. A light frame with the same fabric, screwed to the window from outside, 1 to 2 kg each (ASSUMED), stays on in the hot season and off in winter. No moving part. The price: view and daylight in summer, and work from a ladder twice a year. Motor or shutter designs do not help: they add parts that jam.

## Our own side rail

No maker found sells one this flat on its own, so it is built from standard bar: an aluminium angle 30 x 15 x 2 with its short leg cut down to a 2.3 mm lip, on a flat bar 10 x 4, slippery tape in the groove, M4 screws every 150 mm into inserts. **0.33 kg per metre** (CALCULATED), 5 kg on all windows. The groove is 3 mm and takes a zip on the fabric's edge of 2.0 mm; the fabric leaves through a slit of 1.2 mm, which the zip cannot pass. The rail sits wholly on the window, 36 mm from the edge of the hole.

- At 22 m/s the garden's rail is pulled with 1.3 kN per metre (1.1 to 1.6). The screws hold at least 2.4 times that, if an insert in the 3 mm frame carries 1,200 N (ASSUMED); the aluminium 8 times.
- Not known: the weld between zip and fabric, wear of the tape, ice and grit in the slit.

## More room for the garden screen

The first version guessed 1.2 mm a turn for the fabric's edge, but a rail needs a zip of about 2 mm to hold on to, and zips may stack on the roll. At 2.0 mm the garden's roll is 74 mm thick. So the head of each window gets a 16 mm notch outside, where the roll sits: **room 79 mm instead of 63, 5 mm to spare.** It just fits at 2.4 mm a turn; all others up to 3.1 or more. The notch costs 0.2 °C in a fixed window and 0.5 in one that opens (SIMULATED). No maker's figure for the edge was found; if it is thicker than 2.4 mm, the garden gets two half screens, 3.0 kg more.

## Stones on the road

**No window faces forward,** so a cover for the front windows alone has nothing to cover. Side windows, rear window and skylight meet stones thrown by other cars.

| Way | Weight over the list | What it does |
| --- | --- | --- |
| None: vacuum pane outside, laminated pane inside | 0 | a stone of about 21 mm may crack the outer pane. The inner one keeps the room shut |
| **Tempered vacuum pane outside, laminated inside. Recommended** | **0** (same thickness ASSUMED) | holds up to about 29 mm. Then the outer pane falls to crumbs and its insulation is lost |
| Laminated glass turned outside | 0, not on the roof | cracks as easily, but holds together. Glass edge in the room 0.4 to 0.7 °C colder |
| Clear film outside | about 3 kg | against scratches and small chips; about 5 years outdoors (ASSUMED) |
| Laminated outside and inside | 26 kg | holds together on both sides; cracks as easily |
| Board covers for the road, sides and rear | about 18 kg | protects best; must be fitted by hand and stowed |

The stone sizes are a rough guide, CALCULATED from [steel balls dropped 5 m on panes of 8 mm](https://www.glassonweb.com/article/small-hard-body-impact-annealed-heat-strengthened-and-fully-tempered-laminated-glass) (TU Delft; read by a page reader), at 10 m/s square to the glass. Ours are about 4 mm thick, so they may break earlier. [Tempered vacuum glass is sold](https://www.glassonweb.com/news/performance-characteristics-landvac-tempered-vacuum-insulated-glass); whether in our build-up is not asked. Screens stay up on the road: a fabric 30 mm from the glass is no shield and must not flap. **The brief's wish for protection on the road is met only in part.** What glass the law asks for is not judged here.

## Wind: the open point M-44

| Gust | Pull on the rail, skylight and garden | Weakest screw holds | Rule proposed |
| --- | --- | --- | --- |
| 10 m/s | 0.4 kN/m | 10 times | **today's limit: above it the screens go up.** It stays until a sample has been tested |
| 17 m/s (38 mph) | 0.9 | 3.8 times | the limit once a sample has held twice this pull |
| 22 m/s | 1.4 | 2.4 times | people leave before this (SAF-17), screens up first |
| 26 m/s | 1.7 | 1.8 times | a sudden thunderstorm |
| 36 m/s | 2.8 | 1.0: screws give way | not planned for |

CALCULATED for a fabric that bulges by 6 mm of play and by its stretch, ASSUMED (`sim/covers/results.md`); the screw column takes the stiffest case. In gusts the fabric touches the glass. The first version had screws every 250 mm, left out the lever on them, and gave 1.7 at 22 m/s.

**Screens are moved by hand, by the people in the house. If nobody is home, nobody moves them.** So, before leaving:

1. Forecast gusts under the limit for the whole absence: leave them down. In a hot week that is the right state.
2. Otherwise crank them up. The house then takes the full sun; climate must say whether the cooling holds that for the garden and the batteries.
3. A storm nobody forecast: the screens stay down. Up to about 24 m/s they hold twofold on paper. Beyond about 36 m/s a rail may tear off; fabric and bar stay tied by the tapes and may break the outer pane. Nobody is inside, so this is damage, not danger to people in the house. Loose parts flying off are a danger to others: the sample must show that nothing comes loose.
4. **When cooling is lost and people are home** (SAF-21): below the limit, down. Above it the glass stays bare and the house is left by the existing 30 °C rule.

A motor would close this gap and was not chosen: weight, power and one more thing that can stop. [Renson](https://architectureanddesign.com.au/getattachment/9bb7f9c8-7d3e-4d94-88d5-4dda746a2ac1/attachment.aspx) had 35 m/s in the wind tunnel, [Draper](https://blog.draperinc.com/2018/09/zip-wind-tunnel-test/) names 45, Roma allows 17 with a slim rail like ours.

## Checks

- **Hand sums:** 8.75 m² x (0.9 - 1/(1.11 + 0.60)) = 2.8 W/K, as the script. x 33 K x 14 h = 1.3 kWh. Fabric 8.75 x 1.15 x 0.434 = 4.4 kg.
- **Against the climate study:** it lets 0.15 of the sun through closed screens; ours come to 0.14, so its runs hold for these screens. They were not run again.
- **Tests:** `tests/test_covers.py`.
- **Review:** a separate reviewer first found 12 faults in the screens, then checked those corrections and the new parts. The corrections hold, except that the thickness of the roll was still a loose guess. In the new parts they found 12 more, among them rail screws that would have fixed the window shut, a bar too short for the force it claimed, a window nobody could push fully open, a ladder in its way and a zip counted thin in one sum and thick in another. The design and the sums were changed for all of them. **These last changes, the gas spring and the three seals above all, were tested by our own checks, not reviewed again.** Confirmed: way out, swing, wind formula, stones, weight sum.

## Not covered

- Spring and reel outdoors, in dust, salt and frost; whether the spring overcomes the friction of rails, rollers and tapes, above all in the skylight.
- Whether an open window clears ground panels, anchor straps, truck and diesel box (SAF-40).
- The gas spring: no product chosen, life, fire heat; it needs one that is only 55 mm longer shut than its stroke.
- Real hinges, latches, seals, ice crust and opening force of the escape windows with everything on them; road shake; hail; noise in wind.
- Who closes the screens when nobody is home: nobody. See the wind rule above.

## Next

1. **Shell:** window frame flush inside, 16 mm notch at the head, 14 mm taper, three hollow seals, inserts for M4 screws, a glass-fibre crank shaft between glass and sash edge.
2. **Layout:** escape windows hinged at the side and opening outwards, far side tapered 14 mm, reach of the cranks and of the skylight pole; the hinges of the rear window on the dosing machine's side.
3. **Weight:** take out 32 kg of shutters and 36 kg of screens, put in 35 (27 to 45), 6.8 of them for the escape windows, which the bed fire study counts with 1 kg.
4. **Climate and controls:** wind limit and empty house, M-44. **Owner guides:** no night shutters; screens may go down on dry nights.
5. **With the owner's yes:** one bed-window sample, about $400 (ASSUMED), closed and opened 1,000 times, pulled to twice the wind load, then frozen under a sprayed crust and opened with 89 N in the dark. Before the other six.
6. **Handbook:** nothing outside above the sill: the ladder must be shorter or lean flatter. **Safety:** decide on the one-push bar beside a bed.
