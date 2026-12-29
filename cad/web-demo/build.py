# SPDX-License-Identifier: GPL-3.0-or-later
"""Mends the demo's model: takes loose old blocks out, makes the clear film clear, plants the garden, adds the fittings the drawing leaves out. Reads raw/, writes new/."""
import json,numpy as np,os
from PIL import Image
from scipy.spatial import cKDTree
from comp import load
import plants
os.makedirs('new',exist_ok=True)
H=json.load(open('raw/H.json'));p,hv,hI,hp=load('house');hl=np.load('raw/house.lab.npy')
FILM=[24229,33438,40050,36857,24252,27164,50051];OUT=[43546,15371,38095,43409,36972,47054,45240,57038,57051,57471,57759,62433,63090,69244,56717,78598,79440]        # film leaves, upper film panels, strips in the shaft | crate-like block, old wall bar, stray slivers left by the simplifying
gone=np.isin(hl[hI[:,0]],FILM+OUT);film=np.isin(hl[hI[:,0]],FILM)
# ---------------------------------------------------------------- light that already lies on the house
im=np.asarray(Image.open('site/th01-demo/data/light.webp').convert('RGB'))/255.;hh,ww=im.shape[:2]
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
uv=np.frombuffer(hv.tobytes(),np.uint16).reshape(len(hv),-1)[:,6:8]/65535;px=lin(im[np.clip(((1-uv[:,1])*hh).astype(int),0,hh-1),np.clip((uv[:,0]*ww).astype(int),0,ww-1)])
a=hv[:,27:28]/255.;E=px*(1-a)+(hv[:,24:27]/255.)**2*a;N=np.frombuffer(hv.tobytes(),np.int8).reshape(len(hv),-1)[:,8:11]/127.
good=E.sum(1)>.01;tree=cKDTree(hp[good]);Eg,Ng=E[good],N[good]
def light(P,n):
    d,i=tree.query(P,k=160,workers=-1);w=np.clip((Ng[i]*n[:,None]).sum(2),0,1)**2/(d+.04)**2+1e-6;l=Eg[i].sum(2);cut=.35*(l*w).sum(1)/w.sum(1);w=np.where(l<cut[:,None],w*.02,w);return (Eg[i]*w[...,None]).sum(1)/w.sum(1)[:,None]
# ---------------------------------------------------------------- shapes
V,Nn,F,K,TAG,OA=[],[],[],[],[],[];n0=0
ALU,WHITE,DARK,FRAME,RED,RUB,ZINC,SATIN=((224,225,225),(89,255,0,0)),((234,234,230),(110,0,0,0)),((54,66,61),(115,0,0,0)),((88,92,92),(115,128,0,0)),((186,30,26),(100,0,0,0)),((48,51,50),(160,0,0,0)),((201,202,201),(71,255,0,0)),((205,207,206),(90,0,0,0))
NAME,LOG='',{}
def mesh(v,n,f,look):
    global n0;v=np.array(v,float);V.append(v);Nn.append(np.array(n,float));F.append(np.array(f)+n0);OA.append(np.tile((0,0,0) if 'outside' not in NAME and 'post' not in NAME else (1,0,0) if NAME.startswith('rear') else (0,np.sign(v[:,1].mean()),0),(len(v),1)));TAG.append(np.full(len(f),1 if NAME.startswith('front door') else 2 if NAME.startswith('rear glass') else 0));K.append(np.tile(np.array([*look[0],0,*look[1]],np.uint8),(len(v),1)));n0+=len(v)
    l,h=LOG.setdefault(NAME,[v.min(0),v.max(0)]);LOG[NAME]=[np.minimum(l,v.min(0)),np.maximum(h,v.max(0))]
def box(x0,x1,y0,y1,z0,z1,look):
    lo,hi=np.minimum([x0,y0,z0],[x1,y1,z1]),np.maximum([x0,y0,z0],[x1,y1,z1]);v,n,f=[],[],[]
    for ax in range(3):
        for s in (0,1):
            o=[(ax+1)%3,(ax+2)%3];q=len(v)
            for a_,b_ in ((0,0),(1,0),(1,1),(0,1)): c=[0]*3;c[ax]=(lo,hi)[s][ax];c[o[0]]=(lo,hi)[a_][o[0]];c[o[1]]=(lo,hi)[b_][o[1]];v.append(c);m=[0]*3;m[ax]=2*s-1;n.append(m)
            f+=[(q,q+1,q+2),(q,q+2,q+3)] if s else [(q,q+2,q+1),(q,q+3,q+2)]
    mesh(v,n,f,look)
def rod(a_,b_,r,look,n=14):
    a_,b_=np.array(a_,float),np.array(b_,float);d=(b_-a_)/np.linalg.norm(b_-a_);u=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0));u/=np.linalg.norm(u);w=np.cross(d,u);v,nn,f=[],[],[]
    t=[2*np.pi*i/n for i in range(n)]
    for q in (a_,b_):
        for i in t: m=u*np.cos(i)+w*np.sin(i);v.append(q+m*r);nn.append(m)
    for i in range(n): j=(i+1)%n;f+=[(i,j,n+j),(i,n+j,n+i)]
    for q,s in ((a_,-1),(b_,1)):
        c=len(v);v.append(q);nn.append(d*s)
        for i in t: v.append(q+(u*np.cos(i)+w*np.sin(i))*r);nn.append(d*s)
        for i in range(n): j=(i+1)%n;f.append((c,c+1+i,c+1+j) if s>0 else (c,c+1+j,c+1+i))
    mesh(v,nn,f,look)
def bow(a_,b_,out,r,look):
    """a bar from a_ to b_ that stands `out` clear of the face, on two feet"""
    a_,b_,out=map(lambda q:np.array(q,float),(a_,b_,out));rod(a_+out,b_+out,r,look);d=(b_-a_)/np.linalg.norm(b_-a_)
    for q,s in ((a_,1),(b_,-1)): rod(q+d*s*.02,q+d*s*.02+out,r*.85,look);o=out/np.linalg.norm(out);rod(q+d*s*.02,q+d*s*.02+o*.005,r*2,look)
def at(ax,o,q): return {'x':(o,q[0],q[1]),'y':(q[0],o,q[1])}[ax]        # wall across x or y: depth, then place along the wall and height
# ---------------------------------------------------------------- doors: handle height 1.00 above the house floor (0.845)
Z=1.845
NAME='front door, outside: lever, plate, pull bar, three hinges';y=1.170
box(4.262,4.307,y,y+.008,Z-.11,Z+.11,SATIN);rod((4.285,y,Z+.03),(4.285,y+.052,Z+.03),.011,ALU);rod((4.292,y+.052,Z+.03),(4.165,y+.052,Z+.03),.010,ALU);bow((4.285,y,Z+.20),(4.285,y,Z+.55),(0,.05,0),.011,ALU)
for z in (1.10,1.87,2.64): rod((3.503,y+.012,z-.05),(3.503,y+.012,z+.05),.011,SATIN);box(3.503,3.56,y,y+.004,z-.045,z+.045,SATIN)
NAME='front door, inside: push bar with red flap';y=1.110
bow((3.60,y,Z),(4.30,y,Z),(0,-.05,0),.013,ALU);box(4.13,4.25,y-.069,y-.064,Z-.032,Z+.032,RED);box(4.13,4.25,y-.069,y-.035,Z+.030,Z+.034,RED)
NAME='rear glass door, outside: lever, plate, pull bar, three hinges';x=7.220
box(x,x+.008,.320,.349,Z-.11,Z+.11,SATIN);rod((x,.334,Z+.03),(x+.052,.334,Z+.03),.010,ALU);rod((x+.052,.341,Z+.03),(x+.052,.215,Z+.03),.009,ALU);bow((x,.334,Z+.20),(x,.334,Z+.55),(.05,0,0),.010,ALU)
for z in (1.05,1.81,2.57): rod((x+.012,-.338,z-.05),(x+.012,-.338,z+.05),.010,SATIN);box(x,x+.004,-.338,-.306,z-.045,z+.045,SATIN)
NAME='rear glass door, inside: push bar with red flap';x=7.150
bow((x,-.321,Z),(x,.334,Z),(-.05,0,0),.013,ALU);box(x-.069,x-.064,.16,.28,Z-.032,Z+.032,RED);box(x-.069,x-.035,.16,.28,Z+.030,Z+.034,RED)
# ---------------------------------------------------------------- windows that open: (hole along x, hole's foot and head, side)
for name,x0,x1,z0,z1,s,bed in (('bed window, sun side',.387,1.337,2.235,3.035,-1,1),('bed window, door side',.637,1.587,2.235,3.035,1,1),('bath window',2.937,3.597,1.705,2.865,-1,0)):
    NAME=name+', inside: push bar, red flap'+(', red handle' if bed else '');y=1.110*s;zb=z0+.053;bow((x0+.12,y,zb),(x1-.12,y,zb),(0,-.045*s,0),.010,ALU);box(x1-.30,x1-.20,y-.062*s,y-.057*s,zb-.022,zb+.022,RED)
    if bed: bow((x1-.053,y,z0+.125),(x1-.053,y,z0+.255),(0,-.035*s,0),.007,RED)
    NAME=name+', outside: three hinges';y=1.180*s
    for z in (z0+.12,(z0+z1)/2,z1-.12): rod((x0+.033,y+.010*s,z-.035),(x0+.033,y+.010*s,z+.035),.009,SATIN);box(x0+.033,x0+.066,y,y+.004*s,z-.03,z+.03,SATIN)
# ---------------------------------------------------------------- ladder posts outside: two sockets each; grab bars inside: two brackets each
for x,s,z0,z1 in ((1.396,-1,2.215,3.095),(1.646,1,2.215,3.095),(3.656,-1,1.685,2.565)):
    NAME='ladder post, two sockets on the wall'
    for z in (z0+.06,z1-.12): box(x-.04,x+.04,1.213*s,1.219*s,z-.05,z+.05,ALU);box(x-.012,x+.012,1.219*s,1.292*s,z-.022,z+.022,ALU);rod((x,1.310*s,z-.025),(x,1.310*s,z+.025),.026,ALU);[rod((x+i,1.219*s,z+j),(x+i,1.223*s,z+j),.006,ZINC,6) for i in (-.027,.027) for j in (-.035,.035)]
    box(x-.03,x+.03,1.285*s,1.335*s,z0-.008,z0,ALU)
for x,s,z0 in ((.342,-1,2.335),(1.382,-1,2.335),(.592,1,2.335),(1.632,1,2.335),(2.892,-1,1.805)):
    NAME='grab bar inside, two brackets'
    for z in (z0+.045,z0+.355): rod((x,1.013*s,z),(x,1.073*s,z),.009,ALU);rod((x,1.067*s,z),(x,1.073*s,z),.024,ALU)
NAME='sunk grab bar at the bath, two brackets'
for z in (1.850,2.160): rod((3.632,-.908,z),(3.692,-.908,z),.009,ALU);rod((3.686,-.908,z),(3.692,-.908,z),.022,ALU)
# ---------------------------------------------------------------- dosing machine: platform under its wheels
NAME='platform under the dosing machine, wheel stops';top=1.020
for y0,y1 in ((-1.020,-.935),(-.507,-.447)): box(5.646,6.638,y0,y1,top-.030,top,ALU)
for x0,x1 in ((5.646,5.680),(6.606,6.638)):
    box(x0,x1,-.935,-.507,top-.030,top,ALU)
    for y0,y1 in ((-1.020,-.986),(-.481,-.447)): box(x0,x1,y0,y1,.853,top-.030,ALU);box(x0-(.0 if x0<6 else .03),x1+(.03 if x0<6 else 0),y0-.02,y1+.02,.845,.853,ALU)
for x0,x1 in ((5.656,5.809),(6.441,6.594)):
    for y in (-.978,-.477):
        for x in (x0+.012,x1-.012): box(x-.012,x+.012,y-.028,y+.028,top,top+.032,RUB)
# ---------------------------------------------------------------- parked: four legs. Frame flange underside 0.394
NAME='parking legs under the frame, four'
for x in (2.350,6.730):
    for s in (-1,1): box(x-.08,x+.08,.69*s,.81*s,.382,.394,FRAME);box(x-.045,x+.045,.705*s,.795*s,.17,.382,FRAME);box(x-.033,x+.033,.717*s,.783*s,.014,.17,ZINC);box(x-.12,x+.12,.63*s,.87*s,.0,.014,FRAME)
# ---------------------------------------------------------------- axles: arm and hub from tube to wheel
NAME='axle arms and hubs, four'
for a_,w in ((5.056,5.180),(5.956,6.080)):
    for s in (-1,1): rod((a_,.780*s,.306),(a_,.842*s,.306),.055,FRAME);box(a_-.03,w+.03,.790*s,.835*s,.285,.40,FRAME);rod((w,.80*s,.390),(w,1.006*s,.390),.070,FRAME,18);rod((w,.86*s,.390),(w,.885*s,.390),.155,FRAME,24)
NAME='frost pipe under the floor, two hangers'
box(6.660,6.685,-1.02,-.94,.645,.706,ZINC);box(6.985,7.010,-1.10,-1.02,.645,.706,ZINC)
NAME='shower head neck; toilet pedal arm'
rod((2.717,-.900,2.590),(2.717,-.870,2.664),.008,ZINC);rod((2.850,.154,.882),(2.892,.154,.882),.010,RUB)
v,nn,f,k=map(np.concatenate,(V,Nn,F,K));e=light(v,nn);OA=np.concatenate(OA)
for a in ((0,-1,0),(0,1,0),(1,0,0)):                    # fittings outside take the light of the wall they sit on, not of the room behind it
    m=(OA==a).all(1);a=np.array(a,float);w=(N@a>.95)&(hp@a>(7.15 if a[0] else 1.168))&(E.sum(1)>.02);t=cKDTree(hp[w]);i=t.query(v[m],k=24)[1];e[m]=np.median(E[w][i],1)*(.72+.28*np.clip(nn[m]@a,0,1))[:,None];print('fittings',len(v),len(f))
# ---------------------------------------------------------------- house
lo,size=np.array(p['lo']),p['size'];new=np.zeros((len(v),28),np.uint8);new[:,0:6]=np.frombuffer(np.clip(np.round((v-lo)/size*65535),0,65535).astype('<u2').tobytes(),np.uint8).reshape(-1,6)
new[:,8:11]=np.round(nn*127).astype(np.int8).view(np.uint8);new[:,16:24]=k;new[:,24:27]=np.clip(np.sqrt(np.clip(e,0,1))*255,0,255);new[:,27]=255
# shadows of the old plants on both end sheets and on the white faces round the garden: one even light for each flat face
flat=hv.copy();T=hp[hI];cn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);ar=np.linalg.norm(cn,axis=1);cn/=ar[:,None]+1e-12
gz=(T[...,0].min(1)>3.9)&(T[...,0].max(1)<5.66)&(T[...,1].max(1)<-.18)&(T[...,2].min(1)>.8)&(T[...,2].max(1)<3.3)&~gone&(np.abs(cn[:,0])>.95)
for x in np.unique(np.round(T[gz][...,0].mean(1),2)):
    for s in (-1,1):
        m=gz&(np.abs(T[...,0].mean(1)-x)<.006)&(cn[:,0]*s>0)
        if ar[m].sum()/2<.15: continue
        i=np.unique(hI[m]);l=np.percentile(E[i],70,axis=0);flat[i,24:27]=np.clip(np.sqrt(l)*255,0,255);flat[i,27]=255;print('evened',x,s,m.sum(),(ar[m].sum()/2).round(2),l.round(3))
A=np.concatenate([flat,new]);I=np.concatenate([hI[~gone],f+len(hv)]);tag=np.concatenate([np.zeros((~gone).sum(),int),np.concatenate(TAG)]);AP=np.concatenate([hp,v]);T=AP[I];mn,mx=T.min(1),T.max(1)
DOOR={1:([3.510,1.104,.866],[4.350,1.1745,2.864]),2:([7.140,-.339,.879],[7.2255,.353,2.741])}
for d,(l,h) in DOOR.items(): tag[(tag==0)&(mn>=l).all(1)&(mx<=h).all(1)]=d
def part(name,I):
    u,i=np.unique(I,return_inverse=True);A[u].tofile(f'new/{name}.v');i.astype('<u4').tofile(f'new/{name}.i');H['parts'][name]=dict(lo=p['lo'],size=p['size'],nv=len(u),ni=int(I.size),stride=28);np.save(f'new/{name}.pos.npy',AP[I])
part('house',I[tag==0]);part('door1',I[tag==1]);part('door2',I[tag==2])
# ---------------------------------------------------------------- panes: glass and film
def pack(name,pos,extra,I,stride):
    u,i=np.unique(I,return_inverse=True);pos,extra,I=pos[u],extra[u],i.reshape(-1,3);np.save(f'new/{name}.pos.npy',pos[I])
    lo=pos.min(0);size=float((pos.max(0)-lo).max());o=np.zeros((len(pos),stride),np.uint8);o[:,0:6]=np.frombuffer(np.round((pos-lo)/size*65535).astype('<u2').tobytes(),np.uint8).reshape(-1,6);o[:,8:11]=extra;o.tofile(f'new/{name}.v');I.astype('<u4').tofile(f'new/{name}.i');H['parts'][name]=dict(lo=lo.tolist(),size=size,nv=len(pos),ni=int(I.size),stride=stride)
q,pv,pI,pp=load('pane');Q=pp[pI];l,h=DOOR[2];dg=(Q.min(1)>=np.array(l)-.01).all(1)&(Q.max(1)<=np.array(h)+.01).all(1);print('door glass',dg.sum());gI,pI=pI[dg],pI[~dg];t=hp[hI[film]];fn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);L=np.linalg.norm(fn,axis=1);big=(L>.004);t,fn=t[big],fn[big]/L[big][:,None]
# one skin of each sheet only: of two faces that lie on each other the one that looks at the garden goes
keep=(fn @ np.array([1.,1.,0]))>0;t,fn=t[keep],fn[keep];print('film',len(t),L[big][keep].sum()/2,'m2')
pack('pane',np.concatenate([pp,t.reshape(-1,3)]),np.concatenate([pv[:,8:11],np.round(np.repeat(fn,3,0)*127).astype(np.int8).view(np.uint8)]),np.concatenate([pI,np.arange(len(t)*3).reshape(-1,3)+len(pp)]),12)
pack('glass2',pp,pv[:,8:11],gI,12)
# ---------------------------------------------------------------- plants, brighter toward window and lamps
v,f,c=plants.garden();z=v[:,2];g=v[:,1]<0;s=np.where(g&(v[:,0]<5.6),.55+.75*np.clip((z-1.4)/1.5,0,1),np.where(g,1.0,1.25));s=np.where(g&(v[:,0]<5.6)&(v[:,1]>-.8),s*.85,s)
pack('plant',v,np.clip(np.sqrt(np.clip(c*s[:,None]/1.1,0,1))*255,0,255).astype(np.uint8),f,12)
json.dump(H,open('new/H.json','w'));json.dump({k:[l.round(3).tolist(),h.round(3).tolist()] for k,(l,h) in LOG.items()},open('new/fittings.json','w'),indent=1);print({k:(q['nv'],q['ni']//3) for k,q in H['parts'].items()})
