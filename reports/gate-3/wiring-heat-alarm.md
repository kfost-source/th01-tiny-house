# Wiring: a hot room says "leave now"

2026-12-28, on `gate3/collect-after-123` (main 9b8c904d). Answers SAF-21 and SAF-44: until now the alarm boards had no room thermometer at all. [DEC-090](../../decisions/DEC-090.md). Sheet E8, lines 820 to 826; tried in `tests/test_wiring.py`. **Design stage: SIMULATED on the plan as written, no part chosen; trials on real parts come next.**

**Result:**

1. **Any room at 30 °C: both sirens, "leave now",** whatever the cooling does.
2. **Any room at 28 °C with cooling lost: the same.**
3. **Any room at 28 °C with the cooling running: the warning tone only.**
4. **It works with the house dead:** from the two alarm batteries, without the program and without 24 V.
5. **SAF-21 stays unmet:** nothing here keeps a room cool. Screens, a cool place and a chosen product are still missing.

## How it works

- **Four small boxes,** two in the living room (bath wall, over the main switch), two at the bed (shaded side wall beside alarm box 2). One of each pair belongs to board 1, the other to board 2. Each holds one thermostat for 28 °C and one for 30, set to 27.8 and 29.8, each within 0.2 (ASSUMED, none chosen). So the 30 °C call always has sensors and a battery of its own besides those of the other board.
- **"Cooling lost" is read at the rooms unit itself:** a plain thermostat on its indoor coil, closed under 18 °C, one for each board. Warm for 8 minutes means lost, whether the reason is power, an alarm, a drain, refrigerant or a broken wire. The garden unit counts for nothing here, because it cools the closed garden.
- **For the control program: line 823, `IN_ROOMS_COOLS`,** a third thermostat on the same coil. Open for 8 minutes while cooling is asked for: cooling lost.

| Way to know "cooling lost" | Verdict |
| --- | --- |
| Is the unit's contactor in? | sees power and stops, blind to a dead compressor or lost refrigerant |
| The program says so | the alarm would hang on the program |
| **Is the coil cold?** | **chosen: sees every one of these.** Blind to a dead indoor fan or an iced coil: the coil stays cold, the room warms, and 30 °C calls |

## Rests and exceptions

- **Cooking:** the hob holds both units off, up to an hour and 20 minutes more. That counts as cooling, so 28 °C gives the warning tone and 30 the call. A family cooking on a warm day hears no false "leave".
- **Cold weather:** with both outdoor thermostats under 10 °C, 28 °C alone sends nobody into the frost. 30 °C still does.
- **On the road, and with both halves switched off on purpose while nobody sleeps:** both calls rest, and 60 minutes longer (ASSUMED), so that people can air and cool a hot house after parking. The sleep position ends the rest at once. The warning tone still sounds, and a press at the board quiets it. **In a house that is switched off "leave now" stays silent for heat:** nobody stays inside then.
- **After a power cut of any length on a warm day** the rooms unit rests 30 minutes (its drain relay, DEC-066), longer than the 8 here. With a room at 28 °C the call comes then, and rightly: 30 can be 15 minutes away.
- **Frame watch:** while the frame may be live, 28 °C is silent and "stay inside" speaks. **30 °C breaks through it,** or one broken frame wire would hold people in a hot house. Then "stay inside" falls silent on both boards, and a line of its own (825) tells each board to add: insulated steps, hand on their rail only, touch nothing else. **This is a choice between two dangers:** heat is certain and near, the watch may be wrong, and it has already cut the shore cable. A wrong 30 °C box beside a truly live frame would send people out over it: two faults.

## What one fault does

SIMULATED, all 2,034 single faults, awake, asleep on a post and asleep on battery, "leave now" on both sirens. One siren's own broken wire leaves the other:

| Room | Both sirens stay silent with |
| --- | --- |
| 28 °C, cooling lost | a broken wire of either frame watch (it says "stay inside" all the time, so it is known); all 28 °C thermostats wrong together; all coil thermostats wrong together. **30 °C stands behind each** |
| 30 °C, cooling running | all 30 °C thermostats wrong together |
| 30 °C, cooling lost | none |

**The price: a broken wire or dead 30 °C box sounds "leave now" in any season,** as with every watch on these boards. A dead 28 °C box gives the warning tone, and the call only once cooling is lost.

## Weight and power

| | kg, ASSUMED |
| --- | --- |
| Four boxes with eight thermostats | +0.24 |
| Three thermostats on the coil | +0.05 |
| 29 m of thin cable | +0.88 |
| Two timers of 8 minutes, two of 60 | +0.32 |
| **Together** | **+1.5** |

**Power:** thermostats 0.5 W together, always; timers 0.6 W each while cooling runs. On a night at +10 to +15 °C that is 0.6 W more on half A, 9 Wh of the 72 left; with the garden relay's 5 the count is still 94.4 to 94.5% of the 95% asked. Of the 4 W to spare at rest ([wiring-last-points.md](wiring-last-points.md), section 2) 3 are left. 243 relays and contactors.

## Tests by the owner

Once a month in the hot season, and after each move: a warm hand on each box, one at a time. First the warning tone, at 30 "leave now". Once a year: rooms unit off for 9 minutes, then the hand: "leave now" already at 28. A cool room is needed for both.

## For the others

- **Control program: cooling has to start at 26.5 °C at the latest in every mode with people aboard.** Today Away, Saver and Emergency start at 27.3; the 28 °C box may open at 27.6, and the coil is still warm then. Read `IN_ROOMS_COOLS`; its own 200 s limit may stay. New: with cooling lost and any room at 28 °C the words are "everyone leave now", at once. The program's hour of cooking and this circuit agree. The rule "one lying thermometer empties no house" holds for the program alone; the wire calls at one box.
- **Shared numbers:** SAF-44's standing: drawn, still to be programmed; 1.5 kg; P-08 and P-09 with these boxes; FM-K19 gets its second one; a line for rest on the road and in a switched-off house.
- **CAD:** four boxes, places in `electronics/power/bay.yaml`. **Climate:** where a thermostat sits on the coil's coldest pipe.
- **Handbook:** the tests above; at 30 °C everybody leaves, whatever the cooling does.
- The bought heat alarm with its phone link stays: it tells people who are out.

## Checks

- **A fresh separate reader (Claude):** seven points, all mended or named: a sensor name used twice, a false call while cooling only starts at 27.3, siren and "stay inside" together, missing words for a live frame, arrival in a hot house, the dead indoor fan, three loose sentences. **These mends are read by their author only.**
- Whole suite, 2026-12-28 in the cloud: 3,306 passed, 9 skipped, 1 failed (`test_release_never_clears_the_read_only_mark_itself`; the cloud works as root, and root may write to read-only files). The start lock keeps its fingerprint 8d0f484bf57d36ea.

## Still open

- No thermostat found yet that holds 0.2 °C, runs on 12 V at 5 mA and opens when its supply fails.
- How fast the coil gets cold after a pause: 8 minutes are ASSUMED, 60 after the road too.
- Dry mode and low speed: whether the coil stays under 18 °C with a room at 28.
- Alarm battery 2 (12 Ah) feeds up to 0.9 W more; its hours without a charger are to be counted again.
