# The garden's side of the interfaces

**Overtaken in part, 25 December 2026:** yearly food totals on this page (such as 629, 620, 409 or 324 g a day) come from the food study's older model, with no loss of leaves. Newest figures: [garden care](../../garden/garden-care.md).

**The harvest figures on this page (629, 562, 409 g/day) are overtaken since 2026-12-25;** see [food-choices.md](../gate-1/food-choices.md). The unit, the water and the loads are not affected.

**Result:** a small **level unit** lets the unchanged dosing machine feed this garden: at most 20 L at a time, one loop at a time, only by day. In 47 simulated cases, 30 of them faults, no loop ran dry without an alarm (SIMULATED, in the machine's own simulator with our program). Everything is still to be built, and no sensor has been tested in nutrient water.

**What is still weak:** every stop needs a person within one to four days, because the loops then run dry. The most acid that can go in is one litre, all that is in the bottle; that would kill the plants of one loop. A small leak, under about 0.5 L an hour, is seen only by the floor sensor. Two faults together can spill about 6 L over the edge of a loop, through its overflow pipe into the floor tray. No safe level of mushroom spores for a home was found.

All weights, watts and prices are ASSUMED unless marked. Hand sums: `garden/loop_loads.py`.

## 1. The level unit (M-04, M-11, M-24)

It plugs into the machine's socket for crop kits and answers as three kits (addresses 40 to 42, SOURCED from its program). The machine is not changed.

| Rule | Why |
| --- | --- |
| Shows one loop with 20 L of room and the others full | One delivery is at most 20 L |
| Changes what it shows only while the machine is idle and 150 s after the last litre | Otherwise the machine sees a loop that did not rise and blocks it |
| Gives the next loop its turn only after the permit has opened and closed again | The waste tank must be read again after each batch |
| At most one delivery a day for each loop (14 hours apart) | A leaking loop must not be refilled without end |
| Passes over a loop that got its turn and no water for 3 hours | One blocked loop must not starve the others |
| Alarm and stop for a loop when its bottom float says dry and its sensor does not | A sensor that reads high would dry the plants out unseen |
| Alarm and stop for a loop when its level falls more than 2 L in 3.5 hours **in the dark, between 22:00 and 06:00** | Leak. By day a thirsty loop looks the same as a leaking one. It starts an hour after the lamps go off, and only at night: 2 hours after the permit ends at 20:00. Without any lamp signal for 26 hours it goes by the permit alone |
| Cuts the feed pump when litres reach a loop whose valve should be shut | Valve stuck open |
| Alarm when a loop with room has waited 2 days, or is low for 4 hours | Forgotten loop |
| One turn is one delivery: when a delivery ends, the loop shows at least what it had plus what arrived | A loop that empties fast must not get a second 20 L |
| A switch "out of use" for each loop | Drained for travel or for scrubbing, without a false alarm. The other loops keep running |
| The reset button counts only when freshly pressed | A jammed button must not hide a fault |
| Keeps its memory through a power cut, with a check number | A restart must not confuse the machine. Damaged memory: alarm, no feeding |

**Protection outside its program:**

- **A valve on each feed hose, shut without power.** Only the loop whose turn it is gets power. The float switch at 42 L sits in the same wire, so a full loop shuts its valve without any program.
- **A second float in each loop, at 9 L.** When it says dry and the sensor does not, the loop stops with an alarm.
- **An overflow pipe from each loop, at 42.5 L, ending in the open above the floor tray,** so that nothing from the waste tank can come back. As wide as the feed hose or wider.
- **A floor sensor strip under the loops,** wired into the same line: water on the floor cuts the pump and all valves without any program, and opens the permit.
- **A contact in the wire of feed pump P-501,** open when the unit is dead or frozen (its own watchdog). Without water the machine cannot mix, so it cannot fall back to feeding by the clock.

**Test every month, by hand:** lift each float, and close each valve against flow. A stuck valve or float shows no fault until a second one comes.

### Where the water goes if something fails

**The 110 L of the relay is not the flood protection.** It would come far too late. These stop it sooner:

| What fails | Most water | Where | What stops it |
| --- | --- | --- | --- |
| Hose before the machine | **What is in the feed tank, at most 25 L,** plus any refill | Floor tray | Floor sensor cuts P-501 and the refill. **The refill valve must hang on the same wire** |
| Hose after the machine | One batch, at most 20 L | Floor tray | The machine stops when more than 1 L plus 3% does not arrive; floor sensor |
| Valve stuck open and sensor reading low | 1.5 L over the edge (SIMULATED) | Overflow pipe, floor tray | Meter sees litres in a shut loop: feed pump cut |
| Float stuck and sensor reading low | 6.3 L over the edge (SIMULATED) | Overflow pipe, floor tray | Level did not rise: loop off |
| Loop itself leaks | What is in it, up to 41 L. **If the floor sensor fails too, one more batch: about 61 L** | Floor tray | Leak alarm the next night above about 0.5 L/h, floor sensor below |

**So the garden floor needs a tray for at least 45 L,** with nothing electrical lower than its rim. Climate plans one with a 35 mm rim. On 2.2 x 2.3 m, 45 L stand 9 mm deep when the house is level (CALCULATED); the size is for layout to confirm.

### If a delivery is refused by mistake

CALCULATED, from the level at which the loop would have been fed:

| | Water lasts | Alarm after | Left after the alarm |
| --- | --- | --- | --- |
| Normal day | 63 h | 40 h | 23 h |
| Hot July day | 44 h | 29 h | 15 h |

**If a sensor sticks high, only the float at 9 L gives the alarm.** Then about 20 hours are left on a normal day and 14 in July (CALCULATED).

Then the wet mats carry leaf crops for about 8 hours more under lamps. The unit opens its alarm contact; the controls must tell the people inside **and by phone when nobody is home**. In July 15 hours is too short for someone far away, so the controls should then switch the lamps off, which saves most of the water.

**Enter 43 L for each loop in the machine, never more than 44.** With 50 L it never feeds.

### Signals with the controls (agreed)

| Signal | Meaning | If the wire breaks |
| --- | --- | --- |
| `feed_permit`, controls to unit | Closed: a new batch may start. May open at any time; the batch in hand is finished | No new batch |
| `alive`, controls to unit | From the hardware watchdog of the water controller. Tells a normal night from dead controls | No new batch, alarm after 10 s |
| `busy`, unit to controls | From the choice of a loop until all is still. When it opens, the controls open the permit for 60 s and read the waste tank | Feeding stops after a batch; the unit alarms after 15 minutes of daytime permit |
| Alarm contact, unit to controls | Closed while healthy | Alarm |
| `lamps_off`, controls to unit | Closed while the garden lamps are off (06:00 to 22:00 on) | Leaks are judged by the end of the permit instead |
| `P-501 limiter`, spare contact of the timer relay to the controls | Closed while the day's 22 minutes are not used up; opens when it cuts, so that a cut does not look like a dead pump | Looks like a cut: the controls keep the permit open and say so |

**One more thing the controls must check:** close the permit only with **at least 23 L in the feed tank**. A 20 L delivery draws about 22.5 L (SIMULATED), and an empty feed tank in a batch stops the machine until a person comes.

### Tests in the machine's simulator

SIMULATED: `garden/level_unit/unit_cases.cpp` with the unit's real program `level_unit.h`, dosing machine 3.11.0, three loops of 43 L.

All 47 cases: largest delivery 20.1 L, no delivery started at night, never two valves opened by the unit at once, most drawn in one day 95 L, no loop dry without an alarm. With one fault the highest loop reached 42.1 of 43 L. A normal batch keeps `busy` closed for 29 minutes at most.

| Case | What happened | Highest loop, L | Deliveries in days | Alarm contact at the end |
| --- | --- | --- | --- | --- |
| Normal, loops nearly empty at the start | Fed normally | 41 | 13 in 10 | Healthy |
| Normal, loops at different levels | Fed normally | 41 | 11 in 10 | Healthy |
| Thirsty July garden, 30 L a day | Fed normally | 41 | 15 in 10 | Healthy |
| Arrival meters 0.02 L wrong | Fed normally | 41 | 13 in 10 | Healthy |
| Permit ends as a delivery starts | Batch finished, next one waits | 41 | 7 in 4 | Healthy |
| Permit ends while mixing | Batch finished, next one waits | 41 | 7 in 4 | Healthy |
| Permit opens for 2 of every 7 minutes, also in batches | Fed normally | 41 | 12 in 10 | Healthy |
| The unit restarts while the machine is idle, 3 s | Fed normally | 41 | 7 in 6 | Healthy |
| Feed water gets harder in one step, machine told to measure it | Fed normally | 41 | 7 in 6 | Healthy |
| Feed water gets much softer in one step, measured twice | Fed normally | 41 | 7 in 6 | Healthy |
| Feed water swings between 0.8 and 1.2 every day, measured once each time | Fed normally | 41 | 12 in 10 | Healthy |
| Lamps on through one night, loop 1 drinks 10 L in it | Fed normally, no false leak | 42 | 12 in 10 | Healthy |
| Drinking with the sun, loop 1 drinks 12 L a day | Fed normally | 41 | 16 in 10 | Healthy |
| Drinking with the sun, loop 1 drinks 15 L a day | Fed normally | 41 | 14 in 10 | Healthy |
| Winter, 6 L a day in all | Fed normally | 41 | 6 in 20 | Healthy |
| Loop 1 drained for travel and switched out of use | The other two fed normally | 41 | 8 in 10 | Healthy |
| July, 30 L a day, and one measurement of new water | Fed normally, 94 L drawn on that day | 41 | 18 in 10 | Healthy |
| Loop 1 leaks a fifth of a litre an hour | **Not seen by the unit.** Refilled as usual; only the floor sensor finds it | 41 | 13 in 10 | Healthy |
| Valve of loop 1 stuck open | **Not seen,** no harm until a second fault; monthly test | 41 | 7 in 6 | Healthy |
| Level sensor of loop 1 lost, machine idle | Loop 1 off, others fed | 38 | 6 in 6 | Alarm |
| Level sensor of loop 1 lost in its delivery | Valve shuts, loop 1 off, others fed | 41 | 4 in 6 | Alarm |
| Level sensor of loop 1 stuck at 10 L, loop really at 30 | Float switch shuts the valve at 42 L; others fed | 42 | 4 in 6 | Alarm |
| The unit dies, machine idle | Pump cut, no feeding | 33 | 0 in 4 | Alarm |
| The unit dies in a delivery | Valve and pump cut, no feeding | 24 | 0 in 4 | Alarm |
| The unit restarts in a delivery, 3 s | Loop 1 off, others fed after 3 h | 41 | 4 in 4 | Alarm |
| The unit is away for 36 s while the machine is idle | Feeding stops after 2 batches | 41 | 2 in 6 | Alarm |
| The machine's state cannot be read | No feeding | 24 | 0 in 4 | Alarm |
| The controls die | No feeding | 24 | 0 in 4 | Alarm |
| Permit contact welded shut | Stops after 3 batches | 26 | 3 in 4 | Alarm |
| Controls frozen with the permit closed, watchdog opens alive | No new batch | 26 | 3 in 4 | Alarm |
| Busy wire broken | One batch a day at most, then waits | 24 | 6 in 6 | Alarm |
| Emergency stop of the feed pump in a delivery | Machine stops, waits for a person | 24 | 0 in 4 | Alarm |
| Arrival meter of loop 1 dead | Machine stops after about 3 L, waits for a person | 24 | 0 in 4 | Alarm |
| Feed water gets harder in one step, not announced | Machine stops, waits for a person | 41 | 3 in 6 | Alarm |
| Feed water gets much softer in one step, measured once | Machine stops, waits for a person | 41 | 4 in 6 | Alarm |
| Feed tank runs dry in a batch | Machine stops, waits for a person | 24 | 0 in 4 | Alarm |
| Lamp signal lost, and loop 1 leaks half a litre an hour | Leak seen all the same; loop 1 off | 41 | 9 in 10 | Alarm |
| Loop 1 loses 30 L in 10 minutes as its turn begins | One batch, no second one; loop 1 off | 41 | 5 in 6 | Alarm |
| Loop 1 leaks 1 L an hour and the reset button is jammed | Leak seen all the same; loop 1 off | 41 | 6 in 6 | Alarm |
| Level sensor of loop 1 stuck at 30 L | Bottom float finds it before the loop is dry; loop 1 off | 41 | 8 in 10 | Alarm |
| Level sensor of loop 1 drifts up 2 L a day | The same, after 9 days | 41 | 16 in 20 | Alarm |
| Level sensor of loop 1 drifts down 2 L a day | Fed too early, then loop 1 off | 42 | 15 in 20 | Alarm |
| Loop 1 leaks 1 L an hour | Leak seen the next night; loop 1 off | 41 | 10 in 10 | Alarm |
| Loop 1 leaks half a litre an hour | Leak seen the next night; loop 1 off | 41 | 9 in 10 | Alarm |
| Valve of loop 1 stuck open and its sensor stuck at 10 L, loop really at 30 | 1.5 L over the edge, then the feed pump is cut | 44 | 0 in 6 | Alarm |
| Float of loop 1 stuck and its sensor stuck at 10 L, loop really at 30 | 6.3 L over the edge, then loop 1 off | 49 | 5 in 6 | Alarm |
| Memory damaged at a restart | No feeding until a person presses reset | 41 | 2 in 6 | Alarm |

### Parts

| Part | Number | kg | W |
| --- | --- | --- | --- |
| Small controller with own watchdog relay, isolated second data port | 1 | 0.3 | 3 |
| Level: dip tube with a dry pressure cell | 3 | 0.5 | 2 |
| Float switches at 42, 9 and 4 L | 9 | 0.5 | 0 |
| Flow switch by heat | 3 | 0.5 | 3 |
| Overflow pipes and floor sensor strip | 3 and 1 | 0.6 | 0.2 |
| Arrival meter | 3 | 0.3 | 0.3 |
| Feed valve, shut without power | 3 | 1.4 | 8, one at a time |
| Probes for pH, salt and temperature | 3 sets | 1.5 | 2 |
| Relays, feed pump limiter, box, cable | | 2.1 | 4 |
| **Together** | | **about 7.5 kg** | **15 W standing, 23 W while feeding, 0.35 kWh/day** |

About 2,100 USD, ASSUMED. About 1,000 of it are the probes, at the list prices in the machine's own cost file (SOURCED, not checked with a seller). Nothing has been ordered. **Without probes the machine still feeds,** but it cannot see a loop that has become too strong or too weak, so a person must measure each loop weekly.

The unit reads "idle" from the machine's screen computer. That needs a cable and a few lines of program there, which do not change the machine. If that signal is lost, feeding stops with an alarm.

## 2. Most acid and nutrient in one day

The machine's pump timer ends **one** run of a pump (160 to 217 s, SOURCED). Its program may start another at once. So nothing outside the program limits a day. Four ways were compared:

| Way | For | Against |
| --- | --- | --- |
| **Fill the acid bottle less** | Free, cannot fail | Limits the total, not the day |
| **Timer relay for feed pump P-501,** 22 minutes a day | Wired, no program | Limits water, and only through it the number of batches |
| Small day bottles | A true daily limit | A person handles acid every day; the machine alarms below 0.4 L |
| Timer relay on the two acid pumps | A true daily limit | Changes the machine, which the owner chose to keep as it is |

**Proposed: the first two together.**

- **The most acid that can go in is what is in the bottle: 1.0 L instead of 4.5.** Normal use is about 0.03 L a day, so 1.0 L lasts about 19 days above the alarm at 0.4 L.
- **All of it in one loop would kill that loop's plants** (23 meq/L, CALCULATED). The machine's outlet check is the barrier against that. Nobody should eat from a loop after a dosing alarm until its water has been changed.
- **The relay is only a backstop.** The level unit allows one delivery a day to each loop, so 67 L on a full day, and 94 L with one measurement of new water (SIMULATED). The relay cuts at 110 L, 22 minutes at 5 L/min. It starts again at midnight. An earlier limit of 14 minutes would have stopped normal feeding.
- One 2 L pack in each stock tank, not a full tank.

**Acid place:** the full bottle and the reserve go into a locked, vented box with a tray, reached from outside, away from the power bay, the bed and anything with chlorine. The place waits for the layout.

## 3. The third mushroom box

| Need | Value |
| --- | --- |
| Size, one batch | 400 x 550 x 800 mm outside: three bags fruiting, four growing in the dark. About 21 kg when full, 10 kg on the road |
| Air, planned | **0.8 L/s of outdoor air for each batch, all day.** Three batches 2.3 L/s |
| Air, lowest | **0.5 L/s a batch: 1.0 L/s for two, 1.5 L/s for three.** Only if the air passes the fruiting bags first and the growing bags after (ASSUMED: those stand far more carbon dioxide) |
| On and off | Only in short cycles, for example 1 minute in every 2 at double the flow. The average counts. Not hours off |
| Temperature | 12 to 21 °C is best, 10 to 25 °C works (SOURCED: GroCycle) |
| Humidity | 80 to 95% (SOURCED: GroCycle) |
| Carbon dioxide | Under 1,000 ppm (SOURCED: GroCycle). Room air with two people is already near that, so the box needs outdoor air |
| Water | About 0.5 L/day of mist a batch, which leaves with the air |
| Power, all three | Fan and filter 5 W all day, mist 20 W for 1 h: 0.14 kWh/day |

**Own air path:** in from outdoors, through a small plate exchanger, box, filter, fan, out to outdoors. It takes no air from the house, so the climate work accepts it beside the diesel heater (on paper, in review). Its conditions are taken over: a frost stop that shuts the flap below 5 °C in the box, a door switch that stops the fan, a filter at the outlet, and the fan released only while the intake flap is open.

**Heat in a Minneapolis January,** with climate's 0.7 kWh/day for each L/s: 0.7 kWh/day for two batches and 1.0 for three at the lowest flow, 1.1 and 1.6 at the planned one, without the exchanger.

| Winter harvest in the darkest cities (November to February, CALCULATED) | Mushrooms keep growing | Bad case: they pause all winter |
| --- | --- | --- |
| Plan, two batches | **408 g/day** | 188, **under the 300** |
| Three batches | 518 g/day | 188, **under the 300** |
| No mushrooms at all | 188, **under the 300** | |

**If the fan stands still,** the air in a closed box passes 1,000 ppm within 2 to 3 minutes. The mushrooms then grow long stems and small caps. How long they stand it is still unknown; we assume up to 2 hours a day without a real loss, and that a whole day costs the mushrooms growing at that time.

**Are spores and moisture near the bed fine for people? Still to be shown. No safe level is known for a home, so mushrooms are an option people can leave out.** The house must work without them.

- Oyster mushroom spores are a known cause of lung inflammation and allergy in mushroom workers. A ripe one can release up to a billion spores a day for each gram (SOURCED: Ficociello and others, 2019, Italian Journal of Mycology 48, 26 to 38). **We found no safe level for a home.** A third batch adds half as much again.
- **Rules if they are grown:** **a spore-free strain** (sold as SPOPPO and ALLERPO; seen in search results, seller and price still to be checked), box closed and under suction, filter before the fan, pick before the caps flatten, dust mask when picking and cleaning, never on the bed deck or in the air that goes to the bed.
- **Anyone with asthma or a mould allergy, or who starts to cough: no mushrooms.** Without them the plan gives **409 g/day over the year instead of 629** (397 in the weakest city from March to October, 188 in the darkest winters), and one crop less than SYS-013 asks.
- Moisture leaves outdoors with the air. If the fan air leaked into the room, carbon dioxide would rise by about 90 ppm.

## 4. The smaller mismatches

| No. | Decision on the garden's side |
| --- | --- |
| **M-10** hardness | **Yes, the unchanged machine takes an announced step, but rarely and at a price.** See below |
| **M-11** delivery | 20 L at most, by the unit; 23 L in the feed tank before a start |
| **M-18** water temperature | **The garden owns it. No chiller.** Water stays above 19 °C everywhere. It is over 24 °C for 44% of the year in Phoenix, 7% in Denver and never in the other three (SIMULATED air). Root rot spreads more easily from about 24 °C. So the garden's cooling is set to 24 °C instead of 27 when the loop water passes 24: the highest water is then 24.4 °C, for 0.4 kWh/day over the year in Phoenix and 1.0 in summer (`garden/loop_water_cooling.csv`). The brief's 22 °C is unmet; air stones run and an alarm comes at 26 °C |
| **M-19** on the road | **One pump: the film shelf pump,** on half B, 5 minutes in every 20, with at most 25 L in that loop. The two tray loops travel drained; damp clay carries them for a day (ASSUMED) |
| **M-24** night | Feeding 8 to 20 h by the permit. A batch begun just before 20 h ends after it. The machine can still stir its stock tanks at night after a refill, and flush 8 L after three days without feeding: refill in the morning |
| **M-25** away | **Accepted: 2 days without a top-up, then 10 L a day.** On a normal day (22.5 L drunk, about 25 L from the feed tank) that is enough with 15 L or more caught. In a very hot July week (30 L drunk, about 34 L from the tank) up to 12 L a day are missing; the loops cover that for about 5 days, then the lamps go to half |
| **M-17** old feed water | Accepted: anything older than 24 h drains. One batch a day covers 20 L; on hot days a second batch needs a refill between |
| **M-16** no chlorine | Accepted. Peroxide away from the acid. Its effect on roots at drinking-water strength is still to be checked |
| **M-13** loads | Table below |

### Harder or softer feed water (M-10)

The machine stops and waits for a person when alkalinity moves by more than 15% plus 0.1 meq/L. It also has its own requests to measure new water (`setup`, `setmeasure`), which its screen computer may send. We tested them, SIMULATED:

| Change | Told to measure | Result |
| --- | --- | --- |
| 1.5 to 2.0 meq/L | No | Stops, waits for a person |
| 1.5 to 2.0 | Once | Feeds on, no alarm |
| 2.0 to 0.5 | Once | **Stops.** Old water in the machine's small tank spoils the measurement |
| 2.0 to 0.5 | Twice | Feeds on, no alarm |
| Between 0.8 and 1.2, every day | Once each time | Feeds on, no alarm |

**Each measurement takes about 27 L of feed water and sends it into the tub, then by the garden's [own way outdoors](garden-water-out.md)** (2026-12-29)**.** That is more than the feed tank holds (25 L) and more than a day's harvest of water. So:

- **Do not measure daily.** Top up between batches so that the share of drinking water stays near one chosen value. With tap water of 3 meq/L and half of it in the mix, the share may drift between about 39 and 61% with no alarm and no measurement (CALCULATED).
- Announce a step only for a real change, such as a new place to fill, on a hookup and with an empty waste tank. Measure twice when the water gets much softer. **In this order:** permit open, machine idle, then the new water, then the measurement. If the water changes during a batch, the machine stops at its outlet check. The controls keep `feed_permit` open until it is done.
- **Never let a program press "accept" on the alarm.** That would hide a real fault in the acid supply.
- **Open, for water:** how to supply 27 L in one go, and whether the share can be kept in the band on days with little caught water.

**Pumps on a low battery:** quarter time is fine **if it means 5 minutes in every 20, not one hour in four**, and only for film crops on wet mats. On a wet mat they live about 8 hours under full lamps and about a day in the dark; in a bare channel under 2 hours (CALCULATED from ASSUMED mats). Lamps are already off below 35%. **Least they need: 5 minutes an hour, about 36 Wh a day.** That is so little that this one pump should not be shed at 12%.

| Load | W | Start W | Hours a day | Half | Tag |
| --- | --- | --- | --- | --- | --- |
| Dosing machine, average for 6 m² | 16 | 237 | 24 | B | ASSUMED: about 15 W standing, 1 W for pumping; 36 W is SOURCED for 40 m² |
| Its screen computer | 5 | 10 | 24 | B | ASSUMED |
| Film shelf pump, **also on the road** | 18 | 45 | 12 | B | CALCULATED, 12 L/min, 2.2 m up |
| Two tray and vine pumps, each | 10 | 25 | 6 | B | CALCULATED, 3 L/min, 2 m up |
| Air stones, one pump | 6 | 10 | 8 | B | ASSUMED |
| Level unit with loop sensors and probes | 15 | 25 | 24 | B | ASSUMED |
| Feed valve, one at a time | 8 | 8 | 0.5 | B | ASSUMED |
| Mushroom fan and filter | 5 | 10 | 24 | A | ASSUMED |
| Mushroom mist | 20 | 20 | 1 | A | ASSUMED |
| Nutrient water chiller | none | | | | Not used, see M-18 |

Pumps and air together 0.4 kWh/day, all of the table about 1.3.

## 5. The lamps from the parts list

The lamps found give 2.9 µmol/J instead of the 3.2 of DEC-021, and need 120 V. CALCULATED with the same model, the crop mix chosen again for each lamp (`garden/lamp_choice.py`):

| Lamps | Food over the year | Weakest city, March to October | Lamps, kWh/day | More kWh/day for the same light |
| --- | --- | --- | --- | --- |
| 3.2 (plan) | 629 g/day | 617 | 6.6 | 0 |
| 2.9 | 622, **7 less** | 606 | 7.1 | 0.7 |
| 2.9 on 120 V, with 8% inverter loss (ASSUMED) | 615, **14 less** | 597 | 7.5 | 1.3 |

The loss is small because the model takes 0.5 to 0.9 kWh/day more for the lamps, partly from sun that was not used. **If the lamps got no more power at all, the loss would be larger, at most about 38 g/day** (9% of the 409 g that need light). The 450 limit still holds with four moves (498, and 489 on 120 V). So 2.9 is acceptable for food; the 760 W on the inverters is for electrical to judge.

## 6. Winter food without mushrooms

In the darkest winters (Minneapolis and Seattle, November to February) the garden without mushrooms gives 188 g/day: 1 m² of leaf shelves and half a square metre of microgreens. **It takes about 112 g/day more to reach 300.** Hand estimate for 120 g/day, with the yields of `garden/crops.csv` less 10%:

| | A. More lamp light on leaves | B. More microgreens | C. Sprouts, always cooked |
| --- | --- | --- | --- |
| Where | 1.1 m² of the 1.5 m² of shelves that rest in winter | 0.7 m² of the same shelves | Five jars in the kitchen, no light |
| Added weight | 0 | Trays 2 kg and seed about 10 kg for four months (ASSUMED) | About 5 kg: jars, rack and 2.5 kg of dry beans |
| Lamps | **1.5 kWh/day** | 0.7 kWh/day | 0 |
| Drying the air | About 3 L/day more to catch, perhaps 1 kWh/day | About half of that | Little |
| Work | 4 minutes a day | 9 minutes a day | 6 minutes a day, three rinses |
| Water | Caught again | Caught again | 2 to 3 L/day to the grey tank |
| Danger | None new | Little: washed, cut above the seed | **Germs.** Warm wet seed breeds Salmonella, E. coli and Listeria (SOURCED: FDA, Virginia Tech). Never raw, kept apart from other food |

**Recommended: A.** It adds no weight, seed or germs, and the shelves are there. **The garden calendar work has since worked it out month by month: 324 g/day** (221 to 453), for about 2.9 kWh/day more than now, drying included (`garden/spore-free-winter.md`, on its own branch). My estimate comes to about the same: 17 mol of light more is 1.6 kWh, and 3.6 L more vapour takes about 1.2 kWh to dry. It needs all 2.5 m² of leaf trays of this plan and up to 1 m² of one crop. In all, 6.7 kWh/day from outside, 11 in the worst month. A 15 A shore plug carries that (about 460 W on average); six roof panels in December do not. If that power is missing, C bridges the gap for about 5 kg, cooked only. **So the house can reach about 300 g/day in dark winters without mushrooms, on paper, on shore power, with little spare.**

Not solved by this: March to October without mushrooms stays at 397 in the weakest city, under the 450. ASSUMED: 6 g of sprouts for each gram of dry bean (the water content alone would allow about 8).

## 7. Which crop on which loop

Proposal, for the garden calendar to use or change. Ranges SOURCED from [Oklahoma State University's table](https://extension.okstate.edu/fact-sheets/electrical-conductivity-and-ph-guide-for-hydroponics.html); the set points are a compromise, ASSUMED.

| Loop, 43 L each | Crops | Strength (EC), mS/cm | pH | Who gets less than ideal |
| --- | --- | --- | --- | --- |
| **1. Leaf shelves** | Lettuce, chard, kale, spinach, basil, parsley, green onion, radish, beet | **1.6** | **6.0** | Spinach and parsley would like 1.8 or more |
| **2. Sun wall** | Tomato, cucumber, climbing bean, pepper, strawberry | **2.0** | **5.8** | Tomato would like more salt and pH 6.0, pepper less salt, cucumber pH 5.5 |
| **3. Root trays** | Potato, sweet potato | **1.8** | **5.8** | Not in the table; ASSUMED |
| Not on a loop | Pea shoots, radish microgreens | Plain drinking water | | Harvested within two weeks, in their own trays |

**Scrubbing one loop every two weeks fits this design:** switch it out of use just before its refill, about 21 L leave by the garden's own way outdoors, and two deliveries on two days fill it again. **Nothing in the unit or the machine kills germs.** Washing, cooking and tests stay with the hygiene plan.

The crops behind the plan, per city and month: `garden/spare_weight_mix.csv` (made by `garden/crop_mix.py`).

## What is still to be proven

- The dosing machine is still to be built. Its simulator is the only witness here.
- Real sensors: a dip tube can clog, a turbine meter can jam on roots, a probe drifts. The bench test needs all three in used nutrient water for a month.
- The leak check needs dark nights. If the permit stays closed for more than 2 hours by day, for example with a full waste tank, **and** no lamp signal comes, a very thirsty loop can raise a false leak alarm. The same if the lamps stay off by day while the sun shines.
- Overflow pipes, floor sensor and hand tests are not in the simulator. Real plants drink unevenly over the day and loop pumps move water into the channels; the leak limit has to be set again on the real loops.
- Three equal loops of 43 L are an assumption. Above 44 L the machine would never feed a loop that shows 20 L of room; much smaller loops would run nearly dry before their turn. Other sizes need a new run.
- Mats, pumps, mushroom air and spores are hand sums or judgement.

## Proposed values for `params/th01.yaml`

Not applied here. Base is the plan with six roof panels and two batches of mushrooms; the third batch is only an option. These come on top of the list in `reports/gate-1/spare-weight-food.md`.

| Entry | Proposed | Tag |
| --- | --- | --- |
| Food over the year, never moved / four moves | 629 / 562 g/day; without mushrooms 409 | CALCULATED |
| Loops | 3 of 43 L, float switch at 42 L; 25 L in one loop on the road, two drained | ASSUMED |
| Delivery | 20 L at most, draws 22.5 L from the feed tank | SIMULATED |
| Level unit | 7 kg, 9 W standing | ASSUMED |
| Garden loads together, with the dosing machine and mushrooms, without lamps | 1.3 kWh/day | ASSUMED |
| Mushroom air, two batches | 1.6 L/s, lowest 1.0 | CALCULATED |
| Garden cooling when loop water passes 24 °C | 24 °C instead of 27 | SIMULATED |
