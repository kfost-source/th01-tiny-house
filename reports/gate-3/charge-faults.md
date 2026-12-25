# SAF-02: what charges a frozen battery, what overheats it, and what happens when the packs switch off in the sun

2026-12-25. Desk study; one separate review, 8 findings, acted on, corrections still need a second review. Logic and hand sums; no part was bought, tested or measured.

**Result: SAF-02 is unmet by any design we have.** In both drafts one stuck part lets a frozen battery charge, down to -5 °C, and nobody notices. No design holds the bus voltage in the first milliseconds after the packs switch off, even with every part healthy. A warmer that sticks on takes the battery box past 45 °C, and the packs' own electronics act only at 70 °C. **A change with 17 more parts passes every single fault in our list, on paper, if the probes follow the coldest cell and a fast enough voltage clamp exists.** Neither is shown. Packs of one half charging each other stays open, and the change can leave the house without power in frost.

Run it: `python sim/safety/charge_faults.py`. Every row is in [charge_faults.txt](../../sim/safety/charge_faults.txt), every assumption in `charge_faults.yaml`. Facts come from **S** = `gate1/solar-safety` at fe89c14, **C** = `gate1/controls` at 4b0e56b, both unmerged drafts, and **M** = this branch at a7e6fe8.

## What can charge each half, and what can stop it

| Source | Half | Stop in frost and on over-voltage today (S) |
| --- | --- | --- |
| Solar controllers: roof and ground (S1) or one MidNite Classic (S2) | A, B | S1: their stop input. S2: stop input and a solar contactor, on the same loop |
| Inverter-charger, from shore, generator or the truck's outlet; one inlet for all | A, B | Its remote input. **That switches off that half's 120 V too** (SOURCED, [forum](https://communityarchive.victronenergy.com/questions/22191/simple-mechanical-on-off-remote-switch-for-multipl.html); the manual chapter read does not say). **UNKNOWN:** on the same page two owners of 120 V units say that with all contacts open theirs starts again every 10 s and charges. Then S1 and S2 charge frozen cells from shore **with no fault at all**. Needs a bench test |
| Truck lead, 12 to 48 V charger | A | Its stop input |
| The other half's chargers, with the tie closed by hand | both | The thermostat of the **wrong** half |
| Neighbour packs, when one comes back at another charge | both | Nothing of ours |
| Power pushed back through the inverter from its 120 V side | both | Nothing of ours. Victron says surplus on that side [charges the battery](https://www.victronenergy.com/live/ac_coupling:start?do=export_pdf) (SOURCED) |

**The sensors:** one thermostat per half opens below 3 °C, on a probe "not part of the battery". One voltage relay per half has no setting. Neither has a type, place or wiring drawing. We ASSUMED one loop relay per half that carries both signals to every machine. Behind them stands the pack: it refuses charge below **-5 °C** and allows it again above 0 (SOURCED, [EG4 guide](https://eg4electronics.com/wp-content/uploads/2024/06/EG4-LifePower4-Troubleshooting-Maintenance-Guide.pdf)), while the same guide says 0 °C in another place; we use the worse figure. The maker's [sheet](https://eg4electronics.com/wp-content/uploads/2024/06/EG4-LifePower4-Spec-Sheet.pdf) says charge from 0 to 45 °C.

## Frost: every single fault, and every fault behind a hidden one

CALCULATED by the script. A probe in a wrong place reads 5 K too warm (ASSUMED). "Fails" means a cell under 3 °C is charged; all of these also go under 0 °C. S1 = DEC-024 with Victron controllers, S2 = the preferred MidNite type, P = the proposal below.

| Design | Single faults | Fail | Pairs, hidden fault first | Fail | Pairs with nothing left, not even the pack |
| --- | --- | --- | --- | --- | --- |
| S1 | 54 | 24 | 1088 | 887 | 22 |
| S2 | 52 | 16 | 1028 | 629 | 14 |
| P | 90 | 0 | 3168 | 135 | 0 |

| Stuck part | S1 | S2 | Coldest cell charged | What stops it | Noticed |
| --- | --- | --- | --- | --- | --- |
| Thermostat bridged, or probe shorted | all sources | all sources | -5 °C | Pack only | Nobody |
| Probe fallen off or in the wrong place | all | all | -2 °C | Our thermostat, too late | Nobody |
| Loop relay welded, or its wire touches plus | all | all | -5 °C | Pack only | Nobody |
| Inverter or truck charger ignores its stop, or stop wires touch | that one | that one | -5 °C | Pack only | Nobody |
| Solar controller ignores its stop | that one | passes, contactor opens | -5 °C | Pack only | Nobody |
| **Stop wire of a Victron solar controller cut** | that one | not used | -5 °C | Pack only | Nobody |
| Solar contactor welded | none there | passes, controller stops | 3 °C | Controller's input | Nobody |
| Probe wire broken, contact stuck open, loop wire cut, machine dead | passes | passes | 3 °C | Charging stops | Yes, no charge |
| Pack's cut-off does not act | passes | passes | 3 °C | Our thermostat | **Nobody; the next fault has no floor** |

- **Our S1 and S2 counts trust the inverter's stop,** so they are too low if the owners' reports hold for the 48 V unit.
- **A cut wire means "on" at the controller's own pin for the Victron solar controllers:** input open is on, input tied to minus is off (SOURCED, [manual](https://www.victronenergy.com/media/pg/Manual_SmartSolar_MPPT_150-35__150-45/en/configuration-and-settings.html)). The Classic on Logic Input 2 rests when its wire is cut, on Logic Input 1 it charges (SOURCED, [manual](https://cdn.shopify.com/s/files/1/0079/6003/5417/files/classic_manual_Rev_1933E.pdf)). S is right about this. Victron's own input cable is said to turn the charger off when its input side is cut; a cut between cable and controller still means on.
- **With the tie closed, S1 and S2 fail with no fault at all** if the locked-off half reads 5 K warmer (ASSUMED), because its chargers listen to its own thermostat.
- A **heat fuse** plays no part in frost: it opens when hot. SAF-02 names it as the second cut-out for frost charging too; that cannot work.
- **The controls' simulated house proves nothing here.** It bridges the charge thermostat in 54 situations and reports no frozen charging, but it has one thermostat for both halves, no pack cut-off, and healthy software that also stops charging.
- **How bad is it?** One pack maker's limit is 0 °C, and so is a [cell sheet](https://www.basengreen.com/wp-content/uploads/2025/06/EVE-LF100M-100Ah-3.2V-LiFePO4-Prismatic-Battery-Cell-SpecificationDatasheet.pdf.pdf) (SOURCED, another maker's cell). A [study](https://par.nsf.gov/servlets/purl/10384280) with graphite and iron phosphate or NMC cells finds metal plating stronger in the cold at every charging rate. In [another](https://discovery.ucl.ac.uk/id/eprint/10215263/1/Robinson_1-s2.0-S0378775325024012-main.pdf), nickel cells cycled at 1C lost 43% at -10 °C and two of three shorted at -20 °C. **No figure was found for iron phosphate between 0 and -5 °C at our 0.3C.**

## Over-voltage when the packs switch off in full sun

It takes no exotic event: a pack cuts out at 60.0 V or one cell at 3.8 V (SOURCED, EG4 guide), or below -5 °C in the sun, or somebody presses the red switch.

| | Value | Tag |
| --- | --- | --- |
| Lowest rating found on the bus: inverter-charger | **66 V** | SOURCED, [Victron](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/technical-specifications-mp-ii-120v.html) |
| Next: converter; contactor coil; Class T fuse | 70; 95; 125 V | SOURCED, [sheet](https://static.rapidonline.com/pdf/10-8921_v1.pdf), [sheet](https://cdn.shopify.com/s/files/1/0607/9699/3689/files/gv200.pdf), [maker](https://www.bluesea.com/products/5113/Fuse_A3T___Class_T_125_Amp) |
| **Not found or not chosen:** battery side of every solar controller, truck charger, switched-off pack, lamps, warmers, relays | ? | The true lowest may be under 66 V |
| Overshoot seen by one owner, 12 V SmartSolar 75/15 set to 14.4 V | 20 to 25 V, 5 to 15 ms | SOURCED, [forum](https://community.victronenergy.com/t/smartsolar-75-15-uberspannung-am-batterieausgang-wenn-bms-von-akku-beim-laden-abschaltet/61910) |
| The same ratio at 56.8 V | **79 to 99 V** | CALCULATED; that the ratio holds at 48 V is ASSUMED |
| Most it can reach if a controller passes the panels through | 122 V; 183 V on half B of S1 | CALCULATED, from S |
| Time from 56.8 to 66 V at 90 A | 0.5 to 5 ms | CALCULATED, capacitance of 5 to 50 mF ASSUMED |
| Time for one contactor to open | 12 ms, relay in front not counted | SOURCED, GV200 sheet, as an example |

**So a relay and contactor are too slow for the first peak.** They are still needed against the lasting case: a controller that ignores its limit. If the relay is stuck as well (hidden, nobody notices), the bus stays up to 122 or 183 V. For the Classic no text on losing its battery was found.

## Warmers stuck on

CALCULATED, one temperature for the whole box, 20 mm of foam. A spot under the warmer gets hotter. The battery warmer is 90 W (C, ASSUMED); no warmer is chosen.

| Stuck on | Outdoors 5 °C | 20 °C | 38 °C, Phoenix July day | 50 °C for days |
| --- | --- | --- | --- | --- |
| Battery box, 90 W: end; time to 45 / 60 °C | 38 °C; never | 52 °C; 28 h / never | **69 °C; at once / 23 h** | 80 °C; already / 4 h |
| Battery box, 480 W: 10 A at 48 V (568 W at 56.8 V: about 195 °C at 38 °C outdoors) | 141 °C; 6 / 10 h | 155 °C; 3 / 6 h | 172 °C; at once / 3 h | 183 °C; already / 1 h |
| Grey tank, 50 W, full (empty) | 25 °C; never | 38 °C; never | 54 °C; 35 (2) h / never | 65 °C; already / 69 (3) h |
| Pipe, 10 W/m (ASSUMED, no design) | 50 °C; 3 h / never | 65 °C; 1 / 3 h | 83 °C; 0.2 / 1 h | 95 °C; already / 0.3 h |

- **Today** the thermostat is the only cut-out, so a welded one, or a probe that falls off into cold air, fails. The packs' cut-off sits at 70 °C charging and 75 °C discharging (SOURCED, EG4 guide), 25 K above the maker's 45 °C. The failure table counts on it (FM-P18).
- **A heat fuse alone also fails for the battery.** The lowest one found opens at [66 °C](https://www.digikey.com/en/products/detail/cantherm/SDF-DF066S/1014752) (SOURCED). A hand-reset cut-out at about 40 °C is needed between the two.
- **The box is near 45 °C in a Phoenix July with no warmer at all,** and at 56 °C if 50 °C lasted for days, from 30 W of its own heat (M). SAF-02's hot limit needs its own study.

## A change that passes every single fault in the list (proposal, not adopted)

Per half, on top of S2. The script takes away each part of points 1 to 4 and the voltage relay in turn: other single faults then fail. Points 5 and 6 are not in that check.

1. **A second thermostat of another kind,** with its own probe, relay and wires: loop 2. One could be electronic, the other a sealed bimetal or gas-filled switch. Set both at about 4 °C, so that a 1 K error still holds 3 °C, and the warmers higher, about 8 °C (ASSUMED).
2. **Two different stops for each source.** Solar: loop 1 opens the solar contactor, loop 2 the controller's input. Inverter: two small two-pole contactors in its shore feed, one per loop, so the 120 V keeps running from the battery. Truck: loop 1 opens a relay in the 12 V lead, loop 2 the charger's input.
3. **Two contacts on the key switch,** one per loop, so that a locked-off half's chargers are dead.
4. **Two fast voltage clamps** on each bus: an electronic switch with a resistor, each with its fuse, no software. Set at 62 V, at most 0.69 ohm, about 280 J (CALCULATED). **It must act within 0.2 ms:** from 62 to 66 V takes 0.22 ms at 5 mF and 90 A; at 0.5 ms the bus reaches 71 V. The script takes a working clamp for granted. One that sticks on burns 4.7 kW, so its fuse must blow at 82 A yet pass a 90 A pulse; still to be solved. **No product looked for or found.** An ordinary surge arrester is not expected to hold 60 V and also stop below 66 V (judgement).
5. **Voltage relay at about 58.5 V** (ASSUMED): above 56.8, below the packs' 60.0. The red switch stops the chargers first and opens the battery a moment later.
6. **Each warmer:** thermostat, hand-reset cut-out at about 40 °C on the pack side, heat fuse on the warmer itself, a summer switch, and a warmer so small that it cannot cook the box.

**New dangers of this change:** its two contactors cut shore power from the inverter in frost, so the house lives on the battery: about 5.4 h at half A's worst load of 2.2 kW (CALCULATED by the reviewer). Then it is flat, frozen, without warmers and cannot be charged. One thermostat stuck open does the same and still counts as a pass here. Switching the solar contactor off under load, up to 122 V direct current, is still to be worked out.

**What stays open:** the case warms first while the core is frozen. That needs no broken part, only a warmer, and gives charge at -2 °C. The guarded button for starting from flat feeds the loops from shore or truck; it is not in the table. The rule wants a sensor on the coldest **cell**, but that means opening the pack; ours can sit only on the case. A long wait and a higher restart point, proven in a cold chamber, may close it. Packs of one half that differ in charge need a rule: in frost nobody switches one back on. A change-over switch that by its build cannot join both sides, and no generator on a socket, close the way back through the inverter.

## Testing each cut-out, one person, 5 minutes each (ASSUMED, never timed)

| Cut-out | Test | How often |
| --- | --- | --- |
| Thermostats 1 and 2 | Pull one probe out by its sleeve into a cup of ice and water: that loop's lamp goes dark, the other stays lit. **No opening of the box;** the sleeve must be designed | Before each winter |
| Loop relays, contactors, stop inputs | Press "test loop 1" while charging: every charger must stop. Then loop 2. A linked contact lights a lamp if a contactor stays shut. Once a year lock a half off: both its loop lamps dark | Monthly |
| Voltage relay, clamps | A button puts a small 60 V, then 63 V test supply on the sensing wire: relay drops, clamp lamp blinks | Monthly |
| Warmer cut-out | Hold the sleeve probe in 45 °C water: it trips, reset by hand | Before each winter |
| Heat fuse, pack's own cut-off | Not testable by the owner without using them up. Never count on them alone | |

## Where designs disagree, and what this does not show

- SAF-02 asks for a heat fuse against frost and as the second cut-out at a 45 °C limit: neither works. The rule should say "second low-temperature switch" and "hand-reset cut-out, then heat fuse".
- S stops shore charging in frost; done by the remote input, that also cuts the room unit's 120 V in the cold.
- S counts on the other half's chargers when the tie is closed. The thermostats do not follow.
- C has warmers for tank, pipe and battery at 5 °C; S lists tanks and battery, no pipe, with one thermostat named per circuit; M holds tanks at 3 °C. S's charge limit of 3 °C is only 2 K below the warmers.
- `bom/parts.csv` has no thermostat, voltage relay, solar contactor, clamp, warmer or heat fuse.
- **Weak points:** the loop relay and the kinds of fault are our reading of a design with no wiring drawing, and a broken probe is taken to read cold; some bulb types read warm. "Passes" is logic, not proof. Faults that hit both loops at once (water, a crushed cable, one wrong setting) are not in the count. Slow drift is not either. Web pages were read through a summary tool, so an electrician must check each figure in the maker's sheet. Extra weight, cost and power are still to be worked out.
