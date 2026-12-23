# ağaç, çalı, kaya, kamyon, balya: insanlarla aynı kil dili
from human import *
def P1(f,lo,hi,res,tr,k1,k2=None,t=None,gl=0,aof=None,R=.3,s=1.3):
    V,N,F=mesh(f,lo,hi,res,tr);tt=0 if t is None else (t(V,N) if callable(t) else t);p=Part(V,N,F,k1,k2 or k1,tt,gl,'body');a=ao(aof or f,V,N,R,6,s);gy=smoothst(-.6,.9,N[:,1]);p.ao=np.clip(a*(.72+.28*gy),0,1);return p
def puff(c,r,n,rr,seed=0,up=-.35,ry=.92):
    g=np.random.RandomState(seed);L=[ell(c,(r,r*ry,r))]
    for i in range(n):
        y=1-(1-up)*(i+.5)/n;q=np.sqrt(max(0,1-y*y));a=i*2.39996+seed;k=rr*(.82+.36*g.rand());L.append(ell((c[0]+np.cos(a)*q*r*.80,c[1]+y*r*ry*.80,c[2]+np.sin(a)*q*r*.80),(k,k*.92,k)))
    return L
yes=lambda y0,y1:(lambda V,N:np.clip(.58*smoothst(y0,y1,V[:,1])+.42*smoothst(-.1,.95,N[:,1])-.10,0,1))
def agac(k):
    c=[(0,2.62,0),(-.72,2.12,.22),(.74,2.18,.05),(.08,2.02,.70),(-.05,2.15,-.62),(.12,3.22,-.05)] if k==0 else [(0,2.35,0),(-.58,2.05,.28),(.60,2.12,.18),(.0,3.05,-.02),(-.08,2.1,-.55)]
    r=[.86,.58,.60,.54,.54,.58] if k==0 else [.86,.56,.56,.62,.54];L=[]
    for i,(q,w) in enumerate(zip(c,r)):L+=puff(q,w,9 if i==0 else 7,w*.44,i+k*7,-.55)
    fo=U(.10,*L);P=[P1(fo,(-1.7,1.2,-1.6),(1.8,4.2,1.7),86,1500,'y1','y2',yes(1.5,3.7),R=.55,s=1.5)]
    g=[curve([(0,-.1,0),(.07,.7,0),(-.03,1.8,.03)],[.27,.20,.17,.20],10)]+[curve([(np.cos(a)*.08,.42,np.sin(a)*.08),(np.cos(a)*.26,.10,np.sin(a)*.26),(np.cos(a)*.50,-.06,np.sin(a)*.50)],[.13,.11,.05],6) for a in(.4,2.3,4.3)]+[curve([(0,1.2,.02),(.22,1.6,.1),(.42,2.0,.12)],[.09,.075,.06],6)]
    P.append(P1(U(.07,*g),(-.7,-.15,-.7),(.8,2.1,.7),64,360,'g1','g2',lambda V,N:np.clip(.45+.35*np.sin(np.arctan2(V[:,2],V[:,0])*5+V[:,1]*2.4),0,1),aof=U(0,U(.07,*g),fo),R=.5));return P
def cam_():
    P=[];fs_=[]
    for i in range(4):
        y=.95+i*.60;r=1.06-i*.235
        def f(p,y=y,r=r,i=i):
            a=np.arctan2(p[...,2],p[...,0]);q=np.hypot(p[...,0],p[...,2]);h=np.clip((p[...,1]-(y-.38))/1.02,0,1);R=r*np.maximum(1-h,0)**.82*(1+.075*np.cos(a*7+i*.9)*(1-h))+.02;b=(y-.38)+.10*np.cos(a*7+i*.9)*np.clip(q/r,0,1);return smax(smax((q-R)*.62,(b-p[...,1])*.8,.12),p[...,1]-y-.66,.08)
        fs_.append(f)
    fo=U(.05,*fs_);P.append(P1(fo,(-1.25,.35,-1.25),(1.25,3.75,1.25),92,1200,'c1','c2',lambda V,N:np.clip(.45*smoothst(.6,3.4,V[:,1])+.55*smoothst(0,.95,N[:,1])-.08,0,1),R=.45,s=1.5))
    P.append(P1(cone((0,-.1,0),(0,.85,0),.20,.15),(-.3,-.2,-.3),(.3,.95,.3),24,90,'g1','g2',.4,aof=lambda p:np.minimum(cone((0,-.1,0),(0,.85,0),.20,.15)(p),fo(p))));return P
def cali():
    L=[]
    for i,(x,z,r) in enumerate([(0,0,.46),(-.40,.10,.33),(.42,.04,.35),(.10,.34,.31),(-.06,-.30,.32)]):L+=puff((x,r*.72,z),r,7,r*.42,i+20,-.2)
    return [P1(U(.05,*L),(-.95,-.05,-.85),(.95,1.15,.85),62,620,'y1','y2',yes(.05,.85),R=.32,s=1.5)]
def kaya():
    g=np.random.RandomState(5);n=g.randn(16,3);n/=np.linalg.norm(n,axis=1,keepdims=True);n[:,1]=np.abs(n[:,1])*1.0;d=.62+.24*g.rand(16)
    def f(p):
        o=ell((0,.25,0),(1.05,.80,.92))(p)
        for a,b in zip(n.astype(np.float32),d):o=smax(o,p@a-b,.10)
        return smax(o,-p[...,1]-.12,.05)
    return [P1(f,(-1.2,-.2,-1.1),(1.2,1.2,1.1),40,220,'k1','k2',lambda V,N:smoothst(-.1,.9,N[:,1]),R=.3)]
def saman():
    f=lambda p:np.maximum(rbox((0,.34,0),(.74,.34,.46),.13)(p),-1)+.010*np.sin(p[...,0]*46+np.sin(p[...,1]*21)*1.6)*np.cos(p[...,1]*33+p[...,2]*9)
    P=[P1(f,(-.85,-.05,-.56),(.85,.78,.56),64,520,'s1','s2',lambda V,N:np.clip(.35+.35*N[:,1]+.25*np.sin(V[:,0]*30+V[:,1]*17),0,1),R=.2)]
    for x in(-.34,.34):P.append(P1(lambda p,x=x:smax(np.abs(rbox((0,.34,0),(.755,.355,.475),.13)(p))-.022,np.abs(p[...,0]-x)-.045,.01),(x-.12,-.08,-.6),(x+.12,.8,.6),60,420,'s3','s3',0,R=.1))
    return P
def kamyon(): # +x öne bakar, zemin y=0
    P=[];b=lambda f,lo,hi,res,tr,*a,**k:P.append(P1(f,lo,hi,res,tr,*a,**k))
    sh=smoothst
    cab=U(.10,rbox((.62,.98,0),(.50,.50,.66),.20),rbox((1.18,.72,0),(.50,.27,.56),.20)) # kabin + burun
    win=lambda p:np.minimum(np.minimum(rbox((1.10,1.18,0),(.20,.205,.47),.09,(0,0,-.12))(p),rbox((.64,1.18,0),(.27,.19,1.0),.09)(p)),9)
    arch=lambda p:np.minimum(np.hypot(p[...,0]-1.12,p[...,1]-.33)-.40,np.hypot(p[...,0]+1.05,p[...,1]-.33)-.40)
    body=lambda p:smax(cab(p),-smax(arch(p),.40-np.abs(p[...,2]),.02),.03)
    b(sub(body,lambda q:np.maximum(win(q),-(cab(q)+.055)),.03),(.0,.36,-.8),(1.78,1.58,.8),92,1100,'c','cl',lambda V,N:np.clip(.5*sh(.3,.95,N[:,1])+.18*sh(.9,1.4,V[:,1]),0,1),.45,R=.3)
    b(lambda p:off(rbox((.62,.98,0),(.50,.50,.66),.20),-.045)(p),(.05,.8,-.8),(1.2,1.5,.8),50,260,'cm','ch',lambda V,N:np.clip((V[:,1]-1.02)*2.4+V[:,0]*.15,0,1)*.8,1.,R=.05)
    # tavan şeridi, ızgara, farlar, tampon
    b(rbox((1.70,.70,0),(.05,.16,.36),.05),(1.6,.5,-.45),(1.8,.9,.45),30,90,'gr','gr',0,.4)
    for z in(-.12,.12):b(rbox((1.735,.70,z),(.03,.11,.03),.02),(1.68,.55,z-.06),(1.8,.85,z+.06),20,40,'mt','mt',0,.6)
    for z in(-.43,.43):b(ell((1.66,.76,z),(.09,.115,.115)),(1.5,.6,z-.2),(1.8,.95,z+.2),26,120,'fa','fa',0,1.);b(torus((1.665,.76,z),.115,.028,(0,0,np.pi/2)),(1.55,.58,z-.2),(1.8,.95,z+.2),30,130,'mt','mt',0,.7)
    b(rbox((1.70,.43,0),(.075,.075,.68),.06),(1.55,.3,-.75),(1.85,.55,.75),46,120,'mt','mt',0,.6)
    # çamurluklar
    for z in(-1,1):
        for x in(1.12,-1.05):
            f=lambda p,x=x,z=z:smax(smax(np.abs(np.hypot(p[...,0]-x,p[...,1]-.33)-.42)-.055,np.abs(p[...,2]-z*(.60 if x>0 else .72))-(.15 if x>0 else .075),.05),.30-p[...,1],.04);b(f,(x-.55,.2,z*.6-.2),(x+.55,.9,z*.6+.2),56,420,'c','cl',lambda V,N:sh(.2,.95,N[:,1])*.7,.45,R=.12)
    # kasa: şasi, taban, ahşap yanlar
    b(rbox((-.62,.50,0),(1.02,.09,.62),.05),(-1.75,.36,-.75),(.5,.65,.75),54,100,'sa','sa',0)
    for z in(-.66,.66):
        for j in range(2):b(rbox((-.80,.71+j*.22,z),(.96,.085,.045),.035),(-1.85,.55+j*.22,z-.1),(.3,.87+j*.22,z+.1),60,90,'w1','w2',lambda V,N:np.clip(.4+.3*np.sin(V[:,0]*5+V[:,1]*9)+.3*N[:,1],0,1),R=.1)
        for x in(-1.60,-.80,.02):b(rbox((x,.80,z*1.055),(.055,.27,.035),.03),(x-.1,.45,z*1.055-.08),(x+.1,1.12,z*1.055+.08),28,60,'w3','w3',0,R=.1)
    for x in(-1.72,.10):
        for j in range(2):b(rbox((x,.71+j*.22,0),(.045,.085,.66),.035),(x-.1,.55+j*.22,-.75),(x+.1,.87+j*.22,.75),50,80,'w1','w2',.45,R=.1)
    return P
def tl(pr,n,k,k2=None,gl=0):
    V,N,F=lathe(pr,n);V,N=[X[:,[0,2,1]]*A(1,-1,1) for X in(V,N)];N_=vnorm(V,F)
    if (N_*(V-V.mean(0))).sum()<0:F=F[:,::-1];N_=-N_
    p=Part(V.astype(np.float32),N_,F,k,k2 or k,0,gl,'body');p.ao=np.ones(len(V),np.float32);return p
def teker():
    P=[]
    a=.125;P.append(tl([(.20,-a),(.29,-a),(.335,-a*.62),(.345,0),(.335,a*.62),(.29,a),(.20,a)],26,'la'))
    P.append(tl([(.21,-.10),(.205,-.135),(.12,-.125),(.0,-.12)],20,'ja',None,.3));P.append(tl([(.0,.12),(.12,.125),(.205,.135),(.21,.10)],20,'ja',None,.3))
    P.append(P1(ell((0,0,0),(.065,.065,.165)),(-.1,-.1,-.2),(.1,.1,.2),22,80,'mt','mt',0,.6,R=.02));return P
PARCA=dict(agac0=lambda:agac(0),agac1=lambda:agac(1),cam=cam_,cali=cali,kaya=kaya,saman=saman,kamyon=kamyon,teker=teker)
