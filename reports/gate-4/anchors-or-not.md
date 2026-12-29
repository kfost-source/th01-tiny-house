# Which nights need ground anchors?

> **On paper only. NOBODY SLEEPS BY THIS PAGE.** SAF-17 still asks for anchors every night, and the raised bed still misses its escape rules. This is a proposal to change SAF-17. Everything is still to be measured, and nothing here is called safe.

**Question:** setting and testing six anchors takes about 138 minutes. Can calm nights do without, and what makes the other nights quicker?

**Answer, one rule by the strongest gust forecast until 9 in the morning. LOWERED twice on 2026-12-25 to the shell study's figures ([below](#shells-reviewed-limits)), the second time for six straps, from 11 and 13 to 8; provisional limits. SAF-17 itself is unchanged:**

| Forecast gust | Firm, and dry **until morning:** no rain, no dew | Firm and wet, or dew or rain expected | Soaked, soft, slick or frozen |
| --- | --- | --- | --- |
| **up to 3 m/s (7 mph)** | **none,** ribbed pads on every lawn | **none,** ribbed pads on every lawn | nobody sleeps |
| **up to 6 m/s (13 mph)** | **none,** ribbed pads on a lawn | **six straps,** up to 1 degree | nobody sleeps |
| **up to 8 m/s (18 mph)** | **six straps,** up to 1 degree | **six straps,** up to 1 degree | nobody sleeps |
| **above, or thunderstorm** | nobody sleeps | nobody sleeps | nobody sleeps |

**Everybody is out before a real gust of 15 m/s, no longer 18 or 22** (coordinator, provisional). The wind alarm wakes people at a real 12 with six straps, no longer at 15; **without straps it must sound at 8, no longer at 12,** because on wet ground the house is good for a real 10 only.

**Why 8 on dry ground too instead of 10:** 8 is shell's 15 less the 7 for a wrong forecast. For dry ground nobody has worked out a figure for the straight straps; 10 would need a real 17. If shell shows 17, 10 comes back. With a forecast error of 3.5 a forecast of 8 passes a real 15 on about 2 nights in 100, a forecast of 10 on about 8.

 The house stands level to 1 degree in both cases: shell's reviewed figures name no steeper ground. A lawn gets dew on most nights, so for a lawn take the wet column. On asphalt "six" means rated eyes. **On ice, packed snow or slick mud nobody sleeps, straps or not:** the house would slide about 0.4 m at a real 15 (shell). **With a strap lost nobody stays.** So all six loops are looked at before going to bed.

**So in practice nobody sleeps without anchors.** A forecast gust of 3 m/s is an almost still night, and few nights stay that calm. Whoever wants to sleep in the house needs a place with six anchors.

**On the way** (agreed by the coordinator on 2026-12-25, provisional): no anchors ride in the truck; each place where the house stays has its own set, which stays there ([reusable-anchors.md](reusable-anchors.md#where-do-the-anchors-ride-they-do-not)). **So at a stop in between people sleep aboard only up to the limits without straps, 3 or 6 m/s, otherwise in a motel or with friends.** That is few nights. Until SAF-17 is changed: always elsewhere.

**When a strap lets go:** a switch on each strap shows one that has crept or gone in calm weather, not a weak one, so no limit rises; and the way out after a slide: [way-out-after-slide.md](way-out-after-slide.md).

## Shell's reviewed limits

CALCULATED by the shell study, reviewed there, passed on by the coordinator on 2026-12-25; the report was not read here. Empty house, wheels chocked front and back, wet ground with friction 0.2, slope of 1 degree. **Real gust; forecast is 7 m/s less, rounded down:**

| Case | Wet or unknown, real / forecast | Firm and dry, real / forecast |
| --- | --- | --- |
| Front legs and wheels only | 10 / **3** | 13 / **6** (13.5 until 2026-12-29: shell had left deep cold out; the forecast limit stays, with nothing to spare) |
| Coupled, legs down (nobody sleeps so: fire) | 14 / 7 | 18 / 11 |
| Two front straps only | 15 / 8 | 17 / 10 |
| **Six straps, straight out** (last word, 06:04 UTC, CALCULATED, review still due: wet ground, empty house, air at -20 °C, one anchor gone or soft anchors) | 15 / **8** | no figure of its own / **8** |
| Eight straps, straight out, left unchosen: a fourth pair of places on frame and ground | 17 / 10 | no figure |
| *Six straps, earlier the same day, withdrawn* | *18 / 11* | *20 / 13* |

- **No straps: never above 18 even when coupled, never on ice.** Whether ribbed pads were counted is asked; until then the lower figure counts, also on a lawn.
- **Six straps straight out do not hold lengthwise.** Wind on the front or rear slides the whole house on wet ground from about 21 m/s, with 1.5 kept. Turning the end straps outward was tried and dropped (shell).
- **One strap lost, at a real 22:** the factor is 0.98 with stiff anchors and 0.75 with anchors that give 75 mm. Where 1.5 is asked that is a real 17.8 and 15.6 m/s, if the factor counts the wind's force (to be confirmed).
- **The slide may be 50 mm at most.** 40 cm tears off pipes, cable and steps.
- **The older sleeping limit of 15 is given up** (coordinator, provisional): a forecast of 15 with an error of 7 is a real 22, over the 15 at which everybody must be out. With 15 the wind alarm alone would have to save people, on any night whose forecast is too low.

## Would an alarm allow more?

**Not yet.** The 7 m/s cover a wrong forecast as if nobody noticed the wind. An alarm at 8 (12 with straps) does notice. But it helps only if people are out before the gusts pass the house's limit. SIMULATED with a plain gust model, inputs ASSUMED, not reviewed (`sim/wind-alarm/alarm.py`). Without straps on wet ground, alarm at 8, limit 10; nights on which the limit is passed while people are still leaving:

| How the wind rises | Out in 3 minutes | Out in 7 minutes |
| --- | --- | --- |
| Slowly, 2 m/s more an hour | 1% | 3% |
| Front, 6 an hour | 8% | 19% |
| Sharp front, 15 an hour | 27% | 70% |

A thunderstorm's first gust is faster than all of these: there the alarm comes too late. Add the nights when it is not heard, not believed or broken. If it fails people on so many of the bad nights, today's risk is kept with:

| Alarm fails | Margin, m/s | Without straps, wet / dry | Six straps |
| --- | --- | --- | --- |
| always (today's rule) | 7.0 | 3 / 6 | 8 |
| 30% | 5.0 | 5 / 8 | 10 |
| 10% | 2.6 | 7 / 10 | 12 |

**Why it stays at 3, 6 and 8 for now:**

- **The 7 itself may be too small.** It is twice a forecast error of 3.5 m/s, for a few hours. For a whole night an error of 5 is as likely (reviewer's judgment). Then the margin needed **with** an alarm that fails 30% of the time is 7.2 m/s: all the alarm gives is already used up.
- **It is still to be tried how fast two sleepers get out.** Three minutes is a guess, seven is not absurd.
- **It would sound often:** on 8% of nights with a forecast of 3, on 20% with 5. With a forecast of 8 on dry ground it needs its own setting, 11, or it sounds every second night; a wrong setting is then a new danger.
- **How often, counted by the twin thread** (branch `gate5/digital-twin` d689912c, `sim/twin/night_gusts.csv`; typical-year airport wind, one reading an hour, gust 1.86 times that, forecast error of 3.5 m/s made up; still to be reviewed), **with the older limits of 11 and 13 and the alarm at 15; for 8 and 12 it is still to be run.** Nights in a year, Denver / Minneapolis / Seattle / Phoenix / Atlanta:

| | Allowed by the rule then | Of these, alarm would sound | Real gust still reaches 18 |
| --- | --- | --- | --- |
| Six straps | 214 / 191 / 228 / 309 / 238 | 6 / 5.5 / 2.4 / 1.1 / 3.3 | 0.3 / 0.4 / 0.2 / 0.1 / 0.3 |
| No straps | 37 / 26 / 33 / 110 / 47 | 12 / 10 / 9 / 17 / 14 | not counted |

  **So without straps about every third or fourth allowed night would end outside** (Phoenix every sixth). Nobody will trust such an alarm. Six straps are the way to sleep here. **But the new limit of 8 costs many nights:** the real gust stays under 8 on 24 / 19 / 34 / 58 / 31% of nights, under 11 on 52 / 47 / 67 / 85 / 65% (same file). Airports are windier than a sheltered place; thunderstorms, soft ground and ice are not taken out.
- **Coupling the truck instead of leaving is no way out.** It means working outside between house and truck in rising wind, takes longer than leaving, and the truck may not stand there while people sleep.

**What would change it:** five night trials, dark and unannounced, both people outside and clear within 3 minutes; two separate wind gauges that are tested every evening; forecasts compared with the own gauge over 50 nights. **Then 5 and 8 without straps and 10 with six could be proposed,** with the alarm at 8 on wet and 11 on dry ground.

## Shell's first sums, kept as a record, replaced by the limits above

CALCULATED by the shell study with a severe wind factor, passed on by the coordinator on 2026-12-25; the report was not read here. Real gust, and 7 m/s less as forecast:

| Case | Real gust, m/s | Forecast |
| --- | --- | --- |
| No straps, own legs, two asleep, 1 degree: dry asphalt / dry lawn / wet grass / slick | 16 / 15 / 13 / 11 | 9 / 8 / 6 / 4 |
| The same with the rear jacked off its wheels | 19 / 17 / 16 / 13 | 12 / 10 / 9 / 6 |
| Two front straps only, nothing spare: slick / wet grass and dry lawn | 17 / 20 to 22 | 10 / 13 to 15 |
| Six straps, **stiff anchors that do not give,** empty house, 1.5 kept, all holding: dry to 4 degrees / wet level / wet 2 / wet 4 | 25 / 22 / 20 / 18 | 15 / 15 / 13 / 11 |
| The same, one strap lost | 18 / 16 / 15 / 14 | 11 / 9 / 8 / 7 |
| Empty and hitched: dry hard / wet grass / wet clay | 20 / 18 / 15 | 13 / 11 / 8 |

The 25 counts only as 22, because the house is still to be worked out for more.

- **Where both studies agree:** dry asphalt 16 against our 16.8; the lost front strap, 20.2 kN against our 19.9 for the empty house. **Shell's newer sum says 16; until that is explained the higher one counts.**
- **Where they differ:** wet grass 13 against our 10.3 with smooth pads. Our lower friction explains only part of it (with theirs we get about 11); the rest is open. **Ribbed pads, summed by shell since (two asleep, 1 degree, 1.5 kept): dry lawn 17, wet lawn 15 to 16, smooth pads on a wet lawn 11.** Beyond that the grip of the wheels decides. Ours, 16.7, was too high for a wet lawn. **So 15 is the upper value, and a forecast of 8 on a wet lawn has nothing to spare.** That ribs hold with 0.58 is still ASSUMED; until a pull on a real lawn shows it, 8 is no promise.
- **The test pull stays at 14 kN; shell has withdrawn its 9.** With a rear strap gone and only 1.3 on the wind the next strap gets **14.8 kN** (reviewed). So even 14 does not cover a lost strap at a real 22 m/s. Older sums: [sums](way-out-after-slide.md#one-strap-gone-the-next-one-and-the-slide).
- **Two front straps alone** would take about an hour instead of two and a half and hold surprisingly much, because the front slides first. **But when one lets go nothing is left.** Not proposed; for the engineer.
- **Replaced:** shell proposed to lift the ban on wet ground** up to a real 20 m/s and 2 degrees. That is the 13 in the table. Soaked, soft and slick ground stay out.

## Jacking the rear off its wheels? No

It would gain 2 to 3 m/s, because the front then carries half of the weight instead of a third. One person could do it: about 12 kN on each rear jack, 10 to 15 minutes with a crank (ASSUMED). Four reasons against:

1. **The frame does not allow it.** The frame study leaves most of the weight on the tyres.
2. **The jacks are too weak.** Standing 12 kN each, 16 on the far side at 15 m/s and 21 at 22, with 1.5 on the wind. As drawn they are rated 22, and SAF-16 asks for twice the load.
3. **Against tipping it gains nothing:** the feet stand 0.75 m from the middle, the wheels 1.01. By our sum 19.9 m/s against 20.3 on the tyres, although nothing rolls on springs any more.
4. **Chocks no longer hold anything,** and it takes four big pads instead of two, 40 kg instead of 20. A pad of 50 x 50 cm would press 53 kPa under a front leg already standing, where 48 are allowed on a lawn.

## When the house moves: pipes, cable, steps

Shell: with one anchor gone, and anchors that give 75 mm, the house moves up to **90 mm** at 22 m/s. **With 1.5 on the wind and one strap gone it slides more than 40 cm, 31 cm in shell's newer sum.** No hose, step or cord loop is planned for that; it is the reason to be out before. The table is for 150 mm in every direction (judgement, nothing tried):

| Part | What happens | Needed |
| --- | --- | --- |
| Water hose, waste hose | tight ones pull off or crack their fitting | **60 cm of free length at the house,** no rigid pipe between ground and house. The spring valve shuts the water |
| Shore cord | pulls at the inlet, plug half out under load | the same loop; the cord held at the house, so that the post's plug comes out first, never a bare end |
| Steps at the front and rear door | a gap of 9 cm, or pushed over | hung on the house, feet free to slide; not staked to the ground. The step up from the grass insulated (electrical). **The way out must still work after the house has moved,** in the dark: open. If the steps are gone, sit on the sill and climb down |
| Bed window ladders | hang on the house, foot plate drags | the plate must not be pinned; try it |
| **Neck prop** | leans about 5 degrees and can fall | **not to be counted as a support after a gust** |
| Front legs, rear jacks | slide with the house | look at them before anyone goes back in, nobody under the house |

What 58 and 310 mm do to each part: [way-out-after-slide.md](way-out-after-slide.md#one-strap-gone-the-next-one-and-the-slide).

**After any gust over 15 m/s:** once the wind has dropped, look at straps, legs, prop, hoses, cord and steps before anyone goes back in. **When the alarm sounds people go out first and look at nothing.**

## The rest of the proposal

- **There is no "all ten" step,** because ten places do not exist on this house. So soaked or soft ground stays forbidden.
- **"None" on a lawn hangs on two pads under the front legs,** ribs down on a lawn, rubber down on asphalt, and on whether the legs bear the push sideways: [front-hold.md](front-hold.md). With smooth pads a wet lawn holds only up to 3 m/s. **Hard rolled gravel does not count,** the ribs cannot get in.
- **Which nights?** Counted from airport wind in five cities, 15 to 47% of nights stay under 7 m/s and 50 to 87% under 11 (twin study, typical year, review still due). **With 3 and 6 the share without straps is smaller than the first figures, not counted yet; with six straps it is about the second.** Rain on asphalt, frost, storms and places without a building nearby come off that.
- **The truck does not stay hitched while people sleep.** The bed fire study says no: a burning truck would take both bed windows, both ladders and the floor at once. It stands 10 m or more away. Our own sums give nearly the same steps without it; shell has now summed the house on its own legs too.
- **Sliding of the front decides, not tipping.** The two front legs take 54% of the wind but only 32% of the weight.
- **At places you come back to, leave the anchors in the ground.** 46 minutes by today's rule. About 22 if SAF-17 no longer asked for a pull at every arrival.
- **Six anchors on a strange lawn stay the weak spot.** A second way, pulled straight up, needs about 110 minutes instead of 138 but has unsolved problems of its own ([reusable-anchors.md](reusable-anchors.md)).

CALCULATED by `sim/night-wind/night.py` unless marked. Inputs mostly ASSUMED. This proposal reverses "without anchors nobody sleeps in the house" in [faster-anchors.md](faster-anchors.md), so it needs the requirements thread, the shell study and an engineer.

## "None" only with all of these

1. A forecast that names the gusts, read that evening. No thunderstorm in it. If it names only the mean wind, take 1.86 times that. No forecast: no night.
2. On asphalt, for the 6 step: no rain, dew, frost or snow until morning. Else 3 counts. On a lawn: all ribs sunk, plates flat, no heavy rain.
3. **Not hitched, truck 10 m or more away and clear of all ways out.** Wheels chocked, front legs down and locked, ground level to 1 degree.
4. Chocks on every wheel, both legs locked to their pads, rear jacks up, clear of the ground, so that they cannot dig in when the house slides (trailer to confirm). The 10 m to the truck is a first, rough figure of the bed fire study.
5. A wind meter on the house that wakes people: at 8 m/s (was 12). With six anchors at 12 (was 15).
6. **A solid building that is open all night, and the way there tried in the dark.** When the meter sounds, everybody goes there. Nobody hitches up or tows in that wind.

**The alarm will often sound for nothing.** On nights right at the limit perhaps one in five. Whoever learns to ignore it has no protection. That is the weakest point of this proposal.

## Why calm nights may do without

| House with two people asleep, 5,200 kg, wind from the side | Gust it takes with 1.5 to spare |
| --- | --- |
| Tips on its legs, not hitched / hitched, the ball carries the front | 22.9 / 21.8 m/s |
| Tips on its legs with 1 degree of slope, 5 cm off the middle, rolling on its tyres | 20.3 |
| Slides on dry, hard ground, hitched (comparison only) / not | 24.6 / 18.4 |
| Slides on wet grass with smooth pads, hitched (comparison only) / not | 15.4 / 11.9 |
| **Slides, not hitched, 1 degree, wind also at a slant: rubber on dry asphalt / ribs in firm clay** | **16.8 / 16.7** |
| The same: rubber on wet asphalt / smooth pads on wet grass | 12.4 / 10.3 |
| Slides on ice, hitched, level / 4 degrees | 12.0 / 6.6 |

- **Hitching helps against sliding and can harm against tipping,** because the ball gives no hold against rolling. For fire it is out while people sleep.
- Shell's newest sums for the house on its own legs and hitched are in the table [above](#shells-first-sums-waiting-for-review). Hitched on wet grass it now says 18, we 15.4: open.
- For comparison: a 5.5 m travel trailer tips at 24 m/s by a published sum, with nothing to spare ([conference paper](https://ams.confex.com/ams/pdfpapers/50675.pdf)). Ours: 28.

**Then 7 m/s come off, because forecasts are wrong.** Wind forecasts miss by 1.5 to 1.9 m/s at weather stations, two hours ahead ([comparison](https://arxiv.org/pdf/2609.12228)). The strongest gust of an hour is about 1.86 times the mean wind ([study](https://www.atmos.albany.edu/facstaff/rfovell/papers/2022-fovell-gallagher.pdf)). Twice that error gives 7.1. **This is a placeholder.** A whole night, 12 hours ahead, is harder to forecast; the reviewer expects 9 to 10. Then 9 would become about 7. Against that stand the 1.5 on the force and that a low house feels less wind than a mast at 10 m.

## The same thinking hits the rule with anchors

SAF-17 lets people stay up to a **forecast** of 22 m/s, and the anchors are worked out for a **real** gust of 22. That leaves nothing for a wrong forecast. With the same 7 m/s it would be 15, **and with the reviewed limits 11 on wet and 13 on dry ground.** The bed windows open by hand only up to a real 18. Stricter than today; the requirements thread decides.

## Other ways than carrying six anchors

| Way | Minutes at a stop, one person | Carried | Verdict |
| --- | --- | --- | --- |
| Six anchors set and tested each time | 138 | about 108 kg with plates and gear | only when nothing else works. Whether they can be used again is still to be shown |
| **Anchors left in the ground at own places** | **46, or 22 without a pull each time** | 23 kg of straps | **best where the owner may change the ground** |
| **Eyes in concrete, or a park's own tie-downs** | **about 22** | 23 kg of straps | good, **only with a paper that names 14 kN in use and 21 at failure.** $50 to 150 for each eye |
| Shafts that stay straight, 35 mm thick | 138 or more | 11 kg for each bare shaft, about 90 kg for six with plates, gear not counted | no: heavy, and a battery driver may not turn them |
| Groups of tent stakes | not counted | 5 to 7 stakes of 4 kg for each anchor, 120 to 170 kg | no: driven and pulled out at every stop |
| Water as weight | hours | 6,000 kg for wet grass at 22 m/s | no: the frame may not carry it |
| Hitched truck as weight | about 10 | nothing | no while people sleep: fire. For the empty house still open |

Minutes and prices ASSUMED. About 8 minutes for the power come on top wherever straps go on.

**To get from 46 to 22 minutes SAF-17 must change.** Proposal: test each anchor when it is set, with the house away, so that tripod and line have room; again every spring and after a flood. On arrival look at each, tighten the strap, pull none. Against it: rain changes the ground between two tests. The test load is for the engineer; at 21 kN a good anchor could be ruined.

## For others to answer

**Shell has to calculate:**

1. **The house on its legs, not hitched, with two people asleep:** tipping and sliding, from the side and at a slant, on dry hard ground, wet hard ground and wet grass, at 1 degree, with rolling on tyres and springs.
2. Wind at a slant: how much more the front legs then take.
3. The wind factors, 2.0 on the side and 1.3 on the roof. Both studies have them from memory.
4. The load on the front leg away from the wind, and whether its pad sinks in a lawn. Tipping starts there.
5. Six anchors that give up to 75 mm, at the real places.
6. The front legs when they take the side push of the front: about 2.7 kN at 15 m/s, 5.7 at 22.

**Controls:** wind meter and its alarm.

**Answered:** fire says no to sleeping hitched, first judgement. Electrical had no objection to an empty house hitched on shore power, with four rules, first judgement, still to be calculated: the truck then counts as part of the house frame, so every measuring and touch rule covers it; pull the truck's 12 V plug at night, or the house can empty its starting battery, and plug it in before driving; the breakaway cable stays clipped to the truck; shore plug out before driving off, best with a tag on the steering wheel.

## Checks

- **The table with shell's sums had its own reviewer, 6 findings,** worked in. The worst: "dry" was again judged in the evening; wet ground at 15 went beyond what shell proposes; the slide of over 40 cm was left out; the thin reserve of the 9 kN test was unstated. **Second review still due.**
- **A separate reviewer had 7 findings,** all worked in. The worst: the first table promised six anchors in asphalt and on soaked ground; "dry" was read in the evening although dew and rain come later; the hitch ball takes weight off the legs; grass can never go higher than dry ground. After that the truck was taken away and the front support moved to the legs; a second reviewer checked that change and had one finding with several parts, worked in. **Those last corrections still need a second review.**

## Still to be shown

Friction of these tyres and pads; the night forecast's real error; how many nights each step covers; whether people would really get up and walk to another building. A structural engineer has to accept any night without anchors.
