# When a strap lets go or the house slides: warning, and the way out

> **On paper only. NOBODY SLEEPS BY THIS PAGE. BUILDING FROM IT IS FORBIDDEN.** Everything is still to be built and tried. SAF-17 is unchanged, and shell's sums used here wait for their review.

**Asked:** with one of six straps lost the house is good for a forecast of only 7 to 11 m/s, and the wind alarm at 15 may come too late. Can the straps themselves warn? And how do people get out after a big slide?

**Answer:**

- **CORRECTED 2026-12-25, shell's reviewed figures:** with a rear strap gone the house slides about **20 cm at a plain 22 m/s** (58 mm in the older sum), and with 1.3 on the wind the next strap gets **14.8 kN**. **Everybody is out before a real gust of 15 m/s instead of 18 or 22, and the alarm sounds at 12** (06:04 UTC). The tables marked "older" stay as a record; where they are kinder they do not count. New limits: [anchors-or-not.md](anchors-or-not.md#shells-reviewed-limits).
- **The straps can warn, but only of an anchor that creeps or has let go in calm weather.** A switch on each strap notices about 5 mm of slack, 10 seconds later. **It does not show a weak anchor:** one that still holds 0.5 kN reads "good" and may let go in the gust that asks for 7 or 8. **So it raises no wind limit.** It only stops people from sleeping on with a strap already lost. Six switches, about $120 (ASSUMED).
- **A lost strap is therefore still to be solved.** Older sums, now too kind: If one strap goes at a real 15 m/s, shell's sums leave 1.5 to 2.2 on paper to get out; unreviewed, one strap only, stiff anchors, no jerk. At 18 on wet ground at 2 degrees nothing is left.
- **A test pull of 9 kN is not enough once a strap is lost; keep 14.** At a real 22 m/s with one strap lost shell's reviewed factor is **0.98 with stiff anchors, 0.75 with anchors that give 75 mm.** So no night may lean on five straps. [Sums](#one-strap-gone-the-next-one-and-the-slide).
- **After a slide:** steps travel with the house, hose and cord have 60 cm of free length, so that a slide of 40 cm in any direction pulls at nothing. People leave **by the rear door.**
- **The worst open point is electric:** somebody who steps off with a hand on metal and a foot on wet grass. Agreed: insulated steps and rail that hang on the house, nobody jumps unless the steps are missing. **Everything is still to be built and measured** ([below](#if-the-frame-may-be-live)).

CALCULATED by `sim/slide-out/slide.py` unless marked.

## The strap switch

| Way | For | Against |
| --- | --- | --- |
| **Switch at the spring loop** that is there already | shows creep and loss; simple; no part in the line of pull | yes or no only |
| Load cell in the chain | shows the pull itself | it becomes part of what holds the house, 21 kN; salt, water, cost |
| Wire from the house to a stake, measures movement | sees every slide | one more thing to trip over; warns only once the house moves |

**Chosen: the switch.** The spring's loop is straight at 1 kN. Below about 0.5 kN, after **4.6 mm** of slack, the switch opens.

- **Open means alarm.** So a cut wire, a pulled plug or a dead switch sounds too.
- **Only when it stays open for 10 seconds** (first guess). In a gust the house leans on its tyres and the straps on the far side go slack by themselves, 14 mm at 15 m/s, for about 3 seconds. In the mean wind of such a night it is 4.0 mm, barely under the switch. **That is still to be proven to be enough:** the rubber axles are left out and lean more, the front legs too and lean less; tyres that cool in the night take some of it. **Measure on the real house first, then choose threshold and time.**
- **Expect false alarms** in the first night, when anchors settle, after rain, and when all six go slack together because the tyres cool. **If that happens often, people will ignore it.** Tighten again by day, power off as always. To be tried.
- On the house's side of the plug, with the hard-wired alarms, not over the home server. The chain can carry the frame's fault voltage, so the switch is insulated from it. Electrical and controls have to draw it.

**What an alarm means.** Nobody goes out at night to look at a strap or to tighten it.

| Strap alarm, and the forecast gust until 9 in the morning is | Then |
| --- | --- |
| **3 m/s or less** | stay; no straps are asked for on such a night. Look at it by day |
| **more** | **everybody leaves now,** while it is calm, to the solid building chosen on arrival |
| **Wind alarm at 12 m/s, any strap** | **everybody leaves now** |

Reserve with one strap lost, by shell's **older** first sums (1.5 is asked):

| Ground | Strap goes at 15 m/s | At 18, a stronger gust while people leave | Nothing left at |
| --- | --- | --- | --- |
| Dry, up to 4 degrees | 2.2 | 1.5 | 22.0 m/s |
| Wet, level | 1.7 | 1.2 | 19.6 |
| Wet, 2 degrees | 1.5 | **1.0** | **18.4** |

That gusts grow by a fifth while people leave is ASSUMED. **A forecast of 15 with an error of 7 is a real 22, over every figure in the last column.** Which strap shell takes away, and a second weak anchor in the same soil, are asked of shell.

## One strap gone: the next one, and the slide

**Older table, replaced by shell's review:** sums of 05:01 UTC, empty house on four legs, wet ground (friction 0.2), real gust of 22 m/s. **The house slides, it does not tip first;** with 1.5 on the wind the legs on the wind's side carry almost nothing, so tipping is close then. Last two columns ours (`sim/strap-lost/lost.py`).

| Strap gone | Next strap gets, plain / with 1.5 | House slides, plain / with 1.5 | Reserve on the wind **force** at 22 m/s if tested to 9 / 14 kN | 1.5 is kept up to a real gust of, 9 / 14 kN |
| --- | --- | --- | --- | --- |
| Front, sun side | 8.4 / 16 kN | 43 / 84 mm | **1.04** / 1.37 | **18.3** / 21.0 m/s |
| Front, door side | 7.2 / 14 | 31 / 59 | 1.13 / 1.50 | 19.1 / 22.0 |
| Middle, either side | 5.8 / 11 | 20 / 38 | 1.31 / 1.50 or more | 20.5 / 22.0 |
| Rear, sun side | 3.9 / 12 | 13 / 121 | 1.31 / 1.50 or more | 20.6 / 22.0 |
| Rear, door side | 4.8 / 18 | 58 / **310** | 1.16 / **1.35** | 19.3 / **20.9** |

| Way | Gains | Costs | Verdict |
| --- | --- | --- | --- |
| **Test to 14 kN, as SAF-17 has it** | 1.35 instead of 1.04 at 22 m/s | nothing new: stand, bracket and anchors are drawn for it | **yes** |
| Test to 18 kN | the full 1.5 at 22 | over the 14 kN that strap and anchor are rated for in use; stand and frame angle would have to be drawn again | no |
| Two more straps at x 4,560, one on each side | nearer to the rear than the middle ones; not summed | two brackets on the frame, two anchors, about 45 minutes | **worth it, see below** |
| **Leave when a strap alarm sounds** | nobody sleeps on with five | above | **yes, with the 14, not instead of it** |

**With one strap gone nobody stays** when more than 3 m/s are forecast. The 14 kN is for the minutes until everybody is out.

**A strap that goes in the gust itself is not covered.** The load jumps to the next one. Counted twice, as for any sudden load, that is up to 12.9 kN in a plain 22 m/s: over 9, just under 14, and nothing of the 1.5 is left.

**Forecast that would keep the full 1.5 with a strap lost, by shell's first table: 11 m/s dry, 9 wet, 8 wet at 2 degrees.** The new sums, all for wet ground, would allow 13. An engineer must choose: these low limits, or accept that 1.5 holds only while all six do. **My proposal: the second, never above 11 on wet and 13 on dry ground (lowered after shell's review), as upper values and not as a promise.**

**The figures between shell's two points are read off a straight line, an ASSUMED shape.** Without it only 18 m/s is sure for 14 kN instead of 20.9.

**What a slide at the rear does.** The house turns about its front straps (ASSUMED).

| | 58 mm | 310 mm; shell's older sum says over 400 |
| --- | --- | --- |
| **Straps on the side it slides to** | 44 mm slack: the strap alarm sounds, but a hook can fall out. **Hooks with a latch** | 210 mm slack, hang loose. The next gust from the other side catches the house with a jerk: not in any sum |
| **Rear wall** | 24 cm short of the anchors | stands over them. A tall anchor head would meet rail or jack |
| **Wheels** | 5 cm sideways | 27 cm, 35 at 400 mm, more than a tyre's width: **a loose chock is left behind and the house can roll.** Chocks clamped between the two tyres travel along |
| **Front legs** | hardly move here; 84 mm if a front strap goes | the same. Pads are locked to the legs, so they go too; ribs tear up the lawn and hold less afterwards |
| **Rear jacks** | feet scrape | feet dig in and can bend the jack. **Rear jacks up, clear of the ground, when people sleep:** they carry nothing then. Trailer to confirm |
| **Steps** | travel along | travel along if nothing stands in their way. Their outer end swings 51 cm at 400 mm: **70 cm clear on both sides** |
| **Hose and cord** | follow | follow: about 32 cm of the 60 cm are used, 42 at 400 mm |

**After any slide that can be seen the house is empty until legs, jacks, chocks, straps and frame angles have been looked at and all anchors pulled again.**

### A fourth pair of straps

**Not at the new cross-member at 4,970:** the front tyre is in the way ([strap-bracket.md](strap-bracket.md)). **It needs a cross-member of its own between 4,500 and 4,700.** A first estimate for 4,560, with 1.5 on the wind at 22 m/s; load shared by distance from the end that still holds, rigid house, equal straps, **still to be reviewed:**

| Strap gone | Next strap today | With the fourth pair | The new strap itself |
| --- | --- | --- | --- |
| Front, sun side | 16 kN | 9.8 | 7.8 |
| Front, door side | 14 | 9.7 | 6.4 |
| Rear, door side | 18 | 3.6 | 7.2 |

**Shell's own model, reviewed: 10.1 kN with the front sun strap gone and 8.4 with the rear door one.** Under 14, so the straps are strong enough. **My 3.6 was the wrong figure to give:** it is the neighbour's share, while the new strap itself takes 7.2 and is the hardest one there. Against that 8.4 is 17% more; my sum has a rigid house that turns about its front strap and leaves the slide out. **Sliding lengthwise is still to be solved by the fourth pair,** the jerk is in neither sum.

**Proposal, once shell's run with turned end straps is in:** ask the trailer study for the cross-member now, because it is hard to add later, and use eight straps first at own places with fixed eyes. On a strange lawn two more anchors cost about 45 minutes. **Against it:** the water tank ahead of the front battery half may want the same space, and there is no weight figure yet. Until shell confirms, no limit changes.

## Hose and cord

**First idea, dropped:** a switch at 15 cm and parting at 30. It works only when the house moves straight away from the post. Sideways a slide of 40 cm draws just 3 cm out of a cord 3 m long, and toward the post nothing at all.

| Part | Now proposed |
| --- | --- |
| **Shore cord, water hose, waste hose** | **60 cm of free length at the house,** laid in a flat loop beside the wall, not under it. That follows 40 cm in any direction |
| **Shore power** | **The strap alarm only sounds, it switches nothing** (electrical, draft). People switch the main switch off on the way out. **Neither that nor the post's breaker cuts the earth wire: only a pulled plug does.** Batteries stay on for lamps and alarms |
| **More than 60 cm** | the cord is held at the house, so that the straight plug at the post comes out and not the inlet. The hose has a [coupling whose socket shuts when the plug leaves](https://www.mcmaster.com/quick-disconnect-garden-hose-fittings), shut half on the tap, sleeve pulled by a cord. On the house's side spring valve and check valve hold the water. None was found that is made to break away by itself. Pull both off by hand once |
| **Waste hose** | both valves shut except while emptying; it may tear |

**A cord on wet ground may be live from the post, or crushed under a wheel.** Nobody goes near it or to the post at night.

## Steps and doors

- **Steps and rail hang on the house at both doors and move with it** (agreed with electrical, reviewed there): glass fibre, hooks that cannot jump out, feet on skids. An insulated step alone does not help a hand on a metal rail. No bare metal within reach. **Glass fibre alone falls short either:** wet with salty dirt, half a metre of it is about 10,000 ohm where 24,000 are asked (ladder sums, `reports/gate-2/escape-ladder-design.md` on branch `gate2/ladders-lower-sills`): rubber skirts under the hooks and a wet test.
- **If the front falls off its legs,** 60 cm ASSUMED, the house tips forward by 10 degrees, and the rear wall rises 29 cm, the outer end of the steps 47. **So the last step down at the rear door gets half a metre deeper,** in the dark. **So the lower part is at least 0.5 m longer than level ground needs.** Doors in a tilted house: still to be shown.
- **The bed windows** open by hand up to a real 18 m/s. Their ladders hang on the house; the foot plate is not pinned. They are the last way in wind, for fire the first.
- **A lamp with its own battery over each step,** on with every alarm.

## In the dark: what people do

Proposal for the guides, not a card yet:

1. **Strap or wind alarm: get up, shoes on, take nothing.** Shoes and torch lie at the bed. **This alarm must sound different from fire and battery, best a voice: "Straps. Rear door."** In the older cards an unknown alarm sends people out of the bed window; in wind that is wrong.
2. **Look at the voltage meter beside the door.** Over 12 V direct or 5 V alternating: or nobody knows: go on as [below](#if-the-frame-may-be-live), **not by point 4.** Main switch off in passing.
3. **Always the rear door.** Nobody can judge wind and sliding side in the dark. The front door only if the rear one is blocked: its steps stand 20 cm from a strap, so turn away from the strap.
4. **Only if the meter shows less and the house has not moved: hold the insulated rail, step off,** both feet, and no hand on the house any more. Nobody sits down to feel for the ground.
5. **Straight on, 10 m behind the house,** then to the solid building. Not across a strap, chain, cord or hose. Count who is there. Nobody goes back before daylight and calm.
6. If the house is already sliding or tipping: **stay on the floor at the wall the wind comes from, away from hob and glass, and leave when it is still.**

### If the frame may be live

**Electrical's answer after its review, passed on by the coordinator on 2026-12-25; the points below came through the guides thread.** Judgment and hand sums, no test; the limits for the body still need a source. Not to be practised with power on.

1. Shoes on, lamp, down the **insulated steps, a hand on the insulated rail.** Standing on the house is not the danger; touching bare metal of the house and the ground at once is. Shine down first, nobody feels for the ground with a foot.
2. **One person at a time, off the lowest step onto the ground, then let go of the rail** and touch nothing of the house again. 10 m away, clear of straps and cord.
3. **Nobody jumps unless the steps are missing.** Only then: let go of everything, feet together, small shuffling steps.
4. **Whoever is slower goes first,** helped from behind while both are still on the house. Never hand each other down from the ground, never reach back. Nobody goes back.
5. **After a slide a low reading on the meter proves nothing:** go as if the frame were live, and do not sit down on the step with a foot on the ground.
6. **Fire or gas: leave at once, whatever the meter says.** In a fire neither meter nor jump counts, only getting out.
7. The first 3 m in short steps; touch no strap, chain or front leg. **Nobody who lives there pulls the plug:** the site's operator or the utility cuts it.

**Order, confirmed by electrical (2026-12-25, passed on by the coordinator):** fire and gas first, out by the nearest way without smoke, whatever the meter says; wind alarm, out by the insulated steps; a live frame without any of these, stay inside and call the site's operator.

**Card line, confirmed the same way:** "Never touch bare metal of the house and the ground at the same time. Down the insulated steps, hand on the insulated rail, onto the ground, then let go and don't reach back. Only if the steps are missing: let go of everything and jump, feet together. Then short steps for the first 3 m, and touch no strap, chain or leg." The soil round a live anchor carries voltage too. **It holds only if steps and rail insulate when wet, which is on paper only.**

**Before a storm:** on soft or wet ground nothing is plugged in when strong wind is forecast; unplug while it is calm, solar off. If the night needs outside power for heat, nobody sleeps there. Until these steps are built and tested, the house is not for anybody who cannot jump, and never for people who cannot climb down such steps.

So children and people who cannot jump have a way, **as long as the steps are there and pass a wet test of 24,000 ohm.** If they are gone, there is still no answer for them.

**A battery or fire alarm goes before all this:** then the fire rules count, the nearest way without smoke, also after a slide. The window ladders may hang crooked then: shine down first. If the ladder is no use, the other window or a door; last of all, out feet first, hang from the sill by the hands and let go. The bed's sills are 2.3 m up, so an adult's feet are then perhaps half a metre above the ground (ASSUMED).

**Point 6 and the hanging are judgement without any source.** An engineer and somebody from rescue should look at it.

## Moves the older pages

On the way, at a stop without anchors, people sleep aboard only within the limits without straps ([anchors-or-not.md](anchors-or-not.md)), otherwise elsewhere. No strap alarm there: the wind alarm at 12 stays.

## For others to answer

- **Shell:** answered on strap and sliding, reviewed. Open: were ribbed pads counted in the 10 and 13 (13.5 before deep cold was counted); is 0.98 a factor on the wind's force; the pull when a slack strap catches the house with a jerk; two more straps at x 4,560.
- **Electrical and controls:** people who cannot jump when the steps are gone; the wind alarm without straps at 8 instead of 12; strap switches; a voice for this alarm.
- **Layout and windows:** steps that hang, how the doors open, latch in wind.
- **Trailer:** what happens to the front legs in a slide of 40 cm.

## Checks

- **A separate reviewer had 7 findings,** worked in. The worst: the switch was sold as closing the gap although a soft anchor reads "good"; hose and cord parted only for a slide straight away from the post; the hand on a metal rail was forgotten; the door by the wind cannot be chosen in the dark. That took the "yes" out of the answer. **The corrections still need a second review.**
- **The part on one lost strap had its own reviewer, 6 findings,** worked in. The worst: the answer used the kinder of two sums that disagree; a strap that goes in the gust was called covered without the jerk; 310 mm is not the most. **Second review still due.**

## Still to be shown

All of it. The first things to try: the switch on one strap for a windy week, and hose and cord pulled off by hand.
