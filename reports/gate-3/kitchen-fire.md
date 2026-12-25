# Kitchen fire with two people at the table

**Result: a glass door down to the floor in the rear wall is the best way out we found. By our sum two people need 18 s through it and are out in time in 89% of the mixes. By the rear window as drawn they need 45 s and make it in 34%.** It counts only with fixed steps outside and a clear way inside.

- **First of all, the fire should not start:** a hob that cuts itself off before oil lights. How well that works on our induction hob is unknown and must be tested.
- **The front door past the hob is not decided and not advised.** It works for a small fire that stays in the pan (100%), badly for a big one (20%), and not at all once fire is in the aisle.
- **The glass door is no answer** to a battery fire under that aisle or to a fire at the diesel heater near the rear wall.
- **Steps missing, half asleep or slow:** 27 to 48 s instead of 18. All three together: nearly nobody gets out in time.

Hand sum, 2,000 random mixes, `sim/fire/kitchen_fire.py`; inputs and sources in `sim/fire/kitchen_fire.yaml` (K1 to K6). No fire program, no test. **Shares are shares of our guesses, not chances of survival. Nothing here says a way out is safe; a fire engineer must judge.** SAF-10 asks 180 s and stays not met. Places from the draft plan of `gate2/interior-short`; the place of the glass door is ASSUMED. Choice: DEC-047.

## The glass door, about 760 x 1,930 mm

Seconds after the alarm: middle, in brackets the range that holds 8 of 10 mixes.

| Who and how | Time left | Time needed | Both out in time | Fires up to 111 kW, a third of a litre of oil | Bigger fires |
| --- | --- | --- | --- | --- | --- |
| **Awake, bent low, steps in place** | 40 (18 to 79) | 18 (14 to 22) | **89%** | 100% | 79% |
| The same, upright in the smoke | 22 (10 to 47) | 18 (14 to 22) | 63% | 96% | 32% |
| Steps missing, 0.84 m down | 40 (18 to 79) | 27 (22 to 32) | 73% | 98% | 49% |
| Handle takes 10 s longer | 40 (18 to 79) | 27 (24 to 32) | 72% | 98% | 46% |
| Half asleep | 40 (18 to 79) | 35 (23 to 51) | 58% | 87% | 31% |
| Twice as slow, as an older person | 40 (18 to 79) | 31 (24 to 39) | 65% | 95% | 37% |
| Twice as slow, steps missing | 40 (18 to 79) | 48 (39 to 59) | 38% | 69% | 9% |
| Half asleep, twice as slow, steps missing, upright | 22 (10 to 47) | 83 (58 to 116) | 1% | 3% | 0% |

**Are layout's step times right?**

- **3 s a person through the door: yes, with steps in place.** People left a bus in the dark at 1.4 to 3.5 s each (K5), and a train by its steps with a step box at about 3 s (K6).
- **Without steps, no.** We take 4 to 10 s a person to sit, turn and get down 0.84 m (ASSUMED). In one trial people dropped 0.65 m from a train at about one a second, ages not given (K6), so our figure is careful for the fit. For older people no figures were found.
- **15 to 22 s in all fits people who are awake.** Half asleep it takes 35.
- **3 s for the handle** needs one bar at hip height that opens with a push. Nobody has tried it in the dark.

**What the door needs**

1. **Fixed steps that come down with the levelling legs,** in place before anyone is inside with the hob on. A lamp with its own battery over them.
2. **Nothing ever in front of it.** Inside: table, seat, stool, food boxes, garden bins, shoes, curtain. Outside, 1.5 m deep: diesel stand, ladder rack, ground panels, bicycles, awning legs, snow.
3. **Opens outward, one push, no key, no power,** 89 N or less (SYS-011), also with house and frame out of level. A screen or blind in front must open with the same push.
4. **Safety glass,** a rail or bar so that nobody falls out by day, and a mark in the dark at knee height.
5. **The seat moves away from it.** In the drawn plan it stands before the rear window.

**Does it change the bed fire?** No. Sleepers still go out by their own windows. The door is over 5 m and five steps from the bed, beyond the bed door. It does give people in the rooms a second door at the far end from the front door.

## What helps before anybody has to run

Of 100 pans that burn, in how many is not everybody out in time, with the glass door and steps in place:

| Rank | Measure | Awake | Half asleep | Twice as slow | Weight | Price |
| --- | --- | --- | --- | --- | --- | --- |
| | Nothing more | 11 | 42 | 35 | | |
| **1** | **A fast smoke sensor near the kitchen, not only a light-scatter one.** We already count on it. Without it: | **62** | **80** | **78** | 0.4 kg | not found |
| **2** | **Hob that cuts itself off by the pan's heat.** If it stops half of the fires | 5 | 21 | 17 | about 0.8 kg | not found |
| | If it stops 80% | 2 | 8 | 7 | | |
| **3** | **Nothing above or beside the hob that can burn,** and a small bottle of oil: the fire stays at 111 kW | 7 | 38 | 31 | lining already planned, 18.5 kg in all; less if the wall cupboards over the hob go | board about 26 pounds sterling a sheet |
| 4 | Best automatic extinguisher, as tested | 11 | 41 | 35 | not found | about $1,900 |
| | Not on sale as far as we know: one that always works 30 s after the first flame | 4 | 6 | 5 | | |

All CALCULATED; the shares of fires stopped by the cut-off are ASSUMED.

- **1. The sensor saves the most, about 50 of 100.** In flaming fires the light-scatter kind rang 41 s later than the ionization kind (B5 of `bed_fire.yaml`). A fast sensor near a hob also rings for toast, and alarms that ring too often get switched off. In nine homes smoke alarms 1.5 to 3 m from the stove rang often from cooking, at 6 m rarely ([CPSC](https://www.cpsc.gov/s3fs-public/pdfs/smokealarm.pdf)); **our lower room allows only about 2.3 m.** So: at one end of the ceiling, a hush button for a few minutes, and trials with real cooking. It has to be one of the two kinds that DEC-046 asks for in the rooms.
- **2. The cut-off is the only one that stops the fire itself.** One retrofit kit weighs 0.76 kg packed, reads the heat over the hob and cuts its power, but it is for 230 to 400 V and no longer sold ([page](https://www.safelincs.co.uk/product/firechief-kitchen-stove-guard)). Nothing for our 120 V induction unit was found. A hob with a sensor under the glass is the other way. Either must be tried with 100 g of oil by a laboratory, never at home.
- **3. Nothing burnable** also protects the house after everybody is out. No towels, no oil bottle, no shelf over the hob.
- **4. The extinguisher** costs most and comes too late for the people ([example, $1,904](https://www.firesafetyplus.com/GuardianIII-ModelG300-A-AutomaticFireSuppressionSystemw/ElectricSh.aspx)). It needs a normal hood 0.46 to 0.76 m over the hob. A small magnet can with powder is of the kind that failed every time in the tests.
- **1, 2 and 3 together** leave about 1 to 8 of 100 burning-pan nights, if the cut-off stops 80% (awake 1, half asleep 8, slow 6). **That number stands on a guess.**

## The other fixes

| Fix | Time left | Time needed | Both out in time | Up to 111 kW | Bigger fires |
| --- | --- | --- | --- | --- | --- |
| 1. As drawn: rear window, ladder hung out first | 36 (17 to 65) | 45 (39 to 51) | 34% | 67% | 3% |
| 2. Ladder hangs ready | 36 (17 to 65) | 40 (34 to 46) | 42% | 79% | 8% |
| 2a. The same, both on the ladder at once | 36 (17 to 65) | 34 (28 to 40) | 54% | 92% | 18% |
| 3. Second window at the table, both ladders ready | 36 (17 to 65) | 28 (22 to 35) | 66% | 98% | 36% |
| 4. Front door, past the hob, bent low | 37 (6 to 78) | 20 (15 to 24) | 59% | 100% | 20% |
| 4a. The same, they go when they see the fire | 37 (0 to 78) | 12 (3 to 20) | 66% | 100% | 34% |
| 4c. Front door, upright | 22 (6 to 47) | 20 (15 to 24) | 54% | 94% | 15% |
| 4b. Front door, 15 s wasted first | 28 (18 to 78) | 35 (30 to 39) | 44% | 89% | 2% |
| 5. Hob at the rear instead, front door | 39 (5 to 79) | 20 (15 to 24) | 65% | 100% | 31% |
| 7. Best automatic extinguisher, window with ladder | 36 (17 to 79) | 40 (34 to 46) | 43% | 80% | 8% |

**Check:** the older study has 34 s left and 46 needed at the rear window; ours 36 and 45.

- **Hob that cuts itself off:** first in rank, share not counted. Two electric hobs with a sensor let no oil light, with 4 pans each; two gas ones let all light (K3). On induction oil lit in 13 of 35 tests, after 218 s on average. Guards warned before that in almost all tests, but nobody tested whether they prevent it (K4). A plain timer is not enough.
- **Automatic extinguisher:** too late to save the way out. It acted 47 to 181 s after the first flame; the alarm comes after 10 to 22 s and people have about 36 more. The best kind put out 7 of 7; the powder one failed every time and made the air worse (K2). It may save the house.
- **Lid within reach:** yes. **Only if you stand there already and the fire is in the pan.** Trying and failing costs about 15 s (line 4b). Fire blankets: no count of how often they work was found, and whoever holds one stands in the heat.
- **Nobody carries a burning pan, no water on it.** That is how oil gets into the aisle.

## Why not simply past the hob?

The first version of this page advised it. The separate reviewer showed that this hung on hidden assumptions: people without a body, a fire that stops at the pan, everybody bent low.

| What if | Rear window, ladder ready | Front door |
| --- | --- | --- |
| As counted: 0.25 m from body middle to skin | 42% | 59% |
| People as points without a body, as first counted | 42% | 84% |
| Body 0.35 m, or flames that lean out | 42% | 31% |
| **Fire at the cupboard front** | 42% | **0%** |
| Front door 10 s slower | 42% | 57% |
| People three times as slow | 3% | 46% |

The aisle beside the hob is 0.79 m wide. **The emergency card stays as it is.**

## The bed door plays a part here too

It shuts 10 s after the alarm and the rooms then fill faster: 42% by the window with a ladder, against 61 if it stayed open. It still shuts (`bed-door.md`), because somebody may be asleep there.

## Weak points

- **Boiling over and spitting oil** came within 100 s in tests (K1) and are not counted. Nor is the draught of an opened door, burning clothes or panic.
- Fires grow to 1,000 kW at most here (ASSUMED). In the tests the biggest reached 472 kW and was stopped for safety (K2). One smooth layer of smoke; real smoke near the fire is worse.
- Outside screens at the bed windows are another matter: escape with a screen down is not shown. The shades thread works on it.
- **For the owner's computer, after the bed door cases:** oil fire of 111 and 472 kW on the hob, bed door shutting 10 s after the alarm; heat and sight along the aisle and at the rear at 1.1 and 1.6 m; once with the glass door opened after 15 s.
- **Reviewed** by one separate reviewer before the glass door was added. Body width, place of the fire, size of the fire, shut bed door, heat at the hob and the cut-off claim are corrected because of it. **The corrections and the glass door were not reviewed.**
