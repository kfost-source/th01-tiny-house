# Food: three choices for the owner

**Draft of 2026-12-25, not ready for a decision.** Since it was written, the loose panels may not be connected outdoors on any surface until a way without danger from their voltage is shown. **So the base is now six roof panels only: column C.** Columns A and B hold only if such a way is found, and the recommendation below will be written anew. The method was checked by someone other than the author; the figures in the text were not yet.

**The question:** do the eight loose solar panels ride along, and how much should the house live on mushrooms? The brief asks for 800 g of fresh food a day and many crops.

**Plain answer first: in damp places the food depends on a hookup.** Six panels are fixed on the roof. Eight loose ones may lie on the ground only when it is dry. In Seattle, Minneapolis and Atlanta that is rarely the case, so there the loose panels bring little: 12 to 47 g a day with a hookup. **For a real garden in a damp city, stay where there is a hookup.** In Denver and Phoenix the loose panels make the garden run almost without one, if they may be used.

**Recommendation: choice B, and weigh the finished house.** The panels are loose. If the scale says too heavy, or the next stop is damp, leave them at home: that is choice C, with nothing to rebuild. The mushrooms can be left out at any time too.

| | A. Loose panels aboard, two batches of mushrooms | **B. Loose panels aboard, one batch** | C. Loose panels at home, one batch |
| --- | --- | --- | --- |
| **Food with shore power for the lamps, g/day, average** | **720** | **642** | **597** |
| Denver / Phoenix | 783 / 785 | 727 / 728 | 664 / 666 |
| Minneapolis / Seattle / Atlanta | 662 / 658 / 713 | 571 / 565 / 619 | 524 / 553 / 577 |
| **Food without it, g/day, average** | **482** | **387** | **216** |
| Denver / Phoenix | 671 / 732 | 592 / 658 | 244 / 228 |
| Minneapolis / Seattle / Atlanta | 347 / 321 / 338 | 240 / 215 / 231 | 199 / 206 / 201 |
| Four moves a year cost | 108 g/day | 54 g/day | 54 g/day |
| Share of mushrooms, with / without shore power | 31% / 46% | 17% / 28% | 18% / 51% |
| Kinds of food at a time, with shore power | 13 to 15 | 13 to 15 | 13 to 15 |
| Without it, dry cities / damp cities | 14 to 15 / 4 to 5 | 14 to 15 / 4 to 5 | 4 to 5 / 4 |
| **Weight against today's plan** | 0 | 10 kg less | **about 130 kg less** |
| Odds of staying under the weight limit (weight study) | 89% | about 89% | **97%** |
| What else it costs | Spores: no safe level is known for a home. Laying out eight panels | Spores, about half as many. Laying out eight panels | Spores as in B. In dry places a hookup is needed too |

**Power from outside, kWh a year,** for the whole house:

| | Denver | Phoenix | Minneapolis | Seattle | Atlanta |
| --- | --- | --- | --- | --- | --- |
| B, with shore power for the lamps | 1,810 | 1,200 | 4,840 | 4,810 | 4,660 |
| B, without: what the house lacks | 230 | 140 | 1,400 | 1,340 | 670 |
| C, with shore power for the lamps | 4,670 | 4,620 | 4,890 | 4,800 | 4,670 |
| C, without | 900 | 790 | 1,960 | 1,450 | 1,190 |

- **In damp cities the house itself needs a hookup in winter.** The choice is only whether the garden uses it too. The bigger garden adds about 3,400 to 4,000 kWh a year there (B), 9 to 11 a day. About half of that is the lamps themselves.
- **"Without" still holds a little lamp power:** the lamps drain the battery, and the house then draws more. That is about 150 kWh a year in Seattle and Minneapolis.
- **Losing the hookup starves a garden sized for it:** it has to be cut back to a few kinds. At 0.18 USD per kWh (ASSUMED) it is about 620 to 720 USD a year.
- **An ordinary 15 A plug carries it, with a working battery and inverters.** The worst month averages up to 17 kWh a day; single days reach 24 to 30, which is 17 to 21 hours at 1.44 kW. The check found no shortage hour by hour in 13 cases; cooking peaks within an hour were not looked at.
- **Less power also helps.** B with at most 4 kWh a day extra gives 503 g on average, about 350 to 390 in the damp cities, for 1,600 to 2,500 kWh a year there.
- **No mushrooms at all:** 535 g with shore power and 280 without (loose panels aboard), 492 and 109 (at home). In damp cities without a hookup, about 90 to 130.
- **None of them reaches the 800 of the brief.** With shore power, all three stay above 450 in every city as a yearly average, four moves included (tightest: B 511 in Seattle, C 470 in Minneapolis). Without it, A and B do so only in Denver and Phoenix, C nowhere.
- Garden work is 34 minutes a day in every choice.

## How sure is this?

CALCULATED from ASSUMED yields, hour by hour over three years of weather in five cities: `garden/shore_power_food.py`, results in `garden/shore_power_food.csv`. Nothing has been grown.

- **Yields may be a third lower or 40% higher** for the plants.
- How often the ground is dry comes month by month from the electrical study (`garden/ground_dry_share.csv`; wet means 85% humidity overnight, ASSUMED). Its own review is still running.
- With shore power, each month plans up to 12 kWh a day more than the sun gives. Without it, a month that cannot run the full garden grows a few kinds only.
- The 120 kg for the loose panels and the odds of 89 and 97% come from the weight study, not from this one. One batch of mushrooms less is 10 kg, ASSUMED.
- "Kinds of food" counts what grows at the same time, on average over the year.
