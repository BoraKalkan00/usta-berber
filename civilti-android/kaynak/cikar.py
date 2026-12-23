# modelleri oyunun okuyacağı sanat.js dosyasına paketler
import sys,json,base64,time;sys.path.insert(0,'.')
from acc import *
from cevre import PARCA;from look import LOOKS
KEYS=[];BN=['hip','spine','head','armL','foreL','armR','foreR','legL','shinL','legR','shinR','lidL','lidR','brow','swing','hat']
BB=['body','head','jaw','lidL','lidR','irisL','irisR','wL','wR','tail','feet']
def ki(k):
    if k not in KEYS:KEYS.append(k)
    return KEYS.index(k)
MOD={};BUF=[];off=0
def put(a):
    global off;b=a.tobytes();pad=(-len(b))%4;BUF.append(b+b'\0'*pad);o=off;off+=len(b)+pad;return o
def module(name,P,bones,two=False,skin=False):
    V=np.concatenate([p.V for p in P]);N=np.concatenate([p.N for p in P]);n=len(V);F=[];o=0;K1=[];K2=[];TT=[];AO=[];GL=[];B1=[];B2=[];W=[]
    for p in P:
        m=len(p.V);F.append(p.F+o);o+=m;K1+=[ki(p.k1)]*m;K2+=[ki(p.k2)]*m;TT.append(p.t);AO.append(p.ao);GL.append(np.full(m,p.gl));x,y,z=p.V.T
        b=p.bone
        if b is None:b=('body','head',smoothst(.92,1.16,y))
        if isinstance(b,str):b=(b,b,0.)
        a,c,w=b;w=np.broadcast_to(np.float32(w),(m,)).copy();fix=lambda k:'head' if str(k).startswith('iris') and bones is BN else k
        if c=='leg':
            s=np.where(x>0,9,7);hi=y>.35;b1=np.where(hi,bones.index('hip'),s);b2=np.where(hi,s,s+1);w=np.where(hi,w,smoothst(.31,.19,y));
        elif a=='hip' and c=='hip' and (p.k1 in('st','wh2')):b1=np.zeros(m,int);b2=np.where(x>0,9,7);w=.34*smoothst(.50,.36,y)*smoothst(0,.14,np.abs(x))
        else:b1=np.full(m,bones.index(fix(a)));b2=np.full(m,bones.index(fix(c)))
        B1.append(b1);B2.append(b2);W.append(w)
    F=np.concatenate(F).astype(np.uint16);assert n<65536
    c=lambda L:np.concatenate(L);u8=lambda a:np.clip(np.round(np.asarray(a)*255),0,255).astype(np.uint8)
    q=lambda V:np.round(V*8192).clip(-32767,32767).astype(np.int16).T.copy();nq=lambda N:np.round(N*127).clip(-127,127).astype(np.int8).T.copy()
    m=dict(n=n,f=len(F),p=put(q(V)),q=put(nq(N)),i=put(F.ravel()),k=put(np.array(K1,np.uint8)),l=put(np.array(K2,np.uint8)),t=put(u8(c(TT))),a=put(u8(c(AO))),g=put(u8(c(GL))))
    m['b']=put(c(B1).astype(np.uint8));m['c']=put(c(B2).astype(np.uint8));m['w']=put(u8(c(W)))
    if two:m['P']=put(q(np.concatenate([p.V2 for p in P])));m['Q']=put(nq(np.concatenate([p.N2 for p in P])))
    MOD[name]=m;print(name,n,len(F))
def pick(P,f):return [p for p in P if f(p)]
if __name__=='__main__':
    t=time.time()
    # ---- kuşlar: büyük (kahraman) ve küçük (çayır), en küçük (kafes)
    H=build(.62);module('kus',H,BB,True)
    for q,nm in((.17,'kucuk'),(.085,'minik')):
        P=build(q);small=nm=='minik'
        P=[p for p in P if not(p.k1=='m' and p.bone=='head') and not(small and (p.k1 in('hl','ce','e') or p.bone=='jaw')) and not str(p.bone).startswith('lid')]
        module(nm,P,BB,True)
    for a in('scarf','bow','flower','glass','cap','patch','crown','crest'):module('a_'+a,acc(a,.6),BB)
    for k,f in PARCA.items():module('c_'+k,f(),BB)
    # ---- insanlar: parçalar tek tek
    q=.40;done=set()
    for kiz in(0,1):P,hf=face(dict(kiz=kiz),q);full=person(dict(kiz=kiz,cut='kisa' if not kiz else 'topuz'),q);module('yuz%d'%kiz,full[:len(P)],BN)
    combos=[]
    for L in LOOKS+[dict(cut='kisa',hat='bere'),dict(cut='kisa'),dict(cut='topuz')]:
        c=(L['cut'],L.get('hat') if L.get('hat')!='tac' else None)
        if c not in combos:combos.append(c)
    for cut,hat in combos:
        P=person(dict(cut=cut,hat=hat),q);nf=len(face(dict(),.1)[0]);nb=len(body(dict(),.1));nh=len(hatp(dict(hat=hat),.1)) if hat else 0;module('sac_%s_%s'%(cut,hat or ''),P[nf:len(P)-nb-nh],BN)
    base=body(dict(),q);full=person(dict(cut='kisa'),q);full=full[len(full)-len(base):]
    module('ust',pick(full,lambda p:p.k1 in('sh','sh2','sk')),BN);module('pan0',pick(full,lambda p:p.k1 in('pa','pa2')),BN);module('bot',pick(full,lambda p:p.k1 in('bo','so')),BN)
    f2=person(dict(cut='kisa',bib=1),q);module('pan1',pick(f2,lambda p:p.k1 in('pa','pa2') or p.k1=='go'),BN)
    for k,ks in(('skirt',('st','wh2')),('scarf',('sc',)),('vest',('ve','go')),('apron',('ap',)),('belt',('be',))):f3=person({'cut':'kisa',k:1},q);module(k,pick(f3,lambda p:p.k1 in ks),BN)
    for h in('hasir','bere','sapka','tac','kulak','kask'):
        P=person(dict(cut='kisa',hat=h),q);nh=len(hatp(dict(hat=h),.1));module('h_'+h,P[-nh:],BN)
    P=person(dict(cut='kisa',glass=1),q);module('gozluk',P[-len(glasses(.1)):],BN);P=person(dict(cut='kisa',stache=1),q);module('biyik',P[-2:],BN)
    from binek import deve,DB;module('binek',deve(.62),DB)
    jt={k:list(v) for k,v in J.items()}
    meta=dict(k=KEYS,m=MOD,j=dict(foreX=[.325,.655,0],arm=J['armR'],leg=J['legR'],shin=J['shinR'],hip=J['hip'],spine=J['spine'],head=J['head'],eye=HE.tolist(),eyeY=HY,hand=[.495,.478,.04]),kj=dict(eye=EC.tolist(),eyeY=EY))
    b=base64.b64encode(b''.join(BUF)).decode();open('/home/claude/sk/sanat.js','w').write('// Blender ile hazırlanan modeller (sk/cikar.py üretir)\nconst SANAT='+json.dumps(meta,separators=(',',':'))+';SANAT.d="'+b+'";\n')
    print('boyut KB',len(b)//1024,'toplam kose',sum(m['n'] for m in MOD.values()),'sure',round(time.time()-t))
