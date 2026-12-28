# First tests of the connections

Made by `python interfaces/first_tests.py --write`; do not edit. CALCULATED as tables of logic from the designs in main. Nothing was simulated or measured here.

## IT-16, in part: what survives

Before anybody touches a switch. The charge rows take **both** halves as equally low; in the house each half sheds by its own charge. **Heating is the rooms' unit alone:** no burner and no electric heater is aboard, so with it lost everybody leaves (ICD-13). The gas fans carry a battery of their own on top. **?** = a load it needs has no half or step yet (`loads.yaml`). "Works" says only that every load on the list has power.

| | tap water | plants watered | nutrient feed | fresh air | air at the bed | refrigerator | escape lights | alarms | hot water | cooling | drying | heating | remote messages | plants lit | flush | cooking | frost | garden cooling | gas fans | thaw water |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| half A lost | **lost** | works | ? | works | works | works | works | works | **lost** | **lost** | works | **lost** | **lost** | works | **lost** | works | works | works | works | works |
| half B lost | works | **lost** | **lost** | works | works | **lost** | works | works | works | works | works | works | works | works | works | **lost** | works | **lost** | works | **lost** |
| 24 V supply A lost | **lost** | works | ? | works | works | works | works | works | **lost** | works | works | works | **lost** | works | **lost** | works | works | works | works | works |
| 24 V supply B lost | works | **lost** | **lost** | works | works | **lost** | works | works | works | works | works | works | works | works | works | works | works | works | works | works |
| inverter A lost | works | works | ? | works | works | works | works | works | **lost** | **lost** | works | **lost** | works | works | works | works | works | works | works | works |
| inverter B lost | works | works | ? | works | works | works | works | works | works | works | works | works | works | works | works | **lost** | works | **lost** | works | **lost** |
| all house power lost | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | works | works | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** |
| charge below 45% | works | works | ? | works | works | works | works | works | works | works | works | works | works | works | works | works | works | works | works | works |
| charge below 35% | works | works | **lost** | works | works | works | works | works | works | works | works | works | works | **lost** | **lost** | works | works | **lost** | works | **lost** |
| charge below 25% | works | works | **lost** | works | works | works | works | works | **lost** | **lost** | **lost** | **lost** | works | **lost** | **lost** | **lost** | works | **lost** | works | **lost** |
| charge below 12% | works | **lost** | **lost** | works | works | works | works | works | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | **lost** | works | **lost** | works | **lost** |

**Not in this table:** the hand switches (panel to the other inverter, plug-in links), lights in lux, opening the exits, and the eight modes.

## IT-12, scheme: faults that flood an open drop

First the drops that guard drinking water, then the others. **Floods only if** the vessel is closed, or the inlet ends below its open rim; with the inlet 25 mm above an open rim the water spills over the rim first. The water design does not say which. An open path also needs lost pressure: the line normally stands at 1.4 to 2.7 bar.

| Fault | Vessel | Filled by | What is left |
| --- | --- | --- | --- |
| overflow of T-501 and level switch T-501 | T-501, garden feed tank | XV-104 top-up | **nothing: open path when the pressure is lost** |
| overflow of T-501 and valve XV-104 | T-501, garden feed tank | XV-104 top-up | **nothing: open path when the pressure is lost** |
| overflow of T-402 and level switch T-402 | T-402, flush cup | XV-103 top-up | **nothing: open path when the pressure is lost** |
| overflow of T-402 and valve XV-103 | T-402, flush cup | XV-103 top-up | **nothing: open path when the pressure is lost** |
| none, only a full tank | T-401, waste tank | toilet, can, poured in by a person | open drops AG-10 and AG-4 |
| overflow of T-101 | T-101, drinking tank | fill hose | same water on both sides; the hose lies in tank water |
| overflow of KITW | KITW, kitchen sink | tap left open | tap ends 25 mm above the rim |
| overflow of BASW | BASW, basin | tap left open | tap ends 25 mm above the rim |
| level switch T-301 | T-301, grey tank | shower and basin | shower head 1.9 m above the pan |
| level switch T-401 | WC, toilet bowl | flush pump P-402 | vacuum breaker, then flush cup and open drop AG-3 |
| level switch in the pan | PAN, shower pan | fresh shower with a blocked drain | shower head 1.9 m above the pan |
| overflow of DOSE and dosing machine's inlet valve | DOSE, dosing machine's own tank | pump P-501 | open drop AG-4, one stage further up |

## M-13: the load list

59 loads, **30 with a gap**; 8 without watts, 7 without a half.

The 40 loads with watts and hours add up to 19.7 kWh/day at full run. That is a ceiling for these, not a day's use: lamps rarely run at their full figure, and the dosing machine's 36 W is an average for a garden of 40 m². **It says nothing about battery nights:** those have their own sums.

| Owner | Load | Missing |
| --- | --- | --- |
| climate | Rooms' climate unit | hours; start of the chosen unit |
| climate | Garden's climate unit | hours; start of the chosen unit |
| climate | Warm tray, lower outdoor unit | hours; cold test still to come |
| climate | Warm tray, upper outdoor unit | hours; cold test still to come |
| climate | Exchanger's preheater | hours |
| climate | Hood's outdoor flap | its end contact is still to be read by the program |
| climate | Shower fan 25 L/s | climate has it out, the exchanger draws through the bath; the wiring list still has it |
| electrical | Cooker socket | hours |
| electrical | Kitchen sockets | hours |
| electrical | Room lights | hours |
| electrical | Escape lights, a battery in each lamp | lamp still to be chosen (SYS-006) |
| electrical | Smoke, gas, cold and heat alarms, two chains | watts of the chosen parts |
| electrical | Chargers of the alarm batteries | hours |
| electrical | Warning sensors at the battery | still to be chosen and placed (ICD-14) |
| electrical | Smoke and heat sensors in the power bay | watts of the chosen parts |
| electrical | Shore contactor | hours |
| electrical | Solar ground-fault device and roof shutdown units | everything |
| electrical | Levelling jacks, slide or awning motors | waits for the trailer; hand cranks need nothing |
| garden | Dosing machine | average for 4.11 m2 |
| garden | Nutrient loop pumps | how many on the road |
| garden | Loop level, pH, salt and temperature sensors | still to be designed (M-04) |
| garden | Nutrient water cooling or heating | still to be designed (M-18) |
| garden | Garden lamps | Electrical's system.yaml still says 760 W |
| water | Drinking pump P-101 | start is assumed as three times the run |
| water | Flush pump P-402 | pump still to be chosen |
| water | Shower loop pump P-201 (locked off) | half, start |
| water | Shower loop heater E-201 (locked off) | half, own ground-fault breaker; electrical refuses it on battery (answer of 2026-12-24) |
| water | Shower loop lamps UV-201 (locked off) | half |
| water | Warm mats of the dirty tanks | hours; the figure still holds the older battery box |
| water | Garden feed pump P-501 with its lamp UV-501 | pump still to be chosen |
