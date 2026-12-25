# The outside of the house

**2026-12-25. Recommendation: A, warm white over a pale warm grey base, with a dark green handle and house number as the only accent.** It is the coolest skin, the easiest to match and to repair, and it adds no weight: the list already holds 20 kg of paint (11 to 29, ASSUMED). Nobody has seen a sample, measured a color or asked a maker.

![The two choices](../../interior/outside/outside.svg)

| | **A. White over pale grey** | B. Pale sage, white trims |
| --- | --- | --- |
| Walls | warm white | pale sage |
| Front door | the same white, dark green handle and number | white |
| Frames of windows and doors | the same white; the frame line comes from shadow only | white, stands out |
| Below the floor: beam, boxes, steps | pale warm grey | pale warm grey |
| **Hottest wall, 43 °C and full sun on it,** new / dirty | **58 / 63 °C** in light wind, 63 / 70 in nearly still air | 63 / 67 °C, and 70 / **76** |
| Foam's limit of 74 °C | kept, 4 K to spare | **missed when dirty and in still air** |
| Heat it lets in on a summer day, dirty | 1.1 kWh, about 0.37 of electricity | 1.3 kWh, about 0.44 |
| Looks | calm, a little like a caravan | more like a garden house, blends into trees |
| Touching up a scratch | one common white | the tint fades, spots show |

**B is only possible with a paler sage** that its maker has tested at 0.70 or more. None has been looked up.

The foam in the walls may reach [74 °C](https://cdn.shopify.com/s/files/1/0211/4276/5617/files/Foamular_250_XPS_Data_Sheet.pdf). **So color is chosen for the foam, not for the power:** a dark house would need only about 0.5 kWh a day more, but its walls would reach 88 to 104 °C. CALCULATED by hand (`interior/outside/outside.py`). White and slate are [one paint maker's figures](https://industrial.sherwin-williams.com/na/us/en/coil-extrusion/sustainability/cool-roof-wall-coatings.html) (0.71 and 0.38 of the sun sent back), sage and dirt are ASSUMED.

**Three rules for either choice**

1. **Wherever foam lies behind, only paint that sends back at least 0.70 of the sun when new,** as its maker tested it. Dirt takes about 0.11 (ASSUMED), and a dirty wall needs 0.55 to keep its foam under 74 °C in nearly still air.
2. **That includes everything below the floor.** Tanks have foam round them and the battery now goes low into the floor, so no slate and no dark paint there. A battery bears far less heat than foam; its thread has to check the sun on its sides and the heat off the road.
3. **The roof is white.** Dirty and in still air it reaches about 78 °C. Its foam (Divinycell H45) is given for [70 °C all the time, and up to 85 on the outer skin of an outdoor panel](https://www.boatbuildercentral.com/MSDS/Diab-Divinycell-H-June-2020-rev19-SI.pdf) (SOURCED, read as a summary). So it fits with 7 K to spare. Under the solar panels everything is still to be calculated.

**Left out:** a dark house (too hot); wood or cement boards (about 9 kg/m², some 400 kg by the study of places); a printed or painted board pattern (looks false from near, and see the next point).

## What color cannot do

- **Look like a house by law.** [San Benito County](https://codelibrary.amlegal.com/codes/sanbenitocounty/latest/sanbenito_ca/0-0-0-38475) asks for wood, cement board or the like on the walls, trimmed windows, and forbids single-piece composite laminate; [Los Angeles](../gate-1/legal-path.md) forbids that too. **Our skin is one.** Paint changes nothing there. Choose places that do not ask for it.
- **Give a fire class.** The skin is 1.2 mm of glass fibre and resin, and no class is known. A [bought sheet of that kind](https://www.buildsite.com/pdf/cranecomposites/Crystalite-Exterior-Smooth-Panel-SCRY-Product-Data-2237479.pdf) prints Class C, the lowest of three. Ours needs its own test, painted as built. Until then: no lot in a fire zone.

## One calm order for everything that sticks out

- **Three lines only:** white roof edge, floor line, ground. Windows and doors get a painted band of 60 mm, no added trim; 30 mm at the rear door, because the climate unit begins 40 mm beside it.
- **The reflective tape is the floor line.** Red and white, 50 mm, about 0.8 m above the road, over the whole lower body and the rear, and on the rear guard bar. That is 4.96 m of 7.41, more than the [half that is asked](https://www.law.cornell.edu/cfr/text/49/571.108). **One gap of 2.4 m stays in front,** because the raised front is too high for tape. The legal thread's reading, not legal advice: defensible. A [letter of the federal agency](https://www.nhtsa.gov/interpretations/aiam5279) on container trailers (1993, read as a summary) names no largest gap and leaves a gooseneck unmarked, if half the whole length is covered. Ours is 64% of 7.78 m with the climate unit behind. A short strip on a low fixed face in front, a support leg for example, would make the case stronger.
- **We do not claim the exception** for trailers "designed exclusively for living or office use": nobody has said whether growing food fits it.
- **Upper rear corners:** two white strips of 300 mm each, one lying, one standing, marked DOT-C2, C3 or C4. White is what the rule asks for; no rule on contrast with a white wall was found.
- **Climate units:** left in their maker's white. Nothing in front of them, no box around them.
- **Battery: nothing to see.** It goes low into the floor. Only its warning sign, its cut-off and its gas outlet show, **and those are never hidden:** the fire service has to find them.
- **Four small wall outlets** (bed air, bath fan, hood, garden) are still to be drawn. Plain grilles in the wall's color.
- **Hatches and boxes** take the color behind them. **Never painted over or toned down:** red handles at the bed windows, cut-off switches, gas and water signs, vents.
- **Steps:** pale grey, not slippery, each with a dark front edge to be seen by. **They are a way out for bare feet:** dark ones could reach 80 to 100 °C in full sun, and even pale ones over 60. So shade over them or a tread that conducts little, and a touch test in the sun before anyone relies on them.
- **Width:** the body is 2,420 mm and 2,438 is the limit, so 9 mm are left on each side. Door handles, lamps and signs on the long sides must be flush.

## Light at the doors

- **One lamp in the head of each door's opening,** about 3 W, warm (2,700 K or less), shining straight down on the steps. It sticks out nowhere and does not glare at neighbors.
- **On by movement after dark, or by a switch inside.** Both come on at any alarm, together with the lamps on the way out, from their small battery. About 30 Wh a day at five hours (CALCULATED).
- **Off while driving, but an alarm always wins:** people may sleep with the truck still coupled. Extra lamps may not weaken the road lamps. No red, amber or blinking light for decoration.
- The garden shines through its window until 22:00. The outside screen dims it if neighbors mind.

## Still to be shown

- Any color on a real sample in the sun, the skin's heat with a sensor, paint on our laminate after frost and stones.
- What a hot skin does to glue and joints; the sums leave out bending.
- Glare of a white wall for neighbors and drivers.
- **Next, with the owner's yes:** two painted pieces of the real wall in the sun for a week with a thermometer. Price still to be looked up.
- **Checked** by a separate reviewer: 8 findings, all acted on. The worst: the first sage door broke our own rule, and slate below the floor had foam behind it. The corrected page still needs a second review.
