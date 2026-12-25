# Weight of the two trailers still compared, and what can come out

> 2026-12-25. Status: Concept. Decision: DEC-028, open until the trailer is chosen. Files: `sim/weight/finalists/`. Reviewed separately three times; the last corrections were not reviewed again. Nothing has been weighed.

**Question:** how heavy is the house on each trailer, against 12,500 lb (5,670 kg) with everything aboard, and how does it get the margin back? (SYS-001)

**Answer:** today **neither trailer meets the 10% rule, and neither is likely to meet the 7% asked for at the next gate.** The bumper-pull has a 4% chance of the 10% rule and 21% of the 7%, the shorter gooseneck 1% and 9%. The bumper-pull is lighter by about 104 kg, in about 8 of 10 draws. The long gooseneck of 8.6 m was dropped: about an even chance of being over the limit.

## Weights

All CALCULATED from mostly ASSUMED weights. "Middle" is the middle of 200,000 draws. It is about 115 kg above the likely weight, because surprises are mostly upward. **Judge by the middle.**

| | Likely, margin | Middle, margin | 10% rule | 7% | Under the limit |
| --- | --- | --- | --- | --- | --- |
| **Today** | | | | | |
| Bumper-pull, 8.0 m body, longer tongue | 5,313 kg, 6.3% | 5,425 kg, 4.3% | 4% | 21% | 90% |
| Gooseneck, 1.0 m shorter | 5,417, 4.5% | 5,535, 2.4% | 1% | 9% | 75% |
| **All food and light kept:** steps with little loss, 40 kg of belongings in the truck | | | | | |
| Bumper-pull | 5,236, 7.7% | 5,351, 5.6% | 9% | 34% | 95% |
| Gooseneck | 5,340, 5.8% | 5,461, 3.7% | 3% | 17% | 85% |
| **Also 1 m² less glass and four roof panels** | | | | | |
| Bumper-pull | 5,178, 8.7% | 5,293, 6.6% | 15% | 46% | 98% |
| Gooseneck | 5,282, 6.8% | 5,403, 4.7% | 6% | 26% | 91% |

- **Not in yet:** rail plates on the bumper-pull, 15 kg or more. Both chassis weights, 1,226 and 1,459 kg, are the trailer study's working figures, not reviewed.
- **The odds are probably a little hopeful.** They assume the sums are as likely too high as too low. So far they have only grown, by 2 to 4% in a day.

## On the truck

With all food and light kept. Hitch load, hitch, two people, spare wheel, house anchors and what moves in; people, hitch and carrier ASSUMED.

| | Usual | Worst: 5,670 kg at the highest hitch share |
| --- | --- | --- |
| Bumper-pull, 14 to 16% | 1,074 kg, 2,368 lb | 1,248 kg, 2,752 lb |
| Gooseneck, 19 to 25% | 1,371 kg, 3,022 lb | 1,774 kg, 3,910 lb |

The gooseneck's worst case is more than the 3,100 lb asked of the truck so far, and more than the example truck of `gooseneck.md`. The written hitch limit is still 21%; 25% is a proposal. The truck's rear axle and hitch have their own ratings.

## What can come out

**1. Little or no loss: 37 kg.** Real wire routes and shorter leads (21; about 5 of it costs reach for ground panels and shore cord), ground-panel anchors in the truck (8), empty diesel cans and their box in the truck (8). Chemicals emptied for the road would save 15 more. **That is not counted until a chemical-safety review says how they may travel.**

**2. Only the owner can decide,** most kilograms per loss first:

| Choice | kg | Given up |
| --- | --- | --- |
| 40 of 270 kg of belongings ride in the truck | 40 | Loading at every move, nothing while parked |
| Aluminium wheels | 16, an idea | Money, price not looked up; the load rating must match |
| 1 m² less window glass, not the garden window, skylight or a way out | 30 | Some light and view |
| Four roof panels instead of six | 28 | About 49 g of food a day, 8%, and winter power |
| Shower curtain instead of door and frame | 10, an idea | Splashes and damp |
| No third mushroom box | 10 | About 80 g of food a day. **Keep it:** the cheapest food per kilogram |

**3. Ideas nobody has shown, not counted:** one cover for sun and cold per window (30), rear cross-member as the rear guard (15), no separate frame under the power bay (12), no stiffener at the step (15, gooseneck), thinner cross-members (12, bumper-pull), thinner floor skin under furniture (4 to 6).

**Not touched:** safety equipment, dosing machine, skylight, the eight ground panels, both climate units, battery packs. **No steel comes out of the gooseneck's frame:** its rails were below the strength asked for before any saving.

**What only moves:** 56 kg goes from the house to the truck in the set with all food and light. It is not saved for the trip as a whole.

## Rules that come with it

- **The everyday house anchors, straps and drive machine (46 kg) ride in the truck, packed last. They come out before the truck leaves.** The house is strapped every night and whenever it is left alone (`reports/gate-2/ground-anchors.md`, when merged).
- Empty diesel cans still hold vapour: upright, vented, never in the cab, never with the garden salts.
- The departure check reads the tank levels and the hitch load. Full tanks can break the limit.

## Mass control sheets

`control tongue.csv` and `control short.csv` give every item with owner, low, likely and high weight, how it is known, and what would settle it.

**Weigh or source first,** the same ten on both: 1 chassis, starting with the axle maker's sheet; 2 skins and foam, one square metre of finished panel; 3 inner walls, furniture and coatings; 4 trays, shelves and lamps; 5 plants and wet root media, one planted tray; 6 glue; 7 cables, fuses and boxes; 8 frames round openings; 9 hard points and sealant; 10 interior parts nobody has listed.

The chassis is the largest single item. One common error of 3% on all weights, ASSUMED, matters even more. Only a full CAD parts list and weighing real pieces make it smaller.

## How it was done

`python sim/weight/finalists/finalist_weights.py` takes each plan's parts list (`interior/short/`), adds the corrections of other studies by name and gives every kilogram to one item. Each item varies on its own, plus the common error. The same thing is equally heavy on both trailers; each chassis errs on its own. Tests: `tests/test_weight_finalists.py`.

`sim/weight/gooseneck/` holds the older sums for the long gooseneck, as a record.
