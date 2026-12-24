# SPDX-License-Identifier: GPL-3.0-or-later
"""Does a heavier shell change the result? Baseline and 0.3 m longer tongue. Columns end with the swing left at 105 and 88 km/h."""
import run_all as R, linear as L
from loads import *
A="A travel water, cargo in place"; U="U1 10% of the cargo moved to the rear wall"
st=dict(steer=I["disturbances"]["steer"]); ka=R.T["aero_x"]; js=[]; info=[]
for shell in (930,986,1110):
    P["mass_budget"]["shell"]["value"]=shell; cs=cases()
    for d in (0,.3):
        fr=I["layout"]["chassis"][0]; mv=lambda it:[(m+10*d/.3,x+d/2,z,l+d) if (x,l)==(fr[1],fr[3]) else (m,x if x=="axle" else x+d,z,l) for m,x,z,l in it]
        ax=axle_for(mv(cs[A]),.118); R.T["aero_x"]=ka+d
        for k in (A,U):
            t=props(mv(cs[k]),ax); g=L.rig(t,ax); info.append((shell,d,k[:2],ax,t))
            js+=[R.job(f"{shell}|{d}|{k[:2]}|{s}",g,t,u,**st) for s,u in (("105",R.V),("88",R.SLOW))]
o=R.chrono(js)
for s,d,k,ax,t in info: print(s,d,k,f"axle {ax:.3f} m {t['m']:.0f} tongue {t['tongue']*2.20462:.0f} lb {t['frac']:.2%} left",*[f"{R.decay(o[f'{s}|{d}|{k}|{v}'],3.5)['left']:.1%}" for v in ("105","88")])
