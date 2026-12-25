# Daily electricity without the garden

Written by `daily.py` from `loads.yaml`. CALCULATED, kWh a day taken from the battery. Most watts are ASSUMED.

| Line | Load list today | With better guesses | After changes |
| --- | --- | --- | --- |
| hot water | 1.83 | 1.83 | 1.83 |
| cooking | 1.29 | 0.97 | 0.75 |
| refrigerator | 0.78 | 0.78 | 0.51 |
| air exchanger | 0.77 | 0.77 | 0.77 |
| bed fan | 0.13 | 0.13 | 0.13 |
| other small fans | 0.15 | 0.15 | 0.15 |
| water valves held open | 0.76 | 0.76 | 0.20 |
| dish and server | 1.21 | 0.76 | 0.53 |
| lights and chargers | 0.56 | 0.56 | 0.56 |
| small controllers | 0.59 | 0.59 | 0.59 |
| alarms, sensors, escape lights | 0.69 | 0.69 | 0.69 |
| drinking pump | 0.13 | 0.13 | 0.13 |
| contactor coils | 0.38 | 0.38 | 0.29 |
| standby of packs and converters | 0.36 | 0.36 | 0.36 |
| inverters idle | 0.53 | 0.53 | 0.33 |
| **Sum before heating, cooling, drying, frost** | **10.2** | **9.4** | **7.8** |

| Change | Saves | Extra kg | Extra $ | kWh a day per kg | kWh a day per $100 | State |
| --- | --- | --- | --- | --- | --- | --- |
| Water valves that hold with little power | 0.56 | 0.5 | 760 | 1.12 | 0.07 | plumbing agrees, with conditions |
| Air exchanger with good fans | 0.52 | -4 | ? | lighter | no price | not yet |
| Refrigerator Dometic NRX 130E | 0.28 | -5 | 1293 | lighter | 0.02 | buyable |
| Dish off for 8 hours at night | 0.23 | 0.1 | 30 | 2.25 | 0.75 | buyable |
| Pressure cooker beside the hob | 0.22 | 3.7 | 108 | 0.06 | 0.20 | buyable |
| Inverter B off when nothing needs it | 0.20 | 0 | 30 | no weight | 0.66 | electrical decides |
| Battery contactors that hold at 2 W | 0.10 | 0 | 0 | no weight | no cost | electrical decides |
| **All but the exchanger** | **1.57** | -0.7 | 2221 | | | |

Yearly average, kWh a day. Roof after 4% lost in and out of the battery. The halves share the roof equally and run apart.

| City | Roof | Load list today | With better guesses | After changes | Short | Half A short | Half B short | Short, also with the exchanger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Denver | 9.5 | 13.0 | 12.2 | 10.6 | 1.1 | 2.4 | -1.3 | 0.6 |
| Minneapolis | 7.4 | 14.6 | 13.8 | 12.2 | 4.8 | 4.6 | 0.2 | 4.3 |
| Seattle | 7.0 | 12.0 | 11.2 | 9.7 | 2.6 | 2.5 | 0.1 | 2.1 |
| Phoenix | 11.3 | 14.6 | 13.8 | 12.2 | 0.9 | 1.6 | -0.7 | 0.4 |
| Atlanta | 8.7 | 13.5 | 12.7 | 11.2 | 2.4 | 2.0 | 0.4 | 1.9 |

Roof by month, kWh a day, typical year, 75% of the label (electrical counts 78%). Bold: less than the 8.2 needed BEFORE any heating, cooling or drying.

| City | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Months short |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Denver | **5.1** | **7.4** | 9.1 | 11.5 | 12.6 | 13.3 | 13.7 | 12.0 | 10.6 | **8.1** | **5.5** | **4.4** | 5 |
| Minneapolis | **3.1** | **5.5** | **7.6** | 8.9 | 11.5 | 11.2 | 12.0 | 10.1 | 8.4 | **5.7** | **3.4** | **2.2** | 6 |
| Seattle | **2.2** | **3.4** | **5.6** | 8.6 | 11.1 | 12.2 | 13.6 | 10.0 | **7.5** | **4.6** | **2.5** | **1.6** | 7 |
| Phoenix | **6.6** | 8.7 | 10.6 | 14.2 | 15.5 | 16.2 | 15.0 | 13.2 | 11.7 | 9.9 | **7.3** | **6.1** | 3 |
| Atlanta | **5.4** | **6.6** | 8.9 | 10.7 | 10.8 | 12.3 | 11.9 | 11.1 | 9.3 | 8.3 | **6.0** | **4.9** | 4 |
