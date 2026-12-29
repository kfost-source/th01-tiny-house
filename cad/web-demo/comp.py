# SPDX-License-Identifier: GPL-3.0-or-later
import json,numpy as np,sys
def load(k,d='raw'):
    H=json.load(open(d+'/H.json'));p=H['parts'][k];v=np.fromfile(f'{d}/{k}.v',np.uint8).reshape(-1,p['stride']);i=np.fromfile(f'{d}/{k}.i',np.uint32)
    pos=np.frombuffer(v.tobytes(),np.uint16).reshape(len(v),-1)[:,:3]/65535*p['size']+np.array(p['lo']);return p,v,i.reshape(-1,3),pos
def comps(pos,I):
    q=np.unique(np.round(pos*5000).astype(int),axis=0,return_inverse=True)[1].ravel();par=np.arange(q.max()+1)
    T=q[I]
    while True:
        m=par[T].min(1);new=par.copy()
        for c in range(3): np.minimum.at(new,par[T[:,c]],m)
        while True:
            n2=new[new]
            if (n2==new).all():break
            new=n2
        if (new==par).all():break
        par=new
    return par[q]
if __name__=='__main__':
    for k in ['house','pane','plant']:
        p,v,I,pos=load(k);c=comps(pos,I);lab=c[I[:,0]];np.save(f'raw/{k}.lab.npy',c)
        L=[]
        for u in np.unique(lab):
            t=I[lab==u];P=pos[t.ravel()];col=v[t[0,0]]
            L.append((int(u),*P.min(0).round(3).tolist(),*P.max(0).round(3).tolist(),len(t),*(col[16:24].tolist() if k=='house' else [])))
        json.dump(L,open(f'raw/{k}.comps.json','w'));print(k,len(L))
