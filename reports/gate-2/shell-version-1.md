# Shell version 1

2026-12-25, shorter gooseneck. **Frozen values for everyone who fixes something to the shell or sleeps in it.** SIMULATED or CALCULATED; nothing was ever built, pulled or measured. One separate reader checked the values and found one real mistake, now corrected (last section). A structural engineer has to check all of it before a build.

**In short:** the shell holds the road, also with a softer skin. Things are fixed to aluminium plates glued in **while the panels are made; none can be added later.** The ladder plates pass, two of them without any spare. The house may be slept in only up to a forecast gust of 8 m/s.

**Newer, 2026-12-27:** outdoor units' uprights, garden floor plates of 6 mm with a foam strip, saddle for the roof leads: [shell-rear-units.md](shell-rear-units.md). It wins over the lines below on these parts.

## Rechecked on 2026-12-25, these values win

House as frozen floor plan 5 (fffbbb7e), battery of 524 kg under the floor, trailer frame version 1 (d4b363aa). SIMULATED, `sim/deck-shell/plan5.py`, 100 mm mesh.

**An error in the older runs was found.** Where edges of two openings fell 3 to 10 mm apart, the calculation got strips of cells that thin, and showed stress there that does not exist. Edges that close now join, and the program refuses such strips.

| Lowest value, 1.0 is failure, 2.0 our aim | Skin 18 GPa | Skin 11 GPa |
| --- | --- | --- |
| **Road,** glue whole | 2.6 (floor ahead of the wheels) | 2.3 or more |
| Road, all glue gone | 1.9 (wall at the bed window, all of SAF-08 at 60%) | 1.8 |
| Severe storm, 45 m/s, glue whole, glue lines aside | 1.76 (rail at the rear leg) | 1.76 |
| **Severe storm, all glue gone, empty** | **1.09** (frame's light cross-member behind the neck), 1.36 (floor foam) | **1.05,** 1.37 |

- **Better:** the corner over the front door was never weak: 400 x 400 mm, 2 mm more on both faces, holds 3.5 times at 3 g on the older house where 1.14 was read, 3.2 on this one (2.9 with an 11 GPa skin). We keep the 600 x 600 one, 1.5 kg. **The hood opening needs nothing added on the road: 11 kg less;** its price in a storm stands below.
- **Better:** the riser of the new frame no longer pulls on the front wall, and the floor carries less over the wheels.
- **Worse:** the glue at the rails' front ends reaches its allowed load (1.0 MPa, 40% of its strength) at 0.24 of the severe storm, 0.39 before. The bolts then have to hold the house. Not followed step by step on this frame.
- **Worse:** in that storm with all glue gone the frame's channel C4 x 5.4 behind the neck, x 1,848 in the model and 1,920 in the frame's file, nearly yields. The crossed flats of the frame are not in the model; whether they help is still to be shown. For the trailer study.
- **The back-up bolts move and double.** The frame allows no holes in the neck's flanges, nor in the rails' from x 2,300 to 6,300. So brackets on the webs, at the frame's own places: 16 fixed bolts a side at x 4,010 to 4,380 (8 before, too few: 1.5 at 0.8 g braking), slotted ones, four each, at x 3,600, 3,730, 6,350, 6,600 and 6,890, at the neck 6, 2 and 4 at x 250, 650 and 1,400 (run with 800, where the frame has a butt weld). **The brackets are taken as stiff and are still to be designed.**
- **The bed's floor is 67 mm thick,** 65 mm of firm PVC foam instead of 139 as CAD first drew it.
- Softer skin of 11 GPa: twist stiffness 2,160 N/mm, the trailer counts on 1,900.
- **Not in the model:** the small holes for pipes and air (under 230 mm), the brackets, straps at the places of the strap page (here eight a side), growth and shrinking with heat.

## Skin

- **Buy only a skin with at least 11 GPa stiffness and 150 MPa strength in pull, shown on samples.** All earlier sums took 18 GPa, ASSUMED.
- No skin with a published US fire class is as stiff. The nearest, class A, has 11 GPa and 186 MPa, but its sheet shows only ribbed panels. The chopped ones have 4 to 9.
- Fire class stays open: **test the finished inside surface to ASTM E84 before the build.**

| Lowest value, 1.0 is failure, 2.0 is our aim | 18 GPa | 11 GPa |
| --- | --- | --- |
| Road, 3 g: floor skin wrinkles | 2.59 | 2.3 or more |
| Severe storm, all glue gone, empty: floor foam shears | 1.36 | 1.37 |
| Twist stiffness of the lower part, N/mm; the trailer study counts on 1,900 | 2,600 | 2,160 |

- **The storm value is under our aim of 2.0.**
- On the study's frame the glue at the rails and the neck began to peel in the severe storm at 0.39. Followed step by step it stops after 3 of 196 places and the bolts hold; one wind direction only. Look at the ends of the glue after such a storm.

## Plates for fixing things

Aluminium with threaded bushes, glued between skin and foam. Allowed pull per bolt in kN, half of what the foam should hold.

| Plate, mm | kg | Wall, in or out | Floor | Roof |
| --- | --- | --- | --- | --- |
| 80 x 80 x 4 | 0.07 | 1.2 | | 1.3 |
| **120 x 120 x 5, standard** | 0.19 | **2.4** (outer skin 2.6) | **3.6** | 1.8 |
| 160 x 160 x 8 | 0.55 | 3.3 | 5.3 | |
| 200 x 200 x 8 | 0.86 | 5.1 | | |
| 250 x 350 x 8 | 1.9 | | 8.1 | |
| Long, 120 high x 5, bolts 150 / 250 / 400 mm apart | 1.6 a metre | 1.8 / 2.6 / 2.9 | | |

- **To a hole:** 20 mm from the plate's edge gives the full value, touching it 80%.
- **To the next plate pulled as hard:** gap of 130 mm 90%, 80 mm 75%, 40 mm 65%, touching 50%. **For one row only.** For a group, the whole pull must also stay under 0.10 MPa x 135 mm x the length of panel edge that carries it.
- **Load along the wall:** the standard plate takes 2.7 kN if it acts at most 30 mm off the skin and nothing pulls at the same time.
- 8.1 kN counts only if the pulls' common middle lies within 25 mm of the plate's middle (by hand).
- Outer skin (gas pipes, steps): the same plates behind the outer skin.

| Settled places | Plate |
| --- | --- |
| Two climate units of 11 kg on the rear wall | standard, four each; about 0.7 kN in all with 3 g and 1.5. Keep 20 mm from the glass door's hole |
| Kitchen, hob, fridge, power bay | the long plate, bolts at least 180 mm apart |
| Drinking tank foot, 3.5 kN | 200 x 200 x 8 |

Not in version 1: the dosing machine, its feet are moving.

## Escape ladders

Load asked: a 150 kg person, doubled; from the ladder page. Plates of 5 mm behind the **outer** skin.

| Place | Plate | Asked | Allowed |
| --- | --- | --- | --- |
| Bath, four bolts 200 mm apart, 35 mm from the hole, rows 0.60 m apart | 100 x 760 | 1.42 out with 0.4 down | 1.55 |
| Bed, upper bolts, 40 mm from the hole | one piece of 240 x 250 for each upper and lower bolt | 1.4 | 2.2 |
| **Bed, lower bolts,** 120 mm lower | the same piece | 2.4 | **2.4 in an endless row, about 2.7 with one neighbour** |

- **The glass-fibre strip is safety-critical.** 5 mm solid glass fibre along the lower edge of all three window holes, glued to both skins, 0.8 kg each. Without it the bath holds 0.8. **It must be a channel wrapped round the wall's edge, with flanges of 40 mm on the OUTER faces of both skins, not a flat strip and not flanges under the skins.** The ladder pulls almost square to the skin, 19 N on each mm: 3.7 MPa on a bare 5 mm edge. Under the skins, flanges would peel at about 1.8 MPa, 1.0 allowed (ASSUMED). Outside, the pull presses them on (`strip_glue.py`; found by the reader). It still needs a pull test.
- **Don't shorten the bed piece:** at 220 mm the lower bolt drops to 2.0. It ends at z 1,150 inside the wall's outer face; the deck's glued angle is on the inner face, about 130 mm away.
- Don't make it thicker either: 8 mm gave less, 2.1.
- **Read again:** the lower bolt uses 0.84 of what is allowed, 0.88 with an 11 GPa skin, because only two bolts pull side by side. In an endless row, as first counted, 1.00 and 1.04. The neighbour's pull is ASSUMED (`bed_piece.py`).
- With an 11 GPa skin a little less: 1.9 instead of 2.2 kN in the reader's run of a smaller plate.
- No bolts right through the wall: they leak, and lead current inside.

## Front door and hood opening

- **Front door's hole x 1,040 to 1,946:** 600 x 600 mm, 2 mm more glass fibre on both faces, at its rear top corner. 1.5 kg.
- **Hood opening x 360 to 860, z 2,075 to 2,295: yes, nothing added.** At 3 g on the road the door-side wall holds 2.64 with it and 2.73 without (`results-plan5-hood.txt`, run before the bolts moved). **It does cost strength in the severe storm with all glue torn:** beside the door 1.71 with an 11 GPa skin, 2.21 without the opening; 1.99 with 18 GPa. That is under our aim of 2.0. We accept it, because the frame and the floor foam are weaker in the same case. A round hole of 280 mm gives 2.49 on the road.
- **The bed's air intake must end at z 2,400 or lower:** above that lies the glued corner angle under the ceiling.

## What sits in the openings and in the floor

| Part | Result | Needs |
| --- | --- | --- |
| Door and window latch, 6.7 kN outward | wall's edge holds 11.6 kN at half its strength (SIMULATED) | the channel above also along the latch and hinge sides. **Its bolts are still to be proven:** the claw sits 46 mm in from the frame's edge, and that lever could pull about 10 kN on a bolt; push alone would need five M6 |
| Skylight's raised frame, 6.1 to 8.9 kN up | a frame only glued on top of the roof tears the foam under the skin in the upper case: 0.29 of 0.25 MPa | **the frame goes through the roof and is glued to both skins,** flanges 50 mm: a tenth of what is allowed (CALCULATED) |
| Garden glass on the road, 1.8 kPa from a truck beside it | 15% of the wall's edge (CALCULATED) | frame held by both skins; at least 3 mm of play all round the pane, 1 mm is used |
| Rear glass door | its hole leans up to 16 mm in a storm of 45 m/s, 4 at 22 m/s | in the severe storm it may jam; nobody is inside then |
| Roof with the panels' pull of 3.7 kPa | lowest 3.1 (SIMULATED, `roof_pull.py`) | nothing |
| Four 32 mm lead holes in the floor, x 2,262 to 2,482 | 54 MPa of 75 at the hole's edge, all glue gone, severe storm; 70 with the older bolts | round, 40 mm apart, a sleeve glued to both skins, no larger |
| Floor plates under garden and dosing machine, 8 mm, 31 kg | all pulls at once, with 1.5: 72% near the plates, 96% in the foam beside the rail, read on a 45 mm mesh and not corrected; only the 72% is (SIMULATED). **With the house's own loads on top about 110% of the allowed half strength there,** so failure is still about 1.8 times away. Firmer foam along the rail from x 2,400 to 3,200 would cure it, still to be run. 3.5 kN on a glass front's bolt holds (scaled from the run with 2.9). Two pulls of 7.0 kN need 250 mm: 94%, at 165 mm 106% | bolts 100 mm from the plate's edge |
| Dosing machine's wall shoes, 1.5 kN a bolt | one plate for each shoe | 250 x 370 x 5 mm, four bolts, behind the inner skin (from the table above, still to be run) |
| Guard under the battery, 2 mm sheet | jack of 45 kN in the painted middle: up 10 to 12 mm of 28, kerb 8. **FAILED. A jack between two runners or a 30 mm stone at 40 kN tears the sheet, and with one sleeve missing the painted middle does too.** Whether the battery is then hit is still unknown: the model does not follow a tear | a stronger guard. 2.5 mm of sheet (about 3 kg more) holds the jack between runners only with all sleeves in place; with one missing it tears as well (reader's run). The M10 sleeves see up to 63 kN sideways in the stiff model, more than they can carry (SIMULATED, `sim/floor-guard/`) |

## Wind and sleeping

**Sleeping limits come from the people, not the house:** doors and steps can be used up to a real gust of 15 m/s, and a gust may be 7 m/s stronger than forecast (anchors page). So on every ground: **forecast 8 m/s, alarm 12, everyone out before 15.** Six straps, straight out. **The severe storm of 45 m/s in the tables above is only for the empty house with the full storm set of eight straps a side;** with six the straps would reach 24.6 kN (reader's run), the anchors count for 14.

What the house itself holds is **only a reserve for people who are late**. Real gust, one strap gone, 1.3 on the wind force, air at -5 °C (empty: -20 °C):

| House and ground | Holds, m/s |
| --- | --- |
| Empty, wet | 15 |
| Lived in (4,615 kg), wet or unknown, or anchor moved more than 30 mm | 16 |
| Lived in, wet, anchor moved 30 mm or less | 17 |
| Lived in, dry and firm, anchor moved 30 mm or less | 22 |

- **Never on ice, packed snow or slick mud: leave.** The straps hold nothing lengthwise; at a grip of 0.1 the house slides 0.4 m at 15 m/s.
- **Test pull at every stop:** along the strap to 14 kN (3,150 lb). Pull to 1 kN, mark, go on to 14. Movement along the strap's line, first pull, **30 mm at most.** The sum allows 35.
- **Chocks in front of and behind the wheels are a condition.**
- Turned end straps do not help: with soft anchors they cost 2 m/s sideways.
- **Without anchors nobody sleeps.** Front legs and chocked wheels alone keep 1.5 up to 10 m/s on wet and 13 on dry ground (13.5 until 2026-12-29, without deep cold).
- **Withdrawn:** that a 9 kN test pull is enough, and that rough pads with the rear jacked up hold 21 m/s. Both were wrong.

## Open

1. **Floor under the garden:** simulated, see the table above; still to be tested.
2. **Pull tests on samples, to twice the asked pull, all bolts of a group at once:** the three ladder places with their strip, the garden front's floor plate, the standard plate in wall, floor and roof. Foam in pull is ASSUMED as strong as when crushed.
3. Glue of the plates and of the strip, bushes pulling out, foam behind a sun-heated skin, creep.
4. Brackets for the back-up bolts on the frame's webs; the rail glue followed step by step on the new frame.
5. Peeling glue in other storm directions and on the road; brackets for the straps; side strength of the legs; gust shaking; wind factors against a code.

## Weight against the weight list

Plates: see the interfaces page. New here: three strips 2.4 kg, about 3.5 with their flanges; door corner 1.5; garden floor plates 31. The hood opening adds nothing.

## Where the sums are

| Subject | Script, with its results beside it |
| --- | --- |
| Plates | `sim/fixings/fixing.py`, `edge.py`, `sizes.py`, `strip.py` |
| Softer skin, hood opening, rail glue | `sim/deck-shell/soft_skin.py`, `hood_opening.py`, `rail_glue.py` |
| Recheck, strip glue, frames, garden floor, guard | `sim/deck-shell/plan5.py`, `version1_again.py`, `roof_pull.py`, `small_things.py`; `sim/fixings/strip_glue.py`, `frames_by_hand.py`, `bed_piece.py`, `garden_floor.py`; `sim/floor-guard/guard_eight.py` |
| Straps | `sim/ground-anchors/six_straps.py`, `one_lost.py`, `turned.py`, `lived_in.py` |
| No straps, coupled | `sim/ground-anchors/legs.py`, `coupled.py` |

**The separate reader** (not the author, 2026-12-25) found: the lever of loads along the wall turned the wrong way in `edge.py`, which made the bath plate look up to three times stronger; pull and shear judged apart; the strip as a single point of failure; the spacing rule only for one row; no hold on ice. All worked in. They reran the peeling glue, the straps and a finer mesh and agreed. 

**A second separate reader** (2026-12-25) read the recheck: eight findings, no value under 1.0 in the shell. The guard was called harmless after its sheet had torn; the hood's price in a storm was missing; flanges of the strip on the wrong side; the latch's lever; the house's own loads on the garden floor; a bracket on a weld; a number from the older house; the straps behind the storm values. All worked in here, second reading still due. Not read by anybody: the dosing machine's wall shoes, finer meshes, glue peeling step by step.

Product sheets: [Iso-Tuff IFW](https://www.buildsite.com/pdf/cranecomposites/IsoTuff-High-Strength-IFW-Product-Data-2993595.pdf), [Curtainwall FRCW](https://www.buildsite.com/pdf/cranecomposites/Fire-Rated-Class-A-Curtainwall-FRCW-Product-Data-2992844.pdf).
