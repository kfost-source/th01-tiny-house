# Status of the mismatches

Made by `python interfaces/check.py --write` from `mismatches.yaml`; do not edit. 15 open, 7 answered, 6 decided, 0 closed. Rows FM-... are in [safety/fmea.csv](../safety/fmea.csv), explained in [the failure analysis](../reports/gate-3/failure-analysis.md). *Answered*: the owner has an answer on paper, still to be pushed and verified. *Decided*: chosen, but the design files do not show it yet.

| No. | Mismatch | Owner | Status | In the design files | Decision | Proof | Failure analysis |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M-01 | no lock between backup heater and extraction fans (safety) | climate, electrical | answered | not calculable | Electrical, 2026-12-24: The backup heater cannot start until the feed to hood and shower fan is proven off, and that stays off until the heater has cooled. Relay not chosen. | IT-02 | FM-C16, FM-C17 |
| M-02 | refrigerant in the closed garden above the limit (safety) | climate | open | not calculable |  | IT-03 | FM-C18, FM-C19 |
| M-04 | no level sensors for the dosing machine (safety) | garden | decided | still there | Project coordinator, 2026-12-24: a small unit between our level sensors and the unchanged machine gives the feeding permit through the level signal. Food thread designs it, controls sends the permit. The sensors themselves are not chosen. | IT-07 | no row |
| M-16 | chlorine aboard with acid (safety) | water | open | not calculable |  | IT-04 | no row |
| M-20 | hot water below 60 °C in the saving modes (safety) | water | open | not calculable |  | IT-05 | FM-W12 |
| M-22 | inverters above the machine with acid and nitrate salts (safety) | layout, electrical | decided | not calculable | The inverters and the dosing machine are not stacked in the version that gets drawn (project coordinator, 2026-12-24). The new place is not chosen. | IT-01 | no row |
| M-23 | nothing stops an empty water heater from getting power (safety) | water, electrical | answered | not calculable | Electrical, 2026-12-24: A water probe at the top of the tank must hold a relay, or the heater gets no power. Relay and probe not chosen. TO CHECK: one stuck relay or probe (IT-06). | IT-06 | FM-W13 |
| M-27 | one blocked overflow can flood the garden feed tank's open drop (safety) | water | open | not calculable |  | IT-12 | FM-W18 |
| M-28 | smoke stops the air fans and carbon monoxide drives them to full (safety) | controls, climate | open | not calculable |  | IT-22 | FM-K15, FM-K16, FM-K18 |
| M-03 | flow of the fresh-air fans at 15 W not stated | climate | open | not calculable |  | IT-13 | FM-C04, FM-C05 |
| M-05 | a lost batch does not fit in the waste tank | water, electrical | decided | still there | Controls and project coordinator, 2026-12-24: no feeding permit at 95% waste, and a batch starts only with 33 L free. The permit goes through the level signal (M-04 unit). Cutting feed pump P-501 is the emergency stop only; water and electrical add a direct level switch. | IT-09 | FM-W19 |
| M-06 | water pump and main valve on different halves | electrical | answered | still there | Electrical, 2026-12-24: Main valve and drinking pump both on half A; one link moves both to B. | IT-16 | FM-P02, FM-P03, FM-W01 |
| M-07 | drinking and nutrient pumps go off at 35% charge | electrical | answered | still there | Electrical, 2026-12-24: The drinking pump is never switched off. Garden pumps run down to 12%, at quarter time below 35%. TO CHECK by the food thread: whether plants on a thin film stand quarter time. | IT-16, IT-19 | FM-P03, FM-W24 |
| M-08 | 24 V supply B smaller than its loads together | electrical | answered | still there | Electrical, 2026-12-24: A second 24 V supply for the dosing machine. The flush pump shares it and is locked out during a batch. TO CHECK: a batch takes about 28 minutes in the simulator, and the toilet could not be flushed for that long. | IT-18, IT-20 | FM-P12 |
| M-09 | water heater 1440 or 750 W | water | open | still there |  | IT-18 | no row |
| M-10 | changing water hardness stops the dosing machine | water, garden | open | not calculable |  | IT-10 | no row |
| M-11 | feed tank smaller than a large delivery | garden, controls | decided | not calculable | Controls and project coordinator, 2026-12-24: one draw stays at 25 L or 5 minutes at most; one delivery at most 20 L, with a pause between, because the unit of M-04 never shows more free room. First filling uses 'allow long draws', 30 minutes. | IT-08 | no row |
| M-12 | dosing water in the waste sum too small | water | open | still there |  | IT-09 | no row |
| M-13 | loads missing from the electrical list | water, climate, garden, electrical | open | not calculable |  | IT-18, IT-19 | no row |
| M-14 | one inverter over its limit with the climate unit at its most | electrical | answered | still there | Electrical, 2026-12-24: A current relay on the room unit holds the water heater off. Relay not chosen. | IT-18 | FM-P09 |
| M-15 | no drying after one inverter is lost | electrical | answered | not calculable | Electrical, 2026-12-24: Room unit and dehumidifier may share one inverter, 2,080 W. TO CHECK: that is under the 2,200 W at 40 °C but over the 1,940 W an inverter gives in the hottest power bay. | IT-14 | FM-C14, FM-P09 |
| M-17 | coil water older than 24 hours | water | open | not calculable |  | IT-11 | no row |
| M-18 | nobody holds the nutrient water at 18 to 22 °C | garden, climate | open | not calculable |  | IT-15 | no row |
| M-19 | garden pump on the road or not | garden | decided | not calculable | Controls, 2026-12-24: the loop pump runs on the road, 24 V from half B, with at most 25 L in the garden tank. Water still has to write it into its Travel mode. | IT-16 | no row |
| M-21 | four or five water zones | water | open | not calculable |  | IT-17 | no row |
| M-24 | dosing machine may run at night | garden, controls | decided | not calculable | Controls and project coordinator, 2026-12-24: feeding from 8 to 20 h only, by the permit through the level signal. | IT-21 | no row |
| M-25 | feed tank runs empty in Away | water, garden | open | not calculable |  | IT-11 | no row |
| M-26 | what the voltage relay switches off | electrical, controls | open | not calculable |  | IT-16 | FM-K04 |
