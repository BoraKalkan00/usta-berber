import sys,time,os;sys.path.insert(0,'.')
from poz import *
import bpy
S=B.srgb
def yap(f,lo,hi,res,tr,c,gl=0,M=None,ao_=True,tf=None,c2=None,t=None,R=.3):
    V,N,F=mesh(f,lo,hi,res,tr);a=np.clip(ao(f,V,N,R,5,1.1)*(.8+.2*smoothst(-.5,.9,N[:,1])),0,1) if ao_ else np.ones(len(V));c=S(c)[None].repeat(len(V),0) if isinstance(c,str) else c
    if c2:tt=t(V,N)[:,None];c=c+(S(c2)-c)*tt
    if tf:V,N=tf(V,N)
    return B.obj(V.astype(np.float32),N,F,shade(c,a),gl,M=M)
def parca(P,PL,pos,ry=0,sc=1.,M=None):
    R=rotm(0,ry,0)
    for p in P:c=PL[p.k1]+(PL[p.k2]-PL[p.k1])*p.t[:,None];B.obj((p.V*sc)@R.T+A(*pos),p.N@R.T,p.F,shade(np.clip(c,0,1),p.ao),p.gl,M=M)
CP={k:S(v) for k,v in dict(y1='#3f8f32',y2='#b6dc4e',g1='#6b4028',g2='#a8703f',c1='#1f6b46',c2='#74c35c',k1='#8d8a94',k2='#cfcbd0',s1='#d9a63c',s2='#f7d873',s3='#c85a3c').items()}
def agacHi(k,pos,ry,sc,y1='#3f8f32',y2='#b6dc4e',n=9000):
    global PARCA;import cevre
    P=[]
    for p in cevre.agac(k) if n<3000 else agac_hi(k,n):P.append(p)
    parca(P,{**CP,'y1':S(y1),'y2':S(y2)},pos,ry,sc,B.mat('yaprak',.7,.10))
_ah={}
def agac_hi(k,n):
    if k in _ah:return _ah[k]
    import cevre;o=cevre.P1
    def P1(f,lo,hi,res,tr,*a,**kw):return o(f,lo,hi,int(res*1.7),tr*6,*a,**kw)
    cevre.P1=P1
    try:_ah[k]=cevre.agac(k)
    finally:cevre.P1=o
    return _ah[k]
def cali_hi():
    if 'c' in _ah:return _ah['c']
    import cevre;o=cevre.P1;cevre.P1=lambda f,lo,hi,res,tr,*a,**kw:o(f,lo,hi,int(res*1.7),tr*7,*a,**kw)
    try:_ah['c']=cevre.cali()
    finally:cevre.P1=o
    return _ah['c']
# ---- konak ----
def konak(z=-9.,sc=1.,y0=0):
    T=lambda V,N:((V*sc)+A(0,y0,z),N)
    y=lambda f,lo,hi,res,tr,c,**k:yap(f,lo,hi,res,tr,c,tf=T,**k)
    duv=B.mat('duvar',.75,.05)
    y(rbox((0,1.65,0),(2.5,1.75,1.5),.16),(-2.8,-.2,-1.8),(2.8,3.6,1.8),70,1800,'#fff1dc',M=duv,R=.6)
    y(rbox((0,4.25,-.1),(1.65,.95,1.15),.14),(-2,3.1,-1.5),(2,5.4,1.3),60,1200,'#fff1dc',M=duv,R=.6)
    for yy,h,r in((3.45,(2.72,.13,1.72),.10),(5.2,(1.82,.12,1.32),.09),(.12,(2.62,.22,1.62),.10)):y(rbox((0,yy,0 if yy<5 else -.1),h,r),(-3,yy-.4,-2),(3,yy+.4,2),80,900,'#f4775c')
    # altın kubbe
    alt=B.mat('altin',.28,.0,coat=.4);R0=1.42;H=1.95
    for i in range(14):
        a=i*2*np.pi/14;c_,s_=np.sin(a),np.cos(a);y(curve([(c_*R0,5.3,s_*R0*.8-.1),(c_*R0*1.12,6.3,s_*R0*.9-.1),(c_*R0*.62,7.25,s_*R0*.5-.1),(0,7.35,-.1)],[.042,.042],12),(-1.8,5.2,-1.6),(1.8,7.5,1.4),110,900,'#ffc53a',gl=.35,ao_=False,M=alt)
    for yy,r in((5.42,1.44),(6.1,1.43)):y(lambda p,yy=yy,r=r:torus((0,yy,0),r,.055)(np.stack([p[...,0],p[...,1],(p[...,2]+.1)/.8],-1))*.85,(-1.7,yy-.2,-1.5),(1.7,yy+.2,1.3),110,1200,'#ffc53a',gl=.35,ao_=False,M=alt)
    y(U(.05,ell((0,7.5,-.1),(.24,.24,.24)),cone((0,7.6,-.1),(0,8.0,-.1),.10,.03)),(-.4,7.1,-.5),(.4,8.2,.3),50,500,'#ffc53a',gl=.35,ao_=False,M=alt)
    # kuleler
    for s in(-1,1):
        x=s*3.35;y(lambda p:np.maximum(smax(np.hypot(p[...,0]-x,p[...,2]+.2)-1.12,np.abs(p[...,1]-1.6)-1.75,.10),-9),(x-1.4,-.3,-1.6),(x+1.4,3.6,1.2),60,1200,'#fff1dc',M=duv,R=.6)
        rf=lambda p:(np.hypot(p[...,0]-x,p[...,2]+.2)-np.interp(p[...,1],[3.2,3.45,4.0,4.8,5.6,5.75],[1.42,1.42,.95,.52,.16,.02]))*.6
        rr_=lambda p:smax(rf(p)+.012*np.sin(np.arctan2(p[...,0]-x,p[...,2]+.2)*16),3.32-p[...,1],.06);y(rr_,(x-1.7,3.1,-1.9),(x+1.7,5.9,1.5),90,3000,'#2fb3bf',c2='#7fe0df',t=lambda V,N:np.clip((V[:,1]-3.3)/2.6,0,1)*.7);y(ell((x,5.85,-.2),.19),(x-.3,5.5,-.5),(x+.3,6.2,.1),40,400,'#ffc53a',gl=.35,ao_=False,M=alt)
        pen(T,x,1.9,1.0);
    for x in(-1.55,1.55):pen(T,x,1.85,1.52)
    for x in(-.75,.75):pen(T,x,4.25,1.08,.8)
    # kapı
    d=lambda p:np.minimum(rbox((0,1.0,1.5),(.55,1.0,.10),.06)(p),smax(np.hypot(p[...,0],p[...,1]-1.95)-.55,np.abs(p[...,2]-1.5)-.10,.03));fr=lambda p:np.minimum(rbox((0,1.0,1.47),(.70,1.05,.10),.06)(p),smax(np.hypot(p[...,0],p[...,1]-1.98)-.70,np.abs(p[...,2]-1.47)-.10,.03))
    y(fr,(-.9,-.2,1.2),(.9,2.9,1.8),70,900,'#ffffff');y(d,(-.7,-.1,1.3),(.7,2.7,1.8),60,900,'#1f9aa6');y(ell((.34,1.05,1.64),.07),(.2,.9,1.5),(.5,1.2,1.8),20,120,'#ffc53a',gl=.6)
    for i in range(3):y(rbox((0,.36-i*.16,1.9+i*.32),(1.1+i*.16,.10,.30),.05),(-1.7,-.2,1.4),(1.7,.6,3.1),70,500,'#f6dcc0')
def pen(T,x,yc,z,k=1.):
    w,h=.40*k,.52*k;a=lambda o,d:(lambda p:np.minimum(rbox((x,yc-.1,z),(w+o,h+o,d),.03)(p),smax(np.hypot(p[...,0]-x,p[...,1]-(yc-.1+h))-(w+o),np.abs(p[...,2]-z)-d,.02)))
    b=((x-1,yc-1.2,z-.3),(x+1,yc+1.4,z+.4))
    yap(a(.10,.10),*b,60,700,'#ffffff',tf=T);V,N,F=mesh(a(0,.125),*b,56,500);c=S('#6fc3ea')+(S('#fff3cf')-S('#6fc3ea'))*np.clip((V[:,1]-yc+.6)/1.4,0,1)[:,None];v,n=T(V,N);B.obj(v,n,F,c,.8)
    yap(U(0,rbox((x,yc+.1,z+.12),(.028,h+.35,.03),.02),rbox((x,yc,z+.12),(w,.028,.03),.02)),*b,56,300,'#ffffff',tf=T,ao_=False);yap(rbox((x,yc-.1-h-.12,z+.1),(w+.2,.07,.16),.05),*b,50,300,'#f4775c',tf=T)
def cicek(pos,col,sc=1.,ry=0,tilt=0):
    R=rotm(tilt,ry,0);tf=lambda V,N:((V*sc)@R.T+A(*pos),N@R.T)
    yap(U(.02,*[ell((np.cos(i*1.2566)*.075,.32+np.sin(i*1.2566)*.075,.02),(.062,.062,.026)) for i in range(5)]),(-.16,.15,-.05),(.16,.5,.1),34,300,col,tf=tf,ao_=False);yap(ell((0,.32,.045),(.040,.040,.028)),(-.06,.25,0),(.06,.4,.09),18,80,'#ffc93a',tf=tf,ao_=False);yap(curve([(0,0,0),(.02,.16,0),(0,.30,.01)],[.016,.014],5),(-.06,-.02,-.06),(.08,.34,.06),40,90,'#4f9f3c',tf=tf,ao_=False)
def gunebakan(pos,sc=1.,ry=0,tilt=.15):
    R=rotm(tilt,ry,0);tf=lambda V,N:((V*sc)@R.T+A(*pos),N@R.T);H=1.25;pf=[]
    for l,(n,r,ln) in enumerate(((13,.20,.17),(13,.18,.14))):
        for i in range(n):a=(i+.5*l)*2*np.pi/n;c=(np.cos(a)*(r+.09),H+np.sin(a)*(r+.09),.04+.03*l);V,N,F=mesh(ell(c,(ln*.62,.052,.020),(0,0,a)),(c[0]-.2,c[1]-.2,c[2]-.08),(c[0]+.2,c[1]+.2,c[2]+.08),40,160);t=np.clip((np.hypot(V[:,0],V[:,1]-H)-.16)/.22,0,1)[:,None];v,nn=tf(V,N);B.obj(v,nn,F,S('#f59a1e')*(1-t)+S('#ffd93a')*t)
    dk=lambda p:ell((0,H,.05),(.20,.20,.085))(p)+.006*np.sin(p[...,0]*90)*np.sin(p[...,1]*90);yap(dk,(-.26,H-.26,-.08),(.26,H+.26,.2),60,1800,'#6b3a1e',c2='#a8622c',t=lambda V,N:smoothst(.17,.05,np.hypot(V[:,0],V[:,1]-H)),tf=tf)
    yap(curve([(0,-.1,0),(.04,.6,-.03),(0,H,.0)],[.045,.034],8),(-.15,-.15,-.15),(.15,H,.1),70,260,'#4f9f3c',tf=tf,ao_=False)
    for s,yy in((-1,.45),(1,.68)):yap(lambda p:ell((0,0,0),(.20,.085,.024))((p-A(s*.21,yy+.06,.03))@rotm(.5,0,s*.5)),(min(0,s*.5),yy-.25,-.2),(max(0,s*.5),yy+.35,.25),46,260,'#5fb548',tf=tf,ao_=False)
def sepet(tf):
    w=lambda p:np.arctan2(p[...,0],p[...,2])
    f=lambda p:smax(np.abs(np.hypot(p[...,0],p[...,2])-(.185+(p[...,1])*.22))*.9-.014-.011*np.sign(np.sin(p[...,1]*72))*np.sin(w(p)*15),np.abs(p[...,1]-.11)-.125,.012);yap(f,(-.28,-.06,-.28),(.28,.28,.28),104,9000,'#e0a45c',c2='#a86a34',t=lambda V,N:(np.sin(V[:,1]*72)*np.sin(np.arctan2(V[:,0],V[:,2])*15)>0)*.55,tf=tf,R=.06)
    yap(lambda p:torus((0,.235,0),.237,.026)(p)+.005*np.sin(w(p)*26+p[...,1]*60),(-.3,.18,-.3),(.3,.3,.3),80,1800,'#c98544',tf=tf);yap(cone((0,-.0,0),(0,.02,0),.17,.17),(-.2,-.2,-.2),(.2,.2,.2),10,60,'#8a5a30',tf=tf) if 0 else None
    yap(curve([(-.235,.23,0),(-.22,.62,0),(.22,.62,0),(.235,.23,0)],[.020,.020],16),(-.3,.2,-.06),(.3,.6,.06),90,700,'#a86a34',tf=tf)
    g=np.random.RandomState(3)
    for i in range(13):
        a=i*2.4;r=.15*np.sqrt((i%7)/7);c=(np.cos(a)*r,.235+.05*(i>6)+.02*g.rand(),np.sin(a)*r);yap(ell(c,(.062,.060,.062)),np.array(c)-.08,np.array(c)+.08,22,220,['#e8384f','#f2566f','#ff7a5c'][i%3],gl=.25,tf=tf,ao_=False)
def file_(tf):
    yap(curve([(0,-.12,0),(0,.4,0),(0,.95,0)],[.026,.022],8),(-.06,-.2,-.06),(.06,1.0,.06),70,300,'#b9743a',tf=tf,ao_=False);yap(torus((0,1.20,0),.265,.026,(np.pi/2,0,0)),(-.32,.88,-.06),(.32,1.52,.06),90,1100,'#ffc42e',gl=.3,tf=tf,ao_=False)
    for i in range(12):a=i*np.pi/6;c,s_=np.cos(a),np.sin(a);yap(curve([(c*.26,1.2+s_*.26,0),(c*.24,1.2+s_*.24-.02,-.24),(c*.08,1.2+s_*.08-.05,-.42),(0,1.13,-.46)],[.0085,.0085],8),(-.3,.88,-.5),(.3,1.5,.03),110,260,'#ffffff',tf=tf,ao_=False)
    for z,r in((-.10,.255),(-.21,.225),(-.32,.165)):yap(torus((0,1.2-.02-(-z)*.08,z),r,.0075,(np.pi/2,0,0)),(-.3,.85,z-.04),(.3,1.5,z+.04),100,500,'#ffffff',tf=tf,ao_=False)
def bulut(pos,sc,seed):
    g=np.random.RandomState(seed);L=[ell((x*.55,abs(g.randn())*.06,g.randn()*.08),(r,r*.72,r*.7)) for x,r in((-1.6,.40),(-.95,.60),(-.15,.82),(.62,.70),(1.25,.50),(1.75,.34))]+[ell((x,y,.12),(r,r*.95,r*.8)) for x,y,r in((-.55,.46,.44),(.18,.66,.46),(.80,.42,.36))]
    V,N,F=mesh(lambda p:smax(U(.18,*L)(p),-.22-p[...,1],.12),(-2.3,-.5,-.9),(2.3,1.3,.95),84,5200);B.obj(V*sc+A(*pos),N,F,S('#ffffff')*np.array([.97,1.,1.06]),0,M=B.mat('bulut',.9,.3,sheen=0))
def isik(c,g=1.):
    m=bpy.data.materials.new('isik');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;e=n.new('ShaderNodeEmission');a=n.new('ShaderNodeAttribute');a.attribute_name='Col';l.new(a.outputs['Color'],e.inputs[0]);e.inputs[1].default_value=g;l.new(e.outputs[0],n['Material Output'].inputs[0]);return m
def gok(z=-60):
    n=560;gx=np.linspace(-34,34,n);gy=np.linspace(-8,40,n);X,Y=np.meshgrid(gx,gy,indexing='ij');V=np.stack([X,Y,np.full_like(X,z)],-1).reshape(-1,3).astype(np.float32);q=np.arange(n*n).reshape(n,n);F=np.concatenate([np.stack([q[:-1,:-1],q[1:,:-1],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[:-1,1:]],-1).reshape(-1,3)])
    u=np.clip((V[:,1]-4)/30,0,1)[:,None];c=S('#fff2c9')*1.15*(1-smoothst(0,.34,u))+S('#a6e2ff')*1.1*smoothst(0,.34,u);c=c*(1-smoothst(.25,1,u))+S('#2f95f0')*1.1*smoothst(.25,1,u)
    r=np.hypot(V[:,0]*1.0,V[:,1]-9);a=np.arctan2(V[:,0],V[:,1]-9);ry=smoothst(-.15,.35,np.sin(a*11))*np.clip(1-r/42,0,1)*.22;c=c+(S('#fff6d8')-c)*(ry[:,None]+.55*np.exp(-(r/9)**2)[:,None]);B.obj(V,None,F,np.clip(c,0,1.3),0,M=isik(None,1.0))
def ortam(genis=0):
    B.world('#8fcbf5','#fff0cf',1.0);gok()
    B.light('SUN',(-3.6,5.2,4.6),4.6,.07,(1,.90,.72));B.light('AREA',(3.5,2.4,4.5),80,3.5,(.75,.87,1));B.light('AREA',(2.5,4.5,-4.5),460,3,(1,.86,.62),(0,1,0))
