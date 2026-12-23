# kısa sesleri tek dosyaya, müzikleri ayrı mp3'lere hazırlar
import subprocess,glob,os,base64,json,numpy as np,librosa,soundfile as sf,scipy.signal as ss,re,sys
SR=44100;G='/home/claude/g/'
def loop(f,a,b,x,hp,db,o):
    y,_=librosa.load(f,sr=SR,mono=True);n=int(x*SR);y=y[int(a*SR):int(b*SR)+n];y=ss.sosfiltfilt(ss.butter(3,hp,'hp',fs=SR,output='sos'),y);k=np.linspace(0,1,n);h=y[:len(y)-n].copy();h[:n]=h[:n]*np.sqrt(k)+y[-n:]*np.sqrt(1-k);h*=10**(db/20)/np.sqrt((h**2).mean());p=np.abs(h).max();h=h if p<.95 else np.tanh(h/p*1.3)*.95/np.tanh(1.3);sf.write(o,h,SR);print(o,round(len(h)/SR,1),'tepe',round(p,2))
loop('sfx/ambient-bird-sounds/birds-isaiah658_0.ogg',0,29.2,1.3,900,-33,'cik/_kuslar.wav');loop('sfx/rain-loopable/4.ogg',4,18,2.,120,-24,'cik/_yagmur.wav')
D={}
for f in sorted(glob.glob('cik/*.wav')):
    n=os.path.basename(f)[:-4];o='/tmp/s.mp3';br='56k' if n[0]=='_' else '80k';subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ac','1','-ar','44100','-b:a',br,'-map_metadata','-1',o],check=True);D[n]=base64.b64encode(open(o,'rb').read()).decode()
s='// Oyundaki kısa sesler: gerçek kayıtlar ve gerçek çalgılar, hepsi kullanımı serbest (CC0). Kaynaklar sesler.txt\nconst SESD='+json.dumps(D,separators=(',',':'))+';\n';open(G+'sesler.js','w').write(s);print('sesler.js KB',len(s)//1024,len(D))
if 'muzik' in sys.argv:
    os.makedirs(G+'muzik',exist_ok=True)
    M={'islik':'upbeat__Happy Whistling Ukulele','umut':'comedy__Hopeful','pembe':'upbeat__Pickled Pink','kar':'upbeat__And Just Like That','ukulele':'upbeat__Ukulele Song','sahil':'world__Cumbish','bossa':'Page2__Sloppy Bossa Loop','nehir':'misc__River Meditation','muzip':'comedy__Managing Mischief'}
    for k,v in M.items():
        i=f'fp/{v}.mp3';e=subprocess.run(['ffmpeg','-hide_banner','-i',i,'-af','loudnorm=I=-18:TP=-2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(e[e.rindex('{'):])
        af=f"silenceremove=start_periods=1:start_threshold=-50dB,volume={-18-float(q['input_i']):.2f}dB,alimiter=limit=0.85:level=false"+(f',afade=t=out:st={float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",i],capture_output=True,text=True).stdout)-3.2:.1f}:d=3.1' if k in('sahil','bossa') else '');o=G+f'muzik/{k}.mp3';subprocess.run(['ffmpeg','-y','-v','error','-i',i,'-af',af,'-ar','44100','-ac','2','-c:a','libmp3lame','-q:a','7','-map_metadata','-1','-map','0:a',o],check=True)
        y,sr=librosa.load(o,sr=11025);r=librosa.feature.rms(y=y)[0];print(k,v,q['input_i'],round(len(y)/sr),'sn',os.path.getsize(o)//1024,'KB son 0.5sn/ort',round(float(r[-10:].mean()/r.mean()),2))
