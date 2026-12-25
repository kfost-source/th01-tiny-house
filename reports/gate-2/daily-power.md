# Living from six roof panels, without the garden

**Answer: no city closes, not even as a yearly average.** After every change below the house is still short by 0.5 to 0.7 kWh a day in Phoenix and Denver, about 2 in Atlanta and Seattle, 4.4 in Minneapolis. Real products save about 2 kWh a day, 7 kg lighter, for about $3,000. Of that, $2,050 is a refrigerator and a fresh-air exchanger that must be bought anyway.

**The starting figure was too low.** The yearly balance counted about 7 kWh a day before heating, cooling, drying and frost. The load list, added up line by line, gives 10.2. Electrical's first check agrees with the load list (about 9.8) and is redoing its table. This report uses the load list.

All watts of today's design are ASSUMED unless said. Savings are CALCULATED from data sheets. Everything is still to be measured and bought.

## What to change

kWh a day taken from the battery. Tables: [`daily.md`](../../electronics/daily-power/daily.md).

| | Change | Saves | Weight | Price | kWh a day per kg | kWh a day per $100 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Battery contactors that hold at 2 W** instead of 4 | 0.10 | 0 | 0 | no weight | no cost |
| 2 | **Dish off for 8 hours at night** | 0.23 | +0.1 kg | $30 | 2.3 | 0.75 |
| 3 | **Inverter B off** when nothing needs it | 0.20 | 0 | $30 | no weight | 0.66 |
| 4 | **Pressure cooker** beside the hob | 0.22 | +3.7 kg | $108 | 0.06 | 0.20 |
| 5 | **Water valves that hold with little power** | 0.56 | +0.5 kg | $760 | 1.1 | 0.07 |
| 6 | **Refrigerator** of 75 L, Dometic NRX 80E | 0.37 | -12 kg | $940 | lighter | 0.04 |
| 7 | **Fresh-air exchanger** RenewAire EV Premium S | 0.36 | +0.5 kg | $1,106 | 0.7 | 0.03 |
| | **Sum** | **2.0** | **-7 kg** | **$2,974** | | |

The order is by price. By weight the refrigerator, inverter and contactors come first, then dish and valves; the cooker comes last. **The valves save the most.** Refrigerator and exchanger are worth it because both must be bought anyway: the planned ones are sold out or no longer made.

**Another 0.8 is no saving, only a better guess:** the dish draws about 25 W instead of 42 (0.45), and cooking for two takes about 0.9 kWh instead of 1.2 (0.32).

## Does it close?

kWh a day, average over the year. Heating, cooling and roof are electrical's figures, SIMULATED, review still due. 4% is lost in and out of the battery.

| City | Roof | Load list today | With better guesses | After changes 1 to 7 | Short |
| --- | --- | --- | --- | --- | --- |
| Denver | 9.5 | 13.0 | 12.2 | 10.2 | **0.7** |
| Minneapolis | 7.4 | 14.6 | 13.8 | 11.8 | **4.4** |
| Seattle | 7.0 | 12.0 | 11.2 | 9.2 | **2.2** |
| Phoenix | 11.3 | 14.6 | 13.8 | 11.8 | **0.5** |
| Atlanta | 8.7 | 13.5 | 12.7 | 10.7 | **2.0** |

- **Months are worse than the average.** 7.4 kWh a day remain before any heating, cooling or drying. The roof does not even bring that in 4 months in Denver, 6 in Minneapolis, 7 in Seattle, 3 in Phoenix and 4 in Atlanta. Phoenix probably also falls short in high summer, when most of its cooling runs. Then the house needs a post, the truck or the stricter saving mode. A balance by month with heating and cooling is electrical's next run.
- **The two battery halves run apart, and half A carries too much.** After the changes A is short by 2.0 in Denver and 1.2 in Phoenix while B has 1.4 and 0.8 to spare. Either loads move to B, or the small isolated link between the halves (electrical's own idea) carries it over. Moving loads to B works against switching inverter B off.
- **Not in the sums:** the internet router (1.3 to 12 W, 0.03 to 0.3 kWh) and two solar controllers at rest (about 0.15 kWh).

## Each item

### Dish and server: 45 W, day and night

| | Watts | Note |
| --- | --- | --- |
| Starlink Mini, awake | 25 to 40, [maker](https://starlink.com/public-files/specification_sheet_mini_x.pdf); owners measure [about 20](https://faroutride.com/starlink/) | in the design |
| Starlink Mini, sleep schedule | [11 to 15](https://www.dishyminimounts.com.au/blogs/starlink-mini-guides/starlink-mini-sleep-schedule-vs-disconnect-power), owners' figures | so cut its power instead |
| Phone-network router, Teltonika RUT241 | [1.3 idle, 3.3 at most](https://wiki.teltonika-networks.com/view/RUT241_Power_Consumption), 0.13 kg, [$239](https://westwardsales.com/teltonika-rut241-lte-router) | needs a phone plan and coverage |

**Choice:** cut the dish's power at night. It takes 2 to 5 minutes to come back. **Condition:** warnings to a phone far away must still get out, so the router with the phone network stays on. The network study already plans one; its price and phone plan are not in the $30. Alarms inside the house do not use the dish. With a phone network, running the dish only 4 hours a day saves about another 0.34.

### Water valves held open: 28 W

Four valves shut by themselves when power fails, so something must hold them open: the main valve at the tank, a quick house valve and two hot valves. Today: a [Belimo LF24](https://content.greenheck.com/public/DAMProd/Original/10002/LF_Actuators.pdf) spring motor (2.5 W holding), a 9 W solenoid and two hot ones of about 8 W, still to be measured.

| | Holds at | Shuts | Note |
| --- | --- | --- | --- |
| Spring motor, [Belimo TFB24](https://www.belimo.com/mam/general-documents/datasheets/en-us/belimo_TFB24_datasheet_en-us.pdf) | 1.3 W | under 25 s, under 60 s at -30 °C | 0.83 kg, [$216](https://www.boilerwarehouse.com/products/belimo-tfb24). The sheet is for air dampers: Belimo itself must list it for the valve body |
| Solenoid, [Bürkert 6281 with kick and drop coil](https://www.burkert.com/en/Media/plm/DTS/DS/ds6281-evstandard-eu-en.pdf) | 0.6 or 2 W | 0.2 to 4 s by size | [£137](https://www.valvesonline.co.uk/burkert-6281-brass-nc-solenoid-valve-with-kick-drop-coil.html); needs 0.5 bar to open fully, so only behind the pump |
| Latching valve | 0 | **stays open without power** | out, breaks the leak rule |

**Choice:** the spring motor for the main valve, solenoids that pull hard and then hold low for the three quick ones: 7.3 W. **Plumbing agrees, if:**

- Relay and hot valve together shut within 2 seconds, measured. The main valve may take 25.
- The trip's contact sits between the module and the coil, so a dead module cannot hold a valve open. No plain diode across the coil.
- The two hot valves are of different make, with separate modules.
- The coil is the valve maker's own, or tested hot, cold, at low voltage and shaken. Dropping shut on a bump is safe.
- **The Bürkert 6281 is only a candidate, for the house valve alone.** The hot valves must open and shut with no pressure across them, which this kind cannot. For them a direct type with a low holding coil must still be found, so about half of this saving is not backed by a product yet.
- Drinking-water approval for the US is still to be found for it.

### Cooking: 1.2 kWh

- **Homes in Michigan** used about [330 kWh a year](https://slipstreaminc.org/sites/default/files/documents/publications/michigan-induction-cooktop-field-study-pilot.pdf) on the induction top, ovens not included, three people on average: about 0.6 a day for two.
- **Per person and meal,** middle values from [homes in Africa and Asia](https://mecs.org.uk/wp-content/uploads/2023/03/Comparing-energy-consumption-and-costs-from-cooking-across-the-MECS-programme.pdf): pressure cooker 0.05 kWh, induction 0.08, hotplate 0.10.
- Our menu has dried beans, rice and lentils, and everything is cooked at home. So 0.9 is counted with the hob alone (ASSUMED). The cooker takes off 0.03 per person and meal, 0.2 a day at best.

**Choice:** a 3-quart electric pressure cooker for beans, rice and stews, 700 W, [3.7 kg](https://homegearinsider.net/roundups/electric-pressure-cookers-roundups/the-20-electric-pressure-cookers-wed-actually-buy-for-2026/), [about $108](https://trackpin.co/p/B08F31F4M3). It also lets less steam into the room. **Never with the hob on the same circuit at the same time:** together 2,500 W, more than its 20 A and more than inverter B gives when hot. It needs its own circuit, cut by the same smoke alarm, and a lock so that only one of the two runs.

### Refrigerator: 29 W on average

| | kWh a day | Weight | Price |
| --- | --- | --- | --- |
| [Dometic NRX 130E](https://media.dometic.com/externalassets/09-0904-090426-090426010_9620001839_118110.pdf), 126 L | 0.37 at 25 °C standing free (sister model); 0.64 at 32 °C built in | 25 kg | [$1,293, in stock](https://www.sierraparts.com/products/dometic-nrx-130e-refrigerator) |
| [Isotherm Cruise 130 Elegance](https://bcoolengineering.com/wp-content/uploads/2025/01/CAT_IWM_ENG_2025_SINGLE.pdf), 130 L | 0.42 at 25 °C | 27 kg | [from $1,870, sold out](https://defender.com/en_us/isotherm-cruise-130-elegance-refrigerator-freezer) |
| [SunDanzer 165](https://www.warehouseappliance.com/product/solar-electric-refrigerators/solar-freezers-and-refrigerators/sundanzer-dc-165-liter-solar-refrigerator/), chest | 0.30 at 21 °C, 0.42 at 32 °C | 66 kg packed | $1,239 |
| **[Dometic NRX 80E](https://www.sierraparts.com/products/dometic-nrx-80e-refrigerator), 75 L** | 0.30 at 25 °C standing free (sister model); 0.47 at 32 °C built in | 18 kg | $940, in stock |
| [Isotherm Cruise 85 Elegance](https://defender.com/en_us/isotherm-cruise-85-elegance-refrigerator-freezer), 85 L | 0.37 at 25 °C | 24 kg | from $1,663, sold out |
| [Vitrifrigo C85i](https://www.svb24.com/en/vitrifrigo-c85i-refrigerator-85-ltr-black.html), 85 L | no daily figure found | 25 kg | €823 |
| Today: Dometic CRX 110E | none found | 30 kg | sold out |

**Choice:** layout has moved to about 80 L. Of that size the NRX 80E is the lightest and the most frugal, counted at 0.37. It needs its air gaps behind and above; without them it moves toward 0.47. It is 625 mm high, 475 wide and 537 deep. The 126 L model would use 0.08 more and weigh 7 kg more. **Whether 75 L hold the garden's harvest and food for two is for layout and garden to say.**

### Inverters: 22 W idle, two units

| | Idle | Verdict |
| --- | --- | --- |
| Two MultiPlus-II 48/3000 as planned | [11 W each](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/technical-specifications-mp-ii-120v.html) | 0.53 kWh a day |
| **B off, a relay on the maker's [on/off terminals](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/operation.html)** | A 11 W, B about 6 h a day (ASSUMED, longer where it is hot or damp) | **choice, saves 0.20** |
| Maker's search mode | 2 W | it wakes only for a large enough load, so small ones may never start; not for A |
| Maker's saving mode "AES" | 7 W | saves 0.1 for each inverter; only after a test with the climate units |
| A small inverter beside them, [Phoenix 48/1200](https://www.currentconnected.com/product/victron-48v-phoenix-1200va-inverter) | 12 W | saves nothing, 7 kg |

The idle loss is real, but less than expected: half of it at most can go. The rest of the loss is conversion: about 0.4 kWh in the 24 V supplies.

**Conditions for switching B off:**

- It must be on for the hob, cooker, hood, dryer and second climate unit, and whenever a post or the truck charges the house through it. Whether a switched-off unit still charges is still to be found in the manual.
- The relay sits in series with the red switch and the smoke stop, so it can only switch off. A hand switch wakes B without any computer, because B is the spare for A.
- No alarm may hang on 120 V, neither on B nor on A. The smoke relay S-02 needs 120 V; the plan already asks for a 12 or 24 V one instead.

### Contactors: 16 W

They are held closed by power so that they open when it fails. **That stays, and latching types are out for the same reason.** The usual sealed ones with two coils hold at [1.7 to 2.3 W](https://www.mouser.com/datasheet/2/657/sensata_gigavac_gv200_series_open_contactors_datas-3074934.pdf); the two at the battery are counted at 4 W, so 0.1 kWh can go. **Opening the solar ones at night is out:** after a safety stop solar must stay off until a person switches it on, and a clock that closes it each morning could get around that. It would save only 0.1.

### Fresh-air exchanger: 30 W

The study's unit, Panasonic FV-10VEC2, is [no longer made since May 2026](https://www.supplyhouse.com/Panasonic-FV-10VEC2-Panasonic-Intelli-Balance-100-Energy-Recovery-Ventilator-ERV-30-100-CFM-Standard-Plug-In-Cold-Climate-FV-10VEC2). Its successor is compared in [air-exchanger](air-exchanger.md): RenewAire EV Premium S, about 16 W with easy ducts. It still needs a silencer, and in frost a preheater: 78 kWh a year in Minneapolis, 8 in Denver, not in the table above.

### Left alone

- **Bed fan and alarms, 30 W together:** not touched. People's fresh air stays at 15 L/s, 10 at the bed.
- **Small controllers, 22 W:** with controls. The idea "main computer sleeps" cannot bring 0.7 kWh: that computer draws about 3 W, 0.07 kWh a day.
- **Hot water, 1.7:** with plumbing.
- **Lights, about 0.5:** no product looked up.

## Side effects and limits

- Machines indoors warm the rooms. Less waste heat means a little more heating in winter and less cooling in summer. Not in the sums.
- 120 V machines are counted at 93% and the inverters' idle on top. If the 93% already holds the idle, use is a few tenths too high.
- Every "today" figure needs a meter. **The cheapest next test is one plug-in meter day** on a dish, a refrigerator and a cooker, once Kurt allows buying them.
- Solar controllers: a rest draw of [2.75 to 4 W](https://midniteftp.com/forum/index.php?topic=153.15) each is a maker's forum word. They stay, because they detect arcs.
- Prices were read on shop pages on 2026-12-25, partly from stored copies.
- **Checked:** one separate review, 13 findings. It lowered the savings from 2.5 to 1.6, split the halves, took out the night opening and the shared hob circuit. Exchanger and small refrigerator came later.

## Files

`electronics/daily-power/loads.yaml` (all inputs), `daily.py`, `daily.md`, `tests/test_daily_power.py`.
