# Everything that protects people, and how to find a dead one

**DRAFT for a house that is not built. No test here has been tried, no time measured.** Made from [protections.csv](protections.csv) by `python safety/protections.py --write`; change the CSV, not this page.

**In short:** 57 protections that can fail without anybody noticing. **For 33 of them no part is chosen or designed,** so today nothing could be tested. 26 belong in the monthly round, together about 61 minutes if each takes what we ASSUME. 3 cannot be tested at all, or are not built.

- **Why:** SAF-41 asks for a list with a test, an interval and an end date for each. A smoke alarm chirps when its battery is empty; most of the others say nothing.
- **A monthly round of about an hour will not be done for long** (our judgement). Whatever can test itself or tell when it is dead should: valves and the second fan by a plain weekly timer, contactors by a linked lamp. The rest should shrink to one walk of 15 minutes; that is a goal, not yet a design.
- **First to design:** how the hard-wired relays get their power and where they fall without it (P-53). Many protections hang on them, and no drawing shows it.
- **One round, not many tests:** pressing the smoke alarm's button should also stop the fans and shut the bed door. The alarm's test signal must therefore work the relays too. Not every alarm does that: a condition for choosing one.
- **A test must not take protection away.** Alarms, lights and the bed's air stay on while something else is tested, and every test ends with a look at "all back on automatic" (P-52).
- **A test button is not a full test.** On a smoke or gas alarm it checks horn, battery and electronics, not whether the sensor still smells anything. That is why these parts also have an end date.

Labels: intervals for alarms and ground-fault breakers and the 12 months for the rest are the limits of SAF-41 (ASSUMED there). SOURCED: S1 to S5 below. All other tests, times and intervals are ASSUMED.

## Before every trip

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-48 | **Latches, jacks and READY loop** (SAF-05; SAF-08) | Something open or loose on the road | Open one latch: READY goes dark. Another one each trip | owner, 2 | every trip | none known | **none** | Loop not drawn |
| P-49 | **Breakaway brake and its battery** (SAF-04; SAF-32) | Trailer gets loose | Pull the pin, try to roll; charge lamp | owner, 2 | every trip | Battery date | **none** | Not chosen |

## On every arrival

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-14 | **Tester for the shore power post and the lost-earth cut-off** (SAF-09; FM-P25) | A live house frame from a bad post | Read its lamps before plugging in | owner, 2 | every arrival | not chosen | **none** | Tester and cut-off not chosen; the earth wire itself: an electrician once a year |
| P-29 | **Escape windows, their screens and ladders** (SAF-40; FM-C26) | Way out stuck | Open each, screen shut, hang the ladder | owner, 5 | every arrival, before frost | Ladder: look every 12 months | type known | Only one ladder type found |
| P-50 | **Tie-down anchors and straps** (SAF-17) | House tips in wind | Look, tighten; pull test of each anchor on the spot | owner, 5 | every arrival, before a storm | Straps: look every 12 months, date not known | **none** | No anchor designed in the merged files |
| P-54 | **Vents and shutters shut for the road** (SAF-14; FM-P10) | Vent left shut after the road | Look: vent shows open | owner, 2 | every arrival | none | type known | Indicator on each vent |

## Every month, and after every move

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-01 | **Smoke alarms, linked: room, over the bed, bath, power bay, entrance** (SAF-10; FM-K15) | Fire found late | Press one test button: every one must sound | owner, 2 | month, move; the maker says every week (S1) | 10 years from first power (S1) | type known | Five places chosen; a type for a cold power bay; the model found says it is not made for recreational vehicles (S1) |
| P-02 | **Listed carbon monoxide alarms, two places** (SAF-23; FM-K16) | Heater or engine fumes | Test button | owner, 2 | month, move | Date on the alarm, 10 years at most (S1) | type known | Button tests horn and battery, not the gas sensor. A yearly test with test gas is not described anywhere |
| P-04 | **Carbon dioxide alarm at every bed, own battery** (SAF-14; FM-K14) | Sleeping on in stale air | Breathe on it: the number climbs and it sounds at 2,000 | owner, 2 | month, move | Date on the alarm; not chosen | **none** | The monitor found does not state 75 dBA |
| P-05 | **Stopped-fan alarm and the airflow switch of fan 1** (SAF-14; FM-K24) | No fresh air at night | Hold a card over the bed's air outlet for 1 minute: it sounds and fan 2 starts | owner, 2 | month, move | none known | **none** | Airflow switch on the bed's own fan as well (FM-C30) |
| P-06 | **Fresh-air fan 2, waiting** (SAF-14; FM-C05) | Fan 1 stops | Same test as P-05 | owner, 2 | month | none known | type known | Swap the fans every week by a plain timer, so that a dead one is found |
| P-07 | **'House power is off' sounder, own battery** (SAF-14; FM-K26) | Everything stops while people sleep | Pull its plug: it sounds and shows why | owner, 2 | month, move | Battery date | **none** | Nothing designed |
| P-08 | **First heat alarm, 28 °C, with phone message** (SAF-21; FM-K19) | Heat with nobody there | Test button; message arrives on the phone | owner, 2 | month, move | Battery date | **none** | No unit with test button chosen |
| P-09 | **Second heat alarm, 30 °C, own sensor and battery** (SAF-21; FM-K19) | The first one is dead | Warm its sensor in the hand or with warm water in a bag | owner, 2 | month, move | Battery date | **none** | Not chosen |
| P-10 | **Frost alarm, 4 °C** (SAF-22; FM-C07) | House freezes unseen | Test button; before winter its sensor into ice water in its sleeve | owner, 2 | month, move | Battery date | **none** | Not chosen |
| P-11 | **Refrigerant leak sensor, 'gas, get out'** (SAF-25; FM-C19) | Gas that burns collects | Pull its plug: the house must call it a leak or a fault | owner, 2 | month, move | Maker: over 15 years (S2) | type known | A test of the gas sensing itself: none described. Relay outside the garden |
| P-12 | **Gas detector in the battery box and its fan** (SAF-01; FM-K17) | Battery gas | Test button; fan runs | owner, 2 | month, move | not chosen | **none** | Type, place and test gas not chosen |
| P-13 | **Ground-fault breakers and sockets, 120 V** (SAF-09; FM-P25; FM-P27) | Shock | Test button: power goes off. Then reset | owner, 5 | month, move, after a power cut (S3) | When the test fails | type known | Which ones and where: not listed |
| P-23 | **Surge arresters, sun and shore** (SAF-09; FM-P20) | Lightning | Look at its window: green | owner, 2 | month, after a storm | When the window changes | type known | A type with a window |
| P-25 | **Smoke stop of the fresh-air fans and bed fan** (SAF-14; FM-C28) | Fans feed a fire or draw in smoke | With the smoke alarm test: every fan stops | owner, 2 | month, move | none known | type known | Must act on the test signal too; reset at the house |
| P-26 | **Bed door that shuts itself (proposed)** (SAF-10) | Smoke reaches sleepers | With the smoke alarm test: door shuts fully. Push it open | owner, 2 | month, move | Seals: look every 12 months | **none** | Only a proposal, fire-options.md |
| P-27 | **Extinguisher** (SAF-10; FM-C25) | Small fire grows | Needle in the green, pin and seal there | owner, 2 | month (S4) | 12 years from its date (S4) | example found | Place by the door not drawn |
| P-28 | **Exit lights, two each way** (SYS-006; FM-P21) | Dark way out | Test button; full 90 minutes once a year | owner, 2 | month; year | Battery date | **none** | Not chosen |
| P-30 | **Lock between backup heater and hood or shower fan** (SAF-23; FM-C16; FM-C17) | Fumes drawn in | Heater on, switch the hood on: nothing may happen. Then the shower fan | owner, 5 | month in winter | none known | **none** | Relay not chosen |
| P-31 | **Carbon monoxide relay and second fuel valve of the heater** (SAF-23; FM-C08) | Heater runs on in an alarm | Heater on, alarm's test button: heater stops, lamp shows valve shut | owner, 5 | month in winter, move | none known | **none** | Second valve not designed. The alarm's test must work the relay |
| P-39 | **Main water valve and quick valve behind the pump** (SYS-009; FM-W05) | Flood, damp | Press 'water off', open a tap: it stops within 60 s | owner, 2 | month | none known | type known | Weekly by a plain timer would be better |
| P-45 | **Water traps and vacuum breakers** (SAF-41; SAF-11; FM-W28) | Sewer gas, dirty water sucked back | Look and smell; pour half a litre | owner, 2 | month, after standing empty | none known | type known | Dry type chosen as an example |
| P-46 | **Dose limit and tray of the dosing machine** (SAF-15; FM-W27; FM-W26) | Acid, salt | Built-in safety test; look into the tray | owner, 2 | month | not stated here | **none** | Hardware limit for the day not designed |
| P-47 | **Eye rinse and running water at the bay** (SAF-15; FM-W31) | Acid in the eye | Run it for a moment; date on the bottles | owner, 2 | month | Date on the bottle | type known | 15 minutes that no limit stops |
| P-51 | **Watchdog relays of six controllers** (SYS-006; FM-K10) | Frozen controller keeps its last command | Test at every start; button stops one controller at a time | owner, 2 | month | not chosen | **none** | Not chosen |
| P-52 | **Hand switches on automatic** (SYS-007; FM-K21) | A repair is forgotten | Lamp that says 'something is not on automatic' | owner, 2 | every day at a glance | none | **none** | Lamp not designed |
| P-55 | **Power bay fan and heat alarm** (SAF-21; SYS-006; FM-P10) | Bay overheats | Hand at the outlet; alarm's test button | owner, 2 | month | none known | **none** | Second fan and alarm not designed |

## Every season

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-16 | **Red switch and both battery contactors** (SAF-09; FM-P08) | Power cannot be cut | Press: a lamp at the switch shows both halves dead. Turn back | owner, 5 | each season | Counted switchings; not chosen | type known | Lamp at the switch. **Alarms and lights must stay on during the test** |
| P-17 | **Shore and solar contactors** (SAF-09; FM-P26) | Source stays live | During the P-16 test: lamps for shore and sun go dark | owner, 2 | each season | not chosen | **none** | A linked contact on each |

## Before winter

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-18 | **Frost cut-off for charging, both loops** (SAF-02; FM-P17) | Battery damaged, later fire | Probe in its sleeve into ice water: that loop's lamp goes dark | owner, 2 | before winter | none known | **none** | Second loop not adopted; sleeve and lamps not designed (charge-faults.md) |
| P-21 | **Hand-reset cut-outs of battery, tank and pipe warmers** (SAF-02; FM-P18) | Warmer stuck on | Probe into 45 °C water: it trips | owner, 2 | before winter | none known | **none** | No second cut-out designed |
| P-44 | **Frost drain valves, tank and pipes** (SAF-22; FM-W20) | Pipes burst | Test in ice water, or let them drain once before winter | owner, 2 | before winter | not stated | type known | How to test each type without waiting for frost |

## Before summer

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-56 | **Drinking tank thermometer and alarm, 25 °C** (SAF-12; FM-W23) | Germs in summer | Compare with a second thermometer | owner, 2 | before summer | none known | **none** | Not in the signal list |

## Twice a year

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-37 | **Mixing valves at shower, basin, kitchen** (SAF-18; FM-W15) | Scalding | Thermometer in a cup at the hottest setting, then shut the cold | owner, 5 | 6 months | Not stated by the maker read | type known | Lever on the cold pipe (tap-temperature.md) |
| P-38 | **Hot-water lock (shut until 60 minutes at 60 °C) and its thermometer** (SAF-12; FM-W12) | Germs | Compare with a second thermometer at the tap | owner, 2 | 6 months | none known | **none** | Not designed |

## Once a year

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-03 | **Low-level carbon monoxide meter, 10 ppm for an hour** (SAF-23; FM-C27) | Slow leak the listed alarm ignores | Test gas, or compare with a second meter | professional | 12 months | Date on the meter; not chosen | **none** | No meter chosen |
| P-15 | **Solar earth-fault device** (SAF-09; FM-P15) | Hidden fault to the frame | Test button that makes a small fault | owner, 2 | 12 months | not chosen | **none** | The device needs a test button; none specified |
| P-20 | **Voltage relay and clamps on the 48 V bus** (SAF-02; FM-P19) | Voltage peak breaks parts | Button that puts a small test voltage on the sensing wire | owner, 2 | 12 months | not chosen | **none** | Test button and lamp; no clamp found |
| P-24 | **Main fuses (Class T)** (SAF-09; FM-P08) | Short circuit | Cannot be tested without blowing it | electrician | 12 months: look and torque | After any short | type known | Spare fuses aboard |
| P-32 | **Outlet heat cut-out of the backup heater** (SAF-23; FM-C10) | Hot air outlet starts a fire | Test button, or on the bench | professional | 12 months | not chosen | **none** | Not chosen |
| P-33 | **Two empty-tank probes and their relays** (SAF-34; FM-W13) | Water heater burns dry | Lift one probe wire at a time: heater goes off each time | owner, 2 | 12 months, after draining | none known | **none** | Test switches, so that no wire is touched |
| P-34 | **Relief valve, 4 bar** (SAF-34; FM-W14) | Water system bursts | Lift the lever: water comes, then stops | owner, 2 | 12 months (S5) | Taken out and inspected by a plumber every 2 to 4 years (S5) | type known | Drain that can be seen; hot water: keep away |
| P-35 | **Heat and pressure valve of the water heater** (SAF-34; FM-W11) | Tank bursts | Lift the lever | owner, 2 | 12 months (S5) | Taken out and inspected by a plumber every 2 to 4 years (S5) | type known | Same |
| P-36 | **Heat cut-out of the water heater** (SAF-34; SAF-18; FM-W11) | Water above 85 °C | Test button, if the part has one | owner, 2 | 12 months | Replacement date if it has none | **none** | 80 or 90 °C is not settled |
| P-40 | **Floor strips and pans with sensors, six places** (SYS-009; FM-W09) | Leak not felt | Wet cloth on each: water goes off, it sounds | owner, 5 | 12 months, each season better | none known | type known | Reachable from above |
| P-41 | **Level switches of open drops and waste tank** (SAF-11; FM-W18) | Dirty water reaches drinking water | Lift the float: top-up stops | owner, 2 | 12 months | none known | type known | Reachable float |
| P-42 | **Ultraviolet lamp sensor of the drinking water** (SAF-11; FM-W17) | Lamp dead, sensor says good | Cover the sensor: water shuts. Laboratory test of the water | owner and laboratory, 2 | 12 months | Lamp's hours | type known | Cover not designed |
| P-43 | **Lid switches of the ultraviolet lamps** (SAF-24; FM-W29) | Eyes and skin | Open the lid a little and read the lamp's repeater light. Never look into the lamp | owner, 2 | 12 months | none known | **none** | Repeater lamp; second switch |
| P-53 | **Supply of the hard-wired relays** (SYS-006; FM-K23) | Many protections lost at once | Pull each fuse in turn: every relay must fall to its safe side | professional | 12 months | none | **none** | Never drawn. **Comes before all others** |

## No test possible, or not built

| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-19 | **Battery's own cut-offs** (SAF-02; FM-P17) | Overheating, over-charge | Cannot be tested without harm | nobody | with the pack | Pack's end date; not known | type known | Never count on it alone |
| P-22 | **Heat fuses of the warmers** (SAF-02; FM-P18) | The cut-out fails too | Cannot be tested without using it up | nobody | replaced on its date | Date written on it; years not known | type known | Interval to be asked from the maker |
| P-57 | **Loop shower lock, flow switch and 45 °C cut-out** (SAF-33; SAF-18; FM-W25) | Scald, germs | Leave the heater out until proven | nobody | not built | none | **none** | Module for later |
## Sources

- **S1** [Kidde 30CUA10-V guide](https://manuals.plus/m/c27adb2e5734dbb64f8af252f30f63d8eb8436e6a19fc698991b30a3ae5d3e4d): the maker says **test weekly**, replace ten years after first power, use between 4 and 38 °C, and "not designed for use in a recreational vehicle or boat". So this example does not fit the house, and SAF-41's month is longer than the maker's week.
- **S2** [Sensirion SGD43S-M3-S5](https://cdn.soselectronic.com/productdata/34/5e/0a8dff9c/sgd43s-m3-s5.pdf): over 15 years, watches itself, made for R-32 and R-454B.
- **S3** [CPSC on ground-fault breakers](https://www.cpsc.gov/s3fs-public/099_0.pdf): after installing, at least once a month, and after a power failure.
- **S4** [Minnesota fire marshal on extinguishers](https://dps.mn.gov/divisions/sfm/services/inspections/hotels-and-motels/hotel-fire-extinguishers): look monthly; types that cannot be refilled leave service 12 years after they were made. Written for hotels.
- **S5** [Watts relief valve sheet](https://www.watts.com/dfsmedia/0533dbba17714b1ab581ab07a4cbb521/22372-source): work the lever at least once a year; a licensed plumber takes the valve out and inspects it every 2 to 4 years.

All read through a page reader that summarises.

## What this list does not show

- That a test finds the fault. SAF-41 asks for a trial with one dead protection of each kind; it needs a house.
- That nothing is missing. A test in the repository only checks that every row of the failure table that names a hidden protection is answered here.
- A paper copy for the emergency folder and the reminder in the house are not made yet.
