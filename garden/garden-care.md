# What a year of garden asks of two people

2026-12-25. For the garden with eleven crops that takes about 2.9 kWh a day ([smallest garden](smallest-garden.md)), no mushrooms. `python garden/garden_care.py`. **Minutes and amounts are ASSUMED unless a source is named; nobody has run this garden.**

**Result: about 38 minutes a day, 4.5 hours a week, for both together** (26 to 55). **About $2,220 a year and 43 kg of supplies,** for about 127 g of fresh food a day, 46 kg a year. **That needs an outside hookup every day of the year.** Off the grid the same house grows almost nothing, see the table. **It is a hobby with fresh food, not a way to save money.**

- **22 of the 38 minutes belong to the dosing machine, hygiene and records,** almost whatever the garden's size. One can go today, about four once alarms and logs are built: 38 becomes 35.
- **Seed, mats and plant food are not the dear part** (about $410), but pH probes and test liquids ($660), laboratory ($650) and acid ($250).
- **Nobody home: not allowed yet for more than a day.** Three safeguards are missing, see below. With them: 3 days easy, 7 with preparation, 14 only with a visitor every second day.

## What a kilogram of food costs

`python garden/care_cases.py`. No mushrooms, no top shelf. Power bought at $0.18 (ASSUMED) is in the last column. Equipment is not.

| | Food, g a day | kg a year | Minutes a day, now / after the cut | $ a year, without power | **Hours for a kg** | **$ for a kg** |
| --- | --- | --- | --- | --- | --- | --- |
| **Off the grid,** living normally | 9 (1 to 21) | 3 | 20 / 17 | 1,840 | **35** (Denver 17) | **534** (Denver 245) |
| **Off the grid,** lamps on until the battery is nearly empty | 30 (19 to 48) | 11 | 22 / 19 | 1,890 | **12** | **172** |
| **At a post,** eleven crops | 127 | 46 | 38 / 35 | 2,220 | **5.1** | **51** |
| **At a post,** full garden, 14 or more crops | 343 (309 to 369 by city) | 125 | 58 / 54 | 3,030 | **2.8** | **30** |
| At a post, trays of shoots only, no machine, no acid | 51 | 19 | 10 / – | 470 | **3.2** | **27** |
| **Off the grid, shoots only,** cooked, no laboratory | 10 (2 to 21) | 4 | 4 / – | 60 | **7.3** | **17** |
| **Off the grid, shoots only,** until the battery is nearly empty | 24 (18 to 32) | 9 | 6 / – | 110 | **4.3** | **13** |

- **Off the grid** means the smallest garden, six roof panels, average of five cities, and a hookup on the 121 to 197 days a year when the house itself cannot do without (SIMULATED by the house twin; the renewed household list says 187 to 272 without a garden, [household-power.md](../reports/gate-2/household-power.md), to be taken in with the next food run). Plant work and seed are counted only for food that really grows. The eight ground panels would give more, but may not be used yet.
- **There the garden is hardly worth its work:** machine, tests and laboratory cost nearly the same for 3 kg as for 46. **So for long stays off the grid there is a mode: shoots only,** loops and dosing machine at rest. By the house twin (SIMULATED, review still due) it gives about as much food as the garden above, for a quarter of the work and a twentieth of the money. The garden stays the one with eleven crops, at a post.
- **The acid of the full garden:** one bottle lasts 28 days in hard water instead of 16 as this page said before. Plan with that. Water from the dryers could make it about 80, only after a laboratory test for copper ([garden chemicals](../reports/gate-3/garden-chemicals.md)).
- **Every day, 5 minutes, not yet in the 59 minutes of the full garden: empty the dosing machine's can,** only when a strip shows pH 7 or more, then put in 120 g of dissolved baking soda ([how](../reports/gate-3/dosing-rejects.md)).

**The two gardens at a post, side by side** (a year, CALCULATED):

| | Eleven crops | Full garden |
| --- | --- | --- |
| Food | 127 g a day, 46 kg | 343 g a day, 125 kg |
| Supplies and laboratory | $2,220 | $3,030 |
| Bought power at $0.18 (ASSUMED) | 848 kWh, $150 | 4,060 kWh, $730 |
| **All together** | **$2,370** | **$3,760** |
| **For a kilogram** | **$51** | **$30** |

**The full garden's 343 g** are the count for [floor plan 5](../reports/gate-2/plan-5-food.md) (confirmed 2026-12-28 on the renewed household list, CALCULATED from ASSUMED yields): 4.11 m² of growing area, of it leaves 1.29, shoots 0.50, vines 1.55 and root trays 0.77; six roof panels, no mushrooms, 15% of leaves, herbs and shoots lost, the garden's air dried by climate units and fresh-air exchanger together. With yields a third lower or 40% higher it is roughly 230 to 480 (scaled by hand from the older count).

| Power beyond the sun | Food, g a day |
| --- | --- |
| Hookup carries the whole house, full garden | **343** |
| The same, part of the garden | **202** |
| Hookup, only 12 / 4 kWh a day set aside for the garden | **202 / 160** |
| Hookup, none set aside for the garden | **0** |

House and full garden together take about 8,200 kWh a year from the post, about 4,850 of it for the garden (two models, a rough difference). The money above was counted with 4,060. **In the last row beds die after more than four dark days in a row.** For a house that is always off the grid, the twin's figures above count.

- Minutes and supplies of the full garden were counted for 5.28 m². They stay as they are, so they are on the careful side.

## Why 127 g here and 343 in the full garden

`python garden/why_less.py`, CALCULATED, one step after the other. The full garden in this table is the food study's older mix, on more shelves than now and before losses; floor plan 5 gives 343 after losses:

| Step | g a day |
| --- | --- |
| Full garden, months when all of it runs, no mushrooms | 435 |
| **On 1.48 m² in place of 4.84 m²** (cucumber and tomato 0.35 for 1.77, shelves 0.80 for 2.18, no potato trays, shoots 0.33 for 0.48) | **159** |
| Leaves get 12 mol of light a day in place of 16 | 132 |
| 15% of leaves, herbs and shoots lost | 116 |
| Other choice of crops: more shoots, less potato | 127 |

- **Area is nearly all of it.** Before losses the two gardens are close for each m²: 92 g here, 90 g there.
- **One rule from now on: 15% of leaves, herbs and shoots are lost, everywhere** (coordinator and food study, 2026-12-25).

## From a post to two weeks off the grid

**The lasting plants should live, the harvest stops, and about 5 kg of food are lost: as much as five weeks give.** If the vines die, about 6 kg. It is still to be tried; days and weeks are ASSUMED, water CALCULATED.

The day before leaving, pick everything that is ripe: all shoots, the whole shelf of radish, carrot and beet, the lettuce that is big enough. Cut chard, basil and green onions back to their hearts, and take the fruit and the upper half of cucumber and tomato. For the drive the tanks are pumped low and the roots stay wet, as on every [moving day](moving-day.md). **The dosing machine then stays off and no acid is aboard ([why](../reports/gate-3/acid-in-frost.md)) until the house is back at a post.** At the new place each of the two tanks gets 5 L of plain water by hand, filtered and through the UV lamp, or boiled and cooled. In so little light that lasts the leaves about a month and the vines 19 days; in heat half of that, so the vines get 5 L more after a week. Twice a week somebody measures strength and pH with the hand meters and thins with plain water above 2.5 mS/cm. **The pumps never stop:** without flow, leaves last about 24 hours and vines 12. The leaves stand together on the lowest high shelf under dim lamps, about 0.3 kWh a day with the pump. One day without any lamp does no harm; two to four days of dim light are what we counted on so far, so two weeks of it are a guess. The vines get no lamps and live on the garden window; they drop flowers and small fruit, and in a dark northern winter they may die. The roots' shelf stays empty. A whole low shelf of shoots gives 51 g a day for another 0.5 kWh, but only if the battery can spare that about nine days running. **In frost or great heat the plants need the climate machine; if the battery cannot carry it, they are lost in a day or two, and people's needs come first.** Back at a post, a new bottle of acid is fetched, the eye rinse is filled and tried before it is opened, the machine rinses itself, and the lamps come up over three or four days. **Water that stood warm for two weeks is not trusted: drain, scrub and refill both loops first, cook everything from them until three monthly tests are clean again** ([food safety](food-safety.md)). Shoots are back after 10 days, cut leaves after two to three weeks, fruit after about five, lettuce and most roots after seven. New tomatoes would take three months.

- **Moving every few weeks between a post and a wild place, the garden hardly ever bears in full.** Then grow shoots and cut leaves only.

## Cutting the 22 minutes

| | Now, a day | After | What changes, and why it may |
| --- | --- | --- | --- |
| Order and fetch | 1.0 | 0.3 | **Today.** Four times a year, but each acid bottle when it is needed. The full garden saves nothing here |
| Laboratory samples | 1.0 | 0.7 | **Today,** the same samples on four dates, from the second year on |
| Look round | 5.0 | 3.0 | **Later.** Alarms watch flow, level and floor water, people look at leaves and lamps. First the alarms must be built and tested |
| Wipe, write down | 3.6 | 2.8 | **Later.** Machine and lamps write their own logs, once they do. Wiping stays weekly |

- **Never cut:** scrubbing the loops, the machine's monthly calibration and safety test, the monthly check of the hand meters, the weekly look at the probes (15 minutes, dosing report), scalding the shoot trays, washed hands. In the log always: each batch with seed lot, dates, grams, who and what was thrown away, and each cleaning, meter check and alarm.
- **The eye rinse stays at new water every week.** A preserver might stretch that and save a minute, but the rule is not ours to change and no maker has said yes for our bag.
- **The first year needs more laboratory:** water of both loops every month for half a year, about $320 and four trips more. Food from the loops is cooked until three **monthly** tests in a row are clean.
- **The big saving is not in this list** but in having no loops and no machine: shoots alone take 10 minutes.

## Time

| When | What | Minutes each time | A day, on average |
| --- | --- | --- | --- |
| Every day | Look round: lights, water, floor, leaves | 5 | 5.0 |
| | Pick, wash, tie up, take out dead leaves | 6 | 6.0 |
| | Water the shelf of roots and the shoots by hand | 4 | 4.0 |
| Every 4 to 5 days | Cut a tray of shoots, wash and scald it, sow the next | 15 | 3.4 |
| Every week | Sow, move and thin young plants | 20 | 2.8 |
| | Wipe trays and glass, write down the harvest | 25 | 3.6 |
| | Try the pH probes in a second maker's liquids | 15 | 2.1 |
| | Refill the eye rinse bag and try it | 10 | 1.4 |
| Every 3 weeks | Empty, scrub and refill one of the two water loops | 70 | 3.3 |
| Every month | Machine: calibrate probe by probe, safety test in one piece, clean; never more than 15 minutes at a time beside it ([where to stand](../reports/gate-3/dosing-rejects.md)) | 90 | 3.0 |
| | Order and fetch things, check the hand meters | 45 | 1.5 |
| Every 6 weeks | Refill plant food or change the acid; samples for the laboratory | 30; 45 | 1.6 |
| Once a year | New probes and pump tubes | 240 | 0.7 |

- **Compare:** the brief says about 30 minutes a day. The food study counts 4 to 6 minutes for each m², here 9 a day, for the plants alone; this list has 16 for them. The smaller a garden, the more each plant costs.
- **A move adds about 2 hours** ([moving day](moving-day.md)), four moves about 1.3 minutes a day.
- **Needs the table put away:** every harvest from the high shelf.
- **Acid work:** never alone in the house, and only with the eye rinse filled and tried first ([rules](../reports/gate-3/chemicals-on-the-road.md), on `main`).

## Supplies for a year

| | kg | About $ | Price |
| --- | --- | --- | --- |
| Pea seed for shoots | 6.2 | 46 | SOURCED, [25 lb for $85.09](https://trueleafmarket.com/products/pea-sprouting-green-organic) |
| Radish seed for shoots | 1.7 | 43 | ASSUMED |
| Seed for the other nine crops | 0.1 | 45 | ASSUMED |
| Mats for shoots, plugs for young plants | 5 | 110 | ASSUMED |
| Plant food salts | 3.4 | 170 | small bags [from $22 to $32](https://www.greenwaybiotech.com/collections/hydroponics-nutrients/fertilizer), SOURCED but for one |
| **Acid, 1 N, ready made: about 2.5 to 2.8 L used, four bottles of 1 L** | 4.4 | 253 | SOURCED, [$63.17 a litre](https://www.laballey.com/products/sulfuric-acid-1n-solution) |
| Potassium bicarbonate | 0.3 | 10 | ASSUMED |
| Test liquids of two makers | 5.5 | 244 | SOURCED, [pH $25](https://www.humboldtmfg.com/buffer-solution.html), [salt $22](https://hannainst.com/hi7031l.html) a half litre |
| Peroxide cleaner, 3% | 14.5 | 30 | ASSUMED |
| Three pH probes, yearly by the machine's guide | 0.6 | 417 | SOURCED, its parts list |
| Pump tubes, strainers, filter mats | 0.5 | 130 | ASSUMED |
| Lamps and a pump, put aside | 0.3 | 32 | ASSUMED |
| Gloves, goggles, brushes | 1 | 40 | ASSUMED |
| **Together** | **about 43** | **about 1,570** | |
| Laboratory: lettuce twice a year; water of the leaf loop and of the sun wall's loop, four times each | | 652 | 106 for a lettuce sample SOURCED, shipping and water tests ASSUMED. No test of shoots: they are always cooked |

- **Power on top:** 2.9 kWh a day is about 1,060 kWh a year; about 850 of it is bought at a post, $150 (twin, five cities).
- **Acid in one-litre bottles is dear because of our own rule.** Four litres in one jug cost $64, as much as one, but no more than 1 L may be aboard. 0.8 L of each bottle can be used. **Still to be solved:** a coupler that fits a bought bottle, and where the rest goes.
- **The first year costs more:** a hand meter, pots and brushes are not in it.

## Where it is kept

The house has no spare storage. **What leaves with the mushrooms makes the room:** the straw's 30 L in the cleaning cupboard and, in the plan's third box, 400 x 550 x 800 mm under the power bay.

| What | For how long | Litres | Place |
| --- | --- | --- | --- |
| Seed, mats, plugs, pots, scissors | 3 months | about 30 | Cleaning cupboard, where 20 L are already booked for it. Dry, closed tins against mice and damp |
| Spare pump, tubes, strainers, gloves, meters | a year | about 10 | Entrance cupboard, middle shelf, the 10 L booked for filters (DEC-084) |
| Dry salts | 3 months, 0.9 kg | 2 | **Outside box, own tub.** Two of them feed a fire: never with seed, straw, paper, oil |
| Bicarbonate | 3 months | 1 | Outside box, another tub |
| Test liquids | 3 months | 2 | Indoors, away from food: they must not freeze |
| Acid | one bottle, in the machine; **no reserve,** the handbook allows 1 L aboard | 1 | On the road: none aboard. When away: outside box, its own tub, nothing else in it |
| Peroxide, 3% | 1 L at a time | 1 | Cleaning cupboard, on its own tray, away from acid and salts |

- **The outside box:** three sealed tubs in one box under the front end, peroxide indoors; proposed to the layout thread, sizes and distances in [garden chemicals](../reports/gate-3/garden-chemicals.md).
- About 10 kg at a time in place of the 43. In frost the test liquids belong indoors.

## Nobody at home

**The dosing machine is off and its tap shut whenever the house is empty for more than a day. The loop pumps and lamps have to go on, and that is not safe to leave alone yet.** First needed:

1. **Water on the floor stops the loop pumps too.** Today the floor sensor stops only the feed. The three tanks of the full garden hold about 110 L, the tray 45. **No loop runs before that is wired and tested** ([wiring rule](../reports/gate-3/garden-open-points.md)).
2. **A stopped pump switches the lamps off by itself.** Then leaves have about 24 hours and vines 12, in heat half; with lamps on less than half of that.
3. **Alarms work with the dosing machine off and reach a phone,** and somebody nearby has a key. The shelf lamps, our own build, have passed their tests.

**How long the water lasts, lamps as usual, days** (CALCULATED from 0.17 L for each mole of light, which may be 0.10 to 0.20):

| | Normal | In heat, twice the drinking |
| --- | --- | --- |
| Loops as they happen to stand (23 L at worst) | leaves 17, vines 15 | 8 and 8 |
| Loops scrubbed and refilled just before (41 L, takes two days) | 36 and 31 | 18 and 15 |
| Roots' shelf without a loop, 10 mm of water in the pan | 5; lamps off 14 | 3; lamps off 7 |
| Shoots | 1 to 2 | 1 |

| | 3 days | 7 days | 14 days |
| --- | --- | --- | --- |
| Before (minutes) | 20 | 60 | 180, over two days |
| Loops | as they are | refill in heat | scrub and refill |
| Shoots | eat them | eat them | eat them |
| Roots' shelf | water in the pan; in heat lamps off | harvest it, or lamps off | harvest it |
| Leaves, cucumber, tomato | nothing | pick all, lamps lower | pick hard, cut back, lamps to a third |
| Acid | stays, machine off | bottle closed, into its own box, eye rinse ready | the same |
| **What you lose** | 2 to 3 days of shoots | a week of shoots, some cucumbers | two weeks of harvest, 10 days more without shoots, perhaps the vines |
| On return (minutes) | 20 | 60 | 180, with measuring and a loop change |

- **A visitor, 20 minutes, every second day:** look, water the shelves by hand, pick. Washed hands, nobody who is ill. **What comes from the loops is cooked** until three monthly tests in a row are clean, radish, beet and carrot always. Never touches acid or machine.
- **In frost or heat do not leave the garden on battery alone:** without the climate machine the plants are lost in a day or two (ASSUMED).
- **If a pump stood still for a day,** scrub the loop and throw slimy or wetted leaves away; cook the rest until three monthly tests in a row are clean. What lay in warm water goes out. Do not taste it.
- **Longer than two weeks:** empty and scrub the loops, start again. Shoots after 10 days, lettuce after seven weeks, tomatoes after three to four months.

## Still to be shown

- Every minute in this list. **The grow trial is the place to time them:** a clock beside the garden costs nothing.
- Whether plants, pumps and mats behave for 14 days as calculated, and whether the vines come back after a cut.
- The machine's peroxide amount, the life of its probes and tubes, a coupler for bought acid bottles.
- **Checked** by separate reviewers: six findings on the page, eight on the cost table and the cuts, four on the two weeks off the grid, all acted on; the corrections and the comparison with food's page still need a second review.
