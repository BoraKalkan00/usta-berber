// ---- Müzik: 16 ölçülük parça bir kez bestelenip belleğe çizilir, sonra bedavaya döner ----
const MUZ=(()=>{let ctx,buf,src,gain,want=0,busy=0;const F=n=>440*2**((n-69)/12);
// akorlar (kök, notalar) ve ezgi: [vuruş, nota, süre]
const CH=[[48,[60,64,67]],[45,[60,64,69]],[41,[60,65,69]],[43,[59,62,67]],[48,[60,64,67]],[40,[59,64,67]],[41,[60,65,69]],[43,[59,62,65]],[45,[60,64,69]],[41,[60,65,69]],[48,[60,64,67]],[43,[59,62,67]],[45,[60,64,69]],[41,[60,65,69]],[43,[59,62,67]],[48,[60,64,67]]];
const ML=[[0,76,1],[1,79,.5],[1.5,76,.5],[2,72,1],[3,74,.5],[3.5,76,.5],[4,72,1.5],[6,69,.5],[6.5,72,.5],[7,74,1],[8,77,1],[9,76,.5],[9.5,74,.5],[10,72,1],[11,69,1],[12,71,1],[13,74,1],[14,67,1.5],
[16,76,1],[17,79,.5],[17.5,81,.5],[18,79,1],[19,76,1],[20,79,1.5],[22,76,.5],[22.5,74,.5],[23,71,1],[24,72,.5],[24.5,74,.5],[25,77,1],[26,81,1],[27,79,1],[28,77,.5],[28.5,76,.5],[29,74,1],[30,71,1.5],
[32,81,1.5],[33.5,79,.5],[34,76,1],[35,72,1],[36,77,1.5],[37.5,76,.5],[38,74,1],[39,72,1],[40,79,1],[41,76,1],[42,72,.5],[42.5,74,.5],[43,76,1],[44,74,2.5],[47,71,.5],[47.5,72,.5],
[48,76,1],[49,76,.5],[49.5,77,.5],[50,79,1],[51,81,1],[52,77,1],[53,74,1],[54,69,1],[55,72,1],[56,74,.5],[56.5,76,.5],[57,74,.5],[57.5,71,.5],[58,67,1],[59,71,1],[60,72,2.6]];
async function draw(){const bpm=112,b=60/bpm,len=64*b,sr=32000,o=new(window.OfflineAudioContext||webkitOfflineAudioContext)(1,Math.ceil(len*sr),sr),out=o.createGain();out.gain.value=.8;out.connect(o.destination);
 const pl=(f,t,d,v,ty,cut,a=.004)=>{if(t>=len)return;const x=o.createOscillator(),g=o.createGain(),l=o.createBiquadFilter();x.type=ty;x.frequency.value=f;l.type='lowpass';l.frequency.setValueAtTime(cut,t);l.frequency.exponentialRampToValueAtTime(Math.max(200,cut*.35),t+d);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+a);g.gain.exponentialRampToValueAtTime(.0004,t+d);x.connect(l).connect(g).connect(out);x.start(t);x.stop(Math.min(len,t+d+.02))};
 const nz=o.createBuffer(1,sr*.2,sr),nd=nz.getChannelData(0);for(let i=0;i<nd.length;i++)nd[i]=Math.random()*2-1;const sh=(t,v,d,f)=>{const s=o.createBufferSource(),g=o.createGain(),l=o.createBiquadFilter();s.buffer=nz;l.type='highpass';l.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0004,t+d);s.connect(l).connect(g).connect(out);s.start(t);s.stop(t+d)};
 CH.forEach(([r,n],m)=>{const T=m*4*b;pl(F(r),T,b*1.6,.30,'triangle',700);pl(F(r+7),T+b*2,b*.9,.2,'triangle',600);pl(F(r+12),T+b*3,b*.8,.18,'triangle',600);
  for(const k of[1,3])n.forEach((q,i)=>pl(F(q),T+k*b+i*.014,b*.55,.085,'sawtooth',1900));for(const k of[1.5,2.5])n.slice(1).forEach((q,i)=>pl(F(q),T+k*b+i*.01,b*.3,.05,'sawtooth',1500));
  for(let k=0;k<8;k++)sh(T+k*b/2,k%2?.035:.018,.05,6500);for(const k of[1,3])sh(T+k*b,.06,.11,1800);if(m%4==3)for(let k=0;k<3;k++)pl(F([84,88,91][k]),T+b*(3+k*.25),.4,.04,'sine',6000)});
 for(const[t,n,d]of ML){const T=t*b;pl(F(n),T,d*b+.35,.2,'triangle',3200);pl(F(n+12),T,.22,.06,'sine',7000);pl(F(n)*3.98,T,.05,.03,'sine',9000);if(t>=32)pl(F(n-(n%12==0||n%12==5?3:4)),T,d*b+.2,.06,'triangle',2200)}
 buf=await o.startRendering()}
async function go(c,on){ctx=c;want=on;if(!on){if(src){try{src.stop()}catch{}src=null}return}if(src||busy)return;busy=1;try{if(!buf)await draw();if(want&&!src){gain=ctx.createGain();gain.gain.value=0;gain.gain.linearRampToValueAtTime(.34,ctx.currentTime+1.6);gain.connect(ctx.destination);src=ctx.createBufferSource();src.buffer=buf;src.loop=true;src.connect(gain);src.start()}}catch{}busy=0}
return{go,get buf(){return buf},draw}})();
