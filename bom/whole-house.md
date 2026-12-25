# Parts list for the whole house

Made by `python bom/whole_house.py` from `parts.csv` and `whole-house.yaml`. The same table for a spreadsheet: `whole-house.csv`.

**158 lines: 10 chosen, 78 candidates, 45 without a product, 25 ruled out.** Nothing is bought, nobody was asked for a quote, and every choice is provisional. 26 products have no price and 33 no weight.

Read on 2026-12-25 from the merged reports and all open branches. It holds what is bought as a product, and gaps where a bought part has no product. It does not hold the frame, body, tanks' shapes and other things made for this house: their material is in `manufacturing/cost.yaml`. Links and prices were not all read again.

- **chosen:** the owner's newest report picks it. **candidate:** an example, a preferred one or one to study; two candidates for one job are not both needed. **ruled out:** named, but the project's own files say no.
- **Weight** is for one piece. SOURCED is a page's figure, often packed weight. **Counted** is the whole line in the newest weight list.

**No total is given.** Alternatives stand side by side and too many prices are missing. The cost range is in `manufacturing/cost.yaml`.

## 1. Parts without a product

Products found since then, for the owner to judge: [candidates.md](candidates.md). A line leaves this list only when its owner says yes. Products that may be gone when the house is ordered: [at-risk.md](at-risk.md).

| Line | Needed for | Pieces | What is known | Found | Owner |
| --- | --- | --- | --- | --- | --- |
| E-28 | house battery: two lithium wall units, about 27 kWh together | 2 | Product and place open. Powerwall 3: its manual says no to anything that moves; two weigh 264 kg. **Not to be bought before the maker allows a towed house in writing** |  | Battery cooling and place |
| E-29 | fixed meter between frame and ground stake, with test button, and a main switch in reach from inside | 1 | For switching on after the ground anchors are set. Not reviewed yet | 2 | Electrical design |
| E-18 | first hot switch | 2 | JUMO safetyM and TB225 read; neither sheet settles the accuracy | 1 | Electrical design |
| E-19 | clamp against voltage peaks, 60.5 V, 90 A | 2 | None stated for this; may have to be made and tested |  | Electrical design |
| E-20 | 30 mA sensor round the solar wires, with fast cut-off | 2 | Bender RCMB301 read: too slow for the largest step | 1 | Electrical design |
| E-22 | transfer switches with a mechanical lock, change-over for the room unit | 2 | No type, no sheet read | 3 | Electrical design |
| E-23 | breakers (ground fault, arc fault), panels, bus bars, shore inlet | 1 | nothing yet | 4 | Electrical design |
| E-24 | way to use ground panels without shock | 1 | DEC-039: six panels fixed on the roof, none that move. The eight loose ones stay aboard and are not connected for now. Missing: an isolated converter that also controls solar charging; none found |  | Ground panels |
| E-25 | small pump for battery cooling, 48 V bus or 24.2 V | 2 | Koolance PMP-450S, $107.51, read for its size: too heavy and at its voltage limit. Falls away with outdoor units |  | Battery cooling and place |
| W-30 | drinking water pump, 24 V, 2.8 bar or less, without sparks | 1 | The water study used a Pentair Aqua King II, 1.9 kg, for its flow. That one 'gives only 5.7 L/min at 2 bar'. **New: it stands in the garden bay, where leaked refrigerant can collect, so brushless and sealed, with a pressure sensor instead of a switch, or in a tight vented box** | 5 | Water study |
| W-31 | two 5 L pressure vessels, flow-through, one for hot water | 2 | Plumbing says yes to a Reflex Refix DD 8 L for both sides as candidate, see candidates | 5 | Plumbing |
| W-32 | tanks made to size: drinking, grey and waste | 3 | No stock tank fits. No maker asked. Dirty tanks 26.9 kg with trays (CALCULATED) |  | Plumbing |
| W-33 | small parts: top-up valves, check valves, relief valves, flow limiter, by-pass and vent valves, heater guards | 1 | Named since: Watts LF600 check valves, two at $112.64; Watts LF530C 4 bar relief, two at $132.28; Watts LF1XL temperature and pressure valve, no price. **None yet:** second hot valve, second heat trip, flow limiter, by-pass and vent valves, nine frost drains, 14 air inlets. Heater jacket: mineral wool, 4.2 kg, $40 to $80 (ASSUMED) | 6 | Plumbing |
| W-35 | drinking water filter | 1 | 7 kg with the ultraviolet lamp, ASSUMED | 3 | Water study |
| K-04 | smaller hob, about 300 mm wide, 120 V | 1 | Nearest: Breville Control Freak Home BMC800, with heat sensor, see candidates. Read before: Dometic CI 21, 620 x 381 mm, too wide | 3 | Interior materials and lighting |
| K-05 | hood, 200 cfm (95 L/s) | 1 | The one listed, C-06, is too weak and no longer made | 2 | Climate study |
| K-06 | cut-off that stops the hob before oil lights, 120 V | 1 | nothing yet. The one retrofit kit found, FireChief stove guard, is for 230 V and no longer sold | 2 | Fire and way out |
| N-06 | tyre pressure alarm, four wheels and the spare, display in the truck | 1 | nothing yet | 3 | Trailer |
| N-07 | home server: small computer with Debian, 4 GB | 1 | Model open. The one example found draws about 6 W more than the Home Assistant Green, about 0.14 kWh a day. Needs a clock that lives through a power cut | 3 | Network security |
| N-03 | about 70 sensors and contacts: level, flow, salt, damp, doors, latches | 70 | No type named | 9 | Controls |
| N-04 | load cells at the axle mounts and the hitch | 5 | The five are in the house; the physical tests ask for a separate test set | 1 | Trailer |
| G-03 | root trays, shelves, channels, pumps, film of the garden front | 1 | Trays, shelves and lamps 155.5, panes 30, both ASSUMED. The front is designed: 44.8 kg, about $1,690 (gate2/garden-front). Film: Ceres clear ETFE 0.1 mm, no price | 4 | Garden and food |
| S-23 | smoke and carbon monoxide alarms that may be used in a towable house, linked | 5 | P-01, five places. Two kinds of smoke sensor are asked for. S-01 is ruled out by its maker. **Alarms for vehicles exist, but none found that can also cut the hob, stop the fans or shut the bed door** | 1 | Fire and way out |
| S-24 | protection parts of the electrics: cut-outs of the battery, tank and pipe warmers, plain 5 °C thermostats, test switches of the relay supply, power bay fan and heat alarm, insulation check of the solar wires | 1 | P-21, P-53, P-55, P-62, P-64 | 2 | Electrical design |
| S-25 | protection parts of the garden vent, and of the diesel heater, which is out: 8 °C start thermostat with own battery, outlet heat cut-out, stops by smoke, window, road, warm room and water zone, frost thermostat and wax opener | 1 | P-32, P-58, P-59, P-66, P-67 | 2 | Climate study |
| S-26 | protection parts of the water: hot-water lock with thermometer, lid switches of the ultraviolet lamps | 1 | P-38, P-43. The loop shower's lock (P-57) is left out with that shower | 2 | Water study |
| S-27 | READY loop of latches and jacks, lamp for hand switches | 1 | P-48, P-52 | 2 | Controls |
| S-10 | carbon dioxide alarm at the bed, own battery, 2,000 ppm, 75 dBA | 1 | Forensics wall monitor, $895, has no battery. Kidde KEKCO2MB, a lead, out of stock |  | Controls |
| S-17 | eye rinse for 15 minutes, no power, 22.5 L | 1 | **No acid aboard before it is in place and tried** (build step D5). Place chosen on paper over the garden tray, not drawn in floor plan version 3. Read: 27 kg full, 1.6 empty; empty on the road | 4 | Water study |
| S-20 | alarms with their own battery: power off, heat 28 and 30 °C, frost 4 °C, drinking tank 25 °C | 5 | P-07, P-08, P-09, P-10, P-56 | 3 | Safety list |
| S-21 | exit lights | 4 | P-28. Not on 120 V: 12 or 24 V from the alarm battery, or a lamp with its own battery that charges from there | 3 | Electrical design |
| S-22 | small relays: watchdogs, voltage and 5% charge, heater against hood, room unit's smoke stop | 1 | P-20, P-30, P-51, P-63, P-65 | 4 | Controls |
| F-14 | bed door that shuts at every smoke alarm | 1 | Door, seals, holder with its own battery | 5 | Fire and way out |
| B-11 | triple glass for the two bed windows, bath window and rear glass door, in our own frames | 4 | With frames 31, 31, 25 and 44 kg, CALCULATED; a glass-fibre shop makes the frames (order sheet 07e). No glass maker named for the panes. All windows and doors about $10,600, rough. Reserve for the rear door: Cascadia Universal |  | Sun screens, windows and doors |
| B-13 | air flap for the hood, hole 500 x 200 mm | 1 | About 3 kg, ASSUMED. Place to be settled |  | Sun screens, windows and doors |
| B-12 | skylight pane | 1 | Toughened vacuum glass with a laminated pane; Fineo and LandVac read as examples only |  | Shell |
| B-02 | front door, 818 x 1,986 mm clear | 1 | Made here: flat 60 mm foam leaf, 33 kg, with a bought push bar that is not named |  | Sun screens, windows and doors |
| B-03 | latches and push bar of the rear glass door | 1 | Three car-type latches in two stages, not named here | 3 | Sun screens, windows and doors |
| B-04 | escape windows: offset hinges, push bar, gas spring 320 N | 3 | About 5 kg and $700 for three, ASSUMED, not in the weight list | 3 | Sun screens, windows and doors |
| B-08 | side rail, latches and flat reel of the rollers | 2 | Rail and reel are own shop work; a latch worked from indoors is not designed | 2 | Sun screens, windows and doors |
| B-10 | flat body panels cut to size | 1 | No maker asked. Price from one forum post |  | Shell |
| T-01 | two 7,000 lb axles with brakes, wheels and load range G tyres | 1 | $3,187 for a stock pair at farmwheel.com is the price source only | 4 | Trailer |
| T-03 | gooseneck coupler and safety chains | 1 | Bulldog 25,000 lb is named for its weight only: 21.2 kg, 27 with bolts and collar (ASSUMED) | 3 | Trailer |
| T-04 | front legs of 52 kN, rear jacks of 20 kN | 4 | nothing yet | 3 | Trailer |
| T-07 | six ground anchors with side plates, battery driver, strap gear, test stand | 1 | Kind is named: auger anchor for manufactured homes, 48 or 60 in. No model. About 134 kg in the truck and 20 kg of brackets on the house, ASSUMED. Strap gear and brackets about $1,900, stand and tools $1,100 | 6 | Build plan and service |

The safety list counts 43 of 67 protections without a part (`safety/protections.md`). Most are grouped in the lines above; for nine a candidate stands in the whole list, and a few are only a check, not a part.

## 2. Parts that are no longer sold, or were sold out

**Dropped by the maker or a shop, or doubtful:**

| Line | Part | What the page said | State | Owner |
| --- | --- | --- | --- | --- |
| E-01 | EG4 LifePower4 V2, 48 V 100 Ah | out of stock at one shop, 'not currently sold online' at a second; the maker's page still shows it (2026-12-25) | ruled out | Battery cooling and place |
| C-06 | Broan F402401 24 in | no longer made | ruled out | Climate study |
| K-01 | Dometic CRX 110E, 3.8 cu ft | sold out; the maker's US address for it now opens the category page (2026-12-25) | ruled out | Interior materials and lighting |
| K-06 | cut-off that stops the hob before oil lights, 120 V | the one retrofit kit found, FireChief stove guard, is for 230 V and no longer sold | no product found | Fire and way out |
| S-14 | RS PRO 222-8120; Honeywell L482A | Honeywell L482A discontinued at the shop read | candidate | Electrical design |

**Sold out, back order or late at the shop read.** That says nothing about the maker:

| Line | Part | What the page said | State | Owner |
| --- | --- | --- | --- | --- |
| E-06 | Victron Orion-Tr Smart 12/48-8 | sold out | candidate | Electrical design |
| E-07 | Sunman eArc 430 W | no US seller found; 1 in stock at an Australian shop | candidate | Roof panel mounts |
| E-10 | Tigo TS4-A-F | sold out | candidate | Electrical design |
| E-26 | steel sheet, ceramic blanket 8 lb 1 in, Promalight 1000X 20 mm (build G) | Promalight not in stock | candidate | Fire and way out |
| C-03 | Webasto Air Top Evo 40 kit | out of stock at the shop read; the maker still lists Evo 40/55 (2026-12-25) | ruled out | Climate study |
| C-05 | Frigidaire 50 pint | out of stock at one shop, 'available' at $287 at another (stored copy, undated) | candidate | Climate study |
| W-08 | HepvO BV1B 1 1/2 in | back order | candidate | Plumbing |
| W-12 | Dometic 310 | sold out at both shops read | candidate | Water study |
| A-02 | Home Assistant Green | end of January; $199 at the maker now | candidate | Network security |
| N-01 | Teltonika RUTX11 | maker: last order 3 February 2027 | candidate | Network security |
| S-09 | CO Experts 2016-10 | sold out | candidate | Safety list |
| S-10 | carbon dioxide alarm at the bed, own battery, 2,000 ppm, 75 dBA | Kidde KEKCO2MB, a lead, out of stock | no product found | Controls |

## 3. Weights and prices that differ from the lists

Weights against the weight list of 2026-12-24, 19:07 (branch `gate1/weight-gooseneck`, commit dab620b), prices against `manufacturing/cost.yaml` (branch `gate4/gooseneck-plan`).

| Lines | What | Found | Weight list has | Difference, kg | What to do | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| B-05, B-06, B-07 | Sun screens, all windows | 20 kg (17 to 24) | 68 kg: 36 of screens and 32 of night shutters | -48 | weight list takes the 68 out and puts 20 in | Sun screens, windows and doors |
| B-04 | Hinges, push bars and gas springs of three escape windows | 5 kg (3 to 8) | not listed | +5 | add | Sun screens, windows and doors |
| F-01 | Ten furniture blocks in aluminium honeycomb | 132 kg | 118.5 kg | +14 | add, or take furniture out (19 kg less is proposed) | Interior materials and lighting |
| W-25, W-26 | Shower | 33 kg, plan with 35 | 48: 53 less 5 for a coating that the review dropped | -13 | replace, and take the coating saving out too | Interior materials and lighting |
| F-12 | Mattress and bed base | 33 kg for the mattress alone | 28 kg for both | open | count 33 for the mattress and the bed base on top; the base has no weight of its own yet | Fire and way out |
| F-08 | Blind in front of the garden | 9.9 kg | not listed | +9.9 | add as its own line, as the interior report asks. The heavier board has used up what the lighter finishes saved | Interior materials and lighting |
| C-05, C-08 | Dehumidifier | 18.6 kg (Frigidaire) or 24.9 (Santa Fe) | 25 kg | open | say which one. The lighter one saves 6.4 kg, but the moisture figures rest on the other | Climate study |
| C-04 | Fresh-air exchanger | 10.8 kg | 14 kg | open | 3 less, but not before its behaviour in frost is known | Climate study |
| S-18 | Ladders at the bed windows | 30.4 kg for two and a short one, in the truck | 8 kg in the house | open | take the 8 out of the house: the new ones ride in the truck | Owner's quick guides |
| W-13, W-01 | Water heater | 7.5 kg by a shop (115 V model); 10.4 is its 230 V sister | 7.8 or 10.4: the water study has both in different versions | open | look first which one is in the 161.5 kg for water | Weight list |
| W-04, W-14, W-15, W-16, W-18, W-19, W-20, W-21 | Plumbing in all | about 11 kg more, and 4.2 for the heater's jacket: valves, pipe and guards 27.9 kg against about 21, 12.1 more for tanks, trays and drains, 9.6 less for the shower loop, 0.6 to prepare for it | the water study's figures | +15 | add. The shower valve (2.4 kg) is only here, not in the shower row | Plumbing |
| E-26 | Fire barrier with box sides, frame, vent and panel | 80 to 110 kg | 30 kg | open | the fire thread asks to count 80 to 110; falls away with outdoor units | Fire and way out |
| E-25 | Battery cooling | 13.5 kg (10 to 17) | 8 kg | open | about 6 more with today's packs; falls away with outdoor units | Battery cooling and place |
| B-01 | Skylight frame and glass | 2 kg more, 11 with thicker inner glass | 48 kg | +2 | add 2; the thicker glass is open | Shell |
| F-07 | Wool curtain and wall felt | about 3 kg | not listed | +3 | add | Interior materials and lighting |
| E-11, E-01 | Battery with everything round it | 397 to 419 kg for two outdoor units fixed to the house | 362 for packs, box, barrier and cooling | open | 35 to 57 more, if that way is chosen | Battery cooling and place |
| E-01 | Six EG4 packs | 278 kg on one sheet of the maker | 271 kg | open | the maker's page still says 45.2 each | Battery cooling and place |
| E-07 | Six roof panels with mounts | 85 kg, up to 90 | 84 kg | +1 | after the mounts are drawn | Roof panel mounts |
| K-03, K-01 | Refrigerator | 18 kg for the NRX 80E | 30 kg | open | 12 less | Interior materials and lighting |
| B-09 | Pipe sleeves and troughs | at least 13 kg | 13 (4 and 9) | +0 | agrees; drains and cable tubes are missing in both | Build plan and service |
| S-28 | Powder extinguisher at the rear glass door | 1.8 kg | not listed | open | not final | Fire and way out |
| G-03 | Garden front: posts, sliding leaves, film | 44.8 kg | 30 for panes | +15 | add | Interior materials and lighting |
| B-01, B-03 | Windows and rear glass door | 220 kg (207 to 239), air flap included | 215 kg | +5 | add (DEC-049) | Sun screens, windows and doors |
| B-02 | Front door | 33 kg | 28 kg | +5 | add (DEC-049) | Sun screens, windows and doors |
| W-12 | Toilet | 10.9 kg | 12.3 kg | -1.4 | small | Water study |

The settled rows add up to +12 kg (CALCULATED). **This is not a change to the house's weight.** The weight study has taken most of these changes in since that version; it finds about +2 kg left where this list first had -20. With six packs under the floor, barrier and cooling alone bring 56 to 86 kg back; with two outdoor units the battery brings 35 to 57.

| Lines | What | Found | Cost file has | What to do | Owner |
| --- | --- | --- | --- | --- | --- |
| F-01 | Kitchen, bath, furniture, linings, bed | about $3,900 of board, $1,355 for the shower without its valve, $1,780 mattress and comforter; finishes with board $5,585 | $15,000 (8,000 to 30,000) | fits inside the range; worktop, sink, refrigerator, hob and work hours are not in the found figures | Interior materials and lighting |
| W-04, W-14, W-15, W-16, W-17, W-18, W-19, W-20, W-21, W-22, W-33 | Tanks, pipes, fittings, sensors | about $6,400 for the plumbing's valves alone, without the main valve, tanks, vessels and pipe | $4,500 (2,500 to 8,000) | raise the cost line; the frost valves in it also stand in 'Parts without a price' | Build plan and service |
| B-05, B-06 | Sun screens | about $1,800, rough | inside $5,500 for door, screens and gutters | fits, if the door costs under about $3,000; the rear glass door is new and not in the line | Build plan and service |
| E-27 | Mounts of six roof panels | $2,400, ASSUMED | no line of its own | add | Build plan and service |
| B-09 | Pipe sleeves | $1,320 and a drain valve of $347 | inside $2,000 for ducts, fans, dampers and line sets | take the $347 out: the plumbing ruled that valve out | Build plan and service |
| E-11, E-15 | House battery | $8,547 for the two outdoor units and $700 for their two gateways | $8,826 for six packs, and $3,500 for box, bay and barriers | no change until the place is settled | Battery cooling and place |
| E-10 | Shutdown unit at each roof panel | $38 to 45 | $32 | and its sender, about $53, is in no list | Electrical design |
| S-09, S-12, S-08, S-13, S-15, S-16, E-21, S-07, S-14 | Alarms, relays and guards from the list of missing protections | about $1,800 for the pieces listed with a dollar price, and £234 | inside $2,500 for extinguishers, more alarms, anchors, straps, panel store | raise the line; the anchors and their driver are in it too | Build plan and service |
| C-05 | Dehumidifier | $287 at a second shop | $279 | small | Climate study |
| N-01 | Router | $366 | no line | add | Build plan and service |

## 4. The whole list

### Power

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-01 | store power, two halves of three | EG4 LifePower4 V2, 48 V 100 Ah, EG4LP48V100AV2 | 6 | 45.2 SOURCED | 271 | [$1,470.99](https://invertersrus.com/product/eg4-eg4lp48v100av2/) | ruled out | Battery cooling and place | Out of stock at one shop, 'not currently sold online' at a second; the maker's page still shows it (2026-12-25). **Out on 2026-12-25: the owner chose two lithium wall units, E-28.** The battery's kind and place are open. The maker has two weights: 45.2 kg each on its page, 278 kg for six on a data sheet (gate2/battery-box, reports/gate-2/battery-packs.md) |
| E-02 | 48 V to 120 V, one per half | Victron MultiPlus-II 48/3000/35-50 120 V, PMP482305102 | 2 | 19 SOURCED | 38 | [$942.65](https://www.wholesalemarine.com/victron-multiplus-ii-48-3000-35-50-120v-ul-approved/) | candidate | Electrical design | From bom/parts.csv |
| E-03 | solar charging, preferred type | MidNite Classic 150-SL, MNCLASSIC150-SL | 2 | 5.4 SOURCED | 10.8 | [$665.56](https://www.solar-electric.com/midnite-solar-classic-150-sl-charge-controller.html) | candidate | Electrical design | Preferred, four conditions open (DEC-024) (gate1/solar-safety, reports/gate-1/electrical.md) |
| E-04 | solar charging, type the design counts | Victron SmartSolar MPPT 150/35, SCC115035210 | 3 | 1.25 SOURCED |  | [$193.80](https://www.solar-electric.com/victron-energy-smartsolar-mppt-150-35-charge-controller.html) | ruled out | Electrical design | The way back if the MidNite conditions fail (bom/parts.csv) |
| E-05 | 48 V to 24 V, one per half | Victron Orion-Tr 48/24-16, ORI482441110 | 2 | not found |  | [$181.06](https://www.solar-electric.com/victron-energy-orion-tr-48-24-16a-dc-dc-converter.html) | candidate | Electrical design | Two sources disagree on the weight: 0.42 kg in a shop, 1.6 in the design (bom/parts.csv) |
| E-06 | charge from the truck | Victron Orion-Tr Smart 12/48-8, ORI124838120 | 1 | 1.8 SOURCED | 1.8 | [$219.30](https://www.epochbatteries.com/products/victron-orion-tr-smart-12-48v-dc-dc-charger-ori124838120) | candidate | Electrical design | Sold out. From bom/parts.csv |
| E-07 | solar panels, 6 roof and 8 ground | Sunman eArc 430 W, SMF430J-12X10UW | 14 | 7.2 SOURCED |  | [AUD 669](https://www.solar4rvs.com.au/sunman-earc-430w-flexible-solar-panel) | candidate | Roof panel mounts | No US seller found; 1 in stock at an Australian shop. The part number differs: parts.csv has SMF430J-12X10UW, the roof and shock studies read the sheet of SMF430F-12X12UW. The panel type is open: a change to the J means that strips and wires are checked again. Six are for the roof. The eight for the ground may not be connected for now (gate2/roof-panel-mounts) |
| E-08 | main fuses | Blue Sea 5113 Class T 125 A | 2 | 0.14 SOURCED |  | not found | candidate | Electrical design | The wiring list needed 125 A at each of six packs, now out, and 150 A at each half as well. Not in this count (bom/parts.csv) |
| E-09 | cut off a battery half | Gigavac GV200QA-1, 48 V coil | 6 | 0.38 SOURCED |  | [£150.81](https://www.digikey.com/en/products/detail/sensata-gigavac-clean-energy/GV200QA-1/17867476) | candidate | Electrical design | Chosen for the solar wires, two for each half (4). For the two battery halves (2) 'not chosen' yet (gate1/solar-safety, safety/protections.md) |
| E-10 | make the roof panels dead | Tigo TS4-A-F, 481-00252-32 | 6 | 0.49 SOURCED |  | [$32](https://ussolarsupplier.com/products/481-00252-32) | candidate | Electrical design | Sold out. Weight from the maker's sheet, gate2/ground-panel-safety. Price there $38 to 45, here $32 (bom/parts.csv) |
| E-11 | house battery outside the body, two units | Discover Lithium MOBILE DLM-16000-48V | 2 | 136 SOURCED | 362 | [$4,273.50](https://www.solar-electric.com/discover-dlm-16000-48v-16kwh-48v-314ah-battery.html) | candidate | Battery cooling and place | **One lead for E-28: 48 V, for vehicles by its maker, two units about 32 kWh.** Studied against the six packs, now out. All in 397 to 419 kg with shields when fixed to the house, against 362 counted for packs, box, barrier and cooling (gate2/battery-box, reports/gate-2/battery-packs.md) |
| E-12 | house battery, reserve | [Pytes V10α](https://manuals.plus/m/7bf9e2b07b1ec03f764224fdb0739f8efcd3eb14f235f1cfc48e681190c44651) | 4 | 98 SOURCED |  | not found | candidate | Battery cooling and place | Price not found (gate2/battery-box) |
| E-28 | house battery: two lithium wall units, about 27 kWh together | none | 2 |  |  |  | no product found | Battery cooling and place | Product and place open. Powerwall 3: its manual says no to anything that moves; two weigh 264 kg. **Not to be bought before the maker allows a towed house in writing** (the owner, 2026-12-25) |
| E-29 | fixed meter between frame and ground stake, with test button, and a main switch in reach from inside | none | 1 |  |  |  | no product found | Electrical design | For switching on after the ground anchors are set. Not reviewed yet (reports/gate-4/faster-anchors.md) |
| E-13 | house battery, reserve | Epoch V2 Elite 48 V 100 Ah | 6 | 44 SOURCED |  | [$2,399](https://www.epochbatteries.com/products/48v-100ah-v2-elite-lifepo4-battery) | ruled out | Battery cooling and place | **Out on 2026-12-25: the owner chose two lithium wall units, E-28.** No fire test of the pack (gate2/battery-box) |
| E-14 | house battery, reserve | [EG4 WallMount 314 Ah](https://eg4electronics.com/wp-content/uploads/2025/04/EG4-Outdoor-314Ah-WallMount-Battery-Spec-Sheet.pdf) | 2 | 140 SOURCED |  | not found | candidate | Battery cooling and place | $3,835 for the all-weather model at Signature Solar. **One lead for E-28,** 16 kWh each, but no word on a towed house (gate2/battery-box) |
| E-15 | link from Discover units to the inverters | Discover LYNK II | 2 | not found |  | [$350](https://invertersrus.com/product/discover-lynk-ii/) | candidate | Battery cooling and place | From gate2/battery-box |
| E-16 | solar earth-fault device, one for each half | [Morningstar GFPD-150V](https://www.morningstarcorp.com/wp-content/uploads/datasheet-ground-fault-protection-device-en.pdf) | 2 | 2.0 SOURCED |  | not found | chosen | Electrical design | Price not in our files. Blind when the earth link breaks, and its time is not read (gate1/solar-safety) |
| E-17 | heat switch on every pack, opens at 40 to 42 °C | [Sensata Klixon M2](https://www.sensata.com/sites/default/files/a/sensata-M2-series-low-profile-narrow-diff-hermetic-tstat-datasheet.pdf) | 6 | not found |  | not found | candidate | Electrical design | Off the shelf it opens anywhere from 37.9 to 43.0 °C; each must be measured. No price (gate1/solar-safety, gate2/battery-cooling) |
| E-18 | first hot switch | none | 2 |  |  |  | no product found | Electrical design | JUMO safetyM and TB225 read; neither sheet settles the accuracy (gate2/battery-cooling) |
| E-19 | clamp against voltage peaks, 60.5 V, 90 A | none | 2 |  |  |  | no product found | Electrical design | None stated for this; may have to be made and tested (gate1/solar-safety) |
| E-20 | 30 mA sensor round the solar wires, with fast cut-off | none | 2 |  |  |  | no product found | Electrical design | Bender RCMB301 read: too slow for the largest step (gate1/solar-safety, gate2/ground-panel-safety) |
| E-21 | guard at the shore inlet | Progressive EMS-HW30C | 1 | not found |  | [$209.98](https://www.dyersonline.com/progressive-industries-30-amp-permanent-electrical-management-system-with-remote-display.html) | candidate | Electrical design | Lets a post with live and earth swapped pass. A voltage pen comes on top (safety/missing-parts.md) |
| E-22 | transfer switches with a mechanical lock, change-over for the room unit | none | 2 |  |  |  | no product found | Electrical design | No type, no sheet read (gate1/solar-safety) |
| E-23 | breakers (ground fault, arc fault), panels, bus bars, shore inlet | none | 1 |  |  |  | no product found | Electrical design | From electronics/power/system.yaml, bom/README.md |
| E-24 | way to use ground panels without shock | none | 1 |  | 110 |  | no product found | Ground panels | DEC-039: six panels fixed on the roof, none that move. The eight loose ones stay aboard and are not connected for now. Missing: an isolated converter that also controls solar charging; none found (gate2/loose-panels, gate2/ground-panel-safety) |
| E-25 | small pump for battery cooling, 48 V bus or 24.2 V | none | 2 |  |  |  | no product found | Battery cooling and place | Koolance PMP-450S, $107.51, read for its size: too heavy and at its voltage limit. Falls away with outdoor units (gate2/battery-cooling) |
| E-26 | heat barrier over the battery | [steel sheet, ceramic blanket 8 lb 1 in, Promalight 1000X 20 mm (build G)](https://brickwoodovens.com/products/ceramic-fiber-insulation-blanket-8lb-50sf-1in-x24in-x25ft-for-kilns-ovens-pizza-ovens-furnaces-forges-stoves) | 1 | not found | 30 | not found | candidate | Fire and way out | Promalight not in stock. Build G is recommended, not to be ordered yet: 20.2 kg/m², about $500 and €485 for 1.9 m². Depends on the battery's place (gate3/fire-barrier, sim/fire/barrier.yaml) |
| E-27 | glue under the roof panels | [Sikasil SG-20](https://industry.sika.com/content/dam/dms/fi01/d/sikasil-sg-20.pdf) | 1 | not found |  | not found | candidate | Roof panel mounts | The panel maker names 'SG-20s': same or not is open. Six panels with mounts 85 kg, up to 90; the weight list has 84 (gate2/roof-panel-mounts, DEC-044) |

### Climate

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-01 | heat and cool the rooms | Gree Livo 9,000 Btu/h 115 V, R-32, LIV09HP115V1R32A | 1 | 34.0 SOURCED | 34 | [$1,395](https://hvacdirect.com/9-000-btu-gree-livo-20-5-seer2-single-zone-wall-mount-mini-split-heat-pump-system-r32-115v.html) | ruled out | Climate study | **Out: the ACiQ EZ-09Z is taken twice (DEC-029), see C-02.** Net: indoor 9.0, outdoor 25.0, 0.53 kg of R-32. Packed 38.5. Pipes not on the sheet (maker's sheet, read again 2026-12-25) |
| C-02 | cool and dry the garden | Infinity Living EZ-09Z / EZ-09W, R-454B, EZ-09Z-HP115B | 2 | 35.6 SOURCED | 35.6 | [$1,182.59](https://hvacdirect.com/9-000-btu-stealth-diycool-20-2-seer2-single-zone-wall-mount-mini-split-heat-pump-system-w-16-line-set-r454b-115v-209070.html) | candidate | Climate study | **Two of these since 2026-12-25,** 35.6 kg each. Net: indoor 10.8, outdoor 24.8, 0.49 kg of R-454B. Packed 45.6. Pipes not on the sheet; the 4.9 m in the box are perhaps 1.5 to 2 kg (ASSUMED) and in no list. Same machine under three names: ACiQ Infinity EZ-09Z, Infinity Living, Stealth DIYCOOL. An older line set is used by the sleeve drawing (maker's sheet, read again 2026-12-25) |
| C-03 | backup heat, diesel | Webasto Air Top Evo 40 kit | 1 | 5.9 SOURCED |  | [$3,524](https://defender.com/en_us/webasto-air-top-evo-40-diesel-heater-kit) | ruled out | Climate study | Out of stock at the shop read; the maker still lists Evo 40/55 (2026-12-25). **Out on 2026-12-25: no diesel heater.** (bom/parts.csv) |
| C-04 | fresh air with heat kept | Panasonic WhisperComfort 60, FV-06VE1 | 1 | 10.8 SOURCED | 14 | [$660.99](https://www.totalhomesupply.com/p/panasonic-fv-06ve1-whispercomfort-60) | candidate | Climate study | From bom/parts.csv |
| C-05 | dry the air | Frigidaire 50 pint, FHDD5034Y1 | 1 | 18.6 SOURCED | 25 | [$279](https://www.staples.com/frigidaire-energy-star-50-pint-portable-dehumidifier-wi-fi-enabled-3-speed-white-fhdd5034y1/product_24702025) | candidate | Climate study | Out of stock at one shop, 'available' at $287 at another (stored copy, undated). The weight list and the moisture study use another machine, Santa Fe Compact70, 25 kg (bom/parts.csv) |
| C-06 | take cooking air out | Broan F402401 24 in | 1 | not found |  | [$69.99](https://www.plessers.com/broan/f402401) | ruled out | Climate study | No longer made. Also too weak: 190 cfm at most, 200 asked (bom/parts.csv) |
| C-07 | winter diesel can | Eagle UI25SY steel safety can, 9.5 L | 2 | 2.6 SOURCED | 5.2 | [$76.51](https://www.webstaurantstore.com/eagle-manufacturing-2-5-gallon-type-i-yellow-steel-diesel-safety-can-with-flame-arrester-ui25sy/844UI25SY.html) | ruled out | Climate study | **Out on 2026-12-25: no diesel heater.** The weight list has taken the 2.6 kg each over (bom/parts.csv) |
| C-08 | dry the air | [Santa Fe Compact70](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/Santa-Fe-4044110-Submittal-Sheet.pdf), 4044110 | 1 | 24.9 SOURCED | 25 | not found | candidate | Climate study | The machine behind the moisture figures. C-05 is 6 kg lighter. Which one is meant is open (DEC-007, reports/gate-1/2-moisture-heat-water.md) |
| C-09 | backup heat | Autoterm Air 4D | 0 | 5.5 SOURCED |  | [$1,357.99](https://www.ruralenergy.com/4d-12v-autoterm-air-4d-12v-air-heater-with-silent-fuel-pump) | ruled out | Climate study | No substitute for C-03 until a listing for vehicles is shown (bom/parts.csv) |
| C-10 | wet pad fan for the bed, 100 L/s, 25 W | none | 1 | not found | 6 | not found | ruled out | Climate study | **Out since 2026-12-25 (project lead); 6 kg come off the weight list.** SAF-21 asks for 24 h on its battery, about 20 are there (gate1/dark-days) |
| C-11 | second electric heater on shore power | [Cadet Com-Pak (wall) or Broan 157 (ceiling)](https://InspectAPedia.com/heat/Cadet-Com-Paq-Heater-Manual.pdf) | 2 | not found | 6 | not found | candidate | Climate study | Two compared, neither priced (gate1/solar-safety) |

### Water

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W-01 | heat drinking water | Bosch ES4 Tronic 3000T, 15 L, 7738004997 | 1 | 7.8 SOURCED |  | [$296.33](https://www.supplyhouse.com/Bosch-ES4-ES4-Tronic-3000T-Ariston-Point-of-Use-Electric-Mini-Tank-Water-Heater) | ruled out | Water study | 1,440 W and 63 °C; the plumbing now wants 750 W and a tank at 65 °C. See W-13 (bom/parts.csv) |
| W-02 | tap pressure | Shurflo King II Premium 4.0, 24 V, 4148-163-E75 | 1 | 3.6 SOURCED |  | [$299.95](https://nomadicsupply.com/shurflo-king-ii-premium-4-0-24vdc-4-0gpm-55psi-fresh-water-pressure-pump/) | ruled out | Water study | 3.8 bar; the frost valve allows 2.8 (bom/parts.csv) |
| W-03 | flush pressure | same pump as W-02, 4148-163-E75 | 1 | 3.6 SOURCED | 3.6 | [$299.95](https://nomadicsupply.com/shurflo-king-ii-premium-4-0-24vdc-4-0gpm-55psi-fresh-water-pressure-pump/) | candidate | Water study | Named as the class of pump in gate1/dark-days (bom/parts.csv) |
| W-04 | drain before frost | Truma FrostControl, 34020-00237 | 7 | 0.30 ASSUMED |  | [€149](https://reimo.com/us/camping-accessories/camping-heater-camping-fridge-camping-air-conditioner/truma-boiler-truma-rv-water-heater/15276/frostcontrol-set-jg?c=799) | chosen | Plumbing | parts.csv has 3 at £149.97, the plumbing 7 at €149.00. No US seller read. Opens at 3 or 4 °C, two readings (gate2/plumbing, water/plumbing/parts.csv) |
| W-05 | shut off water without power | [Belimo B2050VSS-15 with spring actuator LF24 US](https://belimo.com/mam/general-documents/datasheets-assembly/en-us/belimo_B2050VSS-15_LF24_US_assembly_en-us.pdf), B2050VSS-15+LF24 US | 1 | 1.6 ASSUMED |  | not found | chosen | Plumbing | parts.csv has 3; the plumbing now 1, with a quick valve behind the pump (W-14) (gate2/plumbing) |
| W-06 | limit tap water at the basin and sink | Watts LFUSG-CS, 0204158 | 2 | 0.45 SOURCED |  | [$235.31](https://www.webstaurantstore.com/watts-0204158-lfusg-cs-under-sink-guardian-3-8-thermostatic-mixing-valve-with-cross-sense-technology/74A0204158.html) | ruled out | Plumbing | Needs 2.07 bar. Replaced by the Caleffi, W-15 (bom/parts.csv) |
| W-07 | room to expand at the heater, 3 L | Amtrol Therm-X-Trol ST-1 | 1 | 0.15 SOURCED |  | [$33.49](https://www.webstaurantstore.com/amtrol-therm-x-trol-st-1-thermal-expansion-tank/34A398917.html) | ruled out | Plumbing | Far too small and only to 60 °C. See W-31 (bom/parts.csv) |
| W-08 | keep drain smells out | HepvO BV1B 1 1/2 in, BV1B/UB | 3 | 0.15 SOURCED |  | [$54.95](https://nomadicsupply.com/hepvo-bv1b-ua-1-1-2-hygienic-self-sealing-waterless-waste-valve/) | candidate | Plumbing | Back order. From bom/parts.csv |
| W-09 | grey and waste tank, 120 L | Elkhart EPI 3185, 32 gal, RP-3185 | 2 | not found |  | [$304.95](https://recpro.com/32-gallon-rv-holding-tank/) | ruled out | Layout | 305 mm high, 190 and 150 are free. Tanks are made to size, see W-32 (bom/parts.csv) |
| W-10 | drinking tank, 200 L | Elkhart EPI 0164W, 54 gal | 1 | not found |  | [$384.95](https://recpro.com/54-gallon-rv-water-tank-51-x-20-x-13-elkhart-plastics-epi-0164w/) | ruled out | Layout | 1,295 mm long, 1,110 are free. See W-32 (bom/parts.csv) |
| W-11 | second barrier for drinking water | [AquiSense PearlAqua Micro 12C](https://caravanmods.com.au/collections/all-products-1/products/pearlaqua-oem-12c-gen-aquasense) | 2 | not found | 0.32 | not found | candidate | Water study | Certified for materials and strength, not for killing germs (bom/parts.csv) |
| W-12 | toilet | Dometic 310, 302310071 | 1 | 10.9 SOURCED | 12.3 | [$281.99](https://overtons.com/dometic-ceramic-310-series-rv-toilet-with-hand-sprayer-117986.html) | candidate | Water study | Sold out at both shops read. From bom/parts.csv |
| W-13 | heat drinking water with 750 W, 15 L | Isotemp SPA 15 L, 115 V, 6P1523SPA0003 | 1 | 7.5 SOURCED | 9.6 | [$724.53](https://www.fisheriessupply.com/isotherm-spa-water-heaters/6p1523spa0003) | candidate | Plumbing | 10 in stock at the shop read. 16.5 lb by its page; another study counts 10.4 kg from the 230 V sister (bom/replacements.md, gate1/dark-days) |
| W-14 | quick valve behind the pump | GC Valves NS711 1/2 in 24 V | 1 | 0.78 SOURCED |  | [$140](https://cdn.automationdirect.com/static/specs/gcwv71.pdf) | chosen | Plumbing | Needs 0.55 bar. If that is a loss across it, the taps go weak (gate2/plumbing) |
| W-15 | central mixer, 43 °C | Caleffi 521342A 1/2 in | 1 | 0.907 SOURCED |  | [$121.63](https://www.supplyhouse.com/Caleffi-521342A-1-2-Threaded-Scald-Protection-3-Way-Thermostatic-Mixing-Valve-2-CV-Lead-Free) | chosen | Plumbing | ASSE 1070; at the heater 1017 is usual (gate2/plumbing) |
| W-16 | air inlets | Watts LFN36M1 1/2 in, 0556030 | 11 | 0.113 SOURCED |  | [$66.19](https://www.supplyhouse.com/Watts-0556030-1-2-LFN36M1-Lead-Free-Water-Service-Vacuum-Relief-Valve) | candidate | Plumbing | From gate2/plumbing |
| W-17 | air inlet at the heater | Truma elbow with valve JG 12 mm | 1 | 0.05 ASSUMED |  | [€18.99](https://reimo.com/en/camping-shop/camping-heater-camping-fridge-camping-air-conditioner/truma-heater-spare-parts-truma-heater-accessories/6387/wink.anschl.ventil-jg12mm) | candidate | Plumbing | From gate2/plumbing |
| W-18 | shower valve | Rada 215-T3 C | 1 | 2.36 SOURCED |  | [£769.67](https://tapsempire.co.uk/product/rada-215-t3-c-thermostatic-mixing-valve) | candidate | Plumbing | No ASSE 1016: a US plumber may refuse it. No US type with a stated low pressure was found (gate2/plumbing, reports/gate-3/tap-temperature.md) |
| W-19 | two hot valves of different makes | Bürkert 6213 G 1/2 24 V | 2 | 0.7 ASSUMED |  | [$242.39](https://tameson.com/products/246275-solenoid-valve-2-2-way-1-2-inch-brass-epdm-0-10bar-24vdc) | candidate | Plumbing | The second should be another make, none named (gate2/plumbing) |
| W-20 | purge valves | ASCO 8262H020LF 1/4 in 24 V | 3 | 0.3 ASSUMED |  | [$170.99](https://www.zoro.com/asco-solenoid-valve-2-way-2-position-normally-closed-14-in-pipe-size-24v-dc-high-flow-brass-nbr-8262h020lf-24dc/i/G7718448) | candidate | Plumbing | No hand lever, which a drain without power needs. The same type is used for the two top-up valves' weight and price, W-33 (gate2/plumbing) |
| W-21 | heat trips on the hot pipe | Dwyer 16L limit controller | 2 | 0.227 SOURCED |  | [$510.10](https://www.dwyeromega.com/en-us/fm-approved-limit-control-for-gas-heaters-universal-input-set-points/p/Series-16L) | candidate | Plumbing | The second should be another make, none named. Price is not for the 24 V version (gate2/plumbing) |
| W-22 | second barrier against backflow | Watts LF7 dual check, 0072203 | 1 | 0.4 ASSUMED |  | [$94.61](https://www.supplyhouse.com/Watts-0072203-1-2-LF7U2-2-Dual-Check-Valve-Lead-Free) | candidate | Plumbing | The design wants two separate valves with test ports; this has both in one body (gate2/plumbing) |
| W-23 | pipe, 3/4, 1/2 and 3/8 in | [Uponor AquaPEX](https://www.uponor.com/en-us/getsubmittalpdf/22430/metric/Uponor%C2%A0Submittal%C2%A0%7C%20Uponor%20AquaPEX%20white%20coils) | 1 | 2.8 CALCULATED |  | not found | candidate | Plumbing | To 60 °C; the first 0.1 m is metal hose (gate2/plumbing) |
| W-24 | frost valve, second type | ThermOmegaTech HAT/FP 1/2 in, 114-212100-035 | 0 | not found |  | [$347](https://cooneybrothers.com/thermomegatech-114-212100-035) | ruled out | Plumbing | The sleeve study still lists it as the heater's drain for $347; the plumbing rules it out, because it shuts again when water runs (gate2/refrigerant-sleeves, gate2/plumbing) |
| W-25 | shower tray | Reimo ABS tray 800 x 800 x 70 mm, 4 mm, 14011 | 1 | 3.7 CALCULATED |  | [€149](https://reimo.com/en/camping-shop/motorhome-caravan-sanitary-water-system-toilets/plastic-sinks-shower-trays/14011/shower-tray-800-x-800-mm-white) | candidate | Interior materials and lighting | Fits with millimetres to spare (gate2/interior-scheme, reports/gate-2/cabinets.md) |
| W-26 | shower walls, 4.1 m² | Crane Composites Glasbord smooth 1.9 mm, FSFM | 1 | 12.9 CALCULATED |  | [$200 ASSUMED](https://www.buildsite.com/pdf/cranecomposites/Glasbord-Smooth-Panels-FSFM-Product-Data-1876012.pdf) | candidate | Interior materials and lighting | Weight with glue. Whole shower 33 kg, plan with 35; the weight list has 53, less 5 (gate2/interior-scheme) |
| W-30 | drinking water pump, 24 V, 2.8 bar or less, without sparks | none | 1 |  | 1.9 |  | no product found | Water study | The water study used a Pentair Aqua King II, 1.9 kg, for its flow. That one 'gives only 5.7 L/min at 2 bar'. **New: it stands in the garden bay, where leaked refrigerant can collect, so brushless and sealed, with a pressure sensor instead of a switch, or in a tight vented box** (bom/replacements.md, gate1/dark-days) |
| W-31 | two 5 L pressure vessels, flow-through, one for hot water | none | 2 | 1.7 ASSUMED |  |  | no product found | Plumbing | Plumbing says yes to a Reflex Refix DD 8 L for both sides as candidate, see candidates (gate2/plumbing) |
| W-32 | tanks made to size: drinking, grey and waste | none | 3 |  |  |  | no product found | Plumbing | No stock tank fits. No maker asked. Dirty tanks 26.9 kg with trays (CALCULATED) (bom/README.md, gate2/plumbing) |
| W-33 | small parts: top-up valves, check valves, relief valves, flow limiter, by-pass and vent valves, heater guards | none | 1 |  |  |  | no product found | Plumbing | Named since: Watts LF600 check valves, two at $112.64; Watts LF530C 4 bar relief, two at $132.28; Watts LF1XL temperature and pressure valve, no price. **None yet:** second hot valve, second heat trip, flow limiter, by-pass and vent valves, nine frost drains, 14 air inlets. Heater jacket: mineral wool, 4.2 kg, $40 to $80 (ASSUMED) (gate2/plumbing, water/plumbing/parts.csv) |
| W-34 | kitchen sink | Ruvati RVH8215, 15 x 15 in | 1 | not found |  | [$349](https://directsinks.com/products/ruvati-15-x-15-inch-workstation-drop-in-topmount-16-gauge-stainless-steel-bar-prep-rv-sink-rvh8215) | candidate | Interior materials and lighting | From interior thread |
| W-36 | basin in the bath | LaSalle Bristol 16156PWA, ABS | 1 | not found |  | [$17.73](https://www.walmart.com/ip/620591236) | candidate | Interior materials and lighting | 346 x 270 mm (interior thread) |
| W-37 | lever taps | Moen 5995 | 2 | not found |  | not found | candidate | Interior materials and lighting | 5.7 L/min, NSF 61. 365 mm high, to be checked at the basin. Link, price and weight not in our files (interior thread) |
| W-35 | drinking water filter | none | 1 |  |  |  | no product found | Water study | 7 kg with the ultraviolet lamp, ASSUMED (sim/weight/savings.yaml) |

### Kitchen

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| K-01 | keep food cold | [Dometic CRX 110E, 3.8 cu ft](https://upfitterswholesale.com/products/dometic-crx-110e-refrigerator-9105306133), 9105306133 | 1 | 30.0 SOURCED | 30 | not found | ruled out | Interior materials and lighting | Sold out; the maker's US address for it now opens the category page (2026-12-25). 593 mm deep, does not fit a 500 mm deep kitchen. Still in the weight list. An 80 L one is looked at, K-03 (bom/parts.csv) |
| K-02 | cook | [Summit SINC2B115, two rings](https://www.summitappliance.com/catalog/model/SINC2B115) | 1 | 6.4 SOURCED |  | not found | candidate | Interior materials and lighting | From bom/parts.csv |
| K-03 | smaller refrigerator | Dometic NRX 80E, 9620017088 | 1 | 18 SOURCED |  | [$940.09](https://www.dometic.com/en/product/dometic-coolmatic-crx-80-9105306570) | candidate | Interior materials and lighting | 625 x 475 x 537 mm, and its manual asks 50 mm of air behind: niche 495 wide, 590 deep, 640 high, so it stands 30 mm out of a 560 mm row. Successor of the CRX 80. Counted 0.37 kWh a day. Agreed with the solar panel study (gate2/interior-scheme) |
| K-04 | smaller hob, about 300 mm wide, 120 V | none | 1 |  |  |  | no product found | Interior materials and lighting | Nearest: Breville Control Freak Home BMC800, with heat sensor, see candidates. Read before: Dometic CI 21, 620 x 381 mm, too wide (gate2/interior-scheme) |
| K-05 | hood, 200 cfm (95 L/s) | none | 1 |  |  |  | no product found | Climate study | The one listed, C-06, is too weak and no longer made (bom/README.md) |
| K-06 | cut-off that stops the hob before oil lights, 120 V | none | 1 |  | 0.5 |  | no product found | Fire and way out | The one retrofit kit found, FireChief stove guard, is for 230 V and no longer sold. From gate3/bed-fire, reports/gate-3/kitchen-fire.md |

### Controls

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-01 | six small controllers | DFRobot Edge101, DFR0886 | 6 | 0.335 SOURCED |  | [$57](https://www.dfrobot.com/product-2934.html) | candidate | Controls | Its older chip holds one update key only (network study): choose a board with a newer chip, or accept that (bom/parts.csv) |
| A-02 | home server | Home Assistant Green | 1 | 0.34 SOURCED |  | [$159.95](https://ameridroid.com/products/home-assistant-green) | candidate | Network security | End of January; $199 at the maker now. **Replaced by DEC-045: a small computer with Debian and 4 GB, model open, see N-07.** Kept only as the way back (bom/parts.csv) |
| A-03 | internet | Starlink Mini | 1 | 1.53 SOURCED |  | [$499](https://starlink.com/public-files/specification_sheet_mini.pdf) | candidate | Network security | A newer Mini 2 is given as 19 W on average. The outside parts study counts 1.2 kg (bom/parts.csv) |
| A-04 | tell people who are out | MarCELL M2 | 1 | not found |  | [$169](https://www.absoluteautomation.com/products/marcell-cellular-power-temperature-freeze-alarm) | candidate | Controls | Own battery 24 to 48 h, 72 asked. No better one shown, see bom/replacements.md (bom/parts.csv) |
| A-05 | stale air alarm at the bed | Aranet4 | 1 | not found |  | [$189](https://aranet.com/products/aranet4/) | ruled out | Safety list | Loudness not stated, 75 dBA asked. See S-10 (bom/parts.csv) |
| A-06 | refrigerant leak | Sensirion SGD43S-M3-S5 | 2 | not found |  | [currency not stated, 89.68](https://www.newark.com/sensirion/sgd43s-m3-s5/gas-detect-sensor-refrigerant/dp/29AM6333) | candidate | Climate study | Price read on the Canadian site, currency not shown. The maker's sheet names R-32 and R-454B (bom/parts.csv) |
| N-06 | tyre pressure alarm, four wheels and the spare, display in the truck | none | 1 |  |  |  | no product found | Trailer | From coordinator 2026-12-25 |
| N-05 | spare small controller | DFRobot Edge101, DFR0886 | 1 | 0.335 SOURCED |  | [$57](https://www.dfrobot.com/product-2934.html) | candidate | Network security | From gate3/network-security |
| N-07 | home server: small computer with Debian, 4 GB | none | 1 |  |  |  | no product found | Network security | Model open. The one example found draws about 6 W more than the Home Assistant Green, about 0.14 kWh a day. Needs a clock that lives through a power cut (DEC-045, gate5/home-server) |
| N-01 | router with phone modem | Teltonika RUTX11 | 1 | 0.456 SOURCED |  | [$366](https://gridconnect.com/products/teltonika-rutx11-cat6-industrial-cellular-router-with-dual-sim-and-wi-fi) | candidate | Network security | Maker: last order 3 February 2027. First by points. Fallback OpenWrt One, $89 at launch, with switch and modem. 3.5 to 12 W are missing in the power list (gate3/network-security, DEC-033) |
| N-02 | clock that keeps time for 30 days | [Analog Devices DS3231](https://www.analog.com/media/en/knowledge-bundles/ds3231.md) | 1 | not found |  | not found | candidate | Network security | From gate3/network-security |
| N-03 | about 70 sensors and contacts: level, flow, salt, damp, doors, latches | none | 70 |  | 14 |  | no product found | Controls | No type named (reports/gate-1/controls.md, bom/README.md) |
| N-04 | load cells at the axle mounts and the hitch | none | 5 |  |  |  | no product found | Trailer | The five are in the house; the physical tests ask for a separate test set (reports/gate-1/controls.md, reports/gate-4) |

### Garden

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G-01 | lamps | Photontek 100 W bar | 8 | 1.1 SOURCED |  | [$205](https://trimleaf.com/products/photontek-100w-full-spectrum-supplemental-led-light-bar) | candidate | Garden and food | Provisional answer: 120 V bars at 2.9 µmol/J with a lock while cooking (bom/parts.csv) |
| G-02 | mix and dose plant food | Nutrient Dosing Machine 3.11.0, the owner's own project | 1 | 162.5 CALCULATED | 162.5 | [$18,450](https://github.com/kfost-source/nutrient-dosing-machine) | chosen | Garden and food | Decided by the owner. Never weighed (DEC-002, manufacturing/cost.yaml) |
| G-03 | root trays, shelves, channels, pumps, film of the garden front | none | 1 |  | 185.5 |  | no product found | Garden and food | Trays, shelves and lamps 155.5, panes 30, both ASSUMED. The front is designed: 44.8 kg, about $1,690 (gate2/garden-front). Film: Ceres clear ETFE 0.1 mm, no price (gate1/weight-gooseneck, bom/README.md) |

### Safety

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | smoke and carbon monoxide, linked | Kidde 30CUA10-V, 21032783 | 5 | not found |  | [$74.97](https://www.homedepot.com/p/Kidde-Hardwired-Smoke-and-Carbon-Monoxide-Detector-with-10-Year-Battery-Backup-and-Voice-Alerts-30CUA10-V-21032783/328175574) | ruled out | Fire and way out | Its maker says not for use in a recreational vehicle or boat. See S-23 (safety/protections.md) |
| S-02 | stop the fans on smoke | Kidde SM120X relay | 1 | not found |  | [$21.97](https://www.zoro.com/kidde-relay-module-sm120x/i/G2143836) | ruled out | Safety list | Works on 120 V only and lets go when the alarm falls silent (bom/parts.csv) |
| S-03 | slow carbon monoxide leaks | Defender LL6270 | 1 | 0.23 SOURCED |  | [$199.95](https://www.inspectortools.com/defender-ll6270-low-level-co-monitor/) | ruled out | Safety list | Beeps from 15 ppm, 10 asked. See S-09 (bom/parts.csv) |
| S-04 | small fires | Kidde 1-A:10-B:C, 2.5 lb | 2 | not found |  | [$51.99](https://www.tractorsupply.com/tsc/product/kidde-25lb-1a10bc-fire-extinguisher) | candidate | Fire and way out | From bom/parts.csv |
| S-05 | rinse eyes at the dosing machine | PhysiciansCare double 16 oz station, 24-102-001 | 1 | not found |  | [$30.99](https://www.webstaurantstore.com/physicianscare-24-102-001-16-oz-double-eyewash-wall-station/99924102001.html) | ruled out | Safety list | Under 1 L, 15 minutes of rinsing asked. See S-17 (bom/parts.csv) |
| S-06 | second way out | [Kidde two-storey ladder, 13 ft](https://argo.webstaurantstore.com/kidde-13-2-story-escape-ladder-468093-1-000-lb-capacity/472468093.html), 468093 | 2 | 4.0 SOURCED | 8 | not found | ruled out | Owner's quick guides | Thrown out by hand, used once. Replaced by a ladder that hangs ready, S-18 (bom/parts.csv) |
| S-28 | powder extinguisher beside the rear glass door | Kidde RESSP | 1 | 1.8 SOURCED |  | $26 ASSUMED | candidate | Fire and way out | Not final. No link in our list yet (message of the fire thread, gate3/kitchen-fire) |
| S-23 | smoke and carbon monoxide alarms that may be used in a towable house, linked | none | 5 |  |  |  | no product found | Fire and way out | P-01, five places. Two kinds of smoke sensor are asked for. S-01 is ruled out by its maker. **Alarms for vehicles exist, but none found that can also cut the hob, stop the fans or shut the bed door** (safety/protections.md, DEC-046) |
| S-24 | protection parts of the electrics: cut-outs of the battery, tank and pipe warmers, plain 5 °C thermostats, test switches of the relay supply, power bay fan and heat alarm, insulation check of the solar wires | none | 1 |  |  |  | no product found | Electrical design | P-21, P-53, P-55, P-62, P-64 (safety/protections.md) |
| S-25 | protection parts of the garden vent, and of the diesel heater, which is out: 8 °C start thermostat with own battery, outlet heat cut-out, stops by smoke, window, road, warm room and water zone, frost thermostat and wax opener | none | 1 |  |  |  | no product found | Climate study | P-32, P-58, P-59, P-66, P-67 (safety/protections.md) |
| S-26 | protection parts of the water: hot-water lock with thermometer, lid switches of the ultraviolet lamps | none | 1 |  |  |  | no product found | Water study | P-38, P-43. The loop shower's lock (P-57) is left out with that shower (safety/protections.md) |
| S-27 | READY loop of latches and jacks, lamp for hand switches | none | 1 |  |  |  | no product found | Controls | P-48, P-52 (safety/protections.md) |
| S-07 | relay for the hard-wired protections | Phoenix Contact PSR-MS35, 2904953 | 1 | not found |  | [£105.21](https://www.automation24.co.uk/safety-relay-phoenix-2904953-psr-ms35-1no-24dc-sc) | candidate | Electrical design | Several are needed, number not settled. The feed is not drawn (safety/missing-parts.md) |
| S-08 | smoke stop of the fans and stop of the heater | System Sensor COSMO-4W | 1 | not found |  | [$145.37](https://www.jmac.com/System_Sensor_COSMO4W_p/SYSTEM-SENSOR-COSMO4W.htm) | candidate | Climate study | Carbon monoxide only from about 70 ppm. Smoke alone: System Sensor 4WTAR-B, $89.70 (safety/missing-parts.md) |
| S-09 | carbon monoxide, 10 ppm for an hour | CO Experts 2016-10 | 2 | not found |  | [$189.95](https://trutechtools.com/CO-Experts-2016-10-Low-Level-Carbon-Monoxide-Health-Monitor) | candidate | Safety list | Sold out. No relay, so people must stop the heater (safety/missing-parts.md) |
| S-10 | carbon dioxide alarm at the bed, own battery, 2,000 ppm, 75 dBA | none | 1 |  |  |  | no product found | Controls | Kidde KEKCO2MB, a lead, out of stock. Forensics wall monitor, $895, has no battery (safety/missing-parts.md) |
| S-11 | stopped-fan switch | [Dwyer ADPS, type 8](https://www.kele.com/product/pressure/differential-pressure-switches/dwyer/adps-06-1-n), ADPS-08 | 2 | not found |  | not found | candidate | Climate study | The $39.20 read is the price of type 6. A blocked duct can still press (safety/missing-parts.md) |
| S-12 | battery gas detector | Forensics hydrogen monitor | 1 | not found |  | [$695](https://www.forensicsdetectors.com/products/hydrogen-gas-detector-for-battery) | candidate | Battery cooling and place | Fed by the battery it watches; to 50 °C, the bay may reach 53 (safety/missing-parts.md) |
| S-13 | heat sensor in the power bay | System Sensor 5604 | 1 | not found |  | [$22.37](https://www.jmac.com/System_Sensor_5604_p/SYSTEM-SENSOR-5604.htm) | candidate | Electrical design | Cannot be tested. Sister 5602 looks better, no price (safety/missing-parts.md) |
| S-14 | frost stop for charging, two kinds | RS PRO 222-8120; Honeywell L482A | 1 | not found |  | [£129.22](https://uk.rs-online.com/web/p/temperature-controllers/2228120) | candidate | Electrical design | Honeywell L482A discontinued at the shop read. The second kind has no product on sale (safety/missing-parts.md) |
| S-15 | breakaway brake battery | Dexter 34-285 | 1 | not found |  | [$180.53](https://www.etrailer.com/TPBRK/Dexter/34-285.html) | candidate | Trailer | Only for two Dexter actuators, K71-650 and K71-651 (safety/missing-parts.md) |
| S-16 | second fuel valve of the heater | Murphy SV-12, 55700221 | 1 | not found |  | [$169.50](https://primebuy.com/product/fw-murphy-55700221-sv-12-diesel-fuel-shutoff-valve-12-vdc) | ruled out | Climate study | **Out on 2026-12-25: no diesel heater.** Flow with a small heater pump not checked (safety/missing-parts.md) |
| S-17 | eye rinse for 15 minutes, no power, 22.5 L | none | 1 |  | 1.5 |  | no product found | Water study | **No acid aboard before it is in place and tried** (build step D5). Place chosen on paper over the garden tray, not drawn in floor plan version 3. Read: 27 kg full, 1.6 empty; empty on the road (gate1/dark-days, bom/README.md) |
| S-18 | ladders at the two bed windows | [Duo-Safety 750-A, 8 ft](https://cdn.shopify.com/s/files/1/0565/0720/3649/files/750A.pdf) | 2 | 6.4 SOURCED | 8 | not found | candidate | Owner's quick guides | Recommended to draw. A dealer's page data shows $340.18, not confirmed (gate2/escape-times). With hooks and handles 9.2 kg each in the truck list. The two and a short one for the bath weigh 30.4 kg and ride in the truck; the rear window needs none (gate4/handbook-gooseneck, gate4/loading-plan) |
| S-19 | hand water mist | UltraFire 2 L water mist | 1 | 3.9 SOURCED |  | [£55.21](https://www.safelincs.co.uk/2-litre-water-mist-fire-extinguisher-ultrafire/) | ruled out | Fire and way out | DEC-038 keeps water spray only as a test (gate3/bed-fire) |
| S-20 | alarms with their own battery: power off, heat 28 and 30 °C, frost 4 °C, drinking tank 25 °C | none | 5 |  |  |  | no product found | Safety list | P-07, P-08, P-09, P-10, P-56 (safety/protections.md) |
| S-21 | exit lights | none | 4 |  |  |  | no product found | Electrical design | P-28. Not on 120 V: 12 or 24 V from the alarm battery, or a lamp with its own battery that charges from there (safety/protections.md) |
| S-22 | small relays: watchdogs, voltage and 5% charge, heater against hood, room unit's smoke stop | none | 1 |  |  |  | no product found | Controls | P-20, P-30, P-51, P-63, P-65 (safety/protections.md) |

### Furniture and finishes

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | board for cabinets and inner walls, 18.9 m² | aluminium honeycomb 15 mm, 0.5 mm skins; example Compocel AL | 1 | 132.4 CALCULATED | 118.5 | [$3,900 CALCULATED](https://www.chemical-concepts.com/wp-content/uploads/2023/09/Compocel-AL-Brochure.pdf) | chosen | Interior materials and lighting | Kind chosen, not the make. $612.64 for 4 x 8 ft of 1/2 in, skins not stated. No fire class shown for this board. Weight is for ten furniture blocks, all in (gate2/interior-scheme, DEC-043) |
| F-02 | floor | Forbo Marmoleum Marbled 2.0 mm | 1 | not found |  | [$37 a m²](https://forbo.blob.core.windows.net/forbodocuments/b62eedc0-3f6e-43d5-90e2-c362b1da255b/Forbo_Marmoleum%20Marbled_techn.specs_092024_English.pdf) | chosen | Interior materials and lighting | 2.5 kg/m² with glue. US fire report read for the 2.5 mm sheet only (gate2/interior-scheme) |
| F-03 | fire coat on walls and ceiling | [Benjamin Moore FR-210](https://media.benjaminmoore.com/WebServices/prod/assets/stage/datasheets/TDS_FR-2100/20191202%20FR-210%20Fire%20Retardant%20TDS%20EN%20%281%29.pdf) | 1 | not found |  | not found | candidate | Interior materials and lighting | 0.30 kg/m² with the top coat. Tested on fir only, not on our glass fibre. Price $678.99 for 5 gal is another make's (gate2/interior-scheme) |
| F-04 | oak veneer 0.6 mm | oak veneer sheet, 4 x 8 ft | 1 | not found |  | [$147](https://www.woodworkerssource.com/) | candidate | Interior materials and lighting | Link is the shop's front page only (gate2/interior-scheme) |
| F-05 | worktop laminate | Abet Laminati HPL, 1 mm | 1 | not found |  | [$75.99](https://abetlaminati.com/wp-content/uploads/2024/12/HPL-ASTM-E84-Class-A.pdf) | candidate | Interior materials and lighting | Price for 4 x 8 ft in another color; the sheet behind the link is the fire report (gate2/interior-scheme) |
| F-06 | seat and cover cloth | [Camira Blazer wool](https://www.camirafabrics.com/en/fabrics/contract/blazer) | 1 | not found |  | not found | candidate | Interior materials and lighting | 0.46 kg/m². Price $199 a yard is another wool, Maharam Wool Striae (gate2/interior-scheme) |
| F-07 | bed curtain | [Kvadrat Twister](https://www.kvadrat.dk/en/products/curtains/6698-twister), 6698 | 1 | not found |  | not found | candidate | Interior materials and lighting | NFPA 701. Price not found. DEC-043 now wants wool for damp (gate2/interior-scheme) |
| F-08 | blind that keeps the garden's light out, four parts | [Mermet Flocké](https://www.materialbank.com/mermet-usa-flocke-716615), 716615 | 1 | 9.9 CALCULATED |  | not found | candidate | Interior materials and lighting | Weight of all four parts with tubes. Holds cotton, may mould: a cloth without it is wanted. Price not found (gate2/interior-scheme) |
| F-09 | lamps, 24 V strip, 3,000 to 1,800 K | Super Bright LEDs STN-B-N30K90, STN-B-N30K90-C14A-12X5M-24V | 1 | not found |  | [$79.99](https://www.superbrightleds.com/led-strips-and-bars/high-cri-led-strip-lights/stn-b-n30k90-c14a-12x5m-24v) | candidate | Interior materials and lighting | Price for 5 m, 9 m needed. The 24 V bus may rise above 24 (gate2/interior-scheme) |
| F-10 | cabinet latches | [Reimo push-lock](https://www.reimo.com/en/camping-shop/motorhome-interior-parts-campervan-furniture-parts/push-lock-knobs/40128/push-lock-furniture-lock-gray?c=976), 40128 | 1 | 0.07 SOURCED |  | not found | candidate | Interior materials and lighting | Two for each door or drawer. The page gives no load; 62 N and more are needed (gate2/interior-scheme) |
| F-11 | drawer slides, 45 kg a pair | [Accuride 3832](https://cdn.shopify.com/s/files/1/0062/7892/files/3832-catalog.pdf) | 3 | 1.2 ASSUMED |  | not found | candidate | Interior materials and lighting | The maker's name is read from the type number, not from the project's file (gate2/interior-scheme) |
| F-12 | mattress that burns slowly | Woolroom Classic Wooly, queen | 1 | 33.2 SOURCED | 28 | [$1,540](https://www.thewoolroom.com/us/product/classic-wooly-mattress/) | candidate | Fire and way out | Sale price. The 28 kg counted are mattress AND bed base; the mattress alone is 33 (gate3/bed-fire) |
| F-13 | wool comforter | myComforter, washable wool, full or queen | 1 | not found |  | [$239](https://www.houzz.com/products/mycomforter-washable-wool-comforter-full-queen-86x86-ivory-prvw-vr~38330290) | candidate | Fire and way out | From gate3/bed-fire |
| F-14 | bed door that shuts at every smoke alarm | none | 1 |  | 22 |  | no product found | Fire and way out | Door, seals, holder with its own battery (gate3/bed-fire, DEC-046) |

### Body

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B-01 | garden window, fixed | [Alpen Zenith ZR-6, thin triple glass, laminated inside](https://www.thinkalpen.com/zenith-residential-windows), made to size | 1 | 86 CALCULATED | 247 | not found | chosen | Sun screens, windows and doors | The kitchen window, 16 kg and 0.50 m², is out: it stood right behind the hob. 247 counts all windows and the skylight (gate2/windows-door, DEC-049) |
| B-11 | triple glass for the two bed windows, bath window and rear glass door, in our own frames | none | 4 |  |  |  | no product found | Sun screens, windows and doors | With frames 31, 31, 25 and 44 kg, CALCULATED; a glass-fibre shop makes the frames (order sheet 07e). No glass maker named for the panes. All windows and doors about $10,600, rough. Reserve for the rear door: Cascadia Universal (gate2/windows-door, DEC-049) |
| B-13 | air flap for the hood, hole 500 x 200 mm | none | 1 |  |  |  | no product found | Sun screens, windows and doors | About 3 kg, ASSUMED. Place to be settled (gate2/wind-on-glass, sim/windows/version-3.csv) |
| B-12 | skylight pane | none | 1 |  |  |  | no product found | Shell | Toughened vacuum glass with a laminated pane; Fineo and LandVac read as examples only (gate2/outside-parts, DEC-048) |
| B-02 | front door, 818 x 1,986 mm clear | none | 1 |  | 28 |  | no product found | Sun screens, windows and doors | Made here: flat 60 mm foam leaf, 33 kg, with a bought push bar that is not named (gate2/windows-door, DEC-049) |
| B-03 | latches and push bar of the rear glass door | none | 1 |  |  |  | no product found | Sun screens, windows and doors | Three car-type latches in two stages, not named here (gate2/windows-door, DEC-049) |
| B-04 | escape windows: offset hinges, push bar, gas spring 320 N | none | 3 |  |  |  | no product found | Sun screens, windows and doors | About 5 kg and $700 for three, ASSUMED, not in the weight list (gate2/shades-shutters, sim/covers/parts.csv) |
| B-05 | framed sun screens: bath, two bed windows, kitchen, rear door | Phifer SunTex 90 in a 7/16 x 1 in frame, made to size by Metro Screenworks or Quality Window Screen | 5 | 1.42 CALCULATED |  | [$75 ASSUMED](https://www.metroscreenworks.com/solar-screens-for-windows/) | chosen | Sun screens, windows and doors | From $48.84 and $72.95 for a base size; extra for large sizes not read (gate2/shades-shutters, DEC-042) |
| B-06 | cloth of the two hand-cranked rollers, 4 yd | Serge Ferrari Soltis Perform 92, 92-50690 | 4 | not found |  | [$140.68](https://www.outdoortextiles.com/products/serge-ferrari-soltis-perform-92-50690-snow-white-105-inch-shade-mesh-fabric) | candidate | Sun screens, windows and doors | Price a yard. 0.434 kg/m² (gate2/shades-shutters) |
| B-07 | spring for the rollers | Rollease Acmeda Easy Spring Air, Medium | 2 | 0.3 ASSUMED |  | [$60 ASSUMED](https://www.arcat.com/datasheets/rollease/srg_easy-spring-air_us-_1_.pdf) | candidate | Sun screens, windows and doors | Made for indoors (gate2/shades-shutters) |
| B-08 | side rail, latches and flat reel of the rollers | none | 2 |  |  |  | no product found | Sun screens, windows and doors | Rail and reel are own shop work; a latch worked from indoors is not designed (gate2/shades-shutters, gate2/outside-parts) |
| B-09 | gas-tight sleeve seals for the refrigerant pipes | Roxtec RS 43 | 4 | 0.57 SOURCED |  | [$190 ASSUMED](https://www.roxtec.com/en/products/system-components/round-framesseals/roxtec-rs-seal/) | candidate | Build plan and service | Weight with its glued tube. £123.98 at one shop for a sister part. Not shown for a glass-fibre tube (gate2/refrigerant-sleeves, DEC-035) |
| B-10 | flat body panels cut to size | none | 1 |  |  |  | no product found | Shell | No maker asked. Price from one forum post (manufacturing/cost.yaml, DEC-034) |

### Trailer

| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | two 7,000 lb axles with brakes, wheels and load range G tyres | none | 1 |  |  |  | no product found | Trailer | $3,187 for a stock pair at farmwheel.com is the price source only (manufacturing/cost.yaml, params/th01.yaml) |
| T-02 | anti-lock for the house brakes | Dexter Tow Assist; fallback Lippert, brake LC83PX | 1 | not found |  | [$224](https://www.etrailer.com/Trailer-Brakes/Lippert/LC83PX%20.html) | candidate | Towing and sway | Price of the Lippert brake for ONE axle; hubs, sensors and control unit not priced. For the Dexter no link, weight, price or hub list is written down. The cost file has $1,600 in all, ASSUMED (manufacturing/cost.yaml, gate1/neck-frame; the Dexter only in project notes) |
| T-03 | gooseneck coupler and safety chains | none | 1 |  |  |  | no product found | Trailer | Bulldog 25,000 lb is named for its weight only: 21.2 kg, 27 with bolts and collar (ASSUMED) (gate1/neck-frame) |
| T-04 | front legs of 52 kN, rear jacks of 20 kN | none | 4 |  |  |  | no product found | Trailer | From manufacturing/cost.yaml, project notes |
| T-05 | prop under the neck | [Ultra-Fab tripod](https://www.etrailer.com/p-UF19-950400.html), 19-950400 | 1 | 10.9 SOURCED |  | not found | candidate | Owner's quick guides | Rides in the truck. Price not in our files (gate4/loading-plan) |
| T-06 | wheel chocks | [rubber chock 8 x 8 x 12 in, 9 lb](https://www.webstaurantstore.com/wheel-chock-8x8x12-9lb/829WC689B.html), 829WC689B | 4 | 4.1 SOURCED |  | not found | candidate | Owner's quick guides | Shipping weight. Rides in the truck. Price not in our files (gate4/loading-plan) |
| T-07 | six ground anchors with side plates, battery driver, strap gear, test stand | none | 1 |  | 0 |  | no product found | Build plan and service | Kind is named: auger anchor for manufactured homes, 48 or 60 in. No model. About 134 kg in the truck and 20 kg of brackets on the house, ASSUMED. Strap gear and brackets about $1,900, stand and tools $1,100 (gate4/anchor-stand-in-plan, gate4/strap-bracket, gate4/anchor-stand) |
