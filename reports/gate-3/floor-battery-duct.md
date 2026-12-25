# Gas duct of the floor battery: the mechanical parts

2026-12-25. **DRAFT for the pack thread and ICD-14.** Plain mechanics only: tube, slope, folding pipe, checks, weight. **Whether the arrangement protects anybody is not decided here;** see [fire-engineer-questions.md](fire-engineer-questions.md). Nothing drawn or tested. Sizes of the trays: `sim/floor-pack/pack.yaml`, branch `gate2/floor-pack`, 471623c. If the modules move, places and lengths below change.

**Settled since, and it goes before this page where they differ: [gas-pipe-decision.md](gas-pipe-decision.md)** (round pipes for DEC-055, another order at the bellows, gentler leak test).

| Part | Proposal | Label |
| --- | --- | --- |
| Tube | One for each half, never joined. 80 mm inside, **1.0 mm stainless steel, 316 grade** | ASSUMED. Pressure asks for almost nothing (0.4 N/mm² at 10 kPa); stones, salt and shaking set the wall |
| Start of the duct | RoyPow: on the module's own valves. **EPT and Expion360 have no known gas outlet: there the duct starts at the tray,** so the tray itself has to be gas-tight and take the pressure. The lid sums are the pack thread's; not shown by any test | Makers' papers, read by the pack and cell threads |
| Thinner wall? | Pressure would allow 0.5 mm. **Low run: stay at 1.0 mm.** A stone hole or rust there is a leak under the floor that nobody sees, and costs the front door. Riser on the wall: 0.6 mm at the least, for dents and welding | Judgment, still to be calculated: stones, shaking and clamps |
| Joints | Welded or clamped flanges with flat seals. No push-fit, no flexible hose except one short metal bellows between module and frame | ASSUMED |
| Bends | Four at most, radius 120 mm or more, no T-piece except the tray's branch | ASSUMED |
| Slope | Falls 20 mm a metre **away from the module** to the foot of the rear wall: 46 mm over 2.3 m | CALCULATED |
| Second way out | **None under the floor.** The pack thread has since drawn an emergency mouth on the riser at 3.6 m behind a 4 kPa membrane (`floor-pack.md`); by its own page that mouth is over the poison mark at a bed window. It helps only against a block above it. The tray's membrane leads into its own half's duct; a blocked duct has no relief, so nobody sleeps aboard until it is clear | Coordinator's rule |
| Drain | At that lowest point, a **screw cap, no float valve:** it holds the duct's pressure and cannot stick open. Emptied monthly and before frost | ASSUMED. Replaces the float in the vent page |
| Hold | Clamps every 0.5 m to the frame, none to the floor panel; 20 mm of air to foam, cables and tanks | ASSUMED; heat on neighbours still to be calculated |
| Riser | Outside on the rear wall, one near each rear corner, clear of glass door, lamps and the legal width | Layout must confirm |

## The folding pipe

- 1.5 m long, joint at the roof edge. **For the road it hangs down against the rear wall,** so it adds no height; a catch holds it at the lower end. Up, its end is about 4.9 to 5.0 m above the road.
- Joint: two flanges pressed together by a lever, with a flat seal. A pipe that is not fully upright cannot be locked.
- Wind on one pipe: 57 N and 43 Nm in a 22 m/s gust, 241 N and 180 Nm at 45 m/s (CALCULATED, drag 1.2 ASSUMED). Joint and wall fixing must take that; still to be designed. Shaking on the road still to be looked at.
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

- **Back pressure** without filter, 78 mm inside, four bends, one 280 Ah cell's peak: 1.8 and 2.0 kPa (CALCULATED). What the module's valve allows is still unknown.
- **The low run is drawn level at z 485: it needs the slope above,** 20 mm a metre, 75 to 90 mm for the longest run. The gaps are 34 mm over the axle tubes and 22 mm under the rear tank, so the full slope does not fit. Least we would accept: 5 mm a metre to a screw cap at the lowest point, and no sack along the way (ASSUMED). Water kept out by the cap above and the foil at the module's end.
- **The riser stands 420 mm from the rear glass door.** That door is lost in a battery failure in any case. A closed tube there does no harm to it in other fires, as long as it leaves the door's full swing free.

## The pipe on the MG RS230

2026-12-25. Read: maker's manual 1.2 of 2024-11-08 ([PDF](https://s3.us-east-1.amazonaws.com/medusajs.cloud-data-prod-use1-20241127093450366600000001/ebc77ce6215f8f313ff%2Foffgridcentrum-6091628818836-mg-rs230-battery-51-2v-230ah-11-8-kwh-slp-handleiding-01KZ2SFKEY2J5ACW8B4D57CE2W.pdf)), **as text through a page reader; its pictures were not seen.** Drawing: `floor-pack.md`, branch `gate2/floor-pack`, 76b739d. Mechanics only. What the gas does to people is not judged here.

| Point | The manual says | Our pipe |
| --- | --- | --- |
| Size | "piping with an **inner** diameter of 80 mm" (6.3.5) | **Does not meet it yet: drawn 80 outside, 78.8 inside.** Must be 80 inside, 82 outside at 1.0 mm wall. The drawn gaps shrink by 1 to 2 mm: 13 mm under the cross tubes, 5 behind the guard bar |
| End | "in a safe area (outside)" | Outside, yes. What is safe it does not say |
| Drain at the lowest points | Recommended (8.6.1) | Screw cap, yes, one a pipe |
| Nozzle for air pressure | Recommended (8.6.1) | Yes, the same opening serves the blow test |
| Joint | Maker's flange kit MG3000473: flange, silicone gasket, Viton seal with O-ring, greased (8.6, 9.6) | Use it. Heat: Viton stands about 200 °C for long (from memory), the gas may be over 300 for a short time. **Ask** |
| Relief | "Do NOT remove the exhaust pressure relief" (3.3) | Stays |
| **Length, bends, counter-pressure, opening pressure, pipe material, two modules on one pipe** | **Nothing** | One pipe for each module, so the last point does not arise. The rest: ask |
| **Place** | **"moisture free, non-condensing and protected against fluid"** (8.3.1) | **An open frame under a towed house is not that,** whatever the IP65 of the data sheet. This is a bigger question than the pipe |
| Lean while moving | 22.5 degrees at most on any axis | No conflict seen |
| Flooding system, if ever used | Over 12 L reach the outlet (8.5.1) | Would run into the pipe and out at the drain cap |

**The riser at the sun-side rear corner** meets what the manual states for both halves, once the inside is 80 mm. Friction by our own sum, five bends, one 230 Ah cell at its peak: 1.4 and 1.2 kPa. Whether the module allows that is unstated.

**Joint in the open frame**

1. Maker's flange bolted to the module, then a short steel bellows of about 100 mm, then a clamp on the **battery's frame** within 150 mm. So shaking of the long pipe does not pull at the module.
2. The first clamp on the trailer comes after the bellows. The O-ring joint alone must not hold the pipe: a clip stops it from sliding off.
3. **Dry:** the pipe falls away from the module from the first centimetre. A drip collar of sheet steel over flange and bellows, open below. Cap and mesh at the mouth.
4. **Tests:** the air nozzle sits right behind the flange, so the blow and plug tests cover bellows, pipe and joints. **They do not test the seal between module and flange from the inside, and the test air pushes on the module's relief from outside.** Whether the relief stands 1 kPa that way: ask before the first test.
5. Look at bellows, clip and collar at every set-up; change seals every 5 years (ASSUMED).

**Slope:** if the axle tubes are 102 mm high, an underside at z 284 puts their top at 386 instead of 436: 50 mm more room. **Then 20 mm a metre may fit after all,** 79 mm for the long pipe, 36 for the short one. The pack thread has to draw it; the tube height is our assumption.

**Length and weight**

| | Before | Now |
| --- | --- | --- |
| Lengths | 7.1 and 5.7 m | 8.4 and 6.3 m (pack thread), of which 3.9 and 1.8 m low |
| Tubes, both | 17.2 kg at 0.6 mm throughout | **22 kg:** 80 inside, 1.0 mm low, 0.6 on the riser |
| Flange kits, bellows, collars, clips | Not counted | **about 3 kg,** ASSUMED |
| Joints, lever, membranes, fan, switch | 13 | 13 |
| **Together, without second mouths and jackets** | 30 | **38** |

Axles 40 mm forward: if the front half moves with them, its pipe grows by 40 mm, under 0.1 kg.

**Checks:** author only.
