# Parts and prices, first list

**For the whole house, with what is missing: [whole-house.md](whole-house.md)** (2026-12-25). It joins the 44 lines below with the products named in later reports. To change a state, price or weight, edit `whole-house.yaml` and run `python bom/whole_house.py`.

Example parts for everything already chosen by type: `parts.csv`, 44 lines. **Research only.** Nobody was contacted, everything is still to be bought, and no part is chosen by being on this list. Prices were read on public pages on 2026-12-24 unless the line gives another date; "stored copy" means that an older copy of the page was read.

## Where the published figures differ from the design

A plus means heavier than the design counts. Weights are for all pieces of that line.

| Part | Published less design | Can it be booked? |
| --- | --- | --- |
| Two MidNite solar controllers instead of four Victron (E-03) | **+4 kg**, and 378 x 152 mm each instead of 186 x 130 | No, the electrical study counts it already (51 against 47 kg). The size matters for the bay |
| Refrigerator (K-01) | **+3 kg**; no price found. The one in stock with a price is 1,095 mm high, too tall to go under the counter | Yes |
| Two diesel cans (C-07), **out since 2026-12-25** | **+4.2 kg**, steel safety cans; the plan counts one can. 254 mm high, the box drawn is 190 | Yes, if this type is wanted (M-38) |
| Drinking water pump (W-02) | +1.7 kg | Only for this larger pump |
| Dehumidifier (C-05) | **-6.4 kg** | Only after a model is chosen |
| Fresh-air exchanger (C-04) | **-3.2 kg** | Only after its behaviour in frost is known |
| Toilet (W-12), 14 solar panels (E-07) | -1.4 kg each line | No, too small |
| Both climate units (C-01, C-02) | +14.5 kg in the shops | **No.** The garden unit's shop figure is the packed weight; the room unit's probably is too. The makers' sheets stay |

- **The tanks have to be made to size, stock ones fail to fit.** The 120 L tank read is 305 mm high; the interior plan has 190 mm for the waste tank and 150 mm for the grey tank. Both drinking tanks read are longer than the 1,110 mm drawn. Tanks made to order are the likely way; 4 to 5 weeks was read for one.
- **Weights that agree:** battery (but 483 mm wide, drawn 470), inverters, truck charger, Victron 150/35 controllers, diesel heater, water heater, flush pump, escape ladders.

## Parts that fall short of what the design needs

| Part | Problem |
| --- | --- |
| Smoke relay (S-02) | Works on 120 V house power only. So in a blackout smoke would no longer stop the fans, which run on 24 V (our conclusion) |
| Solar controllers (E-03) | Stated to 40 °C; the bay reaches 53 °C. One of four open conditions in DEC-024 |
| Spring valve (W-05) | Takes up to 25 s, 60 s in hard frost; the leak table counts on 8 s. A burst pipe would run about 30 s instead of 13 |
| Drinking water pump (W-02) | 3.8 bar; the frost valve allows 2.8. Only with its switch set lower |
| Tap mixing valve (W-06) | Needs 2.07 bar or more; the design runs between 1.4 and 2.7. Another make works from 0.1 bar |
| Water heater (W-01) | 1,440 W; the design now wants 750 W |
| Expansion vessel (W-07) | Far below 3 L, and rated to just 60 °C, the heater's own setting |
| Garden lamps (G-01) | 120 V AC and 2.9 µmol/J; the electrical design has 48 V DC, and the garden plan of DEC-021 counts on 3.2 (`params/th01.yaml` still 2.8). On 120 V they would add up to 760 W to the inverters. No 48 V bar was found |
| Small controllers (A-01) | Take 26 V at most, so a 24 V supply that can rise above that needs a converter |
| Phone alarm (A-04) | Own battery lasts 24 to 48 hours |
| Kitchen hood (C-06) | 190 cfm at most instead of 200, and no longer made |
| Eyewash (S-05) | Under 1 L instead of 15 minutes of rinsing (M-55) |
| Frost valve (W-04) | Opens at about 4 °C, the design says 3 °C |

What could replace them: [replacements.md](replacements.md).

## Cost so far

**About $26,800 for the 33 lines with a price in US dollars** (CALCULATED from `parts.csv`, E-04 left out because it replaces E-03). About $3,900 of it is for parts that fall short of what the design needs, so it will change. The price of the house is a different figure. Ten more lines have no price or one in another currency; the 14 solar panels alone are 9,366 Australian dollars. Nothing here covers trailer, body, windows, furniture, wiring, pipes, dosing machine, tools, tax or shipping. Several quantities are ASSUMED and say so. The largest lines are the six batteries ($8,826), the diesel heater ($3,524), the two inverters ($1,885) and the garden lamps ($1,640).

- **Out since 2026-12-25:** the diesel heater and the six packs, so the two largest lines here fall away ([whole-house list](whole-house.md)).
- **A record only:** another diesel heater of the same power at $1,358, in stock. Its page shows no listing for vehicles, which is why DEC-017 chose the dearer one. No substitute until that is shown.
- **Supply worries:** battery, truck charger, diesel heater, roof shutdown units, refrigerator, dehumidifier and toilet are sold out at the shops read. No US seller of the solar panel was found.

## Still to be filled in

The brief also asks for revision, detail level, spare parts and replacement times for every part, and a cheaper substitute for every special part. Those columns are missing or patchy here. Still to be looked up: breakers, transfer switches, surge guard, flow, level and salt sensors, load cells, plant channels, accumulators, shower valve, ground anchors, battery gas detector. No price was found for the fuse, water lamp (UV), spring valve, refrigerator, hob and ladder.

## Review

One separate reviewer opened 19 links and had 16 findings; all were acted on. The corrections were tested, second review still due. Links still to be opened a second time include battery, inverters, solar panels, climate units, toilet and alarms.

## Labels

- `price_label`, `mass_label`: SOURCED means that the page behind the link, or a page named in the same line, showed the figure. Everything is still to be weighed.
- `mass_basis`: `net`, `shipping`, or `not stated`. Only `net` can be compared with a design weight without doubt.
- `size_mm` is converted from inches where the page gave inches.
- `python -m pytest tests/test_bom.py` checks the form and the sums; whether a price is still true has to be looked up.
