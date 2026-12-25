# Does one failed cell set off the rest? Bought battery modules in the floor

2026-12-25. **Papers and simulation only. Nothing bought, built, burnt or measured; nobody contacted. Nothing here is called safe.** The owner asked for a battery low in the floor, built like an electric car's, and then for one that is already designed and sold as a flat pack. Sums: `sim/battery-spread/`. The pack itself, the gas path and the connections belong to other threads.

## Answer

- **For one failed cell, one module comes first, on paper: RoyPow's 14.3 kWh.** Its ship approval (DNV) says "no cell-to-cell propagation" and it has valves for a gas pipe. EPTechnologies' ship version passed such a test too, but the 48 V version we would use is not in that certificate, and no gas outlet was found, which the project now demands. **We have read certificates, not test reports:** no gas, no temperatures, and no word on how the test was done.
- **Our own model does not back that up with any margin** for cells this big. One failed 280 Ah cell stays alone only if everything else is right. Ten degrees less heat resistance, a warmer start, or worn sheets with some hot gas, and all go.
- **Several cells at once are not covered by any paper.** A crash, water or a missing sheet can take the whole module: up to 16 cells, 230 to 750 g of hydrogen fluoride. **We can't rule that out.** So the gas path and the way out must be planned for a whole module, whatever a maker's report says ([how to read such a report](battery-test-report-check.md)).
- **Insulation round the tray takes away what little margin there is.** With 25 mm of fire board at the sides and below, one failed cell takes the row in the hard case.
- **Even one contained cell can kill or explode** if its gas reaches the room or a closed bay: 14 g of fluoride spread in 40 m³ of room air would be about 430 ppm (CALCULATED), over the 170 ppm that endanger life within ten minutes. One cell's gas already overfills one floor bay ([open unit](open-unit.md)). **So the frame round the battery must stay open:** stone guard, tyre shield and frost jacket together would build a closed box again. Whether a plate with open strips is enough is still to be shown. An Australian guide says "not under the floor of a living room" ([list](../gate-2/battery-house-changed.md)).
- **Leave at the first alarm, smell, hiss or smoke.** No minute of warning may be counted on. How long the floor stays cool is **not** time to get out.
- **Small round cells are not safer by themselves.** Joined by copper bars, one failed cell took all ten in a published test.
- **Don't count on the second module staying whole.** Two MG batteries 100 mm apart are one fire of 23.6 kWh, with or without a plate between them ([sums](#both-mg-rs230-side-by-side-does-one-take-the-other)).

## 1. Finished modules

| | Energy, weight | Cells | Words on spread | What is missing |
| --- | --- | --- | --- | --- |
| **[RoyPow MBmax14.3H](https://www.roypow.com/uploads/DNV-CERTIFICATE.pdf)** | 14.3 kWh, 112 kg | 16 x 280 Ah | **"Meets the DNV ... Non-Propagation Design Option #1, no cell-to-cell propagation";** valid to April 2030 | Report; use of one module alone (the certificate allows 1 to 17, [the brochure](https://www.roypow.com/uploads/ROYPOW-High-Volt-Marine-Battery-System-Brochure-Ver.-May-20-2025.pdf) starts at two); lying flat; land vehicles |
| [Transfluid / Flash Battery](https://www.transfluid.eu/wp-content/uploads/2024/05/TAE00003SJ-DNV-TA-Battery-Systems-extension-2_watermark.pdf) 51.2 V 210 Ah | 10.7 kWh, 112 or [101 kg](https://www.transfluid.eu/wp-content/uploads/2024/10/BATTERIE-TF_GB_2405_LQ_.pdf) | 100, 105 or 200 Ah named | **"successful passed with no propagation between the cells"** | Certificate read ended in November 2024; two give only 21 kWh |
| **[EPTechnologies Svenner](https://approvalfinder.dnv.com/api/approval/document?id=TAE000054J)**, ship version | 14.3 kWh, 110 to 112 kg | 16 x 280 Ah, semi-solid | **"Propagation test passed",** "no propagation between cells and without integrated off-gas duct"; valid to October 2030 | Report; **the 48 V version of 102 kg is not named in it;** no gas outlet; ship rules ask for an extraction fan |
| [XTronica / EVE](https://approvalfinder.dnv.com/api/approval/document?id=TAE000055H) | 16.1 kWh, 125 kg | 18 x 280 Ah | Names the test, states no result | **Out:** 18 cells, up to 65.7 V, against our 16 |
| **[MG RS230](https://s3.us-east-1.amazonaws.com/medusajs.cloud-data-prod-use1-20241127093450366600000001/ebc77ce6215f8f313ff%2Foffgridcentrum-6091628818836-mg-rs230-battery-51-2v-230ah-11-8-kwh-slp-handleiding-01KZ2SFKEY2J5ACW8B4D57CE2W.pdf)**, first candidate to draw with, still to be chosen | 11.8 kWh, 95 kg | 16 x 230 Ah in one row of wiring, iron phosphate | "No thermal runaway propagation between cells" by IEC 62619 test 7.3.3, page 23 | Report; **whether its fire fluid ran in that test;** number of cells lost; gas and poison figures. Has an outlet for an 80 mm pipe |

### What MG's test 7.3.3 shows, and what it does not

By reading only; the rule itself is not free to read. A [report of the EU's research centre](https://publications.jrc.ec.europa.eu/repository/bitstream/JRC135870/JRC135870_01.pdf) sums the test up: one cell is made to run away in a fully charged battery at about 25 °C, three times, watched for 8 hours. **It passes when no fire comes out of the battery system.** The same table seems to add that the case must not burst.

| Our [14 points](battery-test-report-check.md) | From the manual alone |
| --- | --- |
| Outlet for a pipe (13) | Outlet for 80 mm; not said whether it was fitted in the test: not enough |
| Charge and warmth (4), time watched (8) | By the rule 25 °C and 8 hours; we ask 45 °C and 24 hours: not enough |
| Cells lost (6) | **Not enough.** The rule's pass mark is fire outside, not cells lost. MG's sentence says more than the rule asks, but names no count |
| Help during the test (14) | **Open, and it can be a stop.** Page 30 says a fluid is released into the module by itself to prevent spreading after one cell fails. The pack lead reads the fluid as optional. If it ran in the test, the result does not hold for a battery without it |
| All others | Nothing: not enough |

- **So planning for a whole module stays right.** One MG module, 16 cells: about 190 to 420 g of hydrogen fluoride (610 at the review's middle value) and 2,800 to 5,500 L of gas, both scaled from other cells (CALCULATED). One cell: 12 to 26 g, 170 to 345 L.
- **What speaks for MG:** an outlet, smaller cells than 280 Ah, and a test by a known rule. Our model was not run for 230 Ah; it lies between our 100 and 280 Ah cells, and those differ a lot.
- **To ask MG:** the full report; did the fluid run, and is there a result without it; how many cells ran away in each of the runs; where the first one sat; was a pipe fitted; what the relief does when the pipe is blocked; grams and litres; may it be towed under a floor in an open frame.

**Home batteries spread the failure.** One cell heated, cells that ran away, from the test reports:

| | Cells | Ran away | Gas |
| --- | --- | --- | --- |
| [SOK](https://cdn.shopify.com/s/files/1/0510/6148/9855/files/SK48V100_-230300277SHA-001_tr.pdf) | 100 Ah | 8 of 16 | hydrogen 224 L and more |
| [Pytes HV48100](https://www.solar-electric.com/lib/wind-sun/HV48100_UL9540A.pdf) | 100 Ah | 8 of 16 | 638 L burnable |
| [Anker X1](https://shop.frankensolar.ca/content/documentation/Anker%20SOLIX/Certification_Anker_SOLIX_X1-80176286-UL-9540A-Unit-Test-Report_(frankensolar).pdf) | 100 Ah | 4 of 16 | 198 L, 148 burnable |
| [Sanjing B2](https://dev.discoverenergysys.com/s4x_files/resources/saj-b2-battery-ul9540a-residential-test-report.pdf) | 72 Ah | **32 of 32** | about 1,800 L burnable |
| [Elecnova](https://sunpalgroup.com/wp-content/uploads/2026/05/704082527116-00_UL-9540A-2025-%E2%80%93-Module-Level.pdf) | 314 Ah | 2 or 3 of 52, the report disagrees with itself | no total |

"Passed" in those papers means no fire outside the unit, not one failed cell. Others: [the page on packs](../gate-2/battery-packs.md).

**Still to be read:** the DNV rule itself, so how many cells the test heats, how, and how often; any DNV test report; tables and graphs of the scientific papers. Text only, through a reader program.

## 2. Can the model be trusted?

`cell_spread.py` follows heat through a row of cells. Cells run away by a usual rule for iron phosphate. Gas, flame, pressure and melting are not in it.

| Published test | Test | Model |
| --- | --- | --- |
| [Four 50 Ah cells, bare](https://akkudoktor.net/uploads/short-url/2m4M1UZnBJzrje0ONzZpgcEx0bh.pdf) | all four, 2,216 s | all four, 1,996 s |
| The same with 3 mm of aerogel | only the first; neighbour 168 °C in front, 139 behind | only the first; 172 and 158 |
| [Four 100 Ah cells, bare](https://www.mdpi.com/2313-0105/11/3/109) | 518, 331, 501 s from cell to cell | 447, 458, 458 s |
| The same, how much heat the layer between may let through | 100 W/m²K stops it (their model) | 60 stops it, 80 does not |

- Heat per kg and losses were **chosen** to fit the first two rows. The last two use the heat, losses and temperatures of that same paper, so they repeat it rather than test the model freshly.
- **Not checked at 280 Ah, the size we would buy.** The nearest real test went worse than the model: [52 cells of 280 Ah with aerogel between all of them](https://www.mdpi.com/2313-0105/12/6/195) lost two. The thickness of that aerogel was not in the text we read.
- Finer steps change temperatures by 1 to 2 degrees.

## 3. What decides it, by cell size and layer

High heat, row of eight, warm start at 45 °C, the end cell fails (one neighbour only, the worst place). SIMULATED. Average of the neighbour / its hot face, °C. Valves opened at about 129 to 140 in tests.

| Between the cells | 50 Ah | 100 Ah | 280 Ah |
| --- | --- | --- | --- |
| Aerogel 1 mm | 150 / 173 | 154 / 181 | **all go** |
| Aerogel 3 mm | 131 / 139 | 135 / 145 | 151 / 167 |
| Aerogel 8 mm | 118 / 121 | 123 / 127 | 143 / 149 |
| Air 3 mm | still to be run | 160 / 190 | **all go** |
| Potting 5 mm | still to be run | 171 / 207 | **all go** |
| Mica 2 mm, or nothing | still to be run | **all go** | **all go** |

**What takes the whole row, with 3 mm of aerogel:**

| Something else goes wrong | 100 Ah | 280 Ah |
| --- | --- | --- |
| Cells run away 10 degrees earlier | stays | **all go** |
| Start at 55 °C instead of 45 | stays | **all go** |
| Half the heat loss to the surroundings | stays | **all go** |
| Worn sheets and a little hot gas | stays | **all go** |
| One sheet missing | **all go** | **all go** |
| Two cells fail at once | **all go** | **all go** |

- **"Stays" is not "unharmed".** The neighbour of a 280 Ah cell may open its valve and add its gas.
- **100 Ah cells stand much more than 280 Ah cells.** With [200 °C as measured on one 280 Ah cell](https://esst.cip.com.cn/EN/Y2022/V11/I8/2411) instead of our 180, the big cell would do better.
- **Correction of our first hand sum:** a metal floor under the cells helps thin sheets, but behind 5 mm and more it carries heat to the neighbours of big cells. It is no cure.
- Cells in a bath of insulating oil: [six tests with three 314 Ah cells](https://www.mdpi.com/2313-0105/12/9/346) showed no spread, and in air it spread. About 25 L of oil for three cells: too heavy for us.

## 4. The module in our floor tray

**The first two tables and the EPTechnologies figures are for the OLD build, a closed tray.** Since 05:12 UTC the plan is an open frame with the gas pipe straight on the battery's own valves. That probably cools better, but flame from a tyre reaches the case directly. It is read in the next part.

`bought.py`, each part one lump of heat. The inside is **assumed**: two rows of eight, 3 mm of insulation. Around it 10 mm of air to the tray, 40 mm to the floor, 25 mm of plain fire board, 40 mm to the second module. Hottest value, °C, SIMULATED, high heat:

| RoyPow size | One cell | All 16, one a minute | All 16 at once |
| --- | --- | --- | --- |
| Lid of the case, average | 136 | 555 | 954 |
| Tray | 60 | 343 | 344 |
| Floor's foam above the board | 66 | **366** | **365** |
| It passes 75 °C, where our foam softens | never | after 11 min | after 4 min |
| Second module, average | 46 | 113 | 113 |

| All 16, one a minute, and | Second module |
| --- | --- |
| still air under the tray (skirt, snow) | **155** |
| a fifth of the gas burns in the case | 133 |
| half of it burns | **169** |

- **So the second module can go too.** Its nearer row is also hotter than this average.
- **The tray loses its strength** if it is aluminium. The module must hang on steel.
- The jet from a valve heats one spot of the lid far more than the average. This model and the finer one do not agree on the neighbour cell (89 against 151 °C): it lets more heat into the case. The higher one counts.

**EPTechnologies' size, same cells assumed, 102 kg, no gas outlet:** if all the hot gas stays inside, one failed cell heats the lid to 402 °C instead of 177, and the floor's foam behind plain board passes 75 °C after 18 minutes. If a fifth of the gas also burns inside: 582 °C and 10 minutes; half of it: 786 °C and 6 minutes (the air inside may not be enough for that). If all go: 5 minutes, second module 148, in still air 201, and with a fifth burning 234. **So a module without an outlet asks more of our tray, not less.** Whether its case bursts or leaks is not in the model. Its semi-solid cells may give less gas; no figure for this cell was found.

**A shield against a burning tyre must not wrap the tray.** One failed 280 Ah cell, 3 mm between cells, high heat, SIMULATED:

| Shield of 25 mm board | Rest of the row; neighbour's average / hot face, °C |
| --- | --- |
| None | stays, 151 / 167 |
| On four sides and below, sealed | **all go** |
| On the two tyre sides and below | stays, 168 / 181, but **all go** with a little less cooling at the lid |
| On the frame, with moving air between it and the tray | stays, 156 / 171; with less air below 163 / 177; with less air everywhere **all go** |

In every row that stays, the neighbour's valve may open. With the usual heat all stay (faces 132 to 139 °C, just where valves opened in tests). **So the shield belongs on the frame, 20 to 30 mm off the tray, and the air must really move.**

### A tray wrapped against heat and frost

Heat loss of the module in its tray by the cooling thread, liquid loop counted as zero. One failed 280 Ah cell, 3 mm between cells, high heat, SIMULATED. Highest start temperature of those tried (25 to 45 °C, in steps of 5) at which the rest of the row stays:

| Around the tray | Loss, W/m²K | Stays up to |
| --- | --- | --- |
| 20 mm of foam at the sides, as first drawn | 2.4 | 45 °C, barely: 166 / 179 |
| 25 mm of fire board at the sides and below | 1.5 | **40 °C, barely;** at 45 all go |
| Foam 25, 50 and 20 mm | 1.3 | **35 °C;** at 40 all go |

- With the usual heat all three stay at 45 °C (faces 135 to 139).
- **A thick metal plate helps on paper:** with the fire board and 45 °C, 12 mm of aluminium under all cells keeps it to one (149 / 163), 6 mm does not. That is 12 mm in direct touch with every cell. A plate outside the maker's case, between case and tray, touches worse and was not modelled, so don't count on it.
- **Which gives way, the frost jacket or the Phoenix heat? The jacket.** Without insulation, with free air on all sides **and** 6 mm of aluminium under the cells, one cell stays alone in the hard case from 46 °C (153 / 169) and still from 53 (168 / 182, barely); at 55 all go. The cooling thread expects 46 to 53 °C in Phoenix. So any jacket must be off or wide open outside frost, and heat has to be held down by shade, moving air and the liquid loop. Above 45 °C there is next to no margin.
- **A start temperature is not a safe limit.** Below these figures the neighbour may still open its valve, and two cells at once still take all.

### The open frame as drawn

Read: `floor-pack.md` and its sheet, branch `gate2/floor-pack` at 32eeccb. Battery on steel at its two ends, a steel tube 20 mm ahead and behind, 6 mm to the fire floor, 20 mm of air to the fire board on the guard. We have no drawing of either battery's inside.

**The place decides whether one big cell stays alone, so plan with 16.** One failed 280 Ah cell, 3 mm between cells, high heat, SIMULATED; heat losses ASSUMED; under the cells only a thin steel case floor. More cells that run away, or average / hot face of the neighbour:

| Air around the battery | Start 25 °C | 35 °C | 40 °C | 45 °C |
| --- | --- | --- | --- | --- |
| Still | **1 more** | **4 more** | **4 more** | **5 more** |
| Moving at the sides and below | 130 / 146 | 145 / 159 | 158 / 170 | **4 more** |
| The same, and 18 mm with moving air over the lid | 125 / 142 | 139 / 154 | 147 / 162 | 173 / 176, a hair from going |

- With the usual heat all three stay at 45 °C (faces 128 to 144).
- If the maker has 6 mm of aluminium under all cells, the two rows with moving air stay at 45 °C; still air does not. **The tables before this one count such a plate,** so they are too kind for this frame. Ask the maker.
- Hot gas on the neighbours, or cells cooled on one side only, make it worse again.
- **So yes, the 6 mm over the lid matters,** at 45 °C it can decide. 12 mm more would help and give a bulging case room. RoyPow then has 303 mm to the road, EPT exactly the 300 asked, with nothing left for sag.

**The house floor: no minutes can be promised yet.**

- **The space above the fire floor lies between the two rails,** is closed at the front, and gets mesh and swelling strips at its sides. Air there can hardly move. So the figures "no heat leaving" count: 52 to 60 °C after 30 minutes, 156 to 207 after 60. **76 °C after 60 minutes should not be used.** The 6 mm under it change nothing here, because the table already has the flame right on it.
- **Two ways round it are left out of the count.** The aluminium rails touch the house floor almost directly and sit behind 10 mm of board. And about 270 mm of house floor between the two halves, round the drains, has no fire floor in the drawing.
- **It can get hotter than the table.** All 16, one a minute: underside 610 °C, 919 with a fifth of the gas burning and still air, but 1,147 with half of it burning and 1,392 if one cell goes every 10 seconds and a fifth burns. The table ends at 1,000.

**The rest**

- **Both halves count as one fire.** They are 546 mm apart, with tubes between. If flame reaches the other battery, the near face of its cells is where valves open after about 11 minutes at 25 kW/m², 3 at 50 and under one at 100 (CALCULATED, flame ASSUMED, case not counted). Wind can carry it there, and so can the fire floor, along its underside.
- **Drips and falling parts.** Hot liquid, plastic and copper fall 20 mm onto a flat board and burn there, under the battery. So: a slope and holes at the low edge, outside the battery's outline.
- **Guard as plate or grating is still open.** The drawing's strips give at most 0.38 m² at one half and 0.29 at the other, less pipe and skirt. That lets pressure out far better than a tray. But hot gas rises, and fire floor and rails form a trough upside down that can hold it; how much is still to be calculated. Snow, a skirt, a winter cover or mud would close the strips: then nobody sleeps aboard.
- **Wind cools the cells and feeds the flames.** Don't count it as help.
- **What holds the battery in a fire:** the steel tubes alone would on paper. But they are bolted to aluminium rails, which the road study gives 21 to 35 minutes, and bolts and angles are still to be checked.
- **Missing from the drawing:** the way from the battery's valves into the pipe within 20 mm, the joints of the fire floor, and what closes the holes where pipe and cables pass its edge.

### The barrier under the floor

**Limit, provisional: the floor's underside stays at 75 °C or less for 30 minutes,** because above that the glue softens and gas can come through. It is the coordinator's working figure.

**Build: steel 0.5 mm, two 20 mm microporous boards with staggered joints, steel 0.5 mm, then 20 mm of open air.** 41 mm and 19.1 kg/m² without the air. CALCULATED with `sim/fire/barrier.py`, no test:

| Fire side | After 30 min, open air above / no heat leaving | After 60 min |
| --- | --- | --- |
| 800 °C at once | 48 / 52 | 76 / 156 |
| 1,000 °C at once | 52 / 60 | 91 / 207 |

- **The table is for flame touching the underside,** so it covers burning gas in a gap below the barrier. The first figure needs air that really moves above it, which the drawn frame does not have. **Pressed against the floor, the second figure counts:** 52 to 60 °C after 30 minutes, but 156 to 207 after 60. So the open air belongs between barrier and floor; a gap below, over the tray, is welcome but does not replace it.
- **10 instead of 20 mm of air above it is allowed,** because the figures without heat leaving already count that air as nothing. Both boards stay, and the barrier may not touch the floor anywhere, also when it sags or shakes.
- **No blanket in the air gap.** Spacers only.
- **The gap must let no flame in.** It lies between the rails; flame or gas entering at any edge meets the bare floor. So: steel mesh and a strip that swells shut in heat at the edges, and closed towards the front door. Once the strip has shut, the second figure counts. **The floor is still to be shown to stand a tyre fire of 60 minutes.** The strip is still to be chosen or tested.
- **From rail to rail,** not only over the battery.
- **No screw through it.** At 800 °C a stainless M5 screw makes its spot on the cold skin about 103 degrees hotter, plain steel 182; at 1,000 °C 131 and 230. **The upper skin must be plain steel:** with a stainless one the spots are nearly twice as hot. Hold the boards by the edges, outside the space over the battery. Where a screw can't be avoided, no floor spacer may touch it.
- **Joints:** 2 mm open in one board only, 3 degrees more (up to 5 by the reviewer's finer sum). The same slit through both: 32 at 800 °C, 64 at 1,000, which breaks the limit, and hot gas flowing through it is left out of the count. So stagger them and make them gas-tight.
- **Gas jet:** the 1,000 °C row covers its heat, not its force. The boards are brittle, so the lower steel must be stainless and unbroken. Whether 0.5 mm stands the jet is still to be shown.
- **Weight over the whole bay,** without edge frame: ahead of the axles 1.48 m², 28 kg; between them 21; behind 17.

### Both MG RS230 side by side: does one take the other?

The pack lead's way B (`floor-battery-ways.md`, gate2/floor-pack 266a389): both between the axle tubes, long sides facing, 100 mm apart, 23.6 kWh in one place. **Answer: count both as lost. A board between them stops the heat straight across, not the fire that goes round it. It buys no time for people that may be counted.**

Nearest slice of the other battery's cells, °C, and minutes until it is at 129, the lowest heat at which valves opened in the tests we read (129 to 140). SIMULATED (`bought.py`, `beside()`), all 16 cells of the first battery gone, start at 45 °C, frame not counted. The inside of the case, its steel and the air in the gap are ASSUMED; no maker's drawing was read. The first battery's side is one average, 363 to 505 °C in the first four rows; steel beside a burning cell is hotter, which is why the rows at 800 and 1,000 °C are there.

| What the other battery sees | Nothing between | 1 mm steel sheet | 20 mm board in steel, 21 mm |
| --- | --- | --- | --- |
| Cells burn out one a minute, all gas leaves by the pipe | 100 | 63 | 45 |
| Moving air, a fifth of the gas burns in the case | 120 | 72 | 45 |
| The same in still air | **144, 125 min** | 83 | 46 |
| Moving air, half of the gas burns in the case | **155, 69 min** | 91 | 46 |
| First battery's side at 800 °C for 30 min | **285, 6 min** | **177, 16 min** | 47 |
| At 1,000 °C | **512, 2 min** | **327, 6 min** | 48 |
| Flame in the gap, 50 kW/m², 5 min | **173, 3 min** | 101 if on the first side only | 45 if on the first side only |
| 100 kW/m², 16 min | **450, 2 min** | **253, 5 min**, first side only | 46 if on the first side only |
| **Flame on both sides of the plate,** round its ends or from below | as at left | **about as with nothing** | **about as with nothing** |

- **With nothing between, it hangs on the gas pipe.** While all gas leaves by the pipe, the neighbor stays about 30 degrees under its valves' heat, about 10 if the air in the gap cools nothing. With flame in the gap it goes within minutes, by heat alone after minutes to 2 hours, depending on how hot the first side gets.
- **A bare steel sheet is not enough.**
- **The board's 45 to 48 °C are the heat straight through it, not a promise.** Three ways lead round it:
  1. **Over the top.** Both hang under one fire floor, 6 to 20 mm over their lids, and its underside can pass 1,000 °C. A face at that heat reaches 129 in 2 to 3 minutes.
  2. **Along the shared frame.** 200 W along the steel for hours (ASSUMED, still to be drawn) bring the near cells to 91 to 98 °C in 4 hours, still rising; in still air past 129 after about 10.
  3. **Below and round the ends,** where the bay has to stay open for gas.
- **Is the board worth having?** As protection of the second battery against slow heat, yes: about 0.75 x 0.35 m, 3.5 kg without its holders (CALCULATED). It has to stand free, with air on both sides, running along the road so that the ends of the bay stay open. **It also splits the bay and shuts the way across: the bed fire study must count the openings again before it is drawn.** It changes nothing in the rule: one fire, 23.6 kWh.
- **Wider apart does not solve it:** at 300 mm a side at 1,000 °C still takes the neighbor in about 5 minutes.

**Can the people survive the loss of 23.6 kWh in one fire? Still to be shown. Neither is the loss of one battery.** What decides first is where the first cells' gas goes.

| | One MG battery | Both |
| --- | --- | --- |
| Hydrogen fluoride, by scaling | 190 to 420 g (610 at the review's middle value) | 380 to 850 g (1,220) |
| Gas | 2,800 to 5,500 L | 5,500 to 11,000 L |
| At the house's openings, pipe free, one cell a minute (bed fire's rule for RoyPow, scaled by cell size) | 26 to 57 ppm (83) | 52 to 115 (166) if both go at once; otherwise 26 to 57 (83) for twice as long |
| Mark for lasting harm ([EPA](https://epa.gov/aegl/hydrogen-fluoride-results-aegl-program)) | 95 for 10 minutes, **34 for 30, 24 for an hour;** 170 for 10 minutes endangers life | the same |
| Low run of the pipe blocked, gas under the floor | **No way out can be shown, from the first cell on** | the same |

- **People who leave at the first alarm: no order can be shown.** The bed fire study's sum, made for a wheel fire with sensors at the wheels, puts two sleepers on the ground after about 66 to 87 s in the middle, 93 to 131 s for the slowest guesses, 158 with a person who needs help, and 40 m away after 150 to 215 s. The other battery is at its valves' heat after about 1 to 3 minutes of strong flame. **So it can join before the slowest are down, and before anyone is 40 m away.** If all cells of one battery go within half a minute, that one alone is over the mark that endangers life.
- **People who cannot leave, or stay to help: both batteries count in full.** Twice as long at the same strength passes the marks for 30 and 60 minutes even with a free pipe. For them neither one battery nor two is survivable by anything we can show.
- **Against two places, way B is still to be shown better or worse.** Both halves already counted as one fire there. B loses the distance, sends both batteries' gas through one bay whose openings are left out of the count, and gains 0.8 m to the glass door. Everything is lost at once, power for lamps and alarms too: these need a battery of their own.
- **Nobody sleeps aboard** with either way until a fire engineer has judged it.

**The fluid on page 30 is not in the battery. We would have to add it.** The module has only the connection (MG's manual 1.2):

- Page 23: "The PPS system is an optional system." Page 30: the fluid "is normally contained in a pressurised tank, a PPS tank". Page 31: "There is a standard PPS tank part available" and "at least one PPS tank per battery string". Page 49: 12 litres at 2 to 3 bar.
- **Page 2 says what it is for: "to prevent cell-to-cell and module-to-module propagation".** So the maker names a fluid, not a distance, against the case asked here. For the RS230 page 23 calls spread between cells excluded by its chemistry. No distance between batteries is given; page 35 asks only for "sufficient free space".
- **Weight:** two tanks, one a battery, about 24 kg of fluid if it weighs like water, with tanks and hoses about 35 to 45 kg (ASSUMED). It is not in way B's 431 kg, and the house is 17 kg over with everything aboard. One tank for both leaves the second one unprotected once the first has used it (page 31).
- Open: what the fluid is, whether it freezes, how it starts "automatically", what it does in shaking and towing. Over 12 litres run into our gas pipe (page 31), so a filled pipe could block the gas.
- **Count it as nothing** until the maker shows a test with it. The test by IEC 62619 is not said to have run without it: ask.

## 5. Gas and poison

| | One 280 Ah cell | All 16, 16 minutes at one a minute |
| --- | --- | --- |
| All gas | 210 L; [165 measured](https://www.province-sud.nc/logicweb/logic/document/Ressource/8a8186bb8edd2156018ede865acd006a); upper 420 | 3,400 L; upper 6,700 |
| Hydrogen fluoride at [16 to 36 g a kWh](https://www.mdpi.com/2313-0105/5/3/61) | 14 to 32 g | 230 to 520 g |
| At the middle value of [a review](https://eprints.whiterose.ac.uk/id/eprint/227052/), 52 g | 47 g | 750 g |

The upper gas figure comes from Pytes' 5,620 L for 16 cells of 230 Ah. No measured fluoride for a 280 Ah cell was found. A semi-solid cell of 314 Ah of another maker gave [59 L](https://taicopower.com/wp-content/uploads/2026/10/qingtao-ul9540a.pdf), about a third of the usual, one report.

### Small round cells against big flat ones

| | [Expion360 Edge](https://expion360.com/products/51-2v-60ah-ex2-edge-smarttalk-vhc), 8 batteries | RoyPow, 2 modules |
| --- | --- | --- |
| Cell | round, 26650, [4 Ah in a sister battery](https://expion360.com/blogs/blog/battery-breakdown-e360-extreme-density-battery) | flat, 280 Ah |
| Published on spread | **Nothing on this battery.** [Sandia](https://www.energy.gov/sites/default/files/2016/06/f32/es203_steele_2016_p_web.pdf), ten 26650 iron phosphate cells side by side, a nail in the middle one: **with thin nickel strips one failed, with a copper bus all ten.** The sister battery's cells are "welded to thick copper machined collector plates"; no cell fuse is named | Ship certificate: "no cell-to-cell propagation" |
| | [FAA](https://www.fire.tc.faa.gov/pdf/TC-16-17.pdf): five round iron phosphate cells touching, one heated: no spread. No 26650 among them, by the cooling thread | |
| Our model, heat alone | neighbour 75 to 86 °C, corner 129 | 151 |
| Our model, joined cells push a tenth of their charge into the failed one | middle 128 to 139, **corner 217 to 239; at a third, middle 252 to 263, corner 474 to 496: they go.** So joined cells without a fuse each: count them all lost | does not apply, one cell each step |
| Fluoride, one cell | 0.2 to 0.5 g | 14 to 32 g |
| Fluoride, one whole battery | 49 to 111 g; about 160 at the review's 52 g a kWh | 229 to 516 g; 750 |
| Plan with | **one whole battery of 3 kWh lost;** the next one not shown to stay whole | **one whole module** |

**Battle Born** also uses round cells, 120 in a 100 Ah battery, [kept from touching](https://battlebornbatteries.com/blogs/articles/battle-born-battery-safety-by-design). No cell fuse and no spread test are named. The cooling thread found no 48 V model.

**What to ask Expion360:** a fuse for every cell, and a test with one cell forced to fail in a full battery.

## 6. Warning before the first gas

| Test | Warning | Before the valve opened | Before it ran away |
| --- | --- | --- | --- |
| [280 Ah, overcharged](https://pmc.ncbi.nlm.nih.gov/articles/PMC13363917/) | fast heating at 183 s | **about 6 min** | the paper's times disagree |
| [280 Ah, heated, in a pack](https://www.mdpi.com/2313-0105/12/6/195) | lid swells | 1.7 min | 33 min |
| [305 Ah, heated, ten runs](https://www.sciencedirect.com/science/article/pii/S0950423026002500) | valve opens, so already gas | 0 | 32 min |
| [Overcharged, two studies](https://www.mdpi.com/1996-1073/16/7/2960) | hydrogen, so already gas | 0 | 9.7 min |
| Failure from inside, crush, water | **nothing found** | **count 0** | count 0 |

- Warning before gas can come only from the module's own cell voltages and temperatures, which arrive as data.
- Our own wired sensors in the tray see it after the first gas. Two kinds: hydrogen, and pressure or heat of the lid.
- **Count on none.** One overcharge test gave 6 minutes, one heating test 1.7. Our own cut-offs should stop overcharge first; for the failures that remain there is no figure.

## What to ask first, once contact is allowed

**The maker of the chosen module, for its DNV propagation test report.** How many cells ran away, where the first one sat, litres and seconds, hydrogen fluoride, lid temperature. For EPTechnologies also: is the 48 V version the same inside? Then: may it lie flat, run alone and be towed? The full list, and what counts as an answer: [the page for that day](battery-test-report-check.md).

## Still to be shown

Every number in sections 3 and 4 by test. The inside of any module. Flame, jets, pressure, water, crash. **Reviewed** by one separate reviewer, 10 findings, all acted on. The worst: the time the floor's foam lasts was offered as time to get out, and the second module's margin rested on free air under the tray. A second separate reviewer read the parts added later (barrier, EPTechnologies, tyre shield, round cells) and the page on test reports: 10 findings, all acted on. The worst: a good report would have let us shrink the gas path to one cell. The bed fire thread then read the page for fire, and its six points are in; it judged by hand. A third separate reviewer read the wrapped tray, the open frame and the barrier: 8 findings, all acted on. The worst: the model counted a metal plate that nobody had drawn, and the house floor was offered 30 minutes without counting the rails. These last corrections still need a second review. The part on two MG batteries side by side had its own separate reviewer: 8 findings, all acted on. The worst: it said the first battery decides for the people, and the board looked good only because flame was let onto one side of it. The corrections still need a second review.
