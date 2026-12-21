// ---- Geri çağırma: telefona kurulu sürümde yerel bildirim kurar (sunucu gerekmez) ----
// Kural: günde en çok 2, gece 22:00-10:00 arası hiç, oyuncu oynadıkça plan baştan kurulur, ayarlardan kapanır.
const BIL=(()=>{const P=()=>{const c=window.Capacitor;if(!c?.isNativePlatform?.()||!c.nativePromise)return null;const m=n=>o=>c.nativePromise('LocalNotifications',n,o||{});return{requestPermissions:m('requestPermissions'),cancel:m('cancel'),schedule:m('schedule')}},var1=l=>l[Math.floor(Math.random()*l.length)];
const nazik=d=>{const h=d.getHours();if(h>=22){d.setDate(d.getDate()+1);d.setHours(10,20,0,0)}else if(h<10)d.setHours(10,20,0,0);return d};
// durum: {kus, ad, dolu(saat), can(dakika), hediye, dil}
function plan(s){const now=Date.now(),n=(tr,en)=>s.dil=='en'?en:tr,L=[],add=(ms,t,b)=>{const at=nazik(new Date(now+ms));L.push({at,title:t,body:b})};const k=s.kus||n('Kuşun','Your bird');
 if(s.dolu)add(s.dolu*36e5,n('Kasalar doldu!','The registers are full!'),n(`${k} paraların başında bekliyor. Gel topla, işçiler çalışmaya devam etsin.`,`${k} is guarding the cash. Come collect it and keep the farm running.`));
 const y=new Date(now+864e5);y.setHours(Math.max(11,Math.min(20,new Date(now).getHours())),5,0,0);L.push({at:y,title:n('Bugünkü hediyen hazır','Today\'s gift is ready'),body:n(`${s.gun}. gün hediyesi seni bekliyor: ${s.hediye}`,`Day ${s.gun} gift is waiting: ${s.hediye}`)});
 const h=new Date(now),c=(6-h.getDay()+7)%7||7;h.setDate(h.getDate()+c);h.setHours(12,0,0,0);L.push({at:h,title:n('Hafta sonu kuş şenliği!','Weekend bird festival!'),body:n('Efsane kuşlar bugün 4 kat daha sık geliyor. Ağını kap!','Legendary birds show up 4 times more often today. Grab your net!')});
 add(3*864e5,n(`${k} seni özledi`,`${k} misses you`),var1([n('Çiftlik sensiz çok sessiz. Bir uğra, çok sevinecek.','The farm is so quiet without you. Drop by for a minute.'),n('Kara Kont bahçede dolaşıyormuş. Gözün üstünde olsun!','Count Crow was seen in the garden. Keep an eye on him!')]));
 add(7*864e5,n('Sana bir şey sakladık','We saved something for you'),n('Dönüş hediyen: 20 elmas ve 30 dakika 2 kat kazanç.','Your comeback gift: 20 gems and 30 minutes of 2x earnings.'));
 L.sort((a,b)=>a.at-b.at);const g={};return L.filter(q=>{const d=q.at.toDateString();g[d]=(g[d]||0)+1;return g[d]<3}).map((q,i)=>({...q,id:100+i}))}
return{plan,get var(){return!!P()},async izin(){try{return(await P().requestPermissions()).display=='granted'}catch{return false}},
 async kur(s,on){const p=P();if(!p)return;try{await p.cancel({notifications:Array.from({length:8},(_,i)=>({id:100+i}))});if(!on)return;await p.schedule({notifications:plan(s).map(q=>({id:q.id,title:q.title,body:q.body,schedule:{at:q.at.toISOString()},smallIcon:'ic_stat_kus'}))})}catch{}}}})();
