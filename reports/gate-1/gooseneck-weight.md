# Weight of the chosen gooseneck

> 2026-12-25. Status: Concept, **not final.** Decisions: DEC-028, DEC-040, DEC-055 (battery). Files: `sim/weight/chosen/`. Nothing has been weighed.

**Question:** does the house with the 7.4 m gooseneck stay under 12,500 lb (5,670 kg) with everything aboard, and may it leave? (SYS-001, SAF-05)

**Answer: probably, but close, and the departure check stops it more often than not.** With the owner's plan the middle of the draws is 5,609 kg, 61 under the limit; 9 of 10 draws lie between 5,342 and 5,883. It is **really under the limit with about 64%** odds. The check stops it from 12,250 lb (5,557 kg) shown, because a scale can be wrong, and **it passes the weight part of that check with about 38%.** For 95% about 340 kg are missing. Neither the 7% of the next gate nor the 10% rule is met.

**What a "no" means:** the check stops a trip. The finished house is weighed, and then **water that should not be there comes out first, then belongings:** [the order](#when-the-scale-says-no). In about 1 case in 8 even the roughly 260 kg that come out without tools are not enough.

**The owner's answer, 2026-12-25:** "The weight issue is fine, don't worry about it." Read as: both batteries and the ground panels stay, and no more work goes into saving weight. The 12,500 lb limit stands, and the scale decides with the real house: if it shows too much, belongings come out.

**For whoever builds,** what would make it lighter, with prices: [the big levers](weight-levers.md).

## Odds

CALCULATED from mostly ASSUMED weights, 200,000 draws. **They move by a few points with every correction: read them as rough.** All rows: `sim/weight/chosen/results.txt`.

| | Middle | Really under 12,500 lb | Passes 12,250 lb | Missing for 95% |
| --- | --- | --- | --- | --- |
| As designed, nothing taken out | 5,794 kg | 22% | 8% | 527 kg |
| **The owner's plan** | **5,609** | **64%** | **38%** | **342** |
| The same, frame 50 kg heavier | 5,659 | 53% | 28% | 392 |
| The same, frame 100 kg heavier | 5,709 | 41% | 19% | 442 |
| The same, spare wheel on the house | 5,653 | 54% | 29% | 386 |
| Owner's plan + wheels, corners, ducts, controls lighter | 5,554 | 76% | 51% | 287 |
| + body half a metre shorter | 5,456 | 90% | 72% | 189 |
| Owner's plan, eight ground panels stay at home | 5,489 | 86% | 65% | 221 |

- **Not in the odds:** the hitch share, a flooding system for the battery (35 to 45 kg, left out by DEC-055), up to 7 kg of water left in drained tanks.
- **Fewer than 1 trip in 1,000** would leave while really too heavy. That holds for one weighing with a chance error of 2% in 19 of 20 (ASSUMED). A scale that always reads low, or weighing again until it passes, breaks it.

## The owner's plan (DEC-040)

- **120 of 270 kg of belongings ride in the truck,** with table, stools, cords and 20 L of drinking water.
- **The garden travels planted.** Its storage tanks are pumped down to 25 L, the channels stay full, the pumps run. About 49 kg of water. Not shown yet: that the pumps can draw from tanks that low.
- **All windows, six roof panels, eight ground panels and the battery stay.** The battery is now two units in the floor, 23.6 kWh, 515 kg with everything that hangs, guards and vents it.

## When the scale says no

**The house does not leave until a new weighing passes.** In this order, and weigh again after each step:

| | What | Up to |
| --- | --- | --- |
| 1 | **Look for water that should not be there:** waste, grey and caught-water tanks empty, drinking tank empty, garden storage tanks down to 25 L | Full garden tanks alone are 131 kg too much |
| 2 | **Belongings by the wheels,** in the aisle | about 50 kg |
| 3 | **Belongings from the front and the stairs** | about 50 |
| 4 | **Ground panels,** unplugged, only when dry, two people, about 14 kg each | 110 |
| 5 | Belongings from the kitchen and the rear, last | about 50 |

- **Together about 260 kg.** After that nothing comes out without tools, and the mass engineer decides.
- **Kitchen last,** because taking weight from behind the axles makes the hitch's share larger. By earlier sums from a start of 19.8% the kitchen first adds about a point more than this order. Today's start is higher, see below.
- **The hitch must still read at least 18.8% of the weight and at most 1,225 kg** (provisional; the frame that carries it is not proven). **Today about 21% are expected, 19.5 to 22.2, about 1,150 to 1,175 kg:** at the upper end it is over, about 1,240. Rough, from hand positions, `sim/weight/chosen/balance.py`.
- **Weigh near home first.** At a public scale nothing can be left behind.
- **Never:** fire extinguishers, alarms, escape ladders, eye rinse, first aid, entry steps, house anchors and straps, chocks, the 20 L of drinking water, the water around the roots, the battery, any part that holds the house together.
- **Not simply into the truck:** it has about 15 kg to spare by its rating, and by the loading plan no room.

## The truck

| | kg |
| --- | --- |
| Two people, hitch kit | 210 |
| Load: loading plan with the spare wheel, without house anchors, with the heavier window ladders (53.6) | 455 |
| Hitch at its limit as shown, provisional | 1,225 |
| **Together** | **1,890 kg, 4,167 lb** |

**Wanted: a door sticker of at least 4,200 lb,** which leaves about 15 kg. **No truck is proven yet:** the best single-wheel example in `gooseneck.md` has 3,807 lb. Single rear wheels and a truck rated at most 13,500 lb keep truck and house within 26,000 lb of ratings (legal study, in review). Rear axle rating minus the weighed empty rear axle: at least 4,140 lb. The sticker on the truck itself counts.

## Rules that come with the weight

- **Belongings:** at most 135 kg at one end wall, nothing over the truck.
- **House anchors, straps and drive machine** come out first and go in last.
- **Eye rinse:** no acid box is opened on arrival before the rinse bag is filled and tried.
- **Truck bed:** tie-downs, rain cover, a check of the space when turning.
- **Departure check:** total, hitch load, tank levels.

## Largest open items

1. **Frame,** 1,580 kg likely, 1,450 to 1,760, after the trailer study's review; the middle is taken as 1,597. Its weakest figure is the axles, 291 kg without a maker's sheet.
2. **Battery,** 515 kg, hand sums. It rose with every reading. Its rear cross tube, about 17 kg, may be in the frame's list too.
3. **Entry steps, ladder parts, smoke door, capacitors, bars:** about 90 kg that were in no list or too light until 2026-12-25. More of that kind may turn up.
4. **Skins and foam,** 640 kg, counted by area: weigh one square metre of finished panel. Skins of 1.5 mm everywhere would add about 108.
5. **Night insulation:** the 32 kg of shutters are gone. Nobody has shown that blind and curtain replace them.

`control.csv` gives every item with owner, range, how it is known and what settles it, the least certain first.

## Reviewed, and not

- **A separate reviewer checked this five times** up to the count of the panels. **A sixth time** with the new battery and frame: middle and odds rebuilt within 3 kg and 1 point, no big mistake. The frame's last 46 kg came after that. Not checked: garden rack, ladders.
- **Small doubt:** the third mushroom box, 10 kg, may have been taken out twice.
- **The odds are probably a little hopeful.** Almost every round of corrections made the house heavier.

## Against the layout's list, version 5

It sums to about 5,669 kg with 120 kg of belongings already in the truck; this list's likely weights then sum to 5,519. Compared by reading, kg, the layout's list minus this one, rounded:

| | kg | Why |
| --- | --- | --- |
| Shell | +96 | Still the old guess for skins, foam and glue |
| Table, seats, cords, panel anchors, chemicals | +35 | The owner's plan has them out |
| Cables | +33 | Battery cables twice, drawn routes not taken off |
| Battery | +30 | Old stone guard, heating and fire barrier, 37, still in beside the new battery; 7 for the pipe guard missing |
| Water on the road | +28 | 55 there, 27 here |
| House tie-downs | +20 | Not on the road any more |
| Climate | -17 | Mounts, sensors and exchanger lighter there |
| Frame | -14 | Older figure |
| Insulated steps, ladder parts, capacitors, smoke door, bars | -68 | Missing there |
| Rest | about +5 | |

## How it was done

`python sim/weight/chosen/weights.py` reads `items.yaml`, where every kilogram stands once, and writes `results.txt` and `control.csv`. Each item varies on its own; one common error of 3% (ASSUMED) moves everything but the frame. The sum of the likely weights, about 5,520 kg, is almost 90 kg below the middle, because most ranges reach further up than down. Tests: `tests/test_weight_chosen.py`.

**History:** `sim/weight/finalists/` holds the comparison with the bumper-pull as it stood when the owner chose, before the corrections above. The bumper-pull was then about 40 kg lighter in the middle.
