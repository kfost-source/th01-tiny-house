# Backup heater, and extraction at the shower and stove

**Question:** what keeps people, pipes and plants alive when the mini-split or all power fails in deep cold (HZ-26), and how does steam leave the house (SYS-004)?
**Answer:** a small diesel air heater in its own steel housing **under the floor, outside the living space**, with its own 12 V battery and 5 L of fuel. It gives 1.5 to 3.5 kW; the worst case needs 2.8 to 3.2 kW. **On board it has fuel for 18 to 24 hours of the worst cold**, so a 10 L can is filled on arrival when frost is forecast. Shower and stove each get a fan that blows straight outdoors. Together they add **29 kg**: likely weight **4,309 kg, margin 5.0%, 227 kg short of the 10% rule**. The hitch gets 19 lb lighter, 1,041 lb, because the heater sits behind the axles. SIMULATED and CALCULATED from ASSUMED inputs; nothing built, bought or measured. Decision: [DEC-017](../../decisions/DEC-017.md).

**This puts a fuel in an otherwise all-electric house.** The brief allows no burner inside by default. This one is outside, but it is still a new fire and carbon monoxide risk, listed below. A heating professional must review it, and the RV standard (NFPA 1192) is UNREAD.

**Changed 2026-12-24** (three-day runs in [dark-days-and-damp.md](dark-days-and-damp.md), reviewed; the text below keeps the first study):

- **Fuel:** 25 L aboard: tank and **two** 10 L cans. The worst three days people may be inside take 13.7 to 16.6 L. Place and tray for the second can are open.
- **Sleeping there ends at a forecast low of -15 °C with both climate units on shore power, -5 with the room unit alone on shore power, +10 on battery until lamps, dehumidifier and water heater are locked off by wire, then +2 with both and +5 with the room unit alone, never in frost with only the garden unit or none:** [second-heat.md](second-heat.md).
- **Two stops:** at the heater's control, and a guarded switch outdoors beside the entrance door that cuts the fuel pump by wire. The fan runs on for 240 seconds.
- **Three gas alarms:** a listed carbon monoxide alarm at the bed and one in the living room, each with its own battery, and a low-level meter at the bed. Any of them stops the heater. Only a person can start it again, at the heater, with the meter below 9 ppm.
- **After a plain flame failure** it starts once more after 10 minutes, then it stays off, with a message. The maker's [workshop manual](https://www.butlertechnik.com/downloads/cms/7383/webasto-air-top-evo-40-air-heater-workshop-repair-manual.pdf) says that every start tries twice, and that 9 failed starts or 3 counted flame losses lock the heater for good. It says nothing we found about unburnt fuel.
- **Nobody sleeps while it runs, until its gas test has passed** (DEC-017).
- **Exhaust:** the side away from the entrance door, away from the bed, at least 3 m from every way out. Open for the shorter gooseneck, see DEC-017.
- **When to leave:** the table in second-heat.md replaces "after a day" below.

## How much heat is needed

Coldest place studied, Minneapolis, weather of 2023 to 2025. The coldest hour was -34 °C, the coldest day averaged -25 °C.

| Minneapolis | Only the mini-split lost | All power lost, no heat recovery |
| --- | --- | --- |
| No backup: January average / lowest room temperature | 9 / -5 °C | **-2 / -18 °C** |
| Heater needed to hold 10 °C in the coldest hour | 1.5 to 1.6 kW | 2.3 to 2.7 kW |
| Heater needed to hold 20 °C in the coldest hour | 1.9 to 2.3 kW | **2.8 to 3.2 kW** |
| Heat on the worst day, 20 °C | 28 kWh | 48 kWh |
| Heat on an average January day, 20 °C | 15 kWh | 30 kWh |
| Diesel, worst / average January day | 3.4 / 1.8 L | 5.9 / 3.7 L |

The lower figure of each pair lets the room sag about half a degree. **Hand sum:** 18 °C inside, -25 °C outside, no recovery: 2.4 kW; at -34 °C: 2.9 kW. The model gives 2.7 to 2.9 kW. **The 1.3 kW in the earlier report was too low.** It was for 10 °C inside at -20 °C outside with heat recovery still working. A 2 kW heater would let the room fall to about 14 °C with all power lost. The garden runs 3 to 4 °C below the room.

**Thin reserve:** the maker's figure is at +20 °C and sea level, ±10%, so 3.15 kW at worst before losses in the ducts. That still holds 18 °C in the model. A leakier house (0.5 air changes an hour instead of 0.2) needs up to 3.3 kW. The model sees one room; the bath is 5 m from the heater and may be much colder.

## Options for the backup heater

**Musts:** hold 18 °C in the coldest hour with the house battery dead (2.7 to 2.9 kW), and run alone through the night.

| | Heat | Weight on the road | How long in the worst cold, no plug | Fire and carbon monoxide | Meets the musts |
| --- | --- | --- | --- | --- | --- |
| 1. Electric heater on the house battery | any | about 3 kg | Half a day, and none if the battery failed | No fumes. Least risk | **No** |
| 2. Small propane heater, sealed burner ([Propex HS2800](https://www.vancafe.com/content/instructions/Van-Cafe-Heatsource_A3_brochure.pdf)) | 2.8 kW | about 35 kg with a full 20 lb cylinder and locker | 2.5 days | Leaked gas sinks and can pool near the battery box. The [manual](https://propexheatsource.co.uk/wp-content/uploads/2013/06/HS2000_issue_2.pdf) of its smaller sister forbids mounting outside, so it burns indoors | Just |
| 3. Listed RV propane furnace, vented through the wall | 3 kW and more | about 40 kg with cylinder and locker | 2 days, uses more 12 V power | As 2. The usual, well-known way in RVs. Not researched: no sheet was read | Yes |
| 4. Propane wall furnace without electricity ([Empire DV-210](https://www.totalhomesupply.com/empire-comfort-systems-dv-210-sgx-10-000-btu-direct-vent-wall-furnace/p/empire-dv210sgx)) | about 1.9 kW delivered | about 45 kg, of which the heater 19 | 2.5 days, no 12 V at all | As 2, with a flame that always burns | **No**, too weak |
| **5. Diesel air heater under the floor** ([Webasto Air Top Evo 40](https://online.flippingbook.com/view/953739502/2)) | 1.5 to 3.5 kW | **26 kg with 5 L** | **18 to 24 hours**, 3 days with a 10 L can filled on arrival | No heavy gas. Exhaust up to about 500 °C, soot, fumes outdoors. Burner outside the living space | Yes, but see "How long it runs" |
| 6. Small wood stove | 1 to 4 kW | 15 to 25 kg with chimney | as long as wood lasts | Burns indoors, large clearances, the hood can pull smoke back in | **No**, needs tending |

SOURCED: outputs, 19 kg (42 lb), 5.9 kg for the Webasto and the mounting rules. Weights "about" are ASSUMED.

| Score, 1 to 5, ASSUMED | Fire and fumes 40% | Weight and hitch 30% | Days of heat 20% | Effort 10% | Sum |
| --- | --- | --- | --- | --- | --- |
| 2. Small propane heater | 2 | 3 | 4 | 3 | 2.8 |
| 3. RV propane furnace | 3 | 2 | 4 | 4 | 3.0 |
| **5. Diesel under the floor** | 3 | 4 | 3 | 2 | **3.2** |

**It is a close call.** Diesel wins because its burner and fuel stay outside the living space, there is no gas that can pool at the battery box, and it can sit behind the axles. For equal days its weight advantage nearly disappears once parked: 26 kg plus about 9 kg for the can. The RV furnace is the runner-up, and a professional may prefer it.

One Webasto kit, part 5014149, is stated by the maker to meet UL 307A, CSA B140.10 and RVIA rules, TEI listing 23D01, and to work up to 5,500 m. Its other versions stop at 2,200 m and do not carry that statement, so the part number matters. **The listing is still to be checked in the agency's directory.**

## How long it runs

- **Fuel:** the worst day takes 5.9 L, or 6.7 L with no sun at all. So 5 L lasts 18 to 24 hours in the worst cold and about 1.4 average January days. The worst three days take 15 to 19 L.
- **So a 10 L can is filled on arrival when frost is forecast**, like the drinking water. It stands outdoors in a shaded locker, never indoors. Full it weighs about 9 kg, which is not in the road weight. With the 5 L on board that gives three days in all but the very worst cold.
- **Its own battery** holds 640 Wh: 16 hours at 40 W, up to 30 hours at 20 W. If the house battery is dead, only the truck can recharge it, so **without the truck the heat ends after about a day.**
- **After a day without refill or truck, people must leave** and the water must be drained. The emergency card must say so.

**If only the mini-split fails**, a plug-in electric heater on shore power is simpler and cleaner. Nothing more is needed for that than a free socket.

## Where it goes

- **Heater:** steel housing 650 x 300 x 240 mm under the floor behind the waste tank, between the frame rails, 447 mm above the road. Warm air comes up through the front of the sun bench; room air returns through a second grille. Clear of axles, tanks and frame in the 3D check. The exhaust is **still to be drawn**.
- **Exhaust:** under the frame rail to the sun side, pointing down, past any skirt around the house. Never under the floor, the door, the fresh-air inlet or a window that is open.
- **Rules for the exhaust, agreed with the chassis work:** steel shield and at least 50 mm of air to the frame rail and the floor; no contact with, or clamp on, the aluminium, which loses strength for good from roughly 150 °C (ASSUMED, from memory); passes between the outriggers at 6,790 and 8,450 mm behind the ball; outlet behind the wheels, away from the fuel tank; nothing lower than 300 mm above the road (the rail's underside is at 446 mm); no hot spot on the rail without a heat check. The housing itself has 50 mm to the rail and 49 mm to the cross-member at 7,260 mm.
- **Fuel:** 5 L in a tank with a tray, 0.7 m from the housing. Filled from outside, heater off.
- **Own battery:** 12 V, 50 Ah, 640 Wh, indoors, because lithium must not be charged in frost. The house battery or the truck recharges it.

| Weight, likely | kg |
| --- | --- |
| Heater | 5.9 (SOURCED) |
| Fuel pump, lines, silencer, exhaust | 3.5 ([Autoterm](https://autoterm.com/heating-systems/air-series-heaters/air-2d-compact-air-heater) kit less heater, SOURCED for a similar one) |
| Housing with fireproof lining | 3 |
| Ducts and grilles | 1.5 |
| 12 V battery and charger | 6.5 |
| Tank and tray, 5 L of diesel | 5.7 |
| **Sum, range 19 to 36** | **26** |

## Fire and carbon monoxide: first hazard study

| What can go wrong | What prevents it | Still open |
| --- | --- | --- |
| Exhaust gets indoors: snow, skirt, wind, open window, cracked pipe | Sealed burner, air and exhaust both outdoors, exhaust past the skirt. Carbon monoxide alarm at the bed on its own battery; the alarm stops the heater. Heater stays off while the lounge window above the exhaust **or the rear escape window, about 1 m from it,** is open | Test with smoke and a gas meter in wind and snow |
| Heat exchanger cracks and fumes enter the warm air. The bed is right above | Alarm at the outlet side too; yearly check | Needs a professional |
| **Very hot supply air:** about 80 °C above room air at full power, so near 100 °C, out of a bench right below the bed | Metal duct rated 150 °C, guarded outlet that bedding cannot cover, foam kept clear, cut-out when the air gets too hot, return grille far enough away that hot air is still to be drawn back in | Place of both grilles; temperature test |
| The hood sucks exhaust in through leaks | Hood is blocked while the backup heater runs | Pressure test |
| Hot exhaust sets fire to foam, softens the aluminium rail or the waste tank | Two-layer pipe, heat shield, at least 50 mm of air gap, steel housing, rules above | Draw it with the chassis; temperature test |
| Diesel leaks on the hot parts | Separate tank, tray, metal shut-off that closes when the heater stops | Fuel line drawing |
| Power cut while hot | The [maker](https://cdn.shopify.com/s/files/1/0689/1569/1795/files/install_manual_at_evo_40_evo_55_9030692A_en.pdf) wants 240 s of run-on: own battery, no master switch in normal use | |
| Runs on the road, at a fuel station or in a garage | Blocked in Travel mode. Never in a closed building | |
| Diesel turns to wax, or gets old | Winter diesel, new fuel each season, monthly test run | |
| A 3.5 kW heater in a house that mostly needs 0.6 to 1.3 kW switches on and off often and soots up | Lowest output 1.5 kW; long cycles by thermostat | Ask the maker, with the owner's yes |

**The heater does not save the battery or the tanks under the floor.** With all power lost their frost heaters stop too. Those tanks must be drained, and the battery maker's cold limit applies. Pipes in cupboards and below the floor are not modelled either: a warm room does not prove they are safe.

## Extraction at the shower and stove

At least 70% of the steam must leave (DEC-007). Both fans were already in the weight: hood in the kitchen parts, 3 kg for the shower fan.

| Stove | Steam caught | Verdict |
| --- | --- | --- |
| **Hood blown outdoors, 95 L/s (200 cfm), over rear rings** | About 80% for good hoods, rear rings, in [Berkeley Lab slides](https://phius.org/sites/default/files/2022-08/Singer-KitchenVentilation.pdf). Measured on burner fumes, not on steam | **Chosen** |
| The same at 50 L/s (100 cfm) | About 60% on rear rings, 30% in front, from a search summary, not opened | Likely misses 70% |
| Hood that filters and returns the air | None | Out |

| Shower | Steam caught | Verdict |
| --- | --- | --- |
| **Fan blown outdoors, 25 L/s (50 cfm), with run-on until the shower is dry** | ASSUMED above 70% with the door shut; wet towels are the weak point | **Chosen** |
| Through the fresh-air exchanger | It hands half the moisture back | Out |
| Dry it with the room machines | All water kept, but this is the case in which Atlanta and Minneapolis fail | Out |

- **Cost in heat:** about 2.6 kWh/day of warm air in a Minneapolis January, or 1.4 kWh/day more electricity. Over the year 0.2 kWh/day or less. **That is on top of the winter shortage already reported**, which becomes about 10 kWh/day in Minneapolis in January.
- **Newer (2026-12-25): [an opening of its own](../gate-2/hood-air.md).** Older:
- **Replacement air:** 95 L/s needs about 0.055 m² of opening. Only the 480 mm desk window on the sun side suits: opened 115 mm it does it, and it is 3.5 m from the exhaust. The kitchen window is too close to the hood and the big sun window belongs to the closed garden.
- **In deep cold the hood throws out about 5 kW while it runs**, more than the backup heater gives. So it stays off then: cook with lids, or not at all.
- **The 70% is unproven** at both places until steam is measured.
- **Added weight:** ducts, wall caps and flaps, 3 kg.

## Weight, hitch and sway

| | Before | With heater and ducts |
| --- | --- | --- |
| Likely weight | 4,280 kg, 5.6% | **4,309 kg, 5.0%** |
| Short of the 10% rule | 198 kg | **227 kg** |
| Odds of staying under the cap | 73 to 94% | 68 to 89% |
| On the hitch, axles left at 5.62 m | 1,060 lb | **1,041 lb** |
| The same, 10% of the cargo at the front wall (limit 1,100) | 1,099 lb | 1,079 lb |
| Swing left at 88 km/h, planned / waste tank full (5% allowed) | 0.8 / 1.2% | 1.0 / 1.5% |
| Swing left at 105 km/h, planned / waste tank full | 3.6 / 5.7% | 4.6 / **7.7%** |

Less hitch load means more swing. It passes at the 88 km/h design speed. At 105 km/h it was not secure before and is a little worse now. Moving the axles 20 mm back would undo that and give up the hitch reserve; it is adjustable, so decide after weighing.

## It could also help in dark winters

In winter mode Minneapolis is 9 kWh/day short of sun in January, and 7.7 of that is the mini-split heating. The diesel heater could take over that heat for about 1.8 L/day. That is not the plan: the brief wants a solar home and accepts outside power. It is there if the owner wants it.

## Files and checks

`sim/moisture/backup_heat.py` and its two result files, `layout/layouts.yaml`, `layout/uncounted.csv`, `sim/weight/`. The heat need agrees with the hand sum and with an independent run by the reviewer of the moisture study (2.0 to 2.7 kW at 18 °C). A separate reviewer confirmed the heat need, weights, hitch and sway, and made 9 findings: run time, unequal comparison, hot supply air, the escape window, the hood's air, firm wording of sources, and mismatched figures. All were acted on or stated here; the corrections still need a second review.
