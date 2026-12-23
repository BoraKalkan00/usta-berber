// ---- Görünüm: kil gibi yumuşak ışık, sıcak gölge, gökyüzü kenar ışığı, renk düzeni ----
// Bu dosya bütün 3B malzemeleri etkiler; oyunun görünüşünü değiştirmek için tek yer burası.
const LOOK3={time:{value:0}};
(()=>{const P=T.ShaderLib.physical,L=T.ShaderLib.lambert;
 // ışık-gölge geçişi yumuşak ve sıcak: plastik değil, kil
 T.ShaderChunk.lights_physical_pars_fragment=T.ShaderChunk.lights_physical_pars_fragment.replace('float dotNL = saturate( dot( geometry.normal, directLight.direction ) );','float nl0=dot(geometry.normal,directLight.direction);float dotNL=mix(saturate(nl0),smoothstep(-.30,.92,nl0),.72);').replace('vec3 irradiance = dotNL * directLight.color;','vec3 irradiance=dotNL*directLight.color*mix(vec3(1.12,.94,.88),vec3(1.),smoothstep(.05,.62,dotNL));');
 const GR='vec3 grade(vec3 c){c=c/(1.+max(vec3(0.),c-.66)*.55);float l=dot(c,vec3(.3,.59,.11));c=max(vec3(0.),mix(vec3(l),c,1.10));float d=1.-smoothstep(0.,.30,l);c+=d*vec3(.012,.001,.026);return c;}\n';
 P.fragmentShader=P.fragmentShader.replace('#include <common>','#include <common>\n'+GR)
  .replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );','vec3 wN=inverseTransformDirection(normal,viewMatrix);float fr=pow(1.-saturate(dot(normalize(vViewPosition),normal)),2.6);outgoingLight+=fr*smoothstep(-.4,.8,wN.y)*(diffuseColor.rgb*.55+vec3(.08,.12,.17))*.55;gl_FragColor = vec4( grade(outgoingLight), diffuseColor.a );');
 L.fragmentShader=L.fragmentShader.replace('#include <common>','#include <common>\n'+GR).replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );','gl_FragColor = vec4( grade(outgoingLight), diffuseColor.a );');
})();
// siyah kontur yok: biçimleri ışık ve renk ayırır
const olGeo=g=>g,outline=q=>q;
