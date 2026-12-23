import numpy as np
from blend import srgb
LOOKS=[dict(n='Çiftçi',hair='#4a2a1c',cut='kivircik',shirt='#ff7a5c',pants='#2a8fb5',bib=1,hat='hasir',scarf='#ffc93a',eye='#4a8a4a',skin='#ffc79a'),
dict(n='Topuzlu',kiz=1,hair='#3a2118',cut='topuz',shirt='#ffc93a',pants='#7a4fc8',bib=1,skin='#f3bd90',eye='#7a4a26'),
dict(n='Bahçıvan',hair='#8a5428',cut='kisa',shirt='#63bf5c',pants='#40629f',bib=1,scarf='#f2566f',skin='#ffd3ad',eye='#3f7cc0'),
dict(n='Kıvırcık',kiz=1,hair='#2a1a22',cut='kivircik',shirt='#fff6ea',pants='#f0685a',bib=1,skin='#a86b45',scarf='#35b8c0',eye='#5a3a22'),
dict(n='Örgülü',kiz=1,hair='#d8743a',cut='orgu',shirt='#fff1dc',pants='#2f9460',bib=1,skirt='#2f9460',skin='#ffd9bf',eye='#2f8a6a'),
dict(n='Denizci',hair='#241c22',cut='kisa',shirt='#fbfbf5',pants='#33599c',scarf='#e8434f',hat='sapka',hc='#33599c',skin='#8a5636',eye='#4a2a18',belt=1),
dict(n='Kovboy',hair='#5a3420',cut='kisa',shirt='#c4453c',pants='#4a5a8a',vest='#8a5430',hat='hasir',hh='#96602f',scarf='#ffc93a',skin='#e0a878',eye='#5a3a22',belt=1),
dict(n='Kar prensesi',kiz=1,hair='#f0cf86',cut='uzun',shirt='#c9ecff',pants='#84b8f5',skirt='#84b8f5',hat='tac',scarf='#ffffff',skin='#ffe3d0',eye='#3a8ad8'),
dict(n='Tavşan',kiz=1,hair='#8a5a34',cut='uzun',shirt='#ff9fc2',pants='#f573a4',bib=1,hat='kulak',hc='#fffaf4',skin='#ffdcc4',eye='#a0507a'),
dict(n='Yarışçı',hair='#2b1a14',cut='kisa',shirt='#f2584b',pants='#37304a',vest='#37304a',hat='kask',hc='#f2584b',skin='#f3bd90',eye='#4a3222'),
dict(n='Çöl gezgini',kiz=1,hair='#3a2118',cut='at',shirt='#efc458',pants='#8f7044',vest='#c97a34',scarf='#2aa090',skin='#c98a60',eye='#4a3222',belt=1),
dict(n='Kral',hair='#4a2a18',cut='kisa',shirt='#7d3fce',pants='#4f2a80',vest='#f5bd35',hat='tac',scarf='#ffffff',skin='#ffcfa3',eye='#5a3a8a',stache=1)]
def mixs(a,b,k):return srgb(a)*(1-k)+srgb(b)*k
def pal(o):
    S=srgb;dk=lambda c,k=.35:S(c)*(1-k)+S('#3a1530')*S(c)*k*1.2;lt=lambda c,k=.25:S(c)*(1-k)+k
    sk=o['skin'];h=o['hair'];hc=o.get('hc') or '#e0573a';hh=o.get('hh') or '#f2c766'
    d=dict(sk=S(sk),bl=S(sk)*.45+S('#ff6a55')*.55,wh=S('#ffffff'),hl=S('#ffffff'),pu=S('#1c1014'),e=S(o['eye']),e2=S(o['eye'])*2.1+.04,la=S('#33191a'),br=dk(h,.25) if S(h).mean()<.5 else dk(h,.45),mo=S('#7d1f2c'),to=S('#f0707a'),
      ha=S(h),ha2=S(h)*.62+S('#ffb56a')*S(h)**.5*.38,ri=S('#f2566f'),sh=S(o['shirt']),sh2=lt(o['shirt'],.18),pa=S(o['pants']),pa2=lt(o['pants'],.12),st=S(o.get('skirt') or '#ffffff'),wh2=S('#fff8ec'),go=S('#ffc23a'),bo=S(o.get('shoe','#8a5230')),bo2=lt(o.get('shoe','#8a5230'),.14),so=S('#f4e3c6'),so2=S('#4a3a3a'),
      sc=S(o.get('scarf') or '#ffffff'),sc2=S('#fff8ec') if o.get('scarf')!='#ffffff' else S('#cfe6ff'),ve=S(o.get('vest') or '#ffffff'),ap=S(o.get('apron') or '#ffffff'),be=S('#6b4028'),gl=S(o.get('glove') or '#ffffff'),hs=S(hh),hs2=dk(hh,.32),hb=S('#ef6248') if not o.get('hh') else S('#4a2f20'),hc=S(hc),hc2=lt(hc,.35) if hc!='#fffaf4' else S('#ffffff'),pi=S('#ffa9c4'),f1=S('#35b9d6'),f1b=S('#e8fbff'),f2=S('#ffcf45'),f2b=S('#fff6d0'),j1=S('#f04a68'),j2=S('#3fb8f5'),gz=S('#4a2f3a'),cy=S('#7fd4f2'))
    return d
