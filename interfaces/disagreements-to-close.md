# Record: cold nights on battery, and how the points were sorted

2026-12-28. **The live list is [disagreements-status.md](disagreements-status.md); who answers what is in [owed.md](owed.md).** This page held one ready sentence for each open point in December 2026; the sentences are in main now or were replaced by a decision, and the older text stays in the repository's history. What still counts from it is one sum.

## How long the battery warms the house

The rule comes first: **nobody sleeps on battery with a forecast low under 10 °C, and today every night on battery is refused** until the night switch is built and tried (DEC-069). This sum only shows why.

At -15 °C, both batteries together (23.6 kWh, DEC-055) from full to empty: 17.4 hours new, 13.9 aged, 7.0 aged with one of the two units dead. Without the lock 10.0, 8.0 and 4.0 hours. Such a night takes about 14 kWh, more than the roof brings on most winter days.

CALCULATED by `sim/interfaces/cold_night.py` from ASSUMED loads; the older page took 27 kWh. Emptying a battery to the end is outside every rule here: the alarm wakes at 40% on battery and the climate units go off at 35 and 25%.
