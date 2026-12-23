# insan heykeli: kocaman kafa, tombul el, kalın bot (ayak y=0, +z ön)
from bird import *
J=dict(hip=(0,.46,0),spine=(0,.62,0),head=(0,.87,0),armR=(.185,.795,0),foreR=(.325,.655,.0),legR=(.095,.44,0),shinR=(.105,.25,.01))
SM=lambda k,*f:U(k,*f)
m2=lambda f:(lambda p:f(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1))) # x aynası
# ---- baş ----
HE=np.array([.122,1.155,.232]);HR=(.080,.100,.100);HY=.26
def headf(kiz=0):
    c=SM(.12,ell((0,1.205,-.015),(.315,.30,.305)),ell((0,1.055,.045),(.275,.205,.245)),ell((0,.945,.12),(.11,.075,.09)),m2(ell((.165,1.035,.175),(.10,.085,.085))))
    c=SM(.05,c,ell((0,1.078,.318),(.050,.043,.048)))
    ear=sub(ell((.318,1.10,-.02),(.052,.085,.055),(0,.35,-.12)),ell((.352,1.105,.012),(.03,.055,.03),(0,.35,-.12)),.03)
    c=SM(.03,c,m2(ear));c=sub(c,m2(ell((.128,1.155,.318),(.092,.112,.06),(0,HY,0))),.06)
    return SM(.06,c,cone((0,.95,-.02),(0,.80,-.01),.085,.09))
def smile(w=.082,h=.066,n=26):
    P=[]
    for i in range(n):
        a=2*np.pi*i/n;x=np.cos(a);y=np.sin(a);P.append((w*np.sign(x)*abs(x)**.85,(y*.018+.018*x*x) if y>0 else y*h+.018*x*x))
    return P
def face(o,q=1.):
    kiz=o.get('kiz');P=[];hf=headf(kiz)
    V,N,F=mesh(hf,(-.42,.74,-.36),(.42,1.56,.42),100,int(2300*q));x,y,z=V.T
    bl=np.exp(-(((np.abs(x)-.20)/.075)**2+((y-1.035)/.055)**2))*(z>0)*.75+np.exp(-((x/.05)**2+((y-1.075)/.045)**2))*(z>.2)*.35
    P.append(Part(V,N,F,'sk','bl',np.clip(bl,0,1),.0,'head'))
    for s in(-1,1):
        R=rotm(0,s*HY,0);C=HE*A(s,1,1);E=A(*HR);S='R' if s>0 else 'L'
        def put(U3,Fx,k,gl,o_=0,bone='head',k2=None,t=0):
            W=(U3*(E+o_))@R.T+C;Nn=U3/E;Nn/=np.linalg.norm(Nn,axis=1,keepdims=True);P.append(Part(W.astype(np.float32),(Nn@R.T).astype(np.float32),Fx,k,k2,t,gl,bone))
        U3,Fx=sph(max(5,int(8*q)),max(12,int(24*q)),1.7);put(U3,Fx,'wh',1)
        ir=rotm(-.02,-s*.25,0)
        for a,k,o_,k2,tf in((.80,'e',.005,'e2',lambda u:np.clip(.45-u[:,1]*1.0,0,1)),(.50,'pu',.0085,None,None)):
            U3,Fx=sph(max(3,int(5*q)),max(12,int(24*q)),a);put(U3@ir.T,Fx,k,1,o_,'iris'+S,k2,0 if tf is None else tf(U3/np.sin(a)*.8))
        for (hx,hy),a in(((-.27,.36),.20),((.25,-.30),.09)):
            U3,Fx=sph(2,max(8,int(12*q)),a);put(U3@rotm(-hy,hx,0).T@ir.T,Fx,'hl',1,.0115,'iris'+S)
        U3,Fx=sph(max(6,int(9*q)),max(14,int(24*q)),1.6);put(U3@rotm(-np.pi/2,0,0).T,Fx,'sk',0,.014 if q>.7 else .026,'lid'+S,'la',np.where(U3[:,2]<.10,1.,0.))
        # kaş: yüzeye oturan kalın tutam
        by=1.312 if not kiz else 1.318;bp=[(s*.060,by+.012,.30),(s*.125,by+(.034 if not kiz else .038),.285),(s*.205,by-.022,.225)];th=[.020,.0265,.012] if not kiz else [.011,.0175,.007]
        bf=curve(bp,th,8);
        def onsurf(p):return p-0
        BQ=bez(bp,8);BQ=np.array(BQ,np.float32)
        for _ in range(12):BQ=BQ-grad(hf,BQ)*hf(BQ)[:,None]
        rad=np.interp(np.linspace(0,1,9),np.linspace(0,1,3),th);C_=[cone(BQ[i],BQ[i+1],rad[i],rad[i+1]) for i in range(8)]
        V,N,F=mesh(U(.004,*C_),(min(s*.02,s*.27),1.2,.1),(max(s*.02,s*.27),1.4,.4),56,int(170*q)+30);P.append(Part(V,N,F,'br','br',0,0,'brow'))
        if kiz: # kirpik
            for a0,ln in((.95,.050),(.62,.052),(.32,.046)):
                b0=np.array([np.sin(.55+(.95-a0)*.55),np.cos(.95)*.9+ (a0-.6)*.55,0]);b0[2]=np.sqrt(max(.05,1-b0[0]**2-b0[1]**2));b0/=np.linalg.norm(b0);p0=(b0*(E+.004))@rotm(0,HY,0).T+HE;dd=np.array([.75,.45*a0+.1,.12]);dd/=np.linalg.norm(dd);p1=p0+dd*ln
                fl=curve([p0,(p0+p1)/2+np.array([0,-.006,.004]),p1],[.0085,.007,.002],4);V,N,F=mesh(fl,p0-.07,p0+.09,40,int(60*q)+20);V=V*A(s,1,1);N=N*A(s,1,1);F=F if s>0 else F[:,::-1];P.append(Part(V,N,F,'la','la',0,.1,'lid'+S if 0 else 'head'))
    # ağız
    mw,mh=o.get('ag',(.080,.062));pl=smile(mw,mh);c0=(0,.992,.30)
    V,N,F,R=patch(hf,pl,c0,(0,-.12,1),n=4,o=.0015);P.append(Part(V,N,F,'mo','mo',0,.1,'head'))
    te=[(np.cos(a)*mw*.88,(.018*np.cos(a)**2+.012)*(1 if np.sin(a)>0 else 0)+(-.013+.018*np.cos(a)**2)*(1 if np.sin(a)<=0 else 0)) for a in np.linspace(0,2*np.pi,30,endpoint=False)];V,N,F,R=patch(hf,te,c0,(0,-.12,1),n=3,o=.004);P.append(Part(V,N,F,'wh','wh',0,.6,'head'))
    tg=[(np.cos(a)*mw*.52,np.sin(a)*mh*.34) for a in np.linspace(0,2*np.pi,16,endpoint=False)];V,N,F,R=patch(hf,tg,(0,.992-mh*.60,.30),(0,-.12,1),n=2,o=.003);P.append(Part(V,N,F,'to','to',0,.3,'head'))
    return P,hf
# ---- saç ----
def clump(yaw0,a0,a1,r,yaw1=None,R=(.325,.315,.315),lift=.0,n=7,flat=.62,cy=1.20,prof=(.55,1,.92,.16),z0=-.02):
    yaw1=yaw0 if yaw1 is None else yaw1;P=[]
    for i in range(6):
        u=i/5;e=a0+(a1-a0)*u;y=yaw0+(yaw1-yaw0)*u;k=1+lift*np.sin(u*np.pi);P.append((np.sin(y)*np.cos(e)*R[0]*k,cy+np.sin(e)*R[1]*k,z0+np.cos(y)*np.cos(e)*R[2]*k))
    m=P[3];nx=np.array([m[0],m[1]-cy,m[2]-z0]);return curve(P,[r*v for v in prof],n,flat=(nx,flat))
def cap(R=(.332,.318,.325),front=.205,fz=.10):
    e=ell((0,1.205,-.02),R)
    def f(p): # yüz açıklığı
        d=e(p);x,y,z=p[...,0],p[...,1],p[...,2];g=np.minimum((1.205+front-y)*.8,(z-fz)*.8-(np.abs(x)*.15));low=(1.00+.10*np.clip((z+.1)*3,0,1))-y
        return smax(smax(d,g,.05),low,.05)
    return f
def hair(cut,hat=0):
    H=[cap()];k=.018
    if cut=='kisa': # yana taranmış, dağınık kısa
        for i,(y,a,b,r) in enumerate([(-.95,1.35,.52,.085),(-.55,1.42,.50,.10),(-.12,1.45,.56,.10),(.32,1.40,.60,.095),(.72,1.30,.62,.085)]):H.append(clump(y-.9,a,b,r,y+.35,lift=.10))
        for s in(-1,1):
            for j,(y,a,b,r) in enumerate([(1.25,.75,-.02,.075),(1.65,.6,-.30,.08),(2.1,.5,-.48,.08),(2.55,.45,-.55,.08)]):H.append(clump(s*y,a,b,r,s*(y+.1),lift=.05))
        H.append(clump(np.pi,.6,-.55,.09,lift=.05))
        H+= [clump(.2,1.2,1.75,.055,.5,R=(.36,.40,.36),lift=.1),clump(-.6,1.25,1.6,.045,-.9,R=(.35,.385,.35),lift=.1)] # tepede bir tutam
    if cut=='topuz':
        for i in range(12):y=-2.88+i*.524;H.append(clump(y,-.30 if abs(y)>1.55 else .50,1.35,.075,y*.9,lift=.05,prof=(.75,1,.9,.7)))
        H.append(SM(.05,ell((0,1.60,-.06),(.135,.12,.135)),torus((0,1.60,-.06),.085,.055,(.5,0,.3)),torus((0,1.61,-.06),.075,.05,(-.5,0,-.4))))
        for s in(-1,1):H.append(curve([(s*.27,1.27,.13),(s*.325,1.16,.12),(s*.30,1.03,.12)],[.03,.028,.006],6,flat=((1,0,.6),.6)))
    if cut=='orgu':
        for i,(y,a,b,r) in enumerate([(-1.05,1.3,.42,.08),(-.68,1.4,.40,.085),(-.32,1.45,.46,.085),(.05,1.45,.47,.085),(.42,1.42,.42,.085),(.78,1.38,.40,.085),(1.1,1.3,.38,.075)]):H.append(clump(y*.35,a,b,r,y,lift=.06))
        for s in(-1,1):
            for y in(1.45,1.95,2.45,2.95):H.append(clump(s*y*.8,1.1,-.35,.085,s*(y*.55+.75),lift=.04))
    if cut=='uzun':
        for i,(y,a,b,r) in enumerate([(-1.05,1.3,.40,.085),(-.62,1.42,.50,.09),(-.15,1.45,.55,.09),(.35,1.45,.50,.09),(.85,1.35,.42,.085)]):H.append(clump(y*.35+.35,a,b,r,y,lift=.07))
        for i in range(9):
            y=1.30+i*(2*np.pi-2.6)/8;x,z=np.sin(y),np.cos(y);H.append(curve([(x*.27,1.30,z*.27-.02),(x*.36,1.10,z*.34-.03),(x*.35,.90,z*.33-.05),(x*.30,.70,z*.30-.05+.02*np.sin(i*2.1))],[.07,.095,.085,.018],8,flat=((x,0,z),.62)))
    if cut=='at':
        for i in range(12):y=-2.88+i*.524;H.append(clump(y,-.32 if abs(y)>1.55 else .48,1.1,.075,y+ (0 if abs(y)>1.5 else .5),lift=.05,prof=(.75,1,.9,.6)))
    if cut=='kivircik':
        rng=np.random.RandomState(4);n=46
        for i in range(n):
            y=1-1.42*(i+.5)/n;r=np.sqrt(max(0,1-y*y));a=i*2.39996;x=np.cos(a)*r;z=np.sin(a)*r
            if z>.42 and y<.60 or y<-.12 and z>.12:continue
            rr=.078+.022*rng.rand();H.append(ell((x*.315,1.225+y*.315,z*.31-.03),(rr,rr*.95,rr)))
        k=.03
    if cut=='kir': # yaşlı usta: kısa, kabarık
        pass
    f=U(k,*H)
    return f
def ext(cut): # sallanan parçalar: (sdf, kutu, kemik, renk)
    L=[]
    if cut=='orgu':
        for s in(-1,1):
            B=[ell((s*(.345+.018*np.sin(i*.8)),1.00-i*.082,-.005+.012*i),(.066-.005*i,.056,.060-.004*i),(0,0,s*(.5 if i%2 else -.5))) for i in range(5)]
            L.append((U(.012,*B),(min(s*.2,s*.5),.55,-.15),(max(s*.2,s*.5),1.12,.2),'swing','ha',260));L.append((torus((s*.362,.628,.045),.036,.020,(0,0,0)),(min(s*.2,s*.5),.55,-.15),(max(s*.2,s*.5),.7,.2),'swing','ri',90));L.append((curve([(s*.362,.625,.045),(s*.375,.57,.055),(s*.36,.53,.06)],[.03,.045,.008],5),(min(s*.2,s*.5),.48,-.15),(max(s*.2,s*.5),.66,.2),'swing','ha',90))
    if cut=='at':
        L.append((U(.02,curve([(0,1.36,-.30),(0,1.44,-.48),(.03,1.18,-.56),(-.02,.92,-.46),(.0,.84,-.40)],[.06,.105,.115,.09,.012],10),curve([(.05,1.36,-.30),(.09,1.40,-.48),(.12,1.15,-.52),(.08,.98,-.44)],[.04,.07,.07,.01],8),curve([(-.05,1.36,-.30),(-.09,1.40,-.48),(-.11,1.18,-.52),(-.09,1.0,-.45)],[.04,.07,.07,.01],8)),(-.3,.75,-.8),(.3,1.65,-.15),'swing','ha',420));L.append((torus((0,1.37,-.32),.05,.028,(1.1,0,0)),(-.15,1.2,-.5),(.15,1.5,-.15),'head','ri',110))
    if cut=='topuz':L.append((torus((0,1.505,-.05),.085,.026),(-.2,1.4,-.25),(.2,1.6,.15),'head','ri',150))
    return L
# ---- gövde ----
T1=SM(.10,cone((0,.52,0),(0,.70,.0),.178,.150),ell((0,.52,.012),(.185,.13,.165)),m2(ell((.13,.755,0),(.085,.075,.09))))
LEG=m2(cone((.094,.42,0),(.106,.185,.008),.108,.098))
def body(o,q=1.):
    P=[];n=lambda k:int(k*q)+24;kiz=o.get('kiz')
    # gömlek
    V,N,F=mesh(T1,(-.32,.36,-.28),(.32,.90,.28),64,n(420));V,N,F=compact(V,N,F[(V[:,1]>.535)[F].any(1)]);P.append(Part(V,N,F,'sh','sh',0,0,('spine','hip',smoothst(.62,.46,V[:,1]))))
    # yaka
    col=torus((0,.845,.0),.098,.030,(.12,0,0),1.1);V,N,F=mesh(col,(-.2,.76,-.2),(.2,.93,.2),40,n(150));P.append(Part(V,N,F,'sh2','sh2',0,0,'spine'))
    # kollar
    for s in(-1,1):
        S='R' if s>0 else 'L';a=A(.17,.79,0);e=A(*J['foreR']);w=A(.452,.520,.035);mx=lambda X:X*A(s,1,1)
        sl=SM(.03,cone(a,a+(e-a)*.95,.086,.088));V,N,F=mesh(sl,(.03,.5,-.15),(.5,.95,.15),44,n(260));P.append(Part(mx(V),mx(N),F if s>0 else F[:,::-1],'sh','sh',0,0,('arm'+S,'fore'+S,smoothst(-.05,.05,(V-e)@((w-e)/np.linalg.norm(w-e))))))
        d=(e-a)/np.linalg.norm(e-a);cu=torus(a+(e-a)*.98,.066,.030,None);ang=np.arctan2(-d[0],d[1]);cu=torus(tuple(a+(e-a)*.98),.064,.030,(0,0,ang));V,N,F=mesh(cu,(.18,.5,-.15),(.5,.8,.15),36,n(170));P.append(Part(mx(V),mx(N),F if s>0 else F[:,::-1],'sh2','sh2',0,0,'fore'+S))
        fo=cone(e-d*.02,w,.062,.057);u=(w-e)/np.linalg.norm(w-e);h=w+u*.060;xx=A(u[1],-u[0],0);
        hand=SM(.028,ell(h,(.070,.082,.056),(0,0,np.arctan2(-u[0],u[1]))),*[curve([h+u*.03+A(0,0,z),h+u*.105+A(-.004,0,z*1.12),h+u*.128+A(-.030,-.022,z*1.1)],[.0325,.0315,.027],4) for z in(-.044,0,.044)],curve([h-u*.02+A(0,0,.035),h+u*.02+A(.004,.018,.085),h+u*.075+A(-.006,.010,.098)],[.033,.031,.025],5))
        f=SM(.03,fo,hand);V,N,F=mesh(f,(.24,.22,-.16),(.72,.75,.22),72,n(700));P.append(Part(mx(V),mx(N),F if s>0 else F[:,::-1],'gl' if o.get('glove') else 'sk','sk',0,0,'fore'+S))
    # pantolon ya da etek
    pan=SM(.05,inter(off(T1,.020),lambda p:p[...,1]-.565,.02),LEG)
    if o.get('bib'):
        bibr=lambda p:np.maximum(np.maximum(np.abs(p[...,0])-(.118-.10*np.maximum(0,p[...,1]-.62)),p[...,1]-.725),np.maximum(.48-p[...,1],.02-p[...,2]));pan=U(.02,pan,inter(off(T1,.024),bibr,.03))
    V,N,F=mesh(pan,(-.32,.10,-.28),(.32,.80,.28),84,n(900));x,y,z=V.T;w2=smoothst(.50,.36,y)
    lb=np.where(x>0,'legR','legL');P.append(Part(V,N,F,'pa','pa',0,0,('hip','leg',w2)))
    for s in(-1,1):
        S='R' if s>0 else 'L';V,N,F=mesh(torus((s*.107,.178,.008),.083,.030),(min(0,s*.3),.1,-.2),(max(0,s*.3),.26,.2),40,n(190));P.append(Part(V,N,F,'pa2','pa2',0,0,'shin'+S))
        if o.get('bib'):
            f=curve([(s*.088,.705,.165),(s*.115,.86,.10),(s*.115,.865,-.04),(s*.075,.70,-.17),(s*.03,.56,-.185)],[.024]*4,12)
            Q=np.array(bez([(s*.088,.705,.17),(s*.125,.93,.09),(s*.125,.92,-.07),(s*.06,.68,-.20),(s*.045,.55,-.19)],12),np.float32)
            for _ in range(8):Q=Q-grad(T1,Q)*(T1(Q)-.012)[:,None]
            f=U(.004,*[cone(Q[i],Q[i+1],.024,.024) for i in range(12)]);V,N,F=mesh(f,(min(0,s*.3),.5,-.3),(max(0,s*.3),1.0,.3),60,n(260));P.append(Part(V,N,F,'pa','pa',0,0,'spine'))
            c=Q[0];V,N,F=mesh(ell((c[0],c[1]+.0,c[2]+.018),(.028,.028,.015)),c-.05,c+.06,24,n(70));P.append(Part(V,N,F,'go','go',0,.5,'spine'))
        # bot
        bo=SM(.05,cone((s*.107,.17,.0),(s*.108,.08,.0),.072,.074),ell((s*.112,.068,.062),(.084,.066,.128)));bo=inter(bo,lambda p:.022-p[...,1],.015);V,N,F=mesh(bo,(min(0,s*.3),0,-.15),(max(0,s*.3),.22,.25),52,n(320));P.append(Part(V,N,F,'bo','bo2',smoothst(.10,.17,V[:,2]),.12,'shin'+S))
        so=inter(ell((s*.112,.04,.052),(.092,.12,.145)),lambda p:np.abs(p[...,1]-.022)-.022,.012);V,N,F=mesh(so,(min(0,s*.3),-.03,-.15),(max(0,s*.3),.1,.25),44,n(170));P.append(Part(V,N,F,'so','so',0,0,'shin'+S))
    if o.get('bib'): # cep
        pk=inter(off(T1,.036),lambda p:np.maximum(np.maximum(np.abs(p[...,0])-.058,np.abs(p[...,1]-.635)-.042),-p[...,2]),.02);V,N,F=mesh(pk,(-.1,.56,.05),(.1,.71,.28),36,n(130));P.append(Part(V,N,F,'pa2','pa2',0,0,'spine'))
    if o.get('skirt'):
        a_=lambda p:np.arctan2(p[...,0],p[...,2])
        def sk(p):
            r=np.sqrt(p[...,0]**2+p[...,2]**2);y=p[...,1];R=.185+(.565-y)*.62+.012*np.sin(a_(p)*11)*np.clip((.56-y)*6,0,1);return smax(np.abs(r-R)*.8-.016,np.maximum(y-.575,.335-y),.02)
        V,N,F=mesh(sk,(-.42,.28,-.42),(.42,.62,.42),84,n(900));P.append(Part(V,N,F,'st','st',0,0,('hip','hip',0)));hm=lambda p:smax(off(sk,.005)(p),p[...,1]-.372,.008);V,N,F=mesh(hm,(-.44,.28,-.44),(.44,.44,.44),84,n(620));P.append(Part(V,N,F,'wh2','wh2',0,0,('hip','hip',0)))
    if o.get('scarf'): # boyun fuları
        kn=lambda p:torus((0,.835,.0),.125,.046,(.10,0,0),.9)(p)+.006*np.sin(np.arctan2(p[...,0],p[...,2])*9+p[...,1]*30)
        V,N,F=mesh(kn,(-.25,.74,-.25),(.25,.93,.25),56,n(420));P.append(Part(V,N,F,'sc','sc',0,0,'spine'))
        tl=U(.012,ell((.055,.80,.165),(.036,.034,.030)),curve([(.055,.80,.17),(.085,.735,.195),(.105,.665,.195)],[.022,.040,.030],6,flat=((0,.2,1),.45)),curve([(.055,.80,.17),(.05,.725,.20),(.035,.655,.205)],[.022,.038,.026],6,flat=((0,.2,1),.45)))
        V,N,F=mesh(tl,(-.03,.58,.08),(.2,.88,.28),50,n(280));P.append(Part(V,N,F,'sc','sc2',smoothst(.70,.66,V[:,1]),0,'spine'))
    if o.get('vest'):
        vs=inter(off(T1,.026),lambda p:np.maximum(-(np.abs(p[...,0])-.055-.10*np.maximum(0,.80-p[...,1])*(1))*(p[...,2]>0)-(p[...,2]<=0)*1.,np.maximum(.50-p[...,1],p[...,1]-.835)),.022);V,N,F=mesh(vs,(-.34,.42,-.3),(.34,.95,.3),70,n(620));P.append(Part(V,N,F,'ve','ve',0,0,'spine'))
        for i in range(3):c=np.array([-.045 if 0 else .078,.72-i*.075,.0]);c[2]=.20;V,N,F=mesh(ell(tuple(c),(.016,.016,.010)),c-.03,c+.03,16,n(30));P.append(Part(V,N,F,'go','go',0,.5,'spine'))
    if o.get('apron'):
        ap=inter(off(SM(.05,T1,LEG),.034),lambda p:np.maximum(np.maximum(np.abs(p[...,0])-np.where(p[...,1]>.56,.115,.185),np.maximum(.30-p[...,1],p[...,1]-.735)),.03-p[...,2]),.025);V,N,F=mesh(ap,(-.3,.22,-.05),(.3,.85,.32),70,n(520));P.append(Part(V,N,F,'ap','wh2',smoothst(.345,.335,V[:,1]),0,('spine','hip',smoothst(.62,.46,V[:,1]))))
        V,N,F=mesh(torus((0,.80,.02),.128,.014,(.35,0,0)),(-.2,.7,-.2),(.2,.95,.22),50,n(130));P.append(Part(V,N,F,'ap','ap',0,0,'spine'))
    if o.get('belt'):
        V,N,F=mesh(torus((0,.540,.008),.212,.024,None,1.4),(-.3,.45,-.3),(.3,.62,.3),60,n(260));P.append(Part(V,N,F,'be','be',0,0,'hip'))
    return P
# ---- şapka ----
def lathe(pr,n,warp=None,ph=0):
    V=[];F=[];m=len(pr)
    for i,(r,y) in enumerate(pr):
        for j in range(n):a=2*np.pi*j/n+ph;V.append([np.sin(a)*r,y,np.cos(a)*r])
    V=np.array(V,np.float32)
    if warp:V=warp(V).astype(np.float32)
    for i in range(m-1):
        for j in range(n):k=(j+1)%n;a,b=i*n,(i+1)*n;F+=[[a+j,a+k,b+k],[a+j,b+k,b+j]]
    F=np.array(F,np.int32);return V,vnorm(V,F),F
def fl(V,F): # kapalı yüzeyin normallerini dışa çevir
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]
    if (np.cross(a,b)*c).sum()<0:F=F[:,::-1]
    return vnorm(V,F),F
def hatp(o,q=1.):
    P=[];k=o.get('hat');n=lambda v:int(v*q)+20;seg=max(16,int(44*q))
    if k=='hasir':
        T_=lambda V:V@rotm(-.27,0,.05).T+A(0,1.405,-.075)
        def rib(pts,m):
            Q=[];
            for i in range(m+1):
                u=i/m*(len(pts)-1);j=min(len(pts)-2,int(u));f=u-j;a,b=np.array(pts[j]),np.array(pts[j+1]);Q.append(a+(b-a)*f)
            return Q
        up=rib([(.505,-.040),(.455,-.024),(.40,-.010),(.345,.0),(.325,.06),(.315,.13),(.285,.19),(.20,.225),(.08,.235),(0.001,.236)],max(12,int(40*q)));dn=rib([(.345,-.03),(.40,-.040),(.455,-.056),(.505,-.074),(.517,-.057),(.505,-.040)],max(5,int(12*q)))
        pr=dn+up[1:];sgn=[((-1)**i) for i in range(len(pr))]
        if q>.7:pr=[(r+(0 if r<.02 else .0035*s*(1 if .30<r<.35 else 0)),y+(.0045*s if r>.35 or r<.30 else 0)) for (r,y),s in zip(pr,sgn)]
        def wv(V):
            r=np.hypot(V[:,0],V[:,2]);a=np.arctan2(V[:,0],V[:,2]);V=V.copy();V[:,1]+=np.clip(r-.36,0,1)*(.34*np.cos(a*2+.3)+.10*np.sin(a*3+1));return T_(V)
        V,N,F=lathe(pr,seg,wv);rr=np.hypot(*np.array(pr)[:,[0,0]].T);t=np.repeat([(i%2)*.55 for i in range(len(pr))],seg);P.append(Part(V,*fl(V,F),'hs','hs2',t,0,'hat'))
        bd=[(.352,.004),(.360,.012),(.350,.060),(.338,.070),(.320,.070)];V,N,F=lathe(bd,seg,T_);P.append(Part(V,*fl(V,F),'hb','hb',0,0,'hat'))
        # tüy
        for L,W,k1,k2,an in((.34,.062,'f1','f1b',(.55,-.35)),(.26,.050,'f2','f2b',(.95,-.2))):
            V,F,E,T=feather(L,W,max(6,int(9*q)),5);V[:,2]+=.10*(V[:,1]/L)**2;M,b0=frame((.335,.02,.03),(np.sin(an[0]),np.cos(an[0]),an[1]),(.8,-.2,.55));V=T_((V@M.T+b0).astype(np.float32));V=V.astype(np.float32);nn=vnorm(V,F);P.append(Part(V,nn,F,k1,k2,smoothst(.0,.25,E)*.0+smoothst(.25,.1,E)*.8,0,'hat'))
    if k=='bere':
        rb=lambda p:.007*np.sin(np.arctan2(p[...,0],p[...,2]+.03)*20)
        f=lambda p:smax(ell((0,1.27,-.035),(.352,.33,.345))(p)+rb(p),1.335-p[...,1]-.12*p[...,2],.03);V,N,F=mesh(f,(-.42,1.2,-.45),(.42,1.68,.4),80,n(900));P.append(Part(V,N,F,'hc','hc',0,0,'hat'))
        f=lambda p:torus((0,1.345,-.03),.318,.055,(-.12,0,0),1.15)(p)+rb(p);V,N,F=mesh(f,(-.45,1.2,-.46),(.45,1.5,.42),80,n(800));P.append(Part(V,N,F,'hc2','hc2',0,0,'hat'))
        rs=np.random.RandomState(2);bl=[ell((x*.05,1.625+y*.05,-.04+z*.05),.042) for x,y,z in rs.randn(9,3)/1.6];V,N,F=mesh(U(.02,ell((0,1.625,-.04),.075),*bl),(-.2,1.45,-.25),(.2,1.8,.17),40,n(240));P.append(Part(V,N,F,'hc2','wh2',.5,0,'hat'))
    if k=='sapka':
        f=lambda p:smax(ell((0,1.285,-.03),(.345,.285,.335))(p),1.325-p[...,1]-.10*p[...,2],.03);V,N,F=mesh(f,(-.42,1.2,-.45),(.42,1.68,.4),70,n(600));P.append(Part(V,N,F,'hc','hc',0,0,'hat'))
        f=lambda p:np.abs(p[...,1]-(1.345+.02-(p[...,0]**2)*1.4+(p[...,2]-.3)*-.16))*.85-.012;g=ell((0,1.34,.26),(.235,.30,.27));h=lambda p:smax(smax(f(p),g(p),.015),.10-p[...,2],.02);V,N,F=mesh(h,(-.3,1.15,.05),(.3,1.5,.58),64,n(420));P.append(Part(V,N,F,'hc2','hc2',0,0,'hat'))
        V,N,F=mesh(ell((0,1.575,-.03),(.03,.018,.03)),(-.06,1.5,-.1),(.06,1.62,.04),20,n(50));P.append(Part(V,N,F,'hc2','hc2',0,0,'hat'))
        V,N,F,R=patch(lambda p:ell((0,1.285,-.03),(.345,.285,.335))(p),[(np.cos(a)*.062,np.sin(a)*.062) for a in np.linspace(0,2*np.pi,20,endpoint=False)],(0,1.455,.25),(0,.45,1),n=2,o=.006,dome=.004);P.append(Part(V,N,F,'wh','wh',0,0,'hat'))
    if k=='tac':
        def f(p):
            a=np.arctan2(p[...,0],p[...,2]+.02);r=np.hypot(p[...,0],p[...,2]+.02);y=p[...,1]-1.46;top=.075+.075*np.maximum(0,np.cos(a*6))**1.5;return smax(np.abs(r-(.205+y*.28))-.016,np.maximum(y-top,-y-.03),.012)*.8
        V,N,F=mesh(f,(-.32,1.38,-.34),(.32,1.66,.30),84,n(900));P.append(Part(V,N,F,'go','go',0,.75,'hat'))
        for i in range(6):a=i*np.pi/3;c=np.array([np.sin(a)*.232,1.475,np.cos(a)*.232-.02]);V,N,F=mesh(ell(tuple(c),(.030,.033,.030)),c-.05,c+.05,20,n(60));P.append(Part(V,N,F,'j1' if i%2 else 'j2','wh',0,1,'hat'))
    if k=='kulak':
        cf=cap((.352,.342,.345),.185,.13);cf2=lambda p:smax(cf(p),.0*p[...,1]+(.93-p[...,1]),.03);ear=lambda s:SM(.02,curve([(s*.13,1.46,-.03),(s*.17,1.66,-.05),(s*.24,1.86,-.02)],[.06,.082,.035],7,flat=((0,0,1),.6)));V,N,F=mesh(U(.05,cf2,ear(1),ear(-1)),(-.45,.85,-.45),(.45,1.98,.4),100,n(1400));P.append(Part(V,N,F,'hc','hc',0,0,'hat'))
        for s in(-1,1):V,N,F=mesh(curve([(s*.14,1.53,.012),(s*.172,1.66,.004),(s*.222,1.79,.018)],[.026,.045,.018],6,flat=((0,0,1),.5)),(min(0,s*.35),1.4,-.1),(max(0,s*.35),1.9,.1),50,n(120));P.append(Part(V,N,F,'pi','pi',0,0,'hat'))
    if k=='kask':
        f=lambda p:smax(ell((0,1.235,-.02),(.372,.352,.365))(p),1.255-p[...,1]-.05*p[...,2],.02);V,N,F=mesh(f,(-.45,1.1,-.45),(.45,1.68,.42),72,n(620));P.append(Part(V,N,F,'hc','hc2',(np.abs(V[:,0])<.05)*1.,.7,'hat'))
        V,N,F=mesh(torus((0,1.27,-.02),.352,.026,(-.05,0,0)),(-.45,1.1,-.45),(.45,1.4,.42),70,n(320));P.append(Part(V,N,F,'hc2','hc2',0,.5,'hat'))
        gb=lambda s:ell((s*.115,1.43,.30),(.095,.066,.06),(-.45,s*.3,0))
        V,N,F=mesh(U(.03,off(gb(1),.018),off(gb(-1),.018)),(-.28,1.3,.12),(.28,1.56,.45),60,n(360));P.append(Part(V,N,F,'so2','so2',0,.2,'hat'))
        for s in(-1,1):V,N,F=mesh(ell((s*.115,1.435,.325),(.088,.058,.06),(-.45,s*.3,0)),(min(0,s*.28),1.3,.12),(max(0,s*.28),1.56,.45),40,n(160));P.append(Part(V,N,F,'cy','wh',np.clip((V[:,1]-1.42)*9,0,.7),1,'hat'))
    return P
def glasses(q=1.):
    P=[];n=lambda v:int(v*q)+20
    for s in(-1,1):V,N,F=mesh(lambda p:torus((0,0,0),.098,.0125,(np.pi/2,0,0))((p-A(s*.128,1.15,.335))@rotm(0,s*.18,0)),(min(s*.01,s*.3),1.0,.2),(max(s*.01,s*.3),1.3,.45),50,n(300));P.append(Part(V,N,F,'gz','gz',0,.4,'head'));V,N,F=mesh(curve([(s*.222,1.17,.31),(s*.31,1.175,.18),(s*.335,1.14,-.02)],[.011,.011],7),(min(0,s*.4),1.0,-.1),(max(0,s*.4),1.3,.4),60,n(90));P.append(Part(V,N,F,'gz','gz',0,.4,'head'))
    V,N,F=mesh(curve([(-.035,1.165,.35),(0,1.185,.362),(.035,1.165,.35)],[.011,.011],4),(-.08,1.1,.28),(.08,1.25,.42),40,n(40));P.append(Part(V,N,F,'gz','gz',0,.4,'head'));return P
def stache(q=1.):
    P=[]
    for s in(-1,1):V,N,F=mesh(curve([(0,1.028,.335),(s*.06,1.045,.335),(s*.135,1.005,.295),(s*.165,1.035,.26)],[.030,.042,.030,.006],7),(min(-s*.05,s*.25),.9,.2),(max(-s*.05,s*.25),1.12,.42),44,int(200*q)+20);P.append(Part(V,N,F,'ha','ha',0,0,'head'))
    return P
def person(o,q=1.):
    P,hf=face(o,q);h=hair(o['cut'],o.get('hat'));hat=o.get('hat')
    V,N,F=mesh(h,(-.52,.60,-.52),(.52,1.80,.50),124,int(3000*q))
    if hat and hat!='tac':
        lim={'hasir':1.46,'bere':1.41,'sapka':1.395,'kulak':1.20,'kask':1.335}[hat];z=V[:,2];yl=lim+((.27 if hat=='hasir' else .13)*z if hat!='kulak' else 0);keep=(V[:,1]<yl)[F].all(1);F=F[keep];V,N,F=compact(V,N,F);
        over=V[:,1]>yl_(lim,V,hat)-.10
    P.append(Part(V,N,F,'ha','ha2',np.clip(smoothst(1.05,1.55,V[:,1])*.55+.25*np.clip(N[:,1],0,1),0,1),0,'head'))
    for f,lo,hi,b,k,t in ext(o['cut']):V,N,F=mesh(f,lo,hi,52,int(t*q)+20);P.append(Part(V,N,F,k,'ha2' if k=='ha' else k,.25 if k=='ha' else 0,0,b))
    B=body(o,q);P+=B+hatp(o,q)
    if o.get('glass'):P+=glasses(q)
    if o.get('stache'):P+=stache(q)
    # ortam gölgesi: baş+saç+gövde birlikte
    allf=U(0,hf,h,T1,LEG);br=.0
    if hat=='hasir':allf=U(0,allf,lambda p:np.maximum(np.abs((p[...,1]-1.385-.27*(p[...,2]+.05)))-.02,np.hypot(p[...,0],p[...,2]+.05)-.49))
    for p in P:
        if p.bone and str(p.bone).startswith('iris') or p.k1 in('wh','mo','to','hl'):p.ao=np.ones(len(p.V),np.float32);p.ao=np.clip(.72+.28*smoothst(1.27,1.19,p.V[:,1]),0,1) if p.k1=='wh' and p.V[:,1].mean()>1.05 else p.ao;continue
        a=ao(allf,p.V,p.N,.24,6,1.2);gy=smoothst(-.4,.95,p.N[:,1]);p.ao=np.clip(a*(.80+.20*gy),0,1)
        if p.k1 in('hs','hb','hc','go'):p.ao=np.clip(.62+.38*smoothst(-.5,.6,p.N[:,1]),0,1)
    return P
def yl_(lim,V,hat):return lim
def compact(V,N,F):
    us=np.unique(F);mp=-np.ones(len(V),int);mp[us]=np.arange(len(us));return V[us],N[us],mp[F].astype(np.int32)
