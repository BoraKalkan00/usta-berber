// ---- Canlılar: Blender'da yapılan karakter ve kuş modelleri, kemikler, duruşlar, yürüyüş ----
const SAN=(()=>{const s=atob(SANAT.d),a=new Uint8Array(s.length);for(let i=0;i<s.length;i++)a[i]=s.charCodeAt(i);SANAT.d='';const B=a.buffer,C={};
 return n=>{if(C[n])return C[n];const m=SANAT.m[n],N=m.n,u=o=>new Uint8Array(B,o,N),v3=(o,k,A)=>{const q=new A(B,o,N*3),r=new Float32Array(N*3);for(let i=0;i<N;i++)for(let j=0;j<3;j++)r[i*3+j]=q[i+j*N]*k;return r};
  return C[n]={N,P:v3(m.p,1/8192,Int16Array),Q:v3(m.q,1/127,Int8Array),I:new Uint16Array(B,m.i,m.f*3),k:u(m.k),l:u(m.l),t:u(m.t),a:u(m.a),g:u(m.g),b:u(m.b),c:u(m.c),w:u(m.w),P2:m.P!=null&&v3(m.P,1/8192,Int16Array),Q2:m.Q!=null&&v3(m.Q,1/127,Int8Array)}}})();
// gölgede renk griye değil, sıcak koyuya döner
const golge=(c,a,o,i)=>{o[i]=c.r*(a+(1-a)*.46);o[i+1]=c.g*(a+(1-a)*.24);o[i+2]=c.b*(a+(1-a)*.36)};
// modül listesini renklendirip tek ağ yapar
function kur(list,pal,f){let nv=0,ni=0;for(const n of list){const m=SAN(n);nv+=m.N;ni+=m.I.length}const g=new T.BufferGeometry,P=new Float32Array(nv*3),Q=new Float32Array(nv*3),C=new Float32Array(nv*3),G=new Float32Array(nv),I=new Uint32Array(ni),sI=new Uint16Array(nv*4),sW=new Float32Array(nv*4),two=list.some(n=>SAN(n).P2),P2=two&&new Float32Array(nv*3),Q2=two&&new Float32Array(nv*3),K=SANAT.k.map(k=>pal[k]);let o=0,e=0;const c=new T.Color;
 for(const n of list){const m=SAN(n);P.set(m.P,o*3);Q.set(m.Q,o*3);if(two){P2.set(m.P2||m.P,o*3);Q2.set(m.Q2||m.Q,o*3)}
  for(let i=0;i<m.N;i++){const j=o+i,A=K[m.k[i]],B=K[m.l[i]];c.copy(A||PEMBE).lerp(B||PEMBE,m.t[i]/255);if(f)f(c,SANAT.k[m.k[i]],m.P[i*3],m.P[i*3+1],m.P[i*3+2],m,i,P,j,P2);golge(c,m.a[i]/255,C,j*3);G[j]=m.g[i]/255;sI[j*4]=m.b[i];sI[j*4+1]=m.c[i];sW[j*4+1]=m.w[i]/255;sW[j*4]=1-sW[j*4+1]}
  for(let i=0;i<m.I.length;i++)I[e++]=m.I[i]+o;o+=m.N}
 const at=(k,a,n)=>g.setAttribute(k,new T.BufferAttribute(a,n));at('position',P,3);at('normal',Q,3);at('color',C,3);at('aG',G,1);at('skinIndex',sI,4);at('skinWeight',sW,4);g.setIndex(new T.BufferAttribute(I,1));if(two){g.P2=P2;g.Q2=Q2}return g}
const PEMBE=new T.Color('#ff00ff');
// kil malzemesi: aG parlaklık (göz, düğme, gaga)
function kil(o={}){const m=new T.MeshStandardMaterial({vertexColors:true,roughness:.68,...o});m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float aG;varying float vG;').replace('#include <begin_vertex>','#include <begin_vertex>\nvG=aG;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vG;').replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(roughness,.09,vG);')};m.customProgramCacheKey=()=>'kil';return m}
// ---- renkler ----
const dkc=(c,k=.35)=>{const a=lin(c),b=lin('#3a1530');return new T.Color(a.r*(1-k)+b.r*a.r*k*1.2,a.g*(1-k)+b.g*a.g*k*1.2,a.b*(1-k)+b.b*a.b*k*1.2)},ltc=(c,k=.25)=>lin(c).multiplyScalar(1-k).add(new T.Color(k,k,k)),mx2=(a,b,k)=>lin(a).lerp(lin(b),k);
function insanRenk(o){const L=lin,h=o.hair,H=L(h),sk=o.skin||'#ffc79a',hc=o.hc||'#e0573a',hh=o.hh||'#f2c766',W=L('#ffffff'),ey=L(o.eye||'#4a8a4a'),hot=L('#ffb56a'),su=o.shoe||'#7d4526';
 return{sk:L(sk),bl:mx2(sk,'#ff6a55',.55),wh:W,hl:W,pu:L('#1c1014'),e:ey,e2:ey.clone().multiplyScalar(2.1).add(new T.Color(.04,.04,.04)),la:L('#33191a'),br:dkc(h,(H.r+H.g+H.b)/3<.5?.25:.45),mo:L('#7d1f2c'),to:L('#f0707a'),ha:H,ha2:new T.Color(H.r*.62+hot.r*Math.sqrt(H.r)*.38,H.g*.62+hot.g*Math.sqrt(H.g)*.38,H.b*.62+hot.b*Math.sqrt(H.b)*.38),ri:L('#f2566f'),sh:L(o.shirt),sh2:ltc(o.shirt,.18),pa:L(o.pants),pa2:ltc(o.pants,.12),st:L(o.skirt||'#ffffff'),wh2:L('#fff8ec'),go:L('#ffc23a'),bo:L(su),bo2:ltc(su,.14),so:L('#f4e3c6'),so2:L('#4a3a3a'),
 sc:L(o.scarf||'#ffffff'),sc2:L(o.scarf=='#ffffff'?'#cfe6ff':'#fff8ec'),ve:L(o.vest||'#ffffff'),ap:L(o.apron||'#ffffff'),be:L('#6b4028'),gl:L('#ffffff'),hs:L(hh),hs2:dkc(hh,.32),hb:L(o.hh?'#4a2f20':'#ef6248'),hc:L(hc),hc2:hc=='#fffaf4'||hc=='#ffffff'?W:ltc(hc,.35),pi:L('#ffa9c4'),f1:L('#35b9d6'),f1b:L('#e8fbff'),f2:L('#ffcf45'),f2b:L('#fff6d0'),j1:L('#f04a68'),j2:L('#3fb8f5'),gz:L('#4a2f3a'),cy:L('#7fd4f2')}}
function kusRenk(B){const L=lin,W=L('#ffffff'),e=L(B.e||'#6b3f1d'),mb=mx2(B.m,B.b,.2),bk=B.bc||'#ffb43a',cool=/^#(3da9f5|8650ea|3b3f78|7fd3f7|3a7bf0|3fbf4e)$/.test(B.b);return{b:L(B.b),h:L(B.h),w:L(B.w),m:L(B.m),k:L(B.k),t:L(B.t),t2:mx2(B.t,B.b,.5),mb,mc:mb,e,e2:e.clone().multiplyScalar(2.2).add(new T.Color(.03,.03,.03)),bk:L(bk),bk2:B.bc?dkc(bk,.35):L('#e07b1a'),ce:L(B.ce||(cool?'#6f8ff5':'#f2a99b')),ft:L('#f2a08e'),ft2:L('#d97f72'),wh:W,hl:W,pu:L('#1a1016'),a1:L(B.ac||'#ff5a4d'),a2:L('#fff4dc'),go:L('#ffc23a'),j1:L('#f04a68'),j2:L('#3fb8f5')}}
// kuş boyama: alt gövde rengi, alacalı desen, iri gaga
const kusBoya=B=>{const b=lin(B.b),b2=B.b2&&lin(B.b2),pi=B.pied&&(typeof B.pied=='string'?lin(B.pied):lin('#fff27d')),bk=B.bk||1,cc=B.cc&&lin(B.cc),W=lin('#ffffff');return(c,k,x,y,z,m,i,P,j,P2)=>{
  if((k=='b'||k=='h')&&m.b[i]<2&&m.g[i]==0&&c&&y<1.12){if(b2)c.lerp(b2,Math.max(0,Math.min(1,(.95-y)/.55)));if(pi){if(typeof B.pied=='string'){const d=Math.hypot(x*1.15,(y-.66)*.92);if(z>.1)c.lerp(pi,Math.max(0,Math.min(1,(.42-d)*9)))}else c.lerp(pi,Math.max(0,Math.min(1,(Math.sin(x*6+2)+Math.sin(y*8+1)-.55)*3)))}else if(z>.12)c.lerp(W,.16*Math.max(0,1-Math.hypot(x*1.6,y-.62)*1.5))}
  if(cc&&m.crest)c.copy(cc).lerp(W,m.t[i]/255*.3);
  if(bk!=1&&(k=='bk'||k=='bk2')){const f=(q)=>{q[j*3]=x*Math.min(1.35,.6+.4*bk);q[j*3+1]=1.2+(y-1.2)*(bk>1?Math.min(1.5,bk):bk);q[j*3+2]=.40+(z-.40)*bk};f(P);if(P2)f(P2)}}};
// ---- insan ----
const JN=SANAT.j,KJ=SANAT.kj;
const kemik=(p,x,y,z,o=[0,0,0])=>{const b=new T.Bone;b.position.set(x-o[0],y-o[1],z-o[2]);p.add(b);return b};
const GEO={};
function insanGeo(o){const k=JSON.stringify(o);if(GEO[k])return GEO[k];const hat=o.hat&&o.hat!='tac'?o.hat:'',l=['yuz'+(o.kiz?1:0),'sac_'+(o.cut||'kisa')+'_'+hat,'ust',o.bib?'pan1':'pan0','bot'];if(!SANAT.m[l[1]])l[1]='sac_kisa_'+(SANAT.m['sac_kisa_'+hat]?hat:'');for(const q of['skirt','scarf','vest','apron'])if(o[q])l.push(q);if(!o.bib&&!o.apron&&!o.skirt)l.push('belt');if(o.hat)l.push('h_'+o.hat);if(o.glass)l.push('gozluk');if(o.stache)l.push('biyik');return GEO[k]=kur(l,insanRenk(o))}
function person(o){const g=new T.Group,J=JN,hip=kemik(g,...J.hip),spine=kemik(hip,...J.spine,J.hip),head=kemik(spine,...J.head,J.spine),P={hip,bd:hip,body:spine,head,arm:[],fore:[],leg:[],shin:[],lid:[],hand:[]};
 for(const s of[-1,1]){const a=kemik(spine,s*J.arm[0],J.arm[1],J.arm[2],J.spine),f=kemik(a,s*(J.foreX[0]-J.arm[0]),J.foreX[1]-J.arm[1],J.foreX[2]-J.arm[2]),h=new T.Group;h.position.set(s*(J.hand[0]-J.foreX[0]),J.hand[1]-J.foreX[1],J.hand[2]-J.foreX[2]);f.add(h);const l=kemik(hip,s*J.leg[0],J.leg[1],J.leg[2],J.hip),k=kemik(l,s*(J.shin[0]-J.leg[0]),J.shin[1]-J.leg[1],J.shin[2]-J.leg[2]),e=kemik(head,s*J.eye[0],J.eye[1],J.eye[2],J.head);e.rotation.order='YXZ';e.rotation.y=s*J.eyeY;P.arm.push(a);P.fore.push(f);P.hand.push(h);P.leg.push(l);P.shin.push(k);P.lid.push(e)}
 P.brow=kemik(head,0,1.3,.2,J.head);P.swing=kemik(head,0,1.12,0,J.head);P.hat=kemik(head,0,1.4,-.03,J.head);
 const q=new T.SkinnedMesh(insanGeo(o),M.ki||(M.ki=kil({skinning:true})));q.castShadow=true;q.receiveShadow=false;q.frustumCulled=false;g.add(q);g.updateMatrixWorld(true);
 q.bind(new T.Skeleton([hip,spine,head,P.arm[0],P.fore[0],P.arm[1],P.fore[1],P.leg[0],P.shin[0],P.leg[1],P.shin[1],P.lid[0],P.lid[1],P.brow,P.swing,P.hat]));P.an={m:0,h:0,sq:0,ly:0,lt:Math.random()*3,lv:0,bl:1+Math.random()*3,sx:0,sz:0,vx:0,vz:0,vy:0,py:0,pa:null,joy:0,sd:Math.random()*20,k:0};
 g.scale.setScalar(1.24);dur(P,0,0,{});return{g,P,o}}
const kf=(u,k)=>{for(let i=1;i<k.length;i++)if(u<=k[i][0]){const a=k[i-1],b=k[i],v=(u-a[0])/(b[0]-a[0]),s=v*v*(3-2*v);return a[1]+(b[1]-a[1])*s}return k[k.length-1][1]};
const AX=new T.Vector3,damp=(a,b,k,d)=>a+(b-a)*(1-Math.exp(-k*d));
// kol: ileri (rx), yana (rz: gövdeye yaklaşma), içe (ry), dirsek
const kol=(P,j,ileri,yan,ic,dir)=>{const s=j?1:-1;P.arm[j].rotation.set(-ileri,s*ic,s*yan);AX.set(s*-.7071,-.7071,0).multiplyScalar(s);AX.set(-.7071,-.7071*s,0);P.fore[j].quaternion.setFromAxisAngle(AX,dir)};
// ph adım evresi, q: {sp hız, hold yük, tool 0/1/2, sw vuruş 1->0, pack, acc:[ax,az], dA dönüş hızı, look}
function dur(P,t,dt,q){const a=P.an,sp=q.sp||0,run=Math.min(1.25,sp/3.2),mv=sp>.25;a.m=dt?damp(a.m,mv?Math.min(1,.45+run*.55):0,11,dt):0;a.h=dt?damp(a.h,q.hold?1:0,12,dt):0;const m=a.m,i=1-m,s=Math.sin(q.ph||0),c=Math.cos(q.ph||0),c2=Math.cos(2*(q.ph||0)),T0=t+a.sd,br=Math.sin(T0*2.2),w=Math.sin(T0*.62)*i;
 // bakış ve göz kırpma
 a.lt-=dt;if(a.lt<0){a.lt=1.4+Math.random()*3;a.lv=Math.random()<.35?0:(Math.random()-.5)*1.5;a.lp=(Math.random()-.4)*.3}a.ly=damp(a.ly,mv||q.pack?0:a.lv,6,dt);a.lq=damp(a.lq||0,mv?0:a.lp||0,6,dt);a.bl-=dt;if(a.bl<0)a.bl=Math.random()<.2?.32:1.8+Math.random()*3.4;const bl=a.bl<.16?Math.sin(a.bl/.16*Math.PI):0;
 a.joy=Math.max(0,a.joy-dt);const J=a.joy>0&&!mv?Math.min(1,a.joy*4):0,hop=J?Math.abs(Math.sin(t*9)):0;
 const lid=Math.max(bl,-.05*J)-.05;for(const e of P.lid)e.rotation.x=-1.02+1.7*lid;P.brow.position.y=1.3-JN.head[1]+.016*J+.008*Math.sin(T0*.9)*i;
 // kalça ve bacak
 P.hip.position.set(.020*w,JN.hip[1]+m*(.062*c*c-.03)+hop*.16-(J?.0:0)+.004*br*i,0);P.hip.rotation.set(0,m*.17*s,m*.05*c+.035*w);const st=1+.035*m*c2+(J?(hop-.4)*.09:0)+.010*br*i;P.body.scale.set(1/Math.sqrt(st),st,1/Math.sqrt(st));
 for(let j=0;j<2;j++){const d=j?-1:1,F=d*s,D=d*c;P.leg[j].rotation.set(-(F*.88*run+.10)*m+J*hop*-.35,0,-P.hip.rotation.z+(j?1:-1)*(.03*i+J*hop*.14));P.shin[j].rotation.x=m*(.22+1.35*Math.max(0,D)*Math.min(1,run+.2))+J*hop*.7}
 // gövde ve baş: gövde adıma, baş gövdeye karşı döner; hızlanınca öne yatar
 const ax=q.ac||0;P.body.rotation.set(m*(.10+.05*run)+a.h*-.13+Math.max(-.16,Math.min(.2,ax*.016))+(q.eg||0),-m*.30*s+(q.tw||0)+.05*w,-.05*w-Math.max(-.16,Math.min(.16,(q.dA||0)*.022)));
 P.head.rotation.set(-.13*i*(1-a.h)-.09*m+.045*m*Math.cos(2*(q.ph||0)-1)+a.h*.05+a.lq+.02*br*i-J*.18+(q.hx||0),.14*m*s+a.ly-(q.tw||0)*.6,.05*w+.03*m*s+Math.sin(T0*.37)*.06*i+(J?Math.sin(t*9)*.10:0));
 // kollar
 const sw=q.sw>0?1-q.sw:-1;for(let j=0;j<2;j++){const d=j?-1:1;let il=d*s*.95*run*m+.05*i*Math.sin(T0*1.1+j),ya=-.60+.06*m+.03*br*i,ic=0,di=.28+.95*m*Math.min(1,run)+.12*i;
  if(q.pack){il=.95+Math.sin(t*13+j*Math.PI)*.30;di=.95;ya=-.45;ic=-.25}
  if(q.tool!=null&&!q.hold){if(j==0){if(q.tool==0){il=sw<0?.55-d*s*.12*m:kf(sw,[[0,.6],[.22,1.95],[.5,.30],[.68,.22],[1,.55]]);di=sw<0?1.05:kf(sw,[[0,1.05],[.22,1.15],[.5,.05],[.68,.10],[1,1.05]]);ya=sw<0?-.55:kf(sw,[[0,-.55],[.22,-.30],[.5,-.75],[1,-.55]])}
     else if(q.tool==1){il=sw<0?.75:.95;di=.55;ya=-.5;ic=sw<0?-.2:kf(sw,[[0,-.2],[.25,.85],[.6,-1.15],[1,-.2]])}
     else{il=.42;di=1.25;ya=-.55;ic=-.15}}
    else if(q.tool==2&&sw>=0){il=kf(sw,[[0,.4],[.35,1.35],[.7,.8],[1,.4]]);di=kf(sw,[[0,.7],[.35,.2],[.7,1.5],[1,.7]]);ya=-.4;ic=-.25}}
  if(J){il=il*(1-J)+J*(2.75+Math.sin(t*18+j)*.12);ya=ya*(1-J)+J*.05;di=di*(1-J)+J*.35}
  if(a.h>.01){il=il*(1-a.h)+a.h*(1.02+.03*m*s*d);di=di*(1-a.h)+a.h*.62;ya=ya*(1-a.h)-a.h*.52;ic=ic*(1-a.h)-a.h*.10}
  if(q.el&&q.el[j]){[il,ya,ic,di]=q.el[j]}
  kol(P,j,il,ya,ic,di)}
 // yay: örgü, at kuyruğu, şapka gecikmeli gelir
 if(dt){const h=Math.min(dt,.04),tx=Math.max(-.7,Math.min(.7,sp*.10+ax*.02+m*.12*Math.cos(2*(q.ph||0)-.6))),tz=Math.max(-.5,Math.min(.5,(q.dA||0)*.06+m*.10*s));a.vx+=((tx-a.sx)*95-a.vx*9)*h;a.sx+=a.vx*h;a.vz+=((tz-a.sz)*95-a.vz*9)*h;a.sz+=a.vz*h}
 P.swing.rotation.set(a.sx,0,a.sz);P.hat.rotation.set(-a.sx*.10,0,a.sz*.12);P.hat.position.y=1.4-JN.head[1]+Math.max(0,.018*m*Math.cos(2*(q.ph||0)-1.2))+hop*.03}
// ---- kahraman kuş: tek ağ, 11 kemik, kanat açık/kapalı biçim ----
const KGEO={};function kusGeo(i){const ob=typeof i!='number';if(!ob&&KGEO[i])return KGEO[i];const B=ob?i:BIRDS[i],l=['kus'];if(B.acc&&SANAT.m['a_'+B.acc])l.push('a_'+B.acc);if(B.crest)l.push('a_crest');SAN('a_crest').crest=1;const g=kur(l,kusRenk(B),kusBoya(B)),n=g.attributes.position.count,dp=new Float32Array(g.P2),dn=new Float32Array(g.Q2);g.morphAttributes.position=[new T.BufferAttribute(dp,3)];g.morphAttributes.normal=[new T.BufferAttribute(dn,3)];if(!ob)KGEO[i]=g;return g}
class Bird3D{constructor(i,sh=true){const o=this;o.B=typeof i=='number'?BIRDS[i]:i;o.k=i;o.root=new T.Group;o.sq=new T.Group;o.root.add(o.sq);const E=KJ.eye,HB=[0,.74,0],HH=[0,1.08,0],body=o.body=kemik(o.sq,...HB),head=o.head=kemik(body,...HH,HB),jaw=o.jaw=kemik(head,0,1.16,.42,HH);
  const eye=s=>{const l=kemik(head,s*E[0],E[1],E[2],HH);l.rotation.order='YXZ';l.rotation.y=s*KJ.eyeY;return l};o.lids=[-1,1].map(eye);o.iris=[-1,1].map(eye);o.wings=[-1,1].map(s=>kemik(body,s*.36,.98,-.03,HB));o.tail=kemik(body,0,.42,-.42,HB);o.feet=kemik(o.sq,0,.3,0);
  const q=o.mesh=new T.SkinnedMesh(kusGeo(i),M.kk||(M.kk=kil({skinning:true,morphTargets:true,morphNormals:true,side:T.DoubleSide})));q.castShadow=sh;q.receiveShadow=false;q.frustumCulled=false;q.morphTargetInfluences=[0];o.sq.add(q);o.root.updateMatrixWorld(true);q.bind(new T.Skeleton([body,head,jaw,...o.lids,...o.iris,...o.wings,o.tail,o.feet]));
  o.p={fly:0,flap:0,lean:.2,hx:0,hy:0,hz:0,lid:0,jaw:0,lx:0,ly:0,sq:0,wing:0,happy:0,tail:0};o.pose()}
 pose(){const p=this.p,o=this,f=p.fly;o.body.rotation.x=p.lean-.2+f*.62;o.body.position.y=.74+f*.1;o.head.rotation.set(-(p.lean-.2)*.8-f*.52+p.hx,p.hy,p.hz);o.feet.position.set(0,.3+f*.20,-f*.10);o.feet.rotation.x=f*1.0;const fk=1-f*.25;o.feet.scale.set(fk,fk,fk);
  const s=p.sq;o.sq.scale.set(1+s*.5,1-s,1+s*.5);const op=Math.max(0,Math.min(1,Math.max(f,p.wing)));o.mesh.morphTargetInfluences[0]=op*op*(3-2*op);
  o.wings.forEach((w,j)=>{const d=j?1:-1;w.rotation.set(0,d*-op*Math.max(0,p.flap)*.25,d*op*(p.flap*.85+.16))});
  o.tail.rotation.x=f*.30-p.tail;o.jaw.rotation.x=p.jaw*.5;const l=-1.15+1.9*Math.max(p.lid,o.B.hide?.40:.04);for(const e of o.lids)e.rotation.x=l;for(const e of o.iris){const s=e.position.x>0?1:-1;e.rotation.set(-p.ly*.32,s*KJ.eyeY+p.lx*.35,0)}}}
const birdOL=b=>b;
// ---- küçük kuş: yüzlercesi tek çağrıda; aF kanat açısı, -1'den küçükse kapalı, -2..-3 arası gagalama ----
const MK=.40;
function miniBird(B,Q=1){const m=Q<1?'minik':'kucuk',l=[m];if(B.crest&&Q==1){SAN('a_crest').crest=1;l.push('a_crest')}const g=kur(l,kusRenk(B),kusBoya(B)),n=g.attributes.position.count,W=new Float32Array(n),bi=g.attributes.skinIndex;for(let i=0;i<n;i++){const b=bi.getX(i),h=bi.getY(i);W[i]=b==7?-1:b==8?1:b==10?3:h==1?2:0}for(let i=0;i<n;i++)if(W[i]==0&&g.attributes.position.getY(i)>1.04)W[i]=2;
 const sc=a=>{for(let i=0;i<a.length;i++)a[i]*=MK};sc(g.attributes.position.array);sc(g.P2);g.setAttribute('aW',new T.BufferAttribute(W,1));g.setAttribute('aP',new T.BufferAttribute(g.P2,3));g.deleteAttribute('skinIndex');g.deleteAttribute('skinWeight');return g}
const KUSV='float op=smoothstep(-1.1,-.75,aF),pk=aF<-1.5?clamp(-aF-2.,-1.,1.):0.;vec3 transformed=mix(position,aP,op);if(abs(aW)==1.){float a=aF*.85+.16;vec2 c=vec2(aW*.144,.392),d=transformed.xy-c;float s=sin(aW*a*op),k=cos(aW*a*op);transformed.xy=c+vec2(d.x*k-d.y*s,d.x*s+d.y*k);}if(aW==3.)transformed.yz=mix(transformed.yz,vec2(transformed.y*.5+.13,transformed.z-.14),op);if(aW==2.){float a=pk*1.05*smoothstep(.36,.50,transformed.y)-op*.32;vec2 c=vec2(.40,.02),d=transformed.yz-c;float s=sin(a),k=cos(a);transformed.yz=c+vec2(d.x*k-d.y*s,d.x*s+d.y*k);}';
function birdMat(){const m=kil({side:T.DoubleSide}),b=m.onBeforeCompile;m.onBeforeCompile=s=>{b(s);s.vertexShader='attribute float aW;attribute float aF;attribute vec3 aP;\n'+s.vertexShader.replace('#include <begin_vertex>',KUSV+'vG=aG;')
  .replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\nif(abs(aW)==1.&&aF>-1.)objectNormal=normalize(vec3(aW*-.2,.35,.9));').replace('\nvG=aG;vG=aG;','vG=aG;')};m.customProgramCacheKey=()=>'mbird';return m}
const kusGolge=()=>{const m=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide});m.onBeforeCompile=s=>{s.vertexShader='attribute float aW;attribute float aF;attribute vec3 aP;\n'+s.vertexShader.replace('#include <begin_vertex>',KUSV)};return m};
const kilM=()=>M.kl||(M.kl=kil());
// aletin eldeki açısı: temel duruşta istenen yöne bakacak şekilde hesaplanır
function aletTak(P,[net,orak,sepet]){const root=P.hip.parent,sc=root.scale.x,ry=root.rotation.y;root.scale.setScalar(1);root.rotation.y=0;const koy=(q,tool,e,off)=>{dur(P,0,0,{sp:0,tool,sw:0});P.an.sq=0;root.updateMatrixWorld(true);const h=P.hand[0],w=new T.Quaternion;h.getWorldQuaternion(w);q.quaternion.copy(w.invert()).multiply(new T.Quaternion().setFromEuler(new T.Euler(...e,'YXZ')));q.position.copy(new T.Vector3(...off).applyQuaternion(q.quaternion));h.add(q)};
 koy(net,0,[-.22,.25,.40],[0,-.06,0]);koy(orak,1,[1.15,.25,.30],[0,-.05,0]);koy(sepet,2,[0,.4,0],[0,-.27,.02]);root.scale.setScalar(sc);root.rotation.y=ry}
// ---- çevre: ağaç, çalı, kaya, balya, kamyon (aynı kil dili) ----
const CRENK={g1:'#6b4028',g2:'#b27a45',k1:'#8d8a94',k2:'#d6d2d6',s1:'#d9a63c',s2:'#fbe07e',s3:'#c85a3c',cm:'#5a86a8',ch:'#e4f6ff',gr:'#4a3a44',mt:'#efeaf0',fa:'#fff3c4',sa:'#54424c',w1:'#a86a38',w2:'#e0aa64',w3:'#7a4828',la:'#3d333c',ja:'#ffc940'};
function cevreGeo(n,p={}){const P={};for(const k in CRENK)P[k]=lin(CRENK[k]);for(const k in p)P[k]=p[k].isColor?p[k]:lin(p[k]);const g=kur(['c_'+n],P);for(const a of['skinIndex','skinWeight'])g.deleteAttribute(a);g.setAttribute('uv',new T.BufferAttribute(new Float32Array(g.attributes.position.count*2),2));return g}
function treeGeo(k){const c=TREE_C?TREE_C[k?1:0]:k?['#3c8a30','#6fb834','#c4e455']:['#237048','#2f9a4a','#8ed35c'];return cevreGeo('agac'+(k?1:0),{y1:c[0],y2:c[2]})}
function pineGeo(kar){return cevreGeo('cam',kar?{c1:'#3a7a86',c2:'#f2fbff'}:{c1:'#1f6b46',c2:'#7cc862'})}
function bushGeo(){return cevreGeo('cali',{y1:BUSH_C[0],y2:BUSH_C[2]})}
function rockGeo(){return cevreGeo('kaya')}
function truckGeo(c){return cevreGeo('kamyon',{c,cl:ltc(c,.42)})}
function wheelGeo(){return cevreGeo('teker')}
// albüm ve düğme simgesi için duran kuş
function kusIkon(B){const b=new Bird3D(B,false);b.p.hz=.12;b.p.hx=-.06;b.p.jaw=.35;b.pose();return b.root}

// ---- devekuşu: binek. 8 kemik; ph adım evresi, sp hız ----
const DVJ={g:[0,.80,0],b:[0,.98,.34],h:[0,1.50,.60],u:[.17,.72,-.02],a:[.19,.44,-.06],t:[0,.92,-.40]};
const DVR={dg:'#4a4458',dg2:'#7a7390',dw:'#fff6ea',dp:'#f7b7a6',dp2:'#ffd3c4',bk:'#ffb43a',bk2:'#e07b1a',wh:'#ffffff',hl:'#ffffff',pu:'#1a1016',e:'#7a4a26',ey:'#e8445a',go:'#ffc23a'};
function devekusu(){const g=new T.Group,D=DVJ,gv=kemik(g,...D.g),by=kemik(gv,...D.b,D.g),bs=kemik(by,...D.h,D.b),u=[],a=[];for(const s of[1,-1]){const q=kemik(gv,s*D.u[0],D.u[1],D.u[2],D.g),k=kemik(q,s*(D.a[0]-D.u[0]),D.a[1]-D.u[1],D.a[2]-D.u[2]);u.push(q);a.push(k)}const ku=kemik(gv,...D.t,D.g),pal={};for(const k in DVR)pal[k]=lin(DVR[k]);pal.e2=pal.e.clone().multiplyScalar(2.2);
 const m=new T.SkinnedMesh(kur(['binek'],pal),M.ki||(M.ki=kil({skinning:true})));m.castShadow=true;m.frustumCulled=false;g.add(m);g.updateMatrixWorld(true);m.bind(new T.Skeleton([gv,by,bs,u[0],a[0],u[1],a[1],ku]));g.scale.setScalar(1.34);
 const P={g,m:0,lt:1,ly:0,lv:0};P.dur=(t,dt,q)=>{const sp=q.sp||0,ph=q.ph||0;P.m=damp(P.m,sp>.25?Math.min(1,.5+sp/9):0,9,dt);const m=P.m,i=1-m,s=Math.sin(ph),c2=Math.cos(2*ph);P.lt-=dt;if(P.lt<0){P.lt=1+Math.random()*2.5;P.lv=(Math.random()-.5)*1.3}P.ly=damp(P.ly,sp>.25?0:P.lv,5,dt);
  gv.position.y=D.g[1]+m*(.045*c2+.02)+i*.008*Math.sin(t*2.1);gv.rotation.set(m*.07,0,m*.05*Math.cos(ph));by.rotation.set(m*(.20+.13*Math.cos(2*ph-.7))+i*.05*Math.sin(t*1.3),P.ly*.45,0);bs.rotation.set(-m*(.20+.15*Math.cos(2*ph-1))-i*.04*Math.sin(t*1.3),P.ly*.6,i*.08*Math.sin(t*.9));ku.rotation.set(m*.12*c2,i*.18*Math.sin(t*3.1),m*.14*s);
  for(let j=0;j<2;j++){const d=j?-1:1;u[j].rotation.x=-d*s*.85*m-.08*m;a[j].rotation.x=m*(.12+1.25*Math.max(0,d*Math.cos(ph)))}return(gv.position.y-D.g[1])*1.34};P.dur(0,.016,{});return P}
// binici duruşu: bacaklar iki yana açılıp eyere oturur
const otur=(P,k,r)=>{for(let j=0;j<2;j++){const s=j?1:-1,L=P.leg[j].rotation,H=P.shin[j].rotation;L.x+=(-1.18-L.x)*k;L.z+=(s*.62-L.z)*k;H.x+=(1.05+r*.25-H.x)*k}P.hip.position.y+=(JN.hip[1]-P.hip.position.y)*k*.6};
