# Heat, moisture and water in one model

**Question (SYS-004, gaps C-06 to C-11 and C-21):** can the house stay between 40 and 60% humidity all year, summer included, and stop losing the plants' water, and what does that cost in electricity?
**Answer:** probably yes, with a closed garden box that has its own drying machine. Humidity stays in the band for 95 to 99% of hours in all five cities, **but only if walls and furniture soak up moisture as assumed**. If they soak up a third of that, the best controls tried here give 91 to 98%, and 95% is asked. The plants' water comes back, yet **one 200 L fill lasts about 3.3 days instead of 2.8**, because showers and sinks now use most of it. **Electricity, not humidity, limits the garden**: full growing all year needs 25 to 30 kWh/day, and the sun gives 17 to 26. CALCULATED from ASSUMED crops and equipment, about ±25% on climate electricity.

All results are for the owner's choices, unless a line says otherwise: a finished body width of 2,420 mm (DEC-004, branch `compliance/legal-path`), and a 2 m² skylight with five roof panels (DEC-006). They assume the 6 m² garden still fits at that width, which the layout must show.

## What to build

1. A closed, glazed garden with its own air loop, held at 70% humidity and about 22 °C. About 15 L/s of air is swapped with the room, so the plants get carbon dioxide, with a sensor for it.
2. A plain dehumidifier in that loop, whose waste heat warms garden and room, and a mini-split heat pump with a second coil in the loop, which sends heat outside. Cool weather leans on the first, warm weather on the second, and most days use both.
3. Fresh air through an exchanger that recovers moisture as well as heat. Without it only 88 to 91% of hours pass in the three cities tried.
4. A damper that can blow garden air outdoors when the house has heat to spare.
5. Extraction at the shower and stove.
6. A closed tank for the caught water, about 25 L, feeding the dosing machine. That machine needs 5 L/min and the coils give about 2 L an hour.

Decision: [DEC-007](../../decisions/DEC-007.md).

## Ways to dry the house, full growing, average of five cities

| Option | Water caught, L/day | Whole house, kWh/day | Days on 200 L | Hours at 40 to 60%, worst city |
| --- | --- | --- | --- | --- |
| A. Vent garden air, plain dehumidifier for the rest (the brief) | 6.9 | 24.8 | 2.8 | 98% |
| B. Closed garden, plain dehumidifier, separate cooling | 14.9 | 28.4 | 3.2 | 97% |
| C. Closed garden, one special heat pump with heat recovery at the coil | 18.0 | 26.0 | 3.3 | 98% |
| D. As C, plus a plate cooled by outdoor air | 17.9 | 25.9 | 3.3 | 98% |
| E. As C, but venting through a heat recovery core | 8.6 | 24.0 | 2.9 | 98% |
| **F. Closed garden, two catalog machines, damper shut** | **18.1** | **27.7** | **3.3** | **98%** |
| **G. The same with the damper in use** | **11.8** | **25.6** | **3.0** | **98%** |

- Every option passes on humidity. **The choice is water against electricity**: closing the garden costs about 2.9 kWh/day more than the brief's way and saves about 11 L/day.
- **The damper lets the house choose each day.** Using it saves about 2.1 kWh/day and costs about 6 L on average. It helps most in Phoenix (3.7 kWh) and Denver (3.0), and does almost nothing in humid summers (0.2 in Atlanta in July).
- D is dropped: its fan uses nearly all it saves.
- A small air-to-air core ahead of the mini-split coil could bring F close to C, up to 1.7 kWh/day better. Not counted here; it is the next thing to test.

## Month by month: how much garden the sun can power

Highest growing level whose average day is covered by 5.6 kW of panels. "Rest" means only shelves and microgreens grow.

| City | Full, damper shut | Full, only with the damper in use | Rest | Winter mode | Winter mode and still short, kWh/day |
| --- | --- | --- | --- | --- | --- |
| Denver | Mar to May, Oct | Feb, Jun to Sep | Nov to Jan | | |
| Phoenix | Mar, Apr | Jan, Feb, May, Oct, Nov | Jun to Sep, Dec | | |
| Seattle | | Jul | Mar (damper in use), Apr to Jun, Aug, Sep | Oct | Nov 2.4, Dec 5.2, Jan 3.2, Feb 0.9 |
| Minneapolis | | | Mar to Oct | Nov, Feb | Dec 6.4, Jan 4.7 |
| Atlanta | | | all year | | |

Month averages hide dark weeks, so real life is somewhat worse. The crop plan reaches more in some months because it may plant any area between these steps.

## Humidity if the garden follows that plan

Share of hours at 40 to 60%, by city.

| | Atlanta | Denver | Minneapolis | Phoenix | Seattle |
| --- | --- | --- | --- | --- | --- |
| Room stores 6 times the moisture of its air (ASSUMED) | 96% | 99% | 95% | 96% | 97% |
| Room stores only 2 times | **80%** | **92%** | **83%** | **92%** | **87%** |
| The same, 70% of shower and stove steam extracted, drying to 50% | **93%** | **94%** | **91%** | **93%** | 98% |

In the last row the misses are mostly winter air that is too dry, except in Atlanta. In that row humidity passed 65% for only one hour in three years.

## The hardest month, Atlanta in July, full growing

| | Per day |
| --- | --- |
| Water from plants / people, showers and cooking | 18.8 / 4.0 L |
| Water the machines remove | 27.5 L, the rest comes in with outdoor air |
| Lamps, drying, cooling, coil fan | 10.7, 9.4, 4.2, 1.0 kWh |
| Whole house against sun | 35.5 against 22.9 kWh, **12.6 short** |
| With vines and root crops resting, June to August | 20.6 against 22.9 kWh, covered |

**Machine size.** Unlimited machines would remove 32 L on the worst day and 2.1 L in a busy hour. If plants give off the high end of water, that is 35 L and 2.4 L. The brief's 28 L/day is too small. **Plan for 36 L/day and 2.4 L an hour.** The mini-split should give 3.5 kW at the coil:

| Coil cooling | Phoenix, hours in band / above 26 °C | Atlanta, hours in band / above 26 °C |
| --- | --- | --- |
| 2.0 kW | 92% / 31% | 96% / 23% |
| 2.8 kW (used in the tables above) | 98% / 11% | 98% / 1% |
| **3.5 kW** | 98% / 0.4% | 98% / 0% |

## Water and tanks, no greywater reuse

| | L/day | Tank | Days |
| --- | --- | --- | --- |
| Fresh water, damper shut / in use | 60 / 66 | 200 L | 3.3 / 3.0 |
| Shower and basin waste | 32 | 120 L | 3.75 |
| Toilet, kitchen, cleaning, dosing machine rinse, and what people drink | 22 | 60 L | **2.7** |

**The 60 L waste tank fills first.** It should hold about 75 to 80 L. The 120 L tank is then plain storage, since reuse is assumed forbidden. Each extra day would need about 60 L more fresh water and 54 L more waste storage. Old nutrient solution that must be thrown away is not counted.

In humid months the coils catch more than the plants drink, up to 8 L/day in Atlanta. It could flush the toilet and clean floors, but the rules are UNREAD. If it had to go into the waste tank, that tank would fill in about 2 days.

**Caught water is not clean.** An [EPA summary](https://www.epa.gov/system/files/documents/2026-06/completed-wrap-action-4.5-summary.pdf) of tests on 13 air handlers warns of microbes and metals in untreated coil water. It needs coated or stainless coils, a filter, ultraviolet light, a closed tank that is never left standing, and lab tests before it feeds edible plants. Never to a drinking tap.

## Wet glass and frames inside the garden (SYS-005)

The brief checks only the room. Garden air at 22 °C and 70% has a dew point of 16.3 °C, against 11.6 °C in the room.

| Highest heat-loss value that stays dry, W/m²K | -10 °C outside | -20 °C | -30 °C |
| --- | --- | --- | --- |
| Garden at 70%, air moving over the glass | 1.4 | 1.05 | 0.85 |
| Garden at 70%, corners and behind leaves | 0.7 | 0.55 | 0.45 |
| Garden at 55%, corners and behind leaves | 1.2 | 0.9 | 0.75 |

So the 0.9 glass stays dry only in the open, and only down to about -27 °C. Frames and corners will get wet. **The garden needs drip gutters that return the water, air moving over the glass, and drier air (about 55%) in deep cold.** The corner value is common practice quoted from memory, UNREAD.

## If a machine stops

- **Mini-split lost in July:** the room averages 34 °C in Atlanta and peaks near 41 °C (Phoenix 41 and 50 °C) with windows kept shut by the humidity rule. Switching the lamps off barely helps. This is a danger to people and pets (HZ-14). The control must raise an alarm, open windows and vents, and drop the humidity rule.
- **Dehumidifier lost:** the mini-split still dries, but the garden gets cold unless it is heated.
- **Both lost:** garden air is soaked within minutes. Lamps off, damper open.
- **The damper must not simply fail open.** At -20 °C full flow could bring the garden near 2 °C. It needs a freeze lock.

## If the garden grows later

The owner keeps the large dosing machine to leave room for more plants (DEC-002). **Water and humidity do not stand in the way; electricity does.** One more square meter of shelves at 14 mol/day gives off about 2.4 L/day, nearly all of it caught, and needs about 2.5 kWh/day for lamps and drying. Two more, the crop plan's way to 800 g/day, need about 5 kWh/day. With 28% more light and plant water, humidity still passed in the three cities tried, but Atlanta's room was above 26 °C for just over half of July with the 2.8 kW machine.

## Body width and length

At the 2,550 mm first drawn, with the same skylight, climate electricity is 8.4 instead of 8.3 kWh/day and humidity differs by at most 0.3 points. **The narrower body costs nothing in heat, humidity or water.** An overall length of 8.5 or 8.6 m comes from the tongue, not the body, and changes nothing here.

## Main inputs

| Input | Value | Label |
| --- | --- | --- |
| Weather | NASA POWER hourly, 2023 to 2025 | SOURCED |
| Water given off by plants | 0.17 L per mole of light, run also at 0.10 and 0.20 | ASSUMED. [Carotti 2023](https://cris.unibo.it/retrieve/c6910fbc-415e-431f-88d6-5d74c9a2e6f6/Carotti%20et%20al%202023.pdf) used 67 and 33.5 L/m² for a lettuce crop, which over 30 days at 11.5 mol/day is 0.19 and 0.10 |
| Dehumidifier | 2.6 L/kWh at 26.7 °C and 60%, 1.96 at 18.3 °C; 33 L/day; 25 kg | SOURCED, [Santa Fe Compact70](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/Santa-Fe-4044110-Submittal-Sheet.pdf). F and G use an equal formula within 10% |
| Mini-split | 2.8 kW at the coil, 45% of the ideal efficiency, less capacity above 35 °C | ASSUMED |
| Fresh air | 15 L/s, recovers 75% of heat and 50% of moisture | ASSUMED |
| Heat loss of roof, walls, floor | 0.27, 0.29, 0.29 W/m²K | CALCULATED by the wall study, branch `gate1/wall-core` |
| Garden box | swaps 15 L/s with the room, 40 W/K through its glass | ASSUMED |

All others are in `sim/moisture/house.py` and `results.json`.

## Method

`sim/moisture/house.py` follows a room and a closed garden in 5-minute steps through three years of hourly weather, five cities, seven options. Sun on the crops comes from the daylight study, panel output from the roof study. `run_all.py` writes all tables in under a minute. `energyplus_check.py` repeats the building part in EnergyPlus 25.2. OpenModelica, named in the work plan, was not used: minute-by-minute control comes later.

## Checks

| Check | Result |
| --- | --- |
| Reviewer's own sum, Atlanta in July | 27.5 L/day against 27.5 here; 33.8 kWh/day against 34.6 at 2,550 mm, before the coil fan was added |
| Reviewer's own sum, Minneapolis in January | 17.6 L/day against 17.0 at 2,550 mm, before the corrections |
| EnergyPlus, three cities, both widths, one year | Yearly: water within 7%, sun through the glass within 10%, heating and cooling within 1.0 kWh/day. Single months differ by up to 16%, **27%** and 1.9 kWh/day. The 27% is just over our 25% limit, in a summer month where this model lets in more sun, so it leans to the hot side |
| Water in against water out over three years | Closes within 0.004% |
| 1-minute steps instead of 5 | Electricity changes under 0.1% |
| Plants giving off 0.10 or 0.20 L/mol | Climate electricity in Atlanta 6.1 or 10.8 instead of 9.5 kWh/day |
| Heat pump 20% worse | 1.2 to 2.1 kWh/day more |

The EnergyPlus run tests only the shell, glass, outdoor air and moisture balance, on option C with heat recovery and windows switched off. It does not test the crops, machine efficiencies or controls.

**Independent review:** 12 findings, all acted on or stated here. The largest: the first draft said the brief's way fails on humidity, because it had been denied the moisture-recovering exchanger. That was wrong and is withdrawn. The review also found the waste tank error, the summer heat danger, the missing carbon dioxide and the damper's freeze risk. Not reviewed again after the corrections or the move to the 2,420 mm body and the 2 m² skylight.

## What this does not cover

Damp spots in cupboards and under the bed, noise, ducts, frost in the fresh-air exchanger and outdoor coil, dark weeks, a real mini-split at part load or in freezing weather, spring overheating with shades alone (SYS-016), other headings (SYS-017), refrigerant leaks in the small garden box, grey mold on plants at 70% humidity, and any physical test. Nobody has judged this design safe.

## Next

1. Crop scientist: weigh plant water in the grow trial. It moves the result more than any machine choice.
2. Climate engineer: measure how much moisture the interior panels soak up, choose real machines, and test the air-to-air core.
3. Water engineer: find the rules for coil water on edible plants and in toilets.
4. Owner of the shared file: raise `moisture.removal_capacity` from 28 to 36 L/day. Not changed here, because the crop optimizer reads it and its results would move.
