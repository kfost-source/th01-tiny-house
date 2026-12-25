# ICD-14: two battery units outside on the house

2026-12-25. **DRAFT on paper, for any place outside on the house. No place is shown from which everybody gets out of a battery fire; this sheet does not change that.** Nothing is drawn, bought, tested or asked of a maker. Example: two EG4 WallMount All Weather, 14.3 kWh, one for each half, named by the project lead. Sources: [manual](https://eg4electronics.com/wp-content/uploads/2024/04/EG4-14.3kWh-PowerPro-WallMount-AW-Manual.pdf) and [sheet](https://eg4electronics.com/wp-content/uploads/2025/09/EG4-WallMount-All-Weather-Battery-Spec-Sheet.pdf), both read through a page reader (SOURCED, not opened by a person); `reports/gate-2/battery-on-board-units.md` (8cb4422); electrical's report. Every other number is ASSUMED.

**◆ marks what waits for the place.** The fire thread's newest ranking puts a notch in each long side behind the wheels first (`battery-on-board.md`, 304446c), one unit a side, so the two fires, cables and guards are separate. It is not decided.

**Five things do not fit yet, most dangerous first:**

1. **Nothing in the maker's papers tells a fault by a plain contact.** The only wired input is an emergency stop labelled "NO", normally open; we read that as: it acts when it closes, so a broken wire is not noticed (**N-53**).
2. **One unit is now a whole half.** Any switch-off by the unit makes that half dark, and in full sun it is the full voltage peak that until now needed three packs to drop out at once (**N-52**).
3. **Frost lock and unit heater can block each other as long as the cold lasts.** Our lock stops charging at 4 °C and frees it at 6. The unit's heater starts at 0 °C and stops at 5 (**N-50**).
4. **Heat: an outside place fails SAF-02 on paper.** That rule allows no cell above 45 °C; outside in Phoenix they reach 46 to 53 (battery thread, SIMULATED). Our lock then stops charging at 40 to 42 °C, just when cooling needs it (**N-51**).
5. **Weight and energy:** 498 to 537 kg complete, by place, against 412 in the weight list, and 28.6 kWh against 30.7 in the shared file (**N-54**).

**And the maker's paper gives no fire test figures** (cells, litres), says nothing on towing, shaking or salt, and wants no direct rain or standing water.

## 1. What one unit is

| | Value | Means for us |
| --- | --- | --- |
| Size, weight | 916 x 566 x 232 mm, 140 kg | Two people cannot lift it; a lift is needed |
| Position | Always upright. Feet carry it, the wall only holds it | A platform on the frame |
| Free space | 152 mm at each side on a wall; the sheet says 76 mm outdoors | Take 152 until the maker explains |
| Voltage | 51.2 V; charge 56.2, float 54; cuts out at 60 and 44.8 | Under electrical's 58.5 V relay |
| Current | 140 A lasting, 200 A for 30 minutes; cuts above 600 A | Our main path is sized for 125 A |
| Inner breaker | Two breakers side by side, 250 A by our reading; electrical (`wall-batteries.md`, a943976) reads one two-pole switch of 125 A. **To be cleared** | Not our cut-off: it is behind a cover |
| Temperature | Charge 0 to 50 °C, gives power -20 to 55 °C. The unit itself stops charge only under -5 and over 70 °C | **Our own locks are needed** (SAF-02) |
| Heater | 224 W at 56 V, on at 0 °C, off at 5 °C | Whether it runs without a charger is not said |
| Fire | Two extinguishing modules inside; "UL 9540A passed" | What they let out, and whether anybody is told, is not said |
| Data | RS485 or CAN; charge accurate to 5% | Software: no safety function hangs on it |
| Protection | IP65 | Not a word on salt. Not a permit for road spray |

## 2. Line by line

| Line | What crosses | Rule | Owner | State |
| --- | --- | --- | --- | --- |
| **Load path** | 140 kg each | Platform on the trailer's frame, two feet a unit. **The house wall carries nothing** | Trailer | ◆ Not calculated |
| **Holding down** | 3 g up and down, 0.8 g forward, 0.5 g sideways, 1.5, one fixing open (SAF-08): **6.2 kN** upward for each unit. The battery thread asks more along the road, 27 kN at 20 g | Cradle and two straps; two separate fixings, each alone enough | Trailer, battery | Not drawn |
| **Shaking** | | Rubber feet; the maker's figure | Battery | **No figure exists** |
| **Crash** | A car from behind or from the side | Guard on both frame rails, free space behind it, fuse and cut-off on the side away from the crash | Trailer | ◆ Placeholder of 40 kg only |
| **Stones, spray, salt** | | Closed plate below and toward the wheels, sides and top open; nothing that can hold gas; rinse after salted roads | Trailer, battery | ◆ Plate not drawn |
| **Rain, sun** | No direct rain, no direct sun | Shade 30 to 50 mm off the unit, open at top and bottom; never a closed hood | Shell | ◆ |
| **Fire wall** | Heat and flame toward the house | Build-up E, 41 mm, 22.6 kg/m²; 42 minutes on paper, SAF-01 asks 30. One steel sheet, **no cable, pipe or screw through it** | Fire, shell | ◆ Size and place |
| **Openings near it** | Gas | No door, window or air inlet within 3 m (SAF-14 for inlets); 0.91 m is the published least for doors and windows, not a safe distance | Layout, fire | ◆ **Not met anywhere yet** |
| **Main cable** | Up to 125 A, 48 V. The maker supplies 2/0 AWG (about 70 mm²) with 250 A quick connectors | Plus and minus together, in closed pipe, out at the unit's side, away from wheels and from any way out. Enters the house where no fire reaches it. **Connectors never parted under current:** cut-off first, a lock on each | Electrical | ◆ Way and length |
| **Fuse** | Short circuit, 7.2 kA counted for the Discover unit; **not known for EG4** | At the unit, before the cable; breaks the full current at 60 V DC | Electrical | Not chosen |
| **Cut-off** | Plus **and** minus of that half | At the unit, held closed by the stop loop, so it opens on a cut wire; a welded contact must show. Chargers stop first, the unit half a second later | Electrical | Not chosen |
| **Red switch** | Stop loop A and B | Reached without coming near the units, also with the rear crushed | Electrical, layout | ◆ |
| **Earth** | Case, M6 screw on top. **A plus wire that touches the case inside the unit sends the short back through this wire, and our fuse in plus never sees it** | Case, platform, guard and fire wall joined to the house's earth bar at 0.1 ohm or less (SAF-09), by a wire of their own, not through straps or rubber, **thick enough for the unit's short-circuit current.** Battery minus meets earth at one place only, inside, by two links with a watch relay (electrical, section 9). Proposal: the current sensor on those links opens that half's cut-off too, plus and minus; today it only stops solar | Electrical; an electrician must judge | Not sized |
| **Frost** | Heat for cells, and the locks | Section 3 | Battery, electrical | **N-50** |
| **Heat** | | Air and shade; no pipe through the fire wall. The liquid loop of the old box falls away | Battery | **N-51** |
| **Service** | A person in front of it | 0.9 m free in front, on the ground, off the road side; unit out without lifting the house; a lift for 140 kg | Battery, layout | ◆ |
| **Water** | Tanks and drains above it | None. A cracked tank drains elsewhere (SAF-35) | Plumbing | ◆ |

## 3. Frost and heat

- **Aim:** cells at 10 °C or more in winter, held by a warmer of **our own** at the case, as in the old box. The unit's own heater is only the last help.
- **The warmer** has a thermostat, a hand-reset cut-out at 43 °C and a heat fuse in line (SAF-02), and a lamp for "tripped". It sits under foam: without these it can cook the unit.
- **The knot (N-50):** at 4 °C our lock stops charging. The unit cools on to 0 °C, its heater, if it runs without a charger at all, brings it to 5 and stops. Our lock waits for 6. **While it stays colder than about 6 °C around the unit, charging does not come back unless our warmer works.** It runs from the direct shore panel, and from the battery above half charge. **Below half charge without shore power there is no cure: open, as in the old box.** Nobody lowers the lock to fit the unit's heater.
- **The lock can also free a frozen core.** Our sensors can only sit on the sealed case, and our warmer heats the case first. The unit itself stops charging only under -5 °C. The old wait of four hours was for packs of 44 kg; 140 kg from -20 to 0 °C take more than 6 hours at 120 W even without losses (CALCULATED). **So: once a sensor has been under 4 °C, no charging until a cold chamber test has set the wait for this unit.** Two sensors of different kinds, away from the warmer, at the coldest spot.
- **Foam:** about 45 mm (battery thread) and 43 W at -20 °C. It is in no fire test, it burns, and left on in summer it brings cells to 57 to 70 °C. **Mineral wool in a metal cover instead, if the weight allows it;** a contact shows "jacket on".
- **Hot lock (N-51):** 40 to 42 °C stays. **SAF-02 with its 45 °C governs,** and an outside place without cooling fails it in Phoenix on paper. The maker's 50 °C does not change that; only requirements could, and not because the place is hot.
- **Under -20 °C the unit gives nothing,** and only from about -10 °C again. Then that half is dark. Its warmer runs on only with shore power.

## 4. Signals

**Every lost signal counts as the dangerous case.** No safety function uses the data line, the server or the network.

| Signal | How | To | The house does | Lost | Owner |
| --- | --- | --- | --- | --- | --- |
| **Overheating at the unit** | Two heat contacts on the case, of different kinds, on the alarm battery | Alarms by wire, controls | Everybody out by the way farthest from the units; all fans off, all charging off; that half's cut-off opens | Counts as fire if the data or that half is lost too. Alone: loud alarm, everybody up; nobody sleeps there until it is mended | Battery; alarms: electrical |
| **Battery gas** | Detectors in the house: at the fresh-air inlet and behind the fire wall, low and high. **Not at the unit:** in the open it sees gas only when the wind is right | The same | "Gas, get out", fans off | **Counts as gas** | Climate |
| **Frost lock, two loops** | Plain thermostats on the case | Electrical | No charging | No charging | Battery, electrical |
| **Hot lock, two loops** | Plain contacts on the case | Electrical | No charging | No charging | Battery, electrical |
| **Charge for the cold night alarm** | **A meter of our own for each half,** shunt inside the house, with a relay for 80% ([ICD-13](ICD-13-cold-night-alarm.md)) | Alarm chains | Wakes people | Counts as low | Electrical |
| Charge, current, coldest and hottest cell, the unit's own alarm | RS485 or CAN, isolated from the frame | Controls | Load steps, message, compares with our meter: more than 10 points apart gives a warning | Charge counts as low | Controls |
| Cut-off open or welded | Auxiliary contact | Electrical, controls | Lamp, message | Counts as welded | Electrical |
| Straps, platform lock, guard | Contacts | Cab, departure check | Not ready to leave | Not ready to leave | Trailer |
| Jacket on | Contact | Controls | Warns above 25 °C forecast | Counts as on | Battery |

**The unit's emergency stop input is a help only,** never the only stop. It switches off **all** units that are linked, and inverters with them. **So the two units' data ports are never linked;** a test shows that one stop leaves the other half on.

**Early alarm:** the heat contacts see the outside of a sealed case. One fast cell can let its gas go before the case is warm. So this alarm may come together with the gas, not before it.

## 5. When something fails

| Fault | House does | People do |
| --- | --- | --- |
| **One unit switches itself off, without a known cause** | That half is dark at once: half of the lamps, one inverter with its climate unit, one fan. **Alarm at the bed too: it may be the first sign of a failing cell.** The other half carries on. The tie is never closed by itself; a hand switch with a key, after the dead half is locked off | **Everybody up and out by the far side. Nobody sleeps there until the cause is known.** Look only by day, from a distance: smell, smoke, heat? |
| The same in full sun | Voltage jumps on that half (N-52). A clamp at about 63 V is electrical's proposal, no product | Nothing |
| Overheating, smoke or gas | Section 4 | Out, away from the units, crosswise to the wind, far away. Never back in before the fire service says so (SAF-45) |
| Both off | Alarms, exit lights and red lamps run on the alarm battery. **Exit lights still hang on the two halves** in the load list; electrical moves them | **Any night: alarm, everybody up. Both fans are dead, so stale air comes within about an hour (SAF-14): out, or windows open while people leave.** Cold night: leave at once |
| Stone, crash, a dent, water inside | Nothing may notice it | **Before every departure and after every knock: look. A dented or wet unit is not charged, and nobody sleeps there.** A damaged cell can burn days later |
| A strap open on the road | Lamp in the cab | Stop, look, do not go under the house |
| Data line dead | Warning | Mend it |

## 6. What proves it

None run.

| Check | Passes if |
| --- | --- |
| Table of single faults: each wire of section 4 broken, shorted, crossed A with B | No fault is silent; no frozen or hot unit is charged |
| Bench: unit switched off at full solar and at full load, 20 times | Voltage stays under the lowest rating on that half |
| Cold chamber, -30 °C, unit with jacket and warmer, flat and half full | Charging comes back by itself after shore power; case and core never differ more than the mark allows |
| Shake test, then crash case by sum, then with a dummy of 140 kg | Fixings hold with one open; guard keeps the free space |
| Earth: case, guard and fire wall to the bar | 0.1 ohm or less, dry and wet |
| Fire test of unit, fire wall and foam together | SAF-01 and SAF-10, judged by a fire engineer |

## Open, and who answers

- **Fire:** the place ◆. Until then nobody draws platform or cables.
- **Maker, only with Kurt's yes:** litres, seconds and hydrogen fluoride; towing and shaking; salt; which contact tells a fault; does the heater run without a charger; what the extinguishing modules let out.
- **Electrical:** N-50, N-52, N-53, fuse and cut-off. **Battery:** N-51, difference between case and cell, jacket. **Trailer:** platform, guard. **Requirements and weight:** N-54. **Guides:** the look before each departure.
- **If another unit is chosen,** section 1 is written anew and points N-50 to N-54 are read again. Sections 2, 4 and 5 stay.

## Checks

One separate review by a Claude helper, 9 findings, worked in. The worst: the frost lock could free a frozen core; a unit that switches itself off at night woke nobody; the hot lock was open to being raised past SAF-02; a short inside the unit passes our fuse. The corrections were not reviewed again.
