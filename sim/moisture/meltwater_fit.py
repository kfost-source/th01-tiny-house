# SPDX-License-Identifier: GPL-3.0-or-later
"""Tries the new trays, units, boot and pipe of reports/gate-3/meltwater.md against the house drawing (draft 11): prints everything nearer than 12 mm. Needs build123d; about 2 minutes. Expected: only the hole in the cupboard's end board and the tee on the sink's drain."""
import importlib, sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[2] / "cad/route")]
import spec
from build123d import *
P=spec.load(); parts=[]
for n in "kitchen ceiling_water outside door_steps fixtures".split():
    M=importlib.import_module('models.'+n).model(P)
    for q in M.parts:
        for a in q.states.get('home',q.at):
            if a is not None and not any(k in q.number for k in ('HPM-41','XX')): parts.append((q.number[5:],q.description[:60],q.shape.moved(a)))
def cyl(a,b,d):
    v=Vector(*b)-Vector(*a); return Plane(origin=a,z_dir=v)*Cylinder(d/2,v.length,align=(Align.CENTER,Align.CENTER,Align.MIN))
W=[(4823,1851,250),(4676,1851,245),(4612,1851,242),(4612,1672,236),(4425,1672,229),(4425,1645,150),(4362,1636,112)]
new={f"pipe {i}":cyl(a,b,32) for i,(a,b) in enumerate(zip(W,W[1:]))}
new["dry trap"]=cyl((4612,1828,241),(4612,1704,237),50); new["backwater valve"]=cyl((4590,1672,235),(4520,1672,232.5),50); new["tee on D3"]=cyl((4340,1635,82),(4340,1635,128),50)
new["foamed boot"]=Pos(4857,2070,(925+290)/2)*Box(55,55,635)
for z,n in ((240,'lower'),(905,'upper')):
    f=240 if n=='lower' else 905; new[n+" tray"]=Pos(5008,1920,f+27.5)*Box(370,720,55)
new["lower unit"]=Pos(5054,1920,587.5)*Box(270,720,495); new["upper unit"]=Pos(5054,1920,1252.5)*Box(270,720,495)
for k,s in new.items():
    b=s.bounding_box()
    for n,t,o in parts:
        c=o.bounding_box()
        if min(b.max.X,c.max.X)<max(b.min.X,c.min.X)-12 or min(b.max.Y,c.max.Y)<max(b.min.Y,c.min.Y)-12 or min(b.max.Z,c.max.Z)<max(b.min.Z,c.min.Z)-12: continue
        d=s.distance_to(o)
        if d<12:
            x=s&o; v=0 if x is None else sum(i.volume for i in x.solids()) if hasattr(x,'solids') else 0; print(f"{k}: {n} {t} distance {d:.1f} overlap {v:.0f} mm3")
print("tried against", len(parts), "pieces")
