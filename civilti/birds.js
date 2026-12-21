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
 M.f=std({roughness:.78,bumpMap:featherBump,bumpScale:.012},.55);M.w=std({roughness:.75,side:T.DoubleSide,morphTargets:true,morphNormals:true},.35);M.s=std({roughness:.38},.2);M.eye=std({roughness:.06});M.gold=std({roughness:.26,metalness:.42},.25);M.m=std({roughness:.55});M.g=std({roughness:.2},.15)}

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

function feather(L,wd,c1,c2,k=1){ // kök (0,0,0), -y yönünde uzar, düzlem normali x
 return paint(warp(new T.SphereGeometry(1,8,9),v=>{const u=(1-v.y)/2;v.z*=wd*(.45+.75*Math.sin(Math.min(1,u*1.15)*Math.PI*.62));v.x=v.x*.022+Math.sin(u*2.6)*.03*k;v.y=-u*L}),(x,y,z)=>{const e=Math.abs(z)/(wd*.8),u=-y/L;return e>.62||u>.88?c2:c1})}
function wingGeo(B,sx){const m=lin(B.m),w=lin(B.w),b=lin(B.b),F=[],O=[];const add=(g,fm,om)=>{F.push(g.clone().applyMatrix4(fm));O.push(g.applyMatrix4(om))};
 const Mx=(px,py,pz,rx,ry,rz)=>new T.Matrix4().compose(V(px,py,pz),new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz,'XYZ')),V(1,1,1));
 const lay=(n,L,wd,c1,c2,off,span,amin,amax)=>{for(let i=0;i<n;i++){const u=i/(n-1),l=L*(.8+.35*Math.sin(u*2.4));
  add(feather(l,wd,c1,c2),Mx(.02+off-.05*u,.02-.2*u*L*1.4,.17-.34*u,.34+u*.12,0,.05),
   new T.Matrix4().makeTranslation(.02+span*u,-.02-.05*u,-.03-off*.8).multiply(new T.Matrix4().makeRotationZ(amin+(amax-amin)*u*u)).multiply(new T.Matrix4().makeRotationY(Math.PI/2)))}};
 lay(11,.92,.085,mixc(m,b,.25),mixc(m,w,.35),0,.72,-.05,1.42);lay(9,.58,.085,m,w,.035,.6,-.05,1.3);lay(7,.36,.08,m,w,.07,.48,-.05,1.2);lay(5,.22,.085,mixc(m,w,.55),w,.095,.34,-.05,1.1);
 const f=merge(F),o=merge(O);if(sx<0)for(const g of[f,o]){for(const a of['position','normal']){const q=g.attributes[a].array;for(let i=0;i<q.length;i+=3)q[i]*=-1}const q=g.index.array;for(let i=0;i<q.length;i+=3){const t=q[i];q[i]=q[i+1];q[i+1]=t}}
 f.morphAttributes.position=[o.attributes.position];f.morphAttributes.normal=[o.attributes.normal];return f}
const cacheG={};
function birdGeo(i){if(cacheG[i])return cacheG[i];const B=BIRDS[i],h=lin(B.h),b=lin(B.b),b2=lin(B.b2||B.b),w=lin(B.w),m=lin(B.m),ye=lin('#fff27d'),G={};
 const body=warp(new T.SphereGeometry(1,72,66),v=>{const y=v.y,u=Math.max(0,-y-.1);v.x*=.47*(1-.32*u*u+.04*y);v.z*=.45*(1-.1*u);if(v.z>0)v.z+=.09*(1-y*y)*v.z/.45;v.z-=u*u*.38;v.y=y*.66});
 paint(body,(x,y,z)=>{let c=mixc(b2,b,(y+.5)/.7);c=mixc(c,h,(y-.36)*7);if(z>.1)c=mixc(c,lin('#ffffff'),.16*Math.max(0,z-.1)*2.2);if(B.pied&&Math.sin(x*7+2)+Math.sin(y*9+1)>.75)c=ye;if(z<-.12&&y>-.15)c=Math.sin(y*46+Math.abs(x)*7)>.1?m:w;return c});
 body.attributes.uv&&0;G.body=merge([body]);
 const head=warp(new T.SphereGeometry(1,96,72),v=>{const z=v.z,y=v.y;v.x*=.475-.03*Math.max(0,y);v.y*=.445;v.z*=.455;if(z>0&&y<.2)v.z+=.03*z;if(y<-.35)v.multiplyScalar(1+.03*(-.35-y))});
 paint(head,(x,y,z)=>{const nape=z+.12*Math.abs(x)*4-.05+(y>.25?(y-.25)*1.1:0)*-1;const s=Math.sin(Math.atan2(y+.12,-z+.35)*21+Math.abs(x)*5);return nape<-.02?(s>.05?m:w):mixc(w,h,(nape+.02)*22)});
 const H=[head];G.hs=[];
 for(const s of[-1,1]){G.hs.push(ball(s*.375,-.17,.185,.075,.095,.12,B.k,16));for(const[a,d,e]of[[.075,-.335,.32],[.2,-.32,.26]])G.hs.push(ball(s*a,d,e,.036,.042,.028,B.m,10));G.hs.push(ball(s*.055,.0,.465,.06,.045,.045,B.b=='#3da9f5'||B.b=='#8650ea'||B.b=='#3b3f78'?'#6f8ff5':'#f2a99b',14))}
 G.hs.push(tube([[0,-.015,.42],[0,-.03,.56],[0,-.12,.625],[0,-.235,.57]],[.115,.105,.07,.012],(x,y)=>mixc(lin('#ffb23e'),lin('#e07a1c'),(-y-.08)*5),14,14));
 if(B.crest)for(let k=0;k<7;k++){const a=(k-3)*.3;H.push(tube([[Math.sin(a)*.1,.36,.1-k%2*.06],[Math.sin(a)*.24,.62,.06],[Math.sin(a)*.42,.7+.08*Math.cos(a),-.1]],[.05,.06,.008],k%2?B.b:B.b2||B.h,8,8,.6))}
 G.head=merge(H);const hs=G.hs;
 for(const s of[-1,1])hs.push(ball(s*.215,.075,.325,.142,.155,.12,'#ffffff',26));
 hs.push(ball(0,-.115,.425,.07,.05,.05,'#7a1626',12));G.hard=merge(hs);
 G.iris=merge([ball(0,0,0,.098,.108,.04,B.e||'#4a2a12',22),ball(0,0,.012,.07,.08,.04,'#120a14',20),ball(-.03,.042,.044,.026,.03,.014,'#ffffff',10),ball(.032,-.035,.045,.012,.013,.008,'#ffffff',8)]);
 G.lid=paint(new T.SphereGeometry(1,20,10,0,Math.PI*2,0,Math.PI/2).scale(.153,.165,.133),mixf(h,m,.12));
 G.jaw=tube([[0,-.03,0],[0,-.07,.09],[0,-.055,.14]],[.07,.05,.012],'#d9701a',8,10);/*mHinge*/
 G.wl=wingGeo(B,-1);G.wr=wingGeo(B,1);
 const tl=[],tc=lin(B.t);for(let k=0;k<7;k++){const a=(k-3);const g=feather(.98-Math.abs(a)*.11,.075,tc,mixc(tc,lin('#ffffff'),.22));g.rotateY(Math.PI/2);g.rotateZ(a*.055);g.translate(a*.026,0,-Math.abs(a)*.014);tl.push(g)}G.tail=merge(tl);
 const ft=[];for(const s of[-1,1]){ft.push(tube([[s*.15,.2,-.02],[s*.15,.03,0]],[.05,.04],'#e89a90',4,8));for(const a of[-.4,0,.4])ft.push(tube([[s*.15,.045,0],[s*.15+Math.sin(a)*.1,.06,.1],[s*.15+Math.sin(a)*.17,-.02,.17]],[.036,.036,.018],'#f0a99e',6,7))}G.feet=merge(ft);
 G.acc=accGeo(B);return cacheG[i]=G}
const mixf=(a,b,k)=>()=>mixc(a,b,k);
function accGeo(B){const c=B.ac,L=[];if(!B.acc)return;
 if(B.acc=='scarf'){const g=new T.TorusGeometry(.385,.085,12,36).rotateX(Math.PI/2).scale(1,1,1.05);L.push(paint(g.translate(0,-.36,.0),(x,y,z)=>Math.sin(Math.atan2(z,x)*9)>.4?lin('#fff4dc'):lin(c)));L.push(paint(warp(new T.BoxGeometry(.17,.42,.05,3,6,1),v=>{v.z+=Math.sin(v.y*8)*.03}).rotateZ(-.18).translate(.2,-.6,.42),(x,y)=>y<-.76?lin('#fff4dc'):lin(c)));return{h:merge(L),m:'m'}}
 if(B.acc=='bow'){for(const s of[-1,1])L.push(paint(warp(new T.SphereGeometry(1,16,12),v=>{v.y*=.6+.5*(v.x+1)/2;}).scale(.13,.12,.055).rotateZ(.05).scale(s,1,1).translate(s*.14,-.42,.42),c));if(1)L[0].index.array.reverse();L.push(ball(0,-.42,.45,.05,.055,.05,'#ffffff',12));return{h:merge(L),m:'g'}}
 if(B.acc=='flower'){for(let i=0;i<6;i++){const a=i*Math.PI/3;L.push(ball(Math.cos(a)*.085,Math.sin(a)*.085,0,.06,.06,.028,c,12))}L.push(ball(0,0,.025,.05,.05,.035,'#ffc93c',12));const g=merge(L);g.scale(1.25,1.25,1.25);g.rotateY(.75);g.rotateX(-.5);g.translate(.34,.33,.18);return{h:g,m:'m'}}
 if(B.acc=='glass'){for(const s of[-1,1])L.push(paint(new T.TorusGeometry(.17,.02,10,28).translate(s*.215,.075,.455),c));L.push(tube([[-.05,.1,.47],[0,.125,.49],[.05,.1,.47]],[.018,.018],c,6,6));for(const s of[-1,1])L.push(tube([[s*.385,.1,.45],[s*.47,.12,.2],[s*.47,.1,-.05]],[.016,.016],c,6,6));return{h:merge(L),m:'g'}}
 if(B.acc=='cap'){L.push(tube([[0,.26,-.02],[.03,.48,-.04],[.16,.66,-.1],[.36,.62,-.14]],[.4,.3,.13,.03],(x,y,z)=>Math.sin((y+x*.6)*26)>0?lin('#fff4dc'):lin(c),18,22));L.push(ball(.4,.58,-.14,.075,.075,.075,'#ffffff',14));L.push(paint(new T.TorusGeometry(.395,.055,10,32).rotateX(Math.PI/2).translate(0,.25,-.02),'#ffffff'));return{h:merge(L),m:'m'}}
 if(B.acc=='patch'){L.push(ball(.225,.08,.425,.135,.14,.05,c,18));L.push(paint(new T.TorusGeometry(.485,.017,8,48).rotateX(Math.PI/2).rotateZ(-.24).translate(0,.13,.0),c));return{h:merge(L),m:'g'}}
 if(B.acc=='crown'){L.push(paint(warp(new T.CylinderGeometry(.25,.21,.2,40,3,true),v=>{const a=Math.atan2(v.z,v.x);if(v.y>.05)v.y+=.1*Math.max(0,Math.cos(a*5))}),c));for(let i=0;i<5;i++){const a=i*Math.PI*2/5;L.push(ball(Math.cos(a)*.26,.22,Math.sin(a)*.26,.035,.035,.035,['#ff4d6d','#45c4ff'][i%2],10))}const g=merge(L);g.rotateX(-.12);g.translate(0,.5,-.02);return{h:g,m:'gold'}}}
class Bird3D{constructor(i,sh=true){const B=BIRDS[i],G=birdGeo(i),o=this;o.B=B;o.k=i;const mk=(g,m,p)=>{const q=new T.Mesh(g,m);q.castShadow=sh;q.receiveShadow=sh;p.add(q);return q};
  o.root=new T.Group;o.sq=new T.Group;o.root.add(o.sq);o.feet=mk(G.feet,M.s,o.sq);o.body=new T.Group;o.body.position.y=.74;o.sq.add(o.body);mk(G.body,M.f,o.body);
  o.head=new T.Group;o.head.position.set(0,.62,.07);o.body.add(o.head);mk(G.head,M.f,o.head);mk(G.hard,M.s,o.head);
  o.eyes=[-1,1].map(s=>{const g=new T.Group;g.position.set(s*.215,.075,.325);o.head.add(g);const p=new T.Group;g.add(p);const q=mk(G.iris,M.eye,p);q.position.z=.092;q.castShadow=false;const l=mk(G.lid,M.f,g);l.castShadow=false;return{p,l,s}});
  o.jaw=new T.Group;o.head.add(o.jaw);mk(G.jaw,M.s,o.jaw);
  o.wings=[G.wl,G.wr].map((g,j)=>{const s=j?1:-1,q=mk(g,M.w,o.body);q.position.set(s*.43,.3,-.03);q.morphTargetInfluences=[0];return q});
  o.tail=new T.Group;o.tail.position.set(0,-.46,-.3);o.tail.rotation.x=.5;o.body.add(o.tail);mk(G.tail,M.w0||(M.w0=std({roughness:.6,side:T.DoubleSide},.35)),o.tail);
  if(G.acc)mk(G.acc.h,M[G.acc.m],o.head);
  o.p={fly:0,flap:0,lean:.24,hx:0,hy:0,hz:0,lid:0,jaw:0,lx:0,ly:0,sq:0,wing:0,happy:0,tail:0};o.pose()}
 pose(){const p=this.p,o=this,f=p.fly;o.body.rotation.x=p.lean+f*.75;o.body.position.y=.74+f*.1;o.head.rotation.set(-p.lean*.9-f*.62+p.hx,p.hy,p.hz);o.feet.position.y=f*.35;o.feet.position.z=-f*.1;o.feet.rotation.x=f*.9;
  const s=p.sq;o.sq.scale.set(1+s*.5,1-s,1+s*.5);
  o.wings.forEach((w,j)=>{const d=j?1:-1,op=Math.max(f,p.wing);w.morphTargetInfluences[0]=op;w.rotation.set(0,d*op*(p.flap*1.05+.1),d*(op>f?(op-f)*.7:0))});
  o.tail.rotation.x=.5-f*.35+p.tail;o.jaw.rotation.x=p.jaw*.42;o.jaw.position.set(0,-.1-p.jaw*.012,.4);
  for(const e of o.eyes){e.p.rotation.set(-p.ly*.35,p.lx*.4+e.s*.2,0);const l=Math.max(p.lid,0);e.l.rotation.x=-1.25+l*1.95;e.l.visible=true}}}
