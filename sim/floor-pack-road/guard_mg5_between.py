# SPDX-License-Identifier: GPL-3.0-or-later
"""Extra to guard_mg5_run.py: the largest mesh the solver here can take, stone at the slot's edge."""
import sys,os,subprocess,tempfile,time; sys.path.insert(0,'sim/floor-pack-road')
import guard_mg5_run as G; from guard import solver
from guard_mg5 import V5
from pathlib import Path
P="stone 30 mm at a slot's edge"; say=lambda *a: print(*a,flush=True); ok=None
for size,k,lay in ((1.9,2,3),(2.2,1,3),(1.9,1,3),(1.7,1,2),(1.7,2,3),(1.7,2,2),(1.2,3,2)):
    n=f"extra cells {size} least {k} layers {lay}"; G.MESH.clear(); G.MESH[n]=(size,k,lay); G.R.MORE["top 3 mm"]=(V5,G.group(V5,[P])); c=f"{P}, {n}"
    t,m,_,_=G.build("top 3 mm",c,*G.R.start("top 3 mm",c)[:2])
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        Path(d,"g.inp").write_text(t,encoding="ascii"); o=open(Path(d,"o"),"w"); p=subprocess.Popen([solver(),"g"],cwd=d,stdout=o,stderr=o,env={**os.environ,"OMP_NUM_THREADS":"4"}); a=time.time()
        while p.poll() is None and time.time()-a<60: time.sleep(.5)
        r=p.poll(); p.kill(); p.wait(); o.close()
    say(n,len(m["at"]),"nodes:","runs" if r is None else hex(r&0xffffffff),f"{time.time()-a:.0f} s")
    if r is None:
        try: say(G.run("top 3 mm",c,threads=8)[0])
        except Exception as e: say("NO RESULT",str(e)[-200:])
