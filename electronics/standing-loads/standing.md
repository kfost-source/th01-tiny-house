# Standing loads: results

Written by `standing.py` from `loads.yaml`. kWh a day out of the battery. Days normal/saving/hookup a year, SIMULATED, five habits, water kept hot. Won and saved: mean of five cities; in the last three rows ('and ...') against the row 'with the forgotten loads', while their kWh stay against the first row. Twin's line: the same kWh times the twin's days for 0.1 kWh, counted without the habits.

Share of hours in which the rooms' climate unit has nothing to do and the air is over 5 °C: Denver 28%, Minneapolis 33%, Seattle 52%, Phoenix 29%, Atlanta 48%.

| Load | W | kWh a day | Known from | Owner | Protects people | In the table before |
|---|---|---|---|---|---|---|
| alarms, gas and water sensors, escape lights | 25.5 | 0.70 | ASSUMED | electrical and controls | yes | yes |
| small controllers and their sensors | 22 | 0.61 | ASSUMED | controls | partly | yes |
| refrigerator | 18.75 | 0.52 | counted | daily power | no | yes |
| water heater keeping hot | 19 | 0.50 | counted | plumbing | yes | yes |
| tap valves held open | 18 | 0.50 | ASSUMED | plumbing | partly | yes |
| air exchanger | 16 | 0.42 | ASSUMED | climate | yes | yes |
| standby of battery packs and 24 V converters | 15 | 0.37 | sheet | electrical | no | yes |
| two inverters at rest | 13.75 | 0.34 | sheet | electrical | no | yes |
| battery and solar contactors | 12 | 0.29 | ASSUMED | electrical | yes | yes |
| home server | 8.9 | 0.24 | ASSUMED | home server | no | yes |
| two climate units waiting | 6.25 | 0.16 | ASSUMED | climate | partly | no |
| other small fans, average | 5.4 | 0.15 | ASSUMED | climate | partly | yes |
| solar controllers at rest | 6 | 0.15 | ASSUMED | electrical | no | yes |
| drinking pump, average | 5 | 0.14 | ASSUMED | plumbing | no | yes |
| phone network router | 3 | 0.08 | sheet | network | partly | yes |
| bed door holder | 3 | 0.08 | sheet | bed fire | yes | no |
| earth-leak sensors on the roof leads | 3 | 0.08 | ASSUMED | electrical | yes | no |
| bed fan, average | 2.1 | 0.06 | ASSUMED | climate | yes | yes |

| Step | kWh a day less | Denver | Minneapolis | Seattle | Phoenix | Atlanta | normal days won | hookup days saved | twin's line, both |
|---|---|---|---|---|---|---|---|---|---|
| five habits, as counted | 0.0 | 202/51/113 | 101/85/179 | 127/47/191 | 138/125/103 | 82/126/158 | 0.0 | -0.0 | 0.0 / 0.0 |
| two climate units waiting | -0.16 | 199/53/114 | 94/87/184 | 123/46/197 | 132/122/112 | 75/125/165 | -5.4 | -5.7 | -4.9 / -5.3 |
| bed door holder | -0.08 | 200/53/113 | 97/89/180 | 125/46/195 | 135/121/110 | 78/124/164 | -3.0 | -3.4 | -2.5 / -2.6 |
| earth-leak sensors on the roof leads | -0.08 | 200/53/113 | 97/89/180 | 125/46/195 | 135/121/110 | 78/124/164 | -3.0 | -3.4 | -2.5 / -2.6 |
| solar controllers at rest | 0.11 | 204/52/110 | 107/83/176 | 130/48/188 | 144/128/94 | 88/125/153 | 4.4 | 4.5 | 3.3 / 3.5 |
| drinking pump | 0.08 | 203/53/110 | 104/84/177 | 130/47/189 | 142/128/96 | 85/127/154 | 2.9 | 3.7 | 2.5 / 2.6 |
| two MG battery boxes in place of the old packs | -0.25 | 197/53/116 | 91/90/185 | 122/45/198 | 130/115/121 | 73/122/171 | -7.4 | -9.3 | -7.4 / -7.9 |
| taps shut from 22 to 6 h, a button opens them | 0.15 | 207/51/108 | 108/84/174 | 132/47/186 | 149/123/94 | 88/126/152 | 6.8 | 6.0 | 4.6 / 4.9 |
| travel and garden controllers asleep | 0.11 | 204/52/110 | 107/83/176 | 130/48/188 | 144/128/94 | 88/125/153 | 4.4 | 4.5 | 3.3 / 3.5 |
| relay coils held with less current | 0.07 | 203/52/110 | 102/86/177 | 129/46/190 | 140/129/97 | 85/126/155 | 2.1 | 2.9 | 2.0 / 2.2 |
| other four controllers on frugal boards | 0.11 | 204/52/110 | 107/83/176 | 130/48/188 | 144/128/94 | 88/125/153 | 4.4 | 4.5 | 3.3 / 3.5 |
| climate units cut off while idle | 0.06 | 203/51/112 | 101/86/178 | 128/48/189 | 139/127/99 | 86/125/154 | 1.6 | 2.2 | 1.9 / 2.0 |
| inverters in the maker's economy setting | 0.07 | 203/52/110 | 103/85/178 | 130/46/190 | 140/128/97 | 85/126/154 | 2.3 | 2.9 | 2.0 / 2.2 |
| frugal small computer as home server | 0.1 | 205/51/110 | 105/85/176 | 130/47/188 | 144/126/96 | 85/127/154 | 3.8 | 4.1 | 3.1 / 3.3 |
| with the forgotten loads and the better figures | -0.14 | 199/53/114 | 95/89/182 | 123/46/196 | 134/121/111 | 75/127/164 | -4.7 | -4.5 | -4.1 / -4.4 |
| the same with two MG battery boxes | -0.38 | 195/51/119 | 85/93/187 | 118/47/201 | 123/117/126 | 67/123/176 | -12.4 | -13.1 | -11.5 / -12.3 |
| and what is decided, provisional | 0.21 | 207/50/109 | 109/84/173 | 132/47/186 | 148/130/88 | 92/124/150 | 12.4 | 12.2 | 10.5 / 11.2 |
| and the taps shut at night | 0.37 | 211/54/101 | 117/81/168 | 135/51/180 | 158/129/79 | 97/129/140 | 18.3 | 19.7 | 15.0 / 16.2 |
| and frugal boards for the safety controllers | 0.48 | 214/53/99 | 123/78/165 | 138/51/177 | 162/128/76 | 104/126/135 | 22.9 | 22.9 | 18.3 / 19.7 |
