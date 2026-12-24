# Backup heater, and extraction at the shower and stove

**Question:** what keeps people, pipes and plants alive when the mini-split or all power fails in deep cold (HZ-26), and how does steam leave the house (SYS-004)?
**Answer:** a small diesel air heater in its own steel housing **under the floor, outside the living space**, with its own 12 V battery and 5 L of fuel. It gives 1.5 to 3.5 kW. The worst case needs about 2.8 kW. Shower and stove each get a fan that blows straight outdoors. Together they add **29 kg**: likely weight **4,309 kg, margin 5.0%, 227 kg short of the 10% rule**. The hitch gets 19 lb lighter, 1,041 lb, because the heater sits behind the axles. SIMULATED and CALCULATED from ASSUMED inputs; nothing built, bought or measured. Decision: [DEC-017](../../decisions/DEC-017.md).

**This puts a fuel in an otherwise all-electric house.** The brief allows no burner inside by default. This one is outside, but it is still a new fire and carbon monoxide risk, listed below. A heating professional must review it, and the RV standard (NFPA 1192) is UNREAD.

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

## Options for the backup heater

| | Heat | Weight added | Power it needs | In deep cold with no sun and no plug | Fire and carbon monoxide |
| --- | --- | --- | --- | --- | --- |
| 1. Electric heater on the house battery | any | about 3 kg | 26 to 48 kWh on a bad day | **Empty in about a day**, and useless if the battery is what failed | No fumes. Least risk |
| 2. Propane heater, sealed burner ([Propex HS2000 or HS2800](https://www.vancafe.com/content/instructions/Van-Cafe-Heatsource_A3_brochure.pdf)) | 1.9 or 2.8 kW | about 35 kg with a 20 lb cylinder and locker | under 2 A at 12 V | about 2.5 worst days per cylinder | Leaked gas sinks and can pool near the battery box. Its [manual](https://propexheatsource.co.uk/wp-content/uploads/2013/06/HS2000_issue_2.pdf) forbids mounting outside, so it burns inside the house |
| 3. Propane wall furnace without electricity ([Empire DV-210](https://www.totalhomesupply.com/empire-comfort-systems-dv-210-sgx-10-000-btu-direct-vent-wall-furnace/p/empire-dv210sgx)) | 2.9 kW burned, about 1.9 delivered | 19 kg plus cylinder and locker, about 45 kg | **none** | as 2, but too weak for the worst case | As 2, inside, with a flame that always burns |
| **4. Diesel air heater under the floor** ([Webasto Air Top Evo 40](https://online.flippingbook.com/view/953739502/2)) | 1.5 to 3.5 kW | **26 kg with 5 L of fuel** | 15 to 40 W, from its own battery | about 1 worst day on 5 L, then refill from a can | Fuel does not form explosive gas in the cold. Exhaust up to about 500 °C, soot, carbon monoxide outdoors |
| 5. Small wood stove | 1 to 4 kW | 15 to 25 kg with chimney | none | as long as wood lasts | Burns inside, cannot run alone at night, large clearances in a small room. The kitchen fan can pull smoke back in |

SOURCED: outputs, 19 kg (42 lb), 5.9 kg for the Webasto, electricity use and the mounting rules. Weights "about" are ASSUMED.

**Why option 4.** It is the only one strong enough that keeps the burner out of the living space and needs neither the house battery nor a gas system. The maker allows mounting outside. One kit, part 5014149, is stated by the maker to meet UL 307A, CSA B140.10 and RVIA rules, with full altitude compensation. **That listing has not been checked in the listing agency's own directory.** Smaller 2 kW heaters save about 3 kg, but are too weak for the worst case, and no such listing was found for them.

**If only the mini-split fails**, a plug-in electric heater on shore power is simpler and cleaner. Nothing more is needed for that than a free socket.

## Where it goes

- **Heater:** steel housing 650 x 300 x 240 mm under the floor behind the waste tank, between the frame rails, 447 mm above the road. Warm air comes up through the front of the sun bench; room air returns through a second grille. Clear of axles, tanks and frame in the 3D check. The exhaust is **not drawn yet**.
- **Exhaust:** under the frame rail to the sun side, pointing down, past any skirt around the house. Never under the floor, the door, the fresh-air inlet or a window that is open.
- **Fuel:** 5 L in a tank with a tray, 0.7 m from the housing. Filled from outside, heater off.
- **Own battery:** 12 V, 50 Ah, 640 Wh, indoors, because lithium must not be charged in frost. It runs the heater for one to one and a half days. The house battery or the truck recharges it.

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
| Exhaust gets indoors: snow, skirt, wind, open window, cracked pipe | Sealed burner, air and exhaust both outdoors, exhaust past the skirt. Carbon monoxide alarm at the bed on its own battery; the alarm stops the heater. Heater stays off while the lounge window above the exhaust is open | Test with smoke and a gas meter in wind and snow |
| Heat exchanger cracks and fumes enter the warm air. The bed is right above | Alarm at the outlet side too; yearly check | Needs a professional |
| The hood sucks exhaust in through leaks | Hood runs only with a window open away from the exhaust | Pressure test |
| Hot exhaust sets fire to foam, softens the aluminium rail or the waste tank | Two-layer pipe, heat shield, at least 50 mm of air gap (ASSUMED), steel housing | Draw it with the chassis; temperature test |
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
| **Hood blown outdoors, 95 L/s (200 cfm), over rear rings** | Above 80% on rear rings, 40 to 80% in front, in [tests by Berkeley Lab](https://phius.org/sites/default/files/2022-08/Singer-KitchenVentilation.pdf) | **Chosen** |
| The same at 50 L/s (100 cfm) | About 60% on rear rings, 30% in front | Misses 70% |
| Hood that filters and returns the air | None | Out |

| Shower | Steam caught | Verdict |
| --- | --- | --- |
| **Fan blown outdoors, 25 L/s (50 cfm), with run-on until the shower is dry** | ASSUMED above 70% with the door shut; wet towels are the weak point | **Chosen** |
| Through the fresh-air exchanger | It hands half the moisture back | Out |
| Dry it with the room machines | All water kept, but this is the case in which Atlanta and Minneapolis fail | Out |

- **Cost in heat:** about 2.6 kWh/day of warm air in a Minneapolis January, or 1.4 kWh/day more electricity. Over the year 0.2 kWh/day or less. **That is on top of the winter shortage already reported**, which becomes about 10 kWh/day in Minneapolis in January.
- **Replacement air:** 95 L/s needs about 0.055 m² of opening. A window opened 50 mm along 1.1 m does it. It must not be the one beside the hood or the one above the exhaust.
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

`sim/moisture/backup_heat.py` and its two result files, `layout/layouts.yaml`, `layout/uncounted.csv`, `sim/weight/`. The heat need agrees with the hand sum and with an independent run by the reviewer of the moisture study (2.0 to 2.7 kW at 18 °C). See `reports/STATUS.md` for the review of this report.
