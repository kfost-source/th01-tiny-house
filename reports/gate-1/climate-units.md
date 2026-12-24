# One cooling and heating unit, or two

**Answer:** two separate small 115 V units, one for the rooms and one for the garden, plus the dehumidifier. They dry as well as the single unit planned before, add about **11 kg** (7 to 15), and one failure no longer makes the house dangerous **if somebody opens the garden's glass doors**. SIMULATED from assumed inputs; weights and capacities SOURCED from makers' sheets. Nothing is bought or measured. Decision: [DEC-029](../../decisions/DEC-029.md).

**What it does not solve:** if both units or all power are lost, July is still dangerous in a hot place, and January needs the backup heater of DEC-017.

## Why the plan changed

The plan was one outdoor unit with two indoor coils (DEC-007). The electrical work found those only for 208/230 V, and the house makes 120 V. Our own search found none at 115 V either. That is not proof that none exists.

## The arrangements

Average of five cities at full growing, garden closed / vented.

| | Weight against the 91 kg counted | Whole house, kWh/day | Water caught, L/day | Worst city: hours in the humidity band | Hottest garden |
| --- | --- | --- | --- | --- | --- |
| One outdoor unit, two coils, dehumidifier (before) | 0 | 28.4 / 26.5 | 18.1 / 12.2 | 95.8% | 25 / 28 °C |
| **Two 115 V units, dehumidifier** | **+11 kg** | 28.2 / 26.3 | 18.2 / 12.3 | 95.0% | 25 / 27 °C |
| Two 115 V units, no dehumidifier | -14 kg | 36.1 / 31.2 | 19.2 / 11.8 | 95.7% | 24 / 27 °C |
| One 115 V unit for the rooms, dehumidifier, plate heat exchanger | -20 kg | 27.5 / 25.0 | 14.4 / 8.0 | 97.6% | 38 / 31 °C |

- **Without the dehumidifier** the garden's heat is thrown outdoors all year. That costs 5 to 8 kWh/day the sun does not deliver.
- **One unit with a plate exchanger** is the lightest and uses the least electricity. It loses about 4 L of water a day and overheats the plants, and one failure leaves nothing. **It is the fallback if the 11 kg cannot be found.** The exchanger is only a heat path in the model, not a chosen part.
- **Humidity has no reserve:** 95.0% in Atlanta against a rule of 95%. It rests on the assumed moisture storage of walls and furniture, like before.
- The winter plan does not tell the arrangements apart: 12.4 to 13.0 kWh/day.

## One unit lost

Hottest or coldest month. The surviving unit is taken at 2.3 kW of cooling, and at 1.9 kW of heating, which one maker states for -20 °C. The model weakens both further beyond 35 °C and -20 °C.

| Rooms: average, and the extreme | Phoenix, July | Atlanta, July | Minneapolis, January |
| --- | --- | --- | --- |
| Both work | 25, up to 26 °C | 25, up to 25 °C | 21, down to 20 °C |
| Garden unit lost, doors open | 26, up to 27 °C | 25, up to 26 °C | 21, down to 17 °C |
| Room unit lost, doors **shut** | 31, up to 36 °C | 29, up to 33 °C | 18, down to **10 °C** |
| **Room unit lost, doors open** | 27, up to 32 °C | 26, up to 30 °C | 20, down to 17 °C |
| The same with a fan in the doorway | 26, up to 30 °C | 25, up to 28 °C | 20, down to 20 °C |
| Both lost, doors open | 41, up to **50 °C** | 33, up to 41 °C | 8, down to **-6 °C** |

- **The doors do the work.** The model moves 70 L/s of air through them, the amount warmth alone drives through one 0.7 x 2.0 m opening at 1 °C difference (CALCULATED). With the fan it is 150 L/s. A stack of shelves in the way would cut that.
- **So:** the alarm for a lost unit must say "open the garden doors", and a small fan that runs without the lost inverter should be in the doorway. Phoenix with a lost room unit is uncomfortable, 40% of hours over 28 °C without the fan and 8% with it.
- **Control:** the surviving garden unit has to follow the room's temperature. Ordinary units follow their own sensor, so this needs a control the maker supports. Not shown.
- **Garden:** it stays between 16 and 29 °C with the doors open.
- **Damp:** with the fan, Atlanta's rooms are over 60% humidity half the time. Acceptable for a repair of some days, not for a summer.

## Weight

| 115 V, 9,000 Btu/h | Outdoor + indoor | Cools down to | Heats down to | Sheet |
| --- | --- | --- | --- | --- |
| **ACiQ Essentials K09Z** (room, example) | 23.0 + 8.5 kg | -15 °C | -20 °C, 1.9 kW there | [sheet](https://hvacdirect.com/media/pdf/ACiQ-Ess-R32-MS-PLSZ-K09W-W&BL-32-HP115B-K09Z-32-HP115B-030226.pdf) |
| **ACiQ Infinity EZ-09Z** (garden, example) | 24.8 + 10.8 kg | -25 °C | -25 °C | [sheet](https://hvacdirect.com/media/pdf/Infinity-DIYC-STDSZ-Sub-09W-HP115B-09Z-HP115B-072325.pdf) |
| Gree Livo | 25.0 + 9.0 kg | -18 °C | -25 °C | [sheet](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/Gree_LIV09HP115V__-Submittal-Sheet.pdf) |
| LG LSU090HXV2 | 26.5 + 8.7 kg | -10 °C | -10 °C (wet bulb) | [manual](https://assets.ajmadison.com/ajmadison/itemdocs/EM_SZ_Mega_HEV2_Mega115V_HXV2.pdf) |
| Mitsubishi MUZ-JP09WA | 33.1 kg + not read | -10 °C | -20 °C | [manual](https://resource.gemaire.com/is/content/Watscocom/Gemaire/mitsubishi_muz-jp09wa-u1_article_680253997332925_en_sm.pdf?fmt=pdf) |

SOURCED from makers' documents, mostly copies on dealers' sites. The Infinity sheet has its upper temperature limits swapped, so check its -25 °C with the installation manual.

- **Sum:** 31.5 + 35.6 = 67 kg against the 60 counted for unit and coils, plus about 4 kg for a second mount and pipes (ASSUMED) = **+11 kg**. Two of the lightest: +7. Two of the heavier example: +15.
- **6,000 Btu/h units** are not lighter: the one listing found is 30 kg outdoors.
- **Proposed shared number:** climate line 132 to 143 kg. The house is already 57 kg short of its 10% margin (DEC-020), so this makes it 68.
- **Room outdoors:** two units of about 0.8 x 0.3 x 0.5 m, each with free air. The new layout has to find the second place.

## For the electrical work

- Each unit draws about 750 to 950 W at its rating and up to about 1,100 W. Each needs its own circuit; the sheets ask for 17 A wiring.
- One unit on each inverter, as proposed. Put the dehumidifier (about 580 W) with the room unit, so that the inverter that carries the garden unit is not loaded twice. The doorway fan runs from the battery side.
- **Battery box:** the model keeps it at 5 °C, above the 3 °C asked. In a Minneapolis January that and the two tanks take up to 1.4 kWh/day. With all power lost it will get colder, so charging must be blocked by its temperature.

## Checked and not checked

- The heat model of DEC-007 is unchanged. `sim/moisture/units.py` and `unit_lost.py` read it and swap single lines in memory.
- Hand check, Phoenix in July with the room unit lost: 70 L/s at the model's 8 °C difference carries 0.6 kW, 150 L/s at 5 °C carries 0.8 kW. That is why the fan helps and why the garden has to sit near 19 to 21 °C.
- The two units share one capacity in the normal runs. 12% weaker units change no result by more than 0.2 points.
- Not modelled: units that switch off below their lowest temperature. In Minneapolis 4% of hours are under -15 °C, and 5% of the garden's drying falls in them. The dehumidifier does most of that.
- **Refrigerant in the garden:** both gases can burn a little. If the garden unit's 0.49 kg leaked into the closed garden of 4.2 m³, that is 0.12 kg/m³, about 39% of the amount that can burn (near 0.30 kg/m³, from memory). The usual safety limit is 25%. So this needs a leak sensor that starts the damper fan, or the garden open to the room, and a reading of the unit's own rules. In the rooms the same leak gives about 5%.
- **Unproven:** a wall unit in a damp garden, road vibration, noise, space for a 0.7 m wide indoor unit in the garden, control by the room's sensor, the exact model.
- REVIEWLINE
- Files: `sim/moisture/units.py`, `units.csv`, `unit_lost.py`, `unit_lost.csv`.
