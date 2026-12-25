# Question sheet: electrical

**For:** a licensed electrician with solar, battery and RV work; an electrical engineer for the 48 V side. **Rules:** SAF-01, 02, 09, 39, SYS-003, 006, 007.

**Status: Concept. Not ready to send.** We have read none of the codes (NFPA 70 articles 551, 690, 706; NFPA 1192).

## What you receive

| Item | Now | Must be ready first |
| --- | --- | --- |
| One-line diagram, protection study, wire list | `electronics/power/`, `reports/gate-1/electrical.md`, DEC-024 | Lengths on the chosen plan |
| Fault table for charging and frost | `reports/gate-3/charge-faults.md` on `gate3/charge-faults` | A draft that passes |
| Earth-fault table, with the voltage a person can touch | None | To be made |
| Part list with listings | About three quarters of the parts priced, many listings missing | Listing number for each |
| Place of battery and power bay, fire barrier | Drawn for an older plan | Chosen plan |

## What we already know is wrong or thin

- **No listed arc detector and no listed ground-fault device for our solar voltage was found.** If none exists we fall back to an all-in-one inverter.
- **Frost protection fails on paper in both drafts:** one stuck part can let a frozen battery charge.
- The pack's system listing (UL 9540) is with another inverter. The solar panels show no US listing on their sheet.
- Pack resistance is not published, so the 12 kA short-circuit figure is a worst guess.
- A ground panel lead on wet grass carries about 116 V.

## Questions

| No. | Question | Answer, reason |
| --- | --- | --- |
| E1 | Which code applies to a house on wheels that stands on private land, on a camp site, and in a street? | |
| E2 | Will you accept this battery, inverter and solar set together, or must we buy one listed set? Which? | |
| E3 | What replaces the missing arc and ground-fault protection? If nothing does, say so. | |
| E4 | Are fuses, disconnects and wire sizes right, also at -30 and +50 °C and with one half dead? | |
| E5 | Is the bond between frame, metal parts, both halves and shore power right? Where does the one earth link sit? | |
| E6 | Can wrong shore wiring, a generator or a truck lead make any metal part live? | |
| E7 | Does the frost lock stop every source with any one part broken? | |
| E8 | What does the battery do if the packs switch off in full sun? | |
| E9 | Are the eight loose ground panels acceptable with visitors and children near? | |
| E10 | Does the red switch leave anything alive that a fire fighter could touch? What must the sign outside say? | |
| E11 | May the dosing machine and water pipes stay where they are drawn? | |
| E12 | Which measurements do you want before first power, and which each year? | |
| E13 | What stops the voltage peak when the packs switch off, and is a relay fast enough? | |
| E14 | Which surge and lightning protection does it need, on the solar, shore and data side? Do people stay inside in a thunderstorm? | |

**Counts as a change:** any battery, inverter, controller, fuse or wire size, place of the battery, number of panels.
