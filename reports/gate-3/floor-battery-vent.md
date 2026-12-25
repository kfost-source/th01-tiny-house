# A battery in the floor: where its gas and poison go

2026-12-25. **DRAFT. Hand sums (`sim/fire/floor_vent.py`), no simulation, no test.** The owner wants the battery low in the floor, built like an electric car's: about 27 kWh, always on board. This page follows the gas. The pack itself, and how fire spreads from cell to cell, belong to their own threads. Nothing here calls a pack, a place or a distance safe.

**Corrected after review, 2026-12-25:** pressure was summed with a burst that ends in about 9 seconds, poison with 30. With 9 seconds for both, **neither cell size passes above the roof: about 167 ppm for 100 Ah and 470 for 280, against 95.** Where this page still says that 100 Ah passes, it holds only for a release of 30 seconds or longer.

**Result: not shown to let two sleepers out. One arrangement is worth a test, with cells of 100 Ah or less, and only if all six points hold:**

1. **The gas ends in a pipe 1.5 m above the roof panels, up whenever somebody sleeps.** No other outlet on the house passes with a cell of useful size.
2. **Only one cell fails.** 100 Ah passes only if its gas takes about 16 seconds or longer in light wind, twice that at half the wind; **280 Ah, the pack thread's working module, only at 44 seconds or longer, 88 at half the wind.** The filter counts as zero until tested.
3. **Practically nothing leaks low.** The planned trays end about 0.55 m from the front door's wall.
4. **No burnable mix can build up in module, tray or duct.** Otherwise a spark can blow the lid off, and no vent saves it.
5. **An air gap, open to the outside, between tray and house floor,** and no hole from the pack into the rooms.
6. **The maker or a laboratory shows it** with the real module, duct and pipe.

**The point that carries everything is one assumed factor** for wind across the house. If it is 10 instead of 3, one 100 Ah cell already gives 167 ppm without a filter. Only a flow simulation or a test can settle it: [below](#the-flow-simulation-that-would-settle-it). **The factor has no source:** the interfaces thread, which set it, calls it a guess.

**The worst case is not one cell.** The cell thread cannot rule out that all 16 cells of a module fail one after another, for example when two fail at once. The second module is still to be shown to stay whole either, so both count. Even the mild case is two cells, since a neighbour may open its valve. **This page sums one cell only and covers none of that.** Figures: `battery-spread.md`, branch `gate3/battery-spread`, 98d5598.

**Why an electric car does not answer this:** it lets its gas out under the floor, and people step out at once. Here two people sleep and need 53 to 99 seconds.

## How much may come out

Worked back from 95 ppm of hydrogen fluoride at the way out: lasting harm or trouble escaping within ten minutes ([source](https://www.nationalacademies.org/read/10902/chapter/6)). **We use the flat 95 ppm also for shorter times:** in the same source two volunteers could bear 122 ppm for only about a minute. In brackets the mark scaled for short times, as in [battery-spec-fire.md](battery-spec-fire.md); that scaling is ASSUMED. Light wind of 1 m/s, 36 g of hydrogen fluoride and 220 L of gas a kWh. CALCULATED.

| Gas comes out | All in 30 s | Over 5 minutes | What decides |
| --- | --- | --- | --- |
| Low at the rear edge | 0.01 (0.04) kWh | 0.10 (0.14) kWh | Front door, 3.1 m |
| End of a pipe laid 10 m behind the house | 0.17 (0.74) | 1.7 (2.4) | Front door, 12.9 m |
| **Pipe 1.5 m above the panels** | **0.60 (2.7)** | **6.0 (8.5)** | Every opening alike |
| *One cell* | *50 Ah 0.16, 100 Ah 0.32, 314 Ah 1.00* | | |

- **Half the wind halves these figures.** One 100 Ah cell in 30 seconds is then over the flat mark above the roof (0.32 kWh, allowed 0.30).
- **30 seconds is not the careful case;** 9 is, see the correction at the top. In [one test](https://www.mecc-xpower.com/news/experimental-study-on-gas-production-and-flame-82985093.html) a full 280 Ah cell took about 240 seconds. Spread evenly over that, the raised pipe gives about 18 ppm. A crushed cell, or one that fails from inside, may be faster.
- **The yield is one study's higher reading** ([Sturk 2019](https://mdpi.com/2313-0105/5/3/61), 16 or 36 g, unburnt). A [review](https://eprints.whiterose.ac.uk/id/eprint/227052/8/1-s2.0-S2352152X24008739-main.pdf) has a median near 50 for iron phosphate at full charge, fires included: then 0.7 of each figure.
- **Burnable gas is never the tighter limit** without a filter: 0.29 kWh in 30 s at the rear edge, 18 above the roof.

## The outlets compared

One cell in 30 seconds, hydrogen fluoride in ppm at front door / nearer bed window. Shares of gas from [gas-in-wind.md](https://github.com/kfost-source/th01-tiny-house/blob/gate3/battery-carts/reports/gate-3/gas-in-wind.md). Bold: over 95.

| Outlet | 100 Ah cell | 280 Ah cell | Verdict |
| --- | --- | --- | --- |
| Valve straight under the floor, as in a car | Not summed: gas fills the space under the house | | **No** |
| Side edge | Worse than the rear edge: 2.5 m to the front door | | **No** |
| Low at the rear edge | **1,054 / 364** | **2,952 / 1,019** | **No.** Rear glass door lost too |
| Flush with the roof | **1,538 / 521** | **4,306 / 1,459** | **No,** and this is what a pipe left down does |
| **Pipe 1.5 m above the panels** | 50 / 50 | **141 / 141** | **The only one worth a test** |
| Pipe laid out 10 m behind the house | Passes in slow failures, not in a burst | | Reserve idea. Must be laid at every stop; can be crushed, buried in snow or point at a neighbour |

**Wind by wind, raised pipe:**

| Wind | What the sums say |
| --- | --- |
| From the rear | Gas passes over the windows; less than in a crosswind |
| From either side | Part is pulled down behind the house. This gives the 50 ppm (100 Ah) and rests on one ASSUMED factor: 17 ppm at factor 1, 50 at 3, **167** at 10. For 280 Ah: 47, **141**, **469** |
| From the front | Gas leaves behind the house |
| **Calm: still to be shown** | Dry gas is lighter than air (18 against 29 g a mole, about 25 with electrolyte vapour), so it should rise. **Cooled mist may sink.** If all of one cell sank and mixed into the air within 1 m of the house, that would be **112 ppm** for 100 Ah and **313** for 280. That is a mean; peaks may be several times higher |

**So without a filter no case has a margin.** A filter that holds 90% would cut every figure to a tenth, still without margin: factor 10 and half the wind together give 94 ppm for 280 Ah over 30 seconds, and more in a faster burst. **It counts as zero until tested:** [floor-battery-filter.md](floor-battery-filter.md).

### The flow simulation that would settle it

FDS, open source. House as a block on flat ground in 40 x 30 x 15 m; cells of 0.1 m within 2 m of the house, 0.4 outside: about 0.5 to 1 million. Gas of one 280 Ah cell in 10 seconds from the mouth, finer cells there, 180 seconds counted. Read at every window, door and inlet, highest 10 second mean.

| Runs | |
| --- | --- |
| Wind 1 m/s from the rear, one side, a rear corner; 0.5 m/s from the side | 4 |
| Calm: gas light as calculated; the same as heavy, cold mist | 2 |
| Pipe left down, wind from the side: must come out bad, checks the model | 1 |
| Wind from the side with cells of 0.05 m near the house | 1 |

About 3 to 10 hours a run on one core, the fine one several times longer: **a guess,** to be scaled from the first 10 seconds. **Passes** if every opening stays under 48 ppm (half the mark) without a filter for the chosen cell, in all runs. It would not show how much poison the cell gives. The owner has not been asked.

## Pressure, duct and leaks

Peak flow from 110 g/s and 326 °C [reported for a 280 Ah cell](https://www.mecc-xpower.com/news/experimental-study-on-gas-production-and-flame-82985093.html), scaled by size. Duct of 7 m with four bends, filter included.

| Valves bursting together | Duct 50 mm | 80 mm | 100 mm | Force on one tray's lid (0.43 m²) at 80 mm, if the tray is the gas space |
| --- | --- | --- | --- | --- |
| One 100 Ah | 2.1 kPa | 0.4 | 0.2 | 17 kg |
| **One 280 Ah** | 16 | **2.5** | 1.4 | 109 kg |
| Two 280 Ah | 63 | 9.4 | 4.9 | 412 kg |
| Four 280 Ah | 251 | 36 | 18 | 1.6 t |

**Layout for the pack thread's trays** (`sim/floor-pack/pack.yaml`, branch `gate2/floor-pack`, 471623c):

- **80 mm does for one cell,** one duct for each half, never joined, each with its own pipe. A joint one would push hot gas into the good half.
- **Duct straight on the module's own valve: yes.** The tray is the second skin. It is filled, and gets its own small membrane (2 kPa) **into the same half's duct,** not under the floor.
- **How far the module's valve lets the pressure rise is still unknown.** It must stand the 2.5 kPa of the duct behind it. A question for the maker.
- **Valves of about this size exist for cars:** [over 190 L/s at 30 kPa, opening at 5 to 20 kPa](https://chargedevs.com/newswire/freudenbergs-new-diavent-maxflow-vents-over-190-liters-per-second-in-ev-battery-thermal-runaway-events/). For us 5 kPa is late; a thin membrane at 2 kPa is better.
- **No second way out under the floor or at the rear edge.** An earlier draft had a burst disc there; it is taken out, because nothing may open under the floor. **The price: if the duct is blocked, nothing relieves the pressure** and the lid can lift. So a blocked duct means that nobody sleeps aboard, and the evening blow test carries more weight. The lid must still hold 10 kPa: 4.3 kN a tray.
- **Leaks:** 1 cm² of gaps lets out 2 to 3% of the burst at 1.4 to 2.5 kPa. Even with the front door 2.5 m away only 0.2 g (flat mark) might leak in 30 seconds. **The trays are about 0.55 m from that door's wall, where our wind rule no longer holds. So: any leak low counts as the front door lost.** Two skins, both leading to the duct, and a pressure test at each service.
- **Into the rooms** only 0.09 g for our own indoor limit of 3 ppm (SAF-01), 0.2% of one 314 Ah cell. A tight lid alone is too little: hence the open air gap above it, at least 20 mm (ASSUMED), open along the edges.

## A blast inside, and a flame coming back

- **Tray:** about 30 L of free air. It can burn as soon as 2 L of gas are in it. Shut in, up to about 7 bar, 32 tonnes on the lid. **No duct empties it in time.** A flat pack is not better than our older box at 2 to 4 bar: the gaps are narrower, the way to the outlet longer.
- **What does it: filling the tray with solid that does not burn,** mineral board and ceramic paper cut to fit. It cannot leak away, and anyone can check it by opening the lid after two years. Less than 2 L of free air in all is our aim (ASSUMED). It must leave the module's valves and cooling free: pack thread.
- **Nitrogen is second choice.** This gas does not burn under 6.7% of oxygen ([calculated in a study](https://www.e3s-conferences.org/articles/e3sconf/pdf/2021/14/e3sconf_100res2021_09001.pdf)). 43 L fill a tray once, but it breathes about 2 L a day, needs a bottle, and an oxygen sensor that itself ages. After two years nobody would know without testing it. Poured resin is out: it blocks valves and repair.
- **Inside a bought module we can change nothing.** Its air and its strength are the maker's; only the maker's test speaks for it.
- **Duct:** at 80 mm it holds about 35 L of air, and gas mixes with it. A short burning in an open pipe is likely if there is a spark; how hard it pushes is not summed. The membrane sits at the module, so nothing mixes before the burst. **Fine grains may stop a flame** like a flame arrester; still to be shown for this gas. After the burst the pack cools and sucks air back: a flap behind the filter must shut.
- **The pipe's mouth may burn.** One 1 kWh cell in 30 seconds gives a flame of about 1.6 m. Nothing over the mouth, no awning, no tree.

## Blocked, frozen, forgotten

| Fault | What happens | Answer |
| --- | --- | --- |
| **Pipe not raised** | As flush with the roof: 1,538 ppm at the front door from one 100 Ah cell, 4,306 from 280 | See below |
| Folding joint leaks | As flush with the roof | Pressure test at every set-up |
| Ice, snow, wasps in the mouth | Pressure rises, nothing relieves it, the lid can lift: gas leaves low, over every mark | Light cap that lifts at 0.2 kPa, mesh below it, blow test every evening, yearly look |
| Water in the duct | Freezes at the lowest bend | Falls all the way to a screw cap at the lowest point, no float; it must hold the full pressure, checked by the plug test |
| Filter clogged | Pressure rises | Membrane past it at 5 kPa, still to the pipe. **That means no filter** |
| House fan or heat pump draws gas in | Poison in the rooms | All fans stop at the pack's first signal; no inlet within 3 m of the mouth |
| Lightning | The pipe is the highest metal point and leads to the battery | **Open** |
| Power lines, branches at 4.9 m | Shock, or a pipe that cannot go up | Look up before raising it; if it cannot go up, nobody sleeps aboard |
| Neighbours downwind | Poison reaches them unwarned | **Open** |
| Wind bends the flame at the mouth, up to 1.6 m | It can reach the panels 1.5 m below | **Open** |
| Crash or water: many cells | Over every mark | Nothing here helps. Only distance and time |

**How the house knows that the pipe is up and open.** Two signs, both needed:

1. A switch at the joint that closes only when the pipe is locked upright.
2. **A blow test, each evening and after each set-up:** a small fan blows clean air into the duct just behind the membrane for a minute. Pressure too high: blocked by ice, snow or a nest. Clearly too low: the pipe is off. **Small leaks it does not find:** they need the plug test at each set-up, see [floor-battery-duct.md](floor-battery-duct.md).

**If either fails: nobody sleeps aboard.** Loud alarm, screen and light at the bed. Clear it or raise it, or sleep elsewhere. The alarm works without the home server. People can ignore it; that weakness stays. Switching the battery off does not replace it: a full cell can fail when switched off.

**Wind on 1.5 m of pipe:** 57 N in a 22 m/s gust, 241 N at 45 m/s, 43 and 180 Nm at the joint, two pipes twice that. A steel tube carries that; joint, roof fixing and shaking are still to be calculated.

**On the road** the pipe is down (4.9 m up against 4.11 allowed). The people are in the truck: stop, get out, go crosswise to the wind.

## What it costs

About 42 kg for both halves without filters: [floor-battery-duct.md](floor-battery-duct.md#weight). Not in the weight list. Price still to be looked up.

## What decides

1. **Cell to cell:** a published module test with one cell in runaway. The pack thread names a paper for its module that says so; this thread still has to read it.
2. **Hydrogen fluoride of that cell, unburnt,** in grams, and how fast.
3. **A test of the whole chain:** pack, membrane, filter, duct, pipe, one cell heated; gas measured at the mouth, under the floor and above the lid.
4. **Air flow round the house,** four winds and calm, simulated on the owner's computer: it replaces the one assumed factor. Still to be started.

## Still to be shown

All of it by test. The wind rules are made for larger buildings or longer distances. The gas and poison are from other cells than ours. Tray and outlet are the pack thread's first version.

## Checks

Read by the bed fire thread, which wrote the limits used here, so **not an independent review.** Its findings are worked in at the places above; the script still counts 30 seconds. A first, separate reviewer was stopped by an automatic safety filter and judged none of the physics. Four small tests repeat our sums; they do not show that the method is right. **Do not choose a pack or an outlet with this page alone. Decides:** a fire engineer.
