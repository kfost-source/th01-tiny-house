# What happens when one part fails: water, power, climate, controls

2026-12-24. First pass, desk work, not reviewed by anyone else. Trailer, frame and shell are left out.

**Result: SYS-006 is not met.** Of 90 failures in [safety/fmea.csv](../../safety/fmea.csv), 44 can alone hurt somebody or stop heat, cooling, fresh air, water, light or an alarm; 8 of these only stop the tap water. Eleven more could not be judged. The worst pattern: **house power goes off at night, the air stops, and nobody is woken.**

Scores are ASSUMED judgement: severity x likelihood x how hard it is to notice, each 1 to 5. They sort the work; they are not odds. The control (DEC-025), layout (DEC-022) and three-days studies were unmerged drafts, and the power design (DEC-024) was read before it was merged, so all that rests on them is provisional.

## The ten worst gaps

| | Score | Gap | Smallest fix | Rows |
| --- | --- | --- | --- | --- |
| 1 | 75 | **Solar arc** starts a fire; no listed detector (HZ-47) | Build nothing before a listing or an electrician's written yes | P13 |
| 2 | 60 | **Air stops, nobody is woken.** The stale-air alarm needs software and house power. Carbon dioxide passes 2,500 ppm after about 1.4 h, 5,000 after 3.8 to 5.6 (CALCULATED) | Carbon dioxide alarm with its own battery at the bed; "house power is off" sounder; two air intakes | K14, P04 to P07, P20, C05, C06 |
| 3 | 60 | **Hot-water tank goes lukewarm unnoticed,** *Legionella* grows. No thermometer; the saver modes cause it on purpose | Thermometer; heat to 60 °C before use | W12 |
| 4 | 50 | **Battery box hangs on single parts:** charging thermostat, warmer that sticks on, one gas detector | Second thermostat in line, heat fuse, box that breathes without a fan | P17, P18, K17 |
| 5 | 48 | **Cooling lost, nobody home.** All help needs a person. Room unit lost, Phoenix July: 39 °C, or 34 with doors open and a fan (SIMULATED) | Door flap and fan on a thermostat; daily "all is well" message | K02, C01, P09, K08, K19 |
| 6 | 45 | **Only one fan is described for the power bay,** so it can stop both cooling units on the hottest day | Two fans, one per half; heat alarm | P10, P11 |
| 7 | 45 | **A false smoke, CO or gas alarm, or a broken wire,** keeps cooling, backup heater and water off until a person resets it. So does the mode knob left on Travel | Heat and cooling return after 30 quiet minutes, if a fire engineer agrees; lock on the knob | K18, K20 |
| 8 | 40 | **Backup heater stops only through its own electronics.** The shower fan has no lock-out against it | Separate fuel valve closed by the CO alarm; fuel tap in reach | C08, C09, C13, C16, C17 |
| 9 | 40 | **Protections can be dead for months:** alarms, leak sensor, contactors, earth-fault device, relief valve | Test button, interval and end date for each | K15, K16, K19, C19, P08, P15, W14 |
| 10 | 36 | **Below -25 °C one diesel heater is the only heat.** If it, its battery, fuel or a window contact fails: about 3 °C (SIMULATED), frozen pipes | Monthly test run, frost alarm with own battery, plug-in heater | C07, C11, C12, K22 |

Also at 36: mixing valve that fails hot (W15), mushroom-chamber fan (C21), hand switches left off (K21).

## One failure is enough (breaks SYS-006)

| One failure can | Rows |
| --- | --- |
| Hurt somebody | P01, P13, P16, C08, C09, W12, W15 |
| Stop powered fresh air | P01, P04 to P07, P20, C06; K18 for 30 minutes |
| Stop heat below -25 °C | C07, C11, C12, K18, K20, K22 |
| Stop cooling | P01, P02, P04 to P07, P09 to P11, P14 (after 19 to 41 h), P20, C01, C03, K08, K18, K20 |
| Stop water at the taps | P01 to P07, P20, W01, W02, W04, W08, W10, W16, W21, K05, K11, K18, K20 |
| Leave a leak running past 60 s | W07, W08 |
| Silence an alarm | P01, P04 to P07, P20, K02, K03, K09, K11, K14, K19 |
| Leave one way out dark | P21 |
| Not known yet | P12, P18, C10, C13, C17, C18, W11, W13, K15, K16, K23 |

- **By its letter,** the pass limit fails on fewer: leaks, light, and air, which passes only if somebody wakes and opens a window (its air flow is not calculated). Heat and cooling are not in the limit at all.
- **Either battery half stops the water:** main valve on half A, pump on half B. The electrical report says water survives the loss of B; its own load list says otherwise.
- **That report names two faults that black out the house.** There are more: the bay's smoke sensor (P07), a pressed red switch (P06), the shared box (P04), lightning (P20).

## One part that takes two protections down

- **Heater's stop loop:** CO, smoke, windows and thermostat all end in one electronic board (C08). The CO alarm both warns and stops (K16).
- **Battery box, power bay, earth bar:** shared by both halves (P04, P05, P10, P11, P20).
- **Fresh air:** both fans may share one intake (C06); a smoke alarm stops both, and the room unit (K18).
- **Panel by the door:** every worded warning ends in one buzzer (K09), over one cable (K03).
- **Six controllers, one program:** the second look at leaks repeats the first one's errors (K11).
- **Outdoor thermometer:** frost lock of the garden vent and hot-day alarm (K13).

## Working by hand, first list for SYS-007

- **Exists on paper:** main valve, leak reset, lights, both fresh-air fans, windows, hood, shower fan, shades, garden vent, lamps, garden pumps, dehumidifier, doorway fan, half and inverter change-over, red switch, exits, alarm reset.
- **Partly:** water without power (tank valve only); cooling units (remote, no wall switch); frost drain (not drawn); load shedding (no list of what to switch off); start from a flat battery (needs shore or truck); dosing; departure check (no hitch weight).
- **Missing:** fuel tap for the backup heater; switches for water heater and warmers; toilet flush without its pump; fans of power bay, battery box, mushroom chamber and garden gas leak; drinking water with the ultraviolet light out; a sign that a hand switch is not on automatic.

No line is timed against the 60 seconds.

## Proposed changes, entered in the requirements and hazard list the same day

**New hazards:** HZ-53 whole house power off while people sleep or a pet is alone, harm 5. HZ-54 false alarm, broken wire or knob stops heat and cooling, 5. HZ-55 a protection is dead and nobody knows, 5. HZ-56 no water at the taps, 2. HZ-57 a stuck warmer overheats battery or tank, 5. HZ-58 sewage or sewer gas indoors, 3.

- **SYS-006:** add heat, cooling, waking sleepers and an empty house. Say what "no second safety device" means: read strictly, a CO alarm behind a cracked heater already breaks it.
- **SAF-14:** alarm at 2,000 ppm with its own battery and no software. **SAF-12:** hot-tank thermometer.
- **SAF-21, SAF-22:** hold after any one failure, false alarms included; test below -25 °C.
- **SAF-02:** two cut-outs for frost charging and warmers. **SAF-23:** a second stop outside the heater; lock-out for every exhaust fan.
- **SYS-009:** a limit in litres behind an open tap. **New:** a test, interval and end date for every hidden protection.

## What could not be judged

- **Feeds and rest positions** of controllers and hard-wired relays: no drawing (P12, K23).
- **The power bay without its fan** was never calculated; that both inverters cut out is a judgement.
- **Hot days and cold below -20 °C** are missing from the drafted fault matrix (18,096 simulated cases), so C07, K08 and K18 rest on reading its logic.
- Lowest working temperature of packs and alarms, limits inside bought machines (makers' manuals not read here), two failures at once, road damage, real failure rates. Room temperatures come from the old floor plan.
- Fire, electrical, plumbing, heating and refrigeration professionals must judge their rows.

The interface sheets list 25 places where two designs do not fit together: `interfaces/mismatches.md` (it comes with its own branch). Read it beside this page.

`tests/test_fmea.py` checks the table's form and that this page agrees with it, not whether the judgement is right.
