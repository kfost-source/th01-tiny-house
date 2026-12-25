# First tests of the connections

Made by `python interfaces/first_tests.py --write`; do not edit. CALCULATED as tables of logic from today's designs, before the owners' corrections. Nothing was simulated or measured here.

## IT-16, in part: what survives

Before anybody touches a switch. The charge rows take **both** halves as equally low; in the house each half sheds by its own charge. Heating counts the backup heater too: with it alone, its battery lasts 16 to 30 hours. **?** = a load it needs has no half or step yet (`loads.yaml`). "Works" says only that every load on the list has power.

| | tap water | plants watered | nutrient feed | fresh air | air at the bed | refrigerator | escape lights | alarms | hot water | cooling | drying | heating | remote messages | plants lit | flush | cooking | frost | garden cooling |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| half A lost | **lost** | works | ? | works | ? | works | works | works | **lost** | **lost** | works | works | **lost** | works | ? | works | works | works |
| half B lost | **lost** | **lost** | **lost** | works | ? | **lost** | works | works | **lost** | works | **lost** | works | works | works | **lost** | **lost** | works | **lost** |
| 24 V supply A lost | **lost** | works | ? | works | ? | works | works | works | **lost** | works | works | works | **lost** | works | ? | works | works | works |
| 24 V supply B lost | **lost** | **lost** | **lost** | works | ? | **lost** | works | works | **lost** | works | works | works | works | works | **lost** | works | works | works |
| inverter A lost | works | works | ? | works | ? | works | works | works | **lost** | **lost** | works | works | works | works | works | works | works | works |
| inverter B lost | works | works | ? | works | ? | works | works | works | works | works | **lost** | works | works | works | works | **lost** | works | **lost** |
| all house power lost | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | works | works | **lost** | **lost** | **lost** | works | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** |
| charge below 45% | ? | works | ? | works | works | works | works | works | ? | works | works | works | works | works | ? | works | works | works |
| charge below 35% | **lost** | **lost** | **lost** | works | works | works | works | works | **lost** | works | **lost** | works | works | **lost** | **lost** | works | works | **lost** |
| charge below 25% | **lost** | **lost** | **lost** | works | works | works | works | works | **lost** | **lost** | **lost** | works | works | **lost** | **lost** | **lost** | works | **lost** |
| charge below 12% | **lost** | **lost** | **lost** | works | works | works | works | works | **lost** | **lost** | **lost** | works | **lost** | **lost** | **lost** | **lost** | works | **lost** |

**Not in this table:** the hand switches (panel to the other inverter, plug-in links), lights in lux, opening the exits, and the eight modes.

## IT-12, scheme: faults that flood an open drop

First the drops that guard drinking water, then the others. **Floods only if** the vessel is closed, or the inlet ends below its open rim; with the inlet 25 mm above an open rim the water spills over the rim first. The water design does not say which. An open path also needs lost pressure: the line normally stands at 1.4 to 2.7 bar.

| Fault | Vessel | Filled by | What is left |
| --- | --- | --- | --- |
| overflow of T-501 | T-501, garden feed tank | drying coils | valve XV-104 |
| overflow of T-501 and level switch T-501 | T-501, garden feed tank | XV-104 top-up, drying coils | **nothing: open path when the pressure is lost** |
| overflow of T-501 and valve XV-104 | T-501, garden feed tank | XV-104 top-up, drying coils | **nothing: open path when the pressure is lost** |
| overflow of T-402 and level switch T-402 | T-402, flush cup | XV-103 top-up | **nothing: open path when the pressure is lost** |
| overflow of T-402 and valve XV-103 | T-402, flush cup | XV-103 top-up | **nothing: open path when the pressure is lost** |
| none, only a full tank | T-401, waste tank | toilet | open drops AG-10 and AG-4 |
| overflow of T-101 | T-101, drinking tank | fill hose | same water on both sides; the hose lies in tank water |
| overflow of KITW | KITW, kitchen sink | tap left open | tap ends 25 mm above the rim |
| overflow of BASW | BASW, basin | tap left open | tap ends 25 mm above the rim |
| level switch T-301 | T-301, grey tank | shower and basin | shower head 1.9 m above the pan |
| level switch T-401 | WC, toilet bowl | flush pump P-402 | vacuum breaker, then flush cup and open drop AG-3 |
| level switch in the pan | PAN, shower pan | fresh shower with a blocked drain | shower head 1.9 m above the pan |
| overflow of DOSE and dosing machine's inlet valve | DOSE, dosing machine's own tank | pump P-501 | open drop AG-4, one stage further up |

## M-13: the load list

54 loads, **44 with a gap**; 28 without watts, 25 without a half.

The 21 loads with watts and hours add up to 26.8 kWh/day at full run. That is a ceiling for these, not a day's use: lamps rarely run at their full figure, and the dosing machine's 36 W is an average for a garden of 40 m².

| Owner | Load | Missing |
| --- | --- | --- |
| climate | Frost heaters for tanks and battery | hours; 1.4 kWh/day in a cold month, up to 4.0 in the coldest days |
| climate | Room mini-split | hours; start of the chosen unit |
| climate | Garden mini-split | hours; start of the chosen unit |
| climate | Dehumidifier | real start current |
| climate | Fresh-air fan 1 | W at 15 and at 7.5 L/s (M-03); Travel |
| climate | Fresh-air fan 2 | as fan 1 |
| climate | Bed supply fan, 10 L/s of room air (20 with a bed door) | everything; which half, so that it is not on the same one as a lost air fan |
| climate | Kitchen hood 95 L/s | watts; lock with the backup heater (M-01) |
| climate | Shower fan 25 L/s | everything; lock with the backup heater (M-01) |
| climate | Doorway fan 150 L/s | watts, half; must survive a lost inverter |
| climate | Fans in the garden and to the room | everything |
| climate | Refrigerant sensor in the garden | everything (M-02) |
| climate | Coil water pumps | everything, also whether they are needed |
| climate | Garden outdoor damper | watts, half |
| climate | Backup diesel heater | start |
| controls | Small controllers | real list of boards, screens and valves |
| controls | Smoke, carbon monoxide, carbon dioxide and heat alarms | watts; charger |
| electrical | Charger for the backup heater's battery | watts, half |
| electrical | Kitchen sockets | hours |
| electrical | Room lights | hours |
| electrical | Two escape lights on their own battery | watts; which battery |
| electrical | Power bay fan 71 L/s | watts, half; also runs on gas alarm |
| electrical | Gas detector in the battery box | not chosen |
| electrical | Smoke and heat sensor in the power bay | everything |
| electrical | Shore contactor | watts |
| electrical | Solar ground-fault device and roof shutdown units | everything |
| electrical | Levelling jacks, slide or awning motors | waits for the trailer; hand cranks need nothing |
| garden | Dosing machine | average for 6 m2; its screen computer |
| garden | Nutrient loop pumps (three) | watts, start, how many on the road |
| garden | Loop level, pH, salt and temperature sensors | not designed (M-04) |
| garden | Nutrient water cooling or heating | not designed (M-18) |
| garden | Mushroom box fan and mist | everything |
| water | Drinking pump P-101 | start; curve is for the 12 V type |
| water | Drinking water lamps UV-101 | half, start, voltage |
| water | Zone valves | watts; four or five (M-21) |
| water | Top-up valves XV-103 and XV-104 | watts, half |
| water | Water heater E-101 | which wattage; shut off when empty (M-23) |
| water | Flush pump P-402 | pump not chosen |
| water | Shower loop pump P-201 (locked off) | half, start |
| water | Shower loop heater E-201 (locked off) | half, own ground-fault breaker; electrical refuses it on battery (answer of 2026-12-24) |
| water | Shower loop lamps UV-201 (locked off) | half |
| water | Water level, flow, salt and leak sensors | watts, half |
| water | Garden feed pump P-501 | pump not chosen |
| water | Garden feed lamp UV-501 | watts, half; does it treat standing water? |
