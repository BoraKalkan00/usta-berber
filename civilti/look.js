// ---- Çizgi film görünümü: fırça dokusu, yumuşak ışık, gökyüzü kenar ışığı, renk düzeni, renkli kontur ----
// Bu dosya bütün 3B malzemeleri etkiler; oyunun görünüşünü değiştirmek için tek yer burası.
const LOOK3={brush:null,time:{value:0}};
(()=>{let s=77;const r=()=>((s=s*16807%2147483647)-1)/2147483646,w=512;
 const c=canvas(w,w,x=>{x.fillStyle='#808080';x.fillRect(0,0,w,w);for(let i=0;i<1500;i++){const X=r()*w,Y=r()*w,l=18+r()*74*(1-i/2200),h=l*(.16+r()*.2),v=r()<.5?0:255,a=.035+r()*.075,g=(r()-.5)*1.5;for(const dx of[-w,0,w])for(const dy of[-w,0,w]){if(X+dx<-90||X+dx>w+90||Y+dy<-90||Y+dy>w+90)continue;x.save();x.translate(X+dx,Y+dy);x.rotate(g);x.fillStyle=`rgba(${v},${v},${v},${a})`;x.beginPath();x.moveTo(-l,0);x.quadraticCurveTo(-l*.2,-h,l,-h*.2);x.quadraticCurveTo(l*.1,h,-l,0);x.fill();x.restore()}}});
 const t=LOOK3.brush=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;
 T.Material.prototype.onBeforeCompile=function(q){q.uniforms.uBr={value:LOOK3.brush}};
 const P=T.ShaderLib.physical,L=T.ShaderLib.lambert;
 // terminatör: sert plastik gölge yerine boyanmış gibi yumuşak geçiş
 T.ShaderChunk.lights_physical_pars_fragment=T.ShaderChunk.lights_physical_pars_fragment.replace('float dotNL = saturate( dot( geometry.normal, directLight.direction ) );','float nl0=dot(geometry.normal,directLight.direction);float dotNL=mix(saturate(nl0),smoothstep(-.12,.5,nl0)*.86,.62);');
 const GR='vec3 grade(vec3 c){c=c/(1.+max(vec3(0.),c-.62)*.62);float l=dot(c,vec3(.3,.59,.11));c=max(vec3(0.),mix(vec3(l),c,1.05));float d=1.-smoothstep(0.,.32,l);c+=d*vec3(.012,-.002,.036);return c;}\n';
 P.vertexShader=P.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vOP;varying vec3 vON;').replace('#include <begin_vertex>','#include <begin_vertex>\nvOP=position;vON=normal;');
 P.fragmentShader=P.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2D uBr;varying vec3 vOP;varying vec3 vON;\n'+GR)
  .replace('#include <color_fragment>','#include <color_fragment>\n#ifndef USE_MAP\nfloat ny=smoothstep(.35,.75,abs(vON.y));vec2 bu=mix(vec2(vOP.x+vOP.z*.83,vOP.y*1.15),vOP.xz,step(.5,ny));float br=texture2D(uBr,bu*.62).r;br=smoothstep(.24,.76,br);diffuseColor.rgb*=mix(vec3(.79,.75,.85),vec3(1.14,1.13,1.05),br);\n#endif')
  .replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );','vec3 wN=inverseTransformDirection(normal,viewMatrix);float fr=pow(1.-saturate(dot(normalize(vViewPosition),normal)),3.);outgoingLight+=fr*smoothstep(-.35,.7,wN.y)*(diffuseColor.rgb*.5+vec3(.10,.17,.26))*.62;gl_FragColor = vec4( grade(outgoingLight), diffuseColor.a );');
 L.fragmentShader=L.fragmentShader.replace('#include <common>','#include <common>\n'+GR).replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );','gl_FragColor = vec4( grade(outgoingLight), diffuseColor.a );');
})();
// ---- kontur: ters kabuk, renk eşyanın kendi renginin koyusu ----
const OLM={};function olMat(flap){return OLM[flap?1:0]??=new T.ShaderMaterial({side:T.BackSide,vertexColors:true,uniforms:{},vertexShader:`${flap?'attribute float aW;attribute float aF;':''}attribute vec3 oN;varying vec3 vC;void main(){vec3 p=position;${flap?'if(aW!=0.){float d=abs(position.x)-.14;p.x=aW*(.14+d*cos(aF));p.y+=d*sin(aF);}':''}vC=color;mat4 m=modelViewMatrix;
#ifdef USE_INSTANCING
 m=m*instanceMatrix;
#endif
 vec4 v=m*vec4(p,1.);vec3 n=normalize((m*vec4(oN,0.)).xyz);v.xyz+=n*(-v.z*.00092);gl_Position=projectionMatrix*v;}`,fragmentShader:'varying vec3 vC;void main(){vec3 c=vC*.17+vec3(.018,.006,.022);gl_FragColor=vec4(pow(c,vec3(.4545)),1.);}'})}
function olGeo(g){if(g.attributes.oN)return g;const p=g.attributes.position,n=g.attributes.normal,m=new Map,k=[],a=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const q=Math.round(p.getX(i)*400)+'_'+Math.round(p.getY(i)*400)+'_'+Math.round(p.getZ(i)*400);k.push(q);let v=m.get(q);if(!v)m.set(q,v=[0,0,0]);v[0]+=n.getX(i);v[1]+=n.getY(i);v[2]+=n.getZ(i)}
 for(let i=0;i<p.count;i++){const v=m.get(k[i]),d=Math.hypot(...v)||1;a[i*3]=v[0]/d;a[i*3+1]=v[1]/d;a[i*3+2]=v[2]/d}g.setAttribute('oN',new T.BufferAttribute(a,3));return g}
function outline(q){if(LOOK3.off)return q;const g=olGeo(q.geometry);if(q.isInstancedMesh){const o=new T.InstancedMesh(g,olMat(!!g.attributes.aF),1);o.instanceMatrix=q.instanceMatrix;o.count=q.count;o.frustumCulled=q.frustumCulled;q.ol=o;q.add(o);return q}const o=new T.Mesh(g,olMat());o.castShadow=o.receiveShadow=false;q.add(o);return q}
const birdOL=b=>{for(const q of[b.body.children[0],b.head.children[0],b.head.children[1],b.feet])outline(q);return b};
