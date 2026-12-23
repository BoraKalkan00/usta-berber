// ---- Satış paketleri. t/d: taslak TL ve dolar fiyatı. Mağazada fiyatı Google gösterir, buradaki yazı kullanılmaz. ----
// Kural: her paket bir üsttekinden elmas başına daha ucuz; en pahalısı 149,99 ₺. ay:1 aylık abonelik, kalici:1 bir kez alınır hep kalır.
const PAKET=[
{id:'baslangic',n:'Başlangıç paketi',t:14.99,d:.99,tek:1,ver:{gem:100,x2:60,turbo:60,look:8},not:'Yalnız bir kez'},
{id:'haftalik',n:'Haftanın fırsatı',t:24.99,d:1.99,hafta:1,ver:{gem:110,yem:15,x2:30},not:'Haftada bir kez'},
{id:'elmas1',n:'Bir avuç elmas',t:14.99,d:.99,ver:{gem:40}},
{id:'elmas2',n:'Elmas kesesi',t:29.99,d:1.99,ver:{gem:100}},
{id:'elmas3',n:'Elmas kutusu',t:59.99,d:3.99,ver:{gem:250},et:'Önerilen'},
{id:'elmas4',n:'Elmas sandığı',t:99.99,d:5.99,ver:{gem:500}},
{id:'elmas5',n:'Elmas hazinesi',t:149.99,d:8.99,ver:{gem:850},et:'En uygun elmas'},
{id:'bilet',n:'Altın bilet',t:14.99,d:1.99,ay:1,ver:{bilet:1}},
{id:'binek',n:'Devekuşu',t:39.99,d:2.99,kalici:1,ver:{binek:1}},
{id:'kumbara',n:'Elmas kumbarası',t:14.99,d:.99,ver:{kumbara:1}}];
const PK=k=>PAKET.find(q=>q.id==k);
