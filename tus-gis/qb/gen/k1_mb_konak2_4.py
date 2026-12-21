# Konak-Parazit II ek: slayt 42 (GİS pH), 44 (sızdıran bağırsak) + savunma pekiştirme
K42 = "GİS pH HARİTASI: 7 → 1-4 → 5-5.5 → 5.5-7.5|**Ağız pH 7** (nötr, aerob + anaerob mikronişler) · **Mide pH 1–4** (asidik, aerob/mikroaerofil, pO₂ 77) · **İnce bağırsak pH 5–5.5** (fakültatif anaerob, pO₂ 33) · **Kolon pH 5.5–7.5** (anaerob, pO₂ <33) · **Rektum** pO₂ **<1 mmHg**. Aşağı indikçe **O₂ düşer, anaerob artar**."
T42 = "GİS’in farklı bölümlerinde pH aralıkları"
F(42, T42, "Slayttaki şemaya göre GİS'in en asidik bölümü ve pH aralığı hangisidir?",
  ["Mide, pH 1–4", "Ağız boşluğu, pH 7", "İnce bağırsak, pH 5–5.5", "Kolon, pH 5.5–7.5", "Rektum, pH 5.5–7.5"],
  "**Şema – Stomach: pH 1–4 (acidic), Aerobic, microaerophilic, pO₂ 77 mm Hg.**",
  ["Nötrdür", "Bazikleşmeye başlar", "Bazikleşmeye başlar", "Bazikleşmeye başlar"], None, K42)
F(42, T42, "Slayttaki şemaya göre ağız boşluğunun pH değeri ve oksijen özelliği hangisidir?",
  ["pH 7 (nötr); aerobik (ve anaerobik mikronişler)", "pH 1–4 (asidik); aerobik, mikroaerofilik, pO₂ 77 mmHg", "pH 5–5.5 (bazikleşen); fakültatif anaerobik",
   "pH 5.5–7.5; anaerobik", "pH 5.5–7.5; pO₂ <1 mmHg"],
  "**Şema – Oral cavity: pH 7 (neutral), Aerobic (and anaerobic microniches).**",
  ["Mide", "İnce bağırsak", "Kolon", "Rektum"], None, K42)
F(42, T42, "Slayttaki şemaya göre GİS'te oksijen basıncının (pO₂) en düşük olduğu bölüm hangisidir?",
  ["Rektum", "Mide", "İnce bağırsak", "Ağız boşluğu", "Transvers kolon"],
  "**Şema – Rectum: pH 5.5–7.5 (becoming basic), Anaerobic, pO₂ <1 mm Hg.**",
  ["pO₂ 77 mmHg", "pO₂ 33 mmHg", "Aerobiktir", "pO₂ <33 mmHg; rektumdan yüksektir"], None, K42)
F(42, T42, "Slayttaki şemaya göre ince bağırsağın (duodenum, jejunum, ileum) özelliği hangisidir?",
  ["pH 5–5.5, fakültatif anaerobik, pO₂ 33 mmHg", "pH 1–4, mikroaerofilik, pO₂ 77 mmHg", "pH 7, aerobik",
   "pH 5.5–7.5, anaerobik, pO₂ <1 mmHg", "pH 5.5–7.5, anaerobik, pO₂ <33 mmHg"],
  "**Şema – Small intestine: pH 5–5.5 (becoming basic), Facultatively anaerobic, pO₂ 33 mm Hg.**",
  ["Mide", "Ağız", "Rektum", "Kolon"], None, K42)
F(42, T42, "Slayttaki şemaya göre midenin oksijen özelliği hangisidir?",
  ["Aerobik, mikroaerofilik", "Kesin anaerobik", "Fakültatif anaerobik", "Anaerobik, pO₂ <1 mmHg", "Anaerobik, pO₂ <33 mmHg"],
  "**Şema – Stomach: pH 1–4 (acidic), Aerobic, microaerophilic, pO₂ 77 mm Hg.**",
  ["Slaytta verilmemiştir", "İnce bağırsak", "Rektum", "Kolon"], None, K42)
F(42, T42, "GİS bölümleri ile ilgili;\nI. Midenin pH'sı 1–4 arasındadır.\nII. Kolon anaerobiktir.\nIII. Ağızdan rektuma doğru pO₂ artar.\nifadelerinden hangileri slayttaki şemaya göre doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Stomach pH 1–4, pO₂ 77 → Small intestine pO₂ 33 → Colon anaerobic, pO₂ <33 → Rectum pO₂ <1 mm Hg.** pO₂ azalır; III yanlıştır.",
  ["II de doğrudur", "III yanlıştır (pO₂ azalır)", "III yanlıştır; II doğrudur", "III yanlıştır"], None, K42, a="B", shuf=False)

K44 = "SAĞLAM vs SIZDIRAN BAĞIRSAK|**Sağlıklı**: normal geçirgenlik, **sağlam bariyer** → **homeostaz** · **Sızdıran**: **artmış geçirgenlik**, **hasarlı bariyer** → istenmeyen geçiş (patojen, gluten, kazein) → **enflamasyon**: içerik translokasyonu, besin duyarlılığı, **otoimmünite**. Katmanlar: içerik → **mukus** → **epitel** → **lamina propria**."
T44 = "Sağlıklı ve sızdıran bağırsak şematik görünümleri"
F(44, T44, "Slayttaki şemaya göre sızdıran bağırsağın (leaky gut) özelliği hangisidir?",
  ["Artmış bağırsak geçirgenliği ve hasarlı bariyer", "Normal bağırsak geçirgenliği ve sağlam bağırsak bariyeri", "Azalmış bağırsak geçirgenliği ve kalın mukus tabakası",
   "Homeostaz ve sağlam epitel", "Mukus tabakasının artması"],
  "**Şema – Leaky gut: Increased intestinal permeability, Damaged intestinal barrier.**",
  ["Sağlıklı bağırsaktır", "Slaytta verilmemiştir", "Sağlıklı bağırsaktır", "Slaytta verilmemiştir"], None, K44)
F(44, T44, "Slayttaki şemaya göre sağlıklı bağırsakta sonuç hangisidir?",
  ["Homeostaz", "Enflamasyon", "Otoimmünite", "Bağırsak içeriğinin translokasyonu", "Besin duyarlılığı"],
  "**Şema – Healthy gut: Normal intestinal permeability, Intact intestinal barrier → Homeostasis.**",
  ["Sızdıran bağırsak", "Sızdıran bağırsak", "Sızdıran bağırsak", "Sızdıran bağırsak"], None, K44)
F(44, T44, "Slayttaki şemaya göre sızdıran bağırsakta görülen enflamasyon sonuçları arasında hangisi yoktur?",
  ["Homeostaz", "Bağırsak içeriğinin translokasyonu", "Besin duyarlılıkları", "İmmün yanıt – otoimmünite", "İstenmeyen geçiş"],
  "**Şema – Inflammation: Translocation of intestinal contents, Food sensitivities, Immune response – Autoimmunity.** Homeostaz sağlıklı bağırsağa aittir.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Undesired passage olarak gösterilmiştir"], None, K44)
F(44, T44, "Slayttaki şemada sızdıran bağırsaktan 'istenmeyen geçiş' örnekleri arasında hangisi gösterilmiştir?",
  ["Patojenler, gluten, kazein", "Lizozim, IgA, mukus", "Laktobasil, glikojen, östrojen", "Safra, pankreatik enzim", "Tamm-Horsfall, idrar"],
  "**Şema – Undesired passage (pathogens, gluten, casein, etc).**",
  ["Savunma elemanlarıdır", "Kadın genital savunmasıdır", "GİS salgılarıdır", "Üriner savunmadır"], None, K44)
F(44, T44, "Slayttaki şemada bağırsak duvarı katmanlarının lümenden içe doğru sıralaması hangisidir?",
  ["Bağırsak içeriği → mukus tabakası → epitel hücreleri → lamina propria", "Mukus tabakası → bağırsak içeriği → lamina propria → epitel hücreleri",
   "Epitel → mukus → lamina propria → bağırsak içeriği", "Lamina propria → epitel → mukus → bağırsak içeriği", "Bağırsak içeriği → epitel hücreleri → mukus tabakası → lamina propria"],
  "**Şema: Intestinal content – Mucus layer – Epithelial intestinal cells – Lamina propria.**",
  ["Sıra yanlış", "Sıra yanlış", "Ters sıra", "Mukus epitelden önce gelir"], None, K44)

# Pekiştirme (3. dosyanın KODLA metinleri)
for _l in open("qb/gen/k1_mb_konak2_3.py", encoding="utf-8"):
    if _l.startswith("K") and " = " in _l: exec(_l)
K33b = "KONAK vs ETKEN|Konak: **yaş-cins-aile-ırk-beslenme-zaman-yer-meslek** + flora, bütünlük, nonspesifik immünite, enflamasyon, kompleman, fagositoz. Etken: adezyon, invazyon, toksin, enzim, varyasyon."
F(33, "Kompleman sistemi",
  "Aşağıdakilerden hangisi slaytta konağa ait faktörlerden biri olarak verilmiştir?",
  ["Fagositoz", "Ekzotoksin", "Kapsül", "Hyaluronidaz", "Lesitinaz"],
  "**Konağa ait faktörler: ... Enflamasyon, Kompleman sistemi, Fagositoz.**",
  ["Bakteri ürünüdür", "Bakteri yapısıdır", "Bakteri enzimidir", "Bakteri enzimidir"], None, K33b)
F(33, "Enflamasyon",
  "Slaytta 'Morfolojik bütünlük ve yüzey salgıları' hangi grupta sayılmıştır?",
  ["Konağa ait faktörler", "Etkene ait faktörler", "Virülans faktörleri", "Ekzotoksinler", "Agresinler"],
  "**Konağa ait faktörler: ... Normal flora, Morfolojik bütünlük ve yüzey salgıları ...**",
  ["Konağa aittir", "Mo.ya aittir", "Bakteri ürünüdür", "Savunmayı alt eden mo. ürünüdür"], None, K33b)
F(38, "•Derinin asit pH’sı",
  "Derinin koruyucu özellikleri ile ilgili;\nI. Asit pH\nII. Kuruluk\nIII. Ölü dokunun atılması\nIV. Silyalı epitel\nhangileri slaytta sayılmıştır?",
  ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"],
  "**Derinin asit pH'sı, kuruluğu, sürekli kendini yenilemesi, ölü dokunun atılması mo.ların yerleşmesini engeller.**",
  ["III de sayılmıştır", "IV solunuma aittir", "IV solunuma aittir; II sayılmıştır", "IV solunuma aittir"], None, K38, a="B", shuf=False)
F(39, "Mukus üretimi",
  "Slaytta solunum sistemi savunmasında hem mekanik hem salgısal elemanlar sayılmıştır. Aşağıdakilerden hangisi bu sistemde salgısal savunmadır?",
  ["Mukus üretimi", "Öksürme refleksi", "Hapşırma refleksi", "Silya hareketi", "Doku histiyositleri"],
  "**Silyalı epitel hc.leri, Mukus üretimi, Öksürme ve hapşırma refleksleri, Lizozim enzimi, IgA ...**",
  ["Refleks", "Refleks", "Mekanik", "Hücresel"], None, K39)
F(39, "Lizozim enzimi",
  "Slaytta solunum sistemi savunmasında yer alan enzim hangisidir?",
  ["Lizozim", "Koagülaz", "Hyaluronidaz", "Lesitinaz", "Kinaz"],
  "**SS savunma: ... Lizozim enzimi ...**",
  ["Bakteri enzimi", "Bakteri enzimi", "Bakteri enzimi", "Bakteri enzimi"], None, K39)
F(41, "Normal flora bakterileri",
  "Slaytta GİS savunması olarak sayılan 'normal flora bakterileri' ile birlikte hangi immünoglobulin de sayılmıştır?",
  ["IgA", "IgE", "IgD", "IgM", "IgG"],
  "**GİS: ... Normal flora bakterileri, Epitelin dökülmesi, IgA.**",
  ["GİS listesinde yoktur", "GİS listesinde yoktur", "GİS listesinde yoktur", "GİS listesinde yoktur"], None, K41)
F(41, "Pankreatik enzimler",
  "GİS savunmasında slaytta sayılan salgılar ile ilgili hangisi doğrudur?",
  ["Tükürük, pankreatik enzimler, safra ve intestinal salgılar sayılmıştır", "Yalnız tükürük ve midenin asit pH'sı sayılmıştır",
   "Prostat salgıları ve gözyaşı da GİS savunmasında sayılmıştır", "Gözyaşı sayılmıştır", "Ter, sebum ve propiyonik asit GİS savunmasında sayılmıştır"],
  "**Tükürüğün antimikrobiyal etkisi, Midenin asit pH'sı, Pankreatik enzimler, Safra ve intestinal salgılar ...**",
  ["Diğerleri de sayılmıştır", "Erkek genital", "Göz", "Deri (şema)"], None, K41)
F(45, "İdrar pH’sı",
  "Bir hastada idrar akımının bozulması slayta göre hangi sistemin savunmasını zayıflatır?",
  ["Üriner sistem", "Solunum sistemi", "Santral sinir sistemi", "Göz", "Deri"],
  "**Üriner sistem: İdrar akımı, İdrar pH'sı, Üretranın ve mesanenin yapısı ...**",
  ["İdrar akımı üriner savunmadır", "İdrar akımı üriner savunmadır", "İdrar akımı üriner savunmadır", "İdrar akımı üriner savunmadır"], None, K45)
F(48, "Glikojen",
  "Kadın genital sistem savunması ile ilgili;\nI. Vajenin asit pH'sı\nII. Östrojen hormonu\nIII. Laktobasiller\nIV. Üretranın uzunluğu\nhangileri slaytta kadınlar için sayılmıştır?",
  ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"],
  "**Kadınlarda: Vajenin asit pH'sı, Östrojen hormonu, Glikojen, Laktobasiller. Erkeklerde: Üretranın uzunluğu, Prostat salgıları.**",
  ["III de sayılmıştır", "IV erkeklere aittir", "IV erkeklere aittir; II sayılmıştır", "IV erkeklere aittir"], None, K48, a="B", shuf=False)
F(49, "nedeniyle gözün dış etkenlerden ve mo.dan korunmasında çok",
  "Gözyaşı kanalı hastalığı olan bir kişide göz enfeksiyonlarının sık görülmesi slayta göre en çok hangi korumanın kaybıyla açıklanır?",
  ["Gözyaşının lizozim, IgA ve sürekli yıkayıcı etkisi", "Kan-beyin bariyerinin sıkı bağlantıları", "Tamm-Horsfall proteininin bağlayıcı etkisi", "Midenin asit pH'sı", "Prostat salgıları"],
  "**Göz yaşı içerdiği lizozim, IgA ve sürekli yıkayıcı etkisi nedeniyle gözün ... korunmasında çok önemlidir. Nitekim gözyaşı kanalı hastalıklarında, göz enfeksiyonları sık görülür.**",
  ["SSS", "Üriner", "GİS", "Erkek genital"], None, K49)
F(50, "•Kan-beyin bariyeri normal koşullarda mo.ların geçmesine izin",
  "Slayta göre hangi sistemde lenfatik sistem bulunmaz ve kan-beyin bariyeri normalde mikroorganizma geçişine izin vermez?",
  ["Santral sinir sistemi", "Gastrointestinal sistem", "Üst solunum sistemi", "Ürogenital sistem", "Genital sistem"],
  "**Santral sinir sistemi (SSS): ... Lenfatik sistem bulunmaz. Kan-beyin bariyeri normal koşullarda mo.ların geçmesine izin vermez.**",
  ["Mikrobiyotanın en yoğun olduğu sistem", "Silyalı epitel sistemi", "Tamm-Horsfall sistemi", "Laktobasil/prostat sistemi"], None, K50)
F(51, "beyin hücrelerine madde geçişi",
  "Kan-beyin bariyeri ile ilgili;\nI. Fiziksel bariyeri sıkı bağlantılardır (tight junction).\nII. Metabolik (enzim) bariyeri vardır.\nIII. Serebral hücreler için gerekli besinlerin geçişine izin vermez.\nifadelerinden hangileri doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**KBB ... hem fiziksel 'tight junction' hem de metabolik (enzim) bariyeri sayesinde çok sıkı kontrol edilir. ... gerekli besinlerin geçişine izin veren ...** III yanlıştır.",
  ["II de doğrudur", "III yanlıştır (izin verir)", "III yanlıştır; II doğrudur", "III yanlıştır"], None, K50, a="B", shuf=False)
F(52, "Savunma mekanizmaları",
  "Slayttaki 'Savunma mekanizmaları' şemasında solunum yolu için gösterilen savunmalar arasında hangisi yoktur?",
  ["Peristaltizm", "Öksürme ve hapşırma", "Mukus", "Silya hareketi", "Fagositler"],
  "**Şema – Respiratory tract: Coughing, sneezing, mucus, ciliary action, phagocytes, lysozyme.** Peristaltizm GİS'e aittir.",
  ["Gösterilmiştir", "Gösterilmiştir", "Gösterilmiştir", "Gösterilmiştir"], None, K52)
F(52, "Savunma mekanizmaları",
  "Slayttaki 'Savunma mekanizmaları' şemasında 'vajinal laktik asit' hangi bölge için gösterilmiştir?",
  ["Ürogenital sistem", "Deri", "Göz", "Gastrointestinal sistem", "Solunum yolu"],
  "**Şema – Urogenital tract: Lavaging action of urine, Acidity of urine, Lysozyme, Vaginal lactic acid.**",
  ["Deride laktik/propiyonik asit ayrıdır", "Göz: kırpma, gözyaşı, lizozim", "GİS: mide asidi, peristaltizm", "Solunum: silya, mukus"], None, K52)
F(53, "Fagositoz",
  "Slayttaki immün yanıt elemanları ile ilgili hangisi doğrudur?",
  ["Makrofaj, NK, T hücreleri ve beş antikor sınıfı sayılmıştır", "Yalnız antikorlar sayılmıştır", "Yalnız makrofajlar sayılmıştır",
   "Tamm-Horsfall proteini sayılmıştır", "Siderofor sayılmıştır"],
  "**İmmun Yanıt: Makrofajlar, NK, Enflamasyon, T hücreleri, Akut faz reaktanları, Fagositoz, Antikorlar: IgG, IgA, IgM, IgD, IgE.**",
  ["Diğerleri de sayılmıştır", "Diğerleri de sayılmıştır", "Üriner savunmadır", "Bakteri ürünüdür"], None, K53)
F(53, "Enflamasyon",
  "Slaytta immün yanıt başlığında kaç farklı antikor sınıfı sayılmıştır?",
  ["Beş", "Üç", "Dört", "İki", "Altı"],
  "**Antikorlar: IgG, IgA, IgM, IgD, IgE.**",
  ["Beş sınıf sayılmıştır", "Beş sınıf sayılmıştır", "Beş sınıf sayılmıştır", "Beş sınıf sayılmıştır"], None, K53)
F(54, "Yaş:",
  "Bir yenidoğanın enfeksiyonlara daha yatkın olması slayta göre neyle açıklanır?",
  ["İmmün sistemin iyi çalışamaması", "Serbest demirin azalması", "Siderofor üretmesi", "Normal floranın en yoğun olması", "Kan-beyin bariyerinin olmaması"],
  "**Yaş: Yenidoğan ve yaşlılarda immün sistem iyi çalışamaz.**",
  ["Bu savunmadır", "Mo. ürünüdür", "Slaytta verilmemiştir", "Slaytta verilmemiştir"], None, K54)
F(54, "Beslenme:",
  "Slayta göre yetersiz protein alımı savunmayı neden zayıflatır?",
  ["Yenilenme ve bağışıklıkta rol alan maddelerin yapı taşı proteindir", "Protein mide asidini artırır",
   "Protein serbest demiri bağlayıp çoğalan mo.ya aktarır", "Protein kan-beyin bariyerinin sıkı bağlantılarını oluşturur", "Protein normal florayı baskılar"],
  "**Proteinle beslenme ... Çünkü yenilenme ve bağışıklık sisteminde rol alan bir çok maddenin oluşmasında yapı taşı olarak protein kullanılır.**",
  ["Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir"], None, K54)
F(55, "3. Her ikisi birlikte yaşamayı öğrenirse taşıyıcılık ile sonuçlanır.",
  "Boğazında hastalık bulgusu olmadan bir patojen taşıyan kişi, slayttaki konak-parazit sonuçlarından hangisine örnektir?",
  ["Konak ve mo.nın birlikte yaşamayı öğrenmesi", "Savunmanın kazanması", "Mo.nın savunmayı yenip kazanması", "Ölüm", "Konakta bağışıklık yetmezliği gelişmesi"],
  "**3. Her ikisi birlikte yaşamayı öğrenirse taşıyıcılık ile sonuçlanır.**",
  ["Savunma kazanırsa taşıyıcılık olmaz", "Hastalık ortaya çıkar", "Slaytta yoktur", "Slaytta yoktur"], None, K55)
F(55, "1. Savunma kazanırsa hastalık ve taşıyıcılık olamaz.",
  "Konak-parazit ilişkisinin sonuçları eşleştirmelerinden hangisi yanlıştır?",
  ["Savunma kazanırsa – taşıyıcılık", "Mo. kazanırsa – enfeksiyon hastalığı", "Birlikte yaşamayı öğrenirlerse – taşıyıcılık",
   "Savunma kazanırsa – hastalık olmaz", "Mo. kazanırsa – hastalık ortaya çıkar"],
  "**1. Savunma kazanırsa hastalık ve taşıyıcılık olamaz.**",
  ["Doğru", "Doğru", "Doğru", "Doğru"], None, K55)
