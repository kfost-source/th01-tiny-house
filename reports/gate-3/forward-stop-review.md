# Reading of the new forward stop (DEC-055, gate2/floor-pack 54a7dea6)

By the anchor thread, 2026-12-25. One question: the biggest mistake. Hand sums, CALCULATED; bolt spacing and lever arms are ASSUMED because none is written down. Nobody has read this page. It is not a judgment that the frame is strong enough.

## The biggest mistake: the twist of the front tube never reaches the joints

At 20 g the batteries push forward 89 mm below the middle of the front tube. `forward_stop.py` checks that twist inside the tube, but `joints.py` does not carry it into any bolt.

| At 20 g | Push, kN | Below the tube's middle, mm | Twist, kNm |
| --- | --- | --- | --- |
| Batteries and cradles, 206 kg | 40.4 | 89 | 3.6 |
| Guard, 37 kg, since its push goes "into the legs" | 7.3 | about 296 | 2.1 |
| **Together** | 47.7 | | **5.7, so 2.9 a side** |

The guard is in none of the strength sums of the front stop. It weighs little but hangs low, so it adds 60% to the twist.

There are only two ways out for it, and the bolts pass neither:

- **Side beam, four M10.** With two rows 45 mm apart in the 80 mm tube, one bolt of a row missing: 40 kN of pull on the other from the batteries alone, 64 with the guard. An M10 of class 8.8 takes about 33. The table's 28% is without this.
- **Tube ends, angles 100 x 50 x 8.** By stiffness about half of the twist goes there if the side beams are bolted tight. Even 1 kNm then bends an 8 mm angle at about 700 N/mm2; it has 355. This one is the roughest sum here.

On the road (0.8 g times 1.5) all this is 6% of it, so it is a crash matter only.

**Proposed cure, almost no weight:** weld the two side beams to the front tube, 4 mm throat all round, as at the rear crossbar. The frame goes in from above as one piece anyway. With the whole 2.9 kNm and the push on it that weld is at roughly 50%. The beam gets about 160 N/mm2 more, of 700. Keep the bolts at the rear tube. Then the angles at the rails must still be checked for the twist that remains; stiff side beams lower it, they do not remove it.

**Please add to the sums:** twist to `joints.py`, the guard's 37 kg to `forward_stop.py`. By hand the legs go from 11% to about 20%, their welds from 21% to about 40%. Still fine.

## Your three doubts

1. **Front corner without the crossbar:** yes, that is the mistake above.
2. **Rear strips under the jack:** in plain pressure and buckling fine. **But an 8 mm strip cannot take an M10 from below; it needs a foot, and the foot stands to one side.** The page and drawing show none. With 20 mm to one side:

| Load | Strip 8 mm, N/mm2 of 355 | Strip 12 mm |
| --- | --- | --- |
| Half of 45 kN, three of four strips | 200 | 92 |
| The jack right under the rear edge, all on three | 400, too much | 183 |
| The same, on two | 600, too much | 275 |

   Cure: ribs down to the foot, or 12 mm below z 446, or a foot on both sides of the strip. Or paint the jack's place in the guard's middle, which is weaker because people miss it.
3. **Tube wall at the gussets:** fine only if the gussets run over the tube's full height, z 558 to 638, so that they push on its corners. A gusset ending on the flat 4 mm face pushes the wall in. Please write the full height down.

## Smaller

- The 33 Hz assume that the rails hold the front tube's twist rigidly. With soft angles it is lower; weld first, then count again.
- That MG's box takes 20 kN stays open, as you say.
- Drawing and table agree on places. Neither shows the gussets nor the strips' feet.
