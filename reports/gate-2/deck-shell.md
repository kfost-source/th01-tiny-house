# Can the walls carry load, and what if the glue fails?

**Question:** can the glued body take side load and twist with its real openings, how much of the neck's bending do the side walls take, and does the house stay on its frame if a glue line fails? (DEC-018, DEC-020, DEC-027)

**Answer:** the glued body can carry these loads in the model. But **glue must not be the only thing that holds the house on its frame.** With all glue gone and only the eight bolts per side at one place, the body moves about 85 mm at 0.5 g sideways and the bolts and floor skin fail. A second set of bolts in slotted holes cuts that to 12 mm. **A parked house also needs ground anchors:** by hand sum it can start to tip in gusts of 22 to 36 m/s.

Everything here is SIMULATED or CALCULATED. Nothing was built or tested. The trailer is not chosen yet, so the first part lists what holds for any body and the second what belongs to this one gooseneck.

## What holds for any body

| Part | Rule |
| --- | --- |
| Skins | 1.2 mm outside, 0.8 mm inside is enough away from corners |
| Window and door corners | 2 mm more glass fibre on both faces, 200 mm each way, at big windows, at narrow strips between openings, and where rails press on the end walls. 14 kg here, firmer PVC foam at the garden window included. Patches everywhere would weigh 66 kg |
| Openings | 300 mm between them, 500 mm from any step in the wall |
| Glued edge angles (DEC-027) | enough as planned: 38 N/mm at most, 0.5 MPa in the glue, about 12 against an ASSUMED 6 MPa |
| Glue on the frame | elastic strip 50 x 5 mm; carries all road cases with 2.5 while whole |
| Fixed bolts | eight M8 per side at one place, the only place that holds lengthwise |
| Back-up bolts | M8 in blind inserts, holes in the metal slotted **lengthwise** so it can shrink; about 4 per metre on each rail, groups at most 1.2 m apart, most beside the axles |
| Rear end | a flat bar from each rail 300 mm up the rear wall, 8 bolts; 10 for the severest storm |
| Ground anchors | needed; see the storm section |

The back-up weighs about 13 kg in bolts (108 at 0.12 kg, ASSUMED). The rear bars are not counted.

## If the glue fails (0.5 g sideways, with and without 0.4 g braking, and 3 g)

A failed line still presses but does not hold in shear or pull. 60 mm mesh except the first row (100 mm). Bolts: 3.0 kN allowed each, 5 kN/mm, both ASSUMED.

| Case | Body moves on the rails | Lowest value |
| --- | --- | --- |
| All glue gone, eight bolts at one place only | about 85 mm | bolts **0.68**, floor skin **0.73**: fails |
| Glue whole, with back-up bolts | 12 mm | bolts 1.9, skins 2.0 |
| One rail line gone, back-up bolts | 12 mm | front wall glue 1.36 |
| Both rail lines gone, back-up bolts | 12 mm | front wall glue 1.30, skins 1.97 |
| All glue gone, back-up bolts | 12 mm | skins 2.1 |

- Most of the 12 mm is the open rail rolling, not the body sliding. **Open rails need web brackets or a closed section.** The trailer study's own plate model gives the rail 1.41 to 1.60 (read, not rerun).
- Once the rail glue is gone the front wall's glue may follow (1.30 against 2.0 wanted). The bolts then hold alone.
- The reviewer's extra cases with all glue gone, 120 mm mesh: 1 g upward, floor foam **1.37**; 0.8 g braking, 1.77; one bolt group lost, 1.7 or better. Rebound needs a closer look on the final frame.
- Uneven play in the slots, and knocking, are not covered.

## Parked in a storm (45 m/s)

- **Tipping starts at** 22 m/s (lightest, 4,500 kg ASSUMED, on its legs, severe wind factors with roof lift) to 36 m/s (full weight, on its wheels, milder factors). Sliding starts at 24 to 34 m/s with friction 0.4.
- **Straps:** with four on the windward side the worst one pulls 9 to 28 kN upward plus 2 to 6 kN sideways. The end straps carry about 1.6 times the mean. If one anchor lets go, the next rises by up to 15%.
- One common mobile-home anchor is rated at about 14 kN from memory, UNREAD. **Four per side would then not be enough in the severe case.** Anchors, straps, soil and legs still need their own design.
- With anchors that hold, the body stays on its frame even with all glue counted as gone, but not with the wanted margin: rear bracket bolts 0.86 of what is allowed with 8 bolts, floor skin 1.33, rear wall 1.74.
- With the glue whole its ends fall to 0.55 in the same severe storm, so they may start to peel. The bolts are what holds then.
- Wind factors (side 2.0, lift 1.3 for severe) are from memory of the wind codes, UNREAD.

## For this gooseneck only

Interior plan A, openings of 2026-12-24, frame from `gate1/neck-frame` commit 655c55d, 5,670 kg, 19% on the hitch. The cross-member ends beside the axles and the axle tube are being changed.

- **Rear window** 1,150 x 1,030 mm with 480 and 516 mm beside it can stay with corner patches: 2.0 in the storm, more on the road. No help from its frame is counted.
- **Power bay hatch** 880 x 900 mm with 116 kg on its rim: above 2.2 in every case.
- **Garden window** is the weakest corner with plain skins at 3 g: 1.83 on a 55 mm mesh, 0.77 on 90 mm. Patched and with PVC foam it is 2.0.
- **Neck corner at 3 g:** 13 kNm a side with the shell glued, against 30.7 for steel alone in the trailer study, a fall of about 58%. The earlier hand sum said 58 to 71%. The trailer study's own guess with walls was 8.4 kNm, which is too kind.
- **Pin movement at 10 kN**, floor held 3.0 m behind the pin: 3.7 mm up and 4.5 mm sideways with the shell; steel alone 12.5 and 34 mm here, 11.6 and 37 mm in the trailer study.
- **Twist stiffness** (shear stiffness times thickness, openings in, before the hatch was added): 2,700 N/mm in the lower part, 3,700 in the raised part, against 1,900 assumed.
- **Twist of 10.5 kNm** with 1 g: shell 5.1 patched and 1.8 plain, rail glue **1.6**, under the 2.0 wanted. At 6.0 kNm: 5.5, 2.0 and 2.7. Calculated without bolts.
- **Do not size the frame on this help.** The steel should carry its loads alone; the walls make it stiffer and add life.
- The deck floor over the neck beams is only 69 mm thick, a cold place to check when the drawing is final.

## How sure is this?

- **Solver checks:** plate, deep wall, tube in twist and beams within 0.4% of hand answers. Forces balance.
- **Mesh:** the patched skins read 1.5 at the door on 80 mm and 2.0 on 60 mm, because results on coarse meshes are not averaged. Skins at 2.0 are therefore at the limit, with nothing to spare.
- **Reviewed** by a separate reviewer, who confirmed the signs, the 85 and 12 mm figures and the tipping sum. They found twist left out of the rail stress, straps loaded too low, no sliding force, and opposite bolt forces cancelling. All four were corrected and rerun; the corrections were not reviewed again.
- **Not covered:** insert pull-out from foam, peeling, creep and ageing of glue, skin strengths (ASSUMED), fatigue of the shell, dynamics, warping of open rails, fire. A glue and insert pull test must come before any build.

Files: `sim/deck-shell/` (`shell.py`, `house.py`, `house.yaml`, `results.txt`, `results-other.txt`), `tests/test_deck_shell.py`. Run `python sim/deck-shell/house.py lean 60`; other words are `side`, `storm`, `tip`, `edges`, `twist`, `bench`, `gone`.
