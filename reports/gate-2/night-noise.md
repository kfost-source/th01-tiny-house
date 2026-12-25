# How loud is the night at the pillow?

**Result: 27 dBA if everything goes well, 36 in the careful case, before the fans against leaked gas are added. 30 are allowed (SYS-010). So it is not shown, and the refrigerator is the loudest unknown.** CALCULATED by hand from makers' figures and guesses; nothing measured, not reviewed.

| Machine at night | At the machine | Pillow, good case | Pillow, careful |
| --- | --- | --- | --- |
| Air exchanger, two soft silencers | [quiet-air.md, PR 84](https://github.com/kfost-source/th01-tiny-house/pull/84) | 23 dBA | 28 |
| Refrigerator, compressor on 40 or 60% of the hour | **40 to 44, ASSUMED: no figure found for the 80 L one.** Its maker's cool box has [45](https://support.dometic.com/en/cf-coolers/What-is-the-technical-data-of-the-CF-80-7a51) | 23 | **34** |
| Bed fan, 20 L/s | not chosen | 20 (goal) | 25 |
| Rooms' climate unit | [18, 22, 31, 35, 43](https://hvacdirect.com/media/pdf/Infinity-DIYC-STDSZ-Sub-09W-HP115B-09Z-HP115B-072325.pdf) from silent to top | 15 on low | 26 on middle |
| Garden unit, behind glass | the same | 7 | 21 |
| Two outdoor units | 54 at full power, taken as one | 9 | 18 |
| **Together** | | **27** | **36** |
| Without the refrigerator | | 25 | 32 |

ASSUMED: the makers' figures hold at 1 m; 5 to 7 dB less at the pillow, 2 to 6 for a curtain, 5 to 8 for the garden's glass, 22 to 28 for the wall.

**Not in the table:** the two mixing fans against leaked refrigerant, 110 L/s each, which run all night ([own-gas-sensor.md](own-gas-sensor.md)). At 35 dBA like the unit's second speed, the rooms' one alone brings 30 to the pillow. **A way out, not checked:** 64 L/s from 22 to 6 h, the unit's low speed of 22 dBA, already in the table. The air stream then carries 43% of the burnable limit instead of 25, 50 with the room's own share, still under 100, and nobody is in the rooms at night. By day 110.

## What to do

1. **Climate unit on low, 22 dBA, from 22 to 6 h.** Second speed alone brings 30 at the pillow, top speed 38. On the coldest nights the unit needs a higher speed: warmth comes first, and the night is then louder than allowed. Say so in the handbook. Warming the rooms before 22 h helps.
2. **Buy the refrigerator by its noise figure:** 35 dBA or less at 1 m, on rubber feet, not against the bed wall. Letting it cool harder in the evening shortens its runs; it stays at 4 °C or below all night.
3. **Bed fan: 20 dBA or less at the pillow** as a purchase limit, on soft mounts, with a soft duct.
4. **Water pump, dosing machine, dehumidifier, hood and shower fan off from 22 to 6 h.** One flush by the pump is allowed.
5. **Alarms are not part of this:** 75 dBA at the pillow whatever else runs.
6. **Mock-up:** exchanger, one silencer, bed wall and the real refrigerator, measured before the walls are ordered.
