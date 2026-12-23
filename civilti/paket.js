// ---- Satış paketleri. Fiyatlar taslaktır; mağazada her ülkenin fiyatını Google/Apple gösterir. ----
const PAKET=[
{id:'baslangic',n:'Başlangıç paketi',try:'69,99 ₺',usd:'$1.99',tek:1,ver:{gem:150,x2:60,turbo:60,look:8},not:'Yalnız bir kez'},
{id:'haftalik',n:'Haftanın fırsatı',try:'69,99 ₺',usd:'$1.99',hafta:1,ver:{gem:130,yem:15,x2:30},not:'Haftada bir kez'},
{id:'elmas1',n:'Bir avuç elmas',try:'34,99 ₺',usd:'$0.99',ver:{gem:50}},
{id:'elmas2',n:'Elmas kesesi',try:'169,99 ₺',usd:'$4.99',ver:{gem:275},bonus:10},
{id:'elmas3',n:'Elmas kutusu',try:'329,99 ₺',usd:'$9.99',ver:{gem:650},bonus:30,et:'En çok seçilen olur'},
{id:'elmas4',n:'Elmas sandığı',try:'679,99 ₺',usd:'$19.99',ver:{gem:1500},bonus:50},
{id:'elmas5',n:'Elmas hazinesi',try:'1.699,99 ₺',usd:'$49.99',ver:{gem:5000},bonus:100,et:'En yüksek değer'},
{id:'bilet',n:'Altın bilet',try:'169,99 ₺',usd:'$4.99',ver:{bilet:1}},
{id:'kumbara',n:'Elmas kumbarası',try:'99,99 ₺',usd:'$2.99',ver:{kumbara:1}}];
// Mağaza eklentisi bağlanınca window.MAGAZA={al(id):Promise<bool>} olur; yoksa deneme sürümüdür, ödeme alınmaz.
