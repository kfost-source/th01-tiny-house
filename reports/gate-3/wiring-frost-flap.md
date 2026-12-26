# Wiring: a full drain stops the cooling and leaves the heating, garden flap, water stops

2026-12-26, on main 4c0f777d. Answers [the plumbing page](plumbing-three-points.md) and the wiring list of climate's garden flap (`reports/gate-3/garden-flap.md` on branch `gate3/garden-flap`, 83584bc). Sheets E1, E4, E5 and E9 in `electronics/power/wiring/`, made from `electronics/power/wiring.yaml`. **Design stage: the logic is SIMULATED on the plan as written, trial on real machines still to come.**

**Result:**

1. **While it is over 10 °C outdoors, a full drain or a cut wire stops one climate unit. Under 10 °C no drain can take a unit's power, so the heating stays.** Then the program alone ends cooling and drying. Heat comes before a dry floor: the worst case in the cold is up to 1 L of water an hour in the water bay or the sink cupboard, with the leak tape speaking.
2. **Two separate 24 V supplies: confirmed.** One from each battery half, each with its own converter. The climate units' contactors hang on a shared bar that both feed, so by logic one lost supply stops no unit. **Its load is still to be shown:** one converter gives 15.7 A, and the bar with the dosing machine's peak asks 17.8, with garden pumps and refrigerator starting about 28 (fresh reader's sum; about 13 on average). A sagging bar drops both units. So the program and later the wire must rest dosing and pumps while one supply is gone, or the converters grow. A short on that bar still stops both. The stops themselves hang on the two 12 V supplies with alarm batteries.
3. **Found on the way: 26 broken wires, each by itself, take the heating of both units.** They are the wires of gas, smoke, fire, parking and air alarms, where a break has to count as the alarm. **A 27th single fault does the same: the hob's contactor KHOB welded shut,** older than this page. So heating by the climate units is one protection against frost and needs others beside it. The frost valves need neither unit nor power.
4. **The garden flap is in the sheets,** with fan and flap on one line.
5. **Weight: about 1.1 kg more** (ASSUMED), about 3 W more for relays. The bedtime charge of 90% on battery still holds, with 0.05 kWh to spare (0.11 before). That is less than the error of a good meter: it just holds on paper.

## 1. The stop of one climate unit

**How it works.** Each unit's contactor lines (513 for the rooms; 507 and 508 for the garden) get three contacts side by side. One of them is enough to keep the power:

- **the drain is free:** relay KDRR (line 524, level contact in the rooms unit's funnel) or KDRG (525, kitchen funnel and the 90% mark of the rear dirty tank);
- **thermostat 1 says "under 10 °C outdoors",** relay KOC1 (526);
- **thermostat 2 says so,** relay KOC2 (527), with its own cable, fuse and 12 V supply.

**After a stop in warm weather** the unit comes back by itself, 30 minutes after its drain is free, or at once when it gets cold outdoors. So a flickering contact cuts it twice an hour at most. **A cut wire of a level contact counts as full.**

**Tried by the program** (`wiring.py`, table "Full drains" in [faults.md](../../electronics/power/wiring/faults.md), tests in `tests/test_wiring.py`), with all parts well and with every broken wire, stuck contact, stuck relay and dead sensor, the cold before the drain and the drain before the cold:

| Full | Over 10 °C outdoors: stops | runs on | Under 10 °C: has power |
| --- | --- | --- | --- |
| Rooms unit's funnel, or its wire cut | rooms | garden | both |
| Kitchen funnel or rear tank, or a wire cut | garden | rooms | both |
| Drinking pipe leaks, all tapes wet | none | both | both |
| Everything full | both | none | both |

**Under 10 °C no broken wire, dead relay or dead thermostat of this stop takes a unit's power, with full drains or free ones, and at any temperature no drain stops the other unit.** Shorts are outside the program: a crushed outdoor cable costs its own fuse and its own thermostat.

**Three ways were drawn and attacked by three fresh readers, one after the other:**

| The full drain stops the unit | Verdict |
| --- | --- |
| while the rooms are over 18 °C | Out. Saving mode keeps the rooms at 17 °C, so the stop would be gone on ordinary days; between 18 °C and the wished warmth heating was gone |
| while the unit's own pipe is cold, for 15 minutes | Out. In a cool house the resting unit's pipe is cold too, so it could stay off for good; defrosts of 12 minutes cut it |
| **while it is over 10 °C outdoors** | **Chosen: no timing of the unit, no guess about the unit.** The third reader found the rule sound and eight weak points in its wiring: worked in, read by their author only |

**What it leaves open**

- **Under 10 °C outdoors a full drain is a matter for the program and people.** The program reads every level contact (lines 469, 470) and then asks that unit for heating only. If it fails, water runs over, up to 1.06 L an hour. **The rear tank has 7 L left at 90%, and the sink fills the same tank:** hours, so it is emptied the same day.
- **Heating stops too between 10 °C outdoors and the wished warmth indoors,** for the unit with the full drain. Mild weather, the other unit heats on.
- **A unit gets its power back, and its own last setting with it.** After a stop while cooling it comes back set to cooling. So the program sends HEAT again after every return and repeats it until warm air is seen, else alarm; without the program a person does it by remote. A lost program leaves a house without heat with or without this wiring.
- **A drain stop is an everyday event. Together with one single fault it can leave no unit at all in warm weather:** 44 of 1,600 single faults, 27 of them also with free drains. On a hot day: shades, and the drain first (SAF-21 stays unmet).
- **A thermostat that says "cold" for ever ends the stop of both units.** The program compares both with its own outdoor sensor. Each summer month: lift each float by hand, the unit has to stop.

**The thermostats:** two makes, close under 10 °C, open again by 13 at the latest (ASSUMED), one contact each. One hangs in the shade under the house, the other on the wall away from sun, lamps and the outdoor units' air. Even 5 °C wrong they speak well before frost.

### What the unit has to do: buying requirement

| | Must | State |
| --- | --- | --- |
| 1 | **After a power cut it starts by itself with its last setting, without remote or phone** | Said in the manuals of two 115 V families with R-454B: [ACiQ](https://cdn.shopify.com/s/files/1/0696/7174/7813/files/ACiQ-9000-BTU-24-point-6-SEER2-Single-Zone-Wall-Mounted-Mini-Split-System-Installation-and-Owners-Manual.pdf), [Pioneer Quantum Ultra](https://www.sylvane.com/cdn/shop/files/owners-manual-pioneer-quantum-ultra-high-wall-ductless-mini-split.pdf) (SOURCED, read in a machine summary). No unit is chosen yet |
| 2 | It waits 3 minutes by itself before the compressor starts again | Said in both |
| 3 | The maker allows its power to be cut while it runs, now and then | Still to be asked |
| 4 | **Trial before use:** power cut for a minute, an hour and a night, in heating: it has to heat again each time. Defrosts with a full funnel: is there really no water? | Planned |

### The other way: an input for "no cooling"

Climate asked for a unit with such an input. It would stop the cooling at once and for good, so it would keep the heating in mild weather too. Two makers' 24 V adapters were read (SOURCED, machine summaries):

| Adapter | "Cool" and "heat" by wire | A cut wire of the mode signal means |
| --- | --- | --- |
| [Trane ZADPDUCT24V](https://elibrary.tranetechnologies.com/public/residential-hvac/Literature/Installation/DLR-SVN008A-EN_03212026.pdf), switch SW1-1 at 0 | voltage on O/B: cool; none: heat | **heating: right** |
| The same, SW1-1 at 1 | voltage: heat; none: cool | cooling: wrong |
| [Bosch Climate 5000 gen 4](https://www.bosch-homecomfort.com/us/media/country_pool/documents/installation-manuals/ductless-minisplits/climate5000_gen4_24volt_interface_iom_5x5_en_09.2025.pdf) | voltage on B: heat; none: cool | **cooling in frost: wrong** |

- **If such a unit is bought:** 24 V on its mode wire has to mean "cool", none "heat", and the level contact cuts the call for the compressor only while cooling is asked. Cutting the mode wire alone is forbidden: a call to cool would then turn into heating on a hot day.
- **With either adapter, "all signals lost" ends in a unit that stands still,** so a break there has to be counted too.
- **Chosen: the thermostats outdoors,** because they work with every unit and need no adapter. **A unit with a right input stays welcome:** then KDRR and KDRG block the call for cooling instead of the power, at any temperature.

## 2. The 24 V supplies

- **V24A and V24B exist:** lines 110A and 110B, a converter of 16 A behind each battery half. With both batteries off a post feeds a third one (PSD).
- **All climate contactors hang on the shared bar V24E,** which takes from all three over diodes. Until now one fuse of 10 A (line 112) fed it: **one blown fuse would have taken both units, heating included.** New: a second feed, line 139, with its own diodes, fuse and wire. **Each feed has to carry the whole bar alone:** about 8 A with relays, valves, fans, router and heating cable (CALCULATED by hand from ASSUMED parts), plus half an ampere for each large contactor as it pulls in. So both fuses are 15 A now, no more 10. The cable list's W11 (5 A) counts the branches only and still has to follow. Either 24 V supply or either feed can go, and both units run on (tried).
- **Still one point: a short on the bar itself.** The plumbing page asked for own supplies; that would need the whole alarm chain twice, about eight relays more. So the bar is short, covered, inside the closed bay and made for 30 A, and every line leaves it over its own fuse.
- **A blown feed shows only by a lamp in its fuse holder.** Twice a year each feed's fuse is pulled in turn: everything has to run on.
- **One battery half gone** still takes the machines on its own 120 V panel, as before. The rooms unit moves to the other half or to the post by the knob at the bed; **for the other half the garden unit has to be switched off first.**

## 3. Garden flap and climate's list

| Asked | Drawn |
| --- | --- |
| Flap on the fan's line, one cut stops both | Line 436 feeds both; 455 the flap's drive, 456 the fans |
| Two end switches, each with "shut" and "moved away" | Lines 460 to 463 to the program, four inputs. **Each switch has a second block of contacts** for the wires here, so that the program's inputs share nothing with them |
| Fan only after both leaves have moved | Also by wire, line 456. A broken wire there stops the garden fan, and the garden gets damp: the program has to report it |
| Lamp "garden flap shut" | Line 457, both seats in series, no program needed |
| Exchanger's fast step alone | Line 453. In frost on a small post only this step rests |
| Flush pump P-402 on KSPK1 and KSPK2 | Line 916, 10 A (ASSUMED until the pump is chosen) |
| Heating cable at the outdoor units, 25 W, current watched | Line 458, 24 V, under 3 °C, asked by the program while a unit melts its frost; off at the 3% warning |
| Water contact in the exchanger's tray | Line 464, warning only |
| Speed signal for the garden fan | Signal wire from the program, 60 or 30 L/s; without it the fans' own rule counts: **to be fixed with the chosen fan** |

## 4. The plumbing's other points

- **Smoke or a hob alarm** stops the pump (line 911) and shuts the house valve (906) until a person resets the alarm. **New: the hob alarm also cuts the hob, over both its contactors** (502, 505). **And the hob asks with two contacts now:** with one of them stuck it would have switched itself on as soon as both climate units stood still. It needs four contacts and has to stay in alarm until reset by hand: a buying requirement.
- **Frost at 5 °C (TS-107), four sensors,** now opens the latched water chain: both pumps, both main valves, city water and the water heater off, back only by a person's hand **with all nine drain knobs shut.** The climate units go on heating.
- **Leak tapes:** bath cover, sink cupboard, water bay. They stop water only.
- **Corrected on the way:** the dosing machine's line had a fuse of 5 A; it draws 237 W at its peak, 9.8 A. Now 15 A, as the cable list W12 has it.
- Channel, steel cover and trays go onto the frame's bonding wire (SAF-09); this wire is part of the electrical safety page and still to be drawn.

## Weight

| | kg, ASSUMED |
| --- | --- |
| Two outdoor thermostats with cables | 0.25 |
| Seven more relays, two of them slow, counted | 0.5 |
| Second feed with diodes and fuse, contact blocks, lamp | 0.2 |
| Wires | 0.15 |
| **Together** | **1.1** |

Level contacts, tapes, flap switches and heating cable are in the plumbing's and climate's own lists. **With climate's 1.65 kg the likely sum of 5,668 becomes about 5,670.8, rounded 5,671: 1 over 5,670.** Since then checked: 8.6 kg of given-up drip troughs were still counted and are out, sum 5,662 (revision 23). 201 relays and contactors, was 194; no contactor.

## The search for a proof that the battery box is off

**Still to be found; starting a half stays forbidden** (DEC-063).

Read again on 2026-12-26 (SOURCED, machine summaries): the maker's [data sheet](https://www.master-instruments.com.au/files/battery_information/mg_master_lv___technical_specifications_1.pdf) and [manual](https://manuals.plus/_mg/master-lv-battery-management-controller-manual) of the Master LV.

| Signal of the box | Usable as the proof? |
| --- | --- |
| Main contactor, open without power | Its position is led out nowhere on these pages |
| "Allowed" contacts, for charging and giving | Forbidden for this: they can stand after a trip |
| **"Programmable contact", free of voltage, 0.8 A at 60 V** | **New lead.** What it can be set to follow is unstated. If a program sets it, it is a statement of the box about itself, like "allowed". Only one, two are needed |
| Status signal 13.5 V, and ten flashes for "main contactor failure" | The same, from the box's own program |

**What a right part looks like:** the [Gigavac GV200](https://cdn.shopify.com/s/files/1/0607/9699/3689/files/gv200.pdf), which we plan for our own cut-off, can be had with a helper contact joined mechanically to its main contacts; it opens within 12 ms. **So the question for the maker is short: can the box be had with a main contactor that has two such contacts, led out?** It waits until contact with makers is allowed. Opening the box ourselves stays forbidden.

## Named by the fourth fresh reader before merging, still open

1. **The new relays shorten the alarm batteries' reserve.** KDRR, KDRG, KOC1 and KOC2 hang on the two detector supplies: with both battery halves dead the 12 Ah battery feeds its relays about 16 hours, 20 before. And a crushed outdoor cable costs only its own fuse if the 1 A fuse blows before the 2 A one ahead of it; else that detector way counts as smoke and both units stop. **Next: feed these four lines from the halves' 12 V alone.**
2. **A hob alarm alone shuts XV-102 and leaves the water heater on,** which then has only its own vessel and relief valve (FM-W30 asks for "heater off by wire"). **Next: a hob alarm contact in line 503.**
3. **The hob alarm is tried here as two devices, and one with four contacts is to be bought.** If that one is dead, hob, pump and XV-102 all stay on. No product is chosen.

## For the others

- **Climate, the unit's purchase:** the four lines above (this counts before item 7 of the garden flap's page). An input for "no cooling" is no longer a must; it stays the better way, if "no voltage" means heat.
- **Plumbing:** when the unit is cut while it cools, its wet coil drips on for a while, perhaps 0.3 L (ASSUMED). **So each level contact sits so low that 0.3 L still fit above it.** The funnels' real volume is still to be checked against that.
- **Control program** (main's program has none of this yet, so in the cold only people end cooling into a full funnel)**:** with a full drain ask that unit for heating only, **in the cold this is the only stop;** send the wanted setting again after every return of power and look for warm air within 10 minutes, else alarm; message "one climate unit rests: drain", and which one; a unit that stands for its drain counts as heat for the cold limits only once it has been seen heating; read lines 460 to 474; a dead feed (467, 468) is a warning only, and what stands beside it counts for nothing and the cable's current; report a garden fan that stands still while asked.
- **Night:** one unit that stands for its drain keeps the green lamps lit while the other one is well: a message, no siren (lines 708, 710). A unit without power under 10 °C, or both out, calls the siren. RUOK and GUOK have to say "well" as soon as the power is there and show a loss 5 minutes late, so that a cold front at night stays silent. **A rear tank over about 75% is emptied before the evening;** one night can bring 8 L (CALCULATED).
- **Shared numbers:** 1.1 kg, 201 relays and contactors, 66 W off the grid (63), power equipment 161.7 kg (161.1), aged battery without heating 56 h (57); a decision number for "a full drain stops a unit only over 10 °C outdoors"; failure table: outdoor thermostat stuck warm or cold, unit that forgets its last setting, bar V24E shorted, fan switch stuck.
- **Hob alarm (K-06):** four contacts, stays in alarm until reset.
- **Parts list:** two outdoor thermostats of 10 °C in two makes, two relays that pull in 30 minutes late, two level contacts, one more float contact in the rear tank, two flap switches with two changeover blocks each.

## Checks

- `tests/test_wiring.py`: 148 tests; 147 passed at first. One found 4 W more relays at night than the bedtime sum held; the sum now holds them, and that test and the bedtime test pass. The search over 1,600 single faults for the drains runs in it.
- The start lock's circuit is unchanged: fingerprint 8d0f484bf57d36ea, so its walk of 2026-12-25 still counts.
- **Three fresh separate readers** (Claude, program runs, no persons), one after the other: 12, 10 and 8 findings. The first two each brought down a rule; the third let the rule stand. **The mends after the third are tried by the program and read by their author only.**
- **Outside the program:** time, temperature, shorts, a loose common minus wire, two faults at once, the real unit.
