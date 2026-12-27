# ICD-13: the alarm that wakes people on a cold night

2026-12-27, seventh version: nobody stays aboard at 3 °C or colder until the warm trays outdoors have passed their cold test (SAF-22). **DRAFT on paper. No part is chosen, bought or tested; every number not marked otherwise is ASSUMED.** It starts from electrical's shore-loss alarm (`reports/gate-3/electrical-safety.md` section 10, branch `gate1/solar-safety`). Cold rules: climate's repeat review, as passed on by the project lead at 04:00 UTC, provisional; its text was not seen here. Card 4 and SYS-006 are older (**N-27, N-48**). **Where two texts differ, the stricter one governs people.** Sums: `sim/interfaces/cold_night.py`.

**The rule it guards, for every night with a forecast low under 10 °C, called a cold night here:**

- **Until the warm trays under the outdoor units have passed their cold test: nobody, on any supply, when 3 °C (37 °F) or colder is measured or forecast before the next morning.** Their thaw water could freeze on the rear steps ([tray page](../reports/gate-3/tray-fit.md)). This line wins over the ones below. **After the test the trays hold to a real -3 °C in strong wind; this alarm has no wind meter, so -3 °C is then its coldest line on every night,** a forecast low of +2 °C.
- **On shore power** people may sleep down to a forecast low of **0 °C with both climate units, +5 °C with one,** until an air test allows -5 and +2 (SYS-006 and DEC-058 on gate2/no-heater-rules 677c5636; it was -15 and -5), **and only with 90% in both halves of the battery at bedtime.** No electric heater at night on a 30 A post for now.
- **On battery, or with the garden unit alone: nobody.** Later perhaps down to 2 °C with both units and 5 °C with the room unit alone, once lamps, dehumidifier and water heater are locked off at night by wire. Electrical has drawn that lock (second version, waiting, review still due); until it is reviewed and built this line stays.
- **Shore power gone, a half at 80%, a unit stopped, too cold at the bed: get up at once and leave.** Do not wait to see whether the battery lasts.

**In one line:** five watches, two separate chains, one test each evening. **Unless both green lamps at the bed are lit, nobody sleeps there on a cold night.** Smoke, battery gas, refrigerant and carbon monoxide always come first: out at once.

## 1. What wakes people

Each watch is a relay that must be **held in** to keep the sirens quiet. A broken wire, a dead relay or a lost supply sounds them.

| Watch | Sounds when | How it is sensed, without server or network | Still to be settled |
| --- | --- | --- | --- |
| **Shore power gone** | Off for 2 minutes | A relay for each chain, held in by shore power itself, behind the main breaker (electrical's drawing), **and one more behind each half's own feed.** Either half without shore counts as shore power gone | The relays behind the halves are new: half B can lose shore through its own 24 A relay while the main breaker is live, and would run on battery for hours under green lamps |
| **Battery at 80%** | Either half at 80% or less, or its meter dead | A charge meter for each half with its own relay, not the controls' figure; a second relay on low **voltage** later, in case the meter reads too high | Meter still to be chosen. On shore power a half falls to 80% only when its charging has failed, so this watch also finds a half that lost shore by itself. Lithium's voltage hardly changes from full to 40%, so voltage cannot be the first watch |
| **Climate unit stopped,** a lamp for each | Supply gone for 2 minutes, own fault signal, or its air less than 5 K warmer than the room for 20 minutes while asked to heat. Stopped by smoke or another lock, or not asked for 20 minutes with the bed under 18 °C: counts as stopped | Relay on its supply, thermometer in the air it blows out, contact "asked to heat". 20 minutes, because a healthy unit pauses to melt its ice: another maker stops at 15 | Longest pause of our units is unknown; whether an "asked to heat" contact exists |
| **Colder outside than the line** | **3 °C or colder, in both positions of the switch, until the trays' cold test has passed.** The marks for afterwards are set then: at the coldest a real -3 °C with both units, 0 °C with ROOM UNIT ONLY | An outdoor thermometer for each chain, out of sun and exhaust | Place |
| **Too cold at the bed** | 15 °C or less for 20 minutes, or 13 °C at once (climate, review still due) | A thermometer for each chain at pillow height, away from lamp and wall. Dead counts as cold | 16 to 17 °C there is normal near the line, so the 16 °C of card 4 is withdrawn (**N-49**) |

**Two more inputs to the same sirens, not cold watches and never muted by the key of the empty house** (climate, 789397e, 05:33 UTC, provisional):

| Input | Sounds when | How | Still to be settled |
| --- | --- | --- | --- |
| **No air at the bed** | Both bed fans without air for 2 minutes; 10 at the very latest | The airflow contacts themselves, own alarm battery | Who draws it: electrical. A second bed fan is in no parts list seen here |
| **Refrigerant at a climate unit** | The house's own sensor beside each unit trips, or is dead | A relay stops both compressors; the gas fan of 110 L/s at each unit runs all the time anyway, on a supply that saving power never cuts, and its loss of air sounds here too (SAF-25). **No 120 V unit was found that states a sensor of its own** | Still to be chosen, still to be weighed: climate says what it must do, electrical the board, controls the program |

**The bed thermometer is the watch behind the others;** it also finds what nobody thought of. **Is it early enough if both units die at -15 °C outside and no other watch works? Early enough to get up and out; not in every house enough to stay 2 hours.** CALCULATED, two stores of heat as in the house model:

| House | Alarm after both units die | At the pillow then | 20 minutes later | 2 hours later |
| --- | --- | --- | --- | --- |
| As in the house model | 52 min | 14.2 °C | 13.6 °C | 11.7 °C |
| Loses half as much heat again | 38 min | 13.6 °C | 12.5 °C | 9.2 °C |
| The same, and holds half the quick heat | 25 min | 12.9 °C | 11.2 °C | 7.9 °C |
| The same, walls at 15 °C and only 200 W inside | 15 min | 12.8 °C | 9.7 °C | **4.6 °C** |

A thermometer that reads 2 K too warm calls after 118, 68, 45 and 26 minutes. SYS-006 asks for 10 °C during 60 minutes: the last two rows do not hold that. **So at COLD AT THE BED people first dress and go to the warm vehicle, then pack in turns.** Not in the sum: an open window, a stopped bed fan, wind.

**A switch with two positions: BOTH UNITS, ROOM UNIT ONLY.** The second leaves out the garden unit's watch and sets the stricter line. **The new rule needs no further position:** both lines are for shore power, and nothing on the switch can allow a cold night on battery. Only when the lock by wire exists would a position ON BATTERY make sense, and then only if the lock's own contact is part of the green lamp. **Kurt wants to live off the grid, so this is now the next thing to draw:** sums and proposal in [disagreements-to-close.md](disagreements-to-close.md), list C.

**How it fits electrical's night switch** (four positions, no software; their page was not seen here, only the project lead's summary):

| Position of the night switch | On a cold night | What this alarm watches |
| --- | --- | --- |
| Awake | Nobody lies down. No green lamp | All watches; no green lamp can light |
| Sleep, no post | **Forbidden under 10 °C.** No green lamp | All watches, so it sounds: shore power is missing |
| Sleep on post, climate units | Allowed by the rule above, both halves 90% at bedtime | Shore at **both** halves, both climate units or the room unit alone |
| **Falls away: no electric heaters in the design any more** (climate, 05:22 UTC). Was: sleep on post, heaters: 1,000 and 1,250 W, climate units off, half B off the post on purpose | **Forbidden for now:** no electric heater at night on a 30 A post, and nobody has given a lowest outdoor temperature for it. No green lamp | All watches, so **it sounds** within minutes: half B without shore, climate units stopped |

**So for now the alarm does not tell "half B lost shore" from "half B is off on purpose", and it should not.** Both sound. A bypass is a second fault waiting to happen, and today no allowed night needs one. **None is fitted.**

**If the heater position is allowed one day,** each chain needs its own way to know it:

1. **The proof is the switch's own contact, not the open feed.** A feed that has tripped looks just like one that is open on purpose. If only the feed were checked, a contact welded shut would pass the evening test and then hide the real loss at 03:00.
2. **It mutes three watches: half B's shore and both climate units.** Two heater watches take their place. Each mute is proved open by itself in the climate position, in the test and all night; when that proof is lost the siren sounds, not only the lamp goes dark.
3. Half A's shore watch, both battery watches at 80% and the bed thermometer are never muted. Half A lost there means all heat is gone: up and out.
4. The evening test opens half B's real feed, not only its relay. A mute needs power to stay on; a broken wire, or a switch between two positions, means that everything is watched.
5. Bedtime charge: half A 90%, half B 95%.

**Two switches, one rule:** the night switch says what may run, the alarm's own switch says which climate units count. If they do not fit each other, or one stands between positions: all watches on, the stricter line of +5 °C, no green lamp.

**95% for half B would be just enough:** it loses 7 to 13% a night, so 95% ends at 82 to 88%, above the 80% that wakes. If the 13% are meant for a new battery, an aged one with 80% of its charge left loses 16% and ends at 79%: people would be woken shortly before morning, on the safe side but for nothing. Electrical should say which is meant.

**Heaters or climate units, never both.** On a 20 or 15 A outlet only one inverter can be on the post, because it cannot be set under 9.5 A. **So on such an outlet nobody sleeps there on a cold night:** the climate position needs both.

**It arms itself in two ways, either is enough:** the evening test, for 14 hours, and a cold thermostat outdoors at 10 °C or colder, one for each chain; a broken wire arms. No software can switch it off. **Electrical's first version armed only with a shore heater on; its second night switch arms it in both sleeping positions (waiting, review still due, N-47).**

**HOUSE EMPTY,** the key of SAF-22 outside the door, mutes **only the cold sound,** never gas, refrigerant or no-air; lamps and phone message stay. Without it a parked house would sound on every cold night until its alarm batteries are flat. So: it turns only with the door locked from outside; turning it sounds both sirens for 2 minutes before anything changes, and a wired button SOMEBODY INSIDE, at the bed and at the door, cancels the key.

## 2. The green lamps

**NIGHT OK 1 belongs to chain 1, NIGHT OK 2 to chain 2. What lives hang on: a dead or untested chain must not be able to light its lamp, or to keep it lit.** No circuit is drawn yet; these are the conditions for one.

1. **The lamp takes its power through its own chain:** battery, fuse, then the wire to the sirens. Its charger is cut off from the lamp and during the load test, so that a charger cannot hide a dead battery.
2. **A watching current runs through each siren and sounder all night,** and must lie **between a low and a high mark:** too little means a broken wire, too much a short. The contact that switches the siren on is doubled, each one tested by itself.
3. **A latch that needs power to hold lights the lamp.** It sets only at the end of a passed test and falls when any of these is lost: every watch held in; siren currents in range; battery charge, **counted, not guessed from the voltage;** two 14 hour timers in a row; key not turned; switch not moved; **test mode, every skipped waiting time and every mute proved to be off, by a contact of the same relay that made it.** After a fall only a new test sets it.
4. **TEST first drops the latch itself, not the lamp's power,** and a check contact must confirm the drop. A lamp that is lit **before** TEST on a new evening is a fault: nobody sleeps, and nobody takes yesterday's green for tonight's.
5. **Each chain tests itself:** own TEST relay, own sequence, own end timer. The link between the chains is **open** during the test, and tried afterwards by itself; otherwise one chain could sound the other's siren and hide a dead watch.
6. **No green if the monthly test is overdue,** or if the two chains' thermometers differ by more than 2 K.
7. **No software can light or hold either lamp. Dark is the safe word:** a broken lamp, a lamp nobody can see, one lamp only: nobody sleeps. The lamps are where people lie down, readable without glasses.

**What still gives a false green:** a siren that takes its normal current but makes no sound, a siren contact that fails after the test, and a meter or thermometer that drifts between monthly tests in both chains. The other chain covers the first two; nothing covers the third but the watches behind it.

## 3. How it sounds and what it shows

- **Chain 1:** alarm battery, siren 1 in the rooms and a second sounder at the bed. **Chain 2:** the bed alarm's own battery and siren 2 at the bed. **Each chain alone gives 75 dBA at the pillow,** bed door shut and fans running, to be measured. Both work with a flat main battery and without server, network or controllers.
- **The fourth sound of SAF-44, "too hot or too cold, leave now". No fifth sound.** High and low for 3 seconds, **then always 5 seconds of silence,** so that other alarms are heard. An isolated link keeps both chains in step; if it fails, they run on alone.
- **Battery gas, refrigerant and no-air use the same sirens** (electrical) and push the cold sound aside. A listed smoke or carbon monoxide alarm does not mute it: a stuck relay could then silence it for ever.
- **High and low stays,** because SAF-44 gives each danger its own sound and one low tone alone would lose that (05:25 UTC, provisional, controls may object). A low tone, about 520 Hz, is said to wake better than a high one (from memory, to be checked); no siren found makes both. So a trial with sleepers decides whether a low sounder is added at the bed. A shaker under the mattress for anyone who hears badly.
- **Lamps with words at the bed and by the door:** SHORE POWER GONE, BATTERY 80%, ROOM UNIT STOPPED, GARDEN UNIT STOPPED, TOO COLD OUTSIDE, COLD AT THE BED, ALARM FAULT. The first to come blinks. ALARM FAULT sounds too.

## 4. What people do

1. **Smoke, gas or carbon monoxide alarm? Out at once.**
2. **Any other lamp: everybody up, warm clothes, car key, and to the warm vehicle at once,** its engine running only with everybody out of the house, or unhitched and 10 m away (SAF-23). **Then pack in turns,** only while the bed thermometer shows more than 10 °C, and drive to the warm place that was named before the night (SAF-43). Two hours is the most, not a plan.
3. **Nobody lies down again that night** (card 4).

**Is there time?** After shore power fails the battery heats on, until it switches the climate units off at 35% and 25%:

| Outside -15 °C, 1,400 W, CALCULATED | New battery | Aged | Aged, and the house loses half as much heat again |
| --- | --- | --- | --- |
| From 50% to 35%, first unit off | 3.4 h | 2.7 h | 2.1 h |
| From 80% to 35% | 10.2 h | 8.2 h | 6.2 h |

**Do not count on this table: it takes only 500 W for all other machines and a warm battery.** With 1,000 W more, about what lamps, dehumidifier and water heater take when nothing locks them off, a new battery lasts 2.0 hours from 50% and 5.9 hours from 80%. Climate finds much the same: less than 2 hours from half full, about 6 from full. **That is why the marks are 90% at bedtime and 80% to wake,** and my earlier proposal of 60 and 40% is withdrawn. In the last column's house with those machines on, an aged battery still gives 4.0 hours from 80%, against the 2 hours for leaving, **but only if both halves share the load; about 2.0 hours if one half carries it all, which leaves no margin.** Nothing else heats.

## 5. Silencing and coming back

- **Each chain has its own button,** quiet for 10 minutes; lamps stay. A stuck button counts once. Any **new** watch sounds at once.
- **It comes back every 10 minutes until the cause is gone.** After 2 hours the buttons no longer work. The 5 seconds of silence stay.
- **4 hours after the first call the long sound ends, lamps on, and a short call of 3 seconds comes every 10 minutes** until the cause is gone or HOUSE EMPTY is turned. It never falls quite silent over people who lie down late, and it takes about a two-hundredth of the full sound's power, so the batteries keep the gas and no-air alarms alive. A new cause always sounds. No green lamp lights unless the batteries hold one more full alarm.
- **A cause that goes away by itself** ends the sound after 10 quiet minutes. Its lamp blinks until somebody presses "seen"; the green lamps stay dark until the next test.

## 6. Test before every cold night

About 3 minutes, by whoever goes to bed last; tell the others first. When the forecast low is under 10 °C, or nobody knows it.

1. **Read the forecast low. 3 °C or colder, colder than the line, unknown, or no shore power: nobody sleeps there, whatever the lamps show.** The lamps know only the cold of now. Set the switch, let each unit heat until warm air has come.
2. **Lie down at the bed, door as it will be at night, and press TEST.** Both lamps must be dark. Each chain drops **the supply of one relay after the other,** so a welded relay is found, and must sound its own siren; the second sounder at the bed is tried by itself. **The calls come in random order and with random pauses, with two or more silent turns; the person presses once for each call heard.** Missed a call, or pressed in a silent turn: the test fails. That catches people who press by habit. It ends by itself after 5 minutes; a real gas or no-air alarm breaks in at any time.
3. **A green lamp lights** only if all conditions of section 2 hold for that chain, each unit that counts blew warm air within the hour, and each half has 90%, by its meter.
4. **Both green and the forecast not under the line: sleep. One or none: nobody sleeps there on a cold night.**

**Monthly and after every move** (SAF-41): open the main shore breaker and wait for the 2 minutes; switch each unit off and wait the 20; a cold pack on each thermometer; set each meter's mark above the present charge; pull each chain's fuse: **its lamp goes dark and the other sounds;** unplug each siren: the same; loudness at the pillow with each chain alone, and with all other alarms on at once.

**What the evening does not find:** a thermometer that reads too warm, a meter that reads too high, a timer that waits too long. For these there is the second chain or the watch behind, and the monthly test.

## 7. Who does what

| Part | Electrical | Controls | Climate |
| --- | --- | --- | --- |
| Shore watch | Arms it by test **or** cold thermostat, no longer by the heater switch | Reads it, changes nothing | |
| Battery watch | A meter with relay for each half, fed by its own half, contact open when dead; the low-voltage relay | May warn earlier | Confirms what the house takes at the line |
| Unit watch | Relay on each unit's supply, contacts to both chains, the switch | Reads it. Never stops a unit on a cold night to save power without first waking people | Fault contact, "asked to heat", warm-air mark, longest pause |
| Thermometers | Relays; two marks at the bed, 15 °C with 20 minutes and 13 °C at once | Compares them with its own and reports a difference | Places |
| Sirens, lamps, buttons, timers, test, **green lamps** | Everything, in two boxes, **not in any of the six controllers** | One list of sounds (SAF-44) | |
| Evening | | Asks for the test by forecast or falling temperature: "alarm not tested, nobody sleeps". **Never lights a green lamp** | Keeps the lines |
| Phone message | Contact | Sends it if there is a network; nobody counts on it | |
| Empty house | HOUSE EMPTY key, its 2 minutes of warning, SOMEBODY INSIDE | Never counts on the key alone that nobody is inside | |

**Energy:** relays and meters are fed by what they watch, so a flat house costs the alarm batteries only sound and lamps. With 4 hours of sound, the second sounder and the shaker, chain 1 needs 187 Wh of the 197 that 24 Ah hold when aged, chain 2 needs 49 of 49. **Ask for about 30 Ah and 8 Ah.** CALCULATED from electrical's sums and ASSUMED loads. All new parts perhaps 3 to 4 kg.

## 8. One thing broken

| Broken | What happens | Found by |
| --- | --- | --- |
| Wire, coil or supply of a watch | Sirens sound, green lamps dark | At once |
| Relay welded shut | That watch is silent in one chain; the other has its own relay | Evening test |
| Test mode, skipped waiting time or mute sticks on | Lamp of that chain stays dark or goes dark | At once |
| Link between the chains fails | They sound on their own, out of step; ALARM FAULT | At once |
| Siren or its wire shorted | Current above its mark: lamp dark, the other chain sounds | At once |
| Siren's contact will not close | The second contact does | Evening test, each by itself |
| Battery meter reads too high | Silent at 80%; low-voltage relay later, then units stop, then the bed thermometer | Monthly test |
| Warm-air thermometer stuck on warm | Supply and fault contact still tell; else the bed thermometer | Monthly test |
| Bed or outdoor thermometer reads too warm | The other chain's sounds | Monthly test, comparison by controls |
| Waiting timer never ends | That watch is silent in one chain | Monthly test |
| A chain's battery, fuse, siren or siren wire | Its green lamp dark; the other chain sounds, loud enough by itself | At once |
| Green latch stuck | One false green lamp until the next test; its check contact then stops the test | Evening test |
| A 14 hour timer stuck | The second one puts the lamp out | Monthly test |
| Siren takes current but is silent | That chain is mute | Evening test, by ear |
| Button stuck | One chain quiet for 10 minutes once | Evening test |
| Main battery flat | All relays drop, both chains sound | At once |
| One cold thermostat dead or reads warm | The other arms its chain; the test arms both | Monthly test |
| Nobody tests | The cold thermostats arm it; green lamps dark | A person must look |
| Switch on BOTH UNITS with one dead | It sounds, no green lamp | At once |
| Night switch in the wrong position, or its wire broken | No green lamp, or the shore watch sounds | At once |
| Switch or key moved after the test | Both lamps go dark | At once |
| Switch on ROOM UNIT ONLY with both running | Stricter line; garden unit not watched | Evening test |
| HOUSE EMPTY turned while somebody is inside | Both sirens for 2 minutes; SOMEBODY INSIDE cancels. **If nobody wakes: no cold alarm** | The sirens; dark green lamps |

**Still common to both chains:** the meter of each half, the warm-air thermometer and "asked to heat" contact of each unit, the switch, the HOUSE EMPTY key, the link, and the people who must look at two lamps and obey them. The two alarm batteries need separate chargers; electrical charges both from the same two halves, so one voltage peak could reach both.

## 9. What proves it

None run. Every row of section 8, and nights walked through one by one, first in the simulated house, then on a bench: shore power fails at 03:00 at 1 °C; it comes back and fails again; a false smoke alarm stops the units; cold nobody expected; one alarm battery dead; the key turned by mistake. Then loudness, ten normal nights near the line without a false call, and a trial in which sleepers wake and are out in time, a guest or child among them.

## Open points

- **No diesel heater any more** (DEC-058). The key starts no heater. The key now only mutes the cold sound, which makes it less dangerous, not harmless. **After both climate units stop there is no heat at all.**
- **People who are awake:** on battery under 10 °C the thermostat would sound at them all evening, and an alarm that cries at supper gets its fuse pulled. It needs a wired button WE ARE AWAKE: quiet for 2 hours, once an evening, only for shore and battery, only before the evening test, never a green lamp; then it sounds again. Still to be drawn, review still due.
- **Does a battery that rests on shore power stay above 90%?** Electrical expects yes, held by the maker's float voltage; no figure was read, so it is unproven until tested. If not, the lamps stay dark on good nights.
- **Heater position: falls away with the electric heaters** (climate, 05:22 UTC); the switch then needs one sleeping line only, electrical redraws it. Was open: a lowest outdoor temperature, how a heater's failure is noticed while its thermostat switches it on and off, and whether electric heaters may run over sleepers at all. Climate, electrical, fire.
- **N-47** the arming: electrical's second night switch does it (waiting, review still due). **N-48** SYS-006 now has these lines; on battery its alarm mark is 40%. **N-49** 15 °C for 20 minutes or 13 °C at once is climate's judgement, review still due; card 4 still says 16.
- **HOUSE EMPTY** is the most dangerous part. Safety and controls must judge it together with SAF-22: a second person may still be asleep behind a locked door.
- One dead alarm battery sounds "leave now" for a mere fault. A spare battery aboard would spare people a night outside.

## Checks

Four reviews by Claude helpers, 34 findings on this page, all worked in. The first: unusable on battery nights, no watch on the outdoor cold. The second: the empty-house key silenced the alarm and freed the heater. **The third looked only for a green lamp over a dead chain and found six ways on paper:** test mode that stays on, a shorted siren, one chain sounding for the other, pressing by habit, a battery judged by its voltage, a stuck latch. **All six have an answer above, none is drawn.** The fourth review read the stricter rule: the alarm fell silent after 4 hours, and one half could run on battery under green lamps. These last corrections still need a second review, A fifth review read the part about the night switch: a bypass for half B could have hidden a real loss of shore power, so none is fitted now. A person who designs such safety circuits must draw and judge it before anybody relies on it.
