# SPDX-License-Identifier: GPL-3.0-or-later
"""Tries trays, units, boot and pipe of reports/gate-3/meltwater.md and tray-fit.md with shell's uprights, arms and posts against the house drawing (draft 11), then against each other: prints everything nearer than 12 mm to the house and 4 to each other. Needs build123d; about 2 minutes. Expected in the house: only the hole in the cupboard's end board and the tee on the sink's drain."""
import importlib, itertools, sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[2] / "cad/route")]
import spec
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tray_fit as TF
from build123d import *
P=spec.load(); parts=[]
for n in "kitchen ceiling_water outside door_steps fixtures openings".split():
    M=importlib.import_module('models.'+n).model(P)
    for q in M.parts:
        for a in q.states.get('home',q.at):
            if a is not None and not any(k in q.number for k in ('HPM-41','XX')): parts.append((q.number[5:],q.description[:60],q.shape.moved(a)))
def cyl(a,b,d):
    v=Vector(*b)-Vector(*a); return Plane(origin=a,z_dir=v)*Cylinder(d/2,v.length,align=(Align.CENTER,Align.CENTER,Align.MIN))
W=[(4823,1851,250),(4676,1851,245),(4612,1851,242),(4612,1672,236),(4425,1672,229),(4425,1645,150),(4362,1636,112)]
new={f"pipe {i}":cyl(a,b,32) for i,(a,b) in enumerate(zip(W,W[1:]))}
new["dry trap"]=cyl((4612,1828,241),(4612,1704,237),50); new["backwater valve"]=cyl((4590,1672,235),(4520,1672,232.5),50); new["tee on D3"]=cyl((4340,1635,82),(4340,1635,128),50)
new["boot, foamed"]=Pos(4857,2070,(885+325)/2)*Box(55,55,560); new["boot, bare end"]=cyl((4857,2070,325),(4857,2070,298),32)
def block(a,b,c,d,e,f): return Pos((a+b)/2,(c+d)/2,(e+f)/2)*Box(b-a,d-c,f-e)
def tray(w,up):
    a,b,c,d=TF.TONGUE[w]; X,Y=TF.OUT["x"],TF.OUT["y"]; t=lambda x: Pos(0,0,x)      # outer shell with the slanting rim, hollow above the floor, collars standing in it
    side=[(Y[0],-20),(Y[1],-20),(Y[1],TF.RIM[0]-260),(Y[0],TF.RIM[1]-260)]
    def body(x0,x1,y0,y1): return extrude(Plane.YZ.offset(x0)*make_face(Polyline(*side,close=True)),x1-x0)&block(x0,x1,y0,y1,-99,99)
    s=body(*X,*Y)+body(a,b+1,c,d); i=TF.SIDE; s-=block(X[0]+i,X[1]-i,Y[0]+i,Y[1]-i,8,99); s-=block(a+i,X[0]+i+1,c+i,d-i,8,99)
    for x,y in TF.COLLAR["at"]: s+=cyl((x,y,0),(x,y,57),TF.COLLAR["d"]); s-=cyl((x,y,-30),(x,y,60),TF.COLLAR["d"]-1.2)
    return Pos(0,0,260+up)*s
new["lower tray"]=tray("lower",0); new["upper tray"]=tray("upper",TF.UP)-cyl((4857,2070,880),(4857,2070,940),32)
new["sump"]=block(4833,4865,1831,1871,212,240)
F=4815.2
for n,y in (("door",1671),("corner",2125)):
    new["upright "+n]=block(F,F+40,y-20,y+20,35,905)
    for u,z in (("lower",240),("upper",905)):
        new[f"{u} arm {n}"]=block(F+40,F+375,y-20,y+20,z-40,z); p=[(F+20-7.8,z-115+6.2),(F+20+7.8,z-115-6.2),(F+95+7.8,z-20-6.2),(F+95-7.8,z-20+6.2)]; strut=Plane.XZ.offset(-y)*make_face(Polyline(*p,close=True)); new[f"{u} strut {n}"]=extrude(strut,10,both=True)
    for z in (60,480,760): new[f"bolt {n} {z}"]=cyl((F+40,y,z),(F+49,y,z),20); new[f"tool {n} {z}"]=cyl((F+49,y,z),(F+95,y,z),19)
for u,z in (("lower",240),("upper",905)):
    for x,y in TF.COLLAR["at"]:
        new[f"{u} post {x} {y}"]=cyl((x,y,z-40),(x,y,z+90),20)+cyl((x,y,z),(x,y,z+3),25); D=(0,1,0) if y<2000 else (1,0,0); at=lambda t: tuple(i+t*j for i,j in zip((x,y,z-30),D)); new[f"{u} pin {x} {y}"]=cyl(at(-28),at(-20),15)+cyl(at(20),at(28),15); new[f"{u} spanner {x} {y}"]=cyl(at(-50),at(-28),19)+cyl(at(28),at(50),19)          # shell's cross bolt M8
        if y>2000: new[f"{u} stub {x}"]=block(x-20,x+20,2145,2190,z-40,z)
    new[u+" unit"]=block(4919,5189,1560,2280,z+100,z+595)
for k,(n,p) in enumerate(TF.ROUTES.items()):
    for m,(a,b) in enumerate(zip(p[1:],p[2:])):
        for q,(g,(d,_)) in zip((-14,14),TF.PIPE.items()):
            v=(0,0,q) if abs(b[1]-a[1])>abs(b[2]-a[2]) and m<len(p)-4 else (0,q,0) if m<len(p)-3 else (0,0,q); new[f"{n} {g} part {m}"]=cyl(tuple(i+j for i,j in zip(a,v)),tuple(i+j for i,j in zip(b,v)),d+2*TF.WRAP)
new["valves, upper"]=block(4950,5180,2280,2345,1065,1235); new["valves, lower"]=block(4950,5180,2280,2345,400,570)
for k,s in new.items():
    b=s.bounding_box()
    for n,t,o in parts:
        c=o.bounding_box()
        if min(b.max.X,c.max.X)<max(b.min.X,c.min.X)-12 or min(b.max.Y,c.max.Y)<max(b.min.Y,c.min.Y)-12 or min(b.max.Z,c.max.Z)<max(b.min.Z,c.min.Z)-12: continue
        d=s.distance_to(o)
        if d<12:
            x=s&o; v=0 if x is None else sum(i.volume for i in x.solids()) if hasattr(x,'solids') else 0; print(f"{k}: {n} {t} distance {d:.1f} overlap {v:.0f} mm3")
print("tried against", len(parts), "pieces")

for (a,s),(b,t) in itertools.combinations(new.items(),2):
    if all(k.startswith(("pipe","dry","back","tee")) for k in (a,b)) or a.split()[0]==b.split()[0] in ("garden","rooms") or {"stub","post"}<={*a.split(),*b.split()} or {"post","arm"}<={*a.split(),*b.split()} or {"strut","arm"}<={*a.split(),*b.split()} or {"tool","bolt"}<={*a.split(),*b.split()} or {"strut","upright"}<={*a.split(),*b.split()} or {"pin","spanner"}<={*a.split(),*b.split()} or {"pin","arm"}<={*a.split(),*b.split()} or {"pin","stub"}<={*a.split(),*b.split()} or {"spanner"}<={*a.split()}|{*b.split()} and "unit" in a.split()+b.split(): continue          # one line of pipe, or welded together
    p,q=s.bounding_box(),t.bounding_box()
    if any(getattr(p.max,i)<getattr(q.min,i)-4 or getattr(q.max,i)<getattr(p.min,i)-4 for i in "XYZ"): continue
    d=s.distance_to(t)
    if d<4:
        x=s&t; v=0 if x is None else sum(i.volume for i in x.solids()) if hasattr(x,"solids") else sum(i.volume for i in x) if x else 0
        if v>1 or d>.01: print(f"among the new parts: {a} and {b}: distance {d:.1f} overlap {v:.0f} mm3")
