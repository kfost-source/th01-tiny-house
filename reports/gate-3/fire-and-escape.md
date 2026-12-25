# Fire against escape: is there time to get out?

**Result: no, in neither finalist as drawn.** In all twelve bed cases we worked out, smoke takes the sight before the SAF-10 time is over. That rule asks for 3 minutes, or three times the escape time. For fires outside the bed the sum gives sleepers **about 30 to 55 seconds after the alarm.** Only when the fire burns high up and the people stay very low does the bumper-pull give more, up to 110. Two people need about 45 to 65 seconds. **For a fire in the bed itself our own 1 m rule leaves no way out at all, in either house.**

- **The bumper-pull (bed downstairs) is better, but it does not pass either.** Usually the gain is a few seconds: the middle of 3,000 random mixes is 4 s for a kitchen fire. It is 45 to 55 s only if the fire stays high and people stay low. The low bed is why: the head stays under the smoke longer, and there are no stairs.
- **The order holds in nearly every run we tried. The size does not.** A kitchen fire that also burns the cupboards (flames from 0.45 m up) leaves 37 against 39 s, one at the floor 41 against 43.
- **What helps most is not the trailer.** It is a smoke-tight door at the bed, a mattress that burns slowly, a fast linked alarm, and a window with its own ladder for each person.

This is a first hand sum, not a fire model and not a test. **Nothing here shows that a design is safe. Only a fire engineer can judge that.** Times and gas are CALCULATED by `sim/fire/escape.py` from ASSUMED room plans and SOURCED fire data. Full numbers: `sim/fire/results.txt`.

## Time left and time needed, two people in bed

Seconds after the alarm. "Left": until the first SAF-10 limit breaks where the head is. "Needed": until the second head is outside. All windows shut until then.

| Fire | Gooseneck left / needed | Bumper-pull left / needed | SAF-10 asks (gooseneck / bumper-pull) |
| --- | --- | --- | --- |
| kitchen | 30 / 64 | 75 / 62 | 214 / 204 |
| battery box | 40 / 64 | 43 / 62 | 214 / 204 |
| power bay | 55 / 64 | 110 / 62 | 214 / 204 |
| bed | 33 / 46 | 68 / 43 | 180 / 180 |
| entrance | 40 / 64 | 43 / 62 | 214 / 204 |
| diesel | 40 / 46 | 63 / 43 | 180 / 180 |

- **The bumper-pull's kitchen 75 and power bay 110 are best cases.** They need flames at 0.90 and 1.34 m and a head at 1.19 m. Sitting up in bed (1.55 m) the kitchen figure falls to 41 s, less than the 62 needed.
- **The bed row counts only while the fire is small.** Its only way leads past the burning bed, and by our 1 m rule that way is lost.
- **SYS-011 asks for feet on the ground within 60 s.** The first person makes it, the second is down after 71 s (gooseneck) or 68 s (bumper-pull). The rule does not say whether it means one person or both.
- **Bathroom,** one person, awake: 40 to 95 seconds left, 18 to 30 needed. It meets the bare need but not the 3 minutes.
- **Helping a child or an injured person** takes about 93 (gooseneck) or 89 seconds (bumper-pull), or at least 50 by the front door (too kind: it counts normal crawling speed). That is too long for all six fires in the gooseneck and for four of six in the bumper-pull.
- **Which limit falls first: sight.** Always sight, or all three together when the smoke arrives late. 60 °C follows within about half a minute. 1,400 ppm carbon monoxide comes last, 85 to 190 seconds after the start. We are fairly sure of this order for flaming fires. For a smouldering bed carbon monoxide may come first; still to be calculated.
- **A fire in the bed itself is the worst case in the plan.** Both windows are within 1 m of it. The only other way passes beside the bed, through a lane 0.6 m wide.

## Which ways out are left

A way counts as lost if the fire is within 1 m of it or of the path to it (ASSUMED, no heat sum behind it).

| Fire | Gooseneck: from the bed | Gooseneck: from the bath | Bumper-pull: from the bed | Bumper-pull: from the bath |
| --- | --- | --- | --- | --- |
| Kitchen: hob 0.26 to 0.40 m (gooseneck) or 0.18 m from the door | 2 bed windows | own window | 2 bed windows | own window |
| Battery box: 0.08 or 0.025 m from the door | 2 bed windows | own window | 2 bed windows | own window |
| Power bay: 0.86 or 0.78 m from the door | 2 bed windows | own window | 2 bed windows | own window |
| Bed | **none by the 1 m rule;** stairs, past the fire, while it is small | window, door | **none by the 1 m rule;** lane, past the fire, while it is small | window, door |
| Entrance | 2 bed windows | own window | 2 bed windows | own window |
| Diesel heater, tank, cans | 2 bed windows, door | window, door | 2 bed windows, door | window, door |

- **Shared passages.** The two bed windows are on opposite walls and share no door or stairs. They do share one bed space and one layer of smoke. Front door and rear window share the stairs (gooseneck) or the lane (bumper-pull). **So SAF-40 fails for a bed fire in both.**
- **Four of six fires take the front door** in both houses, because hob, battery, power bay and door stand close together. The windows are the main way out, not the spare one.
- **Height above the road:** bed windows 2.29 m (gooseneck) and 1.80 m (bumper-pull). Both need a fixed ladder under SAF-40.

## Why the bed's height matters

| | Gooseneck | Bumper-pull |
| --- | --- | --- |
| Gross room volume (CALCULATED) | 31.7 m³ | 40.5 m³ |
| Head when climbing out of the bed window (ASSUMED, a third up the opening) | 1.68 m | 1.19 m |
| Room for smoke above that height | 11.7 m³ | 20.8 m³ |
| Kitchen fire: sight lost there, after the start | 59 s | 104 s |

Smoke fills from the ceiling down. The raised bed is the highest place in the house, so its people meet it first.

## What helps

Seconds gained for two people in bed, CALCULATED. Gains do not simply add up.

| Change | Gooseneck | Bumper-pull | Remark |
| --- | --- | --- | --- |
| **Door at the bed that seals against smoke,** 10 cm² of gap left | +310 | over +470 | Kitchen fire. Meets the SAF-10 time in this sum, for fires outside the bed space |
| Same door with the 100 cm² gap the air plan needs | +57 | +26 | The gap lets smoke in. A flap must shut it at the alarm |
| **Mattress and bedding that burn slowly** | +56 | +106 | Bed fire |
| Alarm that reacts in 10 s instead of 20 | +10 | +10 | One in every space, all linked |
| Alarm that reacts in 80 s | −60 | −60 | A late alarm loses more than any trailer gains |
| **A window and a ladder for each person** | +18 | +16 | Window fires only |
| Ladder that must be fetched, 30 s | −25 | −25 | So it must hang ready |
| Roof hatch that opens at the alarm | not trusted | not trusted | The sum says smoke stays up for minutes. Too good to believe without a fire model, but worth one |

- **The door is easier in the bumper-pull.** The bed wall already reaches the ceiling; only a lane of 0.62 m is open. In the gooseneck the whole edge of the bed deck and the stairs are open. A curtain is not a smoke door; its gain is still to be calculated.
- **Bed fire:** with slow bedding and a fast alarm the sum gives 100 s (gooseneck) and 184 s (bumper-pull) against 180 asked. But the way out leads past the burning bed and is lost by our 1 m rule, so neither house passes.
- **Bedding counts too.** NIST burned bedclothes on a better mattress: 508 to 525 kW for a queen bed (SOURCED). US law allows a mattress alone 200 kW.
- **Still to be calculated:** a small sprinkler, a non-burning wall between hob and bay, moving the hob away from the door. The sum says nothing against them. A pan alone (111 kW at most, SOURCED) already fills the bed space with smoke, so the last two save the door, not the air.

## How far this can be trusted

| What was changed | Bumper-pull's lead in seconds left, kitchen fire |
| --- | --- |
| Fire growth slow / medium / fast / ultrafast | 47 / 45 / 29 / 18 |
| Free volume 65% / 100% | 38 / 50 |
| Alarm delay 10 to 80 s | 45 |
| Worst posture for the bumper-pull, best for the gooseneck | **−12: the order turns** |

- **3,000 random mixes,** the same fire and people in both houses: the bumper-pull has more time to spare in 99 to 100% of them. The usual lead is only 6 s (kitchen, flames anywhere from floor to hob) to 20 s (bed). Both are out in time in 1 to 6% of draws in the gooseneck and 2 to 22% in the bumper-pull. **These are shares of our guesses, not chances of survival.** Alarm delay, fire growth, waking and climbing move the result most.
- **Check by hand:** a closed formula gives 24.6 and 41.2 s for the smoke layer; the script 24.0 and 41.0.
- **Check against real tests:** in NIST's full-size manufactured home (84.7 m²) flaming fires passed their limits after 154 s (bedroom) and 215 s (living room) on average, SOURCED. The script says 103 and 143 s, but the test alarms also rang later. **After the alarm the two agree:** 59 and 111 s on average over four alarm types in the tests, 67 and 103 s in the script.
- **Even that home gave only 39 to 118 s** after the alarm for a bedroom fire with the door open, depending on the alarms. With the bedroom door closed on the fire: 427 to 1,036 s (SOURCED).

## What the owner can take from this

1. **On fire alone the bumper-pull is slightly better, usually by seconds.** That should not decide the trailer.
2. **Whichever is chosen, draw the sealing bed door, slow-burning bedding, linked alarms and two window ladders** before the plan is frozen.
3. **SAF-10's 3 minutes look out of reach** for an open room of this size with a flaming fire. A fire engineer must say if the limit or the house changes. We do not propose to lower it.

## Biggest weaknesses

- **Escape times are guesses.** We found no measured time for climbing through such a window; HUD's 30 s goal for leaving a room is a judgement. Dressing is left out of the count.
- **Growth of battery, power bay, entrance and diesel fires is ASSUMED** (medium). No test of these boxes exists. Battery gas can also explode; still to be calculated.
- **One battery pack's gas, without flames,** spread through the whole house, gives about 720 to 8,900 ppm of carbon monoxide, depending on the test used. SAF-01 must keep it outdoors.
- **Smoke is taken to spread at once** along the whole ceiling. The bumper-pull's bed wall would slow it, so its lead may be larger. People at the table were not timed.
- **An open window** was given no credit. In the sum it can hold the smoke up for minutes in the bumper-pull, but the climber's head is in that smoke. Hydrogen cyanide, hydrogen fluoride, wind and panic are left out of the count.

## Conflicts found

- **SAF-01 against both plans:** no battery vent within 1 m of an exit, but the box is 80 mm (gooseneck) and 25 mm (bumper-pull) from the front door.
- **SAF-14 and the interior report against this one:** never a tight door at the bed, 100 cm² that cannot be closed. Smoke control needs it closed. A flap that shuts at the alarm needs both threads.
- **Bumper-pull ladders:** the parts list has one ladder for the bed windows, on the door side. SAF-40 wants one at each.
- **Boxes under ways out:** low power box under the bumper-pull's sun-side bed window and the gooseneck's bath window; chemical box under the bumper-pull's other bed window; backup heater 0.04 m beside its bench window, diesel cans about 0.5 m from it.
- **SAF-10 extinguisher** within 610 mm of the door is also within reach of the hob fire. No drawing shows it.
- **SAF-10 does not say** whether its 3 minutes start with the fire or the alarm. We used the alarm. It has no limit for hydrogen fluoride or cyanide.
- **Emergency card 1 and HZ-23** still describe older plans (battery under the door, window over the sun bench, 1.84 m drop).

## Where the numbers come from

- **Shorter gooseneck and bumper-pull:** branch `gate2/interior-short`, commit f6f9926. **Raised deck, room height, floor height:** first set on `gate2/interior-gooseneck`, commit 1ae0749. All drafts. `gate1/layout` (b5a8aac) and `gate1/layout-exits` (ae22247) show an older, shorter bumper-pull; read, not used.
- **Fires:** growth constants from NIST SP 899; foam mattress from [NIST test 044](https://www.nist.gov/el/fcd/design-fires-residential-and-office-items/test044): 7,148 kW after 7.9 minutes; oil from [NIST TN 2133](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2133.pdf); battery from a [UL 9540A module test](https://cdn.shopify.com/s/files/1/0510/6148/9855/files/SK48V100_-230300277SHA-001_tr.pdf) and a [review](https://eprints.whiterose.ac.uk/id/eprint/227052/8/1-s2.0-S2352152X24008739-main.pdf).
- **Alarms and real homes:** [NIST smoke alarm tests](https://corpora.tika.apache.org/base/docs/govdocs1/293/293295.pdf). **Waking:** [150 adults](https://link.springer.com/10.1186/s40621-020-00279-6). **Crawling:** [posture study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10935319/).
- Sources were read through a page reader that summarises; some tables came out garbled. Check them against the originals. Every input, its label and all 18 sources: `sim/fire/inputs.yaml`.

**Checked** by one separate reviewer: 5 findings, all acted on (the lead was overstated, the bed fire has no way out, the comparison with the tests was wrong). The corrections still need a second review.
