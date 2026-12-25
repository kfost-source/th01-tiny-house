# Sun screens and night shutters

**Question:** what covers the glass against the sun by day and the cold at night, for how much weight? (brief 4.13; SAF-21, SAF-40, SYS-005, SYS-011, SYS-016)

**Floor plan 5 (2026-12-25):** garden window 1,435 x 1,500 mm; skylight 1,824 x 906 (plan c9a4e168). The sums below follow these sizes unless a line says otherwise.

**Answer, provisional: about 18 kg (16 to 22) in place of the 68 kg in the weight list** (CALCULATED from partly ASSUMED parts), in two kinds:

- **Beds, bath, kitchen and the new rear glass door: framed sun screens, bought to size.** They are screwed to the opening leaf for the hot season and open with it. No cord, no crank, nothing extra to do. 7 kg for five.
- **Garden window and skylight: our own hand-cranked roller,** because plants and people need the light on dull days. These two do not open, so nothing here can block a way out. 11 kg with the skylight's surround.

**Real products exist.** [Metro Screenworks](https://www.metroscreenworks.com/solar-screens-for-windows/) makes framed screens up to 72 x 96 in from $49 ($39 on sale), [Quality Window Screen](https://www.qualitywindowscreen.com/store/custom-90-solar-screens-p-304.html) for $73, less for several, and names 3.0 lb (1.4 kg) without saying for which size. Our sums give 1.0 to 2.2 kg. No maker gives the weight of our sizes. For the rollers no product fits inside the wall; they are self-built from bought parts.

**If the rollers fail, all seven can be framed screens: about 12 kg.** The price is a garden window and skylight that stay dark all summer.

**No night shutters.** Inside ones make the glass behind them wet, outside foam ones weigh 34 kg, and shutters on all glass would keep in only about 1.2 kWh of heat in an average January night in Minneapolis.

**Escape windows: worked out on paper, still to be proven.** One push frees the window and a gas spring swings it open in gusts of up to about 11 m/s on that side. A thick ice crust is still to be shown to break. Everything is still to be built and tried.

![Drawing of the screens](../../sim/covers/screen.svg)

![Drawing of the way out and the rail](../../sim/covers/escape.svg)

Numbers: `sim/covers/results.md` and `escape.md`, CALCULATED by `covers.py` and `escape.py` from `covers.yaml`, where every input has its label. For the shorter gooseneck, 8.1 m² of holes, seven of them. The rear door's size, 760 x 1,930 mm, is new and not drawn yet.

Parts list with prices and links: `sim/covers/parts.csv`.

## What set the choice

1. **Nothing may stick out.** The body is 2,420 mm wide and 2,438 is allowed on the road, so 9 mm a side. Boxes of finished roller screens are 85 to 150 mm deep. A framed screen is 11 mm thick and lies inside the wall's depth.
2. **Anything inside the glass makes it colder.** At -10 °C, 21 °C and 55% in the room the bare window edge has 15.2 °C; behind a foam panel about 4, behind a cellular blind about 7: wet, which SYS-005 forbids. The US lab PNNL [saw the same](https://pnnldoc.pnnl.gov/main/publications/external/technical_reports/PNNL-33380.pdf) (as read by a page reader).
3. **What covers a way out must open with it, without a second action.** An earlier version put rollers on the escape windows too. Two rounds of review found parts that would have caught in the frame. A screen without moving parts cannot do that.

## Compared: against the sun

| | **Chosen: framed on what opens, roller on what does not** | Framed screens everywhere | Finished zip screens | Loose fabric with snaps | Fixed louvre |
| --- | --- | --- | --- | --- | --- |
| Weight | **18 kg** (16 to 22) | 12 | about 47 | about 12 | about 48 |
| Sun let in, of what bare glass lets in | rollers 0.14, framed at most 0.22 | at most 0.22 | about 0.14 | 0.15 to 0.25, ASSUMED | 0.2 to 0.5, ASSUMED |
| Price | about $1,800, rough | about $600 | $7,000 to 14,000, ASSUMED | from [$25 a window](https://ezsnapdirect.com/pages/lp-rv-window-shades) | $5,000 or more, ASSUMED |
| Can be ordered | framed yes, rollers in parts | yes | yes | yes, made for RVs | made to order |
| Closed in 5 minutes by one person (SAF-21) | yes, two cranks; the rest is up all summer | always closed | yes | no: from outside, roof too | always closed |
| Escape | opens with window or door | the same | on the wall: blocks it | the same, if fixed to the leaf | blocks it |
| Main reason against | rollers must be proven | garden dark all summer | weight, width | wind and roof work | halves the free winter sun |

## Compared: against the cold

| | Chosen screens | Inside foam panels, 25 mm | Inside cellular blinds | Outside folding foam panels | Outside roller shutters |
| --- | --- | --- | --- | --- | --- |
| Weight, all glass | **0 more** | 5 kg | about 13 | about 34 | about 54 |
| Heat loss saved, of 7.3 W/K | 0.3, two rollers down | 2.5 | 1.7 | 2.3 | 1.1 |
| Glass at -10 °C | dry | **wet** | **wet** | dry | dry |
| Escape | opens with it | opens with it | raise it first | in the way | **may stick shut** |

- **Lost by this choice:** about 1.2 kWh of heat in an average January night in Minneapolis against foam panels on all glass, about 0.5 kWh of electricity at a heat pump's factor of 2.5 (ASSUMED). The brief's insulated shutters are unmet.
- **Do not count the night saving** when sizing heat. In frost with rain, snow or fog the rollers stay up.
- **A bedroom blind is still needed for darkness;** the weight list has one.

## The framed screens

[SunTex 90](https://www.Trivantage.com/itemfiles/pdfs/samples/SunTex_80_90_Sample_Card.pdf) (SOURCED): 17.2 oz/yd², 10% open, one can see out; 12% of the sun goes straight through; with one clear pane behind it 0.19 of the heat gets in. Class A by NFPA 101. Frame 7/16 x 1 in aluminium.

| Where | Hole, mm | Order size, mm | kg | Also |
| --- | --- | --- | --- | --- |
| Bath | 660 x 1,160 | 588 x 1,088 | 1.3 | |
| Bed windows, two | 950 x 800 | 878 x 728 | 1.3 each | |
| Kitchen | 586 x 860 | 514 x 788 | 1.0 | |
| Rear glass door | 760 x 1,930 | 688 x 1,858 | 2.2 | cross bar at hand height |

- **Up in spring, down in autumn,** eight screws each, from outside. For the beds that means a ladder, twice a year. Up before the first forecast of 25 °C (ASSUMED). A warm day in winter finds them stored. They are thin and flat, and weigh less than 8 kg together.
- **The rear door:** the screen is part of the door leaf. Whoever opens the door opens the screen: no extra second, no power, no light needed. Whether the door itself opens in 3 seconds is the door's own proof. The screen adds 2.2 kg to the leaf and must not cover handle or lock.
- **If that door had no screen:** in July 1.5 to 2.0 kWh more sun a day would come in, up to 0.5 kW in the morning, with the rear facing east. So it gets one.
- **On the road:** meant to stay on. The fabric is open to air on both sides, so the net wind load should be small (ASSUMED). House screens are not made for 55 mph: **the sample must show that fabric stays in its groove.** Otherwise they come off for the drive.

## The two rollers

White fabric on a 38 mm tube with a spring, zip edges held in side rails, two flat tapes to a reel outside, a flat crank in the room. It needs no power. [Soltis Perform 92](https://marketcorner.trivantage.com/itemfiles/pdfs/samples/Serge_Ferrari_Soltis_Perform_92_Sample_Card.pdf): 7% of the sun's heat through it and the reference glass, NFPA 701 (SOURCED).

| | Garden | Skylight |
| --- | --- | --- |
| Hole, mm | 1,435 x 1,500 | 1,824 x 906 |
| Weight | 4.8 kg | 4.5, and 2.1 for deeper surround, rod and pole |
| Roll at 2.0 mm a turn | 74 mm, 79 free | 63 mm |
| Crank | 18 turns, 13 N | 13 turns, 12 N, by pole |

- **Garden roll: 5 mm to spare instead of 1.** The head of the window frame gets a 16 mm notch outside, which costs 0.2 °C: 15.5 °C at the coldest spot inside, dew point 11.6 (SIMULATED, `frame_notch.csv`). It just fits at 2.4 mm a turn. No maker's figure for the zip's thickness was found; if thicker, two half screens, 2.5 kg more.
- **Side rail, our own:** aluminium angle 30 x 15 x 2 with its short leg cut to a 2.3 mm lip, on a flat bar 10 x 4, slippery tape, M4 screws every 150 mm. **0.33 kg per metre.** The zip, 2.0 mm, cannot pass the 1.2 mm slit. At 22 m/s the rail is pulled with 1.4 kN per metre; screws hold at least 2.4 times that if an insert carries 1,200 N (ASSUMED), the aluminium 8 times. The screws must sit 20 mm or more from the edge of the frame. **What they go into is still to be designed:** the 1,200 N are for a threaded insert glued into the wall's outer skin, and nobody has a value for that skin. Until shell has one, the rails want a solid glass-fibre strip in the hole's side edges, as at the ladders, or screws into the window's frame. The limit of 10 m/s (about 60 N a screw) stays.
- **Cords and children:** no cord in the room.
- **Skylight:** the surround grows by about 70 mm; the roof is about 3.4 m above the road, the limit 4.11.
- **On the road** both are up, held by magnets; a contact each tells the departure check (SAF-05).

## The escape windows

SYS-011 asks for 10 seconds, 89 N, no key; the bed fire study for one push and a ladder on hooks. **Hinges at the side near the wall's outer face, window opens outwards.** A bar on the far half frees the latches, then lifts the far edge by 2 mm. A gas spring at the head swings the window to 100° and holds it.

| | Bath | Bed windows |
| --- | --- | --- |
| Way out at 100°; an oval of 432 x 610 is needed | 516 x 1,072 mm | 806 x 712 |
| Room at the far edge while it turns, after 3 mm of sag | 2.9 mm | 2.9 |
| Spring opens it fully in gusts up to | 13 m/s | 11 |
| By hand, 89 N at the middle, it starts up to | 19 m/s | 18 |
| Spring dead: push in calm air | 45 N | 31 |

| What goes wrong | What happens | How far shown |
| --- | --- | --- |
| Screen torn or bent | opens the same; it has no moving part | geometry of a simplified outline, without latch bolts and soft seals |
| Power cut, dark | nothing uses power | drawing |
| Frozen seam | the bar lifts with up to 620 N: breaks a seam of ice about 0.8 mm wide on bare aluminium ([487 kPa](https://www.nature.com/articles/srep42181), SOURCED), 3.7 on a face that sheds ice (100 kPa, ASSUMED) | **only this far.** A crust over the window is still to be shown |
| Seals drag more than 7 N per metre (beds) or 10 (bath) | the spring alone no longer opens it; push by hand | sum; seals still to be chosen |
| Gas spring dead | the person must push the window all the way, at the beds over a 2.3 m drop | weak: test it |
| Gust above 18 m/s on that side | too hard. The other bed window lies in the lee. People are out before 15 (provisional), so the gap is closed on paper | sum |

- **Three hollow seals, not one:** at -10 °C the frame then has 14.3 °C at its coldest spot inside; with one 8.7, wet (SIMULATED; corners still to be run). Dry frame and easy opening pull against each other.
- **The far side opens outwards by 10 mm,** or the bath window jams.
- **Nothing outside above the sill,** at beds and bath. The ladder now proposed (`reports/gate-4/escape-ladders.md`, branch `gate4/handbook-gooseneck`) ends about 70 mm above it and would stop the window. Grab handles must stand clear of the swing.
- **Falling out:** the bar lies between two ribs as deep as itself and mostly inside the wall's depth, and needs about 50 N (ASSUMED). No child alone in that bed. **Safety must decide this before the window counts as a way out.**
- **On the road** the same two latches hold the window, each strong enough alone, with a contact for the departure check. No separate travel lock: a forgotten one would lock people in.
- The spring takes a band of about 40 mm at the head and pulls the leaf off its hinges with 320 N at all times: the hinges must carry it. Hinges, bars and springs weigh about 5 kg (3 to 8) for three windows. They belong to the windows, cost about $700 (ASSUMED) and are **not** in the 18 kg.

## Stones on the road

**No window faces forward,** so a cover for the front windows alone has nothing to cover.

| Way | Weight over the list | What it does |
| --- | --- | --- |
| None: vacuum pane outside, laminated pane inside | 0 | a stone of about 21 mm may crack the outer pane. The inner one keeps the room shut |
| **Tempered vacuum pane outside, laminated inside. Recommended** | **0** (same thickness ASSUMED) | holds up to about 29 mm. Then the outer pane falls to crumbs and its insulation is lost |
| Laminated glass turned outside | 0, not on the roof | cracks as easily, but holds together. Frame 0.4 to 0.7 °C colder |
| Clear film outside | about 2.4 kg | against scratches and small chips; about 5 years (ASSUMED) |
| Laminated outside and inside | 24 kg | holds together on both sides; cracks as easily |
| Board covers for the road, all but the roof | about 17 kg | protects best; must be fitted by hand and stowed |

A rough guide, CALCULATED from [steel balls dropped 5 m on panes of 8 mm](https://www.glassonweb.com/article/small-hard-body-impact-annealed-heat-strengthened-and-fully-tempered-laminated-glass) (TU Delft; read by a page reader), at 10 m/s square to the glass. Ours are about 4 mm thick and may break earlier. [Tempered vacuum glass is sold](https://www.glassonweb.com/news/performance-characteristics-landvac-tempered-vacuum-insulated-glass); whether in our build-up is still unknown. The framed screens may stop small stones in summer; nothing is counted for it. **The brief's wish for protection on the road is met only in part.** What glass the law asks for is not judged here.

## Wind: the open point M-44

Only the two rollers move. The framed screens stay on; what gust they stand is still unknown.

| Gust | Pull on the rail | Weakest screw holds | Rule proposed |
| --- | --- | --- | --- |
| 10 m/s | 0.4 kN/m | 10 times | **today's limit: above it the rollers go up.** It stays until a sample has been tested |
| 17 m/s (38 mph) | 0.9 | 3.8 times | the limit once a sample has held twice this pull |
| 22 m/s | 1.4 | 2.4 times | careful side: sleepers are out before a real gust of 15 m/s (provisional, 2026-12-25), rollers up first |
| 26 m/s | 1.7 | 1.8 times | a sudden thunderstorm |
| 36 m/s | 2.8 | 1.0: screws give way | not planned for |

CALCULATED for a fabric that bulges by 6 mm of play and by its stretch, ASSUMED. **If nobody is home, nobody moves them.** Before leaving:

1. Forecast gusts under the limit for the whole absence: leave them down.
2. Otherwise crank them up. Garden window and skylight then take the full sun; the other five stay shaded. Climate must say whether the cooling holds that.
3. A storm nobody forecast: they stay down. Up to about 24 m/s they hold twofold on paper; beyond about 36 a rail may tear off and break the outer pane. Parts that fly off are a danger to others: the sample must show that nothing comes loose.
4. **When cooling is lost and people are home** (SAF-21): below the limit, down. Above it these two stay bare and the house is left by the existing 30 °C rule.

## Checks

- **Hand sums:** bed screen 0.878 x 0.728 x 0.583 = 0.37 kg of fabric, 3.2 m of frame at 0.18 = 0.58, corners and screws 0.20, a tenth more: 1.3 kg. 8.06 m² x (0.9 - 1/(1.11 + 0.60)) = 2.5 W/K, as the script.
- **Against the climate study:** it lets 0.15 of the sun through closed screens. Ours let in 2.0 to 2.5 kWh on a July day instead of 1.8 to 2.2, by the framed screens' worst case. Its runs were not repeated.
- **Tests:** `tests/test_covers.py`.
- **Review:** a separate reviewer checked three times: 12 faults, 12 more, then 8, the last ones a crank and a spring that would have caught in an escape window. That led to the framed screens. **This last version was checked by our own sums and tests, second review still due.** Confirmed on the way: wind formula, swing sums, push, reel, rail, stones, heat runs.

## Not covered

- Real weights of the framed screens; their fabric at 55 mph and in storms; screws in the leaf of a glass-fibre window.
- Rollers: spring outdoors, thickness and weld of the zip, dust, ice, whether the spring overcomes friction, above all in the skylight.
- Escape windows: hinges, latches, seals, ice crust, real force; a gas spring from a catalogue (293 mm stroke, 415 mm shut); whether an open window clears ground panels, straps, truck and diesel box (SAF-40).
- The rear door itself: frame, lock, seals, steps, its own opening time.
- The garden's light under a deeper frame: about 12% of the glass's height shaded at a July noon in Denver, 3% in December (CALCULATED).

## Next

1. **Weight:** take out 32 kg of shutters and 36 of screens, put in 18 (16 to 22). Add 5 (3 to 8) to the windows for hinges, bars and springs.
2. **Shell:** garden window flush inside with a 16 mm notch; opening windows stay 30 mm behind the wall's face, with three hollow seals and a 10 mm taper.
3. **Layout:** beds and bath hinged at the side, opening outwards; screws for a screen on the rear door's leaf.
4. **Climate and controls:** 0.22 for the five framed screens, 0.14 for the two rollers; empty house in wind. **Owner guides:** screens up in spring, down in autumn; no night shutters.
5. **Handbook:** ladder no higher than the sill. **Safety:** the one-push bar beside a bed.
6. **With the owner's yes:** one framed screen in a bed window's size, about $75, to weigh and to try at road speed. It settles the most for the least money. Then one roller and one escape window as samples.
