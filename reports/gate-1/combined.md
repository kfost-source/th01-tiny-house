# Gate 1 studies combined

> 2026-12-24, later: the mass, space and revision figures on this page are those of the first combination. The present ones are in `reports/STATUS.md`: 4,368 kg, 3.7% margin, 286 kg short, revision 7. The floor plan now fits (DEC-013).

**Question:** do the five Gate 1 studies still hold when they share one set of numbers?
**Answer:** mostly. The house stays under 10,000 lb but misses the 10% mass margin by 28 kg, and the garden misses 800 g/day. Keeping the plants' water costs a little food, because electricity runs out first. CALCULATED and SIMULATED from mostly ASSUMED inputs. Shared numbers: `params/th01.yaml`, revision 3.

## The design as it stands

| Item | Value | From |
| --- | --- | --- |
| Finished body | 6,700 x 2,420 mm, 13.8 m² of inside floor | DEC-004, DEC-005 |
| Overall length | 8.6 m, with a tongue 0.3 m longer | DEC-012 |
| Walls and floor / roof | 135 mm XPS / 120 mm PVC foam, thin glass-epoxy skins | DEC-005 |
| Roof | Five light solar panels, 2 m² skylight, fan, Starlink | DEC-006 |
| Solar | 2.15 kW on the roof, 3.44 kW on the ground, 5.59 kW in total | DEC-006 |
| Garden air | Closed garden, dehumidifier, mini-split and a damper | DEC-007 |
| Dosing | The current full-size machine, over the axles, empty on the road | DEC-002 |

## Mass

| Line | First budget, kg | Now, kg | Why |
| --- | --- | --- | --- |
| Chassis | 620 | 630 | Longer tongue |
| Shell | 930 | 956 | Wall study at 2,420 mm |
| Battery | 290 | 316 | Real pack weights |
| Solar | 240 | 200 | 13 light panels. Ground anchors not included |
| Garden and dosing | 260 | 318 | Current dosing machine |
| Eight other lines | 1,320 | 1,320 | Still to be studied |
| Travel water and cargo | 370 | 370 | |
| **Ready to tow** | **4,030** | **4,110 (9,061 lb)** | |
| **Margin under 4,536 kg** | 11.2% | **9.4%, 28 kg short of the rule** | |

The studies quoted 8.5% and 8.7% because each changed only its own lines. This sum replaces them.

## Food against water

Rerun on floor plan B on 2026-12-24, with the climate electricity of the heat and water model (`garden/closed_or_vented.py`). It replaces the first table, which charged too much for drying in warm months.

| City | Largest harvest, damper in use | Damper shut, water kept | Cost of keeping the water |
| --- | --- | --- | --- |
| Denver | 603 | 583 | 20 |
| Phoenix | 619 | 592 | 27 |
| Seattle | 463 | 454 | 9 |
| Atlanta | 516 | 495 | 21 |
| Minneapolis | 473 | 459 | 14 |

Grams a day, averaged over twelve months, expected yields. A month that cannot run at least at winter level counts as 298 g, partly on outside power. The damper lets the house choose day by day.

**More shelves do not reach 800 g/day while the water is kept.** With two more square meters the best month gives 771 g/day closed, against 835 with the damper in use. With four more, 815 and 934. Electricity is what runs out.

## Do the studies agree with each other?

| Check | Result |
| --- | --- |
| Daylight with the inside narrowed by 137 mm walls instead of 100 mm | Pass share stays at 94 to 96%. This does not show the real effect of thick walls: the model has no deep window openings, which darken a room |
| Sway with the combined 4,110 kg, machine over the axles | 2.5% of the swing left at 105 km/h and 0.6% at 88. Limit 5%. Tongue load 1,069 lb, limit 1,100. Design towing speed stays 88 km/h |
| The same with 10% of the cargo at the rear wall | 3.7% and 0.8%, passes |
| Machine left full of liquid | 4,169 kg, margin 8.1% |
| Drying limit raised from 28 to 36 L/day | Expected harvests in the five cities do not change; more shelves in dry places give up to 9% more |
| Heat, moisture and water model on revision 3 | Same results. It already used the wall study's values |

## What does not hold yet

1. **Mass:** 28 kg over the margin rule, before ground anchors and house tie-downs, a larger waste tank, a 25 L tank for caught water, mounts for the dosing machine and any fire lining. Nine of the 13 empty-mass lines still rest on first guesses.
2. **Food:** SYS-014 fails in every city. Two more square meters of shelves would reach it only in the best months, and only if the garden is vented and its water lost. That adds about 50 kg and 5 kWh/day. Keeping the water as well needs more solar power.
3. **Humidity rests on an assumption.** If walls and furniture hold a third of the assumed moisture, 89 to 97% of hours pass with the best controls, against 95% asked.
4. **Sway at 105 km/h is not secure.** With the assumed inputs varied, only 71% of combinations met the limit (run on earlier masses).
5. **Winter power:** Minneapolis and Seattle need outside power for part of the winter, up to 9 kWh/day. If the mini-split fails in deep cold, the house freezes: a backup heater is needed.
6. **Tie-downs:** by hand sum the empty parked house could tip in a side wind near 30 m/s.
7. **Summer failure of cooling:** rooms could reach about 41 °C in Atlanta and 49 °C in Phoenix.
8. **Space:** it is still to be shown that the garden, dosing machine, tanks and people fit in 13.8 m². The machine and the tanks both want the place over the axles.
9. **Legal and fire:** NFPA 1192 is unread, and no fire engineer has judged the foam walls.

## Rerun

`python tools/rebuild.py`, then the study scripts. The tables in the towing and wall core reports were made on the first baseline. To repeat them, set `TH01_PARAMS` to `reports/gate-0/params-gate0.yaml`. The combined towing run is `sim/towing/dosing_machine.py` on the live file.

**Independent review:** a separate reviewer made 8 findings, all acted on or stated here. The largest: the first draft said more shelves would reach 800 g/day without saying that this loses the water.

**Next:** the layout. It must place the machine, tanks, garden and people, and then the masses and sway are run again.
