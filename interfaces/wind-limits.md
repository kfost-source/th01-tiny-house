# Which sheets still carry the older wind limits

2026-12-25, 05:45 UTC. **On paper only; no anchor was ever pulled, and SAF-17 has the new figures on gate2/no-heater-rules, not in main yet.** The table belongs to the anchors thread (`reports/gate-4/anchors-or-not.md`, gate4/way-out-after-slide b6c79ea), adopted by the project lead as provisional. The older sleeping limit of 15 m/s is given up there: a forecast of 15 that misses by 7 is a real 22.

| Provisional rule (SAF-17, gate2/no-heater-rules 677c5636) | Six straps, all tight | Not all six |
| --- | --- | --- |
| **Sleep up to a forecast gust of,** any ground | **8 m/s** (18 mph) | **never** |
| Wind alarm wakes, **everybody leaves,** at a measured gust of | **12 (27 mph)** | by day only, awake adult, dry, level, firm ground, forecast under 12 |
| Everybody leaves at a forecast gust of | **15 (34 mph)** or more | 12 |
| **Everybody is out before a real gust of** | **15 (34 mph)** | |

**Never sleep** on ice, packed snow, slick mud, soaked or soft ground, or where the house leans more than 1 degree. It replaces the table of 05:42 UTC (11 or 13, 15, 18).

Each anchor is pulled to 14 kN; "9 kN is enough" is withdrawn. Wheels chocked on both sides. **Forecast and real gust are two numbers. A card or a program that reads a forecast must use the first line, never the measured 12.**

Found by searching the branches named here. Sheets on the owner's computer that were never pushed are not seen.

## People may act on these: change first

| Sheet | Says | Must say | Owner |
| --- | --- | --- | --- |
| `requirements/safety-and-legal.sdoc`, SAF-17, limit | **Done** on gate2/no-heater-rules 677c5636; main still has 22 | The table above | Requirements |
| `safety/labels-and-manual.md`, label 5 | Nobody sleeps over 18, leave at 22 | The table above | Requirements |
| `safety/hazard-list.md`, HZ-31 | Leave at 22 | As label 5 | Requirements |
| `handbook/cards/8-storm-warning.md`, table | **Forecast** over 34 mph: nobody sleeps; 50 mph: everybody leaves | **Forecast** over 18 mph, straps set: nobody sleeps. Leaving: by the wind alarm at 27, at a forecast of 34, and in any case before a real 34 | Guides |
| `handbook/guides/1-quick-start.md`, table | The same two | The same | Guides |
| `software/control/settings.yaml` (gate3/controls-2), `gust_no_sleep: 18` | One number for forecast and for wind at night | Two numbers: forecast 8, measured 12; not all six straps set: nobody sleeps | Controls |
| `software/control/logic.py` and its README, wind alarm at night | Wakes over 18: "be ready to leave" | Wakes at 12: **leave now** | Controls |
| `software/server/todo.py` in main | 22 written in the program | Read it from card 8, as gate5/may-we does | Home server |
| `software/server/limits.py`, `read_handbook.py` (gate5/may-we) | **Reads the newest card 8, by the network thread's word, 06:08 UTC, not read here:** card 8 in its new form with ground, straps, and forecast apart from measured. "Not told" counts as wet and as no straps. Comes with the handbook at 17e4da7 | Follows once card 8 has the new figures | Home server |

## Reports: the number is a rule there too

| Sheet | What | Owner |
| --- | --- | --- |
| `reports/gate-2/ground-anchors.md`, answer and wind table; DEC-031 | Leave at 22; ten anchors on wet ground | Shell |
| `reports/gate-4/anchor-stand.md`; `anchors-or-not.md` in main | "9 kN would be enough". Withdrawn on gate4/way-out-after-slide | Anchors |
| `reports/gate-4/faster-anchors.md`, `home-spot.md`, `reusable-anchors.md` | Leave at 22; a lower pull asked for | Anchors |
| `reports/gate-4/owner-guides.md` | Leave at 22 | Guides |
| `reports/gate-4/before-people.md`, `physical-tests.md` | Straps hold to 22; tests stop at 22 | Tests |
| `reports/gate-2/outside-parts-in-wind.md` | Dish and screens in "before 22, when people leave" (`shades-and-shutters.md` is corrected to 18, gate2/wind-on-glass 3633372, now 15) | Anchors |
| `safety/risk-register.md`, risk 8 | Tips at 22; sliding on wet ground comes first | Structures |
| `interfaces/mismatches.yaml`, M-45 | Decision with the older figures | This thread, done |

**Left alone on purpose:** forces worked out at 22 m/s for latches, ladders, panels, brackets and straps. They are design loads and lie on the careful side.
