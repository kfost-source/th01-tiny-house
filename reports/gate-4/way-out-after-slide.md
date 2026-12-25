# When a strap lets go or the house slides: warning, and the way out

> **On paper only. NOBODY SLEEPS BY THIS PAGE. DO NOT BUILD FROM IT.** Nothing was built or tried. SAF-17 is unchanged, and shell's sums used here wait for their review.

**Asked:** with one of six straps lost the house is good for a forecast of only 7 to 11 m/s, and the wind alarm at 15 may come too late. Can the straps themselves warn? And how do people get out after a big slide?

**Answer:**

- **The straps can warn, but only of an anchor that creeps or has let go in calm weather.** A switch on each strap notices about 5 mm of slack, 10 seconds later. **It does not show a weak anchor:** one that still holds 0.5 kN reads "good" and may let go in the gust that asks for 7 or 8. **So it raises no wind limit.** It only stops people from sleeping on with a strap already lost. Six switches, about $120 (ASSUMED).
- **The case of 7 to 11 m/s is therefore not solved.** If one strap goes at a real 15 m/s, shell's sums leave 1.5 to 2.2 on paper to get out; unreviewed, one strap only, stiff anchors, no jerk. At 18 on wet ground at 2 degrees nothing is left.
- **After a slide:** steps travel with the house, hose and cord have 60 cm of free length, so that a slide of 40 cm in any direction pulls at nothing. People leave **by the rear door.**
- **The worst open point is electric:** somebody who steps off with a hand on metal and a foot on wet grass. Electrical has to answer it before any of this is used.

CALCULATED by `sim/slide-out/slide.py` unless marked.

## The strap switch

| Way | For | Against |
| --- | --- | --- |
| **Switch at the spring loop** that is there already | shows creep and loss; simple; no part in the line of pull | yes or no only |
| Load cell in the chain | shows the pull itself | it becomes part of what holds the house, 21 kN; salt, water, cost |
| Wire from the house to a stake, measures movement | sees every slide | one more thing to trip over; warns only once the house moves |

**Chosen: the switch.** The spring's loop is straight at 1 kN. Below about 0.5 kN, after **4.6 mm** of slack, the switch opens.

- **Open means alarm.** So a cut wire, a pulled plug or a dead switch sounds too.
- **Only when it stays open for 10 seconds** (first guess). In a gust the house leans on its tyres and the straps on the far side go slack by themselves, 14 mm at 15 m/s, for about 3 seconds. In the mean wind of such a night it is 4.0 mm, barely under the switch. **That is not proven to be enough:** the rubber axles are left out and lean more, the front legs too and lean less; tyres that cool in the night take some of it. **Measure on the real house first, then choose threshold and time.**
- **Expect false alarms** in the first night, when anchors settle, after rain, and when all six go slack together because the tyres cool. **If that happens often, people will ignore it.** Tighten again by day, power off as always. To be tried.
- On the house's side of the plug, with the hard-wired alarms, not over the home server. The chain can carry the frame's fault voltage, so the switch is insulated from it. Electrical and controls have to draw it.

**What an alarm means.** Nobody goes out at night to look at a strap or to tighten it.

| Strap alarm, and the forecast gust until 9 in the morning is | Then |
| --- | --- |
| **5 m/s or less** | stay; no straps are asked for on such a night. Look at it by day |
| **more** | **everybody leaves now,** while it is calm, to the solid building chosen on arrival |
| **Wind alarm at 15 m/s, any strap** | **everybody leaves now** |

Reserve with one strap lost, by shell's first sums (1.5 is asked):

| Ground | Strap goes at 15 m/s | At 18, a stronger gust while people leave | Nothing left at |
| --- | --- | --- | --- |
| Dry, up to 4 degrees | 2.2 | 1.5 | 22.0 m/s |
| Wet, level | 1.7 | 1.2 | 19.6 |
| Wet, 2 degrees | 1.5 | **1.0** | **18.4** |

That gusts grow by a fifth while people leave is ASSUMED. **A forecast of 15 with an error of 7 is a real 22, over every figure in the last column.** Which strap shell takes away, and a second weak anchor in the same soil, are asked of shell.

## Hose and cord

**First idea, dropped:** a switch at 15 cm and parting at 30. It works only when the house moves straight away from the post. Sideways a slide of 40 cm draws just 3 cm out of a cord 3 m long, and toward the post nothing at all.

| Part | Now proposed |
| --- | --- |
| **Shore cord, water hose, waste hose** | **60 cm of free length at the house,** laid in a flat loop beside the wall, not under it. That follows 40 cm in any direction |
| **Shore power** | goes off at the house by the strap alarm or the tilt alarm, through the shore contactor that exists for the red switch, if electrical agrees. **That does not cut the earth wire of the plug.** Batteries stay on for lamps and alarms |
| **More than 60 cm** | the cord is held at the house, so that the straight plug at the post comes out and not the inlet. The hose has a [coupling whose socket shuts when the plug leaves](https://www.mcmaster.com/quick-disconnect-garden-hose-fittings), shut half on the tap, sleeve pulled by a cord. On the house's side spring valve and check valve hold the water. None was found that is made to break away by itself. Pull both off by hand once |
| **Waste hose** | both valves shut except while emptying; it may tear |

**A cord on wet ground may be live from the post, or crushed under a wheel.** Nobody goes near it or to the post at night.

## Steps and doors

- **Steps hang on the house at both doors,** on hooks that cannot jump out, feet on skids, and move with it. **Steps and handrail insulated from the frame, both:** an insulated step alone does not help a hand on a metal rail. No handle, hook or edge of bare metal within reach. Electrical has to confirm.
- **If the front falls off its legs,** 60 cm ASSUMED, the house tips forward by 10 degrees, and the rear wall rises 29 cm, the outer end of the steps 47. **So the last step down at the rear door gets half a metre deeper,** in the dark. The steps need feet that reach down another 50 cm, or people sit down and feel for the ground. Doors in a tilted house: not shown.
- **The bed windows** open by hand up to a real 18 m/s. Their ladders hang on the house; the foot plate is not pinned. They are the last way in wind, for fire the first.
- **A lamp with its own battery over each step,** on with every alarm.

## In the dark: what people do

Proposal for the guides, not a card yet:

1. **Strap or wind alarm: get up, shoes on, take nothing.** Shoes and torch lie at the bed. **This alarm must sound different from fire and battery, best a voice: "Straps. Rear door."** In the older cards an unknown alarm sends people out of the bed window; in wind that is wrong.
2. **Look at the voltage meter beside the door.** Over 12 V direct or 5 V alternating: today's rule says stay inside and call the electrician. **In a house that may slide that is no answer. Open: electrical.**
3. **Always the rear door.** Nobody can judge wind and sliding side in the dark. The front door only if the rear one is blocked: its steps stand 20 cm from a strap, so turn away from the strap.
4. **Hold only the insulated rail. Sit down at the last step and feel for the ground.** Then off, both feet, and no hand on the house any more.
5. **Straight on, 10 m behind the house,** then to the solid building. Not across a strap, chain, cord or hose. Count who is there. Nobody goes back before daylight and calm.
6. If the house is already sliding or tipping: **stay on the floor at the wall the wind comes from, away from hob and glass, and leave when it is still.**

**A battery or fire alarm goes before all this:** then the fire rules count, the nearest way without smoke, also after a slide. The window ladders may hang crooked then: shine down first. If the ladder is no use, the other window or a door; last of all, out feet first, hang from the sill by the hands and let go. The bed's sills are 2.3 m up, so an adult's feet are then perhaps half a metre above the ground (ASSUMED).

**Point 6 and the hanging are judgement without any source.** An engineer and somebody from rescue should look at it.

## Moves the older pages

On the way, at a stop without anchors, people sleep aboard only within the limits without straps ([anchors-or-not.md](anchors-or-not.md)), otherwise elsewhere. No strap alarm there: the wind alarm at 12 stays.

## For others to answer

- **Shell:** which strap is lost in its sums; does the house slide or tip first then?
- **Electrical and controls:** what counts when the voltage is high **and** the house must be left; insulated rail and steps; strap switches; power off by the strap alarm; a voice for this alarm.
- **Layout and windows:** steps that hang, how the doors open, latch in wind.
- **Trailer:** what happens to the front legs in a slide of 40 cm.

## Checks

- **A separate reviewer had 7 findings,** worked in. The worst: the switch was sold as closing the gap although a soft anchor reads "good"; hose and cord parted only for a slide straight away from the post; the hand on a metal rail was forgotten; the door by the wind cannot be chosen in the dark. That took the "yes" out of the answer. **The corrections were not reviewed again.**

## Not shown

All of it. The first things to try: the switch on one strap for a windy week, and hose and cord pulled off by hand.
