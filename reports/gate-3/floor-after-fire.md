# Does the floor stay up when fire has taken its foam and glue over the rails?

2026-12-29, shell. Design stage, SIMULATED with the whole-house model (`sim/deck-shell/floor_burned.py`, results beside it) and checked by hand. It answers the open question of [the heat page](rail-heat-at-the-hangers.md) (floor battery's branch). **Strength only. Gas, smoke, flame and heat in the house are outside this page, so no minute to stay, stand near or go back in follows from it. Everybody leaves at the first alarm, smell, hiss or smoke.**

## Answer

**Yes, for an empty house. Parked on its four legs, calm or in wind up to 25 m/s, the floor stays up** with foam, lower skin and glue gone over both rails from house x 2,150 to 3,990 and the bracket bolts from x 3,896 on gone too. It sinks 5 mm where it sank 3 before.

**It also stays up when the middle strip loses its lower skin** over the fire floor's gap (x 2,584 to 3,732): 10 mm. That answer is weaker: it counts on the middle's foam staying cool and glued to its upper skin. **It fails once the middle strip's whole foam is gone there.** So the floor hangs on the fire floor in the gap more than on the covers at the hangers.

Sinking in mm. "Reserve" is the smallest of the floor's foam in shear, 1.0 means at our limit.

| Lost | Calm, empty | Two people of 150 kg, worse of two places | Reserve, empty; with people | Verdict |
| --- | --- | --- | --- | --- |
| Nothing | 3 | 5 | over 4; 3.7 | |
| Over both rails, 100 wide | 5 | 8 | 4.5; 2.4 | **stays up** |
| The same, inner skin there burned through as well | 7 | 11 | 2.7; 1.5 | **stays up** |
| The same as line 2, wheel boxes' outer skin and foam gone too | 6 | 10 | 3.3; about 2 | **stays up;** the box's 0.8 mm inner skin would buckle, so read this one as kind |
| Over both rails 200 wide, middle's lower skin too | 10 | 19 | 3.2; 1.6 | **stays up** |
| The same, inner skin over the rails burned through | 13 | 22 | 2.4; **1.3** | **stays up, little left with people** |
| 200 wide, middle's lower skin and the lower half of its foam | 21 | 52 | foam pulled 0.14 and **0.45** of 0.20 N/mm² | **empty yes, 1.4 left; with people it fails** |
| All of it: wheel boxes, inner skin over the rails, middle's lower skin | 36 | 39 | | main floor stands, **the narrow strips beside the wheel boxes come loose** |
| Over both rails, and **all** the middle's foam and lower skin | 260 | 820 | | **fails:** the inner skin alone, 138 of 150 N/mm² before anybody steps on it |

## Why it holds

- **The middle strip with a whole lower skin is a beam by itself.** 1.84 m long, 1.4 wide, 7.2 kN on it: 7 N/mm² in its lower skin (150 allowed), 0.02 in the foam (0.20 allowed). That hand sum needs nothing from the strip over the rails.
- **Without its lower skin that is different.** As a simple beam its foam would be pulled 0.19 when empty and 0.35 with people, 0.20 is what we trust. The model finds 0.035 to 0.054 and 0.14, because the closed floor ahead and behind holds its ends. So this case is conditional on both ends staying whole.
- **The strips outside the rails hang on the wheel boxes,** 46 mm of floor between, 0.24 kN a side. The boxes stand open to the same fire.
- **The 3 mm inner skin over the rails** bends with 18 to 25 N/mm² in the middle of the lost strip; at its edges it is several times that, near or over breaking at the corners. **So count it as gone;** the third and sixth line do.
- **The weakest place** is the foam beside the wheel box's rear end, x 4,016, when people stand at x 3,700 near the sun side rail.

## Where the weight lands

| Parked, calm, kN on both rails | Ahead of x 2,150 | Over the strip | Behind x 3,990 |
| --- | --- | --- | --- |
| Whole house | 14.8 | 7.6 | 11.6 |
| Strip gone | 18.4 | 0 | 15.6 |

- The 200 mm of floor next to each end carry **1.3 to 1.9 kN each,** up to 3 with people near. The foam there is pressed with 0.25 to 0.29 N/mm² empty, 0.45 with people; it crushes by a tenth at 0.30 (SOURCED). So the edge gives some millimetres and passes the load on. If the heat creeps on, 300 more at both ends still holds.
- **Legs:** 14 kN on each front, 11 to 12 on each rear one, as before. Both pairs stand outside the hot stretch (x -87 and 4,293).

## Wind

| Gust, strip and middle's lower skin gone | Result |
| --- | --- |
| 15 m/s on the house's own legs, all four sides (nobody stays above this) | same sinking, legs all pressed, rear wall's bolts 5 times what they need |
| 25 m/s, own legs | floor holds, bolts 2.5 times; **the windward front leg starts to lift, just as with a whole floor** |
| Storm of 45 m/s, straps on, all four sides | the floor sinks 12. **The glue on the neck is at 0.60 of what we allow, over the limit, exactly as in the whole house;** the rails' glue goes from 1.47 to 1.35. What we allow is 0.4 of its strength |

The lost bolts are missed little: glue from x 3,990 back and the bars at the rear wall take over. **The model counts 12 bolts on each of those bars; the parts list says 8 to 10.** It should say 12: with 8 the reserve at 25 m/s would be about 1.7.

## If the rail itself gets soft

The heat page has the rail's web past 250 °C in 15 minutes at 800 °C as drawn.

- **On its four legs the rail carries little there:** 8 N/mm² calm, about 30 at 15 m/s, 72 at 25 m/s (beside the rear leg), of a yield of 240 while cold. At 250 °C 91 are left, at 300 °C 48. So calm and 15 m/s pass at 300 °C, 25 m/s does only below about 270.
- **With no rail at all between x 2,150 and 3,990 and the battery on the ground, the walls bridge the gap;** the floor sinks 6 mm, 12 with the middle open. The foam at the rear end is then pressed with 0.65, twice its crushing value, so more sinking follows. A last reserve, nothing to build on.
- **This is true on the legs only.** On its wheels the house stands on the hangers, in the middle of the fire. **Proposal for the requirements thread: a battery half is live only with all four legs down and loaded.** On the road the danger stays: that case is without a sum.

## What I would change at the joint

**For strength: nothing.** Metal feet through the foam would bring the heat straight to the inner skin, and a hard board under the glue is brittle where the floor pulls. Both stay out.

1. **Spend weight on the gap first.** For an empty house the fire floor between x 2,584 and 3,732 has to keep the upper half of the middle's foam cool. For people on it, about 110 of its 135 mm.
2. **Against flame, for the fire thread to judge:** after the foam only 3 mm of glass fibre stand between fire and room. A steel foil 0.5 thick and 250 wide under the inner skin over each rail, x 2,050 to 4,090, would be about 4 kg. An idea without a sum or a test.
3. **Covers of cure 3** buy minutes against gas and flame; the floor's standing does without them.
4. **After any fire floor, glue and rails count as lost,** whatever they look like, until an engineer has judged them.

## The ends of the middle strip (battery's second question)

Ahead of the fire floor (x 2,150 to 2,584) and behind it (3,732 to 3,990) the middle strip is bare. Lower skin lost there, inner skin over the rails burned through 200 wide, mm of foam left at both ends. The foam's pull in N/mm², we trust 0.20:

| Foam left at both ends | Middle over the gap whole: empty; with people | Middle's lower skin over the gap gone too: empty; with people |
| --- | --- | --- |
| **110** | **0.13; 0.27** | 0.21; 0.46 |
| 70 | 0.26; 0.57 | 0.33; 0.79 |
| 40 | 0.67; 1.41 | 0.73; 1.66 |

- **110 with a whole gap: yes, empty; fails with people. 70: over our limit, empty too.** Sinking 10 and 18 mm.
- **So either the ends or the gap may lose their lower skin, both together is a hair over the limit.**
- **Protecting sheets hang from the rails or the battery's cross tubes, the floor is forbidden for that:** its lower skin is the first thing to let go, and they would drop with it.
- **Another way, by hand only:** three aluminium tubes 50 x 50 x 3 lengthwise right under the inner skin, x 2,050 to 4,090, about 9 kg. They carry the middle strip by themselves, 66 N/mm² empty and 120 with two people, without its lower skin and without the lower 85 mm of foam. The fibre wool does more against flame, so it comes first; the tubes are the way out if it proves too weak.
- **Wheel boxes:** the decision is 40 mm of PVC foam (DEC-027), the model counts the softer XPS of `house.yaml`. The floor stands without their outer skin and foam, so for strength they need no cover.

## How it was reckoned

- Model: floor plan 5 on frame version 1, 5,670 kg, mesh 100, 2.8 kN/m² on the floor. Everything outside the lost places is as strong as when cold. Soot, blast, burning gas and fire water are left out.
- **Foam's own give under the glue is put in** (glue strip 15 times softer than glue alone); without it the edge pressure reads 0.55 to 0.87.
- **Heavy single things are spread over the floor in the model.** The dosing machine (162 kg, x 3,206 to 4,203) reaches onto the strip's edge: by hand it asks about two thirds of what the two people do, so an empty house sits between the two columns.
- Weight and landing balance: `tests/test_floor_burned.py`.

**Separate reader, 2026-12-29:** nine findings, all worked in. The biggest: my first "burned through" case was stiffer than the whole skin (reserve 2.7 where 1.8 is right), people stood only in the middle, the half-foam advice clashed with the table, and the storm figures left out the neck's glue. The reader's own runs gave the same corrected figures. The new wording, the wheel box case with everything lost and the rail cases are read by the author only.
