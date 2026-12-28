# Who answers what

2026-12-28, main c2ab1f71 and the branches joined for revision 30 (decisions up to DEC-088). **Only open lines,** the most dangerous first in each table. Left the thread that answers, then who waits for it. Points: [N](disagreements-status.md), [M](status.md), sheets ICD. Threads that work on a branch right now strike their lines when it is in main.

Short names: **Numbers** = Keep shared numbers and rules current. **Controls** = Finish the house control program. **Electrical** = Draw the house wiring plans. **Climate** = Finish the house climate design. **Plumbing** = Make the plumbing freeze- and scald-proof. **Garden** = Plan the garden year and grow trial. **Shell** = Recheck shell strength with floor battery. **Trailer** = Choose a gooseneck trailer design. **Layout** = Lay out the tiny house interior. **Guides** = Write the owner's quick guides. **Network** = Protect the house network and updates. **Battery** = the closed threads on battery pack, gas pipe, cells, cooling and road; the coordinator reopens one when its line comes up. **Tests** = List real tests and expert reviews. **CAD** = Prepare matching CAD in three programs.

## Two documents that disagree today

Each needs one answer or one edit, no new study.

| Owes | To | What | Point |
| --- | --- | --- | --- |
| Controls, Plumbing | Trailer, Guides | **How empty the tanks must be on the road: settled at 4 L in the drinking tank, 3 in the front and 2 in the rear dirty tank** (SAF-05, SAF-48, routine 2). The program's READY still allows 8 and 3. Plumbing says how the drains get that low (7.7, 4.7 and 2.6 L stay today) and whether a probe can tell | N-55 |
| Controls, Plumbing | Guides | **Green lamp for hot water:** SAF-12 asks 60 minutes at 60 °C; the program is content after about 10 (`hot_tank_logs`) | M-48 |
| Numbers | Electrical, Climate | SAF-14 still needs one text for battery gas and refrigerant as two signals | N-42 |
| Controls, Electrical | Guides | **"Leave now" at 28 °C with cooling lost** (SAF-21, SAF-44): the drawn heat alarm only warns there | N-32 |
| Controls | Guides | **Alarm test mode knows one of four carbon monoxide devices** (P-02, P-03): the other three would end a test as a real alarm. Nineteen devices, not sixteen | SAF-45 |
| Controls, Electrical | Climate, Guides | **90% at bedtime:** SYS-006 and card 4 ask it on every cold night on shore power. The program asks only under a forecast of 0 °C and wakes at 40% instead of 80 above it; the drawn green lamps light at 80% | N-48 |
| Controls | Guides | **Children, helpless people and pets alone: settled at a forecast of 25 °C** (SAF-21, card 3). The program still says 30 | N-46 |
| Controls | Guides, Climate | **A room at 28 °C without cooling: settled, everybody leaves at once** (SAF-21, card 3), because 30 °C comes about 15 minutes later. The program still waits 30 minutes, which count only under 28 °C | N-32 |
| Electrical, Controls | Climate | **People awake on a cold night: SAF-22 now says 40% of the first half,** the same as the alarm of SYS-006, and 50% of the other. Both to be counted again with today's battery | N-29 |
| Plumbing | Electrical, Garden, Controls | `water/system.yaml` still draws zones, coil water into the feed tank, a drain from the dosing machine and the 5 L tank | M-21 |
| Electrical | Numbers | `electronics/power/system.yaml` still has six older packs (30.7 kWh), lamps of 760 W and the tie between the halves; `wiring.yaml` lists a shower fan that climate has taken out | M-13 |
| Guides, Controls | Climate | Label 7 and the program's message on smoke outdoors still name the hand vent in the door, which is out; card 1 leaves out the button for smoke outdoors | M-30 |
| Trailer, Electrical | Guides | The build plan wires and practises the ground panels, the power system keeps their leads; DEC-039 connects none | M-57 |
| Guides, Network | Numbers | Older report pages still say leave at 22 m/s ([wind-limits.md](wind-limits.md)) | M-45 |

## Battery

| Owes | To | What | Point |
| --- | --- | --- | --- |
| Battery | Layout, Guides | **An outlet that leaves a clear way out, and an answer to a pipe that blocks at night (HZ-72).** Until then nobody sleeps aboard | N-09, M-58 |
| Electrical | Controls, Guides | **The proof that the maker's contactor is open.** Without it starting a half is forbidden (DEC-063). Also the clamp for the voltage peak | N-52 |
| Battery, Electrical | Controls | Warning sensors at the battery: chosen, placed, tried | N-53, N-42 |
| Battery, Electrical | Climate | Pads that hold 8 to 10 °C, and a run of the bare battery in frost and in Phoenix heat | N-50, N-51 |
| Shell | Battery | Yes from a fire reader for the leads' six holes under the power bay | ICD-14 |
| Plumbing | Battery | A tray round the drinking tank above the battery, tried with water | N-09 |
| Tests | Battery | Press test PT-54 on a piece of the guard before it is built. At fitting 25 mm or more under the batteries, 8 or more under the cradles | ICD-14 |

## Alarms, power and program

| Owes | To | What | Point |
| --- | --- | --- | --- |
| Electrical | Climate, Guides | **Cold night alarm and night switch built and tried,** with charge meters that have contacts of their own. Until then every night on battery is refused | N-43, N-47, N-27 |
| Controls, Network | Guides | **Fire in the house while driving:** a lamp or radio in the cab. Until then a look at every stop | N-40 |
| Climate | Controls, Electrical | Smoke and gas trials at the climate units, and a technician's word on their own fans in a leak. No unit is filled before | N-17, M-02 |
| Electrical, Climate | Controls | An alarm that reads 10 ppm of carbon monoxide, chosen | M-29 |
| Controls | Climate, Guides | The hood's flap contact read by the program; a feeding that starts only at 24 L in the feed tank, 23 today | ICD-07 |
| Controls | Electrical | A second short blackout within ten minutes starts pump and heater together | ICD-04 |
| Electrical | Controls | 30 of 59 loads still have a gap ([loads.yaml](loads.yaml)) | M-13 |
| Electrical | Plumbing | Two probes of different kinds that keep power from an empty water heater, chosen; the lamps beside the panel that say why it is dark; the low-voltage relay checked with this battery | M-40, M-26, ICD-04 |
| Electrical | Controls | Heat switches at 42 °C that stop charging, chosen; the program stops at 45 | N-38 |
| Electrical, Guides | Climate | Charging from a running truck: a lead that lets the truck stand 10 m away with everybody out of the house | M-37 |
| Electrical | Garden | A stuck lamp clock tried against the hand switch at the bed | N-04 |

## Climate, garden, layout

| Owes | To | What | Point |
| --- | --- | --- | --- |
| Climate, Garden | Layout | **Noise at the pillow:** 30.4 to 33.1 dBA on damp nights against 30, the garden pump still outside the sum | N-05 |
| Climate | Guides, Numbers | A cool sleeping place for 24 hours, or a rule that says "leave" | N-37 |
| Climate, Layout | Controls | **Nobody sleeps in the raised bed before this is done:** bed door, flap and sounder built, cracks measured; air at the pillow with one fan stopped; the way from outlet to intake | N-01, N-02, M-59 |
| Climate | Controls | Real products in the list of machines | N-21 |
| Climate, Garden | Trailer, Guides | What holds the garden at 25 to 30 °C on a sunny drive | M-60 |
| Garden, Interior | Guides | **Acid rinse:** bar and tub have a place on paper (DEC-084); 15 minutes tried without power, and a place for the two 15 L cans, are open. Until then acid aboard is forbidden | M-55 |
| Garden | Controls | Sensors for the dosing machine's level unit, chosen; plants on a quarter of the pump time; who holds the nutrient water at 18 to 22 °C; a change of hardness | M-07, M-10, M-18 |
| Shell, Garden | Trailer | The feed tank's stand is redrawn on two walls with 0 overlaps (DEC-079). Open: plates in both walls (DEC-083), a mock-up, its overflow holes through the floor | ICD-02 |
| Controls | Guides | Outside screens tried in wind over 10 m/s | N-33 |
| Layout | Guides | Ladder that takes 71 s with one window jammed, 60 allowed | M-53 |
| Layout, Shell | Electrical, Guides | A storm place for the eight loose panels that holds SAF-08 and SAF-17 | M-43 |

## Water

| Owes | To | What | Point |
| --- | --- | --- | --- |
| Plumbing, Electrical | Guides | **Scalding (SAF-18): hot water stays forbidden** until ten draws from rest have been measured with a thermometer at the tap | ICD-04 |
| Plumbing | CAD | The heater's frost drain has its way through the floor on paper (DEC-080); still to be drawn in CAD, built and tried. The heater stays empty until then | ICD-04 |
| Plumbing | Guides, Numbers | Draining by hand: about 38 minutes for all water, 10 asked | M-52 |
| Plumbing | Controls, Guides | A flush after 3 days without use, which hand taps cannot do by themselves; what an hour at 60 °C costs in the saving modes | M-49, M-20 |
| Plumbing | Guides | How tank and pipes stay clean without chlorine, and after unsafe water; a place for the reserve water | M-16, M-42 |
| Tests | Plumbing | The two open drops tried with a blocked overflow (IT-12) | M-27 |

## Trailer, shell, roof

| Owes | To | What | Point |
| --- | --- | --- | --- |
| Trailer | Shell, Guides | **Axle hangers redesigned** (life 1.02 of the limit, 1.37 with the code's extra; build step R2 is stopped) and one joint run of frame and shell | N-07 |
| Shell | Trailer | Bolts with all glue gone: strength, life and the mark that shows movement; the storm set for the empty house | N-06, N-08 |
| Shell | Electrical, Guides | Roof panels: pull tests. Roof anchor: 22 kN calculated, a platform in the plan | N-12, N-13 |
| Shell | Garden, Layout | Pull test of the plates under the garden's glass front, 3.5 kN on a bolt | M-61 |
| Shell | Guides | How deep 1.9 kPa of snow is, and what people do before that | M-51 |
| Trailer | Guides | Latch, chains, breakaway switch and legs: real parts | M-56 |
| Garden, Plumbing, Electrical, Climate, Controls, Layout, Trailer | Shell, CAD | **A yes or a correction to each of their lines in the [fixing points](fixing-points.md),** read against house draft 12, before panels are ordered | ICD-09 |

## Checks

A test counts that every open point stands here and that no closed one does. A separate Claude reader checked the page on 2026-12-28; it had left out scalding, charging from the truck, the 90% at bedtime and two heat limits. Those lines are in now; the corrections are still to be read again. Battery gas was left out of that reading.
