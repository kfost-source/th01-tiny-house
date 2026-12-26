# Gate 0: the product in our own words, and what does not add up

Status: Concept. 2026-12-24. Every figure below is CALCULATED by `budget_check.py` from ASSUMED inputs unless marked. Expect about ±30% on energy and ±15% on mass.

## The product in nine sentences

1. TH-01 is one towable house for two adults, about 6.7 m long, pulled by an electric pickup.
2. With everything aboard it never weighs more than 10,000 lb (4,536 kg) on the road.
3. It grows as many kinds of fresh food as it can carry, in five zones that differ by how much light they need.
4. The sun heats it, lights it, feeds the plants and charges a battery of at least 30 kWh.
5. In dark winters it drops to a low-power mode and may need outside power.
6. It stretches each fill of water by recirculating the shower, reusing a little treated greywater and catching plant vapor.
7. It runs itself without the internet, and every automatic function also has a manual control.
8. If any single thing fails, people stay safe: light, exits, alarms, water shutoff and ventilation keep working.
9. The whole design is public, so a stranger can rebuild it, and it never claims more than has been proven.

## Conflicts and gaps, largest first

| ID | What the brief says | What we find | Effect | Way forward |
| --- | --- | --- | --- | --- |
| C-01 | Use the Nutrient Dosing Machine as it is, inside a 260 kg garden budget | It weighs 162.5 kg empty and 221.9 kg full (SOURCED, version 3.11.0, before its December changes). It feeds 40 m², our garden is 6 m². The rest of the garden needs about 155 kg | Garden 318 kg, 22% over. Ready-to-tow margin falls from 11.2% to 9.3%, under the 10% gate rule, even with the shell on budget. It also takes 0.61 m² of floor | Owner keeps the machine, see DEC-002. Win the mass back elsewhere |
| C-02 | 3.4 kW flat on the roof | The roof has 17.1 m². After skylight, edges, Starlink and vents about 13.2 m² is left. 3.4 kW needs 15.1 to 17.6 m² | Only 2.6 to 3.0 kW fits by area. The Gate 1 roof plan with whole panels found 2.15 kW beside the 2 m² skylight on the 2,420 mm body, or 2.58 kW without one | Roof plan, `reports/gate-1/1c-roof-plan.md` |
| C-03 | 75 mm wall core and U-value 0.30 | With PET foam (0.034 W/mK) the plain wall reaches 0.42 before any frame. It needs 108 mm, or 130 mm if joints count too | Heat loss of the whole house 26% higher (53 instead of 42 W per degree), or thicker walls | Compare a better insulating core |
| C-04 | Joints: section 4.2 counts them inside the 0.30, section 7.4 adds 20% on top | Two definitions of the same target | 4.5 W per degree of avoidable doubt | Count joints inside (DEC-003) |
| C-05 | Shell 930 kg | Skins and 75 mm core at 45 kg/m³ are 681 kg. With 108 mm of 80 kg/m³ PET foam they are 1,073 kg before frames, glue and trim | PET foam cannot meet mass and insulation together. With it, the margin is 6.1% instead of 9.3% | Same core study |
| C-06 | The sealed waste tank has no size | The 510 kg parked water figure leaves 60 L for it. Kitchen and toilet send about 15 L/day there, so it fills in 4.0 days. Shower and basin water fills the 120 L greywater tank in 4.4 days | Both just outlast the drinking tank (3.4 days), but only while the greywater tank also serves as storage | Studied in [job 2](../gate-1/2-moisture-heat-water.md). The 60 L tank fills in 2.7 days, before the drinking tank is empty. It should hold 75 to 80 L |
| C-07 | 120 L treated-greywater tank | Only 5 L/day may be reused, about 32 L/day is made | Most of it waits for disposal, and stored greywater goes stale. Cutting the tank to 30 L would fill all waste storage in about 2 days | [job 2](../gate-1/2-moisture-heat-water.md): plan it as plain storage, 3.75 days. The legal path assumes no reuse |
| C-08 | Dehumidifier uses 4.1 kWh/day for 23 L/day | That is 5.6 L/kWh. A large efficient unit reaches 3.55 L/kWh in warm air (SOURCED). Without help from dry outdoor air the job takes 6.6 to 11.5 kWh/day | 4.1 holds only where outdoor air does half the work | [job 2](../gate-1/2-moisture-heat-water.md): drying takes 9.5 kWh/day in Atlanta in July at full growing. Resting crops, or the damper in dry climates, lowers it |
| C-09 | 14 L/day of plant vapor is recovered, and outdoor air also dries the garden | The same water cannot be both blown out and caught. Condensing 14 L alone takes about 5.0 kWh | Energy and water budgets each count the easy half | [job 2](../gate-1/2-moisture-heat-water.md): solved on paper by closing the garden. About 18 L/day is caught, or 12 L with the damper in use |
| C-10 | Budgets cover a mild day and a dark winter day | No hot, humid summer day. In Atlanta full growing needs roughly 24 kWh/day if one machine cools and dries, and 38 with a separate dehumidifier. The sun gives 25 to 29 | Summer may be as hard as winter in the humid South, depending on the equipment | [job 2](../gate-1/2-moisture-heat-water.md): Atlanta in July needs 35.5 kWh/day at full growing against 22.9 from the sun. With vines and root crops resting it is covered |
| C-11 | Winter heating 1.2 kWh/day | Before evaporation and exhaust losses: Denver and Seattle 0.9 to 1.0, Minneapolis about 4.6. Those losses may add about 3 kWh/day | Winter mode in Minneapolis is at least 14 kWh/day instead of 10.4, against 12 to 14 from the sun before any snow on the panels | [job 2](../gate-1/2-moisture-heat-water.md): even in winter mode Minneapolis is short in December and January, and Seattle from November to February |
| C-12 | Tongue load 11 to 12% | At 10,000 lb that is 1,100 to 1,200 lb. Press reports quote 1,100 lb as the Cybertruck's limit; figures found for the R1T conflict | No room at the cap. At 8,885 lb it is 977 to 1,066 lb | Open the owner manuals; make 9,000 lb the working target |
| C-13 | At least 800 g/day of food | The brief's own ranges add up to 530 to 1,010 with a midpoint of 770 | The crop plan expects about 660 at most on 6 m², so the target needs about 8 m² | Crop plan, grow trial |
| C-14 | 72 hours without sun at 8 kWh/day | Allowed with a new battery (8.5 kWh/day). At 80% remaining capacity the limit is 6.8 | Passes new, fails old | Set the saver mode at 6.5 kWh/day |
| C-15 | Mushrooms on 1 kg of dry straw a week | 52 kg of straw a year and its wet remains are in no mass, storage or waste line | Hidden load and chore | Add it to the crop plan |
| C-16 | 3.6 kW of fold-out panels, set up by one person in 20 minutes | That is 16 to 19 m² of panels, about the area of the whole roof, and it must survive 45 m/s wind parked | Likely the hardest mechanism on the house | Part of the roof study |
| C-17 | Large sun wall of plants, and 300 lux in the room through the same glass | Leaves and room compete for the same light, and shades that stop overheating also dim the plants | Not yet known if both hold | Daylight study with grown plants |
| C-18 | Quiet garden at night, 25 dBA | The dosing machine's own target is 55 dBA | It can only run by day | Timer rule and enclosure |
| C-19 | A house people can live in legally | No single United States standard clearly accepts full-time living in a towable house, and the standards must be bought to be read | May limit where it can be used | Compliance matrix, entries UNREAD until opened |
| C-20 | Three matching CAD models | FreeCAD and Blender are tested here. Onshape needs an account sign-in that has not been set up | Parity check is two-way until then | Ask when the first model exists |
| C-21 | Remove at least 28 L/day of moisture | June to August averages in Atlanta are 30 to 33 L/day. Single days reach about 40 L there and in Minneapolis | SYS-004 would fail in humid summers | [job 2](../gate-1/2-moisture-heat-water.md): worst day 32 L, or 35 L if plants give off more. Plan 36 L/day and 2.4 L an hour |
| C-22 | Lettuce on 2 m² of shelves gives 330 to 575 g/day | The brief's own NASA figure of 0.42 g dry per mole gives about 235 g at 5% dry matter | Shelf harvest may be a third to a half lower | Grow trial |

**Said plainly:** no towable house we know of has combined this much garden, glass, battery and automation under 10,000 lb. The budget closes on paper only with light, demanding parts everywhere, and every yield, mass and energy figure is still an assumption. The three weakest points are mass, summer heat with humidity, and the wall core.

## Sources opened or quoted

- Dosing machine: version 3.11.0 readme, requirements and controls notes (public repository `kfost-source/nutrient-dosing-machine`).
- Solar module 430 W, 19.3%, 11.2 kg: [pv magazine](https://pv-magazine.com/2021/10/29/sunman-unveils-430-w-glass-free-solar-module). Search summary, not the datasheet.
- PET foam conductivity 0.034 W/mK: [reseller listing for ArmaPET Struct GR80](https://knowde.com/stores/armacell/products/armapet-struct-gr80). Maker datasheet still to be opened.
- Dehumidifier 3.55 L/kWh: [Quest 100 spec sheet](https://cdn.shopify.com/s/files/1/2490/0968/files/Quest100_Spec-Sheet.pdf). Search summary.
- Battery module 5.12 kWh, 45.2 kg: [EG4 product page](https://eg4electronics.com/categories/batteries/lifepower4-48v-v2/). Search summary.
- Cybertruck tongue load 1,100 lb: [Torque News](https://www.torquenews.com/11826/tesla-finally-responds-cybertruck-tow-hitch-controversy-says-11000-lb-tow-rating-isnt). Press report; the manual's own table is still to be read.
- Weather: NASA POWER hourly data, 2023 to 2025.
