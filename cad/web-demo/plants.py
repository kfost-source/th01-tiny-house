# SPDX-License-Identifier: GPL-3.0-or-later
"""Plants of the TH-01 garden for the demo: shapes after cad/route/dress.py, places after cad/route/garden_fittings.yaml, in the demo's metres."""
import numpy as np, math, random
rnd=random.Random(11)
C=dict(green=((.16,.34,.045),(.50,.62,.25)),red=((.150,.030,.045),(.20,.26,.07)),dark=((.035,.115,.040),(.25,.40,.16)),basil=((.07,.23,.025),(.18,.36,.08)),vine=((.06,.19,.03),(.20,.36,.10)),leaf=((.07,.20,.045),(.20,.36,.12)),stalk=((.20,.32,.09),)*2,chard=((.55,.06,.10),)*2,cucumber=((.05,.16,.03),)*2,tomato=((.55,.035,.015),)*2,yellow=((.85,.55,.03),)*2)
class Plant:
    def __init__(s): s.v,s.f,s.c=[],[],[]
    def add(s,v,f,c): i=len(s.v); s.v+=v; s.c+=c; s.f+=[(a+i,b+i,d+i) for a,b,d in f]
    def leaf(s,foot,turn,rise,long,wide,bend=1.0,mat='green',ny=4):
        v,f,c=[],[],[];y,z,a=0,foot[2],rise;col,vein=C[mat];ct,st=math.cos(turn),math.sin(turn);t=rnd.uniform(.8,1.25)
        for j in range(ny+1):
            k=j/ny;w=wide*(math.sin(math.pi*min(1,k**.6))**.8 if 0<k<1 else .06)
            for i in (-.5,0,.5):
                cup=abs(i)**1.6*wide*.55+(wide*.05*math.sin(k*9+i*5) if i else 0);px,py,pz=i*w,y-math.sin(a)*cup,z+math.cos(a)*cup
                v.append((foot[0]+px*ct-py*st,foot[1]+px*st+py*ct,pz));m=min(1,(.45 if i==0 else 0)+(.75*(1-k)**1.5 if mat=='red' else 0));c.append([(p*(1-m)+q*m)*t*(.55+.5*k) for p,q in zip(col,vein)])
            y+=math.cos(a)*long/ny;z+=math.sin(a)*long/ny;a-=bend/ny
        for j in range(ny):
            for i in (0,1): q=j*3+i;f+=[(q,q+1,q+4),(q,q+4,q+3)]
        s.add(v,f,c)
    def broad(s,foot,turn,size,sag=.5,lobes=5,cut=.22,mat='vine',n=15):
        v,f,c=[(foot[0],foot[1],foot[2])],[],[];col,vein=C[mat];ct,st=math.cos(turn),math.sin(turn);tilt=rnd.uniform(.1,.5)+sag*.5;t=rnd.uniform(.75,1.3);c.append([p*t for p in vein])
        for q in (.55,1):
            for i in range(n):
                a=2*math.pi*i/n;tip=abs((a*lobes/(2*math.pi))%1-.5)*2;R=size*(.62+.38*math.cos(a/2)**2)*(1-cut*(1-tip)**1.5);R*=1-.75*math.exp(-((a-math.pi)/.28)**2)
                x,y=R*q*math.sin(a),R*q*math.cos(a)+size*.12;z=-sag*size*.55*q*q+size*.05*math.sin(a*lobes)**2*(1-q)*4
                y,z=y*math.cos(tilt)+z*math.sin(tilt),z*math.cos(tilt)-y*math.sin(tilt);v.append((foot[0]+x*ct-y*st,foot[1]+x*st+y*ct,foot[2]+z));m=.25*tip*(1.2-q);c.append([(p*(1-m)+w*m)*t for p,w in zip(col,vein)])
        for i in range(n): j=(i+1)%n;f+=[(0,1+i,1+j),(1+i,1+n+i,1+n+j),(1+i,1+n+j,1+j)]
        s.add(v,f,c)
    def tube(s,pts,r,mat='stalk',n=4):
        v,f,c=[],[],[];P=[np.array(p,float) for p in pts];col=C[mat][0]
        for k,q in enumerate(P):
            d=P[min(k+1,len(P)-1)]-P[max(k-1,0)];d/=np.linalg.norm(d)+1e-9;a=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0));a/=np.linalg.norm(a);b=np.cross(d,a);rr=r[k] if isinstance(r,list) else r
            for i in range(n): w=2*math.pi*i/n;v.append(tuple(q+a*rr*math.cos(w)+b*rr*math.sin(w)));sh=.8+.35*math.sin(w);c.append([x*sh for x in col])
        for k in range(len(P)-1):
            for i in range(n): a,b=k*n+i,k*n+(i+1)%n;f+=[(a,b,b+n),(a,b+n,a+n)]
        s.add(v,f,c)
    def fruit(s,top,long,r,mat,belly=.5):
        k=6;s.tube([(top[0],top[1],top[2]-long*(1-math.cos(math.pi*i/k))/2) for i in range(k+1)],[max(.0008,r*math.sin(math.pi*i/k)**belly) for i in range(k+1)],mat,8)
def lettuce(m,r=.105,n=20):
    p=Plant()
    for i in range(n): k=i/n;p.leaf((0,0,.004),i*2.4+rnd.random()*.3,.35+1.05*k,r*(1.12-.45*k)*rnd.uniform(.9,1.1),r*.95*(1-.3*k),.5+.5*k,m)
    return p
def upright(m,stalk,h=.22,n=9,wide=.075):
    p=Plant()
    for i in range(n):
        a=i*2.4+rnd.random()*.5;l=h*rnd.uniform(.35,.5);e=rnd.uniform(.15,.45);t=(-math.sin(a)*l*math.sin(e),math.cos(a)*l*math.sin(e),l*math.cos(e));p.tube([(0,0,0),(t[0]*.4,t[1]*.4,t[2]*.5),t],[.004,.0035,.0025],stalk);p.leaf(t,a,1.35-e,h*rnd.uniform(.5,.65),wide*rnd.uniform(.85,1.15),.9,m)
    return p
def herb(m,h=.15,stems=5,wide=.03):
    p=Plant()
    for s in range(stems):
        a=s*1.3+rnd.random();x,y=math.cos(a)*.028,math.sin(a)*.028;hh=h*rnd.uniform(.7,1);p.tube([(x*.2,y*.2,0),(x,y,hh)],.0014,n=3)
        for k in range(2,6):
            for o in (0,math.pi): q=k/5;p.leaf((x*q,y*q,hh*q),a+k*1.57+o,.5,.05*(1.15-.35*q),wide*1.2*(1.15-.3*q),.8,m,ny=2)
    return p
def micro():
    p=Plant()
    for i in range(34):
        x,y=rnd.uniform(-.045,.045),rnd.uniform(-.055,.055);h=rnd.uniform(.035,.06);p.tube([(x,y,0),(x,y,h)],.0008,n=3)
        for o in (0,math.pi): p.leaf((x,y,h),rnd.random()*6+o,.3,.017,.013,.3,'green',ny=2)
    return p
def onion():
    p=Plant()
    for i in range(9): a=i*2.4;l=rnd.uniform(.16,.24);b=rnd.uniform(.06,.3);x,y=math.cos(a)*.006,math.sin(a)*.006;p.tube([(x,y,0),(x+math.cos(a)*l*b*.35,y+math.sin(a)*l*b*.35,l*.55),(x+math.cos(a)*l*b,y+math.sin(a)*l*b,l)],[.003,.0026,.0006],'stalk',5)
    return p
def bush(h=.24,stems=5,size=.032):
    p=Plant()
    for s in range(stems):
        a=s*6.28/stems+rnd.uniform(-.4,.4);e=rnd.uniform(.12,.42);hh=h*rnd.uniform(.75,1.05);at=lambda q:(math.cos(a)*e*hh*q**1.4,math.sin(a)*e*hh*q**1.4,hh*q);p.tube([at(q/3) for q in range(4)],[.0045,.004,.003,.0022],n=3)
        for k in range(2,8):
            o=at(k/7);t=a+k*2.4;l=.085*(1.2-.08*k);d=(-math.sin(t),math.cos(t));end=(o[0]+d[0]*l,o[1]+d[1]*l,o[2]+l*.35)
            for i,w in ((0,0),(1,1),(1,-1)): c=1-.4*i;p.leaf(tuple(u+(v-u)*c for u,v in zip(o,end)),t+w*1.25,.25,size*(1.9-.3*i),size*(1.2-.18*i),.7,'leaf',ny=2)
    return p
def trailing():
    p=Plant()
    for s in range(5):
        a=s*1.257+rnd.uniform(-.3,.3);l=rnd.uniform(.10,.17);at=lambda q:(math.cos(a+q*.7)*l*q,math.sin(a+q*.7)*l*q,.012+.035*math.sin(q*3));p.tube([at(q/3) for q in range(4)],.0026,n=3)
        for k in range(1,6): o=at(k/5);t=a+k*2.1;z=rnd.uniform(.05,.11);e=(o[0]-math.sin(t)*z*.5,o[1]+math.cos(t)*z*.5,o[2]+z);p.tube([o,e],.0014,n=3);p.broad(e,t,rnd.uniform(.036,.052),.5,3,.12,n=9)
    return p
def vine(h,fruit):
    p=Plant();n=int(h/rnd.uniform(.050,.060));o4,ph=rnd.randrange(4),rnd.randrange(5);line=lambda k:(math.sin(k*1.9)*.008,math.cos(k*1.3)*.006,h*k/n);p.tube([line(k) for k in range(n+1)],.0036)
    for k in range(1,n+1):
        x,y,z=line(k);a=(0,2.0,-2.0,math.pi)[(k+o4)%4]+rnd.uniform(-.9,.9);young=max(0,k/n-.75)*2.4;s=(.065+.045*min(1,k/4))*(1-young);e=(x-math.sin(a)*s,y+math.cos(a)*s*.8,z+s*.55);p.tube([(x,y,z),e],[.0022,.0016],n=3)
        p.broad(e,a,(.082 if fruit=='cucumber' else .066)*(1-young)*rnd.uniform(.62,1.15),rnd.uniform(.5,.95),5,.20 if fruit=='cucumber' else .42)
        if (k+ph)%5==2 and k>3:
            for j in range(1 if fruit=='cucumber' else 3): c=(x+rnd.uniform(-.03,.03)+.022*(j-1)*(fruit!='cucumber'),y+.045,z-.015-.028*j);p.tube([(x,y,z),(c[0],c[1],c[2]+.004)],.0012,n=3);p.fruit(c,*((.17,.017,'cucumber',.45) if fruit=='cucumber' else (.034,.019,'tomato',.5)))
        if (k+ph)%6==3: [p.leaf((x,y+.012,z+.01),a+1.257*j,.5,.018,.014,.3,'yellow',ny=2) for j in range(5)]
    return p
def soft(v,lo,hi,s):
    """keeps v inside lo..hi, the last s of it easing off"""
    v=np.where(v<lo+s,lo+s*np.exp((np.minimum(v,lo+s)-lo-s)/s),v);return np.where(v>hi-s,hi-s*np.exp(-(np.maximum(v,hi-s)-hi+s)/s),v)
def garden():
    V,F,K=[],[],[];n=0
    def put(p,q,s=1,room=None,e=1,turn=None):
        nonlocal n;v=np.array(p.v);t=rnd.random()*6.28 if turn is None else turn;c,d=math.cos(t),math.sin(t);v=np.column_stack([v[:,0]*c-v[:,1]*d,v[:,0]*d+v[:,1]*c,v[:,2]])*s;top=max(v[:,2].max(),.01)
        dark=.5+.5*np.clip(v[:,2]/top*1.3,0,1);v=v+np.array(q)
        if room:
            for a in range(3): v[:,a]=soft(v[:,a],*room[a])
        V.append(v);F.append(np.array(p.f)+n);K.append(np.array(p.c)*dark[:,None]*e);n+=len(v)
    grid=lambda x0,x1,y0,y1,z,a,b:[(x0+(x1-x0)*(i+.5)/a,y0+(y1-y0)*(j+.5)/b,z) for i in range(a) for j in range(b)]
    # the eight strings of the drawing, SHV strings: x 4.157 to 5.447, y -1.005
    for i,x in enumerate(np.linspace(4.157,5.447,8)): put(vine(1.25+.28*rnd.random(),'cucumber' if i%3 else 'tomato'),(x,-1.0,1.603),1,[(4.006,5.578,.05),(-1.062,-.86,.05),(1.5,3.2,.05)],1.0,0)
    bed=[(4.005,5.575,.04),(-1.06,-.285,.04),(1.3,2.6,.05)]
    for k,q in enumerate(grid(4.11,4.55,-1.05,-.31,1.400,3,4)): put([lambda:lettuce('green'),lambda:upright('dark','chard',.24),lambda:lettuce('red')][k//4](),q,rnd.uniform(.85,1.1),bed,.8)
    for b,(x,y) in enumerate([(4.58,-1.05),(4.58,-.69),(5.07,-1.05),(5.07,-.69)]):
        for q in grid(x,x+.47,y,y+.36,1.473,2,3): put(bush() if b<2 else trailing(),q,rnd.uniform(.9,1.1),bed,.8)
    for i,(x,y) in enumerate([(5.74,-1.056),(5.74,-.765),(6.143,-1.056),(6.143,-.765)]):
        for q in grid(x,x+.4,y,y+.275,2.513,3,2): put([lambda:herb('basil'),lambda:lettuce('green'),onion,lambda:lettuce('red')][i](),q,rnd.uniform(.66,.8),[(5.65,6.63,.03),(-1.06,-.45,.03),(2.4,2.755,.03)],1.1)
    for i,z in enumerate((1.071,1.446,1.821)):
        for k,q in enumerate(grid(5.09,5.737,.52,1.066,z,6,4)):
            m=micro if i==0 or (i==1 and k<12) else (lambda:herb('dark',.13,7,.022)) if i==1 else (lambda:herb('basil')) if k<12 else (lambda:lettuce('red'));put(m(),q,1 if m is micro else rnd.uniform(.62,.78),[(5.08,5.747,.02),(.50,1.066,.02),(z-.1,z+.225,.03)],.62)
    return np.concatenate(V),np.concatenate(F),np.concatenate(K)
if __name__=='__main__': v,f,k=garden();print(len(v),len(f),v.min(0),v.max(0))
