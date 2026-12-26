# The garden's drying duct: the house works better without it

> **Newer, 2026-12-26: [garden-flap.md](garden-flap.md) wins on the fan box, its flap, the upper panels and the exchanger's fixing.** The two turning blades below leave 44 cm² open when shut; two leaves on a rubber seat replace them. There are two upper panels of 769 mm; the three assumed below came from an older number. Under 5 °C outdoors the garden's unit dries alone.

**2026-12-26. Choice, PROVISIONAL: the duct comes out. The fresh-air exchanger takes its extra air from the rooms, through the bath, as it does every day. The garden fan moves into the garden's front wall and blows into the rooms.** That ends all three problems of the drawing: the rooms get the whole 60 L/s, no dead end is left, and the control cabinet's door opens fully with its screen in view.

- **With both climate units working, drying stays as good:** 95.2 to 99.9% of the hours between 40 and 60% humidity in five cities, with the duct and without (SIMULATED, even garden light all year).
- **Minneapolis fails, with the duct and without:** at the light the plants of floor plan 5 really get it reaches 93.4% either way, **93.1 with the night limits chosen below** (the food page read 92.5), 95 asked. Garden lamps at 80% bring 95.5, 95.3 with the night limits (`garden/drying_no_duct.py`).
- **Price:** the garden is damper, over 80% for up to 1.7% of the hours instead of 0.6; the house uses 0.2 to 0.8 kWh a day more; **and with one climate unit dead the house holds the band 1 to 7 points less often.**
- **Weight:** about 1 kg less (CALCULATED, parts partly ASSUMED). Hitch: under 1 kg of change.
- **Gas fans at the garden's unit: 118 L/s on paper with a newer fan of the same size;** 110 are asked, the older one gave 106. One fan dead leaves 83, under the 110.
- **Damp nights: 30.4 to 31.1 dBA at the pillow in the middle of the damp hours, 31.9 in the loudest hour, 33.1 if the unit fails to keep to short runs,** where every hour is allowed 30 (good case). **SYS-010 stays unmet;** the careful case is 36 to 37.
- **SAF-25 stays unmet.** It is judged with every fan off, and there the tray gives 101% of the burnable limit at the drinking pump, 141 in the middle; 25 are allowed. Tests with running fans leave that open. They, and a refrigeration technician's review, decide whether anybody may be aboard. **Until then no unit's valve is opened, with or without people aboard;** everything about running below describes the time after the tests.

Heat, damp and run times SIMULATED (`sim/moisture/air_dryer.py`), noise and air CALCULATED by hand (`sim/moisture/night_noise.py`), inputs mostly ASSUMED. Design stage, nothing measured. **A separate reader found fourteen points in the first version of this page and in the second version of [garden-dryer.md](garden-dryer.md), a second reader twelve in the mended one;** all are worked in, these last corrections read by their author only. Coordinates in mm: x from the front, y from the sun side, z from the floor.

## Four ways compared

| | **A. No duct, air from the rooms** | B. Flat duct over the control cabinet | C. Round duct over the aisle | D. As drawn, with a branch box |
| --- | --- | --- | --- | --- |
| Way | none | 300 x 100, x 1,136 to 1,562, y 100 to 400, z 2,330 to 2,430 | 150 wide, from the garden's front at x 1,600 to the bath shelf's end at x 1,140, y 1,000 to 1,150, z 2,241 to 2,391, then a bend to the exchanger | x 1,136 to 1,500, y 710, z 2,316 |
| Rooms get air with the flap shut | **yes** | yes, with a fan opening of its own | yes, the same | only through the branch |
| Dead end | **none** | the duct, while its flap is shut | the same | the same |
| Cabinet's door | **opens fully** | opens fully, but the cabinet and the cupboard under it lose 110 of height | opens fully, 55 beside the duct | **stays at 7°**; screen must move |
| Damp garden air above live electronics | none beside the cabinet; the outlet's stream reaches the power bay's wall after 0.6 m, see below | **yes, a leaking joint drips into the cabinet** | none | beside it |
| Ways out | free | free | over the way to the front door, underside at 2,241 | free |
| Gas or smoke from the garden into the exchanger | only through the rooms, until the fans stop | through the flap | through the flap | through the flap |
| Weight against the drawing | **about 1 kg less** | about 1 kg more, ASSUMED | about 1 to 2 kg more, ASSUMED | about 1 kg more, ASSUMED |
| Hours in the band | 95.2 to 99.9 | 95.2 to 99.9 | the same | the same |
| Garden over 80% humidity | up to 1.7% of the hours | up to 0.6 | the same | the same |
| One climate unit dead, hours in the band | 45.8 to 94.6 | 50.1 to 95.8 | the same | the same |

**A wins** with the fewest parts and the shortest list of faults, though the duct helps when a climate unit fails. **C is the way back** if the real garden turns out too damp: its room is kept free, apart from up to 35 mm of height at the bath end that the waiting plumbing study would take, by this layout.

**Why it works:** the garden fan brings the damp into the rooms anyway, where both climate units and the exchanger can reach it. The duct only shortened that way for half of the air.

## What CAD draws

**Out:** the drying duct with its flap, spring drive, clips and seal (TH01-CLI-HPM-4041 to 4046), the hole in the end of the bath shelf at x 1,140, the hole in the garden's end sheet at x 1,568 (closed again, one whole sheet) and the garden fan's block at x 1,500 to 1,560.

**In: a flat fan box on the garden's front, room side, over the first lift-out panel.** It keeps the part number of the garden fan, TH01-CLI-HPM-2017.

| Part | x | y | z |
| --- | --- | --- | --- |
| Fan box, aluminium 1 mm, outside | 1,605 to 2,105 | 835 to 955 | 2,190 to 2,350 |
| Three fans of 140 mm, blowing towards +y; middles at x 1,680 / 1,825 / 1,970, z 2,270 | 1,607 to 2,042 | 835 to 860 | 2,200 to 2,340 |
| Two flap blades 430 x 75, aluminium 1 mm with a stiffening fold, axles along x at y 905, z 2,232 and 2,308 | 1,609 to 2,039 | shut 903 to 907, open 867 to 943 | 2,195 to 2,345 |
| Spring drive, block | 2,045 to 2,100 | 845 to 915 | 2,215 to 2,325 |
| Grille on the outlet, fins that can be set and locked, drawn at 30° to the rear | 1,609 to 2,039 | 950 to 955 | 2,197 to 2,343 |
| Panel 1, upper part: fixed, aluminium sheet 1 mm, carries the box | 1,600 to 2,113 | 815 to 835 | 2,182 to 2,368 |
| Opening in it, with a fine leaf guard | 1,607 to 2,042 | 815 to 835 | 2,197 to 2,343 |
| Panel 1, lower part: film, lifts out as before | 1,600 to 2,113 | 815 to 835 | 1,957 to 2,178 |

- **Free of leaves:** x 1,600 to 2,050, y 700 to 815, z 2,150 to 2,368.
- **Air into the bath:** 45 L/s have to pass the bath door shut. It needs **300 cm² free** (1.5 m/s, 4 Pa, CALCULATED): a gap of 20 under the door and a grille of about 300 x 100, or both in one. The door's kind and place are still open in the plan.
- **Spring drive as an example:** [Belimo TF24](https://www.belimo.com/mam/general-documents/datasheets/en-gb/belimo_TF24_datasheet_en-gb.pdf), 2.5 Nm, 0.62 kg, 1.5 W while held open, shut by its spring in under 25 s (SOURCED). The block's size is ASSUMED.
- **Fan as an example:** [Noctua NF-A14 industrialPPC-24V-2000 IP67](https://www.noctua.at/en/products/nf-a14-industrialppc-24v-2000-ip67-pwm/specifications), 50.7 L/s and 31.5 dBA at full speed, 2.4 W, 24 V, sealed against water (SOURCED).

### Checked against the drawing (draft 8, by its coordinates)

| | |
| --- | --- |
| Other parts | the box meets none of the plan's blocks; mixing fans start 180 behind its outlet and stay clear |
| Control cabinet's door | its full swing, x 1,215 to 1,560, y 600 to 945, is free once the old fan block is gone; 45 to the new box |
| Ways out | underside 2,190 over the aisle; the front door's opening ends at 2,050. The box takes 120 of the aisle's width above head height only |
| Alarm box 1 | about 1,060 from the box's nearest corner. The grille turns the air to the rear, away from it: moving air can delay a smoke alarm. The smoke test looks at it |
| Power bay | its wall begins at x 2,184, y 1,536. With fins at 30° the damp stream lands at x 1,944 to 2,374, partly on it. In frost that wall may come close to the dew point of undiluted garden air (reader's estimate, mixing left out). **The smoke test sets the fins so that the stream clears both the alarm and the bay** |
| Refrigerant trays | the rooms' and the garden's tray stand at x 4,416 and farther back; the box is 2,300 ahead of them |
| Skylight, lamps | 90 under the ceiling; **it hangs under the skylight's front corner and covers 391 x 120 of its hole** (x 1,714 to 3,538, y 89 to 995), 3% of it: the daylight and food threads count that. The upper lamp bars end at y 745, z 1,820 |
| Load | about 3 kg on the rail at z 2,372 and the panel's frame. A 3 g bump gives about 0.1 kN (CALCULATED); the garden front's thread checks the rail |

**Weight:** out 3.0 kg of duct and 1.5 of the old fan. In: box 0.8, fans 0.6, drive 0.6, blades 0.3, upper sheet 0.3, guard, grille and screws 0.5, bath grille 0.3, newer gas fans 0.25. **Together about 1 kg less** (sheets CALCULATED, small parts ASSUMED). The house's middle weight stays about 75 kg over 5,670.

## How it runs now

| | |
| --- | --- |
| Garden fan | 60 L/s from 6 to 22 h, 30 at night. About 2.4 W at 60 L/s, 7.2 at most (CALCULATED from the sheet); with the flap held open 4 to 9 W. The wiring sheets book 20 |
| Garden flap | open whenever the garden fan may run; shuts by its spring when power or permission goes |
| Exchanger | 15 L/s, and 45 from 6 to 22 h while the rooms are over 50% and outdoor air is drier. All of it out of the bath |
| Preheater | as before: 0 °C while the exchanger runs fast |
| Refrigerant alarm (SAF-25 and the wiring sheets win where they say more) | everybody out; both compressors, garden, mixing, doorway and bed fans, hood, hob, lamps, heaters, pump and dosing machine off; hood flap **and garden flap shut**; gas fans run on; exchanger on 15 L/s from the bath |
| Smoke, battery gas, unknown gas, carbon monoxide | every fan and both units off, flap shut |

**A leak and the faster garden fan (CALCULATED):** the older sum was made for 30 L/s. If the worst floor figure, 57% of the burnable limit, stood at the garden's slot, 60 L/s would bring the garden to 25% in 30 s and 39% in a minute, **on average, if it mixes at once; where the air comes in it stays 57%.** A sensor needs time as well: SAF-25 gives it 30 s at 10% of the limit and a full minute at 3%. 30 s of sensor and 15 s of stopping already give 33%, over the 25 allowed. **So gas at the slot has to stop the garden fan within 30 s in all, sensor included; whether the sensor is that quick is still to be shown.** If it is slower, the fan goes down to 30 L/s, which gives 25% after a whole minute. The flap's spring may take 25 s; the fan's stop counts.

**Power of the exchanger:** the maker's [newer sheet](https://renewaire.com/wp-content/uploads/2025/11/EV-Premium-Plus-S-Submittal.pdf) gives 128 W for 97 CFM (46 L/s) against 0.7 inch of water; 60 W more than everyday was assumed, so it may be **110 W more** and up to 0.8 kWh a day on top; with the duct or without. Its heat recovery there is 70%, as simulated. The [manual](https://renewaire.com/wp-content/uploads/2025/05/EV_PremiumMAN_160083_006_NOV25.pdf) wants 1 m of duct on each of the four ports and a filter door that swings open by 90°: still to be drawn at the exchanger.

## Does it hold if we are wrong?

Hours in the band, percent, without the duct, even garden light all year. **The night limit of 24 minutes is left out except in its own row,** so every other row is up to 0.7 points kinder than the choice; Minneapolis with the coil at 11.3 °C would then probably fall under 95 as well:

| | Atlanta | Denver | Minneapolis | Phoenix | Seattle |
| --- | --- | --- | --- | --- | --- |
| With the duct, for comparison | 96.3 | 98.9 | 96.2 | 95.2 | 99.9 |
| **Without the duct** | **96.3** | **98.8** | **95.7** | **95.2** | **99.9** |
| Garden fan 30 L/s at night | 96.3 | 98.8 | 95.7 | 95.2 | 99.9 |
| **As chosen in full: the same and at most 24 minutes of drying a night hour** | **95.6** | **98.8** | **95.4** | **95.2** | **99.9** |
| Coil at 11.3 °C instead of 10 | **94.6** | 98.8 | 95.1 | 95.2 | 99.8 |
| **Plants give a quarter more water** | **77.2** | 99.0 | **85.0** | 96.1 | 96.2 |
| The same, garden lamps at 80% | **94.2** | 99.0 | **94.3** | 95.7 | 99.8 |
| Walls and cloth store less | 95.9 | 96.6 | **94.1** | **93.9** | 99.8 |
| Core hands back 60% of the moisture | 96.3 | 98.7 | **94.9** | 95.3 | 99.9 |
| Resting under 5 °C outdoors | 96.2 | 98.7 | **94.9** | 95.2 | 98.0 |
| One climate unit dead | **46.7** | **94.6** | **65.7** | **91.3** | **45.8** |
| One climate unit dead, with the duct | **50.1** | 95.8 | **70.0** | **92.1** | **53.2** |
| Garden over 80%, as chosen | 0.2 | 0.5 | 1.7 | 0.0 | 0.4 |
| Garden over 80%, plants a quarter more | **17.0** | **8.2** | **15.4** | 2.3 | **7.2** |
| Garden over 80%, one unit dead | **21.9** | 1.6 | **12.8** | 1.2 | **23.9** |

- **The garden is where the duct helped.** With thirstier plants it is over 80% for up to 17% of the hours instead of 12. First lever: garden fan at 90 L/s, which brings the everyday case back to 0.6% but is just over what these three fans give (37 dBA at 1 m, 8 W); second: lamps at 80%.
- **Minneapolis falls under 95 in five of these cases,** and with a dead unit.
- **A dead unit stays the weak point of drying with or without the duct:** garden lamps down to the winter step the same day, as [garden-dryer.md](garden-dryer.md) says.

## The gas fans: 118 L/s with the same three places

| Garden's unit, fans of 140 mm | Air: all / one dead / two dead | All gas in one minute, below the fans; in the middle with the room's gas | Noise at 1 m |
| --- | --- | --- | --- |
| Three, older fan (NF-A14) | 106 / 74 / 38 L/s, **fails the 110** | 25% of the burnable limit; 41 | 29.4 dBA |
| **Three of the newer [NF-A14x25 G2](https://www.noctua.at/en/products/nf-a14x25-g2-pwm/specifications)** | **118 / 83 / 43** | **23, with the room's gas 28; 37.** One dead 33, 38; 51. Two dead 63, 68; 94 | 29.6 |
| Four, older fan | 134 / 106 / 74 | box grows to 580 and reaches in front of the glass door's hole | 30.6 |
| Three of 200 mm | about 120 in free air | too deep for the tray, too little pressure | 23 |

- **Choice, PROVISIONAL: the newer fan at both units.** Rooms' unit, four: 148 / 118 / 83 L/s. Same hole pattern to be checked; 35 g and 0.7 W more for each fan (SOURCED), so about 16 W for all seven instead of 11.
- **How sure:** the tray's losses are ASSUMED at 1.8 velocity heads. At 2.5 it gives 114, at 3.5 just 110. A measured tray decides. **So these fans run at full speed day and night until then.**
- **With every fan dead nothing changes, and the unit's own fan still blows gas past the tray:** in everyday running on "high" a leak holds 58% in the middle of the stream, 25 allowed. SAF-25 stays unmet.

## Noise at night, counted by the hour

SYS-010 allows 30 dBA as the mean of **every** hour from 22 to 6. The first figure, 31 to 33, let a climate unit blow on "high" for the whole hour. In the simulation it has less to do: in Atlanta drying takes 9 minutes of a mean night hour (24 in the busiest 5%), and warming 15.

Good case, both units on "high", drying at most 24 minutes an hour. **Damp hours** are those with more than 3 minutes of drying or cooling: 57% of the night hours in Atlanta, 40 in Phoenix, 30 in Minneapolis, 24 in Seattle, 4 in Denver.

| dBA at the pillow | Atlanta | Denver | Minneapolis | Phoenix | Seattle |
| --- | --- | --- | --- | --- | --- |
| **As chosen, newer gas fans at full speed:** middle of all night hours | 30.7 | 30.0 | 30.4 | 29.9 | 30.5 |
| middle of the damp hours | **31.1** | **30.4** | **30.9** | **30.4** | **30.8** |
| loudest hour | **31.9** | **31.3** | **31.6** | **31.9** | **31.8** |
| damp hours over 30 | 99.9% | 95% | 99.9% | 87% | 100% |
| **With a refrigerator of 35 dBA:** middle of the damp hours | 30.6 | 29.8 | 30.4 | 29.8 | 30.3 |
| damp hours over 30 | 96% | 27% | 85% | 20% | 87% |
| **And gas fans slower at night,** forbidden for now: middle of the damp hours | 29.9 | 29.0 | 29.7 | 28.9 | 29.5 |
| damp hours over 30 | 38% | 0% | 20% | 1% | 7% |
| loudest hour | 30.9 | 30.1 | 30.6 | 31.0 | 30.8 |
| Careful case as chosen, middle of all hours | 36.6 | 36.3 | 36.5 | 36.3 | 36.5 |

**So SYS-010 fails in all five cities, by 1 to 2 dB in the good case.** What helps, in this order:

1. **A refrigerator of 35 dBA or less at 1 m** as a purchase rule. Its real figure is still to be found and is the largest unknown.
2. **Units work in short runs at night:** one job, then compressor and fan off, 24 minutes of drying an hour at most. That limit costs 0.7 points of humidity in Atlanta (95.6%) and 0.3 in Minneapolis (95.4%). **It has to be shown that the bought unit can do this.** If it runs gently all hour with its fan on "high", 32 dBA and more remain. Short runs may also only wet the coil and drain little; the simulation leaves that out.
3. **Gas fans slower at night, only once a tray has been measured:** 85 and 95% speed give 126 and 112 L/s on paper and 2.3 dB less at the fans. If the tray's losses are 2.5 instead of 1.8, the garden's three fall to 109 and fail the 110. With one fan dead they give 100 and 79 until they speed up.
4. **The "medium" step after the gas test:** 4 dB less from the unit at 95.2 to 99.8% of the hours, SIMULATED. Its slower stream could carry 78% of the burnable limit, so it stays forbidden until that test. The quiet night's older figure of 29.5 counted the unit on "low", which is forbidden as well.

**Silent nights** (no unit from 22 to 6 h) leave Atlanta at 77.6% and Minneapolis at 86.9; with lamps at 80% they reach 82.5 and 89.9. Keeping the garden shut overnight adds nothing. Its fan at 30 L/s makes about 13 dBA at 1 m; 60 L/s make 28 by day (CALCULATED).

ASSUMED: 5 to 7 dB lost on the way to the pillow, 3 dB less loss for the garden fan, which hangs nearer; fan noise falls with 50 log of the speed.

## Changes for the other threads

**Shared numbers** (`params/th01.yaml` stays as it is here):

| | From | To |
| --- | --- | --- |
| Garden duct and flap | 3 kg | out; fan box with flap about 3.1 kg in all, instead of 1.5 for the fan |
| `climate` weight | 174 kg | 173 kg |
| `garden_fan` | 60 L/s | 60 by day, 30 from 22 to 6 h; 2.4 W (7.2 at most), flap drive 1.5 W held |
| `exchanger_damp` basis | 30 of the 45 L/s from the garden | all 45 from the bath |
| Exchanger's fast step | 60 W more | 110 W more |
| `gas_fans_garden` | 106 L/s, FAILS 110 | 118 L/s CALCULATED, 83 with one dead; full speed day and night |
| `gas_fans_room` | 134 L/s | 148, 118 with one dead |
| Gas fans' power, weight | 11 W | 16 W; 0.25 kg more |
| SYS-010 | 31 to 33 dBA on damp nights | middle of the damp hours 30.4 to 31.1, loudest hour 31.9 (33.1 without the 24-minute limit), careful case 36 to 37. **Unmet** |
| SYS-004 | Minneapolis 92.5% at the plants' real light | 93.4% by a second reading, 93.1 with the night limits. **Unmet there** |
| SAF-25 | unmet | unmet |

**Wiring** (`wiring.yaml`): line 453 keeps the exchanger's fast step alone. The garden flap moves to line 436 with the garden fan, so both lose power together. In frost on a small post only the fast step rests; the flap stays free. New: a speed signal for the garden fan (60 or 30 L/s). The gas fans get none: they run at full speed. Page text at lines 240 and 245 follows.

**Control program:** no flap lock on the exchanger any more. Garden fan off within 30 s of gas at the slot, sensor's delay included. Night limit for drying, 24 minutes an hour.

**Layout and interior:** bath door with 300 cm² free. **Garden:** the box on panel 1, leaves kept away, the rail's load, the end sheet closed. **Shell:** no hole. **Parts list and cost:** three sealed fans, one drive, seven newer gas fans; duct out.

## Still open

1. Smoke and gas tests with trays, both units running. SAF-25 itself also needs an answer for every fan off. They decide whether anybody may be aboard while a unit runs, the "medium" step and the outlet's fins.
2. The real climate unit: can it run short and full at night, how much water does it drain in such short runs, and how loud is it?
3. The refrigerator's noise figure. The exchanger's ports, its filter door and 1 m of duct on each.
4. Humidity in the real garden in the first weeks. Way C is there if it stays too damp.
