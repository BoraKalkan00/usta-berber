# yumuşak birleşimli heykel kütüphanesi: y yukarı, +z ön
import numpy as np
from skimage.measure import marching_cubes
import fast_simplification as fs
A=lambda *v:np.array(v,np.float32)
def rotm(rx=0,ry=0,rz=0):
    cx,sx,cy,sy,cz,sz=np.cos(rx),np.sin(rx),np.cos(ry),np.sin(ry),np.cos(rz),np.sin(rz)
    X=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]);Y=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]);Z=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
    return (Z@Y@X).astype(np.float32)
def ell(c,r,rot=None):
    c=A(*c);r=A(*(r if hasattr(r,'__len__') else (r,r,r)));M=None if rot is None else rotm(*rot)
    def f(p):
        q=p-c
        if M is not None:q=q@M
        a=np.sqrt(((q/r)**2).sum(-1));b=np.sqrt(((q/(r*r))**2).sum(-1));return a*(a-1)/np.maximum(b,1e-6)
    return f
def cone(a,b,r1,r2): # yuvarlak uçlu koni
    a=A(*a);b=A(*b);ba=b-a;l2=float(ba@ba)+1e-9;rr=r1-r2;a2=l2-rr*rr;il=1/l2
    def f(p):
        pa=p-a;y=pa@ba;z=y-l2;w=pa*l2-y[...,None]*ba;x2=(w*w).sum(-1);y2=y*y*l2;z2=z*z*l2;k=np.sign(rr)*rr*rr*x2
        o=(np.sqrt(np.maximum(0,x2*a2*il))+y*rr)*il-r1
        m1=np.sign(z)*a2*z2>k;m2=np.sign(y)*a2*y2<k
        return np.where(m1,np.sqrt(x2+z2)*il-r2,np.where(m2,np.sqrt(x2+y2)*il-r1,o))
    return f
def rbox(c,h,r,rot=None):
    c=A(*c);h=A(*h);M=None if rot is None else rotm(*rot)
    def f(p):
        q=p-c
        if M is not None:q=q@M
        q=np.abs(q)-h+r;return np.sqrt((np.maximum(q,0)**2).sum(-1))+np.minimum(q.max(-1),0)-r
    return f
def torus(c,R,r,rot=None,sy=1):
    c=A(*c);M=None if rot is None else rotm(*rot)
    def f(p):
        q=p-c
        if M is not None:q=q@M
        x=np.sqrt(q[...,0]**2+q[...,2]**2)-R;return np.sqrt(x*x+(q[...,1]/sy)**2)-r
    return f
def smin(a,b,k):
    if k<=0:return np.minimum(a,b)
    h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*h*k/6
def smax(a,b,k):return -smin(-a,-b,k)
def U(k,*F):
    def f(p):
        d=F[0](p)
        for g in F[1:]:d=smin(d,g(p),k)
        return d
    return f
def sub(a,b,k=0):return lambda p:smax(a(p),-b(p),k)
def inter(a,b,k=0):return lambda p:smax(a(p),b(p),k)
def off(a,o):return lambda p:a(p)-o
def mir(f):return lambda p:f(p*A(1,1,1)*np.stack([np.sign(p[...,0])+(p[...,0]==0),np.ones_like(p[...,0]),np.ones_like(p[...,0])],-1))
def bez(P,n=8):
    P=[np.array(q,float) for q in P];L=len(P);out=[]
    from math import comb
    for i in range(n+1):
        t=i/n;out.append(sum(comb(L-1,j)*(1-t)**(L-1-j)*t**j*P[j] for j in range(L)))
    return out
def curve(P,R,n=8,k=None,flat=None): # R: yarıçap profili, flat: (eksen, oran) ile yassı kesit
    Q=bez(P,n);rad=np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(R)),R);C=[cone(Q[i],Q[i+1],rad[i],rad[i+1]) for i in range(n)]
    def f(p):
        d=C[0](p)
        for g in C[1:]:d=np.minimum(d,g(p))
        return d
    if flat is None:return f
    ax,s=flat;ax=np.array(ax,np.float32);ax/=np.linalg.norm(ax);c=np.mean(Q,0).astype(np.float32)
    def tr(p):q=p-c;return q+((1/s-1)*(q@ax))[...,None]*ax+c
    Q=[tr(np.array(q,np.float32)[None])[0] for q in Q];C[:]=[cone(Q[i],Q[i+1],rad[i],rad[i+1]) for i in range(n)]
    return lambda p:f(tr(p))*min(1,s*1.4)
def grad(f,V,e=.0025):
    g=np.empty_like(V)
    for i in range(3):
        d=np.zeros(3,np.float32);d[i]=e;g[:,i]=f(V+d)-f(V-d)
    return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def mesh(f,lo,hi,res=96,tris=800,proj=2):
    lo=A(*lo);hi=A(*hi);h=float((hi-lo).max())/res;n=np.ceil((hi-lo)/h).astype(int)+1
    g=np.stack(np.meshgrid(*[lo[i]+h*np.arange(n[i]) for i in range(3)],indexing='ij'),-1).astype(np.float32)
    D=np.empty(g.shape[:3],np.float32)
    for i in range(0,n[0],16):D[i:i+16]=f(g[i:i+16])
    V,F,_,_=marching_cubes(D,0,spacing=(h,h,h));V=(V+lo).astype(np.float32);F=F[:,::-1].astype(np.int32)
    if tris and len(F)>tris*1.1:
        hac=lambda V,F:abs(float((np.cross(V[F[:,0]],V[F[:,1]])*V[F[:,2]]).sum()))+1e-9
        v0=hac(V.astype(np.float64)-V.mean(0),F);ok=False
        for ag in(2,3,4,5,6,8):
            W,G=fs.simplify(V,F,target_count=tris,agg=ag)
            if abs(hac(W.astype(np.float64)-V.mean(0),G)/v0-1)>.12 and ag>2:break
            V2,F2=W.astype(np.float32),G;ok=True
            if len(F2)<=tris*1.15:break
        if len(F2)>tris*1.3 and res>9:return mesh(f,lo,hi,int(res*.78),tris,proj)
        V,F=V2,F2
    for _ in range(proj):
        N=grad(f,V);V=V-N*np.clip(f(V),-h*2,h*2)[:,None]*.9
    N=grad(f,V)
    # yön denetimi
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];fn=np.cross(b-a,c-a)
    if (fn*N[F[:,0]]).sum()<0:F=F[:,::-1]
    return V,N,F
def ao(f,V,N,R=.22,n=6,s=1.5):
    o=np.zeros(len(V),np.float32);w=1.;W=0
    for i in range(1,n+1):
        d=R*(i/n)**1.5;o+=w*np.maximum(0,d-f(V+N*d))/d;W+=w;w*=.82
    return np.clip(1-s*o/W,0,1)
