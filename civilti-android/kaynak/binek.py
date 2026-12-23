# devekuşu: binek (dünya ölçüsü, ayak y=0, +z ön)
from cevre import *
DB=['govde','boyun','bas','uylR','bacR','uylL','bacL','kuyr']
DJ=dict(govde=(0,.80,0),boyun=(0,.98,.34),bas=(0,1.50,.60),uylR=(.17,.72,-.02),bacR=(.19,.44,-.06),kuyr=(0,.92,-.40))
def deve(q=1.):
    P=[];n=lambda k:int(k*q)+24
    def ad(f,lo,hi,res,tr,k1,k2=None,t=None,gl=0,bone='govde',aof=None):
        V,N,F=mesh(f,lo,hi,res,n(tr));tt=0 if t is None else t(V,N);p=Part(V,N,F,k1,k2 or k1,tt,gl,bone);a=ao(aof or bod,V,N,.22,6,1.2);p.ao=np.clip(a*(.76+.24*smoothst(-.6,.9,N[:,1])),0,1);P.append(p);return p
    g=np.random.RandomState(3)
    tuy=[ell((.30*np.sin(a)*np.cos(b),.80+.20*np.sin(b),-.04+.42*np.cos(a)*np.cos(b)),(.13,.11,.14)) for a,b in ((g.uniform(0,6.28),g.uniform(-.7,.8)) for _ in range(34))]
    bod=U(.07,ell((0,.82,-.02),(.34,.30,.45)),*tuy)
    ad(bod,(-.56,.35,-.72),(.56,1.3,.68),76,1500,'dg','dg2',lambda V,N:np.clip(.15+.6*N[:,1],0,1))
    # kanat ve kuyruk: beyaz kabarık tüy
    for s in(-1,1):ad(U(.03,*[ell((s*(.37+.02*i%2),.80-.03*i,-.10-.10*i),(.075,.12,.13)) for i in range(4)]),(min(0,s*.6),.45,-.7),(max(0,s*.6),1.1,.2),44,360,'dw','dw')
    ad(U(.03,*[ell((np.sin(a)*.13,1.02+.09*np.cos(a),-.50-.03*abs(a)),(.085,.13,.10)) for a in(-1.4,-.7,0,.7,1.4)]),(-.4,.75,-.8),(.4,1.35,-.25),44,360,'dw','dw',bone='kuyr')
    # boyun: iki kemikli eğri
    bo=curve([(0,.90,.28),(0,1.02,.52),(0,1.22,.44),(0,1.52,.58)],[.135,.095,.078,.088],14)
    p=ad(bo,(-.25,.7,.05),(.25,1.7,.85),70,520,'dp','dp2',lambda V,N:np.clip(.5+.5*N[:,1],0,1));w=smoothst(.88,1.10,p.V[:,1]);p.bone=('govde','boyun',w)
    ad(lambda p:torus((0,1.03,.44),.118,.052,(.95,0,0))(p)+.010*np.sin(np.arctan2(p[...,0],p[...,2]-.44)*9),(-.26,.85,.2),(.26,1.22,.7),48,340,'dw','dw',bone='boyun')
    he=U(.05,ell((0,1.56,.62),(.135,.125,.15)),ell((0,1.52,.70),(.10,.085,.10)));he=sub(sub(he,ell((.105,1.585,.70),(.06,.075,.05)),.03),ell((-.105,1.585,.70),(.06,.075,.05)),.03)
    ad(he,(-.22,1.36,.42),(.22,1.76,.88),52,420,'dp','dp2',lambda V,N:np.clip(.4+.5*N[:,1],0,1),bone='bas',aof=he)
    ad(U(.02,ell((0,1.515,.80),(.085,.030,.10)),ell((0,1.535,.76),(.07,.03,.07))),(-.14,1.44,.62),(.14,1.6,.94),36,170,'bk','bk2',lambda V,N:smoothst(1.52,1.49,V[:,1]),.2,'bas',aof=he)
    ad(ell((0,1.478,.775),(.07,.020,.085)),(-.12,1.43,.64),(.12,1.52,.88),28,70,'bk2',None,None,.1,'bas',aof=he)
    for i,a in enumerate((-.5,0,.5)):ad(curve([(np.sin(a)*.02,1.66,.60),(np.sin(a)*.09,1.76,.56),(np.sin(a)*.13,1.80,.48)],[.022,.024,.006],5),(-.2,1.6,.4),(.2,1.9,.7),36,50,'dg','dg2',lambda V,N:N[:,1]*0+.5,bone='bas',aof=he)
    for s in(-1,1):
        C=A(s*.098,1.585,.685);R=rotm(0,s*.55,0);E=A(.058,.072,.066)
        def put(a,o,k,gl,k2=None,t=0,M=None,sg=(5,14)):
            U3,Fx=sph(max(3,int(sg[0]*max(q,.95))),max(12,int(sg[1]*max(q,.95))),a);X=U3 if M is None else U3@M.T;W=(X*(E+o))@R.T+C;Nn=X/E;Nn/=np.linalg.norm(Nn,axis=1,keepdims=True);p=Part(W.astype(np.float32),(Nn@R.T).astype(np.float32),Fx,k,k2,t(U3) if callable(t) else t,gl,'bas');P.append(p)
        ir=rotm(-.04,-s*.22,0);put(1.8,0,'wh',1,sg=(7,18));put(.86,.004,'e',1,'e2',lambda u:np.clip(.45-u[:,1],0,1),ir);put(.58,.008,'pu',1,M=ir);put(.22,.011,'hl',1,M=rotm(-.36,-.30,0)@np.eye(3) if 0 else ir@rotm(-.36,-.30,0))
        put(1.45,.010,'dp',0,M=rotm(-np.pi/2-1.02,0,0),sg=(6,14))
        for a0 in(.2,.6,1.0):
            p0=C+(np.array([s*.030,.066+.0*a0,.035-.03*a0]));p1=p0+np.array([s*.022,.018,.016-.02*a0]);ad(curve([p0,p1],[.0065,.002],2),np.minimum(p0,p1)-.03,np.maximum(p0,p1)+.03,24,24,'pu',bone='bas',aof=he)
    # bacak
    for s in(-1,1):
        S='R' if s>0 else 'L';th=cone((s*.17,.72,-.02),(s*.19,.47,-.05),.135,.070);ad(th,(min(0,s*.4),.35,-.25),(max(0,s*.4),.92,.2),40,240,'dp','dp2',lambda V,N:np.clip(.4+.4*N[:,1],0,1),bone='uyl'+S)
        sh=U(.02,cone((s*.19,.45,-.055),(s*.19,.09,-.02),.050,.038),ell((s*.19,.45,-.055),.056),curve([(s*.19,.07,-.03),(s*.17,.06,.09),(s*.165,.035,.19)],[.046,.050,.036],5),curve([(s*.20,.06,-.02),(s*.27,.05,.05),(s*.285,.03,.11)],[.036,.036,.026],4));sh=inter(sh,lambda p:.0-p[...,1],.01)
        ad(sh,(min(0,s*.4),-.03,-.2),(max(0,s*.4),.56,.3),52,360,'dp2','dp',lambda V,N:np.clip(.3+.3*N[:,1],0,1),bone='bac'+S)
    # eyer
    sd=inter(off(bod,.035),lambda p:np.maximum(np.abs(p[...,2]+.02)-.24,.86-p[...,1]),.03);ad(sd,(-.5,.7,-.4),(.5,1.3,.4),56,420,'ey','ey')
    ad(inter(off(bod,.048),lambda p:np.maximum(np.abs(np.abs(p[...,2]+.02)-.235)-.028,.85-p[...,1]),.012),(-.5,.7,-.4),(.5,1.3,.4),60,420,'go','go',None,.5)
    ad(U(.04,ell((0,1.17,-.22),(.17,.075,.06)),ell((0,1.15,.18),(.12,.06,.05))),(-.3,1.0,-.4),(.3,1.35,.35),40,220,'ey','ey')
    ad(lambda p:torus((0,1.17,.51),.090,.016,(.35,0,0))(p),(-.16,1.05,.36),(.16,1.3,.66),36,110,'go','go',None,.5,'boyun',aof=bo)
    return P
if __name__=='__main__':
    import sys,time,blend as B
    from t_hum import shade
    S=B.srgb;pl=dict(dg=S('#4a4458'),dg2=S('#7a7390'),dw=S('#fff6ea'),dp=S('#f7b7a6'),dp2=S('#ffd3c4'),bk=S('#ffb43a'),bk2=S('#e07b1a'),wh=S('#ffffff'),hl=S('#ffffff'),pu=S('#1a1016'),e=S('#7a4a26'),e2=S('#7a4a26')*2.2,ey=S('#e8445a'),go=S('#ffc23a'))
    B.HIZ=1;B.reset();B.studio()
    for i,(q,r,x) in enumerate(((1.,.6,-.95),(1.,2.2,.9))):
        PP=deve(q);print(sum(len(p.F) for p in PP));R=rotm(0,r,0)
        for p in PP:c=pl[p.k1]+(pl[p.k2]-pl[p.k1])*p.t[:,None];B.obj(p.V@R.T+A(x,0,0),p.N@R.T,p.F,shade(np.clip(c,0,1),p.ao),p.gl)
    B.cam((0,1.6,8),(0,.95,0),15.5);B.render('/home/claude/sk/d.png',900,540,16,look='N',exp=-.05)
