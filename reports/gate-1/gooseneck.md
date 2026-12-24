# Gooseneck trailer study

> 2026-12-24. Status: Concept. The limit is now 12,500 lb (5,670 kg), set by the owner. Decision: DEC-020. Files: `sim/gooseneck/`.

**Question:** which trailer should carry the house now that a gooseneck and 12,500 lb are allowed, and what must the truck be able to do? (SYS-001, VT-01, VT-05)
**Answer:** a **gooseneck with the bed area over the truck, 8.4 m long,** confirmed by the owner. It forgives wrong loading better than the longer bumper-pull and has 17.2 m² of inside floor instead of 13.8, but 5.0 m² of that is only 1.38 m high. **The house would weigh about 5,147 kg (11,347 lb): 9.2% under the limit, 44 kg short of the 10% rule**, before any new garden or power equipment. A longer bumper-pull would be 410 kg lighter; it is the way back. The neck and its corner are in `neck-frame.md`. The raised part was cut by 200 mm at its front end to save weight.

![Side view and tight turn](../../sim/gooseneck/gooseneck.png)

## The five trailers

House with everything it carries now, plus a rear guard and reflective tape. Frames sized for the full 5,670 kg. CALCULATED from ASSUMED sections and places; swing SIMULATED.

| | A. Bumper-pull, made stronger | E. Bumper-pull, 8.0 m body | B. Gooseneck, open neck | **C. Bed over truck** | D. Bed over truck, long |
| --- | --- | --- | --- | --- | --- |
| Overall length | 8.6 m | 9.9 m | 8.7 m | **8.4 m** | 9.15 m |
| Floor with full height | 13.8 m² | 16.6 m² | 13.8 m² | **12.2 m²**, less the stairs | 13.8 m², less the stairs |
| Raised floor, 1.38 m high | none | none | none | **5.0 m²** | 5.0 m² |
| Chassis with axles, likely (range) | 926 kg (787 to 1,139) | 958 (814 to 1,178) | 1,314 (1,117 to 1,616) | **1,250 (1,062 to 1,537)** | 1,268 (1,078 to 1,560) |
| House, likely | 4,554 kg | 4,737 kg | 4,942 kg | **5,147 kg** | 5,253 kg |
| Under the limit | 19.7% | 16.4% | 12.8% | **9.2%** | 7.4% |
| Against the 10% rule | 549 kg to spare | 366 to spare | 161 to spare | **44 short** | 150 short |
| The same with the heavy end of the chassis | 336 to spare | 145 to spare | 141 short | **332 short** | 441 short |
| Planned load on the hitch | 13%, 1,305 lb | 13%, 1,358 lb | 19%, 2,070 lb | **19%, 2,156 lb** | 19%, 2,200 lb |
| First, easy sway test: swing left at 105 km/h, planned / a tenth of the cargo at the rear (limit 5%) | 0.7 / 0.9% | 1.3 / 1.7% | 0.0 / 0.1% | **0.4 / 0.5%** | 0.5 / 0.6% |
| Easy test: guessed input sets that pass at 105 / 88 km/h. **Do not compare trailers with this row,** see the harder tests below | 92 / 100% | 79 / 100% | 100 / 100% | **100 / 100%** | 99 / 100% |
| Tightest gap to the cab, 8 ft bed, level ground | not checked | not checked | 1,177 mm | **158 mm** | 158 mm |

**Scores,** 0 to 10, by judgement: safety 35%, space for people and food 25%, mass 25%, effort 15%.

| | Safety | Space | Mass | Effort | Total |
| --- | --- | --- | --- | --- | --- |
| A | 7 | 5 | 9 | 9 | 7.3 |
| E | 7 | 8 | 7 | 8 | **7.4** |
| B | 7 | 5 | 6 | 4 | 5.8 |
| **C** | 7 | 7 | 4 | 4 | **5.8** |
| D | 6 | 8 | 2 | 4 | 5.2 |

**On these scores the bumper-pulls win, because of weight and effort.** C is chosen because the owner wants it: "Let's switch to the gooseneck trailer" (project chat, 2026-12-24, 20:34 UTC, after hearing that the bumper-pulls scored higher). It also gives the bed its own place and keeps the length. An earlier version said it is steadier. **That does not hold:** loaded as planned, C and E are about equal; C only forgives wrong loading better. **Go back to the owner about E if** the missing weight cannot be cut, if the raised part cannot get a second way out, if standing floor matters more than a separate bed area, or if no suitable truck is wanted. Switching costs little until the CAD is drawn.

## The chosen trailer

| Part | Size | Label |
| --- | --- | --- |
| Pin to the lower front wall / to the rear wall | 2.30 m / 8.25 m; body 0.15 m ahead of the pin | ASSUMED |
| Main room inside | 5,676 x 2,146 mm, 2,440 high, floor 837 mm above the road | CALCULATED |
| Raised part inside | 2,450 x 2,146 mm, **1,377 high: sit up, not stand**, floor 1,900 mm above the road, 1,063 above the main floor | CALCULATED |
| Free under the raised part | 150 mm to the bed sides, with a 60 in tailgate and 50 mm of sag | CALCULATED |
| Left for neck beams and deck floor together | 276 mm. The beams take 207, so only 69 mm lies over them where the main floor has 135 mm of foam. The steel is a cold bridge | CALCULATED |
| Load on the hitch | 19% planned, at least 17%, at most 21%, 1,191 kg (2,625 lb). **At up to 88 km/h only** | CALCULATED; lower limit and speed SIMULATED by the sway study |
| Axles | two 7,000 lb with brakes, 900 mm apart, centre 5.86 m behind the pin, 5.70 to 6.03 m. The weight study's house with the real layout gives 5.76 m | CALCULATED |
| Tyres | 16 in, load range G. Worst wheel 3,424 lb at the limit weight; load range E carries 3,420 and is not enough | CALCULATED, G rating ASSUMED |
| Lower rails | 12 in aluminium channel, 8.3 lb/ft: 23.4 kNm at 1 g, safety 2.7 at 3 g, 0.84 of the 80,000 km life at bolt holes | CALCULATED |
| Neck | two 8 in steel beams, 18 lb/ft: see `neck-frame.md` for stresses, corner and overlap | CALCULATED |

**The 15% that makers allow is not enough here:** 5.5% of the swing is left at 105 km/h, over the limit.
**Clearance on uneven ground:** the 158 mm to the cab is gone when truck and house tilt about 9 degrees toward each other, and the neck meets the tailgate at about 6 degrees. These angles need a warning, and a check on ramps.
**In a tight turn** the truck's rear corner passes 590 mm from the lower front wall, 240 mm from the power locker and climate units.
**Parked:** by the reviewer's sum the house does not tip forward with 400 kg of people over the pin; the front legs then carry about 2,190 kg. The legs' rating, side stability and wind are not checked. **Nobody may use the raised part before the legs are down.**

## What the truck must have

| Need | Least | Why |
| --- | --- | --- |
| Rated by its maker for gooseneck towing | 12,500 lb | the limit weight |
| Payload on the door sticker | **3,100 lb**, plus anything in the truck | 2,625 lb on the hitch at most, two people, 60 kg of hitch |
| Combined rating, truck and trailer | 22,000 lb | 12,500 lb, a truck of about 8,200 lb, people and hitch: 21,100 to 21,500 lb |
| Truck's own gross rating | about 11,300 lb. **Not over 13,500 lb:** above that the pair passes 26,000 lb, where many states ask for a special licence | truck and hitch load together |
| Rear axle rating | above the weighed load, about 6,000 to 6,500 lb | reviewer's estimate |
| Bed | 8 ft, at least 1.42 m from the cab to the axle | with a 6.75 ft bed the house meets the cab beyond 38 degrees |
| Top of the bed sides and tailgate | at most 60 in above the road, unloaded | 150 mm of free space |
| Ball | at least 50 mm ahead of the rear axle | Ford asks this for fifth-wheels |
| Frontal area allowed by the truck's maker | 75 sq ft | the front is about 74 without frame and wheels: nothing to spare. 75 is Ford's figure for F-250 to F-450 (SOURCED) |

**One example that fits on paper:** a 2025 Ford F-350 with single rear wheels, crew cab, 4x4, 8 ft box and diesel. Ford lists 20,900 lb or more for a gooseneck, a gross rating of 11,499 to 12,400 lb and a largest payload of 2,954 to 3,807 lb depending on the tyres (SOURCED, Ford 2025 RV and Trailer Towing Guide). Options lower the payload, so read the door sticker. **Many F-250s fall short:** their gross rating in the same tables is mostly 10,000 to 11,400 lb.

**Electric pickups.** The owner has said this no longer limits the design (project chat, 2026-12-24). What was found: Ford writes that fifth-wheel towing "is not recommended for Raptor or Lightning models" (SOURCED, same guide). Rivian's 2025 owner's guide rates only trailers on a hitch, up to 11,000 lb, and never mentions a gooseneck (SOURCED). No gooseneck rating was found for a Silverado EV, Sierra EV or Cybertruck, but their makers' pages could not be opened. **None of this changes the rule that the truck must be rated for the load.** The brief's range targets with an electric truck are not met by this choice.

## What it means for the floor plan

1. The step up is at the truck end, so **the bath has to leave the front.** Lounge in front and bath at the rear, as in the older plan C, is the nearest start. The weights above use it.
2. The bed moves up and frees 1.4 m of the main room, but the main room is 0.75 m shorter.
3. The raised part needs stairs and **its own second way out** without tools or power. A window there is more than 1.9 m above the road. If no safe way out can be found, the bed cannot go there.
4. No door within 900 mm of the axle centre, which is 3.4 m behind the main room's front inner wall.
5. The outdoor climate unit moves from the tongue to the outside of the lower front wall.
6. The roof may rise to 3.80 m for 1.63 m of headroom above. By hand that costs about 65 kg, and the front grows to about 80 sq ft, **over Ford's 75 sq ft limit.** Keep today's roof unless the truck's maker allows more.

## Weight still to be found

| | kg |
| --- | --- |
| Short of the 10% rule as studied | 44 |
| Wet mushroom straw that was in no weight line (food study, draft) | 16 |
| More power equipment than budgeted (electrical study, draft) | 18 |
| New shelves, mushrooms and a sixth roof panel (food study, draft) | 79 |
| **Together** | **157** |

None of the last three is in the 5,147 kg. The interior work (DEC-022, in review) finds another likely weight with its own item list. With the food items the hitch load stays at 18.8% without moving the axles. With 100 or 200 kg of cargo moved to the rear wall it falls to 18.3 or 17.5%.

## Values proposed for `params/th01.yaml`

That file is being changed by the requirements work, so nothing was edited here.

| Name | Now | Proposed |
| --- | --- | --- |
| layout.axle_x | 5,640 mm behind the ball | 5,860 mm behind the pin |
| layout.tongue_load | 472 kg | 978 kg planned, 1,191 kg at most |
| limits.tongue_fraction_min and max | 0.11, 0.12 | 0.17, 0.21 |
| mass_budget, new line | none | 35 kg, rear guard and reflective tape |
| shell.body_front_x, body_length | 1,800, 6,700 mm | 2,300, 5,950 mm, and a raised part from -150 to 2,300 mm |
| mass_budget.chassis | 775 kg | 1,250 kg |
| mass_budget.shell, windows_doors | 930, 341 kg | about 1,112, 356 kg, and a new line of 93 kg for the parts of the raised area |
| limits.overall_length | 8,600 mm | 8,600 mm |

## Method and checks

- `study.py` takes the present house item by item, moves it to each trailer, sizes rails and neck for the worst of 40, 50 and 60% on the front axle, then adds up the weight. Sizing covers both the planned and the highest hitch share. Parts of the raised area (stairs 25, guard rail 8, second way out 15, lining and wiring 20, stiffer shell 25 kg) are ASSUMED. The shell is not counted as help. Load limits: 1.5 on yield at 3 g, and 80,000 km at 0.20 g rms.
- Hand check of the neck, trailer C: 21% of 5,670 kg on the pin is 11.7 kN. At the corner, 2.3 m behind it, that is 26.9 kNm, less about 440 kg of raised part at 1.3 m, 5.6 kNm: 21.3. The script gives 21.2.
- Truck sizes come from Ford's dimension sheet for an older F-250/350 crew cab: 1,427 mm (8 ft bed) and 1,016 mm (6.75 ft) from cab to axle, 1,326 mm from axle to bumper end, 2,031 mm wide. A 2025 truck must be measured.
- Sway uses the models of `sim/towing` with the hitch 50 mm ahead of the truck's axle. The share of guessed input sets is for a tenth of the cargo at the rear, with tyres, truck, inertia and wind point varied. The separate sway study below replaces these figures where they differ.
- The house tips sideways at about 0.62 g in this rigid sum, with no help from the hitch. Springs and tyres make the real figure lower.
- Reviewed by someone other than the author. Findings that changed this report: parts missing from the weight (then 5,007 kg and 11.7%), too low a hitch share allowed, the weld at the neck corner, no scores, the climate unit in the turn, tilt limits, and more ratings for the truck. The corrected version was checked by the author only.

## Harder sway tests (SIMULATED, `gooseneck-sway.md`)

The separate study adds gusts, a passing truck, a short-bed truck and softer springs. It replaces the sway figures above.

- **Tow at up to 88 km/h only.** 105 km/h is not supported: 19% on the hitch leaves up to 4.8% and 18% up to 9.3%.
- **Never under 17% on the hitch.** The worst case then is 4.3% at 88 km/h, if at most about 100 kg travels over the truck beyond shell and frame, and spare weight lies on the lower floor near the axles. With 150 kg over the truck, or spare weight spread over the deck at the limit, 17% fails (5.5 and 6.6%).
- Trailer ride frequency 1.5 Hz or higher. Weigh the hitch load after every change in loading.
- The place of the ball alone does not make this trailer steadier: the room over the truck works against it, the higher hitch load wins that back.

**Against the longer bumper-pull (E), same tests, not reviewed yet.** Gooseneck first with this study's masses, then with the sway study's own:

| | E, 8.0 m bumper-pull | C, gooseneck |
| --- | --- | --- |
| As planned, worst swing left at 88 / 105 km/h | 0.4 / 1.8% | 0.5 or 1.3 / 1.9 or 4.8% |
| All cargo at the rear wall, 88 km/h | 5.7%, fails | 2.0%, passes, or 5.1%, just fails |
| All cargo at the rear wall, 105 km/h | 75%, fails | 9 or 25%, fails |
| Varied inputs that pass, a tenth of the cargo at the rear, 88 / 105 km/h | 99 / 80% | 100 or 98 / 90 or 73% |

**Locked wheels are the danger.** House wheels locked in a 0.18 g turn swing the house out 17 degrees on a dry road and 30 to 37 on a wet one. The truck needs ABS. For the house brakes see `neck-frame.md`.

## What this does not cover

The hanger, bolts and axle tube at the new load. Braking in a turn, wind, slopes and bumps between truck and neck. The unloaded house standing on its landing jacks, with the raised part hanging free. How the shell bends at the step. The truck's own frame. Moisture, heat and food in the new shape. The battery box of floor plan C, which sits over the front axle's travel. No licensed engineer has seen this, and nothing was built or measured.

**Next:** cut the missing weight, the interior layout on this shape, the sway study, then new CAD.
