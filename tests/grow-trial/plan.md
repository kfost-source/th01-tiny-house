# Grow trial: plan

**Overtaken in part, 25 December 2026:** yearly food totals on this page (such as 629, 620, 409 or 324 g a day) come from the food study's older model, with no loss of leaves. Newest figures: [garden care](../../garden/garden-care.md).

**Status: planned. Nothing has been bought or started. It starts only when the owner says so.**

**Question (SYS-013, SYS-014, brief 6.5):** do the crops that carry the food plan give what the crop model says, for each mole of light? Every yield in this project is ASSUMED. This trial replaces the most important ones with MEASURED numbers.

**In short:** one rack in a spare room, then a vine bay beside it.

| | Stage 1 | Stages 1 and 2 |
| --- | --- | --- |
| Crops | Lettuce, chard, basil, pea and radish shoots | Also mini cucumber, dwarf tomato, potato |
| Share of the plant harvest it tests | 64% | 93% |
| Time | 9 weeks | 18 weeks |
| Floor and height | 1.3 x 0.6 m, 1.9 m high, and room to stand | Also 1.6 x 0.7 m |
| Electricity | 1.6 kWh/day, about 100 kWh, 19 USD | 3.8 kWh/day, about 480 kWh, 87 USD |
| Water given off into the room | 1.9 L/day | 4.7 L/day |
| Work, ASSUMED | 15 minutes a day | 25 minutes a day |
| **Price with 12% for tax and shipping** | **about 1,570 USD** | **about 2,130 USD** |

**Recommendation: stage 1 if the budget allows, else the smallest version below.** Stage 1 comes before stage 2 in any case. It answers most for the least, and shows whether the routine works before the vines are added. The older note guessed 400 to 900 USD; real prices are higher, mainly for the light sensor (469 USD) and the pH meter (225 USD). Without the sensor grams per mole cannot be measured, only guessed to about 25% from the lamp's data sheet (ASSUMED). It is used again in the house for VT-15. Borrowing one saves the money.

Prices line by line, SOURCED or ASSUMED: [shopping.csv](shopping.csv). About half of the lines are still to be looked up; expect the total to be off by 20%.

## The smallest useful version, about 480 USD

One lamp over 0.53 m² on a table: 9 lettuce plants in turn, 4 chard and one tray of pea shoots, for 9 weeks. Prices: [shopping-small.csv](shopping-small.csv), 431 USD and 12% for tax and shipping; seven of the twelve prices are guesses, so expect 400 to 600. Electricity 61 kWh, 11 USD. It needs a table, a kitchen scale that shows 1 g and a room that is not a bedroom. All safety rules below hold.

**What is left out against stage 1:** the plant light sensor (469 USD), the pH meter (225), the rack, the second lamp, basil and radish shoots. A lux meter and test drops take their place.

| It would show | It would not show |
| --- | --- |
| Whether lettuce, chard and pea shoots, 58% of the plant harvest, give a fair harvest at all: a yield under half of what is expected would stand out | **Whether yields are nearer low or expected.** For shoots low is only 22% under expected, and a lux meter under a grow lamp may be 20% off (ASSUMED) |
| Whether a pea tray gives more food than its seed: five trays, one sample of each dried in the oven and compared by dry weight | Cucumber, tomato and potato, 30% of the plant harvest, and mushrooms |
| Real minutes of work a day, real kWh, waste | The 33 minutes for the whole garden |
| How often a beginner loses a batch | Disease over months, a sealed garden, sun, the dosing machine |

Expected by week 9: lettuce 0.76 kg (0.49 to 1.09), chard 0.30 (0.19 to 0.42), pea shoots 1.4 (1.1 to 1.7).

**What to decide with it:** only whether the routine works and whether a crop fails badly. It does not set the harvest target. **A light sensor borrowed for one day at the start changes that:** then the lamp is known to about 5%, and low can be told from expected for lettuce and chard. If the trial grows into stage 1, the lux meter, drops and salt meter are lost, about 120 USD. Open a window or run a fan: 1.2 L of water a day goes into the room.

## What to expect

From `garden/crops.csv` unchanged, so the trial tests the same numbers the food plan rests on ([expected.csv](expected.csv), `python tests/grow-trial/size.py`).

| Crop | Bed, m² | Light, mol/m²/day | Hours | First picking, day | Expected g/day in the bed (low to high) | Picked by the stop, kg |
| --- | --- | --- | --- | --- | --- | --- |
| Lettuce | 0.25 | 14 | 16 | 44 | 29 (19 to 42) | 0.76 (0.49 to 1.09) at week 9 |
| Chard | 0.15 | 14 | 16 | 46 | 12 (8 to 17) | 0.30 (0.19 to 0.42) at week 9 |
| Basil | 0.10 | 14 | 16 | 39 | 7 (5 to 11) | 0.26 (0.17 to 0.37) at week 9 |
| Pea shoots, 2 trays | 0.26 | 11 | 16 | 9 | 51 (40 to 63) | 2.8 (2.2 to 3.5) at week 9 |
| Radish shoots, 1 tray | 0.13 | 11 | 16 | 9 | 26 (20 to 31) | 1.4 (1.1 to 1.7) at week 9 |
| Cucumber, 2 plants | 0.35 | 20 | 16 | 55 | 31 (21 to 44) | 2.8 (1.9 to 4.0) at week 18 |
| Dwarf tomato, 2 plants | 0.15 | 20 | 16 | 88 | 12 (8 to 15) | 0.9 (0.6 to 1.1) at week 18 |
| Potato, 3 plants on 3 cm of clay | 0.25 | 25 | 12 | 122 | 10 (7 to 13) | 1.1 (0.7 to 1.5), all at the end |

**Judge by the last column.** At week 9 chard still carries almost half of what it grew, basil a fifth, so dividing what was picked by all the light would make a good crop look bad.

## Safety first

- **Not in a bedroom.** 5 L of water a day goes into the air: a window or fan to outdoors, and stop if the room stays above 60% humidity for two days.
- **Earth-fault protected outlet,** drip loops in every cable, lamps and plugs above the water, a tray and a water alarm below. All lamps together draw under 450 W. Buy only lamps with a UL or ETL listing: none was seen on the pages read for the lamps in the list, so check first or take another make.
- **Goggles and gloves** for pH liquids and salts, out of reach of children and pets, never near bleach. Handle them only where a tap or shower for 15 minutes of rinsing is within 10 seconds' walk. The bottle in the list is only for the way there.
- **[Food-safety plan](../../garden/food-safety.md) applies.** Labels on potato and tomato plants. Sprouts are not part of the trial.
- **Eating the harvest:** cook the leaves, and all shoots until two batches in a row have come back clean from the laboratory (264 USD, optional, not in the price above), or do not eat them. Weigh first, eat later.
- **Mushrooms are not in stages 1 and 2.** They are 35% of the planned harvest, but no safe spore level is known. If the owner wants them tested, do it only in a shed or garage that nobody lives in, with the box vented outdoors and a fitted N95 mask: about 185 USD, 8 weeks, two bags of 1 kg of dry straw, expected 580 to 1,140 g a bag (the brief's range).

## Steps

1. **Day -7:** put up rack, lamps, tray, alarm. Run the lamps for a day. Measure light at 9 points of each bed at leaf height, set the lamps to the table above, write down lamp watts.
2. **Day 0:** sow lettuce, chard and basil in plugs; 3 lettuce and one spare, and the same again every 9 days. Sow two pea trays (150 g each) and one radish tray (42 g), covered for 3 days. Food for the leaves: 1.5 mS/cm, pH 5.8. Shoots: plain water.
3. **Day 18:** seedlings into the tub at 35 lettuce, 25 chard and 40 basil a square meter. The lettuce tub fills in thirds, on days 18, 27 and 36. Cover the empty holes.
4. **Day 9 to 11, then every 11 days:** cut, weigh, wash, sow the shoot trays again.
5. **From day 39:** cut leaves twice a week, three whole lettuce heads at 26 days in the tub, on days 44, 53 and 62, each time replaced by the next three.
6. **Week 9: stop and look.** Stage 1 result. Stage 2 goes on only if the routine held.
7. **Stage 2, day 0 of its own 18 weeks:** sow cucumber (move at day 24) and tomato (move at day 28), 2.0 mS/cm. Potato sprouts onto the clay at day 10, 12 hours of light, tubers in the dark.
8. **End:** dig the potatoes at 112 days on the clay, weigh everything, green tomatoes apart.

The leaf shelf runs on through stage 2, so lettuce gets nine or more batches. If stage 2 starts after week 9, the whole trial takes 27 weeks; both stages started together take 18.

## What to measure

| What | How often | With | Used for |
| --- | --- | --- | --- |
| Edible grams, and grams thrown away with the reason, each crop | Every picking | Scale 0.1 g | Yield, waste |
| Light at 9 points of each bed, at leaf height | Weekly, and after each lamp change | Light sensor | Grams per mole, the main result |
| Lamp hours and kWh | Daily, by itself | Timer, energy meter | Grams per kWh |
| Water added, water poured away, tub by tub | Each time | Scale or jug | Litres per mole: the model says 0.17 |
| Salt strength, pH, water temperature | Every second day | Meter | Recipe |
| Room temperature and humidity | Every 10 minutes | Logger | Explains odd weeks |
| Dry share of three samples of each crop | Once | Oven at 70 °C, scale | Checks the water content used in the model |
| Minutes of work, by task | Daily, first four weeks, then weekly | Clock | The 33 minutes a day of the plan |
| Seed used | Each tray | Scale | Is a pea tray more than its seed? |
| A photo from the same spot | Weekly | Phone | Record |

## How the result is judged

- **Main number:** edible grams picked by the stop, against the last column of the table above, scaled by the light really measured. For lettuce and shoots also grams per mole of each batch, on the area that batch filled. Cut and weigh the leaves still on chard and basil at the end, apart.
- **Lettuce and shoots:** mean of at least 3 batches (stage 1) with its 95% range. **Cucumber, tomato, potato:** two or three plants say whether the number is roughly right, not more.

| Outcome for a crop | Then |
| --- | --- |
| Inside low to high | The measured value and range replace the ASSUMED ones |
| Under the low value | Find out why (light, food, warmth, disease), repeat once. If it stays low, SYS-014's limit is set from the measured value |
| Over the high value | Weigh and measure light again before believing it |
| Water differs from 0.17 L per mole by over 20% | The climate study is run again: it moves drying more than any machine choice |
| Work over 40 minutes a day at house size | Fewer crops, or less area |

If lettuce, chard and shoots all come in at the low value, the plan's 620 g/day falls to about 540. If every crop and the mushrooms do, to about 430. That would settle the 800 g question before the house is built.

## What the trial cannot show

Road movement, a sealed garden with shared air, sun through the house's glass, three loops fed by the dosing machine, a whole year, long-term disease. Pepper, beans, strawberry, sweet potato, beet, radish, onion and kale are 7% of the plant harvest and stay ASSUMED.
