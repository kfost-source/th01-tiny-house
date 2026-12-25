# Weight of the chosen gooseneck

> 2026-12-25. Status: Concept, **not final.** The frame weight is provisional. Decisions: DEC-028, DEC-040. Files: `sim/weight/chosen/`. Nothing has been weighed. A separate reviewer checked the method and an earlier list; the newest changes are marked below.

**Question:** does the house with the 7.4 m gooseneck stay under 12,500 lb (5,670 kg) with everything aboard, and may it leave? (SYS-001, SAF-05)

**Answer:** with the owner's plan it is **really under the limit with about 79%** odds. The departure check stops it from 12,250 lb (5,557 kg) shown, because a scale can be wrong. **It passes the weight part of that check with about 56%.** For 95% about 280 kg are missing. The middle of the draws is 5,528 kg, 2.5% under the limit: neither the 7% of the next gate nor the 10% rule is met.

**What a "no" means:** the check stops a trip, not the project. The finished house is weighed, and then belongings are cut to fit. In 1 case in 20 more than about 280 kg must go, a little more than comes off without tools: [the order](#when-the-scale-says-no).

**What would help, with prices:** [the big levers](weight-levers.md).

## Odds

**After this run about 30 kg more were reported,** not reviewed, and a new battery was chosen whose weight is open: about 50% on the check instead of 56 (`waiting` in `sim/weight/chosen/items.yaml`).

CALCULATED from mostly ASSUMED weights, 200,000 draws. **They move by a few points with every correction: read them as rough.** All rows: `sim/weight/chosen/results.txt`.

| | Middle | Really under 12,500 lb | Passes 12,250 lb | Missing for 95% |
| --- | --- | --- | --- | --- |
| As designed, nothing taken out | 5,727 kg | 37% | 17% | 481 kg |
| **The owner's plan** | **5,528** | **79%** | **56%** | **281** |
| The same, frame 50 kg heavier | 5,578 | 70% | 45% | 331 |
| The same, frame 100 kg heavier | 5,628 | 59% | 35% | 382 |
| The same, spare wheel on the house | 5,572 | 71% | 47% | 325 |
| Owner's plan + wheels, cupboards, panel backing | 5,492 | 84% | 64% | 245 |
| + five guesses, 95 kg | 5,413 | 92% | 78% | 167 |
| Owner's plan, eight ground panels stay at home | 5,408 | 93% | 79% | 160 |

- **Not in the odds:** a full fire shield, the hitch share.
- **Fewer than 1 trip in 1,000** would leave while really too heavy. That holds for one weighing with a chance error of 2% in 19 of 20 (ASSUMED). A scale that always reads low, or weighing again until it passes, breaks it.

## The owner's plan (DEC-040)

- **120 of 270 kg of belongings ride in the truck,** with table, seats, cords, empty fuel cans and 20 L of drinking water.
- **The garden travels planted.** Its storage tanks are pumped down to 25 L, the channels stay full, the pumps run. About 49 kg of water. Not shown yet: that the pumps can draw from tanks that low.
- **All windows, six roof panels, six battery packs stay.**

## When the scale says no

**The house does not leave until a new weighing passes.** In this order, and weigh again after each step:

| | What | Up to |
| --- | --- | --- |
| 1 | **Look for water that should not be there:** waste, grey and caught-water tanks empty, drinking tank empty, garden storage tanks down to 25 L | Full garden tanks alone are 131 kg too much |
| 2 | **Belongings by the wheels,** in the aisle | about 50 kg |
| 3 | **Belongings from the front and the stairs** | about 50 |
| 4 | **Ground panels,** unplugged, only when dry, two people, about 14 kg each | 110 |
| 5 | Belongings from the kitchen and the rear, last | about 50 |
| 6 | The empty third mushroom box | 10 |

- **Together about 270 kg.** After that nothing comes out without tools, and the mass engineer decides.
- **Kitchen last,** because taking weight from behind the axles makes the hitch's share larger. By the reviewer's sums from a start of 19.8%: this order leaves about 20%, the kitchen first 20.9%.
- **The hitch must still read at least 18.8% of the weight and at most 1,225 kg** (provisional, reviewed; the frame that carries it is not proven).
- **Weigh near home first.** At a public scale nothing can be left behind.
- **Never:** fire extinguishers, alarms, escape ladders, eye rinse, first aid, entry steps, house anchors and straps, chocks, the 20 L of drinking water, the water around the roots, the battery, any part that holds the house together.
- **Not simply into the truck:** it has about 30 kg to spare by its rating, and by the loading plan no room.

## The truck

| | kg |
| --- | --- |
| Two people, hitch kit | 210 |
| Load by the loading plan, with the house's spare wheel and ten anchors | 441 |
| Hitch at its limit as shown, provisional | 1,225 |
| **Together** | **1,876 kg, 4,136 lb** |

**Wanted: a door sticker of at least 4,200 lb,** which leaves about 29 kg; six anchors instead of ten would free 8 to 23 more. **No truck is proven yet:** the best single-wheel example in `gooseneck.md` has 3,807 lb. Single rear wheels and a truck rated at most 13,500 lb keep truck and house within 26,000 lb of ratings (legal study, in review). Rear axle rating minus the weighed empty rear axle: at least 4,140 lb. The sticker on the truck itself counts.

## Rules that come with the weight

- **Belongings:** at most 135 kg at one end wall, nothing over the truck.
- **House anchors, straps and drive machine** come out first and go in last.
- **Eye rinse:** no acid box is opened on arrival before the rinse bag is filled and tried.
- **Truck bed:** tie-downs, rain cover, a check of the space when turning.
- **Departure check:** total, hitch load, tank levels.

## Largest open items

1. **Frame,** 1,583 kg (1,423 to 1,786), **not proven:** the foot of the neck riser does not hold yet. Its repair is guessed here at a few kilograms.
2. **Battery system,** 412 kg (385 to 445): six packs under the floor with the barrier of the fire study come to 412 to 442, carts to 410. Place open. The front wall under the neck is ruled out by the fire review.
3. **Spare wheel of the house,** 44 kg: in the truck bed by the loading plan, which uses up nearly all the truck's spare rating.
4. **Skins and foam,** 721 kg: weigh one square metre of finished panel.
5. **Night insulation:** the 32 kg of shutters are gone. Nobody has shown that blind and curtain replace them.
6. **Battery heating and stone guard,** 12 kg: perhaps 10 of it counted twice.

`control.csv` gives every item with owner, range, how it is known and what settles it, the least certain first.

## Reviewed, and not

- **A separate reviewer checked this three times:** sums and odds rebuild. They changed the hitch window, the order above, the spare wheel and several claims.
- **Checked a fourth time** with the last run and the page of big levers. Not reviewed: battery and garden front at source, and not the changes told after it.
- **The odds are probably a little hopeful.** Almost every round of corrections made the house heavier.

## How it was done

`python sim/weight/chosen/weights.py` reads `items.yaml`, where every kilogram stands once, and writes `results.txt` and `control.csv`. Each item varies on its own; one common error of 3% (ASSUMED) moves everything but the frame. The sum of the likely weights, about 5,440 kg, is almost 90 kg below the middle, because most ranges reach further up than down. Tests: `tests/test_weight_chosen.py`.

**History:** `sim/weight/finalists/` holds the comparison with the bumper-pull as it stood when the owner chose, before the corrections above. The bumper-pull was then about 40 kg lighter in the middle.
