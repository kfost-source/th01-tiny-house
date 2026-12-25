# Siren and night alarm board: inputs, outputs, current

2026-12-25, electrical. **First list for ICD-13 and the controls study; nothing drawn, chosen or built.** Currents ASSUMED unless marked.

**Two equal boards, one for each chain of ICD-13,** each with its own 12 V battery, own siren, own box. No home server and no controller in between. Controls writes the program. **The program can only add alarms:** every wired watch also holds a relay by itself, and a watchdog relay sounds the siren if the program stops.

## Inputs, each to both boards

A closed loop is quiet; open, cut or without power means alarm. **Every loop ends in a resistor, so that a loop crushed or melted together is found too: a short also means alarm.**

| Watch | Input | Sounds | What people do |
| --- | --- | --- | --- |
| Battery gas | Contact of the gas detector | at once | **Everybody out first** |
| Water in the battery's frame or control box | Contact | at once | Everybody out first |
| **A half dropped out by itself,** one for each half | Any one of: our contactor's own contact, the maker's box ("giving power allowed" and its contactor), its fuse's contact, or low voltage behind them. **Voltage alone falls short:** sun, a charger or the capacitor row can hold it up. The red switch and a locked-off half mute it by a contact of their own; a lamp shows the mute, and **the evening test proves it is off** | after 1 s | Everybody out first |
| **Heat under the house,** one loop for each half | Switches in a row that open at 60 °C | at once | Everybody out first |
| **Battery at 45 °C,** one contact for each half | The maker's "charging allowed" together with our 45 °C switch | at once | **Leave today** |
| **Battery at 53 °C,** one for each half | Two switches of our own at the battery, 53 °C | at once | **Everybody out first** |
| **Wheels,** four sensors | Measured: 30 °C over the middle of the others, or above 110 °C; broken wire counts | after 10 s | Driving: stop and get out. Standing: out |
| Refrigerant | Contact of the detector | at once | Everybody out |
| Fresh air stopped | Contact | as ICD-13 | as ICD-13 |
| Shore power gone, one for the main and one behind each half's feed | Relays held in by shore | 2 minutes | ICD-13 |
| Battery at 80%, one for each half | Relay of the charge meter | at once | ICD-13 |
| Climate unit stopped, two | Supply relay, fault contact, "asked to heat", thermometer in its air | 2 or 20 minutes | ICD-13 |
| Cold at the bed; cold outside | A thermometer each, own to each board | ICD-13 | ICD-13 |
| **Anchor straps** | One loop through all six | after 5 s | As the anchor study says |
| **Frame against the soil** | Voltage to a small rod, over 5 V alternating or 12 V direct for 1 s; the rod's wire is tested by the board | at once, and the board asks the inlet to open shore | **Stay inside, touch nothing outside, call the site's operator.** With fire or gas: out over the insulated steps. A low reading is never "safe" |
| Hand | Night switch, TEST, HOUSE EMPTY key, SOMEBODY INSIDE, silence for the cold sound only | | |
| Itself | Battery charge, siren current between two marks, watchdog, link to the other board | lamp goes dark | still to be tested: nobody sleeps |

**Smoke is not on this list as an alarm:** the listed smoke and carbon monoxide alarms sound by themselves, also without this board.

About 28 contact inputs, 10 measuring inputs on each board.

## Outputs, each board

Siren with two contacts side by side; board 1 also the second sounder at the bed; bed shaker, if used; one lamp with words for each watch; one green lamp; isolated link to the other board; one contact for the phone message. One contact opens shore at the inlet when the frame is live. **Nothing else switches power, heating or doors.** Lamps and message carry no safety.

**One order of sounds:** out at once (battery gas, water, heat, 53 °C, dropped half, refrigerant) before "leave now" (cold) before lamps only.

## Current and days

Charged from both halves over a diode each. After the house has died:

| | Board 1, siren in the rooms | Board 2, siren at the bed |
| --- | --- | --- |
| Program and measuring | 40 mA | 30 mA |
| Loops and contacts | 35 mA | 20 mA |
| Watching current of the sirens, green lamp | 25 mA | 10 mA |
| **Together, quiet** | **100 mA, 2.4 Ah a day** | **60 mA, 1.4 Ah a day** |
| 4 hours of sound (ICD-13) | 14.6 Ah | 3.8 Ah |
| Battery, 80% left when old | 30 Ah, 24 usable | **12 Ah instead of 8,** 9.6 usable |
| **Quiet days, with 4 hours of sound left after** | **3.9** | **4.0** |

CALCULATED from the assumed currents, for alarm batteries at room temperature; cold ones last less. The gas and refrigerant detectors need far more; they have their own feed and are not in this sum. When it is lost, their contact opens and sounds.

## Places, first guess, ASSUMED, for layout to check against version 4

mm from the inside of the front wall, the sun wall and the house floor.

| Part | Where | Holds |
| --- | --- | --- |
| **Box 1** (board 1, 30 Ah, barriers), 300 x 300 x 130, about 6 kg | **New for floor plan 5:** inside above the front door; the old place went to the control cabinet (`wiring-plans.md`) | x 1,410 and 1,630, z 2,140 and 2,360, y 2,146 |
| **Box 2** (board 2, 12 Ah), 220 x 250 x 110, about 3 kg | Bed room, door wall, between stairs and bed ladder | x -450 and -300, z 1,900 and 2,100 |
| **Power bay,** 182 kg | Wall and floor points FP-15, FP-16 and FP-17 are right. **Two more: ties to the ceiling,** so that it cannot tip into the aisle | x 2,205 and 3,351, y 1,700, z 2,440 |
| **Four holes for the battery leads,** 32 mm each | Floor under the power bay, ahead of the cross-member at x 2,533 and of the fire floor, which stays whole | y 1,690; half A x 2,270 and 2,335; half B x 2,405 and 2,470 |
| Two holes for signals, 25 mm | the same | y 1,755; x 2,300 and 2,437 |

Every hole gets a gland against gas and fire. The leads run forward from the plugs, half A and half B in separate pipes. The rails' webs stand at y 352 and 1,794. **To check: the rail's inner flange;** if it reaches y 1,730 all six move together towards the aisle. The rear foot of the power bay at x 3,351 lies over the battery: its bolt must be blind.

Reviewed by a separate reader (Claude): loops melted together, a dropped half held up by the sun, and no input for 45 and 53 °C were the findings here; worked in, second reading still due.
