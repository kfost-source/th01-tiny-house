# Which sheets still carry the older wind limits

2026-12-25, 05:45 UTC. **On paper only; no anchor was ever pulled, and SAF-17 itself is unchanged.** The table belongs to the anchors thread (`reports/gate-4/anchors-or-not.md`, gate4/way-out-after-slide b6c79ea), adopted by the project lead as provisional. The older sleeping limit of 15 m/s is given up there: a forecast of 15 that misses by 7 is a real 22.

| Provisional rule | Six straps | No straps |
| --- | --- | --- |
| **Sleep up to a forecast gust of,** wet or unknown ground / firm and dry | **11 / 13 m/s** (25 / 29 mph) | **3 / 6** (7 / 13 mph) |
| Wind alarm wakes at a real gust of | 15 (34 mph) | 8 (18 mph) |
| **Everybody is out before a real gust of** | **18 (40 mph), not 22:** on wet ground wind from front or rear slides the house | well before: on wet ground it is good for a real 10 only |

Each anchor is pulled to 14 kN; "9 kN is enough" is withdrawn. Wheels chocked on both sides. **Forecast and real gust are two numbers. A card or a program that reads a forecast must use the first line, never the 18.** The coordinator confirmed this table at 05:42 UTC: 15 stands only as the measured value.

Found by searching the branches named here. Sheets on the owner's computer that were never pushed are not seen.

## People may act on these: change first

| Sheet | Says | Must say | Owner |
| --- | --- | --- | --- |
| `requirements/safety-and-legal.sdoc`, SAF-17, limit | Anchors from a forecast of 15; "people leave at a **forecast** gust of 22 m/s (49 mph)" | The table above, forecast and real gust kept apart; chocks; 14 kN by name | Requirements |
| `safety/labels-and-manual.md`, label 5 | Nobody sleeps over 18, leave at 22 | The table above | Requirements |
| `safety/hazard-list.md`, HZ-31 | Leave at 22 | As label 5 | Requirements |
| `handbook/cards/8-storm-warning.md`, table | **Forecast** over 34 mph: nobody sleeps; 50 mph: everybody leaves | **Forecast** over 25 mph on wet or unknown ground, 29 on firm and dry, straps set: nobody sleeps. Leaving: by the wind alarm at 34 and in any case before a real 40 | Guides |
| `handbook/guides/1-quick-start.md`, table | The same two | The same | Guides |
| `software/control/settings.yaml` (gate3/controls-2), `gust_no_sleep: 18` | One number for forecast and for wind at night | Two numbers: forecast 11 (13 only if a person says firm and dry), measured 15; with no straps set 3 and 8 | Controls |
| `software/control/logic.py` and its README, wind alarm at night | Wakes over 18: "be ready to leave" | Wakes over 15: **leave now** | Controls |
| `software/server/todo.py` in main | 22 written in the program | Read it from card 8, as gate5/may-we does | Home server |
| `software/server/limits.py`, `read_handbook.py` (gate5/may-we) | Read card 8, one number for sleeping (15 to 45 mph) and one for leaving (30 to 60) | Must learn two kinds of ground and "no straps". **Until then a changed card can make the server refuse all limits** and say no to everything, which is the careful side | Home server |

## Reports: the number is a rule there too

| Sheet | What | Owner |
| --- | --- | --- |
| `reports/gate-2/ground-anchors.md`, answer and wind table; DEC-031 | Leave at 22; ten anchors on wet ground | Shell |
| `reports/gate-4/anchor-stand.md`; `anchors-or-not.md` in main | "9 kN would be enough". Withdrawn on gate4/way-out-after-slide | Anchors |
| `reports/gate-4/faster-anchors.md`, `home-spot.md`, `reusable-anchors.md` | Leave at 22; a lower pull asked for | Anchors |
| `reports/gate-4/owner-guides.md` | Leave at 22 | Guides |
| `reports/gate-4/before-people.md`, `physical-tests.md` | Straps hold to 22; tests stop at 22 | Tests |
| `reports/gate-2/outside-parts-in-wind.md` | Dish and screens in "before 22, when people leave" (`shades-and-shutters.md` is corrected to 18, gate2/wind-on-glass 3633372) | Anchors |
| `safety/risk-register.md`, risk 8 | Tips at 22; sliding on wet ground comes first | Structures |
| `interfaces/mismatches.yaml`, M-45 | Decision with the older figures | This thread, done |

**Left alone on purpose:** forces worked out at 22 m/s for latches, ladders, panels, brackets and straps. They are design loads and lie on the careful side.
