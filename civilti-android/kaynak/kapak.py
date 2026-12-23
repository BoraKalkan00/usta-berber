# açılış ekranı dosyaları: sahne + kanat çırpan kuş şeritleri
from PIL import Image
import glob,json,re
G='/home/claude/g/kapak/';K='/home/claude/sk/'
im=Image.open(K+'afis.png').convert('RGB');im.save(G+'sahne.webp',quality=86,method=6)
R={}
for ad,w in(('yesil',300),('pembe',270),('mor',250),('kont',300)):
    F=[Image.open(f'{K}u_{ad}_{i}.png').convert('RGBA') for i in range(10)];bb=[f.getbbox() for f in F];x0=min(b[0] for b in bb);y0=min(b[1] for b in bb);x1=max(b[2] for b in bb);y1=max(b[3] for b in bb);W=w;H=round(w*(y1-y0)/(x1-x0));s=Image.new('RGBA',(W*10,H))
    for i,f in enumerate(F):s.paste(f.crop((x0,y0,x1,y1)).resize((W,H),Image.LANCZOS),(i*W,0))
    s.save(G+f'u-{ad}.webp',quality=82,method=6);R[ad]=round(W/H,3)
print(R)
