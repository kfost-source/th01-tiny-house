# 1. The frame

>!! **DO NOT BUILD FROM THIS.** This house exists only on paper. No drawing is released, no licensed person has read it, and nothing here has been built or tested.

The frame is bolted aluminium. **It gets no axles yet:** their place depends on what the finished house weighs, so the house is built on stands. The gooseneck adds a welded steel neck; the bumper-pull a bolted tongue.

{{BOM}}

## T1. Cut and drill the frame parts {pagestep}

**Time:** 45 person-hours (25 to 80), a guess. **People:** 2. **Skill:** experienced hobby builder.

**First finish:** P5.

>!! Sharp edges. Hot chips.

* [Frame rails, 6061-T6 channel]{Qty: 2}
* [Cross-members, 6061-T6]{Qty: Some}
* [Aluminium angles for the frame]{Qty: Some}
* [Cold saw or band saw for metal]{Qty: 1, Cat: tool}
* [Drill, step drills, reamers and a clamp-on drill guide]{Qty: 1, Cat: tool}
* [Torque wrenches, 5 to 300 N·m, with a calibration paper]{Qty: 1, Cat: tool}
* [Common hand tools]{Qty: 1, Cat: tool}

1. Cut rails and cross-members to length. Break every edge.
2. Drill through both parts together where the drawing allows it.
3. **Do not drill the rail webs for the axles.** Mark the zone in red.
4. Keep every hole away from the places the frame study marks as worst.

**Record point:** Length, hole size and hole places. **Limit:** Within 1 mm, holes within 0.3 mm (ASSUMED until there are drawings). (Source: chassis.md)

## T2G. Weld the steel neck (only the shorter gooseneck) {pagestep}

**Time:** 70 person-hours (40 to 120), a guess. **People:** 1. **Skill:** trade level.

**First finish:** P5.

>! **Licensed person:** welder qualified to a structural welding code. See [who must do what](licensed.md).

>!! Burns, fumes and flash. Heavy beams tip.

* [Steel neck beams, risers, cover plates]{Qty: Some}
* [Coupler]{Qty: Some}
* [Welding set and dye penetrant kit]{Qty: 1, Cat: tool}
* [Cold saw or band saw for metal]{Qty: 1, Cat: tool}
* [Line laser, long tape, and a string line]{Qty: 1, Cat: tool}
* [Neck weld fixture]{Qty: 1, Cat: tool}

1. Tack the beams, risers, cover plates and corner stiffeners in the fixture.
2. Weld in the order the welding plan gives, so that the neck stays straight.
3. Look at every weld, then test the corner, gusset and pin welds with dye.
4. Coat the steel after the test, not before.

**Hold point:** Every weld seen, and dye test of the corner, gussets and pin. **Limit:** No crack, no undercut beyond the engineer's welding plan. Pin within 3 mm of the middle line. (Source: neck-frame.md; welding plan does not exist yet)

## T2B. Bolt up the tongue (only the 8.0 m bumper-pull) {pagestep}

**Time:** 24 person-hours (14 to 45), a guess. **People:** 2. **Skill:** experienced hobby builder.

**First finish:** T1.

>!! Fingers between beams.

* [Tongue beams and tapered packers]{Qty: 2}
* [Coupler]{Qty: Some}
* [Torque wrenches, 5 to 300 N·m, with a calibration paper]{Qty: 1, Cat: tool}
* [Drill, step drills, reamers and a clamp-on drill guide]{Qty: 1, Cat: tool}
* [Line laser, long tape, and a string line]{Qty: 1, Cat: tool}

1. Lay the two tongue beams on the squaring fixture at the drawn angle.
2. Fit the tapered packers where they meet the rails.
3. Bolt the coupler and the chain points. Leave the bolts at half torque until the frame is square.

**Record point:** Coupler on the middle line. **Limit:** Within 3 mm (ASSUMED). (Source: chassis.md. The longer tongue is not drawn yet)

## T3. Put the frame together {pagestep}

**Time:** 70 person-hours (40 to 120), a guess. **People:** 2. **Skill:** experienced hobby builder.

**First finish:** T1, T2G, T2B.

>!! Crushing. Steel touching aluminium rusts out unseen.

* [Structural bolts, nuts and washers]{Qty: Some}
* [Isolation sheet and coating]{Qty: Some}
* [Torque wrenches, 5 to 300 N·m, with a calibration paper]{Qty: 1, Cat: tool}
* [Line laser, long tape, and a string line]{Qty: 1, Cat: tool}
* [Gantry or two chain hoists, 1,000 kg, with a rated spreader beam]{Qty: 1, Cat: tool}
* [Level build stands]{Qty: 1, Cat: tool}
* [Frame squaring fixture]{Qty: 1, Cat: tool}

1. Set the rails on the stands. Fit cross-members and angles by hand.
2. Put coating and isolation between every steel and aluminium face.
3. Make the frame square, then tighten in three rounds from the middle outward.
4. Mark each tight bolt with a paint line across nut and metal.
5. Fit the web brackets that stop the open rail from rolling (DEC-031).

>i **The two trailers differ.** Gooseneck: the neck's overlap is bolted to the rail webs, four M16 at each end. Bumper-pull: the rail is worked hardest near the tongue packers, so check those bolts twice.

**Hold point:** Square, straight, torque, isolation. **Limit:** Diagonals within 3 mm. Every bolt marked by a second person. More than 1 megohm between steel and aluminium before the bonding strap goes on (ASSUMED). (Source: chassis.md, neck-frame.md)

## T4. Lay brake wire, light wire and earth points {pagestep}

**Time:** 22 person-hours (12 to 40), a guess. **People:** 1. **Skill:** experienced hobby builder.

**First finish:** T3.

>! **Licensed person:** licensed electrician. See [who must do what](licensed.md).

>!! A chafed brake wire fails on the road.

* [Brake, breakaway and lamp wire with sleeves]{Qty: Some}
* [Crimp tools matched to the lugs, with dies]{Qty: 1, Cat: tool}
* [Multimeter, insulation tester and earth resistance meter]{Qty: 1, Cat: tool}

1. Run brake, breakaway and light wires in sleeves, clipped every 300 mm, with no part near where the axles may go.
2. Fit the common earth point on bare, protected metal.
3. Leave spare length at the axles.

**Record point:** Each wire and the earth. **Limit:** 0.1 ohm or less from any metal part to the earth point. (Source: SAF-09)


[Frame rails, 6061-T6 channel]: Parts.yaml#rails
[Cross-members, 6061-T6]: Parts.yaml#crossmembers
[Aluminium angles for the frame]: Parts.yaml#angles
[Cold saw or band saw for metal]: Tools.yaml#saw
[Drill, step drills, reamers and a clamp-on drill guide]: Tools.yaml#drill
[Torque wrenches, 5 to 300 N·m, with a calibration paper]: Tools.yaml#torque
[Common hand tools]: Tools.yaml#hand
[Steel neck beams, risers, cover plates]: Parts.yaml#necksteel
[Coupler]: Parts.yaml#coupler
[Welding set and dye penetrant kit]: Tools.yaml#welding
[Line laser, long tape, and a string line]: Tools.yaml#laser
[Neck weld fixture]: Tools.yaml#J3
[Tongue beams and tapered packers]: Parts.yaml#tongue
[Structural bolts, nuts and washers]: Parts.yaml#bolts
[Isolation sheet and coating]: Parts.yaml#isolation
[Gantry or two chain hoists, 1,000 kg, with a rated spreader beam]: Tools.yaml#hoist
[Level build stands]: Tools.yaml#J1
[Frame squaring fixture]: Tools.yaml#J2
[Brake, breakaway and lamp wire with sleeves]: Parts.yaml#roadwire
[Crimp tools matched to the lugs, with dies]: Tools.yaml#crimper
[Multimeter, insulation tester and earth resistance meter]: Tools.yaml#meter
