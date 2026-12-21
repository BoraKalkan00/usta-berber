# cap add android sonrası: simge, dikey ekran, titreşim, sürüm ve deneme imzası
import re,os,glob
from PIL import Image,ImageDraw
A='android/app/src/main/';i=Image.open('ikon.png').convert('RGB');n=os.environ.get('NO','1')
for d,s in dict(mdpi=48,hdpi=72,xhdpi=96,xxhdpi=144,xxxhdpi=192).items():
    p=f'{A}res/mipmap-{d}/';os.makedirs(p,exist_ok=True);k=i.resize((s,s),Image.LANCZOS);k.save(p+'ic_launcher.png')
    m=Image.new('L',(s*4,s*4),0);ImageDraw.Draw(m).ellipse((0,0,s*4,s*4),fill=255);r=k.convert('RGBA');r.putalpha(m.resize((s,s)));r.save(p+'ic_launcher_round.png')
    b=s*108//48;i.resize((b,b),Image.LANCZOS).save(p+'ic_launcher_bg.png');Image.new('RGBA',(b,b),0).save(p+'ic_launcher_foreground.png')
for f in glob.glob(A+'res/mipmap-anydpi-v26/*.xml'):open(f,'w').write('<?xml version="1.0" encoding="utf-8"?><adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@mipmap/ic_launcher_bg"/><foreground android:drawable="@mipmap/ic_launcher_foreground"/></adaptive-icon>')
for f in glob.glob(A+'res/drawable*/splash.png'):
    s=Image.open(f).size;c=Image.new('RGB',s,'#ffb514');q=min(s)//2;c.paste(i.resize((q,q),Image.LANCZOS),((s[0]-q)//2,(s[1]-q)//2));c.save(f)
Image.open('ic_stat_kus.png').save(A+'res/drawable/ic_stat_kus.png')
f=A+'AndroidManifest.xml';s=open(f).read()
s=s.replace('<activity','<activity android:screenOrientation="portrait"',1).replace('<manifest ','<manifest xmlns:tools="http://schemas.android.com/tools" ',1)
s=s.replace('</manifest>','<uses-permission android:name="android.permission.VIBRATE"/><uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM" tools:node="remove"/></manifest>');open(f,'w').write(s)
f='android/app/build.gradle';s=open(f).read();s=re.sub(r'versionCode \d+','versionCode '+str(100+int(n)),s);s=re.sub(r'versionName "[^"]*"',f'versionName "1.0.{n}"',s)
s=s.replace('buildTypes {','signingConfigs { deneme { storeFile file("../../deneme.keystore"); storePassword "android"; keyAlias "androiddebugkey"; keyPassword "android" } }\n    buildTypes {\n        debug { signingConfig signingConfigs.deneme }',1);open(f,'w').write(s)
