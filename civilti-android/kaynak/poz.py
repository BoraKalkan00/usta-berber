# yüksek çözünürlüklü modelleri kemiklerle duruşa sokar (oyundaki dur() ile aynı düzen)
from cevre import *;from acc import acc
from look import LOOKS,pal;import blend as B
AOC=np.array([.46,.24,.34])
def shade(c,a):a=a[:,None];return c*(a+(1-a)*AOC)
def Rx(a):return rotm(a,0,0)
def Ry(a):return rotm(0,a,0)
def Rz(a):return rotm(0,0,a)
def axang(ax,t):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);x,y,z=ax;K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]);return (np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K).astype(np.float32)
def goz(p,C,E,yaw,look): # bakış: göz küresi üstünde kayar, yüzeyden ayrılmaz
    s=1 if p.bone[-1]=='R' else -1;C=np.array(C)*A(s,1,1);E=A(*E);Q=Ry(s*yaw);U=((p.V-C)@Q)/E;r=np.linalg.norm(U,axis=1,keepdims=True);U=U@(Rx(-look[1])@Ry(look[0])).T;p.V=((U*E)@Q.T+C).astype(np.float32);p.V2=p.V;n=U/E;n/=np.linalg.norm(n,axis=1,keepdims=True);p.N=(n@Q.T).astype(np.float32);p.N2=p.N
class Sk:
    def __init__(s):s.b={}
    def add(s,n,par,piv,R,off=(0,0,0)): # piv: dinlenme konumu
        p=np.array(piv,np.float32)
        if par is None:M=(R,p+A(*off))
        else:PR,PT,pp=s.b[par];M=(PR@R,PR@(p-pp+A(*off))+PT)
        s.b[n]=(M[0],M[1],p)
    def tf(s,n,V,N):R,T,p=s.b[n];return (V-p)@R.T+T,N@R.T
def insan(o,q=1.,arms=None,legs=None,hipR=(0,0,0),hipT=(0,0,0),spR=(0,0,0),hdR=(0,0,0),lid=.06,brow=0,look=(0,0),swing=(0,0),pos=(0,0,0),ry=0,sc=1.,hatR=0):
    P=person(o,q);pl=pal(o);S=Sk();M3=lambda r:Rx(r[0])@Ry(r[1])@Rz(r[2])
    S.add('hip',None,J['hip'],M3(hipR),hipT);S.add('spine','hip',J['spine'],M3(spR));S.add('head','spine',J['head'],M3(hdR));S.add('brow','head',(0,1.3,.2),np.eye(3,dtype=np.float32),(0,brow,0));S.add('swing','head',(0,1.12,0),Rx(swing[0])@Rz(swing[1]));S.add('hat','head',(0,1.4,-.03),Rx(hatR))
    for s,n in((-1,'L'),(1,'R')):
        il,ya,ic,di=(arms or {}).get(n,(.1,-.6,0,.4));S.add('arm'+n,'spine',(s*J['armR'][0],*J['armR'][1:]),Rx(-il)@Ry(s*ic)@Rz(s*ya));S.add('fore'+n,'arm'+n,(s*J['foreR'][0],*J['foreR'][1:]),axang((-.7071,-.7071*s,0),di))
        f,z,k=(legs or {}).get(n,(0,.03,0));S.add('leg'+n,'hip',(s*J['legR'][0],*J['legR'][1:]),Rx(-f)@Rz(s*z));S.add('shin'+n,'leg'+n,(s*J['shinR'][0],*J['shinR'][1:]),Rx(k))
        C=HE*A(s,1,1);S.add('lid'+n,'head',C,Ry(s*HY)@Rx(-1.02+1.7*lid)@Ry(-s*HY));S.add('iris'+n,'head',C,np.eye(3,dtype=np.float32))
    G=Ry(ry);out=[]
    for p in P:
        if isinstance(p.bone,str) and p.bone[:4]=='iris':goz(p,HE,HR,HY,look)
        x,y=p.V[:,0],p.V[:,1];b=p.bone if not isinstance(p.bone,str) else (p.bone,p.bone,0.);a,c,w=b;w=np.broadcast_to(np.float32(w),(len(p.V),))
        if c=='leg':
            sd=['R','L'];V=np.zeros_like(p.V);N=np.zeros_like(p.N)
            for n,m in(('R',x>0),('L',x<=0)):
                h0=S.tf('hip',p.V,p.N);l0=S.tf('leg'+n,p.V,p.N);k0=S.tf('shin'+n,p.V,p.N);w2=smoothst(.31,.19,y)[:,None];ww=w[:,None];hi=(y>.35)[:,None]
                for O,i in((V,0),(N,1)):r=np.where(hi,h0[i]*(1-ww)+l0[i]*ww,l0[i]*(1-w2)+k0[i]*w2);O[m]=r[m]
        elif a=='hip' and c=='hip' and p.k1 in('st','wh2'):
            h0=S.tf('hip',p.V,p.N);R_=S.tf('legR',p.V,p.N);L_=S.tf('legL',p.V,p.N);ww=(.34*smoothst(.50,.36,y)*smoothst(0,.14,np.abs(x)))[:,None];V,N=[h0[i]*(1-ww)+np.where((x>0)[:,None],R_[i],L_[i])*ww for i in(0,1)]
        else:
            a0=S.tf(a,p.V,p.N)
            if a==c:V,N=a0
            else:b0=S.tf(c,p.V,p.N);ww=w[:,None];V,N=[a0[i]*(1-ww)+b0[i]*ww for i in(0,1)]
        N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6);c_=pl[p.k1]+(pl[p.k2]-pl[p.k1])*p.t[:,None]
        B.obj((V*sc)@G.T+A(*pos),N@G.T,p.F,shade(np.clip(c_,0,1),p.ao),p.gl,M=B.mat('ten',.50,.22) if p.k1=='sk' else B.mat('kumas',.68,.05) if p.k1 in('sh','sh2','pa','pa2','st','wh2','sc','ve','ap') else B.mat('sac',.42,.04) if p.k1 in('ha','br') else None)
    def world(n,q,R=np.eye(3,dtype=np.float32),D=None): # kemiğe bağlı nesne; D verilirse dünyadaki yönü odur
        Rb,T,pp=S.b[n]
        if D is not None:R=Rb.T@G.T@D
        return lambda V,N:((((V@R.T+A(*q)-pp)@Rb.T+T)*sc)@G.T+A(*pos),N@R.T@Rb.T@G.T)
    return world
KP={}
def kus(BD,q=1.,pos=(0,0,0),rot=(0,0,0),sc=.4,open_=0,flap=0,hd=(0,0,0),lid=.08,jaw=0,look=(0,0),fly=0,tail=0,body=0,pitch=0):
    pl=palette(BD);S=B.srgb;k=str(q)
    if k not in KP:KP[k]=build(q)
    P=list(KP[k]);P+=[x for a in(BD.get('acc'),'crest' if BD.get('crest') else None) if a for x in acc(a,q)]
    pl.update(e2=S(pl['e'])*2.2+.03,t2=S(pl['t'])*.5+S(pl['b'])*.5,mb=S(pl['m'])*.8+S(pl['b'])*.2,mc=S(pl['m'])*.8+S(pl['b'])*.2,a1=S(BD.get('ac','#ff5a4d')),a2=S('#fff4dc'),go=S('#ffc23a'),j1=S('#f04a68'),j2=S('#3fb8f5'));C=lambda k:pl[k] if not isinstance(pl[k],str) else S(pl[k])
    K=Sk();K.add('body',None,HB,Rx(body+fly*.62));K.add('head','body',(0,1.08,0),Rx(hd[0]-fly*.52)@Ry(hd[1])@Rz(hd[2]));K.add('jaw','head',(0,1.16,.42),Rx(jaw*.5));K.add('tail','body',(0,.42,-.42),Rx(fly*.3-tail));K.add('feet',None,(0,.3,0),Rx(fly*1.),(0,fly*.2,-fly*.1))
    for s,n in((-1,'L'),(1,'R')):
        E=EC*A(s,1,1);K.add('lid'+n,'head',E,Ry(s*EY)@Rx(-1.15+1.9*lid)@Ry(-s*EY));K.add('iris'+n,'head',E,np.eye(3,dtype=np.float32));fl=flap[0 if s<0 else 1] if hasattr(flap,'__len__') else flap;K.add('w'+n,'body',(s*.36,.98,-.03),Rz(s*open_*(fl*.85+.16))@Rx(-pitch*open_))
    G=Ry(rot[1])@Rx(rot[0])@Rz(rot[2])
    for p in P:
        if isinstance(p.bone,str) and p.bone[:4]=='iris' and any(look):import copy;p=copy.copy(p);goz(p,EC,ER,EY,look)
        V=p.V+(p.V2-p.V)*open_;N=p.N+(p.N2-p.N)*open_;c=C(p.k1)+(C(p.k2)-C(p.k1))*p.t[:,None];y=p.V[:,1]
        if p.bone is None:
            w=smoothst(.92,1.16,y)[:,None];a=K.tf('body',V,N);b=K.tf('head',V,N);V,N=[a[i]*(1-w)+b[i]*w for i in(0,1)]
            z=p.V[:,2];c=c+(1-c)*(.16*np.clip(1-np.hypot(p.V[:,0]*1.6,y-.62)*1.5,0,1)*(z>.12))[:,None]
        else:V,N=K.tf(p.bone if p.bone!='head' else 'head',V,N)
        N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6)
        B.obj((V*sc)@G.T+A(*pos),N@G.T,p.F,shade(np.clip(c,0,1),p.ao),p.gl,M=B.mat('tuy',.62,.03,sheen=.2) if p.bone is None else B.mat('kanat',.62,.02) if p.k1 in('mb','mc','t') else None)
