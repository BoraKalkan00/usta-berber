# Oyunun bütün kısa sesleri: gerçek kayıtlardan kesilir, ödül ezgileri gerçek çalgı kayıtlarıyla çalınır (hepsi CC0)
import numpy as np,librosa,soundfile as sf,soxr,subprocess,os,re,glob,urllib.parse,json,scipy.signal as ss
SR=44100;R=np.random.RandomState(7);os.makedirs('smp',exist_ok=True);os.makedirs('cik',exist_ok=True)
V=[l.strip() for l in open('VCSL.txt')];O=[l.strip() for l in open('VSCO-2-CE.txt')]
def get(repo,p):
    o='smp/'+re.sub(r'[^\w.#-]','_',p)
    if not os.path.exists(o) or os.path.getsize(o)<1000:subprocess.run(['curl','-sfL','--retry','3','-m','90','-o',o,f'https://raw.githubusercontent.com/sgossner/{repo}/HEAD/'+urllib.parse.quote(p)],check=True)
    return o
C={}
def load(f,trim=1):
    if f in C:return C[f]
    y,_=librosa.load(f,sr=SR,mono=True)
    if trim:
        a=np.abs(y);i=np.argmax(a>.02*a.max());y=y[max(0,i-60):]
    C[f]=y;return y
PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def nm(p):
    m=re.search(r'[_ ]([A-G])(#?)(\d)[_.]',os.path.basename(p));return None if not m else PC[m[1]]+(m[2]=='#')+12*(int(m[3])+1)
class Ins:
    def __init__(s,repo,L,pat,shift=None):
        P=[p for p in L if re.search(pat,p) and nm(p) is not None];s.r=repo;s.n={}
        for p in P:s.n.setdefault(nm(p),[]).append(p)
        k=sorted(s.n)[len(s.n)//2];y=load(get(repo,s.n[k][0]));f=np.nanmedian(librosa.pyin(y[:SR],fmin=40,fmax=4200,sr=SR,frame_length=4096)[0]);d=librosa.hz_to_midi(f)-k;s.d=12*round(d/12) if shift is None else shift;print(pat,len(s.n),'oktav kayması',s.d,round(float(d),2))
    def __call__(s,m,vel=1.,rr=0):
        k=min(s.n,key=lambda q:abs(q+s.d-m));y=load(get(s.r,s.n[k][rr%len(s.n[k])]));r=2**((m-k-s.d)/12);z=soxr.resample(y,SR*r,SR) if abs(r-1)>1e-4 else y;return z/np.abs(z[:SR]).max()*vel
print('çalgılar')
mar=Ins('VCSL',V,r'Struck Idiophones/Marimba/.*med');glo=Ins('VCSL',V,r'Glockenspiel/glock_medium');arp=Ins('VCSL',V,r'Folk Harp/.*v2');str_=Ins('VCSL',V,r'Strumstick/Finger/.*vl2');kal=Ins('VCSL',V,r'Kalimba, Kenya/.*');pz=Ins('VSCO-2-CE',O,r'Violin Section/Pizz/.*v2');vz=Ins('VSCO-2-CE',O,r'Viola Section/pizz/.*v2');cb=Ins('VSCO-2-CE',O,r'Solo Contrabass/Pizz/.*v1');fag=Ins('VSCO-2-CE',O,r'Bassoon/stac/.*v2');flt=Ins('VSCO-2-CE',O,r'Flute/stac/.*v2');chm=Ins('VCSL',V,r'Hand Chimes/');xyl=Ins('VSCO-2-CE',O,r'Percussion/Xylo/')
clap=[get('VCSL',p) for p in V if '/Claps/Clap_rr' in p];tam=get('VCSL',[p for p in V if 'Tamb1_Hit_v1' in p][0]);tr=get('VCSL',[p for p in V if 'Tamb1_Roll_v1' in p][0]);cym=get('VCSL',[p for p in V if 'susCymb1_hit_mp1' in p][0]);bt=[get('VCSL',p) for p in V if 'Bell Tree/Stroke' in p]
gu=[get('VSCO-2-CE',p) for p in O if 'glock_fx_up_pent' in p] or [get('VSCO-2-CE',p) for p in O if 'glock_fx_up' in p];tim=[p for p in O if re.search(r'Timpani/Timpani\d_Hit_v3_rr1',p)]
IR=R.randn(int(.7*SR))*np.exp(-np.arange(int(.7*SR))/SR*7.5);IR=ss.sosfilt(ss.butter(2,[300,5200],'bp',fs=SR,output='sos'),IR);IR/=np.sqrt((IR**2).sum())
class Mix:
    def __init__(s,d):s.b=np.zeros(int(d*SR))
    def add(s,y,t,g=1.,d=None,h=1):
        y=y.copy();t=max(0,t+(R.normal()*.005 if h else 0));g*=1+(R.normal()*.07 if h else 0)
        if d:
            n=min(len(y),int(d*SR));f=min(n,int(.12*SR));y=y[:n];y[-f:]*=np.linspace(1,0,f)**1.5
        i=int(t*SR);y=y[:len(s.b)-i];s.b[i:i+len(y)]+=y*g;return s
    def out(s,wet=.10):
        w=ss.fftconvolve(s.b,IR)[:len(s.b)];y=s.b+w*wet;f=int(.25*SR);y[-f:]*=np.linspace(1,0,f)**2;return y
def seg(f,a=0,b=None,hp=0,lp=0,rate=1.):
    y=load(f,0)[int(a*SR):(int(b*SR) if b else None)].copy()
    if hp:y=ss.sosfiltfilt(ss.butter(3,hp,'hp',fs=SR,output='sos'),y)
    if lp:y=ss.sosfiltfilt(ss.butter(3,lp,'lp',fs=SR,output='sos'),y)
    if rate!=1:y=soxr.resample(y,SR*rate,SR)
    a=np.abs(y);i=np.argmax(a>.03*a.max());y=y[max(0,i-40):];a=np.abs(y);j=len(a)-np.argmax(a[::-1]>.012*a.max());y=y[:min(len(y),j+800)];k=min(len(y)//5,900);y[-k:]*=np.linspace(1,0,k);y[:30]*=np.linspace(0,1,30);return y
OUT={}
def kay(n,y,db=-16,pk=.9):
    # algılanan sese göre eşitle: en gürültülü 80 ms'nin RMS'i
    w=int(.08*SR);r=np.sqrt(np.convolve(ss.sosfilt(ss.butter(2,180,'hp',fs=SR,output='sos'),y)**2,np.ones(w)/w,'same').max());y=y*10**(db/20)/max(r,1e-6);p=np.abs(y).max()
    if p>pk:y=np.tanh(y/p*1.05)*pk/np.tanh(1.05)
    sf.write(f'cik/{n}.wav',y,SR);OUT[n]=round(len(y)/SR,2)
A='sfx/';F=A+'fantasy-sound-effects-tinysized-sfx/sfx-cc0/';M=A+'202-more-sound-effects/';L=A+'lib/'
# ---- eşya
for i,f in enumerate(['pop-sounds/pop8.ogg','pop-sounds/pop6.ogg','pop-sounds/pop1.ogg','pop-sounds/pop3.ogg']):kay(f'al{i+1}',seg(A+f),-17)
for i,f in enumerate(['58-random-sound-effects/Something_On_Wood_03.wav','lib/80-CC0-RPG-SFX__item_wood_02.ogg','lib/kenney_impactsounds__Audio__impactWood_medium_003.ogg']):kay(f'koy{i+1}',seg(A+f),-19)
for i,f in enumerate(['Money_14','Money_13','Money_15','Money_07']):kay(f'para{i+1}',seg(M+f'Money/{f}.wav',hp=250),-19)
kay('bozuk',seg(F+'coins-shake-01.wav'),-17)
m=Mix(1.5);m.add(seg(A+'rpg-sound-pack/RPG Sound Pack/inventory/coin2.wav'),.10,.55);b=seg(L+'100-CC0-SFX__bell_02.ogg');m.add(b/np.abs(b).max(),0,.5);m.add(seg(M+'Money/Money_16.wav')*1.2,.05,.8);kay('kasa',m.out(.04),-18)
for i,f in enumerate(['Swish 4','Classic Swish 1','Swish 2']):kay(f'ag{i+1}',seg(L+f'Micro Pack - Organic Wooshes__{f}.wav'),-20)
kay('orak',seg(L+'Micro Pack - Organic Wooshes__Swish 3.wav',rate=1.15),-21)
for i,f in enumerate(['book_02','book_01']):kay(f'sayfa{i+1}',seg(L+f'80-CC0-RPG-SFX__{f}.ogg'),-20)
for i,f in enumerate(['click84','click79','click56']):kay(f'dokun{i+1}',seg(A+f'87-clickety-clips/{f}.wav') if os.path.exists(A+f'87-clickety-clips/{f}.wav') else seg(glob.glob(A+f'87-clickety-clips/**/{f}.wav',recursive=True)[0]),-23)
for i in range(4):kay(f'cim{i+1}',seg(L+f'kenney_impactsounds__Audio__footstep_grass_00{i}.ogg'),-26)
for i in range(4):kay(f'tahta{i+1}',seg(L+f'kenney_impactsounds__Audio__footstep_wood_00{i}.ogg'),-27)
for i in range(2):kay(f'tas{i+1}',seg(L+f'kenney_impactsounds__Audio__footstep_concrete_00{i}.ogg'),-27)
kay('korna',seg(A+'bicycle-horn/bicycle-horn-1.wav',rate=1.12,lp=6500),-20)
kay('patla',seg(A+'sse/mantar.flac',0,1.2),-15)
kay('catla1',seg(F+'wood-twigs-break-01.wav',hp=500,rate=1.25),-17);kay('catla2',seg(F+'wood-twigs-break-02.wav',hp=400,rate=1.15),-16)
kay('yer',seg(L+'100-CC0-SFX__wooden_02.ogg'),-18)
# ---- kuşlar
bird=['ucan03','amb15','bc01','amb09','amb05','amb12','bc03','amb04','amb20']
for i,f in enumerate(bird):kay(f'cik{i+1}',seg(f'kes/{f}.wav',hp=1400),-20)
kay('karga',seg(A+'crow-caw/crow_caw.wav',hp=350),-17);kay('karga2',seg('kes/kuz05.wav',hp=300),-18);kay('karga3',seg('kes/kuz12.wav',hp=300),-18)
kay('kanat1',seg('kes/knb06.wav',hp=150),-20);kay('kanat2',seg('kes/knb02.wav',hp=150),-19);kay('kanat3',seg('kes/knb04.wav',hp=150),-18)
# ---- ezgiler: gerçek marimba, çan, arp, pizzicato, fagot
def run(m,ins,N,t0,dt,v=.6,d=1.):
    for i,n in enumerate(N):m.add(ins(n,v*(.85+.3*i/len(N)),i),t0+i*dt,1,d)
m=Mix(.75);m.add(mar(67,.6),0,1,.5);m.add(mar(72,.7),.085,1,.6);kay('tamam',m.out(),-20)
m=Mix(.55);m.add(mar(55,.6),0,1,.25);m.add(mar(52,.6),.11,1,.35);kay('olmaz',m.out(),-20)
m=Mix(1.25);run(m,mar,[72,76,79],0,.075,.6,.7);m.add(glo(91,.34),.23,1,.95);m.add(str_(60,.3),0,1,.8);kay('odul1',m.out(),-18)
m=Mix(1.7);[m.add(q,0,.42,.7) for q in(vz(60),pz(64),pz(67))];run(m,mar,[67,72,76,79],0,.085,.62,.8);m.add(glo(96,.34),.35,1,1.2);[m.add(q,.35,.5,.8) for q in(cb(48),vz(64),pz(67),pz(72))];m.add(load(tam)/np.abs(load(tam)).max(),.35,.16,.4);kay('odul2',m.out(),-17)
m=Mix(2.7);T=get('VSCO-2-CE',tim[1]);t_=load(T)/np.abs(load(T)).max()
for i,t in enumerate((0,.13,.26)):[m.add(q,t,.42,.3) for q in(pz(67),vz(60),flt(79,.5))]
[m.add(q,.42,.5,1.1) for q in(cb(48),vz(64),pz(67),pz(72),pz(76))];m.add(flt(84,.55),.42,1,.5);m.add(t_,.42,.30,1.0);m.add(load(cym)/np.abs(load(cym)).max(),.42,.12,1.8)
run(m,mar,[72,76,79,84],.62,.09,.5,.8);m.add(glo(100,.34),.98,1,1.5);[m.add(q,.98,.46,1.4) for q in(cb(48),vz(67),pz(72),pz(76),pz(79))];m.add(flt(88,.5),.98,1,.6);[m.add(arp(n,.28),1.0+i*.035,1,1.6) for i,n in enumerate((60,64,67,72,76,79,84))]
for i,t in enumerate((.42,.98)):c=load(clap[i]);m.add(c/np.abs(c).max(),t,.22,.3)
kay('odul3',m.out(.12),-16)
for k,N in enumerate(([79,84],[79,84,88],[79,84,88,91])):m=Mix(.95+.08*k);run(m,mar,N,0,.07,.6,.5);m.add(glo(N[-1]+12 if N[-1]<88 else N[-1],.22),.07*(len(N)-1),1,.7);kay(f'seri{k+1}',m.out(),-20)
m=Mix(1.5);g=load(bt[1]);m.add(g/np.abs(g).max(),0,.35,1.3);m.add(glo(88,.4),0,1,1.);m.add(glo(95,.4),.09,1,1.2);kay('elmas',m.out(),-20)
g=load(gu[0]);kay('yuksel',np.concatenate([g[:int(1.4*SR)]*np.linspace(1,0,len(g[:int(1.4*SR)]))**.6]),-20)
m=Mix(1.9);[m.add(arp(n,.5),i*.055,1,1.4) for i,n in enumerate((60,64,67,72,76,79,84,88))];m.add(chm(84,.35),.46,1,1.3);m.add(glo(96,.2),.46,1,1.2);kay('acil',m.out(.12),-18)
m=Mix(2.0);W=[seg(L+f'100-CC0-SFX__wooden_0{i}.ogg') for i in(3,2,3)]
for i,w in enumerate(W):m.add(w/np.abs(w).max(),i*.15,.5+.1*i)
[m.add(q,.50,.42,.8) for q in(cb(48),vz(60),pz(64),pz(67))];run(m,mar,[72,76,79,84],.50,.08,.6,.8);m.add(glo(96,.32),.80,1,1.1);kay('kur',m.out(),-17)
m=Mix(1.7)
for i,(n,t) in enumerate(((64,0),(63,.24),(62,.48),(61,.74))):m.add(fag(n-12,.55),t,1,.4 if i<3 else .7);m.add(pz(n,.5),t,.6,.5)
kay('kayip',m.out(),-19)
m=Mix(1.5);[m.add(fag(n,.6),t,1,.3) for n,t in((40,0),(41,.17),(40,.34),(36,.55))];[m.add(cb(n,.5),t,.7,.4) for n,t in((40,0),(41,.17),(40,.34),(36,.55))];c=seg(A+'crow-caw/crow_caw.wav',hp=350);m.add(c/np.abs(c).max(),.78,.55);kay('kont',m.out(),-17)
m=Mix(1.8);m.add(chm(81,.6),0,1,1.7);kay('can',m.out(),-20)
m=Mix(2.4);[m.add(xyl(n,.6),t*.16,1,.5) for t,n in enumerate((72,76,79,84,79,84,88))];kay('ksilofon',m.out(),-19)
kay('salla',seg(tr,0,.6),-22)
print(len(OUT),OUT)
