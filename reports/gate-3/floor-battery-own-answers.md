# The letter to the battery maker, answered by ourselves

2026-12-25. **Nobody was contacted. These are our own answers, on the careful side, so that the drawing can go on. They are not the maker's words and prove nothing.** For two MG RS230, [DEC-055](../../decisions/DEC-055.md). SOURCED means the manual v1.2 of 2024-11-08 with its page, or a named study of this project. ASSUMED means our judgment.

| | Question, short | Answer we design with | Tag |
| --- | --- | --- | --- |
| 1 | Fire test report for this version | Manual, page 23: "No thermal runaway propagation between cells", IEC 62619 test 7.3.3. **Report not seen, so it counts as nothing** | SOURCED, value ASSUMED zero |
| 2 | Runs, charge, starting temperature | By a summary of the rule: three runs, full, about 25 °C | SOURCED (cell study) |
| 3 | How many cells ran away | **We plan for all 32 cells of both batteries as one fire.** Valves open from 129 °C | ASSUMED; cell study |
| 4 | Gas and poison | One battery: 2,800 to 5,500 L of gas, 190 to 420 g of hydrogen fluoride, scaled from other cells. **Two batteries: double both.** Gas may burn | CALCULATED (cell study) |
| 5 | Case heat; was fluid running | Case hot enough to light what touches it, so nothing touches it. The fluid may have run in the test; we have none and count none | ASSUMED |
| 6 | Crushed, salt water, aged | Still to be tested. After any crash, flood or fire: nobody in the house, 40 m away | ASSUMED; road study |
| 7 | Outlet and pipe | At the rear end, for a pipe of 80 mm inside, flange kit MG3000473. Opening pressure unknown: the gas study's careful figure counts. One pipe a battery, never joined | SOURCED; pressure ASSUMED |
| 8 | Under a towed house, in the open | The manual names vehicles and vessels, and asks for a "moisture free" place (page 28). **We assume no yes yet.** Splash cover on four sides, open below; upright; long side along the road; held at its four brackets, with steel stops for 20 g along and 8 g across | ASSUMED |
| 9 | Drawing, listing, price, delivery | The maker's drawing MG2000151A rev. A is public and was read by the sway study: box 549 long, 653 from ears to socket tips, outlet's middle 173.5 mm over the underside, power sockets at 217. The plugs need about 65 mm more, scaled from the manual's pictures. No UL listing. No price: unknown, not guessed. US delivery unknown | SOURCED; plugs' length ASSUMED |
| 10 | One battery alone at 48 V | Yes, with one Master LV, 426 x 225 x 117 mm, 4.9 kg, $849 at one shop. Lasting current 230 A by the sheet; we use 100 for short times, 52 for hours, 69 for charging | SOURCED; limits from cooling and electrical studies |
| 11 | Built-in switch | None in the battery. The Master's contactor cuts plus only, so we add one in minus. **The leads up to the power bay are always live** | SOURCED (electrical study) |
| 12 | Fuse and short circuit | 3.1 kA at 10 °C, 4.4 at 25, 6.6 at 45 (table 12). Fuse at each battery that breaks at least 10 kA at 58 V DC | SOURCED; margin ASSUMED |
| 13 | Precharge | In the Master, but the manual warns that it may be too small. We plan our own | SOURCED; choice ASSUMED |
| 14 | Cell data | Voltage, temperature and dampness go to the Master over CAN. Open description unknown: we don't count on it and keep our own heat and gas sensors | SOURCED; rest ASSUMED |
| 15 | Wired signals | Charge allowed, discharge allowed, emergency stop, on the M12 model | SOURCED (electrical study) |
| 16 | Temperatures | Charging 0 to 45 °C, use -20 to 55. "Performance" setting stays off | SOURCED, page 51 |
| 17 | Full manual | Battery: read. Master LV: still to be read, so how it fails is unknown. We plan as if its contactor can weld shut | SOURCED; rest ASSUMED |
| MG | Lloyd's approval | "In progress" in the manual. Counts as none | SOURCED |
| MG | Pipe: length, counter-pressure, 1 kPa test air, seal heat | No figures. The nightly blow test starts behind the outlet's relief and must not push on it; seals of the kit are taken as lost in a fire, so the joint needs a metal clamp of its own | ASSUMED |

**What this changes in the design:** nothing is allowed that needs a good answer. If the maker's real answer to 7, 8 or 9 is worse than ours, DEC-055 is opened again. **Sleeping aboard still waits for a fire engineer.**

The gas study answers the pipe in detail, the bed fire study the fire engineer's letter.
