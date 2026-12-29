# SPDX-License-Identifier: GPL-3.0-or-later
"""Where a person can stand and walk: heights on a 5 cm grid, found by walking outward from the rear steps' foot."""
import numpy as np,collections
from scipy.ndimage import binary_dilation
C=.05;X0,Y0,Z0=-5.0,-3.2,-.1;NX,NY,NZ=300,128,74
T=np.concatenate([np.load(f'new/{k}.pos.npy') for k in ('house','pane')]+[np.load('truck/all.npy')]);c_=(T.min(1),T.max(1));skip=np.zeros(len(T),bool)
for l,h in (([4.10,-.21,.83],[4.63,.22,1.62]),([3.67,-.19,.83],[4.06,.20,1.32]),([3.94,.24,.83],[4.33,.63,1.32])): skip|=(c_[0]>=l).all(1)&(c_[1]<=h).all(1)      # table and stools: the aisle is as wide as they are, a visitor steps past
T=T[~skip];print('table and stools',skip.sum());rng=np.random.default_rng(0)
a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2;n=np.ceil(a/.0004).astype(int)+1;f=np.repeat(np.arange(len(T)),n);u=rng.random((len(f),2));s=u.sum(1)>1;u[s]=1-u[s];t=T[f];P=t[:,0]+u[:,:1]*(t[:,1]-t[:,0])+u[:,1:]*(t[:,2]-t[:,0])
P=np.concatenate([P]+[T[:,i]*(1-w)+T[:,(i+1)%3]*w for i in range(3) for w in (0,.5)])
g=np.floor((P-[X0,Y0,Z0])/C).astype(int);ok=((g>=0)&(g<[NX,NY,NZ])).all(1);g,P=g[ok],P[ok]
occ=np.zeros((NX,NY,NZ),bool);occ[tuple(g.T)]=True;top=np.full((NX,NY,NZ),-9.);np.maximum.at(top,tuple(g.T),P[:,2])
r=int(np.ceil(.13/C));yy,xx=np.mgrid[-r:r+1,-r:r+1];disk=(xx**2+yy**2)<=(.13/C)**2;body=np.stack([binary_dilation(occ[...,k],disk) for k in range(NZ)],2);foot=np.stack([binary_dilation(occ[...,k],np.ones((3,3),bool)) for k in range(NZ)],2)
zi=lambda z:int(np.floor((z-Z0)/C))
def stand(i,j,h):
    """best floor near height h, and the free height over it"""
    b=None
    for k in range(min(NZ-1,zi(h+.30)),max(0,zi(h-.34))-1,-1):
        if foot[i,j,k]:
            w=top[max(0,i-1):i+2,max(0,j-1):j+2,k].max()
            if w<=h+.30: b=w;break
    if b is None or b<.05:
        b=0. if h<.34 else None
        if b is None: return None
    lo,hi=zi(b+.36),zi(b+.80)
    if body[i,j,lo:hi].any(): return None
    q=np.where(foot[i,j,hi:])[0];room=(q[0]+hi)*C+Z0-b if len(q) else 9.
    return (b,room) if room>.95 else None
start=(int((9.2-X0)/C),int((0-Y0)/C));seen={};Q=collections.deque([(start,0.)]);seen[(start,0)]=(0.,9.)
while Q:
    (i,j),h=Q.popleft()
    for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
        q=(i+di,j+dj)
        if not(0<=q[0]<NX and 0<=q[1]<NY): continue
        s=stand(*q,h)
        if s is None: continue
        k=(q,0 if s[0]<.05 else 1)
        if k in seen: continue
        seen[k]=s;Q.append((q,s[0]))
low=np.zeros((NX,NY),np.uint8);hi=np.zeros((NX,NY),np.uint8);rm=np.zeros((NX,NY),np.uint8)
for ((i,j),l),(h,room) in seen.items():
    if l==0: low[i,j]=min(255,int(room*50))
    else: hi[i,j]=int(round(h*100));rm[i,j]=min(255,int(room*50))
hi[int((7.42-X0)/C):,:int((-.42-Y0)/C)]=0;hi[:int((.62-X0)/C)]=0
print('ground cells',(low>0).sum(),'raised',(hi>0).sum());np.stack([low,hi,rm]).tofile('new/walk.bin');np.save('new/walk.npy',np.stack([low,hi,rm]))
from PIL import Image
im=np.zeros((NY,NX,3),np.uint8);im[...,1]=(low.T>0)*70;im[...,0]=hi.T;im[...,2]=(hi.T>0)*(rm.T/2);Image.fromarray(im[::-1]).resize((NX*7,NY*7),0).save('walk.png')
