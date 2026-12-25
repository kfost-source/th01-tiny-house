# Licenses

Confirmed by the owner on 2026-12-25 ([DEC-051](../decisions/DEC-051.md)).

| Material | License | File |
| --- | --- | --- |
| Hardware: CAD, drawings, floor plans, diagrams one builds from, circuit boards, `params/th01.yaml`, design data, results, parts list | CERN-OHL-S 2.0 | `CERN-OHL-S-2.0.txt` |
| Software and firmware: every script and program, with its settings | GPL 3.0 or later | `GPL-3.0-or-later.txt` |
| Documents, images and films | CC BY-SA 4.0 | `CC-BY-SA-4.0.txt` |
| **Build plan and build guide** (`manufacturing/`, `docs/build-guide/`), texts | CC BY-SA 4.0 **or** CERN-OHL-S 2.0, as you choose | both |
| **Programs that draw parts, with the helpers they load** | CERN-OHL-S 2.0 **or** GPL 3.0 or later, as you choose | both |

**In plain words:** you may build, change and sell the house. Whoever passes on a changed version shares the changes under the same license. Texts and pictures need credit. **Everything comes without any warranty. It is a concept: do not build, live in or tow it.**

**Which one counts for a file?** The line in the file itself. If it has none, the list in [REUSE.toml](../REUSE.toml). The kind of file decides, whatever its folder. `python tools/license_check.py` compares the programs with this table; `--fix` corrects them.

Programs that use Blender's own module must always stay available under the GPL. That is so here: they are free under either license.

Copyright 2026 kfost-source and the TH-01 contributors. Source: <https://github.com/kfost-source/th01-tiny-house>. Much of the work was made with an AI program, so parts may have no copyright at all. We claim no more than the law gives.

**Why the Onshape copy will have other terms** (from version 1.0.0 on): [NOTICE.md](../NOTICE.md). Material of others is in [THIRD-PARTY.md](../THIRD-PARTY.md). These licenses leave it out. Why it is so: [report](../reports/gate-4/release-licenses.md).
