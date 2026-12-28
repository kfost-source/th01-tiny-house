# ICD-08: garden and sleeping place

**Brought up to main c2ab1f71 on 2026-12-28.** Sources: floor plan 5 (`reports/gate-2/plan-5.md`), `garden/recipes.md`, `reports/gate-3/drying-duct.md`, `garden-flap.md`, `slot-and-meltwater.md`, requirements SAF-14, SAF-20, SAF-25, SYS-004, SYS-010, older hand sums in `sim/interfaces/more_sheets.py`. **N-xx** points to [disagreements-2.md](disagreements-2.md).

**Nobody sleeps in the raised bed until its self-closing door is fitted and has passed its trials (SAF-14, card 4), and nobody sleeps aboard at all until the battery's gas path is proven.** Figures for a curtain below are for comparison only.

The bed lies over the truck, 1.06 m above the main floor, and looks along the garden. A curtain or a sliding door stands at its open edge. The garden is closed to the ceiling with glass panels. Its air goes to the rooms through one flap with fans and comes back through **one slot of 868 cm² at the foot that stays open always**; rooms and bed share their air while the bed door stands open.

## 1. Mechanical

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Garden openings | Slot at the foot of the front, 868 cm², 727 free past the root tray, at least 430 must stay free of leaves, bags and blind. Flap at the top, x 1,605 to 2,105, opens only with its fans | CALCULATED | Climate |
| Close of the bed place | **A tight door, still to be built: no sleeping before.** It stands open and shuts on smoke only, 10 cm² of cracks at most, then a no-air sound within 60 s | SAF-14 | Interior, **N-01** |
| Way out | No garden part, tray or hose in the way from the bed down the stairs to the front door, nor at the two bed windows | SAF-40 | Interior |
| Indoor climate units | Neither hangs in the garden or in the bed place. **Each hangs over a sloping tray with gas fans that always run** (ICD-03, section 3): 150 mm free above, 120 at each side, over fixed furniture, not beside the front door, **no seat below or within 1.5 m in the air stream.** Electrical boxes near a unit only on climate's conditions: closed, cables in one piece, and in place during the smoke and gas trial. ACiQ EZ-09Z was planned; **no 120 V unit found states a gas sensor, so the house brings its own beside each** | ASSUMED | Climate |

## 2. Air, damp and smell

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Direction of the air | Outdoor air enters **the rooms** (all 15 L/s); a small fan moves 20 L/s of room air to the bed. **So the sleeper breathes air that has met garden air** (SAF-14, air page; before, 10 of the 15 L/s went straight to the bed) | Decided 2026-12-25 | Climate |
| When a fan stops | Exchanger: the spare fan brings 10 L/s. Bed fan: behind the curtain **1,380 ppm, the figure to use** (ICD-03 has 1,000), behind a shut door with 100 cm² of gap 2,700 to 8,770 (air page and ICD-03 use different leaks and gaps; **one sum is owed by climate**), so the door stands open. **A dead bed fan means nobody sleeps there.** The open bed window is for people awake: nothing stops a fall of about 2.2 m. **No child sleeps or plays in that bed, guests included** (project lead, 05:15 UTC) | CALCULATED, air page | Climate, **N-02** |
| Drying | Climate units and exchanger, on at 55%, off at 52% (DEC-061) | SIMULATED | Climate |
| Garden climate | 22 °C, 70% at most; in frost 66% at 0 °C outdoors, 55 at -10, 46 at -20, 38 at -30 | SIMULATED | Climate |
| Damp that crosses into the rooms | With the flap shut only by the slot, a trickle; with the fans on, on purpose, 30 to 60 L/s, and dried there. The older figure of 8 L a day belonged to two open slots | CALCULATED, drying-duct.md | Climate dries it; garden adds no wet surfaces outside the glass |
| Sleeping place | 40 to 60% for 95% of the time, judged by itself | SYS-004 | Climate |
| Mushroom box | **Not in the first build** (project lead, 2026-12-25). If it comes back: 5 Pa or more below the room, and a rule for an open hatch | SAF-20 | Garden |
| Smell | No limit exists | none | Garden |
| Carbon dioxide | Plants give off carbon dioxide in the dark, while people sleep. Not in the night sums | still to be studied | Climate, **N-02** |

## 3. Light

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Lamps | Two banks, 400 W in all, 28 V, from 6 to 22 h | ASSUMED, `params/th01.yaml` | Garden |
| Growing area | **4.11 m²:** leaves 1.29, shoots 0.50, vines 1.55, roots 0.77 (`beds_plan5`) | CALCULATED | Garden, layout |
| Light at the shelves | About 240 µmol/m²s, about 17,000 lux | CALCULATED, white lamps ASSUMED | Garden |
| Light at the pillow, 22 to 6 h | 1 lux or less | ASSUMED, `garden/recipes.md` | Garden |
| What follows | One in 17,000 is more than a curtain can hold back. **Dark means lamps off,** by two clocks that need no server, plus a hand switch at the bed (wiring sheets). A blind comes down in the evening (DEC-043) for people who sleep at other hours | CALCULATED | Garden, interior, N-04: trial to come |
| Green light for work at night | Not planned. The inspection lamp must not shine at the bed | none | Garden |

## 4. Sound

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| At the pillow, 22 to 6 h | 30 dBA from everything together | SYS-010 | Chief |
| The garden's share | Under 25 dBA in Sleep mode | SOURCED, owner's brief | Garden |
| Left for all the rest | 28.3 dBA | CALCULATED | Climate |
| Counted so far | **30.4 to 33.1 dBA on damp nights, 36 to 37 in the careful case. SYS-010 is unmet** | CALCULATED, drying-duct.md | Climate, **N-05** |
| Garden pump | Floods 2 minutes in every 15, **day and night**. No sound value in any design | ASSUMED | Garden, **N-05** |
| Dosing machine | 55 dBA target. Runs from 8 to 20 h only (M-24) | ASSUMED | Garden |
| Outdoor climate units | Both on uprights at the rear wall, about 6 m from the pillow; the older place under the raised floor is gone | Design | Climate |

## 5. Data and power

No signal goes from the bed to the garden. The lamp clocks and the hand switch at the bed work by wire; the pump clock lives in the garden controller, and with it dead the pumps are off. The dry-root alarm may sound at night: it is a warning, not one of the four danger sounds of SAF-44 (M-34).

## When one side fails

| Fault | Garden does | Sleeping place does |
| --- | --- | --- |
| Refrigerant leak in the garden or in a unit's box | Unit and lamps off, doorway fan stays off | Everybody leaves; heavy gas lies in the low rooms, on the way out from the raised bed. [Sequence 7](climate-sequences.md) |
| Fresh air to the bed stops | Nothing; plants add carbon dioxide at night | The other fan starts after 60 s; alarm at 2,000 ppm. Then a bed window wide open until the meter reads under 1,500, and **left open if a fan is dead**; too cold for that: leave (card 9). **N-44** |
| Garden too damp, one unit lost | The other unit and the exchanger dry on; lamps down | Humidity leaves the band for some hours, worst in Minneapolis (92 to 93% of hours held, SIMULATED). Mold at the cold bed floor and windows is the risk |
| Garden pump or pipe leaks | Leak tape stops all loops and feed valves; the tray under the rack holds 60 L | Dry, 1 m higher. The stairs may be wet |
| Lamp clock stuck on | Second clock stops the lamps; heat switches at 30 °C | Hand switch at the bed. N-04 |
| Fire in the garden | Lamps, pumps and fans off | Smoke gathers first in the raised part. Two linked alarms there. Way out: bed windows |
