# Which nights need ground anchors?

> **On paper only. NOBODY SLEEPS BY THIS PAGE.** SAF-17 still asks for anchors every night, and the raised bed still misses its escape rules. This is a proposal to change SAF-17. Nothing was measured, and nothing here is called safe.

**Question:** setting and testing six anchors takes about 138 minutes. Can calm nights do without, and what makes the other nights quicker?

**Answer, one rule by the strongest gust forecast until 9 in the morning:**

| Forecast gust | Asphalt or gravel | Firm lawn | Soaked or soft ground |
| --- | --- | --- | --- |
| **up to 7 m/s (15 mph)** | **none** | **none** | nobody sleeps |
| **up to 11 m/s (24 mph)** | **none,** if it stays dry all night | **six** | nobody sleeps |
| **up to 15 m/s (33 mph)** | eyes in concrete, or nobody sleeps | **six** | nobody sleeps |
| **above, or thunderstorm, frost on wet ground, snow or ice** | nobody sleeps | nobody sleeps | nobody sleeps |

- **There is no "all ten" step,** because ten places do not exist on this house. So soaked or soft ground stays forbidden.
- **"None" covers at most about 40 to 70% of nights on asphalt or gravel, and 10 to 20% on a lawn.** A guess until counted from weather files; rain, frost, storms and places without a building nearby come off that.
- **The lawn's 7 hangs on one number of the shell study.** It gives 15 m/s for wet ground, our sum gives 19 to 20. If ours is right, a lawn goes up to 11 as well, never higher, because then tipping decides.
- **At places you come back to, leave the anchors in the ground.** 46 minutes by today's rule. About 22 if SAF-17 no longer asked for a pull at every arrival.
- **Better anchors to carry along do not solve it.** Shafts that stay straight weigh about twice as much and still need the test.

CALCULATED by `sim/night-wind/night.py` unless marked. Inputs mostly ASSUMED. This proposal reverses "without anchors nobody sleeps in the house" in [faster-anchors.md](faster-anchors.md), so it needs the requirements thread, the shell study and an engineer.

## "None" only with all of these

1. A forecast that names the gusts, read that evening. No thunderstorm in it. If it names only the mean wind, take 1.86 times that. No forecast: no night.
2. For the 11 step: no rain, dew, frost or snow until morning. Else the 7 step counts.
3. Hitched, wheels chocked, ground level to 1 degree, **front legs jacked until they carry the front of the house.** The hitch ball gives no hold against rolling.
4. **The truck's engine stays off while anyone is inside** (SAF-23).
5. A wind meter on the house that wakes people: at 10 m/s, or 14 on the 11 step while it is dry. With six anchors at 15.
6. **A solid building that is open all night, and the way there tried in the dark.** When the meter sounds, everybody goes there. Nobody unhitches or tows in that wind.

**The alarm will often sound for nothing.** On nights right at the limit perhaps one in five. Whoever learns to ignore it has no protection. That is the weakest point of this proposal.

## Why calm nights may do without

| House with two people asleep, 5,200 kg, wind from the side | Gust it takes with 1.5 to spare |
| --- | --- |
| Tips, legs carry the front / the ball carries it | 23.2 / 21.8 m/s |
| **Tips with everything against it:** on the ball, 1 degree of slope, 5 cm off the middle, rolling on its tyres | **19.0** |
| Slides on dry, hard ground, hitched / not | 24.9 / 18.8 |
| Slides on wet grass, hitched / not | 20.1 / 15.3 |
| Slides on ice, hitched, level / 4 degrees | 12.1 / 6.6 |

- **Hitching helps against sliding and can harm against tipping.** Not hitched, the front stands on two legs with little weight and slides first.
- The shell study says 20 m/s dry and 15 wet for the empty, hitched house (upper values, not reviewed). **We use the smallest figure each time:** 19 dry, 15 wet.
- For comparison: a 5.5 m travel trailer tips at 24 m/s by a published sum, with nothing to spare ([conference paper](https://ams.confex.com/ams/pdfpapers/50675.pdf)). Ours: 28.

**Then 7 m/s come off, because forecasts are wrong.** Wind forecasts miss by 1.5 to 1.9 m/s at weather stations, two hours ahead ([comparison](https://arxiv.org/pdf/2609.12228)). The strongest gust of an hour is about 1.86 times the mean wind ([study](https://www.atmos.albany.edu/facstaff/rfovell/papers/2022-fovell-gallagher.pdf)). Twice that error gives 7.1. **This is a placeholder.** A whole night, 12 hours ahead, is harder to forecast; the reviewer expects 9 to 10. Then the steps would be about 9 and 5. Against that stand the 1.5 on the force and that a low house feels less wind than a mast at 10 m.

## The same thinking hits the rule with anchors

SAF-17 lets people stay up to a **forecast** of 22 m/s, and the anchors are worked out for a **real** gust of 22. That leaves nothing for a wrong forecast. With the same 7 m/s it would be **15.** The bed windows open by hand only up to a real 18. Stricter than today; the requirements thread decides.

## Other ways than carrying six anchors

| Way | Minutes at a stop, one person | Carried | Verdict |
| --- | --- | --- | --- |
| Six anchors set and tested each time | 138 | about 105 kg with plates and gear | only when nothing else works. Whether they can be used again is not shown |
| **Anchors left in the ground at own places** | **46, or 22 without a pull each time** | 23 kg of straps | **best where the owner may change the ground** |
| **Eyes in concrete, or a park's own tie-downs** | **about 22** | 23 kg of straps | good, **only with a paper that names 14 kN in use and 21 at failure.** $50 to 150 for each eye |
| Shafts that stay straight, 35 mm thick | 138 or more | 11 kg for each bare shaft, about 90 kg for six with plates, gear not counted | no: heavy, and a battery driver may not turn them |
| Groups of tent stakes | not counted | 5 to 7 stakes of 4 kg for each anchor, 120 to 170 kg | no: driven and pulled out at every stop |
| Water as weight | hours | 1,900 kg for wet grass at 22 m/s | no: the frame may not carry it |
| **Hitched truck** | **about 10** | nothing | **yes, for the "none" nights** |

Minutes and prices ASSUMED. About 8 minutes for the power come on top wherever straps go on.

**To get from 46 to 22 minutes SAF-17 must change.** Proposal: test each anchor when it is set, with the house away, so that tripod and line have room; again every spring and after a flood. On arrival look at each, tighten the strap, pull none. Against it: rain changes the ground between two tests. The test load is for the engineer; at 21 kN a good anchor could be ruined.

## For others to answer

**Shell has to calculate:**

1. The hitched house **with two people asleep:** tipping and sliding, from the side and at a slant, on dry hard ground, wet hard ground and wet grass, at 1 degree. With the front on the legs and on the ball, and with rolling on tyres and springs.
2. Why it gets 15 m/s on wet ground and we 19 to 20.
3. The wind factors, 2.0 on the side and 1.3 on the roof. Both studies have them from memory.
4. The load on the front leg away from the wind, and whether its pad sinks in a lawn. Tipping starts there.
5. Six anchors that give up to 75 mm, at the real places.
6. The hitch when it takes the side push: about 1.6 kN at 15 m/s, 3.3 at 22.

**Twin:** count the nights from wind files. **Electrical:** truck and house are one metal body with the ground through tyres and legs only. **Fire:** a truck stands under the bed all night. **Controls:** wind meter and its alarm.

## Checks

- **A separate reviewer had 7 findings,** all worked in. The worst: the first table promised six anchors in asphalt and on soaked ground; "dry" was read in the evening although dew and rain come later; the hitch ball takes weight off the legs; grass can never go higher than dry ground. **The corrected version was not reviewed again.**

## Not shown

Friction of these tyres and pads; the night forecast's real error; how many nights each step covers; whether people would really get up and walk to another building. A structural engineer has to accept any night without anchors.
