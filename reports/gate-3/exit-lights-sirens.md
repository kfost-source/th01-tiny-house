# Exit lights and sirens for a battery alarm

2026-12-25. **Read on makers' and shops' public pages, some of them stored copies. Nobody was contacted, nothing is ordered or tried.** For the build plan's parts list (S-21 and a new line for sirens) and [ICD-14](../../interfaces/ICD-14-floor-battery.md), section 4.

## Answer

**Sirens: found, with points open.** Eaton MEDC DB5, 12 V, three pieces: one in the rooms, two at the bed.

**Exit lights: nothing found does everything we ask,** which is: rated for gas, its own cell, charged from 12 or 24 V, light, 10 lux on the floor for 90 minutes. The nearest is Moflash SD40IS, steady green, 24 V. It is rated for gas, so it may switch on in gas. **It has no cell of its own and will not reach 10 lux along a way, so SYS-006 stays unmet.**

**What makes both work:** an intrinsically safe lamp or siren gets so little power through a barrier that a broken wire in it cannot light gas. **The barrier, the relay that switches and the battery are not themselves safe in gas.** They must sit in a box where battery gas does not come. That box has no place yet.

## Sirens

At least 75 dBA at the pillow. Loss with distance in free air, CALCULATED: 6 dB at 2 m, 9.5 at 3 m.

| | [MEDC DB5](https://www.eaton.com/content/dam/eaton/products/safety-security-emergency-communications/crouse-hinds-hac/resources/datasheets/dsmc0009-en-medc-db5-sounder.pdf) | [E2S IS-A105N](https://lgmproducts.com/wp-content/uploads/2023/07/1-12-020-is-a105n_datasheet.pdf) | [E2S D2xS1](https://cdn.shopify.com/s/files/1/1007/0346/files/TSS_1-32-025-d2xs1_datasheet.pdf) |
| --- | --- | --- | --- |
| Gas rating, North America | Class I Division 1, groups A to D, by an [older sheet](https://www.gasdetectorsusa.com/GDUSA/download/MEDC_DB5_Datasheet.pdf); the newer names Europe's and the international one only | FM, Class I Division 1, groups A to D | UL, Class I Division 2, groups A to D |
| Supply | **12 V model,** 12 mA; 24 V model, 14 mA | 16 to 28 V, 25 mA, only through a barrier | 10 to 30 V, 313 mA at 24 V |
| Loudness at 1 m | **92 ± 3 dB** (newer sheet), 100 ± 3 (older) | 105 ± 3 | 116, can be set 12 lower |
| Weight | 0.3 kg | 0.75 kg | 2.5 kg |
| Frost | -20 °C | -40 °C | -40 °C |
| Price | still to be found | [£237](https://uk.rs-online.com/web/p/electronic-sounders/6173508), another certificate named there | still to be found |

**DB5 at the bed, by the lower figure less its tolerance (89 dB):** 83 dB at 2 m, 79 at 3 m, in free air. **That is not proof of 75 dBA:** the sheet's figure is for its loudest tone, ICD-13 wants a low one of about 520 Hz, and behind a barrier the siren gets less than 12 V. How loud it is then no page says. **It does not reach the bed from the rooms through a shut door:** each chain therefore has its own at the bed, and siren 1 stands in the rooms as well. So **three pieces, not two.** Three DB5 weigh 0.9 kg; barriers not counted.

**If the rooms prove too loud for it** (hood, fans, rain), the IS-A105N is the next step. It needs 16 V or more, our alarm batteries give about 12.8.

## Exit lights

The first list asked for seven, this page for twelve. All come on together with the alarm.

| | [Moflash SD40IS](https://docs.rs-online.com/2558/A700000014080344.pdf) | [Boss I-Link](https://bossltr.com/product/12v-led-intrinsically-safe-hazardous-proof-i-link-portable-battery-light/) | [Exit Light Co. EL-C1D2](https://www.exitlightco.com/product/EL-C1D2.html) | [Streamlight Vulcan 180 HAZ-LO](https://www.streamlight.com/products/detail/vulcan-180-haz-lo) | [Lithonia ELMRW](https://lithonia.acuitybrands.com/products/detail/1022747/lithonia-lighting/elmrw-emergency-remote-light-head/quantumr-led-adjustable-emergency-wet-location-remote-light-head) |
| --- | --- | --- | --- | --- | --- |
| Gas rating | Zone 0, group IIC (hydrogen), Europe and international. **No North American one read** | Class I Division 1, groups B to D | Class I Division 2, groups A to D | Class I Division 1, groups A to D | **None** |
| Own cell | **No** | **Yes,** 10 h | Yes, 90 min | Yes, 30 h on low | No |
| Fed from | 16.2 to 26.4 V, 22 mA through a barrier | A 12 V light; charging unstated | **Mains only,** 120 or 277 V | 12 V rack | 5 to 20 V |
| Light | Green 21 cd, clear 8 cd | 734 lm | 176 lm a head | 130 lm on low | 110 lm at 1.05 W |
| Comes on by itself | Yes, by a relay outside the gas | Unstated | Yes, when 120 V goes | **Unstated: by hand** | By a relay of ours |
| Weight each / ten (twelve are needed, a fifth more) | **0.15 / 1.5 kg** | 1.8 / 18 kg | 6.8 / 68 kg | 1.1 / 11 kg | still to be found |
| Price each | still to be found | still to be found | $540 | still to be found | still to be found |

**Why not one that burns low all night:** the ELMRW gives 110 lm at the least. At the bed at most 1 lux is wanted at the pillow (ICD-08). At the doors and stairs it could burn all night, but a lamp without a rating is still no lamp for gas if its wire breaks.

**Light on the floor, CALCULATED:** green, 21 cd straight down, gives 10 lux at 1.45 m and 5 at 2 m; clear 0.9 m for 10 lux. That holds at the sheet's 24 V, less behind a barrier. The sheet does not say how wide the light spreads, and calls its figure "effective". **So these are lamps that show where the way out is, not lamps that light the way.** If the mock-up shows people stumbling, the I-Link comes in at the doors and stairs, for about 1.7 kg more each.

## How to join them

- **Two lamps at each way out: twelve.** Two bed windows, two doors, the stairs, and since 05:25 UTC the bath window, the second way out for somebody in the bath (asked by the build plan's reviewer; the fire study counts on it). The seven of the first list leave one lamp at each bed window and the stairs, so one dead lamp darkens a way.
- **A battery for each lamp stays the requirement.** The SD40IS has none. Way to study: a small 24 V battery and a barrier for each lamp, in the box outside the gas; the lamp comes on when its feed goes or the alarm says so. No such battery was looked for yet.
- **Not accepted: all lamps on the two alarm batteries.** One flat battery and one dead lamp would darken a way, and one voltage peak could take lamps and sirens together.
- **One cut cable or one burning box must not take both lamps of a way.** Two boxes, two cable ways, apart.
- **Each lamp and siren its own barrier.** With 24 V before a 300 ohm barrier the lamp still gets about 17 V, against 16.2 at the least (CALCULATED). **With so little to spare the maker's word is needed:** the sheet says the light gets weaker below 24 V.
- **Energy, CALCULATED:** a lamp takes 0.53 W at 24 V, 0.8 Wh in 90 minutes; twelve lamps 6.4 W. The DB5 needs 0.15 W against the 3 W for a siren in [ICD-13](../../interfaces/ICD-13-cold-night-alarm.md). So the asked 30 and 8 Ah stay enough on paper.
- **The watching current** of ICD-13 through each siren must pass the barrier too. Electrical has to check that.
- **On the edge of each stair and round the bed windows** a strip that glows without power, for example [American Permalight 83-60207](https://www.arcat.com/datasheets/american_permalight/83-60207_Data_Sheet_5_.pdf): 150 mcd/m² after 10 minutes, 22 after 60. It needs light first and is dark late in the night. **An extra, never counted.**

## What no page says

- Whether any of them stands a trailer's shaking, or the acid gas (hydrogen fluoride) of a burning battery.
- That an intrinsically safe lamp of European make would be accepted by an inspector here.
- Which barrier belongs to the DB5 at 12 V.
- **Whether gas ratings are the right question at all:** they are made for plants with rare leaks. Room lamps, sockets and switches in the house have none. A fire engineer must say which parts need one.

## Next

1. Build plan: S-21 to twelve pieces, SD40IS green as candidate, I-Link and EL-C1D2 beside it; new line: three DB5 of 12 V.
2. Electrical: place for the two boxes, barriers, a battery for each lamp.
3. A mock-up in the dark: 10 lux and 75 dBA measured, before anything is bought in number.

## Checks

One separate review by a Claude helper, 8 findings, worked in. The worst: eight lamps did not give two at each way, lamps and sirens shared two batteries, and the siren's loudness was written with a margin still to be shown. The corrections still need a second review.
