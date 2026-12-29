# A refrigerant leak at the rear wall: what paper can settle, and what only the gas test can answer

2026-12-28, floor plan 5, main c2ab1f71. Answers the three points the [legal page](legal-page-finish.md) leaves with climate, and the vent question of [plumbing](plumbing-open-points.md). Decision: [DEC-088](../../decisions/DEC-088.md). Design stage: CALCULATED by hand (`sim/moisture/leak_paper.py`) from mostly ASSUMED inputs; trials come next. Sizes in mm.

**SAF-25 stays UNMET, with or without the valves proposed here. With every fan off, nothing on paper brings the gas under a person's face or onto the garden tank's lid below its limit.**

| Question | Answer |
| --- | --- |
| Person under the rooms' unit | **Settled as a rule only:** a service place, unit off, gas fans seen running, short visits. The danger itself stays |
| A better way than the rule | **Shut-off valves outdoors that leave most of the gas there while a unit rests.** After a regular stop pump and lamp then stay at roughly 6 to 12% of what burns in place of 141; after a power cut or an alarm the gain is small. **Settled 2026-12-29: we fit none ourselves** ([section 8](#8-the-shut-off-valves-settled)); a unit that comes with them from its maker is welcome |
| Rear landing | **No flame, smoking or grill within 3 m at least of the outdoor units, landing included; engines 10 m from the house, as SAF-23 says. At a gas alarm the rear door is no way out:** the trays reach over both its sides |
| Order of the gas fans | **Stays as written, provisional,** with a condition: every other alarm is shown to be blind to this gas before a valve is opened. **New: the unit's own fan stops with its compressor** |
| Garden's rear post | Strength and the shared wall plate belong to shell and garden. For the gas only two things count, section 4 |
| Dirty tank's vent against our air intakes | **4.61 and 4.14 m level, 3.05 asked: fits.** The front tank's vent joins it (plumbing) |
| Damp air in Minneapolis | Garden lamps at 80% there: 95.3% of the hours, 95 asked, about 18 g of food a day less |

## 1. A person under the rooms' unit

**Every fan off, share of the burnable limit, average / middle of the stream:**

| Leak | Person's face | Garden tank's lid | Pump and lamp | Floor |
| --- | --- | --- | --- | --- |
| All 0.49 kg in one minute (SAF-25) | 375 / 525% | 429 / 601 (246 / 344 if it leaves through four holes) | 101 / 141 | 31 / 43 |
| 10 kg an hour, the fastest the [product standard](https://www.wko.at/sbg/gewerbe-handwerk/sanitaer-heizung-lueftung/info-nr.-46c-2--iec-60335-2-40-rlv--formeluebersicht--03.12..pdf) expects in one of its sums | 237 / 331 | 283 / 396 | 52 / 73 | 15 / 21 |
| 60 g a minute, the faster rate of a [Japanese trial](https://jsrae.or.jp/committee/binensei/1.6Imamura.pdf) | 139 / 195 | 172 / 240 | 27 / 38 | 8 / 11 |
| 10 g a minute, its slower rate | 48 / 67 | 61 / 85 | 8 / 12 | 2 / 3 |

- **Even a slow leak can burn within an arm's length under a unit.** At the face 4 g a minute already reach 25% on average. **The formula is made for a point far above the place;** the tray's holes are spread over 580 mm, so face and lid lie too near and the pump only one and a half lengths away. Read face and lid as "far over" and the pump's figures as rough.
- **With the rooms' unit's gas fans running and all gas caught** the middle of the stream has 33% in the one-minute leak, 41 with one fan dead, 9 to 17 in the two slower ones. The garden's unit has 41, 56 with one fan dead. **With the unit's own fan on the gas leaves ahead of the tray: 58% on "high", about 78 on "medium", 96 on the slow step** ([garden-dryer.md](garden-dryer.md)). Whether the tray catches the gas is the open question.
- **Breathing limit, found:** [29,000 ppm, 74 g/m³](https://codes.ohio.gov/assets/laws/administrative-code/rules/4101/2/4101$2-11-01_eff_10_15_25.pdf) in Ohio's code table of 2025, a quarter of the burnable limit. Older prints say 19,000 ppm, 49 g/m³; [ASHRAE's addendum of 2022](https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/34_2022_a_20221230.pdf) corrected such figures and seems to hold both. Read through a page reader. **We take the stricter one, 16% of the burnable limit,** until the standard itself is read. So SAF-25 really allows 16%, below its own 25, and the stream under the running fans holds two to three times that in a fast leak. Whoever stands there leaves at once.
- **The product standard is milder than our rule:** up to 1.82 kg of this gas it sets no room size (same table). Ours is 0.49 kg a unit. **This eases nothing:** the standard counts on a unit as sold, over open floor, and ours hangs over a person, a pump and a lamp.

**Ways compared**

| Way | What it gives, every fan off | Costs | |
| --- | --- | --- | --- |
| **Rule: service place, unit off, fans seen running** | nothing; it makes the meeting of person and leak rare | 0 | **counts now** |
| Technician pumps the gas outdoors before long work or repairs there | the same as the next row, for that day | a visit; a known step in [such manuals](https://www.manualslib.com/manual/2277152/Lg-Ls243hlv3.html?page=69) | **before planned repairs under a tight unit.** Leak known or suspected: compressor stays off, the technician takes the gas out with their own machine, because a pump-down can draw air into the pipes |
| **Two valves outdoors that shut without power, compressor empties the indoor side at each stop** | **after a regular stop:** 4 to 10 g left indoors; middle of the stream at pump and lamp 6 to 12%, face 35 to 67, lid 45 to 85. **After a power cut, the red switch or an alarm** the emptying fails: about 200 g may stay, pump 82%, face 361. **While it runs: nothing for a fast leak,** the valves come too late | about 2 kg and $600 for both units (ASSUMED); it changes a listed machine, so only with its maker | **settled: only from the units' maker,** section 8 |
| The same valves without emptying | about 200 g may stay indoors as liquid (ASSUMED): pump 59 / 82%, face 258 / 361 | the same | out |
| Unit in another place | the rear wall is the only one | | out ([gas-leak-fix.md](gas-leak-fix.md)) |
| Smaller charge | pump and lamp bear about 50 g in a minute on average, 30 in the middle; no unit on sale comes near | | out |

- **What the valves change:** a cracked pipe on the road, or while the unit rests after a regular stop, finds a few grams to let out. The units heat or dry many hours, nights included, and then the whole charge is there. The product standard knows such valves and asks that they shut by themselves without power. Gas that leaks past them, the maker's yes and a heat pump that runs both ways are open. The control has to leave the compressor off at a refrigerant alarm: no emptying then.
- **Nobody opens or shuts a service valve but the technician.** Pumping down for too long ruins the compressor, says the same manual.

**Sign at the machine's screen and beside the pump, in both build pages and the handbook:** "GAS UNIT ABOVE YOU. Both climate units off at the panel. Gas sensor quiet. See the gas fans of both turn; one stands still: no work here. Glass door open. No flame. Keep it short. Hiss, smell of oil or alarm: walk out by the front door, touch nothing." The same rules stand in the [weekly routine](../../handbook/routines/4-weekly.md).

## 2. The rear landing

The landing's holders end 5 beside the outdoor units (65 until these moved, [units-inside-width.md](units-inside-width.md)), the plate reaches about to them or under them; the garden pair's screwed joint sits 557 from the door's opening, at a person's head height.

- **At the joint, at head height, calm air:** 0.4 m below it a one-minute leak gives 280% of the burnable limit, 10 kg an hour 164 (rough, too near for the formula). It can burn there.
- **In calm air a one-minute leak at the units gives 63% of the burnable limit on the ground under the lower unit, 31 under the upper one, on average** (middle 1.4 times that, 89 and 44); with 10 kg an hour 32 and 16. Wind thins it: about 3% at 1 m/s if it mixes over half a metre by two (ASSUMED), with richer streaks in it. **In calm air the gas can also gather on the ground:** the whole charge in a layer of 0.1 m at a quarter of the limit reaches about 6.4 m from the house.
- **Rule: at least 3 m around the outdoor units, landing and steps included, stay free of flame, smoking, grill and heater, at all times.** The figure is ASSUMED and unproven until PT-47; the pool above reaches farther. Engines stay 10 m from the house (SAF-23). **At a hiss or an alarm the 40 m of card 6 count.**
- **At a gas alarm the way out is the front door, or a bed window.** Both leak trays reach over the rear doorway, 109 and 123, and leave 528 between them: whoever goes out there passes under one. This fits [card 6](../../handbook/cards/6-refrigerant-leak.md), and the rear door is outside the count of ways out anyway. **A sign on the inside of the glass door, at eye height:** "GAS ALARM: USE THE FRONT DOOR. In bed: the bed window. Touch no switch. Front way blocked: leave here at once, upright, without stopping." **Outside, beside the door:** "Gas units here. No flame, no smoking within 10 ft (3 m). Gas alarm: go 130 ft (40 m) away."
- **The wet steps stay unmet** (5,400 ohm of 24,000). That is work for trailer and wiring. Climate adds one thing: with a dead tray cable melt water can spill there, so that alarm also means "keep off the rear steps".
- Only the test and a technician can say whether gas from an outdoor joint comes in through the open door.

## 3. Order of the gas fans

| What sounds | Gas fans | Why |
| --- | --- | --- |
| Refrigerant alone, warning or alarm | **run on; the unit's own fan stops with its compressor** | they thin the gas: 33% in place of 141 at pump height, if the tray catches it. The unit's own fan would blow it past the tray: 58 to 96% |
| Smoke, battery gas, unknown gas or carbon monoxide, alone | **stop** | together they push 266 L/s from the ceiling to the floor. In 30 s that is 29% of the rooms' air, in 60 s 57%: people would lose the clear air near the floor |
| **Two at once, refrigerant among them** | **stop** | a fire is the likelier and faster killer. **The price is high:** in a fast leak then 141% at the pump, 525 at the face, 601 on the lid, and pump, lamp and machine have power until the fans' air switches open (wiring's lines 442 and 443, delay still to be tried). So people leave at the first sound, whichever it is |
| Dead sensor, dead gas fan | the others run on; compressors, hob and machines stop | as wired |

Looked at: refrigerant always wins (fans would stir a real fire's smoke), and stopping a minute late (costs the clear air just while people leave). Both out. **This is the order wiring and interface sheet already hold; it stays provisional until a fire engineer agrees.**

**Its weak point is a false second alarm.** A burst pipe throws a mist of oil and cold fog, and a smoke alarm may take it for smoke (ASSUMED). Then the fans stop in the very leak they are there for. So, **before a gas valve is opened, a new trial: each smoke, battery gas, unknown gas and carbon monoxide detector is held in the real refrigerant,** by the technician, outdoors, in a small bag, first at 25% of the burnable limit, then richer, mixed with nitrogen so that it has no air to burn with (our sums go over 100%). It stays silent and still answers to its own test gas afterwards; smoke alarms get a puff of oil mist too. One that answers is replaced. No smoke alarm hangs within 2 m of a climate unit (ASSUMED, fire thread decides).

## 4. The garden's rear post

It holds on paper, 1.71 times to yield. What is left is a wall plate for rail B and the rack's bolt, and both rails' ends: shell and garden draw them. For the gas only this counts: the strip above the garden's rear end stays closed round the rail, and the slot at z 612 to 674 keeps 430 cm² free. The post touches neither.

## 5. Tank vents and our air

The hole called "bed air intake" (far wall, now x 90 to 310) is meant to feed the fresh-air exchanger: the flat duct over the stairs starts there ([quiet-air.md](../gate-2/quiet-air.md)). The piece from its end to the exchanger is drawn by interior, with the exchanger's ports ASSUMED; "fresh air intake" would be the better name. The second hole that draws air in is the hood's flap (x 360 to 860).

| Level distance, m | Fresh air intake | Hood's flap | Asked |
| --- | --- | --- | --- |
| Rear tank's vent, 4,376 / 104 (plumbing's newest way) | 4.61 | 4.14 | 3.05: **fits** |
| Our own used air: outlet slot in the sun wall, x 50 to 190 ([interior's newest place](../gate-2/plan-5-places.md), DEC-084) | 2.42 level, **3.105 as a string over the roof** | 3.14 as a string | 3, the exchanger's maker 3.048: **by the string it fits on paper, 57 mm over the maker's** |
| Hood's outlet | 3.62 | 3.07 | 3: fits |

- **Front dirty tank's vent: settled by plumbing** ([plumbing-open-points.md](plumbing-open-points.md)). It joins the rear tank's vent and leaves the roof there. A roof vent of its own would have to stand at x 2,946 or more at the sun side's edge.
- **The string counts, for our own used air.** The 3 m come from the [order sheet](../../manufacturing/order-sheets/06-air.md); SAF-14 now holds a line of its own for them, measured as a string. [ASHRAE 62.1, appendix B](https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/62_1_2022_ag_20240430.pdf) measures from outlet to intake along the shortest "stretched string", nearest point to nearest point. The standard for homes, [62.2, addendum f](https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/62_2_2022_f_20240221.pdf), asks 3 m and names no way of measuring there; its exceptions use the string, one of them 1.5 m between an inlet and an outlet of the same home (SOURCED, both read through a page reader).
- **Tank vents and battery vent stay measured level,** stricter on purpose.
- **Bath window open: the exchanger runs on.** Some used air comes back through the window. Most of it should leave again, because the exchanger draws from the bath (ASSUMED; wind can push it into the rooms). The sleepers' fresh air enters on the other wall. **A pause would take that air away, and a stuck window contact would do it unseen.** Only the higher step for damp (45 L/s) may rest while a window is open. In humid summer weather the window stays shut while the house dries.
- **The alarms' order stays:** smoke, battery gas, unknown gas or carbon monoxide stop the exchanger; at refrigerant alone it runs on. If its fan dies, the spare fan takes over.
- **Where outlet and intake go:** the next part.
- **Battery gas mouth, 1.33 m from the tank vent:** with the fire review. Climate's fans stop at battery gas; both intakes then draw nothing.

### Outlet and intake as slots flush with the walls

The old outlet ended 170 over the bath window, a way out. A duct outdoors, as climate proposed, makes the house too wide for the road. Interior's answer: two slots in the side walls. Climate asked for larger ones, 25 lower, and [shell says yes](shell-open-points.md) (section 4b, branch gate3/shell-open-points, 50e61300): **outlet x 50 to 190, z 1,980 to 2,110 in the sun wall; intake x 90 to 310, z 2,215 to 2,325 in the far wall;** flat duct at the wall z 2,299 to 2,395. `sim/moisture/outlet_slots.py`, all CALCULATED by hand formulas from mostly ASSUMED inputs.

**Climate agrees with the places, provisional, for drawing. String, pressure at 45 L/s and the shorter silencer pass on paper with the ducts interior fitted. SAF-40 stays unmet until the frost trial.**

| Point | Result | |
| --- | --- | --- |
| String | 450 up, 2,420 across, 235 down: **3.105 m** | Ours asks 3.000. The [maker's manual](https://renewaire.com/wp-content/uploads/2025/11/EV_PremiumMAN_300733_001_JUN26.pdf) asks 10 ft, 3.048, from an exhaust outlet and leaves the way of measuring open (read through a page reader). **Passes by 57 mm;** a tape on the finished house decides |
| Pressure, 15 L/s | about 15 Pa in each stream | fits easily |
| **Pressure, 45 L/s, real sizes** ([interior](../gate-2/plan-5-places.md), branch gate2/plan-5-places, 018b0330; `sim/air-exchanger/real_ducts.py`) | **132 Pa used air, 123 fresh,** with 25 of insulation on every side. Largest pieces: 43 the two turns in the sun wall, 28 the 160 x 160 behind the exchanger, 28 the outlet slot, 24 the cold ducts | The maker's table gives 181 Pa outside the box at that flow, clean filters counted in. **Passes, 49 Pa to spare** |
| **Dirty filters** | 35 Pa more if the filters' own loss doubles (ASSUMED; a quarter of the 129 Pa over core and filters is the filter): 167 of 181 Pa | **Passes on paper, 14 Pa left. The bench decides:** with 70 Pa more 43.7 L/s come, with every loss a third higher and 35 more 43.3. The maker asks for new filters every three months; a [finer MERV 13 one](https://renewaire.com/wp-content/uploads/2025/11/EV_PremiumMAN_300733_001_JUN26.pdf) costs flow and stays out |
| Snow at the intake | the slot now reaches 26 over the flat duct's floor, so snow can blow straight in | The rise inside the wall that kept snow down ([under 1 m/s](https://www.csemag.com/articles/using-louvers-to-prevent-snow-intake/), SOURCED for a tall chamber) is nearly gone. **In snowfall the 45 L/s step rests;** the slot's floor slopes outward, screen and slot are looked at daily in snow, and the grille's blades close that upper strip on the straight way (interior draws them; their loss comes out of the 49 Pa) |
| **Noise at the bed, 15 L/s, used-air silencer 840 long** | 23.4 dBA from the exchanger, 23.1 with 1,000 | The used air is a quiet way: 14 dBA at the pillow; the box through the bed wall makes 22. 28.3 are allowed for everything but the garden. **Passes in the good case.** So the shorter one costs 0.3 dB on paper. **Careful case, a silencer that takes off only 15 or 10 dB: 29 to 33, over the 28.3.** The mock-up with the real fan decides |

**Frost beside the outlet, one night at -20 °C, 15 L/s, wind of 1 m/s along the wall all night.** The used air leaves at about 0 °C with 4 g/m³ of water, some 5 kg a day.

| Part, as cold as the outdoors | Distance | Frost in 8 hours |
| --- | --- | --- |
| Bath window's hinges and front edge | 0.31 m | about 0.4 kg/m², a few millimetres of loose frost; 0.7 in weaker wind |
| Bed window on the sun wall, its near edge | 1.15 m | about 0.03; 0.1 in weaker wind |

- **Better than before, still a risk.** Frost gathers for as long as the wind stays: about 1.1 kg/m² at the bath window in 24 hours. The wind blows toward one of the two windows at a time, bath or bed. The bed window on the far wall should stay clear of this air (ASSUMED; wind over the roof is left out of the sum). SAF-40 asks for two ways from each bed.
- **Today the [winter routine](../../handbook/routines/5-winter.md) keeps everybody away at 3 °C or colder, so nobody sleeps beside this frost.** For the time after the cold tests, provisional: at 0 °C or colder both windows on the sun wall are opened fully before bed **and again in the morning.** Damp room air can freeze on a cold seal, so the seals are wiped dry, and an hour later each window is opened a crack once more. Ice comes off hinges, seals and ladders. One that sticks: nobody sleeps there that night.
- **Trial, -20 °C, three days and nights in a row, evening opening included, 15 L/s, then 45 if that step may run in frost:** a fan blows 0.5 to 1 m/s along the wall, first toward the bath window, then toward the bed window, then over the roof. Each morning all three windows open within 10 seconds with 89 N or less (SYS-011), and both ladders work; the power box's lid opens, and the red switch can be reached and pulled. Smoke in wind, windows open, shows how much comes back in.
- **Falling ice.** A piece of 0.2 kg (ASSUMED) has about 4 J at a head bent over the low power box, x 100 to 1,100, where the shore cable plugs in: it hurts and can cut. **The red switch sits round the corner, on the lower front wall at y 30** ([wiring-plans.md](wiring-plans.md)); whoever pulls it stands beside the slot's front end. The box has one hatch, x 205 to 485, with a lid that stands open as a sloping roof with a rim ([wiring-post-and-relays.md](wiring-post-and-relays.md), DEC-091). So **the sill falls from both ends to one drip nose at x 90 to 95,** at most 8 mm proud of the wall: 110 mm ahead of the hatch and about 230 mm behind the red switch's box, whose rear edge is at x -139 (CALCULATED from the drawings; wind can still blow drops further). The box itself begins at x 100, so its end seam has to be tight against drips. Ice on the sill is knocked off from the side with a broom before anybody bends there. If the trial shows icicles, a warm cable of 2 to 4 W goes into the sill (wiring).
- **Condition for the noise:** the 1.2 m of 160 duct between exchanger and the bed-side silencer gets a soft, sound-absorbing lining that air may touch, inside the 25 already counted. A flexible duct of 110 inside would cost about 18 Pa more. **Bare, the pillow gets 32 dBA.** Sound figures: the maker's [sheet of February 2026](https://renewaire.com/wp-content/uploads/2025/09/Res-Sound-Data-0226.pdf), behind hard duct on the used-air side (SOURCED); rooms, walls and the silencer's loss by length ASSUMED. SYS-010, 30 dBA with everything running, stays unmet as before. By day at 45 L/s about 33 dBA at the bed, 37 to 40 in the careful case.
- **What gives way first is the step: 45 L/s stays the aim, 40 or more is accepted on the bench.** 40 L/s needs 104 of 219 Pa, and 170 with every loss a third higher and dirty filters. Hours between 40 and 60% humidity then (SIMULATED, `sim/moisture/damp_step.py`): the same within 0.1 in four cities; **Minneapolis at even garden light 94.8 in place of 95.4, so it misses the 95 asked.** At its plants' real light it stays at 93.1, which misses too, and at 95.4 with lamps at 80% (`garden/drying_no_duct.py` with that step), which passes. 35 L/s would cost Minneapolis 1.6 points at even light: below 40 another exchanger is looked for.
- **Ports: ASSUMED still.** The maker's drawing decides; used and fresh pair may be swapped, says its sheet, and any mounting position is allowed.
- **Interior and CAD:** shell's cuts; grille blades at the intake; soft lining in the duct ahead of the bed-side silencer. The maker's collars take round ducts of 6 or 8 in (152 or 203) and ask for at least 1 m of duct on each. **The way from the bath to the exchanger is short, 0.35 m and the silencer:** the manual's metre is met only with the silencer counted.
- **A separate reader found six points** (red switch looked for in the wrong box, an evening rule that could freeze a window shut, wider ducts without room, and smaller ones); all worked in, read by their author only, and so are the figures for shell's final cuts. **A further reader checked ducts, filters and noise:** bends in the walls left out, a poor filter result kept back, two words too strong; all worked in, read by their author only.

## 6. Damp air in Minneapolis

Run again today (`garden/drying_no_duct.py`, SIMULATED, plants' real light, night limits in): lamps full **93.1%** of the hours in the band, the food page's own reading 93.4; **lamps at 80%: 95.3%,** 95 asked. **Chosen: the garden's lamps get a setting for damp places, 80%, used there.** It costs about 18 g of food a day and no weight. Three tenths of a point are thin: plants that give a quarter more water, a dead unit or silent nights still miss it. A second exchanger with a drain (17.7 kg) has neither place nor weight.

## 7. What only the heavy-gas test can answer

Trials PT-47 (plywood copy) and PT-20 (finished house), before any gas valve is opened:

1. Does the tray catch the gas, with the unit's fan off and on, one gas fan dead, the louvre in heating?
2. What does a person breathe at the machine's screen, and what stands on the garden tank's lid?
3. Does gas get into the boxes over the door, or through the slot into the garden?
4. How strong is it in the rear doorway and on the landing, door open? **New for PT-47.**
5. What is left with every fan off? Our sums say it fails there.

**If the units come with such valves from their maker:** the same test with 10 g let out in a minute, for the unit at rest.

**The garden's new tank stand** (branch gate3/garden-tank-stand, 0f1714e8): **yes, provisional, on the conditions of [climate-draft12.md](climate-draft12.md), section 6.** The lid at 287 under the fan is a little better than 257. The top-up valve (x to 4,511, z to 1,725) stands 5 ahead of the fan's box, 36 to its sun side and 145 under it, the suction line 3 ahead and about 221 under it: both at the stream's edge, so they take little of its air (judged by eye, the air contact of that fan shows it). Kept free: everything under the box between lid and fans, x 4,516 to 4,676, y 80 to 660. The gas test reads at the valve too.

**Which figure counts for that yes: the leak through one place.** A tray that leans, or a crack right over one fan, sends most of the gas to one hole. The four-hole figure holds only for an even share, which nobody has shown.

| One-minute leak, lid of the garden's tank, average / middle | 257 under the fan | 287, the new stand |
| --- | --- | --- |
| **Every fan off, through one place: this one counts** | 429 / 601% | **391 / 547%** |
| Every fan off, shared evenly by four holes: the mild end | 246 / 344 | 215 / 301 |

- **The yes holds at 391 too, for drawing only,** and it rests on the power cut, since either figure is far over what burns: pump P-501, its lamp and top-up valve XV-104 lose power as soon as one gas fan's air is missing (wiring's lines 442, 443, 440, 910), and people leave. On paper only, to be tried. Without the tank the same stream would fall on past the screen and thin to 101 / 141% at the drinking pump, so the tank keeps richer gas at face height.
- **New weak point, with the fans running.** Our 33% under the rooms' unit (41 with one fan dead), and the 47 and 67 with the tank, which build on the garden unit's higher 41 and 56, count on an even share too. If one fan of four gets half the gas its stream has 46% on average, 62 in the middle; **if it gets all of it, 86 and 118: it can burn,** and pump and lamp keep power until the sensor warns, up to a minute, perhaps the whole leak. **The power cut on missing air gives no help here, because every fan turns. The only protection today is that the gas valves stay shut.** The same holds for the garden's unit. From about 60% of the gas at one fan the middle passes 75%, the mark where the tank moves under the stairs; earlier still with the lid's turning back (CALCULATED).
- **So the gas test changes:** the gas is let out over each fan in turn, at the unit's two ends and with the tray leaning 3°, tank in place, besides the even leak. The worst reading counts for the 75%. If the share is uneven, a sheet with holes over the fans that spreads the gas is tried first. Until that test is passed the gas valves stay shut (step C5).

## 8. The shut-off valves, settled

> 2026-12-29. On paper: data sheets read, sums by hand. A separate reader said "not yet" to the first state, seven findings, worked in; those mends are read by their author only.

**Decision: no shut-off valves of our own in the refrigerant pipes. They come only if the units' maker builds them in and lists them. The gas valves stay shut until step C5, SAF-25 stays UNMET.**

| Way | For | Against |
| --- | --- | --- |
| **None of our own (chosen)** | the machine stays as its maker sells it; no new joints, no weight, no current | a resting unit keeps its whole charge |
| Two valves for each unit, outdoors | after a regular stop a few grams stay indoors | the reasons below |
| Four for each unit, two in each pipe against each other | tight in both directions | the same, twice over |
| A unit with its maker's own valves | tested as a whole | none found for one room yet, search was short |

**Why:**

1. **They help only while a unit rests, and the running unit stays unsolved with them.** How long it rests depends on the real unit. The house model gives work in nearly every night hour in Minneapolis and Seattle, but little of it: 3 to 15% of full load on average. A unit whose lowest running power is about 0.3 kW (ASSUMED) would rest 46 to 88% of the night (separate reader's count). **So the valves could help for many hours; that is the price of this decision, below.**
2. **The emptying is the maker's to program.** Without it about 200 g stay indoors, and that is still far over the limit: 59% on average and 82 in the middle at the pump, 258 and 361 at the face (section 1).
3. **The makers' papers point the other way.** Two installation manuals for units with R-454B say to use only the included and specified parts ([one](https://images.thdstatic.com/catalog/pdfImages/1e/1ec9e41e-e110-4157-a4d4-a2b3a972168a.pdf), [two](https://irpsales.com/wp-content/uploads/2025/08/Install-Manual-25-series-R454B-High-Static-Ducted-min.pdf); SOURCED, for other units than ours, read through a page reader).
4. **A heat pump turns its flow round.** Two-way valves for it exist and list R-454B: [Danfoss EVRC](https://assets.danfoss.com/documents/latest/527514/AI249086497583en-001401.pdf), which shuts one direction without power; pointed from outdoors to indoors, two for each unit may do. **Whether they are approved as safety valves is still to be found;** the [approved family](https://assets.danfoss.com/documents/511369/AM500970624963en-010201.pdf) is described as one-way. In the gas pipe EVRC 6 (Kv 0.9 and 0.64, SOURCED) takes about 0.10 and 0.19 bar at full cooling (CALCULATED, 14 g/s, 33 kg/m³), EVRC 15 about 0.01. All read through a page reader.
5. **They need a coil's power while the unit runs:** 10 W each at 120 V, 20 W at DC (SOURCED), so about 20 W for each running unit. The bedtime sum on battery has 5 W to spare.
6. **New joints that shake on the road:** 4 for each unit, 8 with four valves, soldered, outdoors. About 1 kg a unit with two small valves and coils, 2 with the next size or with four (SOURCED weights; pipe and cover ASSUMED on top).

**The price of this decision:** the two moments in which valves would help most are the ones when a person stands under the unit, which our rule allows only with it off, and the road, where the pipes shake. After a regular stop the face would meet 35 to 67% of what burns in place of 525 (middle of the stream, every fan off, one-minute leak). Both are left to the rule, the fans and the technician. Reasons 2, 3 and 6 carry the decision: valves without the maker's own emptying save little, and changing a listed machine by hand can bring the leak it is meant to stop.

**What protects instead, unchanged:** service place with both units off and the gas fans seen running; the technician takes the gas out before repairs; trays with fans, sensor and power cuts, all to be proven in the gas test before any gas valve is opened. **If that test fails, the valves are no way out,** because the running unit fails it too: then the answer is another gas or another place, and the house runs without these units until it is found.

**Found on the way, STOP for buying:** one of those manuals has a gas sensor of its own that stops the compressor and **starts the indoor fan** at a leak (SOURCED). Our rule, card 6 and ICD-07 ask the opposite, because that fan on its slow step brings the stream to 96% of what burns, on "high" to 58 ([garden-dryer.md](garden-dryer.md)). **No unit is bought until its maker has said what its fan does at a leak and on which step.** If it starts, the gas test PT-47 is run with that fan on, too, and must pass; then our rule changes. Nobody defeats a maker's safety function.

**Turns it round:** a one-room unit with R-454B whose maker lists such valves with the emptying.

## 9. For the others

- **Shared numbers, PT-47:** leak over each fan in turn and with the tray leaning (section 7); lid 391% on average at the new stand's height.
- **Shared numbers:** the blind-detector trial of section 3 as a new test; the doorway and landing as places of PT-47; SAF-25's text stays. Lamps' setting for damp places.
- **Guides:** done since: both units off and "gas fans seen running" in the routines, the units' own fans stop in card 6. "Keep off the rear steps" at the tray alarm. Sign on the glass door.
- **Wiring and control program:** the units' own fans stop with their compressors at refrigerant; ICD-07 left that to climate.
- **Layout, interior and CAD:** shell's final cuts, grille at the intake, soft lining ahead of the bed-side silencer (section 5).
- **Order sheet 06:** bench run at 45 L/s with 135 Pa outside the box, clean filters first, then half-loaded ones; 40 L/s or more is accepted.
- **Wiring:** the hatch's lid as a roof (DEC-091); the sill drips at x 90 to 95, clear of hatch and red switch. **Yes to the frost heater's order on a weak post:** its fast step may rest, the everyday step goes on. At which battery level a frost night on a post wakes people: [post-night-alarm.md](post-night-alarm.md), it stays at 80%.
- **Guides:** after the cold tests: both sun-side windows opened evening and morning at 0 °C or colder, seals wiped dry; ice off the sill before anybody bends over the power box.
- **Fire:** order of the fans, places of the smoke alarms.
- **Buying:** a unit with shut-off valves of its maker's own is preferred; none are added (section 8). **Stop: first the maker's word on what the unit's own gas sensor makes its fan do.**
- **Weight:** 0.

## 10. Reader

One fresh separate reader (Claude): "not yet", twelve findings, worked in above. The worst: the reason for stopping the fans claimed that all sparks are off by then; pumping down lacked a stop for a leaking unit; the joint at head height was left out of the landing's sum; "no engine within 3 m" would have allowed one at 4. **These mends are read by their author only.**

A second fresh reader read the points on the exchanger's outlet in section 5: verdict "not yet", seven findings, the worst of them ice at the escape window. All are worked in or named open; these mends are read by their author only.

A third fresh reader checked the lid figures and the uneven share in section 7: figures confirmed by their own sums, six findings on wording and on the power cut, worked in and read by their author only.
