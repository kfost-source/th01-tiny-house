# Floor battery: three ways to choose from

2026-12-25. **DRAFT for the owner's choice, not reviewed. Hand sums; nothing bought, built or tested, nobody contacted. Weights are not to be quoted before the road and fire studies agree. Nobody sleeps aboard with any of these before a fire engineer says otherwise.** Details, sources and open points: [floor-pack.md](floor-pack.md).

**Recommended: B, both MG RS230 batteries in one place between the axle tubes,** if the maker's drawing and the maker's word on a dry place allow it. It keeps the battery on board, low, finished and modern, saves about 100 kg of doubled parts and is the only full-size way that leaves the hitch enough load.

![Three ways](floor-battery-ways.svg)

| | A, two places: MG | A, two places: RoyPow | **B, one place: MG** | C, one battery: MG | C, one battery: RoyPow |
| --- | --- | --- | --- | --- | --- |
| Energy, kWh, about 27 asked | 23.6 | 28.7 | **23.6** | 11.8 | 14.3 |
| **Weight, at least, kg** | **539** | **586** | **431** | **281** | **304** |
| House with everything aboard, against 5,670 kg | +125 | +172 | +17 | -133 | -110 |
| House with the owner's weight plan, about | 5,655 | 5,702 | 5,547 | 5,397 | 5,420 |
| Hitch share, 18.8% asked | 18.2% | 18.0% | 19.1% | 19.7% | 19.6% |
| Lowest point, mm, 300 asked | 284 | 315 | 284 | 284 | 315 |
| The two halves back each other up | Yes | Yes | Yes for wiring, no in a fire | **No spare** | **No spare** |

## What blocks each way

**All three:** a fire engineer has to judge the gas. The maker has to say yes to a towed house: MG's manual wants a "moisture free" place, which an open frame is not; RoyPow's needs a box nobody has published. The aluminium rails lead heat round the fire floor. No second hold yet, and a push from the side is not shown.

- **A. Two places.** Too heavy: with everything aboard over the limit with either battery, and with RoyPow also after the owner's weight plan. The hitch share is under what is asked. The split came from space, because two RoyPow or EPT do not fit in one place.
- **B. One place.** Fits only with MG and only by its outside size: each lies with its long side along the road, x 2,744 to 3,397, side by side with 100 mm between them.
  - RoyPow and EPT are 800 and 810 mm long, and the axle tubes leave 798. Behind the rear axle two of any kind reach into the crash zone. Ahead of the wheels the fire study said no.
  - **The plugs and the gas outlet then point to front and rear, where the cross tubes and axle tubes are.** By the manual's picture (page 18, measured with a ruler, about 10 mm of error) the outlet's middle is about 172 mm above the bottom. Its pipe would pass between axle tube and cross tube with almost nothing to spare. Only the maker's drawing can settle that. It is public, but this cloud session cannot open that site.
  - The drain outlets have to move behind x 3,760, and the frame gets its own cross-member at 3,703 back, about 8 kg that are not in the table.
  - Both batteries burn as one fire. That was already the rule for A. The gas openings of this bay have to be counted again.
  - Better than A: a car from behind meets about 1.5 m of free room, and the glass door is 1.4 m from the battery instead of 0.6.
  - Mounts by the same hand sum as A: 426 of 700 N/mm² with one end loose, 33 Hz, 30 asked. The larger frame of 28 kg is ASSUMED.
- **C. One battery.** Shown only as the price of the full size; it is about half of what the owner asked for. The digital twin gives 1 to 30 more hookup days a year, about a third less time without sun, and nothing in reserve for cold nights.

## Where the kilograms are

| kg | A: MG | A: RoyPow | **B: MG** | C: MG | C: RoyPow |
| --- | --- | --- | --- | --- | --- |
| Batteries | 190 | 224 | 190 | 95 | 112 |
| Hanging: cross tubes, rail angles, frames | 140 | 140 | 78 | 70 | 70 |
| Guard with its hangers | 50 | 50 | 26 | 25 | 25 |
| Fire floor under the house | 49 | 49 | 24 | 24 | 24 |
| Fire shields on the rails | 19 | 19 | 19 | 19 | 19 |
| Gas pipes with second mouths | 43 | 43 | 46 | 23 | 23 |
| Jackets on the pipes | 6 | 6 | 6 | 3 | 3 |
| Cables, fuses, contactors | 38 | 50 | 37 | 18 | 24 |
| Heater pads | 2 | 2 | 2 | 1 | 1 |
| Warning in the cab | 2 | 2 | 2 | 2 | 2 |
| **Together, at least** | **539** | **586** | **431** | **281** | **304** |

**From A to B fall away:** about 62 kg of tubes, angles, pads and frames, 24 of guard and 25 of fire floor. The gas pipes stay two, 4 kg longer, because one pipe for both may let one block the other. MG's manual shows several batteries on one duct; if the gas study allowed it, about 20 kg more would go. RoyPow's boxes are a guess of 10 kg each.

## Money, where known

| | |
| --- | --- |
| MG's control box, 400 A, one a battery | $849 each ([shop](https://bluemarine.com/products/mg-master-lv-24-48v), sold out there) |
| MG RS230, RoyPow MBmax, EPT | No public price found |
| Asking the makers | $0, needs the owner's yes |
| Fire engineer | $3,200 to 10,200 by the project's own estimate, needs the owner's yes |
| Fire test of the whole arrangement | $25,000 to 60,000 for a comparable test ([source](https://sunlithenergy.com/ul-9540a-test-method-battery-energy-storage/)), in no budget |

Sums: `python sim/floor-pack/ways.py`. Picture: `ways_sketch.py`.
