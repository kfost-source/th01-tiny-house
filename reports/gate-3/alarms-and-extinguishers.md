# Fewer false alarms, and an extinguisher for the kitchen

Shorter gooseneck, 2026-12-25. Follows `kitchen-fire.md`. **CALCULATED** by hand sum (`sim/fire/alarm_choice.py`) from SOURCED and ASSUMED inputs. Everything is still to be tested. Shares are shares of our guesses, not chances of survival.

**Result: one false alarm a month is still to be shown.** All sensors together, bed door open: 1 to 4 a month if the hood runs at every cooking, 5 to 8 without it.

**All shares of people out in time are for the OLD plan** (hob near the front door, glass door at the other end). For the new plan, with the kitchen at the rear, neither they nor "leave by the glass door" may be used until counted.

- **The hood has a price.** It carries fire smoke away too. If the alarm then comes 10 s later (ASSUMED), 76% are out bent low and 42% upright, instead of 89 and 63.
- **What makes up for it costs nothing: whoever sees the fire shouts, and both leave before any alarm.** Hood running: 98% bent low, 86% upright. **Only if they are awake and see it within 2 to 20 s (ASSUMED).** Nobody may be looking when a pan is forgotten.
- **The fast sensor is on sale today, but only as a lone battery alarm.** These shares count on an ionization sensor. First Alert sells one approved for recreational vehicles for [$25](https://www.firstalertstore.com/store/products/rv-approved-battery-operated-smoke-alarm-smi100rv-1046846.htm); the page names no edition of the standard, and no way to link it to other alarms or a relay. With a slow one, hood running and nobody looking, 30% bent low and 4% upright.
- **Extinguisher:** a small one by hand, for the house, not for the people. The first rule stays: leave.

## Sensors compared

Two cookings a day. "False alarms" is the sum over all sensors, first with the CPSC shares, then with light scatter as calm as NIST found it. Both people leave at the alarm, nobody looks.

| Sensors | Hood | False alarms a month | Awake, bent low | Upright | Half asleep |
| --- | --- | --- | --- | --- | --- |
| **Both kinds in the rooms and at the bed, bed door open: as decided** | off | 8.3 or 5.1 | 89% | 63% | 58% |
| **The same** | on | 3.6 or 1.2 | 76% | 42% | 46% |
| Both kinds in the rooms: as decided, bed door shut | off | 6.4 or 4.0 | 89% | 63% | 58% |
| The same | on | 2.8 or 0.9 | 76% | 42% | 46% |
| A third, light-scatter, in the rooms | on | 4.9 or 1.3 | 76% | 42% | 46% |
| Ionization alone in the rooms | on | 0.6 or 0.6 | 76% | 42% | 46% |
| Light-scatter in the rooms only | on | 2.2 or 0.4 | 30% | 4% | 15% |
| Light-scatter in the rooms and a heat sensor by the hob | on | 2.2 or 0.4 | 30% | 4% | 15% |

- **Ionization alone in the rooms** would reach the goal and is turned down: it is slow on smouldering fires, 3,618 s against 2,179 in a bedroom test (B5 of `bed_fire.yaml`), and at night the pair at the bed is behind a shut door.
- **Where the figures come from.** Nine homes gave the share for each distance ([CPSC](https://www.cpsc.gov/s3fs-public/pdfs/smokealarm.pdf)). Its high count for light scatter at 3 m comes mostly from one home. NIST found light scatter much calmer, 4% against 30 in hard cooking 1.9 m away ([TN 2305](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958253)). Hence two figures. Alarms to the newer standard rang in 22% of those cookings without hood and 4% with; two that are probably light scatter in 13 and 17% without. So the calm figure may be too kind.
- **The hood does most.** At full it cut ionization alarms from 30 to 5% of cookings, light scatter from 4 to 3 (60 tests each way, the same report).
  Some homes behind the CPSC shares already used a hood, so part of this gain may be counted twice.
- **The heat sensor adds no time.** It rang 34 to 132 s after the flame, and only in 67% of the fires; in all above 111 kW. But cooking does not set it off.
- **Distance does not delay the alarm in our sum,** because smoke fills the whole ceiling at once there. A sensor farther from the hob looks better here than it is. To be timed in the trial.
- **The seconds between the two kinds (41) come from a bedroom fire,** not from oil. This is the weakest input.

**Alarms for a house on wheels:** ionization as above; light scatter with carbon monoxide, [First Alert SC2-B01RV-T](https://www.lowes.com/pd/First-Alert-FA-BATT-PHOTO-COMBO-RV-10E/5019242401), sold for vehicles, price still to be shown. Neither page names a link or a relay output. **So today no alarm we found is both meant for vehicles and able to cut the hob or shut the bed door.** Two ways: ask the makers (needs the owner's yes), or a panel.

## Answers for controls

1. **Hood.** Not enough as it is. **Proposal: the hob gets power only while the hood really moves air,** by an air-flow switch in its duct. Where the hood may still to be run, the hob stays off: kettle, cold meals. Twenty minutes with the window open cost about 1 kWh of heat at 25 °C difference, 1.8 at 45 (100 L/s ASSUMED), and the diesel heater is off for longer than that. **Open before this is built:**
   - What does the hood do on smoke? Today it stops, so the smoke of a false alarm stays. Running, it may feed a fire or carry it into the duct. A fire engineer decides.
   - In deep cold it may be a nuisance that sends people to a plug-in hob. The days are counted below.
   - **From the connection sheets, review still due:** a moving duct does not prove an open window, and SAF-23 wants the hood only with one open. So the hob needs both signals, and the diesel heater off. The hood stays stopped on smoke until a fire engineer has answered.
   - **What that costs in cooking:** evenings colder than -10 °C, when nobody opens a window gladly, are about 30 a year in Minneapolis, 5 in Denver, almost none in Seattle, Atlanta and Phoenix (CALCULATED by the connections thread from three years of weather; wildfire smoke not counted).
   - **Heating back after 30 quiet minutes** is for the two climate units only. The diesel heater always waits for a person. The quiet button must not leave a sleeper behind a shut bed door without the bed fan.
2. **Changed 04:02 UTC, coordinator with the controls thread: three smoke sensors in the rooms and the 57 °C heat sensor at the hob.** A heat sensor cannot see that smoke has gone, and with two smoke sensors one stuck one would leave an empty house without heating. Third one at the front end of the rooms, about 3.2 m from the hob (second plan), away from the bath's steam and any fan. **Take an ionization sensor there:** all together 4.0 false alarms a month with the hood, 10.9 without. A light-scatter one gives 5.9 and 11.4, though on NIST's calmer figures the two are equal. The third brings no second for the people while all work; if the fast one nearer to the hob is dead, 83% are still out in time instead of 89 (old plan, awake, bent low). What follows is the older text, right about the heat sensor.
   **Third sensor: a plain 57 °C heat sensor on the ceiling by the hob, not a third smoke sensor.** A third light-scatter one adds 2 to 3 false alarms a month and no second for the people. As witness for "heating may return": all smoke sensors quiet for 30 minutes, none reporting a fault, heat sensor cold. **It is no proof that there was no fire:** it slept through a third of the small ones. The person's look and reset stay needed for the fans and the hob.
3. **Places.** The fast sensor and the light-scatter one in the rooms, at the ceiling end farthest from the hob, not in the hood's or a fan's air. A pair at the bed.
4. **Quiet button:** controls' limits are taken over. Only one sensor in alarm, and it hangs in the rooms. Never at night, never with the bed switch on, never with carbon monoxide, battery gas or refrigerant. Once per alarm, 2 minutes. A second sensor, the heat sensor or a fault ends it, **and so does more smoke at the same sensor:** in real oil smoke the second kind may follow only about 41 s later. If the parts cannot measure rising smoke, there is no quiet button. The bed's sound never gets quieter. Fans, hob and heater stay off, the bed door stays shut. In the alarm's own wiring. It bends the control concept's rule that danger is not silenced while its cause lasts, so a fire engineer must agree first.
5. **No "alarm verification" in any panel:** that setting waits up to a minute. Pre-signal holds the alarm back up to three minutes. Both must be off.

**Throwing an ionization alarm away:** the [EPA](https://www.epa.gov/node/214185) asks for no special disposal, household garbage or a local program. Rules of single states were still to be checked.

## The small fire panel

| | Fire-Lite ES-50X | Silent Knight SK-2 |
| --- | --- | --- |
| Kind | 50 devices with addresses | 2 zones |
| Price | [$1,200](https://www.buyfirealarmparts.com/shop/fire-lite-es-50x-50-point-addressable-facp.html) | [$601](https://www.jmac.com/Silent_Knight_SK_2_p/SILENT-KNIGHT-SK-2.htm) |
| Power | its forerunner draws [0.12 A](https://prod-edam.honeywell.com/content/dam/honeywell-edam/hbt/en-us/documents/manuals-and-guides/user-manuals/MS-9050UDBatteryCalc.pdf) at 24 V, about 3 W | still to be found |
| House power off | two 12 V lead batteries, 12 to 18 Ah: 24 h by its manual, about 100 h by our sum with 12 Ah for the panel alone, less with sensors and sounders | own batteries, hours still to be found |
| Weight | about 20 kg: 12.2 kg shipping weight of its forerunner, the batteries about 8 (ASSUMED) | still to be found |

**Advice: do not buy one for the quiet button alone.** 20 kg is much when the house lacks 180. First hood, places and trial meals. Linked house alarms with relay modules do the rest, without a quiet button. If a fire engineer asks for a panel anyway, the ES-50X reads each sensor by itself, and a [95 g light-scatter sensor with a built-in 57 °C heat sensor](https://cdn.shopify.com/s/files/1/0269/1088/3897/files/SD365.pdf) belongs to it. Whether it can do the quiet button's rules: still to be found, ask the maker (needs the owner's yes). It is a panel for buildings; nothing found about use on the road.

## Extinguishers

Both people start when one sees the fire, hood off, old plan:

| Way | Both out in time | Up to 111 kW | Bigger | Weight | Price |
| --- | --- | --- | --- | --- | --- |
| **Nobody fights, both leave** | 97% | 100% | 94% | 0 | 0 |
| Fixed one over the hob, the best tested | 97% | 100% | 94% | 2.3 kg of agent, whole set still to be found | [$1,904](https://www.firesafetyplus.com/GuardianIII-ModelG300-A-AutomaticFireSuppressionSystemw/ElectricSh.aspx) |
| Hood with one built in | not counted, the same kind | | | [39 kg](https://content.greenheck.com/public/DAMProd/Original/10025/1074169_GRRB_iom.pdf) | still to be found |
| One sprays by hand first, works in half | 84% | 99% | 70% | [1.8 kg](https://kidde.com/home-safety/en/us/products/fire-safety/fire-extinguishers/for-home/ressp) | [$26](https://www.acehardware.com/p/8837957) |
| One sprays by hand first, works in 90% | 95% | 100% | 90% | the same | the same |

- **Fixed ones act too late for people who see the fire:** the best kind 47 to 181 s after the flame, 7 of 7 put out ([NIST TN 1969](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1969.pdf)). Four of nine automatic kinds never put one out. If nobody looks and the sensor is slow, the best one helps a little: 35 instead of 30% awake, 25 instead of 15 half asleep.
- **By hand:** experts put out 6 of 6, but only 2 of those with powder, 4 with a wet agent. Powder can splash burning oil. A small wet-agent one for homes is still to be found; the usual one is about 10 kg and [$254](https://www.webstaurantstore.com/amerex-fe-c260-6-liter-class-k-wet-chemical-fire-extinguisher-27596-ul-rating-2a-k/62B27596.html).
- **Rule for the card: both leave.** A lid if you stand there already. The powder is for what is left: from the least distance on its label, only if the flames are no higher than the pan is wide, the other person is already going, and your back is to the open glass door. One try, then out. Never water.
- **Place:** beside the way out, never at the hob.

## What stays open

- Whether a new alarm, passed by today's standard, rings for burning oil within 10 to 22 s, and whether a linked ionization one for vehicles exists. **This decides whether our shares hold when people do not look.** Cheap to try outdoors with a small pan fire and three alarms, by a fire laboratory; needs the owner's yes.
- **How long until somebody sees it:** 2 to 20 s is ASSUMED. With 20 to 90 s eyes gain nothing over the fast sensor (77%), but much over the slow one (55 instead of 30%).
- False alarms with the pan limit at 250 °C: fewer, no figure found.
- 30 trial meals with the real sensors before the first night. More than one false alarm in the two weeks after: move the sensors, never remove one.
- The new plan: ways out not counted yet; the distances for false alarms are already taken from its outline.
- **Reviewed** by a separate reviewer, 10 findings, acted on. The corrections still need a second review.
