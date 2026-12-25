# The 20 commonest service jobs in 10 minutes

> **On paper only. DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** Every minute is ASSUMED, nobody has done any of these jobs, and none of the changes is drawn. For the shorter gooseneck.

**Question:** the brief wants every serviceable part reachable within 10 minutes with common tools, and VT-19 asks it of the 20 commonest jobs. Three fit today. What brings the other 17 there, with almost no weight?

**Answer, if the changes can be drawn as described:**

| Verdict | Jobs |
| --- | --- |
| Fits, also at the slow end | **7:** three that fit already, plus alarm tests, hood and room filters, fresh-air filters, mushroom filter |
| Fits at the likely time, not when it goes slowly | **4:** wet corners, plant water, waste and grey tank (just), tyres and nuts |
| Cannot be said yet, because no place is shown | **5:** garden strainers, pump and water filter, diesel filler, filter of the garden climate unit, drains of the climate units |
| **Cannot** | **4:** see below |

**So 11 of 20 fit on paper, up to 16 if the five places can be found.** All changes together weigh **about 4 kg** (-2 to +12) and cost **about $600** ($235 to $1,550), those for the five open jobs and the frost drain included. [Every job, step, weight and price](../../sim/service/access.md). Rebuild: `python sim/service/access.py`.

**VT-19 stays unmet.** A job counts only when CAD shows a hand, a tool and the removed part getting in and out, and somebody has done it on a mock-up.

## The four that cannot

| Job | Minutes | Why |
| --- | --- | --- |
| Drain all water before frost | 38 (21 to 69) | **The older 11 minutes counted only drinking tank, pipes and heater.** The garden's 155 L, both dirty tanks, the dosing machine and the filters hold water too, and the dirty water needs a sewer. SAF-22 asks for 10 minutes. This is the one that matters: it is done in a hurry, in the cold |
| Dosing machine: calibrate, safety test, clean | 240 | Its own routine, and the machine stays unchanged (DEC-002). It can be reached in 2 minutes |
| Clean the roof panels | 25 | 4 m up, from a platform that does not travel with the house. Rain does most of it |
| Fill plant food and acid | 11 or more | Three food tanks filled from packs, up to twelve, two bottles and the acid. The acid alone would take about 8; the plant food has not been timed |

**Frost drain, the way out:** SAF-22 lets waste, grey and garden tanks keep their water if they survive freezing solid or stay above 0 °C for 24 hours without burner and house power. **That is the first thing for water and climate to try,** with the dosing machine in the same warm space. Then only the clean side is left, about 8 to 9 minutes by two separate paper sums.

Proposed wording for the requirements role, not applied: any serviceable part can be reached within 10 minutes; the whole job fits in 10 minutes for a named list. Only the owner can accept the exceptions, because the 10 minutes come from the brief.

## The climate units' filters: every two weeks, from the front

The manual of the chosen model could not be opened. A [sister model of the same brand](https://cdn.shopify.com/s/files/1/0696/7174/7813/files/ACiQ-9000-BTU-24-point-6-SEER2-Single-Zone-Wall-Mounted-Mini-Split-System-Installation-and-Owners-Manual.pdf) says: lift the front panel, pull the filter out by its tab, wash it, dry it, and do so **every two weeks**, not once a month as we had it. It tests the drain by pouring a little water into the pan behind the filter (SOURCED for the sister model, ASSUMED for ours).

- **Room unit:** fits, with a dry spare filter.
- **Garden unit:** it hangs behind the vines, and this job comes 26 times a year. Best: a place where a person can stand in front of it. Second: a bendable filter pulled out at its free end, which is our own idea and needs the maker's word.

## What to draw, by place

1. **Water filters beside the drinking tank, two compartments with a wall between:** pump strainer and water filter in one, three garden strainers in the other, a tray and valves in each, 600 mm free in front with the seat folded. **No place yet:** the space there is only about 280 mm wide, and the 1,110 x 90 mm opening at the floor must stay free, because leaking refrigerant leaves by it.
2. **Garden climate unit:** its front reachable by a standing person every two weeks; if that is not possible, its free end toward the aisle, 100 mm clear. A capped cleaning branch above the waterless valve of each drain, reached from the aisle. The gas trough is left alone.
3. **Fresh-air exchanger** opens toward the aisle, below 2.0 m.
4. **Cupboards on outside walls that carry nothing: no back panels,** 20 mm gap taken from their depth. Not the two kitchen cupboards, which carry the power bay. The bed base lifts in one piece.
5. **Grey tank with a 50 mm valve and the same coupling as the waste tank,** both reached from one side if possible.
6. **One filter for all mushroom boxes,** changed from outdoors, not on the wall of the fresh-air intake. This is the heaviest change, 1 kg or more with its ducts: first to go if weight is short.
7. **Fuel filler at waist height** for the 5 L tank under the floor on the door side: 1 m from the exhaust and from every way out, a tray for 110% of the largest can, a valve against siphoning.
8. **A drain valve on the garden tanks,** higher than the grey tank, with an open drop and a dry trap.

## Ideas dropped because they would do harm

- **Swapping whole fuel cans:** loses 5 of the 25 L reserve (SAF-22) and may void the can's listing (SAF-42).
- **One outlet for both dirty tanks:** 2 to 3 m of extra pipe past battery and axles, and waste could run back into the grey tank.
- **All frost drains at one low point:** a dead pipe of 2 m or more, against 1 m in SAF-12.
- **An end cap on the gas trough:** a forgotten cap would let gas fall at one end (SAF-25), and the trough is not the water drain anyway.

## Checked, and what this does not cover

- **A separate reviewer looked twice,** 10 and 8 findings, all acted on. The count fell from 18 of 20 to 14 and then to 11: jobs without a shown place no longer count, and the frost drain grew from 11 to about 38 minutes. The last corrections were tested, second review still due.
- **Alarm tests:** within the 10 minutes, but SAF-41 asks for 5, which is met only at the likely time and with seven alarms (ASSUMED).
- Each job keeps the spread of today's guess, so no change looks better by a narrower range.
- `tests/test_service_access.py`: minutes are the sum of the steps, every job has an answer, weight stays near zero.
- No price was looked up; all ASSUMED.
- Rarer jobs are unchanged: a blown fuse in the power bay, an inverter or a battery pack still need professionals.
- The older table for both trailers stays in [service-and-setup.md](service-and-setup.md); its minutes for frost and set-up are too low.

**Next:** the list above goes to layout, water and climate; layout looks for places for the filters, the fuel filler and the garden unit; then a cardboard mock-up of the water filters and the garden end.
