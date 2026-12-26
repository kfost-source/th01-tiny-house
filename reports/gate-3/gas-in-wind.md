# Battery gas in wind: outlet above the roof or low at the rear

2026-12-25. **DRAFT for the bed fire thread's `battery-on-board.md`. Hand sums (`sim/fire/wind_outlets.py`), no simulation, no test. No place and no distance here is called safe.** The batteries stay aboard at all times (Kurt, 2026-12-25). House: plan af72790. Assumed: the battery stands at the rear and all its gas comes out at one point.

**Result: neither outlet turns the no into a yes.**

1. **An outlet flush with the roof edge is worse than one low at the rear,** for every opening: its way is shorter, and gas runs down over the edge.
2. **A pipe that ends about 1.5 m above the panels** carries most gas over the windows when the wind blows along the house. In a crosswind part of it is drawn down behind the house. How much is still unknown; the last column rests on one assumed factor. Half the wind and the short peak of a fast release would bring it near our mark again. It is too high for the road, so it folds up at each stop, or it is not there.
3. **Poison fails in every case.** Even with the raised pipe and the lowest published yield, hydrogen fluoride stays above 30 ppm.
4. **Wind from the rear takes both sides at once** with a low outlet. In a crosswind the side the wind comes from probably has less gas. Never clean: light wind swings, and heavy, cool fumes spread against it and under the floor.

## The sums

Light air of 1 m/s; half of it doubles every figure. Share of battery gas in the air, %. Our mark is 1.45%, a quarter of the burning limit; bold is over it. First figure by the [building rule](https://www.ashrae.org/File%20Library/Technical%20Resources/ASHRAE%20Handbook/I-P_A19_Ch46.pdf), made for larger buildings, read through a page reader, and raised 1.97 times, because it gives means over 15 minutes and this gas comes in 30 seconds. In brackets our older rule for open land, which is stricter. Outlet in the middle of the rear.

**One fast cell of 220 L, or two of 115 L, in 30 seconds:**

| Opening | Low at the rear | Flush with the roof | Raised 1.5 m, crosswind |
| --- | --- | --- | --- |
| Kitchen window | **6.08** (**9.6**) | **7.10** (**11.2**) | 0.08 |
| Front door | **1.68** (**2.7**) | **2.45** (**3.9**) | 0.08 |
| Bath window | 1.14 (**1.8**) | **1.73** (**2.7**) | 0.08 |
| Air inlet of the bed | 0.74 (1.2) | 1.26 (**2.0**) | 0.08 |
| Bed window, door side | 0.58 (0.9) | 0.83 (1.3) | 0.08 |
| Bed window, sun side | 0.55 (0.9) | 0.77 (1.2) | 0.08 |

**Four fast cells of 220 L in 30 seconds:**

| Opening | Low at the rear | Flush with the roof | Raised 1.5 m, crosswind |
| --- | --- | --- | --- |
| Kitchen window | **24.32** (**38.5**) | **28.39** (**44.9**) | 0.33 |
| Front door | **6.73** (**10.6**) | **9.79** (**15.5**) | 0.33 |
| Bath window | **4.55** (**7.2**) | **6.91** (**10.9**) | 0.33 |
| Air inlet of the bed | **2.97** (**4.7**) | **5.05** (**8.0**) | 0.33 |
| Bed window, door side | **2.33** (**3.7**) | **3.33** (**5.3**) | 0.33 |
| Bed window, sun side | **2.18** (**3.5**) | **3.08** (**4.9**) | 0.33 |

**At the corner on the door side the front door is about 1.2 m nearer to the outlet,** so its figures are higher still. The rear glass door is lost with both outlets. The bed's air inlet draws gas toward the sleepers: its fan must stop first.

**Poison at the front door,** low outlet and raised pipe:

| | Hydrogen fluoride, low end (12 g for each kWh; the high end is 17 times more) | Carbon monoxide (SAF-10 allows 1,400 ppm) |
| --- | --- | --- |
| One fast cell | 1,101 and 54 ppm | 1,431 and 70 ppm |
| Four fast cells | 4,403 and 214 ppm | 5,726 and 279 ppm |

**30 ppm of hydrogen fluoride is a danger to life** (from memory). The yields come from burning cells; unburnt gas may hold far less, and no paper gives it for these units.

## Wind by wind

| Wind | Low at the rear | Raised pipe | Probably less burnable gas at (poison not cleared anywhere) |
| --- | --- | --- | --- |
| **From the front to the rear** | Gas leaves behind the house; its eddy reaches about 2.7 m back | The same, higher | Front door, bath and bed windows. Rear door and kitchen window lost |
| **From the rear to the front** | **Worst.** Gas runs along both sides and under the floor to the door, bath and beds | Passes above the windows | Low: nowhere surely. Raised: all, by the sum |
| **Across, from the sun side** | Drawn into the wake on the door side, up to 4.5 m wide | Clears only if the pipe ends 1.3 to 1.5 m above the panels | Bath window, bed window sun side. **Front door is in the wake** |
| **Across, from the door side** | The same on the sun side | The same | Front door, bed window door side |
| **Calm** | Not in these sums. Gas may lie around the whole house | Hot, light gas rises; cooled fumes may come down again. Unknown | Nowhere can be promised |

**What follows for the plan:** a way out on **both** long sides for every place where people sleep or sit long is needed, **and it falls short,** because wind from the rear can take both. **No lamp or wind vane may tell people which way is clean:** a vane sticks in light air and would send them into the gas. The plain rule stays: away from the battery, then crosswise to the wind.

## Low outlet or pipe?

- **A low outlet has no pipe that can fill, clog or freeze, but the gas can collect under the floor and burn there.** Heat pump, fans, inverters and every other source of sparks at that end must stop first. It also fails in wind from the rear.
- **A pipe must catch nearly everything.** At the front door only about 22% of the gas of four fast cells may escape at floor level before burning is a danger, **but less than 1% before hydrogen fluoride is, 3% for one cell.** An open hood will not reach that.
- **A tight hood is again the closed box** we could not vouch for: gas and air mix in it and can burn inside. So the pipe only helps with something that keeps air out or lets a blast go away from people. Neither is drawn.
- Its mouth is a possible flame, clear of roof panels, skylight and awning by the 2.3 m of our flame sum. The rear roof panel lies there today. A folded or iced pipe counts as a low outlet.
- A pipe of 125 mm takes 7 L/s with ease and probably four fast cells, hot gas included. All 16 cells were not summed.

**My advice to the bed fire thread:** do not count on the pipe as the thing that turns the no into a yes. It may lower the burning danger outside; it does nothing sure against poison, and a tight hood is a box again. **The better order: a unit with few cells and known gas; the battery at the end away from the beds, with no opening near it; ways out on both sides; only then the outlet.** And the earliest alarm that can be had, at overheating, not at gas.

## Not in it

Calm air, gusts, trees and other houses; the gas's own heat; a mouth at the house's step; gas that enters through cracks and fans; a fire; the truck in front. A flow simulation on Kurt's computer could test the four winds and calm; it does not answer the hydrogen fluoride. **Decides:** a fire engineer, and the maker's figures: litres, seconds, hydrogen fluoride.

## Checks

One separate review by a Claude helper, 7 findings, worked in. The worst: the raised pipe's gain was called a result although it rests on one assumed factor; the building rule's means were taken for a peak, which made every figure half of what it is now; the windward side was called clean, with lamps to show it; kitchen window and the bed's air inlet were missing. The corrections still need a second review.
