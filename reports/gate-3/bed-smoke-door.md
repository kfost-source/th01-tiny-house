# The bed's smoke door

2026-12-25. Asked by the project lead: the door that SAF-14 allows, DEC-046 chose and nobody had designed. Hand sums (`sim/bed-door/door.py`, `door.md`) and reading. **Proposal. Nothing was built or tried, and nothing here is safe.**

**Result: a hinged leaf on the room side, over the stairs, not a sliding one.** Hinges at the far wall, soft seal once round, two springs, held open by a small magnet. A fire in the rooms presses it shut instead of off its seal, nothing lies on a floor in its way, and hinged doors with a squeezed seal are the only kind for which 10 cm² is an ordinary figure. It stands or falls with one part: **a seal so soft that 5 N per metre squeeze it.** With a common one the springs that shut it and the 22 N at the handle do not fit together.

- **Weight:** 16.3 kg with springs, battery and frame, and 16 for the fixed wall beside it: 32 kg against 22 in the plan, **10 more.** A thirstier magnet needs a bigger battery, up to 3.5 kg more.
- **Costs room:** the doorway gets 448 mm wide instead of 508 and 1,141 high (432 is the least we ask of a way out). The open leaf takes about 55 mm of the stairs' width beside the top steps: **about 453 are left, before the handrail, and the plan's own check asks 508.** Only a full-size mock-up shows if that is bearable.
- **Sticks open:** counted as 15% today. We expect less, but only trials show it: **99 drops in a row without a failure show at most 3%.** Until then keep 15%.

## Six kinds

| Kind | Leak | What stops it | Fire's press | Room | Verdict |
| --- | --- | --- | --- | --- | --- |
| **A. Hinged, on the room side, opens over the stairs** | 7 cm² new, 43 worn and hot, by the fire options study; a US mobile home's outer door may leak [4.4 at our size](https://law.resource.org/pub/us/cfr/ibr/inc/ansi/aama.1702-2.1995.pdf) | Only something taller than about 190 mm on the top step, or somebody standing there | **Presses it shut** | 55 mm of the stairs | **Recommended** |
| B. Hinged, on the bed side | the same | Bedding, clothes, a foot on the deck | Pushes it open: up to 7.1 Nm against 8 from the springs | Its sweep on the deck | No |
| C. Sliding on the bed side, as in the plan | 16 new, 92 worn and hot | Track dirt, bedding, a leaf that tilts | Lifts it off the seals | None lost | Rubbing seals eat the 22 N (`bed-fan-hole.md`) |
| D. Sliding, dropping onto its seals at the end, as cold rooms do | Better than C, no figure found | As C, and the last drop must happen | As C | A sloping track, more height | Second choice; more parts, heavier |
| E. Smoke curtain that rolls down | Not found for this size | Anything under it, side rails | Bulges it | Least | A person has to lift it; nothing to see through |
| F. Ready-made | | | | | See below |

**Ready-made, none fits:** ship doors of fire class B-15 [start at 600 x 2,200 mm](https://www.nauticexpo.com/prod/bimar/product-4597482-613746.html), 30 mm thick, weight not given. RV entrance doors start near [610 x 1,730](https://www.campingworld.com/right-hinge-rv-square-entry-door-with-screen-door---24-x-68-polar-white-151955.html). Pocket and closet doors have no seals. Ours is 485 x 1,311. A small maker could build it; nobody was asked.

## How it is built

```
from above, shut                               from above, open
 far wall ==================== y 2,146          far wall ====================
   post [#]o hinge line                           post [#]o----------- leaf along the wall
        |s|                                                          stairs -> rooms
  bed   |s| leaf, on the room side                bed    doorway 448
        |s|  -> stairs, rooms
   stop [#]===== fixed wall, y 0 to 1,638         stop [#]=====
                 stair wall from here to x 1,170
```

1. **Leaf 485 x 1,311 mm, 25 thick, 8.4 kg:** steel sheet on both faces, rock wool between, a pane of fire-rated glass 150 x 200. **The sheet on the room side is not glued on but hangs in slots.** Glued, the hot face would grow and bend the leaf by 4 mm at 40 K between the faces and by 26 at 250: more than any seal follows.
2. **It laps the hole by 17 to 20 mm at sides and top.** The stair wall stands right beside it, up to 2,100 mm. So the leaf shuts against a strip 20 mm inside the doorway and passes that wall with 3 mm to spare; a rail on that wall must start 230 mm away from the bed. **At the bottom it hangs 40 mm below the deck's edge and seals against the front of the top step.** So there is no sill to trip over at the head of the stairs, and nowhere for crumbs or a sock to keep it open. The deck's edge needs a flat front without a nose.
3. **One seal once round,** 3.59 m, a soft silicone lip or tube, pressed square, never rubbed. The bed fan's slot sits in the strip over the doorway, 150 mm high, **inside the same seal,** so it shuts with the leaf and needs no seal of its own. The fan must sit on the bed side of the slot, not on the room side as in `bed-fan-hole.md`: there the leaf passes.
4. **Three hinges and two springs through a linkage** that pulls weakly where the leaf stands open and strongly at the end. A damper: about 5 s, 10 allowed. Finger guard at the hinges.
5. **Held open by a magnet at the free edge.** 11 N are needed. A brass shim must keep a small gap or it can stick after release, and across a gap a magnet loses most of its hold. So [120 N touching](https://uk.rs-online.com/web/p/magnetic-door-locks/1719654), to be measured at its gap. Its battery hangs on the room side, not at the bed: 170 Wh for 1 W, 340 for 2 (watts ASSUMED), so that it can warn 7 days ahead.
   **The smoke alarms' own relay contacts stand in the magnet's line, one after the other, without software.** A watchdog cuts it too if the controller hangs. A broken wire, a dead battery or a dead relay shuts the door.
6. **On the road a strap holds the leaf shut, from the stairs side, never open.** Nobody can go to bed before it is off, so it can't be forgotten. A contact shows it. No pin: that would be a latch, which SAF-14 forbids.
7. **A sounder of its own** starts within 60 s of shutting without an alarm, "no fresh air", until a bed window is open or the door is held open again (SAF-14).

## The forces: the narrow point

| Seal needs | 5 N per metre | 8 | 20 |
| --- | --- | --- | --- |
| Turning force to squeeze it | 4.4 Nm | 7.0 | 17.4 |
| Left over from both springs (8.0 Nm), house 2° out of level | **2.3** | -0.3, does not quite seal | -10.7 |
| One spring broken | -1.7: shuts, seals badly | -4.3 | -14.7 |
| One spring broken, fire presses with 46 Pa | 5.4 | 2.8 | -7.6 |

- **At the handle 21 N, 22 allowed,** and a seal that sticks comes on top. So the springs can't be stronger. In a fire that presses with 46 Pa it is 36 N to open it towards the rooms. That is the wrong way out then; the bed windows are the way out.
- **The seal is the first thing to buy and measure,** a metre of three kinds, before anything else is drawn.
- **The bed fan must stop at once.** At full it pushes the leaf open with up to 6.2 Nm. The same magnet line cuts it, and it needs a few seconds to run down.
- **Wind into an open bed window pushes the door open too.** From about 6 m/s straight at it the seal starts to lift, from 10 m/s the leaf comes off. The air then blows towards the rooms, which keeps smoke away, but in a lull the seal is what counts. Leaving opens a window, so this is the normal case, not a rare one. To be tried with a window open.

## Why it could stay open, and what is done

| Cause | Done | Left |
| --- | --- | --- |
| Something in the way: the usual cause. In one [study of hinged fire doors](https://publications.iafss.org/publications/fss/11/969/view/fss_11-969.pdf) most failures were doors propped open | It sweeps through air above the stairs. Top step stays empty: painted line, daily look | A tall bag, a person |
| Somebody ties it open | No hook, wedge or latch fits; open without its magnet it falls shut | Cord round the leaf |
| Controller hangs at "on" | Alarm contacts in the line itself, watchdog. Behind them a link that melts at about 70 °C near the ceiling, and **a red button at the bed that cuts the line by hand** | An alarm that never rings |
| Magnet sticks | Brass shim | Dirt, glue |
| Spring breaks | Two, each shuts it | Leaks more, until the fire presses |
| Hinge or damper jams, leaf warps | Three hinges, monthly drop, contact "fully shut" | The time between trials |
| House out of level | Counted to 2°, 0.7 Nm | More than that: drop it after every set-up |

- **It says so if it fails:** not fully shut 10 s after the alarm: a voice at the bed, "door open, pull".
- **One pull from the bed:** a red loop on a cord through the hinge post, 55 N with both springs dead, about 0.24 m of cord. It pulls shut only. Cord in a tube, with a plug that seals it. The bed's no-child rule covers the loop.
- **Nobody is locked in:** no latch, a bar to push.
- **Fingers:** at its free edge it pushes with 16 N, but 100 mm from the hinge with 80. **SAF-14's 22 N for an obstacle is met at the free edge only.** So a guard over the hinge side; the rule should say where it is measured.
- **Shutting, it pushes somebody on the top steps towards the bed. The danger is the other way: opened from the bed, it can push somebody on the steps down.** So: look through the pane, open slowly, a label that says so. The light on the steps comes on with the door.
- **The handrail** can't run along the far wall at the top, where the open leaf lies. It goes on the stair wall, from 230 mm off the bed downwards, with a grab bar at the hinge post.

## Measuring the 10 cm² once a year

No instrument for air flow is needed, only a fan, a gauge for pressure (about $60, ASSUMED) and a board with a hole.

1. Bed windows: one shut, in the other a board with a small fan that **sucks air out,** so that the room presses the door shut as a fire does. Front door and one window in the rooms open. Magnet off, door shut.
2. **Tape all round the door and its slot.** In the board open a round hole of **36 mm: that is 10 cm².** Set the fan to 25 Pa and leave it alone.
3. Shut the hole, take the tape off. **The pressure must not fall below 25 Pa.** If it does, the door leaks more than the hole.

**Then once more with the fan blowing in, at 10 Pa:** 25 would lift the leaf by itself (3.9 Nm against 2.3 to spare). Sucking alone flatters the door. **The fixed wall's joints count in the same 10 cm²:** tape them in step 2 and free them in step 3 as well. The flow is about 4 L/s, so the rest of the bed space must be fairly tight, or the gauge shows nothing. Also after every spring change, and the door dropped every month and after every move.

## Not shown

- That such a soft seal holds 10 cm² after a year, after shaking, and at 200 °C. **The fire options study's worn and hot figure for this kind is 43 cm², and at that the slowest sleepers do not have enough time.** So 10 cm² new is likely, 10 cm² in a hot fire is not.
- Four minutes at 300 °C: steel and wool last, but whether the hanging sheet keeps the leaf flat only a trial shows.
- How much smoke the fixed wall, the deck and the bed's own fan duct let through.
- Room: stairs with the leaf, handrail and heads that duck there; the layout study decides. Whether the far wall carries the post.
- Where SAF-14 is not met or not shown on paper: 10 cm² hot, 22 N for an obstacle near the hinge, the fan's few seconds.
- In a bed fire a shut door does harm (DEC-046). This door doesn't change that.

## What next

1. Bed fire study reads this. 2. Layout says if 448 mm, 453 on the stairs and the rail work; if not, the sliding leaf that drops onto its seals is next. 3. With the owner's yes: three metres of seal and a wooden mock-up with real hinges, about $300 (ASSUMED), dropped 99 times.

**Reviewed** by a separate reader (another Claude): right kind of door, 9 findings, worked in. The worst: the first version hit the stair wall, trusted the magnet across a gap, and forgot the wind through an open bed window. These corrections were not reviewed again.
