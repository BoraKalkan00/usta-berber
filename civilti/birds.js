// ---- Ortak 3D yardımcılar ve muhabbet kuşu modeli ----
const T=THREE,V=(x,y,z)=>new T.Vector3(x,y,z),lin=h=>new T.Color(h).convertSRGBToLinear();
const mixc=(a,b,k)=>a.clone().lerp(b,Math.max(0,Math.min(1,k)));
// köşe rengi ver: renk ya da (x,y,z)=>Color
function paint(g,c){const p=g.attributes.position,n=p.count,a=new Float32Array(n*3),k=typeof c=='function'?null:lin(c);
 for(let i=0;i<n;i++){const q=k||c(p.getX(i),p.getY(i),p.getZ(i),i);a[i*3]=q.r;a[i*3+1]=q.g;a[i*3+2]=q.b}g.setAttribute('color',new T.BufferAttribute(a,3));return g}
function warp(g,f){const p=g.attributes.position,v=V();for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);f(v);p.setXYZ(i,v.x,v.y,v.z)}g.computeVertexNormals();return seam(g)}
function seam(g){ // küre dikişindeki normal kırığını düzelt
 const p=g.attributes.position,n=g.attributes.normal,m=new Map;for(let i=0;i<p.count;i++){const k=(p.getX(i)*2e3|0)+'_'+(p.getY(i)*2e3|0)+'_'+(p.getZ(i)*2e3|0);(m.get(k)||m.set(k,[]).get(k)).push(i)}
 for(const l of m.values())if(l.length>1){let x=0,y=0,z=0;for(const i of l){x+=n.getX(i);y+=n.getY(i);z+=n.getZ(i)}const d=Math.hypot(x,y,z)||1;for(const i of l)n.setXYZ(i,x/d,y/d,z/d)}return g}
function merge(list){let nv=0,ni=0;for(const g of list){nv+=g.attributes.position.count;ni+=g.index?g.index.count:g.attributes.position.count}
 const P=new Float32Array(nv*3),N=new Float32Array(nv*3),C=new Float32Array(nv*3).fill(1),U=new Float32Array(nv*2),I=new Uint32Array(ni);let o=0,k=0;
 for(const g of list){const a=g.attributes;P.set(a.position.array,o*3);N.set(a.normal.array,o*3);if(a.color)C.set(a.color.array,o*3);if(a.uv)U.set(a.uv.array,o*2);
  if(g.index)for(let i=0;i<g.index.count;i++)I[k++]=g.index.array[i]+o;else for(let i=0;i<a.position.count;i++)I[k++]=i+o;o+=a.position.count}
 const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(N,3));g.setAttribute('color',new T.BufferAttribute(C,3));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setIndex(new T.BufferAttribute(I,1));return g}
const ball=(x,y,z,rx,ry,rz,c,s=20)=>paint(new T.SphereGeometry(1,s,Math.ceil(s*.75)).scale(rx,ry??rx,rz??rx).translate(x,y,z),c);
const box=(x,y,z,w,h,d,c)=>paint(new T.BoxGeometry(w,h,d).translate(x,y,z),c);
const cyl=(x,y,z,r1,r2,h,c,s=24)=>paint(new T.CylinderGeometry(r1,r2,h,s).translate(x,y,z),c);
const lathe=(pts,c,s=36)=>paint(new T.LatheGeometry(pts.map(p=>new T.Vector2(p[0],p[1])),s),c);
// uca doğru incelen boru
function tube(pts,rad,c,seg=16,sides=10,flat=1){const cv=new T.CatmullRomCurve3(pts.map(p=>p.isVector3?p:V(...p)));const g=new T.TubeGeometry(cv,seg,1,sides,false),p=g.attributes.position,v=V(),q=V();
 for(let i=0;i<=seg;i++){const u=i/seg,f=u*(rad.length-1),a=Math.min(rad.length-2,f|0),r=rad[a]+(rad[a+1]-rad[a])*(f-a);cv.getPointAt(u,q);for(let j=0;j<=sides;j++){const k=i*(sides+1)+j;v.fromBufferAttribute(p,k).sub(q).multiplyScalar(r);v.z*=flat;v.add(q);p.setXYZ(k,v.x,v.y,v.z)}}
 g.computeVertexNormals();return paint(seam(g),c)}
const canvas=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c};
const tex=(w,h,f,rx,ry)=>{const t=new T.CanvasTexture(canvas(w,h,f));t.encoding=T.sRGBEncoding;t.anisotropy=8;if(rx){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry||rx)}return t};
let featherBump;
function std(o={},rim=0){const m=new T.MeshStandardMaterial({vertexColors:true,roughness:.6,...o});
 if(rim)m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );',`float rimK=pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),2.6);outgoingLight+=(diffuseColor.rgb*.75+vec3(.25,.2,.14))*rimK*${rim.toFixed(2)};gl_FragColor=vec4(outgoingLight,diffuseColor.a);`)};
 if(rim)m.customProgramCacheKey=()=>'rim'+rim;return m}
const M={};
function mats(){featherBump=new T.CanvasTexture(canvas(256,256,(x,w)=>{x.fillStyle='#777';x.fillRect(0,0,w,w);for(let r=9;r>=0;r--)for(let i=-1;i<9;i++){const X=i*32+(r%2)*16,Y=r*28;const g=x.createLinearGradient(0,Y,0,Y+34);g.addColorStop(0,'#444');g.addColorStop(1,'#ddd');x.fillStyle=g;x.beginPath();x.ellipse(X+16,Y+8,17,26,0,0,7);x.fill()}}));featherBump.wrapS=featherBump.wrapT=T.RepeatWrapping;featherBump.repeat.set(5,4);
 M.f=std({roughness:.78,bumpMap:featherBump,bumpScale:.012},.55);M.w=std({roughness:.75,side:T.DoubleSide,morphTargets:true,morphNormals:true},.35);M.s=std({roughness:.38},.2);M.eye=std({roughness:.06});M.gold=std({roughness:.26,metalness:.42},.25);M.m=std({roughness:.62});M.p=std({roughness:.66},.12);M.g=std({roughness:.2},.15)}

// b gövde, h yüz, w açık desen, m koyu desen, k yanak, t kuyruk, c huzur, p fiyat, l açılış bölümü
const BIRDS=[
{n:'Fıstık',d:'Meraklı ve obur',b:'#3fbf4e',h:'#ffe04a',w:'#f3ee7e',m:'#33401f',k:'#3d6df0',t:'#1a5fc0',c:10,p:0,l:1,s:1,acc:'scarf',ac:'#ff5a4d',say:['Çekirdek kokusu mu aldım?','Bir lokma daha, söz!','Bugün çok güzelsin!','Ben mi yedim? Hiç de bile!']},
{n:'Bulut',d:'Hayalperest',b:'#3da9f5',h:'#ffffff',w:'#f3f7ff',m:'#3a4763',k:'#5a45d6',t:'#1f4fb0',c:15,p:400,l:1,s:1,say:['Bulutlar pamuk mudur sence?','Uçarken şarkı besteledim.','Cik cik, ilham geldi!']},
{n:'Limon',d:'Neşe kaynağı',b:'#ffcf1f',h:'#ffe866',w:'#fff6bd',m:'#eba70c',k:'#fff3c4',t:'#ffe680',e:'#b3283c',c:20,p:800,l:3,s:.95,acc:'flower',ac:'#ff6fae',say:['Güneş benden enerji alıyor!','Dans edelim mi?','Hadi hadi hadi!']},
{n:'Menekşe',d:'Uykucu prenses',b:'#8650ea',h:'#fff8ff',w:'#ece2ff',m:'#43327a',k:'#4322b8',t:'#33209a',c:28,p:1400,l:6,s:1,acc:'cap',ac:'#ffb84d',say:['Beş dakika daha...','Rüyamda darı tarlası gördüm.','Şşş, güzellik uykusu.']},
{n:'Pamuk',d:'Çok nazik',b:'#fff6ee',h:'#ffffff',w:'#fffaf4',m:'#e6d3c5',k:'#ffd3e2',t:'#fff1e2',e:'#d0405a',c:36,p:2200,l:9,s:.96,acc:'bow',ac:'#ff7fa8',say:['Rica etsem bir dut?','Ne zarif bir gün.','Tüylerime dikkat lütfen.']},
{n:'Zeytin',d:'Bilge kitap kurdu',b:'#7f9f2c',h:'#ffdc45',w:'#ded873',m:'#37401a',k:'#6b4fd0',t:'#28506b',c:44,p:3000,l:12,s:1.08,acc:'glass',ac:'#3b2414',say:['Biliyor muydun? Tüy sayılmaz.','Kitapta buna yer verilmiş.','Hmm, ilginç bir gözlem.']},
{n:'Perçem',d:'Sahne yıldızı',b:'#19bfae',h:'#fff3b8',w:'#d8fbe9',m:'#23635b',k:'#2f5fe0',t:'#127a92',crest:1,c:55,p:4200,l:16,s:1.04,acc:'bow',ac:'#7a2fd0',say:['Işıklar bana!','Perçemim bozulmadı ya?','İmza isteyen sıraya girsin.']},
{n:'Tarçın',d:'Sıcakkanlı fırıncı',b:'#f3944a',h:'#fff0c0',w:'#ffe6bd',m:'#9c5423',k:'#cf7bea',t:'#a34e1e',c:66,p:5600,l:20,s:1.06,acc:'scarf',ac:'#3fae6a',say:['Kurabiye pişirsek mi?','Tarçın kokusu evin kokusudur.','Gel ısın yanımda.']},
{n:'Alaca',d:'Korsan ruhlu',b:'#3a7bf0',h:'#fff06a',w:'#ffffff',m:'#4b6096',k:'#7a45e0',t:'#ffd23a',pied:1,c:80,p:7500,l:26,s:1.02,acc:'patch',ac:'#2b1a2e',say:['Hazine bu odada, eminim!','Yelkenler fora!','Arr... yani cik!']},
{n:'Gökkuşağı',d:'En nadir kuş',b:'#ff6b9e',b2:'#38c6dc',h:'#ffe04f',w:'#c4f3fa',m:'#6246c4',k:'#7b35ea',t:'#4f35cf',crest:1,c:120,p:12000,l:32,s:1.1,acc:'crown',ac:'#ffc53a',say:['Halkım, merhaba!','Bugün yedi renk birden hissediyorum.','Tacım eğri mi?']},
{n:'Kiraz',d:'Yaramaz',b:'#f2416b',h:'#ffe9ee',w:'#ffd7df',m:'#7d1c3b',k:'#ffb02e',t:'#a01846',c:24,p:1100,l:5,s:.88,acc:'flower',ac:'#ffffff',say:['Yakalayamazsın ki!','Ben yapmadım, rüzgâr yaptı!','Hihihi!']},
{n:'Gece',d:'Gizemli',b:'#3b3f78',h:'#cfd8ff',w:'#aab6f2',m:'#1b1d44',k:'#ffce4a',t:'#23265c',e:'#5a3bd8',c:95,p:9000,l:29,s:1.04,acc:'scarf',ac:'#ffce4a',say:['Yıldızlar bana sır verir.','Ay doğunca uyanırım.','Sessizlik de bir şarkıdır.']},
{n:'Kara Kont',hide:1,d:'',b:'#2b2536',h:'#3a3348',w:'#5b5270',m:'#17131f',k:'#8a45e0',t:'#1d1826',e:'#c22a3a',c:0,p:0,l:999,s:1.1,acc:'bow',ac:'#d92b3a',say:['Gak!']}];

