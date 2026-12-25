# Where the dryer goes

**Overtaken, 2026-12-25: [garden-dryer.md](../gate-3/garden-dryer.md) wins. The garden place is dropped; the climate units and the fresh-air exchanger dry the house, provisionally.**

**Chosen, PROVISIONAL: a smaller dryer inside the closed garden, at its rear end over the drinking tank. The entrance cupboard gets no dryer.** The place counts only once a drawing shows the clearances below; if it fails, look for one outside the living space; the cupboard stays ruled out. Dehumidifiers do catch fire: one maker took back 1.56 million with at least 23 fires ([US recall, 2023](https://www.cpsc.gov/Recalls/2023/Gree-Recalls-1-56-Million-Dehumidifiers-Due-to-Fire-and-Burn-Hazards-Reports-of-At-Least-23-Fires), SOURCED). In the cupboard one would burn beside the way out and right under the control cabinet. Nothing here is bought, built or tested.

## The three, compared

Share of hours with 40 to 60% humidity in the rooms, full garden, SIMULATED (`sim/moisture/short_house.py`). SYS-004 asks for 95%.

| | Atlanta | Denver | Minneapolis | Phoenix | Seattle | A fire in it |
| --- | --- | --- | --- | --- | --- | --- |
| **1. In the garden, 470 W, garden held at 47%, fan 80 L/s** | 98.3 | 97.7 | 97.4 | **94.6** | 98.0 | Behind the garden's front, off the path from bed and rooms to the front door |
| 2. Same cupboard, metal lining, smoke sensor, cut-off; 580 W | 95.6 | 96.7 | 95.1 | **94.3** | 99.5 | Still beside the way out, under the controls. The lining holds heat but lets smoke through |
| 3. No dryer, one climate unit cools while the other heats | **52.7** | **92.8** | **63.1** | **91.2** | **58.3** | None, the safest for the door |

- **No dryer fails by far.** It also costs 4 to 11 kWh a day more, and needs both climate units all the time. With lamps at 60%: 77 to 94%.
- **The bath is no better place.** The free cabinet (300 x 500 x 450 mm) is too small for the dryers read, stands beside the shower, and is closer to the stairs of the bed.
- **The gain is something other than distance.** The cupboard's front is 1.4 m from the front door's opening, the garden place 1.7 m, and the garden place is about 1.5 m from the rear glass door. The gain is the closed front between fire and people, and that nobody walks past it from the bed to the front door. **Somebody at the rear does pass it on the way to the front door; for them the rear glass door is the way out.** The garden's front is plastic film and thin glass, far weaker than a fire wall: it delays smoke, for how long is still unknown, and the slot at 612 to 674 mm lets some through at once, right in front of the dryer unless it is closed there. SAF-10 asks for a way out that stays usable for at least 180 s: **still to be shown for a fire here.**

## What it needs

| | |
| --- | --- |
| Place | x 2,770 to 3,130, y 60 to 700, z 515 to 915 (outside measure with air around it) |
| Room | 150 mm to tank, side wall 1, front and tray are **missing** in the frozen plan: about 31, 68, 182 and 31 mm round the example. So: a steel box with a non-burning lining on all six sides, ducted in and out, with the makers' air. The slot shut by steel in front of it. The garden fan's flap falls shut without power. The rinse above it and the main switch opposite (0.8 m) must move or be shown to be reachable |
| Food | The root tray would have to go up about 550 mm; count its 0.23 m² of 2.28 as lost, about 40 g a day (CALCULATED by area). **Garden decides** |
| Fan between garden and rooms | **80 L/s instead of 30,** about 20 W (ASSUMED). The garden then passes 28 °C in up to 10% of the hours, peak 29.6. With 110 L/s and 50%: 0.4%, peak 28.5 |
| Dryer, as an example of size | [55 pints a day, 4.1 A at 115 V, 488 x 310 x 338 mm, 20 kg, R-410A, cETL listed](https://cdn.shopify.com/s/files/1/1429/0978/files/AlorAir_Sentinel_HD55S_WiFi_Specification.pdf) (SOURCED). 300 W did as well as 470 at 45% and 80 L/s in the simulation, so smaller is fine |
| Gas in it | One that is non-flammable. R-32 is out: 0.24 kg would mix to a quarter of the burnable limit in the garden, but burn near the leak |
| Weight | 20 kg and perhaps 8 kg of lined steel box (ASSUMED), 4 more than drawn |

**Conditions, all of them:** listed appliance, free of any recall list; the steel box above, no plastic film, leaf or tray within 150 mm of an unlined side (ASSUMED); splash cover, ground-fault breaker, own circuit; smoke sensor right above it that cuts its power by wire and starts every alarm; power off at any smoke alarm, at the refrigerant warning (3% of the burnable limit, about 0.35% by volume), battery gas, unknown gas and carbon monoxide; an overheat cut-off that a person resets; filter cleaned monthly. The garden fan stops and its flap shuts at the same alarms. It dries by itself without the garden fan only in the garden: with the fan dead the rooms get damp within days, which is no danger.

**Read by a separate reviewer:** also prefers the garden to the cupboard, but found the clearances missing; worked in above, second reading still due. **Still to be shown:** how fast such a fire grows in the wet garden, whether the drinking tank below survives it, how the front holds. The old finding "a dryer in the garden fails" was for 30 L/s and a garden at 60%; with more air it is overtaken.
