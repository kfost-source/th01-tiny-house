# SPDX-License-Identifier: GPL-3.0-or-later
"""Front door corner and hood opening of shell version 1 once more, same house and same loads, after the thin strips of cells were taken out of the mesh (results-doors.txt and results-hood-opening.txt still hold the false 1.14 and 1.52). 3 g on the road, SIMULATED, 100 mm mesh.
Run: python sim/deck-shell/version1_again.py"""
import shell_house as H

H.use("short"); O,P=H.C["openings"],H.C["patches"]
def run(tag,x,hood=None,add=2.,corners=("rear top",),size=400.,**kw):
    O["door"]=["far",x,x+906,0,2050]; O.pop("hood",None); P["door"]=list(corners); P.pop("hood",None)
    if hood: O["hood"]=["far",360,860,*hood]; P["hood"]=["rear top"]
    R,_=H.study(100,tag,which=("3 g on the road",),say=lambda *a:None,slots=True,**H.lean(add,size))
    print(tag,"; ".join(f"{a} {b} {v[0]:.2f} {v[2]}" for (a,b),v in sorted(((k,v) for k,v in R.items() if k[0].startswith("far")),key=lambda q:q[1][0])[:3]),"| all:","; ".join(f"{a} {b} {v[0]:.2f}" for (a,b),v in sorted(R.items(),key=lambda q:q[1][0])[:5]),flush=True)
run("door hole from 889",889); run("door hole from 1,040, corner 400 x 400, 2 mm",1040); run("the same with the hood opening",1040,(1600,1900)); run("hood opening, three corners 600 x 600, 4 mm",1040,(1600,1900),4.,("front top","rear top"),600.); run("no hood opening, door corner 600 x 600, 2 mm",1040,None,2.,("rear top",),600.)
