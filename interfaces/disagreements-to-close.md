# The open disagreements, ready to close

2026-12-25, 03:59 UTC, main 049e074 and the branches as pushed then; read again at 04:45 UTC, main 811f240. **What waits for the project lead** is listed in [disagreements-status.md](disagreements-status.md). It sorts every point of [disagreements-status.md](disagreements-status.md) that is not closed into three lists. **The sentences are proposals; the owner decides and writes them.** The controls, climate, layout, trailer, shell and requirements threads also have work that is not pushed, so some points may already be done there.

**Most dangerous first:** N-48 and N-27 (sleeping in the cold, now also off the grid), N-42 (battery gas), N-17 with N-18 (refrigerant), N-19 with N-20 (smoke), N-47 (silent siren).

**Decided 2026-12-25, 04:15 UTC. Kurt: about 27 kWh of lithium in wall units of the Powerwall kind (since 04:39 UTC: a flat pack under the floor), no lead, and a life off the grid much like on a hookup, with less energy used. And later: "The batteries must stay on board the tiny house somewhere at all times."** The project lead's plan on top of that: no diesel heater. What this does here:

- **Decided, and struck once each design has the heater out,** marked †: N-20, N-30, N-31 (when it may start), N-22 (its lock on hood, shower and mushroom fan), N-34 (openings near its exhaust), N-28 and M-38 (its fuel), and the heater's part of N-09, N-26, M-29 and N-42. Until then its sentence stays valid for any text that still has a heater.
- **The lead version is out.** No N or M point hung on it alone. Its page stays as a record. Its one softer rule, "a dead gas sensor does not stop the fans", goes with it: **with lithium a lost gas signal counts as gas.**
- **What stays:** the carbon monoxide alarm, because the truck, a generator or a neighbor can also make it; every fan rule for battery gas.
- **What now needs an answer:** cold nights off the grid (first row of list C), and pipes and plants in an empty house in frost, where only drains and a neighbor are left.
- **To be read again once a product is chosen:** M-26 (voltage relay), N-38 (charging stop at 40 to 42 °C), N-47 and N-48 (a charge signal by wire for each unit), M-13 (load list), ICD-04 to 07. Wall units may bring their own inverter and may tell their charge only through an app; not looked up here.

## A. Settled on a branch that waits to merge

When the commit is in main the point can be closed, unless the last column names a rest.

| Point | Settled by | Rest |
| --- | --- | --- |
| N-13 roof anchor | c1dab8c, SAF-26: platform with a rail, the leash is only an extra, its anchor tested to 22 kN | Build plan names both (f7df8ef). Whether plate and roof carry 22 kN is not calculated |
| N-10 front legs | f7df8ef: 52 kN each in the build plan and in T-04, until the newer sum is reviewed | The review of that sum |
| N-01, M-59 bed door | c1dab8c, SAF-14: the tight door stands open, shuts on smoke, 10 cm² of cracks at most, then a no-air sound within 60 s | Cracks not measured; the sounder is not drawn |
| M-55 eye rinse | c1dab8c, SAF-15 and 46: own container of 25 L, 15 minutes, no power | No acid aboard until it is shown |
| M-30 vent too weak | 2e830c2, card 5: bed window wide open, the small vent is not enough | |
| M-27 blocked overflow | 8a031f7: feed tank with an open rim 25 mm below the inlet and a spill pan, cup overflow to its own pan | Test IT-12 |
| M-17 old coil water | 8a031f7 and f2044a2: a timer drains what is older than 24 hours | |
| M-32 heater's vessel | ef5e53b: 5 L vessel of its own, charge checked twice a year | Electrical's end switch |
| M-09 water heater | ef5e53b: 750 W | |
| M-03 fan power | be4d702: in main: exchanger 15 L/s at about 16 W | Climate accepted it provisionally. Quiet version with two soft silencers and the preheater away from the stairs: ad74573, waiting |
| M-26 voltage relay | b81c4a6: this relay drops lamps and the lesser 120 V loads; the room unit has one of its own at 48.8 V | |
| M-57 wet ground panels | DEC-039, in main: none is connected on any ground for now | Comes back if one is |

## B. One thread can fix it alone

### Controls

| Point | Ready sentence |
| --- | --- |
| **N-42** † in part | "Battery gas or unknown gas: every fan that moves room air off, **the battery bay's own fan on,** heater off by its stop loop, no fan 1 in Emergency, everybody out. A lost lithium gas signal counts as gas. A lost refrigerant sensor: message, garden doors shut, doorway fan off." |
| **N-17, N-18** | "Refrigerant: garden fan and doorway fan never start. The text 'open the garden doors, start the fan' appears only while the gas sensor is healthy and quiet." |
| **N-19** | "Smoke stops, by relay, all of these: fresh-air fans, bed fan, room unit, garden unit, dehumidifier, shower, mushroom, doorway and wet-pad fan, hood." |
| **N-20, N-30, N-31** † | "The diesel heater never starts by itself with people inside. A person starts it at its panel; it holds 18 °C; one retry, only while people are awake; then locked. After smoke or carbon monoxide only a person resets it." |
| **N-26, M-29** † in part | "10 ppm of carbon monoxide for an hour, or 9 ppm averaged over 8 hours, stops the heater and wakes everybody; 35 ppm within 60 seconds." |
| **N-25** | "The bed alarm sounds at 2,000 ppm." |
| **N-27** | "On battery nobody sleeps there with a forecast low under 10 °C, until lamps, dehumidifier and water heater are locked off at night by wire; then 2 °C with both units, 5 °C with the room unit alone. On shore power not under -15 °C, -5 with the room unit alone, and only with 90% in both halves at bedtime. No heat in frost: everybody gone within 2 hours." |
| **N-38** | "Charging stops by wire at 40 to 42 °C; the program's 50 is deleted. All garden lamps go off when the dryer stops and the rooms are damp." |
| **N-32, M-35** | "The 30 minutes start with the first alarm. The conditions 'above 26 °C' and 'warmer outside' are deleted." |
| **N-46** | "Away never counts a pet as safe: above a forecast of 30 °C, or in frost, no person who needs help and no pet stays alone." |
| **N-36** | "One button SMOKE OUTSIDE: fresh-air fans off and dampers shut, garden vent shut, hood, shower, mushroom and wet-pad fan, bed fan and diesel heater off; both climate units go on. The panel says: get ready, leave while the way is clear, shut these windows and the hand vent. 60 minutes is the most, not a stay. At 2,000 ppm, if leaving is not yet safe: bed window wide open on the side away from the smoke. Above 5,000 nobody stays." |
| **N-41** | "At 90% of the waste tank the water to toilet flush, shower and sink stops, without server or house power; never the emergency rinse." |
| **N-14, N-16, M-47** | "READY only with no drinking water in the tank, at most 25 L in the garden, and 18.8% to 1,225 kg on the hitch scale." |
| **M-48, M-49** | "Hot water green after 60 minutes at 60 °C, every time. Flush after 3 days without use." |
| **N-40** | "The road contact stops fan 2 as well." An alarm in the cab stays open, list C. |
| **N-39** | "When the room unit is lost the garden unit follows the rooms, only while the leak sensor is healthy and quiet, and never after smoke or gas." |
| **N-23, N-24** | "Emergency keeps 17 °C with the climate units only; nothing comes back after smoke, gas or refrigerant until SAF-22 and SAF-45 allow it; the diesel heater never by itself." "The screen says 27 °C." |
| **M-46** | "Arrival mode reminds after 20 minutes; it never ends by itself before the list is done." |

### Electrical

| Point | Ready sentence |
| --- | --- |
| **N-47, N-43** | "The cold night alarm is armed by the evening test or by a frost thermostat, not by the heater switch." See [ICD-13](ICD-13-cold-night-alarm.md) |
| **N-22** † | "The hood runs only while the mushroom box proves 5 Pa under the room, or while a person has switched it to empty; if the suction is lost the hood stops at once." The switch must not be set by mistake: proposal, a contact that only an empty shelf closes |
| **M-13** | "The load list takes over the garden's table (f2044a2) and the water's; none is left without watts." |

### Climate

| Point | Ready sentence |
| --- | --- |
| **N-45** | "First children, older, ill and pregnant people and pets leave, then the screens are shut." |
| **N-44** | "The bed window stays open until the meter reads under 1,500 ppm. With a dead fan or no power it stays open. Too cold for that: leave." |
| **N-28** † | "People leave while one unopened 10 L can is left." SAF-22 says so already |
| **N-21** | The list of machines for the controls, with half, watts and what each does on smoke, gas and refrigerant |
| **N-02** | One sum: air at the pillow at night with what the plants breathe out and one fan stopped |

### Requirements

| Point | Ready sentence |
| --- | --- |
| **N-48** | "On battery nobody sleeps there under 10 °C; -10 and 0 °C are withdrawn. On shore power -15 and -5 °C only with 90% in both halves at bedtime, wake at 80%." From climate's repeat review, provisional |
| **N-29** | "Shore power lost on a cold night: wake, dress, leave at once, all gone within 2 hours. A battery mark or a stopped unit: the same." It replaces 20 and 50% |
| **N-11, N-14, N-16** | Shared file: "six roof panels; no drinking water and 25 L in the garden on the road; hitch 18.8% to 1,225 kg." SAF-05 still says 18 to 21% |

### Shell, trailer, layout

| Point | Owner | Ready sentence |
| --- | --- | --- |
| **N-08** | Shell | Not shown today: 0.86 on the bolts, 0.55 on the glue. "The rear brackets **must** carry the 45 m/s storm with 1.5; to be drawn again for the final anchors." |
| **N-06** | Shell | Not shown today. "With all glue gone the bolts **must** hold 3 g, 0.8 g and 0.5 g with 1.5, for 80,000 km, and a mark must show movement." One table, one line each, with what was reached |
| **M-51** | Shell | "The roof is planned for 1.9 kPa of snow. Card: how deep that is, dry and wet, and what people do before it is reached." |
| **M-56** | Trailer | One table: latch, chains, breakaway switch, front legs, least load on the truck, each with a part or "none found" |
| **M-53** | Layout | "Extinguisher beside the front door, blanket beside the hob, both drawn." Ladders are designed (DEC-050, c20b4dc), but SAF-40 is not met: 71 s with one window jammed |
| **N-34** † | Layout | The list of openings within 3 m of the heater's exhaust, once its place is fixed |

### Cloud threads

| Point | Owner | Ready sentence |
| --- | --- | --- |
| **N-27** | Guides | Routines 1 and 5 still allow sleeping on battery at 14 °F (-10 °C) and 32 °F. "On battery nobody sleeps here with a forecast low under 50 °F (10 °C). On shore power 5 °F (-15 °C) with both units, 23 °F (-5 °C) with the room unit alone, and only with 90% in both halves at bedtime." |
| **N-49** | Guides | Card 4: "At the bed too cold: dress, go to the warm vehicle, then pack in turns. Its engine runs only with everybody out of the house, or unhitched and 10 m away." The marks 15 °C for 20 minutes and 13 °C at once are climate's, taken over by the project lead, provisional |
| **N-28** | Guides | Card 4, line 9: "Leave while one unopened 10 L can is left." |
| **M-52** | Kurt, plumbing | Plumbing has a sentence ready: all drinking water out in 10 minutes by one person without power, 7.8 minutes on assumed hand times; dirty tanks must survive freezing, none was frozen. It waits: plumbing is still finding out how near 10 minutes **all** water can come, and Kurt decides on the wording |
| **M-12** | Plumbing | Agreed: "The waste sum counts the dosing machine's rinse water, 4.2 L a day into the rear tank" |
| **M-21** | Requirements, controls | Plumbing: **no zones any more.** "One house valve, XV-102, shuts all taps, and each tap has its hand stop." DEC-023 (four) and `water/` (five) are the old design; whoever keeps them changes them |
| **N-03** | Garden, requirements | "After a minute without suction: alarm, box stays shut. Its fan stops on smoke, battery gas and unknown gas like all others; both flaps fall shut by themselves." SAF-20 needs a sentence for the hatch: how long, with which air flow, with the hood off |
| **N-04** | Garden, electrical | "A second clock or a hand switch at the bed cuts all garden lamps, dark from 22:00 to 6:00. Pumps never hang on it." Agreed by the garden; electrical draws it |

## C. Really open between two designs

| Point | The two sides | Proposal |
| --- | --- | --- |
| **N-27, N-48** cold nights off the grid | Kurt wants a life off the grid much like on a hookup. The rule of 04:00 UTC: nobody sleeps there on battery under 10 °C | **The energy is there for one night if the big loads are locked off by wire.** At -15 °C, from full to empty: 19.9 hours new, 15.9 aged, 8.0 aged with one of the two units dead. Without the lock 11.5, 9.2 and 4.6 hours. But such a night takes about 14 kWh, more than the roof brings on most winter days, so not many in a row. Proposal: electrical draws the lock, climate then sets a line for battery nights, and the alarm gets a third position whose green lamp needs the lock's own contact. **Until then the strict rule stays.** Climate, electrical |
| **N-09, M-58** battery place † in part | The owner: on board at all times, flat under the floor like in an electric car. Fire and gas: no outlet is shown to leave a way out clear; blast in a closed box is not solved; tanks hang in the same bays | [ICD-14](ICD-14-floor-battery.md) holds one set of sizes for the five threads. Nothing opens under the floor; gas-tight floor above; plumbing says which tanks can move. Pack, gas, cells, road, trailer |
| **N-37, M-31** cool sleeping place | SAF-21 asks 24 hours without the climate units. Climate reaches about 20, with the bed window shut for cooling and open for air | The rule says "leave" for hot nights without cooling; the wet pad only gives time to go. Climate and requirements |
| **M-39** red switch | Electrical: it makes both halves dark. Air: the fans that clear a gas stop with it | Label and card: "Only for smoke or fire you see, or when somebody can't let go of a live part. Never for a smell, hissing or a gas alarm." Sleepers never depend on it. Electrical, layout |
| **N-07** frame and shell | Each counts on the other for twist | One joint run with the repaired neck, frame alone first; until then neither counts the other. Trailer, shell |
| **N-15** moving water | Drinking tank 0.7 m wide, limit 0.6 | The tank travels empty. About 2.3 L stay after draining. READY blocks above 5 L, because the probe cannot tell less from empty (ASSUMED), and asks for the tank lever's switch to be shut after draining; a broken probe counts as full (agreed by plumbing). A forgotten half-full tank is run once by sway; walls (2.8 kg) only if it fails. Sway, plumbing |
| **M-61** garden front | Interior has a frame of its own (cae3096), 2.5 to 2.7 kN on a floor bolt; that the inserts hold 3.0 is ASSUMED | Shell shows by a pull test that they hold 2.7 kN, factor included, or draws a plate |
| **N-12** roof panels | Mount on paper (DEC-044), rule not shown | Stays open until pull tests; no panel on the road before |
| **M-38** † diesel cans | SAF-42: outdoors, 3 m from ways out, never full in the house. No place drawn | One closed box on the truck, one marked place at the stop. Loading plan and layout |
| **M-60** sunny drive | Garden, newer: goal 25 °C, up to 30 for a driving day, 35 for 3 hours at most, above that no drive; lamps off, shade, wet roots (all ASSUMED). Nothing cools or airs it on the road | Climate sums sun mats, closed blind and one small fan on the garden's battery half; else drive early, and not above a forecast it names |
| **N-33, M-44** garden screen | Heat wants it down, wind over 10 m/s wants it up | On a hot, windy day it stays up and the house counts as without shade: the heat alarm's times decide, nobody waits for the wind |
| **N-40** alarm on the road | A fire in the house is not heard in the truck | One radio alarm in the cab for smoke and battery gas, with a lamp that shows the link lives; else a look at every stop. Controls, network |
| **N-05** noise at the pillow | 30 dBA asked; exchanger 12 to 15 too loud without a silencer, pump and outdoor unit unknown | One sum of all night machines, by climate. Garden: no pump chosen; a typical one lists up to 40 dB at 1 m, which alone could break 30 dBA; it would run one minute in 30 at night and must be tried at the pillow |
| **M-43** loose panels in a storm | Kurt has decided that the eight loose panels come along. DEC-039 connects none on any ground for now, and no place outdoors is drawn | Draw a place, in the house on the road and outdoors at the stop, that holds the storm of SAF-17. Until then nobody sleeps with the stack in the aisle. Whether they may ever be connected on the ground is for the project to solve. Layout, electrical |

| **N-50** frost lock | Lock frees at 6 °C, a pack's own heater stops at 5; the case can be warm and the core frozen | The warmer's switch-off lies above the lock's release, about 8 °C. After frost no charging until a cold chamber test has set the wait. Pack, electrical |
| **N-51** heat of the pack | No sum for the floor pack; SAF-02 allows 45 °C | The rule stays; insulation, shade and cooling must be shown to hold it. Pack |
| **N-52** a half goes dark by itself | Nobody is woken, and the voltage jumps | "One battery unit off without a known cause: alarm at the bed, everybody out, nobody sleeps there until the cause is known." A clamp for the peak. Electrical, controls |
| **N-53** no fault by wire | Wall units tell faults by data only | In a pack of our own: two sensors of different kinds in each half's case and heat contacts on the cells, wired to the alarms. Pack, electrical |
| **N-54** energy and weight | 30.7 kWh and 412 kg in the lists; the owner wants about 27 | Until the pack has a weight: 27 kWh, 412 kg, marked as waiting. Pack, requirements, weight |

**Closed already:** N-35. **Answered in main since:** the M-points on water hardness, nutrient water and days away (DEC-032).

## Checks

Every open point stands in at least one list; a test counts them. One separate review by a Claude helper, 12 findings, worked in: five sentences left out a danger, two points stood in the wrong list, two sentences sounded like results. It opened the commits of list A; the corrections were not reviewed again.
