# ICD-08: garden and sleeping place

Sources: `reports/gate-2/interior.md`, `garden/recipes.md`, requirements SAF-14, SAF-20, SAF-25, SYS-004, SYS-010, hand sums in `sim/interfaces/more_sheets.py`. PROVISIONAL: shorter gooseneck plan (`gate2/interior-short`), `gate1/dark-days`, `gate1/controls`, `gate2/refrigerant-sleeves`, `gate3/fire-escape`. **N-xx** points to [disagreements-2.md](disagreements-2.md).

The bed lies over the truck, 1.06 m above the main floor, and looks along the garden. A curtain or a sliding door stands at its open edge. No wall separates the two air spaces fully: garden to rooms has **two openings of 1,000 cm² that nobody can shut**, rooms to bed at least 100 cm².

## 1. Mechanical

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Garden openings | 1,110 x 90 mm at the floor under the drinking tank, 1,000 x 100 mm at the top of the garden glass. Never blocked by bags, bedding or a blind | CALCULATED | Climate |
| Close of the bed place | Curtain with about 0.5 m² of gap; a tight door stands open and shuts on smoke only, 10 cm² of cracks at most, then a no-air sound within 60 s | SAF-14 | Interior, **N-01** |
| Way out | No garden part, tray or hose in the way from the bed down the stairs to the front door, nor at the two bed windows | SAF-40 | Interior |
| Indoor climate units | Neither hangs in the garden or in the bed place. **Each hangs bare, as the maker builds them: 150 mm free above, 120 at each side, underside 1,998 mm over fixed furniture**, electrical devices at least 1 m away, not beside the front door, **no seat below or within 1.5 m in the air stream** (05:28 UTC, provisional; replaces troughs and drained boxes). ACiQ EZ-09Z was planned; **no 120 V unit found states a gas sensor, so the house brings its own beside each** | ASSUMED | Climate |

## 2. Air, damp and smell

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Direction of the air | Outdoor air enters **the rooms** (all 15 L/s); a small fan moves 20 L/s of room air to the bed. **So the sleeper breathes air that has met garden air** (SAF-14, air page; before, 10 of the 15 L/s went straight to the bed) | Decided 2026-12-25 | Climate |
| When a fan stops | Exchanger: the spare fan brings 10 L/s. Bed fan: behind the curtain **1,380 ppm, the figure to use** (ICD-03 has 1,000), behind a shut door with 100 cm² of gap 2,700 to 8,770 (air page and ICD-03 use different leaks and gaps; **one sum is owed by climate**), so the door stands open. **A dead bed fan means nobody sleeps there.** The open bed window is for people awake: nothing stops a fall of about 2.2 m. **No child sleeps or plays in that bed, guests included** (project lead, 05:15 UTC) | CALCULATED, air page | Climate, **N-02** |
| Garden climate | 22 °C, 70% at most; in frost 66% at 0 °C outdoors, 55 at -10, 46 at -20, 38 at -30 | SIMULATED | Climate |
| Damp that crosses into the rooms | About 21 L/s swaps through the two openings at 2 °C difference: **about 8 L of water a day** with the garden at 22 °C and 70%, the rooms at 21 °C and 50%; about 6 L if the air trades more slowly at only 1 °C | CALCULATED | Climate dries it; garden may not add wet surfaces outside the glass |
| Sleeping place | 40 to 60% for 95% of the time, judged by itself | SYS-004 | Climate |
| Mushroom box | **Not in the first build** (project lead, 2026-12-25). If it comes back: 5 Pa or more below the room, and a rule for an open hatch | SAF-20 | Garden |
| Smell | No limit exists | none | Garden |
| Carbon dioxide | Plants give off carbon dioxide in the dark, while people sleep. Not in the night sums | still to be studied | Climate, **N-02** |

## 3. Light

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Lamps | Two banks, 40 and 60% of 760 W at most, from 6 to 22 h | CALCULATED | Garden |
| Growing area | **2.28 m², without the top shelf** (project lead, 05:02 UTC): nobody could reach it. Harvest, lamps, water and heat with the old area have to be read again | CALCULATED | Garden, layout |
| Light at the shelves | About 240 µmol/m²s, about 17,000 lux | CALCULATED, white lamps ASSUMED | Garden |
| Light at the pillow, 22 to 6 h | 1 lux or less | ASSUMED, `garden/recipes.md` | Garden |
| What follows | One in 17,000 is more than a curtain can hold back. **Dark means lamps off,** by a clock that does not need the server. Anyone who sleeps before 22 h or after 6 h has light: no blind is agreed | CALCULATED | Garden, interior, **N-04** |
| Green light for work at night | Not planned. The inspection lamp must not shine at the bed | none | Garden |

## 4. Sound

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| At the pillow, 22 to 6 h | 30 dBA from everything together | SYS-010 | Chief |
| The garden's share | Under 25 dBA in Sleep mode | SOURCED, owner's brief | Garden |
| Left for all the rest | 28.3 dBA: exchanger (23 to 28 dBA with two soft silencers, CALCULATED, so in the careful case it takes all of it), bed fan, climate units, refrigerator, water pump | CALCULATED | Climate |
| Garden pump | Floods 2 minutes in every 15, **day and night**. No sound value in any design | ASSUMED | Garden, **N-05** |
| Dosing machine | 55 dBA target. Runs from 8 to 20 h only (M-24) | ASSUMED | Garden |
| Outdoor climate unit | One hangs under the raised floor, about 1.7 m from the pillow. Its sound through the floor is still to be worked out | none | Climate, **N-05** |

## 5. Data and power

No signal goes from the bed to the garden. The lamp clock and the pump clock live in the garden controller; with it dead, lamps and pumps are off (safe for sleepers, not for roots). The dry-root alarm may sound at night: it is a warning, not one of the four danger sounds of SAF-44 (M-34).

## When one side fails

| Fault | Garden does | Sleeping place does |
| --- | --- | --- |
| Refrigerant leak in the garden or in a unit's box | Unit and lamps off, doorway fan stays off | Everybody leaves; heavy gas lies in the low rooms, on the way out from the raised bed. [Sequence 7](climate-sequences.md) |
| Fresh air to the bed stops | Nothing; plants add carbon dioxide at night | The other fan starts after 60 s; alarm at 2,000 ppm. Then a bed window wide open until the meter reads under 1,500, and **left open if a fan is dead**; too cold for that: leave (card 9). **N-44** |
| Garden too damp, no drying | Lamps off, vent opens if it is dry or cool enough outside | Rooms go to about 75% (SIMULATED, twin). Mold at the cold bed floor and windows is the risk |
| Garden pump or pipe leaks | Zone water off, floor strip | Dry, 1 m higher. The stairs may be wet |
| Lamp clock stuck on | Lamps stop at 32 °C only | Light and heat all night: a hand switch for both banks must be reachable without entering the garden. **N-04** |
| Fire in the garden | Lamps, pumps and fans off | Smoke gathers first in the raised part. Two linked alarms there. Way out: bed windows |
