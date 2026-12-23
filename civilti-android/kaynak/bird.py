# muhabbet kuşu heykeli (ayak y=0, +z ön)
from sdf import *
import numpy as np
HB=(0,.74,0);HH=(0,1.30,.06) # gövde ve baş kemiği
head=U(.12,ell((0,1.31,.05),(.455,.425,.43)),ell((0,1.16,.12),(.41,.27,.36)))
belly=U(.2,ell((0,.70,.0),(.47,.50,.44)),ell((0,.78,.15),(.40,.38,.37)),cone((0,.52,-.16),(0,.3,-.52),.3,.1))
torso=U(.34,head,belly)
EC=np.array([.205,1.335,.335]);ER=(.125,.15,.15);EY=.42 # göz: rx, ry=rz
sock=lambda s:ell((s*.215,1.33,.40),(.15,.175,.1),(0,s*EY,0))
skin=sub(sub(torso,sock(1),.09),sock(-1),.09)
def sph(n,m,phi=np.pi,off=0): # kutup +z olan küre kapağı
    V=[[0,0,1]];F=[]
    for i in range(1,n+1):
        a=phi*i/n
        for j in range(m):b=2*np.pi*(j+.5*(i%2))/m;V.append([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)])
    for j in range(m):F.append([0,1+j,1+(j+1)%m])
    for i in range(1,n):
        p=1+(i-1)*m;q=1+i*m
        for j in range(m):
            k=(j+1)%m
            if i%2:F+=[[p+j,q+j,p+k],[p+k,q+j,q+k]]
            else:F+=[[p+j,q+j,q+k],[p+j,q+k,p+k]]
    return np.array(V,np.float32),np.array(F,np.int32)
def patch(f,poly,cen,dirv,up=(0,1,0),n=5,o=.006,dome=0): # yüzeye izdüşen desen: poly 2B (merkez etrafında yıldız biçimli)
    d=A(*dirv);d/=np.linalg.norm(d);x=np.cross(A(*up),d);x/=np.linalg.norm(x);y=np.cross(d,x);m=len(poly);P=[(0,0)]+[(px*i/n,py*i/n) for i in range(1,n+1) for px,py in poly];R=[0]+[i/n for i in range(1,n+1) for _ in poly]
    P=np.array(P,np.float32);R=np.array(R);V=A(*cen)+P[:,:1]*x+P[:,1:]*y+d*.35
    for _ in range(40):V=V-d*np.clip(f(V),-.2,.2)[:,None]*.9
    N=grad(f,V);V=V+N*(o+dome*np.sqrt(np.maximum(0,1-R*R)))[:,None]
    F=[[0,1+j,1+(j+1)%m] for j in range(m)]
    for i in range(1,n):
        p=1+(i-1)*m;q=1+i*m
        for j in range(m):k=(j+1)%m;F+=[[p+j,q+j,q+k],[p+j,q+k,p+k]]
    return V.astype(np.float32),N.astype(np.float32),np.array(F,np.int32),R
def smoothst(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def feather(L,W,nu=9,nv=7,rt=None): # yerel: +y boyunca uzar, x en, z dış yüz; ucu yuvarlak
    q=np.linspace(0,1,nu);U_=np.where(q<.5,q*1.24,.62+.38*np.sin((q-.5)*np.pi));V=[];E=[];T=[]
    for u in U_:
        w=W*(np.interp(u,[0,.3,.62],[.45,.86,1.]) if u<=.62 else np.sqrt(max(0,1-((u-.62)/.38)**2))**.9);w=max(w,W*.02)
        for v in np.linspace(-1,1,nv):V.append([v*w,u*L,.13*W*(1-v*v)*(1-.4*u)]);E.append(max(abs(v)*(1 if u<.62 else 1),0) if u<.62 else np.hypot(v*w/W,(u-.62)/.38));T.append(u)
    F=[]
    for i in range(nu-1):
        for j in range(nv-1):a=i*nv+j;F+=[[a,a+1,a+nv+1],[a,a+nv+1,a+nv]]
    return np.array(V,np.float32),np.array(F,np.int32),np.array(E),np.array(T)
def vnorm(V,F):
    N=np.zeros_like(V);a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];n=np.cross(b-a,c-a)
    for i in range(3):np.add.at(N,F[:,i],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
class Part:
    def __init__(s,V,N,F,k1,k2=None,t=0.,gl=0.,bone=None,V2=None,N2=None):
        n=len(V);s.V=V;s.N=N;s.F=F;s.k1=k1;s.k2=k2 or k1;s.t=np.broadcast_to(np.float32(t),(n,)).copy();s.gl=gl;s.bone=bone;s.V2=V if V2 is None else V2;s.N2=N if N2 is None else N2;s.ao=np.ones(n,np.float32)
# --- kanat: kapalı ve açık hâl, aynı köşe düzeni
def frame(base,dirv,out):
    y=A(*dirv);y/=np.linalg.norm(y);z=A(*out);z=z-y*(z@y);z/=np.linalg.norm(z);x=np.cross(y,z);return np.stack([x,y,z],1),A(*base)
def wing(s,q=1.):
    P=[];nu=max(5,round(10*q));nv=9 if q>.8 else 5 if q>.4 else 3
    env=U(.12,belly,cone((0,.62,-.25),(0,.36,-.80),.33,.12))   # kuyruğa doğru saran yüzey
    ax=np.array([0,-.60,-.80]);bx=np.array([0,.80,-.60]);sh=np.array([.40,1.00,.13]) # kanat ekseni, enine eksen, omuz
    #      adet boy  yarım-en taban  yayılım  açı      kalkma
    R_=[(4,.62,.135,.24,.080,(.13,-.08),.016),(5,.36,.120,.16,.170,(.22,-.26),.038),(4,.27,.130,.045,.150,(.24,-.30),.060),(3,.22,.135,-.06,.095,(.26,-.30),.080)]
    X=np.array([.95,.22,-.10]);X/=np.linalg.norm(X);D=np.array([.02,-.42,-.84]);D=D-X*(D@X);D/=np.linalg.norm(D);Nw=np.cross(X,D);Nw*=np.sign(Nw[2]) # açık kanat düzlemi
    for r,(n,L,W,s0,sp,(g0,g1),lift) in enumerate(R_):
        for i in range(n):
            u=i/(n-1);v=2*u-1;l=L*(1-.10*v*v+(.10*v if r==0 else 0))
            V,F,E,T=feather(l,W,nu,nv)
            base=sh+ax*(s0-.05*v*v)+bx*(v*sp);ang=g0+(g1-g0)*u;d=ax*np.cos(ang)-bx*np.sin(ang)*-1*(-1);d=ax*np.cos(ang)+bx*np.sin(-ang)*-1
            for _ in range(10):
                g=grad(env,A(*base)[None])[0];base=base-g*float(env(A(*base)[None])[0])
            out=grad(env,A(*base)[None])[0];M,b0=frame(base,d,out);Vc=(V@M.T+b0).astype(np.float32);H=V[:,2]
            w=1-(.55 if r==0 else .25)*smoothst(.45,1.,T)
            for _ in range(5):
                dd=env(Vc);gg=grad(env,Vc);Vc=Vc-gg*((dd-(lift+H*.8+.004*i))*w)[:,None]
            # açık kanat
            if r==0:ph=.12-1.05*u;bo=X*(.50-.05*u)+D*.02;Lk=1.12
            else:ph=-.95-.62*u;bo=X*(.52-.42*u)+D*(.10-.055*r)*(1 if r<3 else .5);Lk=[1,1.12,1.0,.95][r]
            do=X*np.cos(ph)-D*np.sin(ph);M,_=frame((0,0,0),do,Nw);Vo=(V*A(1.02,Lk,1))@M.T+bo+Nw*(lift*.75+.006*i)+np.array([.30,1.02,-.02]);Vo=Vo.astype(np.float32)
            tt=smoothst(.62,.76,E)*smoothst(.05,.3,T)
            for Q in(Vc,Vo):Q[:,0]*=s
            def fix(Q,FF):
                nn=vnorm(Q,FF);return nn
            FF=F if s<0 else F[:,::-1]
            nc=fix(Vc,FF);g=grad(env,Vc*A(s,1,1))*A(s,1,1)
            if (nc*g).sum()<0:FF=FF[:,::-1];nc=-nc
            no=vnorm(Vo,FF);
            if (no@(Nw*A(s,1,1))).sum()<0:no=-no
            P.append(Part(Vc,nc,FF,'mb' if r<2 else 'mc','w',tt,0,'wR' if s>0 else 'wL',Vo,no))
    # omuz kütlesi
    c=sh+np.array([0,-.005,.0]);rt=(.0,0,0);fc=lambda p:smax(off(env,.105)(p),ell((.40,1.005,.14),(.3,.145,.155))(p),.05)
    V,N,F=mesh(fc,(.05,.75,-.15),(.7,1.25,.45),40,int(300*q)+60);k=env(V)>-.06;keep=k[F].all(1);F=F[keep];us=np.unique(F);mp=-np.ones(len(V),int);mp[us]=np.arange(len(us));V=V[us];N=N[us];F=mp[F]
    e=(V-np.array([.40,1.005,.14]));la=e@ax*-1;lb=e@bx;h=env(V)
    Vo=(np.array([.30,1.02,-.02])+X*(.24-la*1.9)[:,None]+D*(-.03+lb*-.55)[:,None]+Nw*(.02+h*.75)[:,None]).astype(np.float32)
    for Q in(V,N,Vo):Q[:,0]*=s
    if s<0:F=F[:,::-1]
    no=vnorm(Vo,F)
    if (no@(Nw*A(s,1,1))).sum()<0:no=-no
    P.append(Part(V,N,F,'b','h',.18,0,'wR' if s>0 else 'wL',Vo,no));return P
def build(q=1.):
    P=[];T=lambda n:max(24,int(n*q))
    V,N,F=mesh(skin,(-.65,.02,-.75),(.65,1.85,.65),110,T(2600))
    # renk: yüz maskesi -> gövde, karın alta doğru b2
    x,y,z=V.T;mask=smoothst(-.05,.05,(y-1.05)+.16*smoothst(-.1,.4,z)*(1-np.abs(x)*1.2)*-1+.0-.30*smoothst(.12,-.22,z)*1.0+.05*np.sin(np.arctan2(x,z)*7)*.25)
    p=Part(V,N,F,'b','h',mask);p.low=smoothst(.75,.35,y);p.skin=1;P.append(p)
    # gözler
    for s in(-1,1):
        B='head';R=rotm(0,s*EY,0);C=EC*A(s,1,1);E=A(*ER)
        def put(U3,Fx,k,gl,o=0,bone=B,k2=None,t=0):
            W=(U3*(E+o))@R.T+C;Nn=(U3/E);Nn/=np.linalg.norm(Nn,axis=1,keepdims=True);P.append(Part(W.astype(np.float32),(Nn@R.T).astype(np.float32),Fx,k,k2,t,gl,bone))
        U3,Fx=sph(max(3,int(9*q)),max(9,int(26*q)),1.75);put(U3,Fx,'wh',1)
        # iris merkez yönü biraz içe ve ileri
        ir=rotm(-.02,-s*.20,0)
        for a,k,o,k2,tf in((.80,'e',.007,'e2',lambda u:np.clip(.5-u[:,1]*1.1,0,1)),(.55,'pu',.012,None,None)):
            U3,Fx=sph(max(1 if q<.3 else 3,int(5*q)),max(9,int(26*q)),a);tt=0 if tf is None else tf(U3/np.sin(a)*.8);put(U3@ir.T,Fx,k,1,o,'iris'+('R' if s>0 else 'L'),k2,tt)
        for (hx,hy),a in(((-.30,.36),.21),((.26,-.30),.095)):
            U3,Fx=sph(1 if q<.3 else 2,max(6,int(14*q)),a);M=rotm(-hy,hx,0);put(U3@M.T@ir.T,Fx,'hl',1,.016,'iris'+('R' if s>0 else 'L'))
        # göz kapağı: üst yarım kabuk, x ekseninde döner (ry=rz)
        U3,Fx=sph(max(6,int(9*q)),max(14,int(26*q)),1.62);M=rotm(-np.pi/2,0,0);put(U3@M.T,Fx,'h',0,.019 if q>.9 else .030,'lid'+('R' if s>0 else 'L'),'m',np.where(U3[:,2]<.12,.55,.0))
    f=skin
    ang=np.linspace(0,2*np.pi,max(12,int(22*q)),endpoint=False)
    for s in(-1,1):
        pl=[(.068*np.cos(a)*(1-.28*np.sin(a)),.092*np.sin(a)) for a in ang];V,N,F,R=patch(f,pl,(s*.30,1.085,.30),(s*.70,-.10,.70),n=1 if q<.3 else 4,o=.012 if q<.3 else .002,dome=.007);P.append(Part(V,N,F,'k','k',0,0,'head'))
        for a,b,r in((.075,.965,.021),(.185,.985,.022)):
            pl=[(r*np.cos(t),r*1.25*np.sin(t)) for t in ang[::2]];V,N,F,R=patch(f,pl,(s*a,b,.36),(s*a*1.9,-.25,1),n=2,o=.002,dome=.004);P.append(Part(V,N,F,'m','m',0,0,'head'))
    # gaga: küçük, kancalı; üstünde burun eti
    bk=U(.03,curve([(0,1.245,.42),(0,1.25,.60),(0,1.165,.645),(0,1.075,.585)],[.088,.092,.07,.012],8,flat=((1,0,0),.92)));V,N,F=mesh(bk,(-.16,1.02,.3),(.16,1.4,.75),48,T(420));P.append(Part(V,N,F,'bk','bk2',smoothst(1.2,1.09,V[:,1]),.25,'head'))
    ce=U(.03,ell((-.042,1.302,.478),(.05,.036,.045)),ell((.042,1.302,.478),(.05,.036,.045)));V,N,F=mesh(ce,(-.12,1.23,.38),(.12,1.37,.56),32,T(200));P.append(Part(V,N,F,'ce','ce',0,.1,'head'))
    jw=curve([(0,1.15,.42),(0,1.105,.53),(0,1.10,.575)],[.062,.05,.022],5);V,N,F=mesh(jw,(-.1,1.0,.3),(.1,1.25,.65),32,T(160));P.append(Part(V,N,F,'bk2','bk2',0,.2,'jaw'))
    for s in(-1,1):P+=wing(s,q)
    # kuyruk
    for i in range(5):
        k=i-2;V,F,E,TT=feather(.78-abs(k)*.13,.092,max(5,round(10*q)),7 if q>.6 else 3);M,b0=frame((k*.035,.38+.0*abs(k),-.44+.012*abs(k)),(k*.10,-.52,-.85),(k*.12,.85,-.5));W=V@M.T+b0;W[:,1]+=.012*(2-abs(k));P.append(Part(W,vnorm(W,F),F,'t','t2',smoothst(.55,.8,E),0,'tail'))
    # ayak
    for s in(-1,1):
        g=[cone((s*.15,.30,.0),(s*.155,.05,.03),.055,.034)]+[curve([(s*.155,.05,.02),(s*(.155+a*.06),.085,.10),(s*(.155+a*.12),.022,.19-.02*abs(a))],[.036,.036,.026],4) for a in(-1,0,1)]+[curve([(s*.155,.05,.03),(s*.155,.06,-.04),(s*.155,.022,-.10)],[.034,.032,.024],4)]
        V,N,F=mesh(U(.03,*g),(min(0,s*.4),-.05,-.2),(max(0,s*.4),.45,.3),44,T(420));P.append(Part(V,N,F,'ft','ft2',smoothst(.12,.0,V[:,1]),0,'feet'))
    # ortam gölgesi (kapalı kanat hâline göre)
    allf=U(0,skin,bk);wm=lambda p:np.minimum(allf(p),1e9)
    for p in P:
        if p.bone in('wL','wR'):p.ao=.62+.38*ao(skin,p.V,p.N,.12);continue
        a=ao(wm,p.V,p.N,.3,6,1.25);gy=smoothst(-.35,.95,p.N[:,1]);p.ao=np.clip(a*(.80+.20*gy),0,1)
    return P
COMMON=dict(wh='#ffffff',pu='#1a1016',hl='#ffffff',bk='#ffb43a',bk2='#e07b1a',ft='#f2a08e',ft2='#d97f72')
def palette(B):
    d=dict(COMMON);d.update(b=B['b'],h=B['h'],w=B['w'],m=B['m'],k=B['k'],t=B['t'],e=B.get('e','#6b3f1d'),ce=B.get('ce','#f2a99b'));return d
