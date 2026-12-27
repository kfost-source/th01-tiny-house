# Meltwater of the outdoor units: through the warm wall into the dirty tank, no hose

> **The trays have a new shape round shell's uprights, 2026-12-27: [tray-fit.md](tray-fit.md) wins** on tray, rim, cable, times and refrigerant pipes. Corrected there: the even rim below spills toward the door at 1° of lean; the wet floor holds to about -8 °C and to -3 in strong wind, where this page says -16 and -8; a dead cable gives 3 to 7 hours; the cut-out stands at 60 °C, where this page says 5 to 21 and 40 °C.
> **Read by a third fresh reader (Claude) before it joined the main design, 2026-12-27: it may join as provisional, and the 3 °C rule has to stay.** Three points were mended in the text below by the person who collected it, and these mends are read by nobody else yet: the cut-out's 40 °C would have tripped in summer; a full tank in warm weather rests the garden unit; an empty house needs a cap on the lower spout. Found right: falls, dry trap, backwater valve, smoke and cold air through the pipe, heights over the road, 1.6 days for the tank. **At -20 °C and below the trays freeze:** 93 W asked a tray, 75 there, 116 at -25. The city weather files were missing for the reader, so the 15 L a day is checked by hand sum only (12 L at 0 °C and 90% humidity).

> **Wiring has drawn it, 2026-12-26: [wiring-warm-trays.md](wiring-warm-trays.md) wins on everything electric here.** What differs from the text below: the lower tray takes the garden unit's line first, then the rooms unit's; both trays are tapped at the rear wall ahead of the units' 5 mA switches, also on the post direct; with half A gone a hand turns the rooms unit over to B, and until then the garden unit keeps the lower tray warm; a resting tray is cold by plan and calls nobody. Both dirty tanks have warmers now. Energy with the thermostat's 3 to 6 °C: 2.3 kWh a day at -5 °C, 3.5 at -10. **For the failure table: a backwater valve that leaks or sticks open.** With the drain blocked, sink water could then reach the notch at 285 and spill 0.8 m from the rear door: one more reason to let no water into the sink while "tray full" stands. A fresh reader found the lower tray's supply sound as drawn, and weight, levels and cold rule in line with each other.

**2026-12-26. Choice, PROVISIONAL, replaces the warmed hose: both outdoor units hang about 35 cm higher on the same rear wall. Then the water runs by itself from two warm trays through the wall into the sink's drain and the rear dirty tank.** Nothing is laid out, nothing hangs under the house, and **by design no meltwater falls outdoors while the trays are warm.** Wind and splashes are still to be tried.

- **How much water: at most about 15 L a day from both units, 0.7 in the worst hour of steady heating, 1.0 with both units flat out** (CALCULATED from hourly weather of five cities). The older page had 24 to 48: far more heat than this house needs.
- **Two warm trays, 186 W in all, on the post and on the battery:** the upper one live whenever the garden unit is, **the lower one whenever either unit is, because both units' water passes through it.** At best they hold to -16 °C in moving air and to -8 in strong wind (CALCULATED, evenly warm floor, no snow). Today's limit for living aboard is a real -5 °C.
- **When a tray's heat dies, water spills 0.8 m from the rear door after 5 to 21 hours: one night at worst.** The alarm comes within the hour. **So the design aims at the 2 m of SAF-22 with every part working, and one dead cable breaks it within a night.** SAF-22 stays unmet, for this and its other reasons.
- **Cold limit that follows: until the trays have passed a cold test, nobody stays aboard when 3 °C or colder is measured or forecast before the next morning.**
- **Weight: +3.5 kg, longer pipes and posts counted; the sum stands in [the weight report](../gate-1/gooseneck-weight.md).**

CALCULATED by hand from ASSUMED inputs (`sim/moisture/meltwater.py`), distances from house draft 11. Design stage, nothing built or measured. **Two separate readers. The second found (a) power, (b) pipe, (c) cupboard and (d) backflow mended on paper, and said no because of one point: the lower tray could be cold while the other unit melted into it. That and the reader's nine smaller points are worked in here; these last mends are read by their author only.** mm; x from the front, y from the sun side, z from the floor; the ground lies at z -845.

## Six ways compared

| | Falls outdoors near the door | Needs from people | Added weight (ASSUMED) | Verdict |
| --- | --- | --- | --- | --- |
| **A. Units higher, warm trays, through the wall into the dirty tank** | **nothing while the trays are warm** | empty the tank, as always | **+3.0 kg** | **chosen** |
| B. Warmed hose, mouth 3 m away | the mouth buries itself in 9 to 18 hours | lay the hose, clear ice daily | +3 or more | sent back twice |
| C. Open tub on the ground under the units, no heat at all | nothing while the tub has room | carry off up to 15 kg of ice a day, 87 in the worst week; frozen tubs are hard to empty | +4 | **out:** the tub stands in the 2.8 m that the rear way out keeps free (y 50 to 2,110), and guard bar and tail lamp catch part of the water |
| D. Units somewhere else | | | | **no place:** the rear wall is 2.42 m wide, so every spot on it is within 2 m of the door. On a side wall the house would be 2,790 wide, 2,591 are allowed on the road. At the front the pipes have to reach the indoor units on the rear wall, 5 m and more |
| E. Units stay, a small pump lifts the water in | nothing while the pump runs | clean the pump | +3 | a pump that freezes, 0.8 m from the door |
| F. Let it fall, and stay away in frost | all of it | leave at 3 °C | -1.2 | gives up most winter days; **counts as the rule until A has passed its cold test** |

**Why A works:** the sink's drain drops into the dirty tank 0.34 m behind the rear wall. The trays only have to hang above the way to it. The one cold piece is 15 cm of wall, with foam round it.

## What CAD draws

| Part | x | y | z |
| --- | --- | --- | --- |
| Lower outdoor unit **= rooms unit**, feet to lid (was 0 to 495) | 4,919 to 5,189 | 1,560 to 2,280 | **340 to 835** |
| Upper outdoor unit **= garden unit** (was 645 to 1,140) | the same | the same | **1,005 to 1,500** |
| **Lower tray,** aluminium 0.6, foam 20 with a skin below and round it | 4,823 to 5,193 | 1,560 to 2,280 | floor 260 at its lowest, rim 295 |
| **Upper tray,** the same | the same | the same | floor 925 at its lowest, rim 960 |
| Fall of each floor, 2%, toward its spout at the wall | upper 4,857, lower 4,823 | lower **1,851**, upper **2,070** | |
| Overflow notch in each rim, at the far end, 60 wide | 4,900 to 4,960 | 2,280 | 285 and 950, 10 under the rim |
| Wall arms, upper face under the foam; 4 metal posts for each unit stand on the arms through sealed collars in the tray, a short rubber on top of each | as in draft 11 | as in draft 11 | 240 and 905 |
| **Upper spout: warm foamed boot** down in the gap between wall and lower unit, open end 25 over the lower tray's floor | 4,830 to 4,885 | 2,043 to 2,098 | 925 down to 290 |
| **Lower spout, one pipe for both, straight through the wall,** 25 inside, foamed sleeve, then a hole of 40 in the cupboard's end board | 4,823 to 4,612 | 1,851 | 250 falling to 242 |
| Along the end board, with a **lying dry trap** (y 1,828 to 1,704) | 4,612 | 1,851 to 1,672 | 242 to 236 |
| Along behind the doors, with a **backwater valve** (x 4,590 to 4,520) | 4,612 to 4,425 | 1,672 | 236 to 229 |
| Down and into the sink's drain by a tee, **below the sink's trap and the funnel's branch** | 4,425 to 4,340 | 1,672 to 1,635 | 229 to about 105 |

- **One closed pipe, no funnel indoors, and one highest level:** whatever is full or blocked, meltwater backs up to the lower tray's notch at 285 and spills outdoors. The boot ends in open air over that tray, so the upper tray is out of it. The kitchen funnel's rim is at 310, the sink's waste at 717: the cupboard stays dry, **as long as the capped floor funnel D9 holds the water of a full tank, up to 285 mm. That is still to be shown:** plumbing turned down a like state because "it floods" ([plumbing-three-points.md](plumbing-three-points.md)). Open point 6.
- **The backwater valve keeps sink water in:** with the drain blocked it rises in the sink, as in every kitchen, and stays away from the trays. The dry trap keeps the tank's air out.
- **Tried against the solids of draft 11** (`sim/moisture/meltwater_fit.py`, 927 pieces): two contacts, both wanted: the hole in the end board and the tee. Nearest neighbours: cupboard floor 5 below the tee, door 9 beside it. Sizes of trap, valve and tee ASSUMED. **Outdoors the refrigerant pipes, their loop and valves are still to be drawn** and need the same gap of 96 beside the boot.
- **Steps:** the handrail keeps its 51 to the units. The highest point is 2,345 over the road, 360 more than before, far under the roof. The house's middle of weight rises 3 mm.
- **For shell:** arms' upper faces at z 240 and 905 instead of -30 and 600; 1.1 kN of pull at each arm as before, **but the units now stand 100 over the arms, 43 before: posts and arms to be summed again for 3 g.** One hole of 75 for the foamed sleeve in the rear wall, y 1,851, z 247.

## The heat

- **The whole floor of each tray is meant to stay above 0 °C,** with foam below, so that no ice builds up beside a channel. One tray loses 32 W at -5 °C, 56 at -10, 79 at -15 with its floor at +2 all over. Between the cable's runs the thin sheet is colder by 14% of its distance to the air in calm, 25% in wind (reader's sum): 1.6 K at -10 °C, more in wind, and air leaving the unit is colder than the outdoor air: both eat into the limit, the cold test decides.
- **Cable:** self-regulating, 30 W/m at 0 °C, glued flat under the sheet: 2.5 m in each tray, and on through the lower spout (2.8 m, 84 W) and the boot (3.4 m, 102 W).
- **Each tray has what SAF-02 asks of a pipe warmer:** a thermostat on its sheet (on under +3 °C, off over +6), a second switch that cuts at **60 °C** and is reset by hand, and a heat fuse of about **80 °C** (both ASSUMED, the makers' sheets of cable, foam and glue decide). At first it stood at 40 °C: the tray lies beside a hot outdoor unit, 50 °C is this design's summer, so it would have tripped unseen, and the first frost would have met cold trays. **Before frost: press both resets and see both trays get warm.** Nobody has to tell it that a unit melts its frost.
- **Each tray has three eyes of its own:** a thermometer at the spout, a second at the far notch where wind freezes it first ("under 0 °C for 30 minutes") and a water contact 5 under the notch ("spout blocked"). So a blocked upper spout shows as well.
- **Energy:** about 1.7 kWh a day at -5 °C, 2.9 at -10 for both, **also from the battery when the post is gone.** That shortens a cold wait on battery and has to be counted there (SAF-22, SYS-006).

## When something fails

| Fault | What happens | Who notices | What people do |
| --- | --- | --- | --- |
| One cable dead, its cut-out or its breaker out | that tray ices up and spills at its far end, 0.8 m from the door: the upper after about 21 h, 11 if its unit does all the work; **the lower, which gets both units' water, after about 11, 5 with both flat out** | its thermometer, within the hour; a lost signal counts as a fault | grit the rear steps now; mend it, or **leave the same day while the way is dry** |
| Post gone, house on battery | trays and units go on | the power alarm | count the trays in the battery's hours |
| Garden unit without power | the upper tray cools too; no new meltwater there; the lower tray stays warm | the unit's own alarm | nothing more |
| Rooms unit without power | **the lower tray stays warm as long as the garden unit runs** | the unit's own alarm | nothing more |
| Battery half A gone | rooms unit and lower tray go over to B together, the garden unit rests | the power alarm | nothing more for the trays |
| Boot blocked | upper tray fills, spills at 950 | upper water contact | the same as a dead cable |
| Wall pipe, trap or valve blocked | lower tray fills, spills at 285 | lower water contact | the same |
| **Sink's drain blocked, or inlet of the dirty tank frozen** | sink water stays in the sink, meltwater spills at 285 | lower water contact | the same; no water into the sink |
| **Rear dirty tank full** | the same | 90% mark: 7 L left, about 10 hours if nobody uses the sink | empty the tank. **In frost already at 75%, and always before the night.** Over 10 °C a full tank also rests the garden unit (DEC-067, line 525), and rain through the trays fills the tank all year: so **rain can take half the cooling** until somebody empties it |
| Strong wind under -8 °C | ice at the tray's edges | the thermometer at the notch, to be shown | look at the steps every morning, grit; under -8 °C with strong wind forecast: leave before |
| House empty | an empty house is drained before frost and its units are off | | with units left on, the tank is full after about 4 days: **leaving them on without people is forbidden in frost.** The pipe stays open to rain and thaw water, which could freeze in trap, valve and drained tank: **a cap on the lower spout for storage and for the road,** on the checklist, off again before a unit starts |

**The tank:** 63 L to its stop. With 21 L of other water a day and 3 of drying (ASSUMED): 1.6 days on the wettest day. Meltwater is clean, the tank gets fuller and colder. **The rear dirty tank hangs outdoors and needs its own warmer;** the frost sums take one for granted, and the wiring sheets have none yet. Without it sink and trays freeze together.

## Rule for use until a cold test has passed

**Nobody stays aboard when 3 °C or colder is measured or forecast before the next morning.** Wet steps freeze on clear nights in air a little above zero, and the trays' thermostats start at 3 °C as well. That fits the state of things: no unit's valve is opened before the gas tests anyway.

**The test:** cold room or winter, -10 °C and wind on the trays. 1 L of water an hour into each tray for 24 hours, then both at once into the lower one. Then once with each cable dead, timed until the first drop outside. Then with the drain blocked and a full sink. Pass: no drop outdoors in the first part, every alarm within the hour, no water in the cupboard. **After a pass the limit goes back to the units' own: a real -5 °C, or what the test of their air allows.** It is lifted only as far down as the trays were tried.

## Weight

| | kg |
| --- | --- |
| Two trays of 0.6 sheet 1.1, foam and skin 0.6 (CALCULATED) | 1.7 |
| Cables 0.6, wall sleeve 0.1, boot and pipe 0.4, dry trap, backwater valve and tee 0.35, posts 0.2, drip cap 0.1 (ASSUMED) | 1.75 |
| Thermostats, cut-outs, fuses, thermometers, contacts 0.4; two breakers, change-over relay and wire 0.35 (ASSUMED) | 0.75 |
| Out: the tray, lip and cable already booked | -1.2 |
| **Together** | **+3.0** |

**In the shared numbers (revision 27) it stands with 3.5 kg:** longer refrigerant pipes 0.25 and stronger posts 0.25 are in (ASSUMED). Shell is still checking the arms, which may add more. The hitch changes by about 1 kg.

## Lists

**Wiring:** **two new lines at 115 V, 186 W in all.**
- **Upper tray with boot: 102 W, 0.9 A, from `INVB`, live whenever the garden unit is** (beside line 517).
- **Lower tray with wall spout: 84 W, 0.7 A, live whenever EITHER unit is,** from whichever source is alive: `INVA`, else `INVB`, else `DIR` (beside lines 514 to 516). It has its own change-over, because the rooms unit can be off while the garden unit melts into this tray.
- Up to three times these currents in the first minutes of a cold start (ASSUMED).
- **Both are taken ahead of the units' own 5 mA switches and get a small breaker with a 5 mA switch each.** Behind them a wet cable would switch off the heating as well. On `DIR` the one 5 mA switch of line 211 holds both: there a wet cable takes the rooms unit too, unless wiring finds a second one.
- Gas, smoke and hob stops that open both units open both trays.
- All metal earthed, no plug outdoors.
- Out: line 458 with `=THAWCABLE` (25 W off the 24 V bar) and ASK.THAW.
- In: four thermometers, two water contacts that are closed while all is well, to alarm board and program; the units go on heating.
- **Battery sums: 186 W more in frost, none over +6 °C.** Missing: a warmer for the rear dirty tank.

**CAD:** the table above, **a small warm sump at the lower spout's start** (the pipe's bore reaches z 237, under the tray's floor and foam), the wall arms (left out of the fit; clear of pipe and boot by their boxes), a drip cap on the wall over the gap of 96; tests: every pipe falls, notch 285 under the funnel's rim, tray clear of feet and arms, `meltwater_fit.py`'s places.

**Plumbing:** tee into D3 at z about 105, one more dry trap and backwater valve (their least fall by the maker's sheet); up to 15 L a day into the rear dirty tank in frost; message at 75% under 3 °C. No third hose. **Shell:** arms, posts and one hole. **Layout:** cupboard floor and end board, the units' new height beside the steps.

**Control program:** under 3 °C: "tray cold", "tray full", "empty the tank before the night".

**Shared numbers:** climate +2.65, wiring +0.35; FM-C36 as in the table above; new rows: spout blocked, tank full in frost. **Guides:** the rule for use; weekly look into both trays.

## Still open

1. The cold test. Wind at the trays is the largest unknown.
2. **Buying rule: the rooms unit stands 495 high at most.** The example in `cad/route/equipment.yaml` is 556: from 340 it would reach 896, and the upper arms begin at 865. The upper arms hang about 1.71 m over the ground, head height, so their ends need a soft cover. The maker's yes to a tray under the feet and to 170 between the units; where the unit's floor lets its water out. **Buying rule: a unit whose own floor is heated.** Else ice grows inside the unit, above any tray.
3. Refrigerant that leaks outdoors now starts 34 cm above the door's sill instead of level with it. In both places it can reach an open door; climate's older note on that stays.
4. **A leak at an outdoor unit is caught by the trays, too.** Heavy gas could run with the water to the dirty tank and out by its vent; the pipe is closed on its way through the kitchen. For the technician, with SAF-25.
5. **Rain and snow fall into the trays all year.** About 0.07 m² of the upper tray lies open beside its unit: 50 mm of rain gives about 3.5 L, wind-driven rain and water running down the wall come on top, and all of it goes into the 63 L tank. The drip cap keeps the wall's share out; snow has to be tried.
6. **A full rear tank stands up to 285 in its pipes:** meltwater then presses on the capped floor funnel D9 (level with the floor) and on D5's valve from the garden. Test: tank full to 285, D9 and D5 dry for a day.
7. **Lean:** falls are 2%, 1° of lean is 1.7%. The house has to stand within 1°, and the cold test is run at 1° the wrong way.
8. Drops that wind blows off the grille past the tray.
