# The bed fan's hole in a fire

2026-12-25. Asked by the coordinator for SAF-14. Hand sum on the second floor plan, `sim/fire/bed_fan_hole.py`; judgment where no number stands. Nothing built or tried.

**Result: yes, the hole must shut with the door, in both fires. It needs no flap of its own if it sits where the bed door covers it.** One moving part instead of two. **An idea, not a design:** the leaf's own leak and force are still to be solved, and that matters more than the hole.

## Is shutting right in both fires?

| Fire in the rooms, sleepers go out by their windows: cracks in all | Out in time | First limit, middle |
| --- | --- | --- |
| 10 cm², what SAF-14 asks | 91% | 122 s |
| 16 cm², a new sliding door with seals (`fire-options.md`) | 90% | 111 s |
| 30 cm² | 89% | 98 s |
| 92 cm², the same door worn | 86% | 81 s |
| 10 cm² and the hole of 150 cm² open | 84% | 75 s |

Shares are shares of our guesses, not chances of survival.

- **Fire in the rooms:** clearly right. The open hole costs up to 47 of 122 seconds. A flap that opens with the air flow does not help: smoke comes the same way as the fan's air. **A worn door loses most of the gain again.**
- **Fire in the bed:** the shut door does the harm, not the hole. An open slot at the ceiling would let some smoke out: 94 instead of 92% with the chosen bedding, 83 instead of 75 in a hard start (reviewer's run, an upper value). That is less than it costs in a fire in the rooms, which is also the likelier one. So shutting still wins.

## Proposal

```
seen from the bed                          cut from above
 ceiling  ============================
 strip    |  leaf, open  | [ slot ]  |      rooms   ->air    | slot |
 150 high |  parked      | 250 x 60  |      ------wall-------|      |--- wall
          |              +-----------+      seal =====================
          |              |           |      [ leaf, parked ]->  slides over slot and doorway
          |              |  doorway  |      bed
          |              |  508 wide |
 deck     ============================
```

1. **A fixed strip 150 mm high over the doorway, with a slot of 250 x 60 mm in it.** The bed fan sits behind it on the room side. The leaf reaches from deck to ceiling, slides on the bed side and covers slot and doorway in one go. One seal runs round the slot, one round the doorway.
2. **Door held open by its magnet: slot open, fan runs. Smoke: magnet lets go, the door covers the slot.** No second magnet, wire or software. The fan stops on smoke as before.
3. **If the leaf sticks,** the slot stays open, but then the doorway is open as well: nothing gets worse by the slot.

| | |
| --- | --- |
| Leak | 10 cm² over 3.6 m round the doorway and 0.6 m round the slot is a mean gap of 0.24 mm. The slot's part: 1.5 cm². **Not credible for a sliding leaf yet:** our own study gives 16 to 92 cm². Count with 30 |
| Air | 20 L/s at 1.3 m/s and about 2 Pa, 30 L/s at 2.0 m/s and 4 Pa |
| Force | **Still to be solved.** A fire in the rooms pushes the leaf off its seals: 6 Pa after 50 s, 46 after 100 (`fire-options.md`), so 4 to 30 N on the leaf. It needs guides over its full height. Seals round doorway and slot rub with about 21 N at 5 N a metre (ASSUMED), so the 22 N allowed at the handle are used up before rollers and pressure |
| Heat | Leaf, strip and seal of the same non-burning make as the door. The fan housing of metal: a plastic one melts and drops |

**If climate must keep its duct to the pillow:** it starts at the slot on the bed side, and the leaf needs room to pass between: the duct's mouth then stands off the leaf. **If the strip cannot be there,** second choice: a steel flap 130 x 130 mm with a hinge on top, held up by the door's own magnet through a pin, closed by its weight. One more part that can jam, one more to test monthly.

## What it costs

- **The doorway loses 150 mm of height,** 1,291 to 1,140 mm. People crawl there. A strip at the ceiling also holds smoke back in a bed fire while the door still stands open: not counted.
- **It closes the last hole for air.** Behind the shut door, with the fan off, the air goes bad: carbon dioxide far over the limit in a night (SAF-14). So this stands only with SAF-14's other conditions: the door open in every normal mode, its own sounder within 60 s of shutting, the carbon dioxide alarm inside, and nobody ever sleeps behind it shut.

## Still to be shown

Track and seal in the 90 mm of wall left beside the strip, and at the far wall, where there is no face to seal against. The 0.24 mm gap after shaking and in frost; whether air from the slot reaches both pillows (climate); the seal in heat; the strip in the plan (layout). For the test: smoke pencil round slot and doorway with the fan on, leak measured, door let go 20 times.

**Reviewed** by one separate reviewer: the force and the leak were counted far too kindly, the alarm claimed did not say what the page said. Corrected, second review still due.
