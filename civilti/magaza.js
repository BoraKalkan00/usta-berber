// ---- Google Play ödeme köprüsü. Yalnız Android uygulamasında ve ürünler Play Console'da açıldıysa çalışır; yoksa MAGAZA boş kalır, para alınmaz. ----
// Play Console'daki ürün kimlikleri paket.js'teki id'lerle aynıdır; aboneliğin temel planı: aylik
window.MAGAZA=null;
const magazaKur=async(K)=>{// K: {ver(q,tok) paketi verir ve kaydeder, verildi(tok), abone(t) abonelik bitişi, binek(), mesaj(m)}
 const P=window.Capacitor?.isNativePlatform?.()&&window.Capacitor.Plugins?.NativePurchases;if(!P)return false;
 const tek=PAKET.filter(q=>!q.ay),odendi=t=>t.purchaseState==null||['1','PURCHASED','purchased'].includes(String(t.purchaseState));
 const isle=async t=>{const q=PK(t.productIdentifier);if(!q||!odendi(t)||!t.purchaseToken)return;
  if(q.ay){K.abone(Date.now()+3*864e5);if(!t.isAcknowledged)await P.acknowledgePurchase({purchaseToken:t.purchaseToken}).catch(()=>{});return}
  if(q.kalici){K.binek();if(!t.isAcknowledged)await P.acknowledgePurchase({purchaseToken:t.purchaseToken}).catch(()=>{});return}
  if(!K.verildi(t.purchaseToken))K.ver(q,t.purchaseToken);await P.consumePurchase({purchaseToken:t.purchaseToken}).catch(()=>{})};
 // açılışta ve uygulamaya dönünce: yarım kalan ödemeleri ver, aboneliğin sürüp sürmediğine bak
 const yenile=async()=>{try{for(const t of(await P.getPurchases({productType:'inapp'})).purchases)await isle(t);const a=(await P.getPurchases({productType:'subs'})).purchases.filter(t=>t.productIdentifier=='bilet'&&odendi(t));if(a.length)await isle(a[0]);else K.abone(0);return true}catch{return false}};
 try{if(!(await P.isBillingSupported()).isBillingSupported)return false;
  const u=(await P.getProducts({productIdentifiers:tek.map(q=>q.id),productType:'inapp'})).products,b=(await P.getProducts({productIdentifiers:['bilet'],productType:'subs'}).catch(()=>({products:[]}))).products;if(!u.length&&!b.length)return false;
  for(const p of u){const q=PK(p.identifier);if(q){q.fiyat=p.priceString;q.mik=p.price;q.var=1}}{const p=b.find(p=>(p.planIdentifier||p.identifier)=='bilet'||p.identifier=='aylik');if(p){const q=PK('bilet');q.fiyat=p.priceString;q.mik=p.price;q.var=1}}
  try{await P.addListener('transactionUpdated',t=>isle(t))}catch{}
  window.MAGAZA={yenile,async al(q){if(!q.var){K.mesaj('Bu paket şu an satışta değil');return false}
    try{const t=await P.purchaseProduct({productIdentifier:q.id,productType:q.ay?'subs':'inapp',...(q.ay?{planIdentifier:'aylik'}:{}),isConsumable:false,autoAcknowledgePurchases:false});if(!odendi(t)){K.mesaj('Ödemen bekliyor. Onaylanınca paketin kendiliğinden gelir.');return false}await isle(t);return true}
    catch(e){const c=String(e?.code||e?.message||'');if(/USER_CANCEL/i.test(c))return false;if(/PENDING/i.test(c)){K.mesaj('Ödemen bekliyor. Onaylanınca paketin kendiliğinden gelir.');return false}if(/ALREADY_OWNED/i.test(c)){await yenile();return true}K.mesaj('Ödeme tamamlanmadı. Senden para alınmadıysa tekrar deneyebilirsin.');return false}},
   async yonet(){try{await P.manageSubscriptions()}catch{open('https://play.google.com/store/account/subscriptions','_blank')}}};
  await yenile();document.addEventListener('visibilitychange',()=>{if(!document.hidden)yenile()});return true}catch{return false}};
