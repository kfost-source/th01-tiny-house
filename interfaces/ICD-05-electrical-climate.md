# ICD-05: electrical and climate

**Brought up to main c2ab1f71 on 2026-12-28** (DEC-058, 061, 063, 067 to 071, 075, 077). Sources: `electronics/power/wiring.yaml`, `reports/gate-3/wiring-plans.md`, `wiring-one-supply.md`, `wiring-warm-trays.md`, `drying-duct.md`, `climate-draft12.md`. All of it is a design; the trial on real parts is still to come.

| Load | Climate side | Electrical side | Supply, off at | State |
| --- | --- | --- | --- | --- |
| Rooms unit | Heats, cools, dries. Up to 1,100 W, 115 V | 1,100 W, 1,700 W start | Inverter A, 25%; by hand to B | M-14: relay holds the water heater off |
| Garden unit | The same; beside the rooms unit on the rear wall | 900 W, 1,500 W start | Inverter B, 35% | Agreed |
| Separate dryer | **None** (DEC-061). Both units and the exchanger dry | none | none | M-15 settled: with one inverter lost the other carries a drying unit, sockets and exchanger, 1,800 W of 2,200 |
| Exchanger | 15 L/s; 45 while damp, 6 to 22 h | 30 W, 60 more on the fast step | Inverter A, 12%; fast step 35% | M-03: noise 30.4 to 33.1 dBA at the pillow against 30, SYS-010 unmet |
| Preheater of the exchanger | Only while air flows | 1,000 W | Inverter B, only on a 30 A post, waits for the hob | Agreed |
| Spare fresh-air fan, bed fan, four mixing fans | On another supply than the exchanger | 5, 5 and 8 W | Shared 24 V bar, never | Agreed |
| Garden fan and its flap | 60 L/s by day, 30 at night; off within 30 s of gas at the slot | 20 and 1.5 W | B, 24 V | Agreed |
| Doorway fan | Only with a healthy, quiet gas sensor | 35 W | B, 24 V | M-02 |
| Gas fans under both units | Always on, own battery behind them | 18 W with losses | Shared bar | An air switch at each; one without air stops both units |
| Hood and its flap | 95 L/s, only with the flap proven open | In the kitchen row; flap 2 W | Inverter B; flap on the shared bar | The program still has to take over the flap's contact |
| Warm trays under the outdoor units | Only under 3 °C outdoors | 92 W each | Rear box over the rear door | Cold test to come (DEC-071) |
| Lamps on a refrigerant leak | Off at once | Off by relays KSPK1 and KSPK2 at the 3% warning | Both banks | M-02 |
| Power bay | none | Outdoor air only, never from the rooms | | Agreed |
| Battery | Kept over the frost line by its own mats ([ICD-14](ICD-14-floor-battery.md)) | Charging stops in frost and at 42 °C. **These switches stop the chargers only, never the battery contactors** | each half its own | **N-50, N-51** |

**The hob and the units:** the hob has power only behind two contactors, both units stand while it cooks and for 20 minutes after, and a welded contactor leaves the heating (DEC-068).

**Single parts that take both units:** 26 broken alarm wires, a dead alarm contact or one gas fan without air stop both on purpose. So does the box at the rear wall that feeds them. SAF-21 and SAF-22 are unmet.

**Rear boxes:** two flat boxes over the rear door, one for each unit, each with its own lockable switch (DEC-075, DEC-077). An electrician judges the place; nobody has yet.

## When one side fails

| Fault | Climate does | Electrical does |
| --- | --- | --- |
| Inverter A alone lost, its battery half alive | The garden unit follows the rooms; the spare fan brings fresh air | A person moves the rooms unit to B by the knob; hob and rooms unit then exclude each other |
| Inverter B alone lost, its battery half alive | Rooms unit follows on, lamps down | Refrigerator and garden pumps run on from 24 V |
| **One battery half dark, or both, cause still unknown** | Cooling, heat or fans lost. **Everybody out at once** (N-52); it may be a failing cell | Sirens on their two batteries, exit lights on a battery in each lamp ([ICD-14](ICD-14-floor-battery.md), section 4). **Nobody goes in to change over until the cause is known** |
| Red switch pressed by a person | Both halves dark. People are leaving for the reason they pressed it | The start lock (DEC-063) holds: after heat, gas or an unknown code only a professional's key gives the permit, one key a half. **Starting is forbidden altogether until a proof that the maker's contactor is open is found** |
| One 24 V supply lost | Fans, units and alarms run on from the shared bar | The other supply carries the bar; dosing machine or flush pump rests |
| Everything starts at once after a blackout | Units wait their minutes | Starts come one after the other (DEC-069). A second short blackout within ten minutes still starts pump and water heater together: controls |
| Climate unit draws too much | The other unit runs on | Breaker or inverter opens |
