# A lighter base for the dosing machine

**Replaced on 2026-12-28 by [dosing-hold.md](dosing-hold.md) (DEC-089).** This page stays as the first study; its holder and its platform are not built.

**New place, 2026-12-25: 450 mm further forward,** block x 3,206 to 4,203, y 50 to 660, so that a person can reach the screen and stop button on its rear end.

2026-12-25. Hand sums, no CAD, nothing built. `python garden/dosing_base.py` gives the forces. The machine stays as it is.

**How to hold it on the road without changing it: at the open ends of its four base tubes.** The best place found, **but not a finished way:** room for the legs and the tube's wall are open, and its place waits for floor plan 4. A separate reviewer checked it; the corrections still need a second review.

**Result: no lighter base is shown. About 22 kg for base and road mounts, near the 20 in the weight list (see [below](#holds-that-do-not-share-a-bolt)).** A separate reviewer found that the first version, 12.6 kg, does not reach the steel it should carry and runs into the wheel cover. **What can be saved is at the side walls: about 8 kg (19 lb).** Side wall 1 as one folded aluminium sheet weighs 3.6 kg instead of 6. Side wall 2 can go if the machine moves 30 mm to the rear, as the check of floor plan 2 asks: it would stand right against the house's rear wall. A washable lining there does its work; its weight is left out of the count.

**No base makes the machine fit for the road.** Whether its own frame stands the ride is still to be shown. Its documents have no road load case, and rolling over a bare 20 mm step already falls short of its own rule.

## Why it is hard

| Place, from the machine's own model | mm above the house floor |
| --- | --- |
| Top of the wheel cover, under the front half of the machine's length | 172 |
| Its wheels stand at | 175 |
| Lowest steel that can carry it between the wheels, the ballast plate | **338** |
| Its base rails, bottom and top | 343 and 383 |
| Its tray's front begins | 386 |

- **Nothing in the first version filled the 163 mm** between the platform and the machine's steel.
- **A hook over the base rails has only 3 mm of room** under the machine's tray, and none beside its wheel plates.

## Hold it at the ends of its own tubes

**The machine's four base tubes, 40 x 25 mm, are open at both ends behind pushed-in plugs.** That gives eight places that carry pull, press and push without a hole, clamp or change. Found in the machine's own model; nobody has seen it on a real one, because none is built.

1. **A platform carries the parked machine,** 175 mm above the floor and bridging the wheel cover, for up to 222 kg when full.
2. **A steel bar of 40 x 12 mm is fitted to each end of the machine before it goes to its place.** Its four tongues of 20 x 33 mm go 20 mm into the tubes in place of the plugs; 24 are free there, 36 mm high inside. It takes no more room than the machine's own handles and can be taken off again.
3. **The machine then rolls in toward the wall, and the bars' back ends slide into two steel shoes on the wall,** closed above, below and at the sides, open only to the front. They grip 45 mm of each bar, beside the machine's end.
4. The last 48 mm go up a ramp inside the shoe, 8 mm high: 4 for the soft wheels springing back, 3 for play, 1 clear. The front ends are lifted the same 8 mm by a screw in each front leg.
5. **Pins through each bar and its front leg,** put in from the walkway: three, not in one line (see below). It stops the way out; the leg and its brace carry the front.

**So there are no pins at the back.** The first idea, a rod with a wedge from the front, was dropped after the review: it could not hold the bar along the road, and only about 27 mm lie between tubes and wall.

**One person is strong enough, by the sums.** The empty machine weighs 1,640 N, about 410 N at each bar end, up to 440.

- **Front:** an M12 screw in each leg, under five turns, about 1 Nm.
- **Back:** pushing the two ends up the ramps takes about 270 N in all (friction 0.15), more than rolling the machine; the last bit is pulled in with a screw at the front.
- **Seen from the front:** a mark on each bar meets a mark on the leg only when the back is home, and only then the pin fits.
- **Still to be worked out:** the shoes and their inserts (each 1,965 N up or down, 986 along the road), what keeps the bars in the tubes while the machine rolls, dirt in a shoe. The section at the wall waits for floor plan 4.

**Do the plugs come out without a mark? Still to be shown.** The model has ribbed plastic plugs that push in, 17 mm deep; it says nothing about glue, and the machine is still to be built. Pushed in dry, they should come out with a plastic lever; whether they still hold after that is unknown. Eight new ones cost little, and nothing on the frame changes. **So one wish to the machine's project: fit them dry.** The tongues' plastic sleeves protect the steel inside.

**Room:** a fitted bar takes about 15 mm past each tube end; 45 are free at the screen end, more at the other, and the shoe's side wall has to fit into the rest. **At the outlet end the wheels swing 55 mm past the tubes, just where the bar's leg would stand.** The wheels must be turned inward and locked, or the leg stands in front of the machine. To be drawn.

| Other ways | Why not |
| --- | --- |
| **Straps over the top** | Handles, lifting eyes, lids, the acid cover and a light stand on top where a strap would pass. Doors and skins are thin. Straps give, so the machine sways |
| **Straps at the four lifting eyes** | Made for lifting straight up. Down to the floor they are pulled sideways over the edge |
| **Wheel chocks or brakes** | Rubber wheels hold about 820 N, braking pushes with 1,970 (with factor), and nothing holds upwards |
| Cradle under the ballast plate alone | Carries, but does not hold down. Its place is also crossed by the wheel cover |

## Holds that do not share a bolt

SAF-08 wants the machine held with any one fixing open. **Result: with four bolts at each of two wall shoes and at each of two feet, the plates in wall and floor hold on paper.** The joint between bar and leg, and the machine's own tubes, are still to be shown. **So the machine as a whole is still to be shown to meet SAF-08.**

The loads, settled for all threads on 2026-12-25: 3 g bump, 0.8 g forward, 0.5 g rearward, 0.5 g sideways, each alone at full value, and all together at 60% (ASSUMED). Gravity acts too. Factor 1.5, but not on gravity where it helps.

`python garden/dosing_base.py`, CALCULATED, with bars and legs, 181 kg. Worst of: either bar braking alone, a wall three times softer or stiffer than the floor.

| kN | Hardest wall bolt, one open | One foot, pull and shear together |
| --- | --- | --- |
| Bolts | **four a shoe:** x 3,261 and 3,391 / 4,037 and 4,167, z 238 and 488 | **four a foot,** M8: x 3,231 and 3,291 / 4,137 and 4,197, y 670 and 710 |
| Each direction alone | 1.4 | 1.7 |
| **All together at 60%** | **1.5** | **2.1** |
| If 3 g upward is meant without gravity's help | 1.2 | 2.5 |
| Plate allows (shell, never pulled) | 2.4 | 8.0 for one pull, 5.3 with a neighbour |
| All together at 100%, the first careful count | 1.9 | 4.2 |

- **The machine's own length runs from the rear to the front,** because its doors face the walkway. Its tube ends are at x 3,269 and 4,159, the bars at 3,261 and 4,167 (from its model, read by the import thread).
- **The rail with six floor bolts is out.** Each leg has its own foot.
- **A diagonal tube runs from the top of one leg to the foot of the other,** in front of the machine, on the road only. Without it one leg takes 1.34 kN along the road at 363 mm height, 0.49 kNm: that would pull 6 kN on the foot's bolts or twist the bar beyond its strength. **So the numbers above hold only with the diagonal.** About 1 kg, its joints still to be worked out.
- **Front foot** on floor plate 2, with the glass front's rear post 117 mm away: 5.0 of 5.3 kN together ([drawing](floor-under-garden.md)). The battery is below, so its bolts are blind.
- **Rear foot** in the middle of floor plate 3. The lever of the older place is gone.
- **The wall shoes sit below the garden window,** whose hole begins at z 800.
- **When parked, both legs, their feet and the diagonal come off,** eight floor bolts in all, because the [can for rejected water](dosing-rejects.md) slides out there. Before a drive they go back on: about 15 minutes (ASSUMED), and a line for the departure list.
- **The front foot** (steel, x 3,211 to 3,311) clears side wall 1 at x 3,188.
- **No play.** If one shoe or leg stands loose, the others get too much: 2.8 kN on a wall bolt of 2.4 allowed (a second reader's sum). So each shoe has a screw that clamps the bar, and each leg is set down on its foot by its own screw before the pins go in.
- **All these places move with the machine** in floor plan 5. Do not order plates by them.
- **The shoe** is a flat plate behind the machine's end, 5 mm thick with flush bolts, because only about 27 mm are free there. Nobody can check these bolts without rolling the machine out.
- **The knee between bar and leg** carries all the pull away from the wall, about 0.3 kNm. **With one pin open it would be a hinge, so it needs three pins that are not in one line,** and a plate in the corner. This replaces the one pin of step 5. Drawn nowhere.
- **The machine's own tubes may be weaker than the house wall.** All together at 60% a tongue gets about 1.0 kN, 2.1 with one out (scaled from a reviewer's estimate), against 1.0 and 1.3 below. By the wall formula below that is too much for a tongue that presses only the middle.
- **Still to be shown on the road:** the feet need y 650 to 730 free. Where the stowed table and the bench of floor plan 5 ride has to be checked by layout. The can for rejected water ends at y 640 and stays in its place, empty.
- **About 22 kg in all,** near the 20 in the weight list; the 27 of the version before had the rail in it.
- **Checked** by three separate readers, eight, six and six findings, worked in. A fourth reader found the rear foot's lever. Not in the numbers: about 0.1 kN more from shear that is not shared evenly, how groups of bolts close together behave, shaking.

## Forces

Empty machine, 167.5 kg. 0.8 g braking, 0.5 g sideways, 3 g up and down (SAF-08), one at a time, factor 1.5 included. Centre of mass 512 mm above its wheels' contact (its own model).

| | N |
| --- | --- |
| 3 g, up or down: one end bar | 3,930 |
| each of four tongues / with one out | 982 / **1,310** |
| each of a bar's two supports, on the floor or the wall | **1,965** |
| Braking, push on one end bar | 1,972 |
| Sideways, push | 1,232 |
| Braking or sideways, what lifts | 0; its weight holds it |

- **The weak place is the tube's own wall.** If a tongue presses only its middle, the wall reaches about 193 N/mm², 258 with one tongue out, **387 if only two of four carry,** which a poor fit can cause. The usual yield of this steel is about 205 (from memory). So the tongues must press beside the tube's side walls, and that corner needs a computer model before anybody trusts it.
- Tipping while braking or in a bend is 718 and 730 N, a little less than the machine's own weight there. A bump at the same moment uses that up, so the tongues must hold it too.
- **For the shell study, all with the factor, at one foot:** 3.1 kN down, 2.3 up, 1.35 along the road, 0.7 across. Hardest wall bolt 1.5.
- **Whether the rest of the machine stays whole on the bars is a separate question,** and still open: pumps, probes, doors, scales. It drives empty.
- Bars, legs and leak tray are about 13.5 kg on paper, the platform about 5.5 more: 19 kg. **The 20 kg in the list have no reserve,** and the holds above need about 22.
- A leak tray of 18 L under it holds the whole acid bottle (4.5 L), though at most 1 L is filled. HDPE stands 1 N sulfuric acid (general knowledge). Bleach never goes near it.

## Open

- **Steel as measured in the machine's own model (import thread, 2026-12-25):** base tubes 40 x 25 x 2.0 mm, as assumed here; posts and rails 25 x 25 x 2.5; top rails about 1.2 mm wall; 316 stainless, all welded.
- The section through machine, wheel cover and end bars in CAD.
- The tube's end wall, by a computer model.
- A road test of the empty machine on its bars.
