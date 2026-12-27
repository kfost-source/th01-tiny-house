# The garden's slot, the outdoor units' meltwater, and what draft 11 found at climate's parts

> **2026-12-26, before the join: a second fresh reader stopped the meltwater design of section 2 again. It is sent back to climate and stays out of the shared numbers. The slot, the exchanger and the flap's axle stand.** The 0.8 m of before counts on, and it FAILS. What the reader found, by hand sums:
>
> 1. **The channel in the trays freezes.** Bare sheet of 0.8 mm carries the cable's heat sideways: its metal gets only 3 to 5 K above the air. At -20 °C a channel asks for 55 to 115 W/m, 15 are given. It needs a gutter of its own with foam, or far more heat.
> 2. **The hose's mouth buries itself.** At 120 over the ground a cone of ice reaches it after 18 hours at 24 L a day, 9 at the planned rate. Then the hose backs up and spills 0.8 m from the door. Mouth at 300 or more, and "mouth iced shut" joins the failures.
> 3. **The lower tray meets the unit's feet:** tilted, its rim reaches z +7.6 to +9.4, the table says -5, the feet start at 0. 15 deeper, or tapered rims.
> 4. **With the hose forgotten a live 115 V plug hangs under a dripping tray,** and a ground-fault trip there takes the trays' heat as well. The hose gets a cable of its own that its contact switches; both rest when both units are off.
> 5. **SAF-02 asks every warmer of pipes for a thermostat, a cut-out reset by hand and a heat fuse.** Only the thermostat is named. A cable of constant 15 W/m in dry foam could rise about 44 K; "self-regulating" was dropped.
> 6. **A blocked upper spout spills from z 610 at 0.8 m, unseen:** the only water contact lies in the lower tray.
>
> Also: the cable has to run out and back in the lower tray, 5.1 m and 77 W; the overflow notch can ice up too, so the steps' side stays dry only while it is free; a spill at the coupling lies 190 beside the rear anchor's line (SAF-17: ice there means no sleeping aboard); 19 mm without a strainer can be blocked by chips of ice; wind blows drips past a tray that is only as long as the unit. **Holds by the same reader:** distances, falls, radii of the ice, the hose's own heat, 2.1 L up to the notch, 0.9 m to the battery's gas pipes.

**2026-12-26. Answers to the reader of house draft 11** (branch `gate2/house-draft-v11`, 4d19f33c). Design stage, on paper, PROVISIONAL.

- **The slot for air is still there, and the two closed gaps were always meant to be shut.** 868 cm² are open in the drawing, 866 were asked. **New: the tilted root tray stands in front of part of it. 727 cm² stay free straight past the tray,** 430 are the least.
- **Meltwater fails at 0.8 m from the rear door. New way, to be tried in the cold: both trays drain into one warmed hose whose mouth lies 3.0 m from the door and its steps,** straight out on the door side of the house. **Ice from the mouth can still come inside the 2 m, after about a day at worst;** it is cleared daily. With the hose forgotten or its heating cable dead the water falls at 0.8 m as before. **So the rule of 2 m is met only while hose, cable and person all do their part, and SAF-22 stays unmet.**
- **The exchanger's filter door has its 565 mm once the shower's curtain rail is lifted off.** Nothing else stands there.
- **Weight: 2.5 kg here, 0.8 for CAD's sheets: likely sum 5,664 to about 5,667 of 5,670,** which is no real room.

Distances and areas CALCULATED from the drawing's solids, everything else CALCULATED by hand from ASSUMED inputs (`sim/moisture/meltwater.py`). **A fresh separate reader found the slot answer good and stopped the first version of the meltwater design** (14 points: a full tray spilled beside the steps, the cable blew its fuse and overloaded the 24 V supply, heat came too late, 2.15 m was too near for growing ice). All are worked in or listed open; these mends are read by their author only. mm; x from the front, y from the sun side, z from the floor; the ground lies at z -845. This page wins over [garden-flap.md](garden-flap.md) on meltwater and hatch.

## 1. The slot

| | Where | cm² |
| --- | --- | --- |
| **Slot, open by design** | in the three sliding leaves, x 1,625 to 3,125, z 612 to 674 | **868** in draft 11 |
| Gap beside the front post, to the entrance cupboard | x 1,519 to 1,562, floor to z 1,990 | 856, **closed by CAD: right** |
| Gap beside the rear post, to side wall 1 | x 3,188 up to the wall, floor to z 1,250 | 538, **closed by CAD: right** |

- **The two gaps are different openings.** [The garden front's page](../gate-2/garden-front.md) asks for both to be sealed since the start, and says of the rear one that it belongs to the tight wall toward the dosing machine. No sum of climate's ever counted them as open. The new sheets end at x 1,590 and begin again at x 3,152; the leaves lie between, so the slot stays free.
- **What the slot is for:** air for the garden's fan, and some exchange when the fan stands. **In a refrigerant leak it is a way in as well as out.** The units hang in the rooms; so the slot sits at 612, above the gas that runs along the floor, and gas at the slot stops the garden fan. **The price of the closed gaps: gas that does get in has no low way out below 612.** The sensor at the garden's floor stays for that. SAF-25 stays unmet.
- **New finding: the root tray, tilted since 2026-12-25, rises to the rear.** Its rim stands at z 613 at x 2,300 and at 645 at x 3,090, 22 mm behind the leaves. The older drawing had all rims at 603. Straight past it **727 cm²** stay free, 789 along the bent way over the rim. The reader's own cuts gave 740 and, for the whole slot, 892: ours lose the leaves' edges, on the safe side.
- **It is still enough:** 60 L/s need about 1.1 Pa, and 3.2 with only 430 free (CALCULATED).
- **What changes: plants and clay may now cover 41% of the free part, where half was allowed before.** The weekly look stays; the strip behind the slot stays free of plants. **Every later change of tray or leaves keeps 430 with plants, 700 without:** CAD gets a test for that.

## 2. Meltwater

**How much:** about 0.5 L an hour from a hard-working unit in damp frost, 24 L a day from both (CALCULATED; 30% of the coil's cold goes into frost, ASSUMED). The way is planned for 1 L an hour from each.

| | A. As drawn, falls at the tray's end | **B. Warmed hose to the door side** | C. Fixed pipe under the floor, door side | D. Pipe under the floor to the sun side, onto the frost hoses | E. Indoors, into the rear dirty tank |
| --- | --- | --- | --- | --- | --- |
| Distance to the door's opening | **0.82 m, fails** | **3.0 m** | 1.04 m behind the wheel, **fails** | 2.1 m with the hose there | none needed |
| Way | none | 2.3 m, falls 665 | wheel blocks the way farther on | about 2.5 m, crosses both battery gas pipes and the steps' holders | lower tray lies under the tank: a pump, and 24 L a day fill it in under 3 days |
| Work for the owner | clear ice at the door | lay one hose | none | none more | empty the tank |
| Weight (ASSUMED) | 0 | **+2.5 kg** | +2 | +3 | +2 |

**B wins:** it is short, falls steeply and touches nothing of the battery. **D is the way back** if the hose stands in a way on the door side.

### What CAD draws

| Part | x | y | z |
| --- | --- | --- | --- |
| **Two sloping trays, the same,** aluminium 0.8, rims 25 to 30, falling 2% to the far end, **far end closed, with an overflow notch 10 deep and 60 wide in its rim**, so that a blocked tray spills there and leaves the steps' side dry | 4,823 to 5,193 | 1,560 to 2,280 | lower -30 to -5, upper 600 to 630 |
| Spout in the floor of each, 25 wide | 4,850 | 2,255 | |
| Down pipe from the upper to the lower tray, 25, foamed, **in the gap between wall and units** (the housings begin at x 4,919) | 4,830 to 4,870 | 2,235 to 2,275 | 595 down to -10 |
| Coupling under the lower tray | 4,850 | 2,255 | -60 |
| **Hose 19 with 9 of foam,** in a straight fall, bright band | 4,850 | 2,255 to **4,500** | -60 to **-725** |
| Stake that holds its end 120 over the ground | 4,850 | 4,500 | -845 to -700 |
| **One heating cable** through both trays, down pipe and hose, 4.4 m, 15 W/m, 67 W | | | |
| Contact for standing water in the lower tray, 10 over its lowest point | 4,870 | 2,240 | |
| Two thermometers: at the lower spout, and inside the hose's end | | | |
| Contact in the coupling: "hose is on" | 4,850 | 2,255 | -60 |
| **Packers:** a folded sheet has to lie tilted, its end at the steps 14 higher than its far end, while the wall arms are level. So packers on the near arm of each pair, and taller far rubber blocks under the upper unit, as at the lower | | | |

- **Out:** the closed basin under the upper unit, and the lip on the lower unit's lid. Water on that lid would freeze over the lower fan's grille; the upper tray catches it first.
- **On the road** hose, stake and foam ride in the box of the frost hoses.
- **The down pipe's place is provisional:** the refrigerant pipes, their loop and the valves are still missing in the drawing and need the same gap of 96.
- **It stays outside the 2.8 m behind the house** that the rear way out needs: that strip ends at y 2,110, the hose starts at 2,255.

### The heat, by wire

- **Under 3 °C outdoors the cable is on all the time,** by a thermostat of its own in its own line. A frozen hose needs about 25 minutes from -25 °C to 0, and the water comes in the first minutes. Nobody has to notice that a unit melts its frost: no such signal exists in the plan. About 1.6 kWh a day in lasting frost.
- **Line 458 fails for this cable:** 67 W are 2.8 A at 24 V, its fuse F2 holds 2 A, and the shared 24 V supply is at its limit already (20.2 A of 20 with both supplies well). **So the cable leaves the 24 V bar:** proposal, 115 V, a line of its own with 15 A and 5 mA ground-fault breaker, metal braid earthed, off at the 3% gas warning like before. Wiring decides; a small converter of its own would do as well.
- **One channel stays open, the whole tray stays icy:** a tray loses 100 to 140 W at -20 °C, the cable gives about 11 in each. Whether the channel holds is **the first thing to try, in a cold box at -20 °C, with thin water every hour.**

### What stays open

- **Ice at the hose's mouth:** after one day of hard frost it reaches 0.4 m around if it grows 50 thick, 0.9 if only 10; after three days 0.7 to 1.6; after a week 1.1 to 2.4 (CALCULATED, all of it freezes on flat ground). At 10 thick the edge is 2.1 m from door and steps after a day, 1.4 after three. **So in frost everything within 2 m of door and steps is looked at every morning and cleared.** Forbidden: a place where the ground falls from the hose's mouth toward the steps.
- **Hose forgotten or cable dead:** water falls 0.8 m from the door, at the overflow; the lower tray holds about 2 L, two to four hours of melting. Under 3 °C the coupling's contact, the thermometers ("under 0 °C while heated") and the water contact each send a message. **Then the steps are looked at and gritted before the rear door is used.** The other way out stays the front door.
- **House empty in frost:** nobody clears. Whoever comes back enters by the front door and clears the rear one first.
- **Layers of ice in the tray** can grow without standing water; only the thermometers may show that.
- **The hose bars the way round the house on the door side,** between hip and shin height. Straight back is the way out and stays free. The rear anchor stands about 190 beside the hose (reader: x 4,663): **the hose is laid after the anchors' pull test.** Bright band, and a light strip by night.
- Water beside the trays, drips from pipes, wind: only a winter trial shows them. The unit's maker has to allow a tray 30 under its feet.

## 3. The air exchanger

- **Hatch 585 wide as CAD drew it, x 555.5 to 1,140.5, y 241 to 862.** My 580 left nothing for the tray of 580. Play is 4.5 to 9.5 at the sides; all of it provisional until the maker's drawing.
- **Filter door:** it needs 565 below the unit (z 2,150), so free down to z 1,585. In the drawing exactly one thing stands in that space: **the shower's curtain rail, z 2,016 to 2,034, with the curtain.** (The tray, its hooks, the hatch and its catches come off anyway.) **Cure: the rail lies in open hooks with a pin and lifts off by hand,** at each filter change. Then the way is free down to the shower pan.
- **Order at a filter change:** exchanger off, curtain rail off, hatch, tray, door. The exchanger is the sleepers' fresh air: it runs again the same hour.
- Water pipes at the bath wall start at x 1,147, 11 beside the unit: they stay clear of a door that swings inside the unit's outline (x 565 to 1,136, ASSUMED; the maker's drawing decides).

## 4. The flap's axle

**CAD is right.** Both axles end at **x 2,050**; to 2,060 the lower one stood in the rod's way between 12 and 38 degrees, and the spring could have left the flap half open in smoke. The page is corrected. CAD's test that turns the flap in steps of 4 degrees was run again here on draft 11: passed.

## Weight

| | kg |
| --- | --- |
| Upper sloping tray 0.7, closed end and spouts 0.1, down pipe 0.2, hose with foam, coupling and stake 0.95, longer cable 0.35, contacts, thermometers and thermostat 0.2, packers 0.1, lip out -0.1 (sheet CALCULATED, rest ASSUMED) | **+2.5** |
| CAD's two sheets beside the posts, in no list yet | **+0.8** |
| Hatch, rail hooks, axles | under 0.1 |
| **Together** | **+3.3** |

**In the shared numbers (revision 26) stand the 0.8 only: 5,665. With this hose it would be about 5,667 of 5,670,** and the mended one will weigh more. The 3 kg between are smaller than the error of the parts, and wiring's new line comes on top: **count it as no room.** The middle of the draws stays over the limit, about 5,751.

## Lists

**CAD:** the table above, marked provisional; hose, rear anchor and strap on one plan; curtain rail in open hooks; a test that the slot keeps 700 cm² straight past the tray; front sheets stay as drawn.

**Plumbing:** a third hose at setting up, on the door side, apart from the two on the sun side; its text on the page about ice. **The water of the outdoor units is unfit for drinking.** Nothing goes into the dirty tanks.

**Wiring:** cable out of line 458 and off the 24 V bar, as in "The heat, by wire": 67 W, own line, own thermostat at 3 °C, current watched, off at the 3% warning, plug at the coupling sealed. Three messages, 24 V, units go on heating: water stands in the outdoor tray; hose missing; hose under 0 °C while heated. `load24` loses the old 25 W. Nights on battery count only at +10 °C, where the cable rests.

**Control program:** drop the request ASK.THAW; the three messages under 3 °C, each with "look at the rear steps, grit them".

**Shared numbers:** climate +2.5, garden front +0.8; the row FM-C36 (dead cable) stays at 0.8 m, hose laid or missing; new rows: hose forgotten or trodden down; ice from the hose's mouth. **Guides:** arrival list, a third hose; frost card: ice at the hose's end. **Garden:** 41% instead of half may be covered. **Anchors:** hose after the pull test. **Guides:** a daily look within 2 m of door and steps in frost.
