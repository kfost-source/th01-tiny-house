# Kitchen fire with two people at the table

**First floor plan. For the second one use `new-plan-fires.md`: 77% instead of 89, and other rules.**

**Result: a glass door down to the floor in the rear wall is the best way out we compared.** By our sum two people who are awake need 18 s through it. Both are out in time in 89% of the mixes if they go bent low, 63% if they walk upright. By the rear window as drawn they need 45 s: 34%.

- **These numbers are soft.** If the smoke hangs 0.2 m lower than our sum says, 74 and 40%. If the alarm comes 10 s later, for example because the hood draws the smoke away, 76 and 42%. The order of the ways out stays the same.
- **It counts only with fixed steps outside and a clear way inside.** Steps missing: 73%. Half asleep or twice as slow: 58%.
- **Better still, no fire:** a hob that keeps the pan under 250 °C, with the smoke alarm cutting its circuit as the second line. Neither is proven on our hob.
- **The front door past the hob is not advised.** It works for a small fire that stays in the pan (100%), badly for a big one (20%), and not at all once fire is in the aisle.
- **The glass door is no answer** to a battery fire under that aisle or to a fire at the diesel heater near the rear wall.

Hand sum, 2,000 random mixes, `sim/fire/kitchen_fire.py`; inputs and sources in `sim/fire/kitchen_fire.yaml` (K1 to K7). No fire program, no test. **Shares are shares of our guesses, not chances of survival. Nothing here says a way out is safe; a fire engineer must judge.** SAF-10 asks 180 s and stays unmet. Places from the draft plan of `gate2/interior-short`; the place of the glass door is ASSUMED. Choice: DEC-047.

## The glass door, about 760 x 1,930 mm

Seconds after the alarm: middle, in brackets the range that holds 8 of 10 mixes.

| Who and how | Time left | Time needed | Both out in time | Fires up to 111 kW, a third of a litre of oil | Bigger fires |
| --- | --- | --- | --- | --- | --- |
| **Awake, bent low, steps in place** | 40 (18 to 79) | 18 (14 to 22) | **89%** | 100% | 79% |
| The same, upright in the smoke | 22 (10 to 47) | 18 (14 to 22) | 63% | 96% | 32% |
| Steps missing, 0.84 m down | 40 (18 to 79) | 27 (22 to 32) | 73% | 98% | 49% |
| Handle takes 10 s longer | 40 (18 to 79) | 27 (24 to 32) | 72% | 98% | 46% |
| Half asleep | 40 (18 to 79) | 35 (23 to 51) | 58% | 87% | 31% |
| Twice as slow in everything, as an older person | 40 (18 to 79) | 36 (28 to 44) | 58% | 90% | 28% |
| Twice as slow, steps missing | 40 (18 to 79) | 53 (44 to 64) | 32% | 60% | 5% |
| Half asleep, twice as slow, steps missing, upright | 22 (10 to 47) | 86 (62 to 116) | 1% | 2% | 0% |
| **Alarm 10 s later,** as with the hood running | 33 (11 to 71) | 18 (14 to 22) | 76% | 99% | 53% |
| The same, upright | 15 (0 to 38) | 18 (14 to 22) | 42% | 80% | 5% |
| **Smoke hangs 0.2 m lower** | 28 (12 to 57) | 18 (14 to 22) | 74% | 98% | 52% |
| The same, upright | 14 (3 to 47) | 18 (14 to 22) | 40% | 77% | 4% |
| The same, half asleep | 28 (12 to 57) | 35 (23 to 51) | 38% | 65% | 12% |
| Fire at its peak in half the time | 31 (12 to 66) | 18 (14 to 22) | 76% | 99% | 55% |
| 5 s lost getting past the seat | 40 (18 to 79) | 22 (19 to 27) | 80% | 100% | 61% |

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

Two kinds of fire need two lists.

### The forgotten pan: oil heats until it lights by itself

**Rank 1 is a hob that cannot make a pan that hot, rank 2 the smoke alarm that cuts the hob's circuit.** No share is given, because nobody has tested either on our hob.

- **There is a warning first.** In 41 NIST tests ionization alarms rang before the oil lit in 38, mostly many minutes before (K2). The three late ones had the range fan running and came 24 to 90 s after the flame. In older tests light-scatter alarms outside the hood missed the time before the fire in 10 of 14 with a fan on (K7).
- **On induction it is short:** oil lit after 218 s on average (K4). A timer of several minutes is no protection.

| | **A. Hob with a sensor under the glass and a set limit** | **B. Smoke alarm opens the hob's circuit** | C. Heat sensor over the hob, own relay |
| --- | --- | --- | --- |
| How | Keeps the pan's bottom under 250 °C. Oil lit at 386 °C or more; 340 °C for the pan and 300 °C for the oil catch 99%, or 315 to 330 °C when the hob stays hot (K7) | A relay module on the alarm line drops a contactor in the hob's feeder. By wire, no software | Looks at the pan from the hood, cuts the feeder |
| On sale for 120 V | Yes: [one unit](https://www.webstaurantstore.com/polyscience-cmc850-control-freak-countertop-induction-range-120v-1800w/981CMC850.html), 1,800 W, 30 to 250 °C | Yes: [relay module](https://www.supplyhouse.com/BRK-RM4-Smart-Relay-120V-RM4), 15 A contact, for its maker's alarms. Contactor still to be chosen. A [plug-in box](https://fireavert.com/products/small-appliance-shutoff) that listens for the alarm, $250, was sold out | Only for 230 V as far as we found |
| Misses | Bent pan, dirt, a tray under the pan. The maker does not claim that it prevents fires | Smoke carried off by the hood; dead alarm or module; any fire that starts at once | Steam, a lid, something in its view (K4) |
| Weight, price | about 5 kg more than a plain hob, ASSUMED (11 kg in its box); $1,500 | about 0.5 kg, under $100, both ASSUMED; module $21 | about 1 kg, no price |
| **Verdict** | **First line** | **Second line, also stops the hob in any other fire** | **Do not build: we would be inventing a safety device** |

- **No plain hob.** Without a proven pan limit nobody fries unattended, and B alone falls short while the hood runs.
- **B must fail to "off".** A dead module looks like "no smoke". So module, contactor coil and hob hang on one breaker, the alarm line is watched, and the monthly alarm test must really turn the hob off. A contactor that welds shut is found only by that test.
- **To prove, by a laboratory:** 100 g of oil on our hob at full power, three pans, one of them bent, hood on and off, ten runs each. Pass: no flame.

### The fire that starts at once: a towel, a splash, oil already burning

Of 100 such fires, in how many is not everybody out in time, by the glass door with steps, bent low:

| Rank | Measure | Awake | Half asleep | Twice as slow | Weight | Price |
| --- | --- | --- | --- | --- | --- | --- |
| | As planned, with a fast sensor in the rooms | 11 | 42 | 42 | | |
| **1** | **That fast (ionization) sensor.** With only a light-scatter one | **62** | **80** | **82** | 0.4 kg | still to be found |
| **2** | **Nothing above or beside the hob that can burn,** a third of a litre of oil at most | 0 to 7 | 25 to 38 | 23 to 39 | lining already planned, 18.5 kg in all; less without wall cupboards over the hob | board about 26 pounds sterling a sheet |
| 3 | Best automatic extinguisher, as tested | 11 | 41 | 42 | still to be found | about $1,900 ([example](https://www.firesafetyplus.com/GuardianIII-ModelG300-A-AutomaticFireSuppressionSystemw/ElectricSh.aspx)) |
| | Not on sale as far as we know: one that always works 30 s after the first flame | 4 | 6 | 5 | | |
| | **Hob cut-off: no gain here.** The fire no longer needs the hob | 11 | 42 | 42 | | |

- **0 or 7** depends on whether the fire grows as fast as a big one or as oil alone.
- **A fire with little smoke, as spirit,** is worse: 22, 56 and 61. A heat sensor in the rooms would help; still to be worked out. No spirit burner, no flambé.

## An alarm nobody switches off

The hob is about 2.3 m from either end of the ceiling. Share of cookings that set off an alarm in nine homes ([CPSC](https://www.cpsc.gov/s3fs-public/pdfs/smokealarm.pdf)):

| Distance from the stove | Ionization | Light scatter | Both in one unit |
| --- | --- | --- | --- |
| 1.5 m | 8.7% | 3.0% | 11.3% |
| 3 m | 4.9% | 6.0% | 8.7% |
| 6 m | 1.1% | 0.9% | 1.1% |

**With two cookings a day that means about 7 false alarms a month from a pair at our distance (CALCULATED, if they ring separately).** That is too many: people will take the battery out. Alarms to the newest US standard were not clearly quieter while cooking ([NIST](https://www.nist.gov/node/1861751)). Here each one also stops the fans and shuts the bed door.

| Way | Not out of 100 in a fire that starts at once, awake / half asleep | Verdict |
| --- | --- | --- |
| Full alarm waits 15 s, or 30 s | 30 / 59, or 49 / 73 | **No** |
| Rings only when both kinds agree, or light scatter alone | about 62 / 80 | **No** |
| Hush button that makes the rooms' sensors deaf for 10 minutes | not counted; see below | **No** |
| **Button that only turns the sound down in the rooms, for 2 minutes, with every sensor still working** | 11 / 42 | **Yes, once it can be built** |

**Why no ordinary hush.** I had proposed one. The reviewer showed the trap: the false alarm shuts the bed door, the sensors in the rooms are deaf, and the pair at the bed gets its smoke only after about 78 s. Sleepers were then out in time in 58% of the mixes instead of 99.

**Proposal**

1. **Fewer causes first.** The pan limit keeps oil from smoking hard. The sensors sit at the ends of the ceiling, out of the air of hood and fans. Toast at the far end or outside.
2. **No delay, any sensor rings everywhere at once.**
3. **The first smoke signal opens the hob's circuit. Nothing but clean air and a person's reset at the hob closes it again;** the quiet button never does.
4. **The quiet button turns the sound down in the rooms only,** for 2 minutes, to a chirp that goes on. The bed keeps its full sound. More smoke, a second sensor or heat brings the full sound back at once.
5. **Then the bed door is opened and latched by hand,** after a look for smoke.
6. **Sealed batteries and a watched line:** a removed alarm chirps at the panel.
7. **Try it with 30 real meals before the first night.** More than one false alarm in two weeks after that: move the sensors, never remove one.

**Still to be solved**

- House alarms on sale cannot do point 4 as far as we know. It needs a small listed fire panel. **Until then: no hush, air the room and wait.**
- **The control concept says danger cannot be silenced while its cause lasts.** Point 4 bends that rule. Controls and a fire engineer decide.
- **The hood runs only with the desk window open and the backup heater off.** In deep cold people would cook without it, with more false alarms. To settle with controls.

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

- **Hob that cuts itself off:** see above. In tests two electric hobs with a sensor let no oil light, with 4 pans each; two gas ones let all light (K3). On induction oil lit in 13 of 35 tests, after 218 s on average. Guards warned before that in almost all tests, but nobody tested whether they prevent it (K4).
- **Automatic extinguisher:** too late to save the way out. It acted 47 to 181 s after the first flame; the alarm comes 10 to 22 s after the flame and people have about 40 more. The best kind put out 7 of 7; the powder one failed every time and made the air worse (K2). It may save the house.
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

- **Boiling over and spitting oil** came within 100 s in tests (K1) and are left out of the count. Nor is the draught of an opened door, burning clothes or panic.
- Fires grow to 1,000 kW at most here (ASSUMED). In the tests the biggest reached 472 kW and was stopped for safety (K2). One smooth layer of smoke; real smoke near the fire is worse.
- Outside screens at the bed windows are another matter: escape with a screen down is still to be shown. The shades thread works on it.
- **For the owner's computer, after the bed door cases:** oil fire of 111 and 472 kW on the hob, bed door shutting 10 s after the alarm; heat and sight along the aisle and at the rear at 1.1 and 1.6 m; once with the glass door opened after 15 s.
- The bath's ceiling counts as part of the room. With its door shut the reviewer gets 82% instead of 89.
- **Reviewed** twice by separate reviewers. The first overturned "past the hob to the front door". The second kept the glass door, and overturned the hush button, the smoke alarm as first line of the cut-off, and one ranking for all fires. **The corrections after the second still need a review.**
