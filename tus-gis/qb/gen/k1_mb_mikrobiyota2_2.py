# Mikrobiyota II, slayt 13-22 (15 atlandı: 'Dik bileşikler' yazım hatası): görevler, kommensal/patojen, KZYA, bariyer, disbiyosis
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]

K13 = "8 GÖREV: 'VİZE-FEİAFP'|**V**itamin sentezi · **Z**ararlı madde sindirimi · **F**ermentasyon (sindirilemeyen yapılar) + yağ asidi sindirimi · **E**nerji üretimi · **İ**mmün sistemin **sürekli** uyarılması · **A**ntimikrobiyal etki · **F**iziksel bariyer (patojenlere karşı) · **P**eristaltizme katkı"
F(13, "Vitamin sentezi",
  "Slayta göre aşağıdakilerden hangisi GİS mikrobiyotasının görevleri arasında sayılmamıştır?",
  ["Hemoglobin sentezi", "Vitamin sentezi", "Enerji üretimi", "Antimikrobiyal etki", "Bağırsak peristaltizmine katkı"],
  "**GİS Mikrobiyotasının Görevleri: Vitamin sentezi, Zararlı maddelerin sindirimi, Sindirilemeyen yapıların fermentasyonu, yağ asitlerinin sind., Enerji üretimi, İmmun sistemin sürekli uyarılması, Antimikrobiyal etki, Patojenik bakterilere karşı fiziksel bariyer, Bağırsak peristaltizmine katkı.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K13)
F(13, "Zararlı maddelerin sindirimi",
  "GİS mikrobiyotasının görevleri arasında slaytta hangisi yer almaz?",
  ["İnsülin salgılanması", "Zararlı maddelerin sindirimi", "İmmün sistemin sürekli uyarılması", "Patojenlere karşı fiziksel bariyer", "Sindirilemeyen yapıların fermentasyonu"],
  "**Görevler: ... Zararlı maddelerin sindirimi, Sindirilemeyen yapıların fermentasyonu, ... İmmun sistemin sürekli uyarılması, ... Patojenik bakterilere karşı fiziksel bariyer...**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K13)
F(13, "Patojenik bakterilere karşı fiziksel bariyer",
  "Slayta göre GİS mikrobiyotası patojenik bakterilere karşı hangi görevi üstlenir?",
  ["Fiziksel bariyer oluşturur", "Antikor sentezler", "Kompleman proteinleri üretir", "Mide asidini nötralize eder", "Patojenleri fagosite eder"],
  "**GİS mikrobiyotasının görevleri: ... Patojenik bakterilere karşı fiziksel bariyer.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K13)
F(13, "Sindirilemeyen yapıların fermentasyonu, yağ asitlerinin sind. sağlar.",
  "Slayta göre GİS mikrobiyotası sindirilemeyen yapılar için hangi görevi yapar?",
  ["Fermentasyonlarını sağlar", "Emilimlerini tamamen engeller", "Değişmeden atılmalarını sağlar", "Karaciğerde depolanmalarını sağlar", "Proteine dönüştürür"],
  "**Sindirilemeyen yapıların fermentasyonu, yağ asitlerinin sind. sağlar.**",
  ["Slaytta yoktur", "Fermente eder", "Slaytta yoktur", "Slaytta yoktur"], None, K13)
F(13, "İmmun sistemin sürekli uyarılması",
  "Slayta göre GİS mikrobiyotasının immün sistem üzerindeki görevi hangisidir?",
  ["İmmün sistemi sürekli uyarmak", "İmmün sistemi kalıcı olarak baskılamak", "İmmün sistemden tamamen gizlenmek", "Yalnızca alerjiyi başlatmak", "Lenfositleri yok etmek"],
  "**İmmun sistemin sürekli uyarılması** GİS mikrobiyotasının görevleri arasındadır.",
  ["Ters", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K13)
F(13, "Bağırsak peristaltizmine katkısı var.",
  "Slayta göre GİS mikrobiyotasının bağırsak hareketleriyle ilişkisi nedir?",
  ["Peristaltizme katkısı vardır", "Peristaltizmi tamamen durdurur", "Peristaltizmle hiçbir ilişkisi yoktur", "Yalnızca antiperistaltizm oluşturur", "Yalnızca midede hareketi artırır"],
  "**Bağırsak peristaltizmine katkısı var.**",
  ["Ters", "Katkısı vardır", "Slaytta yoktur", "Slaytta yoktur"], None, K13)
F(13, "Enerji üretimi",
  "GİS mikrobiyotasının görevleriyle ilgili aşağıdakilerden hangileri slaytta sayılmıştır?\nI. Vitamin sentezi\nII. Enerji üretimi\nIII. Antimikrobiyal etki\nIV. Bağırsak peristaltizminin baskılanması",
  R4, "**Görevler: Vitamin sentezi, ... Enerji üretimi, ... Antimikrobiyal etki, ... Bağırsak peristaltizmine katkısı var.** IV yanlıştır (katkı sağlar, baskılamaz).",
  ["III de sayılmıştır", "IV yanlıştır", "IV yanlıştır", "IV yanlıştır"], None, K13, a="B", shuf=False)
F(13, "Sindirilemeyen yapıların fermentasyonu, yağ asitlerinin sind. sağlar.",
  "Slayttaki GİS mikrobiyotası görevlerinden hangisi yağ asitleriyle ilişkilendirilmiştir?",
  ["Sindirilemeyen yapıların fermentasyonu ve yağ asitlerinin sindirimi", "Patojenik bakterilere karşı fiziksel bariyer oluşturma",
   "İmmün sistemin sürekli uyarılması", "Bağırsak peristaltizmine katkı sağlama", "Antimikrobiyal etki oluşturma"],
  "**Sindirilemeyen yapıların fermentasyonu, yağ asitlerinin sind. sağlar.**",
  ["Yağ asidiyle ilişkilendirilmemiştir", "Yağ asidiyle ilişkilendirilmemiştir", "Yağ asidiyle ilişkilendirilmemiştir", "Yağ asidiyle ilişkilendirilmemiştir"], None, K13)

K14 = "MİKROBİYOM = YENİ ORGAN|Kanıtlar: bağırsak mikroplarının **sağlık ve hastalıkta** önemli rolü · Mikrobiyom **yeni bir 'organ'** sayılabilir · Denge bozulursa: **bağırsak hastalıkları, kronik hastalık**"
F(14, "The microbiome can be considered a new",
  "Bağırsak mikroplarının sağlık ve hastalıktaki rolüne dair kanıtları gösteren görselde mikrobiyom için hangi ifade kullanılmıştır?",
  ["Yeni bir 'organ' olarak düşünülebilir", "Geçici bir kontaminasyon olarak düşünülebilir", "Yalnızca sindirim artığı olarak düşünülebilir", "Steril bir boşluktur", "Yalnızca patojen kaynağıdır"],
  "**The microbiome can be considered a new 'organ'** (bağırsak mikroplarının sağlık ve hastalıkta önemli rolü olduğuna dair ortaya çıkan kanıtlar).",
  ["Görselde yoktur", "Görselde yoktur", "Görselde yoktur", "Görselde yoktur"], None, K14)
F(14, "Bağırsak mikroplarının sağlık ve hastalıkta",
  "Slayt başlığına göre ortaya çıkan kanıtlar bağırsak mikropları hakkında neyi göstermektedir?",
  ["Sağlık ve hastalıkta önemli rolü olduğunu", "Yalnızca hastalıkta rol oynadığını", "Yalnızca sağlıkta rol oynadığını",
   "Hiçbir fizyolojik rolü olmadığını", "Yalnızca çocuklukta rol oynadığını"],
  "**Bağırsak mikroplarının sağlık ve hastalıkta önemli rolü olduğuna dair ortaya çıkan kanıtlar.**",
  ["Hastalıkta da", "Sağlıkta da", "Ters", "Slaytta yoktur"], None, K14)
F(23, "Bowel diseases",
  "Bağırsak mikrobiyal dengesini gösteren görselde (slayt 23) denge bozulduğunda ilişkilendirilen hastalık grupları hangileridir?",
  ["Bağırsak hastalıkları ve kronik hastalık", "Yalnızca konjenital anomaliler", "Kırıklar ve travmalar", "Kromozom anomalileri", "Yalnızca akut zehirlenmeler"],
  "**Görsel: Gut microbial balance — Bowel diseases, Chronic disease; The microbiome can be considered a new 'organ'.**",
  ["Görselde yoktur", "Görselde yoktur", "Görselde yoktur", "Görselde yoktur"], None, K14)

K16 = "DENGE: KOMMENSAL İYİ, PATOJEN KÖTÜ|**Kommensaller**: patojen üremesini **inhibe** · ön-ilaç → **aktif metabolit** · **bitkisel polisakkarit** yıkımı · **folat + K vitamini** · **KZYA** · **immün işlevi uyarır/modüle** · **yağ depolanmasını** düzenler · **bariyer + epitel onarımı** · **motilite** · **Patojenler**: **sepsis/enfeksiyon, inflamasyon, karaciğer hasarı, karsinojen üretimi, diyare/konstipasyon**"
T16 = "Bağırsak mikropları iyi bir dengeye sahiptir"
F(16, "Produce folate and Vitamin K",
  "Slayttaki şemaya göre kommensal bağırsak mikroplarının ürettiği vitaminler hangileridir?",
  ["Folat ve K vitamini", "C ve D vitamini", "A ve E vitamini", "B1 ve C vitamini", "D vitamini ve kalsiyum"],
  "**Commensals: Produce folate and Vitamin K.**",
  ["Şemada yoktur", "Şemada yoktur", "Şemada yoktur", "Şemada yoktur"], None, K16)
F(16, "Convert pro-drugs to active metabolites",
  "Slayttaki şemaya göre kommensal mikroplar ön-ilaçları (pro-drug) neye dönüştürür?",
  ["Aktif metabolitlere", "Toksik karsinojenlere", "İnaktif atık ürünlere", "Uzun zincirli yağ asitlerine", "Bakteriyel toksinlere"],
  "**Commensals: Convert pro-drugs to active metabolites.**",
  ["Karsinojen üretimi patojenlere aittir", "Ters", "Şemada yoktur", "Şemada yoktur"], None, K16)
F(16, "Degrade polysaccharides of plant origin",
  "Slayttaki şemaya göre kommensal mikroplar hangi kökenli polisakkaritleri yıkar?",
  ["Bitkisel", "Hayvansal", "Mantar", "Bakteriyel", "Sentetik"],
  "**Commensals: Degrade polysaccharides of plant origin.**",
  ["Şemada yoktur", "Şemada yoktur", "Şemada yoktur", "Şemada yoktur"], None, K16)
F(16, "Produce short-chain fatty acids",
  "Slayttaki şemaya göre kommensal mikroplar hangi tür yağ asitlerini üretir?",
  ["Kısa zincirli yağ asitleri", "Uzun zincirli yağ asitleri", "Trans yağ asitleri", "Çok uzun zincirli yağ asitleri", "Doymuş uzun zincirli yağ asitleri"],
  "**Commensals: Produce short-chain fatty acids.** (Slayt 17: bütirat, asetat, propiyonat.)",
  ["Şemada yoktur", "Şemada yoktur", "Şemada yoktur", "Şemada yoktur"], None, K16)
F(16, "Regulate body fat storage",
  "Slayttaki şemaya göre kommensal mikropların vücut yağı ile ilişkisi nedir?",
  ["Vücut yağ depolanmasını düzenler", "Vücut yağını tamamen yok eder", "Yağ depolanmasıyla ilişkisi yoktur", "Yalnızca karaciğerde yağ biriktirir", "Yağ dokusunu enfekte eder"],
  "**Commensals: Regulate body fat storage.**",
  ["Şemada yoktur", "Düzenler", "Şemada yoktur", "Şemada yoktur"], None, K16)
F(16, "Maintain barrier function and stimulate epithelial repair",
  "Slayttaki şemaya göre kommensal mikropların bağırsak bariyerine etkisi hangisidir?",
  ["Bariyer işlevini sürdürür, epitel onarımını uyarır", "Bariyeri bozar, epitel hasarı yapar", "Bariyeri bozar, epitel onarımını uyarır",
   "Bariyeri sürdürür, epitel onarımını baskılar", "Bariyerle hiçbir ilişkisi yoktur"],
  "**Commensals: Maintain barrier function and stimulate epithelial repair.**",
  ["Ters", "Bariyeri sürdürür", "Onarımı uyarır", "Şemada etkisi vardır"], None, K16)
F(16, "Stimulate gut motility",
  "Slayttaki şemaya göre kommensal mikroplar bağırsak motilitesini nasıl etkiler?",
  ["Uyarır", "Baskılar", "Tamamen durdurur", "Etkilemez", "Yalnızca midede artırır"],
  "**Commensals: Stimulate gut motility.** (Slayt 13: bağırsak peristaltizmine katkısı var.)",
  ["Ters", "Ters", "Etkiler", "Şemada yoktur"], None, K16)
F(16, "Pathogens",
  "Slayttaki şemada patojenlerin etkileri arasında hangisi gösterilmemiştir?",
  ["Folat üretimi", "Sepsis, enfeksiyon", "İnflamasyon", "Karaciğer hasarı", "Karsinojen üretimi"],
  "**Pathogens: Sepsis, infection; Inflammation; Liver damage; Production of carcinogens; Diarrhea, constipation.** Folat üretimi kommensallere aittir.",
  ["Patojen etkisidir", "Patojen etkisidir", "Patojen etkisidir", "Patojen etkisidir"], None, K16)
F(16, "Commensals",
  "Slayttaki şemada kommensal mikropların etkileri arasında hangisi gösterilmemiştir?",
  ["Karsinojen üretimi", "Patojen üremesinin inhibisyonu", "Kısa zincirli yağ asidi üretimi", "Folat ve K vitamini üretimi", "Bağırsak motilitesinin uyarılması"],
  "**Commensals: Inhibit pathogen growth ... Produce folate and Vitamin K, Produce short-chain fatty acids ... Stimulate gut motility.** Karsinojen üretimi patojenlere aittir.",
  ["Kommensal etkisidir", "Kommensal etkisidir", "Kommensal etkisidir", "Kommensal etkisidir"],
  "Tuzak: Karsinojen üretimi PATOJEN tarafındadır.", K16)
F(16, "Diarrhea, constipation",
  "Slayttaki şemaya göre patojenlerin dışkılama alışkanlığına etkisi hangisidir?",
  ["Diyare ve konstipasyon", "Yalnızca motilitenin uyarılması", "Epitel onarımının uyarılması", "Dışkılamada hiçbir değişiklik", "Yalnızca su emiliminin artması"],
  "**Pathogens: Diarrhea, constipation.**",
  ["Motiliteyi uyarmak kommensal etkisidir", "Kommensal etkisidir", "Şemada yoktur", "Şemada yoktur"], None, K16)
F(16, "Liver damage",
  "Slayttaki şemaya göre patojenlerin hasar oluşturduğu organ hangisidir?",
  ["Karaciğer", "Dalak", "Tiroid bezi", "Göz retinası", "Akciğer"],
  "**Pathogens: Liver damage.**",
  ["Şemada yoktur", "Şemada yoktur", "Şemada yoktur", "Şemada yoktur"], None, K16)
F(16, "Stimulate and modulate immune function",
  "Slayttaki şemaya göre kommensal mikropların immün işleve etkisi hangisidir?",
  ["İmmün işlevi uyarır ve modüle eder", "İmmün işlevi tamamen baskılar", "İmmün işlevle ilişkisi yoktur", "Yalnızca otoimmüniteyi başlatır", "Yalnızca inflamasyon oluşturur"],
  "**Commensals: Stimulate and modulate immune function.**",
  ["Ters", "İlişkilidir", "Şemada yoktur", "İnflamasyon patojen etkisidir"], None, K16)
F(16, "Inhibit pathogen growth",
  "Slayttaki şemaya göre kommensal mikropların patojenlere etkisi hangisidir?",
  ["Patojen üremesini inhibe eder", "Patojen üremesini artırır", "Patojenlere toksin taşır", "Patojenleri kana taşır", "Patojenlerle hiçbir etkileşimi yoktur"],
  "**Commensals: Inhibit pathogen growth.**",
  ["Ters", "Şemada yoktur", "Şemada yoktur", "Şemada yoktur"], None, K16)
F(16, "Maintain barrier function and stimulate epithelial repair",
  "Slayttaki şemaya göre mikrop grubu – etkisi eşleştirmesinden hangisi yanlıştır?",
  ["Patojen – epitel onarımının uyarılması", "Kommensal – bitkisel polisakkaritlerin yıkımı", "Kommensal – bağırsak motilitesinin uyarılması",
   "Patojen – karaciğer hasarı", "Patojen – diyare, konstipasyon"],
  "**Commensals: ... Maintain barrier function and stimulate epithelial repair, Stimulate gut motility. Pathogens: ... Liver damage, Diarrhea, constipation.**",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K16)
F(16, T16,
  "Slayt başlığına göre bağırsak mikropları için ne söylenmiştir?",
  ["İyi bir dengeye sahiptir", "Tamamen patojendir", "Tamamen zararsızdır", "Dengesiz bir topluluktur", "Yalnızca geçici flora içerir"],
  "**Bağırsak mikropları iyi bir dengeye sahiptir** (kommensaller ↔ patojenler).",
  ["Kommensaller de vardır", "Patojenler de vardır", "Ters", "Slaytta yoktur"], None, K16)
F(16, "Produce short-chain fatty acids",
  "Slayttaki şemaya göre aşağıdakilerden hangileri kommensal mikropların etkileridir?\nI. Patojen üremesini inhibe etme\nII. Kısa zincirli yağ asidi üretme\nIII. Folat ve K vitamini üretme\nIV. Karsinojen üretme",
  R4, "**Commensals: Inhibit pathogen growth, ... Produce folate and Vitamin K, Produce short-chain fatty acids ...** Karsinojen üretimi patojenlere aittir.",
  ["III de kommensaldir", "IV patojen etkisidir", "IV patojen etkisidir", "IV patojen etkisidir"], None, K16, a="B", shuf=False)
F(16, "Pathogens",
  "Bağırsağında patojen mikroorganizmaların baskın hale geldiği bir hastada slayttaki şemaya göre hangisinin gelişmesi beklenmez?",
  ["Epitel onarımının uyarılması", "Sepsis", "Karaciğerde hasar oluşması", "İnflamasyon", "Diyare veya konstipasyon"],
  "**Pathogens: Sepsis, infection; Inflammation; Liver damage; Production of carcinogens; Diarrhea, constipation.** Epitel onarımını uyarmak kommensal etkisidir.",
  ["Patojen etkisidir", "Patojen etkisidir", "Patojen etkisidir", "Patojen etkisidir"], None, K16)

K17 = "POSA → GAZ + KZYA → KAN-BEYİN BARİYERİ|Kolon bakterileri **üst bağırsakta sindirilmeyen posayla** yaşar · Posa **fermentasyonu** → **gaz + KZYA** · KZYA = **BAP: Bütirat, Asetat, Propiyonat** · KZYA → **kan-beyin bariyeri** üzerine etkili"
F(17, "Kalın bağırsaktaki bakteriler, üst bağırsakta sindirilmeyen",
  "Slayta göre kalın bağırsak bakterileri hayatlarını neyi kullanarak sürdürür?",
  ["Üst bağırsakta sindirilmeyen posaları", "Mide asidini", "Safra tuzlarını", "Kan dolaşımındaki serbest glukozu", "Bağırsak epitel hücrelerinin artıklarını"],
  "**Kalın bağırsaktaki bakteriler, üst bağırsakta sindirilmeyen posaları kullanarak hayatlarını devam ettirirler.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K17)
F(17, "Posanın fermentasyonunu yaparak gaz ve kısa zincirli yağ asitleri",
  "Slayta göre kalın bağırsak bakterilerinin posayı fermente etmesiyle hangi ürünler ortaya çıkar?",
  ["Gaz ve kısa zincirli yağ asitleri", "Pepsin ve hidroklorik asit", "Safra asitleri ve bilirubin", "Laktat ve etanol", "Glukoz ve amino asitler"],
  "**Posanın fermentasyonunu yaparak gaz ve kısa zincirli yağ asitleri (bütirat, asetat ve propiyonat) ortaya çıkarırlar.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K17)
F(17, "(bütirat, asetat ve propiyonat) ortaya çıkarırlar.",
  "Slaytta sayılan kısa zincirli yağ asitleri hangi seçenekte birlikte verilmiştir?",
  ["Bütirat, asetat, propiyonat", "Bütirat, laktat, piruvat", "Asetat, sitrat, oksalat", "Propiyonat, palmitat, stearat", "Oleat, linoleat, asetat"],
  "**...kısa zincirli yağ asitleri (bütirat, asetat ve propiyonat) ortaya çıkarırlar.**",
  ["Laktat ve piruvat sayılmamıştır", "Sitrat ve oksalat sayılmamıştır", "Palmitat ve stearat sayılmamıştır", "Oleat ve linoleat sayılmamıştır"], None, K17)
F(17, "(bütirat, asetat ve propiyonat) ortaya çıkarırlar.",
  "Aşağıdakilerden hangisi slaytta kısa zincirli yağ asidi olarak sayılmıştır?",
  ["Propiyonat", "Palmitat", "Oleat", "Stearat", "Laurat"],
  "**...kısa zincirli yağ asitleri (bütirat, asetat ve propiyonat)...**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K17)
F(17, "Bu maddeler kan-beyin bariyeri",
  "Slayta göre kısa zincirli yağ asitleri hangi yapı üzerinde etkilidir?",
  ["Kan-beyin bariyeri", "Plasenta", "Glomerül bazal membranı", "Kan-testis bariyeri", "Alveolokapiller membran"],
  "**Bu maddeler kan-beyin bariyeri üzerine etkilidir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K17)
F(17, "Posanın fermentasyonunu yaparak gaz ve kısa zincirli yağ asitleri",
  "Slayta göre kalın bağırsak bakterileri posayı hangi işlemle değerlendirir?",
  ["Fermentasyon", "Fotosentez", "Proteoliz", "Emülsifikasyon", "Glukoneogenez"],
  "**Posanın fermentasyonunu yaparak gaz ve kısa zincirli yağ asitleri ... ortaya çıkarırlar.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K17)
F(17, "Kalın bağırsaktaki bakteriler, üst bağırsakta sindirilmeyen",
  "Slayta göre kolondaki olayların sırası hangisinde doğru verilmiştir?",
  ["Sindirilmeyen posa → bakteriyel fermentasyon → gaz ve KZYA → kan-beyin bariyerine etki",
   "Bakteriyel fermentasyon → sindirilmeyen posa → kan-beyin bariyerine etki → gaz ve KZYA",
   "Gaz ve KZYA → sindirilmeyen posa → bakteriyel fermentasyon → kan-beyin bariyerine etki",
   "Kan-beyin bariyerine etki → gaz ve KZYA → bakteriyel fermentasyon → sindirilmeyen posa",
   "Sindirilmeyen posa → gaz ve KZYA → kan-beyin bariyerine etki → bakteriyel fermentasyon"],
  "**Kalın bağırsaktaki bakteriler, üst bağırsakta sindirilmeyen posaları kullanarak ... Posanın fermentasyonunu yaparak gaz ve KZYA ... ortaya çıkarırlar. Bu maddeler kan-beyin bariyeri üzerine etkilidir.**",
  ["Substrat önce gelir", "Ürün fermentasyondan sonradır", "Ters", "Fermentasyon üründen öncedir"], None, K17)
F(17, "Posanın fermentasyonunu yaparak gaz ve kısa zincirli yağ asitleri",
  "Lifli gıdalarla beslenen bir kişide kolonda bütirat miktarının artması slayta göre hangi süreçle açıklanır?",
  ["Posanın bakteriyel fermentasyonu", "Mide asidi salgısının artması", "Safra salgısının artması", "Karaciğerde glukoneogenez", "Pankreatik lipaz salgısı"],
  "**Kalın bağırsaktaki bakteriler, üst bağırsakta sindirilmeyen posaları kullanarak ... Posanın fermentasyonunu yaparak gaz ve kısa zincirli yağ asitleri (bütirat, asetat ve propiyonat) ortaya çıkarırlar.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K17)
# ÇIKMIŞ — Arel Dönem II Kurul 1, S23 (DÖÇ-30); 15.10.2021, S72. Cevap: C vitamini
F(17, "(bütirat, asetat ve propiyonat) ortaya çıkarırlar.",
  "Aşağıdakilerden hangisi mikrobiyota tarafından üretilen metabolit ve vitaminlerden değildir?",
  ["Bütirat", "Propiyonat", "K vitamini", "B12 vitamini", "C vitamini"],
  "**Posanın fermentasyonunu yaparak gaz ve kısa zincirli yağ asitleri (bütirat, asetat ve propiyonat) ortaya çıkarırlar.** Slayt 16: kommensaller folat ve K vitamini üretir; slayt 13: vitamin sentezi. C vitamini sayılmamıştır.",
  ["Kısa zincirli yağ asididir", "Kısa zincirli yağ asididir", "Kommensaller K vitamini üretir", "Mikrobiyota vitamin sentezler (Mikrobiyota I: B vitamini)"],
  None, K17, a="E", tag="fakulte", src="Arel Dönem II Kurul 1, S23 (DÖÇ-30); 15.10.2021, S72", shuf=False)

K18 = "BARİYER 6'LISI → BOZULURSA SIZDIRAN BAĞIRSAK|Elemanlar: **epitel hc., mikrobiyota, mukus, bakteriyel ürünler, metabolitler, immünolojik bariyer** → doku **homeostazı** · Birinde anormallik → geçirgenlik ↑ = **GEÇİRGEN (sızdıran) BAĞIRSAK** · Kommensaller ürünleriyle **lümenden kaçar** → enflamasyon = **BAKTERİYEL TRANSLOKASYON**"
F(18, "Bariyer sistemin elemanları: Bağırsak epitel hc.leri, mikrobiyota,",
  "Slayta göre bağırsak bariyer sisteminin elemanları arasında hangisi sayılmamıştır?",
  ["Düz kas tabakası", "Bağırsak epitel hücreleri", "Mikrobiyota", "Mukus", "İmmünolojik bariyer"],
  "**Bariyer sistemin elemanları: Bağırsak epitel hc.leri, mikrobiyota, mukus, bakteriyel ürünler, metobolitler ve immünolojik bariyer.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K18)
F(18, "mukus, bakteriyel ürünler, metobolitler ve immünolojik bariyer. Bu",
  "Aşağıdakilerden hangisi slaytta bağırsak bariyer sisteminin elemanı olarak sayılmıştır?",
  ["Metabolitler", "Kan-beyin bariyeri", "Plasenta", "Alveoler surfaktan", "Deri keratini"],
  "**Bariyer sistemin elemanları: ... mukus, bakteriyel ürünler, metobolitler ve immünolojik bariyer.**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K18)
F(18, "bariyer dokuların homeostasisini (denge kalması) düzenler.",
  "Slayta göre bağırsak bariyer sistemi dokularda neyi düzenler?",
  ["Homeostazisi (denge kalması)", "Yalnızca kan basıncını", "Yalnızca vücut ısısını", "Yalnızca hormon salgısını", "Kemik iliği yapımını"],
  "**Bu bariyer dokuların homeostasisini (denge kalması) düzenler.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "geçirgenliği arttırır. Buna GEÇİRGEN BAĞIRSAK (sızdıran b.) denir.",
  "Bariyer sistemindeki elemanlardan birindeki anormallik sonucu intestinal geçirgenliğin artmasına ne ad verilir?",
  ["Geçirgen bağırsak", "Bakteriyel translokasyon", "Disbiyosis", "Simbiyotik", "Bakteriyel fermentasyon"],
  "**Bariyer sistemindeki elemanlardan birindeki anormallik, intestinal geçirgenliği arttırır. Buna GEÇİRGEN BAĞIRSAK (sızdıran b.) denir.**",
  ["Bakterilerin lümenden kaçmasıdır", "Mo. oranlarındaki dengesizliktir", "Probiyotik + prebiyotiktir", "Posanın bakteriyel yıkımıdır"],
  "Tuzak: Geçirgenlik artışı = geçirgen bağırsak; bakterinin kaçması = translokasyon.", K18)
F(18, "neden olabilir. Bu duruma, BAKTERİYEL TRANSLOKASYON denir.",
  "Geçirgen bağırsakta lümendeki kommensal bakterilerin ürünleriyle birlikte lümenden kaçmasına ne ad verilir?",
  ["Bakteriyel translokasyon", "Geçirgen bağırsak", "Disbiyosis", "Kolonizasyon direnci", "Bakteriyel fermentasyon"],
  "**Geçirgen bağırsak olduğunda lümendeki kommensal bakteriler ürünleri ile birlikte lümenden kaçabilirler bu da enflamasyona neden olabilir. Bu duruma, BAKTERİYEL TRANSLOKASYON denir.**",
  ["Geçirgenliğin artmasıdır", "Mo. oranlarındaki dengesizliktir", "Slaytta bu anlamda değildir", "Posanın yıkımıdır"], None, K18)
F(18, "ürünleri ile birlikte lümenden kaçabilirler bu da enflamasyona",
  "Slayta göre kommensal bakterilerin lümenden kaçmasının sonucu hangisidir?",
  ["Enflamasyon", "Hipoglisemi", "Kemik kırılganlığı", "Anemi", "Hipotermi"],
  "**...kommensal bakteriler ürünleri ile birlikte lümenden kaçabilirler bu da enflamasyona neden olabilir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "Bağırsak, gıdalar sindirilirken patojenlerin girmesine izin",
  "Slayta göre bağırsak bariyer sistemi hangi amaçla yapılanmıştır?",
  ["Gıdalar sindirilirken patojenlerin girişini engellemek", "Gıdaların sindirimini tamamen durdurmak", "Patojenlerin kana geçişini kolaylaştırmak",
   "Kommensal bakterileri lümenden uzaklaştırmak", "Yalnızca su emilimini artırmak"],
  "**Bağırsak, gıdalar sindirilirken patojenlerin girmesine izin vermeyecek şekilde bariyer sistemi ile yapılanmıştır.**",
  ["Sindirim devam eder", "Ters", "Mikrobiyota bariyerin elemanıdır", "Slaytta yoktur"], None, K18)
F(18, "geçirgenliği arttırır. Buna GEÇİRGEN BAĞIRSAK (sızdıran b.) denir.",
  "Slaytta geçirgen bağırsak için kullanılan diğer ad hangisidir?",
  ["Sızdıran bağırsak", "Tembel bağırsak", "Kısa bağırsak", "Huzursuz bağırsak", "Spastik kolon"],
  "**Buna GEÇİRGEN BAĞIRSAK (sızdıran b.) denir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "Bariyer sistemindeki elemanlardan birindeki anormallik, intestinal",
  "Slayta göre geçirgen bağırsak ve translokasyonla ilgili olayların sırası hangisinde doğru verilmiştir?",
  ["Bariyer elemanında anormallik → geçirgenlik artışı → kommensallerin lümenden kaçması → enflamasyon",
   "Geçirgenlik artışı → enflamasyon → bariyer elemanında anormallik → kommensallerin lümenden kaçması",
   "Kommensallerin lümenden kaçması → bariyer elemanında anormallik → enflamasyon → geçirgenlik artışı",
   "Enflamasyon → kommensallerin lümenden kaçması → geçirgenlik artışı → bariyer elemanında anormallik",
   "Bariyer elemanında anormallik → enflamasyon → geçirgenlik artışı → kommensallerin lümenden kaçması"],
  "**Bariyer sistemindeki elemanlardan birindeki anormallik, intestinal geçirgenliği arttırır ... Geçirgen bağırsak olduğunda lümendeki kommensal bakteriler ürünleri ile birlikte lümenden kaçabilirler bu da enflamasyona neden olabilir.**",
  ["Anormallik ilk basamaktır", "Kaçış geçirgenlikten sonradır", "Ters", "Enflamasyon en sondadır"], None, K18)
F(18, "neden olabilir. Bu duruma, BAKTERİYEL TRANSLOKASYON denir.",
  "Kavram – tanım eşleştirmesinden hangisi slayta göre yanlıştır?",
  ["Bakteriyel translokasyon – mo. oranlarındaki dengesizlik", "Geçirgen bağırsak – intestinal geçirgenliğin artması",
   "Disbiyosis – mikrobiyotadaki mo. oranlarının dengesizliği", "Homeostazis – denge kalması", "Sızdıran bağırsak – geçirgen bağırsak"],
  "**Kommensal bakteriler ürünleri ile birlikte lümenden kaçabilirler ... Bu duruma, BAKTERİYEL TRANSLOKASYON denir.** Mo. oranlarındaki dengesizlik disbiyosistir.",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K18)
F(18, "Bariyer sistemin elemanları: Bağırsak epitel hc.leri, mikrobiyota,",
  "Aşağıdakilerden hangileri slaytta bağırsak bariyer sisteminin elemanları olarak sayılmıştır?\nI. Bağırsak epitel hücreleri\nII. Kan-beyin bariyeri\nIII. Mukus\nIV. Metabolitler",
  R4, "**Bariyer sistemin elemanları: Bağırsak epitel hc.leri, mikrobiyota, mukus, bakteriyel ürünler, metobolitler ve immünolojik bariyer.** Kan-beyin bariyeri sayılmamıştır.",
  ["IV de elemandır", "II sayılmamıştır", "II sayılmamıştır", "II sayılmamıştır"], None, K18, a="C", shuf=False)
F(18, "neden olabilir. Bu duruma, BAKTERİYEL TRANSLOKASYON denir.",
  "Bağırsak mukus tabakası bozulmuş bir hastada lümendeki kommensal bakterilerin ürünleriyle birlikte lümenden kaçtığı ve enflamasyon geliştiği saptanıyor. Bu durum slayta göre nasıl adlandırılır?",
  ["Bakteriyel translokasyon", "Simbiyoz", "Kolonizasyon direnci", "İmmün homeostaz", "Bakteriyel fermentasyon"],
  "**...kommensal bakteriler ürünleri ile birlikte lümenden kaçabilirler bu da enflamasyona neden olabilir. Bu duruma, BAKTERİYEL TRANSLOKASYON denir.**",
  ["Yararlı birlikteliktir", "Mikrobiyotanın koruyucu etkisidir", "Normal mikrobiyotanın sonucudur", "Posanın bakteriyel yıkımıdır"], None, K18)

K19 = "DİSBİYOSİS ZİNCİRİ (6 HALKA)|1. **Disbiyosis**\n2. **Sıkı bağlantılar bozulur**\n3. **Geçirgen bağırsak**\n4. **Translokasyon**\n5. **Sürekli enflamasyon**\n6. **Hastalıklara davet** · Normalde **sıkı bağlantılar** toksin/mo. ürünlerinin geçişini engeller · **Disbiyosis = mo. oranlarında dengesizlik**"
F(19, "Disbiyosis: Mikrobiyota içindeki mo.ların oranındaki dengesizlik",
  "Slayta göre disbiyosis nedir?",
  ["Mikrobiyota içindeki mo.ların oranındaki dengesizlik", "Kommensal bakterilerin ürünleriyle lümenden kaçması", "Bariyer anormalliğiyle intestinal geçirgenliğin artması",
   "Probiyotik ve prebiyotik kombinasyonu", "Bağırsak lümeninin steril hale gelmesi"],
  "**Disbiyosis: Mikrobiyota içindeki mo.ların oranındaki dengesizlik.**",
  ["Bakteriyel translokasyondur", "Geçirgen bağırsaktır", "Simbiyotiktir", "Slaytta yoktur"], None, K19)
F(19, "ürünlerinin geçişine izin vermez, sıkı bağlantılar oluşturur.",
  "Slayta göre normalde bağırsak lümenindeki bakteri, toksin ve mikroorganizma ürünlerinin geçişini engelleyen yapı hangisidir?",
  ["Sıkı bağlantılar", "Aralıklı (gap) bağlantılar", "Hemidesmozomlar", "Fenestralı endotel", "Düz kas tabakası"],
  "**Normalde bağırsak lümenindeki bakteriler, toksin ve m.organizma ürünlerinin geçişine izin vermez, sıkı bağlantılar oluşturur.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K19)
F(19, "Disbiyosis --- hc.ler arası sıkı bağlantılar bozulur --- geçirgen",
  "Slayta göre disbiyosisten hastalığa giden zincirin doğru sırası hangisidir?",
  ["Disbiyosis → sıkı bağlantıların bozulması → geçirgen bağırsak → translokasyon → sürekli enflamasyon",
   "Disbiyosis → translokasyon → sıkı bağlantıların bozulması → geçirgen bağırsak → sürekli enflamasyon",
   "Sıkı bağlantıların bozulması → disbiyosis → sürekli enflamasyon → geçirgen bağırsak → translokasyon",
   "Geçirgen bağırsak → disbiyosis → translokasyon → sıkı bağlantıların bozulması → sürekli enflamasyon",
   "Disbiyosis → geçirgen bağırsak → sürekli enflamasyon → translokasyon → sıkı bağlantıların bozulması"],
  "**Disbiyosis --- hc.ler arası sıkı bağlantılar bozulur --- geçirgen bağırsak --- translokasyon --- sürekli enflamasyon --- hastalıklara davet.**",
  ["Translokasyon geçirgen bağırsaktan sonradır", "Disbiyosis ilk basamaktır", "Disbiyosis ilk basamaktır", "Sıkı bağlantı bozulması ikinci basamaktır"],
  "Tuzak: Sıra D → S → G → T → E → H (Disbiyosis, Sıkı bağlantı, Geçirgen, Translokasyon, Enflamasyon, Hastalık).", K19)
F(19, "bağırsak --- translokasyon --- sürekli enflamasyon --- hastalıklara",
  "Slayttaki disbiyosis zincirinde geçirgen bağırsaktan hemen sonra gelen basamak hangisidir?",
  ["Translokasyon", "Sıkı bağlantıların bozulması", "Disbiyosis", "Sürekli enflamasyon", "Hastalıklara davet"],
  "**Disbiyosis --- sıkı bağlantılar bozulur --- geçirgen bağırsak --- translokasyon --- sürekli enflamasyon --- hastalıklara davet.**",
  ["Geçirgen bağırsaktan öncedir", "İlk basamaktır", "Translokasyondan sonradır", "Son basamaktır"], None, K19)
F(19, "Disbiyosis --- hc.ler arası sıkı bağlantılar bozulur --- geçirgen",
  "Slayttaki disbiyosis zincirinde hücreler arası sıkı bağlantıların bozulmasının hemen ardından ne gelişir?",
  ["Geçirgen bağırsak", "Translokasyon", "Sürekli enflamasyon", "Disbiyosis", "Hastalıklara davet"],
  "**Disbiyosis --- hc.ler arası sıkı bağlantılar bozulur --- geçirgen bağırsak --- translokasyon...**",
  ["Geçirgen bağırsaktan sonradır", "Translokasyondan sonradır", "Zincirin başıdır", "Son basamaktır"], None, K19)
F(19, "bağırsak --- translokasyon --- sürekli enflamasyon --- hastalıklara",
  "Slayttaki disbiyosis zincirinde 'hastalıklara davet' basamağından hemen önce hangisi yer alır?",
  ["Sürekli enflamasyon", "Translokasyon", "Geçirgen bağırsak", "Sıkı bağlantıların bozulması", "Disbiyosis"],
  "**...translokasyon --- sürekli enflamasyon --- hastalıklara davet.**",
  ["Enflamasyondan öncedir", "Geçirgen bağırsaktan öncedir", "Translokasyondan öncedir", "Zincirin başıdır"], None, K19)
F(19, "Bariyer ve Nöroendokrin Organ Olarak Bağırsak",
  "Slayt 19'un başlığında bağırsak hangi iki rolüyle tanımlanmıştır?",
  ["Bariyer ve nöroendokrin organ", "Sindirim ve boşaltım organı", "Endokrin ve ekzokrin bez", "Lenfoid ve hematopoetik organ", "Depo ve filtre organı"],
  "**Bariyer ve Nöroendokrin Organ Olarak Bağırsak.**",
  ["Başlıkta yoktur", "Başlıkta yoktur", "Başlıkta yoktur", "Başlıkta yoktur"], None, K19)
F(19, "Disbiyosis --- hc.ler arası sıkı bağlantılar bozulur --- geçirgen",
  "Bağırsak bariyeri ve disbiyosis ile ilgili aşağıdakilerden hangileri slayta göre doğrudur?\nI. Sıkı bağlantılar normalde toksinlerin geçişine izin verir.\nII. Disbiyosiste hücreler arası sıkı bağlantılar bozulur.\nIII. Geçirgen bağırsak translokasyona yol açar.\nIV. Translokasyon sürekli enflamasyona yol açar.",
  R4, "**Normalde ... toksin ve m.organizma ürünlerinin geçişine izin vermez, sıkı bağlantılar oluşturur. Disbiyosis --- sıkı bağlantılar bozulur --- geçirgen bağırsak --- translokasyon --- sürekli enflamasyon --- hastalıklara davet.** I yanlıştır.",
  ["I yanlıştır", "I yanlıştır", "I yanlıştır", "I yanlıştır"], None, K19, a="D", shuf=False)

K20 = "SIZDIRAN BAĞIRSAK → OTOİMMÜNİTE + UZAK ORGAN|Yabancı **antijenler (patojen mo.lar)** lümenden konağa → **lokal + sistemik otoimmün** hastalık · **Uzak dokulara (böbrek, pankreas)** mikrobiyal translokasyon"
F(20, "otoimmun hastalıkları",
  "Slayta göre sızdıran bağırsakta yabancı antijenlerin konağa girmesi hangi hastalıkları tetikler?",
  ["Lokal ve sistemik otoimmün hastalıkları", "Yalnızca konjenital hastalıkları", "Yalnızca kromozomal hastalıkları", "Yalnızca travmatik hasarı", "Yalnızca kalıtsal metabolik hastalıkları"],
  "**Sızdıran bağırsak durumlarında yabancı antijenler (patojen mo.lar) bağırsak lümeninden konağa giriş yaparak lokal ve sistemik otoimmun hastalıkları tetikler.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K20)
F(20, "Sızdıran bağırsak varlığında uzak dokulara (Ör: Böbrek",
  "Slayta göre sızdıran bağırsak varlığında mikrobiyal translokasyonun gözlendiği uzak dokulara örnek hangisidir?",
  ["Böbrek ve pankreas", "Kemik ve kas", "Göz ve kulak", "Deri ve saç", "Tiroid ve paratiroid"],
  "**Sızdıran bağırsak varlığında uzak dokulara (Ör: Böbrek ve pankreas) mikrobiyal translokasyon gözlenmekte.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K20)
F(20, "antijenler (patojen mo.lar)",
  "Sızdıran bağırsakla ilgili slaytta yabancı antijenlere örnek olarak ne verilmiştir?",
  ["Patojen mikroorganizmalar", "Gıda katkı maddeleri", "Polenler", "Ev tozu akarları", "Ağır metaller"],
  "**...yabancı antijenler (patojen mo.lar) bağırsak lümeninden konağa giriş yaparak...**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K20)
F(20, "bağırsak lümeninden konağa",
  "Slayta göre sızdıran bağırsakta otoimmün hastalıkların tetiklenme mekanizması hangisidir?",
  ["Yabancı antijenlerin lümenden konağa girişi", "Mide asidinin bağırsağa geçmesi", "Bağırsak florasının tamamen yok olması",
   "Kommensallerin folat üretiminin artması", "Kısa zincirli yağ asitlerinin birikmesi"],
  "**Sızdıran bağırsak durumlarında yabancı antijenler (patojen mo.lar) bağırsak lümeninden konağa giriş yaparak lokal ve sistemik otoimmun hastalıkları tetikler.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Kommensal yararıdır", "KZYA kommensal ürünüdür"], None, K20)
F(20, "Sızdıran bağırsak varlığında uzak dokulara (Ör: Böbrek",
  "Sızdıran bağırsakla ilgili aşağıdakilerden hangileri slayta göre doğrudur?\nI. Yabancı antijenler lümenden konağa girer.\nII. Lokal ve sistemik otoimmün hastalıklar tetiklenir.\nIII. Uzak dokulara mikrobiyal translokasyon gözlenmez.",
  R3, "**Yabancı antijenler ... bağırsak lümeninden konağa giriş yaparak lokal ve sistemik otoimmun hastalıkları tetikler. Sızdıran bağırsak varlığında uzak dokulara (Ör: Böbrek ve pankreas) mikrobiyal translokasyon gözlenmekte.** III yanlıştır.",
  ["II de doğrudur", "III yanlıştır", "III yanlıştır", "III yanlıştır"], None, K20, a="B", shuf=False)
F(20, "ve pankreas) mikrobiyal translokasyon gözlenmekte.",
  "Sızdıran bağırsağı olan bir hastanın pankreas dokusunda bağırsak kaynaklı mikroorganizma saptanıyor. Bu durum slayta göre nasıl adlandırılır?",
  ["Mikrobiyal translokasyon", "Simbiyoz", "Kolonizasyon direnci", "İmmün homeostaz", "Prebiyotik etki"],
  "**Sızdıran bağırsak varlığında uzak dokulara (Ör: Böbrek ve pankreas) mikrobiyal translokasyon gözlenmekte.**",
  ["Yararlı birlikteliktir", "Koruyucu etkidir", "Normal mikrobiyotanın sonucudur", "Prebiyotikler faydalı bakterileri üretir"], None, K20)

K21 = "DİSBİYOSİS: ORAN BOZULUR, ÇEŞİTLİLİK DÜŞER|Bakteri **oranları değişir** + **çeşitlilik azalır**"
T21 = "Disbiyosiste, mikrobiyotadaki bakterilerin"
F(21, T21,
  "Slayta göre disbiyosiste mikrobiyotada hangi iki değişiklik olur?",
  ["Bakteri oranları değişir, çeşitlilik azalır", "Bakteri oranları sabit kalır, çeşitlilik artar", "Bakteri oranları değişir, çeşitlilik artar",
   "Bakteri oranları sabit kalır, çeşitlilik azalır", "Ne oranlar ne de çeşitlilik değişir"],
  "**Disbiyosiste, mikrobiyotadaki bakterilerin oranları değişir ve çeşitlilik azalır.**",
  ["Ters", "Çeşitlilik azalır", "İkisi de değişir", "Oranlar değişir"], None, K21)
F(21, T21,
  "Slayta göre disbiyosiste mikrobiyotadaki çeşitlilik nasıl değişir?",
  ["Azalır", "Artar", "Değişmez", "Önce artar sonra sabitlenir", "Yalnızca mantarlarda artar"],
  "**Disbiyosiste, mikrobiyotadaki bakterilerin oranları değişir ve çeşitlilik azalır.**",
  ["Ters", "Değişir", "Slaytta yoktur", "Slaytta yoktur"], None, K21)
F(21, T21,
  "Dışkı mikrobiyota analizinde bakteri türü sayısının belirgin azaldığı ve türlerin oranlarının bozulduğu saptanan bir hastadaki tablo slayta göre nasıl adlandırılır?",
  ["Disbiyosis", "Simbiyoz", "İmmün homeostaz", "Kolonizasyon direnci", "Fermentasyon"],
  "**Disbiyosiste, mikrobiyotadaki bakterilerin oranları değişir ve çeşitlilik azalır.**",
  ["Yararlı birlikteliktir", "Normal mikrobiyotanın sonucudur", "Floranın koruyucu etkisidir", "Posanın yıkımıdır"], None, K21)

K22 = "NORMAL → HOMEOSTAZ / DİSBİYOSİS → İMBALANS|**Normal mikrobiyota → immün homeostaz** · **Disbiyosis → immün imbalans** →\n1. **Metabolik sendrom**: obezite, diyabet, insülin direnci, karaciğer hast., inflamasyon durumu\n2. **SSS bozukluğu**: emosyonel disfonksiyon, biliş/ağrı modülasyonu\n3. **Kardiyovasküler**: ateroskleroz"
# ÇIKMIŞ — Arel Dönem II Kurul 1, S76 (DÖÇ-11). Cevap: E
F(22, "Immune ho meo tasis",
  "Aşağıdaki seçeneklerden hangisi, disbiyosisin sonucu değildir?",
  ["Psikiyatrik hastalıklar", "Alerji", "Diabet", "Ateroskleroz", "İmmun homeostaz"],
  "**Şema: Normal microbiota → Immune homeostasis; Abnormal microbiota (Dysbiosis) → Immune imbalance → Metabolic syndrome (obesity, diabetes...), CNS disruption, Cardiovascular diseases (atherosclerosis).** İmmün homeostaz normal mikrobiyotanın sonucudur.",
  ["Geçirgen bağırsak etkisidir (slayt 27); SSS bozukluğu", "Geçirgen bağırsak etkisidir (slayt 27)", "Metabolik sendrom altında", "Kardiyovasküler hastalık altında"],
  "Tuzak: Homeostaz NORMAL mikrobiyotanın ürünüdür.", K22, a="E", tag="fakulte", src="Arel Dönem II Kurul 1, S76 (DÖÇ-11)", shuf=False)
F(22, "Immune ho meo tasis",
  "Slayttaki şemaya göre normal mikrobiyota neye yol açar?",
  ["İmmün homeostaz", "İmmün imbalans", "Metabolik sendrom", "SSS bozukluğu", "Kardiyovasküler hastalık"],
  "**Şema: Normal microbiota → Immune homeostasis.**",
  ["Disbiyosisin sonucudur", "Disbiyosisin sonucudur", "Disbiyosisin sonucudur", "Disbiyosisin sonucudur"], None, K22)
F(22, "Abnormal microbiota",
  "Slayttaki şemaya göre anormal mikrobiyota (disbiyosis) ilk olarak neye yol açar?",
  ["İmmün imbalans", "İmmün homeostaz", "Ateroskleroz", "Obezite", "Emosyonel disfonksiyon"],
  "**Şema: Abnormal microbiota (Dysbiosis) → Immune imbalance → Metabolic syndrome, CNS disruption, Cardiovascular diseases.**",
  ["Normal mikrobiyotanın sonucudur", "İmbalanstan sonraki kardiyovasküler sonuçtur", "İmbalanstan sonraki metabolik sonuçtur", "İmbalanstan sonraki SSS sonucudur"], None, K22)
F(22, "inflammation status",
  "Slayttaki şemada metabolik sendrom başlığı altında hangisi gösterilmemiştir?",
  ["Ateroskleroz", "Obezite", "Diyabet", "İnsülin direnci", "Karaciğer hastalıkları"],
  "**Metabolic syndrome: Obesity, Diabetes, Insulin resistance, Liver diseases, Altered inflammation status. Cardiovascular diseases: Atherosclerosis.**",
  ["Metabolik sendrom altındadır", "Metabolik sendrom altındadır", "Metabolik sendrom altındadır", "Metabolik sendrom altındadır"], None, K22)
F(22, "cognition/pa",
  "Slayttaki şemada SSS bozukluğu (CNS disruption) başlığı altında gösterilenler hangileridir?",
  ["Emosyonel disfonksiyon ve biliş/ağrı modülasyonu", "Obezite, diyabet ve insülin direnci", "Ateroskleroz", "Karaciğer hastalıkları ve değişmiş inflamasyon durumu", "İmmün homeostaz"],
  "**CNS disruption: Emotional dysfunction, cognition/pain modulation.**",
  ["Metabolik sendromdadır", "Kardiyovasküler başlıktadır", "Metabolik sendromdadır", "Normal mikrobiyotanın sonucudur"], None, K22)
F(22, "(Dysbiosis)",
  "Slayttaki şemada kardiyovasküler hastalıklar başlığı altında gösterilen tablo hangisidir?",
  ["Ateroskleroz", "Diyabet", "İnsülin direnci", "Emosyonel disfonksiyon", "Karaciğer hastalıkları"],
  "**Cardiovascular diseases: Atherosclerosis.**",
  ["Metabolik sendromdadır", "Metabolik sendromdadır", "SSS bozukluğundadır", "Metabolik sendromdadır"], None, K22)
F(22, "(Dysbiosis)",
  "Slayttaki şemaya göre disbiyosise bağlı immün imbalansın yol açtığı üç ana grup hangisidir?",
  ["Metabolik sendrom, SSS bozukluğu, kardiyovasküler hastalıklar", "İmmün homeostaz, metabolik sendrom, alerjik hastalıklar",
   "Konjenital anomaliler, travmatik yaralanmalar, zehirlenmeler", "SSS bozukluğu, kemik hastalıkları, anemi", "Kardiyovasküler hastalıklar, kırıklar, katarakt"],
  "**Immune imbalance → Metabolic syndrome; CNS disruption; Cardiovascular diseases.**",
  ["Homeostaz normal mikrobiyotanın sonucudur", "Şemada yoktur", "Kemik ve anemi şemada yoktur", "Şemada yoktur"], None, K22)
F(22, "Abnormal microbiota",
  "Slayttaki şemaya göre aşağıdakilerden hangileri disbiyosisin yol açtığı tablolar arasında gösterilmiştir?\nI. Emosyonel disfonksiyon\nII. Karaciğer hastalıkları\nIII. İmmün homeostaz",
  R3, "**Dysbiosis → Immune imbalance → Metabolic syndrome (... Liver diseases ...), CNS disruption (Emotional dysfunction...).** İmmün homeostaz normal mikrobiyotanın sonucudur.",
  ["II de gösterilmiştir", "III gösterilmemiştir", "III gösterilmemiştir", "III gösterilmemiştir"], None, K22, a="B", shuf=False)
