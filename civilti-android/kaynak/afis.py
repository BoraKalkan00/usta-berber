# açılış görseli: 1080x2340 dikey
import sys;from sahne import *
from bird import palette
KB=dict(yesil=dict(b='#46c04f',h='#ffdf3a',w='#f6ee8a',m='#3a4722',k='#3d6df0',t='#1f63c4',ce='#6f8ff5'),mavi=dict(b='#3da9f5',h='#ffffff',w='#f3f7ff',m='#3a4763',k='#5a45d6',t='#1f4fb0',ce='#6f8ff5'),
 pembe=dict(b='#f2517a',h='#ffe9ee',w='#ffd7df',m='#8d2c4b',k='#ffb02e',t='#b02856',acc='flower',ac='#ffffff'),sari=dict(b='#ffcf2f',h='#ffe866',w='#fff6bd',m='#e0a010',k='#ff9a6b',t='#ffe680',acc='bow',ac='#ff6fae'),mor=dict(b='#8a58ec',h='#fff8ff',w='#ece2ff',m='#4d3b88',k='#4322b8',t='#3a269f',acc='cap',ac='#ffb84d'),
 kont=dict(b='#37304a',h='#463d5a',w='#6b6084',m='#1d1828',k='#8a45e0',t='#241e33',e='#c22a3a',acc='bow',ac='#d92b3a',ce='#5a5068'))
def kur_(on=1):
    B.reset();ortam()
    # zemin: hafif dalgalı çimen + patika
    n=150;gx=np.linspace(-16,16,n);gz=np.linspace(-26,7,n);X,Z=np.meshgrid(gx,gz,indexing='ij');Y=.05*np.sin(X*1.1)+.05*np.sin(Z*.8+X*.4)+np.clip((-Z-13)*.16,0,2.2)+np.clip((np.abs(X)-4)*.10,0,1.2);V=np.stack([X,Y-.02,Z],-1).reshape(-1,3).astype(np.float32);q=np.arange(n*n).reshape(n,n);F=np.concatenate([np.stack([q[:-1,:-1],q[:-1,1:],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[1:,:-1]],-1).reshape(-1,3)])
    px=.55*np.sin(V[:,2]*.42);d=np.abs(V[:,0]-px)/(.62+.07*np.maximum(0,V[:,2]+8));t=smoothst(1.15,.85,d)[:,None];g=.5+.5*np.sin(V[:,0]*2.1+1)*np.sin(V[:,2]*1.7);c=(S('#6fb33a')*(1-g[:,None]*.4)+S('#a6d24a')*g[:,None]*.4)*(1-t)+S('#f0d49a')*t;B.obj(V,vnorm(V,F),F,c,0,M=B.mat('cim',.9,0,sheen=0))
    konak(-25.,.70,.9)
    for k,x,z,s,r,y1,y2 in((0,-4.6,-21,1.25,0,'#3f8f32','#b6dc4e'),(1,4.7,-21.5,1.3,1,'#4a9a35','#c4e257'),(0,-7.4,-27,1.9,2,'#357f3a','#9ad04e'),(1,7.6,-27,2.0,.5,'#357f3a','#9ad04e'),(1,-2.65,-9.5,.92,.8,'#4f9f36','#cbe65a'),(0,2.75,-10,.94,1.9,'#4f9f36','#cbe65a')):agacHi(k,(x,0,z),r,s,y1,y2)
    for x,z,s,r in((-1.75,-3.2,.95,0),(1.85,-3.4,1.0,1),(-2.4,-6.4,1.2,2),(2.5,-6.6,1.25,3),(-1.9,-14.5,1.1,1),(2.0,-15,1.1,2),(-1.35,-.75,.55,.4),(1.42,-.9,.58,1.7)):parca(cali_hi(),CP,(x,-.02,z),r,s,B.mat('yaprak',.7,.10))
    g=np.random.RandomState(7);cs=['#ff7fae','#ffffff','#ffd23a','#b98aff','#ff8a5c']
    for i in range(54):
        z=g.uniform(-7,.3);x=(.95+g.uniform(0,.9)+(-z)*.16)*(1 if i%2 else -1)+.25*np.sin(z*.42);cicek((x,0,z),cs[i%5],g.uniform(.75,1.1),g.uniform(-.6,.6),-.25)
    for x,z,s,r in((-1.32,-1.7,1.12,.30),(-1.85,-2.6,1.28,.2),(1.40,-1.8,1.12,-.3),(1.95,-2.9,1.3,-.2)):gunebakan((x,0,z),s,r)
    for p,s,k in(((-6.8,19.5,-52),3.4,1),((7.4,23.0,-54),3.8,2),((-3.5,29.0,-55),2.6,3),((8.6,13.2,-50),2.6,4)):bulut(p,s,k)
def yon(y,z): # +y ve +z yönlerinden dönüş
    y=np.array(y,float);y/=np.linalg.norm(y);z=np.array(z,float);z-=y*(z@y);z/=np.linalg.norm(z);return np.stack([np.cross(y,z),y,z],1).astype(np.float32)
HN=lambda s:(s*.505,.462,.05)
def on_():
    # çocuk: ağı omzunda, öbür elinde mavi kuş
    o=dict(LOOKS[0]);w=insan(o,1.,arms=dict(L=(.80,-.52,-.35,1.75),R=(2.05,.30,.0,.55)),legs=dict(L=(.04,.06,.02),R=(-.10,.16,.10)),hipR=(0,.10,-.05),hipT=(-.015,-.012,0),spR=(-.04,.08,.10),hdR=(-.12,.24,-.12),lid=.03,brow=.014,look=(.14,.12),pos=(-.50,0,.30),ry=.10,sc=1.12,hatR=-.05)
    file_(w('foreL',HN(-1),D=yon((-.30,.80,-.42),(.35,.3,.8))))
    p,_=w('foreR',HN(1))(np.zeros((1,3),np.float32),np.zeros((1,3),np.float32));p=p[0];kus(KB['mavi'],1.,(p[0]+.0,p[1]+.075,p[2]+.02),(0,-.55,.02),.29,hd=(-.02,-.10,-.14),lid=.03,jaw=.55,look=(-.12,-.05))
    # kız: sepet kolunda, öbür eli sevinçle yüzünde
    g=dict(LOOKS[4],skin='#ffcfab');w=insan(g,1.,arms=dict(L=(.22,-.56,-.62,1.30),R=(.42,-.42,-.10,1.05)),legs=dict(L=(-.06,.10,.06),R=(.05,.05,0)),hipR=(0,-.12,.05),hipT=(.015,-.008,0),spR=(-.02,-.10,-.06),hdR=(-.08,-.26,.14),lid=.02,brow=.016,look=(-.14,.10),swing=(.05,.10),pos=(.55,0,.16),ry=-.14,sc=1.06)
    p,_=w('foreR',HN(1))(np.zeros((1,3),np.float32),np.zeros((1,3),np.float32));p=p[0];M=rotm(0,.35,.04)*1.0;sepet(lambda V,N:((V*.92-A(0,.55,0))@M.T+A(*p)+A(.0,.02,.02),N@M.T))
def ikon(px,spp):
    B.reset();B.world('#8fcbf5','#fff0cf',.9);n=420;gx=np.linspace(-3,3,n);X,Y=np.meshgrid(gx,gx,indexing='ij');V=np.stack([X,Y+1.2,np.full_like(X,-5)],-1).reshape(-1,3).astype(np.float32);q=np.arange(n*n).reshape(n,n);F=np.concatenate([np.stack([q[:-1,:-1],q[1:,:-1],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[:-1,1:]],-1).reshape(-1,3)])
    a=np.arctan2(V[:,0],V[:,1]-1.0);rr=np.hypot(V[:,0],V[:,1]-1.0);t=smoothst(-.05,.05,np.sin(a*9))[:,None];c=S('#ffa81a')*(1-t)+S('#ffcb30')*t;c=c*1.18+(S('#fff0a8')-c)*np.exp(-(rr/1.5)**2)[:,None]*.8;B.obj(V,None,F,c,0,M=isik(None,1.0))
    B.light('SUN',(-3,5,5),4.2,.1,(1,.92,.78));B.light('AREA',(3.5,2,4),60,3,(.75,.87,1));B.light('AREA',(-2.5,4,-3),260,2,(1,.86,.62),(0,1,0));B.light('AREA',(3,3,-3),260,2,(.8,.9,1),(0,1,0))
    kus({**KB['mavi']},1.,(.10,-.62,0),(0,-.38,.06),1.,open_=.0,hd=(-.10,-.06,.10),lid=.0,jaw=1.0,look=(.10,.06))
    B.cam((0,1.0,7.4),(.05,.74,0),11.4);B.render('/home/claude/sk/ikon.png',px,px,spp,look='N',exp=-.05)
def yer(x,z):return .05*np.sin(x*1.1)+.05*np.sin(z*.8+x*.4)-.02-.012
def genis(w,h,spp):
    kur_();on_();k=lambda a,x,z,ry,sc,**q:kus(KB[a],1.,(x,yer(x,z),z),(0,ry,0),sc,**q)
    k('pembe',-2.62,.35,.45,.34,hd=(-.14,.2,-.14),lid=.04,jaw=.5);k('sari',-1.55,.75,.25,.34,hd=(-.14,.35,.14),lid=.04,jaw=.3);k('yesil',-3.35,-.1,.5,.36,hd=(-.10,.1,.1),lid=.05)
    kus(KB['kont'],1.,(1.12,2.06,-1.6),(.2,-.45,-.1),.36,open_=1,flap=.35,fly=.7,pitch=.5,lid=.40,look=(-.2,-.1))
    B.cam((-1.45,1.35,8.0),(-1.45,1.12,0),20.0,dof=(7.8,2.8));B.render('/home/claude/sk/genis.png',w,h,spp,look='N',exp=-.02)
def ucan(ad,BD,ry,n=10,px=420,spp=36):
    for i in range(n):
        B.reset();B.world('#8fcbf5','#fff0cf',1.0);B.light('SUN',(-3.6,5.2,4.6),4.4,.07,(1,.90,.72));B.light('AREA',(3.5,2.4,4.5),60,3,(.75,.87,1));B.light('AREA',(2.5,4.5,-4.5),300,3,(1,.86,.62),(0,1,0))
        u=2*np.pi*i/n;fl=.95*np.sin(u)+.15*np.sin(2*u);kus(BD,1.,(0,-.04*np.sin(u-.9),0),(-.12,ry,.05*np.sin(u)),1.,open_=1,flap=fl,fly=.45,pitch=.55,lid=.42 if ad=='kont' else .04,jaw=.45 if ad!='kont' else 0,hd=(-.06+.05*np.sin(u-.6),ry*-.25,.05*np.sin(u-.4)),look=(0,0),tail=.10*np.sin(u-1.2))
        B.cam((0,1.05,12),(0,1.02,0),13.2);B.render(f'/home/claude/sk/u_{ad}_{i}.png',px,px,spp,alpha=True,look='N',exp=-.02)
if __name__=='__main__':
    a=sys.argv[1];t=time.time()
    if a=='on':
        B.HIZ=1;kur_();on_();B.cam((0,1.45,8.3),(0,2.04,0),31.5);B.render('/home/claude/sk/k.png',378,820,10,look='N',exp=-.02);ikon(420,16);genis(900,440,10);B.cam;ucan('yesil',KB['yesil'],.45,1,300,12)
    if a in('afis','hep'):kur_();on_();B.cam((0,1.45,8.3),(0,2.04,0),31.5,dof=(8.05,2.6));B.render('/home/claude/sk/afis.png',1080,2340,40,look='N',exp=-.02);print('afis',round(time.time()-t),flush=True)
    if a in('ikon','hep'):ikon(1024,56);print('ikon',round(time.time()-t),flush=True)
    if a in('genis','hep'):genis(1600,800,40);print('genis',round(time.time()-t),flush=True)
    if a in('ucan','hep'):
        for ad,ry in(('yesil',.50),('pembe',-.50),('mor',-.35)):ucan(ad,KB[ad],ry);print(ad,round(time.time()-t),flush=True)
        ucan('kont',KB['kont'],-.45,10,460);print('kont',round(time.time()-t),flush=True)
