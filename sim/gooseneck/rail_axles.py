# SPDX-License-Identifier: GPL-3.0-or-later
"""Wear of the rail beside the axles in the plate model: largest principal stress at 1 g, N/mm2, between x 4500 and 7200, against the limits for 80,000 km. SIMULATED.
Run with the toolset loaded and ccx on the path, from the repository:  python sim/gooseneck/rail_axles.py     prints what rail_axles.txt holds"""
import neck_frame as N, savings as V, rail_local as R

V.setup(); print("limits",{k:v/V.RIDE for k,v in R.LIM.items()})
for how in (dict(joint="hinged"),dict(),dict(shell=False)):
    f=R.frame("one g",share=V.SHARES[1],**how); hx=min(float(p[0]) for k,p,*_ in R.loads(f,1) if k=="hanger")
    for s in (-1,1):
        for fl in ((True,False) if s>0 else (True,)):
            r=R.solve(f,s,12 if s>0 and fl else 20,floor=fl,over=(V.WEB[1][0],(hx-440,hx+280),*V.WEB[1][2:]),ribs=[N.Q["rail"]["x"][0]-10],**V.WEB[0])
            print(how,s,"glued" if fl else "loose",{p:R.worst(r,[p],(4500,7200),"pr") for p in ("TOP","BOT","WEB","WEBP")},flush=True)
