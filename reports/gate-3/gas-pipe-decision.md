# The gas pipe: our own answers, and one design to go on with

2026-12-25. **Working answers by the project, not by a maker or a fire engineer. Nobody was contacted.** The owner asked us to answer our own letters and move on; it is the holidays. An ASSUMED answer is a choice on the careful side, to be replaced when a real answer comes. **It is not proof: nobody sleeps aboard with this battery until a fire engineer has judged it.** Hand sums; nothing drawn, built or tested. The pipe's mechanics were read by a separate reader, findings worked in; the corrections and the fit to DEC-055 were not read again. Everything about gas and people is not reviewed.

This page covers gas and pipe only. The battery itself: pack thread. The other questions to the fire engineer: bed fire thread.

## The design, settled for now

**For DEC-055 (branch `gate2/floor-pack`, 9c322a56): two MG RS230 side by side between the axle tubes.** One pipe for each battery. RoyPow, the fallback, would use the same pipe. Details stay in [floor-battery-duct.md](floor-battery-duct.md); **where the two differ, this page counts.**

| Part | Settled |
| --- | --- |
| Way | From the battery's own outlet, low along the frame, up the sun-side rear corner, to 1.5 m above the roof panels. Never joined |
| Size | 80 mm inside. 1.0 mm stainless 316 in the low run, 0.6 on the riser |
| **Over the axle tube** | **Round.** One straight fall from the outlet, middle at z 527, to z 465 at x 3,775, the front of the dirty tank. Behind that 5 to 20 mm a metre to the drain cap. A flattened piece is the reserve, below |
| Start | MG: its flange kit MG3000473. RoyPow: a steel cap over its valves, not drawn, because no drawing of the valves could be read |
| Behind it | Air nozzle, a clamp on the battery's frame, **then** the 100 mm steel bellows, then the trailer's frame, never the axle. So the bellows takes up what battery and trailer move against each other. Clamps on the low run let it slide: hot, it grows by about 18 mm. A clip against slipping, a drip collar |
| Fall | Away from the battery, 20 mm a metre if there is room, never under 5. Screw cap at the lowest point |
| Top | Folds down for the road; cap and 10 mm mesh; a switch shows whether it is up |
| Second mouth | On the riser at 3.6 m, 4 kPa, as drawn by the pack thread. For emergencies only |
| Checks | Blow test every evening. **Leak test at each set-up: hold 0.3 kPa with the plug in and measure the air it takes,** instead of 1 kPa watched for five minutes. One degree of warming changes a closed pipe by about 0.35 kPa, so watching the pressure would show nothing |
| Left out | Filter, any opening under the floor, MG's fluid system |

**If a check fails, nobody sleeps aboard.**

### Does it fit?

Yes on paper, now that the pack thread has moved the rear cross tube 235 mm back. By `sim/fire/pipe_flat.py`, CALCULATED from DEC-055 and the dirty tank's place (branch `gate2/quick-drain`), which the pipes pass under:

| MG's outlet | Air over the axle tube, 5 mm of tolerance taken off | Air under the rear cross tube | Air under the dirty tank | Fall |
| --- | --- | --- | --- | --- |
| At z 527, as measured in the manual's picture | 21 mm | 32 mm | 41 mm | 164 mm a metre |
| 10 mm lower | 15 mm | 35 mm | 41 mm | 138 mm a metre |

Water runs away from the battery in both cases. **Two things are open:** the plastic tank needs a heat shield of steel over the hot pipes, not drawn; and at the rear bar the pipe's middle ends near z 445, so pipe and drain cap hang more than 100 mm below the bar. The road study has to accept that. No pipe turns to the sun side before x 4,435, because of the drain at y 400. MG's real drawing must confirm the outlet and the size of the flange, which we do not know.

**Reserve, if the drawing shows less room:** a flattened piece over the axle tube, 50 mm high and 111 wide inside, same area, starting right at the flange. Friction for one 230 Ah cell rises from 1.4 to 1.5 kPa, the flat side bends with 38 N/mm² at 10 kPa. MG's manual asks for "an inner diameter of 80 mm", so this would need its yes.

## The makers' letter, questions about gas and pipe

| Question | Our working answer | Label | What we do |
| --- | --- | --- | --- |
| How much gas and poison? | One MG cell 170 to 345 L and 12 to 26 g of hydrogen fluoride; a whole module 2,800 to 5,500 L and 190 to 420 g, perhaps 610. One RoyPow cell 14 to 32 g, a module 230 to 750 g | CALCULATED from other makers' cells, `battery-spread.md`, branch `gate3/battery-spread` | Count the upper figure and a whole module |
| How fast? | One cell in about 9 seconds | ASSUMED from the reported peak flow of a 280 Ah cell; other tests took minutes | Pipe sized for the peak |
| Did the gas burn in the test? | Unknown | | Count unburnt gas for poison, burning gas for heat |
| Where does it leave? | MG: outlet for an 80 mm pipe. RoyPow: valves on the back | SOURCED, makers' papers | Pipe starts there |
| Opening pressure, and counter-pressure allowed? | Not stated. Valves made for car batteries open at 5 to 20 kPa ([source](https://chargedevs.com/newswire/freudenbergs-new-diavent-maxflow-vents-over-190-liters-per-second-in-ev-battery-thermal-runaway-events/)) | ASSUMED that about 2 kPa is allowed | One cell at its peak: MG 1.2 to 1.5 kPa, RoyPow 1.8 to 2.1 (CALCULATED), **so RoyPow's longer pipe is just over.** If RoyPow is chosen, ask first |
| Two cells at once? | 5 to 6 kPa for MG, 7 to 8 for RoyPow's larger cells | CALCULATED | **Over our 2 kPa. Not covered.** The second mouth (4 kPa) might open too, lower than the pipe's end; not summed |
| Whole module? | The pipe can carry the cells only if they go one after another | ASSUMED | **Not shown** |
| Length and bends? | Not stated. Ours: 8.4 m at most, five bends | ASSUMED allowed | Shorter where possible |
| Flat piece instead of round? | Manual asks for "an inner diameter of 80 mm" | Not needed now | Round pipe. The flat piece stays a reserve |
| Do the seals stand the heat? | Gas about 326 °C was reported for one cell; Viton lasts at about 200 (from memory) | ASSUMED: **no, not after a failure** | Clip and bellows hold the pipe without the seal. A leak there counts as the front door lost. Pipe and seals are scrapped after any event |
| Does the relief stand test air from outside? | Not stated | ASSUMED: only a little | Hence 0.3 kPa. A leak shows 30 to 55% of the flow it would at 1 kPa |
| Kit allowed outside a rack? | Not stated | ASSUMED yes, under a collar | |
| Dry place? | MG wants it "moisture free, non-condensing". An open frame is not | SOURCED. **A conflict, not an assumption** | Collar and splash cover help; only MG can lift it |
| MG's fluid against spreading? | Optional by the manual; whether it ran in the test is unknown | SOURCED / unknown | Not fitted, counted as nothing |
| Sealed contactor in burnable gas? | No maker's word | ASSUMED: it can spark | No contactor, switch or loose plug beside the outlet or under the fire floor |

## The fire engineer's letter, questions about the pipe

Handed to the bed fire thread, which answers the letter as a whole.

- **Is a raised pipe a sound idea?** ASSUMED: the least bad way we found, because every lower outlet does worse in our sums. It is not shown to be enough: in a fast burst one cell of either battery is over our mark of 95 ppm.
- **May a filter count?** No. It is left out.
- **How should the spread of the gas be shown?** ASSUMED: by simulation and by a test with the real battery. Neither exists, and no simulation is prepared.
- **What if the pipe is blocked low down?** We found no way out that works. So the evening blow test is a condition for sleeping aboard, not a comfort.

## What this lets the others do

- **Pack and trailer:** draw the round pipes and their clamps after DEC-055.
- **Plumbing:** no drain between x 2,540 and 3,760, as DEC-055 says.
- **Weight:** 46 kg for both pipes with second mouths, as DEC-055 counts, and 6 for jackets.

## What would change it

1. MG's drawing puts the outlet's middle below about 505 mm: then the flattened piece, with MG's yes.
2. A maker allows less counter-pressure than the table shows: then 100 mm pipe.
3. A fire engineer refuses the raised pipe. Then the battery cannot stay under sleeping people in this form.

**Not answered:** how the place round the axles changes the gas at doors and windows. An automatic safety filter stopped that work, and it was not tried again.

**Checks:** the separate reader recomputed the gaps and pressures and agreed; it corrected the flat piece, the bellows, the water's way, the leak test and the bending. `tests/test_pipe_flat.py`, 7 passed, only repeats our own sums.
