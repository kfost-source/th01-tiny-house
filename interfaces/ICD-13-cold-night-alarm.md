# ICD-13: the alarm that wakes people on a cold night

2026-12-25, third version. **DRAFT on paper. No part is chosen, bought or tested; every number not marked otherwise is ASSUMED.** It starts from electrical's shore-loss alarm (`reports/gate-3/electrical-safety.md` section 10, branch `gate1/solar-safety`), two sirens for lost shore power and for 15 °C, and adds what is missing. Cold limits: SYS-006. Sums: `sim/interfaces/cold_night.py`.

**In one line:** five watches, two separate chains with their own batteries, one test each evening. **Unless both green lamps at the bed are lit, nobody sleeps there in frost.**

**Smoke, battery gas, refrigerant and carbon monoxide always come first:** out at once, nobody reads lamps, dresses or packs. No air comes next: open the window.

## 1. What wakes people

Each watch is a relay that must be **held in** to keep the sirens quiet. A broken wire, a dead relay or a lost supply sounds them.

| Watch | Sounds when | How it is sensed, without server or network | Not settled |
| --- | --- | --- | --- |
| **Shore power gone** | Off for 2 minutes | One relay for each chain, held in by shore power itself, behind the main breaker (electrical's drawing) | Half B can lose shore through its own 24 A relay while the main breaker is live; then only the battery watch tells |
| **Battery at 40%** | Either half at 40% or less, or its meter dead | A charge meter for each half with its own relay, not the controls' figure; a second relay on low **voltage** later, in case the meter reads too high | Meter not chosen. Lithium's voltage hardly changes between full and 40%, so voltage cannot be the first watch |
| **Climate unit stopped,** one lamp for each unit | Supply gone for 2 minutes, own fault signal, or no warm air for 20 minutes **while the unit is asked to heat.** Stopped by smoke or another lock, or not asked for 20 minutes while the bed is under 18 °C: counts as stopped | Relay on its supply, thermometer in the air it blows out, contact for "asked to heat". 20 minutes, because a healthy unit pauses to melt its own ice | Climate: longest pause, coolest air of a healthy unit, whether such a contact exists |
| **Colder outside than the line** | At once | An outdoor thermometer for each chain. Its mark follows what still works: -15 °C with both units on shore, -10 on battery, -5 with one unit on shore, 0 with one on battery | Place out of sun and exhaust; how the mark is switched |
| **16 °C at the bed** | At 16 °C or less for 5 minutes | One thermometer for each chain at pillow height, away from lamp and wall. Dead counts as cold | Climate finds 16 to 17 °C there at -20 °C outside in **normal** running with the curtain. Electrical drew 15 (**N-49**) |

**16 °C is the watch behind the others;** it also finds what nobody thought of. The others give time.

**It arms itself in two ways, either is enough:** the evening test, for 14 hours, and a frost thermostat outdoors at 2 °C or colder, **one for each chain;** a broken wire or lost supply arms. No software can switch it off. **Electrical's version arms only when a shore heater is on; by the newest rule people sleep on shore power with the two climate units, so it would stay silent (N-47).**

**A knob TONIGHT with four positions, the four lines of card 4,** one contact for each chain:

| Position | Watches left out | Line | Each half at bedtime |
| --- | --- | --- | --- |
| Shore, both units (it rests here) | none | -15 °C | 50% (proposal, N-48) |
| Battery, both units | shore | -10 °C | 90% |
| Shore, one unit | the unit named on the knob | -5 °C | 50% (proposal) |
| Battery, one unit | shore and that unit | 0 °C | 90% |

- The mark of the outdoor watch follows the knob, and drops to the next lower line when the shore or unit watch **has run out its time,** so a blink of the shore power does not call "too cold".
- After 14 hours a lamp and one short warning tone ask for a new test, never the "leave now" sound. Shore power that comes back changes nothing by itself: a knob on battery is the stricter one.
- After a night call the knob may be set again and the test done without 90%, if both halves had it that evening, it is milder than the line, and the charge lasts above 20% until morning. Not sure: go.

**HOUSE EMPTY,** the key of SAF-22 outside the door, mutes **only the cold sound,** never gas, refrigerant or no-air; lamps and phone message stay. Without it a parked or towed house would sound in every frost until its alarm batteries are flat. **The same key lets the diesel heater start by itself, so a wrong turn with sleepers inside is dangerous twice.** So: turning it sounds both sirens for 2 minutes before anything changes, and a wired button SOMEBODY INSIDE, at the bed and at the door, cancels the key and blocks the heater.

## 2. How it sounds and what it shows

- **Two chains, two boxes.** Chain 1: alarm battery, siren 1 in the rooms **and a second sounder at the bed.** Chain 2: the bed alarm's own battery and siren 2 at the bed. **Each chain alone gives 75 dBA at the pillow,** bed door shut and fans running, to be measured. If one battery dies, the other chain sounds. Both work with a flat main battery and without server, network or controllers.
- A low tone, about 520 Hz, wakes sleepers better than a high one (from memory, to be checked). A shaker under the mattress for anyone who hears badly.
- **It uses the fourth sound of SAF-44, "too hot or too cold, leave now". No fifth sound.** High and low for 3 seconds, **then always 5 seconds of silence,** so that other alarms are heard. An isolated link keeps both chains in step; if it fails, they run on alone.
- **Battery gas, refrigerant and no-air use the same sirens** (electrical) and push the cold sound aside. A listed smoke or carbon monoxide alarm does not mute it: a stuck relay could then silence it for ever.
- **Lamps with words at the bed and by the door:** SHORE POWER GONE, BATTERY 40%, UNIT 1 STOPPED, UNIT 2 STOPPED, TOO COLD OUTSIDE, COLD AT THE BED, ALARM FAULT. The first to come blinks. Beside them an outdoor thermometer that needs no house power.
- **ALARM FAULT sounds too:** a chain's battery low or gone, a siren that draws no current, a timer that does not run, the link lost.

## 3. What people do

1. **Smoke, gas or carbon monoxide alarm? Out at once.**
2. **Everybody up, dressed, warm things and car key in hand. Read the lamps.**
3. **Pack. Everybody and every pet is gone within 2 hours,** to the warmed vehicle or shelter of SAF-43 that was named before the night. The diesel heater may run while all are awake; a person starts it.

**One lamp has an exception. SHORE POWER GONE alone:** milder outside than -10 °C, both units running, each half at 90% or more: turn the knob to battery, do the test, and sleep again when both green lamps are lit.

For all other lamps people may stay only if the cause is found and mended **and** the test lights both green lamps again. Several lamps: go. Not sure: go. This is stricter than SYS-006 for a stopped unit in mild frost and the same as card 4, which says "pack, leave".

**Does 40% last for the two hours? Not shown for every case.** From 40 to 20%, CALCULATED from ASSUMED loads:

| Outside | New battery: both halves, one alone | Aged | Aged, and the house loses half as much heat again |
| --- | --- | --- | --- |
| -10 °C, 1,100 W | 5.5 h, 2.7 h | 4.4 h, 2.2 h | 3.4 h, 1.7 h |
| -15 °C, 1,400 W | 4.5 h, 2.3 h | 3.6 h, 1.8 h | 2.8 h, 1.4 h |

A cold battery gives less and is not in the sum. Whether one half can feed both units is electrical's to say. From 90 to 40% takes about 14 hours at -10 °C with a new battery, so a long winter night can reach 40% with nothing wrong (**N-48**).

**On shore power the battery is the way out, and no rule says how full it must be at bedtime (N-48).** Proposal: each half at 50% or more, or no green lamp.

## 4. Silencing and coming back

- **Each chain has its own button,** quiet for 10 minutes. Lamps stay. A stuck button counts once: it must be let go before it counts again. Any **new** watch sounds at once.
- **It comes back every 10 minutes until the cause is gone.** After 2 hours the buttons no longer work. The 5 seconds of silence stay.
- **4 hours after the first call for a cause its sound stops, lamps on,** so that the batteries keep the gas and no-air alarms alive. A **new** cause always sounds. A passed test starts the count again, and no green lamp lights unless the batteries hold one more full alarm.
- **A cause that goes away by itself** ends the sound after 10 quiet minutes. The lamp blinks until somebody presses "seen", and the green lamps stay dark until the test is done again.

## 5. Test before every cold night

Whoever goes to bed last, about 3 minutes; tell the others first. When the forecast low is 2 °C or less, or nobody knows it.

1. **Read the forecast low. Colder than tonight's line, or unknown: nobody sleeps there, whatever the lamps show.** The lamps know only the cold of now. Then set the knob TONIGHT, and let each unit heat until it has blown warm air. On battery: will more than 20% be left in the morning?
2. **Press TEST and follow the lamps.** One watch after the other loses **the supply of its own relay,** so a welded relay is found. The lamp lights, siren 1 and siren 2 call one after the other for 2 seconds each, and the person presses once for each siren heard. In the test the waiting times are skipped and nothing counts as a real alarm. It ends by itself after 5 minutes; a real gas or no-air alarm breaks in at any time.
3. **Two green lamps, NIGHT OK 1 and NIGHT OK 2,** light only if that chain's siren was heard at every watch, its battery held under load, it is milder than the line, each unit that counts has blown warm air within the hour, and each half has the charge in the knob's row.
4. **Both green and the forecast above the line: sleep. One or none: nobody sleeps in frost.** They go out after 14 hours or at any alarm. A broken lamp is a dark lamp.

**Monthly and after every move** (SAF-41): open the main shore breaker and wait for the 2 minutes; switch each climate unit off and wait the 20; a cold pack on each thermometer, indoors and out; set each meter's mark above the present charge; pull each chain's fuse, the other must sound; loudness at the pillow with each chain alone, and with all other alarms on at once.

**What the evening does not find:** a thermometer that reads too warm, a meter that reads too high, a timer that waits too long. For these there is the second chain or the watch behind, and the monthly test.

## 6. Who does what

| Part | Electrical | Controls | Climate |
| --- | --- | --- | --- |
| Shore watch | Arms it by test **or** frost thermostat, no longer by the heater switch; the knob TONIGHT | Reads it, changes nothing | |
| Battery watch | A meter with relay for each half, fed by its own half, contact open when dead; the low-voltage relay | May warn earlier, at 50% | Confirms what the house takes at each line |
| Unit watch | Relay on each unit's supply, contacts to both chains | Reads it. Never stops a unit on a cold night to save power without first waking people | Fault contact, "asked to heat", warm-air mark, longest pause |
| Outdoor and bed thermometers | Relays, the switched mark, 16 in place of 15 °C | Compares them with its own and reports a difference | Places; whether 16 °C is ever normal near the line, and if so more heat at the bed or another value |
| Sirens, lamps, buttons, timers, test, green lamps | Everything, in two boxes, **not in any of the six controllers** | One list of sounds (SAF-44) | |
| Evening | | Asks for the test by forecast or falling temperature: "alarm not tested, nobody sleeps". **Never lights a green lamp** | Keeps the lines |
| Phone message | Contact | Sends it if there is a network; nobody counts on it | |
| Heat after the alarm | HOUSE EMPTY key, its 2 minutes of warning, SOMEBODY INSIDE | **Diesel heater never by itself with people inside** (SAF-22) | |

**Energy:** relays and meters are fed by what they watch, so a flat house costs the alarm batteries only sound and lamps. With 4 hours of sound, the second sounder and the shaker, chain 1 needs 187 Wh of the 197 that 24 Ah hold when aged, chain 2 needs 49 of 49. **Ask for about 30 Ah and 8 Ah.** CALCULATED from electrical's sums and ASSUMED loads. All new parts perhaps 3 to 4 kg.

## 7. One thing broken

| Broken | What happens | Found by |
| --- | --- | --- |
| Wire, coil or supply of a watch | Sirens sound | At once |
| Relay welded shut | That watch is silent in one chain; the other has its own relay | Evening test |
| Battery meter reads too high | Silent at 40%; low-voltage relay later, then units stop, then 16 °C | Monthly test |
| Warm-air thermometer stuck on warm | Supply and fault contact still tell; else 16 °C | Monthly test |
| Bed or outdoor thermometer reads too warm | The other chain's sounds | Monthly test, comparison by controls |
| Waiting timer never ends | That watch is silent in one chain | Monthly test |
| A chain's battery, fuse or siren | The other chain sounds, loud enough at the pillow by itself | At once |
| Button stuck | One chain quiet for 10 minutes once | Evening test |
| Main battery flat | All relays drop, both chains sound | At once |
| Knob on battery on a shore night | No shore watch; the other watches stay, with a stricter line | The test: 90% is asked |
| Knob on one unit although both run | Stricter line; that unit is not watched | Its lamp |
| One frost thermostat dead or reads warm | The other arms its chain; the test arms both | Monthly test |
| Nobody tests | The frost thermostats arm it; green lamps dark | A person must look |
| HOUSE EMPTY turned while somebody is inside | Both sirens for 2 minutes; SOMEBODY INSIDE cancels. **If nobody wakes: no cold alarm, and the heater may start** | The sirens; dark green lamps |

**Still common to both chains:** the meter of each half, the warm-air thermometer of each unit, and the people who must look at two lamps and obey them.

## 8. What proves it

None run. Each watch with sensor, wire, relay, supply and timer broken in turn; main battery flat; server and network off; loudness; ten normal nights near the line without a false call; a trial in which sleepers wake, choose the right row and are out in time, a guest or child among them. The simulated house can run the first three once the alarm is in it.

## Open points

- **N-47** the arming; **N-48** 40% against SYS-006, which allows 20% by morning, and SAF-22, which wakes at 20 and 50%, and the charge at bedtime on shore power; **N-49** 16 or 15 °C.
- **Until N-48 and N-49 are settled healthy nights may set it off.** SAF-44 forbids that, and people who are woken for nothing stop listening.
- **HOUSE EMPTY** is the most dangerous part. Better: the key can be taken out only with the door locked from outside. Safety and controls must judge it together with SAF-22.
- One dead alarm battery sounds "leave now" for a mere fault. A spare battery aboard would spare people the night outside.
- It has grown: seven lamps, a knob and a key. If the trial shows that sleepers cannot use it, fewer parts and stricter lines are better than more rules.

## Checks

One separate review by a Claude helper of the first version: "not ready", 12 findings, all worked in. The worst: it could not be used on battery nights at all, its last sound could have covered a carbon monoxide alarm, it did not watch the outdoor temperature, and its evening test would have passed a welded relay. A second reviewer walked through eight nights with the second version: "not ready to draw", 8 findings, all worked in. The worst: the empty-house key could silence the cold alarm **and** let the diesel heater start over sleepers; green lamps could light with a forbidden forecast; nights with one unit could never pass. **The third version was not reviewed. Before anything is wired, the logic belongs in the simulated house, with every row of section 7 and those eight nights.**
