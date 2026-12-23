# tek modeli var olan sanat.js'e ekler (hepsini yeniden üretmeden)
import json,base64,re,sys
import cikar as C
from binek import deve,DB
s=open('sanat.js').read();a=s.index('const SANAT=')+12;b=s.index(';SANAT.d="');m=json.loads(s[a:b]);d=base64.b64decode(s[b+10:s.rindex('"')])
C.KEYS[:]=m['k'];C.BUF[:]=[d+b'\0'*((-len(d))%4)];C.off=len(C.BUF[0]);C.MOD.clear();C.MOD.update({k:v for k,v in m['m'].items() if k!='binek'})
C.module('binek',deve(.62),DB);m['k']=C.KEYS;m['m']=C.MOD
open('sanat.js','w').write(s[:a]+json.dumps(m,separators=(',',':'))+';SANAT.d="'+base64.b64encode(b''.join(C.BUF)).decode()+'";\n');print(len(C.KEYS),C.KEYS[-14:])
