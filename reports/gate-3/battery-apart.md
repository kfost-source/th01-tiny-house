# Batteries away from the house, or lead batteries on the frame: what the wiring says

2026-12-25. **First draft on paper, for a choice that is still to be made.** Hand sums (CALCULATED) from ASSUMED values unless marked. Nothing drawn, simulated or bought. Nothing here is shown to be safe. One separate review, its findings worked in; those corrections still need a second review.

**Answer.** Lithium batteries on carts: only if the whole 48 V side loses its bond to the house frame. That is a new earthing design. Lead batteries on the frame: they work with the inverters, but **they make it a house for the plug, not for the sun.**

> **Overtaken 2026-12-25:** the choice fell on two wall batteries on the trailer ([study](wall-batteries.md)). Sections 1 and 2 stay as a record; section 3 (lamps) holds.

## 1. Carts: a 48 V side that hangs free

**Why not as today.** Today battery minus is bonded to the frame, and one solar fault can lift the frame to 122 V ([shock study](electrical-safety.md)). A cart bonded to that frame carries the voltage out onto wet grass. A ground rod at the cart does not cure it.

| Way | Verdict |
| --- | --- |
| Isolating converters between cart and house | No. Isolated units found so far carry about 0.4 kW each; the house needs up to 2.4 kW per half, and both ways |
| Inverter on the cart, only 120 V to the house | Possible, but roof solar then needs its own 48 V battery in the house. Not followed up |
| **The whole 48 V side without a bond to anything, watched all the time** | **The one worth drawing** |

**How it would work.** Batteries, solar controllers and the inverters' battery side touch neither frame nor soil. The inverters separate 48 V from 120 V by their transformer, the 48 to 24 V converters are isolated types, so 120 V and 24 V stay bonded to the frame as today. **With one fault almost no current can flow through a person, because there is no way back.** The second fault is the dangerous one: house and grass can then be up to 122 V apart, about 150 to 165 mA through a wet body. So the first must be found and must stop everything.

**The insulation monitor alone falls short:**

- It measures against the house frame. On dry tyres and without a post, **a first fault at the cart or in the lawn cable has no path to it and stays unseen.** It needs a soil reference of its own that is checked, and a second protection that does not depend on it. The 0.3 A device is blind without a bond.
- **It does not see a body between plus and minus.** A mower that cuts the cable bares both: up to 57 V, about 114 mA wet. The cable needs a screen and a control wire along its whole length, so that a cut opens both ends, and the ban on wet ground.

What sits where, for each cart:

| Place | Part | Added kg |
| --- | --- | --- |
| Cart | Case bonded to the cart and its own rod only, never to the house. Closed cover that does not conduct | 3 |
| Cart, right at the battery | Class T fuse and a two-pole contactor that opens without its control signal | 2 |
| Cable, 8 m, 2/0 copper, two cores | Plugs that cannot be touched, with a leading control pin: pulling the plug opens the contactor first | 15 |
| House | Second Class T fuse, two-pole contactor | 2 |
| House | Insulation monitor. It opens both contactors and the solar switches of its half at the first fault | 0.5 |
| **Sum for each cart** | | **about 22** |

**Cost: still to be priced;** a guess is $1,000 to $1,500 a cart without batteries. **Losses:** 0.8% (41 W) at 100 A, 1.7% (165 W) at 200 A, next to nothing at the average 5 A of each half.

**Open, each can end it:** the battery maker asks for an earthed case, and it is still unknown whether a separate rod is accepted; whether the solar controller and its earth-fault function allow a side without a bond; US rules for a 48 V side without a bond; both halves must be watched apart, never joined; a cable on a lawn (mower, animals, theft); one monitor that fails unseen.

**Ground anchors** may still conduct to the frame. They help the monitor see a fault at the cart, but once a first fault exists the frame can carry a dangerous voltage here too.

## 2. Lead batteries on the frame

Taken: eight 12 V batteries, two strings, about 105 Ah each, about 10 kWh, of which half should be used ([box study](https://github.com/kfost-source/th01-tiny-house/blob/gate2/battery-box/reports/gate-2/battery-hookup-box.md)).

- **Inverters:** yes, at the lower edge. The maker asks for [100 to 400 Ah for each unit](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/installation.html) (by a search summary). So eight batteries, not four. The hob draws about 40 A from one string, 0.4 of its capacity in an hour; the voltage will sag and much less than 10 kWh comes out.
- **At most 5 A into each string, from all sources together** (hydrogen study). **Setting the chargers to 5 A is the wrong way:** the house itself takes about 4.3 A of each half on average, so almost nothing would be left for the battery. The limit must be measured at the string. A program may steer to 5 A; a separate relay without a program opens the sources when it is passed.
- **Whether both chargers and solar controllers can follow such a slow limit is still unknown.** Load steps like the hob switching off push the whole charging current into the string for a moment, so the relay needs a delay the hydrogen study accepts.
- **Not yet in the box study's list from this side:** a fuse and a disconnect right at the terminals of each string, and everything that can spark outside the gas space. Charging at -20 °C may need about 63 V (from memory), above this design's 58.5 V relay and 60.5 V clamp, so cold charging must be limited or the guards set anew.
- **Time to full:** from half full about 12 hours at 5 A, then about 4 to 8 more with falling current: **16 to 20 hours.** From one fifth full about 24.
- **The sun is mostly lost.** Two strings at 5 A take 540 W at most; five good hours store 2.7 kWh. Six panels bring 10 kWh on an average Denver day, and the house uses about 6 of its 13 at night. The rest is thrown away.
- **Cut-off that leaves the battery on the house:** hookup charger, solar and truck lead of each half get one common off line, apart from the red switch. The hookup may still feed the 120 V side straight through if the inverter can be set to pass power without charging; **still to be checked.** Dead hydrogen sensor: charging stops, house fans run on.
- **Escape lights** move to the alarm battery: 6 W, so 90 minutes take 9 Wh. That battery is chosen for more.

## 3. Garden lamps

About 30 strips, 740 W, 23 V at 1.05 A each. A small driver straight on the battery is out: if it fails, or if a plug comes loose, up to 56.8 V stand on a strip in a wet room. A first idea, a cut-off at 28 V for each shelf, would put a whole shelf out at every loose plug.

**Choice: separate first, then regulate.** An isolated 48 to 24 V supply for each lamp bank, set to 28 V, and behind it the same small driver for each strip. A driver that only steps down cannot give more than it gets, so neither a loose plug nor a failed driver brings more than 28 V.

**28 V is still above this design's own limit of 15 V for wet places** ([shock study](electrical-safety.md)). So strips and plugs must be sealed and out of the splash, and nobody handles them with wet hands while lit. A shock person must judge it.

- **Example supply:** Mean Well DDR-240C-24, isolated, [33.6 to 67.2 V in, 24 V 10 A out](https://uk.rs-online.com/web/p/dc-dc-converters/1792848) (by a search summary). Three on half B, which feeds 60% of the lamps, two on half A: with two, each of B's would run at 234 of its 240 W. The battery side stays under 62.9 V by the clamp of the [safety report](electrical-safety.md), so 67.2 V is enough; 75 V is wanted only if the clamp is dropped.
- **It can be set to 28 V, but its own over-voltage guard acts only between 28.8 and 35 V** (maker's sheet, read by the garden thread). **So a cut-off at 30 V sits behind each supply:** no software, stays off until reset by hand.
- One fuse before each supply and one for each shelf behind it.
- **Losses:** about 90% times 95%, so 14 to 15% together (ASSUMED), against 5% for the bare driver: 1.3 to 1.4 kWh a day more with all lamps on for 16 hours. About 5 kg (ASSUMED).
- **The 120 V bars over the root trays (IP65):** on a circuit of their own from inverter B with a 5 mA earth-fault switch, in a sealed box outside the garden room. Plugs hang above the splash line. Several bars together can leak enough to trip it; no sheet gives the bars' leakage. If each leaks up to 0.75 mA (ASSUMED), three on one switch stay at 2.3 mA, under half of 5: **three bars on each of two switches is a fair start,** to be measured on the first bars when wet. They are shed with the garden lamps.
