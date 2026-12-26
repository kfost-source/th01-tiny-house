# Parts that can fail without anybody noticing

**Result: 22 kinds of part can be dead in silence. The two worst, the gas detector at the battery and the carbon dioxide alarm at the bed, now test themselves every day at 17:00, and without a pass nobody sleeps here. The rest are found by the monthly test at the latest.** Simulation and judgment only; no part is chosen, and the daily self-check must be asked of the makers. Ranking ASSUMED.

"Longest hidden" is the longest time between the fault and somebody noticing, if the tests are done. "Then" is what happens if the part is dead on the day it is needed, with everything else healthy.

## Found within a day

| Part | Longest hidden | Then | Found by |
| --- | --- | --- | --- |
| **One of the two gas detectors at the battery, dead inside** | 25 hours | The other one still stops everything, as on the wiring sheets. Both dead: gas and no siren | daily self-check, new |
| **Carbon dioxide alarm at the bed** | 25 hours | The program sounds at 2,000 ppm by the same meter, or when the bed fan or the bed door stops. With a dead meter only those two are left | daily self-check, new |
| Spare fresh-air fan | 1 day | No air when fan 1 stops as well | it runs three minutes a day |
| Hob relays, one welded | next cooking | The other one still cuts | the hob refuses to start |
| Bed fan | 2 minutes | Stale air at the bed | airflow contact |
| Wind meter, wire broken | seconds; a minute at night | Strong wind could come unseen | the panel says so by day; at night it wakes people and sends them to sleep elsewhere. A gust alarm that stands stays on |
| Wire of the maker's 45 °C contact at a battery | seconds | One thermometer alone watches that half | the panel says so, no sleeping |
| Wheel and hub sensors, wire broken | 30 seconds | That wheel is blind | siren board says so, no sleeping |
| Any controller | 2 seconds | Its relays drop | watchdog |

## Found only by the monthly test, worst first

| Part | Then | What still helps |
| --- | --- | --- |
| **Wind meter that reads low,** ice, a nest, a worn bearing | Nobody is woken at 12 m/s. **Only one meter hangs there** | The forecast limit of 8 m/s, and people hear the wind. **Open: a second meter, or a comparison with the forecast** |
| One of the two smoke sensors in the closed garden, dead inside | Nothing | the second one, new |
| A smoke sensor in the rooms or at the bed, dead inside | Seen later | the others: one is enough |
| Heat sensor at the hob, dead inside | A pan fire is seen by its smoke only | smoke sensors |
| Air sensor at a wheel that shows a plausible wrong figure | Nothing: each wheel has two, the hotter one counts | the second set. Told as soon as they differ by 25 K. Hub sensors are still single |
| Contact 1 or 2 of the fire or gas siren | The other contact and its relays still stop everything | second contact. **The gas contacts are read back every day** |
| One of a pair of stop relays, welded | The other still opens | second relay |
| Bed door that sticks open | Smoke or gas reaches the bed | it is told after 15 seconds; the alarm itself wakes people |
| Wire to the bed door shorted | The door stays open in a fire outside | the panel says so after 15 seconds; every smoke alarm still shuts it |
| Sounder at the bed door | A door that falls shut is announced by the panel only | climate controller and carbon dioxide alarm |
| Relay behind the wind meter | No siren | program: panel and climate controller, each by itself |
| One of the two meters between frame and soil | Nothing: either one opens shore power and says so | the second meter on its own rod. The monthly test must try each alone |
| Tilt alarm or fire board battery contact, stuck at "good" | READY can light with a tilted house or a weak fire board battery | each is a single contact. **Open: two-way contacts as at the latches** |
| Line that carries the wind to the climate controller, frozen at "calm" | A storm at night would wake nobody by this meter | the climate controller watches the pulse: a line that stands still counts as a broken meter and is said aloud |
| Air switch at a gas fan that always says yes | A dead fan is not noticed; the others still blow | monthly: hold a hand under each fan |
| Heat switch at the garden lamps | The program still switches them off at 30 °C | program |
| Floats in the dosing can, one stuck low | At 9 L: the 13 L float cuts. At 13 L: feeding has already ended at 9 L | the other float. Both stuck: the can overflows into the tray and its floor strip |
| Maker's charge contact at 45 °C | The charge thermostats at 42 °C still stop | thermostats, program |
| Charge thermostats | Program and the maker's contact still stop | two others |
| Carbon monoxide meter that reads zero | The other low-level meter and the alarm at the pillow are left | two others |
| Refrigerant sensor, dead inside | The second one at the same unit is left | second sensor |
| Fan 2 relay, leak relay, frost thermostats | The program does the same | program |
| Heat alarm with its phone link | Dead: told at once. Dead phone link: **nobody notices** | **Open: a weekly test message** |
| Battery inside an alarm | The alarm is silent when the house power is gone too | low-battery chirp of listed alarms |

## What follows

1. The climate thread's plan for **two alarm boxes,** each with its own battery, each sounding both sounders and chirping when the other is silent, would move most of the climate lines from the second table into the first. Today each box keeps its own memory of what sounded; watching each other is still to come.
2. Ask for three things when parts are chosen: a self-check output on the gas detector and on the carbon dioxide alarm, a second wind meter, a test message once a week.
3. The monthly test must include a warm-air test of every wheel sensor and a pull on the bed door while an alarm sounds.
