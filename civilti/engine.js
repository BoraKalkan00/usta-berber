// ---- Oyun mantığı (çizimden bağımsız) ----
const R=9,C=8;
const MASK={
 full:()=>1,
 cut:(r,c)=>!((r==0||r==8)&&(c==0||c==7)),
 egg:(r,c)=>{const y=(r-4.3)/4.8,x=(c-3.5)/4.1;return x*x+y*y<=1.02},
 gate:(r,c)=>!(r>=3&&r<=5&&(c==3||c==4)),
 wings:(r,c)=>!((c==3||c==4)&&(r<2||r>6)),
 steps:(r,c)=>!(r+c<2||r+(7-c)<2||(8-r)+c<2||(8-r)+(7-c)<2),
 pots:(r,c)=>!((c==0||c==7)&&r>=3&&r<=5),
 eyes:(r,c)=>!(r==3&&(c==2||c==5)||r==6&&(c==2||c==5)),
 gem:(r,c)=>Math.abs(c-3.5)+Math.abs(r-4)*.8<=5.2,
 hour:(r,c)=>!(r>=3&&r<=5&&(c==0||c==7)||r==4&&(c==1||c==6)),
 bird:(r,c)=>!(r<2&&(c<1+(r==0)||c>6-(r==0))||r>6&&(c<1||c>6)||r==8&&(c==3||c==4)),
 heart:(r,c)=>!(r==0&&(c==0||c==3||c==4||c==7)||r==7&&(c<1||c>6)||r==8&&(c<2||c>5)),
};
const PAT={
 mid:(r,c)=>r>=3&&r<=5&&c>=2&&c<=5, low:(r)=>r>=7, sides:(r,c)=>c==0||c==7,
 check:(r,c)=>(r+c)%2==0&&r>2, ring:(r,c)=>r>=2&&r<=6&&c>=1&&c<=6&&!(r>=3&&r<=5&&c>=2&&c<=5),
 cross:(r,c)=>c==3||c==4||r==4, all:()=>1, top:(r)=>r<=1, dots:(r,c)=>r%3==1&&c%3!=0, rowm:(r)=>r==4||r==5,
};
// [hamle, renk sayısı, maske, renk hedefleri, yaprak deseni, yaprak katı, kafes deseni]
const LV=[
[12,5,'cut',{0:24}],[14,5,'full',{1:22,2:22}],[14,5,'egg',{0:21,3:21}],[10,5,'cut',{},'mid',1],[17,5,'wings',{2:29,4:22}],
[10,5,'full',{},'low',1],[14,5,'pots',{1:29,3:29}],[18,5,'gate',{0:27},'sides',1],[17,5,'cut',{4:27},0,0,'mid'],[10,5,'heart',{},'cross',1],
[21,5,'eyes',{0:38,2:38}],[12,5,'steps',{1:25},'ring',1],[10,5,'full',{},'mid',2],[24,5,'wings',{3:42},0,0,'sides'],[14,5,'egg',{},'all',1],
[21,6,'cut',{0:32,5:32}],[21,6,'pots',{2:29},'low',1],[26,6,'gate',{4:29,5:29}],[24,6,'full',{1:29},0,0,'dots'],[19,6,'heart',{},'check',2],
[20,6,'steps',{0:25,3:25,5:25}],[20,6,'eyes',{2:25},'cross',1],[36,6,'wings',{1:46,4:46}],[14,6,'full',{},'ring',2],[24,6,'cut',{0:29},'low',2,'top'],
[23,6,'egg',{3:34,4:34}],[24,6,'pots',{5:29},0,0,'ring'],[22,6,'gate',{},'all',1],[21,6,'full',{1:32,2:32},'mid',1],[17,6,'heart',{},'cross',2],
[26,6,'eyes',{0:27,1:27,4:27}],[21,6,'cut',{3:25},'sides',2],[31,6,'wings',{2:42,5:34}],[20,6,'steps',{},'check',1,'rowm'],[31,6,'full',{},'all',2],
[24,6,'pots',{0:34,1:34,2:21}],[30,6,'gate',{4:29},'ring',1,'low'],[28,6,'egg',{3:42,5:42}],[21,6,'heart',{1:25},'mid',2,'top'],[34,6,'cut',{0:42,1:42},'all',1,'dots'],
[22,6,'gem',{0:30,2:30},'mid',1],[32,6,'hour',{4:44},0,0,'rowm'],[20,6,'bird',{},'check',2],[20,6,'full',{1:26,3:26,5:26}],[22,6,'gem',{},'all',1,'dots'],
[21,6,'pots',{0:30},'ring',2],[24,6,'hour',{2:34,3:34},'cross',1],[28,6,'bird',{5:38},0,0,'mid'],[38,6,'eyes',{},'all',2],[24,6,'steps',{1:30,4:30},'low',1,'top'],
[29,6,'gem',{0:30,3:46}],[22,6,'cut',{},'cross',2,'sides'],[20,6,'hour',{1:28,5:28},'ring',1],[24,6,'bird',{2:32},'sides',2],[27,6,'wings',{0:34,4:34},'low',1],
[26,6,'full',{},'check',2,'rowm'],[24,6,'gem',{5:34},'mid',2,'low'],[25,6,'heart',{1:36,2:36}],[32,6,'hour',{},'all',2],[34,6,'bird',{0:36,3:36},'all',1,'ring']];
class Board{
 constructor(n,rnd=Math.random){
  const L=LV[(n-1)%LV.length],o=this;o.rnd=rnd;o.moves=L[0];o.k=L[1];o.id=0;o.meter=0;
  const m=MASK[L[2]],lf=PAT[L[4]],lk=PAT[L[6]];
  o.on=[];o.g=[];o.leaf=[];o.goal={...L[3]};let ln=0,kn=0;
  for(let r=0;r<R;r++){o.on.push([]);o.g.push([]);o.leaf.push([]);for(let c=0;c<C;c++){const a=!!m(r,c);o.on[r][c]=a;o.g[r][c]=null;
   const v=a&&lf&&lf(r,c)?L[5]:0;o.leaf[r][c]=v;ln+=v}}
  do{for(let r=0;r<R;r++)for(let c=0;c<C;c++)if(o.on[r][c]){let t;do t=o.pick();while(o.same(r,c-1,t)&&o.same(r,c-2,t)||o.same(r-1,c,t)&&o.same(r-2,c,t));o.g[r][c]=o.mk(t,r,c)}}while(!o.hint());
  if(lk)for(let r=0;r<R;r++)for(let c=0;c<C;c++)if(o.on[r][c]&&lk(r,c)){o.g[r][c].lock=1;kn++}
  if(!o.hint())for(let r=0;r<R;r++)for(let c=0;c<C;c++)if(o.g[r][c]?.lock&&(r+c)%2){o.g[r][c].lock=0;kn--}
  if(ln)o.goal.leaf=ln;if(kn)o.goal.lock=kn}
 pick(){return Math.floor(this.rnd()*this.k)}
 mk(t,r,c,s=''){return{t,s,lock:0,id:++this.id,x:c,y:r,r,c,v:0,b:0}}
 at(r,c){return r>=0&&c>=0&&r<R&&c<C?this.g[r][c]:null}
 same(r,c,t){const q=this.at(r,c);return!!q&&q.t===t&&q.s!='rain'}
 done(){return Object.values(this.goal).every(v=>v<=0)}
 runs(){const o=this,out=[];const scan=(n,m,f,d)=>{for(let i=0;i<n;i++)for(let j=0;j<m;){const q=o.at(...f(i,j));let k=j+1;
   if(q&&q.s!='rain'){while(k<m&&o.same(...f(i,k),q.t))k++;if(k-j>2)out.push({d,t:q.t,cells:Array.from({length:k-j},(_,z)=>f(i,j+z))})}j=k}};
  scan(R,C,(i,j)=>[i,j],'h');scan(C,R,(i,j)=>[j,i],'v');return out}
 sw(a,b){const g=this.g,p=g[a[0]][a[1]],q=g[b[0]][b[1]];g[a[0]][a[1]]=q;g[b[0]][b[1]]=p;[q.r,q.c]=a;[p.r,p.c]=b}
 ok(a,b){const p=this.at(...a),q=this.at(...b);if(!p||!q||p.lock||q.lock||Math.abs(a[0]-b[0])+Math.abs(a[1]-b[1])!=1)return false;
  if(p.s=='rain'||q.s=='rain'||p.s&&q.s)return true;this.sw(a,b);const y=this.touch(a)||this.touch(b);this.sw(a,b);return y}
 touch([r,c]){const t=this.g[r][c].t;if(this.g[r][c].s=='rain')return false;const n=(dr,dc)=>{let k=0;while(this.same(r+dr*(k+1),c+dc*(k+1),t))k++;return k};return n(0,1)+n(0,-1)>1||n(1,0)+n(-1,0)>1}
 all(){const l=[];for(let r=0;r<R;r++)for(let c=0;c<C;c++)for(const b of[[r,c+1],[r+1,c]])if(this.at(...b)&&this.at(r,c)&&this.ok([r,c],b))l.push([[r,c],b]);return l}
 hint(){const l=this.all();return l[Math.floor(this.rnd()*l.length)]}
 wave(){return{seen:new Set,gone:[],fx:[],n:0}}
 dec(k){if(this.goal[k]>0)this.goal[k]--}
 hit(r,c,w){const o=this,q=o.at(r,c),key=r*C+c;if(!q||w.seen.has(key))return;w.seen.add(key);
  if(q.lock){q.lock=0;o.dec('lock');w.fx.push(['lock',r,c]);return}
  o.g[r][c]=null;w.gone.push(q);w.n++;o.meter=Math.min(36,o.meter+1);if(q.s!='rain')o.dec(q.t);
  if(o.leaf[r][c]){o.leaf[r][c]--;o.dec('leaf');w.fx.push(['leaf',r,c])}
  if(q.s)o.boom(q.s,r,c,w)}
 boom(s,r,c,w,rad=1){const o=this;
  if(s=='h'||s=='v'){w.fx.push([s,r,c]);for(let i=0;i<9;i++)s=='h'?o.hit(r,i,w):o.hit(i,c,w)}
  if(s=='egg'){w.fx.push(['egg',r,c,rad]);for(let i=-rad;i<=rad;i++)for(let j=-rad;j<=rad;j++)o.hit(r+i,c+j,w);
   for(const t of o.targets(1)){w.fx.push(['chick',r,c,...t]);o.hit(...t,w)}}
  if(s=='rain'){const n=Array(6).fill(0);o.g.flat().forEach(q=>q&&q.s!='rain'&&n[q.t]++);o.color(n.indexOf(Math.max(...n)),r,c,w)}}
 color(t,r,c,w,s){for(let i=0;i<R;i++)for(let j=0;j<C;j++)if(this.same(i,j,t)){w.fx.push(['ray',r,c,i,j]);if(s&&!this.g[i][j].lock&&!this.g[i][j].s)this.g[i][j].s=s=='egg'?'egg':this.rnd()<.5?'h':'v';this.hit(i,j,w)}}
 targets(n){const o=this,l=[];for(let r=0;r<R;r++)for(let c=0;c<C;c++){const q=o.g[r][c];if(!q)continue;const p=(q.lock?3:0)+(o.leaf[r][c]?3:0)+(q.s!='rain'&&o.goal[q.t]>0&&!q.lock?2:0);l.push([p+o.rnd(),[r,c]])}
  return l.sort((a,b)=>b[0]-a[0]).slice(0,n).map(x=>x[1])}
 *fall(){const o=this;for(let c=0;c<C;c++){let k=0;for(let r=R-1;r>=0;r--){if(!o.on[r][c]||o.g[r][c])continue;let u=r-1;while(u>=0&&(!o.g[u][c]||o.g[u][c].lock))u--;
    let q;if(u>=0){q=o.g[u][c];o.g[u][c]=null}else{q=o.mk(o.pick(),r,c);q.y=-1-k++}q.r=r;q.c=c;o.g[r][c]=q}}yield{k:'fall'}}
 *settle(pos=[]){const o=this;let combo=0;for(;;){const rs=o.runs();if(!rs.length)break;combo++;const w=o.wave(),born=[],use=new Set;
   const key=p=>p[0]*C+p[1],free=p=>!o.at(...p).lock&&!use.has(key(p)),spot=l=>l.find(p=>free(p)&&pos.some(z=>z[0]==p[0]&&z[1]==p[1]))||l.filter(free)[Math.floor(l.filter(free).length/2)];
   const add=(l,t,s)=>{const p=spot(l);if(p){use.add(key(p));born.push([p,t,s])}};const used=new Set;
   for(const u of rs)if(u.cells.length>4){add(u.cells,u.t,'rain');used.add(u)}
   for(const a of rs)for(const b of rs)if(a.d=='h'&&b.d=='v'&&a.t==b.t&&!used.has(a)&&!used.has(b)){const p=a.cells.find(p=>b.cells.some(z=>key(z)==key(p)));if(p){add([p,...a.cells],a.t,'egg');used.add(a);used.add(b)}}
   for(const u of rs)if(u.cells.length==4&&!used.has(u))add(u.cells,u.t,u.d=='h'?'v':'h');
   for(const u of rs)for(const p of u.cells)o.hit(...p,w);
   for(const[p,t,s]of born)if(!o.g[p[0]][p[1]]){const q=o.mk(t,p[0],p[1],s);q.b=1;o.g[p[0]][p[1]]=q}
   yield{k:'clear',w,combo,born};yield*o.fall();pos=[]}
  if(!o.done()){let n=0;while(!o.hint()&&n++<60){o.mixup();yield{k:'mix'};if(o.runs().length){yield*o.settle();return}}}}
 mixup(){const l=this.g.flat().filter(q=>q&&!q.lock);for(let i=l.length-1;i>0;i--){const j=Math.floor(this.rnd()*(i+1));[l[i].t,l[j].t]=[l[j].t,l[i].t];[l[i].s,l[j].s]=[l[j].s,l[i].s]}}
 *play(a,b){const o=this;if(!o.ok(a,b)){yield{k:'no',a,b};return}const p=o.at(...a),q=o.at(...b);o.sw(a,b);o.moves--;yield{k:'swap'};
  if(p.s=='rain'||q.s=='rain'||p.s&&q.s){const w=o.wave(),[r,c]=b,S=p.s,T=q.s;
   if(S=='rain'&&T=='rain'){p.s=q.s='';w.fx.push(['egg',r,c,5]);for(let i=0;i<R;i++)for(let j=0;j<C;j++)o.hit(i,j,w)}
   else if(S=='rain'||T=='rain'){const f=S=='rain'?p:q,z=f==p?q:p;f.s='';const t=z.t;o.g[f.r][f.c]=null;w.gone.push(f);w.n++;if(o.leaf[f.r][f.c]){o.leaf[f.r][f.c]--;o.dec('leaf')}o.color(t,f.r,f.c,w,z.s)}
   else{p.s=q.s='';o.hit(...a,w);o.hit(...b,w);if(S=='egg'&&T=='egg')o.boom('egg',r,c,w,2);
    else if(S=='egg'||T=='egg')for(let i=-1;i<2;i++){o.boom('h',r+i,c,w);o.boom('v',r,c+i,w)}else{o.boom('h',r,c,w);o.boom('v',r,c,w)}}
   yield{k:'clear',w,combo:2,born:[]};yield*o.fall()}
  yield*o.settle([a,b])}
 // kalan hamleler rüzgâra dönüşüp patlar
 *finale(){const o=this;while(o.moves>0){const l=o.g.flat().filter(q=>q&&!q.s&&!q.lock).sort(()=>o.rnd()-.5).slice(0,Math.min(3,o.moves));if(!l.length)break;for(const q of l){q.s=o.rnd()<.5?'h':'v';q.b=1;o.moves--}yield{k:'arm',n:l.length};const w=o.wave();for(const q of l)if(o.g[q.r][q.c]===q)o.hit(q.r,q.c,w);yield{k:'clear',w,combo:3,born:[]};yield*o.fall()}}
 gift(n){const s=['h','egg','rain'];for(let i=0;i<Math.min(3,n);i++){const l=this.g.flat().filter(q=>q&&!q.s&&!q.lock),q=l[Math.floor(this.rnd()*l.length)];q.s=s[i];q.b=1}}
 *birds(){const o=this;o.meter=0;const w=o.wave();for(const t of o.targets(7)){w.fx.push(['bird',0,0,...t]);o.hit(...t,w)}yield{k:'clear',w,combo:1,born:[],slow:1};yield*o.fall();yield*o.settle()}
 *peck(r,c){const w=this.wave();this.hit(r,c,w);yield{k:'clear',w,combo:1,born:[]};yield*this.fall();yield*this.settle()}
 *mix(){this.mixup();yield{k:'mix'};yield*this.settle()}
}
