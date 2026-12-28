# ICD-04: electrical and water

**Brought up to main c2ab1f71 on 2026-12-28** (DEC-066 to 069, 071, 077). Sources: `electronics/power/wiring.yaml`, `reports/gate-3/wiring-one-supply.md`, `wiring-night-water.md`, `wiring-hot-lock.md`, `wiring-warm-trays.md`, `plumbing-open-points.md`. All of it is a design tried by program; the trial on real parts is still to come.

**Supplies:** 24 V DC from one converter of 20 A (480 W, 30 A for 5 s) on each battery half, set to 24.8 V on A and 24.0 on B. Both feed one shared bar, V24E, for everything people depend on. 120 V AC comes from one inverter on each half (2,200 W when hot), 48 V DC feeds the mats in the dirty tanks. The minus of the 24 V supply is earthed at one point.

| Load | Watts | Supply | What holds it off | State |
| --- | --- | --- | --- | --- |
| Drinking pump P-101 | 57 running, 170 start (start ASSUMED) | A, 24 V | Night switch, taps shut, dark lamp, leak, refrigerant warning, hob alarm | M-06 and M-07 settled: same way as its valve, never shed |
| Lamp UV-101 | 28, SOURCED | A, 24 V | Refrigerant warning. Lights whenever water is wanted, and by itself when the house valve has left "shut" | Agreed |
| Main valve XV-101, house valve XV-102, city inlet XVIN | 10, 9, 10 | Shared bar | Shut without power. XV-102 opens only behind a lit lamp | Agreed |
| Hot valves XV-105 and 106 | 8 each | Shared bar | Wait for cold water at its pressure (PS-102 1.3 bar, PS-101) and for the end switch of XV-102 | **Hot water stays forbidden until a draw from rest is measured at the tap (SAF-18)** |
| Top-up valves XV-103 and 104 | 8 each | Shared bar | Shut without power, night switch | Agreed |
| Flush pump P-402 | 120 running, 300 start | A, 24 V | Rests while supply B is gone; the toilet is then flushed by bucket | Agreed (DEC-068) |
| Feed pump P-501, lamp UV-501 | Still to be chosen | B, 24 V | Refrigerant warning, wet tape, open drain valve HV-106, float in the can | M-13 |
| Water heater | **750 W** with a 5 L vessel | Inverter A | Waits while the rooms unit runs, by a current relay; off on smoke, gas and hob alarm | M-09 agreed |
| Mats in the dirty tanks | One a half in each tank | 48 V | Second mat only under 3 °C | DEC-071 |
| Warm trays at the outdoor units | 92 each | 120 V, rear box | Only under 3 °C outdoors | Cold test to come |

**Shower loop** (pump, heater, lamps) stays locked off and is outside every sum.

**Earthing and wet places:** 120 V loads sit on ground-fault breakers. Metal water parts join the house earth. No water part over the power bay or battery (HZ-23). Leak tapes in one loop at every place in E9; a wet or cut tape rests the water by wire.

**Level switches that need no program:** rear dirty tank at 90% shuts the house valve (the eye rinse is a bag of its own and runs on); a full drain rests that climate unit's cooling, over 10 °C outdoors only. **Frost:** four sensors at 5 °C and valves that open near 3 °C by themselves. **After a drain** a person's reset needs all nine drain knobs shut.

## When one side fails

| Fault | Water does | Electrical does |
| --- | --- | --- |
| Supply A or half A lost | Valves keep their power from the shared bar, the drinking pump stands: **no tap water** but the 8 L pressure tank's rest and the tank's own drain. Hot water off | B carries the bar alone; the dosing machine rests by wire |
| Supply B or half B lost | Taps run on. Flush by bucket. No garden feed | A carries the bar alone; the flush pump rests by wire |
| All power lost | Every valve shuts, nothing pumps. The tank's drain gives drinking water by hand. Frost valves open by themselves | none |
| Leak at an electrical part | Main and house valve shut, pump off, by the tape loop | Ground-fault breaker opens |
| Lamp UV-101 dark | House valve shuts, pump stops | none |
| Heater dry | Two probes and a heat cut-out must hold its power back, also with the server off (SAF-34) | **Parts still to be chosen, M-23** |
| Rooms unit runs hard | Heater waits | Current relay. If that relay fails, A is asked for 2,390 W, 190 over its limit, and the inverter stops itself (CALCULATED, wiring-plans.md); M-14 |
| Hob alarm | Pump and heater off, house valve shut | Two alarms, one contact each |
