# Status of the mismatches

Made by `python interfaces/check.py --write` from `mismatches.yaml`; do not edit. 24 open, 1 decided, 0 closed. *Decided* means the design files do not show it yet.

| No. | Mismatch | Owner | Status | In the design files | Decision | Proof |
| --- | --- | --- | --- | --- | --- | --- |
| M-01 | no lock between backup heater and extraction fans (safety) | climate, electrical | open | not calculable |  | IT-02 |
| M-02 | refrigerant in the closed garden above the limit (safety) | climate | open | not calculable |  | IT-03 |
| M-04 | no level sensors for the dosing machine (safety) | garden | open | still there |  | IT-07 |
| M-16 | chlorine aboard with acid (safety) | water | open | not calculable |  | IT-04 |
| M-20 | hot water below 60 °C in the saving modes (safety) | water | open | not calculable |  | IT-05 |
| M-22 | inverters above the machine with acid and nitrate salts (safety) | layout, electrical | decided | not calculable | The inverters and the dosing machine are not stacked in the version that gets drawn (project coordinator, 2026-12-24). The new place is not chosen. | IT-01 |
| M-23 | nothing stops an empty water heater from getting power (safety) | water, electrical | open | not calculable |  | IT-06 |
| M-03 | flow of the fresh-air fans at 15 W not stated | climate | open | not calculable |  | IT-13 |
| M-05 | a lost batch does not fit in the waste tank | water, electrical | open | still there |  | IT-09 |
| M-06 | water pump and main valve on different halves | electrical | open | still there |  | IT-16 |
| M-07 | drinking and nutrient pumps go off at 35% charge | electrical | open | still there |  | IT-16, IT-19 |
| M-08 | 24 V supply B smaller than its loads together | electrical | open | still there |  | IT-18, IT-20 |
| M-09 | water heater 1440 or 750 W | water | open | still there |  | IT-18 |
| M-10 | changing water hardness stops the dosing machine | water, garden | open | not calculable |  | IT-10 |
| M-11 | feed tank smaller than a large delivery | garden, controls | open | not calculable |  | IT-08 |
| M-12 | dosing water in the waste sum too small | water | open | still there |  | IT-09 |
| M-13 | loads missing from the electrical list | water, climate, garden, electrical | open | not calculable |  | IT-18, IT-19 |
| M-14 | one inverter over its limit with the climate unit at its most | electrical | open | still there |  | IT-18 |
| M-15 | no drying after one inverter is lost | electrical | open | not calculable |  | IT-14 |
| M-17 | coil water older than 24 hours | water | open | not calculable |  | IT-11 |
| M-18 | nobody holds the nutrient water at 18 to 22 °C | garden, climate | open | not calculable |  | IT-15 |
| M-19 | garden pump on the road or not | garden | open | not calculable |  | IT-16 |
| M-21 | four or five water zones | water | open | not calculable |  | IT-17 |
| M-24 | dosing machine may run at night | garden, controls | open | not calculable |  | IT-21 |
| M-25 | feed tank runs empty in Away | water, garden | open | not calculable |  | IT-11 |
