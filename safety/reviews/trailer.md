# Question sheet: trailer

**For:** an engineer who designs trailers of 10,000 to 14,000 lb. **Covers:** frame, hitch, axles, tyres, brakes, chains, stability, plate and lights. **Rules:** SAF-03 to 07, 27, 28, 30 to 32, 38, LEG-01, LEG-03.

**Status: Concept. Not ready to send.** The trailer is a gooseneck of about 7.4 m (owner, 2026-12-25). Its frame is being made heavier after a review.

## What you receive

| Item | Now | Must be ready first |
| --- | --- | --- |
| Frame drawing with welds | Old bumper-pull only (`cad/chassis/`) | Chosen frame, weld sizes, steel grade |
| Weight and balance, every loading | `sim/weight/finalists/` on `gate1/weight-gooseneck` | Reviewed final figures |
| Strength and life | `reports/gate-1/neck-frame.md` on `gate1/neck-frame` | Repeat for the chosen frame |
| Sway, bends, braking | `reports/gate-2/sway-88.md` on `gate2/sway-105` | Newest axle places, wet braking |
| Parts with ratings: coupler, axles, tyres, brakes, anti-lock, chains | Few chosen | Maker's sheets |
| Which truck, with its manual page | None chosen | One exact truck version |

## What we already know is wrong or thin

- By a hand sum the house brakes may lock a wheel at 0.27 g in a dry bend with uneven load, 0.17 g wet. A locked wheel swings the house out. We count on a trailer anti-lock system that we know only from shop pages.
- Lane keeping when braking on a wet road is **still to be shown**. The provisional towing speeds in the wet are our own guess.
- The frame's 80,000 km rest on a ride of 0.20 g that is itself modelled as 0.17 to 0.23.
- The open hitch beam first drawn for the gooseneck failed in twist; a closed box replaces it, review still due.
- On paper the house weighs about 12,500 lb or more with everything aboard, before savings. The label weight and every rating have next to no reserve. (Today, before the weight plan.)
- Chains have no sum at all. No burst-tyre run exists.

## Questions

| No. | Question | Answer, reason |
| --- | --- | --- |
| T1 | Do you accept frame, neck and their welds for the weight on the label, for 80,000 km? Which weld class? | |
| T2 | Which weight may the plate show, and which part sets it? | |
| T3 | Are the axle places and the hitch share right? How far may loading move them before it must not be towed? | |
| T4 | Is our sway model believable? Which road test do you want before anyone tows it in traffic? | |
| T5 | Does this anti-lock system work with these axles and hubs? What may the driver never do in the wet? | |
| T6 | Is 55 mph the right limit? Do you set a lower one for rain, wind or slopes? | |
| T7 | Are coupler, chains and breakaway right, and does the house stay behind the cab if the coupler opens? | |
| T8 | Does the house clear the truck in a tight turn on a slope? | |
| T9 | Does this trailer need the rear guard, tape and extra side lamps? Do our drawings meet them? | |
| T10 | What must be checked before each trip, at 80 km and each year? | |
| T11 | Who may weld it, and which inspection do you want? | |

**Counts as a change:** weight over the label, axle place, tyre, brake, hitch, wheelbase or type of truck, a hole or weld in the frame.
