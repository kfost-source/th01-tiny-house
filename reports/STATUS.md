# Status

**Newest state and next tasks: the list [at the end of this page](#where-to-pick-up-open-points-and-next-tasks-2026-12-29-at-the-archive).** The sections between are the history, newest first.

**2026-12-24. Stage: Concept. Gate 1: go, with conditions. Its 10% weight test is unmet so far.** See `reports/gate-1/closing.md`. The weight limit is now 12,500 lb. Recommendation: take weight out and check a frame before adding anything.

## House draft 13, the last house model (2026-12-29)

- **The whole house is drawn once more, with all that the walk through the web demo missed** ([the page](gate-2/house-draft-v13.md)): 0 overlaps on the road and parked, every part inside the road width, no part hanging without a reason.
- **Failures stay listed there:** eight tests, four odd shapes in the match of the three programs, two known clashes of the rear steps with the outdoor units. Strength, tightness, water, frost, safety and legality are unproven.
- **Files:** `cad/freecad`, `cad/step` and `cad/blender` in the project folder, outside the repository; drawing sources in `cad/route`.
- **Next:** draft 14, list with sources at the end of the page. Fire boards of the frame rail come first.

## Control program, ninth and last round (2026-12-29)

- **What it is:** the program that runs water, power, climate and garden in a simulated house. **A simulation only, away from people.** Page with the next tasks in order: [controls.md, ninth round](gate-1/controls.md), decision DEC-081.
- **New:** main valve shut by wire at a leak the program finds alone (DEC-098), 14 A at a post only after "30 A" is told each time (DEC-096), quiet first hour of the night, latches of the folded steps (DEC-097), calls for the garden's feed tank, garden water in a dirty tank, and acid on the floor. Panel and home server speak as the newest handbook does.
- **Proven in simulation:** all 1,847 control, server, handbook and network tests pass on the final program; so do the home server's long run (634 s) and its 20,000 lines of nonsense. The healthy house does as before: only the coldest day in Minneapolis and two days of strict saver at -10 °C fail.
- **Unproven:** the fault cases were last run on round 8 (306 of 43,220 fail, 14 silent). The mends of the last twenty findings are read by their author only. No trial on real parts. Hot water and sleeping aboard stay forbidden.
- **Pick up here:** a fresh reader, then the fault run, then one count for each dirty tank (SAF-46). Still to be copied to Kurt's computer.

## Concept truck: a Rivian R1T on the house's gooseneck (2026-12-28)

- **The owner asked for it, for a future truck rated for this load** ([the page](gate-2/concept-truck.md), [DEC-100](../decisions/DEC-100.md)). **Today's R1T may not tow this house:** 4,990 kg against up to 5,670, 499 kg on the hitch against about 1,160. The F-350 stays the truck in every rule and guide.
- **Drawn:** truck, cab inside, bed and our own mount in FreeCAD, STEP and Blender with the same match and clash checks as the house, plus a light file for the page. Own files, `cad/truck/` and `th01-truck-concept.*`; no house file, shared number or weight changes.
- **The ball has to slide:** 50 mm ahead of the axle on the road (touches at 31 degrees of turn, plan with 25), 380 mm behind it in the yard (free to 80, past 90 with a flat antenna, level ground only). That is a step before a tight turn, which SYS-019 does not want: a real mount needs a motor, pins that lock by themselves and a speed lock.
- **Unproven:** the truck's frame, floor and battery under the mount are guesses; curves are judged from photos; checked against house draft 12, not 13; no fatigue or weld sums.
- **Next:** `python cad/truck/with_house.py th01-house-draft-v13` once draft 13 is released, for one file with both; the light file into the web demo; no maker's name or badge is drawn on the truck, the texts say which truck it is modeled on.
- Decision number: 094 to 098 are in use on other branches and `tests/test_trace.py` uses 099 as a number that must not exist, so this one is DEC-100.

## Fire under the floor: the rail's fire boards are missing in the drawing; wheel boxes (2026-12-29)

- **As drawn, a full fire heats the floor over the rails past 75 °C in about 2 minutes and the bare rail past 250 °C in 0.5 to 1.5.** SAF-10 and the 30 minutes stay unmet. Everybody leaves at the first alarm; no minute here is time to stay.
- **Why:** the boards on the rails stand in DEC-055's weight (19 kg), ICD-14 and the build plan; the battery's CAD file left them out. Now in it, `rail_fire_boards`, PROPOSED: 10 inside, 25 outside closing the channel from flange to flange and at both ends, with wool pads on hangers and floor bracket c, soft wraps over the axle tubes and drain gaps, as the trailer lets it fit; about 27 kg, 8 beyond the booked. Then about 6 minutes at 800 °C, 4.5 to 5 at 1,000; soaked by water about 1 less, without the pads 2.5 to 4.5.
- **The 11 kg of covers at tube ends and floor rest:** they need these boards first, and the rear end stays open beside the dirty tank.
- **Tire fire at a wheel box:** flame may enter after 0.6 to 4 minutes of full fire, 4 to 7 if it grows. People awake need 1 by a door, 2 to 3 by a bed window. **Proposed:** a wheel check after every drive before anybody goes in; later a steel liner with 13 mm of wool on the door side, 8 kg.
- **All minutes stand on ASSUMED fire temperatures.** CALCULATED, coarse; nothing burned.
- **Files:** [page](gate-3/rail-heat-at-the-hangers.md), `sim/floor-pack/rail_heat.py`, `floor_spots.py`, `dec-055.yaml`. Four separate readers, 38 findings worked in; the last corrections are read by the author only. **Next:** CAD draws the boards; trailer confirms pads behind the knees' ears and the axle maker's drawing; requirements take the four rules; the fire study reads the page. The whole list for a later start: "Next tasks for whoever picks this up" in the page.

## Control program, eighth round (2026-12-28)

- **TEN FAULTS ARE OPEN, a simulation only, unfit for anything more** ([the list](gate-1/controls.md)). The worst: awake people on battery in real cold hear "heat will not last, leave now" up to 13 hours late when the climate controller is dead, 4 hours when the outdoor thermometer is silent. The ninth round mends them.
- **What it is:** the program that runs water, power, climate and garden, tried in a simulated house. **A simulation only, away from people.** Page: [controls.md, eighth round](gate-1/controls.md), decision DEC-081.
- **New:** it watches the water lock (lines 494 to 499, 930), counts the rinse after a scald trip, feeds the garden from 24 L, calls a garden tank that leaks or overfills, starts pump and heater one after the other after every blackout, and says when dry taps wait for the water reset.
- **Stricter, as the pages ask:** 90% in both battery halves at bedtime on every night with shore power; everybody out at 28 °C without cooling, and at 40% of one half on battery in the cold; nobody who needs help alone from 25 °C; hot water lamp after an hour at 60 °C; taps rest at 75% of the front grey tank; road water 4, 3 and 2 L; alarm test for 19 devices.
- **Fault cases (SIMULATED):** 43,220 run. **306 fail, 14 of them silent** (263 and 17 the round before). 44 of the 46 new failures belong to one new demand: the garden's feed tank leaks while something else is broken, and nobody is told by name. 6 of the 17 older silent ones are gone. Next: a call from the feed tank's own level.
- **Five separate readers, 48 findings,** mended with tests or in the open list. **The mends of the last ten are read by their author only.**
- **Unproven or unmet:** no trial on real parts; hot water stays forbidden (SAF-18), sleeping aboard too. The program has no wire that shuts the main valve for a leak it finds alone, and sees neither relay of the water chain.
- **Checks:** 1,792 control, server and page tests pass on the joined state; the home server's long run passes. The healthy house fails the same two hard cold demands as before.
- **Next, round 9:** take in the wires that wiring has drawn since, the main valve by wire (DEC-098), 14 and 10 A only after "30 A" is confirmed (DEC-096), loops out of sink and shower (SAF-46), a call for the leaking feed tank, a quieter first hour of the night, a shorter alarm round (SAF-45).
- Still to be copied to Kurt's computer.

## Shell: the floor after a fire over the hangers (2026-12-29)

- **Parked on four legs, empty, calm or up to 25 m/s, the floor stays up** without foam, lower skin and glue over both rails (x 2,150 to 3,990). Without the middle's lower skin too, conditionally. **It fails once the middle's whole foam is gone, and with people on it once half is gone.** SIMULATED, separate reader's nine findings worked in; `reports/gate-3/floor-after-fire.md`. Strength only: gas, flame and time to leave belong to the heat and fire pages.
- Proposal: a battery half is live only with all four legs loaded. The rear wall's hold-down bars need 12 bolts, the parts list says 8 to 10. Done in the cloud, still to be copied to Kurt's computer.

## Last collection before the archive: shared numbers revision 35 (2026-12-29)

- **Weight: 5,669 kg in the middle, 1 under 5,670, so there is nothing to spare; the likely weights add up to 5,582, 88 under.** 9 of 10 draws lie between 5,413 and 5,931; 50% under the limit, 25% through the departure check, 391 kg missing for 95%. **The margins of 10 and 7% stay unmet.** CALCULATED from mostly ASSUMED weights ([line by line](gate-1/gooseneck-weight.md)). A steel liner at the door-side wheel boxes (8 kg, proposed) would put the middle over the limit.
- **Hitch 1,166 kg at the likely weight, 59 under the most the scale may show; 1,185 at 5,670, 40 under,** with 33 kg of loads moved to the rear ([loading plan](gate-4/loading-plan.md)). Truck unchanged, 1,882 kg.
- **28 kg more than revision 34:** folding steps with all small parts, stronger front arms, fire boards of the rails (proposed), garden water's own way with its wires and sensors, the shell's hidden beams, tilt alarm. The drinking water stays in the truck (SAF-43); interior's canisters at the rear wall are withdrawn, because the weight list counts no such water in the house.
- **Failure table 160 rows, 85 can alone hurt somebody or stop something needed.** New: a battery filling stopped halfway by hand (FM-P40), contacts of steps and tilt alarm (FM-P41), and the garden water's wires (FM-W58 to 60). 80 protections, 53 without a chosen part; new are P-83 and P-84.
- **Joined:** faster filling of the battery's capacitors, late by 4½ minutes locks the half (DEC-101); handbook page 18; the home server's list "What to do now" after the new water rules; tip-in steps in parts; fire under the floor with the rail boards as the trailer lets them fit; the concept truck (DEC-100), which may not tow this house. **Every safety rule stays in force word for word.**

## A house that leaves quickly: shared numbers revision 34 (2026-12-29)

- **Weight: 5,640 kg in the middle, 30 under 5,670; the likely weights add up to 5,554, 116 under.** 9 of 10 draws lie between 5,385 and 5,901; 57% under the limit, 31% through the departure check. **The margins of 10 and 7% stay unmet.** CALCULATED from mostly ASSUMED weights ([line by line](gate-1/gooseneck-weight.md)).
- **Hitch 1,176 kg at the likely weight, 49 under the most the scale may show; 1,200 at 5,670, 25 under.** With everything 100 mm further forward it is over. The axles can go to the rear only from the planned 5,610, so load moved to the rear wall is the cure; pieces and places are still to be named.
- **Truck 1,882 kg, 159 to spare at a sticker of 4,500 lb;** its rear axle takes 3,858 lb, the buying rule of 4,160 stays.
- **Decisions joined:** leaving in about 1½ hours (DEC-094) with its trailer part (DEC-095), cold evenings on a post (DEC-096), folding steps that stay on the house (DEC-097), water by hand on a clock (DEC-098). **Every safety rule stays in force word for word;** six carry a proposed new wording, marked OPEN.
- **Failure table 155 rows, 83 can alone hurt somebody or stop something needed.** New: the panel's and the program's contact in the main valve's line (FM-P37, FM-P39) and the wind-up water clock (FM-P38), tested by P-80 and P-81; the garden water's own way outdoors (FM-W54 to 56, P-82) and a shower with the tanks' vent blocked (FM-W57). **New hazard HZ-77:** loop and dosing water in a dirty tank let a deadly gas out. **Forbidden in every drain (SAF-46); nobody showers aboard before the tanks' roof vents stand; no loop is filled and no acid comes aboard before the [own way outdoors](gate-3/garden-water-out.md) is built and tried.** **Newer numbers: the section above.**
- **Next free numbers:** DEC-102 (085 and 087 are free again, 099 stays unused for a test), HZ-78, SAF-52, SYS-020, P-85, FM-P42, FM-C40, FM-W61, FM-K28, PT-77.
- **Next:** mock-ups of both steps, a timed trial of a departure, the control program's eighth round. Still to be copied to Kurt's computer.

## Wires for the garden's water outdoors, on paper (2026-12-29)

- **New sheet E10** ([the page](gate-4/garden-water-wires.md)): one button indoors sends a loop outdoors, and it stops when hose, funnel, pan, pH, parking, power or time say so. Tried with every single fault (SIMULATED).
- **FORBIDDEN until it is built and tried with clean water:** garden or dosing water out of this house by any way.
- **Each loop pump** runs for the plants only with its valve at their side; the program hears a pump without power. 1.4 kg (ASSUMED).
- **Unproven:** all parts are still to be chosen; the last mends were read by their author only.
- **Next:** garden on flow switch and level contacts, plumbing on the can; leg contacts in the START line for the parked house.
- Still to be copied to Kurt's computer.

## Faster battery start and the last contacts, on paper (2026-12-29)

- **Both battery halves fill together in about 3 minutes** ([the page](gate-4/wiring-start-and-contacts.md)). A filling that is late by 4½ minutes ends and locks the half: professional. **Starting a half stays forbidden until the battery box's own proof is there and tried.**
- **The start lock was searched again in every order of switching:** no way past it, with all parts well and with every single fault (SIMULATED).
- **Drawn:** four step latches, "step down and locked" for both steps, the alarm boxes' word on heat, a tilt alarm. 1.9 kg (ASSUMED).
- **Written rule:** after a filling that somebody stopped halfway, wait 45 minutes; otherwise a fault can hide.
- **Next:** wires for the garden's water on its way outdoors; four leg contacts in the START line for the parked house; bench trial of the converter; types of tilt alarm and step switch.
- Still to be copied to Kurt's computer.

## Wires the control program asked for (2026-12-29)

- **A leak that only the program or the panel sees now shuts the main water valve by wire** ([the page](gate-3/wiring-program-wires.md)). A stopped program leaves the taps dry; a wind-up clock gives water for 15 minutes and stays behind leak tapes, road lock and water lamp. On paper; an electrician still has to judge it.
- **Seventeen new signal lines** for water lock, rinse, garden tank, drains, front corner and alarm test. 1.4 kg more (ASSUMED).
- **A confirmed 30 A post is shared 14 A for half A and 10 for half B:** frost nights at or under 80% fall from 83 to 26 a year in Minneapolis, 39 to 2 in Denver, good post (SIMULATED). Without the person's word 12 and 12 stay.
- **Next:** the program takes over the new names; a smoke alarm with a contact for its own sensor is to be found; travel places' contacts, `box_cool_1` and a tilt sensor are still to be drawn. Hot water and starting a battery half stay forbidden.
- Still to be copied to Kurt's computer.

## The garden and a quick move (2026-12-29)

- **25 L all year is out** ([page](gate-4/quick-move-garden.md)): with the refill stopped the first tank is too low after 11 hours, 8 in July (CALCULATED), and the unchanged dosing machine starts no delivery under 19.4 L of room (SIMULATED). **Chosen: today's levels, one button pumps them to 25 L in about 17 minutes,** by a way of their own through the sun wall to the sewer, past both dirty tanks. **Drawn on paper by plumbing ([page](gate-3/garden-water-out.md)); until it is built and tried, loop water is forbidden in every drain (SAF-46, HZ-77), no loop is filled, and a house with filled loops stays where it is.**
- **Leaving, drawn middle: 1:51 in place of 1:39; 2:08 with can, plants, feed tank and rinse bag, which the time table left out; 2:16 with plant food in bottles, today's rule.** The 30-minutes page orders the steps better and comes out lower. An hour's notice with acid aboard works only where the closed bottle may stay until fetched; otherwise the move waits.
- Holder's legs and lids stay on all year; the machine's mixing tank empties itself after each delivery. The way outdoors: +3.35 kg on the house, +2.1 in the truck (ASSUMED).
- **Its wires have the garden's answers (`reports/gate-4/garden-water-controls.md`, read by the author only):** relay box in the entrance cupboard (fire still to agree), selector on the garden's beam, two marks and a flow switch in each loop, a pH relay. The page ends with the garden's next tasks.
- **DEC-057 changed:** the dosing machine's can, cleaning tub and measuring water leave by the same way, by hand pump, only after soda, stirring and strip at pH 7 or more. The floor funnel goes. Until the way is built and tried: machine off, no acid.
- **Shower and kitchen sink are withdrawn as ways** in five places: moving day, loop hygiene, food safety, the quick-move page and the floor tray's emptying in draft 12. **Open:** shell's word on the hole, wiring's chain of contacts, all trials. Handbook pages 3, 9, 14 and 17 wait for the guides thread. Every ban stays.
- One separate reader, nine findings worked in, mends and the change of way read by the author only. Branch `gate4/garden-water-outdoors`. Still to be copied to Kurt's computer.

## Shut-off valves of the outdoor units: settled, none of our own (2026-12-29)

- **No valves of our own in the refrigerant pipes** ([section 8](gate-3/rear-wall-leak.md#8-the-shut-off-valves-settled), DEC-088). Without the maker's own emptying they save little, and new joints shake on the road. Price: a resting unit keeps its whole charge over the service place. SAF-25 stays UNMET, the gas valves stay shut until every condition of step C5 is met.
- **Stop for buying:** the maker first says what the unit's own fan does at a leak; one R-454B manual starts it, our rule, card 6 and ICD-07 stop it. Still to be copied to Kurt's computer.

## The two steps that stay on the house, on paper (2026-12-29)

- **[Page](gate-2/quick-steps.md), files `sim/quick-steps/`, branch `gate2/plan-5-places`.** Answers interior's brief of DEC-094. **Chosen: one stiff flight a door that turns over into the house and lies on the floor for the road.** A step that is up leaves its door free; one person tips it out from inside. Lowest part 138 above the ground.
- **Dropped:** a flight that stands in the doorway (shuts the door), treads on links under the floor (reader: clash with the frame, ice). Their sums stay in the folder.
- **Weight: 14.0 kg more than what they replace,** arms, hidden beams, covers, skirts and a stay for the front door counted. Table, stools, the crates' things and the chairs ride in the truck, 30.5 kg less in the house ([DEC-097](../decisions/DEC-097.md), [load list](gate-4/loading-plan.md)): middle case about 5,649 of 5,670 kg, 5,641 by the shared numbers plus 7.5.
- **Today's rear steps stay out of use:** the outdoor units moved to y 1,500, so landing rail and stand of DEC-092 clash there. The stand falls away with the new flights.
- **Next:** trailer and shell say yes (shell with a hidden beam under each pedestal); read five times; both doors pass with the leaf held at 93 degrees; sums for the small parts, release, parts list and mock-up plan on [a second page](gate-2/quick-steps-parts.md); next the house drawing and the wooden mock-up. No step counts as a way out before its trial.

## Outdoor climate units inside the road width (2026-12-29)

- **Units, trays and valves move 60 mm toward the sun side:** the valve covers end 7 inside the line of 2,438 (DEC-004); in house draft 13 they stood 53 over it, house 2,491. [The page](gate-3/units-inside-width.md) has the coordinates. Wall plates agreed with the shell.
- **Open, blocks the rear steps:** the landing's handrail (19 into the units) and the stand that takes the steps off (35) have to be designed anew. First ideas failed the separate reader's check; the rear steps stay out of use until then.
- Front door's handle (4) and two weather grilles (3) still stand over the line; their owners bring them in.
- Unproven: the real unit's width with its valve cover, 65 ASSUMED. Next: one full build of the house model. Still to be copied to Kurt's computer.

## Cold evenings on a post: a cure for the 90% test (2026-12-29)

- **Few cold nights pass the test at 20:00 as planned (Minneapolis 4 of 152, Seattle none), because half A alone falls:** hot water, sockets and heating meet on it. [The page](gate-3/cold-evenings.md), SIMULATED.
- **Proposal, no part and no food lost:** post's 24 A shared 14 and 10, showers over by 16:00, charge to 100% on cold afternoons. Good 30 A post: Denver 207 of 207, Minneapolis 151 of 152, Seattle 259 of 259. The first two steps alone: 200, 118, 211.
- **Conditions:** dishes before 19:00, hob at most 30 minutes and off by 19:30; 14 A set back on a 15 A outlet (wiring's to solve before step 1 counts). A second separate reader's own model confirms the counts.
- **Still fails often:** weak post, leaky house, a strong tool in the evening. The test itself stays as strict as it is.
- Next: wiring's settings, the battery maker's word on 100%, a line on card 4, a week's trial on a real post. Two separate readers; the last mends are read by their author only. Still to be copied to Kurt's computer.

## Quick to move, the trailer's part (2026-12-29)

- **Chains hang from the frame's pin beam,** with reach rods of 1.15 m and a soft link in each; hung on the coupler they would leave with it. Chain, eyes and links for 110 kN are still to be found or designed.
- **New steps, form E, fit the frame on paper:** front on two fixed arms, 13.1 kg for 23.1, that also carry the shell's struts; rear leans on the guard bar only while parked, so the crash guard stays bare on the road.
- **Rear jacks of 28 kN are enough without snow while the tires stay on the ground** (SIMULATED), 1.4 instead of 2 in the worst snow case. Front legs of 52 kN miss the factor of 2 at 3% of slope (1.9) and under full snow (1.4, about 1.0 with one leg gone).
- **Axles stay planned at 5,610,** the front end of what the battery ring allows; a hitch too heavy is cured by moving about 40 kg to the rear wall.
- **Open:** the neck prop stays under SAF-16; one chain alone lets the house reach the cab if the coupler breaks off; the crush tube's press test carries every guard figure.
- **Storm strap on the door side: frame x 3,305,** clear of the front step.
- **Weight: about 1 kg less,** CALCULATED and ASSUMED, before coupler and eyes; interior's sum holds 11.1 of the arms' 13.1.
- **Fire boards on the rails fit** with four changes, by hand sums: section in the page.
- **Files:** [page](gate-4/quick-move-trailer.md), `sim/gooseneck/quick_move.*`, DEC-095. `legs_rear.txt`, `steps_form_e` in `chassis/frame-v1.yaml`. **Next:** the page's last section lists the open trailer work in order.
- **Tests:** the 17 on trailer and frame, and the link check, pass on the last state. A whole run was stopped at about 96% on the state before it; its one failure was the missing word on DEC-094, mended.

## Leaving in about an hour and a half: wiring's four answers (2026-12-29)

- [The page](gate-3/quick-to-move-wiring.md), on paper, sums CALCULATED on ASSUMED resistances. **Today's bans stay until an electrician has said yes.**
- **Power with six ground straps on:** on the house's own power with the cord out, a list of conditions is ready for the electrician. **On a post only with a device that also opens the post's earth wire;** makers have announced such devices, we found none to buy.
- **Front step in glass fibre, hanging clear of the ground.** A metal step standing on the ground makes a hand on a live door frame deadly.
- **Both halves fill together in about 3 minutes** with a converter of 8 A each (+0.7 kg); a dead short is still found. To try on a bench.
- **Six contacts for the folded steps,** two of them say "down and locked".
- One separate reader, ten findings worked in, mends read by their author only. Still to be copied to Kurt's computer.

## Making the house quick to move, a proposal (2026-12-29)

- **Owner's wish:** solar on the roof only, no set-up and reverse set-up. **"At once" is out of reach while people sleep aboard.** Two people, likely, ASSUMED minutes: leaving 5:36 today, 3:32 proposed (3:02 once the house's own scale is proven); arriving for a night 4:45 and 3:24, alarm tests of 3:48 on top.
- **Proposal** ([page](gate-4/quick-to-move.md)): rear steps ride folded on the rear wall; anchors, front steps, ladders, prop stay at the place where people sleep; small parts built in.
- **Weight without ground panels, axle hangers' 19 kg counted: middle 5,637, 33 under 5,670; likely 5,543; hitch 1,135 kg** (CALCULATED). Front steps on the house as well: 70 over.
- **Second round, from a target of 30 minutes** ([page](gate-4/quick-to-move-30.md)): out of reach; the lowest found at a prepared place is 2:07 for leaving with everything on the day, 1:49 with 28 minutes of work the evening before, 2:02 on the day once a shake trial lets the plant food ride along, and 1:50 for arriving (drawn middles). Held there by hitching with its tests, straps and ladders, and power off and on. Glass-fibre flights at both doors (a metal one fails wiring's wet rule), tanks at travel level, garden pumped down by one button through a line of its own outdoors; **until that is built and tried, a house with filled loops stays put (SAF-46);** middle weight 5,669 by the shared list, 1 under, the garden's line outdoors in it, only with 30.5 kg of crates' things and chairs in the truck, 30 over with them aboard; that line's hose goes on before the cord goes into the post and off after it is out (wiring), so a fork sits in the place's sewer opening (plumbing; trials OPEN); parts about $8,800 (4,900 to 16,300), ASSUMED, the owner's card said $3,400. Both flights turn in over the sill (interior, form E): somewhat worse to walk down than today, and they count only after mock-up, load and wet tests. Arriving so has no allowed form until SAF-05, 17, 40, 41, 45, 50 and "no power with straps on" are settled by their owners, an electrician, a fire and a structural engineer. Three separate readers, 11, 8 and 6 findings in, mends read by the author only. Garden is in; controls and water still to answer.
- **Unproven:** hinge, jaws and crank of the rear steps are an idea; the packet leans and stands about 330 deep. A stop by day with the rear steps alone waits for a fire engineer (SAF-01). Rules SAF-05 and SAF-50 need new wording for it. All bans stay.
- **The owner chose the second round's design on 2026-12-29, DEC-094.** The first round's folded rear flight is dropped. **Next:** [who works out what](gate-4/quick-to-move-briefs.md).
- One separate reader, 12 findings worked in, mends read by the author only. **Files:** `sim/quick-move/`. Still to be copied to Kurt's computer.
## Battery's fire floor makes room for the hangers' knees (2026-12-29)

- **Answer: a notch only at the two rear knees, and only in the loose edge strip.** The front knees end 69 mm ahead of the fire floor. The main board moves its edges 90 mm inward (y 480 to 1,666) and stays whole; a removable closing piece fills the place at each rear knee.
- **Found on the way:** with the old edge a hanger's upper bolts had 10 mm to go in from the inside and need 90. And a knee's foot left bare lets the rail's web pass 200 °C after about 10 minutes at 800 °C, against 15 behind its board. Cure: a jacket of 25 mm wool on all four knees and a 10 mm cap on the hangers' tops. CALCULATED, hand sums, partly ASSUMED inputs.
- **Still unmet, and now with a number:** the bare hanger below the rail leads heat round the fire floor. The metal at the rail's top, where the house floor is glued on, passes 75 °C after about 9 minutes at 800 °C (8 before the knees); 30 are asked. With the hangers covered below the rail about 19. Trailer and fire study have to find the cure together.
- **Axles 20 forward and 15 back fit,** tightest 3 mm at the front rail angles; more than 4 back and the rear hanger is cut at x 3,748.
- **Files:** [page](gate-3/fire-floor-at-the-knees.md), `sim/floor-pack/dec-055.yaml`, `knee_notch.py`, DEC-055. **Unproven:** everything about fire; the fire study still has to read it. About 5 kg more, ESTIMATED, still to go into the shared numbers. A separate reader found nine things, all worked in; these mends are read by the author only. **Next:** the house drawing; cover for the hangers below the rail.

## Wiring with solar panels on the roof only (2026-12-29)

- **The ground panels are out of the power files, and all six roof panels are placed:** four on half A, two on half B, two controllers in place of four, at most 122 V in place of 183 ([the page](gate-3/solar-on-roof-wiring.md)). On paper; an electrician still has to judge it.
- **Days on which outside power is needed, no garden: 182 / 266 / 241 / 256 / 278** (Denver, Minneapolis, Seattle, Phoenix, Atlanta; SIMULATED). The older 187 to 272 counted on a switch between the halves that no drawing holds. With the garden's machines running: 258 to 329.
- **Open:** the type of solar controller; the one that detects arcs weighs 8.3 kg more than the list counts.
- **Lid of the low power box:** lies in a pocket of the wall now, flush with it; as first written it stood out by 28. The inlet faces down, so the lid shuts with the cord in, **and it is shut before the cord goes into the post.**
- **Leak tape under the dosing machine:** the trough has a tape of its own; taking it out every day with the can ends without a stop (sheet E4).
- Still to be copied to Kurt's computer.

## Solar on the roof only, shared numbers revision 33 (2026-12-29)

- **The owner decided: solar panels on the roof only, and a house that moves without a set-up routine ([DEC-093](../decisions/DEC-093.md)).** The eight ground panels, their straps, anchors, two controllers and leads leave the design. New rule SYS-019: no part may need a set-up or pack-away step for a move, unless that step protects people.
- **Weight: 5,628 kg in the middle, 42 under 5,670; the likely weights add up to 5,544, 126 under.** 9 of 10 draws lie between 5,371 and 5,890; 60% under the limit, 33% through the departure check. The margins of 10 and 7% stay unmet. CALCULATED from mostly ASSUMED weights ([line by line](gate-1/gooseneck-weight.md)).
- **Hitch 1,146 kg at the likely weight, 76 over the least of 1,070;** 100 mm further to the rear for everything and it only just reaches that. Truck 1,973 kg, 68 to spare at a sticker of 4,500 lb.
- **Failure table 148 rows, 80 can alone hurt somebody or stop something needed;** the ground panels' leads (FM-P16) are out, the dosing machine's stop relay (FM-P36) is new, hazards HZ-24, 50 and 71 fall away. **Cost about $453,000, 5,000 less** (ASSUMED prices).
- **Joined too:** wiring on a 30 A post (DEC-091), third straps in the aisle and the plate counted once (DEC-092), fixing of the glass door's stay (DEC-083), the comparison of ways to food without a hookup.
- **Axle hangers with knees against sideways shake (DEC-074), 17 kg, are in the count.** They hold three road lives on paper, 0.92 of the limit; with the code's extra factor the rear one stands at 1.30. SAF-06 stays unmet, building step R2 stays stopped until shaker test PT-58.
- **Separate reader, 16 findings:** the arithmetic of the weight holds; the take-out list keeps the empty crates aboard, 8 kg of panel storage is out, SYS-001 stays "fails", the older cooling hours counted ground panels (Phoenix heat wave, counted anew: 44 of 100 starts hold three days, 35 with a worn battery; 99 and 90 before), page 17 has the leak tape's plug, 90% counts only at 22:00. Mends read by their authors only.
- **Water treatment vessels have places again:** three holders in the rear corner (plumbing, `water/plumbing/bay_holder.py`), shell agrees to their plates, its own reader is due. Fixing points now 87 things, 249 points, 75 kg; 7 without a place, 11 ask too much.
- **Two dangers entered on 2026-12-29:** on its legs without straps the house holds a real gust of 13 m/s on dry ground, 13.5 before (shell, deep cold); the forecast limit of 6 stays, with nothing to spare. And bare rails and axle hangers lead a fire's heat past the fire floor: about 2 minutes as drawn instead of 30 (section on fire under the floor), and less than three times the slowest way out (SAF-01, SAF-10, unmet; no minute is time to stay).
- **Known, for the next count:** wiring about 2 kg lighter (two solar controllers in place of four, not taken off yet, so the list is on the careful side); 5 kg for the fire floor at the hangers' knees; build steps F1 and R2 follow the battery's new drawing (packer 10, bolts from the inside); outdoor units 60 mm toward the sun side, and with them new rear steps.
- **Next:** leaving in about 1½ hours, the owner's newest choice (DEC-094); control program's round 8; house draft 13.
- **Next free numbers:** see the first section.
- Still to be copied to Kurt's computer.

## Climate: the battery mark on a frost night, and the outlet's drip (2026-12-29)

- **The mark stays at 80%** ([the page](gate-3/post-night-alarm.md)). The false calls come at 22:00, right after showers and lamps: 67 of 152 nights between -5 and +10 °C in Minneapolis, good post, garden unit helping, SIMULATED. From 23:00 on the control program's rule that a filling half wakes nobody (round 8) leaves none on a good post. Our lower marks, 60 and 70%, are withdrawn: less time to leave.
- **The exchanger's outlet drips at x 90 to 95,** clear of the new hatch and the red switch.
- **Next, paused:** what the first hour of the night should do (climate with the control program); hot water before dinner, because the 90% for bedtime are there by 23:00 on only about half of those nights. The last mends wait for a separate reader. Still to be copied to Kurt's computer.

## Shared numbers revision 32 (2026-12-29)

- **In:** stand on wheels for the steps, crates' stops, glass door's stay (DEC-092), heat alarm at 28 °C (DEC-090), dosing machine's holder (DEC-089), shell's last plates (DEC-083), food on the renewed household list, climate's ducts, garden, owners' pages. **All of it is on paper, nobody sleeps aboard or tows yet.**
- **Weight: 5,745 kg in the middle, 75 over 5,670; the likely weights add up to 5,655, 15 under.** 9 of 10 draws lie between 5,482 and 6,012; 32% under the limit, 13% through the departure check. 5.2 kg came in ([line by line](gate-1/gooseneck-weight.md)). **Hitch 1,164 kg at 5,670, 3 less;** about 83 kg of loose load in the last metre at the rear wall, 134 allowed. CALCULATED from mostly ASSUMED weights.
- **Truck: 34 kg more.** 1,978 kg with two people, 63 to spare at a sticker of 4,500 lb, 13 with two people of 100 kg. **Rear axle: at least 4,160 lb free with a full tank, 4,100 before;** the load asks about 4,126. The gas Ford F-350 has 190 to spare on paper, or misses by 5 if its published weight leaves the fuel out. The scale decides ([trucks](gate-1/truck-and-licence.md)).
- **Separate reader, 8 findings:** the dosing machine's holder stays on for good (pages said "legs back on"); an open drain coupling overfills its drip cup about 20 times, so the cup has to grow or the tape shut within a second; heat alarm's monthly test and its silent first hour are on the pages; the rest worked in, mends read by their author only. Interior has to say whether the 9 kg plate in the aisle is a part of its own.
- **Acid:** a leak tape with its own circuit, second hoses, a drip cup and a boot come before any acid is aboard (SAF-15); the trial with water is new, PT-76. 76 real tests, 30 without a price.
- **Fixing points:** 86 things, 248 points, 77 kg in one list (`interfaces/fixing-points.yaml`); 9 without a place, 12 ask too much. **Newly open: the water treatment vessels' plates,** whose old place is the dosing machine's now.
- **Unmet and open:** driving with steps or crates in the aisle stays forbidden until the straps are pulled in a trial (SAF-08); no flight is taken off until a trial with a dummy has passed; axle hangers; the heat alarm in the program (SAF-44).
- **Next:** the section above.

## Wiring: the busiest hour on a 30 A post, hatch, relays (2026-12-29)

- **The full garden's busiest hour asks 4.0 kW, 3.8 in weather for people; the post gives 2.9** ([the page](gate-3/wiring-post-and-relays.md), [DEC-091](../decisions/DEC-091.md)). The batteries give the rest. The garden lamps' light gives way first.
- **Control program next:** the garden unit helps with the heating while half A is behind. In the calculation heat then stays on in all five cities, on a weak post too.
- **Low power box:** one small hatch between ice and window ladder, its lid a sloping roof with a rim. For CAD to draw.
- **Relays:** a switching circuit at each small coil saves 14 to 22 W of 80, on paper; bench trial first. Read a 24 V converter at rest before that.
- **Doorway fan** runs only after a press on ON; before, it ran day and night. **Dosing machine:** a full can or a wet leak tray darkens it by wire.
- **Open:** the 80% mark on a post would wake people on up to 106 frost nights a year in Minneapolis, 83 with that help, though the heat holds. Control program and climate look at it.
- **Weight +0.8 kg.** Still to be copied to Kurt's computer.

## Wiring: a hot room says "leave now" (2026-12-28)

- **Both sirens call at 30 °C in any room, and at 28 °C when cooling is lost** ([the page](gate-3/wiring-heat-alarm.md), [DEC-090](../decisions/DEC-090.md)). With cooling running, 28 °C gives the warning tone only.
- It runs from the two alarm batteries, without the program. "Cooling lost" is the rooms unit's coil, warm for 8 minutes; the program reads it on line 823, `IN_ROOMS_COOLS`.
- **SAF-21 stays unmet:** nothing here keeps a room cool. **SAF-44 stays open** until the program speaks the same words.
- **Control program next:** cooling starts at 26.5 °C at the latest while people are aboard; today some modes wait for 27.3.
- **Weight +1.5 kg.** No thermostat is chosen; trials on real parts come next.
- Still to be copied to Kurt's computer.

## Home server: clean stop, forecast to the controllers, sleep and tow pages (2026-12-28)

- **Clean stop (DEC-086):** at the control program's word `server_rests` the phones get a message and Home Assistant ends by itself, 19 s of the 300 in simulation, history whole. When the word goes away the screens come back by themselves (28 s). SIMULATED with the real Home Assistant.
- **The forecast people type now reaches the controllers** through the gateway: three numbers inside fixed ranges. Before, no night could count as calm and the server would have run all night.
- **"May we sleep here tonight?"** asks for the steps at both doors, voltage, children in the high bed, engines near by, last night's low; it refuses with the knob on Away, Arrival or Maintenance, on a hot day, and drops the forecast at 9 in the morning. **New: a forecast that the house itself has proved wrong stays out until a new one is typed,** also after the wind has dropped or the day has cooled. **"May we tow today?"** checks the least hitch weight. As delivered both still say No, for 28 unsettled points of the handbook.
- **Four separate readers, 42 findings,** worked in; the mends of the last four are read by their author only. Long run on the final files: 61 of 61 pass.
- **New on 2026-12-29:** the list "What to do now" follows the handbook's water rules: dosing can stays shut, no garden loop is filled, no shower, dirty tanks only with the shore plug out, rear steps out of use, leaving comes before draining. A separate reader's 10 findings are mended, read by their author only. **The panel by the door still says some of the old words;** the control program changes them in its round 9. Long run: 61 of 61 pass.
- **Unproven:** a real server computer, its real time to stop, phones, people using 20 to 24 boxes in the evening, a heavy house weighed without its hitch.
- **Files:** `software/server/`, `software/network/gate.py`, `sim/server/`, `reports/gate-5/home-server.md`, `may-we.md`. **Next:** join the control program's round 8 (new alarm texts), then one more long run; people try the pages.

## Ten branches joined, shared numbers revision 31 (2026-12-28)

- **In:** shell's open points (DEC-083), climate's leak page and flush air slots (DEC-088), garden, stops for the folded steps (DEC-084), plumbing's second round (DEC-080), wiring's contact at 75% (DEC-082), home server (DEC-086), food check, household list, owner's pages. **All of it is on paper, nobody sleeps aboard or tows yet.**
- **Weight: 5,739 kg in the middle, 69 over 5,670; the likely weights add up to 5,650, 20 under.** 9 of 10 draws lie between 5,477 and 6,006; 33% under the limit, 14% through the departure check. 11.8 kg came in, most of it for the folded steps' stops and shell's plates ([line by line](gate-1/gooseneck-weight.md)). **Hitch 1,167 kg at 5,670, 11 less,** because the crates ride behind the folded steps; about 70 kg stand in the last metre at the rear wall, 134 allowed. Truck 1,945 kg, 97 to spare. CALCULATED from mostly ASSUMED weights.
- **Failure table: 148 rows, 81 can alone hurt somebody or stop something needed; 11 of them only stop the tap water.** New: ice at the fresh-air outlet (FM-C39), which can fall on somebody or hold a window shut in deep frost, and the second way of the heater's drain (FM-W53). 74 protections, 48 without a part. SYS-006 stays unmet.
- **75 real tests:** PT-75 is new, windows and ladders beside that outlet after three nights at -20 °C. Until it has passed neither window on that wall counts as a sure way out in frost (SAF-40).
- **Household power renewed:** relays draw 74 W, so outside power is needed on 187 to 272 days a year without a garden (SIMULATED), where 129 to 203 stood; 182 to 278 since the third pair of panels is fixed on half A (section above). The food runs still use the older list.
- **Unmet and open:** a stop for the crates and the size of every strap in the aisle, so nobody drives with steps or crates there, and crates stay at home (SAF-08); who opens the steps' pins while two people hold 55 kg, so no flight is taken off until a trial; a place for the front handrail's posts and the foot panels; axle hangers.
- **Merged** as pull request 124. The newer state stands in the section on revision 32.

## Food without a hookup, compared (2026-12-29)

- **Result, CALCULATED and SIMULATED from ASSUMED yields and loads, mean of five cities, g a day:** six roof panels with all power savings **8** (today 1), one lit shelf of pea shoots 17, with leaves by daylight 28; four ground boards **71**, eight 145; post from November to February and four boards **156**; post all year 202 or 343.
- **The house alone, all savings built, still needs outside power on 148 to 215 days a year.** No way compared ends the hookup.
- **Recommended to the owner, design unchanged:** grow on a post, one shelf of shoots away from it, and solve the four ground boards next. Any ground panel stays unconnected until then; first open point is 30 V or 15 V on wet grass, in writing from an electrician.
- **Weight:** four boards 42 kg less than the panels carried now, eight 51 more (about 30 over 5,670 on the likely sum).
- **Unproven:** all yields, the savings' circuits, the boards. One separate reader, nine findings; the first version had salad on the climbing wall, where there is no soil. The new count was read by its author only.
- **Files:** `reports/gate-1/food-without-a-hookup.md`, `garden/own_power_food.py`, `tests/test_own_power_food.py`. Still to be copied to Kurt's computer. **Decided by the owner on 28 December (Pacific time): solar panels on the roof only, the house movable at once.** Ground panels are out, the eight loose ones included: about 117 kg off the house, middle 5,619, 51 under (CALCULATED); list on the page. **Next:** shared numbers take them out and run the weight again; what else needs setting up before a move is listed.

## Food on the renewed household list (2026-12-28)

- **Result, CALCULATED from ASSUMED yields and loads, mean of five cities, g a day:** hookup that carries the whole house **343** (part garden **202**) for about 8,200 (4,350) kWh a year. With only 12 / 4 / 0 kWh a day set aside for the garden: **202 / 160 / 0** for 5,300 / 3,560 / 2,490 kWh. **With six roof panels and no hookup there is practically no food from the garden.**
- **Replaces** 343 / 205 / 32 and 316 / 198 / 32 of 25 December and the closing check's 282 / 173 / 12.
- **Why:** the house itself takes 15.2 kWh a day on a post and 12.8 otherwise, garden pumps and dosing machine included; the food model had 7.9.
- **Relays at 37 W less:** no more food where the post carries all, 350 kWh a year less; +13 g with 12 kWh set aside, +2 with 4 or none.
- **Unmet:** Minneapolis holds the humidity band 92.7% of the hours, 95 asked; lamps at 80% mend it for about 18 g there.
- **How sure:** losses are counted a little twice and rooms a little too cool for the drying, so A with 12 kWh may be 10 to 15 g better. A separate reader traced the list: it counts once. **Files:** `garden/new_household_food.py`, last section of `reports/gate-2/plan-5-food.md`, `reports/gate-1/food-choices.md`.
- **Next:** shared numbers take the figures; real yields wait for the grow trial, the relays' and converters' draw for a measurement; the highest hourly draw on a 30 A post with the full garden is still to be checked.

## Household list renewed, off-grid days counted again (2026-12-28)

- **Replaces the off-grid table of 25 December for quoting** (`reports/gate-2/household-power.md`, `electronics/household/`). SIMULATED from a list that is mostly ASSUMED.
- **Newer days stand under "Wiring with solar panels on the roof only". Without a garden, no hookup, 23.6 kWh, six roof panels:** outside power needed on 187 days a year in Denver, 272 Minneapolis, 252 Seattle, 250 Phoenix, 269 Atlanta (was 129, 197, 203, 174, 187). With the garden's pumps, dosing machine and fan 208 to 293.
- **Why:** relays 74 W day and night where the table had 12, then the converters' draw at rest and a fuller list.
- **4 kWh a day from outside:** 118, 165, 163, 86, 109 days still short. **Hookup:** 2,800 to 4,550 kWh a year from the post without a garden.
- **Wins most without new panels:** relays at half their draw 21 to 40 days, shorter showers 15 to 31, converters that rest at 5 W 6 to 19. Eight ground boards 98 to 206, forbidden for now.
- **Next:** food model runs once on the new list; wiring looks at relay coils and reads one converter at rest; shared numbers take the list.
- Separate reader: twelve findings, worked in; mends read by the author only. Still to be copied to Kurt's computer.

## Nine branches joined, shared numbers revision 30 (2026-12-28)

- **In:** small places of floor plan 5 (DEC-084), legal page, 74 real tests brought up to date, plumbing (DEC-080), wiring (DEC-082), the leak at the rear wall (DEC-088), connection sheets, the garden tank's second stand (DEC-079), owner's guides. Each has its section below. **All of it is on paper, nobody sleeps aboard or tows yet.**
- **Weight: 5,727 kg in the middle, 57 over 5,670; the likely weights add up to 5,638, 32 under.** 9 of 10 draws lie between 5,465 and 5,993; 36% under the limit, 16% through the departure check. Table and stools ride in the truck, which pays for everything that came in ([line by line](gate-1/gooseneck-weight.md)). Hitch 1,178 kg at 5,670. Truck 1,945 kg, 97 to spare, its rear axle about 4,050 lb of our 4,100. CALCULATED from mostly ASSUMED weights.
- **Two disagreements settled at the stricter value:** on the road at most 4 L stay in the drinking tank, 3 in the front and 2 in the rear dirty tank (SAF-05, SAF-48); drains leave 7.7, 4.7 and 2.6 today, so it is unmet. With cooling lost and any room at 28 °C or more everybody leaves at once (SAF-21), because 30 °C comes about 15 minutes later. The control program follows both since its eighth round.
- **Failure table: 146 rows, 80 can alone hurt somebody or stop something needed; 11 of them only stop the tap water.** Newest: the garden tank's top-up valve and high float (FM-W51, W52); a stuck flap in the heater's drain counts as able to hurt alone (W48). **74 protections, 48 without a part.** SYS-006 stays unmet.
- **Alarm tests after a move take almost 4 hours:** nineteen devices, of which the test program knows sixteen. The strict rule stays, every device before the first night. A shorter round with one shared listening time stands in SAF-45 with nine conditions, out of force until they are drawn, programmed and judged by a fire engineer.
- **Read by a fresh separate reader:** weights added up again and right; 19 findings, all worked in or named. The worst: an owner's yearly test that would have opened boxes with live wires (P-76, now an electrician's work); 40% battery left only 25 to 75 minutes where the rule allowed 2 hours (SAF-22, now "at once"); three different figures for one gas leak side by side; the acid can 0.32 m from a floor battery (SAF-39). These mends are read by their author only.
- **Unmet and open:** battery gas ends 1.33 m from the rear tank's roof vent; dosing machine partly over the floor batteries (SAF-39); axle hangers wait for their redesign, so no axle is hung.
- **Merged** as pull request 123. The newer state stands in the section above.

## Connection sheets, brought up to main (2026-12-28)

- **What changed:** `interfaces/` follows main c2ab1f71 (decisions up to DEC-078). Start with [who answers what](../interfaces/owed.md); where each point stands: [disagreements-status.md](../interfaces/disagreements-status.md). **15 of 55 newer and 12 of 61 older disagreements are open.**
- **New:** the sway study asks for emptier tanks on the road (4, 3 and 2 L) than SAF-05, SAF-48 and the READY lamp (N-55). The smaller numbers are the rule since revision 30.
- **Corrected:** the cold night sums used a larger battery than the one aboard. At -15 °C with one half carrying all, an aged battery gives about 1.5 hours, less than the 2 hours for leaving: everybody leaves at the first sound (ICD-13, CALCULATED).
- **Also open, found by the separate reader:** the program and the drawn green lamps fall short of the 90% that SYS-006 asks at bedtime (N-48); card 3, SAF-21 and the program give different limits for heat (N-32, N-46). The rules now hold the stricter ones; the program follows.
- **Settled:** card 4 and ICD-13 name the same marks (N-49); 29 mm between battery and guard are accepted, to be measured with the batteries hung (ICD-14, CALCULATED).
- **Review:** one separate reader, 20 findings, worked in, corrections still to be read again; battery gas left out.
- **Unproven:** everything here is on paper. 30 of 59 loads have a gap. The fixing points are still to be read against house draft 12. Left out: branches that were unmerged on 2026-12-28.

## The dosing machine is held to floor and wall (2026-12-28)

- **Found by the owner in the web demo:** the parked machine hung 175 mm over the floor. Its platform was a line in the weight list and never drawn; the clash check cannot see a part that touches nothing.
- **New holder that stays on, road and parked (DEC-089):** four arms under the wheels' plates, eight tongues in the machine's base tubes, two bars, two wall shoes, two legs, every screw, plate and bush. 143 pieces, 18.2 kg with leak tray, rails and the drain valve's bracket, 20 in the weight list. The machine is unchanged; screen, stop and door stay free.
- **Loads of SAF-08 with any one fixing open, factor 1.5:** every part under its limit, the hardest at 88% (leg's plate at a knee screw). SIMULATED with book values, nothing built.
- **New check:** `cad/route/dosing_hold_fit.py` follows the pieces from the machine to floor and wall and stops when one hangs in the air. No overlaps in a copy of draft 12.
- **Read four times by a separate reader:** all worked in or named in the report.
- **Leak tray starts at y 257, not 75:** the wheel cover fills the rest; a strip leads drops into the tray, glued only, as the shell asks; a bead round the cover's other edges is agreed, not drawn.
- **Leak protection:** second hoses round both ends of the drain with a boot over the machine's outlet, polyethylene sheet in the tray, room for a leak tape. Wiring draws its circuit, with a branch into the trough of 2.7 L under the drain's coupling (`cad/route/garden_pipes.yaml`, 0.3 kg in place of a drip cup). **No acid aboard before tape, hoses and boot are in and tried.**
- **Shell's yes** (gate3/shell-open-points, section 4c): 1.6 kN a wall screw, 3.4 kN a foot, 2.9 kN a floor screw; used 91, 90 and 86%. Needs the 6 mm floor plate from that branch, and an aluminium strip 80 x 1.5 mm under each wheel when the machine rolls over the wheel cover.
- **Unproven:** the machine's own frame on the road, long life and shaking, pull test of the shell's inserts. SAF-08 stays unmet.
- **Next:** the next whole-house drawing takes in `models/dosing_hold.py` and calls `dosing_hold.work` after `shell_points.work`; the web demo follows the drawing.
- **Files:** `reports/gate-3/dosing-hold.md`, `cad/route/dosing_hold.yaml`, `sim/dosing-hold/`. DEC-089 is taken.
- Still to be copied to the main folder on Kurt's computer.


## Ten failure rows for hot water, drains and the rear boxes (2026-12-28)

- **Failure table then: 140 rows, 77 of them can alone hurt somebody or stop something needed; SYS-006 stays unmet** (`reports/gate-3/failure-analysis.md`). New: hot water that waits for cold (FM-W39 to W42), the rooms unit's drain flap (W43), the rear tank's overflow and vent (W44, W47), vessels without gas (W45), loose metal at the frost valves (W46).
- **The one that can hurt alone (FM-P35):** each box over the rear door has a lockable switch. Lock one, forget the other, and the lower tray and the relay KYR stay live; KYR has only a fuse ahead of it. Labels and "lock both, then test" are the measure on paper; an electrician judges it.
- **PS-102 (FM-W39) has one change-over contact:** stuck on "cold is there" it leaves the cold taps dry too. Wiring is asked for a second contact, and for relays with forcibly guided contacts (KHW, KZS).
- **Five protections with a test:** P-72 to P-76. The list then held 72, 46 without a part; its monthly round grows to about 101 minutes, ASSUMED, still far over the goal of 15.
- **Water board PT-08** now holds the hot draw from rest with the faults bridged one at a time, PT-64 the same at the real taps, PT-61 the spray on the front frost box. Hot water stays forbidden until it has passed (SAF-18).
- **Next:** wiring looks at KYR's place ahead of the 5 mA switches; plumbing draws a cleaning cap for the overflow's flap, which can be neither reached nor flushed as drawn; the vent of the rear tank waits for its redesign.
- **Read by a fresh separate reader:** 15 findings on these rows and on the mends after pull request 121, worked in or named here; the weights of revision 29 add up. The new mends are read by their author only.
- **Next free numbers:** see the first section.
- Still to be copied to Kurt's computer.


## Owner's handbook follows everything merged by 2026-12-27 (2026-12-28)

- **Five new pages, 44 in all:** hanging the steps at both doors, taking them off, living with them, testing an alarm, the water of an eye rinse. Hot water is forbidden on every page that names it, until the trial at the tap. No tap while the water lamp is kept dark, until the reset. One climate unit out has its own lines on card 3.
- **Moving-day clock 40 minutes longer:** the steps have minutes of their own (ASSUMED). 100 miles with two people: ready at about 18:15, 23:05 if every step is slow. Arrive 6 hours before sunset. **The alarm tests come on top, 3 hours or more:** requirements has to say whether one listening time may cover several alarms.
- **Packing page follows DEC-084 and DEC-092 (2026-12-29):** 517 kg, rack 74.2 of 75 kg, at least 4,160 lb left on the truck's rear axle, heights provisional until measured on a real truck; new picture `sim/loading/truck-with-steps.svg`.
- **Ground panels are out of the owner's pages (DEC-093, 2026-12-29):** the evening before a move takes 2 hours 10 in place of 2 hours 50, one person's set-up 3.2 hours in place of 3.6, pack-down 3.0 in place of 3.4, all ASSUMED; the moving day itself stays as it was. Both crates always ride along, even empty, because they carry the rear handrail.
- **Living without a hookup, owner's guide 5 (2026-12-29):** its table held an older, kinder count. Now 182 to 278 days a year need outside power without a garden, 258 to 329 with the garden's machines (SIMULATED by wiring). Plugging in: house end first, hatch shut, post last; the dosing can: both plugs out first, back last.
- **Showers and dosing water in the owner's pages (2026-12-29):** nobody showers before both dirty tanks' roof vents are tried; the dosing machine's water is forbidden in every drain, so the machine stays off and no loop is filled; card 14 now covers sewer smell and gurgling drains; outside hoses only with the shore plug out.
- **Garden water in the owner's pages (2026-12-29):** forbidden in every drain (SAF-46), so a house with filled loops stays put; pages 2, 4, 9, 10, 11, 14, cards 4 and 14, guide 4 changed. Cleaning the dosing machine rests until plumbing has judged the tub's water (`reports/gate-4/owner-guides.md`).
- **Rear steps out of use in the owner's pages (2026-12-29):** the moved outdoor units stand where the landing rail and the stand need room. Until a new design has passed its trials nobody sleeps, cooks or plugs in; a sign for the glass door is worded on page 21 (`reports/gate-4/owner-guides.md`, last section). Open: a red bar that lifts off with one hand, the new steps themselves.
- **Bedtime on a post in the owner's pages (2026-12-29):** a battery half under 90% at 20:00 means leave then; the reading at 22:00 only confirms (SIMULATED, `sim/controls/evening_mark.py`, provisional). With the full garden few cold nights pass: Denver 57 of 207, Minneapolis 4 of 152, Seattle none of 259, as planned. **Cure (climate, `reports/gate-3/cold-evenings.md`, SIMULATED): showers over by 16:00, hob off by 19:30 (now on the winter page) and the post shared 14 and 10 A: 200, 118 and 211 nights at 22:00.** New too: what to move when the hitch is too light, the leak tape's plug, panels on the ground forbidden.
- **Steps at both doors, with the stand (2026-12-29):** pages 19 and 23 give the order the trial will test. Nobody takes a flight off or hangs one before that. A separate reader's 15 findings are worked in or listed; the mends are read by their author only. Open: the clock leaves out the stand's minutes, 95 off and 90 on by the interior's count (ASSUMED).
- **One separate reader, 30 findings worked in or passed on, before the packing page changed; a second reader found 12 more in the mends and the packing page, worked in; those last mends are read by their author only.** Everything is still to be tried.
- **Files:** `handbook/`, `sim/moving/`, `reports/gate-4/owner-guides.md` (last part: fifteen points for the owners of the designs), `reports/gate-4/moving-day.md`. Still to be copied to Kurt's computer.

## Floor plan 5: places for the small things, daylight (2026-12-28)

- **Every small thing left over has a place, no wall or big block moves ([the page](gate-2/plan-5-places.md), [DEC-084](../decisions/DEC-084.md)).** Laptops and filters from the shelf over the rear door go into the entrance cupboard, never charging there. The rinse bag hangs from a bar over the garden window, its water falls into a folding tub of 36 L. The bath gets a curtain with 496 cm² for the exchanger's air; **fire still has to agree to curtain and laptops.** The folded rear steps lie with their middle at y 1,202.5, 11 mm free on each side.
- **The front steps have a place in the truck on paper** (`sim/loading/front_steps.py`, 0 overlaps, tightest 4 mm), with the table; the loose parts have places, the cab's rack holds 74.2 of 75 kg. The ground boards are now lanes, 11.2 kg for both flights, in the truck. The glass door has a stay on paper, 90 and 150 degrees.
- **Storage counted anew for floor plan 5:** 118.6 kg of named things in the house, 130 booked; 94.4 in the truck. Every place is about nine tenths full.
- **Ground panels out of the floor plan (DEC-093):** 118 kg less in the plan's list, now 5,434 kg; trial drawing, clash and weight check pass (5,652 of 5,670 kg by the largest lists). Their place in the aisle stays empty until the way of the entry steps is chosen. Next for CAD: the stack of ground panels in `cad/route/equipment.yaml` and `models/equipment.py`.
- **Weight, for the shared numbers:** house 2.9 kg more, truck 39.8 more, hitch 13 to 15 less, line by line on the page. That is 9.9 less in the house than at 018b0330. The truck's rear axle reaches 4,059 to 4,115 lb without the ground panels' anchors; our buying rule is now 4,160, which the gas Ford F-350 meets on paper with 190 to spare, or misses by 5 if its published weight leaves the fuel out.
- **Added the same day:** leg pads back within first reach in the truck; two folding cans take the caught rinse water, garden agrees with conditions.
- **Bath window as a way out (SAF-40):** in frost the exchanger's damp air could have iced up its latches and ladder. The outlet moves to a flush slot at x 50 to 190, 1.0 m from them, 3.10 m from the intake. Shell says yes to the cuts; a frost trial decides.
- **Taking the steps off ([page](gate-2/steps-on-and-off.md), [DEC-092](../decisions/DEC-092.md)):** a stand on wheels with a hand winch takes all of the weight before a latch opens; no hand carries it, about 13 kg of push (CALCULATED). The separate reader refused a first version and accepted the second after mends; those are read by their author only. **The handbook's stop stays until a trial with a dummy has passed.**
- **Folded steps and crates on the road:** four stop bars, six hand-pulled straps, four loops, two belts, a foam mat. Shell has counted it, it holds on paper; SAF-08 unmet there until a pull test.
- **Read by one separate reader,** 11 findings, all worked in or named on the page; a second one read the later additions, 12 findings, worked in; the last mends are read by their author only.
- **Daylight, SIMULATED for plan 5:** 86% of daytime hours with 300 lux on three quarters of the room in Seattle, 89% in Denver.
- **Acid stays forbidden aboard (SAF-46)** until rinse, bar and tub have been tried and the chemicals owner has said where the caught water goes.
- **Next:** CAD draws the page's first table; shell, garden, chemicals, fire and trailer answer its last one; the loading plan's drawing and the owners' packing page follow the new load.


## Real tests and expert reviews brought up to date (2026-12-28)

- **73 real tests instead of 56 ([the list](gate-4/physical-tests.md)), in the order in which a mistake can kill:** starting a battery half, opening a gas valve, wind, entry steps, hot water, frost, acid, garden loops, then sleep and road. Each line is a ban that ends only when its tests have passed.
- **New, PT-57 to PT-73:** crush tube under a press, axle hanger on a load machine (waits for the redesign), entry steps under load and with people, start lock, frost valves on the bench and on a cold night, garden air flap, garden tank shaken, hot water at the tap, warm trays in real frost, eye rinse with bar and tub (DEC-084, still to be joined), 24 V supplies at night, garden water, a misplaced jack under the battery guard, the warm tray on a bench, the hob's lock after an alarm. **PT-47 is rewritten:** both units on the rear wall, trays with fans, electric boxes over the rear door.
- **On hold or gone:** the shower that uses its water again (PT-10), diesel (PT-37), dryer, closed box round the climate unit, mushrooms.
- **Corrected, because the old text was more daring than today's rules:** wind (out at 12 m/s measured or 15 forecast instead of 22), cold (3 °C rule, lines of card 4), acid on the road (forbidden for good).
- **Cost:** 44,480 to 129,760 dollars for the 44 tests with a price; 27 more have none, so the real total is far higher.
- **The seven question sheets** (`safety/reviews/`) stand on floor plan 5 now, with new questions on start lock, boxes over the rear door, hanger welds, steps, hot water, roof vent and meltwater.
- **Still ahead:** every test. Nobody was contacted and nothing bought. **A separate reader found 16 points,** all worked in; the worst: the load test of the steps was weaker than the rule, the start lock's known gap could have passed, and the finished house's tests had no safe order. These mends are read by their author only.
- **Next free test number:** see the first section. Still to be copied to Kurt's computer.

## Garden's 25 L feed tank: stand on two walls, second version (2026-12-28)

- **The tank hangs on the sun wall and the rear wall, nothing of its stand below z 872** ([the page](gate-3/garden-draft12.md), [DEC-079](../decisions/DEC-079.md)). It replaces the posts that stood before the drinking pump and touched its suction pipe. Joined with plumbing 44308753: `garden/feed_tank_fit.py` and `water/plumbing/ceiling_fit.py` **PASS, 0 overlaps,** against house draft 12.
- **One stop before a frost:** HV-106 empties the tank, the new HV-107 filter, lamp and feed line, a plug the pump. SAF-22 stays unmet until the cold trial.
- **Open:** plates inside both walls (shell, DEC-083); a second float, a 5 minute limit and HV-107's switch are drawn by wiring (gate3/wiring-last-points) and still to be joined; climate's yes to top-up valve and suction line beside the first leak fan is provisional, about 215% of the burnable limit on the lid with every fan off, SAF-25 unmet; hands, assembly, filled tank, cold and priming trials.
- **Rinse bar on the garden front's rail: yes,** 1.66 times to yield, 1.5 asked, by a straight line between two runs. **Rinse water:** own tub, then closed cans for a collection point (water's decision); two folding cans of 19 L, each used once and standing in the tub, still to be tried with thinned acid. Acid aboard stays forbidden (SAF-46).
- **Dosing machine's finished mount (gate3/machine-hold 609c2e44):** suits side wall 1, combs and can. **Open: its leak tray holds 5.4 L at 1°, a torn drain hose brings up to 26 at 7.5 L a minute.** Asked for: a leak tape that cuts the machine's 24 V and the drain valve, and a second hose round the drain's upper part (section 7).
- **Rack's rear frame:** wall bolts straight through the upright, x 3,117, z 690 and 2,335; upper plate from x 3,085, new lower plate 235 x 200 for shell, 0.66 and 0.74 of the allowed (section 6). In no list yet: lower plate 0.63 kg, sheet for the rinse cans 0.2.
- **Weight:** 3.68 kg in place of 3.86 for this line of the list, before shell's wall plates.
- One fresh separate reader, 15 points worked in or named; the mends are read by their author only. Still to be copied to Kurt's computer.

## Plumbing after the garden tank's move: vent, heater's drain, buttons (2026-12-28)

- **Rear dirty tank's roof vent (DEC-080):** new way up at x 4,394, y 104, clear of the garden's filter; ends at z 2,900, 0.97 m over the rear door and 3 m or more from every other door and window, 4.1 m level from the nearest air intake. **SAF-46 stays unmet:** the battery's gas mouth is 1.33 m away (2.3 asked round a flame), the power bay's hatch 2.6, and a 32 mm vent can close with frost.
- **Heater's drain:** pipe on paper to the frame's hole at x 65, y 1,690, then a hose to 2 m from every way out. **The heater stays empty until it is built and tried.**
- **Garden's 25 L tank taken over:** top-up branch at the rear corner, drains D5 and D8 out, frost steps in the drain list. **Draining takes 8.5 minutes in gloves with linked handles, 11.2 with slow hands, 10 asked, on paper: SAF-22 unmet.**
- **Places:** PS-101 with two contacts, a second cold pressure switch PS-104 beside PS-102, switches at HV-102 and DV-107, a hand-held box with FILL, RINSE 1, RINSE 2 under the third tread. All nine states with a dark water lamp are listed.
- **Asked by the shared numbers' reader:** a cleaning cap over the overflow's flap, gauge valves of all four vessels within reach. Two separate readers found eight points each, all mended or named; the last mends read by the author only. **Relief valves and heater drain share one sump with two ways out: a stuck flap outdoors sends the water into the front dirty tank, for which taps now rest at 75% of its grey side (2.3 days in place of 2.8). The front tank's vent joins the rear one under the ceiling. The heater stays empty until sump and flaps are built and tried.**
- **Weight:** 2.3 kg more, likely sum about 5,641 of 5,670.
- **Water treatment has fixings of its own (2026-12-29),** in place of the old plates where the dosing machine now stands: five plates of small size behind the inner skin in the rear corner, twelve M6, hardest pull 0.64 kN, 0.97 of shell's limit. On paper; 0 overlaps with garden tank and machine joined; a separate reader's points on the pressure tank mended. Shell says yes with the rear bolts at x 4,600 at most. **The plates have to be ordered with the panels.** `water/plumbing/bay_holder.py`.
- **Garden and dosing water out of every drain (2026-12-29),** [page](gate-3/garden-water-out.md): it can set free and push out hydrogen sulfide, on paper up to 2,200 ppm in the tank, 46 in a bath with the vent blocked. **Forbidden now (SAF-46).** Proposed: one own way through the sun wall at x 1,586, z 392, to the place's sewer, also for the dosing machine's can by hand pump; +3.65 kg, 15 minutes for 84 L. Read by two separate readers. **To be built and tried first.**
- **Files:** `reports/gate-3/plumbing-open-points.md`, `water/plumbing/`. **Next:** CAD, garden's stand joined in the 3D check, shell looks at the roof hole. Still to be copied to Kurt's computer.

## Wiring: last open points (2026-12-28)

- **The 26 alarm wires that each stop both climate units become twin wires** ([the page](gate-3/wiring-last-points.md), [DEC-082](../decisions/DEC-082.md)): one loose wire in them changes nothing, a dead fuse or coil still stops both. SAF-21 and SAF-22 stay unmet.
- **Converter and battery box at rest: 28 W on a careful count, 32 is the most.** 95% at bedtime stays on paper; two readings before the first night on battery, over 32 W it becomes 97%.
- **Starting a battery half stays forbidden.** No way to prove the box open was found without the maker's own contact; two helper contacts on the box's contactor become a condition for buying it.
- **Every device has a place** (`electronics/power/bay.yaml`); the power bay is full. The second outdoor thermostat moves under the raised front part.
- **A second cold pressure switch, PS-104:** one stuck switch leaves the cold taps running by day and opens no hot valve without cold. Hot water stays forbidden.
- **One bar over both lockable switches at the rear wall,** for work on units and trays (mock-up planned); inside the boxes the feeds stay live; a stuck KHW, KZS or PS-101 shows by lights.
- **The garden's 25 L tank** gets a five-minute limit and a high float that shuts the whole house's water.
- **Taps rest at 75% of the front dirty tank's grey side,** by wire; the tape in the heater's sump is in the leak chain.
- **Weight +1.95 kg,** likely sum 5,641 of 5,670, middle 5,727.9. The tray cables stand in revision 29 already.
- Still to be copied to Kurt's computer.

## Climate: refrigerant leak at the rear wall, what paper can settle (2026-12-28)

- **SAF-25 stays unmet.** With every fan off a one-minute leak gives 375% of the burnable limit at a face under the rooms' unit and 141 in the middle at the drinking pump, 16 allowed by the stricter breathing limit (CALCULATED, [the page](gate-3/rear-wall-leak.md), [DEC-088](../decisions/DEC-088.md)).
- **Rules that count now:** the place under the unit is for short service only, unit off, gas fans seen running; no flame within 3 m at least of the outdoor units, landing included, engines 10 m from the house; at a gas alarm out by the front door or a bed window, because both leak trays reach over the rear doorway.
- **Shut-off valves outdoors: settled 2026-12-29, none of our own (first section).** What they would have done: After a regular stop pump and lamp then stay at roughly 6 to 12% with every fan off, the face at 35 to 67; little help after a power cut or alarm, none in a fast leak while the unit runs. SAF-25 stays unmet with them too. About 2 kg, maker and technician first.
- **Gas fans:** run at refrigerant alone, stop at smoke, battery gas, unknown gas or carbon monoxide, also when both sound; the units' own fans stop with their compressors. New trial before any gas valve is opened: each of those detectors held in the real gas has to stay silent.
- **Rear tank's vent keeps 4.61 and 4.14 m from the two holes that draw air in, 3.05 asked;** the front tank's vent joins it. The exchanger's outlet becomes a slot at the sun wall's front end, 3.105 m from the intake as a string over the roof (3 asked, the maker 3.048). **Climate and shell agree with the larger slots for drawing; with the ducts interior fitted 45 L/s need 132 of the 181 Pa there are, about 167 with dirty filters, on paper; the bench decides, 40 L/s or more is accepted (Minneapolis then misses its 95% of hours by 0.2 at even light); and SAF-40 stays unmet until a frost trial at the bath and bed window** (`sim/moisture/outlet_slots.py`).
- **New weak point: if one gas fan of four gets the whole one-minute leak, its stream reaches 86% of the burnable limit on average, 118 in the middle, fans running.** The older 33 to 47% count on an even share. The gas test now lets gas out over each fan in turn. The yes to the garden tank's stand is for drawing only.
- **Minneapolis:** garden lamps at 80% there bring 95.3% of the hours, 95 asked (SIMULATED, run again), for about 18 g of food a day.
- One fresh separate reader, twelve findings worked in; the mends are read by their author only. Next: heavy-gas test PT-47. Still to be copied to Kurt's computer.

## Shell: open points after house draft 12 (2026-12-28, DEC-083)

- **Eight openings for pipes hold with a glued sleeve each:** heater's drain (67/1,690, cut 50) and its second way (440/1,667), one slot of 92 x 42 for the front tank's two vents (x 540 and 590, y 1,590), both holes of the rear tank's overflow (cut 42), rooms unit's drain, frost drains, the tank's vent through the roof (4,376/104). Roof panel 4 may begin at y 160. The trailer agrees by the frame's file; at 4,330/180 only the 32 mm pipe goes on below the floor, beside the rear leg. SIMULATED on cells of 100 mm, holes by hand.
- **Outdoor units:** posts with walls of 3 mm stay under yield in the 45 m/s storm with one post open (199 of about 205 MPa). Stronger foam behind two wall bolts: about 0.8 of our limit, 1.02 before. **A small spot beside the stubs' welds reaches 114 MPa on the road, 105 is yield; the shaker test PT-55 judges it.**
- **UNMET: the units' own feet, on the road and in a storm while parked.** Travelling with mounted units stays forbidden until one unit has passed a trial, and nobody stays within 3 m of them once 15 m/s are forecast. Straps over the lid were tried on paper and left.
- **Fixings:** plates for the garden's tank (CAD waits for garden's 3D check), the bar of the rinse bag, rail B with the rack, both with a block of stronger foam over the garden window. Cupboard FP-14 with 40 kg: bolts to x 1,335 and 1,535. Load rings FP-59 to x 2,440 and 3,884, y 1,090 and 1,420; two more for the crates at x 4,575. The steps' stop bars hold there (2.40 of 4.05 kN, straps tightened to 0.7 kN at most). Air exchanger's cuts: sun x 50 to 190, z 1,980 to 2,250; far x 90 to 310, z 2,215 to 2,395.
- **Steps and crates in the aisle hold on paper** as interior ties them down (page, section 4d): 2.7 of 4.05 kN on the hardest ring, 1.8 with all loads together at 60%. **SAF-08 stays UNMET there until a pull test.**
- **Garden rack's rear bolts and the dosing machine's mount hold in wall and floor** (DEC-089, page section 4c): wall plates cut to 340 high, rear floor plate 6 mm. At most 0.9 of our limit, SIMULATED; pull test planned.
- **Glass door's stay:** its eye holds with two through-bolts and a plate 240 x 160 x 6 in the wall (0.92 of our limit, eye at y 420). **A third strap over crates and steps** keeps both down when one is lost; without it the floor would be over our limit where they land (page, section 4e).
- **Water treatment's five wall plates: yes,** rear bolts at x 4,600 (section 4). **Outdoor units 60 toward the sun side: yes,** uprights at y 1,655 and 2,109 (section 4f).
- **House without ground panels in wind:** on its own legs wet 10 stands, **dry falls from 13.5 to 13 in deep cold;** six straps at 15 stand (section 4g).
- **Folding steps that turn over into the house:** the floor alone fails under their pivots. Hidden beams 80 wide, glued struts to the frame and blocks of stronger foam hold on paper, 0.97 and 0.94 of our limit, about 10 kg (section 4i, third drawing, read by its author only). **Open: arms of the trailer in line, pedestal 50 inward, a separate reader.** Garden's outlet, front leaf's stay and the indoor units' strips hold (4i to 4k). SAF-08 and both load tests stay unmet. **Next tasks in order: section 9 of the page.**
- **Weight: 6.1 kg in,** line by line in [the page](gate-3/shell-open-points.md); the garden floor's 26.9 kg are booked already.
- **Next:** CAD, fixing list, shared numbers. Pull test PT-56 with the foam block. SAF-08 stays unmet. Still to be copied to Kurt's computer.

## Axle hangers get knee braces against sideways shake (2026-12-28)

- **What a reader found:** the long-life sums had left out the shake from side to side. With it welded plates of 10 mm alone stand at 1.4 of their life limit in front and 2.6 at the rear.
- **Cure, free to draw but for one notch in the battery's fire floor:** two short knees per axle, all hanger plates 10 mm, both axle tubes with 9.5 mm walls, rail's web plates at the axles 16 mm. Hardest place 0.92 as welded, 0.73 with ground edges; beside the rear bolts 0.86; rail's web 0.81, 0.90 with the floor's glue gone; riser's foot 0.86 to 0.92. SIMULATED and CALCULATED from ASSUMED sections, at 0.20 g up and down and 0.04 sideways, three road lives in the limit.
- **Unproven:** both shakes until a logger rides along; the place beside the rear bolts goes over 1 (1.11) if they press only over their washers and the sideways shake is a quarter higher; the Eurocode's extra 1.35 on top of the three lives is missed at the rear (1.30); the rest of the frame under sideways shake. SAF-06 stays unmet, **R2 keeps its STOP** until drawing, shaker test and an axle maker's word.
- **Weight: 17 kg more.** Likely sum 5,656 of 5,670 kg, 14 under; middle 5,743, 73 over; hitch 1,173 kg at the likely sum. CALCULATED on a private copy; the shared numbers still have to take it over: chassis 1,567 / 1,691 / 1,831 in `sim/weight/chosen/items.yaml`, 17 more in `params/th01.yaml`.
- **Floor holes:** 67/1,690, 4,330/500 and 4,330/180 are free from the frame's side. The rear leg now has a fixed space, `legs` in `chassis/frame-v1.yaml`.
- **Files:** [page](gate-2/axle-hangers.md), `sim/gooseneck/axle_hanger.*`, `hanger_bolts.*`, `rail_local.py`, `chassis/frame-v1.yaml`, DEC-074. **Next:** the crash run of the rear guard's crush tube.

## Shared numbers, revision 29: hot water, drains, garden, climate, entry steps, hangers (2026-12-27)

- **WAITING FOR A REDESIGN, so nobody draws or builds from them:** the **axle hangers** (DEC-074), the **stand and filter of the garden's 25 L feed tank** (DEC-076; second version of 2026-12-28 above) and the **roof vent of the rear dirty tank** (SAF-46). What fails:
  - **Hangers:** long life at the bolts to the rail 1.02 of the limit, 1.37 with the code's factor of 1.35; SAF-06 stays unmet. The sum before left out the wheel's straight push. CALCULATED.
  - **Garden stand:** `garden/feed_tank_fit.py` on the joined design: **FAIL, 3 overlaps.** Its front post touches the drinking pump's suction pipe and stands before the pump and the rooms unit's funnel; its filter and air inlet stand in the roof vent. Frost steps for this tank and room for its drain are open too.
  - **Vent:** the way of DEC-074's first state is withdrawn, water would have come up beside the rear door. Plumbing's overflow, holes at 4,330/500 and 4,330/180, waits for a look by trailer and shell.
- **Build step R2 has a STOP:** no axle is hung until it is redrawn. The CAD still shows the old hanger with its notch and the thinner axle tube.
- **Weight then (newer: revision 30 above): 5,726 kg in the middle, 56 over 5,670; the likely weights add up to 5,639, 31 under.** 9 of 10 draws lie between 5,464 and 5,992; 36% under the limit, 16% through the departure check. The room comes from 47 kg of frame parts that were booked and neither drawn nor counted on; stronger hangers may take some back. Hitch 1,178 kg at 5,670. Truck 1,945 kg, 96 to spare; its rear axle takes about 4,050 lb of our 4,100. CALCULATED from mostly ASSUMED weights.
- **Tank vents (DEC-078):** within 3 m of a door or window a roof vent counts when it ends 0.92 m (3 ft) above the opening, as the US model code asks; air intakes keep the 3 m. SAF-46 stays unmet.
- **Handbook:** card 7 now says "no tap until the reset, then run each tap for a minute" after a gas, smoke or carbon monoxide alarm or a loss of both halves; card 4 names the lamp for too cold outside.
- **Read by a fresh separate reader:** the wiring of the hot valves held in 1,958 single faults tried in a running draw, the cold night alarm's 3 °C change is right, the earlier readers' points are mended but for those above. The mends made after this reader are read by their author only.
- **Next:** hangers (trailer), garden stand with plumbing, both overflow holes (trailer, shell); the failure rows asked by wiring and plumbing are in, see above.
- **Next free numbers:** see the first section.

## Legal page: lamps, tank vent, handrail, five points of floor plan 5 (2026-12-28)

- **Every lamp drawn stands at an allowed height; two red reflectors facing the rear are missing,** and the white strips at the upper rear corners need 75 mm to the clearance lamps ([the page](gate-3/legal-page-finish.md)). **The folded battery gas pipes hide the middle three rear lamps from below.** CAD has to change all three.
- **Sources found:** 3 ft above doors and windows for a tank vent (DEC-078), 864 to 965 mm for the handrail (DEC-073). Proposed for the vent's redesign: end at z 2,900 or more in place of 2,860. Draft 12 still draws the handrail at 851; 869 counts.
- **Five points of floor plan 5:** dryer gone, the order "gas fans on or off" is written, provisional; the person under the rooms unit, the landing at the rear door and the garden front's rear post keep parts to draw or test. SAF-25, SAF-40 and SAF-46 stay unmet.
- **Entry steps, new:** about 171 mm stand open between the treads and more below the rails, 102 at most in house rules: a small child can slip through. Boards and nets are to be drawn (trailer).
- One separate reader, nine findings, worked in; the mends are read by their author only.
- **Next:** CAD draws reflectors, strips, lamps clear of the pipes, handrail and coupling cover. Everything else on the legal side needs people. Still to be copied to Kurt's computer.

## Axle hangers: long life misses on paper; lighter frame, two floor holes (2026-12-27)

- **The clamp round the axle tube is withdrawn (DEC-074):** on a real tube with round corners tight bolts bend the tube to its yield and lose their pull.
- **New: plates welded all round the tube by the axle's maker,** weld edges ground and coated, tube wall 9.5 instead of 6.4 mm. Life on paper **1.02 of the limit at the bolts to the rail (hand sum, 0.96 until a fresh reader found a load missing)** and 0.79 beside the weld, 1.03 without grinding. **With the code's extra factor for cracks that endanger people 1.37 and 1.07.** A redesign comes first. A shaker test of a real hanger and an axle maker's word decide; nobody has been asked.
- **Weight, for the shared numbers:** hangers and thicker tubes 101 kg, 97 before; 47 kg out of the frame's list, 42 of them for parts that neither drawing nor strength sum has. The sum stands above, revision 29.
- **Heater's drains:** floor hole at house x 65, y 1,690. Every beam stays whole. The rear tank's vent of this section's first state is withdrawn, see above.
- **Files:** `reports/gate-2/axle-hangers.md`, `sim/gooseneck/axle_hanger.*`, `light_parts.*`, `chassis/frame-v1.yaml`. **Next:** redesign of the hangers.

## Steps at both doors and frame: open points (2026-12-26)

- **Done on paper (DEC-073):** the landing plate has a handrail of its own, 919 mm over the plate, on a steel beam through both holders; both sets ride in the truck. The stair's rail stands 869 mm over the treads' front edges, 864 to 965 asked in US houses. Two people squeezed onto one side of the lowest tread: 2.9 to breaking, 2.5 asked, with aluminium bars glued into the links. Folded steps get 52 mm of room once they lie 25 mm nearer to the low shelves. Battery's cross tubes sit 8 mm lower in the frame's data.
- **Long life of the axle hangers failed by hand here, 0.25 of what is asked;** DEC-074 above replaces them.
- **Rear guard, 350 kN:** the bar as drawn holds 0.67 of it. Same box in 700 steel with two crush tubes holds it by hand **on one condition: a tube starts to fold at 215 kN or less, a plain one may need 380.** Press test and crash simulation next.
- **Weight, for the shared numbers:** steps in the house 3.2 kg more, clamps and guard 9.1 more: counted in revision 29 above. Truck 17.6 more.
- **Open:** the door leaf's stay, a net below the landing's rail, pull test of the glued links, a second program's look at the landing's rail, everything that needs a real sample. **The rear door stays outside the count of ways out.** A fresh reader found 14 points and, at a second look, seven more; all mended or named, the last seven read by their author only.
- **Files:** `reports/gate-2/door-steps.md`, `reports/gate-2/frame-v1-1.md`, `sim/door-steps/`, `sim/gooseneck/guard_and_clamps.*`, `chassis/frame-v1.yaml`. **Next:** CAD, shared numbers, owner's guides.

## Climate after house draft 12, second state: joints, drain, garden's tank, floor gap (2026-12-27)

- **Refrigerant joints: DEC-035 holds. Whatever can be unscrewed stays outdoors** ([the page](gate-3/climate-draft12.md), [DEC-075](../decisions/DEC-075.md)). Garden pair: screwed outdoors behind the wall. Rooms pair: pressed, permanent joint indoors over its leak tray. **Open until a certified technician and the units' maker agree.** Soft copper cut to length, bent by tool to 24 and 14 mm, the garden's coil becomes one long loop; the new ways clear 2,058 parts of the 3D model, 0 overlaps.
- **Upper tray's drain near the rear steps:** as drawn its lower end freezes with the outdoor air, and this page's first state left its top cold (-2.6 °C). Now warm along its whole length: lower end to -11.4 °C (-8.0 in strong wind), top to -9.7 (-5.7 in strong wind), longer than the trays themselves (-8.4, -3.0), CALCULATED. SAF-22 stays unmet until the cold test.
- **Yes with conditions to the electric boxes over the rear door,** and provisionally to **the garden's 25 L tank 257 mm under a leak fan:** 47% of the burnable limit there in place of 41, 67% with one fan dead, about 250% on its lid with all dead (pump, lamp and valve are off then, wired to the machines-that-spark contacts). The gas test decides, tank in place.
- **The gas valves stay shut and no gas is added until every condition of step C5 is met: heavy-gas test passed, SAF-25 accepted in writing (today unmet), second high-voltage test, every alarm and protection tried, gas fans at both units running with the space round them free, wired alarm working.** SAF-25 stays unmet.
- **Garden's floor gap: closed along its whole length;** the tray's front angle rises to 130 mm.
- **Units' feet:** low nut holds (12.8 kN against 9.4), glue and a split pin lock it; the clamping force is measured at PT-55.
- **Rooms unit's funnel can be cleared from indoors beside a live frame, on paper:** unit off, gas fans running, flap at most 82 mm tall with 3 to spare; an electrician has to agree, a mock-up decides.
- **Weight 0.78 kg less,** counted in revision 29 above.
- Four fresh readers; the last found geometry, sums and weight right and three texts to mend, mended since. Next: wiring mends its points on this commit, then CAD draws `cad/route/climate_draft12.yaml`. Still to be copied to Kurt's computer.

## Garden after house draft 12: feed tank, floor tray, trays, weight (2026-12-27)

- **Proposed: the 25 L feed tank leaves the stairs for the rear corner on the sun side,** above the water pumps, beside the dosing machine, on a stand of its own ([the page](gate-3/garden-draft12.md), [DEC-076](../decisions/DEC-076.md)). Mixer and coil get their place; 459 mm stay to the rear door's opening, 508 on the stairs; the leaf tank's fill limits hold. **Conditions:** climate agrees to the lid 257 mm under a leak fan, pump, lamp and valve go off with the machines that spark, a hand's reach is tried on a mock-up. SAF-25 stays unmet.
- **Floor tray with leak tape:** one sheet, rim 100 mm, 60 L at 1° out of level, 46 at 3%, 45 asked; emptied with a hand pump. The garden's floor drain D5 goes. **No garden loop runs before the tape stops the pumps.**
- **Mended on paper:** the root tray's spout, the catch tray, 4.4 mm of room at both ends of the root tray.
- **Floor plates of 6, 6 and 4 mm carry every garden pull:** 5.5 kN of 6.3 at the hardest pair, 6.55 of 7.3 in a group.
- **Weight even:** 3.86 kg in, 3.84 out (thinner plastic liners in the rack, now 96 kg), counted in revision 29 above; the two drains that leave count as zero, no source shows them in the list.
- Tried in the 3D model of draft 12 before the join: 0 overlaps; **on the joined design FAIL, 3 overlaps,** see above. One fresh separate reader, 14 points worked in or named; the mends are read by their author only. Next: CAD draws section 6's list; filled trials of tank and tray. Still to be copied to Kurt's computer.

## Wiring: hot water waits for cold, boxes over the rear door (2026-12-27)

- **Both hot valves rest shut and open only when a tap is open, the lamp is lit, cold water stands under pressure, the pump side has pressure and the house valve has left "shut"** (lines 905 to 927, [the page](gate-3/wiring-hot-lock.md)). SIMULATED with 1,958 single electrical faults, also in the morning after a night on battery. **Hot water stays forbidden and SAF-18 unmet until a draw from rest has been measured at the tap.**
- **The two electric boxes move over the rear door,** 120 mm clear of both climate units, over 200 from the leak fans; a lockable switch in each instead of one for both ([DEC-077](../decisions/DEC-077.md)). Climate says yes with conditions, an electrician still has to judge, CAD has to draw them (`electronics/power/rear_boxes.yaml`).
- **Every cable has its place in its own unit's wall hole.** A tripped cut-out of a warm tray calls over board 1.
- **New by wire:** FILL button (4 minutes past the low-pressure guard), two rinse buttons after a scald trip, garden feed pump, its lamp and top-up valve off at the 3% gas warning, 4 W cord at the rear tank's overflow.
- **Weight 1.4 kg more, tray cables included:** counted in revision 29 above; plumbing's 5 L vessel at the heater would take 0.5 out. The leads of the loose ground panels bring half a kilogram only.
- Two fresh separate readers, nine points each, all worked in or named; the last nine mends are read by their author only. Still to be copied to Kurt's computer.

## Plumbing: frost, front valve box, drains, switches, places (2026-12-27)

- **Hot water stays forbidden until its valves are rewired (SAF-18):** the house valve rests shut between draws, the hot valves stand open, so each hot tap would begin with about 1.3 s of hot water alone. New: hot valves wait for a "cold water is there" switch. [The page](gate-3/plumbing-open-points.md), for wiring.
- **Frost cure on paper:** as designed every pipe that the front, kitchen and water bay valves empty is at 1.5 °C or more when they open at -37 °C outdoors, 0.8 with one thing wrong, -0.4 with two. Draft 11 as drawn would have reached -3.4. Metal ties the valves to the cold walls. **SAF-22 stays unmet until a cold trial.**
- **The price:** the front frost alarm stops the water at a bath of 18.6 °C at -37 °C outdoors; the sink cupboard needs two air openings of 100 cm² and a free rear, or it stops at 21 °C in a frost of -20.
- **Front valve box** closed against the gap behind the shower's sheets. **Rooms unit's drain:** own way outdoors with a dry flap. **Rear dirty tank in frost: 1.3 to 1.6 days;** a full tank runs over at z 181 into the frost drain's hose; its roof vent is proposed, SAF-46 stays unmet.
- **House valve stays ahead of the water lamp;** two vessels of 0.16 L, three switches and an end switch behind it. Tray under the water bay, two more leak tapes.
- **Sink drain's bend 70 mm higher** for the trays' branch. 120 new pieces tried against house draft 12: 0 overlaps.
- **Weight 1.8 kg more,** counted in revision 29 above. A 5 L vessel at the heater would bring 0.5 back.
- **Open, blocks building:** the heater's frost drains need their pipe to the new floor hole at x 65, y 1,690, the heater stays empty until then; the 25 L tank under the stairs stands where mixer and coil go; reach in the water bay; the vent's way.
- One fresh separate reader, 13 findings worked in; the mends are read by their author only. Still to be copied to Kurt's computer.

## Shared numbers, revision 28: house draft 12, cold night alarm at 3 °C (2026-12-27)

- **On paper the house is over its limit: 5,754 kg in the middle, 84 over 5,670.** The likely weights add up to 5,668, 2 under. 9 of 10 draws lie between 5,476 and 6,038; under with 31% odds, through the departure check with 13%. CALCULATED from mostly ASSUMED weights. New: the garden's floor plates as drawn, 26.9 kg, 1.5 more than shell's count.
- **The cold night alarm box and card 4 now carry the 3 °C rule** ([ICD-13](../interfaces/ICD-13-cold-night-alarm.md)): until the warm trays have passed their cold test the box counts 3 °C or colder as too cold, in both positions of its switch, and no green lamp lights. After the test its coldest mark is a real -3 °C on every night, because it has no wind meter. SIMULATED, one hand's work, a fresh reading is still due.
- **Failure table:** FM-C36 and FM-K27 are heard now, by the seventh round of the control program. 130 rows as before.
- **Open from draft 12, by danger:** the two electric boxes stand beside the way out, 36 mm from the rear door's opening, the upper one at head height, and near the leak fans' air (climate, wiring); the stud of the units' feet needs a lock and proof for 1.4 kN (climate, shell); the boot's heating cable ends 76 mm above its open end, a likely first place for ice (climate); cable tubes of 16 mm hold two cables at most (wiring); refrigerant pipes are drawn with bends of 30 mm where one maker asks for 100 (climate).
- **Next:** plumbing and the entry steps come in the collection after this one.
- **Next free numbers:** see revision 29.
- Still to be copied to Kurt's computer.

## Control program, seventh round (2026-12-27)

- **A dead cable in a warm tray is now said after 45 minutes; the ice at the rear door comes after 3 to 7 hours.** Cold dirty tanks and their mats are watched as well. A simulation, away from people; [the page](gate-1/controls.md#seventh-round-a-buttons-press-warm-trays-nobody-aboard-at-3-c).
- **Nobody stays aboard at 3 °C or colder,** measured or forecast before morning, until the trays' cold test has passed: panel and home server say so. After that test strong wind keeps a line of its own, -3 °C real where -5 stood.
- **Also in:** the "seen" button counts by its press, an evening trial of the garden unit, starts one after the other after a loss of power, controllers that restart again and again are named, and beside a live frame or a call to leave nobody is sent to steps, tanks or plug.
- **Six fresh readers, 53 findings, all mended with tests;** the mends of the last six, all in the home server's advice, were read by the thread that keeps the shared numbers as well. 25,960 of 172,703 fault cases run again: 263 fail (266 before), **17 silent (24 before)**, 97 heard but misled (94). 1,521 control and server tests and the home server's long test pass (SIMULATED).
- **Open:** a second short blackout within ten minutes starts pump and heater together; the funnel of the rooms unit beside a live frame (climate). SAF-22 and SAF-25 stay unmet, the sleeping ban stands. Still to be copied to Kurt's computer.

## Shared numbers, revision 27: raised outdoor units on uprights, warm trays, their wiring (2026-12-27)

- **On paper the house is over its limit: 5,753 kg in the middle, 83 over 5,670.** The likely weights add up to 5,666, 4 under. 9 of 10 draws lie between 5,474 and 6,036; under with 31% odds, through the departure check with 14%. CALCULATED from mostly ASSUMED weights.
- **In, provisional ([DEC-071](../decisions/DEC-071.md)):** outdoor units 35 cm higher, two warm trays that drain through the wall into the rear dirty tank, their wiring, two mats at each dirty tank: 6.25 kg. The outdoor units' mount 8.4 kg, garden floor plates of 6 and 4 mm 5.6 less.
- **Out:** the four old wall arms, 4.5 kg, which the uprights replace; they stood in the line of ducts and fans. And 3 kg more of the ground panels' loose anchors ride in the truck ([DEC-072](../decisions/DEC-072.md)). The panels' leads would have brought half a kilogram only.
- **SAF-22 stays unmet:** one dead cable puts ice 0.8 m from the rear door after 3 to 7 hours, and a wet tray stays free of ice only to about -8 °C, -3 in strong wind. So the units' own limit of -5 °C fails in strong wind. **Nobody stays aboard when 3 °C or colder is measured or forecast before morning, until the trays have passed a cold test.** The winter page and two guides say so now; after the test strong wind keeps a limit of -3 °C. The home server's page refuses a cold night for it too; the control program's own line for sleeping (real -5 °C with both units) still has to hear the wind.
- **Mended after that reader, read by nobody else yet:** the trays' cut-outs at 60 °C (at 40 a hot summer would have tripped them unseen), rain that fills the tank and rests the garden unit, a cap for storage, two single points named below.
- **Open, by danger:** (1) the box at the rear wall is one part both climate units hang on, two halves are to be drawn; (2) trays stay live while a unit's service switch is off, one lockable switch and a label are to be drawn; (3) the floor funnel D9 has to hold a full tank's water up to 285 mm; (4) the short-circuit current of an inverter may trip the feeds' breakers slowly, for the electrician; (5) shaking on the road: by hand a bump of 1 g goes over the long-life limit of the mount's welds. **The house travels with the units on it only after the shaker test PT-55 has passed,** which also tries the units' own feet; (6) in the 45 m/s storm the wall's foam stands at 1.02 to 1.25 of our own half-strength limit, about 62% of its strength; the pull test PT-56 has to show 2.4 kN at a corner plate; (7) the rooms unit may stand 495 high at most, the example in the CAD list is 556.
- **Bedtime on battery:** 94.4% of the 95% needed, 5 W to spare, converters at rest still unread. With heating an aged battery lasts about 24 h in Denver, 16 in Minneapolis.
- **Failure table:** 130 rows, new FM-P34 (that box), FM-C37 (tank full, pipe blocked), FM-W38 (backwater valve); FM-C36 and FM-W22 written anew. 75 can alone hurt somebody or stop something needed.
- **Next:** wiring (box in two halves, switch, label, trays now 92 and 92 W, a tripped cut-out to the alarm board), CAD (draft 12 with raised units), plumbing (D9, tee), control program's next round (`btn_seen` in `waking`, lines 484 to 493), parts list (relay KYR, six small relays, boxes, four 5 mA switches, four mats, trap, valve).
- **Next free numbers:** see revision 29.
- Still to be copied to Kurt's computer.

## Warm trays round the uprights, refrigerant pipes, units' feet (2026-12-27)

- **Both warm trays fit round shell's uprights,** ends set back, one tongue to the wall. [The page](gate-3/tray-fit.md) holds the final list for CAD's draft 12.
- **Two mistakes of the older page mended:** its even rim spilled toward the rear door at 1° of lean; and its cable left cold spots. Now the notch runs first up to 3% of lean, and the wet floor holds to about -8 °C, -3 in strong wind (CALCULATED; -16 and -8 stood there). **The -5 °C of the units fails in strong wind.**
- **A dead cable gives 3 to 7 hours.** SAF-22 stays unmet. **Nobody stays aboard at 3 °C or colder until the cold test has passed.**
- **Refrigerant pipes get about 0.35 m shorter,** a way for both pairs fits. Open: number of bends, joints away from the rear door (SAF-25), side of the valves.
- **The posts under the units have no way for their load as drawn.** Posts that pass through the arms are accepted by shell, with 3 mm tubes and a bolt M8 across; the top wall bolts sit under the struts at z 760.
- **The units' own feet at 3 g stay open:** 1.1 kN up, 1.4 down and 0.7 sideways at one foot; the makers' public manuals say nothing about vehicles. List of what the data must show, and our own trial.
- **Weight:** trays +0.25 kg, against the shared numbers about -0.1. **The old wall arms, about 4.5 kg, are probably still booked beside the uprights that replace them;** out since revision 27. Two fresh readers; the last corrections are read by their author only. Still to be copied to Kurt's computer.

## Shell: raised outdoor units, garden post, roof leads (2026-12-27)

- **The wall arms as drawn in draft 11 fail with the outdoor units 35 cm higher** (6.7 kN on a bolt, 2.6 allowed). Two aluminium uprights with three bolts each hold: 0.91 kN on the road at 3 g with a bolt open, 1.16 in a storm of 45 m/s, where the wall's foam stands slightly over our own limit, at about 62% of its strength. Tubes of 3 mm, posts through the arms with a bolt across, 8.4 kg; the old arms of about 4.5 come out (ASSUMED). [The page](gate-2/shell-rear-units.md).
- **The garden front's post with the tank ring holds as it is,** 0.56 of what we allow on its large plate. Wiring's saddle for the roof leads holds with hole and box 20 mm lower.
- **Garden floor plates of 6 mm with a strip of stronger foam over the rail save 5.6 kg** and bring the weak spot beside the rail back to about our limit.
- **Open: the welds' long life; by hand 1 g up and down goes over it, the everyday 0.3 g stays under; a shaker trial comes before the house travels with units on it.** Also the units' own feet at 3 g, sheets for the stronger foam and the welded aluminium.
- **Next:** CAD (final list in section 6 of the page), garden (own limit for post and ring), wiring (gland height).
- Two more fresh readers: the first stopped the second version (storm without lift), the last accepted it with eight corrections. Shared numbers has read those and checked places, weights and the cross bolt again by hand: they agree. Still to be copied to Kurt's computer.

## Wiring: warm trays, mats at the dirty tanks, the hob after an alarm (2026-12-26)

- **Both warm trays under the outdoor units are drawn;** the lower one is live whenever either climate unit runs, from battery A, B or the post ([DEC-071](../decisions/DEC-071.md), [the page](gate-3/wiring-warm-trays.md)). A wet cable leaves the heating.
- **Both dirty tanks had no warmer on the sheets; now each has two mats,** one a battery half, and an alarm at 2 °C.
- **The hob stays off after an alarm with any single stuck contact or relay in its request.** The five wires of the control program's sixth round are drawn.
- **Weight:** 2.0 kg by its own count; 3.0 stand in revision 27.
- **Bedtime on battery:** 94.4% of 95 needed, 5 W to spare. The converter's draw at rest stands in no public sheet that could be opened; converter and battery box together may lose 32 W.
- **Frost costs more than thought:** trays and tanks 2.1 kWh a day in Denver, 4.8 in Minneapolis; an aged battery with heating then lasts 24 and 16 h (29 and 21).
- **Open, by danger:** 26 alarm wires still take both units, the cure weighs about 3 kg (SAF-21, SAF-22 unmet); a loose wire in 502 or 505 brings the hob back within its hour; the cooker socket comes back after a reset; the 5 mA switches at the rear wall need an electrician's yes; backwater valve of the trays' pipe.
- **Next:** climate (table, energy), CAD (box, mats), control program (lines 484 to 493), handbook.
- Two fresh separate readers, 16 points; the mends after the second are read by their author only. Still to be copied to Kurt's computer.

## Meltwater of the outdoor units: third design, no hose (2026-12-26)

- **Both outdoor units hang about 35 cm higher on the rear wall; two warm trays drain by themselves through the wall into the sink's drain and the rear dirty tank.** Provisional, on paper; by design no meltwater falls outdoors while the trays are warm. [The page](gate-3/meltwater.md) compares six ways.
- **One dead cable brings the water back to 0.8 m from the rear door, after 3 to 7 hours (section above);** its alarm comes within the hour. SAF-22 stays unmet.
- **Cold limit that follows: nobody stays aboard when 3 °C or colder is measured or forecast before morning, until the trays have passed a cold test.**
- **For wiring:** two lines at 115 V, upper tray 102 W with the garden unit, lower tray 84 W whenever either unit runs; line 458 goes. **Found: the rear dirty tank has no warmer in the wiring sheets,** the frost sums take one for granted.
- **Weight:** 3.0 kg by its own count; 3.5 stand in revision 27. A second separate reader said no because of one point (the lower tray's power); its cure and nine smaller ones are worked in and read by their author only. Still to be copied to Kurt's computer.

## Garden's slot checked, new way for the outdoor units' meltwater (2026-12-26)

- **The garden's slot is open in house draft 11: 868 cm², 727 of it free past the tilted root tray, 430 are the least.** The gaps of 856 and 538 cm² beside the posts were other openings, always meant to be sealed; CAD's sheets are right. [The page](gate-3/slot-and-meltwater.md). SAF-25 stays unmet.
- **Meltwater at the rear door: replaced by the section above.** The first design was: both outdoor trays drain into a warmed hose with its mouth 3.0 m from door and steps, 2 m asked. Ice from the mouth can come inside 2 m after about a day; hose forgotten or cable dead means 0.8 m as before. **SAF-22 stays unmet.**
- **Line 458 fails for the longer cable** (67 W; fuse, and the 24 V supply is at its limit): the cable needs a line of its own.
- Exchanger's filter door has its room once the shower's curtain rail lifts off; hatch 585; the flap's axles end at x 2,050.
- Weight: 2.5 kg here, left out since; 0.8 for CAD's sheets, in.
- A fresh separate reader accepted the slot and stopped the first meltwater design; the mends are read by their author only. **Next:** wiring (own line), CAD (trays, pipe, hose, curtain rail), plumbing and guides (third hose), shared numbers. Still to be copied to Kurt's computer.

## Rule for a blow from below, control program's sixth round in (2026-12-27)

- **New rule SAF-51, hazard HZ-76: a blow from below stays out of the battery.** 40 kN on a hard 30 mm point and 45 kN from a jack, all ASSUMED, our own numbers. **Unmet:** the guard holds in simulation, at a slot's edge just at the edge of the mesh rule; the press test PT-54 comes before it is built. Nothing tells a driver of a blow yet.
- **The control program's sixth round is in** (the section on its sixth round), a simulation away from people. A third fresh reader read its last mends: heating, fresh air and sirens stay as they should. Five points mended with tests, read by their author only; the largest: a tank leaking under a dry floor strip while the hose runs was named after 45 to 170 L, now after 5 to 9 with 3 to 7 L/min.
- 2,985 cases around the city water, the water lamp and the gas fans, run again with these mends (SIMULATED): every count stays as it was, no case breaks anew.
- **New failure rows:** FM-W37, a stuck level sensor beside a dry floor strip hides a tank leak; FM-K27, a controller that restarts again and again is named by nobody and hides slow faults. Both need a second fault or a hidden one; SYS-006 stays unmet as before.
- **Both night switches stay off, the sleeping ban stands.** Shared numbers stay at revision 26.
- **Next, control program:** count the press of "seen" in the wake-up rule (read as a lasting contact today), count restarts, a trial of the garden unit every evening, frost rule for the hose, a least time on for the server. **Wiring:** the program's contact in line 914, "seen" to climate and garden controller, the garden unit's set temperature, `garden_unit_cools`, `garden_fan_turns`, the heating cable's line. **Climate:** meltwater, second design in reading.
- **Next free numbers:** see revision 27.
- Still to be copied to Kurt's computer.

## Shared numbers, revision 26: house draft 11 and the battery guard are in (2026-12-26)

- **On paper the house is over its limit: 5,749 kg in the middle, 79 over 5,670.** The likely weights add up to 5,665, 5 under. 9 of 10 draws lie between 5,471 and 6,033; under with 32% odds, through the departure check with 14%. CALCULATED from mostly ASSUMED weights.
- **In, provisional ([DEC-070](../decisions/DEC-070.md)):** house draft 11, two closing sheets beside the garden's posts (0.8 kg), the slot measured again, the guard's 3 mm sheet after its last simulations. At a slot's edge it holds, just at the edge of the mesh rule.
- **Sent back: the warmed hose for the outdoor units' meltwater.** A fresh reader's hand sums: at -20 °C its channel freezes, and the hose's mouth is buried in its own ice after 9 to 18 hours. Four more points in [the page](gate-3/slot-and-meltwater.md). **So meltwater still falls 0.8 m from the rear door, 2 m asked: FAILS, SAF-22.** Its 2.5 kg are left out; the mended way will weigh more, and then the sum has no room left.
- **The same reader on draft 11's mends:** most hold. Back to CAD: the hatch's catches cannot open; the flap's rod passes its axles with 0.1 mm; 8 to 10 mm stay open over the closing sheets; the tests miss five of nine faults put in on purpose.
- **New test PT-54:** the guard's sheet under a press, hard punches of 30 mm, one rounded, one with an edge, 40 kN at a slot's edge and between two slots. It comes before the guard is built.
- **Open for wiring:** a line of its own for any heating cable at the outdoor units, off the 24 V bar; line 458 holds 2 A, the cable asked 2.8 to 3.2.
- **Next:** climate (meltwater), wiring (that line), CAD (draft 12), control program's sixth round.
- **Next free numbers:** see the first section.
- Still to be copied to Kurt's computer.

## Shared numbers, revision 25: the night's water switch (2026-12-26)

- **On paper the house is over its limit: 5,748 kg in the middle, 78 over 5,670.** The likely weights add up to 5,664, 6 under. 9 of 10 draws lie between 5,471 and 6,032; under with 32% odds, through the departure check with 14%. Hitch as before. CALCULATED from mostly ASSUMED weights.
- **In, provisional ([DEC-069](../decisions/DEC-069.md)):** the wiring of the next section, 1.3 kg, 73 W of relays.
- **A fourth fresh reader** found one more way for a jammed START button to light the hob (under a held END), closed with a test, and about 20 W missing in the night sum. So the night needs 94.1% of the 95%: **7 W to spare, less than the converters may take at rest. Whether 95% holds is open until that sheet is read.**
- **Open from that reader, by danger:** a welded contact in line 530 lets the hob come back after that alarm's reset; a stuck relay KHR and a jammed button together can keep both units off without end; a city water inlet without a hose burns 10 W by day.
- **`NIGHT_SWITCH` stays off, the sleeping ban stands.** Handbook: server and dish off, water at night, checks twice a year.
- **Next:** wiring (converter's draw at rest, second contact in line 530), plumbing (switches behind XV-102, valve behind the lamp, vessel), control program, parts list (thirteen relays and timers, two switches, six diodes, END button).
- **Next free numbers:** see revision 26 above.
- What was mended after that reader is read by its author only. Still to be copied to Kurt's computer.

## Wiring: a night on battery, water past the lamp, the hob's button (2026-12-26)

- **A night on battery at +10 °C fits again on paper with 95% at bedtime:** 94.1% needed with server and dish off, only 7 W to spare. Was 102.2% by the same count. Water valves and lamp have their contacts on the sheets now ([DEC-069](../decisions/DEC-069.md), [the page](gate-3/wiring-night-water.md)). The sleeping ban stands, and `NIGHT_SWITCH` stays off until this is built and tried.
- **The house valve opens only when the lamp says "lit",** and the lamp burns only while water is wanted. At night on battery the taps give 0.4 to 2 L.
- **24 V:** two diodes in a row for each supply, watch KVA with 30 minutes of delay, 10 AWG behind each converter, starts one after the other: 26 A after a blackout on one supply, was 38.
- **Hob:** START, END, hour and pause timers are drawn; an alarm ends the request, so the heating comes back by itself.
- **1.3 kg more** (ASSUMED), sum about 5,664 of 5,670. 221 relays and contactors. Aged battery without heating: 51 h (55), because three loads had been left out.
- **Open, by danger:** 26 alarm wires still take both units (SAF-21, SAF-22 unmet); a light sensor stuck on "lit" is found only once the program looks; a post that fails while people sleep on "post" leaves the water valves on the battery without a siren; a loose wire at the hob's contactors lets it come back within the hour; the cooker socket comes back after a reset; a short in a large branch sags the bar while one supply is alone; the converters' draw at rest is unread.
- **Next:** shared numbers (1.3 kg, 54 h), plumbing (pressure and flow switch, valve behind the lamp, vessel), control program (lines 478 to 483, TAPS), handbook.
- Three fresh separate readers. The third found a START button that, jammed during an alarm, switched the hob on later: mended and tested, and that mend read by a fourth. Still to be copied to Kurt's computer.

## Shared numbers, revision 24: one 24 V supply (2026-12-26)

- **On paper the house is over its limit: 5,747 kg in the middle, 77 over 5,670.** The likely weights add up to 5,663, 7 under. 9 of 10 draws lie between 5,469 and 6,030; under with 33% odds, through the departure check with 14%. Hitch as before. CALCULATED from mostly ASSUMED weights.
- **In, provisional ([DEC-068](../decisions/DEC-068.md)):** the wiring of the next section, 0.6 kg, 70 W of relays, aged battery 55 h. Converter in the parts list, $193 more for both.
- **Bedtime charge on battery: 95% instead of 90** (SYS-006, handbook), with water valves and water lamp off. A fourth fresh reader found 19 W of fans and the 28 W lamp missing in the sum.
- **FAILS as drawn:** valves and lamp have no contact that puts them off. With both on, a night at +10 °C on battery needs 100.4%, so no such night passes; and the 55 h become 49.
- **Also open from that reader:** a shorted diode ahead of the 24 V bar joins both supplies; the watch KVA may switch back and forth; the wire behind each converter needs its own line, 10 AWG.
- **Failure table:** 74 of 125 can alone hurt somebody or stop something, 23 can stop heat; the welded hob contactor (FM-P31) is off that list.
- **Home server:** its page "May we sleep here" says no to every night on battery until that switch is built (`NIGHT_SWITCH` in `software/server/may_we.py`); on shore power it asks 90% as before. Its long run beside the simulated house was done again: pass. **The control program still reckons with its own bedtime sum:** its next version takes the 95%.
- **Next:** wiring (contacts for four valves and the lamp, diode sign, delay for KVA), control program (95%, starts one after the other), climate, CAD.
- **Next free numbers:** DEC-069, HZ-76, SAF-51, P-72, FM-P34, FM-C37, FM-W37.
- Texts and sums mended after that reader are read by their author only. Still to be copied to Kurt's computer.

## Wiring: one 24 V supply, welded hob contactor, alarm batteries (2026-12-26)

- **One 24 V supply carries the house alone on paper:** converters of 20 A instead of 15.7, the dosing machine rests by wire while supply A is gone, the flush pump while B is gone. Supply A alone had been too small as well. CALCULATED from mostly ASSUMED watts. [The page](gate-3/wiring-one-supply.md).
- **A welded hob contactor leaves the heating;** the hob is dead then. After an alarm, a blink or the night the hob comes back only by a new press.
- **Drain and cold relays are off the alarm batteries.** A hob alarm now shuts the water heater too; it is two devices.
- **0.6 kg more** (ASSUMED), sum about 5,663 of 5,670. 208 relays and contactors.
- **Open, by danger:** 26 alarm wires still take both units (SAF-21, SAF-22 unmet); every start in one moment after a blackout on one supply asks up to 38 A of 30; a short in a large branch then sags the bar; the contacts of the hob contactor need a plan; hob button and timers are still to be drawn; **the bedtime charge on battery: see revision 24.**
- **Next:** control program (starts one after the other, valves at night, lines 475 to 477), shared numbers (decision number, bedtime mark, 0.6 kg), parts list (converter, about $193 more).
- Three fresh separate readers; the third reader's points were mended or named by the author only. Still to be copied to Kurt's computer.

## Shared numbers, revision 23: wiring for frost and drains, garden flap (2026-12-26)

- **On paper the house is over its limit: 5,746 kg in the middle, 76 over 5,670.** The likely weights add up to 5,662, 8 under; that sum is the kind figure. 9 of 10 draws lie between 5,469 and 6,030; really under with 33% odds, through the departure check with 14%. Hitch 1,205 kg at 5,670, 1,219 at the middle; the scale may show 1,070 to 1,225. CALCULATED from mostly ASSUMED weights.
- **2.8 kg in, 8.6 out.** Out are two drip troughs that were given up on 2026-12-25 and still stood in the climate line: [the trace](gate-1/gooseneck-weight.md). Without them the sum would be 5,671, 1 over.
- **In, provisional:** a full drain takes a climate unit's power only over 10 °C outdoors ([DEC-067](../decisions/DEC-067.md)), second feed of the shared 24 V bar with its 15 A line in the cable list, garden flap on a rubber seat, the exchanger's fixing.
- **Unmet or open, by danger:**
  - Heating by the climate units hangs on single parts: 26 alarm wires, a welded hob contactor, the shared 24 V bar (SAF-22, SYS-006).
  - One 24 V supply alone may be too small: 15.7 A there, 17.8 to 28 asked at peaks. A sag stops both units.
  - In the cold a full funnel runs over until a person acts: **main's control program has no rule for full drains, garden fan or flap yet.**
  - Meltwater of the outdoor units falls 0.8 m from the rear door, 2 m asked. It FAILS that rule.
  - Upper gaps of 1,420 cm² round the garden are still open, the slot of 866 cm² stays open by design (SAF-25).
  - A hob alarm alone shuts the water and leaves the water heater on; the new relays shorten the alarm batteries' reserve from 20 to 16 hours.
- **Read by one more fresh separate reader** before merging: both may go in as paper designs. The points are named on the two pages; the wording was mended by the shared numbers' thread and read by its author only.
- **Next:** wiring (relays off the alarm batteries, hob contact in line 503, load of the 24 V bar), control program (lines 460 to 474), climate (meltwater 2 m away), CAD.
- **Next free numbers:** DEC-068, HZ-76, SAF-51, P-72, FM-P34, FM-C37, FM-W37.

## Wiring: full drains, garden flap, water stops (2026-12-26)

- **Heating stays:** a full drain or a cut wire stops one climate unit only while it is over 10 °C outdoors. Under 10 °C it takes nothing, and the program alone ends cooling and drying; the worst it can miss is water on the floor. SIMULATED on the plan as written with 1,600 single faults, no trial yet. [The page](gate-3/wiring-frost-flap.md).
- **Two 24 V supplies confirmed,** one a battery half; the shared bar got a second feed, because one fuse would have taken both units, heating included.
- **Found: 26 broken wires in the alarm chains each take the heating of both units,** on purpose for gas and smoke. So the frost valves have to hold without any heating (SAF-22 stays unmet).
- **In the sheets now:** garden flap with fan on one line, flush pump at the 3% warning, heating cable outdoors, smoke and hob alarm stop the water, hob alarm cuts the hob, frost sensors in the water chain, 15 A fuse for the dosing machine.
- **Adds about 1.1 kg** (ASSUMED) and 3 W: 201 relays and contactors, power equipment 161.7 kg, aged battery without heating 56 h; the bedtime charge of 90% holds with 0.05 kWh to spare. Weight: see revision 23.
- **Unit to buy:** goes back to its last setting by itself after a power cut. Said in two makers' manuals; trial planned.
- **Battery start stays forbidden:** the box's public sheets show no contact that follows its main contactor. The question for the maker is on the page.
- **Three fresh readers;** the mends after the third are read by their author only. **Still to be copied to the owner's computer.**
- **Next:** control program (lines 460 to 474), plumbing (0.3 L free over each level contact).

## Garden's flap, exchanger's fixing, climate's answers to the plumbing (2026-12-26)

- **The flap drawn in house draft 10 leaves 44 cm² open when shut.** New design, PROVISIONAL: two leaves hung from their upper edge close on a soft rubber seat, limit 1.4 L/s at 250 Pa. [Page with all coordinates](gate-3/garden-flap.md), sums in `sim/moisture/garden_flap.py` (CALCULATED).
- **At least 1,420 cm² more stand open as drawn** round the upper panels and end sheets. They matter more than the flap and need strips. The bottom slot of 866 cm² stays open by design, so the garden slows smoke and gas and is no gas-tight room. SAF-25 stays unmet.
- **Two upper panels of 769 mm is right.** The film panel under the fan now lifts 14 mm and needs 12. The exchanger hangs from two angles on its four ceiling plates.
- **Under 5 °C outdoors one unit dries alone at no cost** (SIMULATED). With a full rear tank at such times Minneapolis falls to 94.6%, 95 asked.
- **Weight: 1.65 kg more,** see revision 23.
- **Open:** seal force and leakage on a bench, the smoke test, ice below the outdoor units beside the rear door. A separate reader found 13 points; all worked in, read again by the author only.
- **Next:** CAD (draft 11), wiring, control program, shared numbers: lists on the page. Still to be copied to Kurt's computer.

## Shared numbers, revision 22: the plumbing is in, provisional (2026-12-26)

- **On paper the house is over its limit: 5,752 kg in the middle, 82 over 5,670.** The likely weights add up to 5,668 (5,669 with rounded shared numbers), so the limit's own check passes by 1 to 2 kg: no room at all, and that sum is the kind figure. 9 of 10 draws lie between 5,474 and 6,036; really under with 31% odds, through the departure check with 14%. Empty about 5,595. Hitch 1,205 kg at 5,670 and 1,222 at the middle; the scale may show 1,070 to 1,225. CALCULATED from mostly ASSUMED weights.
- **The plumbing costs 4.4 kg,** after a match with the weight list line by line ([how](gate-1/gooseneck-weight.md)). If the lighter flush pump is refused the sum is about 5,670. **The next kilogram that comes in needs one that goes out.**
- **Design stage, on paper and in the 3D model:** both drinking water pipes in a closed channel over the aisle, 0 overlaps once the linen cabinet gives 60 mm. The old ways through garden tanks and climate units are gone.
- **Cooling (SAF-21, unmet):** each climate unit has its own drain, level contact, relay and supply, so on paper one blocked drain, full tank, cut wire or wet tape takes the cooling of one unit at most. A stop blocks cooling and drying, heating goes on. **Wiring still has to show how the chosen unit does that, and that two 24 V supplies exist.** A full rear dirty tank rests the garden unit every 1.9 to 2.8 days; until it is emptied the next failure ends all cooling.
- **Frost (SAF-22, FAILS in hard cases on paper):** the front valves open with the coldest pipe at 0.9 °C at -37 °C outdoors while the linen cabinet's openings are free. **Covered -2.1 °C, cabinet 2 °C colder -0.7, both -3.6, heater bay's worst corner -0.6.** At the old place it was -5.0. A cold trial decides. Slow hands need 11.9 to 14.5 minutes for the drinking water, 10 allowed.
- **Everyday water 2.0 days, 2.3 before.** One lift-out wall in each garden tank, provisional until a shaking trial: bouncing may feed the waves.
- **Unmet, among others:** SYS-001 weight, SYS-009 leaks, SYS-010 night noise, SAF-12, 13, 18, 21, 22, 35, each with its reason in [DEC-066](../decisions/DEC-066.md).
- **Read by four fresh separate readers in all.** The last one repeated the frost sums and let it in once the scald warning and the knob count in the owner pages were right. Mended after that and read by their author only: these two pages, five more owner pages, the outdoor sensor (a doubtful one counts as cold), four rows in the failure table (FM-W33 to 36).
- **Next, by thread:** wiring (blocks, supplies, tapes, hob alarm shuts the water), control program (messages, 5 °C rule, "tape still wet: switch off the unit above"), CAD (draft 11), climate (drying hours, exchanger's tray, flush pump's place), garden (walls), plumbing drawing (`water/system.yaml` and the drawing still say 5 L where the pressure tank has 8). Lists: [the page](gate-3/plumbing-three-points.md).
- **Next free numbers:** see revision 23 above.

## Shared numbers, revision 21: guard 5, drying without a duct, control program in (2026-12-26, morning; its weights are replaced above)

- **On paper the house is over its limit: 5,747 kg in the middle, 77 over 5,670.** The likely weights add up to 5,664, so the limit's own check passes by 6 kg; that sum is the kind figure. 9 of 10 draws lie between 5,470 and 6,031; really under with 32% odds, through the departure check with 14%. Empty about 5,590 (5,313 to 5,874). Hitch 1,205 kg at 5,670 and 1,221 at the middle; the scale may show 1,070 to 1,225. CALCULATED from mostly ASSUMED weights.
- **In, provisional:** battery guard version 5 (battery 533 kg), house draft 9, the garden's drying without a duct (climate machines 173 kg, 33 W on standby; the hours of SYS-003 still have to be counted with these 6 W more), control program version 3 as a simulation away from people.
- **Held back that morning, in since revision 22 (section above):** the plumbing.
- **Unmet, among others:** SYS-001 weight. SYS-004 in Minneapolis, 93.1 of 95%. SYS-010, 30.4 to 31.1 dBA in the middle of damp night hours, 30 allowed. SAF-25: with every fan off a leak gives 141% of the burnable limit at the drinking pump, 25 allowed; with one gas fan dead 83 L/s, 110 asked. **The guard: one of version 4's ten runs FAILS, version 5's runs are still to come.** Control program: see the next section.
- **SAF-45 decided:** real smoke at the very device under test can pass as the test. The 60 seconds stay, the gap stays named as unmet, and every alarm to be bought is asked for a wire that says "test".
- **Read before merging by three fresh readers,** one each for control program, guard and drying with plumbing. Mended after them, read by their author only: three gaps in the control program, the guard's PASS rule, rules and pages above.
- **Still in the old state:** the control program and the wiring sheets draw 30 L/s from the garden through the old duct; CAD draws guard version 4 with too thick runners; parts list and cost carry duct and dryer.
- **Next free numbers:** see revision 22 above.

## Control program, sixth round: garden unit's word, water lamp, night on battery (2026-12-26)

- **A simulation away from people, branch `gate3/controls-6`; still to be copied to the owner's computer.** The most dangerous point is closed: a garden unit that is dead behind a wire that says "fine" counts as dead after 10 minutes of being asked, also for the siren. Lines 478 to 483 and TAPS (DEC-069) are programmed: water lamp, 24 V supplies, hob timers. Home server and dish rest in a calm night on battery and come back at any alarm. The city water inlet opens only with a hose.
- **Five cold days at -20 °C on shore power now end above 11 °C** (SIMULATED): the simulated house had left out the garden unit's heat. Unmet by the healthy house: the coldest day in Minneapolis, two days in the strict saver at -10 °C.
- **Two fresh readers:** 15 findings, then 9 in the mends; all but one mended with a test each. A third one read those nine: five more, see the top of this page.
- **Fault cases (SIMULATED), 26,926:** 203 fail by the fair count, 24 silent, 92 misled; the fifth round said 202, 25 and 84. 7 older failures are gone, 8 are new: 4 because the simulated server now loses its forecast with its power, 2 with a stuck level sensor, a dry floor strip and a tank leak at once, 1 with a climate controller that restarts every 3 seconds, 1 older one skipped before. The home server's test passes (502 seconds).
- **Open:** list in `reports/gate-1/controls.md`, "Sixth round". `NIGHT_SWITCH` stays off, the sleeping ban stands.
- **Next:** wiring draws the contact in line 914, `btn_seen`, the garden unit's set temperature, `garden_unit_cools`, `garden_fan_turns`; home server learns a clean stop; control program: evening trial of the garden unit, heating cable (line 458), starts one after the other.

## Control program, fifth round: full drains, garden fan, garden flap (2026-12-26)

- **A simulation away from people, collected with revision 25; still to be copied to the owner's computer.** The program follows wiring's lines 460 to 474 (DEC-067, pull request 114): a climate unit with a full drain only heats, the garden fan runs only behind an open flap, the garden's old duct is out. It also asks for 95% at bedtime without shore power and watches the hob's two contactors (lines 475 to 477, DEC-068).
- **Fresh reader:** "do not merge yet", 12 findings, mended with a test each or listed. **A second one read those mends and the DEC-068 part:** they hold, three points more. Two hob contactors welded while cooking were named by nobody, that alarm sent people to a breaker during a gas alarm, and nights on battery passed above 95%. Mended with tests, read by their author only. 2,514 cases around the hob and shore power, then 1,298 with a live frame, run again (SIMULATED): the first run found one mistake in these mends, a line that said "plug in" beside a live frame; the second is clean, and the counts stay as they were.
- **Fault cases (SIMULATED), 26,513 and then 9,869 touched ones again:** 202 fail by the fair count, 25 silent, 84 misled. The fourth round said 188; 4 older failures had been skipped, 10 come from new demands and a new rule. No case that held before breaks. Home server test passes.
- **Open:** heating cable at the outdoor units (line 458), rest of dosing machine and pumps while one 24 V supply is gone, three wires still to be drawn; the rest was closed in the sixth round, above. List: `reports/gate-1/controls.md`, "Fifth round".

## Control program, fourth round: two dangerous points closed in the simulation (2026-12-26)

- **A simulation away from people, collected with revision 25; still to be copied to the owner's computer.** A battery cell at 54 °C that reads 12% low now sends sleepers out at once. A gust forecast of 15 m/s sends everybody out, with warnings from 8 m/s on (SAF-17). A storm alarm wants a press of the reset of its own.
- **Two fresh readers, 20 findings,** also on the three mends of the merge: one held, two had gaps (a real fire passed as the fire board's test when its text wire was dead). Mended with a test each or listed; the last mends were read by their author only.
- **Fault cases, 29,302 run again (SIMULATED):** 188 fail by the fair count, 25 silent, 80 misled. The third round said 159; 15 older failures had been missed (one gas fan's air switch dead in deep cold takes the heat), 16 come from new demands, 2 are mended. No case that held before breaks. Home server test passes.
- **Open:** by day, 10 to 20 h, one low thermometer in an evenly warm pack still brings only "leave today" at 54 °C; the server's forecast carries no age; new wires for the sheets. List: `reports/gate-1/controls.md`, "Fourth round".

## Control program, version 3: in as a simulation (2026-12-26)

- **A simulation only, away from people. The big fault run stands on revision 19 of the shared numbers; 8,830 cases that the last mends touch ran again on revision 21: one old failure is gone, none is new from the mends.** All points that held back `4f7c2cd0` are worked through; one of the five "Mended" cases still fails and now says so: the drinking tank's leak behind a broken level sensor.
- **New:** a planned alarm test of its own at the house (DEC-064), drying by the climate units and the fresh-air exchanger (DEC-061), one start of a battery half by the owner at most (SAF-45), a storm alarm that outlives its meter.
- **Fault cases again, 26,116 (SIMULATED):** counted fairly, a fault breaks a rule in 159 cases (188 in the full run), 20 silent, 71 heard but misled. "Silent" and "misled" are explained in `reports/gate-1/controls.md`.
- **Fresh reader before the merge: yes, as a simulation with open points.** The worst finding: the planned test of the fire board cleared real heat at a wheel or a battery and lit READY. Mended with a test, like two more. The three dangerous points it left open are worked on in the fourth round, above. The whole list: `reports/gate-1/controls.md`.
- **Worse than before:** five days at -20 °C, plugged in, now fail in the healthy house, 4.5 °C at the end. The dryer's waste heat is gone, and the garden unit's heat is outside the simulated house.
- **Read by two fresh separate readers, one after the other; both said "keep it out of main" for the state they saw.** Their 21 points are mended or listed as open. The last corrections (`2454a315`) were read by their author only.
- **Open:** real smoke at the tested device alone passes as the test; one wind meter only; new wires for the sheets (alarm boxes' memory of heat, test switch, handset, first device, outdoor humidity, garden flap); the test card's new step "press the reset, then turn the switch back".
- **Next:** the open points above, drying without the duct, the garden unit's heat in the simulated house. Still to be copied to the owner's computer.

## Whole house, draft 12 in FreeCAD, STEP and Blender (2026-12-26)

- **Done:** outdoor units on two uprights, both warm trays with one drain through the wall, refrigerant pipes, 6 mm plates in the garden's floor, saddle for the roof leads, places for wiring's boxes, switch, sensors and tank mats. All three programs match on the road and at home, 0 overlaps. Shared numbers revision 27, left alone.
- **Draft 11's four faults are mended** (hatch catches, flap rod, open strips over the closing sheets, tests). Thirteen faults put in on purpose are all caught.
- **Read twice by a separate reader:** ten findings, mended; the second look ran after the last change of the drawing. **Worst: both electric boxes stood in the air stream of the leak fans, over the sink.** They moved.
- **Open, for a decision between climate and wiring:** boxes and switch now stand 36 mm beside the rear door's opening, 105 deep, the upper at the height of a head, 20 beside the nearest leak fan's jet.
- **Next, climate:** a lock for the studs at the units' feet and the low nut's strength for 1.4 kN; 76 mm of the boot's end without heat; bends of the refrigerant pipes at 30 mm where one maker asks for 100.
- **Next, shell:** half a pad at the lowest wall bolt, roof leads at x 3,207. **Plumbing:** raise the bend of the sink's drain by about 45, so that the new branch gets a straight piece. **Wiring:** cable tubes of 16 through the wall, the cables' way. **Garden:** `floor_points.py` still says 8 mm.
- **Files:** `reports/gate-2/house-draft-v12.md` with pictures beside it; the CAD files `th01-house-draft-v12*` lie only in the cad folders on the owner's computer, outside the repository.

## Whole house, draft 11 in FreeCAD, STEP and Blender (2026-12-26)

- **Done:** mended plumbing, garden flap on its rubber seat, supports of the air exchanger, strips round the upper garden, outdoor tray and alarm box 2 are drawn. All three programs match on the road and at home, 0 overlaps; whole test set passes. Shared numbers revision 24; revision 25 changes no shape.
- **Read by a fresh separate reader:** fifteen findings; draft 10's last mends hold. **Worst: the flap's rod jammed half open from 12 to 38 degrees, and beside both garden posts lay open gaps of 856 and 538 cm².** Both mended in the drawing by the author, with a test over the whole movement; these mends wait for a second reading.
- **Next, plumbing thread:** the front corner's valve box leaks backward behind the shower's sheets, unseen, and needs a lid, a seal and a tape; the rooms unit's drain needs a trap or flap against cold air.
- **Next, climate and garden threads:** take over the shorter axles (x 2,050), the closing sheets beside the posts, the wider channel and the hatch; the exchanger's filter door has 116 of 565 mm; the upper outdoor tray is a closed basin.
- **Next, wiring thread:** places for the hob's buttons, timers and contactors, the 20 A converters, both outdoor thermostats and the kitchen's frost sensor.
- **From drafts 9 and 10, still open:** handrail 851 of 864 mm, root tray's spout, catch tray, floor tray with leak sensor, fixings of battery and steps, pipes and tanks under the floor, bath door; the battery guard's finer simulations.
- **Files:** `reports/gate-2/house-draft-v11.md` with pictures beside it; the CAD files `th01-house-draft-v11*` lie only in the cad folders on the owner's computer, outside the repository.

## Whole house, draft 10 in FreeCAD, STEP and Blender (2026-12-26)

- **Done:** battery guard version 5, the garden fan's box in place of the drying duct, drinking water over the aisle, the can under the sink and the lift-out walls in the garden tanks are drawn. All three programs match on the road and at home, 0 overlaps. Shared numbers revision 20.
- **Guard version 5 is still unproven.** Seven coarse simulations pass; all ten finer ones have NO RESULT, because the solver crashes on meshes of 77,000 nodes and more. **Next, battery thread:** a mesh that is fine only round the stone, under 68,000 nodes, then the runs once more. The follow-ups `light` and `4` wait for that answer. Five meshes in between, run as an extra, pass at the slot's edge and settle at 9.8% of 12 at 50 kN.
- **Biggest open point, climate thread:** the garden flap leaves about 44 cm² open when shut, and it has to hold back smoke and refrigerant. It needs a stop frame with rubber. The air exchanger still needs something that carries it.
- **Pipes, tank walls and can are drawn as provisional:** the plumbing branch is being mended.
- **Plumbing thread:** tees, valves' pipes, traps, strap; the can meets a hinge arm by 2 to 7 mm on its way out.
- **From draft 9, still open:** handrail 851 mm where US house stairs ask 864 (from memory); the root tray's spout; catch tray 10 mm short; floor tray with leak sensor, before any loop runs; about 2 mm sideways for the folded steps.
- **Read by a separate reader:** twelve findings, the drawing's own ones mended. The mended places wait for a second reading.
- **Files:** `reports/gate-2/house-draft-v10.md` with pictures beside it; the CAD files `th01-house-draft-v10*` lie only in the cad folders on the owner's computer, outside the repository. **To resume here:** join main once pull request 112 and the plumbing branch are in, redraw what plumbing changed, second reading of the mended places. **Next:** flap seal, exchanger's support, pipes and tanks under the floor, fixings of battery and steps.


## Garden's drying: the duct comes out (2026-12-26, morning)

- **Choice, PROVISIONAL (`reports/gate-3/drying-duct.md`):** the exchanger takes its extra air from the rooms through the bath; the garden fan moves into the garden's front wall. Rooms get their whole 60 L/s, no dead end is left, the control cabinet's door opens fully. Humidity 40 to 60% in 95.2 to 99.9% of the hours, as with the duct (SIMULATED, even garden light). **Minneapolis fails at the plants' real light, 93.1% (95 asked), and with one climate unit dead the band holds 1 to 7 points less often than with the duct.** About 1 kg lighter. The page has sizes and places for CAD.
- **Gas fans at the garden's unit:** 118 L/s on paper with a newer fan of the same size, 110 asked, 106 before. **SAF-25 stays unmet:** with every fan off, the case it is judged by, 141% of the burnable limit in the middle at the drinking pump, 25 allowed. No unit's valve is opened before the smoke and gas tests.
- **SYS-010 stays unmet:** 30.4 to 31.1 dBA in the middle of the damp hours, 31.9 in the loudest hour (33.1 if the unit fails to run in short runs), 36 to 37 in the careful case, 30 allowed (CALCULATED).
- **Two separate readers:** fourteen and twelve findings, all worked in; the last corrections were read by their author only.
- **Next:** CAD draws the fan box; shared numbers, wiring, control program and bath door by the list on that page.
## Whole house, draft 9 in FreeCAD, STEP and Blender (2026-12-26)

- **Done:** battery guard version 4, door steps version 2 and the garden's open points are drawn. All three programs match, on the road and set up at home. **Clash check: 0 overlaps for the first time;** the last known one, garden pipe 3532, is gone. Built on shared numbers revision 20.
- **Steps:** one flight for each hand; they fold into 1,344 x 685 x 198 mm as calculated. In the aisle about 2 mm are left sideways, so layout should give the packet more room. The handrail's top stands 851 mm over the treads' front edges; US house stairs ask 864 (from memory). Raising it needs the knee's sum again (steps thread).
- **Guard version 4: nine of ten new runs pass, one FAILS.** The lower frame stays clear of the fire floor under a 45 kN jack in all five places. A 30 mm stone at a slot's edge tears the guard at 36.8 kN of the 40 asked with the finest mesh, 43.6 with the one before, so the true value is still open. **Next, battery thread:** cure for the slot's edge.
- **Garden, for its thread:** the root tray's spout may send part of its water to the walkway side; the catch tray is 10 mm shorter than the rinse bag; the floor tray with its leak sensor still has to be drawn, and no loop runs before that sensor works.
- **Drying duct stays provisional** until the climate thread names its better place.
- **Read by a separate reader:** eight findings, the drawing's own ones mended, the others listed for their threads. The mended places wait for a second reading.
- **Files:** `reports/gate-2/house-draft-v9.md` with pictures beside it; the CAD files `th01-house-draft-v9*` lie only in the cad folders on the owner's computer, outside the repository. **Next:** pipes and tanks under the floor, duct, floor tray, fixings of battery and steps.

## Shared numbers, revision 20: new door steps in (2026-12-26, night)

- **On paper the house is over its limit: 5,745 kg in the middle, 75 over 5,670.** 9 of 10 draws lie between 5,468 and 6,029; really under with 33% odds, through the departure check with 15%. Empty about 5,588 (5,311 to 5,872). Hitch 1,206 kg at 5,670 and 1,223 at the middle weight; the scale may show 1,070 to 1,225. CALCULATED from mostly ASSUMED weights.
- **The new door steps are entered** (DEC-062): rear ones 63 kg for 30, plates on the frame 6, front ones in the truck 74 for 41.
- **20 kg of belongings come out of the plan (DEC-065).** With the steps the likely weights alone added up to 12 kg over the limit. The storage list names 104.5 of the 150 kg booked for the house, so 130 are booked now. Everything on the list still comes along. The owner can undo it.
- **Truck:** 1,924 kg with people, load and hitch, so a door sticker of 4,200 lb is 19 kg too small; 4,500 lb, as SAF-05 asks, leaves 117. The load on its rear axle has to be counted again (loading).
- **Read before merging by an eighth, fresh reader:** sizes and weights held. **The shortfall is larger than first written: two people squeezed onto one side of the lowest tread in the air reach 2.2 of 2.5.** Five such cases now stand apart in `sim/door-steps/flight3d.txt` as unmet, and a test keeps them named.

## Steps at both doors, version 2, mended (2026-12-25, night)

- **Done:** one flight for both doors, treads level on hinged links; gives way for 288 mm when the house sinks, follows for 280 when it rises. The four faults of the second reading are mended, and what a fresh reader found after them. Every part calculated reaches its factor on paper in the twenty-three load cases run, the unmet ones below apart, twist, own weight and a house sliding sideways among them, lowest metal 1.55 of 1.5 (cheek of the handrail's cage). CalculiX (SIMULATED) and our own frame program (CALCULATED) agree within about 12% on stresses above 20 MPa, one small one apart. The reading before merging found sling notch and foot short, a fresh reader after it twist, drag and bolts; all mended, see the page's last tables.
- **Weight, for the shared numbers:** rear steps with holders 63.2 kg instead of 30, frame 5.7 more, front steps in the truck 74.3 instead of 41. House about 5,765 kg in the middle, 95 over 5,670, on revision 19; revision 20 above takes 20 kg of belongings out.
- **Mount of the handrail:** four bolts of 16 through the crossbars; they hold on paper when loose too. Glued plugs, clips, inserts and the post's foot wait for pull tests. Open: real parts for the bolts' lock and insert are to be named. The landing plate's handrail and two people on one side of the lowest tread: see the newest section on the steps.
- **Unmet today:** wet with salt 5,400 ohm to the first tread, 24,000 asked. A wheel caught fast still props up the house. The front steps are lost if the front falls off its legs. **The rear door stays outside the count of ways out until load test, wet test and trials are passed.**
- **Files:** `reports/gate-2/door-steps.md`, `sim/door-steps/`, `tests/test_door_steps.py`, DEC-062. **Next:** CAD, shared numbers, loading plan and SAF-40 by the list on that page, then a first sample.

## Shared numbers, revision 19: start lock in, control program held back (2026-12-25, night)

- **The battery's start lock is in** (DEC-063, `reports/gate-3/wiring-plans.md`). A fresh separate reader built a program of their own from the wiring lines, 520,000 runs: no way past beyond the limits written down. **It stands on a proof that the maker's contactor is open, and that part is still to be found. Until then starting a battery half is forbidden.**
- **New limit from that reading:** the timer KRX has to pull in within 20 ms. With 40 to 150 ms BOX stayed live after a real trip. The page's own walk is blind to this.
- **Open against SAF-45 before the first real start:** a refusing box may be asked again for 60 s; a trip in the 1.5 s after the owner's OFF counts as switched off.
- **Numbers:** relays 63 W, aged battery without heating 57 h (SYS-003 asks 72, unmet), power equipment 161.1 kg. The house's weight list keeps 177 kg for it until cable routes are drawn, so **the house stayed at 5,726 kg in the middle, 56 over the limit,** hitch 1,213 kg at 5,670.
- **Held back: `gate3/controls-4` 4f7c2cd0, the control program.** A simulation only, away from people. A fresh separate reader stopped it, both points confirmed by a second run:
  1. **A standing storm warning goes quiet.** Wind over the limit, "everybody leaves" sounds, then the wind meter's signal sticks: after 30 minutes words and buzzer are gone, only a chirp is left. The last mend brought this in.
  2. **Its page says "Mended" for five cases that still fail** and only chirp now. The worst: a battery cell at 54 °C, two people asleep, no siren and no "get out".
  - Its fault run on paper: **276 failing cases remain, 19 of them silent;** counted again, true. Silent means that no buzzer or text at all was on at the end. Of the 257 loud ones, 81 still break a rule that people have to be told, sent out or woken.
  - Also before it comes in: flash code 8 after heat or gas still allows a start there, SAF-45 forbids it; the dryer is still in it; the contact wire of the battery's own alarm can break unannounced.
- **Decided (DEC-064):** READY stays dark in heat, in cold and for 30 minutes after each stop; every real smoke alarm needs the qualified person; a planned monthly test gets a way of its own, still to be programmed.
- **`gate2/door-steps`** (DEC-062): mended, see the section above.

## House wiring plans, fourth round: a simpler start lock (2026-12-25, night)

- **On paper only, branch `gate3/wiring-plans`, on main 233aede7.** The lock of the third round fell to a second reading, so it was replaced (DEC-063); this answers the wiring point held back under revision 18. **A half now starts only with a permit, spent when BOX is pressed.** Our own OFF gives it back while the box is closed and well; after every other ending the professional's key is needed, one key switch a half. Wins over the section below.
- **Tried:** `lock_walk.py` goes through every order of switching: twelve walks with all parts well, more than a million states each, then with single faults, all 278 in two of the walks and 38 to 40 in the ten others. **No way past, SIMULATED on the plan as written** (`electronics/power/wiring/lock-walk.md`). Older lock, plain latch and a permit that trusts the box's "allowed" contacts FAIL in the same walk; a key for every start holds too, but would call a professional at each departure.
- **What it stands on, still to be found:** two proofs a half that open in the moment the maker's contactor opens. **Until it is found and tried with every kind of trip, nobody starts a half by these sheets.**
- **Numbers now:** relays and contactors 194 (170), 63 W off the grid (56), power equipment 161.1 kg (159.6), bedtime needs 7.2 of 7.3 kWh with 0.1 to spare, aged battery without heating 57 h (58). CALCULATED.
- **Checked:** two fresh separate readers one after the other, five and then four real weak points, all mended and walked again. The last corrections were read by a third, see above.
- **Next:** ask the maker for that contact once contact is allowed; parts list (proofs, key switches, probes, tapes, heat loops for each way); copy to the owner's computer.

## House wiring plans, third round: start lock, fan switches, roof edge (2026-12-25, evening)

- **On paper only, branch `gate3/wiring-plans`, on main 87362d45.** After heat, battery gas, water or fire at the batteries, a drop-out nobody switched, or a box that refuses, START and BOX of the half stay dead until a professional turns a key inside the closed bay (SAF-45). A power loss, a dead sensor or a broken wire locks too. Tried by `wiring.py`: 15 cases with every single fault. **Overtaken: a reader got past this lock, the fourth round above replaces it.**
- **Price:** a false alarm of a battery sensor or one loose wire needs a professional; winter storage needs the service plugs pulled, or both batteries are empty in about three weeks and lock. Smoke alone leaves the lock open on purpose.
- **Settled:** lamp FULL in the START button, LOCKED beside it, READY only in the cab. Shore plug before the start, then half A, half B, meter after each. The person at the red switch stands beside the corner; under the raised part is forbidden.
- **Climate's points are in:** an air switch at each of the seven gas fans, two groups on two supplies, garden lamps off at 30 °C, garden flap with the exchanger's fast step. The dryer is out of the electrical load list; frost heater on half B, only with air flowing. SAF-25 stays UNMET.
- **Roof leads at the edge:** four ways compared; a rounded glass-fibre saddle, bend 45 mm, with a fine-stranded lead for 120 °C (`roof_edge.py`, `roof-edge.svg`). Shell and roof have to check strength, warmth and the wire ends beside it.
- **Numbers now:** relays 56 W (49), power equipment 159.6 kg (157.9), aged battery without sun and heating 58 h (61), bedtime mark stays 90%. These win over the sections below.
- **Checked:** a sixth separate reader, 12 findings, among them three ways past the first lock; mended and tried again. The corrections still need a second reading.
- **Open:** maker's answers on the box's contacts (if "allowed" rests closed, every start would lock), second probes, tapes and heat switches for the parts list, `interfaces/loads.yaml` and parts list still carry the dryer, yearly runs with 56 W and the new drying, copy to the owner's computer. **For the control program:** list in the report. **Next:** second reading, then paused.

## Shared numbers, revision 18: garden's open points; two branches held back (2026-12-25, late evening)

- **On paper the house was over its limit then too: 5,726 kg in the middle, 56 over 5,670.** 9 of 10 draws lie between 5,451 and 6,007; really under with 37% odds, through the departure check with 17%. Empty about 5,549 (5,274 to 5,830). Hitch 1,213 kg at 5,670 and 1,225 at the middle weight; the scale may show 1,070 to 1,225. CALCULATED from mostly ASSUMED weights.
- **Entered:** garden rack 98 kg (85 to 110) for 101, catch tray under the eye rinse 1, full marks of the garden's tanks 40 / 38.9 / 30.5 L with the pump at rest, lamps over trays and vines 400 W on 28 V. The garden's top stays in the weight list as it was: the new 13.7 kg contain a rail that the front already counts.
- **Held back after a second reading by a separate reader:**
  - `gate3/wiring-plans`, the battery's start lock: ways past it exist on paper. A box that refuses and is switched off within 60 s stays unlocked; in the 6 hours after frost a refusing box never locks, and a tripped half can be started again until its drop-out is reported; three single faults do the same. **Until it is mended the rule rests on people** (SAF-45, handbook page 18).
  - `gate2/door-steps`: mended on the same evening, see the section above.
  - Their numbers wait with them: relays 56 W, power equipment 159.6 kg, 58 h without sun, steps now 63.2 and 74.3 kg, the new limits for SAF-40 and HZ-75, the dryer in `interfaces/loads.yaml`.
- **Open from the garden, for others:** the front post with the tank ring pulls 5.6 of 5.3 kN (shell); the kitchen's drinking water pipes have no room behind the garden (plumbing); the leak sensor must stop pumps and valves by wire before any loop runs; no acid aboard before a 25 L catch for rinse water has its place.

## Revision 17, and the house weighed before (2026-12-25, night)

**Its weights are overtaken by revision 18, above.**

- **On paper the house is still over its limit: 5,729 kg in the middle, 59 over 5,670.** 9 of 10 draws lie between 5,454 and 6,010; really under with 36% odds, through the departure check with 16%. Empty, without water and belongings, about 5,552 (5,277 to 5,833). 18 kg lighter than before: dryer 24 out, garden duct and flap 3, trays 1 and battery guard 2 in. CALCULATED from mostly ASSUMED weights.
- **Hitch 21.4%:** 1,212 kg at 5,670 kg, 1,225 at the middle weight, exactly the most the scale may show. Range 1,070 to 1,225, house level.
- **Entered in `params/th01.yaml`:** no separate dryer (DEC-061), garden beds 4.11 m² (`beds_plan5`; the older `zones` stay until the moisture and twin studies are run again), food 343 / 205 / 32 g a day, climate machines 27 W on standby, relays 49 W, battery 530 kg, 0.030 m² of slots in its guard. The guard's 22 runs have been done since (section below).
- **Rules:** window ladders are forbidden in wind above 10 m/s except as a way out from fire, smoke, gas, strange smell or carbon monoxide (SAF-40); an air contact for each gas fan, no flame within 2 m of a climate unit, slow fan step forbidden until the gas test (SAF-25).
- **Safety mismatch settled:** the wiring plans' flash table allowed a battery restart after heat or gas once the cause was gone. It now forbids it, as the owner's page 18 does, and SAF-45 says so too. The lock in the wires is drawn since (section above).
- **Fails today:** SYS-001, SYS-003 (61 h aged without heating, 72 asked), SYS-010 (31 to 33 dBA on damp nights, 30 allowed), SAF-25 (58% of the burnable limit in the stream, 25 allowed; 141 at the drinking pump with every fan dead, where the tray makes it worse than the 115 without; the garden's gas fans give 106 L/s, 110 asked), SYS-004 in Minneapolis (92.5%, 95 asked).
- **Checked:** one separate reader rebuilt the weight and hitch with own draws and got the same; gaps found in the gas figures, the gas fans' parts and the battery restart are worked in, second reading still due.
- **Open:** electrical draws an air switch for each gas fan (the sheets have two a unit); energy, moisture and towing studies still run on older numbers; `interfaces/loads.yaml`, parts list and cost still carry the dryer; watts of the garden fan at 60 L/s; rear dirty tank 63 L.

## Food in floor plan 5, with the shared drying (2026-12-25)

- **CHECKED AGAIN 2026-12-28, against shared numbers revision 29: 343 / 205 stand if the hookup carries the house's own extra power too (340 / 203 with every change), about 1,150 / 960 kWh a year more. Out of the same limit food falls to at most about 282 / 173, and without extra power to at most about 12.** Cause: safety relays and climate standby, 94 W more day and night. Skylight box, trays, lamps at 28 V and the drying without its duct cost 5 g or less each. A separate reader read it; the household list under these sums is still the older house's and probably 2 to 4 kWh a day too small, so the inside figures are upper values. `garden/still_true.py`, last section of `reports/gate-2/plan-5-food.md`. **Next:** energy study with one renewed household list, then food once more; relays that draw less.
- **Result, CALCULATED from ASSUMED yields:** g a day on a hookup / at most 4 kWh a day extra / without extra power: **343 / 205 / 32** (12 since the check above), if the hookup also gives the drying's extra power; **316 / 198 / 32** if it comes out of the same limit. Garden lamps full, drying from 53% all year. A separate dryer would give 357 / 205 / 34, none and lamps at 60% 277 / 196 / 32. So 66 of the 80 g come back. The older plan gave 412 / 208 / 31.
- **Power from outside, mean, as counted then:** 5,040 / 2,400 / 980 kWh a year on top, 4,330 / 2,290 / 980 inside; now 6,190 / 3,360 / 1,630 and 4,720 / 2,840 / 1,630.

- **OVERTAKEN on 2026-12-28 by "Food on the renewed household list" at the top of this page:** 343 / 202 if the post carries everything, 202 / 160 / 0 with 12 / 4 / 0 kWh a day set aside. The figures below use the older household.
- **Result, CALCULATED from ASSUMED yields:** g a day on a hookup / at most 4 kWh a day extra / without extra power: **343 / 205 / 32**, if the hookup also gives the drying's extra power; **316 / 198 / 32** if it comes out of the same limit. Garden lamps full, drying from 53% all year. A separate dryer would give 357 / 205 / 34, none and lamps at 60% 277 / 196 / 32. So 66 of the 80 g come back. The older plan gave 412 / 208 / 31.
- **Power from outside, mean:** 5,040 / 2,400 / 980 kWh a year on top, 4,330 / 2,290 / 980 inside.
- **Fails:** Minneapolis holds the humidity band 92.5% of the hours at the light these plants get (95 asked); lamps at 80% mend it for 18 g. With 4 kWh a day Denver (93.5%) and Phoenix (91.5%) miss it on the dry side. Silent nights cost 3 to 5 g but leave Atlanta at 79% and Minneapolis at 87, lamps trimmed and at the light these plants get; the climate study's 78 and 87.5 are for even light all year.
- **More shoots:** 0.4 m² bring +29 g a day on a hookup, for 14.7 kg of bought pea seed a year (1.2 kg a month aboard): 40 g of dry seed a day, more than the gain. Advice: stay at 0.5 m².
- **Open:** water a real climate unit catches per kWh (if 1.3 L, 299 g inside the limit or 730 kWh a year more), yields, noise, SAF-25.
- **Read by a separate reader:** findings worked in and run again, pages read a second time and mended; the sum inside the limit waits for an independent check.
- **Files:** `reports/gate-2/plan-5-food.md` with the number changes, `reports/gate-1/food-choices.md`, `garden/plan5_food.py`, `garden/new_drying_climate.py`. Its number changes are in revision 17. **Next:** weigh the water at a real unit.

## Owner's handbook after the evening design (2026-12-25)

- **Done:** towing range, READY lamp, both doors' steps, START and BOX (new page 18), jack spot, garden drying, bed windows in wind. The rule that a fire engineer judges the battery's gas before anybody sleeps aboard stands on every page that speaks of sleeping there. 39 pages.
- **Checked:** by one separate reader, 13 findings and 2 doubts, all worked in; the corrections still need a second reading. Nothing on the pages has been tried.
- **Open, for the designs' owners:** seven points at the end of `reports/gate-4/owner-guides.md`; the first: two different lamps are called READY.
- **Home server:** its list of open points now holds the steps at both doors, so its sleep page keeps saying no. It still has to ask about them.
- **Next:** wiring and layout settle their points, then a second reading. Still to be copied to the owner's computer.

## Wording of all pages (2026-12-25)

- **Done:** the owner's wording rule (DEC-060) stands in `CONTRIBUTING.md`. Front page, safety page, this page, handbook, build guide, order sheets, parts pages, picture captions and the status lines of about 500 reports now say what a thing is and what comes next.
- **Unchanged:** every limit and number. The handbook's limits were read by the home server's program before and after, with the same result. Emergency lines that need a plain "do not" keep it.
- **Checked:** a separate reader went through the pages people use and a sample of 450 changed report lines, and found about 50 lines that had lost meaning, two of them dangerous (a live house called for in a wiring step, a pull test against the house). All mended, the same patterns searched everywhere; a second reader compared the mended lines with the old wording, found both dangerous ones right and about 20 smaller slips, mended too. Tests: 1,995 passed, 1 failed (a read-only check that fails only for an administrator account), 36 skipped.
- **Still to do:** the technical text of older dated reports, when each is next edited; the control program's files and four of its reports, after its fault run; the home server's screens, with its next long run; `params/th01.yaml`, by its own thread. Pictures get their new captions at the next rebuild on the owner's computer.
- **Files:** `CONTRIBUTING.md`, `decisions/DEC-060.md`. Still to be copied to the owner's computer.

## Drying the garden's air (2026-12-25)

- **Chosen, provisional: no separate dryer.** The two climate units and the house's fresh-air exchanger dry together, with a better control: drying starts firmly at 53%, damp rooms are warmed to 24 °C, the exchanger draws 30 L/s more from the garden by day, garden fan 60 L/s, garden lamps full. SIMULATED: 95.2 to 99.9% of the hours at 40 to 60% humidity in five cities (95 asked). About 3 kg, 0 to 6 kWh a day more than a dryer.
- **Fails today:** noise. On damp nights about 31 to 33 dBA at the pillow, 30 allowed. With silent nights Atlanta falls to 78% and Minneapolis to 87.5.
- **SAF-25 stays open and matters more:** the units' fans run for many more hours, and a leak in that stream reaches 58% of the burnable limit on paper. The gas test with the fan on comes first.
- **Waits for proof:** litres of water a real unit catches, water in the exchanger's core, the bed as a room of its own, sweating windows. With one unit dead the house gets too damp: garden lamps down the same day.
- **Read by a separate reader:** nine findings, worked in, everything run again; the second version waits for a reader.
- **Changed too:** the climate unit's stream touches the leak tray's lip from 31° down, 39 was given before.
- **Files:** `reports/gate-3/garden-dryer.md` with options and number changes, `sim/moisture/air_dryer.py` and `.csv`. **Next:** food counts again with full lamps; CAD draws duct and flap; controls and plumbing take the rules. Still to be copied to the owner's computer.

## Stronger guard under the floor battery, version 5 (2026-12-26)

- **Simulated:** nine of version 4's ten runs pass. The battery's frame, 8 mm lower, keeps clear of the fire floor under a jack: 3.8 mm spare or more.
- **One FAILS:** a 30 mm stone at a slot's edge tears the 2.5 mm sheet at 36.8 kN, 40 asked.
- **Cure, CALCULATED:** top sheet 3 mm, about 43 to 45 kN, +2.3 kg. Guard 41 kg, battery 533, slots 0.0300 m². Eight ways compared.
- **New tear rule:** strain averaged over a fixed 2.5 mm, limit 12%, so that every mesh gives the same answer.
- **Files:** `reports/gate-3/battery-guard.md`, `sim/floor-pack-road/guard_mg5.py`, `guard_mg.yaml`, `lower_frame.yaml`. **Simulated since:** all twelve fine runs of the 3 mm sheet hold 50 kN, 40 asked, with 10.1% of 12 at most. Seven proof runs confirm the mesh. PASS over a slot, between two slots and on a runner; **at a slot's edge it holds just at the edge of our mesh rule** (9.8% of 10, with rounding 8.6 to 10.9), and single peaks still climb. 2.5 mm is out, 40.2 kN and falling. 3 mm stays the provisional choice; the 12% rule is ASSUMED, by the old rule it may FAIL at 38 to 39 kN. **Next: a press test on a real piece, before building.**
- **Stays from version 4:** four steel feet in the front legs, sleeves of yield 640, packers at fitting for 280 mm over the road, a look at the fire floor after every lift until a real one is measured.

## Refrigerant leak above the dosing machine (2026-12-25)

- **Chosen to test next, safety unproven:** a small sloping tray with fans under each climate unit, about 1.5 kg more in all. If the gas is caught and takes a minute to come out, it is at most 41% of the burnable limit in the middle of the stream, 56 with one fan dead. The rear wall has room for the unit only here; R-410A is sold out at the sellers read, 7 kg heavier and tied to old stock.
- **SAF-25 stays unmet.** All fans dead: 101% at the pump, 141 in the middle, somewhat worse than without a tray. The unit's own slow fan: up to 96, so that step is forbidden until tested. No valve opens before the smoke and gas tests.
- **Garden front's slot of 866 cm² is enough,** 430 must stay free; the floor gap stays closed; the garden's lamps go off at 30 °C.
- **Dryer: overtaken by the section above.** Neither the garden nor a box under the floor works. Humidity then holds in 77 to 94% of the hours with garden lamps at 60%, 95 asked; less food, still to be counted; 24 kg less.
- **Still to prove:** everything; whether the tray catches the gas, whether the unit's louvre hits it, noise (29.5 dBA of 30), the breathing limit of R-454B. A separate reader found ten mistakes, worked in, second reading still due.
- **Files:** `reports/gate-3/gas-leak-fix.md` with the number changes, `sim/moisture/leak_tray.py`, `short_house.py`. **Next:** food at 60% lamps, CAD draws the trays, the unit's own drawing, then a mock-up.

## Shell version 1 (2026-12-25)

- **Frozen, on paper:** `reports/gate-2/shell-version-1.md`: least the skin must have (11 GPa, 150 MPa), plates for fixing things with their spacing, ladder places, front door corner, hood opening, wind values. Older numbers for these in `deck-shell.md` and `ground-anchors.md` no longer count where they differ.
- **Rechecked the same day** with frozen floor plan 5, the 524 kg battery under the floor and frame version 1; those values are at the top of that page and win. An error was found: strips of calculation cells 3 to 10 mm wide showed stress that is absent in reality. The front door's corner (1.14) and the hood opening (1.52) were strong enough all along; the hood needs no patches, 11 kg less.
- **Weakest now:** severe storm on the empty house with all glue torn: the frame's light cross-member behind the neck 1.05 to 1.09, floor foam 1.36. Rail glue starts to peel at 0.24 of that storm.
- **Must change in the drawings:** 16 fixed back-up bolts a side on brackets at the frame's webs (still to be designed); glass-fibre strips as channels with 40 mm flanges on the outer faces of both skins; the skylight's frame through the roof, glued to both skins; bed floor 67 mm thick.
- **Safety-critical:** the strip under the three escape windows; it needs a pull test. Sleeping only up to a forecast gust of 8 m/s, everyone out before a real 15; ice, packed snow and slick mud are forbidden ground.
- **Read by a separate reader,** eight findings worked in, second reading still due.
- **Open:** brackets for the back-up bolts, rail glue step by step on the new frame, **the guard under the battery FAILS** (a stray jack, a stone or one missing sleeve tears its 2 mm sheet), door latch bolts, foam beside the rail under the garden (about 110% of what we allow), pull tests. Done in the cloud: still has to be copied to the owner's computer.

## Are the ground panels worth it (2026-12-25)

- **Result, SIMULATED:** if any, four boards on the wet grass way. They save about 80 days a year that need a hookup (mean of five cities), eight save about 100, two about 60. Four: 98 kg, $3,800 to 5,300. Eight: 191 kg, $7,100 to 9,200.
- **The rule stays: no ground panels connected outdoors.** Buy nothing before the bench test; the weight must be found elsewhere first.
- **Still to prove:** snow, wind days and absence are left out of the count; prices partly assumed; the twin's run still needs a review separately.
- **Files:** `reports/gate-2/ground-panels-worth.md`, `electronics/ground-panels/worth.py`, `twin_boards.csv`, `tests/test_ground_panels_worth.py`. Made in the cloud: still to be copied to the owner's computer. **Next:** bench test only, if the owner wants it.
- **Wet limit:** 30 V holds in the US pool rule for smooth direct current, 15 V in the international rules. Under 15 the wet grass way fails, and smooth current after a converter fault is still to be shown. Electrical accepts it for a bench test only; connecting stays forbidden (`ground-panels-wet.md`).
## What runs around the clock off the grid (2026-12-25)

- **Result, on paper:** about 203 W run day and night, 5.4 kWh a day out of the battery; two fifths protects people and stays on. Three loads were forgotten (climate units waiting, bed door holder, earth-leak sensors), two counted too high: with the five habits 125 normal and 153 hookup days instead of 130 and 149. Two MG battery boxes would make it 118 and 162.
- **Decided by the coordinator, provisional: about 12 normal days a year won (SIMULATED), 138 normal and 141 hookup:** inverters in economy setting after a test, travel and garden controllers asleep, relay coils at lower holding current, a frugal board for the home server. Taps shut at night is a sixth habit the owner may switch on, only on battery, off unless chosen: 143 and 134. Frugal boards for the safety controllers: later. One inverter instead of two at night was already in the plan.
- **Still to prove:** most watts are ASSUMED; the climate units' draw while waiting and the battery box's own use are still unknown. **Next:** owners answer; every fuse measured on the bench.
- **Files:** `reports/gate-2/standing-loads.md`, `electronics/standing-loads/`, `tests/test_standing_loads.py`. Made in the cloud: still to be copied to the owner's computer.

## More normal days off the grid (2026-12-25)

- **Result, SIMULATED:** four habits and settings (less warm sink water and shorter showers, dish 5 hours a day, in saving mode a shower every second day, empty garden corner 12 to 30 °C) win 25 normal days a year and save 21 hookup days, mean of five cities. Panels of 540 W on the same six roof places would win about 75 more, but **fail our wind rule as sold.**
- **Still to prove:** hot water once a day in the saving mode (germ rule), damp on saving days, a way to hold stronger panels, halves that share evenly. Everything is still to be measured.
- **Files:** `reports/gate-2/more-normal-days.md`, `electronics/normal-days/`, `tests/test_more_normal_days.py`. Made in the cloud: still to be copied to the owner's computer. **Next:** roof mounts look for a way to hold 500 W or more a place.
## Second reading of the controllers' safety program (2026-12-25)

- **Version 2 of the program at f1f3ec2 failed its reading:** of the eight alarm rules decided tonight one holds, and only while the wall panel is alive. Worst: after a battery gas alarm and a silent panel the program asks for fans, heating and hob again after 10 seconds.
- **Files:** `reports/gate-3/controls-2-second-reading.md`; 60 tests on branch `gate3/controls-2-tests`, 53 of them fail on purpose until the program is mended (SIMULATED).
- **Still to prove:** what the stop relays do in a power cut. Everything is still to be built; an expert still has to read it.
- **Next:** controls takes the tests in with its fix, then a second reading again.
- **Result, SIMULATED, germ rule kept (water hot all day):** today's plan has 107 normal and 170 hookup days a year, mean of five cities. Five habits and settings (less warm sink water and shorter showers, dish 5 hours a day, on saving days a shower every second day and air dried to 53%, empty garden corner 15 to 30 °C) make it 130 and 149. **This replaces 112 / 148 and 137 / 127,** which counted water heated once a day.
- **Stronger roof panels: no.** Nine panels of 445 to 555 W read, none shown to hold SAF-08. The nearest, 505 W thin glass on 19 strips, reaches 2.05 (1.39 in the upper wind), needs 35 kg, 15.4 A and a narrower skylight and leaves no room for the wires of the second hold. It would win about 50 days. Today's 430 W panel stays.
- **Still to prove:** everything on paper; how the makers tested; that people keep the habits. Everything is still to be measured.
- **Files:** `reports/gate-2/more-normal-days.md`, `stronger-roof-panels.md`, `electronics/normal-days/`, `tests/test_more_normal_days.py`, `tests/test_stronger_roof_panels.py`. Made in the cloud: still to be copied to the owner's computer. **Next:** the twin reruns the package; the owner may let us ask two panel makers.

## Front page for the open-source release (2026-12-25)

- **Draft in `README.md`,** for a stranger. No release made, no tag, no license changed. Checked by one separate reader: 12 findings, acted on; the corrected page still needs a second reading.
- **Found on the way:** `reports/gate-4/before-people.md` still counts the diesel heater, which is out; the clean rebuild on record is an older, shorter list of 25 steps; the repository has a first name on several pages.
- **Next:** repeat the figures when the chosen house is drawn; the owner's yes before any release. Still to be copied to the owner's computer.

## Weight run before this one, with frame version 1.1, and new rules (2026-12-25)

**Its weights are overtaken by revision 17, at the top.**

- **On paper the house is over its limit: 5,747 kg in the middle, 77 over 5,670.** 9 of 10 draws lie between 5,471 and 6,028; really under with 32% odds, through the departure check with 14%. Empty, without water and belongings, about 5,570 (5,294 to 5,851). CALCULATED from mostly ASSUMED weights. No savings hunt, by the owner's word; the scale decides and things come out in the order of `reports/gate-1/gooseneck-weight.md`.
- **Checked:** one separate reader, 11 findings worked in, second reading still due; own draws gave 5,749.
- **The trailer study's 5,630 is the sum of likely weights;** the same sum here is 5,648. The middle is higher because most parts can only turn out heavier.
- **Hitch 21.4%:** 1,215 kg at 5,670 kg, 1,232 at the middle weight. The scale must show 1,070 to 1,225, house level.
- **`params/th01.yaml` revision 16.**
- **New rules:** SAF-50 (READY stays dark in strong wind, with straps or steps on, with a dead fire board, a warm cell or any alarm), SAF-40 (steps at both doors before anyone sleeps, 2.8 m free behind the house, one person at a time on a hanging flight, a flight gives way when the house sinks, nobody goes back for the main switch), SAF-38 and SAF-05 (hitch range, nothing packed at the front wall or on the bed deck), SAF-30 (5 mph in every bend above 10 m/s). New hazard HZ-75. None of them is met.
- **Open:** the program still has to learn SAF-50 (controls); how a locked flight gives way (layout); a place in the truck bed for the front steps, 41 kg, and table and stools, truck or aisle (loading plan); garden areas after the food rerun; rear dirty tank 63 L.

## Floor plan 5, newest frame and battery in the shared numbers, house weighed again, older (2026-12-25)

- **On paper the house is now right at its limit: 5,675 kg in the middle, 5 over 5,670.** 9 of 10 draws lie between 5,404 and 5,951; really under the limit with 49% odds, through the departure check with 25%. Empty, without water and belongings, about 5,496 (5,225 to 5,773). CALCULATED from mostly ASSUMED weights. The owner's word stands: no savings campaign, the scale decides.
- **Over 5,670 on a scale it stays parked until enough is out** (SAF-05). The first 100 kg, easiest first: `reports/gate-1/gooseneck-weight.md`.
- **Hitch about 1,217 kg, 21.4%, limit 1,225 shown.** Rough range 1,140 to 1,290. Older counts were too low. Planned axle place 5,610 mm behind the pin, drilled only after weighing. Sway still has to be run there.
- **`params/th01.yaml` revision 15:** raised floor 1,994, dosing machine from x 3,206, garden window 2.15 m², drinking tank 165 L, axle tubes from z 230, battery from x 2,763, weights.
- **72 hours without sun are out of reach (SYS-003):** 63 aged without heating, 23 in a Minneapolis January (wiring study, by hand).
- **Done since, see above.** It waited for the frozen `chassis/frame-v1.yaml` (branch `gate1/neck-frame`). Then: put its weights into `sim/weight/chosen/items.yaml` and `frame.py`, run `weights.py`, `balance.py` and `panels.py` once more, carry the results into the shared numbers and this page, and check the list of the first 100 kg against the new hitch load.
- **Controls simulation:** its house now starts at 90% of the limit, as on the newer controls branch. The shared numbers' likely house would be stopped by its own departure check, which is right.
- **Open, layout:** floor plan 5 straps table and stools (14 kg) in the aisle, DEC-040 has them in the truck.
- **Still to be entered:** the rear dirty tank (63 L) and the garden areas wait for plumbing and the food rerun; energy, moisture, food and sway still have to be run on these numbers.
- **Checked:** one separate reader, 6 findings, worked in; the corrections still need a second reading.

## The house without its diesel heater, and small updates of rules and numbers (2026-12-25)

- **Next free numbers:** see the newest section on this page; the thread that keeps the rules hands them out (DEC-059 is the garden's pipe routes).
- **The diesel heater is withdrawn (DEC-058).** Failure table counted again: **70 of 113 failures can alone hurt somebody or stop something needed; 20 can stop the heat,** because heat now hangs on battery, inverter A and the rooms' unit, and a refrigerant alarm stops both units. SYS-006 and SAF-22 stay unmet; the owner's yes to a weaker SAF-22 is still open. Still open: a snowstorm that takes the post and closes the road.
- **New rows:** a dead shore power post in frost (P29), gas fans that stand still (C32). **Dropped protections:** P-31, P-32, P-58, P-59; new P-70 and P-71. 67 protections, 44 without a part.
- **Refrigerant (SAF-25), still unmet:** the closed garden stays free of climate units, own sensors, at 3% for a minute compressors off and everybody out, at 10% also "gas, get out", a gas fan at each unit that always runs (110 L/s, still to be put into floor plan 5), hob without power while a unit runs. The limit of 25% counts with fans off; today a one-minute leak gives 34 to 54% on the room floor and about 71% on average, 100% in the middle, on the worktop under the garden's unit.
- **Cold, stricter:** on shore power people sleep only above a forecast low of 0 °C with both climate units, +5 °C with one (SYS-006), until a test shows how much warm air the units draw back in; then -5 and +2. On battery 10 °C as before.
- **Humidity (SYS-004):** 94.3% (Phoenix) to 99.5% of hours in the band, 95 asked. Partly met, still to be shown.
- **Wind when parked (SAF-17), final limits:** no sleeping above a forecast gust of 8 m/s, everybody leaves at a measured 12, all out before 15; forbidden on ice, packed snow, slick mud, soaked or soft ground, or with one of the six straps lost or loose. The hazard list no longer speaks of ten anchors: the frame has places for six.
- **Garden damp in winter (SAF-20):** limit follows the outdoor temperature, 70% at most.
- **`params/th01.yaml` revision 14:** floor 845 mm above the road (was 837), raised floor 1,908, roof 3,407 without panels, axle tubes at 238 are the lowest point, battery length 658 from x 2,741, 22 W for climate machines on standby and their small fans (still missing in the daily sums).
- **For the owners of other files:** door steps, sills and ladders are 8 mm higher above the road; `sim/fire/` still uses 837 (no result changes by it, hand judgement); part S-25 in the parts list, `interfaces/mismatches.yaml` M-45 (still 22 m/s), control signals, drawings and handbook pages still name the heater.
- **Checked:** one separate reader for safety, 12 findings, all worked in; the corrections still need a second reading, and so do the climate figures of floor plan 5 put in after them.
- **Water by hand (SYS-006):** 4 L may also come from a canister kept full aboard, so the tank needs no tap over the battery; the sealed 12 L of SAF-43 stay besides it. The smaller drinking tank, 170 L instead of 200 (gate2/quick-drain), is entered with floor plan 5.
- **Open:** axle place (waits for frame version 1), floor plan 5's numbers, garden values after the food rerun, battery 524 kg and garden panels about 9 kg (both with the frozen frame and floor plan 5), places for gas fans, garden fan and dryer (layout).

## The chosen battery in the shared numbers, and stricter rules (2026-12-25)

- **`params/th01.yaml` revision 13 holds the battery of DEC-055:** two MG RS230, 23.6 kWh, 515 kg with frame, guard and pipes, sizes and places in `battery_pack`. Weights and hitch load from the weight study: likely 5,520 kg, middle about 5,609, hitch about 1,160 kg. **Axle place, 72 hours without sun and the control study still have to be redone with it.**
- **New danger HZ-73 and rule SAF-49: a wheel burns under the house while people sleep.** Proof that they get out in time is missing today.
- **Stricter, all provisional:** everybody out before a gust of 15 m/s, no sleep above a forecast of 11 m/s on wet or 13 on dry ground (SAF-17, being counted again). Sleep on battery only above 10 °C; on shore power down to a forecast of -5 °C with both units and +2 °C with one, bed door open and bed fan running (SYS-006). Nobody sleeps in the raised bed before its self-closing door is fitted and tried (HZ-74). Shoots always cooked (SAF-19). Ways out in a battery fire (SAF-01).
- **Fixings (SAF-08):** loads one at a time, 0.5 g rearward added, all together at 60%.
- **Open conflict:** the cold limits need the bed's door open, the smoke door shuts on an alarm. Then people leave; nobody sleeps behind it shut in the cold.
- **Next:** failure table without the diesel heater; garden values after the food rerun.

## Shared numbers of the shorter gooseneck, wind, no burner, battery (2026-12-25)

- **`params/th01.yaml` revision 12 is the shorter gooseneck.** A separate reviewer compared all 57 weights and the sizes with their sources: nothing lost, nothing counted twice. His worst finding was in the control draft: **the READY lamp could light with an overloaded truck.** It now counts the 350 kg that ride in the truck, and each tank by itself. The big fault matrix of the control study still has to be run again.
- **Wind limits for towing** (SAF-30), by the highest gust in the forecast: nobody sets off above 10 m/s (22 mph). Provisional, simulated, no test. **SAF-30 is unmet:** a wheel lifts at 0.49 g against 0.5, and a side gust of 20 m/s at 55 mph FAILS.
- **Hitch:** the scale shows 18.8% or more and 1,225 kg or less. Planning figures, the frame's neck is still too weak.
- **No burner and no fuel aboard** (SAF-23, SAF-42). The diesel heater is out of the design. The two climate units on one battery are the only heat, so in frost a vehicle, tried the same evening, is the other one (SAF-43). **SAF-22 is unmet;** a weaker promise waits for the owner's yes.
- **Battery, the owner's choices:** about 27 kWh of lithium, always on board (DEC-052); a finished flat pack low in the floor (DEC-053). **Sleep aboard with it only after its gas has a way out whose blocking is always noticed** (HZ-72, SAF-01).
- **New rule SAF-48:** dirty tanks are proven empty, part by part.
- **Open:** heater rows in the failure table and in the list of protections (P-31, P-32, P-58), its drawings, parts, signals and handbook pages; a ticket from a truck scale above 12,250 lb shown (SAF-05).
- **Next:** the owners of climate, controls, handbook and CAD take the heater out; the failure table is counted again.
## House wiring plans, second round: reset, switch place, climate rule (2026-12-25, 10:10 UTC)

- **On paper only, branch `gate3/wiring-plans`, built on PR 106.** Main switch on the bath wall, power bay with two screwed panels, START and BOX buttons for each half inside and outside.
- **A tripped battery box is set back from outside the bay:** START, about 5 minutes of filling, then BOX. Only if the fault code is known and harmless; the alarm board that keeps the code is still to be made.
- **A mistake of the first round is mended:** no start would have held with the real box. **Climate's rule is in:** gas fans run on at refrigerant; smoke, battery gas, unknown gas and carbon monoxide stop all fans and both units; drinking pump, its lamp and the dosing machine go off together at 3%.
- **Numbers now:** relays 49 W (41 before), power equipment 157.9 kg (155.6), aged battery without sun and heating 61 h (63), bedtime mark stays 90%. Newer ones: third round, at the top.
- **Checked:** `wiring.py` tries every single broken wire, stuck contact and stuck relay; a fifth separate reader, 12 findings, worked in or open; corrections still need a second reading.
- **Open:** maker's answers on the box, roof leads at the roof's edge (bend too wide for the pocket), relays for real direct current, lid on breaker panel and reset box (0.18 m from the door hole), handbook routine 2, CAD, copy to the owner's computer. Paused.

## House wiring plans, SAF-02, SAF-14, SAF-49, SYS-003 (2026-12-25)

- **On paper only:** nine sheets, E1 to E9 (`electronics/power/wiring/`), tried by a program for every single broken wire, stuck contact and stuck relay. No single one keeps a danger running, except a stuck lamp switch. Four readers, 27 findings; the last corrections still need a second reading.
- **Found:** 72 hours without sun is out of reach: aged battery 63 h with no heating at all, 23 h in a Minneapolis January. On battery the bedtime mark of 90% holds, with 0.2 kWh to spare. Relays take 41 W off the grid instead of 12. Alarm box 1 moves above the front door. Usual solar wire is too weak for the heat under the roof panels.
- **Weight:** power equipment 155.6 kg, was 153.8, now without the battery's own parts.
- **Still to be drawn:** double earth link, exit lights, minus wires. `one-line.svg` still shows the old packs. The yearly runs still have to be redone with the new relay power.
- **Files:** `reports/gate-3/wiring-plans.md`, `electronics/power/wiring.yaml`, `wiring.py`, `three_days.py`, `tests/test_wiring.py`.
- **Next:** roof thread judges the wire lane and the steel hooks; layout moves box 1 and draws the lead holes 32 mm; handbook corrects card 11; requirements decide on SYS-003 and the 95%.
- **After the fix (0281c6a):** the seven rules hold, all 60 tests pass. It may go to main as a simulation only; keep it away from people. Eight new findings, worst: the knob at Maintenance hides water in the battery; one stuck road contact takes the heat.
- **Next:** controls mends the eight (nine tests on the same branch); the home server learns the new alarm texts.
- **Paused 2026-12-25, 07:45 UTC:** the order to go on stands at the top of "Open" in `reports/gate-3/wiring-plans.md`.
- **Next:** the openings for the roof leads go into the roof thread's pull test; layout moves box 1 and draws the lead holes 32 mm; handbook corrects card 11; requirements decide on SYS-003.
## Whole house drawn on floor plan 5, second draft (2026-12-25)

- **Result:** 575 part numbers, 1,092 placed parts in FreeCAD, STEP and Blender from one source, on the frozen plan 5 and frame version 1; the three match in all 36,072 checks. Ten pictures, interior first.
- **Failed:** one conflict, the high shelf's return pipe runs through the dosing machine's road holder near the sun wall. The first draft had 41 kinds.
- **Battery:** drops out with 3 mm to spare, only with nothing fitted on its gas outlet; its ring passes the glued angles by 1 mm, which is too little to build.
- **Still to be proven:** strength, tightness, reach, order of building. No separate reader yet. Drawn mass covers only the drawn parts, the house weighs more. On Onshape from v1.0.0 on, by decision.
- **Files:** `reports/gate-2/house-draft-v5.md` (checks, blocks, missing parts, open points), `cad/route/`, branch gate2/house-draft; the three models are only on the computer, in `cad/`.
- **Next:** move that pipe, plumbing under the floor from `water/plumbing/plumbing.yaml`, real parts for the 86 plain blocks, a separate reader.

## Dosing machine and garden plumbing in the house model, DEC-059 (2026-12-25)

- **Drawn:** the unchanged dosing machine (light version for the house, full version from its own files, 2,102 objects) and the garden's tanks, pumps, lines, overflows, drain and can, on frozen floor plan 5. FreeCAD, STEP and Blender match; no overlap with machine, rack, floor rings or straps.
- **Corrected after the review:** full tanks would have overflowed when the pumps stop. The leaf tank may be filled to 38.5 L while its pump pulses, counted with pumps stopped 42.5.
- **Still to be solved:** drains in all corners of the root trays; a torn seal can empty 23 L from the leaf tank. Eleven points are listed in the report.
- **Files:** `reports/gate-3/garden-pipes.md`, `reports/gate-3/dosing-machine-in-house.md`, `cad/route/garden_pipes.*`, `cad/route/dosing_machine*`, `tests/test_machine_in_house.py`. One separate review, 9 findings; corrections still need a second review. Nothing built or tested with water.
- **Paused, next for CAD:** side wall 1 in two pieces with hooks (still to be drawn), the rack's rear end frame and first tray; garden decides on the root trays. List at the end of `garden-pipes.md`.

## Realistic parts library, second round (2026-12-25)

- **Result:** kitchen, bed, bath, table, stairs, garden, fixtures inside and everything one sees outside are drawn as real parts in the whole house (1,361 placed parts). FreeCAD, STEP and Blender match in all checks; the only collision left is the known garden pipe at the dosing machine's holder.
- **Separate reader:** 12 findings, those in the drawing corrected, corrections still need a second review.
- **Still to be solved, matters for safety:** the rear way out (plate and steps have no fixing), a main switch one can grip, the grip at the top of the stairs, wall arms of the outdoor units. Pictures are design drafts, no evidence.
- **Files:** `reports/gate-2/parts-library.md` (open points with their owners), `cad/route/`, `tests/test_parts_library.py`, branch gate2/parts-library-2. Models only on the computer.
- **Next:** the owners' decisions, then trim on the skin and a second reading.

## Which nights need ground anchors, SAF-17 (2026-12-25)

- **LOWERED 2026-12-25 after the shell study's review, and this counts over the figures below:** out before a real gust of 15 m/s, alarm at 12; sleeping up to a forecast of 3 (wet or unknown) or 6 m/s (firm, dry) without straps, 8 with six on any allowed ground. Six straps straight out hold lengthwise only to 15 by shell's careful sum (still to be reviewed), eight to 17; turned ones are dropped. Dry ground has no figure of its own; people leaving cap everything at a real 15, and the 7 m/s for the forecast holds for a good forecast (`reports/gate-4/forecast-and-leaving.md`, review still due); with one strap lost it fails at 22. In practice nobody sleeps without anchors. A wind alarm leaves this limit as it is for now (`sim/wind-alarm/`, review still due).
- **Proposal only, SAF-17 is unchanged:** on its legs and level, unhitched (fire: a burning truck under the bed takes both windows), no anchors up to a forecast gust of 9 m/s on dry asphalt, or on a firm lawn with ribbed pads under the front legs, 5 on wet asphalt; six on a firm lawn up to 15; above that, on soaked ground, ice or with thunderstorms nobody sleeps in the house. Own places keep their anchors in the ground.
- **Found on the way:** SAF-17's 22 m/s is a forecast and also what the anchors hold. Nothing is left for a wrong forecast; 15 is proposed.
- **Files:** `reports/gate-4/anchors-or-not.md`, `sim/night-wind/`, `tests/test_night_wind.py`. One separate review, 7 findings; corrections still need a second review.
- **Next:** shell (six points listed there), a count of nights from wind files, requirements.
- **Pads for the front legs (`reports/gate-4/front-hold.md`, `sim/front-hold/`):** ribs one side, rubber the other, 10 minutes. Needs front legs that bear about 4.3 kN m sideways, still to be shown. Measured friction on wet grass is 0.17 to 0.24 instead of 0.3.
- **Newest, 2026-12-25:** the table now holds the shell study's first sums, waiting for their review: none up to 8 m/s of forecast on firm dry ground, six straps up to 15, on wet ground to 13 at 2 degrees; 7 to 11 when one strap is lost, and then the alarm comes too late. The test pull stays at 14 kN: 9 leaves nothing once a strap is lost, and shell's two sums for that case disagree (0.7 to 1.35 left at 22 m/s). Rear off its wheels: no. Anchors stay at each place, which gets its own set.
- **A strap lets go (`reports/gate-4/way-out-after-slide.md`):** slack switches raise no limit; the case of 7 to 11 m/s stays unsolved. Hose and cord with 60 cm of free length, steps and rail insulated, rear door first. **Open and dangerous: a live frame while the house must be left;** electrical has a draft (jump off, one at a time), review still due; an answer for people unable to jump is still missing.
- **On hold: batteries in notches behind the wheels (`reports/gate-4/battery-and-straps.md`):** the straps at 7,100 and 6,815 would run through them. Proposed: rear pair at 4,560 ahead of the wheels, 5.7 kN at 22 m/s. Needs trailer, layout and shell. The low notch still needs a review.
- **Home spot (`reports/gate-4/home-spot.md`, `sim/home-spot/`), first page:** gravel with six fixed eyes, held by set anchors ($1,500 to 2,900) or two concrete strips ($2,900 to 5,600, preferred). About 35 minutes at arrival instead of 146, if SAF-17 accepts eyes tested once and every spring. Same wind limit. **With a front strap lost the next one is over 14 kN from 19.6 m/s.** One review, 8 findings; corrections still need a second review. Still to be copied to the owner's computer.
- **Anchors for reuse (`reports/gate-4/reusable-anchors.md`, `sim/reusable-anchors/`):** pulled straight up by an arm under the floor the shaft stays straight, 110 minutes for six instead of 138. **Recommendation waits:** heavier, the front still slides, and the test overloads the front leg on small pads.

## Testing a ground anchor without the house, SAF-17 (2026-12-25)

- **On paper only:** one line from the anchor on the other side, round a block, up to a hand hoist under a tripod. About 57 kg with six side plates, $1,100, 13 minutes for each anchor, six 138 in all. Nothing ready-made fits.
- **New weak link:** the anchor's shaft. By our sum it bends in the test and in a storm even with a side plate; listed pairs hold by pull tests, but nobody tested them for being used again. No joint chosen between block and anchor head.
- **Files:** `reports/gate-4/anchor-stand.md`, `sim/anchor-stand/`, `tests/test_anchor_stand.py`. Two separate reviews, 15 findings; last corrections still need a second review.
- **Next:** build plan thread (minutes), a listed anchor and plate for travelling use, a way to test at the strap's own angle that the engineer accepts.

## Bracket between frame and ground anchor, SAF-17 (2026-12-25)

- **On paper only:** two aluminium ears with a steel bar on the bolts that join a cross-member to the rail; turnbuckle, short chain, a spring that shows the tension. Six places: about 20 kg on the house, 23 in the truck, $1,900. Weakest part at 21 kN is the frame's own angle, 1.1 to yield.
- **Only the two middle places work on today's frame.** Rear: cross-member 100 mm further forward. Front: a steel ear on the neck's foot, still to be drawn. **There are no ten places on this house,** so on wet or soft ground nobody sleeps in it until that is solved.
- **Unmet:** letting go takes one person 3 to 4 minutes, 2 allowed. **Safety unproven:** pulling anchors against the house; use a stand.
- **Files:** `reports/gate-4/strap-bracket.md`, `sim/strap-bracket/`, `tests/test_strap_bracket.py`. Two separate reviews, 20 findings, worked in; last corrections still need a second review.
- **Next:** trailer thread (rear joint, front ears, thicker angles), shell thread (its anchor sum with these places), stand for the pull test.
## Hot water with less power (2026-12-25)

- **Result, on paper:** today's design needs 1.7 to 2.1 kWh a day. A mineral wool jacket round the heater (4.7 kg; foam is ruled out under the stairs) brings it to about 1.6. The goal of 0.9 is missed; saver mode, heated once a day, needs about 1.1 and gives warm water only from about 13:00 to 17:30. It is allowed on paper only under six conditions (report).
- **Rejected:** heat from the shower drain (0.14 to 0.21 kWh for 6 to 10 kg), heat pump tank (48 kg, the smallest found).
- **Still to be shown:** the heater's real loss; its maker names none. Jacket still to be put into the design and the shared numbers.
- **Real tests:** `reports/gate-2/water-tests.md` says for each water test which result changes the design, and where the owner's pages differ from it.
- **Files:** `reports/gate-2/hot-water-power.md`, `water/hotwater/`, `tests/test_hot_water.py`. Two separate reviews, 8 findings and 11 together with the plumbing (a kitchen drain that missed its tank, a germ guard left unspecified, a flow limiter that alone could scald), acted on; the last corrections still need a second review.
- **Next:** electrical takes the figure; layout checks a box of 680 x 500 x 330 mm under the stairs; a 120 V heater of 9 to 11 kg that drains from below would be better still.

## Plumbing drawn for the shorter gooseneck (2026-12-25)

- **On paper only.** Every drinking pipe has a height, a fall, a drain and an air inlet, and empties without power (CALCULATED). About 0.5 L stays in six parts.
- **Hot taps:** one mixer at 43 °C and two wired trips hold it under 49 °C, also when the cold water fails with one part already dead (45 of 45, CALCULATED, provisional, DEC-041). SAF-18 stays unmet until tried with real parts.
- **Floor plan 2 (af72790):** kitchen pipes climb over the rear glass door, two more frost drains under the sink, rear dirty tank y 500 to 1,723, 65 L. Their outlets lie beside the way out: open.
- **Tap water after a move (`reports/gate-2/water-after-a-move.md`):** mild weather: empty tank and heater only, pipes stay full, 48 hours at most, if samples agree. After a frost drain: 3% peroxide, 24 hours. Needs a RINSE ALL button from controls. No germ test made; SAF-12 stays unmet.
- **Frost drain in gloves (`reports/gate-2/quick-frost-drain.md`):** today's 8 minutes become about 14; linked handles and a wider heater drain bring about 9, 12 with slow hands. All water 38, or 69 in gloves. Dirty tanks and dosing machine unsolved; a hand drain of the feed tank into the front tank is proposed, height still to be shown. New SAF-22 wording waits for the owner.
- **Tanks stay at 200, 122 and 65 L** (`reports/gate-2/smaller-tanks.md`).
- **Tanks before driving (`reports/gate-2/tanks-run-dry.md`):** clean water: under 2 L stay within 1° of level, up to 5 at 2°, 9 at 3° (CALCULATED). **A blocked hole in an inner wall can hide up to 40 L,** so every part needs its own level strip: written down, still to be drawn. Extra inner walls wait for the sway model.
- **Water off-grid (`reports/gate-2/water-off-grid.md`):** 2.8 days today, 3.0 with short showers and care at the taps, 3.5 if the toilet also needs only 6 L of flush water. Rain, dew or reused shower water add nothing worth building: all tanks end nearly together. A parked week needs about 21 kg of folded gear in the truck, 300 L brought and four loads of dirty water taken away.
- **Floor battery (`reports/gate-2/under-the-floor.md`):** no tank has to move for a pack from x 800 to 3,250 between the rails, if the bay behind it stays free for the drain outlets. Hand comparison, review still due. The side notches in `plumbing.md` are superseded.
- **Water off-grid (`reports/gate-2/water-off-grid.md`):** 2.8 days today, 3.0 with short showers and care at the taps, 3.5 if the toilet also needs only 6 L of flush water. Rain, dew or reused shower water add nothing worth building: all tanks end nearly together. A parked week needs about 23 kg of folded gear in the truck, 300 L brought and four loads of dirty water taken away.
- **Around the floor battery (`reports/gate-2/under-the-floor.md`), for drawing:** battery between the axles (DEC-055), so no drain between x 2,540 and 3,760 and none through the wheel cover; rear dirty tank x 3,775 to 4,435, 64 L, 3 days; four inner walls in both dirty tanks. **SAF-35 and SAF-22 are unmet:** the leak path is a drawing only, frost water ends 1.1 to 1.5 m from ways out. Open: heater drain, garden tank straps, eye rinse's own catch, acid from rejected batches in the dirty tank.
- **Water off-grid (`reports/gate-2/water-off-grid.md`):** 2.8 days today, 3.0 with short showers and care at the taps, 3.4 if the toilet also needs only 6 L of flush water. Rain, dew or reused shower water add nothing worth building: all tanks end nearly together. A parked week needs about 23 kg of folded gear in the truck, 300 L brought and four loads of dirty water taken away.
- **Floor plan 5 (`reports/gate-2/plumbing-plan-5.md`), newest; one reviewer, the pipe, hose and standing place at the rear corner came later:** drinking tank 165 L, 2.3 days, 2.7 with two canisters of 15 L; garden tray's drain under the dosing machine; rear dirty tank 35 mm wider, 63 L; third support for the small tank under the stairs. Water treatment decided for the rear corner; its frost water ends 2.1 m from the glass door with a hose, 1.0 m without, so SAF-22 stays unmet.
- **Around the floor battery (`reports/gate-2/under-the-floor.md`), before floor plan 5:** battery between the axles (DEC-055), so no drain between x 2,540 and 3,760 and none through the wheel cover; rear dirty tank x 3,775 to 4,435, 61 L, 2.9 days; steeper tank floors, so that up to 2° out of level less water stays than the sway study allows; four inner walls in both dirty tanks. **SAF-35 and SAF-22 are unmet:** the leak path is a drawing only, frost water ends 1.1 to 1.5 m from ways out. Open: heater drain, garden tank straps, eye rinse's own catch, acid from rejected batches in the dirty tank.
- **Germs:** 1.8 L stands at 43 °C, flushed after a day without use. A water specialist must decide.
- **Heater drain:** Truma frost valve on the cold side. The ThermOmegaTech valve shuts again in warm water and is out.
- **Used water:** no sewage stands in a pipe. Every fixture drains into the tank under it, nothing under the floor; front tank in two chambers, two walls in each tank. It lasts 2.8 days, like the drinking water; rear tank 3.1.
- **Still to be shown:** the drinking water drains in about 8 minutes on guessed hand times. All water takes about 38, so SAF-22 is missed; new wording proposed, waiting to be applied. Dirty tanks reach 0 °C within 6 hours without heat, so they must survive freezing solid: untested, and no maker shows it. A freezer test of one tank cell is described, about $600 to $1,200 (ASSUMED), still to be ordered.
- **Dryer water and acid (`reports/gate-2/dryer-water-and-acid.md`):** dryer water only to roots, and only after a test for copper and germs; no coupler shown for a bought acid bottle; no acid in the shower on a move, because in a dirty tank it can make a deadly gas.
- **Weight:** about 33 kg more than the water study (stronger tank straps and feet, more inner walls, steeper floors), about 24 kg more once the shower that reuses its water (9.6 kg) is left out. An earlier 7 kg was wrong: the drinking tank's stand clashed with the wheel cover and tank floors had no support. It is prepared for, fitting comes later; the brief's wish is unmet until then.
- **Files:** `reports/gate-2/plumbing.md`, `water/plumbing/`, `tests/test_plumbing.py`, `decisions/DEC-041.md`.
- **Checked:** five separate reviews, 60 findings, acted on; the last corrections tested, second review still due.
- **Next:** bench trial of mixer, probes and valves; layout takes the pipe chases; climate study takes over the changed parts.

## Windows, rear glass door and front door (2026-12-25)

- **Chosen, provisional (DEC-049):** garden and kitchen window bought, fixed, thin triple glass (Alpen); bath and bed windows, rear glass door and front door in our own frames of glass-fibre sheet and foam around bought glass. No public page confirms a window that is side hinged, meets the escape rule and stays dry. A bought rear door (Cascadia) is only a reserve: 14 kg heavier and rated below the road wind.
- **Floor plan 5:** garden window 1,435 x 1,500 mm instead of 1,850, 67 kg instead of 86. Grip at the bath window: a fixed bar sunk into the bath wall, nothing in the way out; wall cut still to be calculated, grip still to be tried. Skylight 1,824 x 906 mm, 1.65 m². **Open:** the order sheet's wind figures (1.6 out, 1.2 in) lie under two worst cases (1.83, 1.47); parts list, fixing list, deck shell and light sums still use the old window. A separate reader had 8 findings, worked in, second reading still due.
- **Weight:** 201 kg (189 to 219) for windows, rear door and an air flap for the hood, without the kitchen window. That is 20 over the weight list for the same openings; front door 33, 5 over. Weights of bought frames are ASSUMED.
- **Heat:** 0.97 W/m²K on average against 0.9 asked: missed. Coldest spot of our frame 15.5 °C, dry (SIMULATED).
- **Glass:** laminated at beds, garden and kitchen, tempered at bath and rear door. On paper every pane has at least 2.5 times the road wind, 2 asked, with wind factors ASSUMED, the garden's from published pressures. That one was too low beside an overtaking truck, so its outer pane is now 3.9 mm. The shorter window holds twice even with a truck within 0.8 m; only with a window left open as well it falls short in frost (1.6 to 1.9 times). A wind simulation is wanted before the glass is ordered.
- **Order sheets, still to be sent:** five, `manufacturing/order-sheets/07a` to `07e`, read crosswise with the build plan. Open: broken laminated glass must be shown to stay in its frame; latch plates still to be drawn; no sheet for skylight pane and bay hatch.
- **Bed windows, sleeper held without the glass (proposed):** four bars on the leaf and a flap that bears a body, 10.0 kg for both, on top of the 201. By hand sums 2.3 times to yield under 3 kN and 72 N at the red loop with a person leaning and dirty slides, 89 allowed; 102 with a worn liner fails; friction ASSUMED, lever still to be drawn; hinge, feet and screws open; a slow hand in smoke still to be tried. No air position and no wall flap (closed): a dead bed fan means nobody sleeps there.
- **Garden window over a burning wheel:** all strong panes can be gone 70 to 124 s after full flames, by hand sums on tests of others; the slowest sleepers need 161 s. Siren and self-shutting bed door decide (adopted, provisional; the door's tightness is still to be shown). A fire curtain inside, about 16 kg, is held back; count protection without it: the fire can go round it (`reports/gate-3/window-over-wheels.md`).
- **Mountain passes:** the kitchen window needs a breathing tube; garden and bed glass should be sealed at about 1,600 m. The shorter garden window holds twice the road wind up to about 3,500 m.
- **Sun on hot drives:** reflecting mats inside halve it (1.1 kg); 7% needs rollers that stand the road wind, untried.
- **Bed windows and doors:** one agreed design on paper: three latches of 6.7 kN with own cables, three hinges, flap; no catch, no lock outside. Everything is still to be built, push at the bar still to be measured. A red handle frees a jammed bed window; second person outside after about 62 s, 60 asked. **SYS-011 stays unmet:** the ways out are planned, proof is missing.
- **Checked:** by four separate reviewers, 12, 8, 7 and 7 findings acted on, the glass calculated anew by the second; carbon strips and front door latches came after that.
- **Next:** shell calculates the front door's hole, 906 x 2,050 mm; the wind simulation gives factors for garden and rear wall; with the owner's yes, questions to the makers and one bed window as a sample.
- **Files:** `reports/gate-2/windows-and-doors.md`, `sim/windows/`, `decisions/DEC-049.md`, `tests/test_windows.py`.
- **Next:** trailer thread (rear joint, front ears, thicker angles), shell thread (its anchor sum with these places).
## Ground panels on wet grass, a new way on paper (2026-12-25)

- **Way to work out:** two 24 V panels side by side on each board, own lead, small isolated converters (Hoymiles HMS-500) in a box at the house. 29 V outdoors after any one failure, inside SAF-09. About 64% of today's power into the battery, 16 to 52 kg more, about $6,000 to 8,000 with panels.
- **The rule stays: no ground panels connected outdoors.** Open first: the 48 V side when the battery drops out in full sun, the converter behind our inverters, an earth-fault device for both directions.
- **Out or second:** 120 V leads over the grass, today's string with sensors, a portable power station.
- **Checked:** one separate electrical review, 12 findings, it changed the choice; corrections still need a second review. Everything is still to be tested. **Next:** electrical judges, the twin reruns the hookup days.
- **Files:** `reports/gate-2/ground-panels-wet.md`, `electronics/ground-panels/wet.py`, `tests/test_ground_panels_wet.py`.

## Fresh air: quiet, light, no heater over the stairs (2026-12-25)

- **Provisional:** preheater of another make in the shelf over the bath, set to -7 °C; two soft silencers of about 1 kg; all fresh air into the rooms, a bed fan of 20 L/s; a way out for the spare fan's air; same setting off the grid as on it. About 33 kg instead of 43.
- **Unmet or still to be shown:** 28.3 dBA at the pillow (23 to 29 by how far the sheets are believed); SAF-14 behind a shut bed door with the bed fan stopped; that it all fits in the shelf; the bare core below -7 °C. A real frost test is written, still to be run.
- **One list of every part that moves air:** 64 kg; what is in the 80 kg line. The four water valves save 0.24 kWh a day instead of 0.56, until a maker answers.
- **Checked:** two separate reviews, 22 findings, worked in; the last version still needs a second review. **Next:** climate settles the differences with its sequence, layout draws it, a sound mock-up.
- **Files:** `reports/gate-2/quiet-air.md`, `sim/air-exchanger/quiet.py`, `air-parts.csv`, `tests/test_quiet_air.py`.

## Solar panels on the sun wall, looked at again (2026-12-25)

- **1.5 kW is too much for the space; 400 W find room.** Behind the sheet they need they save about 150 to 240 kWh a year from outside, at least 32 kg. No city closes with them.
- **Proposal: DEC-039 stays.** No mounting drawn stays inside 2,438 mm, three panels would hang right over the diesel cans, a cracked panel gives up to 117 V, no wall fire test exists.
- **Checked:** one separate review, 10 findings, worked in; corrections still need a second review. Everything is still to be measured.
- **Files:** `reports/gate-2/wall-panels-again.md`, `electronics/ground-panels/wall_fit.py`, `wall_year.py`, `wall_year.csv`, `tests/test_wall_fit.py`.
## Batteries always on board: fire (2026-12-25)

- **No place on board is shown to let everybody out of a battery fire.** Least bad: one unit low in a notch in each long side behind the wheels. Then the rear wall, the open bay under the floor, the sun side ahead of the wheels, front and rear.
- **What decides:** hydrogen fluoride at the bed windows in wind from the rear, 2.5 to 6 times the danger mark scaled to five minutes. CALCULATED with a rough rule, yields SOURCED. Two things could change it: an alarm some three minutes before the first gas, or a pack whose own gas outlet is piped above the roof. Neither is shown for any unit.
- **No product fits yet:** too wide, or salt spray forbidden. A battery fire in two standing units: about 1 in 10,000 a year or more.
- **Files:** `reports/gate-3/battery-on-board.md`, `wall-battery-places.md`, `sim/fire/on_board.py`, `side_door.py`, `tests/test_battery_on_board.py`. **Next:** one mock-up test with gas and poison measured at the ways out; the full test reports from makers, once contact is allowed.
## Second reading of the sway study (2026-12-25)

- **Three hitch shares for one house (18.2, 19.9, 20.7%):** plan version 3 puts 818 kg of frame in the middle of the floor; the trailer's parts list has 411 there and the rest ahead. With the parts in place about 20 to 21%. **Leave the axles where they are, whatever the 18.2% suggests:** the front case would pass 1,225 kg.
- **Also found:** the balance rule fails for added parts, leftover water has no reserve, three wind rows have almost none in bends.
- **Still to prove:** hand sums, check by a second person still due; the trailer's present list was missing. **Next:** one shared weight list with the frame in parts. File: `reports/gate-2/sway-second-reading.md`.

## One failed battery cell in a bought floor module (2026-12-25)

- **Result, on paper:** two modules have ship approval with a test for "no propagation between cells" (RoyPow 14.3 kWh; EPTechnologies' ship version; its 48 V version is a different product). Our simulation gives 280 Ah cells no margin. Plan for a whole module lost, and count the second one as lost too.
- **Small round cells** (Expion360 Edge): with copper bars between them a published test lost all ten; plan for one whole battery lost.
- **Floor barrier, provisional:** 41 mm, 19.1 kg/m², 20 mm of open air above; 48 to 60 °C after 30 minutes by hand sum. No screw through it; upper skin plain steel, joints staggered and gas-tight.
- **The gap above the barrier** needs mesh and a strip that swells shut at the edges. The floor is still to be shown to stand a 60 minute tyre fire. **Open frame as drawn (gate2/floor-pack 32eeccb), read and run:** in still air one failed big cell takes others even from 25 °C in the hard case; no minutes can be promised for the house floor until rails and the gap between the halves are counted.
- **A tray wrapped in fire board or foam loses the margin:** in the hard case one failed cell takes the row from 45 °C at the start (fire board) or 40 °C (thick foam).
- **The day a maker's test report arrives:** `reports/gate-3/battery-test-report-check.md`, 14 points with pass, too little, stop. Gas path, barrier and way out stay sized for a whole module even if all pass.
- **MG RS230 (first candidate):** its test IEC 62619 7.3.3 passes on "no fire outside", whatever number of cells is lost, and a fluid may have helped. Plan for a whole module stays.
- **Both MG side by side, 100 mm apart (way B of gate2/floor-pack 266a389):** count one fire of 23.6 kWh. A board between them stops heat straight across; flame over the lids still gets past. The other can join within 1 to 3 minutes of strong flame, before the slowest are down. Survival is still to be shown, with one battery or two. MG's fluid is an add-on with its own tank, about 35 to 45 kg for both (ASSUMED), in no weight list.
- **Still to prove:** everything by test. No test report of any module was read. Three separate reviews, 28 findings, acted on; the last corrections still need a second review.
- **Files:** `reports/gate-3/battery-spread.md`, `sim/battery-spread/`, `tests/test_battery_spread.py`, on branch `gate3/battery-spread`, still to be copied to the owner's computer. **Next:** the maker's test report, once contact is allowed.
## Battery in the floor: one open frame, three finished batteries that fit, none chosen (2026-12-25)

- **Result, on paper:** the MG RS230 is the only finished battery found that by its manual works at 48 V and has a gas outlet; 23.6 kWh, 16 mm too low, **its maker wants a moisture-free place, which our open frame breaks today.** If no maker answers, none of the three can be used. RoyPow, EPT and Expion360 each miss a must. MG is the first candidate to draw with, none is chosen. **Nobody sleeps aboard with this battery** until a fire engineer says otherwise.
- **Drawn:** one half between the axle tubes, one behind the wheels, in open steel frames on cross tubes from rail to rail; fire floor, fire board on the rails, slotted guard, pipes at the sun-side rear corner. Hitch 18.2% to 18.4% with the axles at 5.63 m, 18.8 asked: trailer and weight have to settle it.
- **Weight:** draft list in the page, to be quoted only once road, fire and this study agree. The target of 400 kg is missed; low cross tubes would save about 37.
- **Still to prove:** spread, how long the fire floor holds (the aluminium rails lead round it), leaks under the open frame, ways out at the rear, an hour of tire fire (rails hold 21 to 35 minutes), Phoenix in summer, live leads up to the power bay, valves and plugs.
- **Checked:** 21 tests; two separate reviews (12 and 10 findings) and the fire study (7), acted on. The anchor study read the cross tubes: no second hold, side push on the rail's web still to be shown, steel angles needed.
- **DECIDED, DEC-055: two MG RS230 in one place between the axle tubes,** 23.6 kWh, about 528 kg by hand sum; the house's weight stands in `reports/gate-2/weight-savings.md`. Positions and one weight list in `decisions/DEC-055.md`, drawing `reports/gate-3/floor-battery-dec-055.svg`, our own answers to the makers' letter `reports/gate-3/floor-battery-own-answers.md`, comparison `reports/gate-3/floor-battery-ways.md`. Unproven: the maker's yes, the outlet's height, everything in a fire. Nobody sleeps aboard with it before a fire engineer has judged the gas.
- **2026-12-25, DEC-055 corrected with the maker's measures:** the battery is stopped on its steel box by four legs on the front cross tube; keep all load off its plugs. The side beams are welded to that tube with corner plates (72% at 20 g, bolts would have failed). Axles may move 20 mm instead of 30. The house's rear guard bar goes about 120 mm back so that both gas pipes rise ahead of it, agreed with the trailer study. Hand sums; separate readers went through the joints, but the cures for what they found (corner plates, ribs, foot, gussets) still need a second reading. Before the front tube is welded: measure the real plug. The cross tubes are 1,412 mm long and share M16 bolts with the axle hangers (41% of the grip, summed by the trailer study in frame-v1); everything between the tubes moved 22 mm back with the axles; the gas pipes cross under the sun-side rail, low point there.
- **Files:** `reports/gate-3/floor-pack.md`, `floor-pack-sheet.svg`, `sim/floor-pack/`, `tests/test_floor_pack.py`, branch `gate2/floor-pack`, still to be copied to the project's computer. **Next:** cooling, road and gas count the open frame again; questions to makers wait for the owner's yes.
## Floor battery on the road, draft (2026-12-25)

- **Result, by hand sums:** battery and stone guard hang together on two steel tubes for each half, open so that gas can leave. It stands stones, kerbs and a misplaced jack. **FAILS against:** a side hit above about 19 km/h, any rear crash speed, a tyre fire of an hour: cells about 5 minutes, shielded rail 21 to 35.
- **Parked:** a burning wheel gets in through the windows and takes the front door. Bare ground 1.5 m round the house, an hour's wait after a drive, sensors awake.
- **Weight:** low tubes about 517 kg with EPT, 557 with RoyPow; high tubes about 544 and 584. Low tubes adopted provisionally; 400 is missed.
- **Gas pipes' guard under the sun-side rail, 290 mm:** touches at 14° from the axle tube, before the tail. The front end allows only about 6°, so the provisional limit is 1 inch in a foot. The guard needs three stiff bars, or a knock presses the pipes against the rail. Hand sums, review still due.
- **Wall above the wheels:** burns. A steel field, 42 kg, is worked out and left aside. Adopted provisionally: siren and self-shutting bed door. Still to be put into the plan: a fire curtain inside the garden window that falls by itself, about 12 kg.
- **Still to prove:** everything by test. The older guard was simulated in a cloud container and must be run again on the project's computer; the guard drawn now still has to be simulated. The third state was read only by its author.
- **Files:** `reports/gate-3/floor-pack-road.md`, `sim/floor-pack-road/`, `tests/test_floor_pack_road.py`. Still to be copied to the owner's computer. **Next, on the owner's computer:** the five guard runs, then twelve side push runs (`side_push.py`, first run still to come). Then posts and tubes under a jack.

## Escape ladders at the bed windows and the bath window (2026-12-25)

- **Beds (DEC-050, provisional):** **redone 2026-12-25 for the lower sills of plan 3** (2.23 and 1.70 m above the road): a ladder made to measure, 2.31 m, rails of glass-fibre tube because the frame may be live, two pull-out feet for ground up to 15 cm higher or lower, leaning from two pivots 0.10 m under the sill, foot on a plate, a post on the wall. **Bath:** 1.4 m of ladder hanging upright. Doing both takes more than one ladder. 53.6 kg in the truck, 20.5 in the house. Open: holds at the hole's edge only calculated by shell: beds' lower bolts just reach the 2.4 kN asked, no spare, check by a second person still due; the bath with little to spare and only half without its strip, a maker who states the load in writing, the wet test for 24,000 ohm (no window reaches it on paper; insulated ladder and caps over all wall metal are a must, caps still to be drawn: until then none counts as a way out with a live frame), it is still to be climbed.
- **SAF-40 and SYS-011 are unmet:** 53 s with a window each, 70 with one jammed (63 with both on the ladder), 83 to 98 with a person who needs help; 60 allowed. Whether such a person may sleep in the raised bed is for the owner to decide.
- **Still to be shown:** a seller who may sell it to us, the ladder at our angle, soft or sloping ground, wall inserts, that anyone gets down. Four separate reviews, 40 findings, acted on; last corrections still need a second review.
- **Files:** `reports/gate-2/escape-ladder-design.md`, `sim/ladders/`, `tests/test_ladders.py`. **Next:** wall plates outside, arms and caps drawn; one mock-up.

## Escape window latches, and moving solar panels (2026-12-25)

- **Windows, proposal for `gate2/shades-shutters`:** hinge at the front edge, three car-type latches, one bar, no bolt outside. One latch alone holds 4.9 times the pull on the road, 3.7 in the upper case. With one open the loose corner moves 3 to 11 mm. The rear glass door needs carbon strips on its leaf (about 0.7 kg). Release in frost or under load still to be shown. Seals must be softer.
- **Moving panels, proposal for `gate2/loose-panels`:** keep six fixed, draw none now. Four moving ones cost 155 to 177 kg instead of 137. If one is drawn: trays with four rails. In from 10 m/s gusts, all in by 14, and in when nobody is home.
- **SAF-08, SAF-17 are still to be shown.** One separate reviewer, 12 findings, acted on; corrections still need a second review.
- **Files:** `reports/gate-2/latches-and-hinges.md`, `sim/holds/`, `tests/test_holds.py`.
## Skylight, dish, screens and stored panels in wind (2026-12-25)

- **Result (DEC-048, provisional):** the first hold of each part is strong enough on paper. A second hold is worked out only for the skylight's glass and the ground panels on the road. SAF-08 and SAF-17 are still to be shown.
- **Changes:** dish travels inside; skylight glued and under a removable metal frame, toughened glass, 2 to 11 kg more; latches on the two roller screens, the five framed ones off for the drive; four straps on the stack of eight; 8 kg of rack go.
- **Open:** the skylight's curb on the roof, the rollers' latch, ground anchors tested to 3.6 kN for parked panels, the maker's word on the vacuum pane.
- **Nose simulation: input ready, still to be run.** Tried on a coarse grid only. Our hand estimate says the front panels may need the upper wind factor.
- **Checked:** one separate reviewer, 12 findings, acted on; corrections still need a second review.
- **Files:** `reports/gate-2/outside-parts-in-wind.md`, `sim/outside-parts/`, `sim/nose-wind/`. **Next:** run `ahead` on the project's computer; shell redraws the skylight edge.
## Finished flat batteries for the floor, draft (2026-12-25, branch gate2/battery-on-board)

**2026-12-25, newer: heat and frost in the open frame** (`reports/gate-2/battery-floor-loop.md`, `sim/battery-box/floor_loop.py`). Simulated, nothing measured. No cooling loop outside Phoenix if the air under the house is at most about 3 K warmer than the weather report; Phoenix from June to September fails (49 °C). EPT is too cold to give power on about 30 days a year in Minneapolis. Heater pads only with outside power, 400 W a half, up to 6.6 kWh a night. Unproven: the air temperature under a parked house, the inside of the batteries. Next: measure that air.

**MG RS230** (`reports/gate-2/battery-mg-rs230.md`, `sim/battery-box/mg_heat.py`): stops charging at 45 °C and giving power at 55, then climate units and fans go off, and the second half is no backup. Simulated: no loss of power on days up to 35 °C; in Phoenix's hard case on about 2 days a year. Unproven: damp under the floor against the maker's "non-condensing"; whether the sun can feed the house while charging is stopped; whether shore power passes with the battery off.

- [battery-flat-packs.md](gate-2/battery-flat-packs.md): real sizes, weights, listings and prices. First to draw: eight Expion360 Edge (558 x 450 x 105 mm, 24.6 kWh, 243 kg, UL 1973). Best fire paper: two RoyPow MBmax14.3H (800 x 465 x 247 mm, 28.7 kWh, 224 kg, ship approval, no UL listing found).
- [battery-floor-heat.md](gate-2/battery-floor-heat.md): foam plus a small liquid loop holds 45 C in the hard case only with rooms at 28 C or cooler; frost needs foam, no warmth at night. SIMULATED from ASSUMED inputs, run for the MBmax only.
- Unproven: spread and gas of every one of them, a sealed tray against the Edge's manual, loop conductance. One separate review, corrections still need a second review; listings and prices were added after it.
- [battery-vehicle-48v.md](gate-2/battery-vehicle-48v.md): batteries made for electric vehicles against the bay of 463 x 1,126 x 250 mm. None passes every must-have; Epoch 150 Ah is the plainest if the bay grows 20 to 30 mm. Expion360 stays ahead on size and listing, but copper plates between its cells may spread a fire.
- Next: maker's drawings once the owner allows contact. Still to be copied to Kurt's computer.

## Batteries on board, outside, draft, ON HOLD (2026-12-25)

- **Overtaken at 04:39 UTC:** the owner wants the battery in the floor, built like an electric car's. The rest of this section is a record.
- **Owner's decisions, 2026-12-25:** about 27 kWh of lithium in Powerwall-style units, no lead; "The batteries must stay on board the tiny house somewhere at all times." **Closed: lead at a hookup, carts, truck's bed, stand at a home site.** Their pages stay as a record.
- **Result, on paper:** the Powerwall itself is out by its maker's papers. No outside place is shown to let everybody out. Rear wall: about 500 to 530 kg complete, hitch 18.0 to 18.3% (18.8 asked), needs another floor plan. One niche on each side behind the wheels is fire's first choice, but weighs about 560 to 633 kg with everything asked for: house at or over 5,670. One niche with half the energy: about 290 to 330 kg. CALCULATED from ASSUMED parts. No product found meets the whole list; closest on paper MG RS230 Marine (`battery-vehicle-packs.md`).
- **Files:** `reports/gate-2/battery-on-board-units.md`, `battery-wall-units.md`, `battery-vehicle-packs.md`, `sim/battery-box/units_on_board.py`, `low_notch.py`, `wall_units.py`, `tests/test_battery_wall_units.py`.
- **Still to prove:** gas, time and poison of a failing unit; towing; crash guard, frame and floor plan. **Next:** the fire thread's ranking, then one page for the owner. Still to be copied to the owner's computer.

## Battery place: four ways on one page, draft for Kurt's decision (2026-12-25)

- **Result, on paper:** none of carts, swing arms, under the neck, or one smaller unit is shown to let everybody out of a battery fire. Carts 5 m or more away come closest, for study. Sun side ahead of the wheels fails as sketched, under the neck is out, the open cage behind the wheels is advised against. CALCULATED and ASSUMED, nothing built or burnt.
- **Still to prove:** any distance, handling, room to carry the carts, the lock against forgetting them, towing, salt, winter jacket. SAF-01 and SAF-10 unmet.
- **Files:** `reports/gate-2/battery-choice.md`, `battery-house-changed.md`, `sim/battery-box/arms.py`, `neck_gas.py`, `tests/test_battery_neck.py`. On branch `gate2/battery-box`, still to be copied to Kurt's computer.
- **Less gas:** no pack found whose test shows one failed cell only. Lead and titanate too heavy, whether sodium does better in a fire is unproven. Small packs may help; makers would have to be asked.
- **The cart on paper** (`reports/gate-2/battery-cart.md`, `sim/battery-box/cart.py`): two of 160 kg, 410 kg in all, both ahead of the wheels on the middle line. The diesel heater stands there too in the newest plan; the fire thread wants it back behind the wheels. **Only with a new earthing design,** says electrical: a plain cable could give a shock on the lawn. With 410 kg the axles go to 5.44 m. Hitch 23.6%, 5 to 59 mm of play under the frame, a jacket from October to May in the north. Weakest point: it depends on a person at every stop.
- **Hookup version** (`battery-if-no-carts.md`, `battery-hookup-box.md`): eight sealed lead batteries, 310 kg, axles as drawn, 10 to 16 hours at -20 °C, only about 5 A of charging a string because of hydrogen. **In layout's plan it fits behind the wheels only if the grey water tank moves. Both ways, carts and lead, are only advised without the diesel heater.** They wait for climate and layout; the ends of the vents are still to be solved.
- **No house battery** (`battery-none-yet.md`): impossible with today's power system, small lead battery needed anyway. **Decision page for Kurt: `battery-decision.md`, still a draft.**
- **Next:** trailer, layout, climate and electrical answer; then Kurt's word on rolling units out at every stop, then the cart design.

## Six ways to carry the batteries, draft for Kurt's decision (2026-12-25)

- **Result, on paper:** in today's layout no place on the house leaves a clear way out in a battery fire. Next to study: two Discover units that ride on the trailer and stand on carts 5 m or more away when parked. Still to be chosen; Kurt decides whether rolling them out at every stop is acceptable.
- **Costs:** at least 370 kg (362 today), hitch 22% (21% allowed), set-up 52 to 57 minutes, about $10,700 or more. Mostly ASSUMED.
- **Still to prove:** room to carry them, one person's handling, towing, wind, poison distance, the 3 m. SAF-01 and SAF-02 unmet.
- **Less battery** hardly costs food (0.4 to 1.9 points with four packs) but breaks the 72 hours in January, and leaves the question of the place open. SIMULATED.
- **Files:** `reports/gate-2/battery-ways.md`, `sim/battery-box/ways.py`, `ways-energy.csv`, `tests/test_battery_ways.py`. Two separate reviews; last corrections still to be reviewed.

## Which battery packs, draft (2026-12-25)

- **Result, on paper:** no open paper of a 48 V pack shows a fire staying in one cell. Working choice to study: two closed Discover DLM-16000-48V, one per half, outside the body in open air. The house version passed a whole-unit fire test: 4 of 16 cells, no flame or explosion outside, 684 L of burnable gas.
- **Heavier than before:** 397 to 419 kg fixed to the house with the shield the fire thread asks for, against 362 (354 was wrong); money about equal. Mostly ASSUMED.
- **Still to prove:** that the vehicle version is the one tested, shaking, driving position, distance to the wall, where the gas leaves. Phoenix air is hotter than the maker allows; cells reach 49 to 53 °C (SIMULATED). In frost it needs a jacket and at least half a charge. SAF-01 and SAF-02 unmet.
- **Files:** `reports/gate-2/battery-packs.md`, `sim/battery-box/packs.py`, `tests/test_battery_packs.py`.
- **Checked:** one separate reviewer, 12 findings, worked in; corrections still to be reviewed.
- **Next:** layout looks for a place 0.91 m from every opening; the fire thread judges the test paper; three questions to the maker once contact is allowed.

## Places for the battery box, draft, on hold (2026-12-25)

- **Result, on paper:** seven places compared. First: a gas-tight locker on the sun side at the rear, opened only from outdoors, whose outer wall blows out. About 370 kg with packs if four savings hold, 394 if they fail, against 362 in the weight lists.
- **It clashes with today's plan:** dosing machine, water treatment box, root trays, garden glass, backup heater and diesel cans are in the way. It stands beside table and seat, and nobody has judged that.
- **Needs a loop:** half size 38.4 °C in the hard case, 39.8 with rooms at 30 °C.
- **Still to prove:** blast pressure, vent, glass, frame at 8 g sideways, all weights. SAF-01 unmet.
- **Files:** `reports/gate-2/battery-places.md`, `sim/battery-box/`, `tests/test_battery_places.py`. `box.py` there holds first sums for a complete box under the floor, paused, review still due; parts of it fall short.
- **Checked:** by a separate reviewer, 10 findings, worked in; the corrections still to be reviewed.
- **Next:** layout redraws; the fire thread judges; then the locker in detail.

## Frame of the shorter gooseneck, version 1.1 (2026-12-25)

- **Version 1.1, same day:** the rear guard carries the rear steps, the front door has steps that hang on the frame, the cross-member behind the neck is a 4 x 4 in tube (2.13 instead of 1.05 to yield in the 45 m/s storm with all glue gone, SIMULATED), and the floor's back-up bolts have brackets. 83 kg more: about 1,693 kg, range 1,550 to 1,880. **By the weight study the house is then 77 kg over the limit in the middle of the estimates.** One reviewer, eight findings, five repaired, the rest written down; repairs still need a second reading. Hand sums, nothing tried: `reports/gate-2/frame-v1-1.md`. **Next:** the clamp of axle tube to hanger, still to be started. Version 1 below.

- **Frozen for layout and CAD, on paper only:** `chassis/frame-v1.yaml`; reasons, results and limits in `reports/gate-1/neck-frame.md`. About 1,610 kg, range 1,475 to 1,790, with axles and wheels, without a spare wheel. Axles 5.63 m behind the pin, 20 mm either way, drilled after weighing the bare house. Finished floor 845 mm above the road, axle tubes at 230 are the lowest part.
- **Changed:** both corners at the riser are one bent piece of plate a side; the older welded corners wore out too early. No cross-member runs through the front dirty tank or the battery any more.
- **Checked:** eight rounds of separate review, yes to drawing. They withdrew our first foot and an early tipping figure.
- **Still to prove:** the ride the 80,000 km hangs on, weld classes, axle weight, everything on real parts. No licensed review.
- **Next:** legs and jacks, coupler and chains, rear guard, wider track, crash sums, truck axle and tyres, a frame and body run together.

## Trailer chosen, and the rules after it (2026-12-24)

- **The owner chose the shorter gooseneck, 7.4 m body (DEC-036).** The bumper-pull was recommended, for its weight and living space. Both sides are written down.
- **`params/th01.yaml`, revision 12, holds the shorter gooseneck,** from the first plan file and the weight study's one list of 2026-12-25. The likely weights add up to 5,369 kg; **plan with 5,459,** the middle of the estimates. Provisional or open: battery place, number and size, skylight, rear end and length, axles, hitch load (a planning figure, still to be proven), height of the neck, frame, windows and doors.
- **Revision 11, the 8.6 m gooseneck, is frozen** in `reports/gate-1/params-gooseneck-8600.yaml`. Three studies still read it, until their owners redo them: `interior/check.py`, `sim/legal-sizes/sizes.py`, `electronics/power/size.py` (its strings are for five roof panels, the house has six). The older bumper-pull studies keep their own frozen file.
- **The owner chose the mild weight plan (DEC-040):** 120 kg of belongings in the truck on every move, drinking water filled on arrival, garden tanks pumped down to 25 L while the roots stay wet. Middle of the estimate 5,459 kg, 89% chance of staying under 5,670 kg, about 70% of passing our own stricter check before driving (CALCULATED, review still due). The 7% margin is unmet: 3.7%. Still to be shown: pumps drawing from tanks that low.
- **Rules changed:** a self-closing bed door is allowed, under conditions (SAF-14); two different frost stops at the battery (SAF-02); nobody sleeps while the diesel heater runs, and nobody sleeps there when the forecast low is under a line that depends on the heat that works: -15, -10, -5 or 0 °C, provisional (SYS-006, SAF-22, SAF-23); roof work only from the ground or a railed platform (SAF-26); shoots tested before they are eaten raw (SAF-19); airing after the truck's engine ran (SYS-002).
- **Unmet, and the rule's words stay as they are:** SYS-013 (crops), SYS-002 (42 minutes until people may go in, against 20), SAF-18 (scalding), SAF-25 (refrigerant).
- **Service jobs (VT-19):** cleaning the dosing machine takes about 240 minutes against 10. An exception that is unmet.
- **VT-06 and VT-12 prove no rule:** the brief asks only for a reported result. VT-15 belongs to SYS-014 (light on plants) and SYS-010 (dark at the pillow).
- **Still to prove:** all of it is on paper. The places for the bed heater, backup heater and diesel cans are still to be found.
- **Hitch figures being revised; towing by them is forbidden** (SAF-05, SAF-38).
- **New rule SAF-47:** network and updates.
- **Next:** final plan and hitch share into the shared numbers; real tests for SAF-07, SAF-42, SAF-24, SAF-46, LEG-02 and LEG-03.
## Cold nights, hood air, refrigerant (2026-12-25)

- **Diesel heater left out, provisionally.** Once the electricity is gone there is no heat. In frost only on a cleared road with a warm building within walking distance. SAF-22 stays unmet until the owner accepts a weaker promise.
- **Sleeping on battery stays forbidden under a forecast low of +10 °C.** With 27 kWh, once built and tested, one night down to 0 °C can be reached; the rule counts kWh above empty instead of percent.
- **Climate units hang bare, with nobody seated below or in front of them.** The drained box was rejected by a separate reviewer. The seats drawn wait for a gas test. SAF-25 stays unmet. The house needs its own gas sensor and two fans that always run (`own-gas-sensor.md`), which need about 6 W. Quiet night: 27 to 36 dBA at the pillow without them, 30 allowed (`night-noise.md`).
- **R-454B stays**; R-410A only as an exception. **Both climate units on the rear wall, none in the closed garden** (39% of the burnable limit, SAF-25 allows 25). Limits for sleeping on hookup -10 °C, -3 with one unit, measured outdoors instead of forecast, only with bed door open and bed fan on, UNPROVEN; on battery +10. **With the bed door shut nobody can sleep there: no fresh air.** The next section closes the pipe route, the garden's end and the alarms page.
- **Hood: 75 L/s, with an air flap of its own.** Until then nobody cooks with the house shut.
- **On an aged battery the limit is a forecast low of +7 °C,** counted in kWh above empty.
- **Checked** by four separate reviewers: the diesel page, the nights, the kWh table, the boxes; all acted on. Still to be checked: 75 L/s, the machine list, the emergency air at the bed.
- **Files:** `reports/gate-2/without-diesel-heater.md`, `nights-on-27-kwh.md`, `hood-air.md`, `machines.md`. **Next:** test that the garden unit's heat reaches the bed; place of the flap; how often the sun fills the battery in winter.

## Air, gas, heat and damp in floor plan 5 (2026-12-25)

- **Both climate units and both outdoor units stay at the rear.** No added gas, 0.49 kg each. The limits of -10 and -3 °C count only after a test shows that at most a third of the warm air goes straight back into the unit; **until then real -5 °C with both units, 0 °C with one; as a forecast low 0 and +5 °C.** The hob gets power only while **both** units are off.
- **Changed:** 150 mm between the outdoor units instead of 50; a fan of 80 L/s between garden and rooms; **the dryer leaves the entrance cupboard by the front door for the closed garden** (`dryer-place.md`; needs a lined steel box, the clearances are missing in the frozen plan, costs about 40 g of food a day), no dryer at all fails (53 to 93%).
- **Unmet:** SAF-25. In a one-minute leak 33 to 57% of the burnable limit on the room floor, 71% on average and about 100% in the middle on the worktop under the garden's unit: it can burn; 25 allowed. **Under the rooms' unit, at the dosing machine's screen, pump and lamp, 82 to 96% on average and 115 to 135 in the middle: it can burn.** The gas fans are drawn in the frozen plan but may miss gas from the unit's front edge. The outdoor units' valves stay shut until those fans pass a smoke test and a gas test. Pump, lamp and machine lose power together at 3%. At the 3% warning everybody leaves. SYS-004 (humidity): 97 to 98% in four cities, 94.6 in Phoenix, and only with the assumed storage of damp and the dryer in the garden. The raised bed still has to be simulated as a zone of its own.
- **Raised bed:** its floor is thinner than thought; a mattress on it gets wet below at 0 °C. Slats and 10 L/s of air under them.
- **Alarms without software:** all hung on one box. Now two boxes, two batteries, two sounders, and other mistakes corrected. Weight about 1 kg more, no product chosen.
- **Files:** `reports/gate-2/plan-5-air-gas-heat.md`, `alarms-without-software.md`, `climate-unit-places.md`, `sim/moisture/short_house.py`, `rooms_unit_air.py`, `rear_stack.py`. **Checked** by a separate reviewer, 10 findings worked in, second check still due. **Next:** **paused 2026-12-25;** layout places tray, dryer, garden fan and the wider stack; step C5 in the order of work; smoke and gas tests; the maker's yes to stacking.

## What holds the roof panels (2026-12-25)

- **On paper only, SAF-08 is still to be shown.** Fixed as the maker asks, a roof panel holds 0.95 times the wind of our rule; 2.0 is asked. The old wind factor of 1.4 was a guess and too low: 1.7 measured on a house model, up to 2.5 by the US code.
- **Proposed (DEC-044, provisional):** 15 light glass-fibre strips under each panel, made with the roof, glue, and a net of thin wires. Count with 2.05 at the measured wind and 1.39 at the upper one (3.1 and 2.1 only if the maker confirms a design load); one glue line open 1.03 and 0.70. Beside the skylight 30 to 50 mm are missing for the wires: so the skylight becomes 35 mm narrower (coordinator), no steel hooks. About 85 kg for six against 84 budgeted, perhaps 90 with all fittings. The leads pass through openings in the strips' webs.
- **Open:** the wires as second fixing are an idea; heat growth and cell drawing of the panel; the maker's yes; pull tests to failure; the wind at the nose.
- **Checked:** by a separate reviewer twice, 12 and 8 findings, the design changed both times; the last version still needs a second review.
- **Files:** `reports/gate-2/roof-panel-mounts.md`, `sim/roof-mounts/`, `tests/test_roof_mounts.py`. **Next:** a flow simulation of the nose; shell draws the strips; VT-07 for skylight, dish, screens and ground panels.
## Battery box cooling, draft (2026-12-25)

- **For the box under the floor only.** That place is on hold because of the blast of battery gas (fire barrier study). The hot switch findings stay in use.
- **Withdrawn: "the loop holds it below 40 °C".** The packs' own heat was counted too low (14 W). With 1% of the energy lost in the packs each way the box reaches 41 °C in the week, 42.5 in the hard case. All its temperatures are too low.
- **Result, on paper, six packs:** without cooling the box behind the wheels reaches 46.5 °C in a Phoenix heat wave and stays unable to charge all week. **A small liquid loop to the rooms, with tubes under the packs' metal floor, and lower tray ribs** hold it at 37 °C, 39 in the hard case, with 45 mm of foam on the sides and 30 below. About 13.5 kg (the earlier 9 was too low) and $600, all ASSUMED.
- **Lower ribs with foam over them** are the cheapest step: 1.2 °C for 0.3 kg. 60 mm of foam gives 2.9 °C for 6.6 kg and is too thick for the space as drawn.
- **Open conditions:** hot switches: no sheet read promises a mechanical switch exact enough; none may open above 42 °C; rooms at 30 °C or less; a fire engineer's yes to two tubes through the fire barrier; packs that touch the cold floor. SAF-02 is unmet when the loop or the room unit dies.
- **Fallback:** compressor cooler, 13 to 20 kg, no longer clearly heavier.
- **Files:** `reports/gate-2/battery-cooling.md`, `reports/gate-2/battery-box-leaks.svg`, `sim/battery-cooling/`, `tests/test_battery_cooling.py`.
- **Still to prove:** every heat path, weight and price; no part chosen. Still missing in `params/th01.yaml`; the weight list has 8 kg.
- **Checked:** three rounds by separate reviewers, 34 findings, worked in. Corrections after the third still need a review.
- **Next:** electrical picks switches; layout decides the foam; trailer checks the tray between the rails; digital twin with the new loop; bench test.

## Which virtual tests can run today, and six runs (2026-12-25)

- **Six safety tests ran for the first time, none passes its whole limit** (hand sums, many inputs ASSUMED). On a 10% slope plain chocks slide on wet grass and ice, and hold on a road only while the wheels keep their weight. Safety chains break in the jerk unless they are short or give way softly. Front legs are too weak if one stands 20 mm low. At 6 degrees of tilt the raised part meets the truck's bed. The roof sags too much beside the skylight. Rolling over in a 20 m/s side gust at 88 km/h remains possible.
- **What passes:** no tipping with a leg gone, room to the cab if the coupler opens, snow and a person on the roof away from the skylight, room to turn on level ground.
- **Four more ran after that** (`sim/road-and-leaks/`), none passes whole: heavy furniture holds only with good inserts or frame bolts; after a burst tyre the house stays in its lane only on a straight road; in a curve or strong side wind it leaves it; a cracked drinking tank sprays past any pan that fits; one dead sensor can let an empty water heater burn dry. A stuck thermostat is stopped in time.
- **New page: [what must be true before anyone sleeps in or tows this house](gate-4/before-people.md).** Each rule with its state today and who owns it.
- **Two more tests** (`sim/air-and-gas/`): gas of one failing battery pack can be too much indoors, even with the fans off, and on a way out near the box; a blocked bed duct is noticed by the carbon dioxide alarm only; the fan alarm misses it.
- **Real tests follow the newest rule texts:** railed platform instead of a harness anchor, neck prop, blocked ducts, lamp and rinse limits (PT-16, 19, 28, 29, 36 to 39).
- **All virtual tests sorted:** already run by their thread, can run today, waits for a design, only on the real house.
- **Weakest input:** the wind figures; the gust uses 0.5 to 1.7 times the resistance of the full house within our own guesses.
- **Checked:** by a separate reviewer who recomputed all six, 12 findings, acted on; the corrections were tested, second review still due.
- **Next:** trailer thread for chocks, chains, legs and room to turn; sway thread for the gust in its 3D model; shell thread for the skylight's edge.
- **Files:** `reports/gate-4/which-tests-can-run.md`, `sim/road-and-parking/`, `tests/test_road_parking.py`.

## Tests for the seven rules that had none (2026-12-25)

- **Written, still to be run:** four virtual tests (IT-41 to IT-44) and five real ones (PT-35 to PT-39) for the rear bar, the diesel cans, the ultraviolet lamp and the waste tank. Width (LEG-02), label (LEG-03) and model parity (SYS-012) need no numbered virtual test; the reasons are in `requirements/traceability.md`.
- **First sums show three rules that need another look** (CALCULATED, partly from ASSUMED values): diesel cans 1 m from a way out are too close if the tray burns: 1.2 to 2.3 m would be the least in still air. Now proposed: 3 m and always out of the upwind side, where the sum gives 1.5 kW/m² at most against 2.5 allowed; a fire engineer has to confirm it; the waste tank's stop at 90% leaves 12 L where the acid rinse needs 25, so the rinse is to get its own container; the ultraviolet limit fits a 254 nm lamp, and LED lamps need about half, 0.1 microwatt/cm² (ICNIRP).
- **Rear bar:** a steel tube of about 23 kg can do it on paper, without posts and brackets; 35 kg are in the budget. The frame must take 175 kN at each post, and 17.5 kNm of bending for every 0.1 m the bar hangs below it. No real test loads our own rear frame.
- **Still to prove:** all of it. No bar, can, lamp or tank stop is drawn. The burning figures are those of kerosene, the nearest fuel in the source; sources were read as summaries.
- **Next:** the owners of SAF-24, SAF-42 and SAF-46 look at their limits; trailer draws the bar with the rear of the frame.
- **Checked:** by a separate reviewer, 12 findings, acted on: limits left out, a real test in the wrong order, a wrong formula without effect on the result, and a hole in the check of gaps. The changes were tested, second review still due.
- **Files:** `interfaces/test-plan.md`, `tests/physical/tests.csv`, `sim/safety/first_limits.*`.

## Loading plan for moving day (2026-12-25)

- **Result:** the truck load is about 436 kg (962 lb), spare wheel, 23 kg of strap gear and 39 kg of test gear and the battery driver included: 324 kg in the 8 ft bed under a limit of 43 cm, six closed boxes among it; in the crew cab, bench in, 42 kg of soft bags and 12 L of water in soft pouches, **nothing hard behind people**; both window ladders on a rack over the cab. CALCULATED from mostly ASSUMED sizes, tried by nobody.
- **Spare wheel compared:** upright in the bed the house hits it at about 52 degrees of turn; left at home two people can be stranded; without the rack 50 to 65 kg of things stay home. No weight is added to the house.
- **House anchors stay at their place** (provisional): 1.22 or 1.52 m long, they fit nowhere; each place keeps its own set. No place yet for push pole and driver's bar.
- **Truck:** door sticker at least 4,500 lb, rear axle reserve at least 4,100 lb (coordinator); the load needs about 4,125 to 4,235 lb.
- **Rear axle: yes on paper for bare trucks, still to be shown for a real one:** 318 to 661 lb left with a full tank, diesel Ram the tightest. Buying rule 4,000 lb, 4,100 proposed.
- **Moving day** (`reports/gate-4/moving-day.md`, `sim/moving/`): two people can do about 100 miles in a dry day; one alone falls short of that. What would change that: `reports/gate-4/one-person.md`; the pull test of the anchors and the climb out of the windows keep two people. All minutes ASSUMED.
- **Handbook, 2026-12-25, 07:20 UTC, branch `gate4/driver-cards-2`:** climate's newest rules (`gate2/cold-nights` 73e3597 and b592cef, CALCULATED there). Cold limits below are replaced: on a 30 A post forecast low at least 0 °C with both units, +5 °C with one; -5 and +2 come back only after climate's test. Nobody stays under a forecast low of -5 °C, stricter than SYS-006. Compared with the source by the author only. Later the same morning: plumbing's plan for floor plan 5 (`gate2/quick-drain` add90c2a) and the wiring plans (`gate3/wiring-plans` d760282): frost hose, 170 L tank and 2.4 days of water, shock rescue, order of plugs, steps and straps (still to be tried). **All 38 pages were read once by one separate reader, 15 findings, acted on; those corrections still need a second reading.** Driveway limit from `gate3/floor-pack-road` 3a730780, hand sums, review still due. Still to be settled: the start buttons are inside while the red switch is outside; a window ladder on a live house; whether the bed window on the door side stays first in a battery fire.
- **Handbook, second batch, 2026-12-25, 07:05 UTC, branch `gate4/driver-cards-2`:** 38 pages; page 17 for the can under the dosing machine (from `gate3/garden-safe-food` 6a13fd25), wheel fire, bed door shut by a fault, wind meter that wakes, food always cooked. One separate reader over this and the 06:45 batch, 12 findings, all acted on, corrections still need a second reading. Unproven: everything; the machine's legs, the tub for cleaning and the can's floats still have to be drawn together.
- **Handbook, 2026-12-25, 06:45 UTC:** card 10 follows the sway study's stricter table (SIMULATED there; the 5 mph corner row is still to be run): to shelter bends 10 mph, corners 10, 8 and 5 mph. No sleeping on ice, packed snow or slick mud. Anchor pull test: mark at 1 kN, 30 mm at most. **Nobody sleeps in the raised bed, at any temperature, until its smoke door closes itself at an alarm and has been tried:** behind a shut door CO2 passes 2,500 ppm in half an hour and 10,000 by morning (CALCULATED by climate, elsewhere). This replaces "no frost nights" below. After that, on a 30 A post: forecast low at least -5 °C with both units, +2 °C with one. 
- **Newest batch, 2026-12-25, 06:40 UTC:** no frost nights until the self-closing bed door is fitted and tried; cards 13 (live or moved house, valid only after a wet test of steps and rail) and 14 (acid in a drain); can for rejected plant food; no acid on the road. One separate reader, 10 findings, acted on, second reading still due. Electrical answered at 06:39 (judgment, no second reader): strap alarm in wind sends people out of a live house; somebody outside switches the post's breaker only while a person hangs on it; straps first, then insulated steps at both doors, only then plug and main switch.
- **Wind lowered again, 2026-12-25, 06:06 UTC; replaces the 13, 11, 15 and 18 m/s below:** with six straps sleeping up to a forecast gust of 8 m/s, alarm at a real 12, out before 15; without straps nobody sleeps, and unhitching or practice only up to a forecast of 6. CALCULATED, provisional.
- **Slower in bends, 2026-12-25, 06:03 UTC:** card 10 and the driving-off page hold sway's newest table (dry bends 40 mph at most) and less leftover water (4, 3, 2 L). SIMULATED, sway's corrections still to be read by a second person; that the tanks run that empty is shown on paper only, up to 2° out of level and with no hole blocked (`gate2/quick-drain` 4ae34c8).
- **First evening, 2026-12-25:** card 12, ten lines, is all a stranger must read on the evening itself; before it were 11 cards and 10 pages. Which cards could be merged: end of `reports/gate-4/owner-guides.md`. One separate reader, 8 findings, acted on; no real stranger has tried it.
- **New rules taken in, 2026-12-25, 05:40 UTC:** no sleeping over a battery until its gas path is proven; out before gusts of 18 m/s, sleeping up to a forecast of 13 m/s dry, 11 wet; window ladders by tape (new page 13); strap alarm, bed fan, hubs after a drive, empty house in frost, no loose electric heater. The battery-fire lines on card 1 are a judgment; whether they work is unproven. Later the same hour: two wind tables on card 8 (forecast and measured gust), hot battery at 42, 45 and 53 °C, gas pipes on a move, sink cleaned after the garden tanks, narrower ladder limits. One separate reader: 15 findings, acted on; second reading still due. All provisional.
- **Handbook read as a whole** on 2026-12-25: 38 pages now, one of them a practice weekend at home; the pictures it needs are listed in `reports/gate-4/handbook-pictures.md`, the diesel heater gone from all of them, with shore power, plant food, tap water after a move, and ground anchors on pages of their own; ground panels now stay packed on dry ground too; new card 10 for a swaying house and a burst tyre; a word list in its README. Then every emergency card was read by a stranger to the house, twice, and the corrections checked by a third reader: 36 points, acted on, the last 15 still need a second check. New: card 0 "Which card?", card 11 "Somebody is hurt" (from published first-aid pages, a doctor still has to check it), the water page. Nobody sleeps there at forecast gusts over 18 m/s (provisional). Open: no alarm wakes people when the heat stops; the ways to clean the water after a move are on paper only, so bottled water only at every new place; which switch cuts all power. SAF-40 and SYS-011 stay unmet.
- **Tying down is still to be solved:** no known tie points in the bed hold SAF-08's 3 g.
- **Example truck:** Ford F-350 2025, gas, single wheels, crew cab, all-terrain tyres (pull request 50). `reports/gate-1/gooseneck.md` still names payload figures that leave the people out; its owner has to correct that.
- **The chains are out of arm's reach** from the side of the bed as drawn. Nobody can hitch until trailer solves it.
- **House:** 150 kg by cupboard, 55 kg in the last metre at the rear wall (130 before, 134 allowed), nothing over the truck.
- **Found on the way:** the neck prop on sale only steadies, it is too weak for the hitch load; pads of 19 mm are still to be calculated for the legs.
- **Ladder hook:** hanging free it bends in side wind (0.9 times to yield). Recommended to draw: an arm that drops into a deep flush socket, stand-off legs on the wall 650 mm lower, foot always tied (3.0 times). Socket, latch and wall still to be shown.
- **New page:** the garden on the road, from the garden study's plan on paper.
- **Next:** trailer: chains, tie points, roof rack and its clearance, prop, pads. Structures: the hook. Garden: do pumps draw from tanks at 25 L. Layout: crates and ground panels both stand in the aisle.
- **Files:** `reports/gate-4/loading-plan.md`, `sim/loading/`, `handbook/routines/8-packing-the-truck.md`, `tests/test_loading.py`. Cloud work: still to be copied to the owner's computer.

## Handbook for the shorter gooseneck, hitching, ladders (2026-12-25)

- **The older pages now fit the chosen trailer,** fire card first. Two new pages: unhitching and hitching, alone or with two people.
- **Nobody can hitch up by them today:** coupler, second latch, chains, breakaway switch, and front legs are missing.
- **Ladders at the bed:** none found can simply be screwed on, because the wall ends 0.7 m under the sill. Recommended: a fire-service wall ladder, 8 ft, 6.4 kg, rated 750 lb, on two locking hooks we still have to draw. With hooks and handles about 8 kg a window (ASSUMED), 8 kg more than the list for the two. By one window two people miss the 60 seconds; each at their own window about 51 s (CALCULATED from ASSUMED times).
- **Packing list for the truck** after the owner's mild weight plan: 223 kg listed, cords and gear still to be weighed. The house water is drained for a move, the garden's tanks are pumped down to 25 L and its roots stay wet. Replaced by the loading plan above.
- **Unsolved:** wet ground panels before a storm; the force for the anchor pull test.
- **Still to prove:** everything marked * or (open); nothing was tried on a real trailer.
- **Hitch load on the pages now:** 18.8% of the house at least, 2,700 lb (1,225 kg) at most, both as shown on the scale; both waste tanks and the drinking tank empty (sway study, pull request 46). Speeds for forecast gusts are there too, provisional, review still due.
- **Checked:** by a separate reviewer, three rounds, 30 findings, acted on; the last eight corrections still need a second review.
- **Next:** structures draws the ladder hooks; trailer chooses coupler, chains and legs; layout places the ladders.
- **Files:** `handbook/`, `reports/gate-4/handbook-gooseneck.md`, `reports/gate-4/escape-ladders.md`. Cloud work: still to be copied to the owner's computer.

## Owner's guides (2026-12-25)

- **Four drafts for the shorter gooseneck:** quick start, where to park, glass and shades by season, end of life and recycling.
- **Nobody could follow the quick start to the end today:** no hitch figures for this trailer, no unhitching steps, no pull figure for the anchors, no fixed ladders. Its first table says so. Seven places where older handbook pages no longer fit are listed in the report.
- **Found:** ground panels are forbidden on wet or dewy ground, and the pages still lack how to switch them off once it is wet. With them packed, the roof alone gives 2.5 to 7.4 kWh a day in winter (CALCULATED). About 1 t of glass fibre glued to foam has no known recycling route.
- **Still to prove:** every limit marked * in the guides; night shutters have weight but no design; wind is missing in the screen calendar.
- **Checked:** by a separate reviewer who followed the quick start, 21 findings, acted on or flagged; corrections tested, second review still due.
- **Next:** handbook thread corrects the older pages; electrical: safe way to switch off wet ground panels; trailer: unhitching steps, hitch figures; structures: anchor pull test.
- **Files:** `handbook/guides/`, `reports/gate-4/owner-guides.md`, `sim/owner-guides/`, `tests/test_handbook.py`.
## Daily electricity without the garden (2026-12-25)

- **Six roof panels fall short of the house's need in all of the five cities,** even as a yearly average. The yearly balance counted about 3 kWh a day too little; the load list gives 10.2 before heating and cooling. Electrical is redoing its table.
- **Real products save about 2 kWh a day,** 7 kg lighter, about $3,000: low-power water valves 0.56, 75 L refrigerator 0.37, fresh-air exchanger 0.36, dish off at night 0.23, pressure cooker 0.22, inverter B off 0.20, contactor coils 0.10. Still short by 0.5 (Phoenix) to 4.4 (Minneapolis).
- **The hot water valves have no low-power product yet;** about half of the valves' 0.56 hangs on that.
- **Battery half A carries too much** while B has some to spare in Denver and Phoenix.
- **The fresh-air exchanger of the study is no longer made.** Proposed: RenewAire EV Premium S with a preheater to -10 °C (`reports/gate-2/air-exchanger.md`). Both fans run on in frost. Still to be solved: too loud at the pillow by 12 to 15 dBA without a silencer; no frost test; place in the layout.
- **Checked:** two separate reviews (13 and 11 findings), answers changed; corrections still need a second review. Everything is still to be measured.
- **Files:** `reports/gate-2/daily-power.md`, `electronics/daily-power/`, `sim/air-exchanger/`, `tests/test_daily_power.py`, `tests/test_air_exchanger.py`.

## Solar panels hinged to the house or on its walls (2026-12-25)

- **Closed (DEC-039): six fixed on the roof, none that move, none on the walls.**
- **Moving:** four cost 155 to 177 kg (roof mounts thread) and must be in when nobody is home; 22% more power a year at best then. If ever drawn: sliding tray T4r with four rails.
- **Walls:** two 175 W panels fit, 15 kg, 260 to 380 kWh a year. Every place is within 1 m of an escape window and no wall fire result was found.
- **For the fire role:** the roof panels are roof class C at best by their maker's manual; nobody has checked them above the bed windows.
- **Owner's page:** `reports/gate-2/eight-loose-panels.md`: keep or leave the eight loose ones. Open, the owner decides.
- **Checked:** three separate reviews (12, 10 and 8 findings); last corrections still need a second review. Everything is still to be tested.
- **Files:** `reports/gate-2/panels-hinged.md`, `panels-on-the-walls.md`, `electronics/ground-panels/hinged.py`, `walls.py`, their tests.

## The eight loose panels: cut lead, lighter panels, dry ground (2026-12-25)

- **Still to be solved. Proposed stricter rule: no loose panels connected anywhere outdoors with today's wiring, wet or dry.** A hand on a damaged lead and one on the house closes the circuit without any soil (244 mA). Dry grass still lets about 61 mA through a barefoot person. Adoption still open.
- **Floating panels help against one bared wire; against a lead cut right through they fail.** Three candidates, each with a blocker; no complete set of parts exists.
- **Damp mornings that dry by noon: the ban should stay.** The tissue check is withdrawn as a permission.
- **Lighter panels:** folding 400 W, 11.2 kg, about 20 kg less for eight (0 to 20), 97 V instead of 122 for two in a row. Worth it only once the panels may be used.
- **Checked:** one separate electrical review, 10 findings, answer changed; corrections still need a second review. Everything is still to be tested.
- **Next:** electrical judges the rule and the floating 24 V battery idea; power and food count these panels as unconnected.
- **Files:** `reports/gate-2/loose-panels.md`, `electronics/ground-panels/cut_lead.py`, `tests/test_cut_lead.py`.

## Ground panels carried on the house (2026-12-25)

- **They can stand clear of the ground, but every moving mount costs more weight than it is worth (DEC-039, adopted for the design, release later).** Six panels fixed on the roof work in any weather; all eight loose ones stay aboard for dry sites, 14 in all.
- **Why no tray:** with wind and three outings a week it stays in for 25 to 45% of the sun (29 to 57% on a harder reading), adds 27 kg (11 to 76) for four panels or 60 for six, and could tip the house if stuck out in a 22 m/s gust.
- **Damp places:** a site with a hookup gives the same energy in one to two hours. The dry-grass check by the hour helps in summer, hardly at all in Seattle and Minneapolis in winter. **The ban on wet and dewy ground stays.**
- **Danger:** two watched bonds alone fall short; a damaged lead in reach of someone on wet soil can still give 122 V after one failure when legs or straps earth the frame.
- **Checked:** three separate reviews, findings acted on; the last corrections still need a second review. Everything is still to be tested.
- **Next:** layout puts the roof fan in a wall and draws six fixed panels; electrical redoes the strings.
- **Files:** `reports/gate-2/panels-on-the-house.md`, `decisions/DEC-039.md`, `electronics/ground-panels/tray.py`, `on_house.py`, `dry_grass.py`, `tests/test_tray.py`, `tests/test_panels_on_house.py`.

## Ground panels on wet grass (2026-12-25)

- **Still to be solved. No ground panels on wet or dewy ground (DEC-037, proposed).** Screened leads, faster shutdown, stands, a raised mount and a converter at the panel each leave 61 to 122 V after one failure, alone or together.
- **Direction to work out:** sixteen 24 V panels on the same eight boards, each on its own lead, with isolated converters at the house: about 29 V after a cut lead or panel and no path to earth. Costs about 29% of the ground panels' power, at least 26 kg and roughly $5,500.
- **Missing:** an isolated converter that also works as a solar controller at 20 V; its frost stop; an insulation check; plugs that make joining two panels in a row impossible; the panel's temperature figure.
- **Limit open:** 15 V internationally, 30 V in two US rules, all read as quotes only. The electrician decides.
- **Checked:** by a separate reviewer, 12 findings, acted on; the corrections still need a second review. Everything is still to be tested.
- **Next:** electrical judges the direction; rerun crop light with wet days counted.
- **Files:** `reports/gate-2/ground-panel-safety.md`, `decisions/DEC-037.md`, `electronics/ground-panels/`, `tests/test_ground_panels.py`.
## Interior materials, colors and light (2026-12-25)

- **Proposed (DEC-043, provisional):** "Quiet oak" for the shorter gooseneck: pale walls, oiled oak only on low fronts, table and headboard, pale linoleum, moss green wool, aluminium honeycomb board.
- **On paper:** weight about equal to today's list, garden blind included. Fixed finishes hold 625 against 3,166 MJ. Lamps 37 W, 45 Wh a day. Materials about $5,585, $3,500 more than today's.
- **Biggest risk:** 60 kg or more if the board only comes with 1.0 mm skins.
- **Cabinets drawn (`reports/gate-2/cabinets.md`):** ten furniture blocks weigh about 132 kg in aluminium honeycomb instead of the 118.5 in the plan. Possible, still to be booked: less furniture 19 kg, a sheet-lined shower with a curtain about 18. One kitchen block of 1,200 mm is 289 mm too long for the present plan. Overhead cupboard 11.7 kg, hob cupboard 19.0.
- **Affects others:** the room stores about 4 times its air's moisture instead of 6 (3.0 to 5.8), so the moisture study should run 3 and 4. The garden's lamps need a blind in four parts, 9.9 kg, with a fixed strip up to the skylight that lets air through. The blind has no line in the weight list.
- **Low second bed (2026-12-25):** is too big for the rear now; under the power bay the fire study refuses it. Only with a new place for the power bay. Until then nobody sleeps aboard who needs help to get out. `reports/gate-2/low-bed.md`, `interior/lowbed/`.
- **Storage (2026-12-25), proposal:** two people's things are about 215 kg of 270 allowed and just fit; room is the limit, weight is fine. Missing: a food pull-out (14 kg) near the front door, 25 instead of 10 kg on the parked clothes cupboard's label, a place for the compost unit. The stairs hold about 110 L instead of 243. On the road 110 kg ride in the truck (120 chosen; room runs out first) and 104.5 in the house (150 booked). `reports/gate-2/storage.md`, `interior/storage/`.
- **A day inside (2026-12-25), proposal:** five moments that annoy most, with cures: hob on means table folded, short drying rack, silencer, back cushions. Open: the hood needs an opening and this plan has no desk window. `reports/gate-2/a-day-inside.md`.
- **Material board and picture list for version 4 (2026-12-25):** the light furniture board with 0.5 mm skins is a special order; the stock one makes the house about 28 to 33 kg heavier. Asking the maker needs the owner's yes. Pictures wait for seats and troughs. `reports/gate-2/material-board.md`, `reports/gate-2/picture-list.md`.
- **More light in the lower room (2026-12-25):** three warm white paints (fronts, garden frame, wall behind the hob) give about 18% more light for no weight, simulated; opening cupboards gives nothing. The old 5% for the smaller skylight was too low. Adopted provisionally, values in `interior/scheme/surfaces.yaml`. **Layout's hours (66 and 73%) are withdrawn,** its model had the garden front as a wall; new run coming. **Floor plan version 4 read: `reports/gate-2/plan-4-check.md`, five changes; both climate units hang where climate says no.** `reports/gate-2/room-light.md`. Bare climate units instead of boxes: `climate-units-look.md`. Interior's answers to the list of wall, floor and roof plates: `fixing-answers.md`.
- **Garden front and top, fitted to floor plan 5 (2026-12-25), proposal:** 450 mm shorter, two wide leaves and two panels of flame-retardant polyester film without fluorine (no ETFE: it gives off hydrogen fluoride when it burns), 36.6 kg and 11.8 above; plan 5 books 38.9 in all. The rear post stands under the skylight's hole, so one rail runs on to the ceiling behind it. Holds all road loads on paper (1.59 where 1.5 is needed); a floor bolt must hold up to 3.3 kN, ask for 3.5. Floor gap closed, climate must agree. **MUST: a smoke alarm inside the garden.** Open: inserts, film sample, SAF-25, evening light, a rerun of the daylight. `reports/gate-2/garden-front.md`, `interior/front/`. **Three design remarks on plan 5:** `reports/gate-2/plan-5-check.md`.
- **First pictures of the whole house (2026-12-25):** materials, light, four camera places and captions for the Blender draft in `reports/gate-2/first-pictures.md`. Review still due.
- **Where the light furniture board comes from (2026-12-25):** made to order by more than one maker, smallest order and price printed by none. Count 115 kg for the ten blocks with less furniture (118.5 in the plan). Every door needs three hinges, every corner eight rivets. Way back with stock tube, sheet and honeycomb walls: 124 kg, 6 over (`tube-frame.md`), so it stays the second choice. Unproven: all of it, no pull test. Next: the owner's yes to ask the makers. `reports/gate-2/light-board.md`.
- **Third floor plan checked (d357b2d, 2026-12-25):** freezing has to wait. 5,659 kg against 5,670, garden trough too long, bath's way out leads through the shower, 5 mm where the fire wall needs 12, no drawn space for the battery, no air for the hood. Storage really about 0.73 m³, 1.05 with the free mushroom places. `reports/gate-2/plan-3-check.md`.
- **Second floor plan checked (2026-12-25):** ten changes for version 3. First: steps at the rear glass door, a table that leaves 600 mm, air for the hood, no window behind the hob, dosing machine 30 mm to the rear. `reports/gate-2/plan-2-check.md`. **Two people get a table by the garden near the front door,** because climate replaces the troughs by two closed boxes behind x 2,200; stay off them until a gas test has passed: `reports/gate-2/table-place.md`. Look of the boxes: `reports/gate-2/climate-boxes.md`. **Outside of the house:** warm white over pale grey recommended, no dark paint near foam or battery, no known fire class, second review still due after its corrections: `reports/gate-2/outside.md`. **Compost unit: proposed to drop it** for a sealed 7 L pail, a departure from the brief: `reports/gate-2/compost.md`.
- **Files:** `reports/gate-2/interior-scheme.md`, `interior/scheme/`, `interior/cabinets/`, `decisions/DEC-043.md`, `tests/test_interior_scheme.py`, `tests/test_cabinets.py`.
- **Checked:** by two separate reviewers, 12 and 10 findings, acted on or stated; the corrections still need a second review.
- **Still to prove:** every built-up piece in a fire, damp or on the road; the board's fire class; all light figures (hand sums); board areas. Pictures are impressions.
- **Next:** written proof of the board; samples only with the owner's yes; furniture details into CAD.
## Sun screens and night shutters (2026-12-25)

- **Chosen, provisional (DEC-042):** framed sun screens bought to size on beds, bath, kitchen and the new rear glass door, screwed to the leaf for the hot season; our own hand-cranked rollers on garden window and skylight only. No motor. No separate night shutters.
- **Weight:** 18 kg (16 to 22, floor plan 5) in place of 68 in the weight list, CALCULATED, partly from ASSUMED parts. Hinges, push bars and gas springs of three escape windows add 5 (3 to 8) to the windows. All seven framed: 12 kg, but a dark garden all summer.
- **Found on the way:** covers inside the glass make it wet in frost (against SYS-005); finished roller screens would pass the travel width.
- **Escape windows, on paper:** one push frees them, a gas spring swings them out in gusts up to 11 to 13 m/s on that side; by hand they start up to 18. A thick ice crust is still to be shown to break. Nothing outside may stand above the sill: the ladder now proposed would block them. Safety must decide on a one-push bar beside a bed.
- **Frame:** a window that opens needs three hollow seals: 14.3 °C at its coldest spot, 8.7 and wet with one (SIMULATED).
- **Glass on the road:** outer vacuum pane tempered, no added weight; no window faces forward. The brief's wish is met only in part.
- **Wind:** the two rollers up above 10 m/s until a sample is tested, then 17. Nobody home: nobody moves them; down only if the forecast stays under the limit.
- **Still to prove:** everything on real parts: framed screens at road speed and their real weight, rollers outdoors, escape in ice.
- **Checked:** by a separate reviewer three times, all faults acted on; the last version, with framed screens, second review still due.
- **Next:** weight takes the numbers; shell sets the garden window flush inside with a notch; layout hinges beds and bath at the side, outwards; one framed screen as a sample with the owner's yes.
- **Files:** `reports/gate-2/shades-and-shutters.md`, `sim/covers/`, `decisions/DEC-042.md`, `tests/test_covers.py`.

## Which test and design stand behind each rule (2026-12-25)

- **Result:** 0 of 68 requirements have passed their virtual test, and no real test has started. 22 have at least a design, a numbered virtual test and a planned real test; for 14 of these the virtual test already misses its limit. 13 rules have no numbered virtual test, 5 no planned real test, 37 nothing designed or no file that names them. The page lists them, worst first.
- **A check** in the test run stops a merge when a test, rule, hazard or decision number leads nowhere, or when a new gap is missing from the list. Listed is one thing, accepted another.
- **Limits:** a link says only that a file names the rule; whether the design or the test is good enough stays open.
- **Checked:** by a separate reviewer, 10 findings, acted on; the changes were tested, second review still due.
- **Next:** owners close the gaps; VT-06, 12 and 15 need a rule they belong to.
- **Files:** `requirements/traceability.md`, `trace.py`, `trace-gaps.yaml`, `tests/test_trace.py`.

## Last interface sheets and climate sequences (2026-12-25)

- **On paper only.** Four new sheets for the shorter gooseneck, which the owner has chosen: garden and bed (ICD-08), shell and chassis (ICD-09), solar roof (ICD-10), towing and water tanks (ICD-11). `interfaces/climate-sequences.md` says which machine does what at home, away, on the road, in deep cold, heat, smoke and a refrigerant leak, and what happens when one fails.
- **Found:** 46 more points where two designs disagree, 34 about people (`interfaces/disagreements-2.md`), none settled. Worst: on a refrigerant leak the controls start the fan that climate forbids; on battery gas they keep a fan on and may light the heater; seven of 16 climate machines are unknown to the controls; four of five water tanks are wider than the sway rule allows.
- **By hand (CALCULATED):** a roof panel holds 1.16 times our wind rule where 2.0 is asked, if the ASSUMED wind factor of 1.4 is right. As drawn, drive only with the waste tank emptied.
- **Still to prove:** all of it. Tank places, axles and hitch loads are provisional; the frame is being recalculated.
- **Checked:** by a separate reviewer, 15 findings, all worked in; the corrections were tested, second review still due.
- **Files:** `interfaces/`, `sim/interfaces/more_sheets.py`, `tests/test_more_sheets.py`. **Next:** owners answer the N-points, controls first; then tests IT-27 to IT-31 (`interfaces/test-plan-2.md`).

## Real tests, expert reviews and clean rebuild (2026-12-25)

- **Dosing faults (VT-17, `reports/gate-3/vt-17-dosing-faults.md`):** run on paper, corrected after review, **FAILED;** seven reasons with a fix each. In water up to 1.5 meq/L no single fault tried brings more than 0.3 L of too sour water into a loop in three days, unless somebody keeps pressing OK. In harder water 14 to 16 L of pH 4.90 pass when all pH probes, or the outlet probe alone, read 0.3 too high; chosen check: all three in two test liquids of a second make, after each calibration and weekly. A shorted main acid pump empties its litre in 17 minutes with nobody near. At 3.0 meq/L the machine delivers nothing. SIMULATED. Next: house cuts the machine's power on the acid alarm and keeps it off, the pH rule in the routines, dye test PT-09.
- **Failure analysis of garden and dosing machine (`reports/gate-3/garden-failure-analysis.md`, `safety/fmea-garden.csv`):** 42 failures, 14 can hurt alone. Worst: germs in raw food, then acid in an eye while no 15-minute rinse is shown.
- **All gates on one page:** `reports/gates-1-to-5.md`, what the brief asks, where it is, what is missing. No gate is closed.
- **Virtual tests:** none of the 25 has passed in full: 8 miss their limit, 13 are run in part, 4 are still to be started. Each of the 21 has one next step and an owner. Most must be repeated on the chosen house. Three of our limits are softer than the brief's and need the owner's word: small leaks with a tap open, what the 20 minutes of set-up cover, and two service jobs.
- **Real tests:** 39 planned in six stages, about 36,000 to 113,000 dollars, mostly ASSUMED. Twelve can start now, before the plan is final. Stage 1 of the grow trial should be bought first. Nothing is started, bought or booked.
- **Reviews:** six question sheets (fire, trailer, structure, electrical, gas and refrigerant, water), about 7,500 to 24,000 dollars, ASSUMED. None is ready to send; nobody was contacted.
- **Ten largest risks** ranked again. New at the top: weight. Today, before the weight plan, the chosen gooseneck is 1.2% over 12,500 lb in the middle estimate (frame still a draft, review still due). Then protections that fail together or die unseen, and heat or cold with the machines dead.
- **Clean rebuild (VT-25):** the README's package list was too short. Now `requirements.txt` and stored weather; 25 of 25 steps and 343 other tests pass on GitHub's clean Linux machine. On GitHub's Windows machine three CAD steps fail because Blender crashes there, probably for lack of a graphics driver. A trial by an outsider is still to come, so SYS-018 is unmet.
- **Concept 0.1:** still a draft. The owner confirmed the license table (DEC-051). First a house on the chosen trailer, and merging the finished branches.
- **Checked:** by a separate reviewer, 19 findings. The worst were about the order and the stop rules of the real tests: house without anchors, sleeping before the escape trial, gas tests with people near. All were acted on; the corrections still need a second review. Web prices still need the reviewer's check. Three tests added later (acid bay on the road, latches, storm straps) and the list of next steps had their own review, 12 findings, acted on, second review still due.
- **Next:** the missing virtual tests go to their threads; a yes for the first real tests; rank the risks again at the next gate.
- **Files:** `reports/gate-4/`, `safety/reviews/`, `safety/risk-register.md`, `tests/physical/`, `data/weather/`, `requirements.txt`, `.github/workflows/clean-rebuild.yml`.
## One parts list for the whole house (2026-12-25)

- **154 lines from main and all open branches: 10 chosen, 84 candidates, 42 without a product, 18 ruled out.** All provisional; nothing bought, nobody asked for a quote. The list chooses nothing.
- **Products to judge:** 66 found for 34 empty or sold-out lines, each with its doubt (`bom/candidates.md`). For 18 lines one meets what was read, always with a point open.
- **Still nothing that does the job:** clamp against voltage peaks, carbon dioxide alarm with own battery, small cooling pump. The 30 mA sensor only with one for each panel row.
- **Trailer:** no hub, tyre or rim found is rated for the load after a burst neighbour tyre. Dexter's axles can be cut to our width, but its anti-lock unit goes to trailer builders only; Lippert's is on open sale without an axle in our width.
- **Tigo** (roof shutdown) names other makers' charge controllers as tested with it; the MidNite Classic we prefer is missing there.
- **Garden climate unit:** 35.6 kg net by the maker's sheet, read again; 45.6 is the packed weight.
- **Weights** are compared with the weight list of 2026-12-24, 19:07 (dab620b). The weight study has most of it already.
- **Files:** `bom/whole-house.md`, `candidates.md`, `whole-house.csv`, `whole-house.yaml`, `candidates.yaml`, `whole_house.py`, `tests/test_whole_house_parts.py`.
- **Checked:** the list by a separate reviewer, 15 findings, acted on, second review still due. Of the 66 products, 14 pages were read a second time, by another reader than the one who found them; the others once.
- **Next:** owners say yes or no; the list is made again after the open branches are merged. Still to be copied to the owner's computer.

## Refrigerant sleeves and spill trough (2026-12-25)

- **On paper only. SAF-25 stays unmet.** Each refrigerant pipe gets a glued tube with a two-half rubber seal, open outdoors. Leak test 10 kPa, at most 100 cm³ an hour, borrowed from the law for gas tanks in cars.
- **Trough:** 60 upright slots instead of holes. 23% of the burnable limit on the floor when level, 27% when it leans 0.3°, against 25% allowed.
- **Dropped:** a pipe that leads the gas outdoors. Wind of 3 to 6 m/s, frost or thinned gas stop it.
- **Still to prove:** frost on the seal, shaking, fire, joints outdoors (the maker must confirm), drains and cable tubes. About 13 kg and $1,320, in no list yet.
- **Files:** `reports/gate-2/refrigerant-sleeves.md`, `climate/sleeves/`, `decisions/DEC-035.md`, `tests/test_sleeves.py`. Reviewed once; the slots came later.




## First build plan, service jobs and set-up time (2026-12-25)

- **On paper only. Building from it is forbidden.** 84 steps (the newest figures are in the section on the order to buy in) with jigs, tools, hours, licensed work and a check after each, for the shorter gooseneck. The house is built on stands, weighed, and only then gets its axles. **Left open in the steps:** neck joint, legs and jacks, hitch share.
- **Size of the job:** about 3,100 hours, 670 of them by professionals; 19 months for two people at full time (14 to 28). **All bills about $443,000, range $335,000 to $579,000,** without the builders' own time or a truck. Nearly every figure is ASSUMED, no quote exists.
- **Provisional (DEC-034):** body panels bought cut to size.
- **Prices looked up (`manufacturing/savings.md`):** only about $32,000 of the parts rest on a published price of the very part. Two changes that lose little save about $23,700 together, mostly a farm shop instead of a hall. Checked by a separate reviewer, 10 findings, corrected.
- **Unmet:** service jobs within 10 minutes (six of the 20 commonest fail, 11 are still to be shown); set-up by one person in 20 minutes (SYS-002): newer times below.
- **Inspection plan (`manufacturing/inspection.md`):** every one of the 61 stops has a tool, limit, signer and a way back if it fails. A separate reviewer had 12 findings: frost lock, voltage peak and solar shutdown still have to be tried on real chargers; the front legs were rated too low (newest sum 44 kN each, review still due); the brake pull test was dangerous; refrigerant went in before its alarm. Corrected and tested, second review still due. The new steps and visits add about $5,000. **Open for others:** SAF-26 asks for 22 kN of a roof anchor with a harness, the anchor now sized is only a leash, so roof work is from a scaffold or platform; `neck-frame.md` says 40 kN legs, the newest sum 44.
- **Files:** `manufacturing/README.md`, `docs/build-guide/`, `reports/gate-4/service-and-setup.md`, `sim/service/`, `decisions/DEC-034.md`, `tests/test_build_plan.py`.
- **Still to prove:** every hour, most prices, whether a maker sells such panels one house at a time. 17 points stop a build today (`docs/build-guide/blockers.md`).
- **Checked:** by a separate reviewer, 12 findings, and again after the change to the gooseneck only, 10 findings (wheels chocked last, neck without a stand, work over the open joint, no step for ground anchors or for leaving the hall), all acted on; the corrections were tested, second review still due. Roof anchor (a leash only) and rear hold-down bars now have sizes from the shell study; the gooseneck's front legs carry the neck during the build. Gas-tight sleeves are drawn on branch `gate2/refrigerant-sleeves`.
- **Next:** release the neck joint, legs and battery box, then fill the open steps; access list into CAD; requirements role decides SYS-002 and VT-19; quotes only with the owner's yes.

## Service jobs in 10 minutes, VT-19 (2026-12-25)

- **Unmet.** With a small change for each job (about 4 kg, $600 together, all ASSUMED) 11 of the 20 commonest jobs fit on paper, 7 of them also when it goes slowly. Five more hang on a place still to be shown: water filters, garden strainers, diesel filler, filter and drain of the garden's climate unit (its filter comes out at the front every two weeks, manual of a sister model).
- **Four are out of reach:** the whole frost drain (about 38 minutes; SAF-22 asks for 10), the dosing machine's monthly routine, the roof panels, filling plant food and acid in one go. For frost, SAF-22 allows tanks that survive freezing or stay warm for 24 hours: to be tried first.
- **Files:** `reports/gate-4/service-access.md`, `sim/service/access.yaml`, `access.py`, `access.md`, `tests/test_service_access.py`. Separate reviewer twice, 10 and 8 findings, acted on; the last corrections were tested, second review still due.
- **Next:** list of places to layout, water and climate; a mock-up.

## Order to buy in, and the plan after the battery decision (2026-12-25)

- **Buy nothing big today.** First samples and their tests, then signed drawings, then ten things the frame and body are built around (about $98,000 before shipping and tax). Wall batteries, body panels in number, axles, dosing machine, garden climate unit, escape windows, anchors and made tanks only after their test: `manufacturing/buying-order.md`.
- **Out of steps, prices and parts list:** diesel heater, kitchen window; six battery packs replaced by two MG RS230 in the floor, a working design, nothing bought. 84 steps, about 20 months, bills about $457,000 (342,000 to 604,000). Most of the real tests, $36,000 to 113,000, come on top.
- **Ground anchors and electricity:** everything off, measure, then switch on and measure from inside. **It is impossible with today's drawing: red switch and start button are outside.** The first time is a test with the electrician (step R11, before anyone sleeps in the house), and after anchors the house is aired through the open door without power. Electrical's judgement, read by its reviewer: 12 V direct, 5 V alternating; low is no proof. Needs a main switch in reach from inside and a fixed meter.
- **Refrigerator:** Dometic NRX 80E, niche 590 mm deep.
- **Order sheets:** ten, in `manufacturing/order-sheets/`, none to be sent. No shop could quote fully from any of them yet. Largest gaps: track width, the neck's foot, a hub, rim and tyre for a burst neighbour. Read by a separate reviewer, 12 findings, worked in, second reading still due.
- **Battery in the floor, final working design in the steps:** the steel frame for both batteries is welded and tested early, after the real power plug was measured (new step F4), it goes in from above with the trailer frame (T3), then the fire floor from above, without a hole over the batteries and watertight as their roof (F1), both before the house floor; fire boards on the rails after the axles, and a wooden dummy of each battery up and down between them (R3), gas pipes tested by the air they take at 0.3 kPa (F2), battery (E6), one guard (F3). The house floor's plates over the battery are blind from step S3 on. Each battery sits on its own cradle and gets its plugs on the bench (E2); the guard goes on last. The axles may move 20 mm either way. Drains by the plumbing study, none over the battery (W2). **New too:** the smoke door of the bed (I5), the list of plates that the panel maker glues in (S1), insulated entry steps (R12), leaving a live house practised (R13). **Open:** maker's yes still missing, how much air a tight gas pipe may take, guard on a jack and heat through the rails still to be shown, 18 things too heavy for their plates, the way down for each battery between the axle tubes still to be checked in CAD, 453 mm of stairs beside the smoke door. Cost of the battery's steel, pipes and guards is a rough sum. **Checked:** by a separate reviewer, 12 findings, worked in. Ring, fire floor and the newest frame were read by a second separate reviewer, 8 findings, worked in, second reading of those still due.
- **Why it costs $457,000 (`manufacturing/why-it-costs.md`):** ten largest lines, a cheaper way for each. A farm shop for 12 instead of 19 months, borrowed tools and the owner's own cable pulling could bring it to about $412,000 to 418,000; real tests ($43,000 to 126,000, burn tests still to be priced) are in none of the sums. The house must then be allowed to stand beside the shop for months. Windows are now priced as designed, without vacuum glass. Most figures are assumed.
- **What to do first with real money (`manufacturing/first-money.md`):** three questions, then two talks of two hours with a trailer and a fire engineer, $650 to 1,190. 16 tests for $19,560 to 48,470 before the frame; burning the bed space and the battery come on top. Nothing bought, nobody asked.
- **Exit lights and sirens:** twelve and three in the parts list, with the connections thread. No lamp found has a gas rating, its own battery and 12 or 24 V.
- **Climate:** two ACiQ units, bare over fixed furniture, no seat within 1.5 m; troughs and closed boxes are both given up. Both on the rear wall with three gas fans under each; gas test open. Wet-pad fan out.
- **Seen before covered:** the list for an outside inspector (`reports/gate-3/before-the-build.md`) is in the plan; `plan.py` fails if a step hides a point before it was seen. Linings close after refrigerant pipes, power bay, roof entries and a first high-voltage test; a second one comes before the battery; the battery goes up before the house comes down. **Acid only after a tried 15-minute rinse (new step D5).** Ground panels are cargo, no step wires them. Separate review of the new order: 12 findings, all worked in, corrections still need a second review.
- **Order sheets compared with floor plan version 3** by the window study: 17 points worked in, among them six tanks instead of five; wheel-cover cut-outs missing in the body panels; a hood twice as wide as its place. Still to be checked: prices, makers' sheets, frame loads.
- **Products for empty lines:** 72 more read in `bom/candidates.md`, weights that differ in `bom/weights-found.md`. Owners pick; everything is still to be chosen. The deciding values of eight were read a second time (one was wrong: a hot-water valve bears only 65 °C on direct current), the rest once. None found: a bed-side carbon dioxide alarm, linked alarms for vehicles, a fast hot-water trip at 46 °C, a battery driver with a stated torque.
- **Brought to the frozen floor plan 5 and the frame file (2026-12-25):** steps, inspections, parts list, order sheets and first-money page follow `reports/gate-2/plan-5.md` (branch `gate2/interior-short`), `chassis/frame-v1.yaml` (branch `gate1/neck-frame`) and the newest `decisions/DEC-055.md` (branch `gate2/floor-pack`). New: the battery frame is lowered between two standing rails into shoes, rear bolts tightened before the dirty tank; the hangers share its bolt holes and replace a packer one end at a time; plug 140 mm at most; a battery goes in or out only with the house empty, the frame on stands and nobody under it; rear jacks 28 kN; gas fans under both climate units; carbon monoxide stop; five night trials within 3 minutes. **Still to be shown:** that the battery frame passes between the rails (3 mm a side), a lift 60 mm low, the axle clamp, the gas test. Where these branches change again, the steps have to follow. **Found by a separate reader (15 findings, worked in, corrections still need a second reading):** the bolts that hold the floors go through flanges where the frame file forbids a hole, so S3 and S11 have to wait; the shared bolts must come out past the fire floor, still to be tried; only 2.4% of weight is spare where step R1 asks for 3. Still to do: sizes on sheets 04, 06, 09 and 10 that still name plan 3 still have to be checked against plan 5.
- **Next:** prices for the battery's frame, fire floor, guard and pipes once they are drawn; still to be copied to the owner's computer.

## Parts that may disappear, and a lead battery (2026-12-25)

- **22 named products are gone, going, without a US seller or only for builders; for 8 no second one was found.** Those that would change the design most: the small controllers (Edge101), the light Sunman roof panels, the Truma frost valve, the Dexter anti-lock brakes. Look again before every order.
- **Sealed lead battery, a record only since the owner chose lithium:** products exist for most of it. No fitting voltage guard and no direct-current warmer found; 5 A a string is below what two makers advise; about $6,100 before box, meters and warmers, against $3,100 planned.
- **Drinking water pump:** still none that meets every point. It now stands where refrigerant can collect, so no brushes and no sparking switch, or a tight vented box.
- **Files:** `bom/at-risk.md`, `bom/lead-battery.md`, `bom/candidates.md`, `bom/whole-house.md`. Separate reviewer, 10 findings, worked in, second review still due. Pages read on 2026-12-25, nobody asked.
- **Next:** each owner takes the second choice into the drawing; questions to makers wait for the owner's yes.

## Quicker ground anchors (2026-12-25)

- **CORRECTION, safety: testing anchors by pulling against the house is forbidden.** That could push it sideways off its legs or make it slide. Each is pulled with a stand: a line under the house from the anchor on the other side, round a block, up to a hoist under a tripod. It always takes two people.
- **Only six places can exist on the shorter house, two of them on today's frame.** Six are for firm dry ground up to 4 degrees; wet, soft or steeper ground asks for ten, so there nobody sleeps in it, nor on ice. 45 m/s is still to be shown. The shell sum must be run again with the real places.
- **Minutes for six, all ASSUMED,** battery driver, stand: 114 for two people, 150 when one works and one watches; 80 and 94 where anchors stay in the ground; 8 more for switching the power off and measuring. Replaces 90 and 45. Buried lines must be marked days before. Anchor shafts probably bend in the test, so using them again at every stop is still to be shown.
- **Without anchors nobody sleeps in the house.** Day stop with somebody awake: gusts up to 15 m/s dry, 12 wet, 9 on ice. Empty for one night, coupled and chocked: 20 dry, 15 wet, 12 wet on 4 degrees, 11 on ice, **upper values, review still due**, and SAF-17 still forbids it. Quick aluminium screws are too weak in looser soil by their maker's own tests.
- **Files:** `reports/gate-4/faster-anchors.md`, `sim/service/anchors.yaml`, `anchors.py`, `anchors.md`, `tests/test_faster_anchors.py`.
- Checked by a separate reviewer, 10 findings, and the correction by another, 10 findings; all acted on, second review still due.
- **Next:** force, number and way of testing from the shell study; one trial in real ground (costs money, needs the owner's yes).

## Set-up in 20 minutes, SYS-002 (2026-12-25)

- **Unmet, and out of reach with the changes found.** Shorter gooseneck, calm dry day, one person: people may go in after about 42 minutes, Home mode after 76; two people 41 and 64. The owner's weight plan is in: table and benches come out of the truck, the garden travels with its tanks at 25 L and wet roots, and belongings, a full tank and the garden refill come later the same day. All ASSUMED; replaces the 35 and 23 minutes given before. Four changes (20 kg, $1,600, 5 minutes) wait for adoption: too heavy.
- **Missing until now:** after the truck engine has run at the house, 10 minutes of airing and a meter reading before anyone goes in (SAF-23). The handbook's arrival page needs that line.
- **Anchors take longer than everything else:** six on firm dry ground, first, which is advised for every night because the test line runs under the house: two people go in after about 202 minutes and are ready for the night after 251. Replaces 176 to 290.
- **Files:** `reports/gate-4/fast-setup.md`, `sim/service/fast.yaml`, `fast.py`, `fast.md`, `tests/test_fast_setup.py`. Checked by a separate reviewer, 12 findings, acted on; the corrections were tested, second review still due.
- **Next:** requirements role adds the airing to SYS-002; a faster way to anchor; an alarm with one test button that shows a dead one.
## Floor plan 5 of the chosen trailer (2026-12-25)

- **The shorter gooseneck, 7.4 m body, is the owner's choice.** Plan 5 is the one CAD builds: no unplanned overlaps, about 5,547 kg with 120 kg of belongings in the truck (CALCULATED).
- **Dosing machine:** moved 450 mm forward so that its screen and stop button can be reached; about 20 g of food a day less.
- **Misses:** seats closed until a gas test, and with people at the table the ways to front door and bath are under 600 mm, climate units too near dosing machine, hood and glass door, stairs 1,521 mm high.
- **Still to prove:** hold for the garden front's rear post under the skylight, standing at the machine beside the water cabinet, hood opening beside the front door, air for two stacked outdoor units, doors after a slide, storm place for the loose panels, daylight of plan 5. A separate reader calls it good enough to draw; the last small changes came after that.
- **Rear way out:** steps in one piece that hang on the guard bar, main switch and extinguisher in reach, grip and side lamps placed: `reports/gate-2/plan-5-ways-out.md`. A usable way out only once sized, built and tested; the trailer study has to confirm the bar.
- **Next:** the CAD model, the daylight run and the gas test.
- **Files:** `reports/gate-2/plan-5.md`, `interior/short/plan.py`, `cad/route/plans/gooseneck-7400.yaml`.

## New direction: gooseneck, 12,500 lb (2026-12-24)

- **Chosen at concept level (DEC-020):** a gooseneck with the bed area over the truck, 8.6 m overall. Newest likely weights: present gooseneck 5,368 kg, 5.3% under the limit; a gooseneck 1.0 m shorter 5,161 kg, 9.0%; a bumper-pull with an 8.0 m body 4,966 kg, 12.4% (DEC-028, CALCULATED from ASSUMED parts). **Only the last keeps the 10% rule.** The owner has been asked which trailer. The shared numbers still add up to 5,175 kg until then.
- **Truck:** any truck rated for it; needs 3,100 lb payload, 22,000 lb combined and an 8 ft bed. An electric pickup is no longer a condition.
- **Way back:** a bumper-pull with an 8.0 m body, 428 kg lighter. **The trailer choice is open:** the gooseneck is still to be shown to be steadier, and the bumper-pulls still need the same sway test.
- **Hitch load:** 19% planned, always at least 18% (raised from 17%, in review), 88 km/h (55 mph) at most, decided by the owner (DEC-030), at most 100 kg of loose things over the truck. 105 km/h lacks support (`reports/gate-1/gooseneck-sway.md`).
- **Still to prove:** brakes safe from locking, the neck corner, twist and side bending, braking in a turn, legs, way out of the raised part, every weight.
- **Next:** cut weight, interior layout, sway study, 3D frame model of the neck, then CAD. `params/th01.yaml` revision 10 holds the gooseneck's weights and outer places, at concept level. The places inside still wait for DEC-022. The studies below describe the 10,000 lb bumper-pull; its numbers are frozen in `reports/gate-1/params-bumper-pull.yaml`, which `load_bumper_pull()` reads.
- **Files:** `reports/gate-1/gooseneck.md`, `decisions/DEC-020.md`, `sim/gooseneck/`, `tests/test_gooseneck.py`.

## Network, security and updates (Gate 3 work, 2026-12-25)

- **Result (DEC-033):** six small networks with everything shut except four openings. The six controllers have no address and no radio; one serial gateway passes a few words in. Messages go one way. Looking in from far away is off by default and ends at a page that can only show. Updates by cable, signed, one controller at a time, with a way back by itself.
- **Proven in simulation (VT-18):** no opening beyond the plan from guests, things, both outside lines, IPv4 and IPv6; 30 days without internet and server with every safety rule kept, as long as the server's last word was something other than Away; power cut after every write of an update still leaves a working program.
- **Found:** a hijacked server could ask the controls draft for Away around sleeping people: 10 °C in frost, no water. The server should lose that word, and the gateway needs a limit. The router's 4 to 12 W are missing in the load list. The first candidate controller can hold only one signing key.
- **Still to prove:** a real router, the server's own software, Bluetooth and Wi-Fi of bought machines, Tailscale and the messages. No security specialist has looked.
- **Next:** controls take over the list in the report; the requirements thread takes HZ-70 and SAF-47; choose the router, then repeat the scan on it.
- **Files:** `reports/gate-3/network-security.md`, `software/network/`, `software/update/`, `safety/threat-model.md`, `sim/network/`, `tests/test_network.py`, `tests/test_update.py`.
- **Review:** two separate reviewers, 4 and 3 serious mistakes, all corrected and tested; the last corrections had no third review.
## Garden and dosing machine joined (2026-12-24)

- *(Harvest figures overtaken 2026-12-25, see `reports/gate-1/food-choices.md`.)* **Harvest with the screens outside the glass:** the plan gives **629 g/day, 521 with four moves a year,** instead of 620 and 552. Mushrooms now lose 6.4 weeks after each move instead of 4. Weakest city March to October 617 / 509. Recommended limit instead of 800: 450, and 300 in winter; four roof panels would miss the 450 (428). The owner decides after the trailer (`reports/gate-1/harvest-target.md`).
- **OVERTAKEN by floor plan 5, see "Food in floor plan 5" (older plan):** **Food with the six roof panels only, no mushrooms, 2.28 m² of leaf area, 15% of leaves lost:** 412 g/day on average with the garden on a hookup (354 in Minneapolis to 467 in Denver; about 3,700 kWh a year for the garden), 208 with at most 4 kWh a day extra, 31 without extra power, because plants die in long dark spells (49 if they survived). Always off the hookup: 1 to 26 (whole-house simulation). CALCULATED, checked by a separate reviewer (`garden/dark_spells.py` for the dark spells). An earlier 213 without extra power was too high. Draft for the owner: `reports/gate-1/food-choices.md`.
- *(Harvest figures overtaken 2026-12-25, see `reports/gate-1/food-choices.md`.)* **Mushrooms are optional (DEC-032). No safe level of their spores is known for a home.** Without them 409 g/day, 397 in the weakest city, 188 in the darkest winters: both limits would be missed. All leaf trays lit from outside power bring the winter to about 324.
- **Level unit (DEC-032):** about 7 kg, lets the unchanged dosing machine feed three 43 L loops, 20 L at a time. 47 cases in the machine's own simulator, 30 of them faults: no loop ran dry without an alarm; two faults together spill up to 6 L through the overflow pipe into the floor tray.
- **Dose limit:** the litre of acid in the bottle is the only true limit; a timer relay on feed pump P-501 (22 minutes a day) is a backstop.
- **Chemicals before a move:** let them run low; emptying them is out; about 11 kg on the road (`reports/gate-3/chemicals-on-the-road.md`). The machine needs acid to run.
- **Still to prove:** everything is still to be built; real level sensors, floats and meters in nutrient water; spores; airflow; every pump load.
- **Open:** 27 L in one go to measure changed feed water; a place for the acid box and a third mushroom box; every stop needs a person within one to four days.
- **Next:** controls builds the permit and `alive` contacts; water answers the 27 L; bench test of one loop.
- **Files:** `reports/gate-3/garden-interfaces.md`, `decisions/DEC-032.md`, `garden/level_unit/`, `garden/loop_loads.py`, `garden/loop_water_temperature.py`, `garden/harvest_target.py`, `garden/outside_screens.py`, `tests/test_level_unit.py`.
## Weight of the shorter gooseneck (2026-12-25)

- **With the owner's plan (DEC-040), the battery of DEC-055 and a frame of 1,580 kg likely: 5,609 kg in the middle, about 64% odds of really being under 12,500 lb, about 38% of passing the weight part of the departure check at 12,250 lb** (DEC-028, still open). About 340 kg are missing for 95%. This replaces older weights elsewhere on this page.
- **What would help, with prices:** `reports/gate-1/weight-levers.md`. Small parts and a shorter body bring 72%; more needs one of the owner's choices.
- **Hitch about 21% of the weight,** rough; its limit of 1,225 kg is near. Truck: 4,167 lb, wanted sticker 4,200.


- **Overtaken by the count with floor plan 5 at the top of this page.** Before it: 5,609 kg in the middle, 64% odds of really being under 12,500 lb, 38% of passing the departure check at 12,250 lb. This replaces older weights elsewhere on this page.
- **Hitch:** see the top of this page. Truck: 4,167 lb, wanted sticker 4,200.
- **Still to prove:** every weight. Largest open items: frame, battery, a truck with a sticker of 4,200 lb.
- **The owner, 2026-12-25: "The weight issue is fine, don't worry about it."** Both batteries and the ground panels stay, no more work on saving weight; the scale decides, and belongings come out if it shows too much.
- **Next:** one square metre of wall panel weighed when building starts.
- **Files:** `reports/gate-1/gooseneck-weight.md`, `sim/weight/chosen/`, `tests/test_weight_chosen.py`.

## More food for more weight (2026-12-24)

- *(Harvest figures overtaken 2026-12-25, see `reports/gate-1/food-choices.md`.)* **Plan (DEC-021):** better lamps, half a square metre of root trays turned into leaf trays, a second batch of mushrooms and a sixth roof panel. 475 to **620 g/day** for a net 14 kg, or 552 with four moves a year (518 if mushrooms need six weeks to restart). Fallback with four roof panels: 571, or 503.
- *(Harvest figures overtaken 2026-12-25, see `reports/gate-1/food-choices.md`.)* **Misses the 800 g/day of SYS-014 in every city:** 595 to 745 from March to October. The 300 of winter is met. Electricity stops it first, then care time. **The owner has to settle the target:** three options in `reports/gate-1/harvest-target.md`. 800 takes a third batch of mushrooms, 106 kg if always parked or 174 kg with four moves, and room that is missing. **SYS-013 holds only while parked** and outside winter mode: mushrooms are the 15th crop.
- **Weight:** the house is over the 10% rule; DEC-028 owns the total and must hold six roof panels and only half a square metre of root trays gone.
- **Variety kept:** a full square metre of leaf trays would save 10 kg more, but cost most potatoes and tomatoes.
- **No room:** 0.95 m² of new shelves (+36 g/day, 37 kg). Power equipment took the place over the dosing machine.
- **Correction:** the food figures in the sections below are month averages with 0.9 kWh/day of hot water. Hour by hour and with 1.7 kWh they are about 11% lower.
- **Power:** still about 0.8 kWh/day of outside power in months with the full garden.
- **Files:** `reports/gate-1/spare-weight-food.md`, `decisions/DEC-021.md`, `garden/spare_weight.py`, `garden/spare_weight_days.py`, `garden/spare_weight_crops.csv`, `tests/test_spare_weight.py`. Proposed shared numbers are in the report, waiting to be applied.
- **Checked:** by a separate reviewer twice, 12 and 8 findings, corrected or stated. The last corrections still need a second review.
- **Still to prove:** every yield, care time and added weight; four weeks of rest after a move; 15 L of garden water on the road; the house model on the gooseneck body.

## Interior of the gooseneck house (2026-12-24)

- **Chosen (DEC-022): plan A, rear window.** Bed over the truck, bath beside the stairs, garden and kitchen in the middle, table for two to eat and work at a big rear window. Replaces floor plan B.
- **Likely 5,260 kg (11,596 lb), 157 kg over the 10% rule,** with the 1,250 kg chassis and 158 kg of power equipment in it. Heavy end 5,546 kg. 19.0% on the hitch with axles at 3,390 mm.
- **Load over the truck 115 kg, aim 100.** The sway thread passed 145, but must run again with these places.
- **Daylight:** the lower floor is lit well 91% of daytime hours in the worst case, the bed area 84% (50% asked).
- **Power equipment** sits in a closed bay above the dosing machine, opened only from outside. Daily switches are low outside and at eye level inside.
- **Missed:** headroom over the top two stairs, 1,802 and 1,590 mm against 1,880.
- **Provisional:** rear window and power hatch, until the shell work confirms them.
- **Still to prove:** all ways out, legs and fire barrier of the power bay, whether the dosing machine may stand below it, a battery fire with someone in the bath, two people working a full day at the table. No mock-up exists.
- **Checked:** twice by a separate reviewer, 12 and 11 findings, fixed or stated. The last changes were tested, review still due.
- **Next:** sway, trailer and shell with `interior/masses.csv`; CAD from `interior/cad_blocks.csv`; mock-up of stairs, bath and work table.
- **Files:** `reports/gate-2/interior.md`, `interior/`, `tests/test_interior.py`.

## Shorter gooseneck and bumper-pull, inside (2026-12-24)

- **Shorter by 1.0 m works,** with a table for two (620 mm each) that is put up for meals. Likely 5,136 kg (11,323 lb) with four roof panels, 33 kg over the 10% rule; 5,164 kg with six; 118 kg more with the newer chassis weight. **Both finalists side by side: `reports/gate-2/finalists.md`.** These are layout parts only; the weight study's table counts for the choice. Better to live in: the bumper-pull; against it: about 10.6 m of length and care with weight at the front. The battery box can go behind the wheels in both (sway work), still to be drawn; the backup heater then needs a new place in both. Screens at 36 kg and chemicals are counted.
- **Power bay** stands 860 mm from the front door with the hob between, no longer over the dosing machine. Plan A as merged still has the stack: **draw it another way.**
- **New must for every plan:** a bath window as second way out, so that people have a second way when a battery fire blocks one.
- **Seven faults of plan A's last additions** have an answer in the shorter plan; in plan A they stay.
- **Still to prove:** sway, strength of the hung bay, daylight, every way out. Three reviews, 15, 7 and 8 findings; the last eight are in the report, still to be drawn. Worst: no good route in a bay fire for the person on the stool until the table can be dropped at once.
- **Files:** `reports/gate-2/interior-short.md`, `interior/short/` (`masses.csv` for the weight study), `tests/test_interior_short.py`.

## CAD route (2026-12-24)

- **Result:** one command builds a FreeCAD master, a STEP file and a Blender model from the shared numbers, then checks match, clashes and mass (DEC-026). Test parts only; the house is still to be drawn.
- **Proven:** the test parts match in FreeCAD, STEP and Blender. 20 planted faults were all caught, among them a hole 1 mm off, a mirrored part, an old file, a lost part and a flap that hits something only while it opens.
- **Size trial:** 800 simple parts built and checked in 68 s.
- **Check in Onshape still to come.** The first release goes without it; a check with a second geometry library stays open.
- **Ready for the gooseneck:** part names for neck, coupler, raised floor and steps; road limits and weight cap switch on for the house.
- **Before the house can be drawn:** the final layout, and a look in `finishes.yaml` for each material. The densities are in `params/th01.yaml` now; the house refuses materials typed elsewhere. The chassis and layout models must be rewritten in the new form.
- **Still to prove:** real, detailed parts at house size, hitch and axle loads from CAD, true surface finishes.
- **Files:** `cad/route/README.md`, `cad/parity/test-rig/`, `decisions/DEC-026.md`, `tests/test_cad_route.py`.
- **Checked:** by a separate reviewer, 12 findings, most fixed, the rest listed in DEC-026. The fixes were tested, second review still due.

## House drawn from a plan file (2026-12-25)

- **Result:** scripts draw floor, walls, roof, openings, joints and placed parts from one plan file, for a gooseneck or a one-level trailer. Files: `cad/route/plans/README.md`, `cad/route/models/house.py`, `reports/gate-2/house-scripts.md`.
- **Proven:** on two small made-up bodies, matching in FreeCAD, STEP and Blender without clashes. A reviewer found nine faults in the checks; fixed and tested.
- **Added:** 24 loose parts with published sizes, `cad/route/devices.yaml`, guesses marked. None is a chosen product.
- **First trial of the shorter gooseneck:** 202 pieces, no clashes, 5,353 of 5,670 kg, 19.0% on the hitch loaded. Interim, files discarded.
- **Still to prove:** check in Onshape still to come; frame, door hardware and hatch leaf are still to be drawn.
- **Open:** a wall heater mounted clear of the foam, and its weight (6.4 kg for the example pair, 4 counted); battery packs 483 mm wide, 470 in the plan; the 8,600 mm length limit, now that the shorter gooseneck is chosen.
- **Next:** the house again once battery, skylight, window frames and rear end are settled.

## Loose CAD parts (2026-12-24)

- **Result:** 38 equipment and 86 joint part numbers drawn as separate parts, placing still to come. They match in FreeCAD, STEP and Blender, no clashes. Most equipment is only an outline that reserves space.
- **Weights:** mostly typed from the list, so agreement proves little. Angles by volume: 70.6 kg against 73.5 in the study.
- **Fixed:** the CAD build failed in fresh checkouts because it wrote over read-only files. It now builds in a scratch folder; `--release` takes the locks and replaces the files in `cad/`.
- **Still to be drawn:** power bay, solar controllers, and every part without an agreed size, listed in `cad/route/equipment.yaml`.
- **Conflicts found:** the outdoor climate units need about 406 mm of depth, the plan gives 330; the greywater tank is too light or holds too little once insulated.
- **To be updated:** waste tank 120 L, outside screens, bed fan, alarm battery, power bay place.
- **Still to prove:** check in Onshape still to come.
- **Checked:** by a separate reviewer, 10 findings, fixed or stated; the fixes were tested, second review still due.
- **Next:** agreed sizes for the listed parts; the house itself waits for the trailer choice.
- **Files:** `reports/gate-2/equipment-cad.md`, `cad/route/models/equipment.py`, `joints.py`, `cad/parts/`, `tests/test_equipment_cad.py`.

## Where the design stands

The points marked *old trailer* must be shown again for the gooseneck.

See `reports/gate-1/combined.md`. Shared numbers: `params/th01.yaml`, revision 10.

- *Old trailer:* floor plan B, front bath (DEC-013, DEC-014), see `reports/gate-1/layout.md`.
- **Limit 12,500 lb (5,670 kg) with everything aboard (DEC-019). Likely 5,368 kg on the present gooseneck: 5.3% margin, 265 kg over the 10% rule (DEC-028).** No frame has been checked in detail for this weight (`chassis.design_mass` is still the old frame's 4,536 kg). Everything is still to be weighed.
- **No safe second way out of the raised bed is known yet** (SYS-011).
- Axles about 5.83 m behind the pin for 19% on the hitch, 980 kg. Set them after weighing.
- Hot water needs 2.2 kWh/day, 1.3 more than the moisture and crop results below assume. `garden/crop_optimizer.py` reads the live file, so its next run will show less harvest.
- Food at most about 660 g/day in the best months with the garden vented, 650 with its water kept, against 800. More shelves leave the gap open while the water is kept; more solar power would be needed. Over a year 454 to 592 g/day if the plants' water is kept, 463 to 619 if it is drained.
- *Old trailer:* daylight passes in the model with a wide margin. Humidity passes only with steam extraction and if the interior stores moisture as assumed.
- Winter power falls short in Minneapolis and Seattle, by up to about 10 kWh/day with the heat that extraction takes. A cooling failure in summer is dangerous, and a heating failure in deep cold freezes the house. A diesel backup heater under the floor is chosen (DEC-017), buying and testing still to come.
- Everything is still to be built and measured.

## Standing instruction from the owner

2026-12-24: go with the recommended option, record it and report it, instead of asking. Spending, contacting people, publishing elsewhere, deleting others' work, changing the license and calling anything safe, certified or road legal still need the owner's yes.

## Open conditions

1. Done 2026-12-25: the owner confirmed the license table (DEC-051).
2. Read NFPA 1192. The owner decided on 2026-12-24: design and test in simulation first, contact nobody unless it is absolutely necessary. A licensed review is still needed before anything is built or towed.

## Next

1. Run the bumper-pulls A and E through the same sway test and settle the trailer (DEC-020). Then take weight out (DEC-028), check the gooseneck in detail, find the second way out, then food and power within what is left. The ten conditions are in `reports/gate-1/closing.md`.
2. Chassis: size the axle tube, the flexible hanger and the neck again for the gooseneck, in simulation.
3. Confirm the backup heater's listing. Choose foam and fire barrier for the battery box: 34 mm is there for both. The shell study must let the floor carry the frame's sideways shear.
4. Grow trial: plant water use and yields move the results most. Add potatoes on a nutrient film with 3 cm of clay.

## Electrical (2026-12-24)

**Newest, 2026-12-25 (branch gate3/battery-and-night):**

- **MG battery in cold and heat, shore power in a fire, alarm board** (`reports/gate-3/battery-cold-heat-shore.md`, `night-alarm-board.md`), SIMULATED and hand sums, one review. Unproven: soft solar limit, shore with the battery off, fuse in battery gas, places against plan 4. **No bed window counts against a live frame without insulated ladder and caps.** Next: drawings, guard and contactors by name.
- **Battery:** two MG RS230 side by side in an open frame in the floor, 23.6 kWh, behind the two inverters we have (DEC-055, working design, nothing bought). What such a pack must have, and three ready-made ones judged earlier: `reports/gate-3/wall-batteries.md`.
- **Off the grid without a garden (SIMULATED):** 692 kWh a year missing in Denver, 1,603 Minneapolis, 1,097 Seattle, 453 Phoenix (in summer), 723 Atlanta. `reports/gate-3/power-balance.md`, `electronics/power/no_garden.py`.
- **Night lock, inside main switch, steps for leaving a house with a live frame:** `reports/gate-3/night-and-touch.md`. The lock may be drawn. **Nobody sleeps relying on it.**
- **Battery dropping out in full sun:** a capacitor row of about 6 kg on each half is proposed instead of a fast switch. `reports/gate-3/battery-drop-out.md`. **The ban on ground panels stays.**
- **Still to prove:** all of it is paper; last corrections still need a second review; a maker's yes to trailer use is missing for every battery.
- **Next:** drawings of main switch, night lock, alarm chain, gas cut-offs; alarm for a dark battery half; wet limit of 15 or 30 V to be settled.

- **Chosen at concept level (DEC-024):** two equal halves that run apart, each with three battery packs, a 3 kVA inverter/charger, two solar controllers and a 24 V supply. 30.7 kWh and 5.59 kW stay. One failure takes at most one half.
- **Open hazards:** no listed solar arc detector is shown for the chosen controllers, and nobody has confirmed that they work with the chosen earth-fault device (`reports/gate-1/solar-safety.md`). Six earth faults have no answer yet; the voltage peak if a battery drops off the bus in full sun has a proposed clamp, no product and no test yet (`reports/gate-3/electrical-safety.md`). **Nothing may be built until a listing is shown or a licensed electrician accepts it.**
- **Heat wave:** strict mode keeps one room unit on above 27 °C. Aged battery, no sun, nobody switching: at least 11 hours in Phoenix and 17 in Atlanta with outside screens, 8 and 9 without. With all solar and screens, 72 hours hold in 96 of 100 starts in Phoenix with the unit on half B, 90 on half A, aged, worst 35 hours, and always in Atlanta. SIMULATED, rebuilt by a separate reviewer.
- **Devices chosen on paper:** earth-fault device Morningstar GFPD-150V, one per half, solar contactors Gigavac GV200. Power equipment about 207 kg with all safety parts, 91 over its budget, 184 after the savings found so far; the new clamps, hot switches and shore path add about 5.5.
- **New 2026-12-25:** two stops for every charger in frost and, new, in heat (between 40 and 42 °C); the battery box held at 10 °C; locks for garden lamps on 120 V; two fixed heaters, 2,250 W together; what feeds each protection (`reports/gate-3/guard-supply.md`).
- **Shock from the house itself (HZ-59), new 2026-12-25:** one bared solar lead within reach can give a person on wet grass up to 122 V, also from the roof panels, and the 0.3 A device stays blind to it. Proposed: roof leads in earthed metal pipe, two watched earth links, a 30 mA sensor round each solar pair (no product chosen), an insulation test each morning (no device found), solar off before anybody works at the roof. Reviewed once, 12 findings worked in, corrections still to be reviewed. `reports/gate-3/electrical-safety.md`, section 9.
- **Alarm for lost shore power (N-43)** drawn with two batteries and two sirens: `electronics/power/alarm-supply.svg`. **Open in the frost stops:** a false gas alarm still blows the battery box cold.
- **With six roof panels the house needs more power than it makes, new 2026-12-25:** without any garden it uses 12 to 16 kWh a day, 10 to 13 with the savings found; 730 to 1,860 kWh a year then still come from outside (SIMULATED, checked by a separate reviewer for Denver and Phoenix). `reports/gate-3/power-balance.md`. Carts, lead batteries and garden lamp supplies, first draft: `reports/gate-3/battery-apart.md`.
- **Failure analysis, five points:** acted on in the report: water pump, smoke sensors, bay fans, hot-water tank, alarm battery.
- **Bay above the dosing machine:** fits only if 957 x 520 x 980 mm is free after lining. No chemicals stored below it.
- **Rule for now: no ground panels on wet or dewy ground.** In Minneapolis, Seattle and Atlanta that loses them on 81 to 96% of days, and crop light falls to 4 to 6% of full growing instead of 26 to 30; Denver 49 instead of 69, Phoenix 59 instead of 68 (wet = 85% humidity overnight, ASSUMED). A damaged lead can put 116 V on the grass, and nothing cuts it fast enough. A lead with an earthed, checked screen only reduces this. The other yearly food and power sums still count these panels every day.
- **Unmet:** 72 hours without sun (SYS-003). January in Minneapolis, strict mode, diesel heater, room air round the tanks and thicker foam round the battery (2.3 W/K, both proposed), from a full battery: 100% of stretches with a new battery, 15% aged; 87 and 0% if cold takes a tenth of the capacity. Four packs instead of six always fall short of 72 hours in January. How many years "aged" (80% left) takes is still unknown. The requirement needs a decision.

- **Weight:** see the 207 kg above; the first 147 kg left out the safety parts.
- **For more food:** four more ground panels, about 69 kg, bring 16 to 27 points more crop light. Two more battery packs, 105 kg, bring 0 to 2.
- **Still to prove:** every load, pack resistance, fuse curves, wire lengths on the gooseneck, codes unread. `params/th01.yaml` stays as it was; proposed values are in the report.
- **Locker under the bed (DEC-022) is too small:** 611 mm wide, about 1,200 needed, and it needs a fire barrier. The outdoor climate units or the locker must move.
- **Next:** settle the locker with the layout, find the solar protection, then redo lengths on the gooseneck layout.
- **Files:** `reports/gate-1/electrical.md`, `decisions/DEC-024.md`, `electronics/power/`, `tests/test_power.py`.
- **Checked:** by a separate reviewer twice, 12 and 8 findings, acted on or stated. The last corrections and the locker study were tested, second review still due.

## Towing range (VT-06, 2026-12-24)

- **Result:** at 88 km/h on an ordinary day with 15% left: about 130 km with a 170 kWh electric pickup, 100 km with a 131 kWh one, 520 km with a diesel, 400 km with a petrol pickup (182 L tanks). Examples, CALCULATED from mostly ASSUMED inputs. Drag area of truck and house about 4.3 m² (3.2 to 5.8).
- **Trailer choice:** weight makes no difference to range (under 0.5%). The drag difference is unknown, perhaps 7% of range or more, so this study leaves it open.
- **Nose:** a 300 mm rounded cap outside keeps floor, bed and roof panels and costs up to 0.3 m of length. Its gain, about 14%, is ASSUMED. On the gooseneck it takes 15 mm more of the cab clearance, which already misses SAF-28.
- **Still to prove:** the drag factor (0.60 is cautious; tested campers and box trailers ask for 0.4 to 0.5) and fuel use on short, cold, hilly trips, where one test used far more than the model.
- **Checked:** the first version by a separate reviewer, nine corrections made; the corrections still need a second review.
- **Next:** airflow simulation of sharp against rounded corners and of the two gaps, before the nose is drawn.
- **Files:** `reports/gate-2/towing-range.md`, `sim/range/`, `tests/test_towing_range.py`.

## First failure analysis (Gate 3 work, 2026-12-24)

- **Result:** SYS-006 is unmet. 117 failures in water, power, climate and controls: at least 73 can alone hurt somebody or stop something people need, 8 are still to be judged. Worst patterns: house power goes off at night, the air stops and nobody is woken; and below about -25 °C one diesel heater is the only heat. **Nobody sleeps there when the forecast low is under -15 °C, or higher when a climate unit or shore power is missing: see the handbook's card 4 (2026-12-25, provisional; replaces -20).**
- **Files:** `reports/gate-3/failure-analysis.md`, `safety/fmea.csv`, `tests/test_fmea.py`.
- **Reviewed three times** by someone else (14, 16 and 12 findings), as were the newer safety rules (27 findings, 8 critical); the last corrections and the leaving times in deep cold still need a second review. After a carbon monoxide alarm only a person may restart the burner.
- **Next:** each thread takes the dangers without a fix, listed at the top of the report.
- **Still to prove:** all scores are judgement. Much rests on drafts of the power, control and layout designs. Trailer, frame and shell are left out until the trailer is chosen.

## New weight limit and Gate 1 close-out (job 6, 2026-12-24)

- **Result:** go, with conditions; the 10% weight test is unmet. 68 requirements (18 top-level, 50 safety and legal), each with a pass limit, proof and owner. 70 hazards, all open, each tied to a requirement. 2 requirements are met on paper, 9 partly, 25 are unmet. The newest: too little time to get out of a fire (30 to 55 seconds in the gooseneck, 43 to 110 in the bumper-pull, 180 asked), lane keeping on a wet road, set-up in 20 minutes with anchors, stair depth.
- **Law above 10,000 lb:** no federal commercial licence for private trips, but some states want a special one (California above 10,000 lb). A rear guard and reflective tape come in, unless the house counts as living quarters. A bumper hitch stops at about 10,000 lb with the present 1,100 lb limit. A gooseneck needs a heavier truck.
- **Files:** `reports/gate-1/closing.md`, `decisions/DEC-019.md`, `requirements/`, `safety/`, `reports/gate-1/legal-path.md`, `tests/test_requirements.py`.
- **Checked:** by a separate reviewer, 15 findings, acted on. A second check of the corrections and the gooseneck values made 8 more, also acted on.
- **Still to prove:** many pass limits are the team's first choice. State licence rules come from summaries. The published NFPA 1192 is unread.
- **Old results** about the trailer, layout and climate below were made for the 10,000 lb limit and stay as the record of their time.

## Licenses for the release (2026-12-25)

- **Result:** the three licenses fit and can stay, with two additions: build guide and build plan also under the hardware license; programs that draw parts, with their helpers, under either license. **The owner said yes on 2026-12-25 (DEC-051); table, notices in programs and lists are changed.**
- **Onshape: a free public copy with version 1.0.0, nothing before, no test part either** (owner, 2026-12-25, DEC-051). Our licenses stay as they are; readers of that copy get wider rights. One design, the same in all three programs; every bought part is our own simplified drawing. `NOTICE.md` explains the different terms. Steps for the day: `reports/gate-4/release-licenses.md`. Open for the owner: two confirmations about the dosing machine's drawings. **Floor plan 5 read against the rules (`reports/gate-3/plan-5-against-rules.md`): good enough to draw; filling a climate unit, using the glass door in the dark and towing stay forbidden.** Biggest: leaked gas, sparks and a standing person meet at the rear wall. SYS-012 is still to be shown for Onshape until then. Still to be settled: the terms leave "non-commercial" unexplained, and the agreement for uploading by script is unread.
- **Still to do:** FreeCAD files say "All rights reserved" (CAD thread). Texts carry no line of their own; `REUSE.toml` covers them until the open branches are joined.
- **Still to prove:** a lawyer is still to be asked, license texts were read as summaries, pictures still have to be looked at one by one.
- **Files:** `LICENSES/README.md`, `REUSE.toml`, `THIRD-PARTY.md`, `tools/license_check.py`, `reports/gate-4/release-licenses.md`.

## Places that allow a self-built house on wheels (2026-12-25)

- **Result:** eight places with a rule were read, none fits today's design without changes or an answer from the office. Placer County, California, is the most promising. **An outside inspector's label for NFPA 1192 is the paper to go for** (five of eight); the park model label (seven of eight) is probably closed to a house this small and narrow.
- **Off the grid is possible for power; water and sewer still need a connection.** Fire zones can ask for a fire-resisting outer skin and sprinklers, which we lack.
- **Next:** when contact is allowed, ask Pacific West and NOAH first, about the battery above all.
- **Still to prove:** read as summaries; nobody was asked; the standards are unread.
- **Files:** `reports/gate-3/places-that-allow-it.md`.

## Rules for a battery in the floor, and the list before the build (2026-12-25)

- **Result, battery:** no road rule read forbids a pack under the floor of a trailer. The label is the obstacle: the RV battery standard, as sellers report it, wants a battery listed to UL 1973 or UL 2054. A pack of our own lacks a listing, and a ship approval is something else (our reading). One listed 48 V RV battery with small round cells was found; it has no fire test with numbers and no gas outlet.
- **Result, build:** all signatures come before step P6. The linings close too early in the plan, the second high-voltage test belongs before the battery goes in, and the battery's gas-tight floor needs its own steps.
- **Truck:** sticker at least 4,500 lb, rear axle 4,100 lb. On paper only a plain gas Ford F-350 passes, and it must be weighed. May ease if anchors stay at the places.
- **Still to prove:** RV battery standard, NFPA 1192 and electrical code unread; no inspector, maker or laboratory asked.
- **Drafted, still to be sent:** a first letter to an inspector, and one page with everybody who has to sign, in order, with likely cost. The battery's fire test, $25,000 to 60,000 for a whole unit by one seller's page, is in no budget. No stamp can be ordered before the state is chosen.
- **A battery without a listing** can get the RV label only if the inspector agrees beforehand; both RV standards have a clause for it, no published case was found. A listed battery is the plain way.
- **Home state:** seven compared in `reports/gate-3/home-state.md`. None of the pages asks an engineer's stamp for a title. Colorado wants a bond of twice the value, Maine a maker's paper, Georgia gives no title.
- **Next:** the owner says yes or no to sending the letter.
- **Newest changes against the rules** (`reports/gate-3/changes-against-rules.md`): bed window bars doubtful; bare climate units at 1,998 mm miss the house rule for living spaces (2,032) by 34 mm, with or without furniture below; guard bar fits with nothing to spare; clashes are the unlisted battery and the gas pipes where a rear lamp belongs. The main fuse now sits at each battery (457 mm allowed), but its place is still to be drawn and may be out of reach. Next: floor plan version 4 with the same list.
- **R-410A wall units** (`reports/gate-3/refrigerant-r410a.md`, by reading, review still due): allowed federally if both halves were made or imported before 2025, no end date; New York no; Washington's texts disagree, plan as no; no ban found for California as an RV, Colorado and Oregon only secondhand.
- **Files:** `reports/gate-3/floor-battery-rules.md`, `reports/gate-3/before-the-build.md`, `reports/gate-3/inspector-letter-draft.md`, `reports/gate-3/signatures.md`, `reports/gate-1/truck-and-licence.md`.

## Places to stand, and home wall batteries (2026-12-25)

- **Result:** no place is confirmed to take this house; many parks want a seal that is closed to a self-built house. Seattle, Atlanta and Denver forbid living in it on a house lot, by the texts read; Phoenix and Minneapolis are still open.
- **Tesla says the Powerwall 3 is "not designed nor warrantied for non-stationary applications."** None of four makers of home wall units read allows towing. A closed unit whose maker names RVs comes closest, and needs that leave in writing.
- **Still to prove:** read as summaries, parks are examples, nobody was asked.
- **Files:** `reports/gate-3/hookup-places.md`, `reports/gate-1/truck-and-licence.md` (newest load).

## Papers for registration and inspection (2026-12-25)

- **Result:** none of the ten gaps closes on paper alone; parts of six go forward. Drafted: label texts with blanks, build record, photo list, list of 20 drawings, three ways to a serial number. No drawing is ready to hand in.
- **Decide before the frame is ordered:** who gives the serial number. Advised: the shop that builds the frame. The front door is now planned at 818 x 1,986 mm clear, enough for NOAH's 32 x 78 in.
- **Still to prove:** everything is still to be weighed, signed or shown to an authority. State papers are examples.
- **Files:** `reports/gate-3/inspection-papers.md`.

## Unread standards (2026-12-25)

- **Result:** NFPA 1192, the electrical code, NFPA 855 and the UL papers can be read free with a reader account, by public reports. Only the RV battery rule, ANSI/RVIA DC 2025, has to be bought; its price is still to be shown.
- **Next:** the owner says yes or no to accounts and to that one paper. Nothing bought or opened.
- **Ready:** 25 look-ups for one hour at the screen, `reports/gate-3/look-ups.md`. The code council bars programs from its texts, so a person reads those.
- **Files:** `reports/gate-3/standards-to-read.md`, `reports/gate-3/look-ups.md`.

## Rules for the battery's place (2026-12-25)

- **Result:** no US rule found settles where a 30 kWh battery goes on a towable home. House rules, guidance for us, ask 914 mm to doors and windows and forbid sleeping rooms. As drawn, the side wall ahead of the wheels misses that. For the front wall under the bed it is still to be shown, and people would sleep above it.
- **Still to prove:** the current RV standards, NFPA 855 chapter 15 and the 2026 electrical code are unread. Meeting 914 mm would still break our own SAF-01.
- **Files:** `reports/gate-3/battery-rules.md`, matrix row CM-47.

## The house against the rules (2026-12-25)

- **Result:** of 57 rules, 9 are met on paper, 6 unmet, 34 unknown, 8 concern other vehicles or houses. We found no rule that forbids the house, but registering, insuring and inspecting it are all impossible for now.
- **First gaps:** no home state, no inspector for a self-built full-time home, frame and weight still to be proven, no accepted battery place. All ten with who can close them are in the report.
- **Second floor plan checked** (`reports/gate-3/plan-2-against-rules.md`): front door and way past the table better; stair headroom worse. Before version 3 is final: draw rear guard, steps, lamps and climate unit together, with the unit counted as the rearmost point; bath window hole from 860 mm; settle the weight, 5,459 or 5,543 kg.
- **Still to prove:** the RV standard is unread, most states too. Checked by one reviewer; the corrections still need a second review.
- **Files:** `reports/gate-3/compliance-status.md`, `requirements/compliance-matrix.csv` (columns result and result_reason).

## Truck and driver licence (2026-12-25)

- **Result:** a truck with single rear wheels rated 13,500 lb or less keeps the pair at 26,000 lb, the ordinary licence class in seven of nine states read. Double-wheel pickups are rated 14,000 lb and pass the line.
- **Tight points, newest load:** a door sticker of at least 4,270 lb, 4,330 if the rear steps ride along; then 4,060 at the rear axle. Only the gas Ford F-350 passes with room; the gas Chevrolet on a dealer's figures, the gas Ram and diesel Ford only after weighing; diesel Ram and Chevrolet are out. Before that: 4,300 lb (load about 4,110, or 4,220 with two people of 100 kg); and a rear axle rating at least 4,000 lb above the weighed empty rear axle, tank full. On paper Ford's F-350 passes with its largest tyres and fails with 17 in ones, and the diesel fails with 18 in all-season. Options lower every figure. Two exact setups pass on paper, only as basic trucks: Ford F-350 2025 with the 7.3 l gas engine and all-terrain tyres, and, narrowly, Ram 3500 Tradesman gas with the 4.10 axle.
- **Still to prove:** no real door label was seen; a combined rating printed on it could undo the answer. Chevrolet and GMC figures come from others than GM. Most states unread.
- **Checked:** by three separate reviews, acted on; the last corrections still need a second review.
- **Files:** `reports/gate-1/truck-and-licence.md`.

## Three days without cooling or sun, and dry windows in winter (2026-12-24)

- **Result:** with cooling lost, a Phoenix or Atlanta July is dangerous. With bare glass, rooms at 28 °C can pass 32 °C 40 minutes after cooling is lost at noon. Better windows alone leave it dangerous. Outside screens double the time or better.
- **Battery sizing:** rooms at 27 °C take 10.6 kWh/day of cooling in the hottest three Phoenix days with screens, 14.2 with bare glass, 6.9 and 10.3 in Atlanta. Phoenix needs the screens.
- **Leave rule:** alarm at once, screens first, weak people and pets leave at the alarm, everybody after 30 minutes or at 30 °C.
- **Deep frost:** sleeping there ends at a forecast low of -15 °C with both climate units on shore power, -5 with the room unit alone on shore power, +10 on battery until lamps, dehumidifier and water heater are locked off by wire, then +2 with both and +5 with the room unit alone; forbidden in frost with only the garden unit or none. Nobody sleeps while the diesel heater runs, until its gas test has passed. One burner is too weak below -25 °C (`reports/gate-1/second-heat.md`).
- **Diesel:** 25 L carried. Met with real weather, still to be shown for three days without any sun, unmet at -37 °C. Frost heaters up to 5.2 kWh/day.
- **Second way to cool:** a fan with a wet pad on its own battery, 33 °C at the bed in the worst Phoenix hour. At 50 °C outside still to be shown, and its battery lasts 20 of the 24 hours asked. Leaving stays the first answer.
- **Refrigerant (SAF-25 unmet):** a one-minute leak gives 44% of the burnable limit on the floor; a 3 m long trough brings that to about 22 to 26% on paper, over 30% if it spills unevenly. Needs a test and a technician.
- **Exhaust:** at the rear of the shorter gooseneck it would end beside a way out. Open with the layout.
- **Garden humidity in winter:** the limit follows the skylight corner, 70% at most. Gutters stay.
- **Checked:** three separate reviewers; the third made 12 findings, all acted on. Old bumper-pull body: repeat on the chosen trailer.
- **Files:** `reports/gate-1/dark-days-and-damp.md`, `sim/moisture/`.

## Legal check of the three trailers (2026-12-24)

- **Result:** no law read rules out any of the three everywhere. The goosenecks need a second way out of the sleeping deck. The bumper-pull needs extra side lamps and is over Ford's 60 ft² front limitation as drawn. In California, from 2027 the special licence for all three is only for trailers used exclusively for recreation.
- **Still to prove:** the main points were reviewed separately and corrected, the rest still needs a review. The published NFPA 1192 and most states are unread.
- **Next:** design the way down from the deck if a gooseneck stays; ask the truck's maker about the front area before choosing a truck.
- **Files:** `reports/gate-1/legal-three-trailers.md`, `sim/legal-sizes/`, `requirements/compliance-matrix.csv`.

## Climate units (2026-12-24)

- **Result (DEC-029):** two small 115 V units, one for the rooms and one for the garden, and the dehumidifier stays. About +15 kg. Fallback: one unit with a plate exchanger, about -20 kg, warmer garden, no spare.
- **One unit lost:** with garden doors open and a fan, a Phoenix July peaks at 34 °C in the rooms, against 49 with no cooling.
- **Deep cold:** the units stop at -25 °C, so the backup heater is needed in Minneapolis even when both work.
- **Shared number, entered in revision 11:** climate line 132 to 147 kg, likely house 5,175 kg.
- **Still to prove:** exact models, control by the room's sensor, refrigerant in a small closed garden, a wall unit in damp air.
- **Files:** `reports/gate-1/climate-units.md`, `sim/moisture/units.py`, `sim/moisture/unit_lost.py`.

## Water system, concept (2026-12-24)

- **Result (DEC-023):** pump and pressure tank, 15 L heater held at 60 °C, holding tanks, and an open drop through air wherever drinking water meets other water. A test fails if a pipe on the drawing joins the two. Parts counted 165 kg: 156 in the shared line, 7 in small rows beside it. Pipe routes and tank places wait for the new layout.
- **Shower:** 12 L each. The loop that reuses one person's own water is a later module, locked off until germ tests pass.
- **Tanks:** 200 / 120 / 120 L in outline, 2.8 days. As it can be built the waste tank holds 104 L and lasts 3.0 days to its stop. 300 L gives 4.2 days for 28 kg more on the road and 128 kg parked: leave room for it.
- **Toilet:** plain gravity toilet right above the waste tank, fed from an open cup by a small pump. Saves about 19 kg, uses about 8 L/day (assumed).
- **Shared numbers, entered in revision 10:** `hot_water` 0.9 to 2.2 kWh/day; 20 L a week of old nutrient water. Revision 11 has the toilet and the waste tank.
- **Unmet or still to be shown:** draining the whole house in one action, automatic flushing of every tap, any leak shut within 60 seconds (SYS-009), full emptying before frost, clean water in the loop, cleaning without chlorine, a 185 mm deep waste tank that empties without clogging.
- **Added after the reviews:** hot tap water only after two probes show 60 °C, protection of the heater against running dry or bursting, a second shut-off valve, a load list per battery half (`water/loads-water-climate.csv`).
- **Files:** `reports/gate-1/water-system.md`, `water/`, `sim/water/`, `tests/test_water.py`.
- **Checked:** by a separate reviewer, 13 findings, acted on or stated; the corrections still need a second review. No physical test.

## Backup heater and extraction (2026-12-24)

- **Result:** a 3.5 kW diesel air heater in a steel housing under the floor, with its own battery and 5 L of fuel; hood 95 L/s and shower fan 25 L/s straight outdoors. 29 kg in all.
- **Need:** 2.7 to 2.9 kW at 18 °C, 2.8 to 3.2 kW at 20 °C, Minneapolis, all power lost. The earlier 1.3 kW was too low.
- **Hitch and sway:** 1,041 lb. Passes at 88 km/h; at 105 km/h slightly worse than before and insecure with the waste tank full.
- **Runs 18 to 24 hours** on the 5 L in the worst cold, so a 10 L can is filled on arrival. Without the truck its battery lasts about a day.
- **Close call:** a listed RV propane furnace is the runner-up. The owner can still refuse fuel on board.
- **Still to prove:** the maker's listing, all weights but the heater's, steam caught by the fans, pipes in cold corners. Tanks and battery under the floor still freeze if all power is lost.
- **For the chassis:** done with DEC-018. The chassis checks include the heater, and the exhaust is drawn without clashes.
- **Files:** `reports/gate-1/backup-heat-extraction.md`, `decisions/DEC-017.md`, `sim/moisture/backup_heat.py`.
- **Checked:** by a separate reviewer, 9 findings, acted on or stated. The corrections still need a second review.

## Weight savings (2026-12-24)

- **Result:** 238 kg found and put into the shared numbers, revision 6. The owner's settled choices stay as they were.
- **Found on the way:** windows and door are about 61 kg over the first budget. All tanks full is 269 kg over the cap, and full garden tanks overload the hitch while the weight looks fine. So the departure check must read tank levels and hitch load. The dosing machine needs spreader plates on the floor.
- **Moved:** battery box and axle mount 50 mm forward, one frame outrigger 50 mm forward.
- **Towing:** at 88 km/h it passes in every loading tried, up to 3.0% of the swing left at the cap against 5% allowed. At 105 km/h it passes as planned (3.6%) but fails with the waste tank full or at the full 4,536 kg. 10% of the cargo at the front wall lands right at the hitch limit.
- **Files:** `reports/gate-1/weight-savings.md`, `decisions/DEC-016.md`, `sim/weight/`, `tests/test_weight.py`.
- **Checked:** by a separate reviewer twice, 12 and 10 findings, acted on or stated. The last corrections were tested, second review still due.
- **Still to prove:** nearly every weight, thin root trays, light panel backing in wind, the glue line in the new floor.

## Chassis (2026-12-24)

- **Result:** bolted aluminium frame, 420 kg with tongue, coupler, jacks and axle hangers; axles, brakes and wheels 355 kg; 775 kg in all, range 660 to 955. At the heavy end the house is 12 kg over the cap. The axles hang from the side of the rails on flexible steel plates, the battery in a bent tray (DEC-018).
- **Fits:** no clash with battery, tanks, floor, wheel covers or the heater's exhaust over the whole axle range. Lowest part 305 mm above the road as drawn, about 300 loaded, against 300 asked.
- **Strength:** the calculated frame parts and bolt groups pass 1.5 at the brief's loads, also with sliding plates, uneven axles and the mount at either end. Braking, side and raised-wheel loads ran in the simple model only.
- **Below 1.5:** one corner of the rail's top flange, 1.05, if the floor gives no sideways hold. The floor must hold it. Also the web plate, 1.35 with an axle tube half as stiff as assumed and 1.33 with loose cross-member joints. A usual 76 x 5 mm axle tube would yield, so an 89 mm one with a 6.35 mm wall is asked for (1.59); the maker must confirm it.
- **Life:** the rail's plain metal lasts 80,000 km at 0.20 g rms road shake (0.75 of the limit or less). Hanger bolts, holes near the axles and the axle tube are at the limit or up to a third over it. At 0.30 g they fail.
- **Tyres:** load range F, 3,195 lb. The worst case puts 2,957 lb on one. Hitch within 25 mm of level.
- **Towing:** passes at 88 km/h, insecure at 105. Set the axles after weighing, then drill the web.
- **Files:** `reports/gate-1/chassis.md`, `decisions/DEC-018.md`, `decisions/DEC-015.md`, `chassis/`, `cad/chassis/chassis.step`, `sim/towing/chassis_sway.py`, `tests/test_chassis.py`.
- **Checked:** by a separate reviewer twice, 12 and 10 findings, corrected or stated. The last corrections were tested, second review still due.

## Floor plan (2026-12-24)

- **Result:** three plans compared. Plan B fits the 6 m² garden, the dosing machine, 555 L of tanks and two people. Bath at the truck end, garden on the sun side, bed at the rear.
- **Towing:** passes at 88 km/h in every loading the departure check allows. At 105 km/h it passes as planned, but fails with 10% of the cargo at the rear or the waste tank full. Tongue load must stay between 10% and 1,100 lb.
- **Moved:** the roof is mirrored, the battery and two tanks hang under the floor, the battery beside the walkway. The inverter bay is in the middle and opened from outside (DEC-014).
- **Files:** `layout/`, `cad/envelopes/layout.step`, `sim/towing/layout_sway.py`, `sim/daylight/layout_daylight.py`, `decisions/DEC-013.md`, `decisions/DEC-014.md`.
- **Checked:** by a separate reviewer twice, 12 findings each time, acted on or stated.
- **Still to prove:** both ways out, fire around battery and power bay, the weight of the frame, rail and axle places, summer heat, crop plan with slightly less sun, storage for the ground panels when parked.

## Gate 0 (2026-12-24)

- 45 of 49 tool checks pass (`tests/tool-check/`). eLamX2, Smokeview, CONTAM and EMHASS are only shown to start. The shared tool loader stops CalculiX and OpenCourant from starting; the way round it is in the tool check.
- The brief's budget sums are right (`reports/gate-0/`). Reviewed by someone other than the author.
- 3.4 kW of solar is too much for the roof.

## Gate 1, jobs 1a to 1c: crops, daylight, roof (2026-12-24)

- **Daylight:** passes, 94 to 96% of daytime hours against 50%. Plants get much less sun than Gate 0 assumed.
- **Width:** all three studies use the owner's 2,420 mm body (DEC-004).
- **Roof:** 2.15 kW and the brief's 2 m² skylight. The owner chose to keep the skylight and upgrade the panels later (DEC-006), so mounts, cables and solar controllers must allow for better panels. 5.6 kW in total with eight ground panels, 200 kg. The strip skylight chosen first fails at this width.
- **Crops:** SYS-014 is unmet on 6 m². At most about 660 g/day expected, against 800. About 8 m² could reach it in good, dry months, if the garden is vented. Humid summers and cloudy winters fall far below.
- **Water:** in dry air the plants' water is lost with the ventilation, so a 200 L fill lasts about 2.7 days. Job 2 below brings it back.
- **Dosing machine:** the owner keeps the current one. The mass margin was 9.4% at that point; it is 5.0% now, under the 10% owed at the preliminary design gate. A missed margin no longer stops the rebuild at Concept stage; passing the 10,000 lb cap still does.
- **Safety:** the parked house needs ground tie-downs. By hand sum it could tip at about 30 m/s when empty.
- **Files:** `reports/gate-1/`, `garden/`, `sim/daylight/`, `sim/roof/`. Checked by a separate reviewer, 11 findings, then again after the corrections, 12 findings. All acted on or stated in the reports.
- **Still to prove:** every yield, care time and layout dimension.

## Gate 1, job 2: heat, moisture and water (rerun on floor plan B, 2026-12-24)

- **Choice (DEC-007) stands:** a closed garden, a plain dehumidifier, a mini-split and a damper. It catches about 18 L/day. A 200 L fill lasts 3.3 days, against 2.8 with the brief's way of venting.
- **New musts:** extraction at the shower and stove, and a backup heater independent of the mini-split.
- **Humidity (SYS-004):** 96 to 99.9% of hours in the band with extraction, if the interior stores moisture as assumed; without extraction Atlanta and Minneapolis fail. With a third of that storage only Seattle passes, so still to be proven.
- **Electricity limits the garden.** Full growing needs 26 to 30 kWh/day, 0.7 more than before the floor plan. Atlanta must rest crops all year by whole steps. Winter mode is short by up to 9.2 kWh/day in Minneapolis and 5.9 in Seattle.
- **What the plan changed:** the vented inverter bay takes its heat outdoors, bay and wheel covers leak heat, and the battery and tanks under the floor need up to 1.4 kWh/day of frost heating in a Minneapolis January.
- **Food:** keeping the plants' water costs 9 to 27 g/day over the year instead of 33 to 120. The old crop program overcharged drying in warm months.
- **Drying size:** 36 L/day and 2.4 L an hour, with 3.5 kW of cooling at the coil, unchanged.
- **Tanks, no reuse:** the 80 L waste tank lasts 3.6 days, or 2.7 if spare coil water goes into it.
- **Safety:** with the mini-split lost, rooms peak near 41 °C in Atlanta and 49 °C in Phoenix in July, and fall to about -5 °C in Minneapolis in January.
- **Files:** `reports/gate-1/2-moisture-heat-water.md`, `reports/gate-1/1a-crop-plan.md`, `sim/moisture/`, `garden/`, `tests/test_moisture.py`. `params/th01.yaml` stays as it was; proposed values are at the end of the report.
- **Checked:** by a separate reviewer, 10 findings, acted on or stated; the corrections were tested, second review still due. Building part cross-checked in EnergyPlus.
- **Still to prove:** plant water use, moisture storage, every machine efficiency, all controls. No physical test.

## Gate 1, job 4: legal path (2026-12-24)

- **Result:** build and inspect the house to NFPA 1192, the RV standard. Its legal category, and whether people may live in it, is decided place by place. See `reports/gate-1/legal-path.md`.
- **Decided by the owner:** body width of 2,420 instead of 2,550 mm, now in `params/th01.yaml`, which stays under the federal manufactured-home size test (a housing lawyer should confirm). See `decisions/DEC-004.md`.
- **Still to prove:** at that time 7 of 27 rows in `requirements/compliance-matrix.csv` were UNREAD, NFPA 1192 among them. The rest were read as summaries only. No authority has been asked.
- **Foam walls:** the design basis appears to need no gypsum board, only a tested inside surface. That leaves the safety question open: a fire engineer must judge the wall.
- **Next:** read NFPA 1192 (2015 and 2026), then pick an inspector and a first place to park.

## Gate 1, job 5: tongue load and sway (2026-12-24)

- **Result:** the baseline layout fails the sway test at 105 km/h and passes at 88 km/h. A tongue 0.3 m longer passes at 105 for the planned load with little margin, and comfortably at 88. Design towing speed is 88 km/h for now. All cargo at the rear wall makes the swing grow at 105.
- **Files:** `reports/gate-1/tongue-load-and-sway.md`, `sim/towing/`, `decisions/DEC-012.md`, `tests/test_towing.py`.
- **Full-size dosing machine (owner's choice):** place it over the axles. In the combined numbers it passes the sway test at 105 km/h with 2.5% of the swing left.
- **Still to prove:** every place, tyre and truck value is assumed. With them varied, 105 km/h fails to hold reliably.
- **Next:** the owner accepted 8.6 m overall length, and `overall_length` and `body_front_x` are set; choose a coupler and lights that fit in the 100 mm left; tyre data; repeat with the real layout.

## Gooseneck sway (2026-12-24, supports DEC-020)

- **Result:** with 19% of the weight planned on the hitch, the 8.6 m gooseneck passes the sway test at 88 km/h, also at 12,500 lb. 17% was found a sound lowest share at 88 km/h, since raised to 18% by later runs in review, if at most 100 kg travels over the truck and spare weight stays on the lower floor. 105 km/h lacks support.
- **Files:** `reports/gate-1/gooseneck-sway.md`, `sim/towing/gooseneck.yaml`, `gooseneck.py`, `gooseneck_gate.py`, `tests/test_gooseneck_sway.py`.
- **Checked:** two hand models, the old bumper-pull numbers, and a separate reviewer with a model of their own; 7 findings, acted on and tested, second review still due.
- **Still to prove:** tyre stiffness, trailer springs, truck and places are assumed. Locked wheels in a turn swing the house out or fold the pair, so brakes need their own study.
- **Next:** repeat with the real layout and CAD masses. `params/th01.yaml` stays as it was.

## Sway, balance and braking of the shorter gooseneck at 88 km/h (2026-12-24, supports DEC-020)

- **Owner's decisions:** the gooseneck that is 1 m shorter; 88 km/h (55 mph) at most.
- **Last check, 2026-12-29, final frame and shared numbers' revision 34: every row of the speed and wind tables stands, and the hitch scale range too: 1,070 to 1,225 kg (2,360 to 2,700 lb), house at most 5,670 kg.** Axles 5.61 m. Heaviest house 1,203 kg on the hitch, 1,183 with 40 kg moved to the rear; good for the hitch, no difference that counts for swing, wind or braking. The older 1,222 was about 34 too high (nose wall counted twice). Nothing at the front wall or on the bed deck. Leftover water 4 + 3 + 2 L: 4.6% swing against 5% allowed. No room left in one wet case: 30 mph, 130 m bend, all house brakes failed, lowest hitch share. `sim/towing/make_plan5.py`, `plan5_check.py`, first section of the report, **with the list of next tasks there**. A separate reader checked the weight list; the simulation results still need one. The lines below are older where they differ.
- **Result:** it passes every sway case at 5,670 kg with the battery box behind the wheels, axles 5.66 to 5.67 m behind the pin. Worst case 1.8% of the swing left, limit 5%.
- **Balance rule:** at least 18.8% on the scale (18% true) and at most 1,225 kg on the scale. **The 1,225 kg is a planning figure, still to be proven:** the riser's foot is being repaired. At most half the belongings at one end wall. Then the centre of mass may move 5 cm forward or 7 cm back from the plan (4.545 m behind the pin); there are two budgets, 400 kg m for the share and 330 for the load, with a table for parts taken out and added; to be spent only once all lists agree on the frame's weight.
- **Tipping:** a wheel lifts at 0.48 to 0.50 g, 0.43 g in the bad case, and then the house tips. The older 0.57 g is withdrawn.
- **Wind, provisional rule** (gust; straight / bends): to 6 m/s 55 / 40 mph; to 8 m/s 50 / 30; to 9 m/s 45 / 25; to 10 m/s 40 / 25 and 15 under the sign; to 12 m/s 30 / 5 only to reach shelter; above that no towing. In bends also 10 mph under the yellow sign; without a sign at least 10 under the legal limit. Street corners 10 mph, 8 from 9 m/s, 5 from 10 m/s. Set off only up to 10 m/s.
- **Water:** waste and drinking tanks fully empty, garden storage at 25 L. A quarter-full tank is the worst case (up to 8.6% of the swing left, limit 5%). "Dry" is at most 4 L drinking, 3 L front, 2 L rear; 30 L in the drinking tank fails. More inner walls would bring every forgotten case under 5%.
- **Battery low in the floor:** no gain against tipping, today's place is as low. Two trays between and behind the axles pass sway; axles then 5.59 to 5.67 m behind the pin.
- **Bends on a dry road:** 10 mph under the yellow speed sign, 64 km/h (40 mph) there at most. **Wet roads:** 56 km/h (35 mph), 48 km/h (30 mph) in bends. These are rules people must follow; the trailer itself gives no such protection.
- **Unmet:** SAF-30 (no wheel lifts in 20 m/s side wind at 88 km/h; it lifts at 14 to 17 m/s). SAF-31 (burst tyre) only if the burst wheel carries little or the driver brakes. SAF-04. Dry, at 88 km/h in a 0.18 g bend, the pair leaves its lane if one inner wheel's brake or all house brakes fail; wet, even with all brakes.
- **Brakes:** anti-lock on every house wheel, a brake check before each trip and a cab warning. If the anti-lock fails: 0.2 g and wet-road speeds.
- **Open clash:** battery box and diesel heater want the same place behind the wheels.
- **Files:** `reports/gate-2/sway-88.md`, `sim/towing/make_lists.py`, `layout_final.py`, `compare_cases.py`, `balance_rule.py`, `brake_turn.py`, `weight_error.py`, `ride.py`, `tipping.py`, `side_wind.py`, `wind_steps.py`, `burst_tyre.py`, `sway_help.py`, `garden_water.py`, `packing.py`, `hitch_window.py`, `tests/test_sway_88.py`.
- **Checked:** by separate reviewers in eight rounds and a check of the wind table, findings acted on. The balance rule's kg m, the packing sum and the battery study cases still need a review.
- **Still to prove:** trailer tyre side stiffness (no data found for this size), springs, trucks, drivers, grip, brake build-up time, places.
- **Next:** check the hitch load again with the final chassis (about 100 kg heavier). DEC-020 still says 17% as the lowest hitch share; its owner must change it to 18%.

## Shell joints (2026-12-24, DEC-027)

- **Result:** panels meet foam to foam with glued glass-fibre angles, no metal through the foam. Every chosen joint stays above the room's dew point at -10 °C outdoors in the model. Tightest: floor corner and inverter bay 0.7 °C, skylight corner 0.9 °C.
- **Still wet:** garden air (70%) on windows, skylight, door, wheel covers and three-way corners; anything tight behind furniture at outer corners.
- **Floor holds the frame:** glue alone 1.28 at the weak corner, glue and eight bolts per side 1.67, against 1.5. Drawn bumper-pull frame at 4,536 kg only; the gooseneck needs its own check.
- **For the new floor plan:** wheel covers 42 mm instead of 20, inverter bay wall 50 mm plus 25 mm lining, air gaps behind furniture, garden windows further apart than 120 mm (that strip fails), no opening within 0.5 m of the step corner.
- **For the neck model:** the side walls may take 58 to 71% of the neck's bending, so they belong in it.
- **Weight:** angles and glue about 73 kg on the gooseneck, 16 kg over the first allowance. Shared numbers unchanged.
- **Still to prove:** no joint built or tested, the glazed wall in 3D, ageing of glue and foam, most conductivities of window parts.
- **Checked:** by a separate reviewer, 10 findings, acted on or stated. The corrections were tested, second review still due.
- **Files:** `reports/gate-1/shell-joints.md`, `decisions/DEC-027.md`, `sim/shell-joints/`, `tests/test_shell_joints.py`.

## Shell with deck and step (2026-12-24, DEC-031)

- **Result, shorter gooseneck:** the glued body carries side load and twist with its real openings and wheel cut-outs. With 128 extra bolts it stays on its frame with all glue gone, also at 3 g: 16 mm, lowest 1.6 on the road, 1.3 in a 45 m/s storm. SIMULATED.
- **Extra in the shell:** about 41 kg (patches 20, bolts 15, rear bars 6) and 12 kg for two roof anchor plates. This replaces the 25 kg "stiffer shell at the step". Places as data: `sim/deck-shell/places.csv`.
- **Parked:** anchors wherever people sleep, each pull-tested to 14 kN: six on firm dry ground, ten on wet, soft or sloping ground, none sleep there on ice. That keeps 1.5 at a 22 m/s gust with all straps holding; with one lost it falls below. About 69 kg in the truck. People leave at 22 m/s (50 mph) or a severe storm watch. **SAF-17's 1.5 at 45 m/s is still to be shown.**
- **For the frame:** count on the frame alone; open rails need web brackets or a closed section; a plate at the front leg and strap; strap brackets of 21 kN. A changed frame needs a new run.
- **Rear glass door, snow at the skylight, neck 60 mm higher:** all possible, see the report.
- **Still to prove:** 3.0 kN per bolt (pull test written down), glue and skin strengths, wind factors, grip and anchors in soil, side strength of the legs, knocking in the slots, fatigue.
- **Checked:** by four separate reviewers in turn; findings acted on, the last changes still need a second review.
- **Files:** `reports/gate-2/deck-shell.md`, `reports/gate-2/ground-anchors.md`, `decisions/DEC-031.md`, `sim/deck-shell/`, `sim/ground-anchors/`, `tests/test_deck_shell.py`.

## Control system (2026-12-24, DEC-025)

- **Version 3, second round (2026-12-25), branch `gate3/controls-4`: a simulation; the bench test comes next.** READY follows SAF-50, the alarm board keeps the battery box's flash code, the newest climate rules are in. One separate reader said no to the first state and brought 24 findings: 22 are mended with a test each, 2 are open. The last mends were read by their author only.
- **Full fault run (SIMULATED), on `de0a4fd3`:** 134,654 cases. **A fault breaks a rule in 294, 31 of them silently.** After six more mends the failed cases ran again: **276, 19 of them silent.** The coldest day in Minneapolis and two days of strict saver at -10 °C fail in the healthy house, too. Table and open items: `reports/gate-1/controls.md`, "Fault run".
- **Largest gaps:** one wind meter only, truck figures typed by hand, heat without a second source, contacts for straps, steps and tilt, the reader of the flash code and a second garden smoke sensor still to be drawn. Parts that can fail unnoticed: `reports/gate-1/hidden-failures.md`.
- **Version 3, first round:** fire outside, wind, bed door, closed garden, dosing can, battery steps, live frame, daily self-checks. Its 15 reader's findings were checked again in the second round. The program stays a simulation, away from people.
- **Version 2, first step (2026-12-25):** rules for people's safety, attacked by two other readers, whose 69 tests pass. May be used as a simulation only; keep it away from people. Its fault run is replaced by version 3's. What changed and what is open: `reports/gate-1/controls.md`, section Version 2. **Correction:** shore power counted as sunshine, so version 1's cold results on shore power are too good.
- The lines below describe version 1.

- **UNFIT for use.** A concept that runs in a simulation, with known dangerous gaps.
- **Result:** three layers: hard-wired safety, six small controllers, a home server that may only ask for four modes. The logic runs against a simulated house. 56 of 30,552 fault cases break a rule, 3 of them silently (SIMULATED). The largest group is a failed power controller: a battery half goes flat.
- **Unmet:** SYS-009 for a hidden leak behind a running tap (stopped at 25 litres or 5 minutes) and for the drinking tank itself; SYS-003 in deep cold on 5 L of diesel. Wrong truck figures can light READY.
- **Unmet:** SAF-21 when a smoke alarm sticks on: cooling and heating by the room unit stay off, a message goes out.
- **First to fix:** the power controller lets the battery charge up to 50 °C, the limit is 45, and it believes the more favourable of two thermometers (SAF-02).
- **Open:** a hot tank thermometer stuck at 61 °C lights the "clean" lamp at the shower on a cold tank. Needs a second probe.
- **Open, parts:** the example smoke relay needs 120 V, so in a blackout the fans would run on; the phone alarm lasts 24 to 48 hours instead of 72. Needed: a smoke contact on 12 or 24 V DC, a phone alarm on the alarm battery.
- **Open for a fire engineer:** when fans and room unit may start again after smoke; smoke and carbon monoxide together (now: smoke wins, fans off).
- **New hazards:** HZ-60 no heat below -25 °C after a carbon monoxide alarm or a failed diesel heater; HZ-61 one controller hiding an alarm.
- **Files:** `reports/gate-1/controls.md`, rules for the next version in `reports/gate-1/controls-next.md`, `decisions/DEC-025.md`, `software/control/`, `sim/controls/`, `tests/test_controls.py`.
- **Checked:** by a separate reviewer, 12, 8 and 8 findings, acted on except the one for the fire engineer. Checks of the repairs found six more, repaired, tested and checked again. Two faults in the bed alarm came from the failure review; their repair is tested only.
- **Still to prove:** everything is SIMULATED in a simple model; no part is chosen, bought or built. The control parts need about 21 W, more than the 12 W planned (ASSUMED).
- **Next:** two linked smoke alarms wired to the fans, a low-level carbon monoxide meter, refrigerant leak switching, pipe trays to floor strips, then a bench test with real boards.

## Interface sheets (Gate 3, first part, 2026-12-24)

- **Result:** six sheets say what passes between water, garden, dosing machine, climate, electrical and controls, with owner and behaviour on failure. **25 mismatches found at first,** seven touching people's safety or health, `interfaces/mismatches.md`.
- **Worst:** inverters right above the machine that holds acid and nitrate salts; no lock between backup heater and extraction fans; refrigerant above the limit of SAF-25; without level sensors the dosing machine sends about 121 L/day instead of 20; loss of either battery half stops the tap water.
- **Files:** `interfaces/`, `sim/interfaces/`, `tests/test_interfaces.py`. `params/th01.yaml` and the other designs stay as they were.
- **Still to prove:** the dosing results come from that project's own simulator with assumed loops of 43 L; controls are quoted from working notes; everything is still to be built and measured.
- **Running list:** `interfaces/status.md`, now 32 mismatches, 13 of them about safety or health: 17 open, 8 answered on paper, 7 decided, none closed.
- **2026-12-25, the 46 newer points too:** `interfaces/disagreements-status.md`. 2 closed on paper, 18 decided and still to be carried through, 26 open. Worst: on battery gas the control program keeps a fan on and lets the diesel heater run on (N-42).
- **Test procedures:** `interfaces/test-procedures.md`, a draft for loss of cooling, stale air, smoke, carbon monoxide and drinking water. Hand sums and fault tables ran (CALCULATED, inputs ASSUMED); no test is finished. As drawn, 6 of 13 single faults go wrong with smoke, an ordinary carbon monoxide alarm misses slow leaks (M-29), and nothing cools a sleeping place when the units are lost (M-31). One separate review, 15 findings, acted on; corrections tested, second review still due.
- **Test plan:** `interfaces/test-plan.md`, a draft of 25 tests. Begun: single losses and drinking-water barriers as tables of logic (`first-tests.md`), dead pipes (`dead-pipes.md`), the dosing machine with a level unit (SIMULATED, `tests/test_dosing_unit.py`).
- **Load list:** `interfaces/loads.yaml`, 54 loads, 44 with gaps for their owners.
- **Test procedures, part 2:** `interfaces/test-procedures-2.md`. CALCULATED: the closed garden fails the refrigerant limit, and with climate's two openings a leak within one minute still does; one stuck probe or relay heats an empty tank, and a stuck thermostat a full one without limit; the heater's zone valve takes away its room to expand (M-32); Home fails the hot-water limit on `main` and passes the one in review, and Energy saver refuses showers unless they follow the heating closely. One separate review, 12 findings, acted on; corrections tested, second review still due.
- **Level unit:** the unchanged dosing machine can be told when to feed through its level signal, but only if the unit changes its offset while the machine is idle and each loop is entered as 44 L or less.
- **Checked** in three rounds by separate reviewers, 13, 14 and 10 findings, acted on; corrections tested, second review still due.
- **Next:** each owner settles the mismatches; check ICD-07 against the control report when it is merged; add trailer, body and positions after the trailer choice.
- **Tests skipped, so they prove nothing:** the six in `tests/test_dosing_unit.py` need `NDM` set to `v3/controls` of the dosing machine's repository, and nine in `test_moisture.py` and `test_spare_weight.py` need weather files (`reports/gate-0/budget_check.py`). A full run without them says nothing about those.

## Owner's handbook, first draft (Gate 3, 2026-12-24)

- **Result:** nine emergency cards and five routines in `handbook/`, one short page each. Every step names its rule in a hidden comment; `NO RULE` marks common advice that no document of this project holds.
- **Found:** 23 places where a step has no design or two texts disagree, M-33 to M-55 in `interfaces/mismatches.md`. The list now has 61 (M-56 to M-61 came later): 39 about safety, 34 open after nine provisional answers put into the cards on the same day (going back in, sealed water, storm, deep frost, blackout lamps, refrigerant leak). The worst had been: no rule for going back in after an alarm, three different times for leaving in deep frost, a blackout without a stated cause, no other water after a bad fill. All four now have a provisional answer on paper, none is drawn.
- **Still to prove:** all of it. A separate reviewer had 20 findings on the first version, another 16 on the changed cards; acted on, corrections still need a second review. A professional still has to read it and nobody has tried a card. `tests/test_handbook.py` checks form and sources only; whether a step is right stays open.
- **Next:** owners answer M-33 to M-55; test IT-26 walks through every card; then quick start, list of protections with dates, end-of-life plan.

## Parts and prices, first list (Gate 3, 2026-12-24)

- **Result:** `bom/parts.csv`, 44 example parts for water, power, climate, kitchen, controls, garden and safety, with links, prices, weights and sizes. `bom/README.md` says where they differ from the design.
- **Heavier than counted:** two steel diesel cans +4 kg, refrigerator +3, drinking pump +2. MidNite solar controllers are twice as long as the Victron ones. **Lighter:** dehumidifier -6, air exchanger -3, neither to be booked yet.
- **FAIL the need:** smoke relay without house power, tap mixing valve at the pump's pressure, water heater at 1,440 W, garden lamps on 120 V, stock tanks under the floor, a slower spring valve, a pump too strong for the frost valve.
- **Cost:** about $26,600 for the 33 lines priced in dollars, $3,900 of it for parts that fail the need. Trailer, body, windows, wiring, furniture, tax and shipping come on top.
- **Still to prove:** prices are of one day or older copies; everything is still to be weighed; several quantities are ASSUMED. Spare parts, replacement times and most substitutes are missing.
- **Checked** by a separate reviewer, 16 findings, acted on; corrections tested, second review still due.
- **Replacements:** `bom/replacements.md`. Fitting published figures exist for smoke relay, mixing valve, 750 W heater and expansion vessel, each with a condition. **Nothing fitting was found** for the main valve at the tank on this 24 V bus, for a frost valve that surely drains at 3.8 bar, or for 48 V garden lamps at 3.0 µmol/J; there the design has to change.
- **Next:** owners answer the misfits; look up tanks to order, a 750 W heater, 48 V lamps, breakers and sensors.

## Which test proves which safety rule (Gate 3, 2026-12-24)

- **Result:** `interfaces/safety-coverage.md`, made from `safety-coverage.yaml` by `coverage.py`. Of 49 safety rules, 31 have no test of their limits: 9 have none at all, and 22 are only read, in the walk through the handbook (IT-26), which proves no number. 22 of those 31 guard against harm that can kill several people. 21 have neither such a test nor any part. The plan checks the main limits of 10 rules and a piece of 8 more. No rule has both a full test and all its parts.
- **First to close:** list of protections (SAF-41), electric shock (SAF-09), battery (SAF-01, 02), heat without cooling (SAF-21, known to fail), fire and ways out (SAF-10, 40, SYS-011), wind (SAF-17). None needs the trailer except the last two in part.
- **Corrected:** IT-06, IT-13 and IT-25 had softer limits than the rules; nothing was run against the new ones.
- **Hazards no rule really covers:** HZ-24, 30, 56 and 58, in part.
- **Still to prove:** the judgments are by hand. One separate review, 18 findings, acted on, corrections still need a second review. No rule is proven by any of this.

## Emergency cards stricter in frost (2026-12-25)

- **Changed:** heater out in frost means gone within 2 hours instead of 8; on battery nobody sleeps there under a forecast low of 10 °C (the limits -10 and 0 °C are withdrawn: lamps, dehumidifier and water heater can empty the battery at night); on shore power only with both battery halves full at bedtime, and only down to a forecast low of -15 °C with both climate units, -5 with the room unit alone; forbidden in frost with the garden unit alone; wake people when the post fails, at 80% battery, when a unit stops and at 16 °C at the bed, alarms still to be designed (climate, 2026-12-25, CALCULATED, last figures being checked; replaces -20); stale-air alarm at 2,000 ppm; hot water 60 minutes at 60 °C every time. From climate after its review; the new times still need a second review, everything is still to be tested.
- **SAF-25 is unmet:** 46% of the burnable limit on the room floor after a leak in one minute.
- **Changed:** heater out in frost means gone within 2 hours instead of 8; nobody sleeps there below -20 °C forecast, with one exception on shore power; stale-air alarm at 2,000 ppm; hot water 60 minutes at 60 °C every time. From climate after its review; the new times still need a second review, everything is still to be tested.
- **SAF-25 is unmet:** 44% or more of the burnable limit on the room floor after a leak in one minute.
- **Changed:** heater out in frost means gone within 2 hours instead of 8; nobody sleeps there below a forecast low of -15 °C with both climate units on shore power, -5 with the room unit alone; on battery +2 with both and +5 with the room unit alone (climate, 2026-12-25, CALCULATED, one separate review; replaces -10 and 0 on battery, which the cards still say); stale-air alarm at 2,000 ppm; hot water 60 minutes at 60 °C every time. From climate after its review; the new times still need a second review, everything is still to be tested.
- **SAF-25 is unmet:** 46% of the burnable limit on the room floor after a leak in one minute without trough and fan; 21 to 26% with them on paper, still to be tested.
- M-02, M-20, M-33 and M-36 updated in `interfaces/mismatches.yaml`.

## Two safety sums (Gate 3, 2026-12-25)

- **Frozen battery (SAF-02), `reports/gate-3/charge-faults.md`:** unmet by either draft. One stuck part lets it charge down to -5 °C unnoticed; the first voltage peak in full sun is held by nothing; a stuck warmer heats the box to 69 °C. A change with 17 parts passes on paper but can leave the house without power in frost.
- **Fire against escape (SAF-10, SAF-40, SYS-011), `reports/gate-3/fire-and-escape.md`:** neither trailer gives enough time: 30 to 55 s for most fires against 45 to 65 needed. The bumper-pull is better, usually by seconds, so fire leaves the choice of trailer open. A fire in the bed leaves no way out in either. A smoke-tight bed door and slow-burning bedding help most, and the door conflicts with the air plan.
- **Still to prove:** hand sums with many ASSUMED times. One separate review each, acted on, corrections still need a second review. A fire engineer and an electrician must judge.
- **More time in a fire, `reports/gate-3/fire-options.md`:** six steps, about 28 kg, bring sleepers from 35 to 40 s to about 95 to 120 (gooseneck) or 110 to 140 s (bumper-pull), middle case; no set reaches the 180 s asked in every fire, and the harsh case fails. The first four steps weigh under 9 kg. The bed door that shuts itself needs SAF-14 changed. Two separate reviews; the last corrections still need a second review. The project coordinator adopted all six steps, provisional; the result stays "not met".
- **Hot taps (SAF-18), `reports/gate-3/tap-temperature.md`:** unmet; no change shown to pass yet.
- **Protections that can fail unnoticed (SAF-41), `safety/protections.md`:** 67, with test, interval and end date, made from `protections.csv`. For 43 no part is chosen; for the ten most dangerous no shop part does the whole job (`safety/missing-parts.md`), and the Kidde relay box in the parts list does nothing in a power cut. The monthly round would take more than an hour, too long. Reviewed once, corrected. Nothing tried; intervals are mostly ASSUMED.
- **Where the battery may stand, `reports/gate-3/battery-place.md`:** behind the wheels is better for sleepers and worse for people at the table above it: a tested fire barrier under the floor is needed. A gap of 63 mm to the rear wall is forbidden for the shorter gooseneck; axles at 5.67 m would give about 346 mm to the outer edge, 596 with a guard behind the rails. Hand sums and judgement, one review.
- **Bed door:** gooseneck sliding on the bed side, bumper-pull hinged into the passage; leak limit 30 cm² for all cracks, provisional. Seconds in `fire-options.md`. Still to be simulated.
- **HZ-71 is new:** a ground panel live on wet grass, up to 116 V. No barrier is shown.
- **Mismatches, 2026-12-25:** M-16 answered (no chlorine, peroxide of 3% or less), M-05 stop at 90%, M-01 also covers the mushroom box fan. Climate's other answers wait for its merge.
- **Fire barrier under the floor, `reports/gate-3/fire-barrier.md`, shorter gooseneck:** proposal 15 minutes instead of 30; steel, blanket, microporous board, steel (46 mm, 20 kg/m²) inside the floor, no air gap. Plan 80 to 110 kg. **Blast and gas are still to be solved and come first.** In a kitchen fire the second diner at the table gets out too late. Hand sums (`sim/fire/barrier.py`), two separate reviews.
- **Frost check of electrical's draft, `reports/gate-3/frost-check.md`:** the main chargers hold on paper; a shorted diode in the gas detector's feed, one shared timer or one shared cable defeats it. A false gas alarm, or a single box warmer, takes charging and warmth away together. One review.
- **Battery places and blast, `reports/gate-3/blast-vent.md`:** six packs block the panel so far that a published rule gives 2 to 4 bar. Advice: no own closed box; look for a cabinet for outdoors with a published test of the complete unit. The locker on the sun side is the least bad for study, unproven. One review.
- **Closed battery units in open air, `reports/gate-3/open-unit.md`:** the published test of the house version (one cell heated, four ran away, no flame outside) is a clear step forward. No place is shown to work yet: ahead of the wheels the units lie under the floor's edge and gas can reach the front door; under the neck is out; carts away from the house are best in a fire, if somebody rolls them out every time. A shield weighs 69 to 116 kg. Our 3 m to every window asks more than published rules (0.91 m), which are no safe distance either: SAF-01 must say which way out it means.
- **2026-12-25, units that swing or slide out:** 1 m of air is too little, 2 m only the least worth studying; gas still reaches the front door. Second to carts. Distances for another product: `open_unit.py --litres --seconds`. By hand, reviewed once.
- **2026-12-25, study of the battery on carts:** `interfaces/ICD-12-battery-carts.md`, `safety/battery-place-hazards.md`. Carts close no danger and save no weight (410 to 418 kg against 362 in the lists, about 392 to 419 for the worked-out box with cooling). Open first: may the metal case be joined to the frame, and a cut cable on wet ground. Reviewed once by a helper, corrections still need a review.
- **2026-12-25, cold night alarm, draft:** `interfaces/ICD-13-cold-night-alarm.md`. Five watches, two chains, test each evening; nobody sleeps there under 10 °C without two green lamps, shore power and 90% in both halves. Designed, still to be shown. Next: electrical draws it, a person who designs safety circuits judges it (`safety/reviews/wake-alarm.md`, nobody contacted). Everything is still to be tested.
- **2026-12-25, connection sheets after the heater came out:** `interfaces/climate-sequences.md`, `interfaces/ICD-14-floor-battery.md`, open lines per system in `interfaces/owed.md`. Holes found: the wet-pad fan at the bed has no supply, so nobody shelters there in heat; the preheater has no cut-out or relay drawn; what the fans do on carbon monoxide must be decided anew; a blocked battery duct has no other relief. Paper only, one review, corrections still to be reviewed. Next: the owners named in `owed.md`.
- **2026-12-25, alarms and light in a battery fault:** `interfaces/ICD-14-floor-battery.md`, section 4. Exit lights each with a battery of its own, two sirens on two batteries. **Wiring and choice still to come: gas, water in the battery case and a half that drops out reach no siren today.** Nothing notices a gas duct that blocks at night, so nobody sleeps aboard with this pack. Paper only, one review, corrections still to be reviewed. Next: pack and fire threads answer the duct; electrical draws the contacts; controls stop switching lamps on in gas.
- **2026-12-25, battery of DEC-055 in the interface sheets** (`interfaces/ICD-14-floor-battery.md`, third version). Open: where the leads come up, the drinking tank above the battery, the bedtime charge for 11.8 kWh a battery, plates in the floor above it that must stay blind. Paper only.
- **2026-12-25, fixing points and wind limits:** `interfaces/fixing-points.md`, `interfaces/wind-limits.md`. Things without a place, over their plate, or whose plate meets a hole stand at the top of the page. Most places were set here and wait for their owners' yes. One separate review, 10 findings, worked in (a missing hatch, tank straps and dosing machine counted too low, a formula that shared loads too evenly); corrections still need a second review. Paper only. Now checked against floor plan 5 (f9ed123d) with Garden's two long floor plates; new points stand in `interfaces/owed.md`. Next: owners answer.
- **2026-12-25, climate's reading and the open frame worked in:** `interfaces/climate-sequences.md` (climate read an earlier state down to section 6), `interfaces/ICD-14-floor-battery.md`, `interfaces/ICD-11-towing-tanks.md`. The floor battery weighs at least 540 to 590 kg in the pack thread's draft and takes the house over 5,670 kg with everything aboard. Battery gas pipes up mean nobody drives; that switch still has to be wired. Paper only; one separate review, 10 findings, worked in, corrections still need a second review. The worst: the wired gas sensor lost its place with the tray, and a folded gas pipe could have looked raised at the bed. Next: trailer answers the cross tubes, controls the new stops, weight the new sum.
- **2026-12-25, exit lights and sirens:** `reports/gate-3/exit-lights-sirens.md`. Three small sirens found, loudness with our tone still to be shown. No exit light found has its own battery, a gas rating, low weight and a 12 or 24 V feed at once; twelve are needed. SYS-006 unmet. Read only, one review, nobody contacted. Next: electrical places the boxes outside the gas; mock-up in the dark.
- **2026-12-25, battery gas in wind, study:** `reports/gate-3/gas-in-wind.md`. The batteries stay on board (owner). An outlet flush with the roof is worse than low at the rear; a raised pipe may lower the burning danger; the poison stays. Hand sums, nothing shown safe. The bed fire thread leads the search for a place. `wall-units.md` and ICD-12 are records.
- **2026-12-25, battery pack under the floor, how it joins the house, draft:** `interfaces/ICD-14-floor-battery.md`. One set of sizes for five threads. Still to be shown: outlet for the gas, blast in a closed case, the fire floor, fire from one half to the other. Next: pack, gas, cell and road threads fill the open fields; then a new review.
- **2026-12-25, open disagreements:** `interfaces/disagreements-to-close.md` sorts them into three lists; what waits for the project lead stands in `interfaces/disagreements-status.md`. Next: owners take their sentences.
- **2026-12-25, study of a lead battery box:** `reports/gate-3/lead-box-hydrogen.md`. Slots hold hydrogen in normal charging; with chargers stuck at 20 A a string they fail; advice 5 A a string, cut-off first, then vents and sensor. Hand sums, no test. Next: makers' charging range, then a trial with helium.
- **New failure FM-C31:** bed door shut and bed fan stopped at night: cold and stale air together. Alarm asked of controls.
- **New mismatches M-56 to M-58:** hitch parts still to be chosen, making wet ground panels dead first is impossible, battery box without a way out for vent and blast.
- **Refrigerant leak, `interfaces/ICD-07-controls.md`:** one table of what stops and what runs, from climate's review. Prepared, **kept switched off** until the maker or a technician confirms it. The room unit has no leak sensor; the diesel heater's run-on disagrees with cutting it off.
- **Fresh air enters the rooms first** (SAF-14, `interfaces/ICD-03-climate-water-garden.md`): blown straight at the bed it would be 6 to 11 °C there in deep cold. A curtain then passes the carbon dioxide limits for sleepers on paper, with no margin for people awake; a shut bed door passes nothing once the bed fan stops. While the heat exchanger defrosts no design brings enough outdoor air. At -20 °C the 16 °C at the pillow holds only with the door open, or curtain and bed fan. **M-59:** the fire study wants 30 cm² of cracks at the bed door, SAF-14 100 or more. One separate review, 10 findings, acted on, corrections still need a second review.

## The garden's year and the grow trial (Gate 3, 2026-12-25)

- **VT-21: FAIL (newest for floor plan 5: 343 / 205 / at most 12 g a day with the shared drying), and its totals are overtaken (25 December 2026).** Newest, no mushrooms, 2.28 m², 15% lost, CALCULATED, in review: 412 g/day on a hookup (354 to 467 by city), 208 with at most 4 kWh a day extra, 31 (roughly 30 to 50) without extra power; 800 asked. Always off the hookup: 1 to 21 (twin).
- **Calendar:** 52 weeks for each city, from sowing to picking; its weekly totals are overtaken too. A move costs mushrooms 6.4 weeks instead of four.
- **SYS-013** passes in three cities while parked and with mushrooms, and misses one weekly count of 35 in Minneapolis and Seattle.
- **Menu:** calories and protein are covered with the dry store; calcium, vitamins A, C, B12 and D fall short. A daily shopping list closes all but D. Mushrooms are 35% of the harvest and little of the nutrition.
- **Grow trial: planned, still to be started, nothing bought.** Stage 1 about 1,570 USD and 9 weeks, both stages about 2,130 USD and 18 weeks. Starts only on the owner's word.
- **Smallest trial, about 480 USD, 9 weeks:** lettuce, chard and pea shoots. Shows whether the routine works and whether a crop fails badly; with a light sensor borrowed for a day also whether yields are nearer low or expected.
- **Winter without mushrooms (`garden/spore-free-winter.md`):** lighting all 2.5 m² of shelves gives about 324 g/day (221 to 453) in Minneapolis and Seattle for 2.9 kWh/day more outside power, 6.7 in all. Needs DEC-021's leaf trays and up to 1.0 m² of one crop; with the brief's 0.5 it is 297, a miss. Checked by a separate reviewer, 8 findings, corrected.
- **Garden lamps (`reports/gate-3/garden-lamps.md`, first version reviewed):** 2.8 µmol per joule from the battery for the whole garden: coated 480 mm strips on the shelves 2.7, finished 1.2 m bars over root trays and vines 2.9. The food plan counts on 3.2 and has to be run again. The strips have no wet-place rating; they get a separated 28 V supply with a cut-off at 30 V. Next: food plan, damp test.
- **Garden's open points for the house drawing (`reports/gate-3/garden-open-points.md`, branch gate3/garden-open-points), on paper and tried in the 3D model:** return pipe 3532 passes 7 mm above the machine's holder, the last clash of the house model is gone there; one tilted root tray with two outlets over its own tank; leaf tank filled only while its pump rests, with an inner box against a torn seal; every garden lamp on 28 V, 150 mm from the eye rinse. Rack about 98 kg, garden's top 13.7 kg (`garden-rack.md`). Food pages at 343 / 205 / 32 g a day. **Conditions:** the leak sensor stops pumps and valves by wire before any loop runs; a 25 L catch for rinse water before any acid comes aboard. **Unproven:** flow, water spread in the tilted tray, damp test of the strips, SAF-08.
- **Garden, paused 2026-12-25 (newer: `reports/gate-3/garden-draft12.md`, it counts first). Pick up here:** (1) CAD draws the positions of `garden-open-points.md`, section 7, and runs the whole house's clash check. (2) **Plumbing: the kitchen's two drinking water pipes have no room behind the garden's tanks and lines** (section 6). (3) Shell: the front post with the tank ring is 5.6 of 5.3 kN; result for the three floor plates; one plate for rail B and the rack's bolt at x 3,145, z 2,370. (4) Electrical: sheet E6 to 28 V only, leak chain in the common wire of pumps and valves. (5) Interior: what holds the eye rinse (27 kg), place for its 25 L catch. (6) Climate: is the front's slot of 866 cm² enough. (7) Drawings of side wall 1 in two pieces, its hooks and seals, notch z 355 to 497. (8) `garden/garden_year.py` again only when food's new mix comes. A second reading of the corrections and the grow trial are still to come.
- **The garden front's rear post under the skylight (`reports/gate-3/garden-front-head.md`), on paper:** two light rails hold its head, one to the ceiling behind the hole, one across to the sun wall; 1.74 times to yield with one floor bolt gone. Open: B's wall plate beside the rack's bolt, the garden top's real weight.
- **Hoses at the dosing machine's outlets (`reports/gate-3/outlet-hoses.md`), on paper:** 42 mm behind side wall 1 are too little for a bent hose, enough for straight stubs through three rubber seals, with the wall's sheet on the machine's side. The drain hose enters the can's walkway face (agreed with plumbing). Open: gas-tightness, real elbows' sizes, a drawing.
- **Base for the dosing machine (`reports/gate-3/garden-dosing-base.md`): still to be shown to meet SAF-08.** Steel tongues in the open ends of its base tubes, four bolts at each of two wall shoes and at each of two feet, for its new place 450 mm further forward; legs come off when parked. With the road loads settled on 2026-12-25 and one bolt open the plates hold on paper: wall 1.5 of 2.4 kN, a foot 2.5 of 5.3. A diagonal between the legs is needed. Open: the knee, the diagonal's joints, the machine's own tubes. About 22 kg. Places move with floor plan 5.
- **Floor under garden and dosing machine (`reports/gate-3/floor-under-garden.md`):** three aluminium plates of 6, 6 and 4 mm, 25.4 kg, every spot inside shell's limits (2026-12-27, CALCULATED). **Open:** the garden's rear end frame and side wall 1 now stand in front of the window's glass.
- **Food in floor plan 5 (`garden/next-food-run.md`):** one high shelf fewer and 450 mm less garden. About 380 g/day instead of 412 (hand sum); the food study runs it when plan 5 is out. **Run done: 343 with the shared drying; the hand sum was too high.**
- **Garden pumps without power (`garden/pump-backup.md`):** wet mat and one spare pump, 2 kg; pumps are the last load dropped. Hours are assumed.
- **A year of garden care (`garden/garden-care.md`):** about 38 minutes a day, $2,220 and 43 kg of supplies a year for the eleven-crop garden, 127 g a day, all minutes assumed. **That food needs a hookup every day.** For a kilogram: 35 hours and $534 off the grid, 5.1 hours and $51 at a post, 2.3 hours and $24 with the full garden, power included. Off the grid shoots alone give as much for 7 hours and $17. Two weeks off the grid after a post cost about 5 kg of food. **Leaving it alone for more than a day is forbidden for now.**
- **Rack on floor plan version 3 (`reports/gate-3/garden-rack.md`):** it fits; nobody reaches the top shelf. It is out, provisionally adopted: 2.28 m² instead of 2.79, 0.9 kWh a day, 6.5 kg of rack and some wet mats less for about 31 g of food a day.
- **Mushrooms are an option for stays over two months, outside the first build and every main food figure** (coordinator, 2026-12-25). One box (`garden/mushroom-box.md`): 51 to 86 g/day parked, half with four moves a year, 0.18 kWh a day and 0.5 more in frost. Still open: place (the cupboard is under the fresh-air machines), frozen outlet, spore-free strain, tub for straw.
- **Smallest garden with food (`garden/smallest-garden.md`):** 1.1 kWh of lamps a day, about 84 g on a lit day, most of it pea shoots. With many crops 79 g for 1.4 kWh, 127 for about 3. Yields are assumed.
- **Gas at the dosing machine is open:** the garden unit's trough hangs in front of it (`reports/gate-3/garden-rack.md`). Climate decides.
- **Garden rack (`reports/gate-3/garden-rack.md`):** a rack on paper for trays, shelves, lamps, gutters and vines: **about 130 kg for everything the list's 155 kg hold** (113 to 146), two high shelves, about 5,100 USD with lamps, reviewed twice. Aluminium tube and folded pans that carry themselves, plastic liners that lift out. A start for CAD; SAF-08 still to be shown. Growing area 2.28 m² instead of 3.0. Still to be shown: what an insert in the house wall holds, own-built 48 V lamps, wear from years of shaking, CAD.
- **Moving day (`garden/moving-day.md`):** on paper 25 L in the garden tanks last one day's drive with the lamps off, if split 12, 8 and 5 L if every shelf drains at both ends and the pumps run in short pulses; the real tanks in the newest plan still have to be fitted; fallback: pumps only at stops every 2 hours; 30 L if they hold twice what is assumed. About 45 L are let out before leaving, up to 75. Lamps stay off until the feeding next morning, which needs 130 to 160 L of water. Pumps run in short pulses with a flow alarm in the cab. A move costs about 10.6 kg of food, 9.9 of it mushrooms. CALCULATED and reviewed; pumps, tanks and garden air while driving still to be tried.
- **Germs in the nutrient loops (`garden/loop-hygiene.md`):** no method compared makes a loop free of germs. Proposed: keep germs out, empty and scrub one loop every two weeks, cook all food from the loops until three monthly tests are clean; an LED lamp only as a trial. A loop is changed just before its refill: 66 L free in the 120 L waste tank before the start, refill over two days. Peroxide in the loop and a sand filter are out. Reviewed, 10 findings, corrected; untested, and no food-safety specialist has seen it.
- **Food-safety plan (`garden/food-safety.md`): a draft that no specialist has reviewed.** Two separate readers found 12 faults each, worked in; the last corrections still need a second reading. Shoots are always cooked, everywhere; everything else from a loop until that loop has three clean monthly tests. New: when to see a doctor, no shower after standing, mask for cleaning a warm loop. Open: chlorine for the drinking tank (M-16), the mushroom fan (M-01), SAF-19 (still allows raw shoots after two tests), a laboratory test for dangerous E. coli, a specialist's review.
- **Garden chemicals (`reports/gate-3/garden-chemicals.md`):** one litre of acid aboard is enough. A bottle lasts the full garden 28 days in hard water (SIMULATED in the machine's own program) instead of 16. About 80 with water from the dryers only after a laboratory test for copper. Three tubs in one outside box, proposed to layout. Open: a coupler for bought bottles, the change of bottles without more than 1 L aboard, who sells 1 N acid to a private person. **No acid travels with the house, in any weather** (`reports/gate-3/acid-in-frost.md`); the earlier proposal, the shower floor, was wrong.
- **Rejected water of the dosing machine (`reports/gate-3/dosing-rejects.md`, DEC-057, provisional):** it can carry the whole litre of acid after one fault and wrong presses of OK (SIMULATED), and acid in old dirty water can release a deadly gas. So it goes into a small can with baking soda under the machine, emptied by hand every day at pH 7 or more, with no fixed pipe to the dirty tank. Two floats, a valve and a cut with hand reset hold back what is too much; cleaning needs a 60 L tub. Three separate readers, findings worked in, the last corrections still need a second reading. Open: valve, wiring, tub, a drawing.
- **No place or design yet for:** 0.2 m² of seedlings, a third lamp channel for the root trays, heating the straw, 1.3 kg of pea seed a month.
- **Checked:** by a separate reviewer, 18 findings, 3 serious, corrected or stated; corrections tested, second review still due. Harvests are those of DEC-021 on `main`; run `garden/garden_year.py` again when the food study delivers `garden/spare_weight_mix.csv`.
- **Files:** `reports/gate-3/vt-21-food-year.md`, `garden/calendar.md`, `recipes.md`, `menu.md`, `food-safety.md`, `garden/year/`, `tests/grow-trial/`, `tests/test_garden_year.py`.

## Digital twin, second version (Gate 5, 2026-12-25)

- **First count, kinder (27 kWh, water heated once a day, still forbidden):** without a garden, on six roof panels and 27 kWh, the house needs a hookup on 117 days a year in Denver, 175 Minneapolis, 183 Seattle, 117 Phoenix, 150 Atlanta. With eight ground boards that exist on paper only: 37, 103, 98, 0, 13. Moving with the season helps most, a bigger battery little.
- **Still failing:** frost without outside power (no power after 42 h in the coldest week with snow), lost cooling in Phoenix (39 °C), 14 days of water (2.8 days in normal use), 72 hours without sun in most months, humidity on a plain weekday.
- **Repairs shown in the model only:** room unit that runs from either battery half (33.0 to 27.4 °C in the heat wave), hood off in damp weather, plugging in at 50%.
- **The off-grid table quoted until 2026-12-28, now replaced by `gate-2/household-power.md` (SIMULATED, `sim/twin/final_table.csv`):** the battery of DEC-055, 23.6 kWh in two halves with its temperature limits, six panels, no garden, water hot all day. Hookup on 129 / 197 / 203 / 174 / 187 days new (Denver, Minneapolis, Seattle, Phoenix, Atlanta), with five habits 117 / 189 / 194 / 127 / 166, worn 152 / 238 / 228 / 223 / 240. Nights with enough power under the rule in force 97 / 78 / 76 / 90 / 69; the draft rule would allow 152 / 99 / 118 / 122 / 87. **Nobody sleeps aboard until a fire engineer has judged the gas.** Phoenix is out June to September without battery cooling. Run with today's two climate units; the machine is still open.
- **Corrected 05:25 UTC (SIMULATED):** lost cooling from 28 °C with bare glass: 30 °C after 16 to 23 minutes by day. Empty, plugged-in house in Minneapolis: under 5 °C on six nights in three years, with a false smoke alarm or without one, because the climate units stop under -25 °C.
- **Files:** `reports/gate-5/digital-twin.md`, `sim/twin/`, `sim/twin/switch-rules.md`, `tests/test_twin.py`. `params/th01.yaml` stays as it was.
- **Needs:** branch `gate1/dark-days` for the twin and `gate2/roof-only-power` for `offgrid.py` until they are on main (`sim/twin/README.md`). Without them, numba or the weather files, tests are skipped and prove nothing.
- **Checked** by ten separate reviews, findings worked in or stated; the last corrections still need a second review. No measured case.
- **Next:** controls takes the switch rules and the earlier cold warning; rerun with the battery pack in the floor. Still has to be copied to the owner's computer.

## A fire that starts in the bed (Gate 3, 2026-12-25, DEC-038)

- **Result:** SAF-10 is unmet. For the shorter gooseneck, two people get out by their own windows in 80% of random mixes as adopted, 90% with 3.4 kg of simple steps. If any touch of the flames counts as lost, about 3 in 10. These are shares of guesses only.
- **Bed door:** shutting itself harms in a bed fire (80 against 96%), but it still wins over all fires: see DEC-046 below. Still to be shown, and no fine simulation is coming. If smoke hangs 0.2 m lower, 80% falls to 53. **The 96% is in doubt:** a coarse simulation loses the windows 54 to 58 s after the alarm, the sum says they hold (`reports/gate-3/fire-simulation-yardstick.md`). No new share.
- **Fire engineer's letter, answered by ourselves (2026-12-25):** `reports/gate-3/fire-engineer-answers.md`. The owner asked for this over the holidays, so the letter stayed unsent. Ten answers, each SOURCED or ASSUMED, on the careful side; questions 3 and 5 (gas amounts and spread) are **left out** because an automatic safety filter stopped that work, and the pipe questions follow the gas thread's `gas-pipe-decision.md`. **Nobody sleeps aboard** until the whole arrangement is tested by a laboratory and a fire engineer agrees; day use only on the conditions listed there. The fire floor passes SAF-01's 60 °C after 34 minutes at 800 °C and 30 at 1,000, so it only just passes. One separate reader's findings are worked in; the corrections still need a second review. An engineer's judgment is still missing.
- **Bed fire simulations, both runs read (2026-12-25, last entry of this thread):** `reports/gate-3/fire-simulation-yardstick.md`. Door open and door shut, 10 cm; by the rule set beforehand **neither decides anything**, and the raw tables are in the page. Shutting the door hurts in a bed fire (4 to 11 s earlier at head height at both windows), helps only at the pillow on the fire's side, so DEC-046 stands. Both runs lose both bed windows before the slow person's 58 s. The reading of the shut run is **still to be reviewed**; `reports/gate-3/bed-smoke-door.md` was handed to another reader, so it stays unread here. No further flow runs allowed.
- **Floor battery, read for fire:** `reports/gate-3/floor-pack-fire-review.md`. Open frame with slotted guard and open ends; nobody sleeps aboard until a fire engineer says otherwise. Review still due.
- **Chosen, provisional:** no battery, charger, outlet or heater at the bed; two alarms of different kinds and a carbon monoxide alarm over it; wool and cotton bedding; push-open windows. No gas extinguisher. Water spray only as a test project.
- **Still to prove:** all of it. No fire program, no trial. One separate review, 10 findings, acted on; corrections still need a second review.
- **Unsolved:** the person on whom the fire starts, helpless people, a hard start.
- **Files:** `reports/gate-3/bed-fire.md`, `decisions/DEC-038.md`, `sim/fire/bed_fire.py`, `.yaml`, `.txt`, `tests/test_bed_fire.py`. `params/th01.yaml` stays as it was.
- **Next:** a burn test of the bed space (`fire-simulation-yardstick.md`), door force and escape trials. The fine fire simulations were skipped by the owner on 2026-12-25: bed times stay hand calculations.

## Bed door and kitchen fire (Gate 3, 2026-12-25, DEC-046 and DEC-047)

- **The door itself, DEC-056, provisional (`reports/gate-3/bed-smoke-door.md`):** hinged on the room side over the stairs, one soft seal once round, two springs that pull hard only over the last 25 mm, a prying lever, magnet; about 33 kg with its wall, 11 more than planned. Count with 43 cm² of cracks, 10 only when new: then it holds thick smoke for 26 s, too short. No seal as soft as wished was found, so SAF-14's 22 N for an obstacle gives way at the end (about 60 N). 453 mm of stairs beside the top steps accepted for now. After the holidays: cardboard stairs, seal samples, a mock-up dropped 99 times.
- **Bed door (`reports/gate-3/bed-door.md`):** it shuts at every smoke alarm. Out in time in a bed fire / elsewhere: 90 / 89%, against 95 / 85% for a door that decides by itself. Close call if more than 14 to 19% of fires start in the bed and burn fast. Conditions: two kinds of smoke sensor in the rooms too, holder with its own battery, door sounder, carbon dioxide alarm.
- **SAF-14 forbids a tight bed door** and must be changed first (requirements thread).
- **Kitchen fire with two at the table (`reports/gate-3/kitchen-fire.md`):** 34% out in time by the rear window as drawn; by layout's glass door with fixed steps 89% bent low, 63% upright, 73% if the steps are missing, 58% half asleep, 74% if smoke hangs 0.2 m lower. Past the hob to the front door: withdrawn as advice after review.
- **Before anybody runs:** against a forgotten pan a hob that limits the pan to 250 °C, then the smoke alarm cutting the hob's circuit. Against a fire that starts at once a fast smoke sensor in the rooms (62 of 100 too late without it, 11 with it), then only fireproof things round the hob. An automatic extinguisher comes too late for the people. No hush button that makes a sensor deaf; about 7 false alarms a month are expected, a cure is still open.
- **Still to prove:** all of it. Hand sums, no fire program, no trial. Two separate reviews; the last corrections still need a second review. SAF-10 stays unmet.
- **Next:** cut-off tried on our induction hob by a laboratory; escape trials in the dark.
- **Files:** also `decisions/DEC-046.md`, `DEC-047.md`, `sim/fire/bed_door.*`, `sim/fire/kitchen_fire.*`, `tests/test_bed_door.py`, `tests/test_kitchen_fire.py`.
## May we sleep here, may we tow (Gate 5, 2026-12-25)

- **Result:** two pages of the home server answer only "No" or "No reason found against it"; a plain yes is ruled out. Today both say No, because the handbook says that anchors, ladders, legs, coupler and the cold night alarm are still to come, and so are a wind meter that wakes people and the two alarm boxes. Tried with lying, old and missing forecasts and without internet, SIMULATED. DEC-054.
- **Files:** `reports/gate-5/may-we.md`, `software/server/may_we.py`, `limits.py`, `tests/test_may_we.py`.
- **New with controls 15a19300 and handbook 68291294:** advice for every new alarm, gas alarms under their new names, wind limits by ground and straps with forecast apart from measured, heat limit, charge at bedtime, wheel hubs, battery gas pipes, slower bends.
- **New with handbook 21d1b37:** 0 °C with both climate units, 5 °C with one, nobody stays under -5 °C; 90% in both battery halves at bedtime; alarm boxes ticked every evening.
- **For everybody who edits the handbook:** the pages read their limits there. Changed numbers cost nothing; changed words in card 4, 8, 10, routine 2 or the quick start's table stop the build. A new line that forbids sleeping or towing keeps them at No until somebody has compared it (`python3 software/server/read_handbook.py --read`).
- **Still to prove:** a trial of the pages with people is still to come; wind, bed temperature and outside power are still missing on the bus; corrections after the review still need a second review.
- **Next:** controls bring the readings; a trial with two people. Still to be copied to Kurt's computer.

## Home server (Gate 5, 2026-12-25)

- **Ready to install, first installation still to come:** `software/server/` holds screens (energy, water, garden, air, alarms, lists, what to do now), automations, history, nightly backup, installer and update helper. DEC-045: a small computer with Debian, model open.
- **SIMULATED with the real Home Assistant 2026.12.3:** killed 12 times at random moments, hung, off, or sending nonsense, it changed nothing in the house. Everything works without internet. A restored backup had accounts, screens and history.
- **Safety stays in the controllers.** The server asks for Home, Energy saver or Winter only, and only with the knob on AUTO.
- **Still to prove:** a real Debian computer, the ready-made container, phones, wall screens, months of running. Corrections after the review were tested, second review still due.
- **Needs from controls:** the knob's place and the readings marked `sensor: true` in `signals.yaml` on the bus; AWAY out of the server's words; an old wish that runs out.
- **Next:** rerun `sim/server/rig.py` when the second version of the controls is merged; then a trial on a spare computer.
- Report: `reports/gate-5/home-server.md`. Tests: `tests/test_server.py`.

## False alarms and extinguishers (Gate 3, 2026-12-25, added to DEC-047)

- **Result:** one false alarm a month is still to be shown. 1 to 4 with the hood running at every cooking, 5 to 8 without. The hood delays the real alarm: 76 instead of 89% out in time bent low, old plan. Going as soon as somebody sees the fire makes up for it.
- **Open:** no alarm found that is meant for vehicles and can also cut the hob; what the hood does on smoke; the new plan's ways out.
- **Still to prove:** all of it. Hand sum, one review with 10 findings, corrections still need a second review.
- **Files:** `reports/gate-3/alarms-and-extinguishers.md`, `sim/fire/alarm_choice.*`, `tests/test_alarm_choice.py`.

## Fire on the roof (Gate 3, 2026-12-25)

- **Result:** still to be solved. Panels of the lowest fire class lie 30 mm above a roof that burns, right over the bed windows and 0.1 m from the skylight. Rare, but nobody would notice it. In a fast bed fire flames may leave the window before both people are down.
- **Proposed, about 7 kg:** heat cable under the panels, collar round the skylight, drip strip. They delay only. The card stays "out by your window".
- **Next:** burn test of a piece of real roof with a real panel, by a laboratory; mounts, electrical and windows threads take their parts.
- **Still to prove:** all of it. Hand sum, one review with 8 findings, corrections still need a second review.
- **Files:** `reports/gate-3/roof-fire.md`, `sim/fire/roof_fire.*`, `tests/test_roof_fire.py`.

## Fires on the second floor plan (Gate 3, 2026-12-25, `reports/gate-3/new-plan-fires.md`)

- **Changed:** kitchen, power bay and bed fires counted on plan af72790. Two seated people, each by the door on their side of a hob fire: 77% (first plan 89). Cook between table and hob: 29%. In a power bay fire the front stool goes to the glass door instead. Three smoke sensors and a heat sensor in the rooms.
- **Decided:** no window behind the hob, hob only with the table folded away, no door assigned to a seat, tins and jars only under the power bay.
- **Still to prove:** all of it, hand sums. Fine fire simulations were skipped by the owner. Non-burning board at the hob, bay end and ceiling is still to be calculated. No steps at the glass door in the plan yet.
- **Next:** a plan whose table stands clear of the hob; burn test; trials in the dark.

## Gas from a battery in the floor (Gate 3, 2026-12-25, draft, no independent review)

- **Pipe settled for now, `reports/gate-3/gas-pipe-decision.md`:** the owner asked for our own answers to the unsent letters, so gas and pipe questions are answered there as working assumptions. One round 80 mm pipe for each MG RS230 at the place of DEC-055: 18 mm of air over the axle tube, 50 between its jacket and the dirty tank, one low point at x 4,450. Heat on the tank still to be calculated. Two cells at once and a whole module are still to be studied. Nobody sleeps aboard with this battery until a fire engineer has judged it. Sums: `sim/fire/pipe_flat.py`, `tests/test_pipe_flat.py`.
- **Result:** still to be shown to let two sleepers out. Only a pipe ending 1.5 m above the roof panels comes near, for one failing cell. Outlets under the floor, at the side, at the rear edge and flush with the roof fail.
- **Decides:** one ASSUMED factor for crosswind; with a 9 second burst neither 100 nor 280 Ah passes (about 167 and 470 ppm against 95); slower release may. A flow simulation of eight runs is described; input files still have to be prepared.
- **New:** a filter in the duct against hydrogen fluoride. One published trial with another cell chemistry; counted as margin only.
- **Still to prove:** all of it. Read by the bed fire thread, whose limits it uses; the separate review was stopped by an automatic filter. A fire engineer decides.
- **Files:** `reports/gate-3/floor-battery-vent.md`, `floor-battery-filter.md`, `floor-battery-duct.md`, `fire-engineer-questions.md`, `fire-engineer-cost.md`, `fire-engineer-letter.md` and `battery-maker-letter.md` (both still UNSENT), `sim/fire/floor_vent.py`, `.txt`, `tests/test_floor_vent.py`.

---

# Where to pick up: open points and next tasks (2026-12-29, at the archive)

**This list counts where an older section above says something else.** The project stops here as a design on paper: nothing is built, bought or tried on a real part. Every number is CALCULATED, SIMULATED, SOURCED or ASSUMED. The house may today neither be towed, slept in, nor started on its battery. The limit of 12,500 lb (5,670 kg) with everything aboard stays, and no rule is loosened to pass a check.

## Rules that stay in force until somebody has shown otherwise

The table is a summary. **Requirements, the owner's handbook and [the list of what people may do](gate-4/physical-tests.md) count,** and they hold more bans than this table.

| Forbidden | Until | Rule or page |
| --- | --- | --- |
| Sleeping aboard, naps too | everything in step 6 of [physical tests](gate-4/physical-tests.md) is done: its real tests, the burn tests, the battery's fire report, the signed reviews. In the raised bed also only once its door shuts by itself and is tried | SAF-01, SAF-10, SAF-14, SAF-40 |
| Towing on a public road | everything in steps 3 and 7 of the same page is done, the plate is legal, the trailer review is signed | SAF-05, SAF-06, SAF-16, SAF-32 |
| Starting a battery half | the battery box proves by itself that its contactor is open, tried with every kind of trip; an electrician has judged the start. The gaps of 60 and 1.5 seconds against SAF-45 are open | DEC-063, DEC-101, SAF-45 |
| The post's cord or the main switch on with ground straps on, and any switching on beyond the handbook's steps | an electrician has said yes | [wiring's answers](gate-3/quick-to-move-wiring.md) |
| Drinking, washing or cooking with tap water | a laboratory finds the water clean and a water specialist agrees; bottled water until then | handbook, [physical tests](gate-4/physical-tests.md) |
| Dirty-tank valves and hoses while the shore plug is in | for good; the plug comes out first | [every day](../handbook/routines/3-every-day.md) |
| Showers | the same, and the dirty tanks' roof vents stand and are tried | SAF-46 |
| Hot water | PT-08, then PT-64: a draw from rest, the heater's drain and every planted fault, always under 46 °C at the tap | SAF-18 |
| Filling a garden loop; loop or dosing water in any house drain | the garden water's own way outdoors is built and tried; the house drains stay forbidden for good | SAF-46, [page](gate-3/garden-water-out.md) |
| Acid aboard | leak tape, its circuit, hoses and boot have passed PT-76, the eye rinse of 15 minutes is shown, PT-09, 29, 32, 68 and the dyed water of PT-31 have passed, and a chemical safety specialist has signed. **Acid in the house on the road is forbidden for good** | SAF-15, SAF-46, DEC-057 |
| Opening a gas valve of the climate units, or running one | every condition of step C5 is met | SAF-25, [page](gate-3/climate-draft12.md) |
| Being aboard at 3 °C or colder, measured or forecast before morning | PT-72, PT-66 and PT-75 have passed | SAF-22, SAF-40 |
| Travelling with the outdoor units on the house | PT-56 and PT-55 have passed | [page](gate-2/shell-rear-units.md) |
| Driving with steps or crates in the aisle | their straps are pulled in a trial | SAF-08 |
| Using the rear steps at all | they are drawn anew beside the outdoor units, built and tried | [page](gate-3/units-inside-width.md) |
| Counting a folding step as a way out | mock-up, load test, wet electric test and SAF-40's trials with people | DEC-097, SAF-40 |
| Towing or sleeping after any fire | an engineer has seen the rails | SAF-45 |
| Building the axle hangers (step R2) | drawing, shaker test PT-58, an axle maker's word | DEC-074 |
| Ordering the rear jacks | the load run of the four legs is judged by an engineer | SAF-16 |
| Using the control program for anything but simulation | its open faults are mended, read and run | [controls](gate-1/controls.md) |

## Tests at the archive: run the whole set first

**The first thing to do for whoever picks this up: `python -m pytest tests -q`, the whole set.** On 2026-12-29 the owner had the long runs stopped, so one run of everything on the final state is still to come here.

| State | What ran | Result |
| --- | --- | --- |
| All branches joined (141786be, house draft 13 in) | 30 of 179 test files, among them control program, wiring, home server, plumbing, floor battery, house and parts drawing, trace table | 1,769 passed, 1 failed: `test_cad_route.py`, one test that fails for a user with root rights |
| Stopped or left out on that state | the other 149 files, among them five of the control program (`night_water`, `ninth`, `version_3`, `warm_trays`, `water_lock`) | They ran on earlier states of the same collection: 1,916 passed, the six of `test_dosing_unit.py` skipped. Later joins and texts are outside those runs |
| After it | texts of this page and the pick-up page, and the drawing's last commit with figures and pictures | their run is still to come |

The report of house draft 13 lists eight open tests of its own older state. On the joined state the climate, rear boxes, outdoor units and trace files of that list pass.

## Next tasks, in this order

1. **Weight.** Likely 5,582 kg, middle 5,669, **1 under the limit, so nothing is to spare;** the margins of 10 and 7% are unmet and half of all draws lie over 5,670. House draft 13 draws the window hardware with 22.8 kg where the list books 15.8; booked in full, the middle would be about 6 over. Compare [its weight table](gate-2/house-draft-v13-weights.csv) with the list first. Take weight out on paper first ([what comes out first](gate-1/gooseneck-weight.md)), then weigh real parts. No belongings come out to pass the check. *Files:* `sim/weight/chosen/`, `params/th01.yaml`.
2. **Fire under the floor.** Draw the rails' fire boards (`rail_fire_boards` in `sim/floor-pack/dec-055.yaml`). With them the floor holds about 6 minutes, 7.5 and 30 are asked. Then the nine tasks at the end of [the battery's page](gate-3/rail-heat-at-the-hangers.md). Four rules wait as proposals in SAF-45 and SAF-49.
3. **Fire in the bed.** Hand sums and simulation disagree: 158 and 114 seconds after the alarm by hand (bed door open, shut), 58 and 48 to 52 in the [coarse simulation](../sim/fire-model/README.md), about 45 needed. **The shorter time counts until somebody has checked.** A second reader, then the fine pair of runs, before anybody relies on the hand sums (SAF-10).
4. **Control program.** Round 9 is in, a simulation. **Its fault run is still to come:** the figures of 306 failures and 14 silent ones among 43,220 cases belong to round 8, and the mends of round 9's last twenty findings are read by their author only. A fresh reader first, then the fault run (`sim/controls/rerun_failed.py`), then one count for each dirty tank, because garden water can still reach one unseen in two ways (deadly gas, SAF-46). Eleven tasks in order: section "Ninth round" of [its page](gate-1/controls.md#ninth-round-calls-for-what-nobody-noticed-the-main-valve-by-wire-the-first-night-hour). A changed server or control file needs the home server's long run again (`sim/server/rig.py`).
5. **House drawing, draft 14.** Draft 13 is the last model; its nine points for the next one stand at the end of [its page](gate-2/house-draft-v13.md#draft-14-the-next-task). Take in: folding steps from `sim/quick-steps/turnover.yaml` with shell's hidden beams, front arms at x 1,274 and 1,822 (`steps_form_e` in `chassis/frame-v1.yaml`), rail boards, garden water's way, both filling converters, strips for the indoor units, bare guard bar. The place at x 4,330 is taken by the overflow pipe; drinking water stays in the truck. Then the clash check and the three-program match. [Faults seen in the web demo](../cad/web-demo/drawing-faults.md) are a second list to look at.
6. **Rear steps.** Handrail and pedestals beside the outdoor units, the first step's grip, a computer model of the side plates. Then the wooden mock-up ([plan](gate-2/quick-steps-parts.md)).
7. **Trailer and towing.** The battery's middle stands at room x 3,090 in the shared numbers and at 3,233 by the towing plan's parts, 14 kg on the hitch: settle it with the drawing. Then the nine next tasks of the [towing page](gate-2/sway-88.md); its last results are read by their author only, and 30 mph on a wet road in a 130 m bend has no room with all house brakes failed. Front legs under full snow (1.4 of the 2 asked), axle maker's drawing, crash run of a crush tube, chains for 110 kN: [its list](gate-4/quick-move-trailer.md#what-comes-next). The stronger front arms and the section on fire boards are read by their author only.
8. **Shell.** A fresh reader for the third drawing of the hidden beams, the trailer's sum for 9.1 kN down on each front arm (a frame half as stiff as ASSUMED puts the front at 1.12 of the limit), then the new places into `interfaces/fixing-points.yaml`: [section 9](gate-3/shell-open-points.md#9-next-tasks-for-whoever-picks-this-up-project-paused-2026-12-29). Panels stay unordered until that list is empty.
9. **Garden water's way.** Hole in the sun wall at x 1,586, z 392, strip for its pipes, relay box in the entrance cupboard (fire says yes or no), flow switch and level contacts, types of all parts, trial with clean water (P-82, P-84): [section 6](gate-4/garden-water-controls.md#6-next-tasks-for-whoever-picks-this-up). Its sensors and relays draw 5.5 W more: about 70 Wh a night on half A, where 43 are to spare, so **the 95% at bedtime would fall short** (hand sum). Resting 3 W of it with the pump brings it to about 30.
10. **Wiring.** Four leg contacts in the START line; tilt alarm and step switch that take salt at -30 °C; bench trial of the 8 A converter; a smoke alarm with a contact for its own sensor; the type of solar controller (one with arc detection is 8.3 kg heavier).
11. **Climate:** makers' papers, leak test, cold test, in the order of [its page](gate-3/climate-next-tasks.md).
12. **Quick departure.** Timed trial. On paper 2:07 on the day, 1:49 with 28 minutes the evening before; the aim was 1½ hours. Six rules carry a proposed new wording, marked OPEN.
13. **Protections without a part.** 53 of 80 have none ([most dangerous first](../safety/missing-parts.md)). 85 of 160 single failures can hurt somebody or stop something needed.
14. **Real tests.** 76 are planned with their order in [physical tests](gate-4/physical-tests.md). None has been started.
15. **Web demo and concept truck.** The truck is on the page, without a maker's name; the house there is still an older draft with stand-ins. Put house draft 13 in: light, doors, plants and walking grid are made anew ([how](../cad/web-demo/README.md)). Truck's own list: [concept truck](gate-2/concept-truck.md).

## What needs the owner or other people

- **Contact with anyone needs the owner's yes:** fire engineer, battery maker, electrician, refrigerant technician, structural engineer, plumber, chemical specialist, RV inspector. Question sheets are ready as drafts in `safety/reviews/`.
- **The weaker wording of SAF-22** needs the owner's own yes (DEC-058).
- **Onshape:** nothing is uploaded before v1.0.0. Before that the owner confirms that the dosing machine is their own work and that nothing was traced from makers' models.
- **Battery gas pages:** they had no independent review.

## How to go on working

- **A short way in** for a new person or agent: [PICK-UP-HERE.md](../PICK-UP-HERE.md).
- **Shared numbers** stand in `params/th01.yaml`, revision 35, and only there. **Decisions** are in `decisions/`, rules in `requirements/`, dangers and failures in `safety/`.
- **Tables are made by scripts:** after a change run `safety/protections.py --write`, `interfaces/coverage.py --write`, `interfaces/first_tests.py --write`, `interfaces/check.py --write`, `requirements/trace.py --write`, `bom/whole_house.py`, `manufacturing/plan.py`, `params/check_params.py`. `python tools/rebuild.py` checks everything, about 80 minutes.
- **One unsteady test:** `test_floor_pack_road.py::test_the_proof_of_the_box_compares_like_with_like` (mesh of the battery's guard) failed once in a whole run on Windows and passed alone right after; its cause is still to be found. `test_cad_route.py::test_release_never_clears_the_read_only_mark_itself` fails for a user with root rights.
- **On Windows** a whole test run writes 19 files under `water/` anew with Windows line endings, content the same: leave them out of the commit.
- **Free numbers:** DEC-102, HZ-78, SAF-52, SYS-020, P-85, FM-P42, FM-C40, FM-W61, FM-K28, PT-77. DEC-085 and 087 are unused; DEC-099 stays unused, a test needs it.
- **Left on branches, outside the main project:** `gate2/shell-v1` (first shell drawing, replaced) and `gate3/controls-2-tests` (tests that fail on purpose on an old program).
