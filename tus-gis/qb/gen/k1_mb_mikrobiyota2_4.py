# Mikrobiyota II, pekiştirme: slaytlar arası karşılaştırma ve vaka soruları (her biri ilgili slayta bağlı)
for _f in ("qb/gen/k1_mb_mikrobiyota2_1.py", "qb/gen/k1_mb_mikrobiyota2_2.py", "qb/gen/k1_mb_mikrobiyota2_3.py"):
    for _l in open(_f, encoding="utf-8"):
        if (_l.startswith("K") or _l.startswith("T")) and " = " in _l and _l.rstrip().endswith('"'): exec(_l)

F(12, "Bu iki taraflı nöral akım aynı zamanda bağırsak-beyin aksı",
  "Bağırsak mikrobiyotası ve bağırsak-beyin aksı ile ilgili hangisi slayta göre yanlıştır?",
  ["Bağırsak-beyin aksındaki nöral akım tek yönlüdür", "GİS enterik nöron hücrelerinden zengindir", "Mikrobiyota SSS ile birlikte çalışır",
   "Metabolitler enterik nöronlar üzerinden SSS'yi etkiler", "Aks ısı regülasyonunu etkiler"],
  "**Bu iki taraflı nöral akım aynı zamanda bağırsak-beyin aksı aracılığıyla işlev görür.**",
  ["Doğrudur", "Doğrudur", "Doğrudur", "Doğrudur"], None, K12)
F(10, "Kolondan çıkan uyarılar k.hidrat sindirimi ve suyun emilimine",
  "Slaytlarda hem kolonun görevi hem de kolondan çıkan uyarıların etkisi olarak ortak geçen işlev hangisidir?",
  ["Suyun emilimi", "Proteaz salgılanması", "İmmünolojik etki", "Gastrik asit salgılanması", "Besinlerin emilimi"],
  "**Kolon ise biyoreaktör olup k.hidratların fermentasyonu ve suyun emilimini sağlar (slayt 8). Kolondan çıkan uyarılar k.hidrat sindirimi ve suyun emilimine etki eder (slayt 10).**",
  ["Mide", "İnce bağırsak", "Mide", "Jejunum-duodenum / ince bağırsak"], None, K10)
F(10, "İnce bağırsaktan kalkan uyarılar besinlerin emilimi ve immünolojik",
  "Slaytlarda hem ince bağırsağın görevi hem de ince bağırsaktan kalkan uyarıların etkisi olarak ortak geçen işlevler hangileridir?",
  ["Besinlerin emilimi ve immünolojik etki", "Suyun emilimi ve k.hidrat fermentasyonu", "Proteaz ve gastrik asit salgılanması",
   "K.hidrat sindirimi ve suyun emilimi", "Safra salgısı ve yağ emülsiyonu"],
  "**Jejunum ve duodenumda besinlerin emilimi gerçekleşir. İnce bağırsak immünolojik olarak da görev yapar (slayt 8). İnce bağırsaktan kalkan uyarılar besinlerin emilimi ve immünolojik etkilere... (slayt 10).**",
  ["Kolon", "Mide", "Kolon", "Slaytta yoktur"], None, K10)
F(9, T9,
  "Slayttaki şekilde ağız, ileum ve kolonun üçünde de gösterilen bakteri hangisidir?",
  ["Bacteroides", "Lactobacilli", "Staphylococci", "Streptococci", "Enterococci"],
  "**Şekil: Mouth — Peptostreptococcus, Fusobacterium, Bacteroides; Ileum — Coliforms, Bacteroides, Bifidobacterium, Clostridium; Colon — Bacteroides, Bifidobacterium, Clostridium, Enterococci.**",
  ["Mide ve duodenumda", "Mide ve duodenumda", "Mide ve duodenumda", "Yalnızca kolonda"], None, K9)
F(9, "lleum",
  "Slayttaki şekilde hem ileumda hem kolonda gösterilen ancak midede gösterilmeyen bakteri hangisidir?",
  ["Bifidobacterium", "Lactobacilli", "Streptococci", "Staphylococci", "Enterococci"],
  "**Şekil: Ileum — Coliforms, Bacteroides, Bifidobacterium, Clostridium; Colon — Bacteroides, Bifidobacterium, Clostridium, Enterococci; Stomach — Streptococci, Staphylococci, Lactobacilli, some fungi.**",
  ["Midede gösterilmiştir", "Midede gösterilmiştir", "Midede gösterilmiştir", "Yalnızca kolonda"], None, K9)
F(9, T9,
  "Slayttaki şekilde Clostridium hangi bölgelerde gösterilmiştir?",
  ["İleum ve kolon", "Mide ve duodenum", "Ağız ve mide", "Yalnızca ağız", "Duodenum ve ağız"],
  "**Şekil: Ileum — ... Clostridium; Colon — ... Clostridium.**",
  ["Şekilde yoktur", "Şekilde yoktur", "Şekilde yoktur", "Şekilde yoktur"], None, K9)
F(9, T9,
  "Slayttaki şekilde yalnızca kolonda gösterilen bakteri grubu hangisidir?",
  ["Enterococci", "Bacteroides", "Lactobacilli", "Streptococci", "Bifidobacterium"],
  "**Şekil: Colon — Bacteroides, Bifidobacterium, Clostridium, Enterococci.** Diğerleri başka bölgelerde de vardır.",
  ["Ağız ve ileumda da", "Mide ve duodenumda", "Mide ve duodenumda", "İleumda da"], None, K9)
F(9, "lleum",
  "Slayttaki şekilde yalnızca ileumda gösterilen bakteri grubu hangisidir?",
  ["Coliforms", "Bacteroides", "Clostridium", "Bifidobacterium", "Lactobacilli"],
  "**Şekil: Ileum — Coliforms, Bacteroides, Bifidobacterium, Clostridium.** Coliforms başka bölgede gösterilmemiştir.",
  ["Ağız ve kolonda da", "Kolonda da", "Kolonda da", "Mide ve duodenumda"], None, K9)
F(9, "Antimicrobiels",
  "Slayttaki şekle göre bağırsağın oksijenin en az, bakteri yükünün en fazla olduğu kısmı hangisidir?",
  ["Distal kısım", "Proksimal kısım", "Orta kısım", "Safra kanalı ağzı", "Tüm kısımlar eşittir"],
  "**Şekil (proksimal → distal): bacterial load 10² → 10¹¹ cfu/g artar; oxygen azalır.**",
  ["Ters", "Şekilde yoktur", "Şekilde yoktur", "Eşit değildir"], None, K9)
F(9, T9,
  "Slayttaki şekilde mantarların gösterildiği bölge hangisidir?",
  ["Mide", "Kolon", "İleum", "Ağız", "Duodenum"],
  "**Şekil: Stomach — Streptococci, Staphylococci, Lactobacilli, some fungi.**",
  ["Şekilde mantar yoktur", "Şekilde mantar yoktur", "Şekilde mantar yoktur", "Şekilde mantar yoktur"], None, K9)
F(9, "Inter-fold regions",
  "Mikrobiyotanın aynı organın farklı segmentlerinde de çeşitli olması bilgisi slayt 9'daki şekilde hangi bulguyla desteklenir?",
  ["Kolonda kıvrımlar arası bölge ile lümen içeriğinde baskın ailelerin farklı olması", "Mide ile kolonda bakteri yoğunluğunun ve türlerinin tamamen aynı olması",
   "İnce bağırsaktan kolona tüm segmentlerde yalnızca Lactobacillaceae ailesinin bulunması", "Oksijen düzeyinin tüm segmentlerde sabit olması", "Antimikrobiyal düzeyinin distale doğru artması"],
  "**Şekil: Inter-fold regions — Lachnospiraceae, Ruminococcaceae; Digesta — Bacteroidaceae, Prevotellaceae, Rikenellaceae.** (Slayt 8: Mikrobiyota, aynı organın farklı segmentlerinde de çeşitlidir.)",
  ["Yoğunluklar farklıdır", "Aileler farklıdır", "Oksijen azalır", "Antimikrobiyaller azalır"], None, K9)
F(11, "1,000,000+ genes",
  "Slayta göre insan mikrobiyomunun gen sayısı insan genomunun yaklaşık kaç katıdır?",
  ["40 katından fazla", "Yaklaşık yarısı", "Yaklaşık eşit", "Yaklaşık 2 katı", "Yaklaşık onda biri"],
  "**Human genome: 23,000 genes; Human microbiome: 1,000,000+ genes** (1.000.000 / 23.000 ≈ 43).",
  ["Ters", "Çok fazladır", "Çok fazladır", "Ters"], None, K11)
F(12, "Çeşitli metabolitler üreterek enterik nöronlar üzerinden SSS’deki",
  "Slaytlarda bağırsak mikrobiyotası ile beyin arasındaki ilişkiyi gösteren bilgiler arasında hangisi yoktur?",
  ["Bakterilerin beyin dokusunu kolonize etmesi", "KZYA'ların kan-beyin bariyeri üzerine etkisi", "Metabolitlerin enterik nöronlar üzerinden SSS'yi etkilemesi",
   "Bağırsak-beyin aksının duygulanımı etkilemesi", "Disbiyosiste SSS bozukluğu gelişmesi"],
  "**Çeşitli metabolitler üreterek enterik nöronlar üzerinden SSS'deki nöronları etkilemekte... (slayt 12); KZYA kan-beyin bariyeri üzerine etkilidir (slayt 17); Disbiyosis → CNS disruption (slayt 22).**",
  ["Slayt 17", "Slayt 12", "Slayt 12", "Slayt 22"], None, K12)
F(17, "Posanın fermentasyonunu yaparak gaz ve kısa zincirli yağ asitleri",
  "Kommensal mikropların ürettiği kısa zincirli yağ asitleri slayt 17'ye göre hangi süreçle oluşur?",
  ["Üst bağırsakta sindirilmeyen posanın fermentasyonuyla", "Mide asidinin proteazla parçalanmasıyla", "Safra asitlerinin karaciğerde sentezlenmesiyle",
   "Epitel hücrelerinin onarımı sırasında", "Vitamin K'nın yıkılmasıyla"],
  "**Kalın bağırsaktaki bakteriler, üst bağırsakta sindirilmeyen posaları kullanarak ... Posanın fermentasyonunu yaparak gaz ve kısa zincirli yağ asitleri ... ortaya çıkarırlar.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K17)
F(8, "Kolon ise biyoreaktör olup k.hidratların fermentasyonu ve suyun",
  "Kolonun 'biyoreaktör' olarak nitelendirilmesi slayt 17'deki hangi olayla uyumludur?",
  ["Bakterilerin posayı fermente ederek gaz ve KZYA oluşturması", "Mide florasından kalkan uyarıların proteaz salgısını artırması", "İnce bağırsağın immünolojik görev yapması",
   "Duodenumda besinlerin emilmesi", "Probiyotiklerin sindirim kanalında bakteriyosin salgılaması"],
  "**Kolon ise biyoreaktör olup k.hidratların fermentasyonu ve suyun emilimini sağlar.** Slayt 17: posanın fermentasyonu → gaz + KZYA.",
  ["Mide", "İnce bağırsak", "Duodenum", "Slayt 30"], None, K8)
F(18, "Bariyer sistemindeki elemanlardan birindeki anormallik, intestinal",
  "Geçirgen bağırsakla ilgili hangisi slaytlara göre yanlıştır?",
  ["Bariyer elemanlarındaki anormallik intestinal geçirgenliği azaltır", "Kommensal bakteriler ürünleriyle lümenden kaçabilir",
   "Yabancı antijenler lokal ve sistemik otoimmün hastalıkları tetikler", "Uzak dokulara (böbrek, pankreas) mikrobiyal translokasyon gözlenebilir", "Otoimmün hastaların çoğunda görülür"],
  "**Bariyer sistemindeki elemanlardan birindeki anormallik, intestinal geçirgenliği arttırır.**",
  ["Doğrudur (slayt 18)", "Doğrudur (slayt 20)", "Doğrudur (slayt 20)", "Doğrudur (slayt 26)"], None, K18)
F(21, T21,
  "Disbiyosisle ilgili hangisi slaytlara göre yanlıştır?",
  ["Mikrobiyota çeşitliliğini artırır", "Mikroorganizma oranlarındaki dengesizliktir", "Hücreler arası sıkı bağlantıları bozar",
   "Bakteri oranlarını değiştirir", "İmmün imbalansa yol açar"],
  "**Disbiyosiste, mikrobiyotadaki bakterilerin oranları değişir ve çeşitlilik azalır.**",
  ["Doğrudur (slayt 19)", "Doğrudur (slayt 19)", "Doğrudur (slayt 21)", "Doğrudur (slayt 22)"], None, K21)
F(27, "Aterosklerotik kalp hastalıkları",
  "Hem disbiyosis şemasında (kardiyovasküler) hem de geçirgen bağırsak etkilerinde ortak geçen tablo hangisidir?",
  ["Ateroskleroz", "Romatizmal ateş", "Konjenital kalp hastalığı", "Kardiyak tamponad", "Kapak stenozu"],
  "**Geçirgen bağırsak etkileri: ... Aterosklerotik kalp hastalıkları (slayt 27). Disbiyosis → Cardiovascular diseases: Atherosclerosis (slayt 22).**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "Tip 1 ve Tip 2 diyabet",
  "Disbiyosis şemasında metabolik sendrom altında yer alan ve slayt 27'de geçirgen bağırsak etkisi olarak da sayılan tablo hangisidir?",
  ["Diyabet", "İmmün homeostaz", "Hemofili", "Katarakt", "Kistik fibrozis"],
  "**Geçirgen bağırsak etkileri: ... Tip 1 ve Tip 2 diyabet (slayt 27). Metabolic syndrome: Obesity, Diabetes, Insulin resistance... (slayt 22).**",
  ["Normal mikrobiyotanın sonucudur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "Çölyak, otoimmun hepatitis, multiple sclerosis, sistemik lupus",
  "Çölyak hastalığı slaytlarda hangi kavramla ilişkilendirilmiştir?",
  ["Geçirgen bağırsağın otoimmün etkileriyle", "Fermente besinlerdeki probiyotik bakterilerle", "Prebiyotik gıdalarla", "Simbiyotik ürünlerle", "Kolonun biyoreaktör olarak fermentasyon göreviyle"],
  "**Geçirgen Bağırsak Etkileri: ... Otoimmun hastalıklar: Çölyak, otoimmun hepatitis...**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "Çölyak, otoimmun hepatitis, multiple sclerosis, sistemik lupus",
  "Aşağıdakilerden hangisi slaytta geçirgen bağırsakla ilişkili otoimmün hastalık örneği olarak verilmiştir?",
  ["Multipl skleroz", "Kistik fibrozis", "Hemofili", "Orak hücre anemisi", "Down sendromu"],
  "**Otoimmun hastalıklar: Çölyak, otoimmun hepatitis, multiple sclerosis, SLE, RA...**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K27)
F(26, "Bu olaylar zinciri otoimmüniteyi tetikleyen / kötüleştiren bir",
  "Otoimmünite ile geçirgen bağırsak ilişkisi hakkında hangisi slaytlara göre yanlıştır?",
  ["Sızdıran bağırsak otoimmüniteyi önler", "Otoimmün hastaların çoğunda sızdıran bağırsak görülür", "Yabancı antijenler sistemik otoimmün hastalık tetikler",
   "Enflamasyon dalgası otoimmüniteyi kötüleştirebilir", "Çölyak geçirgen bağırsak etkileri arasındadır"],
  "**Bu olaylar zinciri otoimmüniteyi tetikleyen / kötüleştiren bir enflamasyon dalgasına neden olur.**",
  ["Doğrudur (slayt 26)", "Doğrudur (slayt 20)", "Doğrudur (slayt 26)", "Doğrudur (slayt 27)"], None, K26)
F(29, "Kefir, boza, şıra",
  "Hangi seçenekte önce probiyotik içeren bir besin, sonra bir prebiyotik örneği verilmiştir?",
  ["Boza – soğan", "Soğan – boza", "Yer elması – kefir", "Tarhana – şıra", "Kefir – ev turşusu"],
  "**Kefir, boza, şıra, ev turşusu, tarhana gibi fermente besinler probiyotik içerir (slayt 29). Prebiyotik: Ör: Yer elması, soğan (slayt 32).**",
  ["Ters sıra", "Ters sıra", "İkisi de probiyotik", "İkisi de probiyotik"], None, K29)
F(30, "İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim",
  "Probiyotikleri prebiyotiklerden ayıran temel özellik slaytlara göre hangisidir?",
  ["Probiyotikler bakteri, prebiyotikler sindirilemeyen lifli gıda parçasıdır", "Probiyotikler sindirilemeyen lifli gıda parçası, prebiyotikler bakteridir",
   "İkisi de bakteriyosin salgılayan bakteridir", "Her ikisi de faydalı bakterileri besleyen sindirilemeyen lifli gıda parçasıdır", "Prebiyotikler mide asidine dayanıklı bakteridir"],
  "**...bakteriyosin salgılayan bakterilere probiyotik denir (slayt 30). Prebiyotikler → faydalı bakterilerin kolonda üremesini sağlayan sindirilemeyen lifli gıda parçalarıdır (slayt 32).**",
  ["Probiyotik gıda parçası değildir", "Ters", "Prebiyotik bakteri değildir", "Prebiyotik bakteri değildir"], None, K30)
F(30, "İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim",
  "Probiyotiklerin bağırsağa canlı ulaşabilmesi slayt 30'daki hangi özellikleriyle açıklanır?",
  ["Safra asitlerine ve mide asidine dayanıklı olmaları", "Bakteriyosin salgılamaları", "Sindirilemeyen lifli gıda parçası olmaları",
   "Kolonda fermente edilmeleri", "Kan yoluyla taşınmaları"],
  "**İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim kanalında canlı kalabilen ... bakterilere probiyotik denir.** Görsel (slayt 31): They reach the intestine alive.",
  ["Canlı kalmayı açıklamaz", "Prebiyotiktir", "Slaytta yoktur", "Slaytta yoktur"], None, K30)
F(7, "bir organ olarak düşünülmektedir.",
  "Slaytlarda bağırsak mikrobiyotası için kullanılan nitelendirmeler arasında hangisi yoktur?",
  ["Üçüncü böbrek", "İkinci beyin", "Gizli organ", "Karmaşık ekosistem", "Yeni bir organ"],
  "**...gizli bir organ olarak düşünülmektedir (slayt 7); ikinci beyin (slayt 5); karmaşık bir ekosistem (slayt 7); The microbiome can be considered a new 'organ' (slayt 14).**",
  ["Kullanılmıştır", "Kullanılmıştır", "Kullanılmıştır", "Kullanılmıştır"], None, K7)
F(4, "GİS mikrobiyom çeşitliliği ve",
  "Slaytlarda mikrobiyotanın büyüklüğünü vurgulayan bilgilerle ilgili hangisi yanlıştır?",
  ["Mikrobiyota ağırlık olarak beyinden hafiftir", "GİS mikrobiyomu çeşitlilik ve yoğunlukça en büyüktür", "GİS ~10¹⁴ bakteri içerir",
   "Mikrobiyomda 1.000.000'dan fazla gen vardır", "Mikrobiyomda 1000'den fazla tür vardır"],
  "**GİS mikrobiyom çeşitliliği ve yoğunluğu açısından en büyük (slayt 4).** Slayt 3: mikrobiyota 6 pound, beyin 3 pound.",
  ["Doğrudur", "Doğrudur", "Doğrudur (slayt 11)", "Doğrudur (slayt 11)"], None, K4)
F(25, "Metabolites",
  "Slayt 17'de kısa zincirli yağ asidi olarak geçen bütirat, asetat ve propiyonat slayt 25'teki iletişim şemasında hangi grupta yer alır?",
  ["Mikrobiyota metabolitleri", "Konak hormonları", "Konak sitokinleri", "Konak kemokinleri", "Konak nörotransmitterleri"],
  "**Microbiota Metabolites: Acetate, Butyrate, Propionate, Indole.**",
  ["Konak tarafı", "Konak tarafı", "Konak tarafı", "Konak tarafı"], None, K25)
F(29, "asidophilus, L.casei, Enterococcus faecium ve Bifidobacterium bu",
  "Enterococcus faecium slaytlarda hangi bağlamda geçmektedir?",
  ["Probiyotik bakteri olarak", "Mide florası üyesi olarak", "Prebiyotik gıda olarak", "Ağız florası üyesi olarak", "Patojen etkiler örneği olarak"],
  "**...Lactobacillus asidophilus, L.casei, Enterococcus faecium ve Bifidobacterium bu bakterileri içeren ürünler düzenli olarak tüketilmelidir.**",
  ["Slaytta yoktur", "Bakteridir, gıda değildir", "Slaytta yoktur", "Slaytta yoktur"], None, K29)
F(29, "asidophilus, L.casei, Enterococcus faecium ve Bifidobacterium bu",
  "Bifidobacterium için slaytlara göre hangisi doğrudur?",
  ["İleum-kolon florasında gösterilmiş ve probiyotik olarak sayılmıştır", "Yalnızca mide florasında gösterilmiştir",
   "Şemada patojen etkiler örneği olarak verilmiş, probiyotik sayılmamıştır", "Yalnızca ağız florasında gösterilmiştir", "Yer elması ve soğan gibi prebiyotik gıda örneği olarak verilmiştir"],
  "**Şekil (slayt 9): Ileum ve Colon — Bifidobacterium. Slayt 29: ... Enterococcus faecium ve Bifidobacterium bu bakterileri içeren ürünler düzenli olarak tüketilmelidir.**",
  ["Midede gösterilmemiştir", "Slaytta yoktur", "Ağızda gösterilmemiştir", "Bakteridir"], None, K29)
F(19, "bağırsak --- translokasyon --- sürekli enflamasyon --- hastalıklara",
  "Slayttaki disbiyosis zincirinde sürekli enflamasyondan hemen önce gelen basamak hangisidir?",
  ["Translokasyon", "Geçirgen bağırsak", "Sıkı bağlantıların bozulması", "Disbiyosis", "Hastalıklara davet"],
  "**...geçirgen bağırsak --- translokasyon --- sürekli enflamasyon --- hastalıklara davet.**",
  ["Geçirgen bağırsaktan öncedir", "Translokasyondan öncedir", "Zincirin başıdır", "Son basamaktır"], None, K19)
F(32, "prebiyotik kombinasyonları.",
  "Slayta göre simbiyotik bir ürün için hangi bileşim uygundur?",
  ["Kefir + yer elması", "Soğan + yer elması", "Kefir + boza", "Ev turşusu + tarhana", "Şıra + boza"],
  "**Simbiyotik → probiyotik ve prebiyotik kombinasyonları.** Kefir probiyotik (slayt 29), yer elması prebiyotik (slayt 32).",
  ["İkisi de prebiyotik", "İkisi de probiyotik", "İkisi de probiyotik", "İkisi de probiyotik"], None, K32)
F(28, "Toksik madde alımları",
  "Toksik madde alımı slaytlarda hangi bağlamda geçmektedir?",
  ["GİS mikrobiyotası üzerine olumsuz etki olarak", "Fermente besinlerde probiyotik kaynağı olarak", "Prebiyotik örneği olarak", "Simbiyotik ürünlerin prebiyotik bileşeni olarak", "Kommensal etkisi olarak"],
  "**GİS Mikrobiyotası Üzerine Olumsuz Etkiler: ... Toksik madde alımları...**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K28)
F(31, "Aids",
  "Görsele göre probiyotiklerin alınma yolu nasıl gösterilmiştir?",
  ["Gıda olarak alınabilirler", "Yalnızca damar yoluyla", "Yalnızca solunum yoluyla", "Yalnızca deri yoluyla", "Hiçbir yolla alınamazlar"],
  "**Probiotics: They can be ingested as food.** (Slayt 29: ev yoğurdu, kefir, peynir, boza, turşu, tarhana.)",
  ["Görselde yoktur", "Görselde yoktur", "Görselde yoktur", "Ters"], None, K31)
F(31, "Prevent harmful bacteria",
  "Görsele göre probiyotiklerin sağlık üzerine genel etkisi nasıl ifade edilmiştir?",
  ["Sağlığa yararlı etki oluştururlar", "Sağlığa zararlı etki oluştururlar", "Sağlık üzerinde etkisizdirler", "Yalnızca hastalığa yol açarlar", "Yalnızca toksin üretirler"],
  "**Probiotics: They produce beneficial effect on health.**",
  ["Ters", "Etkilidir", "Ters", "Ters"], None, K31)
F(24, "Geçirgen bağırsak sonucu bakteri translokasyonu",
  "Slayt 24'teki delik kovadan sızan suyun slayt 18'deki karşılığı hangisidir?",
  ["Kommensal bakterilerin ürünleriyle lümenden kaçması", "Probiyotiklerin asitlere dayanıp bağırsağa canlı ulaşması", "Kolonda suyun emilmesi",
   "Prebiyotiklerin kolonda faydalı bakterilerce fermente olması", "Mide asidinin salgılanması"],
  "**Geçirgen bağırsak sonucu bakteri translokasyonu (slayt 24).** Slayt 18: kommensal bakteriler ürünleri ile birlikte lümenden kaçabilirler ... BAKTERİYEL TRANSLOKASYON.",
  ["Yararlı etkidir", "Normal kolon işlevidir", "Prebiyotik etkisidir", "Mide işlevidir"], None, K24)
F(22, "cognition/pa",
  "Bağırsak-beyin aksının etkilediği 'duygulanım' disbiyosis şemasında hangi başlıkla ilişkilidir?",
  ["SSS bozukluğu (emosyonel disfonksiyon)", "Metabolik sendrom", "Kardiyovasküler hastalıklar (ateroskleroz)", "İmmün homeostaz (normal mikrobiyota)", "Karaciğer hastalıkları"],
  "**Dysbiosis → CNS disruption: Emotional dysfunction, cognition/pain modulation (slayt 22).** Slayt 12: aks duygulanımı etkiler.",
  ["Metabolik sendrom altında", "Ateroskleroz", "Normal mikrobiyotanın sonucudur", "Obezite, diyabet..."], None, K22)
F(20, "otoimmun hastalıkları",
  "Sızdıran bağırsağı olan bir hastada bağırsak lümeninden konağa giren patojen mikroorganizmaların hem lokal hem sistemik otoimmün tablo oluşturduğu düşünülüyor. Slayta göre bu tablonun başlangıç mekanizması hangisidir?",
  ["Yabancı antijenlerin bağırsak lümeninden konağa girmesi", "Mide florasının proteaz salgısını artırması", "Prebiyotiklerin faydalı bakterileri çoğaltması",
   "Kolonda suyun emiliminin artması", "Kommensallerin epitel onarımını uyarması"],
  "**Sızdıran bağırsak durumlarında yabancı antijenler (patojen mo.lar) bağırsak lümeninden konağa giriş yaparak lokal ve sistemik otoimmun hastalıkları tetikler.**",
  ["Slaytta yoktur", "Yararlı etkidir", "Normal kolon işlevidir", "Yararlı kommensal etkidir"], None, K20)
F(13, "Vitamin sentezi",
  "Slayt 13'te GİS mikrobiyotasının görevleri arasında sayılan 'vitamin sentezi'ne slayt 16'daki şemada hangi örnek verilmiştir?",
  ["Folat ve K vitamini", "C ve E vitamini", "A ve D vitamini", "Yalnızca C vitamini", "Yalnızca D vitamini"],
  "**Vitamin sentezi (slayt 13).** Slayt 16: Commensals — Produce folate and Vitamin K.",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K13)
F(32, "bakterilerin kolonda üremesini",
  "Probiyotik ve prebiyotikten fakir beslenmenin mikrobiyotaya olumsuz etkisi düşünüldüğünde, prebiyotiklerin bu açığı kapatmadaki rolü slayta göre hangisidir?",
  ["Faydalı bakterilerin kolonda üremesini sağlamak", "Bağırsağa doğrudan bakteriyosin taşımak", "Mide asidini artırmak",
   "Kolondaki bakterileri azaltmak", "Bağırsak geçirgenliğini artırmak"],
  "**Prebiyotikler → faydalı bakterilerin kolonda üremesini sağlayan sindirilemeyen lifli gıda parçalarıdır.** (Slayt 28: probiyotik ve prebiyotik gıdalardan fakir beslenme olumsuz etkidir.)",
  ["Probiyotik özelliğidir", "Slaytta yoktur", "Ters", "Ters"], None, K32)
F(13, "Zararlı maddelerin sindirimi",
  "Slayta göre GİS mikrobiyotasının zararlı maddelere yönelik görevi hangisidir?",
  ["Zararlı maddeleri sindirmek", "Zararlı maddeleri kana taşımak", "Zararlı maddeleri karaciğerde depolamak", "Zararlı maddeleri biriktirmek", "Zararlı maddelerin emilimini artırmak"],
  "**GİS Mikrobiyotasının Görevleri: ... Zararlı maddelerin sindirimi...**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K13)
F(13, "Enerji üretimi",
  "GİS mikrobiyotasının görevleri arasında slaytta metabolizmayla ilgili olarak hangisi sayılmıştır?",
  ["Enerji üretimi", "Kolesterol sentezi", "Glikojen depolanması", "Üre sentezi", "Bilirubin konjugasyonu"],
  "**GİS Mikrobiyotasının Görevleri: ... Enerji üretimi...**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K13)
F(32, "Bağırsak hc.lerini düzenler.",
  "Slayta göre prebiyotiklerin bağırsak hücrelerine etkisi hangisidir?",
  ["Bağırsak hücrelerini düzenler", "Bağırsak hücrelerini yıkar", "Vilüsleri küntleştirir", "Hücreler arası bağlantıları bozar", "Bağırsak hücrelerini etkilemez"],
  "**Prebiyotikler: ... Bağırsak hc.lerini düzenler.**",
  ["Ters", "Sızdıran bağırsak bulgusudur", "Disbiyosis bulgusudur", "Etkiler"], None, K32)
F(25, "Oxygen/nitrogen",
  "İletişim şemasında oksijen/azot türevi bileşikler hangi tarafta gösterilmiştir?",
  ["Konak hücrelerinin ürünleri arasında", "Mikrobiyota metabolitleri arasında", "Probiyotik besinler arasında", "Prebiyotik gıdalar arasında", "Şemada gösterilmemiştir"],
  "**Host: Cytokines, Chemokines, Oxygen/nitrogen derived compounds, Peptides, Neurotransmitters, Antimicrobial compounds, Hormones.**",
  ["Mikrobiyota: asetat, bütirat, propiyonat, indol", "Şemada yoktur", "Gösterilmiştir", "Şemada yoktur"], None, K25)
