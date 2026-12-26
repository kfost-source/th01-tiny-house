# Where the disagreements between designs stand

2026-12-25, checked against the newest commit of every branch at 03:05 UTC, and again after the first batch of branches was merged (main 58d275c); N-27, M-61 and the smoke section at 03:41 UTC. N-43 and the new N-47 to N-49 at 03:48 UTC. **Read again at 04:55 UTC** against main 9f2e7c3 (PR 42, 83 and 85 merged), and the newest branches for air (ad74573), electrics (a943976), batteries (df263a9, 304446c) and drivers' cards (985e7b3). It covers the 54 points N-01 to N-54 of [disagreements-2.md](disagreements-2.md) and the older M-points of [status.md](status.md).

**Sorted for closing, with one ready sentence for each owner:** [disagreements-to-close.md](disagreements-to-close.md).

**Result: 2 of the 54 are closed on paper, 30 are decided but at least one design still says the old thing, 22 are open.** Who owes what to whom: [owed.md](owed.md). **The connection sheets and the climate sequences now carry the decided points as far as they are text;** what is left lies in other threads' files. **First to fix:** on battery gas the program keeps a fan on and lets the diesel heater burn (N-42). Nothing here is built, programmed or tested. "Closed" means only that the texts now agree; several of those texts are still to be merged.

| No. | Point | What settles it, or what is missing | Next step by |
| --- | --- | --- | --- |
| | **Closed on paper (2)** | | |
| N-03 | Mushroom box without its fan | Closed by the project lead, 04:49 UTC: the mushroom box is out of the first build. Read again if it comes back: SAF-20 has no rule for an open hatch | |
| N-35 | Garden vent shuts at 3 or 2 °C | No conflict: 3 °C comes before 2. That it shuts without power is still to be drawn, and stays open under SAF-22 | |
| | **Decided, not carried through (30)** | | |
| N-52 | One half switches itself off | Decided by the project lead, 04:49 UTC. **Everybody out first;** changing over to the other half only keeps the house from freezing. No alarm for it is drawn, no voltage clamp chosen | Electrical, controls |
| N-19 | Fans in smoke | Decided by the project lead, 04:49 UTC. **The hood stops on smoke,** provisional until a fire engineer has answered. SAF-14: every fan that moves room air stops. Garden unit, dehumidifier, shower and doorway fans still have no smoke stop **Controls: done in f1f3ec2 (gate3/controls-2), in review.** | Controls |
| N-54 | Energy and weight of the battery | **Decided, DEC-055 (gate2/floor-pack), frozen for drawing:** two MG RS230 in one place between the axles, 23.6 kWh, 502 kg at least. The shared file and the weight list still have 30.7 kWh and 412 kg | Weight, requirements |
| N-51 | Heat of the pack in Phoenix | Decided by the project lead, 04:49 UTC. The 45 °C of SAF-02 hold under the floor too. No sum for this pack yet; the old box reached 41 to 42.5 with a loop to the rooms (its other figures are withdrawn) | Pack, battery cooling |
| N-02 | Air at the pillow | Decided by the project lead, 04:49 UTC. The air page counts (ad74573, waiting): all fresh air into the rooms, bed fan 20 L/s, exchanger runs on when power is short, preheater never on battery. The sequences here follow it; climate's own report still blows 10 of 15 L/s at the bed. Two sums for a stopped bed fan differ (1,000 or 1,380 ppm behind the curtain). What plants breathe out at night is in no sum **Climate, 05:04 UTC: the air page counts, use 1,380.** The intake lies 3.0 m from the outlet by the way over the roof: a trial must confirm it. | Climate |
| N-37 | Cool sleeping place | Decided by the project lead, 04:49 UTC. SAF-21 stays and is "not met" (20 of 24 hours on paper); people leave at the alarm **Climate, 05:04 UTC: nobody shelters at the bed in heat, the wet-pad fan is out.** | Climate, controls |
| N-33 | Screens at the ways out | Decided by the project lead, 04:49 UTC. In wind over 10 m/s the garden's screen stays up also on a hot day, and the house counts as without shade. Not programmed | Controls |
| N-40 | Fire on the road, second fan | Decided by the project lead, 04:49 UTC. One radio alarm in the cab with a lamp for the link; until it exists a look at every stop. The road contact stops fan 2 as well: not drawn **Controls: road contact done in f1f3ec2, in review; alarm in the cab open.** | Controls, network |
| N-48 | How full the battery must be, and when it wakes people | In main since PR 85, SYS-006: 90% in both halves at bedtime on shore power, on battery 95% since DEC-068, with water valves and water lamp off; alarm at 80% on shore power, 40% on battery. ICD-13 agrees. Still to be drawn, not programmed | Electrical, controls |
| N-01 | Bed door or curtain | In main, SAF-14: the tight door stands open, shuts on smoke, 10 cm² of cracks at most, then a no-air sound within 60 s. Cracks still to be measured, sounder and flap still to be drawn | Interior, layout |
| N-10 | Rating of the front legs | In main: 52 kN each in the build plan, until the newer sum (44) is reviewed | Trailer |
| N-22 | Mushroom fan and heater | **Falls away: no diesel and no spare heater, and no mushroom box in the first build;** struck when the design has both out | Controls, electrical |
| N-43 | Shore power lost at night | Electrical has drawn two sirens with their own batteries. **Taken back from "closed": they arm only with a shore heater on (N-47).** The whole alarm is in [ICD-13](ICD-13-cold-night-alarm.md) | Electrical |
| N-42 | Battery gas and refrigerant | Two separate signals, drawn by electrical. **Today the program keeps fan 1 running on battery gas and does not stop the diesel heater;** the controls' plan has no rule for it either **Controls f1f3ec2, in review: fans, room unit and hob get a stop.** The garden unit has nothing behind its output. **It still switches room lamps on at every alarm, which can spark in gas.** Heaters, garden lamps, chargers and inverters do not yet, and it still starts a fan at the battery. | Controls |
| N-17 | Fan on a refrigerant leak | Doorway fan stays off. **The controls' README and signal list still start a garden fan on a leak.** The controls' plan and electrical keep the bed fan on, the newer table in ICD-07 stops it; climate has to confirm the table **Controls: done in f1f3ec2 (gate3/controls-2), in review.** | Controls, electrical, climate |
| N-18 | "Open the garden doors, start the fan" | Only when no gas alarm sounds. The controls' text and screen still say it without that **Controls: done in f1f3ec2 (gate3/controls-2), in review.** | Controls |
| N-25 | Bed alarm for stale air | 2,000 ppm. Setting is still 2,500 **Controls: done in f1f3ec2 (gate3/controls-2), in review.** | Controls |
| N-26 | Slow carbon monoxide | 10 ppm for an hour, or 30 at once. Planned, not programmed **Controls: done in f1f3ec2 (gate3/controls-2), in review.** | Controls |
| N-27 | How long without heat | 2 hours. **New, stricter, from climate's repeat review (provisional): on battery nobody sleeps there with a forecast low under 10 °C until lamps, dehumidifier and water heater are locked off by wire; on shore power -15 or -5 °C only with 90% in both halves.** Card 4 and SYS-006 are older; not programmed **Decided 05:02 UTC:** 90% at a post, no heater position any more; on battery climate's table of kWh for each half, in the climate sequences; under 10 °C not in force until the night lock is accepted. | Controls, climate, electrical |
| N-31 | Heater does not light | One new try after 10 minutes, then locked. Program still tries again after 6 hours **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** | Controls |
| N-41 | Waste tank stop | 90%. Setting is still 95% **Controls: done in f1f3ec2 (gate3/controls-2), in review.** | Controls |
| N-46 | Pets on hot days | Nobody who cannot leave alone stays above a 30 °C forecast. The Away mode still says "for pets" **Controls: message done in f1f3ec2, in review.** | Controls |
| N-29 | Leaving point on battery | New SAF-22: first half at 20%, or the other half under 50%. Controls' plan and card 4 say 50% for the whole battery | Controls, handbook |
| N-44 | Bed window for stale air | Open until under 1,500 ppm. Climate's report still says 5 minutes **Climate, 05:04 UTC: yes;** also open as long as one fan is dead. **Not with the whole power gone and the cause unknown: then everybody out, no airing (N-52);** adopted by the project lead at 05:09 UTC, bed fire and climate agree, provisional; **a dead bed fan means nobody sleeps there** (project lead, 05:15 UTC): the open window is for people awake, nothing stops a fall of 2.2 m; too cold for that: leave. | Climate |
| N-45 | Who leaves first in heat | Children, older, ill and pregnant people and pets, before the screens. Climate's list still has screens first **Climate, 05:04 UTC: yes,** pets too. | Climate |
| N-12 | Roof panels in the wind | Strips and a wire net (DEC-044). **Still to be shown to hold** until pull tests | Roof mounts |
| N-13 | Roof anchor | New SAF-26: platform with a rail; the anchor is only a leash, tested to 22 kN. The build plan tests it to a load nobody has named yet, and no platform is in the plan | Requirements, shell |
| N-11 | Number of roof panels | Six (DEC-040). Shared file still five | Requirements |
| N-14 | Water on the road | No drinking water, 25 L in the garden. Shared file still 55 L; the READY lamp accepts 70 | Requirements, controls |
| N-16 | Load on the hitch | At least 18.8%, at most 1,225 kg on the scale (project lead). Shared file, SAF-05 and program have older figures | Requirements, controls |
| | **Open (22)** | | |
| N-20 | Heater after smoke | Program lets it start by itself after 30 minutes. SAF-22 wants two clear sensors out of three, or a person **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** **Not gone with the heater:** the climate units heat now. Decided 05:02 UTC: only a person at the house starts heating after smoke, in an empty house too. The program f1f3ec2 still lets them return after 30 quiet minutes. | Controls |
| N-23 | Heat in Emergency | Text says 12 °C, table and setting 17; heater "off" in the table, allowed in the setting | Controls |
| N-24 | Strict saver cools above | Screen says 28 °C, setting is 27 **Controls: done in f1f3ec2 (gate3/controls-2), in review.** | Controls |
| N-30 | Heater starts at | 12 °C in the program, SAF-22 wants 18 °C held **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** | Controls |
| N-36 | Smoke outdoors | No button, no list of what to shut **Controls: done in f1f3ec2 (gate3/controls-2), in review.** | Controls |
| N-38 | Damp and charging heat | Lamps run on when the dryer stops. Charging: electrical stops it by wire at 40 to 42 °C, switches still to be chosen; the program still says 50 **Controls: done in f1f3ec2 (gate3/controls-2), in review.** | Controls |
| N-39 | Garden unit helps the rooms | No output to that unit **Controls: output there in f1f3ec2, in review; the unit has nothing behind it yet.** | Controls |
| N-21 | Which machines exist | Climate's list of machines for the controls is missing **Announced:** `reports/gate-2/machines.md` on gate2/cold-nights. | Climate |
| N-28 | Diesel left when leaving | 8 L in all, or one unopened 10 L can. **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** | Climate |
| N-47 | The cold night alarm does not arm with the climate units | Electrical's second night switch arms it in both sleeping positions (a943976, waiting, review still due) | Electrical |
| N-49 | 16 or 15 °C at the bed | Climate: 15 °C for 20 minutes or 13 °C at once; taken over by the project lead, provisional. Card 4 still says 16 | Guides, electrical |
| N-32 | When the 30 minutes count | SAF-21: from the alarm. Climate and controls: only above 26 °C or when warmer outside **Controls f1f3ec2, in review: 30 minutes from the first alarm. One thermometer alone does not send people out while cooling works.** | Requirements |
| N-34 | Windows near the exhaust | The heater's place moved again, so the list of windows is out of date **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** | Layout |
| N-09 | Heater, battery, tank in one bay | **Decided by the owner: about 27 kWh of lithium, on board, flat under the floor like in an electric car** (passed on 04:39 UTC). The heater is out. Places settled by DEC-055: both batteries between the axles, the rear dirty tank behind x 3,775. **Open:** the drinking tank stands above them, the gas pipes pass the dirty tank, and no outlet for its gas is shown to leave a clear way out | Pack, gas, plumbing, layout |
| N-04 | Light at the pillow | Blind chosen (DEC-043). A stuck lamp clock and a hand switch are open | Garden, electrical |
| N-05 | Noise at the pillow | Exchanger with two soft silencers: 23 to 28 dBA (ad74573, CALCULATED). **28.3 are allowed for everything but the garden, so in the careful case nothing is left** for climate units, refrigerator, pump and bed fan. No figure for those | Garden, climate |
| N-06 | Bolts without glue | Waits for the new neck joint. Life, 3 g and the mark are still to be worked out | Shell |
| N-08 | House on its frame in a storm | Rear bolts and glue ends too weak in the last sum | Shell |
| N-07 | Frame and shell lean on each other | Waits for the new neck joint | Trailer |
| N-50 | Frost lock against the pack's own heater | Lock frees charging at 6 °C, the heaters looked at stop at 5. Holds for the floor pack too: hold about 8 °C ([ICD-14](ICD-14-floor-battery.md), section 3) | Pack, electrical |
| N-53 | The battery tells no fault by wire | Wall units: only by data. **The working module: by data only,** as far as its papers were read. Own sensors in the tray and on the case are asked for in ICD-14, section 4 | Pack, electrical |
| N-15 | Moving water in the tanks | Both dirty tanks now have two lengthwise walls, cells under 0.5 m. The drinking tank is still about 0.7 m wide. Sway runs with the walls still need a review; drivers have no instruction for a swaying house | Sway, plumbing |

## New from the project lead, 05:02 UTC

Written into the sheets named. Provisional.

- **No product for the floor battery yet:** the RoyPow is still to be shown to run alone at 48 V. The pack thread now draws with an EPT 48 V, not chosen either (80ea6b9, [ICD-14](ICD-14-floor-battery.md)).
- **Frost and charging-heat switches stop the chargers only,** never the battery contactors (ICD-05, ICD-14).
- **Strap alarm: siren only.** Voltage on the frame may open the shore contactor (ICD-07).
- **One start button, inside** (ICD-05, ICD-14). **Top garden shelf out,** 2.28 m² (ICD-08). **House floor: no fire barrier, no gas seal in a fire** (ICD-09, ICD-14).
- **From climate, 05:04 UTC:** carbon monoxide stops all fans (M-28); no hand vent in the front door; bare climate units as the maker builds them, no troughs and no boxes (05:28 UTC, replaces both); no wet-pad fan and no electric heaters; on carbon monoxide the climate units stop too; hood by its own flap; no detachable refrigerant joint indoors (climate-sequences; flap also ICD-07).
- **HZ-72, open danger:** the battery duct blocks at night after the test (ICD-14, section 1, point 3). Pack and fire have answered in part.

**"Done by controls" above means programmed on a branch in review,** still to be merged and still to be tried on hardware; I read its settings, README and logic by search, not all of it. No point changes its group for that.

## Decided by the project lead, 04:49 UTC

Provisional wherever a review is missing. They stand in the rows above and in the older list.

- **SAF-22 stays word for word and is "not met".** It asks a heater that holds 18 °C for 24 and 72 hours without people; none is left. A weaker promise (leave within 2 hours, drain) goes to the owner together with climate's and plumbing's wording.
- **Red switch, words on the label:** "Only for smoke or fire you see, or when somebody can't let go of a live part. Never for a smell, hissing or a gas alarm." A new inside switch handles anchoring.
- **Battery:** the owner wants a finished product with the maker's dimensions, no pack of our own.
- **Loose panels in a storm:** layout draws one place indoors and one outdoors. **Garden on the road:** goal 25 °C, 30 for a driving day, 35 for 3 hours at most; climate sums what holds it. **Night noise:** climate makes one sum of all machines.

**Announced by the project lead at 03:13 UTC, no commit seen yet, so no row changed:** from controls a quiet button, a relay for the hob and three smoke sensors in the rooms (N-19, N-20). A row changes only when its commit is there.

## Smoke, hood and hob: the newest proposal

The kitchen fire page (`gate3/false-alarms`, 822efbc, still to be merged) answers controls: any one sensor rings everywhere, cuts the hob and shuts the bed door; the hob has power only while the hood moves air. **No clash with the sheets on that.** Four points to settle, all for a fire engineer in the end:

- **Heating after smoke (N-20).** "Back after 30 quiet minutes if the heat sensor by the hob is cold" may hold for the two climate units. **Never for the diesel heater:** that needs a person, also because the sensor slept through a third of the small fires.
- **An air-flow switch in the duct does not prove an open window.** SAF-23 wants the hood only with a window open, so the hob's permission needs both signals, and the diesel heater off.
- **The hood on smoke (N-19).** It stops today, so the smoke of a false alarm stays in. Keep it stopped until the fire engineer has answered: with one open window it may feed a fire.
- **The bed door shuts while the bed fan stops.** That is right only because everybody gets up and leaves. The quiet button must not leave sleepers behind a shut door without a fan.

**Days a year on which nobody could cook** (three years of weather, evening from 18:00 to 20:00, days a year colder than):

| | 0 °C | -10 °C | -15 °C | -20 °C | -25 °C |
| --- | --- | --- | --- | --- | --- |
| Minneapolis | 103 | 30 | 12 | 3 | 1 |
| Denver | 88 | 5 | 1 | 0.3 | 0 |
| Atlanta | 10 | 0 | 0 | 0 | 0 |
| Seattle | 8 | 0.3 | 0 | 0 | 0 |
| Phoenix | 0 | 0 | 0 | 0 | 0 |

CALCULATED from `data/weather/` by `sim/interfaces/cooking_days.py`. **The diesel heater itself blocks almost no day:** the climate units are rated to -25 °C, and by the newest rules the heater does not start by itself with people inside. It blocks cooking when a unit has failed, and in the strict power saver, which warms with diesel: then up to every frost day. **The window decides:** if people keep it shut below -10 °C, that is about 30 evenings a year in Minneapolis, 5 in Denver and almost none elsewhere. Days of wildfire smoke outside come on top and are left out of the count.

## The older list

61 points: 21 open, 25 answered, 15 decided. Answered since the last look, all with their commit in main: air of the exchanger, old coil water, voltage relay, blocked overflow, cracks of the bed door. Decided, and some text still says the old thing: red switch, garden screen, cool sleeping place, the vent that is too weak, wet ground panels. Of the 21 open ones:

- **Four are the same as an N-point,** and one step closes both: M-29 (N-26), M-35 (N-32), M-47 (N-16), and M-38 (N-28, falls away with the diesel heater).
- **Six have an answer on a branch that is still to be merged:** M-09 and M-32 (water heater of 750 W with a vessel of its own, ef5e53b), M-12 and M-21 (dosing water counted, no zones, c948da8), M-48 (green lamp after 60 minutes at 60 °C, controls), M-52 (draining by hand; the wording is for the owner).
- **Eleven have no full answer:** M-55 (acid rinse: SAF-15 and 46 name a container of its own, 25 L, 15 minutes, no power; **it has no place, everything is still to be shown, and the build plan fills acid without it**), M-13 (load list), M-43 (loose panels in a storm), M-46 (arrival mode), M-49 (testing and flushing), M-51 (snow), M-53 (extinguisher and blanket drawn; ladders too slow by 11 s with one window jammed), M-56 (hitch parts), M-58 (battery: place chosen under the floor, way out still to be shown), M-60 (garden on a sunny drive), M-61 (what holds the garden's glass front: pull test or plate).

**What this rests on:** the branches as they stood, read by search and in parts, not every page of each. Several threads were working at that moment. The heater's place comes from the project lead's notes. The hitch figures are in the owner's handbook (`handbook/routines/2-before-driving-off.md`). A separate reviewer checked the page: 12 findings, worked in, the corrections still need a second check. The reviewer could not verify N-03 to N-06, N-21 and N-34, and saw only one side of eleven others.
