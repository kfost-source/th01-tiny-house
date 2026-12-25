# The bed's smoke door

2026-12-25. Asked by the project lead: the door that SAF-14 allows, DEC-046 chose and nobody had designed. Hand sums (`sim/bed-door/door.py`, `door.md`) and reading. **Adopted provisionally as DEC-056, for floor plan 5, with 453 mm of stair width beside the top steps. Everything is still to be built and tried, and nothing here is safe.**

**What this door does not show: that people get out in time in thick smoke, in wind, or when somebody needs help.** It does not show it for the slowest sleepers in middling smoke either. It buys seconds; the early siren and leaving at once count more.

**Result: a hinged leaf on the room side, over the stairs, not a sliding one.** Hinges at the far wall, soft seal once round, two springs, held open by a small magnet. A fire in the rooms presses it shut instead of off its seal, nothing lies on a floor in its way, and hinged doors with a squeezed seal are the only kind for which 10 cm² is an ordinary figure.

**No seal on sale was found that is as soft as first wished.** So the springs are strong, but only over the last 25 mm, and the handle is a lever that pries the leaf off its seal. That keeps the 22 N at the handle. **What gives way is the 22 N for something in the way:** over those last 25 mm the leaf pushes with about 60 N.

**Count with 43 cm² of cracks instead of 10.** 10 is what the new door must show, and every year again. 43 is the fire options study's figure for this kind, worn and hot.

- **Weight:** 17.1 kg with springs, battery and frame, and 16 for the fixed wall beside it: 33 kg against 22 in the plan, **11 more.** A thirstier magnet needs a bigger battery, up to 3.5 kg more.
- **Costs room:** the doorway gets 448 mm wide instead of 508 and 1,141 high (432 is the least we ask of a way out). The open leaf takes about 55 mm of the stairs' width beside the top steps: **about 453 are left, before the handrail, and the plan's own check asks 508.** The stairs can't get wider, because the toilet beside them has exactly its 381 mm. So 453 mm beside the top steps only is accepted for now (project lead, 2026-12-25), until somebody has climbed a full-size cardboard model.
- **Sticks open:** counted as 15% today. We expect less, but only trials show it: 99 drops of a mock-up in a row without a failure show at most 3% **for the machinery. Bags and ties in daily life are not in that, so the fire sums keep 15%.**

**Against an earlier rule:** the fire options study said never to let a door swing over the stairs, because it can push somebody down. We do it all the same: the people behind it leave by the windows, it opens over the stairs only by hand, and every sliding kind leaks more and is lifted off by a fire. The danger stays and has its own line below.

## Air: the door stands open every night

**Behind the shut door there is practically no fresh air.** Carbon dioxide passes 2,500 ppm in half an hour, 5,000 in an hour and a half and 10,000 by morning (cold nights study, `gate2/cold-nights` 368003a5, which also lists the hazard). So, by the project lead, 2026-12-25:

1. **It stands open every night and is shut only by an alarm.** The same alarm wakes everybody, and everybody leaves.
2. **It can be pushed open by hand from the bed at any time,** with the lever, about 17 N (CALCULATED), without power. No lock, no latch.
3. **Nobody sleeps in the raised bed until the door is fitted and tried.**

**It can also fall shut without an alarm:** the door's battery is empty, a wire or relay breaks, the red button or a hard bump frees it. That is the price of a door that shuts when its power fails. A power cut in the house alone does not shut it, because it hangs on its own battery. How people notice:

| | Runs on | When |
| --- | --- | --- |
| Warning "door battery low" | the door's battery | 7 days before it is empty |
| **Sounder "no fresh air",** 75 dBA at the pillow, started by the contact on the shut leaf | **a battery of its own, not the door's** | within 60 s, until a bed window is open or the door is held open again |
| Carbon dioxide alarm at the bed | its own battery | at 2,000 ppm, so in under half an hour, also if the sounder is dead |

Then: open a bed window, look through the pane, and only without smoke open the door. If the magnet no longer holds it, nobody goes back to sleep there. Both alarms are tried with the monthly drop. **Neither is chosen or tried yet, and if both fail nobody notices.**

## Six kinds

| Kind | Leak | What stops it | Fire's press | Room | Verdict |
| --- | --- | --- | --- | --- | --- |
| **A. Hinged, on the room side, opens over the stairs** | 7 cm² new, 43 worn and hot, by the fire options study; a US mobile home's outer door may leak [4.4 at our size](https://law.resource.org/pub/us/cfr/ibr/inc/ansi/aama.1702-2.1995.pdf) | Only something taller than about 190 mm on the top step, or somebody standing there | **Presses it shut** | 55 mm of the stairs | **Recommended** |
| B. Hinged, on the bed side | the same | Bedding, clothes, a foot on the deck | Pushes it open: up to 7.1 Nm, all the springs have to spare and more | Its sweep on the deck | No |
| C. Sliding on the bed side, as in the plan | 16 new, 92 worn and hot | Track dirt, bedding, a leaf that tilts | Lifts it off the seals | None lost | Rubbing seals eat the 22 N (`bed-fan-hole.md`) |
| D. Sliding, dropping onto its seals at the end, as cold rooms do | Better than C, no figure found | As C, and the last drop must happen | As C | A sloping track, more height | Second choice; more parts, heavier |
| E. Smoke curtain that rolls down | Still to be found for this size | Anything under it, side rails | Bulges it | Least | A person has to lift it; nothing to see through |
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
3. **One seal once round,** 3.59 m, a soft silicone tube, pressed square, never rubbed. The bed fan's slot sits in the strip over the doorway, 150 mm high, **inside the same seal,** so it shuts with the leaf and needs no seal of its own. The fan must sit on the bed side of the slot, not on the room side as in `bed-fan-hole.md`: there the leaf passes.
4. **Three hinges and two springs through a linkage** that pulls weakly on the way and strongly over the last 3 degrees. A damper: about 5 s, 10 allowed. **For fingers, both a condition of the last push (SAF-14):** a soft strip along the free edge beside the seal, silicone foam 12 mm wide and 4 thick, thinner than the squeezed seal so that it costs no closing force; and a cover over the whole height of the hinge side, on both faces. Sizes ASSUMED.
5. **Held open by a magnet at the free edge.** 11 N are needed. A brass shim must keep a small gap or it can stick after release, and across a gap a magnet loses most of its hold. So [120 N touching](https://uk.rs-online.com/web/p/magnetic-door-locks/1719654), to be measured at its gap. Its battery hangs on the room side, not at the bed: 170 Wh for 1 W, 340 for 2 (watts ASSUMED), so that it can warn 7 days ahead.
   **The relay contacts of every smoke alarm and of the wheel fire siren stand in the magnet's line, one after the other, without software.** Without the siren's contact the door would still stand open when the garden window goes. A watchdog cuts it too if the controller hangs. A broken wire, a dead battery or a dead relay shuts the door.
6. **On the road a strap holds the leaf shut, from the stairs side, never open.** Nobody can go to bed before it is off, so it can't be forgotten. A contact shows it. No pin: that would be a latch, which SAF-14 forbids.
7. **A sounder of its own, on its own battery,** starts within 60 s of shutting without an alarm, "no fresh air", until a bed window is open or the door is held open again (SAF-14).

## How long it holds smoke

The bed fire study's times behind the shut door (`wheel-fire-sleepers.md`, hand sum, review still due), carried over to our leak: they go with one over the crack area.

| Cracks | Thin smoke | Middle | Thick |
| --- | --- | --- | --- |
| 10 cm², new | 489 s | 231 | 112 |
| **43 cm², worn and hot: count with this** | **114** | **54** | **26** |
| 43 cm², wind of 6 m/s blowing in by the garden window and out by the bed window (reader's sum) | 59 | 28 | 13 |
| 108 cm²: seal stands off by 3 mm all round | 45 | 21 | 10 |

Needed after the garden window has gone (60 s of glass counted): 28 to 49 s in the middle case, 93 for the slowest 1 in 100, 120 with somebody who needs help. **So with 43 cm² and calm air the slowest are out in thin smoke only. In middling smoke those who wake quickly are out, and of those who wake slowly about half. In thick smoke, in wind, or with somebody who needs help it is still to be shown.** The door helps; it does not settle it. What helps most is an earlier siren.

## Three fires, three pressures

| Fire | Presses the leaf | What follows |
| --- | --- | --- |
| In the rooms, or a wheel fire that comes in by the garden window | Shut | Tighter. The bed windows are the way out |
| In the bed | Open. From about 17 Pa the seal relaxes, at about 190 the leaf comes off. The first simulated bed fire gave 9 N on the door at most, about 14 Pa (SIMULATED on a 10 cm grid, passed on by the project lead, says little) | Nobody is shut in; the door still opens by hand. **But the shut door costs time here:** by the same run the bed windows are lost 43 to 52 s after the alarm, 54 to 58 with the door open, and slow people need 58 |

DEC-046 has weighed that: most fires start elsewhere. This door doesn't change it.

## The magnet's line, for the interface sheets

| | |
| --- | --- |
| Line | 24 V from the door's own battery, through all contacts one after the other, to the magnet. At most 3 W, 0.13 A (ASSUMED) |
| In the line | each smoke alarm; **the wheel fire siren;** the watchdog of the controls; the red button at the bed; the melting link; the contact that the door's battery is healthy |
| Each contact | free of voltage, **closed while all is well, open at an alarm, without power, or with a broken wire.** Its alarm needs no server and no controls to open it |
| Wheel fire siren | opens its contact in the same moment as it sounds, and keeps it open until somebody resets it by hand at the siren |
| Time | magnet free within 1 s, leaf shut within 10 s of the alarm |
| Bed fan | its supply runs over a relay on the same line: line open, fan off |
| Power | house supply charges the door's battery; 7 days' warning before it is empty |
| Reported, never needed | leaf held open, leaf fully shut, battery low |
| Electrical's part | charger and fuse for that battery, relay for the bed fan, wires that a fire at the wheels does not short together: **a short across a contact would keep the door open,** so the siren's wire runs apart from the battery's |

## The seal and the forces

**Seal with a published figure:** [Schlegel QL 3078](https://www.sintefcertification.no/Product/Download/11329), foam 9 mm high squeezed to 5: over 20 to 50 N per metre, the softest of eleven in that approval; the others need 50 to 200. It is meant for up to 55 °C, so it shows the force, not the material. **For the door: a hollow silicone tube of the same size in the same force class, 20 to 50, 30 taken as the middle. ASSUMED:** no maker's force for one was found. The first wish, 5 N per metre, is still to be found anywhere.

| Seal needs | 20 N per metre | 30 | 50 |
| --- | --- | --- | --- |
| Turning force to squeeze it | 17.4 Nm | 26.1 | 43.6 |
| Left over from both springs (30 Nm at the end), house 2° out of level | 11.3 | **2.6** | -14.8, does not seal |
| One spring broken | -3.7: shuts, seals badly | -12.4 | -29.8 |
| One spring broken, fire presses with 46 Pa | 3.4 | -5.3 | -22.8 |

| Limit of SAF-14 | Now | |
| --- | --- | --- |
| 22 N at the handle, both sides | 17 N, 21 in a fire that presses with 46 Pa, 27 at 107 Pa (harsh case) | Kept, by a lever of 4 to 1 whose toe pushes against the stop strip. **It is no latch:** let go or broken, it holds nothing; the leaf can be pushed open with about 70 N at its edge. Once free of the seal 14 N |
| Something in the way stops it with 22 N | 10 N on the way, **about 60 N over the last 25 mm at the free edge,** 300 near the hinge | **Gives way, accepted by the project lead on 2026-12-25** in exchange for a soft edge strip and a guard at the hinge side, see below |
| 10 cm² | New and cold likely | Gives way in heat and with wear: count 43 |

- **Without the lever** the same springs would need about 70 N at the handle. Without the strong last push the seal stays open. One of the three had to go; fingers can be guarded, smoke can't.
- **The seal is still the first thing to measure,** after the holidays: a metre of three tubes.
- **The bed fan must stop at once.** At full it pushes the leaf open with up to 6.2 Nm. The same magnet line cuts it, and it needs a few seconds to run down.
- **Wind into an open bed window pushes the door open too.** From about 6 m/s straight at it the seal starts to lift, from 20 m/s the leaf comes off. **While it still swings, about 7 m/s are enough to hold it open:** before the last 25 mm the springs have only 3.7 Nm to spare. The air then blows towards the rooms, which keeps smoke away, but in a lull the seal is what counts. Leaving opens a window, so this is the normal case, not a rare one. To be tried with a window open.

## Why it could stay open, and what is done

| Cause | Done | Left |
| --- | --- | --- |
| Something in the way: the usual cause. In one [study of hinged fire doors](https://publications.iafss.org/publications/fss/11/969/view/fss_11-969.pdf) most failures were doors propped open | It sweeps through air above the stairs. Top step stays empty: painted line, daily look | A tall bag, a person |
| Somebody ties it open | No hook, wedge or latch fits; open without its magnet it falls shut | Cord round the leaf |
| Controller hangs at "on" | Alarm contacts in the line itself, watchdog. Behind them a link that melts at about 70 °C near the ceiling on the room side, a late reserve, and **a red button at the bed that cuts the line by hand** | An alarm that never rings |
| Magnet sticks | Brass shim | Dirt, glue |
| Spring breaks | Two, each shuts it | Leaks more, until the fire presses |
| Hinge or damper jams, leaf warps | Three hinges, monthly drop, contact "fully shut" | The time between trials |
| House out of level | Counted to 2°, 0.7 Nm | More than that: drop it after every set-up |

- **Nobody stays to repair it.** In an alarm the only sound is the fire tone, and people leave by the window. A lamp at the bed shows red if the leaf is not fully shut; pulling is for somebody who lies next to the loop anyway.
- **One pull from the bed, if it costs no time:** a red loop on a cord through the hinge post, about 9 N with both springs dead, 0.24 m of cord. That brings the leaf to its seal, but does not squeeze it: 180 N would be needed. Better leaky than open. It pulls shut only. Cord in a tube, with a plug that seals it. The bed's no-child rule covers the loop.
- **Nobody is locked in:** no latch, a lever on both faces that only pries.
- **Shutting, it pushes somebody on the top steps towards the bed. The danger is the other way: opened from the bed, it can push somebody on the steps down.** So: look through the pane, open slowly, a label that says so. The light on the steps comes on with the door.
- **The handrail** can't run along the far wall at the top, where the open leaf lies. It goes on the stair wall, from 230 mm off the bed downwards, with a grab bar at the hinge post.

## Measuring the 10 cm² once a year

No instrument for air flow is needed, only a fan, a gauge for pressure (about $60, ASSUMED) and a board with a hole.

1. Bed windows: one shut, in the other a board with a small fan that **sucks air out,** so that the room presses the door shut as a fire does. Front door and one window in the rooms open. Magnet off, door shut.
2. **Tape all round the door and its slot.** In the board open a round hole of **36 mm: that is 10 cm².** Set the fan to 25 Pa and leave it alone.
3. Shut the hole, take the tape off. **The pressure must not fall below 25 Pa.** If it does, the door leaks more than the hole.

**Then once more with the fan blowing in, at 10 Pa:** 25 would lift the leaf by itself (3.9 Nm against 2.6 to spare). Sucking alone flatters the door. **The fixed wall's joints count in the same 10 cm²:** tape them in step 2 and free them in step 3 as well. The flow is about 4 L/s, so the rest of the bed space must be fairly tight, or the gauge shows nothing. Also after every spring change, and the door dropped every month and after every move.

## Still to be shown

- 10 cm² after a year, after shaking, and hot. That is why 43 counts.
- That a silicone tube presses with only 30 N per metre.
- The lever: its toe, its passage through the leaf (it needs a seal of its own), and whether a frightened person finds out how it works. It must simply be pushed, or pulled from the stairs.
- **The seal in heat:** silicone tubes are sold for about 200 °C (from memory), the harsh case has 300. So a steel lip shields it on the room side.
- Four minutes at 300 °C: steel and wool last, but whether the hanging sheet keeps the leaf flat only a trial shows.
- How much smoke the fixed wall, the deck and the bed's own fan duct let through.
- Room: stairs with the leaf, handrail and heads that duck there; the layout study decides. Whether the far wall carries the post.
- Where SAF-14 is unmet or not shown on paper: 10 cm² hot, 22 N for an obstacle over the last 25 mm, the fan's few seconds.
- In a bed fire a shut door does harm (DEC-046). This door doesn't change that.

## What next, after the holidays and with the owner's yes

1. **Stairs in cardboard, full size,** leaf open and handrail in place: up, down, with a basket, at night, two people in turn, one helping the other. If it doesn't work, the sliding leaf that drops onto its seals is next.
2. **Three metres of silicone tube,** pressed on a kitchen scale: 30 N per metre at 4 mm, or less.
3. **A wooden mock-up** with real hinges, springs, lever and magnet, dropped 99 times, some with the bed window open and the house 2 degrees out of level; then leaked with the 36 mm hole.

Together about $300 (ASSUMED).

**Reviewed** by a separate reader (another Claude): right kind of door, 9 findings, worked in. The worst: the first version hit the stair wall, trusted the magnet across a gap, and forgot the wind through an open bed window. These corrections, the real seal, the stronger springs and the lever were looked at once more, for fire, by another separate reader: 10 findings, worked in, nothing against the hinged leaf for now. The worst: the wheel fire siren did not release the door at all. The last corrections still need a second review. Neither reader is a fire engineer.
