# Battery beside the front door or behind the wheels?

**DRAFT, for the choice of the trailer. Hand sums and judgement; no crash or fire simulation, no test. Nothing here says that a place is safe.**

**Result: behind the wheels is better for people in both houses, but only with conditions, and today none is met.** People asleep keep the front door and their windows. **People at the table sit above the box and next to its way out:** by our own 1 m rule they lose both ways. So the floor above the box and under the aisle must hold a pack fire back for 30 minutes (SAF-01). That is the biggest open point.

- **Shorter gooseneck: not with 63 mm to the rear wall.** There is a better spot: axles at 5.67 m give 209 mm to the inside of the wall, about 346 mm to the outer rear edge, and 17.3% on the hitch. That is past the 5.60 m allowed now; the trailer thread must say whether it works.
- **Bumper-pull:** about 1.0 m of room goes with axles near 7.93 m and 14.3% on the hitch. At 7.50 m there is 1.43 m but only 10.2%.

| | Beside the front door | Behind the wheels |
| --- | --- | --- |
| **Parked, battery fire, asleep** | **Bad.** 80 mm (gooseneck) or 35 mm (bumper-pull) from the main way out. The bed windows remain | **Better.** 1.7 to 2.3 m from the door. Front door, bath and bed windows stay |
| **Parked, battery fire, at the table** | Rear way out stays, where there is one: the gooseneck's rear window | **Bad.** The box is under table and aisle; the rear way out is beside it |
| **Other fires** | Kitchen and door are near | The diesel heater and its fuel were planned here. **They must leave** |
| **Road, hit from behind** | Far from the crash | 63 mm: hit in almost every real rear crash. About 1 m: much later |
| **Road, tyre or wheel** | Ahead of the wheels: less is thrown at it | **Right behind the tyres.** Torn tread or a burning brake reaches it |
| **Who is hurt** | People asleep or at home | On the road nobody is in the house. At risk: the people in the car that hits it, helpers, the truck's crew later |

**Why sleepers weigh most (our judgement).** Awake people get a gas alarm and move at once; sleepers need 50 to 80 s. People spend thousands of hours a year in the house and none of them on the road. We found no figures for how often either fire happens.

## Room behind the box, and what it is worth

| Axles behind the hitch | Gooseneck: to the inside of the wall / hitch share | Bumper-pull |
| --- | --- | --- |
| 5.55 m, as drawn / 7.50 m | 326 mm / 15.9% | 1,426 mm / 10.2% |
| 5.60 / 7.74 | 276 / 16.5% | about 1,190 / 12.5% |
| **5.67** / 7.93 | **209 / 17.3%** | about 1,000 / 14.3% |
| 5.81 | 63 / 19.1% | |

CALCULATED with layout's `battery_places.py` by the reviewer; the outer rear edge is 137 mm further. The newest chassis weights are not in it.

**With a guard behind the rail ends** (trailer thread, 2026-12-25: about 250 mm, both trailers that much longer) the box is about **596 mm** from the outer edge in the gooseneck at 5.67 m and about **1.39 m** in the bumper-pull at 7.93 m. Both axle places hold for strength, says that thread; the frame's life is being worked out again.

- **For the crash alone the gooseneck at 5.67 m is then acceptable to us on paper,** well past the 300 mm line, as long as the guard is really built. The 63 mm place would come to about 450 mm, but we still advise against it: once the guard's 125 mm are used up, almost nothing is left before the box.
- **The proven speed does not change:** 25 and 20 km/h, because the guard's work is what the rule asks, not its length.
- **What decides now is the fire barrier under table and aisle,** the same in both houses.

**How much crash that takes** (`sim/safety/rear_crash.py`, CALCULATED; standing truck and house of 8.7 t, half the work goes into the striker's front, ASSUMED):

- **A guard that just meets the truck trailer rule is used up at 25 km/h (car of 2 t), 20 (pickup, 3.5 t) or 12 km/h (truck, 36 t).** Beyond that everything is still to be proven.
- **63 mm:** used up at 13 to 27 km/h by a car, 11 to 21 by a pickup. A bump in town reaches the pack.
- **If** the house's end went on pushing back with 350 kN: 346 mm would last to 62 km/h (car), 50 (pickup), 30 (truck); 1.14 m to 113, 91 and 54. No rule asks for that and no part of ours is designed for it. The rails, hit end-on, might also not crush at all and push straight on. So read these as an order, not as speeds.
- **Heights fit badly:** the box hangs about 305 to 700 mm above the road, about where car fronts hit.
- **What the pack does when crushed.** It is iron phosphate, the calmer kind. Small cells of this kind crushed fully charged smoked and reached 67 to 174 °C but did not set fire to gas around them ([NIOSH](https://stacks.cdc.gov/view/cdc/228070/cdc_228070_DS1.pdf)); a review of nail tests calls them hard to ignite ([review](https://www.mdpi.com/2313-0105/12/2/74)). **For a 100 Ah pack in a crash we found nothing.** A short circuit across crushed cables, burnable gas and a fire hours later must be expected.

## What rules say

No rule found is written for a house battery in a trailer. We borrow:

- **300 mm:** the UN rule for electric cars lets a battery pass by a simple crush test only if it sits at least 300 mm ahead of the vehicle's outer rear edge and 420 mm behind the front; nearer to the rear, its maker must prove it separately ([UN R100](https://www.mlit.go.jp/jidosha/un/UN_R100.pdf), 6.4.2). For cars and vans, not trailers.
- **Guard:** from a rated weight of 10,000 lb (4,536 kg) trailers need a rear guard. It must stand 50 kN at single points and 350 kN spread out, take up 20 kJ within 125 mm, and sit 560 mm or less above the road ([49 CFR 571.223](https://www.law.cornell.edu/cfr/text/49/571.223): forces in S5.2.1, the 20,000 J in S5.2.2(a)(1), the height in S5.2.2(a)(2); also in the [test procedure](https://www.nhtsa.gov/sites/nhtsa.gov/files/2023-12/TP-223-01.pdf)). A guard that stands more than 700 kN need not show the 20 kJ (S5.2.2(b)). "Temporary living quarters" are exempt ([rule](https://www.law.cornell.edu/cfr/text/49/571.224)). Whether this house counts as that: the legal thread's open point. **It guards people in cars from sliding under, not batteries.**
- **After a crash test, electric vehicles up to 4,536 kg and heavy electric school buses must show no fire for one hour** ([US rule of 2024](https://www.govinfo.gov/content/pkg/FR-2024-12-20/pdf/2024-28707.pdf)). A fair target for our box.
- **RV low-voltage standard:** batteries fastened and protected against damage; lithium systems listed. No crash test was found in it ([ANSI/RVIA LV, 2020, stored copy](https://ia801909.us.archive.org/9/items/ansi-rvia-lv-standard-for-low-voltage-systems-in-conversion-and-recreational-vechicles/ANSI%20RVIA%20LV%20-%20Standard%20for%20Low%20Voltage%20Systems%20in%20Conversion%20and%20Recreational%20Vechicles.pdf)).

## What the place behind the wheels asks for

1. **A fire barrier under the whole floor above it, aisle and table included:** under 60 °C on top for 30 minutes, no gas inside, tested. Without it this place is not better.
2. **At least 300 mm from the box to the outer rear edge,** more wished, with nothing hard in it: no hitch, jack, step or climate unit that would be pushed in like a ram.
3. **A rear guard tied to both rails,** to the figures above, even if the law does not ask. The mass budget of the gooseneck study carried 35 kg for guard and tape; whether today's lists still do must be checked.
4. **A steel shield between tyres and box,** and wheel or brake heat warning before stops. Weight still unknown.
5. **A closed box between the rails, fastened to them and not to the floor.** Our wish (ASSUMED, no rule read): it holds 20 g along the road, 62 kN for 316 kg, and also loads sideways, upward and in a roll-over, which are not set yet. Beside the box there is only about 0.5 m and no guard.
6. **Fuses inside the box at the packs,** cables leaving to the front, and the red switch reachable with the rear crushed.
7. **No diesel, heater or gas in the same bay.**
8. **Vent at the side, 1 m from every way out** (SAF-01), and the rear way out marked "not in a battery fire".
9. **After any rear hit:** park outdoors, away from houses, nobody sleeps in it until a technician has looked. A line for the handbook.

**Price of it:** the place takes weight off the hitch (table above). Sway comes first: if the trailer thread cannot reach a stable share, this place is out, whatever the fire says.

## If it cannot move

Beside the door is acceptable to us only with a tested fire box, a vent on the far side, and a second full way out in the living part that does not pass it. None of the three exists.

## Still unknown

Side crashes and a roll-over are still to be looked at. Flooding, theft and what helpers would meet are still to be studied. The stiffness of the house's end is a guess that decides all speeds. Rules were read through a page reader that summarises, partly from stored copies. A crash engineer and a fire engineer must judge. Checked once by a separate reviewer, 6 findings, acted on; the corrections still need a second review.
