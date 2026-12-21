# Slayt 43-58: Listeria cinsi, L. monocytogenes özellik/virülans/patogenez/bulaş/klinik/lab
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]

K43 = "LİSTERİA ÇEVREDE: ÇÜRÜYEN BİTKİ-SEBZE-TOPRAK-SU-LAĞIM|**7 tür**: monocytogenes · innocua · ivanovii · welshimeri · seeligeri · grayi · murrayi"
F(43, " Bakteri çevrede yaygın. Saprofitler çürüyen bitkiler, sebzeler,",
  "Slayta göre Listeria saprofitleri nerelerde bulunabilir?",
  ["Çürüyen bitkiler, sebzeler, toprak, su ve lağım", "Yalnızca insan orofarinksi", "Yalnızca domuz ve hindi", "Yalnızca sağlıklı kadın vajen florası", "Yalnızca insan derisi"],
  "**Bakteri çevrede yaygın. Saprofitler çürüyen bitkiler, sebzeler, toprak, su ve lağımda bulunabilir.**",
  ["C. diphtheriae rezervuarı", "Erysipelothrix", "Gardnerella", "Diğer korineler"], None, K43)
F(43, " Yedi tür tanımlanmış:",
  "Slayta göre Listeria cinsinde kaç tür tanımlanmıştır?",
  ["7", "2", "4", "12", "20"],
  "**Yedi tür tanımlanmış.**",
  ["Slaytta yoktur", "C. diphtheriae biyotip sayısıdır", "Slaytta yoktur", "Slaytta yoktur"], None, K43)
F(43, " L. welshimeri",
  "Slayta göre tanımlanan Listeria türleri arasında hangisi yoktur?",
  ["L. pneumophila", "L. innocua", "L. ivanovii", "L. welshimeri", "L. seeligeri"],
  "**L. monocytogenes, L. innocua, L. ivanovii, L. welshimeri, L. seeligeri, L. grayi, L. murrayi.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K43)
F(43, " L. murrayi",
  "Slayta göre tanımlanan Listeria türleri arasında hangisi sayılmıştır?",
  ["L. murrayi", "L. aureus", "L. faecalis", "L. anthracis", "L. vaginalis"],
  "**L. monocytogenes, L. innocua, L. ivanovii, L. welshimeri, L. seeligeri, L. grayi, L. murrayi.**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K43)

K44 = "LİSTERİA: 1-45°C, ODA ISISINDA HAREKETLİ|**1-45°C**, geniş pH, **yüksek tuz** · **G(+) çomak** · **Fakültatif anaerop** · **Katalaz (+)** · Koyun kanlı agarda **dar zonlu beta hemoliz** · **Eskülin hidrolizi (+)** · **Oda ısısında (22-28°C) HAREKETLİ**, **37°C'de HAREKETSİZ** · **CAMP (+)**"
F(44, " Geniş sıcaklık (1oC-45oC) ve pH aralığında ve yüksek tuz",
  "Slayta göre L. monocytogenes hangi sıcaklık aralığında üreyebilir?",
  ["1-45°C", "20-30°C", "35-37°C", "10-20°C", "45-60°C"],
  "**Geniş sıcaklık (1oC-45oC) ve pH aralığında ve yüksek tuz yoğunluğunda üreyebilir.**",
  ["Hareket için verilen aralıktır", "Dar aralıktır", "Slaytta yoktur", "Slaytta yoktur"], None, K44)
F(44, "yoğunluğunda üreyebilir",
  "Slayta göre L. monocytogenes tuz yoğunluğu açısından nasıldır?",
  ["Yüksek tuz yoğunluğunda üreyebilir", "Tuzlu ortamda hiç üreyemez", "Yalnızca %0,9 NaCl'de ürer", "Tuz onu lize eder", "Yalnızca tuzsuz besiyerlerinde üreyebilir"],
  "**Geniş sıcaklık ve pH aralığında ve yüksek tuz yoğunluğunda üreyebilir.**",
  ["Ters", "Geniş aralıklıdır", "Ters", "Vardır"], None, K44)
F(44, " Koyun kanlı agarda dar zonlu beta hemoliz",
  "Slayta göre L. monocytogenes koyun kanlı agarda nasıl bir hemoliz yapar?",
  ["Dar zonlu beta hemoliz", "Geniş zonlu beta hemoliz", "Alfa hemoliz", "Gama hemoliz (hemoliz yok)", "Çift zonlu hemoliz"],
  "**Koyun kanlı agarda dar zonlu beta hemoliz.**",
  ["Dar zonludur", "Betadır", "Beta hemoliz vardır", "Slaytta yoktur"], None, K44)
F(44, " Oda ısında hareketli (22oC-28oC)",
  "Slayta göre L. monocytogenes hangi ısıda hareketlidir?",
  ["Oda ısısında (22-28°C)", "37°C'de", "1°C'de", "45°C'de", "Hiçbir ısıda hareketli değildir"],
  "**Oda ısında hareketli (22oC-28oC); 37oC'de hareketsiz.**",
  ["37°C'de hareketsiz", "Üreme sınırıdır", "Üreme sınırıdır", "Hareketlidir"],
  "Tuzak: ODA ısısında hareketli, 37°C'de HAREKETSİZ.", K44)
F(44, "C'de hareketsiz",
  "Slayta göre L. monocytogenes 37°C'de nasıldır?",
  ["Hareketsiz", "Hareketli", "Üreyemez", "Spor yapar", "Kapsül yapar"],
  "**37oC'de hareketsiz.**",
  ["Oda ısısında hareketli", "1-45°C'de ürer", "Slaytta yoktur", "Slaytta yoktur"], None, K44)
F(44, " Katalaz pozitif",
  "Slayta göre L. monocytogenes katalaz ve eskülin açısından nasıldır?",
  ["Katalaz pozitif, eskülin hidrolizi pozitif", "Katalaz negatif, eskülin hidrolizi negatif", "Katalaz pozitif, eskülin hidrolizi negatif",
   "Katalaz negatif, eskülin hidrolizi pozitif", "İkisi de slaytta verilmemiştir"],
  "**Katalaz pozitif ... Eskülin hidrolizi pozitif.**",
  ["İkisi de pozitif", "Eskülin de pozitif", "Katalaz da pozitif", "Verilmiştir"], None, K44)
F(44, " CAMP testi pozitif",
  "Slayta göre L. monocytogenes'te CAMP testi nasıldır?",
  ["Pozitif", "Negatif", "Değişken", "Yapılamaz", "Slaytta verilmemiştir"],
  "**CAMP testi pozitif.**",
  ["Pozitiftir", "Pozitiftir", "Pozitiftir", "Verilmiştir"], None, K44)
F(44, " Fakültatif anaerop",
  "Slayta göre L. monocytogenes'in oksijen ilişkisi nasıldır?",
  ["Fakültatif anaerop", "Zorunlu aerop", "Zorunlu anaerop", "Mikroaerofil", "Aerotolerant değildir"],
  "**Fakültatif anaerop.**",
  ["Fakültatiftir", "Fakültatiftir", "Slaytta yoktur", "Slaytta yoktur"], None, K44)
F(44, " Gram-pozitif çomak",
  "L. monocytogenes ile ilgili aşağıdakilerden hangisi slayta göre yanlıştır?",
  ["37°C'de hareketli, oda ısısında hareketsizdir", "Gram pozitif çomaktır", "Katalaz pozitiftir",
   "Koyun kanlı agarda dar zonlu beta hemoliz yapar", "CAMP testi pozitiftir"],
  "**Oda ısında hareketli (22oC-28oC); 37oC'de hareketsiz.**",
  ["Doğru", "Doğru", "Doğru", "Doğru"], None, K44)
F(44, " Eskülin hidrolizi pozitif",
  "Buzdolabında uzun süre saklanmış peynirden izole edilen, Gram pozitif çomak morfolojisinde, katalaz pozitif, koyun kanlı agarda dar zonlu beta hemoliz yapan ve oda ısısında hareketli olan bakteri slaytlara göre hangisidir?",
  ["Listeria monocytogenes", "Corynebacterium diphtheriae", "Gardnerella vaginalis", "Erysipelothrix rhusiopathiae", "Arcanobacterium haemolyticum"],
  "**L. monocytogenes: Katalaz pozitif, koyun kanlı agarda dar zonlu beta hemoliz, eskülin hidrolizi pozitif, oda ısında hareketli (22oC-28oC).**",
  ["Hareketsiz, katalaz pozitif ama bu özellikler verilmemiştir", "CO₂'li ortamda üreyen basildir", "Hareket özelliği verilmemiştir", "En sık farenjit yapar"], None, K44)

K45 = "LİSTERİA VİRÜLANS: İnlA/İnlB-ActA-LLO-PLC|**Yüzey proteinleri**: adezinler, **İnternalin A ve B**, **ActA** · **Hemolizinler**: **Listeriolizin O**, **fosfolipaz C** · **Siderofor** → **transferrinden demir** · **Fakültatif hücre içi patojen** → **antikor aracılı öldürmeyi engeller**"
F(45, " Adezinler, İnternalin A ve B, Act A",
  "Slayta göre L. monocytogenes'in yüzey proteinleri hangileridir?",
  ["Adezinler, İnternalin A ve B, Act A", "Listeriolizin O ve fosfolipaz C", "Siderofor ve transferrin", "Tox geni ve EF-2", "İnlA ve LLO"],
  "**Yüzey proteinleri: Adezinler, İnternalin A ve B, Act A.**",
  ["Hemolizinlerdir", "Demir eldesiyle ilgilidir", "C. diphtheriae ile ilgilidir", "LLO hemolizindir"], None, K45)
F(45, " Listeriolizin O, fosfolipaz C",
  "Slayta göre L. monocytogenes'in hemolizinleri hangileridir?",
  ["Listeriolizin O ve fosfolipaz C", "İnternalin A ve B", "Act A ve adezinler", "Siderofor ve üreaz", "Katalaz ve eskülinaz"],
  "**Hemolizinler: Listeriolizin O, fosfolipaz C.**",
  ["Yüzey proteinidir", "Yüzey proteinidir", "Demir eldesi/enzim", "Biyokimyasal testlerdir"], None, K45)
F(45, " Transferrinden demir elde eder.",
  "Slayta göre L. monocytogenes siderofor üretimiyle ne sağlar?",
  ["Transferrinden demir elde eder", "Fagolizozomdan kaçar", "Aktin polimerizasyonunu uyarır", "E-cadherine bağlanır", "Antikor üretimini artırır"],
  "**Siderofor üretimi: Transferrinden demir elde eder.**",
  ["LLO ve fosfolipaz C yapar", "ActA yapar", "İnternalinler yapar", "Slaytta yoktur"], None, K45)
F(45, " Antikor aracılı öldürmeyi engeller.",
  "Slayta göre L. monocytogenes'in fakültatif hücre içi patojen olmasının sonucu nedir?",
  ["Antikor aracılı öldürmeyi engeller", "Spor oluşturur", "Kapsül sentezler", "Toksoit üretir", "Oda ısısındaki hareket yeteneğini kaybeder"],
  "**Fakültatif hücre içi patojen: Antikor aracılı öldürmeyi engeller.**",
  ["Sporsuzdur", "Slaytta yoktur", "Toksoit aşıdır", "Isıyla ilgilidir"], None, K45)

K46 = "LİSTERİA BULAŞ: GIDA + TRANSPLASENTAL|Kontamine gıda (**peynir, sebze**) **sindirim yolu** ile · **Transplasental**/doğumda anneden bebeğe · **Mide asidinin nötralizasyonu** enfeksiyonu **kolaylaştırır** · Mukozal engeli **endositozla** aşar → **kana karışır** → özellikle **MSS ve plasenta**"
F(46, " Mide asidinin nötralize edilmesi enfeksiyon gelişimini",
  "Slayta göre Listeria enfeksiyonunun gelişimini kolaylaştıran durum hangisidir?",
  ["Mide asidinin nötralize edilmesi", "Mide asidinin artması", "Vücut ısısının düşmesi", "Tuz alımının azalması", "Demirin azalması"],
  "**Mide asidinin nötralize edilmesi enfeksiyon gelişimini kolaylaştırır.**",
  ["Ters", "Slaytta yoktur", "Yüksek tuzda ürer", "Transferrinden demir alır"], None, K46)
F(46, " Bakteri mukozal engelini endositoz ile aşar ve kana karışır.",
  "Slayta göre Listeria mukozal engeli nasıl aşar?",
  ["Endositoz ile", "Spor oluşturarak", "Kapsülle örtünerek", "Toksinle mukozayı eriterek", "Flagella ile delerek"],
  "**Bakteri mukozal engelini endositoz ile aşar ve kana karışır.**",
  ["Sporsuzdur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K46)
F(46, " Kana yayılan bakteri özellikle MSS ve plasentaya gider.",
  "Slayta göre kana yayılan Listeria özellikle nereye gider?",
  ["MSS ve plasenta", "Kalp ve böbrek", "Deri ve kulak", "Akciğer ve bronşlar", "Eklem ve kemik"],
  "**Kana yayılan bakteri özellikle MSS ve plasentaya gider.**",
  ["Difteri toksin hedefleridir", "Deri difterisidir", "Slaytta yoktur", "Toksinsiz korine suşlarıdır"], None, K46)
F(46, " Transplasental; doğum esnasında anneden bebeğe bulaşır.",
  "Slayta göre Listeria anneden bebeğe hangi yollarla bulaşır?",
  ["Transplasental ve doğum esnasında", "Yalnızca emzirme ile", "Yalnızca damlacık yoluyla", "Yalnızca deri temasıyla", "Yalnızca kan transfüzyonuyla"],
  "**Transplasental; doğum esnasında anneden bebeğe bulaşır.**",
  ["Slaytta yoktur", "C. diphtheriae bulaşıdır", "C. diphtheriae bulaşıdır", "Slaytta yoktur"], None, K46)

K47 = "HÜCREDEN HÜCREYE: BAĞIŞIKLIKTAN KAÇIŞ|Bir hücreden diğerine **antikor, kompleman veya PNL'ye maruz kalmadan** hareket eder"
F(47, "diğer bir hücreye antikorlar,",
  "Slayta göre L. monocytogenes bir hücreden diğerine nasıl geçer?",
  ["Antikor, kompleman veya PNL hücrelerine maruz kalmaksızın", "Kan dolaşımına çıkarak ve antikorlarla karşılaşarak", "Yalnızca ölü hücreler arasından",
   "Spor halinde geçerek", "Yalnızca makrofaj içinde kalarak"],
  "**L.monocytogenes bir hücreden diğer bir hücreye antikorlar, kompleman veya PNL hücrelere maruz bırakılmaksızın hareket edebilir.**",
  ["Ters", "Slaytta yoktur", "Sporsuzdur", "Epitel, makrofaj ve hepatositlere girer"], None, K47)

K48 = "GİRİŞ: GİS → İnlA/İnlB + E-CADHERİN|**Gastrointestinal kanal** yolu ile girer · Yüzey proteinleri **InlA ve InlB** · Epitel hücresindeki **E-cadherin** ile etkileşir → **fagositozu uyarır** · Fagolizozomda **düşük pH** → **LLO + iki farklı fosfolipaz C** üretimini **tetikler**"
F(48, " Vücuda gastrointestinal kanal yolu ile girer.",
  "Slayta göre L. monocytogenes vücuda hangi yolla girer?",
  ["Gastrointestinal kanal", "Solunum yolu", "Deri teması", "Genital yol", "Konjunktiva"],
  "**Vücuda gastrointestinal kanal yolu ile girer.**",
  ["C. diphtheriae yoludur", "Deri difterisi/erizipeloid", "Slaytta yoktur", "Anton testinde kullanılır"], None, K48)
F(48, " İnternalinler reseptörleri epitel hc.leri üzerindeki E-cadherin",
  "Slayta göre internalinler epitel hücreleri üzerindeki hangi molekülle etkileşir?",
  ["E-cadherin", "HB-EGF", "Transferrin", "Aktin", "Fibronektin"],
  "**İnternalinler reseptörleri epitel hc.leri üzerindeki E-cadherin ile etkileşime geçerek fagositozu uyarır.**",
  ["Difteri toksini reseptörüdür", "Siderofor demiri oradan alır", "ActA aktini uyarır", "Slaytta yoktur"], None, K48)
F(48, "ile etkileşime geçerek fagositozu uyarır.",
  "Slayta göre internalinlerin E-cadherin ile etkileşiminin sonucu nedir?",
  ["Fagositozun uyarılması", "Fagolizozomun lizisi", "Aktin polimerizasyonu", "Filopod oluşumu", "Siderofor üretimi"],
  "**İnternalinler ... E-cadherin ile etkileşime geçerek fagositozu uyarır.**",
  ["LLO ve PLC yapar", "ActA yapar", "Membrana itilmeyle olur", "Demir eldesiyle ilgilidir"], None, K48)
F(48, " Fagolizozom içerisinde, düşük pH bakterinin listeriolizin O ve iki",
  "Slayta göre fagolizozom içindeki düşük pH neyi tetikler?",
  ["Listeriolizin O ve iki farklı fosfolipaz C üretimini", "Yüzey proteinleri İnternalin A ve B üretimini", "Act A üretimini", "Siderofor üretimini", "Spor oluşumunu"],
  "**Fagolizozom içerisinde, düşük pH bakterinin listeriolizin O ve iki farklı fosfolipaz C enzimini üretmesini tetikler.**",
  ["Giriş aşamasındadır", "Aktin aşamasındadır", "Demir eldesidir", "Sporsuzdur"], None, K48)

K49 = "KAÇIŞ VE İTİLME: LLO+PLC → SİTOPLAZMA, ActA → AKTİN|**LLO + fosfolipaz C** → fagolizozom membranını **lizise uğratır** → **sitoplazmaya kaçış** · Çoğalır, **hücre membranına** hareket · **ActA** → konak hücrede **aktin polimerizasyonunu** uyarır → bakteriyi **membrana iter**"
F(49, " Listeriolizin O ve fosfolipaz C; fagolizozom membranını lizise",
  "Slayta göre listeriolizin O ve fosfolipaz C ne yapar?",
  ["Fagolizozom membranını lizise uğratıp sitoplazmaya kaçışı sağlar", "Aktin polimerizasyonunu uyarır", "E-cadherine bağlanır",
   "Transferrinden demir alır", "Filopodların komşu epitel hücreleri tarafından alınmasını sağlar"],
  "**Listeriolizin O ve fosfolipaz C; fagolizozom membranını lizise uğratır ve bakterilerin epitel hc.nin sitoplazmasına kaçmasını sağlar.**",
  ["ActA yapar", "İnternalinler yapar", "Siderofor yapar", "Filopod aşamasıdır"], None, K49)
F(49, " Diğer yüzey proteini olan Act A konak hücredeki aktin",
  "Slayta göre Act A'nın işlevi nedir?",
  ["Konak hücrede aktin polimerizasyonunu uyarıp bakteriyi membrana itmek", "Fagolizozom membranını lizise uğratıp sitoplazmaya kaçmak", "E-cadherine bağlanmak",
   "Transferrinden demir elde etmek", "Antikor üretimini baskılamak"],
  "**Diğer yüzey proteini olan Act A konak hücredeki aktin polimerizasyonunu uyarır ve bakterileri hücre membranına iter.**",
  ["LLO ve PLC yapar", "İnternalinler yapar", "Siderofor yapar", "Hücre içi yaşamla ilgilidir"], None, K49)
F(49, "polimerizasyonunu uyarır ve bakterileri hücre membranına iter.",
  "Slayta göre Listeria sitoplazmaya kaçtıktan sonra ne yapar?",
  ["Çoğalır ve hücre membranına doğru hareket eder", "Spor oluşturup bekler", "Kapsül sentezler", "Fagolizozoma geri döner", "Hemen hücreyi lize edip dışarı çıkar"],
  "**Mo.lar çoğalır ve sonra hc. membranına hareket ederler.**",
  ["Sporsuzdur", "Kapsül bilgisi yoktur", "Ters", "Filopodlarla komşu hücreye geçer"], None, K49)

K50 = "FİLOPOD DÖNGÜSÜ|Membrana itilme → **uzun çıkıntılar = filopodlar** · Filopodlar **epitel hc., makrofaj ve hepatositler** tarafından içeri alınır · Bakteriler **dışarı salınır, döngü tekrarlanır**"
F(50, "(filopodlar) oluşmasına neden olur.",
  "Slayta göre bakterinin konak hücre membranına doğru itilmesi sonucu ne oluşur?",
  ["Filopod adı verilen uzun çıkıntılar", "Spor", "Kapsül", "Uçlarda yerleşen metakromatik granüller", "Psödomembran"],
  "**Konak hücre membranına doğru itilme bakterilerde uzun çıkıntıların (filopodlar) oluşmasına neden olur.**",
  ["Sporsuzdur", "Kapsülsüzdür", "C. diphtheriae bulgusudur", "Difteri bulgusudur"], None, K50)
F(50, " Bu filopodlar etrafta bulunan epitel",
  "Slayta göre filopodlar hangi hücreler tarafından içeri alınır?",
  ["Epitel hücreleri, makrofajlar ve hepatositler", "Yalnızca nötrofiller", "Yalnızca eritrositler", "Yalnızca antikor üreten B lenfositleri", "Yalnızca trombositler"],
  "**Bu filopodlar etrafta bulunan epitel hc.ler, makrofajlar ve hepatositler tarafından içeri alınır.**",
  ["PNL'ye maruz kalmadan hareket eder", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K50)
F(50, " Bakteriler dışarıya salınır ve döngü",
  "Slayta göre filopodlar komşu hücrelerce alındıktan sonra ne olur?",
  ["Bakteriler dışarıya salınır ve döngü tekrarlanır", "Bakteriler ölür", "Bakteriler spor haline geçer", "Döngü sonlanır", "Bakteriler kana karışmadan temizlenir"],
  "**Bakteriler dışarıya salınır ve döngü tekrarlanır.**",
  ["Ters", "Sporsuzdur", "Tekrarlanır", "Kana karışır"], None, K50)

K51 = "KAYNAK: AZ PİŞMİŞ ET-SÜT/PEYNİR-ÇİĞ SEBZE + BUZDOLABI|Kontamine besin: **az pişmiş et**, **kontamine süt-peynir**, **yıkanmamış çiğ sebze** · **Az sayıda** mo. içeren besin **buzdolabında uzun saklamada aşırı kontamine** hale gelir · Anneden bebeğe **intrauterin veya doğum sırasında**"
F(51, " Az pişmiş et",
  "Slayta göre Listeria enfeksiyonunun besin kaynakları arasında hangisi yoktur?",
  ["Kaynatılmış içme suyu", "Az pişmiş et", "Kontamine süt-peynir", "Yıkanmamış çiğ sebze", "Buzdolabında uzun saklanmış besinler"],
  "**Kontamine besinin tüketilmesi: Az pişmiş et, Kontamine süt-peynir, Yıkanmamış çiğ sebze.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K51)
F(51, " Az sayıda mikroorganizma içeren besinler buzdolabındaki uzun",
  "Slayta göre az sayıda mikroorganizma içeren besinler buzdolabında uzun süre saklandığında ne olur?",
  ["Aşırı derecede kontamine hale gelebilir", "Tamamen steril hale gelir", "Bakteri sayısı azalır", "Bakteri spor haline geçer", "Bakteri oda ısısındaki hareketini kaybeder"],
  "**Az sayıda mikroorganizma içeren besinler buzdolabındaki uzun saklama süresinde aşırı derecede kontamine hale gelebilir.**",
  ["Ters", "Ters; 1°C'de bile ürer", "Sporsuzdur", "Slaytta yoktur"], None, K51)
F(51, " Anneden bebeğe intrauterin veya doğum sırasında",
  "Slayta göre Listeria anneden bebeğe ne zaman bulaşır?",
  ["İntrauterin veya doğum sırasında", "Yalnızca gebelik öncesi", "Yalnızca emzirme döneminde", "Yalnızca doğumdan bir ay sonra", "Bulaşmaz"],
  "**Anneden bebeğe intrauterin veya doğum sırasında.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Bulaşır"], None, K51)

K52 = "GEBELİKTE 17 KAT|**Hamilelerde risk 17 kat** artar · Genellikle **bakteriyemi**: **ateş, kas ağrısı, sırt ağrısı, baş ağrısı, artralji** · **Abortus** ile sonuçlanabilir · Anneden fetüse geçen → **granülomatozis infantiseptika** · **Birden fazla organda çoklu apse**"
F(52, " Hamilelerde Listeria enfeksiyon riski 17 kat artar.",
  "Slayta göre hamilelerde Listeria enfeksiyon riski kaç kat artar?",
  ["17 kat", "2 kat", "5 kat", "50 kat", "100 kat"],
  "**Hamilelerde Listeria enfeksiyon riski 17 kat artar.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K52)
F(52, "ağrısı, sırt ağrısı, baş ağrısı ve artralji semptomları ile seyreder.",
  "Slayta göre Listeria bakteriyemisinin semptomları hangileridir?",
  ["Ateş, kas ağrısı, sırt ağrısı, baş ağrısı ve artralji", "Ses kısıklığı ve sert öksürük", "Kötü kokulu vajinal akıntı",
   "Parmakta ağrılı morumsu lezyon", "Kıvrım yerlerinde kırmızımsı-kahve renkli yamalar"],
  "**Listeria enfeksiyonu genellikle bakteriyemi şeklinde; ateş, kas ağrısı, sırt ağrısı, baş ağrısı ve artralji semptomları ile seyreder.**",
  ["Larinks difterisi", "Bakteriyel vajinoz", "Erizipeloid", "Eritrazma"], None, K52)
F(52, "granulomatosis infantiseptica denen ağır klinik tabloyu",
  "Slayta göre anneden fetüse geçen Listeria bebeklerde hangi tabloyu oluşturur?",
  ["Granülomatozis infantiseptika", "Kuş palazı", "Eritrazma", "Erizipeloid", "Bakteriyel vajinoz"],
  "**Anneden fetüse geçen Listeria, bebeklerde çok ağır olan ve granulomatosis infantiseptica denen ağır klinik tabloyu oluşturur.**",
  ["Boğaz difterisidir", "C. minutissimum", "Erysipelothrix", "Gardnerella"], None, K52)
F(52, " Birden fazla organda çoklu apse şeklinde görülür.",
  "Slayta göre granülomatozis infantiseptika nasıl görülür?",
  ["Birden fazla organda çoklu apse şeklinde", "Tek organda tek apse şeklinde", "Yalnızca deride ülser şeklinde", "Yalnızca boğazda membran şeklinde", "Yalnızca eklemde şişlik şeklinde"],
  "**Birden fazla organda çoklu apse şeklinde görülür.**",
  ["Çoklu ve birden fazla organda", "Slaytta yoktur", "Difteri bulgusudur", "Slaytta yoktur"], None, K52)
F(52, "Enfeksiyon abortus ile sonuçlanabilir.",
  "Slayta göre gebede Listeria enfeksiyonu neyle sonuçlanabilir?",
  ["Abortus", "Kalıcı bağışıklık", "Boğa boynu", "Böbrek taşı", "Keratokonjunktivit"],
  "**Enfeksiyon abortus ile sonuçlanabilir.**",
  ["Slaytta yoktur", "Difteri bulgusudur", "C. urealyticum", "Anton testi bulgusudur"], None, K52)

K53 = "ERİŞKİNDE EN SIK BAKTERİYEMİ, SONRA MENENJİT|Enfeksiyon **bakterinin virülansı + konağın hücresel bağışık yanıt düzeyi** ile ilişkili · Yetişkinde **en sık bakteriyemi**, onu **menenjit** izler"
F(53, " Enfeksiyonlar bakterinin virülansı ve konağın hücresel bağışık",
  "Slayta göre Listeria enfeksiyonları neyle ilişkilidir?",
  ["Bakterinin virülansı ve konağın hücresel bağışık yanıt düzeyi", "Bakterinin spor sayısı", "Konağın kan grubu", "Mevsim ve coğrafya", "Yalnızca antikor aracılı bağışık yanıtın gücü ve süresi"],
  "**Enfeksiyonlar bakterinin virülansı ve konağın hücresel bağışık yanıt düzeyi ile ilişkilidir.**",
  ["Sporsuzdur", "Slaytta yoktur", "Slaytta yoktur", "Antikor aracılı öldürmeyi engeller"], None, K53)
F(53, " Yetişkinlerde bakteriyemi en sık görülen klinik tablodur ve",
  "Slayta göre yetişkinlerde en sık görülen Listeria klinik tablosu hangisidir?",
  ["Bakteriyemi", "Menenjit", "Gastroenterit", "Endokardit", "Osteomiyelit"],
  "**Yetişkinlerde bakteriyemi en sık görülen klinik tablodur ve bunu menenjit izler.**",
  ["İkinci sıradadır", "Slaytta yoktur", "Toksinsiz korine suşlarında", "Toksinsiz korine suşlarında"], None, K53)
F(53, "bunu menenjit izler.",
  "Slayta göre yetişkinlerde Listeria'nın en sık görülen klinik tablosunu hangisi izler?",
  ["Menenjit", "Bakteriyemi", "Erizipeloid", "Eritrazma", "Farenjit"],
  "**Yetişkinlerde bakteriyemi en sık görülen klinik tablodur ve bunu menenjit izler.**",
  ["En sık olandır", "Erysipelothrix", "C. minutissimum", "Arcanobacterium"], None, K53)

K54 = "LİSTERİOZ ÖRNEĞİ KLİNİĞE GÖRE|**Kan · kemik iliği · BOS · idrar · vajinal akıntı/sürüntü · plasenta, kordon kanı, mekonyum**"
F(54, "Listerioz tanısında örnek, kliniğe göre seçilir.",
  "Slayta göre listerioz tanısında örnek neye göre seçilir?",
  ["Kliniğe göre", "Hastanın yaşına göre", "Mevsime göre", "Besiyerine göre", "Boyama yöntemine göre"],
  "**Listerioz tanısında örnek, kliniğe göre seçilir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K54)
F(54, " Plasenta, kordon kanı, mekonyum",
  "Slayta göre listerioz tanısında kullanılan örnekler arasında hangisi yoktur?",
  ["Boğaz sürüntüsü", "Kemik iliği", "BOS", "Vajinal akıntı veya sürüntü", "Plasenta, kordon kanı, mekonyum"],
  "**Kan, Kemik iliği, BOS, İdrar, Vajinal akıntı veya sürüntü, Plasenta, kordon kanı, mekonyum.** Boğaz sürüntüsü difteri örneğidir (slayt 25).",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K54)

K55 = "+4°C 1-2 GÜN = SOĞUK ZENGİNLEŞTİRME|Örnekler **+4°C'de 1-2 gün** tutulup ekilirse **izolasyon şansı artar** · Gram boyamada **değişkenlik**: **difteroid, kok veya diplokok** görünüm"
F(55, " Örnekler +4°C’de 1-2 gün tutulur",
  "Slayta göre listerioz örnekleri kaç derecede ve ne kadar tutulursa izolasyon şansı artar?",
  ["+4°C'de 1-2 gün", "37°C'de 1-2 saat", "-20°C'de 1 hafta", "22°C'de 1 ay", "45°C'de 1 gün"],
  "**Örnekler +4°C'de 1-2 gün tutulur sonra bsy.lerine ekilirse izolasyon şansı artar.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K55)
F(55, "yaymalarda Gram boyama",
  "Slayta göre klinik örnek yaymalarında Listeria'nın Gram boyanması nasıldır?",
  ["Değişkenlik gösterir", "Her zaman tipik Gram pozitif çomaktır", "Her zaman Gram negatiftir", "Hiç boyanmaz", "Aside dirençli boyanır"],
  "**Klinik örneklerden hazırlanan yaymalarda Gram boyama değişkenlik gösterir.**",
  ["Değişkendir", "Gram pozitiftir", "Boyanır", "C. diphtheriae'de de boyanmaz"], None, K55)
F(55, "difteroid, kok veya diplokok",
  "Slayta göre Listeria klinik örnek yaymalarında hangi görünümlerde olabilir?",
  ["Difteroid, kok veya diplokok", "Yalnızca uzun filamanlı", "Yalnızca golf sopası", "Yalnızca spor içeren çomak", "Yalnızca clue cell"],
  "**...bakteriler difteroid, kok veya diplokok görünümdedir.**",
  ["Erysipelothrix morfolojisidir", "C. diphtheriae morfolojisidir", "Sporsuzdur", "Gardnerella bulgusudur"], None, K55)
F(55, "sonra bsy.lerine ekilirse izolasyon",
  "BOS örneğinden Listeria izolasyon şansını artırmak için slayta göre ne yapılır?",
  ["Örnek +4°C'de 1-2 gün tutulup sonra besiyerine ekilir", "Örnek 37°C'de bir ay süreyle bekletildikten sonra ekilir", "Örnek formalinle muamele edilir",
   "Örnek %10 KOH ile karıştırılır", "Örnek doğrudan kobaya verilir"],
  "**Örnekler +4°C'de 1-2 gün tutulur sonra bsy.lerine ekilirse izolasyon şansı artar.**",
  ["Toksoit hazırlığıdır", "Toksoit hazırlığıdır", "Amin testidir", "Difteri in vivo deneyidir"], None, K55)

K58 = "LİSTERİA İLERİ TANI: DFA + ANTON + MOLEKÜLER|**DFA** · **Anton testi**: tavşan/kobay **konjunktivasına** → **3-5 günde keratokonjunktivit** · **PCR, LCR, RFLP**"
F(58, "Anton testi",
  "Slayta göre Anton testi nasıl yapılır?",
  ["Tavşan veya kobay konjunktivasına verilerek", "Kobay deri altına verilerek", "Filtre kağıdı yerleştirilerek", "%10 KOH eklenerek", "Kanlı agarda şeride dik ekim yapılarak"],
  "**Anton testi: Tavşan veya kobayın konjunktivasına verildiğinde 3-5 gün içinde keratokonjunktivit gelişir.**",
  ["Difteri in vivo deneyidir", "Elek testidir", "Amin testidir", "CAMP/Elek ekimidir"], None, K58)
F(58, "keratokonjunktivit",
  "Slayta göre Anton testinde kaç gün içinde keratokonjunktivit gelişir?",
  ["3-5 gün", "1 gün", "4 hafta", "2-3 ay", "18-24 saat"],
  "**...3-5 gün içinde keratokonjunktivit gelişir.**",
  ["Slaytta yoktur", "Toksoit hazırlama süresidir", "Slaytta yoktur", "Elek testi okuma saatleridir"], None, K58)
F(58, "RFLP",
  "Slayta göre Listeria tanısında kullanılan moleküler yöntemler arasında hangisi sayılmıştır?",
  ["RFLP", "PFGE ribotiplendirme", "Elek testi", "Schick testi", "Amin testi"],
  "**PCR, LCR, RFLP.**",
  ["C. diphtheriae için verilmiştir", "C. diphtheriae toksijenite testidir", "C. diphtheriae alerjik testidir", "Gardnerella testidir"], None, K58)
