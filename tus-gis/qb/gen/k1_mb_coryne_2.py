# Aerop sporsuz G+ çomaklar, slayt 17-29: difteri klinik, komplikasyon, epidemiyoloji, laboratuvar (örnek, besiyerleri, identifikasyon) + çıkmışlar
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]
for _l in open("qb/gen/k1_mb_coryne_1.py", encoding="utf-8"):
    if _l.startswith("K4 = "): exec(_l)

# ÇIKMIŞ — Arel Dönem II Kurul 1, S29 (DÖÇ-32). Cevap: b
F(4, "asite sahip mikobakteriler aside dirençli boyanır ancak",
  "Aşağıdakilerden hangi özellik, Corynebacterium diphtheria için yanlıştır?",
  ["C. diphtheria'nın ekzotoksin üretebilmesi için ortamda optimum miktarda demire ihtiyacı vardır.",
   "C. diphtheria hücre duvarında var olan mikolik asit yapısı nedeniyle aside dirençli boyanır.",
   "C. diphtheria tellüritli besiyerinde siyah renkli koloniler oluşturur.",
   "C. diptheria'nın güçlü antijenik yapıdaki toksini, kendisine karşı oluşan antitoksin ile özgül birleşir.",
   "C. diphtheria kan ve serum içeren zengin besiyerinde iyi ürer."],
  "**Mikolik asite sahip mikobakteriler aside dirençli boyanır ancak kısa zincirlere sahip Corynebacterium boyanmaz.**",
  ["Slayt 12'de böyle verilmiştir", "Slayt 9: tellüritli bsy.de siyah koloni", "Slayt 16: toksin antitoksinle özgül birleşir", "Slayt 9: serumlu bsy.de iyi ürer"],
  "Tuzak: Mikolik asit VAR ama kısa zincirli → aside dirençli BOYANMAZ.", K4, a="B", tag="fakulte", src="Arel Dönem II Kurul 1, S29 (DÖÇ-32)", shuf=False)

K17 = "KLİNİĞİ 3 ŞEY BELİRLER|1. **Enfeksiyon yeri**\n2. **Bağışıklık durumu**\n3. **Virülans** · Maruziyette: **bağışık → asemptomatik kolonizasyon** · **kısmen bağışık → hafif SY hastalığı** · **bağışıksız → fulminan, bazen fatal**"
F(17, "1. Enfeksiyon yeri",
  "Slayta göre difteri kliniğini belirleyen faktörler hangi seçenekte birlikte verilmiştir?",
  ["Enfeksiyon yeri, hastanın bağışıklık durumu, mikroorganizmanın virülansı", "Hastanın kan grubu, cinsiyeti, boyu",
   "Kapsül tipi, spor varlığı, hareket", "Mevsim, coğrafya, hastanın mesleği", "Kullanılan besiyeri tipi, boya tipi ve inkübasyon ısısı"],
  "**Difteri kliniğini: 1. Enfeksiyon yeri 2. Hastanın bağışıklık durumu 3. Mikroorganizmanın virülansı belirler.**",
  ["Slaytta yoktur", "Kapsülsüz, sporsuz, hareketsizdir", "Slaytta yoktur", "Laboratuvar değişkenleridir"], None, K17)
F(17, "Bağışık kişilerde; asemptomatik kolonizasyon",
  "Slayta göre bağışık kişiler C. diphtheriae'ye maruz kaldığında ne gelişir?",
  ["Asemptomatik kolonizasyon", "Fulminan hastalık", "Hafif solunum yolu hastalığı", "Larinks difterisi", "Ölüm"],
  "**C. diphtheriae'ye maruz kalınması: Bağışık kişilerde; asemptomatik kolonizasyon.**",
  ["Bağışıksızlarda", "Kısmen bağışıklarda", "Slaytta bağışıklıkla eşleştirilmemiştir", "Bağışıksızlarda bazen"], None, K17)
F(17, "Kısmen bağışık hast.da; hafif solunum yolu hastalığı",
  "Slayta göre kısmen bağışık kişilerde C. diphtheriae maruziyeti sonucu ne gelişir?",
  ["Hafif solunum yolu hastalığı", "Asemptomatik kolonizasyon", "Fulminan, bazen fatal hastalık", "Deri difterisi", "Granülomatozis infantiseptika"],
  "**Kısmen bağışık hast.da; hafif solunum yolu hastalığı.**",
  ["Bağışıklarda", "Bağışıksızlarda", "Slaytta bağışıklıkla eşleştirilmemiştir", "Listeria tablosudur"], None, K17)
F(17, "Bağışıklığı olmayan kişilerde; fulminan, bazen fatal",
  "Aşısız ve bağışıklığı olmayan bir çocuk C. diphtheriae'ye maruz kalıyor. Slayta göre ne beklenir?",
  ["Fulminan, bazen fatal sonuçlanabilen hastalık", "Yalnızca asemptomatik kolonizasyon", "Yalnızca hafif solunum yolu hastalığı",
   "Hiçbir etki görülmez", "Kalıcı bağışıklık gelişir, hastalık olmaz"],
  "**Bağışıklığı olmayan kişilerde; fulminan, bazen fatal sonuçlanabilir.**",
  ["Bağışıklarda", "Kısmen bağışıklarda", "Slaytta yoktur", "Slaytta yoktur"], None, K17)
F(17, "C. diphtheriae'ye maruz kalınması:",
  "Bağışıklık durumu – C. diphtheriae maruziyetinin sonucu eşleştirmesinden hangisi slayta göre yanlıştır?",
  ["Bağışık – fulminan hastalık", "Bağışık – asemptomatik kolonizasyon", "Kısmen bağışık – hafif solunum yolu hastalığı",
   "Bağışıksız – fulminan hastalık", "Bağışıksız – bazen fatal seyir"],
  "**Bağışık kişilerde; asemptomatik kolonizasyon. Kısmen bağışık hast.da; hafif solunum yolu hastalığı. Bağışıklığı olmayan kişilerde; fulminan, bazen fatal.**",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K17)

K18 = "KUŞ PALAZI: TOKSİN YAYILIR, BAKTERİ YAYILMAZ|**2-8 yaş**, inkübasyon **2-4 gün** · Bakteri **invazyon yapmaz, yayılmaz, kana karışmaz** · **Lokal sitotoksik** etki → psödomembran · Toksin → en çok **kalp, sinir, böbrek** · Servikal LAP → **boğa boynu** · Ateş **yok/hafif** · **Yumuşak damak felci** → su/besin burundan"
F(18, "Boğaz Difterisi (Kuş Palazı)",
  "Slayta göre boğaz difterisinin halk arasındaki adı nedir?",
  ["Kuş palazı", "Kızıl", "Boğmaca", "Kabakulak", "Kuşpalazı dışı adı yoktur; boğa boynu"],
  "**Boğaz Difterisi (Kuş Palazı).**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Boğa boynu bir bulgudur, hastalık adı değildir"], None, K18)
F(18, "Özellikle 2-8 yaş çocuklarda görülen ekzotoksinle etkili, 2-4 gün",
  "Slayta göre boğaz difterisi özellikle hangi yaş grubunda görülür?",
  ["2-8 yaş çocuklar", "Yenidoğanlar", "Ergenler", "65 yaş üstü erişkinler", "Gebeler"],
  "**Özellikle 2-8 yaş çocuklarda görülen ekzotoksinle etkili, 2-4 gün gibi kısa inkübasyon süresi olan hastalık.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Komplikasyonlar 40 yaş üstünde de sıktır; hastalık değil", "Listeria riski artar"], None, K18)
F(18, "gibi kısa inkübasyon süresi olan hastalık.",
  "Slayta göre boğaz difterisinin inkübasyon süresi ne kadardır?",
  ["2-4 gün", "2-4 saat", "2-4 hafta", "2-4 ay", "10-14 gün"],
  "**...2-4 gün gibi kısa inkübasyon süresi olan hastalık.**",
  ["Kısa", "Uzun", "Uzun", "Slaytta yoktur"], None, K18)
F(18, "Bakteri doku invazyonu yapmaz, yayılmaz ve kana karışmaz.",
  "Slayta göre boğaz difterisinde bakteri için hangisi doğrudur?",
  ["Doku invazyonu yapmaz, yayılmaz ve kana karışmaz", "Kana karışıp kalbe yerleşir", "Sinir dokusunu invaze eder",
   "Kana karışarak böbreklere yayılır ve apse yapar", "Kemik iliğinde çoğalır"],
  "**Bakteri doku invazyonu yapmaz, yayılmaz ve kana karışmaz.**",
  ["Kalp hasarı toksinledir", "Sinir hasarı toksinledir", "Böbrek hasarı toksinledir", "Slaytta yoktur"],
  "Tuzak: Uzak organları TOKSİN etkiler; bakteri lokal kalır.", K18)
F(18, "Toksinin lokal sitotoksik etkisi psödomembranları oluşturur.",
  "Slayta göre boğaz difterisinde psödomembranları oluşturan nedir?",
  ["Toksinin lokal sitotoksik etkisi", "Bakterinin kapsülü", "Bakterinin sporları", "Endotoksin", "Bakterinin kana karışması"],
  "**Toksinin lokal sitotoksik etkisi psödomembranları oluşturur.**",
  ["Kapsülsüzdür", "Sporsuzdur", "Ekzotoksindir", "Kana karışmaz"], None, K18)
F(18, "böbrekler etkilenir.",
  "Slayta göre difteri toksininden en çok etkilenen organlar hangileridir?",
  ["Kalp, sinir hücreleri ve böbrekler", "Karaciğer, dalak ve pankreas", "Akciğer, mide ve bağırsak", "Kemik, eklem ve kas", "Deri, saç ve tırnak"],
  "**Toksin; tüm hc.lere zarar verir. En çok kalp, sinir hc.leri ve böbrekler etkilenir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "Servikal lenf bezleri büyümesi ile boğa boynu görünümü mevcut.",
  "Slayta göre boğaz difterisinde boğa boynu görünümünün nedeni nedir?",
  ["Servikal lenf bezlerinin büyümesi", "Tiroid bezinin büyümesi", "Boyun kaslarının spazmı", "Tükürük bezlerinin iltihabı", "Subkutan amfizem"],
  "**Servikal lenf bezleri büyümesi ile boğa boynu görünümü mevcut.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "Ateş görülmez / hafif.",
  "Slayta göre boğaz difterisinde ateş nasıldır?",
  ["Görülmez veya hafiftir", "Her zaman 40°C üzerindedir", "Dalgalı ve uzun sürelidir", "Titremeli ve yüksektir", "Yalnızca gece yükselir"],
  "**Ateş görülmez / hafif.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "Yumuşak damak felcine bağlı besin ve su burundan gelebilir.",
  "Slayta göre boğaz difterisinde besin ve suyun burundan gelmesinin nedeni nedir?",
  ["Yumuşak damak felci", "Burun difterisi", "Larinks ödemi", "Okülomotor paralizi", "İnterkostal kas paralizisi"],
  "**Yumuşak damak felcine bağlı besin ve su burundan gelebilir.**",
  ["Akıntı yapar, felç yapmaz", "Ses kısıklığı ve krup yapar", "Şaşılık yapar", "Solunum felci yapar"], None, K18)
F(18, "Bakteri doku invazyonu yapmaz, yayılmaz ve kana karışmaz.",
  "Aşısız 6 yaşında bir çocukta boğazda gri psödomembran, boyunda belirgin şişlik (boğa boynu) ve hafif ateş saptanıyor. Slayta göre bu hastada hangisi beklenmez?",
  ["Bakterinin kana karışarak organlara yayılması", "Toksinin kalbi etkilemesi", "Toksinin sinir hücrelerini etkilemesi",
   "Yumuşak damak felci", "Servikal lenf bezlerinin büyümesi"],
  "**Bakteri doku invazyonu yapmaz, yayılmaz ve kana karışmaz. ... Toksin; tüm hc.lere zarar verir. En çok kalp, sinir hc.leri ve böbrekler etkilenir.**",
  ["Beklenir", "Beklenir", "Beklenir", "Beklenir"], None, K18)
# ÇIKMIŞ — 15.10.2021, S79. Cevap: e
F(18, "Bakteri doku invazyonu yapmaz, yayılmaz ve kana karışmaz.",
  "Aşağıdakilerden hangi özellik, Corynebacterium diphtheria bakterisi için yanlış verilmiştir?",
  ["Hafifçe kıvrık, bir veya iki ucunda şişkinlikler olan, Gram-pozitif pleomorfik çomaklardır.",
   "Bir araya gelerek X, V, Y harfleri şeklinde Çin alfabesi görünümü oluştururlar.",
   "Neisser boyası ile boyandığında metakromatik granüller (Babes-Ernst granülleri) gözlenir.",
   "Kan ve serum içeren zengin besiyerlerinde ürerler.",
   "İnvazyon göstererek hastalık oluştururlar."],
  "**Bakteri doku invazyonu yapmaz, yayılmaz ve kana karışmaz. Toksinin lokal sitotoksik etkisi psödomembranları oluşturur.**",
  ["Slayt 8: morfoloji", "Slayt 8: X, V, Y, Çin harfleri", "Slayt 10: Babes-Ernst granülleri", "Slayt 9: serumlu bsy.de iyi ürer"],
  None, K18, a="E", tag="fakulte", src="15.10.2021, S79", shuf=False)

K19 = "PSÖDOMEMBRAN = N-N-E-F-B|Tabana **sıkıca yapışık**, kaldırınca **kanar** · Zar büyüklüğü ↔ **şiddet** · Yer: **tonsil, farinks, burun** · İçerik:\n1. **N**ötrofil\n2. **N**ekrotik doku\n3. **E**ritrosit\n4. **F**ibrin\n5. **B**akteri"
F(19, "En sık görülen klinik boğazı tamamen kaplayan membran tabana",
  "Slayta göre boğaz difterisindeki membranın özelliği hangisidir?",
  ["Tabana sıkıca yapışıktır, kaldırıldığında kanar", "Kolayca sıyrılır, kanama yapmaz", "Yalnızca dilin üzerinde yer alır, boğazı tutmaz",
   "Saydam ve sıvı doludur", "Kemik dokuya kadar invaze olur"],
  "**En sık görülen klinik boğazı tamamen kaplayan membran tabana sıkıca yapışık, pseudomembran kaldırıldığında kanar.**",
  ["Ters", "Tonsil, farinks, burundadır", "Slaytta yoktur", "İnvazyon yoktur"], None, K19)
F(19, "Zarın büyüklüğü, hastalığın şiddeti ilişkilidir.",
  "Slayta göre boğaz difterisinde zarın büyüklüğü neyle ilişkilidir?",
  ["Hastalığın şiddeti", "Hastanın yaşı", "Ateşin yüksekliği", "Kan grubunun tipi", "İnkübasyonun uzunluğu"],
  "**Zarın büyüklüğü, hastalığın şiddeti ilişkilidir.**",
  ["Slaytta yoktur", "Ateş yok/hafiftir", "Slaytta yoktur", "Slaytta yoktur"], None, K19)
F(19, "Pseudomembran: Tonsiller, farinks ve/veya burunda yapışkan",
  "Slayta göre psödomembranın içeriği hangi seçenekte doğru verilmiştir?",
  ["Nötrofil, nekrotik doku, eritrosit, fibrin, bakteri", "Eozinofil, mukus, kristal, spor, mantar", "Yalnızca fibrin ve kollajen",
   "Lenfosit, plazma hücresi, kapsül materyali", "Keratin, yağ, safra pigmenti"],
  "**Pseudomembran: Tonsiller, farinks ve/veya burunda yapışkan membran: 'Nötrofil + nekrotik doku + eritrosit + fibrin + bakteri'.**",
  ["Slaytta yoktur", "Eksik", "Slaytta yoktur", "Slaytta yoktur"], None, K19)
F(19, "membran: ‘’Nötrofil + nekrotik doku + eritrosit + fibrin + bakteri’’.",
  "Slayta göre psödomembranın içeriğinde hangisi sayılmamıştır?",
  ["Eozinofil", "Nötrofil", "Fibrin", "Eritrosit", "Nekrotik doku"],
  "**'Nötrofil + nekrotik doku + eritrosit + fibrin + bakteri'.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K19)
F(19, "Pseudomembran: Tonsiller, farinks ve/veya burunda yapışkan",
  "Slayta göre psödomembranın yerleştiği bölgeler hangileridir?",
  ["Tonsiller, farinks ve/veya burun", "Mide ve duodenum", "Bronşioller ve alveoller", "Özofagus ve kardiya", "Dış kulak yolu ve kulak zarı"],
  "**Pseudomembran: Tonsiller, farinks ve/veya burunda yapışkan membran.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K19)

K20 = "LARİNKS = KRUP, BURUN = SİNSİ|**Larinks**: ateş + ses kısıklığı + sert öksürük → membran hava yolunu tıkar → **krup, obstrüksiyon, hipoksi, siyanoz, koma** · **Burun**: küçük çocuk, sistemik bulgu **hafif** · akıntı **seröz tek taraflı → pürülan, iki taraflı, kanlı** · Tanı güç + uzun sürer → **yayılır**"
F(20, "Ateş, ses kısıklığı ve sert öksürükle başlar.",
  "Slayta göre larinks difterisi hangi bulgularla başlar?",
  ["Ateş, ses kısıklığı ve sert öksürük", "Tek taraflı seröz burun akıntısı", "Ağrılı kaşıntılı parmak lezyonu", "Kötü kokulu gri-beyaz akıntı", "Yumuşak damak felci ve şaşılık"],
  "**Larinks Difterisi: Ateş, ses kısıklığı ve sert öksürükle başlar.**",
  ["Burun difterisi", "Erizipeloid", "Bakteriyel vajinoz", "Komplikasyonlardır"], None, K20)
F(20, "kısıklığı ile karakterize olan krup, obstrüksiyon, hipoksi, siyanoz ve",
  "Slayta göre larinks difterisinde membranın hava yollarını tıkaması sonucu hangi tablo gelişir?",
  ["Krup, obstrüksiyon, hipoksi, siyanoz ve koma", "Boğa boynu görünümü ve tamamen ateşsiz seyir", "Kanlı burun akıntısı", "İyileşmeyen deri ülseri", "Keratokonjunktivit"],
  "**Membranın hava yollarını tıkaması ile artan öksürük ve ses kısıklığı ile karakterize olan krup, obstrüksiyon, hipoksi, siyanoz ve koma gelişir.**",
  ["Boğaz difterisi", "Burun difterisi", "Deri difterisi", "Anton testi bulgusu"], None, K20)
F(20, "Küçük çocuklarda görülür, sistemik bulgular hafiftir.",
  "Slayta göre burun difterisi için hangisi doğrudur?",
  ["Küçük çocuklarda görülür, sistemik bulgular hafiftir", "Erişkinlerde görülür, sistemik bulgular ağırdır", "Yalnızca yaşlılarda ateşle başlar",
   "Krup ve siyanozla başlar", "Boğa boynu ile karakterizedir"],
  "**Burun Difterisi: Küçük çocuklarda görülür, sistemik bulgular hafiftir.**",
  ["Ters", "Slaytta yoktur", "Larinks difterisi", "Boğaz difterisi"], None, K20)
F(20, "Seröz tek taraflı burun akıntısı; pürülan, iki taraflı ve kanlı",
  "Slayta göre burun difterisinde akıntının seyri nasıldır?",
  ["Seröz tek taraflı → pürülan, iki taraflı ve kanlı", "Kanlı iki taraflı → seröz tek taraflı", "Başından sonuna seröz ve tek taraflı",
   "Pürülan tek taraflı → seröz iki taraflı", "Akıntı olmaz, yalnızca tıkanıklık olur"],
  "**Seröz tek taraflı burun akıntısı; pürülan, iki taraflı ve kanlı akıntıya döner.**",
  ["Ters", "Değişir", "Sıra karışık", "Akıntı vardır"], None, K20)
F(20, "Tanının güç konulması ve hastalığın uzun sürmesi yayılmasında",
  "Slayta göre burun difterisinin yayılmasında etken olan durum hangisidir?",
  ["Tanının güç konulması ve hastalığın uzun sürmesi", "Bakterinin kana karışıp organlara yayılması", "Spor oluşturması", "Yüksek ateş yapması", "Hayvanlardan bulaşması"],
  "**Tanının güç konulması ve hastalığın uzun sürmesi yayılmasında etkendir.**",
  ["Kana karışmaz", "Sporsuzdur", "Sistemik bulgular hafiftir", "Tek rezervuar insandır"], None, K20)
F(20, "Burun Difterisi",
  "Küçük bir çocukta önce tek taraflı seröz olan burun akıntısının zamanla iki taraflı, pürülan ve kanlı hale geldiği, sistemik bulguların hafif olduğu görülüyor. Slaytlara göre en olası tablo hangisidir?",
  ["Burun difterisi", "Larinks difterisi", "Deri difterisi", "Granülomatozis infantiseptika", "Erizipeloid"],
  "**Burun Difterisi: Küçük çocuklarda görülür, sistemik bulgular hafiftir. Seröz tek taraflı burun akıntısı; pürülan, iki taraflı ve kanlı akıntıya döner.**",
  ["Ses kısıklığı ve krup yapar", "Deri ülseri yapar", "Yenidoğan Listeria tablosu", "Erysipelothrix deri lezyonu"], None, K20)

K21 = "DERİ DİFTERİSİ = GRİ ZARLI ÜLSER|Deri / **kulak, konjunktiva, genital, yara** · **İyileşmeyen ülser + gri membran**"
F(21, "Deri / kulak, konjuktival, genital sistem ve yara difterileri olabilir.",
  "Slayta göre deri difterisi kapsamında hangi lokalizasyonlar sayılmıştır?",
  ["Deri, kulak, konjunktiva, genital sistem ve yara", "Yalnızca el ve ayak parmaklarının uç kısımları", "Yalnızca saçlı deri", "Kemik ve eklem", "Mide ve bağırsak"],
  "**Deri / kulak, konjuktival, genital sistem ve yara difterileri olabilir.**",
  ["Erysipelothrix lezyonu", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K21)
F(21, "Deride iyileşmeyen ülserler ve gri membranlarla karakterize.",
  "Slayta göre deri difterisinin karakteristik bulgusu hangisidir?",
  ["İyileşmeyen ülserler ve gri membranlar", "Kıvrım yerlerinde kırmızı-kahve yamalar", "Kabarık kenarlı morumsu parmak lezyonu",
   "Bal renkli kabuklu püstüller", "Hedef şeklinde lezyonlar"],
  "**Deride iyileşmeyen ülserler ve gri membranlarla karakterize.**",
  ["Eritrazma (C. minutissimum)", "Erizipeloid (Erysipelothrix)", "Slaytta yoktur", "Slaytta yoktur"], None, K21)
F(21, "C. diphtheriae: Klinik",
  "Slaytlarda difterinin klinik formları arasında hangisi yer almaz?",
  ["Difteri menenjiti", "Boğaz difterisi", "Larinks difterisi", "Burun difterisi", "Deri difterisi"],
  "**1. Solunum difterisi: Boğaz (Kuş palazı), Larinks, Burun difterisi; 2. Deri difterisi.**",
  ["Slaytta vardır", "Slaytta vardır", "Slaytta vardır", "Slaytta vardır"], None, K21)

K22 = "KOMPLİKASYON = TOKSİN|Ölüm/komplikasyonun çoğu **toksinle** · Kalp kası, böbrekte **nekroz**, bazen hemoraji · **Myokardit** · **Yumuşak damak** paralizisi · **Okülomotor** (şaşılık, görme) · **İnterkostal** paralizi → solunum felci · **Demiyelinasyon** · EN ÖNEMLİ: **obstrüksiyon ve boğulma** · **<5 ve >40 yaş** daha sık"
F(22, "Ölüm ve komplikasyonların çoğu toksinle ilişkilidir.",
  "Slayta göre difteride ölüm ve komplikasyonların çoğu neyle ilişkilidir?",
  ["Toksin", "Bakterinin kana karışması", "Bakterinin kapsülü", "Endotoksin", "Bakteriyel spor"],
  "**Ölüm ve komplikasyonların çoğu toksinle ilişkilidir.**",
  ["Kana karışmaz", "Kapsülsüzdür", "Ekzotoksin", "Sporsuzdur"], None, K22)
F(22, "Myokardit",
  "Slayta göre difterinin komplikasyonları arasında hangisi sayılmamıştır?",
  ["Hepatit", "Myokardit", "Yumuşak damak paralizisi", "Okülomotor paralizi", "İnterkostal kas paralizisi"],
  "**Difterinin Komplikasyonları: Kalp kası, böbrekte nekroz, Myokardit, Yumuşak damak paralizisi, Okülomotor paralizi, İnterkostal kasların paralizi, Demiyelinasyon, obstrüksiyon ve boğulma.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K22)
F(22, "boğulma en önemli komplikasyondur.",
  "Slayta göre difterinin en önemli komplikasyonu hangisidir?",
  ["Membran, konjesyon ve ödem sonucu obstrüksiyon ve boğulma", "Yumuşak damak paralizisi", "Okülomotor paralizi",
   "Böbrekte hemoraji", "Demiyelinasyona bağlı ekstremitelerde gelişen paralizi"],
  "**Membran, konjesyon ve ödem sonucu oluşan obstrüksiyon ve boğulma en önemli komplikasyondur.**",
  ["Komplikasyondur, en önemlisi değildir", "Komplikasyondur, en önemlisi değildir", "Komplikasyondur, en önemlisi değildir", "Komplikasyondur, en önemlisi değildir"], None, K22)
F(22, "Okülomotor paralizi; şaşılık, görme bozuklukları",
  "Slayta göre difteride okülomotor paralizinin bulguları hangileridir?",
  ["Şaşılık ve görme bozuklukları", "Besin ve suyun burundan gelmesi", "Solunum felci", "Ses kısıklığı ve krup", "Boğa boynu"],
  "**Okülomotor paralizi; şaşılık, görme bozuklukları.**",
  ["Yumuşak damak felci", "İnterkostal paralizi", "Larinks difterisi", "Lenf bezi büyümesi"], None, K22)
F(22, "İnterkostal kasların paralizi ile solunum felçleri",
  "Slayta göre difteride solunum felcinin nedeni hangisidir?",
  ["İnterkostal kasların paralizisi", "Okülomotor paralizi", "Yumuşak damak paralizisi", "Myokardit", "Böbrek nekrozu"],
  "**İnterkostal kasların paralizi ile solunum felçleri.**",
  ["Göz bulgusu yapar", "Yutma bulgusu yapar", "Kalp tutulumudur", "Böbrek tutulumudur"], None, K22)
F(22, "Demiyelinasyon (sinir hc. hasarı; yumuşak damak, göz kasları,",
  "Slayta göre difteride demiyelinasyona bağlı paralizi görülen bölgeler hangileridir?",
  ["Yumuşak damak, göz kasları ve ekstremiteler", "Yalnızca mide ve bağırsak", "Yalnızca kalp kası", "Yalnızca böbrek tübülleri ve toplayıcı kanallar", "Yalnızca deri ve kulak"],
  "**Demiyelinasyon (sinir hc. hasarı; yumuşak damak, göz kasları, ekstremitelerde paralizi).**",
  ["Slaytta yoktur", "Myokardittir", "Nekrozdur", "Deri difterisidir"], None, K22)
F(22, "5 yaş altı ve 40 yaş üstünde daha sık.",
  "Slayta göre difteri komplikasyonları hangi yaş gruplarında daha sıktır?",
  ["5 yaş altı ve 40 yaş üstü", "10-20 yaş", "20-40 yaş", "Yalnızca yenidoğanlar", "Yalnızca 65 yaş üstü"],
  "**5 yaş altı ve 40 yaş üstünde daha sık.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K22)
F(22, "Kalp kası, böbrekte nekroz, bazen hemoraji görülebilir.",
  "Slayta göre difteride kalp kası ve böbrekte görülebilen değişiklikler hangileridir?",
  ["Nekroz, bazen hemoraji", "Kalsifikasyon ve fibrozis", "Apse ve granülom", "Amiloid birikimi", "Kist oluşumu"],
  "**Kalp kası, böbrekte nekroz, bazen hemoraji görülebilir.**",
  ["Slaytta yoktur", "Granülom Listeria (infantiseptika) bulgusudur", "Slaytta yoktur", "Slaytta yoktur"], None, K22)

K23 = "DİFTERİ EPİDEMİYOLOJİSİ|**Kalabalık + aşı koruyuculuğu düşük** bölgeler · En büyük salgın: **eski Sovyetler 1994, ~48 bin olgu** · **Bağışık kişilerde** orofarinks/deride asemptomatik taşıma → **süreklilik** · Bulaş: **damlacık + deri teması** · Tek rezervuar **İNSAN** · Aşılı bölgede insidans **büyük yaşa** kayar"
F(23, "Difteri, dünyada özellikle kalabalık ve aşı koruyuculuğu düşük",
  "Slayta göre difteri dünyada özellikle hangi bölgelerde görülür?",
  ["Kalabalık ve aşı koruyuculuğu düşük bölgelerde", "Yalnızca tropik ormanlarda", "Yalnızca kutup bölgelerinde",
   "Aşılamanın tam olduğu seyrek nüfuslu bölgelerde", "Yalnızca çiftlik hayvanlarının yoğun olduğu bölgelerde"],
  "**Difteri, dünyada özellikle kalabalık ve aşı koruyuculuğu düşük bölgelerde görülür.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Ters", "Tek rezervuar insandır"], None, K23)
F(23, "bölgelerde görülür. 20 yy. ikinci yarısında en büyük salgın; eski",
  "Slayta göre 20. yüzyılın ikinci yarısındaki en büyük difteri salgını nerede görülmüştür?",
  ["Eski Sovyetler Birliği", "Güney Amerika", "Batı Afrika", "Güneydoğu Asya", "Avustralya"],
  "**20 yy. ikinci yarısında en büyük salgın; eski Sovyetler Birliği'nden 1994'de, ~48 bin olgu (1746 ölüm).**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K23)
F(23, "derisinde asemptomatik taşınarak toplumda süreklilik sağlar.",
  "Slayta göre C. diphtheriae toplumda sürekliliğini nasıl sağlar?",
  ["Bağışık kişilerin orofarinks ve derisinde asemptomatik taşınarak", "Toprakta spor halinde kalarak", "Evcil ve yabani hayvan rezervuarlarında çoğalıp yayılarak",
   "Sularda serbest yaşayarak", "Gıdalarda buzdolabında çoğalarak"],
  "**C. diphtheriae, bağışık kişilerin (doğal / yapay) orofarinks ve derisinde asemptomatik taşınarak toplumda süreklilik sağlar.**",
  ["Sporsuzdur", "Tek rezervuar insandır", "Slaytta yoktur", "Listeria özelliğidir"], None, K23)
F(23, "Bakteri solunum damlacıkları ve deri temasıyla insandan insana",
  "Slayta göre C. diphtheriae nasıl bulaşır?",
  ["Solunum damlacıkları ve deri temasıyla insandan insana", "Kontamine süt ve peynirin tüketilmesi yoluyla", "Hayvan temasıyla", "Kan transfüzyonuyla", "Cinsel yolla"],
  "**Bakteri solunum damlacıkları ve deri temasıyla insandan insana geçer.**",
  ["Listeria bulaş yoludur", "Erysipelothrix bulaş yoludur", "Slaytta yoktur", "Slaytta yoktur"], None, K23)
F(23, "Bilinen tek rezervuar, İNSAN.",
  "Slayta göre C. diphtheriae'nin bilinen tek rezervuarı hangisidir?",
  ["İnsan", "Toprak", "Domuz ve hindi", "Çürüyen bitkiler", "Su ve lağım"],
  "**Bilinen tek rezervuar, İNSAN.**",
  ["Slaytta yoktur", "Erysipelothrix kolonizasyonudur", "Listeria saprofitleridir", "Listeria saprofitleridir"], None, K23)
F(23, "uygulanan bölgelerde insidans büyük yaş grubuna kaymıştır.",
  "Slayta göre çocuklara aktif aşılama uygulanan bölgelerde difteri insidansı nasıl değişmiştir?",
  ["Büyük yaş grubuna kaymıştır", "Yalnızca yenidoğanlara kaymıştır", "Hiç değişmemiştir", "Yalnızca 2-8 yaşta artmıştır", "Tüm yaşlarda eşitlenmiştir"],
  "**Difteri pediyatrik hastalık olmasına karşın çocuklara aktif aşılama uygulanan bölgelerde insidans büyük yaş grubuna kaymıştır.**",
  ["Slaytta yoktur", "Değişmiştir", "Ters", "Slaytta yoktur"], None, K23)

K24 = "MİKROSKOPİYE GÜVENME|Kesin sonuç **1 haftada** alınamaz → başlangıç **klinik tanıya** göre · Mikroskopi **güvenilir değil** · Metakromatik tanecik **C. diphtheriae'ye özgül değil**, yorum **tecrübe** ister"
F(24, "Laboratuvarda kesin sonuçlar bir hafta içinde alınamadığından",
  "Slayta göre difteride laboratuvar kesin sonuçları hangi süre içinde alınamaz?",
  ["Bir hafta", "Bir saat", "Bir gün", "Bir ay", "Bir yıl"],
  "**Laboratuvarda kesin sonuçlar bir hafta içinde alınamadığından hastaya ilk yaklaşım klinik tanı temel alınarak başlanır.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K24)
F(24, "Klinik örneğin mikroskobik inceleme sonuçları güvenilir değil.",
  "Slayta göre difteride klinik örneğin mikroskobik incelemesi için hangisi doğrudur?",
  ["Sonuçları güvenilir değildir", "Kesin tanı koydurur", "Toksin varlığını gösterir", "Tür düzeyinde identifikasyon sağlar", "PCR'dan daha duyarlıdır"],
  "**Klinik örneğin mikroskobik inceleme sonuçları güvenilir değil.**",
  ["Ters", "Toksijenite testi gerekir", "Biyokimya/sekans gerekir", "Slaytta yoktur"], None, K24)
F(24, "Bu görünüm, C. diphtheriae'ye özgül değil ve preparatların",
  "Slayta göre metilen mavisi/Neisser ile görülen metakromatik tanecik görünümü için hangisi doğrudur?",
  ["C. diphtheriae'ye özgül değildir, yorumu tecrübe gerektirir", "Yalnızca C. diphtheriae'de görülür, kesin tanı koydurur",
   "Toksin üretimini kanıtlar", "Yalnızca Listeria'da görülür", "Hiçbir bakteride görülmez"],
  "**Bu görünüm, C. diphtheriae'ye özgül değil ve preparatların yorumlanması teknik tecrübe gerektirir.**",
  ["Ters", "Toksijenite testi gerekir", "Slaytta yoktur", "Görülür"], None, K24)

K25 = "DİFTERİ ÖRNEĞİ = BOĞAZ-NAZOFARİNKS-BURUN-DERİ|Yöntemler: **kültür, biyotiplendirme + toksijenite testi, PCR, moleküler tiplendirme**"
F(25, "Nazofarinksten sürüntü",
  "Slayta göre difteri tanısında kullanılan klinik numuneler arasında hangisi yoktur?",
  ["Beyin omurilik sıvısı", "Boğaz sürüntüsü", "Nazofarinks sürüntüsü", "Burun sürüntüsü", "Deri lezyonu"],
  "**Klinik numune: Boğaz sürüntüsü, Nazofarinksten sürüntü, Burun sürüntüsü örneği, Deri lezyonu.** BOS Listeria örneğidir (slayt 54).",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K25)
F(25, "Biyotiplendirme ve toksijenite testi",
  "Slayta göre difterinin laboratuvar tanısında sayılan yöntemler arasında hangisi yoktur?",
  ["Anton testi", "Kültür", "Biyotiplendirme ve toksijenite testi", "PCR", "Moleküler tiplendirme"],
  "**Kültür, Biyotiplendirme ve toksijenite testi, PCR, Moleküler tiplendirme.** Anton testi Listeria için kullanılır (slayt 58).",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K25)

K26 = "MEMBRANA DOKUNMA, KENARINDAN AL|Örnek **membranın kenarından** · Membran **asla kaldırılmaz** → kanama, **9-10. kraniyal sinir** bozukluğu, **EKG** değişikliği · Boya: **Gram, metilen mavisi, Neisser** · Nonselektif: **zenginleştirilmiş kanlı agar** · Selektif: **CTBA, Tinsdale, CNA**"
F(26, "sürüntü örneği öz membranın kenarından alınır. Membran asla",
  "Slayta göre difteri şüpheli hastada faringeal sürüntü örneği nereden alınır?",
  ["Membranın kenarından", "Membran kaldırılıp altındaki dokudan", "Yalnızca tükürükten", "Yalnızca kandan", "Yalnızca idrardan"],
  "**Faringeal sürüntü örneği öz membranın kenarından alınır. Membran asla kaldırılmaz.**",
  ["Membran asla kaldırılmaz", "Slaytta yoktur", "Kana karışmaz", "Slaytta yoktur"], None, K26)
F(26, "kaldırılmaz; kanama, 9. 10. kraniyal sinir bozuklukları ve EKG’de",
  "Slayta göre difteride membranın kaldırılmasının yol açabileceği durumlar hangileridir?",
  ["Kanama, 9. ve 10. kraniyal sinir bozuklukları, EKG değişiklikleri", "Spor oluşumu ve kapsül sentezi", "Bakterinin boğazdan tamamen temizlenip yok olması",
   "Yalnızca ateşin düşmesi", "Hızlı ve kesin iyileşme"],
  "**Membran asla kaldırılmaz; kanama, 9. 10. kraniyal sinir bozuklukları ve EKG'de değişikliklere neden olabilir.**",
  ["Sporsuz, kapsülsüzdür", "Ters", "Slaytta yoktur", "Ters"], None, K26)
F(26, "Boya: Gram, metilen mavisi ve Neisser boyanır.",
  "Slayta göre difteri tanısında kullanılan boyalar hangileridir?",
  ["Gram, metilen mavisi ve Neisser", "Ziehl-Neelsen ve Kinyoun", "Hindistan mürekkebi ve nigrozin", "Gümüşleme ve Fontana", "Kalkoflor beyazı ve PAS"],
  "**Boya: Gram, metilen mavisi ve Neisser boyanır.**",
  ["Aside dirençli boyanmaz", "Kapsül boyalarıdır", "Slaytta yoktur", "Mantar boyalarıdır"], None, K26)
F(26, "agar [CNA]) ekilir.",
  "Slayta göre C. diphtheriae için kullanılan selektif besiyerleri hangi seçenekte birlikte verilmiştir?",
  ["CTBA, Tinsdale, CNA", "Zenginleştirilmiş kanlı agar, çikolata agar, buyyon", "MacConkey, EMB, SS agar",
   "Sabouraud, CHROM, mısır unu agar", "Löwenstein-Jensen, Middlebrook, Ogawa"],
  "**...seleklif bsy.rine (Ör: Sistein-tellürit kanlı agar [CTBA], Tinsdale besiyeri, kolistin-nalidiksik agar [CNA]) ekilir.**",
  ["Nonselektiftir", "G(–) besiyerleridir", "Mantar besiyerleridir", "Mikobakteri besiyerleridir"], None, K26)
# ÇIKMIŞ — Arel Dönem II Kurul 1, S77 (DÖÇ-11). Cevap: D
F(26, "(zenginleştirilmiş kanlı agar) ve seleklif bsy.rine (Ör: Sistein-",
  "Aşağıdaki seçeneklerden hangisi, Corynebacterium diphtheriae kültüründe kullanılan nonselektif besiyeridir?",
  ["Tinsdale agar", "Sisteinli tellüritli kanlı agar (CTBA)", "Kolistin-nalidiksik agar (CNA)", "Zenginleştirilmiş kanlı agar", "Hiçbiri"],
  "**Kültür: Nazofarinks ve boğazdan alınan örnek nonselektif (zenginleştirilmiş kanlı agar) ve selektif bsy.rine (CTBA, Tinsdale, CNA) ekilir.**",
  ["Selektiftir", "Selektiftir", "Selektiftir", "Nonselektif besiyeri vardır"],
  None, K26, a="D", tag="fakulte", src="Arel Dönem II Kurul 1, S77 (DÖÇ-11)", shuf=False)

K27 = "3 SELEKTİF: CTBA-TİNSDALE-CNA|**CTBA**: tellürit üst SY + G(–) çomakları **inhibe**, **gri-siyah** koloni, **sisteinaz → kahverengi hale**, ömrü **uzun** ama bazı suşları inhibe eder · **Tinsdale**: izolasyon için **EN İYİ**, ömrü **kısa**, **at serumu** ister · **CNA**: yaygın, **pratik alternatif**"
F(27, "CTBA (sisteinli tellüritli kanlı agar): Tellürit, üst solunum yolu",
  "Slayta göre CTBA'daki tellüritin etkisi nedir?",
  ["Üst solunum yolu bakterilerinin çoğunu ve Gram negatif çomakları inhibe eder", "C. diphtheriae dahil bütün bakterilerin üremesini tamamen durdurur",
   "Yalnızca mantarların üremesini artırır", "Koloni etrafında beta hemoliz oluşturur", "Toksin üretimini artırır"],
  "**CTBA: Tellürit, üst solunum yolu bakterilerinin çoğunu ve Gram-negatif çomak üremesini inhibe eder.**",
  ["Tellüriti indirger, ürer", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "eder. C. diphtheriae tellüridi indirger, bsy.de karakteristik gri siyah",
  "Slayta göre C. diphtheriae CTBA'da nasıl bir renk oluşturur?",
  ["Gri siyah", "Pembe", "Sarı", "Yeşil metalik", "Beyaz mukoid"],
  "**C. diphtheriae tellüridi indirger, bsy.de karakteristik gri siyah renk oluşturur.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "renk oluşur. Bakterinin sisteinaz aktivitesi ile sistein parçalanır ve",
  "Slayta göre CTBA'da C. diphtheriae kolonisinin etrafında kahverengi hale oluşmasının nedeni nedir?",
  ["Sisteinaz aktivitesiyle sisteinin parçalanması", "Tellüritin oksitlenmesi", "Beta hemoliz", "Eskülin hidrolizi", "Pirazinamidaz aktivitesiyle tellüritin indirgenmesi"],
  "**Bakterinin sisteinaz aktivitesi ile sistein parçalanır ve koloni etrafında kahverengi bir hale oluşur.**",
  ["İndirgenir; siyah renk verir", "Listeria özelliğidir", "Listeria testidir", "C. diphtheriae'de eksiktir"], None, K27)
F(27, "uzundur ancak C. diphtheriae'nin bazı suşlarının üremesini inhibe",
  "Slayta göre CTBA'nın dezavantajı hangisidir?",
  ["C. diphtheriae'nin bazı suşlarının üremesini inhibe etmesi", "Kullanım ömrünün çok kısa olması", "At serumu eklenmesinin zorunlu olması",
   "Hiç selektif olmaması", "Yalnızca deri lezyonu örneklerinde kullanılabilmesi"],
  "**Kullanım ömrü uzundur ancak C. diphtheriae'nin bazı suşlarının üremesini inhibe eder.**",
  ["Ömrü uzundur; kısa olan Tinsdale", "Tinsdale özelliğidir", "Selektiftir", "Slaytta yoktur"], None, K27)
F(27, "Tinsdale bsy.: Klinik örnekten C.diphtheriae'nin izolasyonu için en",
  "Slayta göre klinik örnekten C. diphtheriae izolasyonu için en iyi besiyeri hangisidir?",
  ["Tinsdale besiyeri", "CNA", "CTBA", "Zenginleştirilmiş kanlı agar", "MacConkey agar"],
  "**Tinsdale bsy.: Klinik örnekten C.diphtheriae'nin izolasyonu için en iyi bsy.dir.**",
  ["Pratik alternatiftir", "Bazı suşları inhibe eder", "Nonselektiftir", "Slaytta yoktur"], None, K27)
F(27, "iyi bsy.dir. Ancak kullanım ömrü kısa ve at serumu ilave edilmeli.",
  "Slayta göre Tinsdale besiyerinin dezavantajları hangileridir?",
  ["Kullanım ömrünün kısa olması ve at serumu eklenmesi gerekmesi", "Bazı C. diphtheriae suşlarını inhibe etmesi", "Laboratuvarlarda yaygın olmaması nedeniyle pahalı olması",
   "Gram negatifleri inhibe edememesi", "Kahverengi hale oluşturamaması"],
  "**Tinsdale: ... Ancak kullanım ömrü kısa ve at serumu ilave edilmeli.**",
  ["CTBA dezavantajıdır", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "CNA (kolistin-nalidiksik agar): Laboratuvarlarda yaygın kullanılır,",
  "Slayta göre CNA'nın C. diphtheriae kültüründeki yeri nedir?",
  ["Yaygın kullanıldığı için pratik bir alternatiftir", "İzolasyon için en iyi besiyeridir", "Tellürit içerdiği için siyah koloni verir",
   "At serumu zorunludur", "Yalnızca toksin testinde kullanılır"],
  "**CNA (kolistin-nalidiksik agar): Laboratuvarlarda yaygın kullanılır, bu nedenle pratik alternatif bir bsy.dir.**",
  ["Tinsdale'dir", "CTBA'dır", "Tinsdale'dir", "Slaytta yoktur"], None, K27)
F(27, "Tinsdale bsy.: Klinik örnekten C.diphtheriae'nin izolasyonu için en",
  "Besiyeri – özellik eşleştirmesinden hangisi slayta göre yanlıştır?",
  ["Tinsdale – kullanım ömrü uzun", "CTBA – koloni etrafında kahverengi hale", "CTBA – gri siyah renk", "Tinsdale – izolasyon için en iyi", "CNA – pratik alternatif"],
  "**CTBA: ... Kullanım ömrü uzundur ... Tinsdale bsy.: ... en iyi bsy.dir. Ancak kullanım ömrü kısa ve at serumu ilave edilmeli.**",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"],
  "Tuzak: Ömrü UZUN = CTBA; KISA = Tinsdale.", K27)

K28 = "İDENTİFİKASYON: SİSTEİNAZ VAR, PİRAZİNAMİDAZ YOK|Hangi bsy. olursa olsun: **biyokimya ile identifikasyon + ekzotoksin doğrulama** · Ön identifikasyon: **sisteinaz (+), pirazinamidaz (–)** · Tür düzeyi: kapsamlı biyokimya veya **türe özgü gen / nükleik asit sekansı**"
F(28, "Kullanılan bsy.ne bakılmaksızın C. diphtheriae'yi düşündüren",
  "Slayta göre kullanılan besiyerine bakılmaksızın C. diphtheriae'yi düşündüren suşlara ne yapılır?",
  ["Biyokimyasal deneylerle identifiye edilir ve ekzotoksin varlığı doğrulanır", "Yalnızca Gram boyama ile kesin tanı konur",
   "Hiçbir ek test yapılmaz", "Yalnızca koloni rengine bakılarak, doğrulama yapılmadan rapor edilir", "Yalnızca Schick testi yapılır"],
  "**Kullanılan bsy.ne bakılmaksızın C. diphtheriae'yi düşündüren bütün suşlar biyokimyasal deneylerle identifiye edilir ve ekzotoksin varlığı doğrulanır.**",
  ["Mikroskopi güvenilir değildir", "Ters", "Slaytta yoktur", "Schick kişinin duyarlılığını gösterir"], None, K28)
F(28, "C. diphtheriae'nin ön identifikasyonu; sisteinaz varlığı ve",
  "Slayta göre C. diphtheriae'nin ön identifikasyonu hangi enzim reaksiyonlarına dayanır?",
  ["Sisteinaz varlığı ve pirazinamidaz eksikliği", "Sisteinaz eksikliği ve pirazinamidaz varlığı", "Katalaz ve oksidaz varlığı",
   "Üreaz ve koagülaz varlığı", "Eskülin hidrolizi ve CAMP testi"],
  "**C. diphtheriae'nin ön identifikasyonu; sisteinaz varlığı ve pirazinamidaz eksikliği temel alınarak yapılabilir (seri şekilde yapılabilen iki enzim reaksiyonu).**",
  ["Ters", "Slaytta yoktur", "Slaytta yoktur", "Listeria testleridir"],
  "Tuzak: Sisteinaz VAR, pirazinamidaz YOK.", K28)
F(28, "Tür düzeyinde identifikasyon; daha kapsamlı biyokimyasal",
  "Slayta göre C. diphtheriae'nin tür düzeyinde identifikasyonu için ne gerekir?",
  ["Kapsamlı biyokimyasal deneyler veya türe özgü gen/nükleik asit sekansı", "Yalnızca koloninin rengi, büyüklüğü ve görünümü yeterlidir", "Yalnızca Gram boyama",
   "Yalnızca hasta öyküsü", "Yalnızca Schick testi"],
  "**Tür düzeyinde identifikasyon; daha kapsamlı biyokimyasal deneyler veya türe özgü genlerin, nükleik asit sekansı gerekir.**",
  ["Yetersiz", "Mikroskopi güvenilir değildir", "Slaytta yoktur", "Kişinin duyarlılığını gösterir"], None, K28)

K29 = "LÖFFLER = %75 SERUM|Löffler: **%75 serum + %25 buyyon** · **Normal boğaz florasını inhibe** eder · **Gri-beyaz** koloni · **Potasyum tellüritli** bsy.: **gri-siyah** koloni"
F(29, "%75 serum ve %25 buyyon içerir.",
  "Slayta göre Löffler besiyerinin içeriği nedir?",
  ["%75 serum ve %25 buyyon", "%25 serum ve %75 buyyon", "%50 kan ve %50 agar", "%10 at serumu ve tellürit", "Yalnızca peptonlu su"],
  "**Löffler besiyeri (serumlu bsy.): %75 serum ve %25 buyyon içerir.**",
  ["Ters", "Slaytta yoktur", "Tinsdale/tellürit", "Slaytta yoktur"], None, K29)
F(29, "Normal boğaz florası bakteri üremesini inhibe eder.",
  "Slayta göre Löffler besiyerinin normal boğaz florasına etkisi nedir?",
  ["Normal boğaz florası bakterilerinin üremesini inhibe eder", "Normal boğaz florası bakterilerinin üremesini artırır", "Etkisi yoktur",
   "Yalnızca mantarları inhibe eder", "C. diphtheriae'yi inhibe eder"],
  "**Löffler besiyeri: Normal boğaz florası bakteri üremesini inhibe eder.**",
  ["Ters", "Etkilidir", "Slaytta yoktur", "C. diphtheriae iyi ürer"], None, K29)
F(29, "Gri- beyaz koloniler oluşturur.",
  "Slayta göre C. diphtheriae Löffler besiyerinde ve potasyum tellüritli besiyerinde sırasıyla hangi renk koloniler oluşturur?",
  ["Gri-beyaz; gri siyah", "Gri siyah; gri-beyaz", "Sarı; pembe", "Beyaz; yeşil", "Kahverengi; sarı"],
  "**Löffler besiyeri: Gri-beyaz koloniler oluşturur. Potasyum telluritli bsy.: Gri siyah koloniler.**",
  ["Ters", "Slaytta yoktur", "Slaytta yoktur", "Kahverengi hale CTBA'da sisteinazla"], None, K29)
F(29, "Potasyum telluritli bsy.",
  "Laboratuvara gelen boğaz örneğinden üreyen kolonilerin potasyum tellüritli besiyerinde gri siyah renkte olduğu görülüyor. Slayta göre bu bulgu hangi bakteriyi düşündürür?",
  ["Corynebacterium diphtheriae", "Listeria monocytogenes", "Gardnerella vaginalis", "Erysipelothrix spp.", "Lactobacillus spp."],
  "**Potasyum telluritli bsy.: Gri siyah koloniler** (C. diphtheriae: Laboratuvar Tanısı).",
  ["Slaytta tellürit özelliği yoktur", "Slaytta tellürit özelliği yoktur", "Slaytta tellürit özelliği yoktur", "Slaytta yoktur"], None, K29)
