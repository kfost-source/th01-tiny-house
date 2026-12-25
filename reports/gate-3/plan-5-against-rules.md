# Floor plan 5: rules check and separate reading

**2026-12-25. Reads `gate2/interior-short` at dcef1246.** By reading and hand sums; the plan's own program was run once with six panels. Nothing is built or shown to an inspector, and nothing here says that the house is safe, certified or road legal. The dosing machine's place was left out on request. Sizes in mm, from the inside faces: x to the rear, y from the sun side, z from the floor.

**Result: not ready to freeze. The biggest mistake is at the rear: the battery's gas pipes run into the guard bar.** The plan's clash check passes only because the drawn pipes stop 8 before the bar and start again above it. Three more points touch ways out.

Kinds: **law** on the road; **label** = RV or tiny-house inspection; **house** = home rules, guidance for us; **own** = our stricter rule.

## Must change before the freeze

1. **Gas pipes and guard bar want the same place (own; the bar is law).** Plan 5 has the bar at x 4,848 to 4,920. Both pipes end at x 4,840 and go on at the same x as the bar, above it.
   - Between the bar's top (620 above the road) and the house's underside (697) are 77. A pipe is 82.
   - Under the bar it does not work either: the battery decision (branch `gate2/floor-pack`, not merged here yet; its sizes: [list](https://github.com/kfost-source/th01-tiny-house/blob/gate2/floor-pack/sim/floor-pack/dec-055.yaml)) has the pipe's middle at 505 there, so its top is at 546. The bar begins at 520.
   - **Cure:** the battery decision's own proposal, bar at x 4,935 to 5,007 and both pipes rising between bar and wall. By our sum it fits the law better: 186 instead of 273 ahead of the units' rear face, 305 allowed. The steps of the glass door, drawn from x 4,950, then move back too.
   - **The same pipes are drawn too high under the dirty tank:** 6 of air. the battery decision has them lower, with 50 and a steel shield.
2. **Both outdoor units beside the second way out (own).** The length is fine, see below. But:
   - **One knock at the rear can take both heat pumps at once,** the only heating. Our rule then is: leave.
   - **They stand 40 beside the glass door's hole and 90 beside its steps.** In winter they drip meltwater there: ice on a way out. Leaking gas that burns can reach the same place.
   - **Cure if the stack stays:** move both about 60 toward the door side, a drip tray under each with a drain to that side, and read the maker's distances first. One unit back at the front would cure the knock and the balance (point 5), but needs the longer gas pipe that the climate study wants to avoid.
3. **The stairs are narrower than the plan says: 411, not 453 (house: 432 at the rail and above).** The open bed door leaves 453. The room kept for the rail (y 1,640 to 1,680, from x 230) takes 40 more, along x 230 to 500. The plan's program does not see it: it tests the full 508. The leaf also turns past the rail's end with nothing to spare: 495 from its hinge line, for a leaf drawn 500 long.
   - **Cure:** start the rail behind the open leaf, at x 500, and give the top steps an upright grip on the stair wall. Try it on the cardboard model.
4. **The two stools stand in front of two doors (own: 600).** Stool 1 is 40 in front of the bath door and leaves 348 beside it. Stool 2 stands before the front door and leaves 456. The program calls stools movable, so its "700 at the narrowest" is the way without them. They wait for the gas test anyway. **Cure:** the ways must also be counted with table and stools set up, or one stool goes.
5. **Balance: nothing to spare (own: 18.8% on the hitch).** 18.6 as drawn. The two units at the rear cost 0.4; with one at the front it would be 19.0.
   - The garden's heavier top and the bar farther back make it 18.5. With the axles the full 20 back that the battery decision allows: 18.8.
   - The program still allows 30, and the stair drawers must stay full: without their 60 kg it is 18.5 even then.
   - **Cure:** fix the axles 20 back now, or bring one unit forward. Then no correction is left for after the weighing, so tell the trailer study.

## Should change

6. **The open bed door covers 140 of the 500 of the hood's air opening** (x 360 to 860; the leaf reaches x 500, up to z 2,290), and cold air blows on the leaf. That door is open most of the time. Move the opening or count only 360. **Its stiffening, about 11 kg, is in the shell study but we did not find it in the plan's weights;** that sum took the opening lower, at z 1,600 to 1,900, so it must be run again for 2,075 to 2,295.
7. **On arrival the steps are locked inside.** Both packets lie in the aisle from x 2,490, and the floor is 837 above the road. Somebody has to climb in without a step to get them. Carry the front steps in the truck.
8. **Rear lamps and number plate (law).** The two tail lamps fit: 520 to 620 above the road, 381 to 1,829 allowed, level with the units' rear face.
   - **Not drawn:** the three red lamps in the middle and one at each upper corner, which a house this wide needs. The folded gas pipes hang where the middle ones belong (z 2,200 to 2,410). Put them on the roof's edge above.
   - **Not drawn:** the plate and its lamp. There is room over the middle of the bar, under the door: 217 high, a plate needs about 152.
9. **Refrigerant pipes go out 60 beside the glass door** (y 1,520 to 1,600, z 250 to 330 and 795 to 875), while the indoor units hang at z 1,998. They would run down inside, past the way out and beside the sink. Lead them out up there and down on the outside. The sun-side unit's pipes must also cross over the door: not drawn.
10. **The eye rinse hangs behind the garden's glass** (y 250 to 550, glass at 806). Somebody with acid in the eyes must first find and open a leaf, then lean in over the trays. Bring it out in front of the glass, or put a hose there. No acid aboard before that.
11. **The alarm panel sits in the control cabinet at z 1,995 and up,** 249 behind the cupboard's front, reached only with a step. Put display and buttons at eye height by the front door.
12. **The extinguisher (x 1,990 to 2,080) hangs in the working space before the breaker panel** (x 2,089). RV electrical rules want that space free, by memory about 610 wide and 762 deep. It is in the right place for the door; move the panel or turn it.

## Against the rules list

| Point | Verdict |
| --- | --- |
| Battery without a UL 1973 or 2054 listing | **Clash with the label,** unchanged |
| Fuse at each battery, within 457 and reachable | **Not drawn.** Still open |
| Distance between the two batteries, 100 | Known departure in the battery decision (914 in home rules) |
| Guard bar: lower edge, ends, distance from the rear | **Fits as drawn:** 520 (560 allowed), 77 from each side (100), 273 (305). With the floor 8 higher, as the battery decision now says, 528 |
| Outside size | **Fits:** 2,420 wide, about 7,790 long, about 3,470 high with the pipes folded. With a pipe up 4,970: that must stop the departure |
| Units on the rear wall | Lower unit from 837 above the road, upper one up to 1,877. **Both count as the trailer's rear end** by the strict reading |
| Glass door as a way out | **Fits by size:** about 620 x 1,790 by the plan's sum. The leaf opens to the sun side, away from the units |
| Bed windows | **Fits by size,** bars and ladders as [before](changes-against-rules.md). 60 s still missed |
| Bath window | **10 to spare:** way out from about 904, 914 allowed (RV draft), with the window study's frame. With the 70 frame in the plan's own program it is 930, a miss. Use one frame size |
| Under the wall units, 1,998 | **34 short for a living space (house), fits a kitchen.** Both hang partly over the walkway: 144 beyond the dosing machine, 199 beyond the sink |
| Stairs, headroom 1,521 | **Miss (house: 1,880),** known |
| Toilet | Fits exactly: 381 to each side, nothing to spare |
| Weight | 5,510 by the plan, 5,609 in the weight study's middle, 5,670 allowed. Not in the plan: garden top 13, hood opening 11 |

## Where this is weak

- **Two files are older than their source:** the plan has the floor at 837, the battery decision now 845, and the axle tubes moved down to 238 above the road. Take both over before CAD draws.
- Lamp rules for wide trailers, the plate's size and the breaker's working space are from memory or from earlier pages, not opened again. RV clauses come from committee papers.
- The hitch sums use the plan's own weights, rounded; good to about 0.1 points.
- The pictures of plan 5 were not looked at; the boxes in the plan file were.
- This is itself the separate reading. Nobody has checked it in turn.
