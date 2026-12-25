# Control system, rules for the next version

Written 2026-12-24, for the version after DEC-025's first one. **Nothing here is programmed or tested.** Rules are in order of danger. Most numbers come from other designs that are still in review, so all are settings, not constants. "Fire engineer" means: provisional until one decides.

A rule is done when the logic or the wiring has it, the simulated house can break it, and a test shows both that it works and that it fails when it should.

## 1. Smoke

| # | Rule | Works without controllers | Test |
| --- | --- | --- | --- |
| 1.1 | Two linked smoke alarms, each with its own battery. Relay on 10 to 35 V DC from the alarm battery, so it works in a blackout | yes | House without 120 V, then smoke: both fans stop |
| 1.2 | Either alarm stops both fresh-air fans and the bed fan through two relays in a row, and the room unit | yes | Each relay stuck in turn |
| 1.3 | A supervising relay shows a dead alarm or relay. Dead inside must show, too: health contact or a regular test with a date | yes | Each alarm dead, wire open, wire shorted |
| 1.4 | Fans wait for a person at the house, after the smoke has cleared. Fire engineer | yes | Smoke clears, nobody home |
| 1.5 | The room unit returns by itself after 30 quiet minutes, only with both alarms silent and healthy. Fire engineer | relay | False alarm at 40 °C and at -10 °C |
| 1.6 | One alarm sounds alone for more than 30 minutes and the other is healthy and silent: tell people, let the room unit return, not the fans. Fire engineer | no | One alarm stuck on for 5 days, nobody home |
| 1.7 | Smoke with carbon monoxide: smoke wins, fans off, "everyone leave now". Fire engineer | yes | Both at once, in both orders |

## 1b. Silent failures and late warnings, right after smoke and leaks

| # | Rule | Test |
| --- | --- | --- |
| 1b.1 | A leaking drinking tank is told also when its level wire is broken: a broken level wire is an alarm of its own, and the floor strip under the tank has its own contact to the sounder | Cases 50 to 53 of the present version, whichever sensor is lost |
| 1b.2 | READY needs a person who has read the payload off the truck's door sticker and confirmed that figure for this trip. A figure that never changed or is far too high for a pickup is refused. The hitch load is measured all the same | Wrong payload, both cases; confirmed yesterday only |
| 1b.3 | Cooling lost is told within 5 minutes even when the unit's fault wire is broken or lies: check it against the unit's own current. A broken wire with rooms over 26 °C counts as lost. Now it takes up to 5.4 hours | Wire broken, stuck and lying, on each hot day |

## 2. Carbon monoxide and the diesel heater

| # | Rule | Works without controllers | Test |
| --- | --- | --- | --- |
| 2.1 | Two listed alarms and a low-level meter at the bed. Meter: warning at 9 ppm. At 10 ppm for an hour, or 30 at once, the heater stops and latches, people are woken and leave at once. They read the meter from outdoors before deciding anything | heater stop: yes | 11 ppm for an hour; slow rise to 35 ppm: a listed alarm alone stays silent |
| 2.2 | Any of the three stops the heater and latches. Reset only by a person at the heater, with the meter below 9 ppm | yes | Reset pressed at 20 ppm does nothing |
| 2.3 | Carbon monoxide alone: both fans at full | relay for fan 2 | Climate controller dead |
| 2.4 | Overheating latches. A flame failure gets one retry after 10 minutes, then latches. Message at the first failure | heater | Failure that heals at the retry, and one that never does |
| 2.5 | Guarded outdoor switch cuts the fuel pump by wire | yes | Bench |
| 2.6 | A latch is never lifted to keep the heat on. See 4 | yes | Alarm at -30 °C |

## 3. Refrigerant leak in the garden

| # | Rule | Works without controllers | Test |
| --- | --- | --- | --- |
| 3.1 | The sensor in the unit's box stops that unit's fan within 15 seconds by its own relay | yes | Garden controller dead |
| 3.2 | Garden unit, both parts, and both lamp banks off. No other switching inside the garden, relays outside it | lamps and unit: relay | Lamps on at the time of the leak |
| 3.3 | The doorway fan does not start | yes | Doorway fan running at the time: it must stop |
| 3.4 | Fresh-air fans, bed fan, sensor and its alarm are never cut | yes | Saver, strict, low voltage |
| 3.5 | Sound: "gas, get out". A dead sensor counts as a fault and is told | yes | Wire open |

## 4. No heat in deep frost (HZ-60)

| # | Rule | Test |
| --- | --- | --- |
| 4.1 | Forecast low under -20 °C: nobody sleeps in the house, except on shore power with two heaters tried that evening. Warn the evening before. No forecast in winter: use the falling outdoor temperature and say so | Forecast -19 and -21 °C; no internet |
| 4.2 | Shore power fails in such a night: wake people at once | Failure at 03:00 |
| 4.3 | Diesel and power both out: leave within 2 hours. Diesel out, power on, colder than -20 °C: the same | -30 and -21 °C |
| 4.4 | Diesel out at -20 °C or warmer: people may stay on the climate units while the battery is above 50% | Battery falls through 50% at night |
| 4.5 | Empty house, frost forecast, no shore power: the water is drained before people leave, asked for on the leaving list. If the heater latches while it is empty, a message goes out and the drinking water side drains by itself | Leaving with -5 °C forecast; latch on day 2 of an absence |
| 4.6 | Second cooling in a heat emergency: leave room for a small wet pad fan at the bed on the diesel heater's own battery. It must stop in outdoor smoke. Not built in yet | None yet |

## 5. Alarms people can live with

| # | Rule | Test |
| --- | --- | --- |
| 5.1 | A danger sound holds for 30 minutes once it starts, with a 1 °C band. Now it starts 109 times in five hot days | Five days at 35 °C: a handful of starts |
| 5.2 | After a mild night the 30 minutes start when the mild stage ends | Unit fails at night, warm morning |
| 5.3 | Bed alarm at 2,000 ppm of carbon dioxide (SAF-14), now 2,500. If the small supply fan stops, the air exchanger starts by itself. Signal for a sleeper with hearing loss, such as a bed shaker | Bed fan dead, two asleep |
| 5.4 | Flat alarm battery is told. The phone alarm lasts 72 hours, or runs on the alarm battery | Battery at 20%, blackout |
| 5.5 | Lock on the mode knob. A different, simpler program in one controller, or a hard-wired backup, for what all six share | Same error in all six |

## 6. Hot water and leaks

| # | Rule | Test |
| --- | --- | --- |
| 6.1 | Hot valve XV-105 opens after 60 minutes at 60 °C low in the tank, every time. Shuts 2 hours after the last time. Lamp on when open | Pause of 2 hours, 2 days, 10 days |
| 6.2 | Two thermometers must agree. 0 or 200 °C counts as missing. A stopped clock shuts the valve | One stuck at 61 °C on a cold tank |
| 6.3 | Saver: one heating, showers within 2 hours. Strict: off | Both modes |
| 6.4 | A quick valve behind the pump (XV-102) and the spring valve at the tank (XV-101) both close on a leak. "Floor wet" from any pan shuts both, and only a person resets it | All 1,280 leaks again, each valve stuck |
| 6.5 | Away: 2 days without top-up at most, then one metered top-up of 10 L a day | Leak while away |

## 7. Power

| # | Rule | Test |
| --- | --- | --- |
| 7.1 | Garden lamps at 120 V. Hob on: lamps on half B off. Otherwise dim or switch them off before the rest of a panel reaches 1,550 W on A or 1,380 W on B. A relay guards the same and lets them back after 5 minutes | Hob and kettle at full lamps, power controller dead |
| 7.2 | One inverter feeds both panels: all lamps locked out | Switch in each position, broken wire |
| 7.3 | Second voltage relay for the room unit alone at 48.8 V | Power controller dead at 40 °C and -10 °C |
| 7.4 | Battery box at 1 °C, 5 °C before charging, charging locked below 3 °C. The coldest pack counts | One pack's thermometer dead or high |
| 7.5 | Sunless spell in the forecast: charge to full first. No forecast is not good news: in winter it counts as sunless | No internet for 5 days in January |
| 7.6 | Strict: travel and garden controllers sleep nine minutes in ten, relay coils held with less current. Plan with 16 W | Alarm in each sleeping minute, road contact |
| 7.7 | Strict in winter: air exchanger off, small supply fan at 7.5 L/s asleep, 10 by day | Two asleep; airflow alarm must not sound |
| 7.8 | **Cut-off for the room unit in strict mode, without the climate controller (proposal; numbers from climate, not reviewed; electrical must agree).** The power controller's strict relay feeds the unit's contactor only through a plain two-sided wall thermostat: cooling on at 26 °C, off at 25. Heating at 9 °C, which only protects pipes in an empty house; a contact on the diesel heater's latch moves that to 16 °C when people are inside. Open between. A broken wire opens it, and the voltage relays of 7.3 stay as the last guard. Outside strict mode the thermostat is bypassed | Climate controller "all on" at -10 °C for two days; the same at 40 °C, cooling must stay; diesel heater dead, heat must stay; thermostat stuck each way |

The fault run must save its results as it goes, so that a stopped run can continue and early failures show. It must also end its own worker processes when it is stopped.

## 8. Garden feeding

| # | Rule | Test |
| --- | --- | --- |
| 8.1 | Permit only with 23 L in the feed tank and room in the waste tank for the batch and 10%. As built: 104 L usable. The stop is now at 90% full (ICD-07, M-05), before 99 L; the start limit for a batch must be worked out again from it | Just under and just over the new limit |
| 8.2 | A switch in the waste tank stops P-501 by itself at 90% full, before 95%. It never cuts off the acid rinse | Water controller dead |
| 8.3 | `alive` from the watchdog relay. `busy` opens: no permit for at least 60 s, read the tank, then decide | Each contact stuck both ways |
| 8.4 | `busy` closed well past 30 minutes, or water flowing while it is open: alarm. The unit's own alarm is passed on | Same |
| 8.5 | One delivery per loop a day, kept by the garden's own unit. The backstop relay, 110 L or 22 minutes a day, has cut P-501: tell it, no pump fault. Needs a contact that shows it. Replaces 14 minutes; not final | Relay cut and dead pump, side by side; first day with 90 L |
| 8.8 | The refill valve of the machine's 25 L feed tank stops on the same floor sensor wire as P-501 | Floor wet, water controller dead |
| 8.9 | The garden unit's alarm contact opens: tell the people inside, and by phone if nobody is home, that the plants have 23 hours left, 15 in hot July. In July also switch the garden lamps off | Contact open, somebody home and nobody home, January and July |
| 8.7 | A second float near the bottom of each loop, and a leak alarm from the loop's level, both as messages | Loop leaks past the first float |
| 8.6 | Feed water older than 24 hours is drained | Power off for a day |

## Still to be settled

- **4.5:** a drain valve that opens by itself is a new way to lose all water. It must need two signs: the latch and a cold pipe.
- **7.8:** "people inside" must not come from the climate controller. The mode knob on Away is the plain way.
- **2.3 against 3.4 and 1.2:** carbon monoxide and a gas leak want the fans on, smoke wants them off. Here smoke wins every time. Fire engineer.
- **1.5 in a real fire:** the room unit only moves room air, but it moves smoke. Fire engineer.
- **The 7 deep-cold cases** should mostly vanish when nobody sleeps there below -20 °C. That is a guess until they are run again: four of them have a pet at home and no person.
- **8.2, open, overflow with acid:** above 90% there is room for about 10 L. One emergency rinse is about 22.5 L (15 minutes at 1.5 L/min), and a batch of up to 20 L may still be draining. The rinse is never cut off, so where that water goes must be settled by climate, who own the tank.
- **7.5:** the forecast comes over the internet, which must never be needed. It may only add charge, never spend it.
- **6.1:** kill times come from the water design and must be checked there.
