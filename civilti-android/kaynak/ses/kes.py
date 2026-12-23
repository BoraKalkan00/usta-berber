# uzun kuş kayıtlarını tek tek ötüşlere böler
import librosa,numpy as np,soundfile as sf,scipy.signal as ss,glob,os
for f in glob.glob('kes/*'):os.remove(f)
def cut(f,tag,hp,top,gap,mn,mx):
    y,sr=librosa.load(f,sr=48000,mono=True);b=ss.butter(4,hp,'hp',fs=sr,output='sos');z=ss.sosfiltfilt(b,y);r=librosa.effects.split(z,top_db=top,frame_length=1024,hop_length=256);M=[]
    for a,e in r:
        if M and a-M[-1][1]<gap*sr:M[-1][1]=e
        else:M.append([a,e])
    n=0
    for a,e in M:
        d=(e-a)/sr
        if d<mn or d>mx:continue
        s=z[max(0,a-300):e+1800].copy();k=min(len(s)//4,200);s[:k]*=np.linspace(0,1,k);q=min(len(s)//2,1800);s[-q:]*=np.linspace(1,0,q)**2;pk=np.abs(s).max()
        if pk<.02*np.abs(z).max():continue
        noise=np.percentile(np.abs(z),20);sf.write(f'kes/{tag}{n:02d}.wav',s/pk*.7,sr);n+=1
    print(tag,n,[round((e-a)/sr,2) for a,e in M][:40])
cut('sfx/ambient-bird-sounds/birds-isaiah658_0.ogg','amb',1500,30,.11,.06,1.6)
cut('sfx/sse/kuslar.flac','ucan',1500,20,.10,.08,1.6)
cut('sfx/bird-chirping-sounds/birdchirping071414.wav','bc',1500,24,.11,.06,1.6)
cut('sfx/sse/kuzgun.flac','kuz',500,18,.12,.15,1.5)
cut('sfx/sse/tropik.flac','tro',1200,16,.10,.08,1.2)
cut('sfx/sse/kanat.flac','kan',120,20,.05,.08,1.6)
cut('sfx/sse/kanat2.flac','knb',120,20,.05,.08,2.5)
