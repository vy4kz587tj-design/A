# slayt 19-36: enfeksiyon zinciri, etkenler, genel özellikler
K19 = "ZİNCİR = 'E-R-Ç-T-G-D'|**E**tken → **R**ezervuar → **Ç**ıkış → **T**aşınma → **G**iriş → **D**uyarlılık. Kod: '**Erken Ramazan Çıkınca Tatile Giden Dayı**'."
F(19, "Etken kaynağı (rezervuar)",
  "Enfeksiyon zincirinin halkaları doğru sırayla hangi seçenekte verilmiştir?",
  ["Etken – rezervuar – kaynaktan çıkış – taşınma – giriş – duyarlılık",
   "Rezervuar – etken – taşınma – kaynaktan çıkış – giriş – duyarlılık",
   "Etken – kaynaktan çıkış – rezervuar – giriş – taşınma – duyarlılık",
   "Duyarlılık – giriş – taşınma – kaynaktan çıkış – rezervuar – etken",
   "Etken – rezervuar – giriş – taşınma – kaynaktan çıkış – duyarlılık"],
  "**Enfeksiyon Zinciri: Etken, Etken kaynağı (rezervuar), Kaynaktan çıkış, Yeni konağa taşınma (bulaşma), Yeni konağa giriş, Yeni konağın duyarlılığı.**",
  ["Etken önce gelir; rezervuar ikinci halkadır", "Rezervuar, kaynaktan çıkıştan önce gelir",
   "Sıra tersten yazılmıştır", "Taşınma girişten önce gelir"],
  "Tuzak: Taşınma ile giriş sırasını karıştırmak.", K19, shuf=False)
F(19, "Yeni konağın duyarlılığı",
  "Enfeksiyon zincirinin son halkası hangisidir?",
  ["Yeni konağın duyarlılığı", "Yeni konağa giriş", "Yeni konağa taşınma", "Kaynaktan çıkış", "Etken"],
  "**Enfeksiyon Zinciri: ... Yeni konağa giriş, Yeni konağın duyarlılığı.** Son halka duyarlılıktır.",
  ["Sondan bir önceki halkadır", "Dördüncü halkadır", "Üçüncü halkadır", "İlk halkadır"], None, K19)
F(19, "Yeni konağa taşınma (bulaşma)",
  "Aşağıdakilerden hangisi enfeksiyon zincirinin halkalarından biri değildir?",
  ["Bakteri interferens", "Etken", "Kaynaktan çıkış", "Yeni konağa taşınma", "Yeni konağın duyarlılığı"],
  "**Enfeksiyon Zinciri: Etken, Etken kaynağı (rezervuar), Kaynaktan çıkış, Yeni konağa taşınma (bulaşma), Yeni konağa giriş, Yeni konağın duyarlılığı.** Bakteri interferens normal floranın koruyucu etkisidir.",
  ["1. halkadır", "3. halkadır", "4. halkadır", "6. halkadır"], None, K19)
F(19, "Etken kaynağı (rezervuar)",
  "Enfeksiyon zincirinde etkenden hemen sonra gelen halka hangisidir?",
  ["Etken kaynağı (rezervuar)", "Yeni konağa giriş", "Kaynaktan çıkış", "Yeni konağa taşınma", "Yeni konağın duyarlılığı"],
  "**Enfeksiyon Zinciri: Etken → Etken kaynağı (rezervuar) → Kaynaktan çıkış → ...**",
  ["Beşinci halkadır", "Üçüncü halkadır", "Dördüncü halkadır", "Altıncı halkadır"], None, K19)

K21 = "ETKENİN 6 SİLAHI: 'PaVi-ToEn-TrAn'|**Pa**tojen olmak, **Vi**rülans · **To**ksijenite, **En**feksiyözite (bulaşıcılık) · **Tr**opizm (yönelim), **An**tijenite. Etken = ajan = mo. = mikrop; bakteriye **riketsiya + klamidya dahil**."
F(21, "1. Etken (Enfeksiyon ajanı = Mikroorganizma = Mikrop):",
  "Slayta göre 'etken' teriminin eş anlamlıları arasında hangisi yoktur?",
  ["Vektör", "Enfeksiyon ajanı", "Mikroorganizma", "Mikrop", "Hepsi eş anlamlıdır"],
  "**1. Etken (Enfeksiyon ajanı = Mikroorganizma = Mikrop).** Vektör taşıyıcı canlıdır.",
  ["Eş anlamlıdır", "Eş anlamlıdır", "Eş anlamlıdır", "Vektör eş anlamlı değildir"], None, K21, shuf=False)
F(21, "•Virüs, bakteri (riketsiya, klamidya dahil), mantar ve parazitler.",
  "Etkenler sayılırken slaytta bakteri grubuna dahil edildiği belirtilenler hangileridir?",
  ["Riketsiya ve klamidya", "Prion ve viroid", "Maya ve küf", "Helmint ve artropot", "Protozoon ve amip"],
  "**Virüs, bakteri (riketsiya, klamidya dahil), mantar ve parazitler.**",
  ["Prion ve viroid aselüler etkenlerdir", "Maya ve küf mantar şekilleridir",
   "Helmint ve artropot çok hücreli parazitlerdir", "Protozoon tek hücreli parazittir"], None, K21)
F(21, "• hastalık yapma özellikleri ve",
  "Slayta göre enfeksiyon etkenlerinin birbirinden farklı olmasının nedenleri arasında hangisi yoktur?",
  ["Boyutlarının aynı olması", "Yapıları", "Hastalık yapma özellikleri", "Farklı kolonize olabilme özellikleri", "Hiçbiri"],
  "**Enfeksiyon etkenleri: Yapıları, hastalık yapma özellikleri ve birbirlerinden farklı kolonize olabilme özelliklerinden dolayı farklıdır.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Boyutların aynı olması bir neden değildir"], None, K21, shuf=False)
F(21, "Etkende bulunabilecek özellikler:",
  "Aşağıdakilerden hangisi slaytta etkende bulunabilecek özellikler arasında sayılmamıştır?",
  ["Bakteri interferens", "Virülans", "Toksijenite", "Tropizm", "Antijenite"],
  "**Etkende bulunabilecek özellikler: Patojen olmak, Virülans, Toksijenite, Enfeksiyözite (enfektivite, bulaşıcılık), Tropizm (yönelim), Antijenite.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"],
  "Tuzak: İnterferens etkenin değil, normal floranın özelliğidir.", K21)
F(21, "• Tropizm (yönelim)",
  "Slaytta etken özellikleri ile parantez içindeki karşılıkları eşleştirmelerinden hangisi doğrudur?",
  ["Tropizm – yönelim", "Tropizm – bulaşıcılık", "Enfeksiyözite – yönelim", "Antijenite – bulaşıcılık", "Virülans – yönelim"],
  "**Enfeksiyözite (enfektivite, bulaşıcılık), Tropizm (yönelim).**",
  ["Bulaşıcılık enfeksiyözitenin karşılığıdır", "Yönelim tropizmin karşılığıdır",
   "Antijenite immün cevap özelliğidir", "Virülansın parantezli karşılığı verilmemiştir"], None, K21)

K22 = "BOYUT MERDİVENİ: 5 – 300 – 2000|**Aselüler**: prion **<5**, viroid **<5**, virüs **20-300 nm** · **Prokaryot 200-2000 nm** (klamidya, mikoplazma, riketsiya, bakteri) · **Ökaryot >2000 nm** (maya, protozoon). Çok hücreli: **küf, helmint, artropot**. 1 nm = **10⁻⁹ m**."
F(22, "1. Aselüler (Hücresiz)",
  "Aşağıdakilerden hangisi aselüler (hücresiz) enfeksiyon etkenlerinden biri değildir?",
  ["Klamidya", "Prion", "Viroid", "Virüs", "Hepsi aselülerdir"],
  "**1. Aselüler (Hücresiz): Prion, Viroid, Virüs. 2. Tek hücreliler: Prokaryotlar ... Klamidya ...**",
  ["Aselülerdir", "Aselülerdir", "Aselülerdir", "Klamidya tek hücreli prokaryottur"], None, K22, shuf=False)
F(22, "Virüs (20 - 300nm)",
  "Slayta göre virüslerin boyutu hangi aralıktadır?",
  ["20 – 300 nm", "<5 nm", "200 – 2000 nm", ">2000 nm", "5 – 20 nm"],
  "**Virüs (20 - 300nm).**",
  ["<5 nm prion ve viroid içindir", "200-2000 nm prokaryotlar içindir", ">2000 nm ökaryotlar içindir", "Slaytta bu aralık yoktur"], None, K22)
F(22, "Prion (<5nm)",
  "Slayttaki sınıflamada boyutu 5 nm'den küçük olarak verilen etkenler hangileridir?",
  ["Prion ve viroid", "Virüs ve prion", "Klamidya ve riketsiya", "Mikoplazma ve virüs", "Viroid ve virüs"],
  "**Prion (<5nm), Viroid (<5nm), Virüs (20 - 300nm).**",
  ["Virüs 20-300 nm'dir", "Bunlar 200-2000 nm prokaryotlardır", "Mikoplazma prokaryot, virüs 20-300 nm", "Virüs 20-300 nm'dir"], None, K22)
F(22, "Prokaryotlar (200 – 2000nm)",
  "Slayta göre prokaryotların ve ökaryotların boyutları hangi seçenekte doğru verilmiştir?",
  ["Prokaryot 200-2000 nm; ökaryot >2000 nm", "Prokaryot 20-300 nm; ökaryot 200-2000 nm",
   "Prokaryot >2000 nm; ökaryot 200-2000 nm", "Prokaryot <5 nm; ökaryot 20-300 nm", "Prokaryot 200-2000 nm; ökaryot <5 nm"],
  "**Prokaryotlar (200 – 2000nm) ... Ökaryotlar (>2000nm).**",
  ["20-300 nm virüslerin boyutudur", "Boyutlar ters verilmiştir", "<5 nm prion/viroid boyutudur", "Ökaryotlar >2000 nm'dir"], None, K22)
F(22, "Mantarlar (Küf mantarı)",
  "Slayttaki sınıflamada mantarlar için hangi eşleştirme doğrudur?",
  ["Maya mantarı – tek hücreli; küf mantarı – çok hücreli", "Maya mantarı – çok hücreli; küf mantarı – tek hücreli",
   "Maya ve küf mantarı – aselüler", "Maya ve küf mantarı – prokaryot", "Küf mantarı – tek hücreli ökaryot"],
  "**2. Tek hücreliler ... Ökaryotlar: Mantarlar (Maya mantarı) ... 3. Çok hücreliler: Mantarlar (Küf mantarı).**",
  ["Ters verilmiştir", "Mantarlar hücreli canlılardır", "Mantarlar ökaryottur", "Küf çok hücrelidir"], None, K22)
F(22, "Parazitler (Helmint ve",
  "Slayttaki sınıflamada çok hücreliler arasında yer alan parazitler hangileridir?",
  ["Helmint ve artropot", "Protozoon ve helmint", "Yalnız protozoon", "Riketsiya ve klamidya", "Prion ve viroid"],
  "**3. Çok hücreliler: Mantarlar (Küf mantarı), Parazitler (Helmint ve Artropot), Bitkiler, Hayvanlar.**",
  ["Protozoon tek hücreli ökaryottur", "Protozoon tek hücrelidir", "Riketsiya ve klamidya prokaryottur", "Prion ve viroid aselülerdir"], None, K22)
F(22, "1 nanometre (nm)= 10-9m",
  "Slayta göre 1 nanometre kaç metredir?",
  ["10⁻⁹ m", "10⁻⁶ m", "10⁻³ m", "10⁻¹² m", "10⁻² m"],
  "**1 nanometre (nm) = 10⁻⁹ m; 1 mikrometre (µm) = 10⁻⁶ m.**",
  ["10⁻⁶ m mikrometredir", "Slaytta 10⁻³ m geçmez", "Slaytta 10⁻¹² m geçmez", "Slaytta 10⁻² m geçmez"],
  "Tuzak: Nanometre ile mikrometreyi karıştırmak.", K22)

K23 = "PRİON = 'PROTEİN BOZULMUŞ, KİMSE GÖRMÜYOR'|**Pro**tein + **in**fectious: **nükleik asit YOK**, normal konak proteininin **mutasyon/konformasyon** değişmiş formu. **Isı + dezenfektan + radyasyona dirençli**. **İmmün yanıt YOK ama bulaşır** → **sinir sistemi**: ailesel ölümcül uykusuzluk, deli dana."
F(23, "Kelime anlamı ‘’protein benzeri yapıda küçük enfeksiyöz",
  "'Protein benzeri yapıda küçük enfeksiyöz partikül' anlamına gelen etken hangisidir?",
  ["Prion", "Viroid", "Virüs", "Mikoplazma", "Riketsiya"],
  "**Etken: PRİON ... Kelime anlamı ‘protein benzeri yapıda küçük enfeksiyöz partikül’.**",
  ["Viroid protein yapısı olmayan RNA'dır", "Virüs nükleik asit + protein kılıftır",
   "Mikoplazma tek hücreli prokaryottur", "Riketsiya tek hücreli prokaryottur"], None, K23)
F(23, "partikül’’. Prion, normal bir konak proteininin mutasyona veya",
  "Prion slaytta nasıl tanımlanmıştır?",
  ["Normal bir konak proteininin mutasyona ya da konformasyonel değişikliğe uğramış formu",
   "Bitki hücrelerinde hastalık yapan ve üreyebilen çıplak bir RNA molekülü",
   "Nükleik asit ve onu saran protein kılıftan oluşan en küçük canlı",
   "Bakterilerden küçük, virüslerden büyük, elektron mikroskobuyla görülen etken",
   "Konakta yüksek düzeyde salgısal IgA yanıtı oluşturan küçük protein"],
  "**Prion, normal bir konak proteininin mutasyona veya konformasyonel (şekilsel) değişikliğe uğramış formudur.**",
  ["Bu viroid tanımıdır", "Bu virüs tanımıdır", "Bu riketsiya/mikoplazma/klamidya grubunu anlatır", "Prion immün yanıt oluşturmaz"], None, K23)
F(23, "Nükleik asit (DNA, RNA) yok, en küçük virüslerden çok daha",
  "Prionların yapısı ile ilgili hangisi doğrudur?",
  ["Nükleik asit içermez", "Yalnız RNA içerir", "Yalnız DNA içerir", "Hem DNA hem RNA içerir", "Protein içermez"],
  "**Nükleik asit (DNA, RNA) yok, en küçük virüslerden çok daha küçük protein.**",
  ["Yalnız RNA içeren viroiddir", "Prionda nükleik asit yoktur", "Hem DNA hem RNA mimivirüslerde vardır", "Prion bir proteindir"],
  "Tuzak: Prion (protein, nükleik asit yok) ile viroidi (RNA, protein yok) karıştırmak.", K23)
F(23, "küçük protein. Prionlar ısı, dezenfektan ve radyasyona dirençli.",
  "Slayta göre prionların dirençli olduğu etkenler hangi seçenekte birlikte verilmiştir?",
  ["Isı, dezenfektan ve radyasyon", "Yalnız ısı ve kuru ortam", "Isı, nem ve oksijen", "Dezenfektan, asit ve alkali", "Radyasyon, oksijen ve nem"],
  "**Prionlar ısı, dezenfektan ve radyasyona dirençli.**",
  ["Dezenfektan ve radyasyon da sayılmıştır", "Nem sayılmamıştır", "Asit sayılmamıştır; ısı ve radyasyon eksik", "Oksijen sayılmamıştır"], None, K23)
F(23, "Prion, immün yanıt oluşturmaz ancak hastalığı bulaştırabilir.",
  "Prionlar ile ilgili hangisi doğrudur?",
  ["İmmün yanıt oluşturmaz ancak hastalığı bulaştırabilir", "Güçlü immün yanıt oluşturur ancak hastalığı bulaştırmaz",
   "İmmün yanıt oluşturmaz ve hastalığı da bulaştıramaz", "Yalnız bitki hücrelerinde hastalık yapıp ürer", "Isı ve dezenfektana karşı oldukça duyarlıdır"],
  "**Prion, immün yanıt oluşturmaz ancak hastalığı bulaştırabilir. Sinir sistemini etkileyen klinik tabloya neden olur.**",
  ["İmmün yanıt oluşturmaz, bulaşır", "Bulaştırabilir", "Bitkilerde hastalık yapan viroiddir", "Isıya dirençlidir"], None, K23)
F(23, "Ör: İnsan için ailesel ölümcül uykusuzluk (fatal family insomnia)",
  "Aşağıdakilerden hangisi slaytta prion hastalığı örneği olarak verilmiştir?",
  ["Ailesel ölümcül uykusuzluk", "Epidemik tifüs", "Afrika uyku hastalığı", "Kandidiyaz", "Sifiliz"],
  "**Ör: İnsan için ailesel ölümcül uykusuzluk (fatal family insomnia) hastalığı, hayvanlar için deli dana hastalığı.**",
  ["R. prowazekii'nin yaptığı hastalıktır", "T. gambiense'nin yaptığı hastalıktır (parazitik yaşam örneği)",
   "C. albicans'ın yaptığı endojen enfeksiyondur", "T. pallidum'un yaptığı homolog enfeksiyondur"],
  "Tuzak: 'Uykusuzluk' (prion) ile 'uyku hastalığı' (Trypanosoma) karıştırılır.", K23)
F(23, "Sinir sistemini etkileyen klinik tabloya neden olur.",
  "Prionlar ile ilgili;\nI. Nükleik asit içermez.\nII. Isı, dezenfektan ve radyasyona dirençlidir.\nIII. Sinir sistemini etkileyen klinik tabloya neden olur.\nIV. Güçlü immün yanıt oluşturur.\nifadelerinden hangileri doğrudur?",
  ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"],
  "**Nükleik asit yok ... ısı, dezenfektan ve radyasyona dirençli ... immün yanıt oluşturmaz ... sinir sistemini etkileyen klinik tabloya neden olur.** IV yanlıştır.",
  ["III de doğrudur", "IV yanlıştır", "IV yanlıştır; I doğrudur", "IV yanlıştır"], None, K23, a="B", shuf=False)

K24 = "VİROİD = 'VİRÜS ÇIPLAK, BİTKİDE'|**Bitki** hücrelerinde üreyen **RNA**; **protein YOK** (çıplak RNA), **~250-370 nükleotid**, **elektron mikroskobu**. Ayna kod: **Prion = protein var, NA yok** ↔ **Viroid = RNA var, protein yok**."
F(24, "Bitki hücrelerinde hastalık yapan ve üreyebilen RNA molekülü.",
  "Bitki hücrelerinde hastalık yapan ve üreyebilen RNA molekülü hangisidir?",
  ["Viroid", "Prion", "Virüs", "Mikoplazma", "Klamidya"],
  "**Etken: VİROİD – Bitki hücrelerinde hastalık yapan ve üreyebilen RNA molekülü.**",
  ["Prion nükleik asit içermeyen proteindir", "Virüs nükleik asit + protein kılıftır",
   "Mikoplazma prokaryottur", "Klamidya prokaryottur"], None, K24)
F(24, "Protein yapısı yok.",
  "Viroidlerin yapısı ile ilgili hangisi doğrudur?",
  ["Protein yapısı yoktur", "Nükleik asit yoktur", "Hücre duvarı vardır", "DNA ve RNA birlikte bulunur", "Protein kılıfla sarılıdır"],
  "**Viroid: Protein yapısı yok ... çıplak RNA molekülleri.**",
  ["Nükleik asidi olmayan prionlardır", "Viroid hücresizdir", "Hem DNA hem RNA mimivirüste geçer", "Protein kılıf virüslere aittir"], None, K24)
F(24, "içeren çıplak RNA molekülleridir.",
  "Şimdiye kadar tespit edilen viroidler kaç nükleotid içeren çıplak RNA molekülleridir?",
  ["~250 – 370", "~20 – 300", "~200 – 2000", "~650", "~2000"],
  "**Şimdiye kadar tespit edilebilen viroidler, ~250 - 370 nükleotid içeren çıplak RNA molekülleridir.**",
  ["20-300 nm virüs boyutudur", "200-2000 nm prokaryot boyutudur", "~650 insan/hayvanı enfekte eden virüs türü sayısıdır",
   "2000'den fazla virüs tanımlanmıştır"],
  "Tuzak: Sayı kalabalığı – virüs boyutu (20-300) ile viroid nükleotid sayısını (250-370) karıştırmak.", K24)
F(24, "Elektron mikroskobu ile görülebilirler.",
  "Prion ve viroid karşılaştırmasında hangisi doğrudur?",
  ["Prion nükleik asit içermez; viroid protein içermez", "Prion RNA içerir; viroid protein içerir",
   "İkisi de DNA içerir", "Prion bitkilerde, viroid insanda hastalık yapar", "İkisi de protein kılıflı nükleik asittir"],
  "**Prion: Nükleik asit (DNA, RNA) yok ... protein. Viroid: ... RNA molekülü. Protein yapısı yok.**",
  ["Ters verilmiştir", "Prionda nükleik asit yok, viroid RNA'dır", "Viroid bitki hücresinde hastalık yapar", "Protein kılıflı nükleik asit virüstür"], None, K24)

K25 = "VİRÜS = 'GERÇEK PARAZİT'|**Hücre yapısı yok**, **tek başına metabolizma yok** → üremek için **konak hücre** şart. Yapı: **DNA veya RNA + protein kılıf** (istisna **mimivirüs: RNA + DNA**). **Elektron mikroskobu**. **~650** tür insan/hayvan, **>2000** tanımlı."
F(25, "Hücre yapısı göstermeyen ve tek başına metabolik aktivitesi",
  "Hücre yapısı göstermeyen, tek başına metabolik aktivitesi bulunmayan ve üreyebilmek için konak hücrelerine ihtiyaç duyan gerçek parazit hangisidir?",
  ["Virüs", "Bakteri", "Maya mantarı", "Protozoon", "Prion"],
  "**Etken: VİRÜS – Hücre yapısı göstermeyen ve tek başına metabolik aktivitesi bulunmayan en küçük canlı. Üreyebilmek için konak hücrelerine ihtiyaç duyan gerçek parazittir.**",
  ["Bakteri tek hücreli prokaryottur", "Maya tek hücreli ökaryottur", "Protozoon tek hücreli parazittir",
   "Prion canlı olarak tanımlanmaz; nükleik asit içermeyen proteindir"], None, K25)
F(25, "Yapısı bir nükleik asit (DNA veya RNA) ve onu saran bir protein",
  "Slayta göre virüslerin yapısı hangi seçenekte doğru verilmiştir?",
  ["Nükleik asit (DNA veya RNA) ve onu saran protein kılıf", "Yalnız protein; DNA ve RNA içermez",
   "Protein kılıfı olmayan çıplak RNA molekülü", "Hücre duvarı, sitoplazma ve ribozom", "Karmaşık yapılı ökaryot hücre"],
  "**Yapısı bir nükleik asit (DNA veya RNA) ve onu saran bir protein kılıftan oluşur.**",
  ["Bu prion yapısıdır", "Bu viroid yapısıdır", "Virüsün hücre yapısı yoktur", "Virüs hücresizdir"], None, K25)
F(25, "kılıftan oluşur (yeni keşfedilmiş olan mimivirüsler RNA ve DNA içerir).",
  "Slayta göre hem RNA hem DNA içeren virüsler hangileridir?",
  ["Mimivirüsler", "Viroidler", "Prionlar", "Kuduz virüsleri", "Hepatit virüsleri"],
  "**Yeni keşfedilmiş olan mimivirüsler RNA ve DNA içerir.**",
  ["Viroid yalnız RNA'dır", "Prion nükleik asit içermez", "Slaytta kuduz için böyle bilgi yoktur", "Slaytta hepatit için böyle bilgi yoktur"], None, K25)
F(25, "Enfekte ettikleri hücreler ve konağın enfeksiyona karşı cevabı",
  "Slayta göre viral enfeksiyonda klinik tablonun seyrini ne belirler?",
  ["Enfekte edilen hücreler ve konağın enfeksiyona cevabı", "Yalnız virüsün nanometre cinsinden boyutu",
   "Yalnız virüsün DNA ya da RNA içermesi", "Virüsün ısı ve dezenfektana direnci", "Virüsü taşıyan vektörün türü"],
  "**Enfekte ettikleri hücreler ve konağın enfeksiyona karşı cevabı klinik tablonun seyrini belirler.**",
  ["Boyut belirleyici olarak verilmemiştir", "Nükleik asit tipi belirleyici olarak verilmemiştir",
   "Isı direnci slaytta prionlar için geçer", "Vektör belirleyici olarak verilmemiştir"], None, K25)
F(25, "~650 türü insan ve hayvanları enfekte eden, 2000’den fazla virüs",
  "Slayta göre tanımlanmış virüs sayısı ve bunların insan-hayvanı enfekte eden kısmı hangi seçenekte doğrudur?",
  ["2000'den fazla tanımlı; ~650'si insan ve hayvanları enfekte eder", "~650 tanımlı; 2000'den fazlası insan ve hayvanı enfekte eder",
   "250.000 tanımlı; ~150-250'si insan ve hayvanları enfekte eder", "~250-370 tanımlı; tamamı insan ve hayvanları enfekte eder", "2000'den fazla tanımlı; hiçbiri hayvanları enfekte etmez"],
  "**~650 türü insan ve hayvanları enfekte eden, 2000'den fazla virüs tanımlanmıştır.**",
  ["Sayılar ters verilmiştir", "250.000 ve 150-250 mantar sayılarıdır", "250-370 viroid nükleotid sayısıdır", "Hayvanları da enfekte eder"],
  "Tuzak: Virüs sayıları ile mantar sayılarını (250.000 / 150-250) karıştırmak.", K25)
F(25, "Elektron mikroskobu ile görülebilirler.",
  "Virüslerle ilgili;\nI. Hücre yapısı göstermez.\nII. Tek başına metabolik aktivitesi yoktur.\nIII. Işık mikroskobu ile görülür.\nifadelerinden hangileri doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Hücre yapısı göstermeyen ve tek başına metabolik aktivitesi bulunmayan ... Elektron mikroskobu ile görülebilirler.** III yanlıştır (ışık mikroskobu bakteriler içindir).",
  ["II de doğrudur", "III yanlıştır", "III yanlıştır; II doğrudur", "III yanlıştır"], None, K25, a="B", shuf=False)

K26 = "RİK-MİK-KLAM = 'ORTA BOY'|**Bakteriden küçük, virüsten büyük**. Üretmek için **canlı**: hücre/doku kültürü, **döllenmiş tavuk yumurtası embriyonu**, deney hayvanı. **Elektron mikroskobu**, **ısı ve kimyasala DUYARLI**. Örnek: **R. prowazekii → epidemik tifüs**."
F(26, "Bakterilerden küçük, virüslerden büyüktürler.",
  "Rickettsia, Mycoplasma ve Chlamydia'nın boyutu slaytta nasıl tanımlanmıştır?",
  ["Bakterilerden küçük, virüslerden büyük", "Virüslerden küçük, prionlardan büyük", "Bakterilerden büyük, mantarlardan küçük",
   "Prionlarla aynı boyutta", "Ökaryotlardan büyük"],
  "**Etken: RICKETSIA, MYCOPLASMA, CHLAMYDIA – Bakterilerden küçük, virüslerden büyüktürler.**",
  ["Virüslerden büyüktürler", "Bakterilerden küçüktürler", "Prionlar <5 nm'dir", "Ökaryotlar >2000 nm'dir"], None, K26)
F(26, "Ör: Rickktsia prowazekii etkeninin yaptığı epidemik tifüs hastalığı.",
  "Slaytta Rickettsia prowazekii'nin neden olduğu hastalık olarak hangisi verilmiştir?",
  ["Epidemik tifüs", "Sifiliz", "Kandidiyaz", "Afrika uyku hastalığı", "Deli dana hastalığı"],
  "**Ör: Rickettsia prowazekii etkeninin yaptığı epidemik tifüs hastalığı.**",
  ["T. pallidum'un hastalığıdır", "C. albicans'ın hastalığıdır", "T. gambiense'nin hastalığıdır", "Prion hastalığıdır"], None, K26)
F(26, "Ör: Canlı hücre veya doku kültürü, döllenmiş tavuk yumurtası",
  "Slayta göre Rickettsia, Mycoplasma ve Chlamydia grubunun üretilmesinde örnek verilen ortamlardan biri hangisidir?",
  ["Döllenmiş tavuk yumurtası embriyonu", "Ekmek", "Toprak", "Süt", "Kanalizasyon suyu"],
  "**Üreyebilmek için canlıya ihtiyaç duyarlar. Ör: Canlı hücre veya doku kültürü, döllenmiş tavuk yumurtası embriyonu, deney hayvanı gibi.**",
  ["Ekmek küfün (saprofit) örneğidir", "Toprak bir rezervuardır; canlı ortam değildir",
   "Süt bir bulaş aracıdır", "Kanalizasyon rezervuar örneğidir"], None, K26)
F(26, "Isı ve kimyasal maddelere duyarlıdırlar.",
  "Rickettsia, Mycoplasma ve Chlamydia grubunun ısı ve kimyasal maddelere karşı tutumu nedir?",
  ["Duyarlıdırlar", "Dirençlidirler", "Yalnız ısıya dirençlidirler", "Yalnız kimyasala dirençlidirler", "Radyasyona dirençlidirler"],
  "**Isı ve kimyasal maddelere duyarlıdırlar.**",
  ["Dirençli olan prionlardır", "Isıya duyarlıdırlar", "Kimyasala duyarlıdırlar", "Radyasyon direnci prionlar için verilmiştir"],
  "Tuzak: Prionların direncini bu gruba taşımak.", K26)
F(26, "Elektron mikroskobu ile görülebilirler.",
  "Rickettsia, Mycoplasma ve Chlamydia slayta göre hangi mikroskopla görülebilir?",
  ["Elektron mikroskobu", "Çıplak göz", "Yalnız ışık mikroskobu", "Büyüteç", "Hiçbir mikroskopla görülmez"],
  "**Elektron mikroskobu ile görülebilirler.**",
  ["Gözle görülebilen bazı parazitlerdir", "Işık mikroskobu bakteriler için verilmiştir", "Slaytta geçmez", "Elektron mikroskobu ile görülürler"], None, K26)

K27 = "BAKTERİ = 'IŞIKTA GÖRÜNÜR, İKİYE BÖLÜNÜR'|**Işık mikroskobu**, **tek hücreli prokaryot**, **ikiye bölünür**. İhtiyaç: **besin, O₂, nem, ısı, asit/alkali**. Hastalık: **kendisi veya toksini**. **Saprofit** olanlar **dış ortama dayanıklı**."
F(27, "Işık mikroskobu ile görülen tek hücreli prokaryot canlılardır.",
  "Işık mikroskobu ile görülen tek hücreli prokaryot canlılar hangileridir?",
  ["Bakteriler", "Virüsler", "Prionlar", "Viroidler", "Küf mantarları"],
  "**Etken: BAKTERİ – Işık mikroskobu ile görülen tek hücreli prokaryot canlılardır.**",
  ["Virüsler elektron mikroskobu ile görülür, hücresizdir", "Prion hücresiz proteindir",
   "Viroid hücresiz RNA'dır", "Küf çok hücreli ökaryottur"], None, K27)
F(27, "İkiye bölünüp çoğalırlar. Çoğalması için besin, oksijen, nem, ısı,",
  "Slayta göre bakterilerin çoğalması için gerekenler arasında hangisi sayılmamıştır?",
  ["Canlı hücre kültürü", "Besin", "Oksijen", "Nem", "Asit / alkali ortam"],
  "**İkiye bölünüp çoğalırlar. Çoğalması için besin, oksijen, nem, ısı, asit / alkali ortamlar gerekir.** Canlı hücre kültürü riketsiya grubunun ihtiyacıdır.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K27)
F(27, "Kendileri veya toksinleri ile hastalık yaparlar.",
  "Slayta göre bakteriler hastalığı nasıl oluşturur?",
  ["Kendileri veya toksinleri ile", "Yalnız toksinleri ile", "Yalnız vektörle taşındıklarında",
   "Yalnız konak proteinini değiştirerek", "Yalnız bitki hücrelerinde"],
  "**Kendileri veya toksinleri ile hastalık yaparlar.**",
  ["Kendileri de hastalık yapar", "Vektör şartı verilmemiştir", "Konak proteinini değiştirme prion özelliğidir", "Bitki hücresinde hastalık viroid özelliğidir"], None, K27)
F(27, "Doğada, her yerde saprofit halde bulunan bakteriler dış ortam",
  "Doğada her yerde saprofit hâlde bulunan bakteriler için hangisi doğrudur?",
  ["Dış ortam şartlarına dayanıklıdırlar", "Yalnız konak içinde yaşayabilirler", "Isıya çok duyarlıdırlar",
   "Elektron mikroskobu ile görülürler", "Nükleik asit içermezler"],
  "**Doğada, her yerde saprofit halde bulunan bakteriler dış ortam şartlarına dayanıklıdır.**",
  ["Saprofitte konak şart değildir", "Slayt dayanıklı olduklarını söyler", "Bakteriler ışık mikroskobu ile görülür", "Bakteriler hücreli canlılardır"], None, K27)
F(27, "asit / alkali ortamlar gerekir.",
  "Bakterilerin çoğalma şekli slaytta nasıl verilmiştir?",
  ["İkiye bölünerek", "Konak hücrede montajla", "Konak proteinini değiştirerek", "Yalnız spor oluşturarak", "Tomurcuklanarak"],
  "**İkiye bölünüp çoğalırlar.**",
  ["Konak hücreye muhtaçlık virüslerin özelliğidir", "Bu prionun oluşumudur", "Slaytta spor geçmez", "Slaytta tomurcuklanma geçmez"], None, K27)

K28 = "MANTAR = 'MAYA TEK, KÜF ÇOK, DİMORFİK İKİSİ'|**Ökaryot**, karmaşık hücre. **Maya** = tek hücreli · **Küf** = filamentöz çok hücreli · **Dimorfik** = ikisi birden. **Mikoloji** bilim dalı, hastalık = **mikoz**. Sayı: **250.000 tür, insanda ~150-250**."
F(28, "Bazıları her iki şekilde de görülür ve ‘’dimorfik mantar’’ adını",
  "Hem tek hücreli maya hem de filamentöz çok hücreli küf şeklinde görülebilen mantarlara ne ad verilir?",
  ["Dimorfik mantar", "Saprofit mantar", "Fakültatif mantar", "Heterolog mantar", "Aselüler mantar"],
  "**Mantar ya tek hücreli maya ya da filamentöz çok hücreli küf şeklinde görülür. Bazıları her iki şekilde de görülür ve ‘dimorfik mantar’ adını alır.**",
  ["Saprofit konaksız beslenmedir; şekille ilgisi yoktur", "Fakültatif terimi parazitler için verilmiştir",
   "Heterolog bir enfeksiyon tipidir", "Mantarlar hücrelidir"], None, K28)
F(28, "Mikoloji, mantarları inceleyen bilim dalı. Mantarların yol açtığı",
  "Mantarların yol açtığı hastalıklara verilen ad hangisidir?",
  ["Mikozlar", "Prion hastalıkları", "Viroid hastalıkları", "Helmintiyazlar", "Zoonozlar"],
  "**Mikoloji, mantarları inceleyen bilim dalı. Mantarların yol açtığı hastalıklara fungal enfeksiyonlar (mikozlar) denir.**",
  ["Prion sinir sistemi hastalıkları yapar", "Viroid bitkilerde hastalık yapar",
   "Helmintler çok hücreli parazitlerdir; slaytta bu terim yoktur", "Zoonoz terimi slaytta mantarlar için geçmez"], None, K28)
F(28, "Tabiatta, 250.000 kadar mantar türü var ancak insanda ~150-250",
  "Slayta göre tabiattaki mantar türü sayısı ve insanda hastalık yapan tür sayısı hangisidir?",
  ["~250.000 tür; insanda ~150-250 tür", "~2000 tür; insanda ~650 tür", "~250-370 tür; insanda ~20-300 tür",
   "~650 tür; insanda ~2000 tür", "~150-250 tür; insanda ~250.000 tür"],
  "**Tabiatta, 250.000 kadar mantar türü var ancak insanda ~150-250 türü hastalık yapar.**",
  ["Bunlar virüs sayılarıdır", "250-370 viroid nükleotid, 20-300 nm virüs boyutudur", "Virüs sayıları ters verilmiştir", "Sayılar ters verilmiştir"], None, K28)
F(28, "Ökaryot canlı ve hücre yapısı daha karmaşık. Mantar ya tek",
  "Mantarların hücre yapısı slaytta nasıl tanımlanmıştır?",
  ["Ökaryot, hücre yapısı daha karmaşık", "Prokaryot, hücre yapısı basit", "Hücresiz", "Hücre duvarsız prokaryot", "Yalnız çok hücreli"],
  "**Etken: MANTAR – Ökaryot canlı ve hücre yapısı daha karmaşık.**",
  ["Prokaryot olan bakterilerdir", "Hücresiz olan virüs, viroid, priondur", "Slayt mantarı ökaryot olarak verir", "Maya tek hücrelidir"], None, K28)
F(28, "hücreli maya ya da filamentöz çok hücreli küf şeklinde görülür.",
  "Mantarlarla ilgili;\nI. Maya mantarı tek hücrelidir.\nII. Küf mantarı filamentöz çok hücrelidir.\nIII. Mantarları inceleyen bilim dalı mikolojidir.\nifadelerinden hangileri doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Mantar ya tek hücreli maya ya da filamentöz çok hücreli küf şeklinde görülür ... Mikoloji, mantarları inceleyen bilim dalı.**",
  ["II ve III de doğrudur", "III de doğrudur", "II de doğrudur", "I de doğrudur"], None, K28, a="E", shuf=False)

K29 = "PARAZİT KONAKLARI: ARA = OKUL, SON = EV|**Ara konak**: **olgunlaşmamış** parazit olgunlaşmak için bulunur (okul) · **Son konak**: **erişkin** parazit bulunur ve **ürer** (ev). **Fakültatif** = konak **şart değil** · **Zorunlu** = konak **şart**. Yapı-döngü **en karmaşık**; bazıları **gözle görülür**."
F(29, "Yapı ve yaşam döngüleri en karmaşık m.organizmalardır. Bazı",
  "Yapı ve yaşam döngüleri en karmaşık mikroorganizmalar slayta göre hangileridir?",
  ["Parazitler", "Bakteriler", "Virüsler", "Mantarlar", "Viroidler"],
  "**Etken: PARAZİT (ASALAK) – Yapı ve yaşam döngüleri en karmaşık m.organizmalardır.**",
  ["Bakteriler ikiye bölünerek çoğalan prokaryotlardır", "Virüsler hücresizdir",
   "Mantarlar için 'hücre yapısı daha karmaşık' denir ama en karmaşık yaşam döngüsü parazitlere verilmiştir", "Viroid çıplak RNA'dır"],
  "Tuzak: Mantar slaytındaki 'daha karmaşık' ifadesini 'en karmaşık' sanmak.", K29)
F(29, "Fakültatif parazit: Konak şart değil, doğada tek başına yaşayabilir.",
  "Konağa ihtiyaç duymadan doğada tek başına yaşayabilen parazite ne ad verilir?",
  ["Fakültatif parazit", "Zorunlu parazit", "Ara konak", "Son konak", "Gerçek parazit"],
  "**Fakültatif parazit: Konak şart değil, doğada tek başına yaşayabilir. Zorunlu parazit: Konak şart.**",
  ["Zorunlu parazitte konak şarttır", "Ara konak bir canlıdır, parazit tipi değildir", "Son konak erişkin parazitin bulunduğu canlıdır",
   "Gerçek parazit slaytta virüs için kullanılır ve konak hücresi şarttır"], None, K29)
F(29, "Zorunlu parazit: Konak şart.",
  "Zorunlu parazitin tanımı hangisidir?",
  ["Konağın şart olduğu parazit", "Doğada tek başına yaşayabilen parazit", "Olgunlaşmamış paraziti barındıran konak",
   "Erişkin parazitin ürediği konak", "Gözle görülebilen parazit"],
  "**Zorunlu parazit: Konak şart.**",
  ["Bu fakültatif parazittir", "Bu ara konaktır", "Bu son konaktır", "Bu tanım zorunlu parazit için verilmemiştir"], None, K29)
F(29, "Ara konak: Olgunlaşmamış parazitlerin, olgunlaşmaları için",
  "Olgunlaşmamış parazitlerin olgunlaşmaları için bulunduğu konağa ne ad verilir?",
  ["Ara konak", "Son konak", "Duyarlı konak", "Rezervuar", "Vektör"],
  "**Ara konak: Olgunlaşmamış parazitlerin, olgunlaşmaları için bulunduğu konağa denir.**",
  ["Son konakta erişkin parazit bulunur ve ürer", "Duyarlı konak etkeni barındırıp çoğalmasını sağlayan canlıdır",
   "Rezervuar patojenin doğal yaşam ortamıdır", "Vektör taşıyıcı canlıdır"],
  "Tuzak: Ara konak (olgunlaşmamış) ile son konağı (erişkin + üreme) karıştırmak.", K29)
F(29, "Son konak: Erişkin parazitin bulunduğu ve üreyebildiği konak.",
  "Erişkin parazitin bulunduğu ve üreyebildiği konağa ne ad verilir?",
  ["Son konak", "Ara konak", "Portör", "Fakültatif konak", "Vektör"],
  "**Son konak: Erişkin parazitin bulunduğu ve üreyebildiği konak.**",
  ["Ara konakta olgunlaşmamış parazit bulunur", "Portör belirti göstermeyen taşıyıcıdır",
   "Slaytta 'fakültatif konak' terimi yoktur", "Vektör taşıyıcı canlıdır"], None, K29)
F(29, "düşünülünce mo. olarak sınıflandırılmasına inanmak güçtür.",
  "Parazitlerin mikroorganizma olarak sınıflandırılmasına inanmanın güç olmasının nedeni slayta göre hangisidir?",
  ["Bazılarının boyutlarının gözle görülebilecek kadar olması", "Yapılarında hiç nükleik asit içermemeleri",
   "Hücre yapısı ve metabolizma göstermemeleri", "Yalnız bitki hücrelerinde hastalık yapmaları", "Yalnız elektron mikroskobu ile görülebilmeleri"],
  "**Bazı parazitlerin boyutları gözle görülebilecek kadar olabilir. Boyutları düşünülünce mo. olarak sınıflandırılmasına inanmak güçtür.**",
  ["Bu prion özelliğidir", "Bu virüs özelliğidir", "Bu viroid özelliğidir", "Slayttaki gerekçe boyuttur"], None, K29)
F(29, "Parazit: Başka bir canlının üzerinde, onun kaynaklarını kullanarak",
  "Parazitler ile ilgili;\nI. Fakültatif parazit için konak şart değildir.\nII. Ara konakta erişkin parazit bulunur ve ürer.\nIII. Zorunlu parazit için konak şarttır.\nifadelerinden hangileri doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Fakültatif parazit: Konak şart değil ... Zorunlu parazit: Konak şart ... Son konak: Erişkin parazitin bulunduğu ve üreyebildiği konak.** II son konağın tanımıdır.",
  ["III de doğrudur", "II yanlıştır (son konak tanımı)", "II yanlıştır", "II yanlıştır"], None, K29, a="C", shuf=False)

K30 = "KENDİSİ mi ZEHRİ mi?|**Kendisi** hastalık yapar: **kolera, grip virüsü, amip** · **Zehri (toksini)** ile: **tetanos, botulinum**. Kod: '**TB = Toksin Bombası**' (Tetanos-Botulinum). Çoğalma: uygun **ısı, nem, besin**."
F(30, "1. Mikroplar uygun ısı, nem ve besin ortamı koşullarında çoğalarak",
  "Slayta göre mikroplar hangi koşullarda çoğalarak sayıları artar?",
  ["Uygun ısı, nem ve besin ortamında", "Yalnız ışıksız ve kuru ortamda", "Yalnız oksijensiz ve asidik ortamda", "Yalnız düşük ısı ve neme sahip ortamda", "Yalnız radyasyon ve dezenfektan altında"],
  "**1. Mikroplar uygun ısı, nem ve besin ortamı koşullarında çoğalarak sayıları artar.**",
  ["Slaytta ışık koşulu yoktur", "Slaytta oksijensizlik koşulu yoktur", "Slayt 'uygun ısı' der", "Radyasyon direnci prionlar için geçer"], None, K30)
F(30, "oluşturur (tetanos, botilinum...).",
  "Slayta göre salgıladıkları zehirli maddeler ile hastalık oluşturan mikroplara örnek hangisidir?",
  ["Tetanos", "Kolera", "Grip virüsü", "Amip", "Kızamık virüsü"],
  "**Bazı mikropların kendisi hastalık oluşturur (kolera, grip virüsü, amip…) bazısı salgıladıkları zehirli maddeler ile hastalık oluşturur (tetanos, botulinum...).**",
  ["Kolera kendisi hastalık yapar", "Grip virüsü kendisi hastalık yapar", "Amip kendisi hastalık yapar", "Kızamık bu maddede sayılmamıştır"], None, K30)
F(30, "3. Bazı mikropların kendisi hastalık oluşturur (kolera, grip virüsü,",
  "Slayta göre kendisi hastalık oluşturan mikrop örneği hangisidir?",
  ["Amip", "Tetanos", "Botulinum", "Siklamat", "Prion"],
  "**Bazı mikropların kendisi hastalık oluşturur (kolera, grip virüsü, amip…).**",
  ["Tetanos zehirli maddesi ile hastalık yapar", "Botulinum zehirli maddesi ile hastalık yapar",
   "Siklamat bir tatlandırıcıdır", "Prion bu maddede sayılmamıştır"], None, K30)
F(30, "2. Bazı mikroplar insanda bazısı insan ve hayvanda hastalık yapar.",
  "Enfeksiyon etkenlerinin genel özellikleri ile ilgili;\nI. Bazı mikroplar yalnız insanda, bazıları insan ve hayvanda hastalık yapar.\nII. Tetanos ve botulinum salgıladıkları zehirli maddeler ile hastalık oluşturur.\nIII. Kolera etkeni zehirli maddesi ile hastalık yapar.\nifadelerinden hangileri slayta göre doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**2. Bazı mikroplar insanda bazısı insan ve hayvanda hastalık yapar. 3. Bazı mikropların kendisi hastalık oluşturur (kolera, grip virüsü, amip…) bazısı ... zehirli maddeler ile (tetanos, botulinum).** III yanlıştır.",
  ["II de doğrudur", "III yanlıştır", "III yanlıştır; II doğrudur", "III yanlıştır"], None, K30, a="B", shuf=False)

K31 = "LOKAL-GENEL / BULAŞIR-BULAŞMAZ / SALGIN|**Bulaşır**: hepatit, grip · **Bulaşmaz**: **tetanos, brusella** · **Salgın yapar**: **kolera, grip, veba, hepatit A** · **Salgın yapmaz**: **tetanoz**. Yerleşim: **hepatit → karaciğer**, **menenjit → beyin zarı**. Kod: tetanos iki listede de '**HAYIR**'."
F(31, "4. Bazı mikroplar giriş yerinde bölgesel (yerel = lokal) bazısı genel",
  "Slayta göre mikropların giriş yerinde oluşturduğu enfeksiyonun diğer adı hangisidir?",
  ["Yerel (lokal) enfeksiyon", "Genel enfeksiyon", "Heterolog enfeksiyon", "Endojen enfeksiyon", "Hastane enfeksiyonu"],
  "**4. Bazı mikroplar giriş yerinde bölgesel (yerel = lokal) bazısı genel enfeksiyon hastalığı oluşturur.**",
  ["Genel enfeksiyon giriş yerinde sınırlı kalmaz", "Heterolog farklı türlerde aynı hastalıktır",
   "Endojen kendi mikrobiyotasından gelir", "Hastane enfeksiyonu fırsatçı enfeksiyonla ilişkilidir"], None, K31)
F(31, "yapan mikroplar beyin zarına yerleşir.",
  "Slayta göre menenjit yapan mikroplar nereye yerleşir?",
  ["Beyin zarına", "Karaciğere", "Sinir hücrelerine", "Mesaneye", "Saç köklerine"],
  "**5. Bazı mikroplar vücuda girince belirli organ, doku ve hücrelere yerleşerek enf. oluşturur. Ör: Hepatit virüsleri karaciğere, menenjit yapan mikroplar beyin zarına yerleşir.**",
  ["Karaciğere hepatit virüsleri yerleşir", "Sinir hücrelerine kuduz virüsü yerleşir",
   "Mesane siklohekzaminin hedefidir", "Saç köklerinde Demodex yaşar"], None, K31)
F(31, "virüsü…) bazısı bulaşmaz (tetanos, brusella, …).",
  "Slayta göre insandan insana bulaşmayan mikrop örneği hangisidir?",
  ["Brusella", "Hepatit virüsü", "Grip virüsü", "Kolera", "Kızamık virüsü"],
  "**6. Bazı mikroplar insandan insana bulaşır (hepatit ve grip virüsü…) bazısı bulaşmaz (tetanos, brusella, …).**",
  ["Hepatit insandan insana bulaşır", "Grip insandan insana bulaşır", "Kolera salgın oluşturur",
   "Kızamık solunum yoluyla bulaşır (slayt 42)"], None, K31)
F(31, "bazısı oluşturmaz (tetanoz, …).",
  "Slayta göre salgın oluşturmayan mikrop örneği hangisidir?",
  ["Tetanoz", "Kolera", "Grip", "Veba", "Hepatit A"],
  "**7. Bazı mikroplar salgın oluşturur (kolera, grip, veba, hepatit A…) bazısı oluşturmaz (tetanoz, …).**",
  ["Salgın oluşturur", "Salgın oluşturur", "Salgın oluşturur", "Salgın oluşturur"], None, K31)
F(31, "7. Bazı mikroplar salgın oluşturur (kolera, grip, veba, hepatit A…)",
  "Slayta göre salgın oluşturan mikroplar arasında hangisi yer alır?",
  ["Veba", "Tetanoz", "Brusella", "Siklamat", "Demodex"],
  "**7. Bazı mikroplar salgın oluşturur (kolera, grip, veba, hepatit A…) bazısı oluşturmaz (tetanoz, …).**",
  ["Tetanoz salgın oluşturmaz", "Brusella insandan insana bulaşmaz", "Siklamat bir tatlandırıcıdır", "Demodex kommensal akardır"], None, K31)
F(31, "6. Bazı mikroplar insandan insana bulaşır (hepatit ve grip",
  "Enfeksiyon etkenlerinin genel özellikleri ile ilgili;\nI. Tetanos insandan insana bulaşmaz.\nII. Tetanoz salgın oluşturmaz.\nIII. Hepatit virüsleri karaciğere yerleşir.\nIV. Grip insandan insana bulaşmaz.\nifadelerinden hangileri doğrudur?",
  ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"],
  "**Bazısı bulaşmaz (tetanos, brusella) ... bazısı salgın oluşturmaz (tetanoz) ... Hepatit virüsleri karaciğere ... insandan insana bulaşır (hepatit ve grip virüsü).** IV yanlıştır.",
  ["III de doğrudur", "IV yanlıştır", "IV yanlıştır; II doğrudur", "IV yanlıştır"], None, K31, a="B", shuf=False)

K32 = "BİR MİKROP-ÇOK HASTALIK / ÇOK MİKROP-BİR HASTALIK|**Özgül**: **C. tetani → tetanoz** (tek hastalık). **S. aureus** → **E-P-Y-G**: **E**ndokardit, **P**nömoni, **Y**ara, **G**ıda zehirlenmesi. **Menenjit** ← virüs + bakteri + mantar + parazit (hepsi)."
F(32, "rağmen (Clostridium tetani – tetanoz) çoğu mikroplar iyi",
  "Slaytta tek bir hastalığa yol açan (özgül) etken örneği olarak hangisi verilmiştir?",
  ["Clostridium tetani – tetanoz", "Staphylococcus aureus – endokardit", "Menenjit – virüsler",
   "Staphylococcus aureus – pnömoni", "Menenjit – mantarlar"],
  "**8. Tek bir hastalığa yol açan mikroplar (özgül etken) olmasına rağmen (Clostridium tetani – tetanoz) çoğu mikroplar iyi tanımlanmış tek bir hastalığa yol açmaz.**",
  ["S. aureus özgül olmayan etkendir", "Menenjit pek çok mikrobun yaptığı hastalıktır",
   "S. aureus birçok hastalık yapar", "Menenjit pek çok mikrobun yaptığı hastalıktır"], None, K32)
F(32, "Endokardit – Pnömoni – Yara",
  "Slaytta Staphylococcus aureus'un yol açtığı hastalıklar arasında hangisi sayılmamıştır?",
  ["Sifiliz", "Endokardit", "Pnömoni", "Yara enfeksiyonu", "Gıda zehirlenmesi"],
  "**Ör: Staphylococcus aureus: Endokardit – Pnömoni – Yara enfeksiyonu – Gıda zehirlenmesi.** Sifiliz T. pallidum'un hastalığıdır.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K32)
F(32, "Pek çok mikrobun aynı hastalığa yol açabilmesi.",
  "Slaytta pek çok mikrobun aynı hastalığa yol açabilmesine örnek olarak verilen hastalık hangisidir?",
  ["Menenjit", "Tetanoz", "Sifiliz", "Kuduz", "Epidemik tifüs"],
  "**Pek çok mikrobun aynı hastalığa yol açabilmesi. Ör: Menenjit – Virüsler – Bakteriler – Mantarlar – Parazitler.**",
  ["Tetanoz tek etkenli (C. tetani) özgül örnektir", "Sifiliz T. pallidum'a özgüdür", "Kuduz virüsü ile ilişkilidir", "R. prowazekii'nin hastalığıdır"], None, K32)
F(32, "8. Tek bir hastalığa yol açan mikroplar (özgül etken) olmasına",
  "Slayta göre mikropların çoğu için hangisi doğrudur?",
  ["İyi tanımlanmış tek bir hastalığa yol açmazlar", "Daima aynı tip hastalığı oluştururlar",
   "Yalnız tek bir organa yerleşirler", "Hiçbir koşulda salgın yapmazlar", "Yalnız toksinleriyle hastalık yaparlar"],
  "**Tek bir hastalığa yol açan mikroplar (özgül etken) olmasına rağmen çoğu mikroplar iyi tanımlanmış tek bir hastalığa yol açmaz (özgül olmayan).**",
  ["Bu özgül etken tanımıdır; çoğunluk için geçerli değildir", "Slaytta böyle genelleme yoktur",
   "Bazıları salgın yapar", "Bazıları kendisi hastalık yapar"], None, K32)

K33 = "EKZOJEN = DIŞARIDAN, ENDOJEN = İÇERİDEN|**Ekzojen**: dış kaynaklı → **C. tetani – tetanos** · **Endojen** (ÇOĞU): kendi **mikrobiyotası** başka bölgeye yayılır → **C. albicans – kandidiyaz**. **Her zaman patojen: kuduz**; çoğu mikrop yalnız **belirli koşullarda**."
F(33, "9. Bazı mikroplar, her zaman patojendir (kuduz), çoğu mikrop",
  "Slaytta her zaman patojen olan mikrop örneği olarak hangisi verilmiştir?",
  ["Kuduz", "Candida albicans", "Escherichia coli", "Bacteroides", "Demodex"],
  "**9. Bazı mikroplar, her zaman patojendir (kuduz), çoğu mikrop sadece belirli koşullar altında hastalık yapar.**",
  ["C. albicans endojen enfeksiyon örneğidir", "E. coli K vitamini üreten flora bakterisidir",
   "Bacteroides K vitamini üreten flora bakterisidir", "Demodex kommensal örneğidir"], None, K33)
F(33, "10. Bazı hastalıklar, kişi dış kaynaklı mikroplara maruz kalınca",
  "Kişinin dış kaynaklı mikroplara maruz kalması sonucu ortaya çıkan enfeksiyonlara ne ad verilir?",
  ["Ekzojen enfeksiyon", "Endojen enfeksiyon", "Fırsatçı enfeksiyon", "Homolog enfeksiyon", "Lokal enfeksiyon"],
  "**10. Bazı hastalıklar, kişi dış kaynaklı mikroplara maruz kalınca ortaya çıkar (ekzojen enf.lar). Ör: C. tetani – tetanos.**",
  ["Endojen kendi mikrobiyotasından kaynaklanır", "Fırsatçı enfeksiyon flora/kontaminantla ilişkilidir",
   "Homolog tek türde hastalıktır", "Lokal giriş yerinde bölgeseldir"], None, K33)
F(33, "Ör: Candida albicans – kandidyaz",
  "Candida albicans'ın neden olduğu kandidiyaz slaytta hangi enfeksiyon tipine örnektir?",
  ["Endojen enfeksiyon", "Ekzojen enfeksiyon", "Heterolog enfeksiyon", "Homolog enfeksiyon", "Zoonotik enfeksiyon"],
  "**Çoğu ise kişinin kendi mikrobiyotasındaki mo.ların ... bulundukları yerden farklı vücut bölgelerine yayılımı sonucu oluşur (endojen enf.lar). Ör: Candida albicans – kandidiyaz.**",
  ["Ekzojen örnek C. tetani'dir", "Heterolog örnekleri TB ve kuduzdur", "Homolog örnekleri sifiliz, kızamıktır", "Slaytta zoonoz geçmez"], None, K33)
F(33, "Çoğu ise kişinin kendi mikrobiyotasındaki mo.ların çeşitli",
  "Slayta göre enfeksiyonların çoğu hangi tiptedir?",
  ["Endojen", "Ekzojen", "Heterolog", "Homolog", "Patlayıcı salgın"],
  "**Bazı hastalıklar ... ekzojen. Çoğu ise kişinin kendi mikrobiyotasındaki mo.ların ... farklı vücut bölgelerine yayılımı sonucu oluşur (endojen enf.lar).**",
  ["Ekzojen 'bazı' hastalıklardır", "Bu ayrımla ilgisi yoktur", "Bu ayrımla ilgisi yoktur", "Patlayıcı salgın su kaynaklı salgınlardır"],
  "Tuzak: 'Bazı' (ekzojen) ile 'çoğu' (endojen) kelimelerini karıştırmak.", K33)
F(33, "Ör: C. tetani – tetanos (hastalığın adı)",
  "Enfeksiyon tipi ve örnek eşleştirmelerinden hangisi doğrudur?",
  ["C. tetani – ekzojen enfeksiyon", "C. albicans – ekzojen enfeksiyon", "C. tetani – endojen enfeksiyon",
   "Kuduz – fırsatçı patojen", "C. albicans – her zaman patojen"],
  "**Ekzojen enf. Ör: C. tetani – tetanos. Endojen enf. Ör: Candida albicans – kandidiyaz. Her zaman patojen: kuduz.**",
  ["C. albicans endojendir", "C. tetani ekzojendir", "Kuduz her zaman patojendir", "C. albicans endojen enfeksiyon örneğidir"], None, K33)

K34 = "SONUÇ = ETKEN + KONAK|Mikrop-insan ilişkisi 3 sonuç: **geçici kolonizasyon / uzun süreli simbiyoz / hastalık**. Sonucu belirleyen: etkenin **sayısı, cinsi, virülansı, giriş yeri, etki alanı** + **konağın cevap verme yeteneği**. Belirti: **hafiften ölüme**."
F(34, "11. Bir mikrop ile konağı olan insan arasındaki ilişki:",
  "Slayta göre bir mikrop ile konağı olan insan arasındaki ilişkinin olası sonuçları arasında hangisi sayılmamıştır?",
  ["Viroide dönüşme", "Geçici kolonizasyon", "Uzun süreli simbiyotik ilişki", "Hastalık", "Hiçbiri"],
  "**11. Bir mikrop ile konağı olan insan arasındaki ilişki: Geçici kolonizasyon, uzun süreli simbiyotik ilişki veya hastalıkla sonuçlanabilir.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Viroide dönüşme bir sonuç değildir"], None, K34, shuf=False)
F(34, "Etkenin; yeterli sayıda oluşu, cinsi, virülansı, giriş yeri, etki alanı",
  "Slayta göre mikrop-konak ilişkisinin sonucunu (hastalık yapabilme/yapamama) belirleyen faktörler arasında hangisi yoktur?",
  ["Vektörün türü", "Etkenin yeterli sayıda oluşu", "Etkenin virülansı", "Etkenin giriş yeri", "Konağın etkene cevap verme yeteneği"],
  "**Etkenin; yeterli sayıda oluşu, cinsi, virülansı, giriş yeri, etki alanı ve konağın etkene cevap verme yeteneği İLİŞKİDE SONUCU (hastalık yapabilmesi / yapamaması) BELİRLER.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K34)
F(34, "kadar DEĞİŞEBİLİR.",
  "Slayta göre hastalığın belirtileri için hangisi doğrudur?",
  ["Hafif semptomlardan ölüme kadar değişebilir", "Her hastada aynı şiddette seyreder", "Yalnız ağır ve ölümcül seyreder",
   "Yalnız etkenin virülansına bağlıdır", "Konağın cevabından tamamen bağımsızdır"],
  "**Bu bağlamda hastalığın belirtileri hafif semptomlardan ölüme kadar DEĞİŞEBİLİR.**",
  ["Belirtiler değişkendir", "Hafiften ağıra uzanır", "Konağın yanıtı da sonucu belirler", "Konağın cevap verme yeteneği belirleyicidir"], None, K34)
F(34, "ve konağın etkene cevap verme yeteneği İLİŞKİDE SONUCU",
  "Mikrop-konak ilişkisinde sonucu belirleme açısından hangisi doğrudur?",
  ["Hem etkene hem konağa ait özellikler sonucu belirler", "Yalnız etkenin virülansı ilişkinin sonucunu belirler",
   "Yalnız konağın yaşı ve cinsiyeti sonucu belirler", "Sonuç yalnız etkenin giriş yerine bağlıdır", "İlişkinin sonucu her zaman hastalıktır"],
  "**Etkenin; yeterli sayıda oluşu, cinsi, virülansı, giriş yeri, etki alanı ve konağın etkene cevap verme yeteneği İLİŞKİDE SONUCU BELİRLER.**",
  ["Virülans tek başına belirlemez", "Konağın yaşı sayılmamıştır", "Giriş yeri faktörlerden yalnız biridir",
   "Geçici kolonizasyon veya simbiyoz da olabilir"], None, K34)

# ÇIKMIŞ — Arel Dönem II Kurul 1 (cevap anahtarlı kitapçık), S75 (DÖÇ-11); şıklar aynen, cevap A
F(34, "Etkenin; yeterli sayıda oluşu, cinsi, virülansı, giriş yeri, etki alanı",
  "Enfeksiyon hastalığı oluşumuna neden olan virülans faktörleri ile ilgili hangi ifade yanlıştır?",
  ["Bir insanda enfeksiyon hastalığı gelişimi, sadece konağın virülans faktörlerine bağlıdır.",
   "Virülans faktörleri genetik olarak kontrol edilir ancak bu genlerin ifadesi çevresel koşullarla belirlenir.",
   "Mikroorganizmalar virülans faktörleri ile konağa karşı savaş verir.",
   "Virülans faktörleri ile enfeksiyon dozu ters ilişkilidir.",
   "Virülan suşlarda virülans geni inaktive olursa, suş avirülan olur."],
  "**Etkenin; yeterli sayıda oluşu, cinsi, virülansı, giriş yeri, etki alanı ve konağın etkene cevap verme yeteneği İLİŞKİDE SONUCU BELİRLER.** Hastalık 'sadece' tek bir tarafa bağlı değildir; virülans da konağın değil mikroorganizmanın özelliğidir.",
  ["Doğru ifade: virülans genetik kontrollüdür, ifadesi çevreye bağlıdır",
   "Doğru ifade: mo. virülans faktörleriyle konağa karşı savaşır",
   "Doğru ifade: slayt 12 'Sayı virülansla ters ilişkilidir'",
   "Doğru ifade: virülans geni inaktive olan suş avirülan olur"],
  "Tuzak: 'Sadece' kelimesi – sonuç hem etken hem konak özelliklerine bağlıdır.",
  K34, tag="fakulte", src="Arel Dönem II Kurul 1, S75 (DÖÇ-11)", shuf=False)

K35 = "SAVUNMA: DUVAR – ALARM – GEÇ KALAN ORDU – TAKVİYE|**Fiziksel bariyer** = duvar (işgali engeller) · **Doğal yanıt** = alarm (yapıyı tanır, immün yanıtı aktive eder) · İmmün yanıt **çok geç / çok yavaş** · Takviye: **PASİF = hazır antikor** (immunglobulin, antiserum) / **AKTİF = antijen** (aşı)."
F(35, "Fiziksel bariyerler mikropların işgalini engeller.",
  "Slayta göre mikropların işgalini engelleyen savunma unsuru hangisidir?",
  ["Fiziksel bariyerler", "Antijenik varyasyon", "Portörlük", "Vektörler", "Siklamat"],
  "**12. İnsan vücudu ... Fiziksel bariyerler mikropların işgalini engeller.**",
  ["Antijenik varyasyon mikropların kaçış yoludur", "Portör hastalık belirtisi olmadan taşıyıcıdır",
   "Vektör taşıyıcı canlıdır", "Siklamat bir tatlandırıcıdır"], None, K35)
F(35, "İmmun yanıt genelde çok geç / çok yavaş çalışır.",
  "Slayta göre immün yanıtın zayıf yönü nedir?",
  ["Genelde çok geç / çok yavaş çalışması", "Mikropların yapısını tanıyamaması",
   "Hiç aktive olmaması", "Yalnız fiziksel bariyer olması", "Yalnız antikor içermesi"],
  "**ANCAK İmmun yanıt genelde çok geç / çok yavaş çalışır.**",
  ["Doğal yanıtlar mikropların yapısını tanır", "İmmün yanıt aktive edilir", "Fiziksel bariyer ayrı bir unsurdur", "Slaytta böyle sınırlama yoktur"], None, K35)
F(35, "Ya immunglobulin preparatları (antiserum-bağışık serum) ile",
  "İmmunglobulin preparatları (antiserum-bağışık serum) ile sağlanan bağışıklık slayta göre hangi yolla olur?",
  ["Antikorların pasif transferi", "Antijenlerle aktif bağışıklama", "Fiziksel bariyer", "Bakteri interferens", "Antijenik varyasyon"],
  "**Ya immunglobulin preparatları (antiserum-bağışık serum) ile antikorların pasif transferi yoluyla.**",
  ["Aktif bağışıklama antijenlerle (aşılarla) yapılır", "Fiziksel bariyer doğal savunmadır",
   "İnterferens floranın koruyucu etkisidir", "Antijenik varyasyon mikropların kaçış yoludur"],
  "Tuzak: Pasif (hazır antikor) ile aktif (antijen/aşı) bağışıklamayı karıştırmak.", K35)
F(35, "Veya mikroplara ait ürünler (antijenler) ile aktif bağışıklama (aşılar)",
  "Mikroplara ait ürünlerle (antijenler) yapılan aşılama hangi tür bağışıklamadır?",
  ["Aktif bağışıklama", "Pasif transfer", "Doğal bariyer", "Bakteri interferens", "Antiserum uygulaması"],
  "**Veya mikroplara ait ürünler (antijenler) ile aktif bağışıklama (aşılar) ile.**",
  ["Pasif transfer immunglobulin preparatlarıyla yapılır", "Doğal bariyer fiziksel savunmadır",
   "İnterferens floranın etkisidir", "Antiserum pasif transferdir"], None, K35)
F(35, "Doğal yanıtlar mikropların yapısını tanır ve yerel savunmalarla mo.ları",
  "Slayta göre doğal yanıtların görevi hangisidir?",
  ["Mikropların yapısını tanıyıp immün yanıtları aktive etmek", "Mutasyonla mikropların antijen yapısını değiştirmek",
   "Hazır antikorları immunglobulin ile dışarıdan aktarmak", "Mikropları vektörler aracılığıyla yeni konağa taşımak", "Potansiyel karsinojenleri enzimlerle aktifleştirmek"],
  "**Doğal yanıtlar mikropların yapısını tanır ve yerel savunmalarla mo.ları yok etmeyi hedefleyen immun yanıtları aktive eder.**",
  ["Antijen yapısını değiştiren mikroptur (antijenik varyasyon)", "Hazır antikor aktarımı pasif transferdir",
   "Vektörün görevidir", "Karsinojen aktivasyonu flora enzimleriyle olur"], None, K35)

K36 = "ANTİJENİK VARYASYON = KILIK DEĞİŞTİRME|Mikrop **mutasyon + gen aktarımı** ile **antijen yapısını değiştirir** → **immün yanıttan kaçar**. 'Bu savaşın **galibi yok**; enfeksiyonlar hâlâ **tehlike**.'"
F(36, "antijen yapısını değiştirerek (antijenik varyasyon) immun yanıttan",
  "Mikropların mutasyon ve gen aktarımı ile antijen yapısını değiştirerek immün yanıttan kaçmasına ne ad verilir?",
  ["Antijenik varyasyon", "Antijenite", "Tropizm", "Bakteri interferens", "Transmissibilite"],
  "**Ne yazık ki pek çok MİKROP, mutasyon ve gen aktarımı ile antijen yapısını değiştirerek (antijenik varyasyon) immun yanıttan kaçabilir.**",
  ["Antijenite immün cevap oluşturma özelliğidir", "Tropizm dokuya yönelmedir",
   "İnterferens floranın koruyucu etkisidir", "Transmissibilite hızlı bulaşmadır"],
  "Tuzak: Antijenite (cevap oluşturma) ile antijenik varyasyonu (cevaptan kaçma) karıştırmak.", K36)
F(36, "Ne yazık ki pek çok MİKROP, mutasyon ve gen aktarımı ile",
  "Slayta göre antijenik varyasyonu sağlayan mekanizmalar hangileridir?",
  ["Mutasyon ve gen aktarımı", "Bakteriyosin ve toksin", "Fagositoz ve antikor", "Modifikasyon ve sulfataz", "İkiye bölünme ve spor"],
  "**Pek çok MİKROP, mutasyon ve gen aktarımı ile antijen yapısını değiştirerek (antijenik varyasyon) immun yanıttan kaçabilir.**",
  ["Bunlar interferens mekanizmalarıdır", "Bunlar konak savunmasıdır", "Bunlar karsinojen aktivasyonu ile ilgilidir", "Slaytta bu şekilde verilmemiştir"], None, K36)
