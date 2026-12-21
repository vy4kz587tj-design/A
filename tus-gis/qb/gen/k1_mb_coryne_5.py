# Slayt 59-65: Gardnerella, Erysipelothrix, Arcanobacterium + pekiştirme
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]
for _f in ("qb/gen/k1_mb_coryne_2.py", "qb/gen/k1_mb_coryne_3.py", "qb/gen/k1_mb_coryne_4.py"):
    for _l in open(_f, encoding="utf-8"):
        if _l.startswith("K") and " = " in _l and _l.rstrip().endswith('"'): exec(_l)

K59 = "GARDNERELLA: DUVAR G(+), CO₂ İSTER|**Hücre duvarı Gram pozitif**, **sporsuz**, **CO₂'den zengin** ortamda üreyen **basil** · Sağlıklı kadınların **%20-40** vajen florasında · En önemli hastalık **bakteriyel vajinoz** · Diğer flora elemanlarıyla **sinerjik** etki → **kötü kokulu akıntı** · Patogenez: **laktobasil (H₂O₂ + laktik asit) azalır** → **pH artar** → flora bakterileri **kontrolsüz çoğalır**"
F(59, " Hücre duvar yapısı Gram-pozitif, sporsuz, CO2’den zengin",
  "Slayta göre Gardnerella vaginalis'in temel özellikleri hangileridir?",
  ["Hücre duvarı Gram pozitif, sporsuz, CO₂'den zengin ortamda üreyen basil", "Gram negatif, sporlu, zorunlu aerop kok",
   "Aside dirençli, hareketli çomak", "Gram pozitif, sporlu, beta hemoliz yapan kok şeklinde bakteri", "Gram negatif, kapsüllü diplokok"],
  "**Hücre duvar yapısı Gram-pozitif, sporsuz, CO2'den zengin ortamda üreyebilen basildir.**",
  ["Sporsuz ve G(+) duvarlıdır", "Slaytta yoktur", "Sporsuzdur", "Basildir"], None, K59)
F(59, " Sağlıklı kadınların %20-40'ının vajen florasında bulunur.",
  "Slayta göre Gardnerella vaginalis sağlıklı kadınların yüzde kaçının vajen florasında bulunur?",
  ["%20-40", "%1-5", "%50-70", "%80-90", "%100"],
  "**Sağlıklı kadınların %20-40'ının vajen florasında bulunur.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K59)
F(59, " Oluşturduğu en önemli hastalık, bakteriyel vajinoz",
  "Slayta göre Gardnerella vaginalis'in oluşturduğu en önemli hastalık hangisidir?",
  ["Bakteriyel vajinoz", "Eritrazma", "Erizipeloid", "Granülomatozis infantiseptika", "Farenjit"],
  "**Oluşturduğu en önemli hastalık, bakteriyel vajinoz.**",
  ["C. minutissimum", "Erysipelothrix", "Listeria", "Arcanobacterium"], None, K59)
F(59, "kötü kokulu vaginal akıntıyla karakterizedir.",
  "Slayta göre bakteriyel vajinozdaki kötü kokulu vajinal akıntı nasıl oluşur?",
  ["Diğer vajen flora elemanları ile sinerjik etkiyle", "Tek başına Gardnerella'nın ürettiği toksin ile", "Laktobasillerin aşırı çoğalmasıyla",
   "Vajen pH'ının düşmesiyle", "Mantar enfeksiyonuyla"],
  "**Diğer vajen flora elemanları ile birlikte sinerjik etki ile oluşan kötü kokulu vaginal akıntıyla karakterizedir.**",
  ["Sinerjiktir", "Laktobasiller azalır", "pH artar", "Slaytta yoktur"], None, K59)
F(59, " Çok eşliliğe bağlı olarak laktobasillerin (H2O2 ve laktik asit",
  "Slayta göre bakteriyel vajinoz patogenezinde azalan flora elemanı hangisidir?",
  ["Laktobasiller", "Gardnerella", "Anaerop bakteriler", "Difteroid basiller", "Mantarlar"],
  "**Çok eşliliğe bağlı olarak laktobasillerin (H2O2 ve laktik asit üreten) vajen florasında azalması...**",
  ["Kontrolsüz çoğalır", "Kontrolsüz çoğalır", "Slaytta yoktur", "Slaytta yoktur"], None, K59)
F(59, "üreten) vajen florasında azalması sonucu vajen pH artışı ve flora",
  "Slayta göre laktobasillerin ürettiği maddeler hangileridir?",
  ["H₂O₂ ve laktik asit", "Amonyak ve üreaz", "Listeriolizin O ve fosfolipaz C", "Mikolik asit ve arabinogalaktan", "Siderofor ve transferrin"],
  "**...laktobasillerin (H2O2 ve laktik asit üreten) vajen florasında azalması...**",
  ["C. urealyticum ile ilgilidir", "Listeria hemolizinleridir", "Korine duvar yapısıdır", "Listeria demir eldesidir"], None, K59)
F(59, "bakterilerinin kontrolsüz çoğalması.",
  "Slayta göre laktobasillerin azalmasının sonucu nedir?",
  ["Vajen pH artışı ve flora bakterilerinin kontrolsüz çoğalması", "Vajen pH düşüşü ve flora bakterilerinin baskılanması", "Mantar üremesinin durması",
   "Akıntının tamamen kesilmesi", "Clue cell kaybolması"],
  "**...vajen florasında azalması sonucu vajen pH artışı ve flora bakterilerinin kontrolsüz çoğalması.**",
  ["Ters", "Slaytta yoktur", "Ters", "Clue cell görülür"], None, K59)

K60 = "VAJİNOZ: GRİ-BEYAZ, ÇOK KÖTÜ KOKULU|Tipik belirti: **perivajinal kaşıntı, dizüri, vajinal akıntı** · Akıntı diğer vajinitlerden **farklı olarak çok kötü kokulu ve gri beyaz**"
F(60, " Perivajinal kaşıntı, dizüri ve vajinal akıntı tipik belirtidir.",
  "Slayta göre Gardnerella enfeksiyonunun tipik belirtileri hangileridir?",
  ["Perivajinal kaşıntı, dizüri ve vajinal akıntı", "Ateş, sırt ağrısı ve artralji", "Ses kısıklığı ve sert öksürük",
   "Parmakta ağrılı, kaşıntılı, morumsu lezyon", "Kıvrımlarda kahverengi yama"],
  "**Perivajinal kaşıntı, dizüri ve vajinal akıntı tipik belirtidir.**",
  ["Listeria bakteriyemisi", "Larinks difterisi", "Erizipeloid", "Eritrazma"], None, K60)
F(60, " Akıntı diğer vajinitlerden farklı olarak çok kötü kokulu ve gri",
  "Slayta göre Gardnerella'ya bağlı akıntı diğer vajinitlerden hangi özelliğiyle ayrılır?",
  ["Çok kötü kokulu ve gri beyaz olmasıyla", "Berrak ve kokusuz olmasıyla", "Kanlı ve pürülan olmasıyla",
   "Köpüklü ve yeşil olmasıyla", "Peynirimsi kıvamda ve beyaz renkte olmasıyla"],
  "**Akıntı diğer vajinitlerden farklı olarak çok kötü kokulu ve gri beyaz renktedir.**",
  ["Ters", "Burun difterisi akıntısıdır", "Slaytta yoktur", "Slaytta yoktur"], None, K60)

K61 = "CLUE CELL + BALIK KOKUSU|**Clue cell (ipucu hücreleri)**: vajinal akıntının **Gram boyanmasıyla** epitel hücreleri **üzerinde/çevresinde** Gram pozitif **çomakların yoğun birikimi** · **Amin oluşum testi**: akıntı **%10 KOH** ile karıştırılınca **balık kokusu**"
F(61, " Clue cell (ipucu hücreleri)",
  "Slayta göre clue cell (ipucu hücresi) nedir?",
  ["Epitel hücreleri üzerinde/çevresinde Gram pozitif çomakların yoğun birikimi", "Metakromatik granül içeren basil",
   "Nötrofil, fibrin ve nekrotik doku içeren yapışkan membran", "Filopod oluşturmuş epitel hücresi", "Çoklu apse içeren granülom"],
  "**Clue cell (ipucu hücreleri): Vajinal akıntının Gram boyanmasıyla epitel hc.leri üzerinde/çevresinde Gram pozitif çomakların yoğun birikimi.**",
  ["Babes-Ernst granülüdür", "Psödomembrandır", "Listeria patogenezidir", "Granülomatozis infantiseptikadır"], None, K61)
F(61, " Amin oluşum testi: Vajinal",
  "Slayta göre amin oluşum testi nasıl yapılır?",
  ["Vajinal akıntı %10'luk KOH ile karıştırılır", "Vajinal akıntı tellüritli besiyerine ekilir", "Akıntıya antitoksin emdirilmiş kağıt konur",
   "Akıntı kobay konjunktivasına damlatılır", "Akıntı +4°C'de 1-2 gün bekletilir"],
  "**Amin oluşum testi: Vajinal akıntı %10'luk KOH ile karıştırıldığında balık kokusu oluşur.**",
  ["Kültürdür", "Elek testidir", "Anton testidir", "Listeria soğuk zenginleştirmesidir"], None, K61)
F(61, "akıntı %10’luk KOH ile",
  "Slayta göre amin oluşum testinde hangi madde kullanılır?",
  ["%10'luk KOH", "%20 at serumu", "%0,3 formalin", "%75 serum", "%5 CO₂"],
  "**Vajinal akıntı %10'luk KOH ile karıştırıldığında balık kokusu oluşur.**",
  ["Elek testi jelozudur", "Toksoit yapımındadır", "Löffler bsy.dir", "Erysipelothrix inkübasyon ortamıdır"], None, K61)
F(61, "karıştırıldığında balık kokusu",
  "Slayta göre amin oluşum testi pozitif olduğunda ne saptanır?",
  ["Balık kokusu", "Gri-siyah renk", "Kahverengi hale", "Presipitasyon bandı", "Keratokonjunktivit"],
  "**...karıştırıldığında balık kokusu oluşur.**",
  ["Tellüritli bsy.", "CTBA'da sisteinazla", "Elek testinde", "Anton testinde"], None, K61)
F(61, "boyanmasıyla epitel hc.leri",
  "Kötü kokulu, gri-beyaz vajinal akıntısı olan bir hastanın akıntısının Gram boyamasında epitel hücrelerinin üzerinde yoğun çomak birikimi görülüyor ve akıntı KOH ile karıştırıldığında balık kokusu oluşuyor. Slaytlara göre en olası etken hangisidir?",
  ["Gardnerella vaginalis", "Listeria monocytogenes", "Corynebacterium diphtheriae", "Erysipelothrix rhusiopathiae", "Corynebacterium minutissimum"],
  "**Clue cell ... epitel hc.leri üzerinde/çevresinde Gram pozitif çomakların yoğun birikimi. Amin oluşum testi: ... balık kokusu oluşur.**",
  ["Bakteriyemi ve menenjit yapar", "Boğaz difterisi yapar", "Erizipeloid yapar", "Eritrazma yapar"], None, K61)

K62 = "ERYSIPELOTHRIX = ERİZİPELOİD, ARCANOBACTERIUM = FARENJİT|**Erysipelothrix**: insanda **en sık erizipeloid**, ayrıca **diffüz deri enfeksiyonları** ve **septisemik form** · **Arcanobacterium**: **en sık farenjit**"
F(62, "İnsanda en sık erizipeloid yapar.",
  "Slayta göre Erysipelothrix insanda en sık hangi tabloyu yapar?",
  ["Erizipeloid", "Farenjit", "Menenjit", "Bakteriyel vajinoz", "Eritrazma"],
  "**Erysipelothrix: İnsanda en sık erizipeloid yapar.**",
  ["Arcanobacterium", "Listeria", "Gardnerella", "C. minutissimum"], None, K62)
F(62, "En sık farenjit",
  "Slayta göre Arcanobacterium en sık hangi tabloyu yapar?",
  ["Farenjit", "Erizipeloid", "Septisemi", "Vajinoz", "Böbrek taşı"],
  "**Arcanobacterium: En sık farenjit.**",
  ["Erysipelothrix", "Slaytta yoktur", "Gardnerella", "C. urealyticum"], None, K62)
F(62, "Septisemik form",
  "Slayta göre Erysipelothrix'in yaptığı tablolar arasında hangisi yoktur?",
  ["Farenjit", "Erizipeloid", "Diffüz deri enfeksiyonları", "Septisemik form", "İnsanda en sık erizipeloid"],
  "**Erysipelothrix: İnsanda en sık erizipeloid yapar. Diffüz deri enfeksiyonları, Septisemik form.** Farenjit Arcanobacterium'a aittir.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K62)

K63 = "ERYSIPELOTHRIX: DOMUZ VE HİNDİ|**Uzun filamanlar** oluşturabilen, **ince, pleomorfik G(+) basil** · Dünya çapında **kara ve deniz hayvanlarında** · Kolonizasyon özellikle **domuz ve hindilerde** yüksek · **Domuzlarda erizipel** · İnsanda hastalık **daha az sıklıkta**"
F(63, " Uzun filamanlar oluşturabilen, ince, pleomorfik, Gram-pozitif",
  "Slayta göre Erysipelothrix'in morfolojisi nasıldır?",
  ["Uzun filamanlar oluşturabilen, ince, pleomorfik Gram pozitif basil", "Kalın, kapsüllü ve spor oluşturan Gram pozitif çomak",
   "Gram negatif kokobasil", "Aside dirençli basil", "Gram pozitif diplokok"],
  "**Uzun filamanlar oluşturabilen, ince, pleomorfik, Gram-pozitif basiller.**",
  ["Slaytta yoktur", "G(+) basildir", "Slaytta yoktur", "Basildir"], None, K63)
F(63, " Dünya çapında kara ve deniz hayvanlarında yayılım gösterir.",
  "Slayta göre Erysipelothrix hangi canlılarda yayılım gösterir?",
  ["Kara ve deniz hayvanlarında", "Yalnızca insanlarda", "Yalnızca çürüyen bitkilerde", "Yalnızca kuşlarda", "Yalnızca balıklarda"],
  "**Dünya çapında kara ve deniz hayvanlarında yayılım gösterir.**",
  ["C. diphtheriae rezervuarıdır", "Listeria saprofitidir", "Slaytta yoktur", "Kara hayvanlarında da"], None, K63)
F(63, "Kolonizasyon özellikle domuz ve hindilerde yüksek",
  "Slayta göre Erysipelothrix kolonizasyonu özellikle hangi hayvanlarda yüksektir?",
  ["Domuz ve hindi", "Koyun ve keçi", "Kedi ve köpek", "Tavşan ve kobay", "At ve sığır"],
  "**Kolonizasyon özellikle domuz ve hindilerde yüksek.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Anton testinde kullanılır", "Elek testinde at serumu kullanılır"], None, K63)
F(63, " Domuzlarda erizipele neden olur.",
  "Slayta göre Erysipelothrix domuzlarda hangi hastalığa neden olur?",
  ["Erizipel", "Erizipeloid", "Listeryoz", "Difteri", "Eritrazma"],
  "**Domuzlarda erizipele neden olur.** İnsanda en sık erizipeloid yapar.",
  ["İnsandaki tablodur", "Slaytta yoktur", "Slaytta yoktur", "C. minutissimum"], None, K63)
F(63, " İnsanlardaki hastalık daha az sıklıkta görülür.",
  "Slayta göre Erysipelothrix enfeksiyonu insanlarda hangi sıklıktadır?",
  ["Daha az sıklıkta görülür", "Hayvanlardan daha sık görülür", "Eşit sıklıkta görülür", "Hiç görülmez", "Salgınlar yapar"],
  "**İnsanlardaki hastalık daha az sıklıkta görülür.**",
  ["Ters", "Daha azdır", "Görülür", "Slaytta yoktur"], None, K63)

K64 = "ERİZİPELOİD: PARMAKTA MORUMSU, SÜPÜRASYON YOK|**Ağrılı ve kaşıntılı** deri lezyonu, en sık **parmaklar ve eller**, **kabarık kenarlı, morumsu** · **Süpürasyon YOK** (streptokokkal erizipelden **farklı**) · İyileşme **kendiliğinden** olabilir"
F(64, " Ağrılı ve kaşıntılı deri lezyonu en sık",
  "Slayta göre erizipeloid lezyonu en sık nerede görülür?",
  ["Parmaklar ve eller", "Ayak tabanı", "Saçlı deri", "Kasık ve koltuk altı", "Yüz ve boyun"],
  "**Ağrılı ve kaşıntılı deri lezyonu en sık parmaklar ve ellerde, ve kabarık kenarlı, morumsu olarak görülür.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Eritrazma bölgeleridir", "Slaytta yoktur"], None, K64)
F(64, "parmaklar ve ellerde, ve kabarık kenarlı,",
  "Slayta göre erizipeloid lezyonunun görünümü nasıldır?",
  ["Kabarık kenarlı, morumsu", "Düz, gri, sıkı yapışık", "Kırmızımsı-kahve yama tarzı", "İçi sıvı dolu veziküler", "Siyah nekrotik"],
  "**...kabarık kenarlı, morumsu olarak görülür.**",
  ["Difteri psödomembranı", "Eritrazma", "Slaytta yoktur", "Slaytta yoktur"], None, K64)
F(64, " Süpürasyon yok. (streptokokkal",
  "Slayta göre erizipeloidi streptokokkal erizipelden ayıran özellik hangisidir?",
  ["Süpürasyon olmaması", "Ağrılı olması", "Kaşıntılı olması", "Ellerde görülmesi", "Morumsu olması"],
  "**Süpürasyon yok. (streptokokkal erizipelden farklı).**",
  ["İkisinde de ağrı olur; ayırt edici değildir", "Ayırt edici olarak süpürasyon verilmiştir", "Ayırt edici olarak süpürasyon verilmiştir", "Ayırt edici olarak süpürasyon verilmiştir"], None, K64)
F(64, " İyileşme kendiliğinden olabileceği gibi",
  "Slayta göre erizipeloid lezyonunun iyileşmesi için hangisi doğrudur?",
  ["Kendiliğinden olabilir", "Mutlaka cerrahi gerekir", "Hiçbir zaman iyileşmez", "Yalnızca aşı ile iyileşir", "Trakeostomi gerektirir"],
  "**İyileşme kendiliğinden olabileceği gibi...**",
  ["Slaytta yoktur", "İyileşir", "Slaytta yoktur", "Difteri komplikasyonuyla ilgilidir"], None, K64)
F(64, "morumsu olarak görülür.",
  "Domuz çiftliğinde çalışan bir kişide parmakta ağrılı, kaşıntılı, kabarık kenarlı morumsu bir lezyon var ve süpürasyon görülmüyor. Slaytlara göre en olası etken hangisidir?",
  ["Erysipelothrix", "Listeria monocytogenes", "Corynebacterium diphtheriae", "Gardnerella vaginalis", "Arcanobacterium"],
  "**Erysipelothrix: Kolonizasyon özellikle domuz ve hindilerde yüksek. Ağrılı ve kaşıntılı deri lezyonu en sık parmaklar ve ellerde, kabarık kenarlı, morumsu. Süpürasyon yok.**",
  ["Bakteriyemi ve menenjit yapar", "Boğazda gri membran yapar", "Vajinoz yapar", "En sık farenjit yapar"], None, K64)

K65 = "ERYSIPELOTHRIX LABORATUVARI: KAN KÜLTÜRÜ NEGATİF|Numunenin **Gram boyaması genellikle negatif** · **Karakteristik lezyon + ince G(+) basil + klinik öykü** tanı koydurabilir · **Birçok konvansiyonel bsy.de** ürer · **%5-10 CO₂**, **3 gün veya daha fazla** inkübasyon · **Kan kültürleri negatif**"
F(65, " Numunenin Gram boyama sonucu genellikle negatiftir.",
  "Slayta göre Erysipelothrix'te numunenin Gram boyama sonucu nasıldır?",
  ["Genellikle negatiftir", "Her zaman pozitiftir", "Her zaman clue cell gösterir", "Metakromatik granül gösterir", "Aside dirençli basil gösterir"],
  "**Numunenin Gram boyama sonucu genellikle negatiftir.**",
  ["Genellikle negatiftir", "Gardnerella bulgusudur", "C. diphtheriae bulgusudur", "Slaytta yoktur"], None, K65)
F(65, " %5-10 CO2’li ortamda 3 gün veya daha fazla inkübe edilir.",
  "Slayta göre Erysipelothrix hangi koşullarda inkübe edilir?",
  ["%5-10 CO₂'li ortamda 3 gün veya daha fazla", "Anaerop ortamda yalnızca 24 saat süreyle", "37°C'de 18 saat", "+4°C'de 1-2 gün", "Oda ısısında 1 ay"],
  "**%5-10 CO2'li ortamda 3 gün veya daha fazla inkübe edilir.**",
  ["Slaytta yoktur", "Elek testi okuma saatidir", "Listeria soğuk zenginleştirmesidir", "Toksoit yapım süresidir"], None, K65)
F(65, " Kan kültürleri negatif.",
  "Slayta göre Erysipelothrix'te kan kültürleri nasıldır?",
  ["Negatif", "Her zaman pozitif", "Yalnızca 24 saatte pozitif", "Yalnızca CO₂'siz ortamda pozitif", "Slaytta verilmemiştir"],
  "**Kan kültürleri negatif.**",
  ["Negatiftir", "Negatiftir", "Negatiftir", "Verilmiştir"], None, K65)
F(65, " Birçok konvansiyonel besiyerinde ürer.",
  "Slayta göre Erysipelothrix hangi besiyerlerinde ürer?",
  ["Birçok konvansiyonel besiyerinde", "Yalnızca Tinsdale besiyerinde", "Yalnızca CTBA'da", "Yalnızca Löffler besiyerinde", "Hiçbir besiyerinde üremez"],
  "**Birçok konvansiyonel besiyerinde ürer.**",
  ["C. diphtheriae bsy.dir", "C. diphtheriae bsy.dir", "C. diphtheriae bsy.dir", "Ürer"], None, K65)
F(65, " Karakteristik deri lezyonu ile ilişkili ince Gram-pozitif basiller ve",
  "Slayta göre Erysipelothrix tanısında neler tanı koydurucu olabilir?",
  ["Karakteristik deri lezyonu, ince Gram pozitif basiller ve klinik öykü", "Yalnızca kan kültürü", "Yalnızca alerjik Schick testinin sonucu tanı koydurur",
   "Yalnızca Anton testi", "Yalnızca amin testi"],
  "**Karakteristik deri lezyonu ile ilişkili ince Gram-pozitif basiller ve klinik öykü tanı koydurucu olabilir.**",
  ["Kan kültürleri negatiftir", "Difteri testidir", "Listeria testidir", "Gardnerella testidir"], None, K65)

# --- PEKİŞTİRME ---
F(44, " Gram-pozitif çomak",
  "Aşağıdaki bakterilerden hangisi slaytlarda aerop sporsuz Gram pozitif çomaklar başlığı altında işlenmemiştir?",
  ["Bacillus anthracis", "Corynebacterium diphtheriae", "Listeria monocytogenes", "Gardnerella vaginalis", "Erysipelothrix"],
  "**Aerop Sporsuz Gram Pozitif Çomaklar: Corynebacterium diphtheriae, Listeria monocytogenes, Gardnerella vaginalis, Erysipelothrix.** B. anthracis sporludur.",
  ["İşlenmiştir", "İşlenmiştir", "İşlenmiştir", "İşlenmiştir"], None, K62)
F(53, " Yetişkinlerde bakteriyemi en sık görülen klinik tablodur ve",
  "Bakteri – insanda en sık görülen tablo eşleştirmesinden hangisi slaytlara göre yanlıştır?",
  ["Erysipelothrix – farenjit", "L. monocytogenes (yetişkin) – bakteriyemi", "Erysipelothrix – erizipeloid",
   "Arcanobacterium – farenjit", "Gardnerella – bakteriyel vajinoz"],
  "**Erysipelothrix: İnsanda en sık erizipeloid yapar. Arcanobacterium: En sık farenjit.**",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K62)
F(61, " Amin oluşum testi: Vajinal",
  "Test – kullanıldığı bakteri eşleştirmesinden hangisi slaytlara göre yanlıştır?",
  ["Amin oluşum testi – Listeria monocytogenes", "Anton testi – Listeria monocytogenes", "Elek testi – C. diphtheriae",
   "Schick testi – difteri duyarlılığı", "Clue cell – Gardnerella vaginalis"],
  "**Amin oluşum testi ve clue cell Gardnerella; Anton testi Listeria; Elek ve Schick difteri ile ilgilidir.**",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K61)
F(44, " Oda ısında hareketli (22oC-28oC)",
  "Aşağıdaki öncüllerden hangileri slayta göre L. monocytogenes için doğrudur?\n1. Oda ısısında hareketlidir.\n2. Katalaz pozitiftir.\n3. Eskülin hidrolizi pozitiftir.\n4. 37°C'de hareketlidir.",
  R4, "**Oda ısında hareketli (22oC-28oC), 37oC'de hareketsiz, katalaz pozitif, eskülin hidrolizi pozitif.**",
  ["4. öncül yanlış: 37°C'de hareketsizdir", "4. öncül yanlış", "2 ve 3 de doğrudur", "4. öncül yanlış"],
  None, K44, a="B", shuf=False)
F(45, " Adezinler, İnternalin A ve B, Act A",
  "Aşağıdaki öncüllerden hangileri slayta göre L. monocytogenes'in yüzey proteinlerindendir?\n1. İnternalin A\n2. İnternalin B\n3. Act A\n4. Listeriolizin O",
  R4, "**Yüzey proteinleri: Adezinler, İnternalin A ve B, Act A. Hemolizinler: Listeriolizin O, fosfolipaz C.**",
  ["4. öncül hemolizindir", "4. öncül hemolizindir", "2 ve 3 de yüzey proteinidir", "4. öncül hemolizindir"],
  None, K45, a="B", shuf=False)
F(26, "Boya: Gram, metilen mavisi ve Neisser boyanır.",
  "Aşağıdaki öncüllerden hangileri slayta göre C. diphtheriae tanısında kullanılan boyalardandır?\n1. Gram\n2. Metilen mavisi\n3. Neisser",
  R3, "**Boya: Gram, metilen mavisi ve Neisser boyanır.**",
  ["2 ve 3 de kullanılır", "3 de kullanılır", "2 de kullanılır", "1 de kullanılır"],
  None, K31, a="E", shuf=False)
F(22, "boğulma en önemli komplikasyondur.",
  "Aşağıdaki öncüllerden hangileri slayta göre difteri komplikasyonlarındandır?\n1. Myokardit\n2. Yumuşak damak paralizisi\n3. Okülomotor paralizi\n4. Eritrazma",
  R4, "**Difterinin Komplikasyonları: Myokardit, Yumuşak damak paralizisi, Okülomotor paralizi, İnterkostal kasların paralizi, Demiyelinasyon.** Eritrazma C. minutissimum'a aittir.",
  ["4. öncül C. minutissimum'a aittir", "4. öncül yanlış", "2 ve 3 de doğrudur", "4. öncül yanlış"],
  None, K22, a="B", shuf=False)
F(51, " Az pişmiş et",
  "Buzdolabında uzun süre saklanan peyniri tüketen 28 haftalık gebede ateş, kas ve sırt ağrısı gelişiyor. Slaytlara göre bu tablo için hangisi yanlıştır?",
  ["Etken gebelerde enfeksiyon riskini 17 kat azaltır", "Etken kontamine süt-peynirle bulaşabilir", "Tablo genellikle bakteriyemi şeklinde seyreder",
   "Enfeksiyon abortusla sonuçlanabilir", "Etken transplasental olarak bebeğe geçebilir"],
  "**Hamilelerde Listeria enfeksiyon riski 17 kat artar** (azalmaz).",
  ["Doğru", "Doğru", "Doğru", "Doğru"], None, K52)
F(34, " En önemli bulgu; böbrek üstü bezinde şişlik ve kızarıklık.",
  "Aşağıdaki öncüllerden hangileri slayta göre in vivo toksijenite deneyinde saptanan bulgulardandır?\n1. Şırınga yerinde ödemli infiltrasyon\n2. Yakın lenf bezlerinde büyüme\n3. İç organlarda hiperemi\n4. Böbrek üstü bezinde şişlik ve kızarıklık",
  R4, "**Şırınga yerinde ödemli infiltrasyon, yakın lenf bezlerinde büyüme, iç organlarda hiperemi, vücut boşluklarında transüda ... En önemli bulgu; böbrek üstü bezinde şişlik ve kızarıklık.**",
  ["Hepsi doğrudur", "4 de doğrudur", "2 de doğrudur", "1 de doğrudur"],
  None, K34, a="E", shuf=False)
F(29, "%75 serum ve %25 buyyon içerir.",
  "Besiyeri – içerik/özellik eşleştirmesinden hangisi slaytlara göre yanlıştır?",
  ["Löffler – %20 at serumlu jeloz", "Löffler – %75 serum ve %25 buyyon", "Elek testi – %20 at serumlu jeloz",
   "CTBA – sistein ve tellürit", "Potasyum tellüritli besiyeri – gri siyah koloni"],
  "**Löffler besiyeri: %75 serum ve %25 buyyon içerir.** %20 at serumlu jeloz Elek testinde kullanılır.",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K29)
F(59, " Hücre duvar yapısı Gram-pozitif, sporsuz, CO2’den zengin",
  "Aşağıdaki öncüllerden hangileri slayta göre Gardnerella vaginalis için doğrudur?\n1. Hücre duvarı Gram pozitiftir.\n2. Sporsuzdur.\n3. CO₂'den zengin ortamda üreyebilir.",
  R3, "**Hücre duvar yapısı Gram-pozitif, sporsuz, CO2'den zengin ortamda üreyebilen basildir.**",
  ["2 ve 3 de doğrudur", "3 de doğrudur", "2 de doğrudur", "1 de doğrudur"],
  None, K59, a="E", shuf=False)
