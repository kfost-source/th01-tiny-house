# SPDX-License-Identifier: GPL-3.0-or-later
import json,numpy as np,sys
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from comp import load,comps
D=sys.argv[1] if len(sys.argv)>1 else 'raw'
rng=np.random.default_rng(1);P=[];C=[];info=[];off=0
for k in (['house','pane'] if D=='raw' else ['house','door1','door2','pane','glass2']):
    p,v,I,pos=load(k,D);lab=(np.load(f'{D}/{k}.lab.npy') if D=='raw' else comps(pos,I))[I[:,0]]
    t=pos[I];a=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2
    n=np.maximum(1,np.ceil(a/ (0.012**2))).astype(int);n=np.minimum(n,60000);f=np.repeat(np.arange(len(t)),n)
    u=rng.random((len(f),2));s=u.sum(1)>1;u[s]=1-u[s];q=t[f,0]+u[:,:1]*(t[f,1]-t[f,0])+u[:,1:]*(t[f,2]-t[f,0])
    # edges + vertices
    e=np.concatenate([t.reshape(-1,3)]+[t[:,i]+(t[:,(i+1)%3]-t[:,i])*w for i in range(3) for w in (.25,.5,.75)]);el=np.concatenate([np.repeat(lab,3)]+[lab]*9)
    P+= [q,e];C+=[lab[f]+off,el+off];
    for u_ in np.unique(lab):
        m=lab==u_;x=t[m].reshape(-1,3);i0=I[m][0,0];info.append((int(u_)+off,k,x.min(0),x.max(0),v[i0,16:19].tolist() if k=='house' else [],int(m.sum())))
    off+=10**7
P=np.concatenate(P);C=np.concatenate(C);ids,ci=np.unique(C,return_inverse=True)
G=np.round(P/0.004).astype(np.int64);key=np.unique(np.column_stack([G,ci]),axis=0);P=key[:,:3]*.004;ci=key[:,3];print(len(P),len(ids))
T=cKDTree(P);pr=T.query_pairs(0.0145,output_type='ndarray');x=ci[pr];x=x[x[:,0]!=x[:,1]];x=np.unique(np.sort(x,1),axis=0)
g=coo_matrix((np.ones(len(x)),(x[:,0],x[:,1])),shape=(len(ids),)*2);nc,l=connected_components(g,False);sz=np.bincount(l);main=sz.argmax();print('groups',nc,'main',sz[main])
D2={i[0]:i for i in info}
for c in np.argsort(-sz):
    if c==main:continue
    m=[D2[ids[j]] for j in np.where(l==c)[0]];lo=np.min([i[2] for i in m],0).round(3);hi=np.max([i[3] for i in m],0).round(3);d=T.query(P[np.isin(ci,np.where(l==c)[0])][::3],k=1)[0]
    A=np.isin(ci,np.where(l==c)[0]);dd=cKDTree(P[~A]).query(P[A])[0].min()
    print(f"{len(m):3d} gap {dd*1000:4.0f} mm  lo {lo.tolist()} hi {hi.tolist()} col {m[0][4]} tris {sum(i[5] for i in m)} ids {[i[0] for i in m][:6]}")
