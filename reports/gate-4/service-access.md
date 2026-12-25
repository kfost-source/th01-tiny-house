# The 20 commonest service jobs in 10 minutes

> **On paper only. DO NOT BUILD FROM THIS.** Every minute is ASSUMED, nobody has done any of these jobs, and none of the changes is drawn. For the shorter gooseneck.

**Question:** the brief wants every serviceable part reachable within 10 minutes with common tools, and VT-19 asks it of the 20 commonest jobs. Three fit today. What brings the other 17 there, with almost no weight?

**Answer, if the changes can be drawn as described:**

| Verdict | Jobs |
| --- | --- |
| Fits, also at the slow end | **8:** three that fit already, plus diesel, alarm tests, hood and room filters, fresh-air filters, mushroom filter |
| Fits at the likely time, not when it goes slowly | **6:** wet corners, plant water, garden strainers, waste and grey tank, tyres and nuts, pump and water filter |
| Cannot be said yet | **2:** filter of the garden climate unit, drains of both climate units. Both hang on a manual nobody here has read |
| **Cannot** | **4:** see below |

All changes together weigh **about 3 kg** (-2 to +11) and cost **about $600** ($200 to $1,450). [Every job, step, weight and price](../../sim/service/access.md). Rebuild: `python sim/service/access.py`.

**VT-19 stays not met.** A job counts only when CAD shows a hand, a tool and the removed part getting in and out, and somebody has done it on a mock-up.

## The four that cannot

| Job | Minutes | Why |
| --- | --- | --- |
| Drain all water before frost | 19 | **The older 11 minutes counted only drinking tank, pipes and heater.** Shower pan, flush cup, feed tank, garden tanks and both dirty tanks must run empty too. SAF-22 asks for 10 minutes. This is the one that matters: it is done in a hurry, in the cold |
| Dosing machine: calibrate, safety test, clean | 240 | Its own routine, and the machine stays unchanged (DEC-002). It can be reached in 2 minutes |
| Clean the roof panels | 25 | 4 m up, from a platform that does not travel with the house. Rain does most of it |
| Fill plant food and acid | 11 | Three food tanks filled from packs, two bottles and the acid. Split into two visits, each fits |

**Frost drain, what would help most:** keep the house from needing it. Emptying the dirty tanks and lowering the garden water when a cold week is forecast, not on the last evening, leaves about 9 minutes. That is a habit, not a design, so it does not count as met. The water and climate work decide.

Proposed wording for the requirements role, not applied: any serviceable part can be reached within 10 minutes; the whole job fits in 10 minutes for a named list. Only the owner can accept the exceptions, because the 10 minutes come from the brief.

## What to draw, by place

1. **Water filters beside the drinking tank, two compartments with a wall between:** pump strainer and water filter in one, three garden strainers in the other, a tray and valves in each, 600 mm free in front with the seat folded. **Two problems:** the space there is only about 280 mm wide, and the 1,110 x 90 mm opening at the floor must stay free, because leaking refrigerant leaves by it.
2. **Garden climate unit:** its free end toward the aisle, 100 mm clear, so that a bendable filter pulls out there. A cleaning branch at the drain of each unit, reached from the aisle. The gas trough is left alone.
3. **Fresh-air exchanger** opens toward the aisle, below 2.0 m.
4. **Cupboards on outside walls that carry nothing: no back panels,** 20 mm gap taken from their depth. Not the two kitchen cupboards, which carry the power bay. The bed base lifts in one piece.
5. **Grey tank with a 50 mm valve and the same coupling as the waste tank,** both reached from one side if possible.
6. **One filter for all mushroom boxes,** changed from outdoors, not on the wall of the fresh-air intake. This is the heaviest change, 1 kg or more with its ducts: first to go if weight is short.
7. **Fuel filler at waist height,** tray for the whole tank, valve against siphoning.
8. **A drain valve on the garden tanks,** higher than the grey tank, with an open drop and a dry trap.

## Ideas dropped because they would do harm

- **Swapping whole fuel cans:** loses 5 of the 25 L reserve (SAF-22) and may void the can's listing (SAF-42).
- **One outlet for both dirty tanks:** 2 to 3 m of extra pipe past battery and axles, and waste could run back into the grey tank.
- **All frost drains at one low point:** a dead pipe of 2 m or more, against 1 m in SAF-12.
- **An end cap on the gas trough:** a forgotten cap would let gas fall at one end (SAF-25), and the trough is not the water drain anyway.

## Checked, and what this does not cover

- **A separate reviewer had 10 findings,** all acted on. They cut the count from 18 of 20 to 14, and from 15 to 8 at the slow end: the pump gives 5 L a minute, not 10; the frost drain had left out half the house; the plant food was missing. The corrected version was tested, not reviewed again.
- Each job keeps the spread of today's guess, so no change looks better by a narrower range.
- `tests/test_service_access.py`: minutes are the sum of the steps, every job has an answer, weight stays near zero.
- No price was looked up; all ASSUMED.
- Rarer jobs are unchanged: a blown fuse in the power bay, an inverter or a battery pack still need professionals.
- The older table for both trailers stays in [service-and-setup.md](service-and-setup.md).

**Next:** the list above goes to layout, water and climate; the climate unit's manual must be read; then a cardboard mock-up of the water filters and the garden end.
