# g/ klasöründen bağımsız web sürümünü üretir
import shutil,os
keep={f:open('web/'+f,'rb').read() for f in('three.min.js','baloo-2-latin-ext-wght-normal.woff2','baloo-2-latin-wght-normal.woff2','manifest.json')}
from PIL import Image,ImageDraw
import shutil as _s
i=Image.new('RGB',(1024,1024),'#ffc21f');d=ImageDraw.Draw(i)
for k in range(12):d.pieslice((-600,-600,1624,1624),k*30,k*30+15,fill='#ffd95a')
b=Image.open('f1.png');b=b.crop(b.getbbox());s=1500/b.width;b=b.resize((1500,int(b.height*s)),Image.LANCZOS);i.paste(b,(512-660,95),b)
shutil.rmtree('web');shutil.copytree('g','web')
for f,v in keep.items():open('web/'+f,'wb').write(v)
_s.copy('kapak.jpg','web/kapak.jpg');Image.open('ikon.png').resize((512,512),Image.LANCZOS).save('web/ikon.png')
h=open('web/index.html').read()
h=h.replace('<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&display=swap" rel="stylesheet">\n','''<meta name="description" content="Kuş yakala, sat, çiftliğini büyüt, 24 kuşu topla! 3D kuş çiftliği oyunu.">
<meta property="og:title" content="Cıvıltı Konağı"><meta property="og:description" content="Kuş yakala, sat, çiftliğini büyüt! Kurulum yok, tıkla oyna."><meta property="og:image" content="https://borakalkan00.github.io/usta-berber/civilti/kapak.jpg"><meta property="og:type" content="website">
<meta name="theme-color" content="#3a1145"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><link rel="icon" href="ikon.png"><link rel="apple-touch-icon" href="ikon.png"><link rel="manifest" href="manifest.json"><link rel="preload" as="image" href="kapak/sahne.webp">
''').replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js','three.min.js')
import re
v=str(int(__import__('time').time()));h=re.sub(r'(src|href)="([a-z.]+\.(?:js|css))"',r'\1="\2?v='+v+'"',h) # yeni sürüm hemen görünsün
assert 'googleapis' not in h and 'cdnjs' not in h
open('web/index.html','w').write(h)
f=''.join("@font-face{font-family:'Baloo 2';font-weight:400 800;font-display:swap;src:url(baloo-2-%s-wght-normal.woff2) format('woff2');unicode-range:%s}\n"%x for x in [('latin-ext','U+0100-02BA,U+1E00-1E9F,U+20A0-20C0'),('latin','U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122,U+2212')])
c=open('web/style.css').read();open('web/style.css','w').write(f+c)
open('web/sw.js','w').write("""// ağ öncelikli: internet varsa hep yeni sürüm, yoksa son indirilen
const C='civilti-1';self.addEventListener('install',()=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;const k=u.origin+u.pathname;e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();e.waitUntil(caches.open(C).then(q=>q.put(k,c)))}return r}).catch(()=>caches.open(C).then(q=>q.match(k)).then(r=>r||Response.error())))});
""")
open('web/gizlilik.html','w').write("""<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cıvıltı Konağı gizlilik</title><style>body{font:17px/1.6 system-ui;max-width:680px;margin:auto;padding:24px 18px;background:#fff8ec;color:#35143f}h1{font-size:27px;line-height:1.2}h2{font-size:20px;margin-top:32px}</style>
<h1>Cıvıltı Konağı gizlilik</h1><p>Son güncelleme: 23 Aralık 2026</p><p>Oyun senden e-posta, telefon numarası ya da konum istemez. Yazdığın ad ve oyundaki ilerlemen sadece kendi cihazında saklanır, bize gönderilmez.</p><p>Diğer bölümündeki Test raporu, oynama süren ve yorumun gibi bilgileri kısa bir metne çevirir. Bu metin sadece sen paylaşırsan, senin seçtiğin kişiye gider.</p><p>Bu sürümde reklam, ödeme ve takip kodu yoktur. Bunlar eklenirse bu sayfa güncellenir.</p><p>Bildirimler telefonda hazırlanır, sunucudan gelmez. İstediğin zaman ayarlardan kapatabilirsin.</p><p>Web sürümü GitHub Pages üzerinde durur. GitHub, sayfayı açanların IP adresi gibi teknik kayıtlarını tutabilir.</p><p>Verilerini silmek için Ayarlar içindeki Baştan başla düğmesine bas ya da uygulamayı kaldır.</p>
<h2>Privacy (English)</h2><p>The game does not ask for your email, phone number or location. The name you type and your progress stay on your device and are not sent to us.</p><p>The Test report under More turns things like your play time and your comment into a short text. It goes only to the person you choose, and only if you share it.</p><p>This version has no ads, payments or tracking code. If any are added, this page will be updated.</p><p>Notifications are created on your phone, not on a server. You can turn them off in Settings.</p><p>The web version is hosted on GitHub Pages. GitHub may keep technical logs such as visitors' IP addresses.</p><p>To delete your data, press Start over in Settings or uninstall the app.</p></html>""")
h=open('web/index.html').read();h=h.replace('</body>',"<script>if('serviceWorker'in navigator&&!window.Capacitor&&location.protocol=='https:')addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n</body>");open('web/index.html','w').write(h)
