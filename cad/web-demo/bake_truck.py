# SPDX-License-Identifier: GPL-3.0-or-later
"""Truck for the page: reads the light glTF file, bakes sun, sky and bounce into its points and its shadow into the ground picture. Writes truck/*.v .i and data/ground-near*.webp. The ground pictures are read from git (commit e9428b5), so a second run starts clean."""
import json,struct,sys,io,subprocess,numpy as np
from multiprocessing import Pool
from PIL import Image
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates,gaussian_filter
from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
SITE='site/th01-demo/data/';MID=np.array([3.7,.2]);SUN=np.array([.42,-.72,.50]);SUN/=np.linalg.norm(SUN)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
# ---- truck
b=open('truck.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];g=json.loads(b[20:20+n]);B=b[28+n:]
CT={5122:'<i2',5120:'i1',5123:'<u2',5125:'<u4'}
def acc(i):
    a=g['accessors'][i];w=g['bufferViews'][a['bufferView']];t=np.dtype(CT[a['componentType']]);k={'SCALAR':1,'VEC3':3}[a['type']];s=w.get('byteStride',k*t.itemsize);r=np.frombuffer(B,np.uint8,w['byteLength'],w.get('byteOffset',0)).reshape(-1,s)[:a['count'],:k*t.itemsize];r=np.frombuffer(r.tobytes(),t).reshape(-1,k)
    return r/{'<i2':32767,'i1':127}.get(CT[a['componentType']]) if a.get('normalized') else r
V,N,F,M,top=[],[],[],[],0
def walk(i,R,t):
    global top
    q=g['nodes'][i];s=np.array(q.get('scale',[1]*3));x,y,z,w=q.get('rotation',[0,0,0,1]);r=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    t=R @ np.array(q.get('translation',[0]*3))+t;R=R@r
    if 'mesh' in q:
        for p in g['meshes'][q['mesh']]['primitives']:
            v=acc(p['attributes']['POSITION'])*s@R.T+t;nn=acc(p['attributes']['NORMAL'])@R.T;f=acc(p['indices']).reshape(-1,3).astype(int);V.append(v);N.append(nn);F.append(f+top);M.append(np.full(len(v),p['material']));top+=len(v)
    for c in q.get('children',[]): walk(c,R,t)
walk(g['scenes'][0]['nodes'][0],np.eye(3),np.zeros(3));ax=lambda a:np.c_[a[:,0],-a[:,2],a[:,1]]
V,N,F,M=ax(np.vstack(V)),ax(np.vstack(N)),np.vstack(F),np.concatenate(M);N/=np.linalg.norm(N,axis=1)[:,None]
mt=g['materials'];nm=[m['name'][6:] for m in mt];pb=[m['pbrMetallicRoughness'] for m in mt];see=np.array([m.get('alphaMode')=='BLEND' for m in mt]);col=np.array([p['baseColorFactor'][:3] for p in pb]);rough=np.array([p['roughnessFactor'] for p in pb]);metal=np.array([p['metallicFactor'] for p in pb]);GLOW={'lampwhite':.07,'led':.07,'lampred':.10};glow=np.array([GLOW.get(q,0) for q in nm])
print('truck',V.min(0).round(3),V.max(0).round(3),len(V),len(F))
rough[nm.index('gloss')]=.55;rough[nm.index('paint')]=.17                         # a narrower glint on the hood
# the light file leaves out the inner walls of the wheel wells and what stands behind the rims: plain dark sheets
def sheet(v,n_,f):
    global V,N,F,M
    F=np.r_[F,np.array(f)+len(V)];V=np.r_[V,v];N=np.r_[N,np.tile(np.array(n_,float),(len(v),1))];M=np.r_[M,np.full(len(v),nm.index('black'))]
for x_ in (.05,-3.399):
    for s_ in (1,-1):
        X,Z=np.meshgrid(np.linspace(x_-.60,x_+.60,13),np.linspace(.27,.93,8));q=np.c_[X.ravel(),np.full(X.size,.652*s_),Z.ravel()];i=np.arange(X.size).reshape(X.shape);a_,b_,c_,d_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();sheet(q,(0,s_,0),np.r_[np.c_[a_,b_,c_],np.c_[a_,c_,d_]][:,::-s_])
        t_=np.linspace(0,2*np.pi,33)[:-1];q=np.r_[[[x_,.728*s_,.432]],np.c_[x_+.27*np.cos(t_),np.full(32,.728*s_),.432+.27*np.sin(t_)]];sheet(q,(0,s_,0),np.array([(0,1+k,1+(k+1)%32) for k in range(32)])[:,::-s_])
gl=see[M[F[:,0]]];glass=[(V[f0:=np.unique(F[gl&(M[F[:,0]]==k)])],N[f0],np.searchsorted(f0,F[gl&(M[F[:,0]]==k)]),k) for k in np.where(see)[0]]
F=F[~gl];OV,OF=V.copy(),F.copy()                     # the solid truck as it blocks light
# ---- house and its light
p=json.load(open('new/H.json'))['parts']['house'];hv=np.fromfile('new/house.v',np.uint8).reshape(-1,28);hI=np.fromfile('new/house.i',np.uint32).reshape(-1,3).astype(int);u=np.frombuffer(hv.tobytes(),np.uint16).reshape(len(hv),-1);HV=u[:,:3]/65535*p['size']+np.array(p['lo'])
im=lin(np.asarray(Image.open(SITE+'light.webp').convert('RGB'))/255.);h_,w_=im.shape[:2];px=im[np.clip(((1-u[:,7]/65535)*h_).astype(int),0,h_-1),np.clip((u[:,6]/65535*w_).astype(int),0,w_-1)];a=hv[:,27:28]/255.;HE=px*(1-a)+(hv[:,24:27]/255.)**2*a;HR=((hv[:,16:19]/255.)**2*HE)[hI].mean(1)     # light leaving every house triangle
def scene(v,f):
    s=rs.EmbreeScene();TriangleMesh(s,v[f].astype(np.float32).reshape(-1,3),np.arange(len(f)*3,dtype=np.int32).reshape(-1,3));return s
ALLV=np.vstack([HV,OV]);ALLF=np.vstack([hI,OF+len(HV)]);nh=len(hI)
TN=np.cross(ALLV[ALLF[:,1]]-ALLV[ALLF[:,0]],ALLV[ALLF[:,2]]-ALLV[ALLF[:,0]])
SC={'house':scene(HV,hI),'both':scene(ALLV,ALLF)}
def fib(n): i=np.arange(n)+.5;r=np.sqrt(i/n);t=i*np.pi*(3-5**.5);return np.c_[r*np.cos(t),r*np.sin(t),np.sqrt(1-i/n)]
J=[(SUN+.012*np.array(d)) for d in ((0,0,0),(1,.6,0),(-1,-.6,.5),(.4,-.5,-1))];J=[j/np.linalg.norm(j) for j in J]
def sunpart(a):
    k,P,Nn=a;P=P+Nn*.003;r=np.zeros(len(P))
    for j in J: r+=SC[k].run(P.astype(np.float32),np.tile(j,(len(P),1)).astype(np.float32),query='OCCLUDED')<0 if False else SC[k].run(P.astype(np.float32),np.tile(j,(len(P),1)).astype(np.float32))<0
    return r/len(J)
def par(fn,k,P,Nn,*x,n=16): return POOL.map(fn,[(k,P[i],Nn[i],*x) for i in np.array_split(np.arange(len(P)),n) if len(i)])
sun=lambda k,P,Nn:np.concatenate(par(sunpart,k,P,Nn))
def hemi(a):
    """sky seen, light bounced, share of backs seen"""
    k,P,Nn,nr=a;D=fib(nr);h=np.where(np.abs(Nn[:,2:])<.9,[[0,0,1.]],[[1.,0,0]]);U=np.cross(Nn,h);U/=np.linalg.norm(U,axis=1)[:,None];W=np.cross(Nn,U);O=P+Nn*.003;sky=np.zeros(len(P));bn=np.zeros((len(P),3));bk=np.zeros(len(P))
    for d in D:
        r=(U*d[0]+W*d[1]+Nn*d[2]);q=SC[k].run(O.astype(np.float32),r.astype(np.float32),output=True);i=q['primID'];hit=i>=0;up=~hit&(r[:,2]>0);sky+=up;dn=~hit&~up
        if hit.any():
            bn[hit]+=RAD[i[hit]]
            if k=='both': bk[hit]+=((TN[i[hit]]*r[hit]).sum(1)>0)&(i[hit]>=nh)
        if dn.any(): t=O[dn,2]/np.maximum(-r[dn,2],1e-3);bn[dn]+=GALB*gsamp(O[dn,:2]+r[dn,:2]*np.minimum(t,30)[:,None])
    return np.c_[sky/nr,bn/nr,bk/nr]
G0=lin(np.asarray(Image.open(io.BytesIO(subprocess.check_output(['git','-C',SITE,'show','e9428b5:th01-demo/data/ground-near.webp']))).convert('RGB'))/255.);S=G0.shape[0];GALB=np.array([.21,.20,.15])
def gsamp(q,img=None): i=G0 if img is None else img;x=((q-MID)/36+.5)*S-.5;r=np.clip((S-1-x[:,1]).round().astype(int),0,S-1);c=np.clip(x[:,0].round().astype(int),0,S-1);return i[r,c]
def pix(r,c): return np.c_[((c+.5)/S-.5)*36+MID[0],((S-1-r+.5)/S-.5)*36+MID[1]]
RAD=np.vstack([HR,np.zeros((len(OF),3))]);RAD[nh:]=col[M[OF[:,0]]]*(1-metal[M[OF[:,0]]])[:,None]*.12
if __name__=='__main__':
    POOL=Pool(4)
    # ---- how strong sun and sky are: read from the ground picture round the house
    rng=np.random.default_rng(1);q=pix(rng.integers(0,S,60000),rng.integers(0,S,60000));q=q[(abs(q[:,0]-3)<5)&(abs(q[:,1]-1)<5)][:6000];P=np.c_[q,np.full(len(q),.03)];Z=np.tile([0,0,1.],(len(q),1));v=sun('house',P,Z);h=np.concatenate(par(hemi,'house',P,Z,64));y=gsamp(q)-h[:,1:4];ok=(v==0)|(v==1);A=np.c_[v,h[:,0]][ok];X,*_=np.linalg.lstsq(A,y[ok],rcond=None);Sg,K=X;print('sun',Sg.round(3),'sky',K.round(3),'miss',np.abs(A@X-y[ok]).mean(0).round(4),'open',np.median(gsamp(q)[v==1],0).round(3))
    # ---- split long edges, then the ones a shadow's edge crosses
    def split(V,N,M,F,mark):
        e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1);u,inv=np.unique(e,axis=0,return_inverse=True);inv=inv.ravel();m=mark(u)
        key=np.unique(np.round((V[u[:,0]]+V[u[:,1]])*5e3).astype(int),axis=0,return_inverse=True)[1].ravel();any_=np.zeros(key.max()+1,bool);np.logical_or.at(any_,key,m);m=any_[key]&(np.linalg.norm(V[u[:,0]]-V[u[:,1]],axis=1)>.012)
        if not m.any(): return V,N,M,F,0
        id_=np.full(len(u),-1);id_[m]=len(V)+np.arange(m.sum());a,b_=u[m].T;nn=N[a]+N[b_];nn/=np.linalg.norm(nn,axis=1)[:,None]
        V,N,M=np.r_[V,(V[a]+V[b_])/2],np.r_[N,nn],np.r_[M,M[a]];k=len(F);E=id_[np.c_[inv[:k],inv[k:2*k],inv[2*k:]]];c=(E>=0).sum(1);out=[F[c==0]]
        for r in range(3):
            f=np.roll(F,-r,1);x=np.roll(E,-r,1);s=(c==1)&(x[:,0]>=0);f1,x1=f[s],x[s];out+=[np.c_[f1[:,0],x1[:,0],f1[:,2]],np.c_[x1[:,0],f1[:,1],f1[:,2]]]
            s=(c==2)&(x[:,2]<0);f1,x1=f[s],x[s];out+=[np.c_[x1[:,0],f1[:,1],x1[:,1]],np.c_[f1[:,0],x1[:,0],x1[:,1]],np.c_[f1[:,0],x1[:,1],f1[:,2]]]
        f1,x1=F[c==3],E[c==3];out+=[np.c_[f1[:,0],x1[:,0],x1[:,2]],np.c_[x1[:,0],f1[:,1],x1[:,1]],np.c_[x1[:,2],x1[:,1],f1[:,2]],x1];return V,N,M,np.vstack(out),int(m.sum())
    used=np.unique(F);F=np.searchsorted(used,F);V,N,M=V[used],N[used],M[used];outer=np.isin(np.array(nm)[M],['paint','plastic','gloss','hitch','lampwhite','silver'])
    for lim in (.4,.2,.12): V,N,M,F,c=split(V,N,M,F,lambda u:(np.linalg.norm(V[u[:,0]]-V[u[:,1]],axis=1)>lim)&np.isin(np.array(nm)[M[u[:,0]]],['paint','plastic','hitch','gloss']))
    print('after long edges',len(V),len(F))
    for lim in (.05,.03,.018,.012):
        fac=(N@SUN)>.05;s=np.zeros(len(V));s[fac]=sun('both',V[fac],N[fac]);s*=np.clip(N@SUN,0,1);L=lambda u:np.linalg.norm(V[u[:,0]]-V[u[:,1]],axis=1);big=np.isin(np.array(nm)[M],['paint','hitch','lampwhite'])
        V,N,M,F,c=split(V,N,M,F,lambda u:(abs(s[u[:,0]]-s[u[:,1]])>.12)&(L(u)>lim)&big[u[:,0]]);print('shadow edges',lim,c,len(V))
    # ---- light on the truck
    POOL.close()
    def light(nr):
        s=np.zeros(len(V));fac=(N@SUN)>0;s[fac]=sun('both',V[fac],N[fac]);h=np.concatenate(par(hemi,'both',V,N,nr));e=h[:,:1]*K+h[:,1:4];big=np.where(np.isin(np.array(nm)[M],['paint','plastic']))[0];ok=big[h[big,4]<.3];o=cKDTree(np.c_[V[ok],N[ok]*.25]).query(np.c_[V[big],N[big]*.25],k=32,distance_upper_bound=.35);j=np.where(np.isfinite(o[0]),ok[np.minimum(o[1],len(ok)-1)],big[:,None])
        e[big]=np.maximum(e[big],.72*np.median(e[j],1));h[big,4]*=0        # a gap or a part that lies on the panel would smudge the paint: lift those points to their neighbors
        return e+s[:,None]*np.clip(N@SUN,0,1)[:,None]*Sg/SUN[2],h[:,4]
    def fill(e,bk):
        for m in np.unique(M):
            i=np.where(M==m)[0];ok=bk[i]<.3
            if ok.all() or not ok.any(): continue
            t=cKDTree(np.c_[V[i[ok]],N[i[ok]]*.05]);bad=i[~ok];e[bad]=e[i[ok][t.query(np.c_[V[bad],N[bad]*.05])[1]]]
        return e
    POOL=Pool(4);e,bk=light(48);print('buried points',round(float((bk>=.3).mean()),3));e=fill(e,bk);POOL.close()
    t=cKDTree(V);RAD[nh:]=(col*(1-metal[:,None]*.6))[M[OF[:,0]]] if False else RAD[nh:]
    mid=OV[OF].mean(1);TNn=TN[nh:]/np.maximum(np.linalg.norm(TN[nh:],axis=1),1e-12)[:,None];t=cKDTree(np.c_[V,N*.05]);RAD[nh:]=col[g_:=np.array([0])[0]] if False else (col*(1-.6*metal[:,None]))[M[t.query(np.c_[mid,TNn*.05])[1]]]*e[t.query(np.c_[mid,TNn*.05])[1]]
    # ---- the ground under and beside it
    c0,c1=[int(((x-MID[0])/36+.5)*S) for x in (-10.5,6.5)];r0,r1=[int(S-((y_-MID[1])/36+.5)*S) for y_ in (7.5,-4.5)];R,C=np.mgrid[r0:r1,c0:c1];q=pix(R.ravel(),C.ravel());Z=np.tile([0,0,1.],(len(q),1));P=np.c_[q,np.full(len(q),.015)];POOL=Pool(4);v0=sun('house',P,Z).reshape(R.shape);v1=sun('both',P,Z).reshape(R.shape);st=4
    q2=pix(R[::st,::st].ravel()+1.5,C[::st,::st].ravel()+1.5);P2=np.c_[q2,np.full(len(q2),.015)];Z2=Z[:len(q2)];sh=R[::st,::st].shape;h0=np.concatenate(par(hemi,'house',P2,Z2,96));h1=np.concatenate(par(hemi,'both',P2,Z2,96));yy=(R-r0-1.5)/st;xx=(C-c0-1.5)/st;up=lambda a:map_coordinates(gaussian_filter(a.reshape(sh),.7),[yy,xx],order=1,mode='nearest')
    mk=lambda v,h:np.stack([gaussian_filter(v,.6)*Sg[i]+up(h[:,0])*K[i]+up(h[:,1+i]) for i in range(3)],2);E0,E1=mk(v0,h0),mk(v1,h1);ratio=np.clip((E1+.002)/(E0+.002),0,1);fe=np.minimum.reduce([(R-r0),(r1-1-R),(C-c0),(c1-1-C)]);w=np.clip(fe/40,0,1)[...,None];ratio=1-(1-ratio)*w;print('edge of patch, lowest ratio',ratio[fe==41].min().round(3))
    G=G0.copy();G[r0:r1,c0:c1]*=ratio;out=Image.fromarray((srgb(G)*255+.5).clip(0,255).astype(np.uint8));out.save('truck/ground-near.webp',quality=88,method=6);out.resize((1024,1024),Image.BOX).save('truck/ground-near-s.webp',quality=86,method=6);G0[:]=G
    POOL.close();POOL=Pool(4);e,bk=light(160);e=fill(e,bk);print('light on paint',np.percentile(e[M==nm.index('paint')].mean(1),[2,25,50,75,98]).round(3),'top',e.max().round(2))
    # ---- write in the page's own form
    H={'about':"Concept truck for a future vehicle rated for this load, on our own gooseneck mount. Own drawing. Do not build, no warranty. License CERN-OHL-S 2.0. Source: https://github.com/kfost-source/th01-tiny-house",'parts':{}}
    def put(k,v,n_,f,rest):
        lo=v.min(0);size=float((v-lo).max());o=np.zeros((len(v),28 if rest else 12),np.uint8);o[:,:6]=np.frombuffer(np.round((v-lo)/size*65535).astype('<u2').tobytes(),np.uint8).reshape(-1,6);o[:,8:11]=np.round(n_*127).astype(np.int8).view(np.uint8)
        if rest: o[:,16:19],o[:,20:24],o[:,24:28]=rest
        o.tofile(f'truck/{k}.v');f.astype(np.uint32).tofile(f'truck/{k}.i');H['parts'][k]=dict(nv=len(v),ni=int(f.size),stride=o.shape[1],lo=lo.tolist(),size=size);print(k,len(v),len(f))
    by=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8);put('truck',V,N,F,(by(np.sqrt(col[M])),by(np.c_[rough[M],metal[M],glow[M],np.zeros(len(M))]),by(np.c_[np.sqrt(e),np.ones(len(M))])))
    for v,n_,f,k in glass: put('glass' if nm[k]=='glass' else 'glassdark',v,n_,f,None)
    json.dump(H,open('truck/H.json','w'));np.save('truck/all.npy',np.vstack([OV[OF]]+[v[f] for v,_,f,_ in glass]))
