# mağaza görselleri: gerçek oyundan kareler, 1080x1920, başlıklı; ayrıca 1024x500 kapak
from t30 import *
from PIL import Image,ImageDraw,ImageFont
import os,sys
os.makedirs('magaza',exist_ok=True)
CL="()=>{const d=document.getElementById('talk');let n=0;while(!d.hidden&&n++<40)d.click()}"
al=[120,60,30,12,9,7,3,1,40,22,30,11,5,4,2,1,20,14,9,8,5,3,2,1]
def cap(dil):
    o=dict(dil=dil,alb=al,gem=640,f=48200,y15=1,boost=0)
    A=lambda a,b=B,**k:sv(b=b,ada=a,**{**o,**k})
    def run(s,fn):
        with game('',w=405,h=720,save=s,dpr=2.67) as pg:
            pg.wait_for_timeout(5500);pg.evaluate(CL);pg.evaluate("__t.A.shut()");pg.wait_for_timeout(900);fn(pg)
    def at(pg,x,z,n,carry=0):
        pg.evaluate(f"()=>{{const p=__t.FM.player;p.x={x};p.z={z};p.a=2.6}}");pg.wait_for_timeout(5000);pg.evaluate(CL);pg.screenshot(path=f'mg_{dil}_{n}.png')
    def f0(pg):
        at(pg,1.2,-1.2,1)
        pg.evaluate("document.getElementById('bAl').click()");pg.wait_for_timeout(700);pg.screenshot(path=f'mg_{dil}_4.png');pg.evaluate("__t.A.shut()")
        pg.evaluate("()=>{const F=__t.FM,p=F.player;p.x=F.KX+2.1;p.z=F.KZ+1.9;p.a=.4}");pg.wait_for_timeout(4500);pg.evaluate("()=>{const F=__t.FM;F.show(F.KX+.6,F.KZ-.7,9,.74)}");pg.wait_for_timeout(6500);pg.screenshot(path=f'mg_{dil}_5.png')
        pg.evaluate("__t.start(12)");pg.wait_for_timeout(2500);pg.evaluate(CL);pg.screenshot(path=f'mg_{dil}_6.png')
    run(A(0),f0);run(A(1,look=7),lambda pg:at(pg,-1,-1.2,2));run(A(2,look=4),lambda pg:at(pg,54,-1.0,3))
F=lambda s:ImageFont.truetype('/tmp/b.ttf',s)
T={'tr':['Kuşları yakala!','Kar Adası\'na yelken aç','Çiftliğini büyüt','24 kuşu topla','Ağacını kuşlarla doldur','Hediyeni ikiye katla'],'en':['Catch the birds!','Sail to Snow Island','Grow your farm','Collect 24 birds','Fill your bird tree','Double your gift']}
C=['#ffb514','#4aa8ec','#ff7a5c','#9a55e0','#3fb85a','#ff8ac0']
def kart(dil):
    for i,t in enumerate(T[dil]):
        a=Image.new('RGB',(1080,1920),C[i]);d=ImageDraw.Draw(a)
        for k in range(14):d.pieslice((-1300,-1000,2380,2680),k*360/14,k*360/14+180/14,fill=tuple(min(255,int(v*1.0+(255-v)*.16)) for v in a.getpixel((2,1919)) ) if k else None)
        s=Image.open(f'mg_{dil}_{i+1}.png').convert('RGB').resize((900,1600),Image.LANCZOS);m=Image.new('L',(900,1600),0);ImageDraw.Draw(m).rounded_rectangle((0,0,900,1660),60,fill=255)
        d.rounded_rectangle((76,306,1004,2000),74,fill='#3a1145');a.paste(s,(90,320),m)
        z=112
        while d.textlength(t,font=F(z))>960:z-=4
        d.text((540,165),t,font=F(z),fill='#fff',anchor='mm',stroke_width=11,stroke_fill='#3a1145');a.save(f'magaza/{dil}-{i+1}.png')
if __name__=='__main__':
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont as iv
    from fontTools.merge import Merger
    for n in('latin','latin-ext'):
        t=TTFont(f'web/baloo-2-{n}-wght-normal.woff2');t.flavor=None;iv(t,{'wght':800}).save(f'/tmp/{n}.ttf')
    Merger().merge(['/tmp/latin.ttf','/tmp/latin-ext.ttf']).save('/tmp/b.ttf')
    for d in('tr','en'):cap(d);kart(d)
    w=Image.open('sk/genis.png').convert('RGB')
    for d in('tr','en'):
        a=w.resize((1064,532),Image.LANCZOS).crop((26,16,1050,516));l=Image.open(f'logo-{d}-c.png').convert('RGBA');W=372 if d=='tr' else 392;l=l.resize((W,l.height*W//l.width),Image.LANCZOS);a.paste(l,(22,26),l);a.save(f'magaza/{d}-kapak.png')
    Image.open('ikon.png').resize((512,512),Image.LANCZOS).save('magaza/ikon-512.png')
