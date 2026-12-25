# Hydrogen from a box of sealed lead batteries

2026-12-25. **DRAFT, a study: hand sums only, no simulation, no test, not a verdict that anything is safe.** It judges the version for a house that lives at a hookup without carts: eight sealed lead batteries of 12 V and 110 Ah, two strings, one for each half of the house, both in one box under the floor behind the wheels, as the battery thread describes it in `reports/gate-2/battery-hookup-box.md` (its branch). Sums: `sim/fire/lead_box.py`.

**Answer: worth keeping as the fallback, but not with 20 A a string. The slots cope with normal charging, not with stuck chargers, and not with snow on both sides.** Advice: chargers that cannot give more than about 5 A a string, a cut-off that stops charging, then vents and a hydrogen sensor. None of these does it alone.

## 1. Do the slots hold hydrogen under 1%?

Hydrogen burns from 4% in air; 1% is a quarter of that. Slots and mesh counted half free (320 cm² low and high each), 250 mm between them, 100 L of air in the box: all ASSUMED. Evenly mixed, still air. **Real gas lies thicker under the cover, so the figure there is higher.** Both strings stuck at once:

| Case | Litres an hour | Both sides open | One side shut by snow | Low openings shut too | Everything shut: time to 1%, to 4% |
| --- | --- | --- | --- | --- | --- |
| Boost charge | 18 | 0.3% | 0.5% | 1.9% | 3.4 min, 13.8 min |
| 5 A a string | 101 | 1.0% | 1.6% | **5.9%** | 0.6 min, 2.4 min |
| 20 A a string | 403 | **2.5%** | **3.9%** | **15.0%** | 0.1 min, 0.6 min |
| 35 A a string | 706 | **3.6%** | **5.7%** | **21.7%** | 0.1 min, 0.3 min |

CALCULATED. The battery page finds 1.8% at 20 A and 3.1% at 35 with the common rule of 0.1 m/s through 640 cm² taken as fully free. Both ways agree on the point: 20 A does not hold 1%.

- **Least opening at 20 A: there is no sensible one.** 1% takes about 1,240 cm² free, low and high each, and twice that if one side may be shut. The current must come down instead.
- **Least opening at 5 A a string: about 200 cm² free on each side, low and also high,** so 400 and 400 in all, after mesh and guards are taken off. That gives 0.8% with both sides open and 1.3% with one shut. It passes 4% if the low ones are shut too, so it holds only together with the cut-off. 5 A refills an empty string in about a day; at a hookup that may be enough. The makers' charging range must be read first.
- **Snow or ice on both sides: no charging at all.** Even normal boost charging could reach a burnable mix in about a quarter of an hour. Snow low down is the likely case.
- **Frost against air:** let the air wash only over the tops. Foam that does not burn stands tight around sides and bottom of the batteries, and the low openings lead into the space over their tops, still 250 mm below the high ones. Then the cold air touches one face, not five. The gain has not been worked out, and small openings must not be the way to save heat.
- **Where the slots end matters more than their size.** A slot that ends under the floor fills the bays between the frame beams, and skirts or a snow bank turn the space under the house into a second box. Each high slot needs its own rising duct to the outside edge, or the bays above must be closed flat and gas-tight and the space under the house must stay open. A duct slows the flow, so its size must be worked out again.

## 2. Distances

- **Sparks inside: 0.5 m from the batteries' own vents in normal charging,** by the formula of EN IEC 62485-2 as remembered; the standard was not read. In so small a box: no relay, fuse, socket, switch or ordinary sensor inside. The same formula with 20 A all making gas gives 1.4 m, 1.7 m at 35 A; it was not made for faults. **So keep 1.5 m around each slot mouth free of sparks and hot parts** (ASSUMED).
- **Air inlets: keep the 3 m of SAF-14.** If the house drew in all the gas of the 20 A case with 15 L/s of fresh air it would hold about 0.7% hydrogen, and 1.3% at 35 A. The poisonous hydrogen sulfide of an overheated lead battery has no figure yet.
- **Ways out: 1 m, as in SAF-01, is not shown for a fire that vents at the slots.** Put the mouths as far from both doors as the house allows.
- **A single row across, 0.45 x 1.6 m, does not change the distances; it changes where they start.** They count from the mouth of the duct. The row ends about 0.4 m from the outside edge, so the ducts get short, which is good, but the mouths come nearer to wheels, spray, windows and inlets. At the short ends a slot of 0.45 m must be about 90 mm high for 200 cm² half free. The cover should rise from the middle to both ends.
- **The diesel heater ahead of the wheels is right for this version.** My advice to put it back behind the wheels was for the carts only, where that bay is empty. The heater, its air inlet and its exhaust stay 3 m from the slots until someone shows less will do.

## 3. Cut-off and sensor

- **The cut-off is the main guard.** Right as described: apart from chargers and home server, opening hookup, sun and truck leads, battery staying on the house. Add: the two strings are never joined; **current** and temperature for each string, because a battery with a shorted cell can heat itself while the voltage looks normal ([paper on measuring each string](https://www.vertiv.com/48dc48/globalassets/documents/battcon-static-assets/2012/thermal-runaway-prevention-using-per-string-measurements.pdf)); a lost temperature signal counts as hot; it opens if its own power fails; two contacts in series, each checked by itself about once a month, because this house may stand for months and a welded contact would stay hidden.
- **Sensor: needed, but not enough.** With everything shut the mix can burn within a minute or so, faster than many sensors answer, and it sees only its own place. It must be a kind made for burnable gas.
- **0.4% is a good first step, not the only one.** Normal charging gives 0.3 to 0.5% in this sum, so at 0.4% it may trip without a fault. Two steps: **0.4% stops all charging and sends a message; 1% is the gas alarm: fans off and everybody out.** Measure what normal charging gives before fixing either. A second detector indoors, at the ceiling above the box, sounds the gas alarm at once.
- **Dead sensor: no charging and a loud message, but fans stay on.** People asleep without any fan head for about 6,900 ppm of carbon dioxide (SAF-14). Decided provisionally by the project lead, for lead only, and only while the box vents outdoors by itself and has no opening into the house; if gas can come inside, a lost signal counts as gas, as it always does for lithium.
- **Stopping the charge does not empty the box.** Gas stays while the openings are shut, and cells go on gassing for a while, about an hour from memory. Before a reset: openings free, at least an hour gone, hydrogen low, and a person has looked. A carbon monoxide alarm can sound on hydrogen too: treat it as real and leave.

## 4. The floor above

- **Gas-tight, with no hole:** cables leave through the side in sealed glands, never upward.
- **Fire:** eight cases hold about 16 kg of plastic (ASSUMED), 560 MJ, three times the 5 L of diesel. The openings feed about 60 kW, so it could burn for more than two hours. It needs a steel cover, an air gap and a board that does not burn: under 60 °C above for 30 minutes, as in SAF-01. That buys time to leave, not to stay. The build-ups in [fire-barrier.md](fire-barrier.md) are a start, not a proof for this box.
- **No burning foam** at sides and bottom. Ask for cases with a flame-retardant rating. The bench above is not a store.
- Larger openings help against hydrogen and feed a fire: one more reason for less current instead.

## 5. How the rules would read for lead

Proposals; the requirements thread decides.

| Rule | Falls away | Stays | New |
| --- | --- | --- | --- |
| **SAF-01** | Spread from cell to cell, hydrogen fluoride | Gas indoors under a quarter of what burns, carbon monoxide limit, floor above under 60 °C for 30 minutes, vent 1 m from every exit, no gas or flame that reaches the way out | Under 1% at the highest point in normal charging, also with one side shut; under 2% with both strings stuck until the cut-off acts; a limit for hydrogen sulfide, to be set by a specialist |
| **SAF-02** | Lithium's numbers | No charging when frozen, cut-off without software | The cut-off of section 3; no charging with the vents blocked |
| **SAF-10** | Nothing | The battery box stays one of the fires people must escape from | Dense smoke from burning cases instead of a gas jet |
| **SAF-14** | Nothing | 3 m from battery vent to every air inlet; fans stop on battery gas and everybody leaves | A dead sensor alone does not stop the fans |

## What would prove it

A trial with a copy of the box and helium, at 18, 101 and 403 L an hour, still air, one side shut, then both, measured under the cover and in the frame bays. Then the cut-off with each part made to fail. A fire engineer must judge the whole. **Unknown:** the makers' gas figures, hydrogen sulfide, the true air space, real snow, wind that pushes gas back.

**Checks:** one separate review by a Claude helper: 10 findings, worked in. The worst: the first current limit just touched its own mark, vent areas forgot the side shut by snow, and the cut-off missed a battery that heats at normal voltage. The corrections and the change to the newer battery page were not reviewed again.
