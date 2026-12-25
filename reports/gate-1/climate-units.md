# One cooling and heating unit, or two

**Answer:** two separate small 115 V units, one for the rooms and one for the garden, plus the dehumidifier. They dry as well as the single unit planned before and add about **15 kg** (12 to 20). If one fails, the house gets hot but far less than without any cooling, **if somebody opens the garden's glass doors and runs a fan there**. SIMULATED from assumed inputs; weights and capacities SOURCED from makers' sheets. Everything is still to be bought and measured. Decision: [DEC-029](../../decisions/DEC-029.md).

**Two units do not replace the backup heater.** These units stop at -25 °C. In a Minneapolis January the air falls to -30 °C, and then the rooms drop to about 3 °C **even with both units healthy**. The diesel heater of DEC-017 is needed there every winter, not only after a failure.

**If both units or all power are lost in July,** rooms still reach 41 to 50 °C. People and pets must leave.

## Why the plan changed

The plan was one outdoor unit with two indoor coils (DEC-007). The electrical work found those only for 208/230 V, and the house makes 120 V. Our own search found none at 115 V either. That is not proof that none exists.

## The arrangements

Average of five cities at full growing, garden closed / vented.

| | Weight against the 91 kg counted | Whole house, kWh/day | Water caught, L/day | Worst city: hours in the humidity band | Hottest garden |
| --- | --- | --- | --- | --- | --- |
| One outdoor unit, two coils, dehumidifier (before) | 0 | 28.4 / 26.5 | 18.1 / 12.2 | 95.8% | 25 / 28 °C |
| **Two 115 V units, dehumidifier** | **+15 kg** | 28.2 / 26.3 | 18.2 / 12.3 | 95.0% | 25 / 27 °C |
| Two 115 V units, no dehumidifier | -10 kg | 36.1 / 31.2 | 19.2 / 11.8 | 95.7% | 24 / 27 °C |
| One 115 V unit for the rooms, dehumidifier, plate heat exchanger | -20 kg | 27.5 / 25.0 | 14.4 / 8.0 | 97.6% | 38 / 31 °C |

- **A lighter dehumidifier, 18.6 kg instead of 25, is enough** (SIMULATED on the old body, `sim/moisture/light_dryer.py`). With the garden shut and no climate unit helping, the garden is above 80% humidity in at most 0.25% of the winter hours, against 0.17 with the heavy one, and it needs up to 0.6 kWh a day more. Its 1.8 L/kWh comes from a sister model, its curve over the temperature is ASSUMED. It has no duct connection, so it stands in the garden's air. First choice of this class: [Midea MAD50PS1QWT-A](https://www.midea.com/us/store/cooling-and-heating/dehumidifiers/50-pt-cube-dehumidifier-built-in-pump-white.mad50ps1qwt-a), 41.5 lb (18.8 kg), about $210 to 260 in shops; its L/kWh is still to be found. Reserve: [GE AWHR50LB](https://www.geappliancesairandwater.com/appliance/GE-ENERGY-STAR-50-Pint-Smart-Portable-Dehumidifier-with-Smart-Dry-for-Wet-Spaces-AWHR50LB), 19.4 kg, 1.8 L/kWh, no longer made.
- **Without the dehumidifier** the garden's heat is thrown outdoors all year. That costs 5 to 8 kWh/day the sun does not deliver.
- **One unit with a plate exchanger** is the lightest and uses the least electricity. It loses about 4 L of water a day and overheats the plants, and one failure leaves nothing. **It is the fallback if the 15 kg cannot be found.** The exchanger is only a heat path in the model, not a chosen part; about 8 kg are allowed for it with its fans. A plain fan and duct instead of the exchanger may be lighter still; still to be tested.
- **Humidity has no reserve:** 95.0% in Atlanta against a rule of 95%. It rests on the assumed moisture storage of walls and furniture, like before.
- The winter plan does not tell the arrangements apart: 12.4 to 13.0 kWh/day. **There every arrangement misses the 95%**, 91.5% in the worst city, and the chosen one is under 95% in all five.

## One unit lost

Each unit has its own limit here: 2.3 kW of cooling, less beyond 35 °C; 1.9 kW of heating in the rooms and 1.75 kW in the garden, and nothing below -25 °C. A quarter of the garden unit's cooling goes into drying air (ASSUMED).

**July**, rooms, average and highest:

| | Phoenix, crops at full growth | Phoenix, vines and root crops resting | Atlanta, full growth |
| --- | --- | --- | --- |
| Both work | 26, 27 °C | 26, 27 °C | 25, 26 °C |
| Garden unit lost, doors open | 26, 26 °C | 26, 27 °C | 25, 26 °C |
| Room unit lost, doors **shut** | 33, **39 °C** | 32, 37 °C | 30, 35 °C |
| Room unit lost, doors open | 30, 36 °C | 29, 34 °C | 27, 32 °C |
| **Room unit lost, doors open, fan** | 28, **34 °C** | 27, 32 °C | 25, 30 °C |
| Both lost, doors open | 40, **49 °C** | 41, 50 °C | 33, 41 °C |

**January in Minneapolis**, winter crops, rooms, average and lowest:

| | Without backup heater | With backup heater, set to 17 °C |
| --- | --- | --- |
| Both work | 20, **3 °C** | 20, 17 °C |
| Garden unit lost, doors open | 20, 4 °C | 21, 17 °C |
| Room unit lost, doors shut | 18, 0 °C | 19, 17 °C |
| Room unit lost, doors open | 20, 3 °C | 20, 17 °C |
| Both lost, doors open | 8, -6 °C | 17, 16 °C |

- **Deep cold is short:** 1.8% of the January hours are below -25 °C, about 13 hours. That is enough to freeze pipes.
- **Phoenix after losing the room unit is a bad place, not a comfortable one:** half of July's hours over 28 °C with full crops and a fan, a third with the crops resting. It buys days for a repair. Older or sick people should leave.
- **What to do, on the alarm card:** open the garden doors, start the doorway fan, switch off the lamps and rest the vines, close the shades.
- **The doors do the work.** The model moves 70 L/s through them, what warmth alone drives through one clear 0.7 x 2.0 m opening at 1 °C difference (CALCULATED); at larger differences it would be more. With the fan 150 L/s. A shelf in the way cuts that.
- **Control:** the garden unit has to follow the room's temperature and cool the garden to about 18 °C, close to the 17 °C at which such units stop. Still to be shown.
- **Damp:** with the fan, Atlanta's rooms are over 60% humidity half the time.

## Weight

| 115 V, 9,000 Btu/h | Outdoor + indoor | Cools down to | Heats down to | Sheet |
| --- | --- | --- | --- | --- |
| ACiQ Essentials K09Z | 23.0 + 8.5 kg | -15 °C | -20 °C, 1.9 kW there | [sheet](https://hvacdirect.com/media/pdf/ACiQ-Ess-R32-MS-PLSZ-K09W-W&BL-32-HP115B-K09Z-32-HP115B-030226.pdf) |
| **ACiQ Infinity EZ-09Z** (garden, example) | 24.8 + 10.8 kg | -25 °C | -25 °C | [sheet](https://hvacdirect.com/media/pdf/Infinity-DIYC-STDSZ-Sub-09W-HP115B-09Z-HP115B-072325.pdf) |
| **Gree Livo** (room, example) | 25.0 + 9.0 kg | -18 °C | -25 °C | [sheet](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/Gree_LIV09HP115V__-Submittal-Sheet.pdf) |
| LG LSU090HXV2 | 26.5 + 8.7 kg | -10 °C | -10 °C (wet bulb) | [manual](https://assets.ajmadison.com/ajmadison/itemdocs/EM_SZ_Mega_HEV2_Mega115V_HXV2.pdf) |
| Mitsubishi MUZ-JP09WA | 33.1 kg + still to be read | -10 °C | -20 °C | [manual](https://resource.gemaire.com/is/content/Watscocom/Gemaire/mitsubishi_muz-jp09wa-u1_article_680253997332925_en_sm.pdf?fmt=pdf) |

SOURCED from makers' documents, mostly copies on dealers' sites. The Infinity sheet has its upper temperature limits swapped, so check its -25 °C with the installation manual.

- **Sum:** 34.0 + 35.6 = 70 kg against the 60 counted for unit and coils, plus about 4 kg for a second mount and pipes and 1.5 for doorway fan and leak sensor (ASSUMED) = **+15 kg**. The lightest unit saves 2.5 kg more but stops heating at -20 °C, so it is not the example for the rooms.
- **6,000 Btu/h units** are not lighter: the one listing found is 30 kg outdoors.
- **Proposed shared number:** climate line 132 to 147 kg. The house was 57 kg short of its 10% margin before this (DEC-020).
- **Room outdoors:** two units of about 0.8 x 0.3 x 0.5 m, each with free air. The new layout has to find the second place.

## For the electrical work

- Each unit draws about 750 to 950 W at its rating and up to about 1,100 W. Each needs its own circuit; the sheets ask for 17 A wiring.
- One unit on each inverter, as proposed. The dehumidifier (about 580 W) needs a socket that can be switched to either inverter, so that a lost inverter does not take the drying with it. Unit and dehumidifier together are about 1.7 kW on one inverter, before the household. Doorway fan and garden leak sensor run from the battery side.
- **Battery box:** the model keeps it at 5 °C, above the 3 °C asked. In a Minneapolis January that and the two tanks take 1.4 kWh/day **on average**, and 5.2 kWh/day in the coldest three days. With all power lost it will get colder, so charging must be blocked by its temperature.

## Checked and not checked

- The heat model of DEC-007 is unchanged. `sim/moisture/units.py` and `unit_lost.py` read it and swap single lines in memory.
- Hand check, Phoenix with the room unit lost: 70 L/s at 8 °C difference carries 0.6 kW, 150 L/s at 5 °C carries 0.8 kW. That is why the fan helps.
- The two units share one capacity in the normal runs. 12% weaker units change no result by more than 0.2 points.
- The arrangement table does not switch units off in deep cold; the lost-unit tables do. A lost inverter that also takes the dehumidifier along was run only by the reviewer: about 1 °C colder in Minneapolis with full crops.
- **Refrigerant in the garden:** both gases can burn a little. If the garden unit's 0.49 kg leaked into the closed garden of 4.2 m³, that is 0.12 kg/m³, about 39% of the amount that can burn (near 0.30 kg/m³, from memory). A common safety limit is 25% (from memory). The charge itself is far below the 1.8 kg at which room size starts to matter (reviewer's reading of a maker's article) for this gas, but such rules are not written for a sealed box this small. So: a leak sensor in the garden that cuts lamps and starts a non-sparking fan, and the unit with the smaller charge goes in the garden (the Essentials' 0.60 kg would give about 47%). In the rooms the same leak gives about 5%.
- **Since then (2026-12-24):** the garden unit's indoor part moves out of the garden, see DEC-029 and `dark-days-and-damp.md`. The Livo's charge is not published in what we read, so the Infinity is the example for both places.
- **Still to prove:** a wall unit in a damp garden, road vibration, noise, space for a 0.7 m wide indoor unit in the garden, control by the room's sensor, the exact model.
- A separate reviewer found 9 points. The worst: the first version ignored that the units stop in deep cold, rested the crops without saying so, and gave the garden unit too much cooling. The lost-unit runs were redone with all of that, and the changes still need a second review.
- Files: `sim/moisture/units.py`, `units.csv`, `unit_lost.py`, `unit_lost.csv`.
