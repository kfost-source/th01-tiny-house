# How to keep the front of the house from sliding

> **Limits lowered on 2026-12-25 after the shell study's review.** Where this page names a higher wind, [anchors-or-not.md](anchors-or-not.md#shells-reviewed-limits) counts: people are out before a real gust of 15 m/s instead of 22; sleeping up to a forecast of 3 or 6 m/s without straps, 8 with six.

> **On paper only. DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN, and nobody sleeps by it.** Nothing was made or tried, and nothing here is called safe. SAF-17 still asks for anchors every night.

**Question:** without anchors the front slides first, because its two legs take more than half of the wind and a third of the weight ([proposal](anchors-or-not.md)). What holds it in under 20 minutes, one person alone, up to a forecast gust of 11 m/s, better 15?

**Since then the shell study's first sums, waiting for their review, bring the step from 9 down to 8 m/s** ([anchors-or-not.md](anchors-or-not.md)).

**Answer: two pads with ribs on one side and rubber on the other, about 10 minutes. They reach 9 m/s instead of 11 and not 15.**

| Ground | Highest forecast gust without anchors |
| --- | --- |
| Firm lawn or loose gravel, all ribs sunk until the plate lies flat | **9 m/s (20 mph)** |
| Asphalt, rubber side, no rain or dew until morning | **9 m/s** |
| Asphalt that is wet or may get wet | **5 m/s (11 mph)** |
| Soft lawn, hard rolled gravel, or smooth pads on wet grass | **none:** set anchors or do not sleep there |

- **Only if the front legs can take the push sideways.** One leg may have to bend with 4.3 kN m. It is still to be shown that ours can. **This can still break the idea.**
- **15 is not reached:** wheels and tipping run out as well. It stays at six anchors on a firm lawn.
- **Our own proposal was too kind to wet grass.** It had 7 m/s there with smooth pads; measured friction gives 3. Corrected in [that page](anchors-or-not.md).
- One pad weighs about 20 kg. Price for two $150 to 300 (ASSUMED).

![Pad with ribs and rubber](../../sim/front-hold/pad.svg)

CALCULATED by `sim/front-hold/hold.py` unless marked. House on its legs, not hitched, two people asleep, 1 degree of slope, 1.5 on the wind's force, 7 m/s taken off for a wrong forecast. Wind square on the side or at a slant; a slant puts up to two thirds of the push on the front legs.

## Friction

| | Low | Usual | Source |
| --- | --- | --- | --- |
| Tyre on wet grass, sliding | 0.17 | 0.20 | [three grasses, 0.17 to 0.24](https://saferroadsconference.com/wp-content/uploads/2016/05/Peter-Cenek-Frictional-Characteristics-Roadside-Grass-Types.pdf); dry 0.21 to 0.38 |
| Tyre on a wet / dry road | 0.25 / 0.50 | 0.40 / 0.70 | [0.4 and 0.7](https://hyperphysics.gsu.edu/hbase/Mechanics/frictire.html); low values from rubber |
| Rubber on wet / dry asphalt | 0.25 / 0.50 | 0.40 / 0.70 | [0.25 to 0.75 and 0.5 to 0.8](https://engineeringtoolbox.com/friction-coefficients-d_778.html) |
| Smooth pad on wet grass | 0.17 | 0.20 | taken like a tyre, ASSUMED. No figure found |
| Pad with ribs: soil against soil | 0.58 in sand; 15 kPa in soft clay, 25 in firm | same | ASSUMED |

**All of these were measured with braked or dragged tyres, not with a house pushed sideways.** Our earlier 0.3 for wet grass was too kind. With 0.17 our sum for the hitched house on wet grass falls to 15 m/s, just what the shell study had.

## Ways compared

| | Holds, low friction, 1.5 to spare | Highest forecast gust | Minutes alone | Verdict |
| --- | --- | --- | --- | --- |
| Smooth pads, wet lawn | 10.3 m/s | 3 m/s | 7 | no |
| **Ribs, wet lawn, sand / firm clay** | **17.8 / 16.7** | **10 / 9** | **10** | **yes, up to 9** |
| Ribs, soft clay | 12.7 | 5 | 10 | no: too soft to sleep on anyway |
| **Rubber side, dry asphalt** | **16.8** (usual 19.1) | **9** (usual 12) | **7** | **yes, up to 9** |
| Rubber side, wet asphalt | 12.4 (usual 15.3) | 5 (usual 8) | 7 | up to 5 |
| Ground pins through a plate | – | – | about 10 | no: a 60 cm pin holds 0.2 kN in sand, 1.0 in soft clay. And buried lines must be marked first |
| Two slanted anchors at the front | front holds, but the house tips over 1.5 from 20.3 m/s | below 15 | about 50 | no: too slow, and it does not reach 15 |
| Chocks on all wheels | nothing sideways | | 2 | **a must:** without them wind from ahead moves the house |

- At a real gust of 18 m/s the front asks for a friction of 0.60 and the wheels for 0.17. At 22 it is 1.07 and 0.25. **No flat surface gives 1.07.**
- **On a wet lawn the wheels are the next limit,** with 0.17 needed at 18 m/s and 0.17 the lowest measured. Better pads would hardly help further.
- **In clay we count one pad only,** because the leg on the wind's side goes light in a gust.
- Without the 1.5 the house begins to slide at about 20 m/s. Whether it then only moves a little is still unknown: ribs that grip can also trip a leg.

## The pad

- Aluminium plate 50 x 50 cm, 12 mm. One side: four ribs 5 cm deep each way, so that they also stiffen the plate. Other side: rubber, 10 mm.
- **It presses with 33 kPa when standing,** and with 66 if a gust puts the whole front on one leg. If the front weighs as much as SAF-16 allows, 43 and 86. Firm ground is allowed 48 for good; whether a gust may do more is for the engineer.
- A plate of 25 x 25 cm under the leg's foot spreads the load; the aluminium then bends with 43 N/mm2 (ribs not counted). Around welds it bears much less than elsewhere.
- **The leg must be locked to the pad,** by a collar and a pin on both sides, or it slides off the pad instead.
- **The leg is the open question.** If one leg takes the whole push of a gust of 18 m/s, it bends with about 4.3 kN m. It is still to be shown that our legs bear that. If not, a brace between leg and frame is needed, and that costs weight.
- A lawn keeps marks of the ribs. The ribs point up when the rubber side is down: caps on.
- Loose gravel is taken like sand. **If the plate does not lie flat, it does not count.** Then the pad stands on edges of metal.
- **How firm is firm?** A heel pressed in hard leaves hardly a mark. About 25 kPa is meant; a better test is needed.
- **Rear jacks only touch their pads.** If they carried weight, up to a quarter more push would go to the front, and their own pads would have to grip too.

| Step, one person, ASSUMED | min |
| --- | --- |
| Look at the ground, sweep it | 2 |
| Carry two pads, set the legs on them, lock | 3 |
| Press the ribs in, check, level again; lawn and gravel only | 3 |
| Chocks on the wheels | 2 |
| **Together** | **10** |

Part of this is in the unhitching steps already. Pulling the ribs out in the morning and cleaning them is left out of the count.

## Price of the trial with one anchor

| | About |
| --- | --- |
| **Small one:** two listed anchors with plates, pulled level against each other with hoist and scale, ten times in and out. Shows whether the bent shaft can be used again | **$830 to 970** |
| **Whole one:** the same with block and tripod, so that it is pulled up and sideways at once | **$1,230 to 1,370** |

Of that $620 are hoist and scale, which the house needs later anyway. The rest is ASSUMED: anchor $30, plate $20, rope and shackles $60 to 150, a day of a rented driver $50 to 100, tripod $250, block and rope $150. The place needs the land owner's yes and marked lines. The same hoist and scale can drag a loaded pad over wet grass, which settles the friction too.

## For others to answer

- **Trailer:** does a front leg bear 7.2 kN sideways at its foot, 4.3 kN m? What would a brace weigh? Pad and collar.
- **Shell:** the split of wind and weight between legs and wheels, and how much weight the rear jacks take, and wind at a slant (we took three quarters of the push, 15% of the length off the middle, from memory).

## Checks

- **A separate reviewer had 6 findings,** worked in. The worst: in clay only one pad holds; wind at a slant loads the front more; hard gravel does not let the ribs in; the leg belongs in the answer. That took the answer from 10 to 9 m/s, and wet asphalt from 6 to 5. **The corrected version still needs a second review.**

## Still to be shown

Friction of our own pads and tyres, sideways, on any ground; the ribs in hard, dry or frozen ground; the legs. A structural engineer has to accept it.
