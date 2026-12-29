# SPDX-License-Identifier: GPL-3.0-or-later
"""Writes the FDS input files of cases.yaml.      python sim/fire-model/make.py        files go to _scratch/fire-model/<case>/

Starts nothing. Run one case, at low priority, with run.py. Written from the FDS 6.11.2 user guide.
"""
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent; OUT = ROOT / "_scratch/fire-model"
C = yaml.safe_load((HERE / "cases.yaml").read_text(encoding="utf-8"))
HEIGHTS = (1.15, 1.75, 2.25)      # where the pressure on the bed door is taken
xb = lambda q: "XB=" + ",".join(f"{v:g}" for v in q)
slug = lambda s: s.replace(",", "").replace(" ", "-")
grid = lambda name: C["runs"]["fine" if "fine" in C["cases"][name] else "coarse"]


def planned(fire, t):
    """Heat of the fire in kW, t seconds after the start."""
    f = C["fires"][fire]; return f["growth"] * min(t, f["hold"]) ** 2


def text(name, end=None):
    fire, door, *more = C["cases"][name]; dx = grid(name); q = C["space"]; F, A, w = C["fuel"], C["alarm"], C["wall"]; area = C["cracks"][door]; k = C["crack_flow"]; T = C["runs"]["bed_end" if fire.startswith("bed") else "end"]
    beds = C["leak_split"] if fire.startswith("bed") or "split" in more else C["leak_at_bed"][door]; hold, f = C["fires"][fire]["hold"], C["fires"][fire]["xb"]; m2 = 1.0
    for s in (f[i + 1] - f[i] for i in (0, 2, 4)): m2 *= s or 1.0
    o = [f"&HEAD CHID='{slug(name)}', TITLE='TH-01 plain blocks, not a drawing: {name}' /", f"&MESH IJK={','.join(str(round((q[i + 1] - q[i]) / dx)) for i in (0, 2, 4))}, {xb(q)} /", f"&TIME T_END={T if end is None else end} /", "&MISC VISIBILITY_FACTOR=3 /",
         f"&PRES SOLVER='{'ULMAT HYPRE' if dx < .1 else 'ULMAT'}' /", "&DUMP DT_DEVC=1, DT_HRR=1, DT_SLCF=5, DT_RESTART=50 /",      # the usual solver lets a little air through walls, about as much as a crack of 30 cm2 (user guide 21.1)
         f"&SPEC ID='SOOT', MASS_EXTINCTION_COEFFICIENT={F['extinction']}, LUMPED_COMPONENT_ONLY=T /", f"&REAC FUEL='FOAM', {', '.join(f'{a}={v}' for a, v in F['formula'].items())}, HEAT_OF_COMBUSTION={F['heat_of_combustion']}, SOOT_YIELD={F['soot_yield']}, CO_YIELD={F['co_yield']} /"]
    o += [f"&MATL ID='{n.upper()}', CONDUCTIVITY={w[n]['k']}, SPECIFIC_HEAT={w[n]['cp']}, DENSITY={w[n]['rho']} /" for n in ("skin", "core")]
    o += [f"&SURF ID='PANEL', MATL_ID='SKIN','CORE','SKIN', THICKNESS={w['inside']},{w['foam']},{w['outside']}, BACKING='VOID', DEFAULT=T /", f"&SURF ID='FIRE', HRRPUA={planned(fire, hold) / m2:.1f}, TAU_Q=-{hold}, COLOR='RED' /", f"&VENT {xb(f)}, SURF_ID='FIRE' /"]      # negative TAU_Q: grows with the square of time, then stays
    o += [f"&OBST {xb(b)}, ID='{n}' /" for n, b in C["solids"].items()]
    for n, v in C["leaks"].items(): o += [f"&VENT {xb(v)}, SURF_ID='PANEL', ID='{n}' /", f"&HVAC ID='LEAK {n}', TYPE_ID='LEAK', VENT_ID='{n}', VENT2_ID='AMBIENT', AREA={(beds / 2 if 'bed' in n else C['leak_total'] - beds) * k:.6f}, LEAK_ENTHALPY=T /"]
    o += [f"&DEVC ID='smoke {n}', XYZ={','.join(map(str, p))}, QUANTITY='EXTINCTION COEFFICIENT', SETPOINT={A['limit']} /" for n, p in C["detectors"].items()]
    b = C["bed_wall"]; (x0, x1), (y0, y1), (z0, z1) = b["x"], b["door_y"], b["z"]; shut = A["lag"] + A["shuts_in"]; bed = C["detectors"]["over the bed"]
    if area is not None: o.append(f"&OBST {xb([x0, x1, *b['fixed_y'], z0, z1])}, ID='bed wall' /")
    if area:
        o += ["&CTRL ID='ANY ALARM', FUNCTION_TYPE='ANY', INPUT_ID='smoke room','smoke over the bed' /"]
        if "reopen" in more:
            r = C["reopen"]; a = A["lag"] + r["after"]
            o += [f"&CTRL ID='FIRST SHUT', FUNCTION_TYPE='TIME_DELAY', INPUT_ID='ANY ALARM', DELAY={shut} /", f"&CTRL ID='OPENED', FUNCTION_TYPE='TIME_DELAY', INPUT_ID='ANY ALARM', DELAY={a} /", f"&CTRL ID='NOT YET OPENED', FUNCTION_TYPE='TIME_DELAY', INPUT_ID='ANY ALARM', DELAY={a}, INITIAL_STATE=T /", f"&CTRL ID='SHUT AGAIN', FUNCTION_TYPE='TIME_DELAY', INPUT_ID='ANY ALARM', DELAY={a + r['for']} /", f"&CTRL ID='NOT YET AGAIN', FUNCTION_TYPE='TIME_DELAY', INPUT_ID='ANY ALARM', DELAY={a + r['for']}, INITIAL_STATE=T /",
                  "&CTRL ID='NOT IN USE', FUNCTION_TYPE='ANY', INPUT_ID='NOT YET OPENED','SHUT AGAIN', LATCH=F /", "&CTRL ID='DOOR SHUT', FUNCTION_TYPE='ALL', INPUT_ID='FIRST SHUT','NOT IN USE', LATCH=F /"]
        else: o.append(f"&CTRL ID='DOOR SHUT', FUNCTION_TYPE='TIME_DELAY', INPUT_ID='ANY ALARM', DELAY={shut} /")
        if "body" in more: zb = C["reopen"]["body"][3]; o.append(f"&OBST {xb([x0, x1, y0, y1, z0, zb])}, ID='door, then a body', CTRL_ID='FIRST SHUT', COLOR='BLUE' /")      # stays when the rest opens: blocks that appear and vanish may not overlap (user guide 7.2.4)
        else: zb = z0
        o += [f"&OBST {xb([x0, x1, y0, y1, zb, z1])}, ID='bed door', CTRL_ID='DOOR SHUT', COLOR='GREEN' /", f"&DEVC ID='door shut', XYZ={bed[0]},{bed[1]},{bed[2]}, QUANTITY='CONTROL', CTRL_ID='DOOR SHUT' /"]
        # Such a leak must be there for the whole run (user guide, Localized Leakage), so the cracks sit in the fixed wall beside the door. Three of them, by the length of edge at each height: smoke can go in at the top while air leaves at the bottom
        W, H = y1 - y0, z1 - z0; cut = [z0, round(z0 + .4, 2), round(z1 - .4, 2), z1]; edge = [W + .8, 2 * (H - .8), W + .8]
        for n, lo, hi, e in zip(("low", "middle", "high"), cut, cut[1:], edge):
            o += [f"&VENT {xb([x, x, y0 - .1, y0, lo, hi])}, SURF_ID='PANEL', ID='crack {n} {s}' /" for s, x in (("bed", x0), ("room", x1))] + [f"&HVAC ID='LEAK door {n}', TYPE_ID='LEAK', VENT_ID='crack {n} bed', VENT2_ID='crack {n} room', AREA={area * k * e / sum(edge):.7f}, LEAK_ENTHALPY=T /", f"&DEVC ID='flow {n}', XYZ={bed[0]},{bed[1]},{bed[2]}, QUANTITY='DUCT VELOCITY', DUCT_ID='LEAK door {n}' /"]
    for n, v in C["places"].items():
        for z in v["heads"]: o += [f"&DEVC ID='{n} {z} {s}', XYZ={v['at'][0]},{v['at'][1]},{z}, QUANTITY='{u}'{e} /" for s, u, e in (("T", "TEMPERATURE", ""), ("sight", "VISIBILITY", ""), ("CO", "VOLUME FRACTION", ", SPEC_ID='CARBON MONOXIDE'"), ("O2", "VOLUME FRACTION", ", SPEC_ID='OXYGEN'"))]
        if n != "front door":      # heat on skin that faces the middle of the fire
            for z in v["heads"]: d = [(f[i] + f[i + 1]) / 2 - p for i, p in zip((0, 2, 4), (*v["at"], z))]; o.append(f"&DEVC ID='{n} {z} heat', XYZ={v['at'][0]},{v['at'][1]},{z}, QUANTITY='RADIATIVE HEAT FLUX GAS', ORIENTATION={','.join(f'{c:.3f}' for c in d)} /")
    # ABSOLUTE PRESSURE, not PRESSURE: once the door is shut, bed space and rooms have each their own base pressure, which PRESSURE leaves out
    o += [f"&DEVC ID='pressure {n} {z}', XYZ={x:g},{(y0 + y1) / 2:g},{z}, QUANTITY='ABSOLUTE PRESSURE' /" for n, x in (("bed", x0 - .15), ("room", x1 + .15)) for z in HEIGHTS]
    o += [f"&SLCF PBY={y:g}, QUANTITY='{u}' /" for y in (0.8, 1.8) for u in ("TEMPERATURE", "VISIBILITY")] + ["&TAIL /"]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    for n in C["cases"]: d = OUT / slug(n); d.mkdir(parents=True, exist_ok=True); (d / f"{slug(n)}.fds").write_text(text(n), encoding="ascii", newline="\n"); print(d.relative_to(ROOT).as_posix())
