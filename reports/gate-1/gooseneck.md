# Gooseneck trailer study

> 2026-12-24. Status: Concept. The limit is now 12,500 lb (5,670 kg), set by the owner. Decision: DEC-020. Files: `sim/gooseneck/`.

**Question:** which trailer should carry the house now that a gooseneck and 12,500 lb are allowed, and what must the truck be able to do? (SYS-001, VT-01, VT-05)
**Answer:** a **gooseneck with the bed area over the truck, 8.6 m long, the same as before.** It passes more of the varied sway cases than the bumper-pulls and has 17.6 m² of inside floor instead of 13.8, but 5.4 m² of that is only 1.38 m high. **The house would weigh about 5,160 kg (11,376 lb): 9.0% under the limit, 57 kg short of the 10% rule**, before any new garden or power equipment. A longer bumper-pull would be 428 kg lighter; it is the way back.

![Side view and tight turn](../../sim/gooseneck/gooseneck.png)

## The five trailers

House with everything it carries now, plus a rear guard and reflective tape. Frames sized for the full 5,670 kg. CALCULATED from ASSUMED sections and places; swing SIMULATED.

| | A. Bumper-pull, made stronger | E. Bumper-pull, 8.0 m body | B. Gooseneck, open neck | **C. Bed over truck** | D. Bed over truck, long |
| --- | --- | --- | --- | --- | --- |
| Overall length | 8.6 m | 9.9 m | 8.7 m | **8.6 m** | 9.35 m |
| Floor with full height | 13.8 m² | 16.6 m² | 13.8 m² | **12.2 m²**, less the stairs | 13.8 m², less the stairs |
| Raised floor, 1.38 m high | none | none | none | **5.4 m²** | 5.4 m² |
| Chassis with axles, likely (range) | 921 kg (783 to 1,133) | 953 (810 to 1,172) | 1,296 (1,102 to 1,594) | **1,242 (1,056 to 1,528)** | 1,261 (1,072 to 1,551) |
| House, likely | 4,549 kg | 4,732 kg | 4,924 kg | **5,160 kg** | 5,266 kg |
| Under the limit | 19.8% | 16.5% | 13.2% | **9.0%** | 7.1% |
| Against the 10% rule | 554 kg to spare | 371 to spare | 179 to spare | **57 short** | 163 short |
| The same with the heavy end of the chassis | 342 to spare | 152 to spare | 119 short | **343 short** | 453 short |
| Planned load on the hitch | 13%, 1,304 lb | 13%, 1,356 lb | 19%, 2,063 lb | **19%, 2,162 lb** | 19%, 2,206 lb |
| Swing left at 105 km/h, planned / a tenth of the cargo at the rear (limit 5%) | 0.7 / 0.9% | 1.3 / 1.8% | 0.0 / 0.1% | **0.6 / 0.7%** | 0.7 / 0.9% |
| Guessed input sets that pass at 105 / 88 km/h | 92 / 100% | 79 / 100% | 100 / 100% | **99 / 100%** | 99 / 100% |
| Tightest gap to the cab, 8 ft bed, level ground | still to be checked | still to be checked | 1,177 mm | **117 mm** | 117 mm |

**Scores,** 0 to 10, by judgement: safety 35%, space for people and food 25%, mass 25%, effort 15%.

| | Safety | Space | Mass | Effort | Total |
| --- | --- | --- | --- | --- | --- |
| A | 7 | 5 | 9 | 9 | 7.3 |
| E | 6 | 8 | 7 | 8 | **7.1** |
| B | 8 | 5 | 6 | 4 | 6.2 |
| **C** | 8 | 7 | 4 | 4 | **6.2** |
| D | 7 | 8 | 2 | 4 | 5.6 |

**On these scores the bumper-pulls win, because of weight and effort.** C is chosen all the same: the owner pointed the project at a gooseneck, the bed gets its own place and the length stays. **It is still to be shown to be steadier:** the finished sway study found no gain from the shape itself, and the bumper-pulls were not run through that tougher test. Until they are, the choice is open. **Switch to E if** about 150 kg cannot be cut, if the raised part cannot get a second way out, if standing floor matters more than a separate bed area, or if no suitable truck is wanted. Switching costs little until the CAD is drawn.

## The chosen trailer

| Part | Size | Label |
| --- | --- | --- |
| Pin to the lower front wall / to the rear wall | 2.30 m / 8.25 m; body 0.35 m ahead of the pin | ASSUMED |
| Main room inside | 5,676 x 2,146 mm, 2,440 high, floor 837 mm above the road | CALCULATED |
| Raised part inside | 2,650 x 2,146 mm, **1,377 high: sit up, not stand**, floor 1,900 mm above the road, 1,063 above the main floor | CALCULATED |
| Free under the raised part | 150 mm to the bed sides, with a 60 in tailgate and 50 mm of sag | CALCULATED |
| Left for neck beams and deck floor together | 276 mm. The beams take 207, so only 69 mm lies over them where the main floor has 135 mm of foam. The steel is a cold bridge | CALCULATED |
| Load on the hitch | 19% planned. At least 17%, at up to 88 km/h; 105 km/h is not supported ([sway study](gooseneck-sway.md)). At most 21%, 1,191 kg (2,625 lb) | CALCULATED; lower limit SIMULATED |
| Axles | two 7,000 lb with brakes, 900 mm apart, centre 5.83 m behind the pin, 5.67 to 5.99 m | CALCULATED |
| Tyres | 16 in, load range G. Worst wheel 3,424 lb at the limit weight; load range E carries 3,420 and is not enough | CALCULATED, G rating ASSUMED |
| Lower rails | 12 in aluminium channel, 8.3 lb/ft: 22.6 kNm at 1 g, safety 2.8 at 3 g, 0.81 of the 80,000 km life at bolt holes | CALCULATED |
| Neck | two 8 in steel beams, 18 lb/ft: 20.5 kNm at 1 g, safety 2.5 at 3 g, 0.89 of the life at a cross-member weld. The corner needs cover plates that raise its section 1.6 times | CALCULATED |

**The 15% that makers allow is not enough here:** 5.5% of the swing is left at 105 km/h, over the limit.
**Clearance on uneven ground:** the 117 mm to the cab is gone when truck and house tilt about 7 degrees toward each other, and the neck meets the tailgate at about 6 degrees. These angles need a warning, and a check on ramps.
**In a tight turn** the truck's rear corner passes 590 mm from the lower front wall, about 240 mm from a climate unit 350 mm deep.
**Parked:** by the reviewer's sum the house does not tip forward with 400 kg of people over the pin; the front legs then carry about 2,190 kg. The legs' rating, side stability and wind are still to be checked. **Nobody may use the raised part before the legs are down.**

## What the truck must have

| Need | Least | Why |
| --- | --- | --- |
| Rated by its maker for gooseneck towing | 12,500 lb | the limit weight |
| Payload on the door sticker | **4,200 lb** (DEC-036, DEC-040; this page said 3,100 before, which left people, gear and belongings in the bed too small) | 2,700 lb on the hitch at most, two people, hitch, gear and what rides in the bed. Ford's payload figures below are for an empty truck: people count against them |
| Combined rating, truck and trailer | 22,000 lb | 12,500 lb, a truck of about 8,200 lb, people and hitch: 21,100 to 21,500 lb |
| Truck's own gross rating | about 11,300 lb. **Not over 13,500 lb:** above that the pair passes 26,000 lb, where many states ask for a special licence | truck and hitch load together |
| Rear axle rating | above the weighed load, about 6,000 to 6,500 lb | reviewer's estimate |
| Bed | 8 ft, at least 1.42 m from the cab to the axle | with a 6.75 ft bed the house meets the cab beyond 27 degrees |
| Top of the bed sides and tailgate | at most 60 in above the road, unloaded | 150 mm of free space |
| Ball | at least 50 mm ahead of the rear axle | Ford asks this for fifth-wheels |
| Frontal area allowed by the truck's maker | 75 sq ft | the front is about 74 without frame and wheels: nothing to spare. 75 is Ford's figure for F-250 to F-450 (SOURCED) |

**One example that fits on paper:** a 2025 Ford F-350 with single rear wheels, crew cab, 4x4, 8 ft box and diesel. Ford lists 20,900 lb or more for a gooseneck, a gross rating of 11,499 to 12,400 lb and a largest payload of 2,954 to 3,807 lb depending on the tyres (SOURCED, Ford 2025 RV and Trailer Towing Guide). Options lower the payload, so read the door sticker. **Many F-250s fall short:** their gross rating in the same tables is mostly 10,000 to 11,400 lb.

**Electric pickups.** The owner has said this no longer limits the design (project chat, 2026-12-24). What was found: Ford writes that fifth-wheel towing "is not recommended for Raptor or Lightning models" (SOURCED, same guide). Rivian's 2025 owner's guide rates only trailers on a hitch, up to 11,000 lb, and never mentions a gooseneck (SOURCED). No gooseneck rating was found for a Silverado EV, Sierra EV or Cybertruck, but their makers' pages could not be opened. **None of this changes the rule that the truck must be rated for the load.** The brief's range targets with an electric truck are unmet by this choice.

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
| Short of the 10% rule as studied | 57 |
| Wet mushroom straw that was in no weight line (food study, draft) | 16 |
| More power equipment than budgeted (electrical study, draft) | 18 |
| New shelves, mushrooms and a sixth roof panel (food study, draft) | 79 |
| **Together** | **170** |

None of the last three is in the 5,160 kg. With the food items the hitch load stays at 18.8% without moving the axles. With 100 or 200 kg of cargo moved to the rear wall it falls to 18.3 or 17.5%.

## Values proposed for `params/th01.yaml`

In the file since revision 10, 2026-12-24. The old values are frozen in `reports/gate-1/params-bumper-pull.yaml`.

| Name | Now | Proposed |
| --- | --- | --- |
| layout.axle_x | 5,640 mm behind the ball | 5,830 mm behind the pin |
| layout.tongue_load | 472 kg | 980 kg planned, 1,191 kg at most |
| limits.tongue_fraction_min and max | 0.11, 0.12 | 0.17, 0.21 |
| mass_budget, new line | none | 35 kg, rear guard and reflective tape |
| shell.body_front_x, body_length | 1,800, 6,700 mm | 2,300, 5,950 mm, and a raised part from -350 to 2,300 mm |
| mass_budget.chassis | 775 kg | 1,242 kg |
| mass_budget.shell, windows_doors | 930, 341 kg | about 1,112, 356 kg, and a new line of 93 kg for the parts of the raised area |
| limits.overall_length | 8,600 mm | 8,600 mm |

## Method and checks

- `study.py` takes the present house item by item, moves it to each trailer, sizes rails and neck for the worst of 40, 50 and 60% on the front axle, then adds up the weight. Sizing covers both the planned and the highest hitch share. Parts of the raised area (stairs 25, guard rail 8, second way out 15, lining and wiring 20, stiffer shell 25 kg) are ASSUMED. The shell is not counted as help. Load limits: 1.5 on yield at 3 g, and 80,000 km at 0.20 g rms.
- Hand check of the neck, trailer C: 21% of 5,670 kg on the pin is 11.7 kN. At the corner, 2.3 m behind it, that is 26.9 kNm, less about 500 kg of raised part at 1.3 m, 6.4 kNm: 20.5. The script gives 20.5.
- Truck sizes come from Ford's dimension sheet for an older F-250/350 crew cab: 1,427 mm (8 ft bed) and 1,016 mm (6.75 ft) from cab to axle, 1,326 mm from axle to bumper end, 2,031 mm wide. A 2025 truck must be measured.
- Sway uses the models of `sim/towing` with the hitch 50 mm ahead of the truck's axle. The share of guessed input sets is for a tenth of the cargo at the rear, with tyres, truck, inertia and wind point varied. The separate sway study below replaces these figures where they differ.
- The house tips sideways at about 0.62 g in this rigid sum, with no help from the hitch. Springs and tyres make the real figure lower.
- Reviewed by someone other than the author. Findings that changed this report: parts missing from the weight (then 5,007 kg and 11.7%), too low a hitch share allowed, the weld at the neck corner, no scores, the climate unit in the turn, tilt limits, and more ratings for the truck. The corrected version was checked by the author only.

## Second opinion on sway (SIMULATED, first version)

> Replaced by the finished [sway study](gooseneck-sway.md), which is less kind: 105 km/h is not supported, and 18% fails there.

The separate sway study adds wind gusts, a passing truck and a short-bed truck. Swing left, worst case, limit 5%:

| On the hitch | 88 km/h | 105 km/h |
| --- | --- | --- |
| 19%, 5,160 kg | 0.3% | 1.5 to 1.7%, against 0.6% here for a lane change alone |
| 18% | not reported | passes, except with the reserve weight spread over the raised part at 5,670 kg: up to 6.2%, fails |
| 17% | 2.5% at most | 5.0 to 6.6% at 5,160 kg, **fails** |
| 16% | 4.2% | fails |

- **Rule: weight added later goes on the lower floor, near the axles.** 544 kg on the raised part instead halves the damping.
- The higher ball alone does not make this trailer steadier. The raised part works against it; the higher hitch load wins that back.
- **Locked house wheels in a gentle turn (0.18 g) swing the house out in about 2 seconds.** Brakes that cannot lock must be studied.
- That study puts the axles at 5.79 m for 19%, this one at 5.83 m, because the loads are placed slightly differently. Both lie in the range the mount must cover.

## What this does not cover

The corner between neck and lower frame, in detail; it is the most loaded joint and is only a weight allowance here. **Twist and side bending of the neck:** by hand, 0.5 g sideways at the pin bends it by about 11 to 13 kNm. The push of the house in braking. The hanger, bolts and axle tube at the new load. Braking in a turn, wind, slopes and bumps between truck and neck. The unloaded house standing on its landing jacks, with the raised part hanging free. How the shell bends at the step. The truck's own frame. Moisture, heat and food in the new shape. The battery box of floor plan C, which sits over the front axle's travel. A licensed engineer still has to see this, and everything is still to be built and measured.

**Next:** cut about 170 kg, the interior layout on this shape, the sway study, then a 3D frame model of the neck corner and new CAD.
