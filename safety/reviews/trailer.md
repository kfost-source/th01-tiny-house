# Question sheet: trailer

**For:** an engineer who designs trailers of 10,000 to 14,000 lb. **Covers:** frame, hitch, axles, tyres, brakes, chains, stability, plate and lights. **Rules:** SAF-03 to 07, 27, 28, 30 to 32, 38, LEG-01, LEG-03.

**Status: Concept, a draft to keep unsent.** The trailer is a gooseneck of about 7.4 m (owner, 2026-12-25). Frame version 1.1 is drawn (`reports/gate-2/frame-v1-1.md`); the axle hangers wait for a redesign.

## What you receive

| Item | Now | Must be ready first |
| --- | --- | --- |
| Frame drawing with welds | `chassis/frame-v1.yaml`, `reports/gate-2/frame-v1-1.md` | New axle hangers |
| Axle hangers | `reports/gate-2/axle-hangers.md` (DEC-074), holds three lives on paper, misses the code's extra factor at the rear | PT-58, and a word on that factor |
| Rear guard with crush tubes, guard under the battery | `reports/gate-2/frame-v1-1.md`, `reports/gate-3/battery-guard.md` | PT-57 and PT-54 |
| Weight and balance, every loading | `params/th01.yaml`, revision 33 | Reviewed final figures |
| Strength and life | `reports/gate-1/neck-frame.md` | Repeat with the new hangers |
| Sway, bends, braking | `reports/gate-2/sway-88.md` | Newest axle places, wet braking |
| Parts with ratings: coupler, axles, tyres, brakes, anti-lock, chains | Few chosen | Maker's sheets |
| Which truck, with its manual page | None chosen | One exact truck version |

## What we already know is wrong or thin

- By a hand sum the house brakes may lock a wheel at 0.27 g in a dry bend with uneven load, 0.17 g wet. A locked wheel swings the house out. We count on a trailer anti-lock system that we know only from shop pages.
- Lane keeping when braking on a wet road is **still to be shown**. The provisional towing speeds in the wet are our own guess.
- The frame's 80,000 km rest on a ride of 0.20 g that is itself modelled as 0.17 to 0.23.
- The open hitch beam first drawn for the gooseneck failed in twist; a closed box replaces it, review still due.
- **The axle hangers hold three road lives on paper since they have knees,** 0.92 of the limit; with the code's factor of 1.35 the rear one stands at 1.30.
- On paper the house weighs 5,628 kg in the middle of the estimates, 42 under the 5,670 kg (12,500 lb) limit; the likely weights add up to 5,544. The label weight and every rating have next to no reserve.
- The rear guard holds 350 kN only if its crush tubes start to fold at 215 kN or less each.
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
| T12 | May the axle's maker weld hanger plates all round the axle tube, with edges ground? Which life and which factor do you ask for? | |
| T13 | May two climate units of 50 kg and the entry steps' holders ride on the rear, and what do you want shaken first? | |

**Counts as a change:** weight over the label, axle place, tyre, brake, hitch, wheelbase or type of truck, a hole or weld in the frame.
