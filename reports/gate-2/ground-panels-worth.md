# Are the ground panels worth their price?

2026-12-25. Follows [ground-panels-wet.md](ground-panels-wet.md). SIMULATED and CALCULATED, nothing built, nothing bought. **The ban on connecting ground panels outdoors stays.**

**Answer: if any, four boards, not eight.** On the wet grass way four boards save about 80 days a year that need a hookup, eight about 100. Four cost about half and weigh about half. Two conditions: the bench test in the other report passes before any panel is bought, and the house has the weight to spare.

## Days that need a hookup, a year

No garden, 27 kWh of battery, six roof panels, all of electrical's savings built. Run by the whole-house simulation (the twin) with the hourly output worked out here.

| Ground boards, wet grass way | Denver | Minneapolis | Seattle | Phoenix | Atlanta | saved, mean | kg aboard | parts, $ |
|---|---|---|---|---|---|---|---|---|
| none (the only thing allowed today) | 117 | 175 | 183 | 117 | 150 | 0 | 0 | 0 |
| two | 75 | 140 | 151 | 21 | 53 | 60 | 51 | 2,100 to 3,400 |
| **four** | **54** | **122** | **129** | **3** | **27** | **81** | **98** | **3,800 to 5,300** |
| six | 44 | 111 | 109 | 1 | 17 | 92 | 145 | 5,400 to 7,300 |
| eight | 37 | 103 | 95 | 0 | 13 | 99 | 191 | 7,100 to 9,200 |

Days lived normally, with no saving at all, mean of the five cities: none 112, two 190, four 235, eight 277.

These days replace the older ones in ground-panels-wet.md: the twin now counts the smaller saving of the water valves, the home server and the bed fan.

- **Why four:** the first two boards save 60 days, the next two 21, the last four together 18. Over ten years (ASSUMED life, generous for flexible panels on grass) each day saved costs about $5 to 7 with the first four boards and $19 to 22 with the second four.
- **Why perhaps two:** if weight decides. Two boards bring three quarters of the days that four bring, but 45 fewer normal days.
- **Against today's plain set used only when dry** (140 kg, very roughly $3,500, **not allowed**, comparison only): that set saves 71, 19, 5, 101 and 33 days in the same order of cities, in an earlier run of the twin. Four boards on the wet grass way save 63, 53, 54, 114 and 123. So they win clearly in Minneapolis, Seattle and Atlanta, a little in Phoenix, and lose slightly in Denver.
- **A third less power in full sun costs few days.** Over the year it is about a fifth less energy, and most of that would come while the battery is full anyway.
- **Winter stays a hookup season in the north.** From November to February, Minneapolis and Seattle need a hookup on roughly 75 to 90 of 120 days with eight boards and 105 to 115 with four.

## Weight

- Against the house with the old 140 kg set left at home, which is our advice in [eight-loose-panels.md](eight-loose-panels.md), four boards **add 98 kg** and eight add 191. The 10% reserve asked of the weight is unmet even now, so weight must come out elsewhere first.
- Against the old set riding along, four boards take off about 42 kg and eight add 51.
- With the lighter Sunman panels four boards weigh 80 kg and save about 4 days fewer. No US seller or price was found.

## What the price holds

Four boards: eight Renogy 200 W panels $1,944 (price, volts and weight from a review page, not the maker), four converters $660, backs and leads about $480 (ASSUMED), box $675 to 2,250 (ASSUMED).

Not in it: the bench test (about $900), the protection for the 48 V side when the battery drops out and the controls that shed the converters (neither designed yet), an electrician, shipping, tax.

**Correction:** the other report first said $6,000 to 8,000 for eight. That left out leads and backs; with them it is $7,100 to 9,200.

## What could change it

| Four boards | hookup days saved, mean |
|---|---|
| as the small balance below has it | 72 |
| propped at 50 degrees instead of 30 | 74 |
| off whenever the air is under 0 °C | 68 |
| a fifth less sun: wind, late set-out, dirt | 64 |
| the last two together | 61 |

So count on 70 to 80 days in a good year and about 10 fewer with bad habits and weather. The twin finds only 0 to 3 days lost to the 0 °C rule. **Not counted:** snow, days too windy to set boards out, days nobody is home to do it, trees, a garden.

## How it was done

- `electronics/ground-panels/worth.py` works out each hour what one board brings: 16 A limit, warm cells, lead and converter losses, three years of weather. It is brought to the same 78% overall yield that the twin uses for today's panels.
- The twin ran it (`sim/twin/boards.py` on branch gate5/digital-twin, 9c7b5ce; days copied to `twin_boards.csv`). That run had no separate review. It used an hourly file with a small error, corrected since: boards dropped out in Phoenix on the hottest hours, 7% too little energy there over the year.
- The versions the twin did not run come from a small battery balance with nine numbers fitted to 15 older cases of the twin (`worth.md`). Typical miss 11 days, largest 24, taken off in proportion to the days won. Its answer for four boards came within 10 days of the twin's later run in every city.
- A separate reviewer fitted the balance again in twelve ways: four boards saved 65 to 74 days as a mean, eight 92 to 94, and the advice held each time. The review's 12 findings are worked in; this version still needs a second review.
