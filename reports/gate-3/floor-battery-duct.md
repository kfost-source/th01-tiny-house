# Gas duct of the floor battery: the mechanical parts

2026-12-25. **DRAFT for the pack thread and ICD-14.** Plain mechanics only: tube, slope, folding pipe, checks, weight. **Whether the arrangement protects anybody is not decided here;** see [fire-engineer-questions.md](fire-engineer-questions.md). Nothing drawn or tested. Sizes of the trays: `sim/floor-pack/pack.yaml`, branch `gate2/floor-pack`, 471623c. If the modules move, places and lengths below change.

| Part | Proposal | Label |
| --- | --- | --- |
| Tube | One for each half, never joined. 80 mm inside, **1.0 mm stainless steel, 316 grade** | ASSUMED. Pressure asks for almost nothing (0.4 N/mm² at 10 kPa); stones, salt and shaking set the wall |
| Start of the duct | RoyPow: on the module's own valves. **EPT and Expion360 have no known gas outlet: there the duct starts at the tray,** so the tray itself has to be gas-tight and take the pressure. The lid sums are the pack thread's; not shown by any test | Makers' papers, read by the pack and cell threads |
| Thinner wall? | Pressure would allow 0.5 mm. **Low run: stay at 1.0 mm.** A stone hole or rust there is a leak under the floor that nobody sees, and costs the front door. Riser on the wall: 0.6 mm at the least, for dents and welding | Judgment, not calculated: stones, shaking and clamps |
| Joints | Welded or clamped flanges with flat seals. No push-fit, no flexible hose except one short metal bellows between module and frame | ASSUMED |
| Bends | Four at most, radius 120 mm or more, no T-piece except the tray's branch | ASSUMED |
| Slope | Falls 20 mm a metre **away from the module** to the foot of the rear wall: 46 mm over 2.3 m | CALCULATED |
| Second way out | **None under the floor.** The pack thread has since drawn an emergency mouth on the riser at 3.6 m behind a 4 kPa membrane (`floor-pack.md`); by its own page that mouth is over the poison mark at a bed window. It helps only against a block above it. The tray's membrane leads into its own half's duct; a blocked duct has no relief, so nobody sleeps aboard until it is clear | Coordinator's rule |
| Drain | At that lowest point, a **screw cap, no float valve:** it holds the duct's pressure and cannot stick open. Emptied monthly and before frost | ASSUMED. Replaces the float in the vent page |
| Hold | Clamps every 0.5 m to the frame, none to the floor panel; 20 mm of air to foam, cables and tanks | ASSUMED; heat on neighbours not calculated |
| Riser | Outside on the rear wall, one near each rear corner, clear of glass door, lamps and the legal width | Layout must confirm |

## The folding pipe

- 1.5 m long, joint at the roof edge. **For the road it hangs down against the rear wall,** so it adds no height; a catch holds it at the lower end. Up, its end is about 4.9 to 5.0 m above the road.
- Joint: two flanges pressed together by a lever, with a flat seal. A pipe that is not fully upright cannot be locked.
- Wind on one pipe: 57 N and 43 Nm in a 22 m/s gust, 241 N and 180 Nm at 45 m/s (CALCULATED, drag 1.2 ASSUMED). Joint and wall fixing must take that; not designed. Shaking on the road not looked at.
- Before raising it: look up for branches and power lines. The raised pipe is the highest metal on the house: **lightning is open,** electrical thread.

## Frost, insects, rain

- Light hinged cap that opens by itself, and 10 mm steel mesh below it. Finer mesh ices up sooner.
- Look at cap and mesh yearly, after ice storms, and before the first night after storage.

## How the house knows

| Check | When | Finds | Does not find |
| --- | --- | --- | --- |
| **Switch at the lever,** wired so that a broken wire counts as "down" | Always | Pipe not locked | Blocked pipe, leak |
| **Blow test:** 20 L/s of clean air behind the membrane, one minute. Clear tube about 50 Pa (CALCULATED) | Each evening | Blocked pipe; pipe missing | **Small leaks** |
| **Plug test:** test plug in the mouth, pump to 1 kPa, watch for five minutes | Each set-up and yearly | Leaks at joints and drain | |

A flap behind the test fan must hold the duct's full pressure. **If a check fails: nobody sleeps aboard,** and the alarm says why, without the home server.

**The plug must come out again.** It has a long red flag, and the evening blow test finds it if forgotten.

## Weight

| | Both halves, kg |
| --- | --- |
| Tubes, 7.1 and 5.7 m, 80 mm outside, 1.0 mm (pack thread's sum) | 29 |
| Pipe joints and lever, beyond the tube | 8 |
| Membranes, flaps, fan, switch | 5 |
| **Total** | **42** |

**The filter is left out:** it has no room behind the rear module and counts as zero until tested. It would add 32 kg.

## The split places, 2026-12-25

One module between the axles, one behind (pack thread: room x 2,698 to 3,207 and 3,745 to 4,254). Mechanics only; what the places mean for people is not judged.

- **Back pressure** without filter, 78 mm inside, four bends, one 280 Ah cell's peak: 1.8 and 2.0 kPa (CALCULATED). What the module's valve allows is not known.
- **The low run is drawn level at z 485: it needs the slope above,** 20 mm a metre, 75 to 90 mm for the longest run. The gaps are 34 mm over the axle tubes and 22 mm under the rear tank, so the full slope does not fit. Least we would accept: 5 mm a metre to a screw cap at the lowest point, and no sack along the way (ASSUMED). Water kept out by the cap above and the foil at the module's end.
- **The riser stands 420 mm from the rear glass door.** That door is lost in a battery failure in any case. A closed tube there does no harm to it in other fires, as long as it leaves the door's full swing free.

**Checks:** author only.
