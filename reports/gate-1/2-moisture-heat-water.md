# Heat, moisture and water in one model

**Question (SYS-004, gaps C-06 to C-11 and C-21):** can the house stay between 40 and 60% humidity all year, summer included, and stop losing the plants' water, and what does that cost in electricity?
**Answer:** yes on paper, with a closed garden that has its own drying machine **and extraction at the shower and stove, which is now a must**. Run the way the sun can power it, the house then stays in the band for 96 to 99.9% of hours in all five cities. Without extraction Atlanta (93%) and Minneapolis (94%) fail. **All of this holds only if walls and furniture soak up moisture as assumed.** If they soak up a third of that, only Seattle passes; the others get 89 to 93%, and 95% is asked. One 200 L fill lasts about 3.3 days instead of 2.8. **Electricity, not humidity, limits the garden**: full growing needs 26 to 30 kWh/day, and the sun gives 17 to 26. CALCULATED from ASSUMED crops and equipment, about ±25% on climate electricity.

Results are for floor plan B (DEC-013) and the shared numbers at revision 6: 2,420 mm body, 2 m² skylight, five roof panels.

## What the floor plan and the weight savings changed

| | Before | Now |
| --- | --- | --- |
| Whole house at full growing, damper shut / in use, kWh/day | 27.7 / 25.6 | 28.4 / 26.5 |
| Water caught, L/day | 18.1 / 11.8 | 18.1 / 12.2 |
| Humidity as run, worst city, no extraction / with extraction | 95% / not listed | **93%** / 96% |
| Waste tank | 60 L, 2.7 days | 80 L, 3.6 days |
| Short of power in winter mode, Minneapolis in December / January, kWh/day | 6.4 / 4.7 | **9.2 / 8.6** |

- **The inverter bay sends its heat outdoors.** It is sealed from the rooms and vented outside, so the house loses about 1 to 1.5 kWh/day of free heat. That raises humidity in mild, damp weather: it accounts for most of Atlanta's loss.
- **New heat leaks.** The bay walls (3.2 W/K) and the wheel covers (1.6 W/K) are thin spots in the shell. With 30 and 20 mm of foam they are bearable. Left bare, they would cost about 1 kWh/day in Atlanta and 2 to 2.5 in Denver and Minneapolis, averaged over the year.
- **Battery and two tanks under the floor need frost heating:** 1.4 kWh/day in Minneapolis in January, up to 190 W on the coldest night, with 20 mm of foam. With 30 mm it is 0.8, with 15 mm 1.9. Drain pipes under the floor are left out of the count. This was in no power budget.
- **Less sun on the crops** behind real furniture and garden glass: 0.4 kWh/day more for lamps.
- **The thin root trays and the lighter floor barely matter** for heat and humidity. But the trays hold no water in reserve, so a stopped pump or a power cut harms plants soon.
- **Less water on the road:** 30 L is about half a day of normal use, and 25 L of garden water about a day and a third at full growing. The tanks must be filled on arrival, before showers and before the lamps go to full.

## What to build

1. A closed, glazed garden with its own air loop, held at 70% humidity and about 22 °C. About 15 L/s of air is swapped with the room, so the plants get carbon dioxide, with a sensor for it.
2. A plain dehumidifier in that loop, whose waste heat warms garden and room, and a mini-split heat pump with a second coil in the loop, which sends heat outside. Cool weather leans on the first, warm weather on the second, and most days use both.
3. Fresh air through an exchanger that recovers moisture as well as heat. Without it only 86 to 89% of hours pass in the three cities tried.
4. A damper that can blow garden air outdoors when the house has heat to spare.
5. **Extraction at the shower and stove, at least 70% of the steam. Required.**
6. A closed tank for the caught water, about 25 L, feeding the dosing machine. That machine needs 5 L/min and the coils give about 2 L an hour. In Atlanta in July 25 L is less than one day's catch.
7. Foam in the wheel covers (20 mm) and around the power bay (30 mm), and room for 30 mm around the boxes under the floor.
8. **A backup heater that does not depend on the mini-split**, chosen in [its own report](backup-heat-extraction.md).

Decision: [DEC-007](../../decisions/DEC-007.md).

## Ways to dry the house, full growing, average of five cities

| Option | Water caught, L/day | Whole house, kWh/day | Days on 200 L | Hours at 40 to 60%, worst city |
| --- | --- | --- | --- | --- |
| A. Vent garden air, plain dehumidifier for the rest (the brief) | 7.1 | 25.8 | 2.8 | 97% |
| B. Closed garden, plain dehumidifier, separate cooling | 15.1 | 29.0 | 3.2 | 96% |
| C. Closed garden, one special heat pump with heat recovery at the coil | 18.0 | 26.8 | 3.3 | 97% |
| D. As C, plus a plate cooled by outdoor air | 18.0 | 26.8 | 3.3 | 97% |
| E. As C, but venting through a heat recovery core | 8.7 | 24.9 | 2.9 | 97% |
| **F. Closed garden, two catalog machines, damper shut** | **18.1** | **28.4** | **3.3** | **96%** |
| **G. The same with the damper in use** | **12.2** | **26.5** | **3.0** | **96%** |

- Every option passes on humidity at full growing, which the sun cannot power all year. The table further down shows the year as it would be run. **The choice is water against electricity**: closing the garden costs about 2.7 kWh/day more than the brief's way and saves about 11 L/day.
- **The damper lets the house choose each day.** Using it saves about 2.0 kWh/day and costs about 6 L on average. It helps most in Phoenix (3.7 kWh) and Denver (2.8), and does almost nothing in humid summers (0.2 in Atlanta in July).
- D is dropped: its fan uses nearly all it saves.
- A small air-to-air core ahead of the mini-split coil could bring F close to C, up to 1.7 kWh/day better. Not counted here; it is the next thing to test.

## Month by month: how much garden the sun can power

Highest growing level whose average day is covered by 5.6 kW of panels. "Rest" means only shelves and microgreens grow.

| City | Full, damper shut | Full, only with the damper in use | Rest | Winter mode | Winter mode and still short, kWh/day |
| --- | --- | --- | --- | --- | --- |
| Denver | Apr, May | Mar, Jun to Oct | Feb, Nov, Dec (damper in use) | Jan | |
| Phoenix | Apr | Feb, Mar, May, Oct, Nov | Jan, Jun to Sep, Dec | | |
| Seattle | | | Apr to Sep | Mar, Oct | Nov 3.0, Dec 5.9, Jan 4.1, Feb 1.8 |
| Minneapolis | | | Mar to Oct | | Nov 0.8, Dec 9.2, Jan 8.6, Feb 0.3 |
| Atlanta | | | all year | | |

Month averages hide dark weeks, so real life is somewhat worse. The crop plan reaches more in some months because it may plant any area between these steps.

## Humidity if the garden follows that plan

Share of hours at 40 to 60%, by city.

| | Atlanta | Denver | Minneapolis | Phoenix | Seattle |
| --- | --- | --- | --- | --- | --- |
| Room stores 6 times the moisture of its air (ASSUMED) | **93%** | 97% | **94%** | 96% | 95% |
| **The same, 70% of shower and stove steam extracted** | 99% | 97% | 96% | 96% | 99.8% |
| Room stores only 2 times | **75%** | **90%** | **81%** | **92%** | **86%** |
| Only 2 times, steam extracted, drying to 50% | **89%** | **92%** | **89%** | **93%** | 97% |

The rule counts the whole year. **Single months are worse:** with extraction Denver has 83% in January, Minneapolis 85% in January, Phoenix 83% in June. The misses that remain are mostly air that is too dry, in winter and in Phoenix in June. Atlanta and Minneapolis with little storage keep damp hours too. The table runs the damper shut and full household loads all year; the right mix moves it by at most 0.25 points. The honeycomb board of the weight study may soak up less than solid board, so this must be measured.

### Walls and furniture that store less (2026-12-25)

The interior plan's materials store 3 to 6 times the air's moisture, about 4; the study used 6. Share of all hours at 40 to 60% humidity, asked 95 (SIMULATED, old body, `sim/moisture/wall_storage.py`):

| | Store 6, as studied | Store 4 | Low case: 3, dries from 47% | **Middle case: 4, dries from 47%** | Store 5, dries from 47% |
| --- | --- | --- | --- | --- | --- |
| Full garden, Denver | 100 | 99 | 99 | 100 | 100 |
| Full garden, Phoenix | 98 | 98 | 97 | 98 | 98 |
| Full garden, Minneapolis | 98 | 94 | 96 | 98 | 99 |
| Full garden, Seattle | 98 | 94 | 95 | 99 | 100 |
| Full garden, Atlanta | 95 | 86 | 93 | 97 | 99 |
| Small winter garden, Denver | 94 | 90 | 87 | 89 | 91 |
| Small winter garden, Phoenix | 92 | 89 | 88 | 89 | 90 |
| Small winter garden, Minneapolis | 93 | 87 | 88 | 92 | 94 |
| Small winter garden, Seattle | 95 | 91 | 93 | 97 | 99 |
| Small winter garden, Atlanta | 92 | 85 | 89 | 94 | 97 |

**In the middle case SYS-006 is met with the full garden in all five cities, and with the small winter garden only in Seattle.** Denver and Phoenix are then too dry, Minneapolis both, Atlanta too damp. In the low case Atlanta misses it with the full garden too. Above 70% it is for less than 1% of the hours. Drying starts at 47% instead of 53; that costs 0.2 to 1.3 kWh/day and is proposed. It does nothing against air that is too dry.

## The hardest month, Atlanta in July, full growing

| | Per day |
| --- | --- |
| Water from plants / people, showers and cooking | 18.8 / 4.0 L |
| Water the machines remove | 27.3 L, the rest comes in with outdoor air |
| Lamps, drying, cooling, coil fan | 10.9, 9.4, 4.0, 1.0 kWh |
| Whole house against sun | 35.4 against 22.9 kWh, **12.5 short** |
| With vines and root crops resting, June to August | 21.4 in July against 22.9 kWh, covered |

**Machine size.** Unlimited machines would remove 31 L on the worst day and 2.1 L in a busy hour. If plants give off the high end of water, that is 35 L and 2.3 L. The brief's 28 L/day is too small. **Plan for 36 L/day and 2.4 L an hour.** The mini-split should give 3.5 kW at the coil:

| Coil cooling | Phoenix, hours in band / above 26 °C | Atlanta, hours in band / above 26 °C |
| --- | --- | --- |
| 2.0 kW | 92% / 31% | 94% / 22% |
| 2.8 kW (used in the tables above) | 98% / 10% | 96% / 1% |
| **3.5 kW** | 98% / 0.4% | 96% / 0% |

## Water and tanks, no greywater reuse

| | L/day | Tank | Days |
| --- | --- | --- | --- |
| Fresh water, damper shut / in use | 60 / 66 | 200 L | 3.3 / 3.0 |
| Shower and basin waste | 32 | 120 L | 3.75 |
| Toilet, kitchen, cleaning, dosing machine rinse, and what people drink | 22 | 80 L | 3.6 |

The 80 L waste tank and the 120 L tank now last a little longer than the fresh water, as asked. The 120 L tank is plain storage: the weight study left greywater treatment out. Each extra day would need about 60 L more fresh water and 54 L more waste storage. Old nutrient solution that must be thrown away is left out of the count.

In humid months the coils catch more than the plants drink, up to 8 L/day in Atlanta. It could flush the toilet and clean floors, but the rules are UNREAD. If it had to go into the waste tank, that tank would fill in 2.7 days in Atlanta in July.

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

- **Mini-split lost in July:** the room averages 33 °C in Atlanta and peaks near 41 °C (Phoenix 40 and 49 °C) with windows kept shut by the humidity rule. Switching the lamps off barely helps. This is a danger to people and pets (HZ-14). The control must raise an alarm, open windows and vents, and drop the humidity rule.
- **Mini-split lost in January in Minneapolis**, winter mode, damper shut: the room averages 9 °C and falls to about -5 °C (7 and -7 °C with the lamps off). With all power lost it averages -2 °C and falls to -18 °C. Pipes, tanks and plants freeze, and people are in danger (HZ-26). Holding 18 to 20 °C then takes up to about 3 kW. An earlier version said 1.3 kW, which is too low: it was for 10 °C inside at -20 °C outside. The heater is chosen in [its own report](backup-heat-extraction.md).
- **Dehumidifier lost:** the mini-split still dries, but the garden gets cold unless it is heated.
- **Both lost:** garden air is soaked within minutes. Lamps off, damper open.
- **The damper must not simply fail open.** At -20 °C full flow could bring the garden near 2 °C. It needs a freeze lock.

## If the garden grows later

The owner keeps the large dosing machine to leave room for more plants (DEC-002). **Water and humidity do not stand in the way; electricity does.** One more square meter of shelves at 14 mol/day gives off about 2.4 L/day, nearly all of it caught, and needs about 2.5 kWh/day for lamps and drying. Two more, the crop plan's way to 800 g/day, need about 5 kWh/day. With 28% more light and plant water, humidity still passed in the three cities tried, but Atlanta's room gets warm in July with the 2.8 kW machine, another reason for 3.5 kW.

## What this does to the harvest

The crop plan was rerun with the new sun on the crops and with the climate electricity of this model. **Keeping the plants' water costs far less food than reported before: 9 to 27 g/day over the year instead of 33 to 120.** The old crop program charged up to three times too much for drying in warm months. See [the crop plan](1a-crop-plan.md).

## Main inputs

| Input | Value | Label |
| --- | --- | --- |
| Weather | NASA POWER hourly, 2023 to 2025 | SOURCED |
| Water given off by plants | 0.17 L per mole of light, run also at 0.10 and 0.20 | ASSUMED. [Carotti 2023](https://cris.unibo.it/retrieve/c6910fbc-415e-431f-88d6-5d74c9a2e6f6/Carotti%20et%20al%202023.pdf) used 67 and 33.5 L/m² for a lettuce crop, which over 30 days at 11.5 mol/day is 0.19 and 0.10 |
| Dehumidifier | 2.6 L/kWh at 26.7 °C and 60%, 1.96 at 18.3 °C; 33 L/day; 25 kg | SOURCED, [Santa Fe Compact70](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/Santa-Fe-4044110-Submittal-Sheet.pdf). F and G use an equal formula within 10% |
| Sun that stays in the garden box | 70% of the garden window, 25% of the skylight | ASSUMED, from 88% and 30% of visible light (SIMULATED, `sun_in_garden.py`), less for near-infrared. Other values move electricity by up to 0.3 kWh/day |
| Heat of inverter and battery losses that stays indoors | 30% | ASSUMED, bay vented outdoors |
| Mini-split | 2.8 kW at the coil, 45% of the ideal efficiency, less capacity above 35 °C | ASSUMED |
| Fresh air | 15 L/s, recovers 75% of heat and 50% of moisture | ASSUMED |
| Heat loss of roof, walls, floor | 0.27, 0.29, 0.29 W/m²K | CALCULATED by the wall study, `sim/wall-core/` |
| Garden box | swaps 15 L/s with the room, 33 W/K through 6.5 m² of single glass | ASSUMED |
| House heat loss, without fresh air | 35.1 W/K | CALCULATED from the floor plan |

All others are in `sim/moisture/house.py` and `results.json`.

## Method

`sim/moisture/house.py` follows a room and a closed garden in 5-minute steps through three years of hourly weather, five cities, seven options. Windows, garden, bay, wheel covers and boxes come from `layout/layouts.yaml`, sun on the crops from the daylight study of plan B, panel output from the roof study. `run_all.py` writes all tables in under a minute. `energyplus_check.py` repeats the building part in EnergyPlus 25.2. OpenModelica, named in the work plan, was not used: minute-by-minute control comes later.

## Checks

| Check | Result |
| --- | --- |
| Reviewer's own sum, Atlanta in July, full growing | 27.1 L/day against 27.3 here; drying and cooling 13.2 kWh/day against 13.3 |
| Reviewer's own sum, Minneapolis in January, winter mode | heating 6.8 kWh/day against 7.3, before the door and thinner foam were added (now 7.7) |
| Reviewer's own sum of the heat loss | 33.7 W/K, the same, before the door was added |
| EnergyPlus, three cities, one year | Yearly: water within 6%, sun through the glass within 10%, heating and cooling within 1.2 kWh/day. Single months differ by up to 15%, **27%** and 2.1 kWh/day. The 27% (Atlanta in June) is over our 25% limit. Heating also differs by more than 25% in Denver in February and November and in Atlanta in December and January, 0.7 to 2.1 kWh/day. In cold months this model asks for 1 to 2 kWh/day more heat than EnergyPlus |
| Water in against water out over three years | Closes within 0.004% |
| 1-minute steps instead of 5 | Electricity changes under 0.1% |
| Plants giving off 0.10 or 0.20 L/mol | Climate electricity in Atlanta 6.2 or 10.9 instead of 9.6 kWh/day |
| Heat pump 20% worse | 1.3 to 2.2 kWh/day more |

The EnergyPlus run tests only the shell, glass, outdoor air and moisture balance, on option C with heat recovery and windows switched off. It does not test the crops, machine efficiencies, controls, the inverter bay or the frost heaters.

**Independent review of this rerun:** 10 findings. The largest: the crop program overcharged warm-month electricity, and the winter failure case kept the heater running. Both are fixed. The door, the thinner foam and the lower share of sun in the garden were also corrected. Stated and not changed: rear and far windows are never shaded here (about 0.3 kWh/day too much in July), and the sun share assumes vines even when they rest. The corrections were tested, second review still due.

## What this does not cover

Heat at the pipes, brackets and drains under the floor, damp spots in cupboards and under the bed, noise, ducts, frost in the fresh-air exchanger and outdoor coil, dark weeks, a real mini-split at part load or in freezing weather, spring overheating with shades alone (SYS-016), other headings (SYS-017), refrigerant leaks in the small garden box, grey mold on plants at 70% humidity, and any physical test. Nobody has judged this design safe.

## Next

1. Crop scientist: weigh plant water in the grow trial. It moves the result more than any machine choice.
2. Climate engineer: measure how much moisture the interior panels soak up, choose real machines, and test the air-to-air core.
3. Water engineer: find the rules for coil water on edible plants and in toilets.
4. Structures and layout: make room for 30 mm of foam around the boxes under the floor. The battery box has 30 mm for wall, foam and fire barrier together today.
5. Climate and safety: choose the backup heater and give it weight and a place.
6. Chief engineer: the shared file could take these five-city averages, damper shut: `garden_lights` 10.1, `dehumidify` 6.1, `heat_cool` 2.5 with the coil fan, and a new line of 0.1 for frost heating (1.4 in Minneapolis in January). Not changed here.
