# Replacements for the parts that do not do the job

Read on public pages on 2026-12-24, some of them stored copies. Nobody was contacted, everything is still to be chosen and bought. "Meets" means the published figure meets the need, not that the part was tried.

**In short:** mixing valve, 750 W heater, expansion vessel and smoke relay can be had, each with a condition. **Three needs are unmet by anything found:** a main valve at the tank that suits the 24 V bus, a frost valve that surely drains at 3.8 bar, and garden lamps with a confirmed 48 V input. There the design has to move. A phone alarm exists on paper, with gaps.

| Need | Example | Published | Verdict |
| --- | --- | --- | --- |
| Smoke stops the fans without house power | [System Sensor 4WTAR-B](https://thefirealarmsupplier.com/products/system-sensor-4wtar-b-smoke-detector-and-thermal-sensor), $89.70, 0.20 kg, in stock | 10 to 35 V DC, change-over relay 2 A at 30 V, own sounder 85 dBA, 50 µA waiting, 50 mA in alarm, 0 to 38 °C | **Meets,** beside the listed home alarms, not instead: the page names only UL 268, the standard for parts of an alarm system. It has no battery of its own, so it hangs on the alarm battery. A dead detector does not show through this relay; that takes a second, supervising relay (common practice, not on the page). How it resets was still to be read |
| Main valve shuts within 8 s without power | A: [U.S. Solid, 3/4 in, auto return](https://ussolid.com/products/motorized-ball-valve-3-4-stainless-steel-ball-valve-with-manual-function-full-port-9-24v-ac-dc-and-2-wire-auto-return-setup-by-u-s-solid-html), $50.04 | 6 to 8 s, NSF 61, 10 bar, 5 W while moving, -10 to 40 °C around it | **Not on our supply as it is:** made for 9 to 24 V, and the bus runs at 24.2 V. It would need its own steady 12 V. No margin on 8 s. A small capacitor closes it, not a spring; it needs a minute of power first, and a worn one shows only in a test. The page says both "1135 in stock" and "sold out" |
| The same | B: [GC Valves 711 series, 3/4 in, 24 V DC](https://cdn.automationdirect.com/static/specs/gcwv71.pdf), $150, 0.98 kg | Closes when power goes, response 38 to 150 ms, NSF 61 | **Only for the second valve, behind the pump** (XV-102). It needs 8 psi (0.55 bar), and the main valve XV-101 sits at the tank, before the pump. Draws 9 W while open; the electrical plan counts 10. So quick that pipes may hammer |
| Frost valve for a 3.8 bar pump | [ThermOmegaTech HAT/FP 1/2 in](http://thermomegatech.com/products/hat-fp-freeze-protection-valve/), [$348](https://www.cooneybrothers.com/thermomegatech-114-812100-035) | Opens at 1.7 °C, shuts at 4.4 °C, 20.7 bar, no power; versions with NSF 61 exist | **Not shown to do the job.** It stands the pressure, but it is made to let a little water run, and shuts again when water of 4.4 °C reaches it. The design needs the pipes to empty. **Better: keep the Truma valve and choose a pump of 2.8 bar or less** |
| Mixing valve for low pressure | [Caleffi 521342A, 1/2 in](https://www.supplyhouse.com/Caleffi-521342A-1-2-Threaded-Scald-Protection-3-Way-Thermostatic-Mixing-Valve-2-CV-Lead-Free), $121.63, 6 in stock | From 0.1 bar difference ([maker's sheet](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/Caleffi-521359A-Install.pdf)), 29 to 49 °C, ASSE 1070 | **Meets above 2 L/min.** Below that it is not steady, so a thin stream at the basin is not covered |
| Water heater of 750 W | [Isotemp SPA 15 L, 115 V, 6P1523SPA0003](https://www.defender.com/product.jsp?id=2357037), $695 to $727, sold out. [Isotemp Slim, 115 V](https://defender.com/product.jsp?id=2355714), $878 to $882, sold out | 750 W, 15 L, stainless steel, 6 and 7 bar, built for boats; Slim 508 x 305 mm across | **Meets on power.** The 230 V Slim weighs [23 lb, 10.4 kg](https://www.suremarineservice.com/Galley/Slim/ISO-601531S000003.html), so about +2.6 kg against the 7.8 counted; the SPA's weight and size are still to be read. The shops speak of water at 160 °F (71 °C) and more, which fits the 60 °C of SAF-12, but give no thermostat setting. $400 to $580 more than the Bosch |
| Vessel for hot water, 3 L | [Zilmet Hydro-Pro 2 L](https://qualityheating.co.uk/products/zilmet-hydro-pro-2-litre-potable-expansion-vessel-11a0000200-bsp), £27, 142 across x 196 mm | 99 °C, 10 bar, for drinking water | **No 3 L one found.** Vessels come in 2, 5 and 8 L ([another maker](https://cdn.shopify.com/s/files/1/0812/3452/6525/files/Reliance-Valves-Aquasystem-Potable-Water-Expansion-Vessels-Datasheet-XVES050110.pdf), 99 °C too). Two of 2 L or one of 5 L. **They come filled to 3.0 or 3.5 bar, above our 1.4 to 2.7: let air out first, or they take almost nothing.** Sold in Britain with British threads |
| Garden lamps on 48 V DC, 3.0 µmol/J or better | none | No lamp with a confirmed 48 V input. Two leads | **Nothing suitable found.** See below |
| Phone alarm for 72 h, or on an outside battery | A: [TemperatureGuard CM712](https://www.temperatureguard.com/cm712), no price | 12 V, takes an outside battery, texts to four phones, 0 to 52 °C | **Nearest.** Running time and price are not published |
| The same | B: [Necto](https://getnecto.com/products/necto-temperature-monitor), $199.99 with two years of service, 61 g | "Up to 72 hours when fully charged", USB-C, texts and e-mail | Only on the maker's best figure |

## Main valve: what is left

The spring valve of the first list (W-05, Belimo) works at the tank and on 24 V, but takes up to 25 s, 60 s in hard frost. With it a burst pipe runs about 30 s instead of 13, still inside the 60 s the design aims at. Two ways: accept 25 s at the tank and add the quick valve behind the pump, or give the quick capacitor valve its own 12 V. Recommended: the first, because a spring needs no charge. Water decides.

## Garden lamps: three ways

1. **Bars for 120 V** at 2.9 µmol/J (G-01). To buy now, but **on a hot day they overload an inverter:** about 2,350 W on either half while cooking, against 2,200 W at 40 °C (reviewer's sum from the load list, before losses). Lamps would have to pause then.
2. **Build them:** LED strips with a small 48 V driver each, for example [Mean Well NLDD-H](https://www.ledsupply.com/led-drivers/mean-well-nldd), 10 to 56 V in, 59 V at most, up to 96%, $4.99; the page contradicts itself on its output. **The batteries charge at 56.8 V, over its working range,** so another driver or a lower charge is needed. One lead for strips: [Crescience Fluxstrip](https://growdiaries.com/grow-lights/crescience/fluxstrip), "up to 3.1", on someone else's page and opened only by the reviewer. Another, bars fed with DC from a separate supply: [Fluence RAZR racks, 2022 sheet](https://cdn.shopify.com/s/files/1/0533/3847/2647/files/FLU-SpecSheet_RAZRm_Racks_8-IN_BarSpacing_052022-D.pdf), 3.3 to 3.6 µmol/J, voltage not given; its 2024 sheet shows 2.7 at most. Self-built lamps also need a fire and moisture check of their own.
3. **Change the numbers:** plan the food with 2.8 or 2.9 µmol/J, as `params/th01.yaml` still does, instead of the 3.2 of DEC-021.

Recommended: count on way 3 now, and treat better lamps as a gain once a real product is found. Food and electrical decide.

## Phone alarm: also read

- [RTU5028](https://bliiot.com/products/gsm-3g-4g-lte-power-status-monitoring-alarm-rtu5028): 9 to 36 V DC and only 30 mA, but no thermometer, 8 h on its own battery, and no 4G bands are listed.
- [Sensaphone Sentinel](https://sensaphone.com/products/sensaphone-sentinel-monitoring-system-with-cellular-modem): 12 to 24 V DC and real phone calls, but 8 h on its own battery, 7 W, 4.7 kg and $1,735.

## Provisional answers

Project coordinator, 2026-12-24, sent to the owners to check: the spring valve with up to 25 s is accepted at the tank, with a quick solenoid behind the pump. The Truma frost valve stays, with a pump of 2.8 bar or less. The garden lamps are 120 V bars at 2.9 µmol/J; electrical checks a fixed lock that dims or stops them while cooking.

## Review

One separate reviewer opened every link and had 11 findings, five of which changed a verdict; all acted on, corrections still need a second review.
