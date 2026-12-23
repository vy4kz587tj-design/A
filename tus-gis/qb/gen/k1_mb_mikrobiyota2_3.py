# Mikrobiyota II, slayt 24-32: translokasyon görseli, mikrop-konak iletişimi, geçirgen bağırsak etkileri, olumsuz etkiler, probiyotik, prebiyotik
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]

K24 = "DELİK KOVA = SIZDIRAN BAĞIRSAK|Görsel: **delik kova** + aralanmış epitel → **geçirgen bağırsak sonucu bakteri translokasyonu**"
F(24, "Geçirgen bağırsak sonucu bakteri translokasyonu",
  "Slayt 24'teki delikli kovadan su sızan görsel ve aralanmış epitel çizimi hangi durumu temsil etmektedir?",
  ["Geçirgen bağırsak sonucu bakteri translokasyonu", "Normal bağırsak bariyerinin sağlamlığı", "Prebiyotiklerin kolonda fermentasyonu",
   "Probiyotiklerin bağırsağa canlı ulaşması", "Kalın bağırsakta posanın emilimi"],
  "**Geçirgen bağırsak sonucu bakteri translokasyonu** (slayt 24 başlığı).",
  ["Ters", "Slayt 32 konusudur", "Slayt 31 konusudur", "Slayt 17 konusudur"], None, K24)

K25 = "MİKROP ↔ KONAK KONUŞMASI|**Mikrobiyota** → metabolitler (**asetat, bütirat, propiyonat, indol**), peptitler, polisakkaritler, lipid molekülleri, vitaminler, **GABA**, **CLA** · **Konak** (immün hc., epitel hc., fibroblast, enterik sinir sistemi) → **sitokin, kemokin**, O₂/N₂ türevleri, peptit, nörotransmitter, antimikrobiyal bileşik, **hormon** · Ortak: **peptitler**"
T25 = "Mikroplar ve konakçı arasındaki bariyer"
F(25, "Indole",
  "Mikroplar ve konak arasındaki iletişim şemasında mikrobiyota metabolitleri olarak gösterilenler hangi seçenekte birlikte verilmiştir?",
  ["Asetat, bütirat, propiyonat, indol", "Sitokinler, kemokinler, hormonlar", "Nörotransmitterler, hormonlar, peptitler",
   "Oksijen/azot türevleri, sitokinler", "Antimikrobiyal bileşikler, kemokinler"],
  "**Microbiota Metabolites: Acetate, Butyrate, Propionate, Indole.** Sitokin, kemokin, hormon vb. konak hücrelerinin ürünleridir.",
  ["Konak ürünleridir", "Konak ürünleridir", "Konak ürünleridir", "Konak ürünleridir"], None, K25)
F(25, "Aminobutyric acid",
  "İletişim şemasında mikrobiyota tarafında gösterilen nörotransmitter yapısındaki molekül hangisidir?",
  ["GABA (γ-aminobütirik asit)", "Asetilkolin (kolin esteri)", "Dopamin (katekolamin)", "Histamin (biyojen amin)", "Adrenalin (epinefrin)"],
  "**Microbiota: ... γ-Aminobutyric acid (GABA), Conjugated linoleic acid (CLA).**",
  ["Şemada yoktur", "Şemada yoktur", "Şemada yoktur", "Şemada yoktur"], None, K25)
F(25, "linoleic acid (CLA)",
  "İletişim şemasında mikrobiyota tarafında gösterilen yağ asidi türevi hangisidir?",
  ["Konjuge linoleik asit (CLA)", "Araşidonik asit (AA)", "Eikozapentaenoik asit (EPA)", "Palmitik asit", "Stearik asit"],
  "**Microbiota: ... Conjugated linoleic acid (CLA).**",
  ["Şemada yoktur", "Şemada yoktur", "Şemada yoktur", "Şemada yoktur"], None, K25)
F(25, "Fibroblasts",
  "İletişim şemasında konak tarafında gösterilen hücreler/sistemler arasında hangisi yoktur?",
  ["Hepatositler", "İmmün hücreler", "Epitel hücreleri", "Fibroblastlar", "Enterik sinir sistemi"],
  "**Host: Immune cells, Epithelial cells, Fibroblasts, Enteric nervous system.**",
  ["Şemadadır", "Şemadadır", "Şemadadır", "Şemadadır"], None, K25)
F(25, "Cytokines",
  "İletişim şemasında konak hücrelerinin ürettiği moleküller arasında hangisi gösterilmemiştir?",
  ["Konjuge linoleik asit (CLA)", "Sitokinler", "Kemokinler", "Hormonlar", "Nörotransmitter maddeler"],
  "**Host: Cytokines, Chemokines, Oxygen/nitrogen derived compounds, Peptides, Neurotransmitters, Antimicrobial compounds, Hormones.** CLA mikrobiyota tarafındadır.",
  ["Konak ürünüdür", "Konak ürünüdür", "Konak ürünüdür", "Konak ürünüdür"],
  "Tuzak: CLA ve GABA MİKROBİYOTA tarafındadır.", K25)
F(25, "Polysaccharides",
  "İletişim şemasında mikrobiyota tarafındaki moleküller arasında hangisi gösterilmemiştir?",
  ["Sitokinler", "Polisakkaritler", "Lipid molekülleri", "Vitaminler", "İndol"],
  "**Microbiota: Metabolites (Acetate, Butyrate, Propionate, Indole), Peptides, Polysaccharides, Lipid molecules, Vitamins, GABA, CLA.** Sitokinler konak ürünüdür.",
  ["Mikrobiyota ürünüdür", "Mikrobiyota ürünüdür", "Mikrobiyota ürünüdür", "Mikrobiyota ürünüdür"], None, K25)
F(25, "Peptides",
  "İletişim şemasında hem mikrobiyota hem de konak tarafında yer alan molekül grubu hangisidir?",
  ["Peptitler", "Sitokinler", "GABA", "İndol", "Hormonlar"],
  "**Microbiota: ... Peptides ...; Host: ... Peptides ...**",
  ["Yalnız konak", "Yalnız mikrobiyota", "Yalnız mikrobiyota", "Yalnız konak"], None, K25)
F(25, T25,
  "Slayt 25'teki şemanın başlığına göre şema neyi konu almaktadır?",
  ["Mikroplar ve konakçı arasındaki bariyeri", "Probiyotiklerin yararlarını", "Bağırsak segmentlerine göre tür dağılımını",
   "Disbiyosisin sonuçlarını", "Prebiyotiklerin örneklerini"],
  "**Mikroplar ve konakçı arasındaki bariyer** — Communication between Microbes and Host.",
  ["Slayt 31", "Slayt 9", "Slayt 22", "Slayt 32"], None, K25)

K26 = "SIZDIRAN BAĞIRSAK: VİLÜS KÜNT → BOL YESE DE EKSİK|**Otoimmün hastaların çoğunda** sızdıran bağırsak · **Vilüsler küntleşir** → gıdalar emilemez → diyette bol olsa da **vitamin + mineral eksikliği** · Zincir → otoimmüniteyi **tetikleyen/kötüleştiren enflamasyon dalgası**"
F(26, "Otoimmün hastaların çoğunda sızdıran bağırsak varlığı görülür.",
  "Slayta göre otoimmün hastaların çoğunda hangisi görülür?",
  ["Sızdıran bağırsak varlığı", "Bağırsak florasının tamamen yokluğu", "Vilüslerde belirgin uzama", "Kolonun steril hale gelmesi", "Mikrobiyota çeşitliliğinin artması"],
  "**Otoimmün hastaların çoğunda sızdıran bağırsak varlığı görülür.**",
  ["Slaytta yoktur", "Vilüsler küntleşir", "Slaytta yoktur", "Disbiyosiste çeşitlilik azalır"], None, K26)
F(26, "Sızdıran bağırsak varlığında vilüsler küntleşir ve gıdalar düzgün bir",
  "Slayta göre sızdıran bağırsak varlığında vilüslerde hangi değişiklik olur?",
  ["Küntleşir", "Uzar", "Sayıca artar", "Hipertrofiye olur", "Değişmez"],
  "**Sızdıran bağırsak varlığında vilüsler küntleşir ve gıdalar düzgün bir şekilde emilemez.**",
  ["Ters", "Slaytta yoktur", "Slaytta yoktur", "Değişir"], None, K26)
F(26, "vitamin ve mineral eksikliği gösteriyor.",
  "Slayta göre sızdıran bağırsağı olan kişiler diyetle bol miktarda almalarına rağmen hangi eksikliği gösterir?",
  ["Vitamin ve mineral eksikliği", "Yalnızca su eksikliği", "Yalnızca protein fazlalığı", "Yalnızca karbonhidrat fazlalığı", "Hiçbir eksiklik göstermez"],
  "**Kişiler diyetlerinde bol miktarda alıyor olsa bile vitamin ve mineral eksikliği gösteriyor.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Ters"], None, K26)
F(26, "Sızdıran bağırsak varlığında vilüsler küntleşir ve gıdalar düzgün bir",
  "Otoimmün hastalığı olan bir kişi vitamin ve mineralden zengin besinleri bol miktarda tüketmesine rağmen eksiklik bulguları gösteriyor. Slayta göre en olası açıklama hangisidir?",
  ["Sızdıran bağırsakta vilüslerin küntleşmesiyle emilimin bozulması", "Kolonda posa fermentasyonunun artması", "Mide florasının proteaz salgısını artırması",
   "Kommensallerin kolonda folat ve K vitamini üretmesinin artması", "Prebiyotiklerin kolonda faydalı bakterileri çoğaltması"],
  "**Sızdıran bağırsak varlığında vilüsler küntleşir ve gıdalar düzgün bir şekilde emilemez. Kişiler diyetlerinde bol miktarda alıyor olsa bile vitamin ve mineral eksikliği gösteriyor.**",
  ["Eksikliğe yol açmaz", "Eksikliğe yol açmaz", "Ters; vitamin üretimidir", "Yararlı etkidir"], None, K26)
F(26, "Bu olaylar zinciri otoimmüniteyi tetikleyen / kötüleştiren bir",
  "Slayta göre sızdıran bağırsaktaki olaylar zinciri neye neden olur?",
  ["Otoimmüniteyi tetikleyen veya kötüleştiren enflamasyon dalgasına", "Otoimmüniteyi tamamen ortadan kaldıran bir iyileşmeye",
   "Vilüslerin uzamasına ve emilimin artmasına", "Bağırsak florasının çeşitlenmesine", "Mikrobiyotanın steril hale gelmesine"],
  "**Bu olaylar zinciri otoimmüniteyi tetikleyen / kötüleştiren bir enflamasyon dalgasına neden olur.**",
  ["Ters", "Vilüsler küntleşir", "Slaytta yoktur", "Slaytta yoktur"], None, K26)
F(26, "Sızdıran bağırsak varlığında vilüsler küntleşir ve gıdalar düzgün bir",
  "Slayta göre sızdıran bağırsakta beslenme ile ilgili olayların sırası hangisinde doğru verilmiştir?",
  ["Vilüslerin küntleşmesi → gıdaların düzgün emilememesi → vitamin ve mineral eksikliği",
   "Vitamin ve mineral eksikliği → vilüslerin küntleşmesi → gıdaların düzgün emilememesi",
   "Gıdaların düzgün emilememesi → vitamin ve mineral eksikliği → vilüslerin küntleşmesi",
   "Vilüslerin küntleşmesi → vitamin ve mineral eksikliği → gıdaların düzgün emilememesi",
   "Vitamin ve mineral eksikliği → gıdaların düzgün emilememesi → vilüslerin küntleşmesi"],
  "**Sızdıran bağırsak varlığında vilüsler küntleşir ve gıdalar düzgün bir şekilde emilemez. Kişiler ... vitamin ve mineral eksikliği gösteriyor.**",
  ["Eksiklik sonuçtur", "Küntleşme ilk basamaktır", "Emilim bozukluğu eksiklikten öncedir", "Ters"], None, K26)
F(26, "Otoimmün hastaların çoğunda sızdıran bağırsak varlığı görülür.",
  "Sızdıran bağırsağın etkileri ile ilgili aşağıdakilerden hangileri slayta göre doğrudur?\nI. Otoimmün hastaların çoğunda sızdıran bağırsak görülür.\nII. Vilüsler uzar ve emilim artar.\nIII. Olaylar zinciri otoimmüniteyi kötüleştiren enflamasyona neden olabilir.",
  R3, "**Otoimmün hastaların çoğunda sızdıran bağırsak varlığı görülür. Sızdıran bağırsak varlığında vilüsler küntleşir ... Bu olaylar zinciri otoimmüniteyi tetikleyen / kötüleştiren bir enflamasyon dalgasına neden olur.** II yanlıştır.",
  ["III de doğrudur", "II yanlıştır", "II yanlıştır", "II yanlıştır"], None, K26, a="C", shuf=False)

K27 = "GEÇİRGEN BAĞIRSAK ETKİLERİ (9)|1. **İBH**\n2. **Otoimmün**: Çölyak, otoimmün hepatit, MS, SLE, RA\n3. **NAFLD** (non alkolik yağlanma)\n4. **Tip 1 + Tip 2 DM**\n5. **Alerji**\n6. **Psikiyatrik**\n7. **Obezite – metabolik sendrom**\n8. **Aterosklerotik kalp hastalığı**"
F(27, "Enflamatuar bağırsak hastalığı",
  "Slaytta geçirgen bağırsak etkileri arasında hangisi sayılmamıştır?",
  ["Kistik fibrozis", "Enflamatuar bağırsak hastalığı", "Alerji", "Psikiyatrik hastalıklar", "Tip 1 diyabet"],
  "**Geçirgen Bağırsak Etkileri: Enflamatuar bağırsak hastalığı, Otoimmun hastalıklar, Non alkolik karaciğer yağlanması, Tip 1 ve Tip 2 diyabet, Alerji, Psikiyatrik hastalıklar, Obezite-Metabolik sendrom, Aterosklerotik kalp hastalıkları.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K27)
F(27, "Çölyak, otoimmun hepatitis, multiple sclerosis, sistemik lupus",
  "Slaytta geçirgen bağırsakla ilişkili otoimmün hastalık örnekleri arasında hangisi sayılmamıştır?",
  ["Hemofili", "Çölyak", "Otoimmün hepatit", "Multipl skleroz", "Romatoid artrit"],
  "**Otoimmun hastalıklar: Çölyak, otoimmun hepatitis, multiple sclerosis, sistemik lupus eritematozus (SLE), romatoid artrit (RA)...**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K27)
F(27, "Tip 1 ve Tip 2 diyabet",
  "Slaytta geçirgen bağırsak etkileri arasında hangi diyabet tipleri sayılmıştır?",
  ["Tip 1 ve Tip 2 diyabet", "Yalnızca Tip 1 diyabet", "Yalnızca Tip 2 diyabet", "Yalnızca gestasyonel diyabet", "Diyabet sayılmamıştır"],
  "**Geçirgen bağırsak etkileri: ... Tip 1 ve Tip 2 diyabet.**",
  ["Tip 2 de sayılmıştır", "Tip 1 de sayılmıştır", "Slaytta yoktur", "Sayılmıştır"], None, K27)
F(27, "Non alkolik karaciğer yağlanması",
  "Slaytta otoimmün hastalıklar dışında geçirgen bağırsak etkisi olarak sayılan karaciğer hastalığı hangisidir?",
  ["Non alkolik karaciğer yağlanması", "Alkolik karaciğer hastalığı", "Viral hepatit", "Kist hidatik", "Gilbert sendromu"],
  "**Geçirgen bağırsak etkileri: ... Non alkolik karaciğer yağlanması.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "Aterosklerotik kalp hastalıkları",
  "Slaytta geçirgen bağırsakla ilişkilendirilen kalp hastalığı grubu hangisidir?",
  ["Aterosklerotik kalp hastalıkları", "Romatizmal kalp hastalıkları", "Konjenital kalp hastalıkları", "Perikardiyal efüzyonlar", "Kapak prolapsusları"],
  "**Geçirgen bağırsak etkileri: ... Aterosklerotik kalp hastalıkları.** (Slayt 22: disbiyosis → ateroskleroz.)",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "Obezite- Metabolik sendrom- buna bağlı hastalıklar",
  "Slaytta geçirgen bağırsak etkileri arasında obezite ile birlikte hangisi sayılmıştır?",
  ["Metabolik sendrom ve buna bağlı hastalıklar", "Anoreksiya ve buna bağlı kaşeksi", "Hipotiroidi ve guatr", "Osteoporoz ve buna bağlı kemik kırıkları", "Anemi ve trombositopeni"],
  "**Obezite- Metabolik sendrom- buna bağlı hastalıklar.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "Psikiyatrik hastalıklar",
  "Aşağıdakilerden hangileri slaytta geçirgen bağırsak etkileri arasında sayılmıştır?\nI. Enflamatuar bağırsak hastalığı\nII. Alerji\nIII. Psikiyatrik hastalıklar\nIV. Tip 1 diyabet",
  R4, "**Geçirgen Bağırsak Etkileri: Enflamatuar bağırsak hastalığı ... Tip 1 ve Tip 2 diyabet, Alerji, Psikiyatrik hastalıklar...** Dördü de sayılmıştır.",
  ["III ve IV de sayılmıştır", "IV de sayılmıştır", "II de sayılmıştır", "I de sayılmıştır"], None, K27, a="E", shuf=False)
F(27, "eritematozus (SLE), romatoid artrit (RA), …",
  "Sistemik lupus eritematozus (SLE) slaytta geçirgen bağırsak etkileri içinde hangi başlık altında sayılmıştır?",
  ["Otoimmün hastalıklar", "Psikiyatrik hastalıklar", "Metabolik sendrom", "Alerji", "Enflamatuar bağırsak hastalığı"],
  "**Otoimmun hastalıklar: Çölyak, otoimmun hepatitis, multiple sclerosis, sistemik lupus eritematozus (SLE), romatoid artrit (RA)...**",
  ["Ayrı başlıktır", "Ayrı başlıktır", "Ayrı başlıktır", "Ayrı başlıktır"], None, K27)
F(27, "eritematozus (SLE), romatoid artrit (RA), …",
  "Aşağıdakilerden hangisi slaytta geçirgen bağırsak etkisi olarak sayılmıştır?",
  ["Romatoid artrit", "Osteoporoz", "Katarakt", "Orak hücre anemisi", "Hemokromatozis"],
  "**Otoimmun hastalıklar: ... romatoid artrit (RA)...**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K27)

K28 = "FLORAYI BOZANLAR|1. **Gebelikte yanlış beslenme**\n2. **Sezaryen**\n3. **Anne sütü almamak**\n4. **Çok temiz ortamda büyümek**\n5. **Toksik madde alımı**\n6. **İlaçlar** (antienflamatuar vb.)\n7. **Yüksek glisemik indeksli k.hidrat**, probiyotik/prebiyotikten **fakir** beslenme"
F(28, "Gebelikte yanlış beslenme",
  "Slaytta GİS mikrobiyotası üzerine olumsuz etkiler arasında hangisi sayılmamıştır?",
  ["Lifli gıdalardan zengin beslenme", "Gebelikte yanlış beslenme", "Sezaryen ile dünyaya gelmek", "Anne sütü almamak", "Toksik maddelerin alınması"],
  "**GİS Mikrobiyotası Üzerine Olumsuz Etkiler: Gebelikte yanlış beslenme, Sezeryan ile doğum, Anne sütü almamak, Çok temiz ortamda büyümek, Toksik madde alımları, ... Glisemik indeksi yüksek k.hidratlardan, probiyotik ve prebiyotik gıdalardan fakir beslenme.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K28)
F(28, "Çok temiz ortamda büyümek",
  "Aşağıdakilerden hangisi slaytta GİS mikrobiyotası üzerine olumsuz etki olarak sayılmıştır?",
  ["Çok temiz ortamda büyümek", "Vajinal yolla doğmak", "Anne sütüyle beslenmek", "Ev yoğurdu tüketmek", "Prebiyotik gıda tüketmek"],
  "**Olumsuz etkiler: ... Çok temiz ortamda büyümek...**",
  ["Olumsuz etki sayılan sezaryendir", "Olumsuz olan anne sütü ALMAMAKTIR", "Probiyotik içerir (slayt 29)", "Olumsuz olan prebiyotikten FAKİR beslenmedir"],
  "Tuzak: 'Çok temiz ortam' olumsuzdur; anne sütü ve probiyotik/prebiyotik olumlu.", K28)
F(28, "Sezeryan ile doğum",
  "Slayta göre doğum ve bebeklik dönemiyle ilgili GİS mikrobiyotasını olumsuz etkileyen durum hangisidir?",
  ["Sezaryen ile doğum", "Vajinal doğum", "Zamanında (term) doğum", "Anne sütüyle beslenme", "Ev yoğurdu tüketimi"],
  "**Olumsuz etkiler: ... Sezeryan ile doğum, Anne sütü almamak...**",
  ["Slaytta olumsuz sayılmamıştır", "Slaytta olumsuz sayılmamıştır", "Olumsuz olan almamaktır", "Probiyotik içerir"], None, K28)
F(28, "gıdalardan fakir beslenme",
  "Slayta göre beslenmeyle ilgili GİS mikrobiyotasını olumsuz etkileyen durum hangisidir?",
  ["Yüksek glisemik indeksli k.hidrattan, probiyotik ve prebiyotikten fakir beslenme", "Probiyotik ve prebiyotikten zengin, düşük glisemik indeksli beslenme",
   "Kefir, boza ve tarhana gibi fermente besinlerden zengin beslenme", "Yer elması ve soğan gibi lifli gıda parçalarından zengin beslenme",
   "Doğal yoğurt ve ev turşusu gibi fermente besinlerin düzenli tüketimi"],
  "**Glisemik indeksi yüksek k.hidratlardan, probiyotik ve prebiyotik gıdalardan fakir beslenme** olumsuz etkiler arasındadır.",
  ["Ters", "Probiyotik içerir (slayt 29)", "Prebiyotiktir (slayt 32)", "Probiyotik içerir (slayt 29)"], None, K28)
F(28, "Gebelikte yanlış beslenme",
  "Slayta göre gebelikle ilgili GİS mikrobiyotasını olumsuz etkileyen durum hangisidir?",
  ["Gebelikte yanlış beslenme", "Gebelikte fermente besin tüketimi", "Gebelikte lifli gıda tüketimi", "Gebelikte düzenli yürüyüş", "Gebelikte yeterli sıvı alımı"],
  "**Olumsuz etkiler: Gebelikte yanlış beslenme...**",
  ["Slaytta olumsuz sayılmamıştır", "Slaytta olumsuz sayılmamıştır", "Slaytta yoktur", "Slaytta yoktur"], None, K28)
F(28, "Anne sütü almamak",
  "Sezaryenle doğan, anne sütü almayan ve çok temiz bir ortamda büyüyen bir çocukta slayta göre GİS mikrobiyotası için ne beklenir?",
  ["Olumsuz etkilenmesi", "Güçlenmesi", "Hiç etkilenmemesi", "Çeşitliliğinin artması", "Tamamen steril kalması"],
  "**GİS Mikrobiyotası Üzerine Olumsuz Etkiler: ... Sezeryan ile doğum, Anne sütü almamak, Çok temiz ortamda büyümek...**",
  ["Ters", "Etkilenir", "Disbiyosiste çeşitlilik azalır", "Slaytta yoktur"], None, K28)
F(28, "Toksik madde alımları",
  "GİS mikrobiyotasını olumsuz etkileyen durumlarla ilgili aşağıdakilerden hangileri slaytta sayılmıştır?\nI. Probiyotik gıdalardan zengin beslenme\nII. Sezaryen ile doğum\nIII. Çok temiz ortamda büyümek\nIV. Toksik madde alımları",
  R4, "**Olumsuz etkiler: ... Sezeryan ile doğum, ... Çok temiz ortamda büyümek, Toksik madde alımları, ... probiyotik ve prebiyotik gıdalardan FAKİR beslenme.** I yanlıştır.",
  ["I yanlıştır", "I yanlıştır", "I yanlıştır", "I yanlıştır"], None, K28, a="D", shuf=False)

K29 = "PROBİYOTİK SOFRASI|Süt + fermente ürünler: **ev yoğurdu, kefir, peynir** · Bakteriler: **L. acidophilus, L. casei, E. faecium, Bifidobacterium** → **düzenli** tüketilmeli · Fermente besinler: **doğal yoğurt, kefir, boza, şıra, ev turşusu, tarhana**"
F(29, "asidophilus, L.casei, Enterococcus faecium ve Bifidobacterium bu",
  "Slaytta probiyotik olarak sayılan bakteriler arasında hangisi yoktur?",
  ["Staphylococcus aureus", "Lactobacillus acidophilus", "Lactobacillus casei", "Enterococcus faecium", "Bifidobacterium"],
  "**Süt, fermente ürünler (ev yoğurdu, kefir, peynir), Lactobacillus asidophilus, L.casei, Enterococcus faecium ve Bifidobacterium bu bakterileri içeren ürünler düzenli olarak tüketilmelidir.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K29)
F(29, "gibi fermente besinler probiyotik içerir.",
  "Slaytta probiyotik içeren fermente besinler arasında hangisi sayılmamıştır?",
  ["Soğan", "Kefir", "Boza", "Ev turşusu", "Tarhana"],
  "**Doğal yoğurt, Kefir, boza, şıra, Ev turşusu, Tarhana gibi fermente besinler probiyotik içerir.** Soğan prebiyotik örneğidir (slayt 32).",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"],
  "Tuzak: Soğan ve yer elması PREbiyotik; kefir, boza, turşu PRObiyotik.", K29)
F(29, "Kefir, boza, şıra",
  "Aşağıdakilerden hangisi slaytta probiyotik içeren fermente besin olarak sayılmıştır?",
  ["Şıra", "Yer elması", "Soğan", "Pirinç", "Beyaz ekmek"],
  "**Kefir, boza, şıra ... gibi fermente besinler probiyotik içerir.**",
  ["Prebiyotiktir", "Prebiyotiktir", "Slaytta yoktur", "Slaytta yoktur"], None, K29)
F(29, "asidophilus, L.casei, Enterococcus faecium ve Bifidobacterium bu",
  "Slaytta probiyotik olarak sayılan Lactobacillus türleri hangileridir?",
  ["L. acidophilus ve L. casei", "L. crispatus ve L. casei", "L. acidophilus ve L. crispatus", "L. bulgaricus ve L. reuteri", "L. gasseri ve L. jensenii"],
  "**...Lactobacillus asidophilus, L.casei, Enterococcus faecium ve Bifidobacterium...**",
  ["L. crispatus sayılmamıştır", "L. crispatus sayılmamıştır", "Slaytta yoktur", "Slaytta yoktur"], None, K29)
F(29, "Probiyotikler Yenilecek!",
  "'Nasıl Düzeltiriz?' başlıklı slayta göre GİS mikrobiyotası için ne önerilmektedir?",
  ["Probiyotiklerin yenmesi", "Fermente besinlerden kaçınılması", "Çok temiz ortamda yaşanması", "Süt ürünlerinin tamamen kesilmesi", "Yalnızca rafine şeker tüketilmesi"],
  "**Nasıl Düzeltiriz? Probiyotikler Yenilecek!**",
  ["Ters", "Olumsuz etkidir (slayt 28)", "Ters", "Yüksek glisemik indeks olumsuzdur"], None, K29)
F(29, "Süt, fermente ürünler (ev yoğurdu, kefir, peynir), Lactobacillus",
  "Slaytta probiyotik kaynağı olan süt ve fermente ürünlere verilen örnekler hangileridir?",
  ["Ev yoğurdu, kefir, peynir", "Yer elması, soğan, pırasa", "Beyaz ekmek, pirinç, makarna", "Şeker, bal, reçel", "Kırmızı et, tavuk, balık"],
  "**Süt, fermente ürünler (ev yoğurdu, kefir, peynir)...**",
  ["Prebiyotik/slaytta yok", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K29)
F(29, "Tarhana",
  "Fermente besinlerden probiyotik almak isteyen bir kişiye slayta göre hangisi önerilebilir?",
  ["Tarhana", "Yer elması", "Soğan", "Rafine şeker", "Beyaz pirinç"],
  "**Doğal yoğurt, Kefir, boza, şıra, Ev turşusu, Tarhana gibi fermente besinler probiyotik içerir.**",
  ["Prebiyotiktir", "Prebiyotiktir", "Slaytta yoktur", "Slaytta yoktur"], None, K29)
F(29, "asidophilus, L.casei, Enterococcus faecium ve Bifidobacterium bu",
  "Slayta göre probiyotik bakterileri içeren ürünler nasıl tüketilmelidir?",
  ["Düzenli olarak", "Yalnızca hastalık sırasında", "Yılda bir kez", "Yalnızca gebelikte", "Hiç tüketilmemelidir"],
  "**...bu bakterileri içeren ürünler düzenli olarak tüketilmelidir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Ters"], None, K29)

K30 = "PROBİYOTİK KİMLİK KARTI|1. **İnsan kaynaklı**\n2. **Safra asidi + mide asidine dayanıklı**\n3. Sindirim kanalında **canlı kalabilen**\n4. **Bakteriyosin salgılayan** bakteri · Beslenme ↔ mikrobiyota ↔ **sağlık/hastalık**"
F(30, "İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim",
  "Slayta göre probiyotik nedir?",
  ["İnsan kaynaklı, asitlere dayanıklı, canlı kalabilen, bakteriyosin salgılayan bakteriler",
   "Faydalı bakterilerin kolonda üremesini sağlayan sindirilemeyen lifli gıda parçaları",
   "Probiyotik ve prebiyotik içeren ürünlerin birlikte kullanıldığı kombinasyonlar",
   "Kalın bağırsak bakterilerinin posadan oluşturduğu kısa zincirli yağ asitleri",
   "Mikrobiyota içindeki mikroorganizma oranlarında ortaya çıkan dengesizlikler"],
  "**İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim kanalında canlı kalabilen bakteriyosin salgılayan bakterilere probiyotik denir.**",
  ["Prebiyotiktir", "Simbiyotiktir", "KZYA'dır", "Disbiyosistir"], None, K30)
F(30, "İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim",
  "Slayttaki probiyotik tanımında yer almayan özellik hangisidir?",
  ["Mide asidinde hızla ölmesi", "İnsan kaynaklı olması", "Safra asitlerine dayanıklı olması", "Bakteriyosin salgılaması", "Sindirim kanalında canlı kalabilmesi"],
  "**İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim kanalında canlı kalabilen bakteriyosin salgılayan bakterilere probiyotik denir.**",
  ["Tanımdadır", "Tanımdadır", "Tanımdadır", "Tanımdadır"], None, K30)
F(30, "kanalında canlı kalabilen bakteriyosin salgılayan bakterilere",
  "Slayta göre probiyotik bakterilerin salgıladığı madde hangisidir?",
  ["Bakteriyosin", "Ekzotoksin", "Endotoksin", "Koagülaz", "Hemolizin"],
  "**...sindirim kanalında canlı kalabilen bakteriyosin salgılayan bakterilere probiyotik denir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K30)
F(30, "İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim",
  "Slayttaki tanıma göre probiyotik bakterilerin kaynağı nedir?",
  ["İnsan", "Toprak", "Deniz suyu", "Kümes hayvanları", "Bitki kökleri"],
  "**İnsan kaynaklı olan ... bakterilere probiyotik denir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K30)
F(30, "İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim",
  "Slayta göre probiyotiklerin dayanıklı olması gereken iki faktör hangisidir?",
  ["Safra asitleri ve mide asidi", "Yüksek ısı ve ultraviyole ışını", "Kuruluk ve dondurma", "Tuz ve şeker", "Oksijen ve basınç"],
  "**...safra asitleri ve mide asidine dayanıklı...**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K30)
F(30, "Beslenme ve mikrobiyotayla yakından ilişkili, dolayısıyla hastalık",
  "Slayta göre hastalık ve sağlık mikrobiyota aracılığıyla neyle ilişkilidir?",
  ["Beslenme", "Kan grubu", "Göz rengi", "Boy uzunluğu", "Doğum mevsimi"],
  "**Beslenme ve mikrobiyotayla yakından ilişkili, dolayısıyla hastalık ve sağlık da beslenme ile ilişkilidir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K30)
F(30, "kanalında canlı kalabilen bakteriyosin salgılayan bakterilere",
  "Probiyotiklerle ilgili aşağıdakilerden hangileri slayttaki tanıma göre doğrudur?\nI. İnsan kaynaklıdır.\nII. Bakteriyosin salgılar.\nIII. Mide asidine dayanıksızdır.\nIV. Sindirim kanalında canlı kalabilir.",
  ["I ve II", "I ve III", "I, II ve IV", "II, III ve IV", "I, II, III ve IV"],
  "**İnsan kaynaklı olan safra asitleri ve mide asidine dayanıklı sindirim kanalında canlı kalabilen bakteriyosin salgılayan bakterilere probiyotik denir.** III yanlıştır.",
  ["IV de doğrudur", "III yanlıştır", "III yanlıştır", "III yanlıştır"], None, K30, a="C", shuf=False)

K31 = "PROBİYOTİK YARARLARI (6)|1. Bağırsağa **canlı ulaşır**\n2. **Sindirime yardım**\n3. **Bağırsak hareketini** iyileştirir\n4. **Gıda** olarak alınabilir\n5. Zararlı bakterilerin bağırsakta **çoğalmasını önler**\n6. Sağlığa **yararlı etki**"
F(31, "Prevent harmful bacteria",
  "Görsele göre probiyotiklerin zararlı bakterilere etkisi hangisidir?",
  ["Bağırsakta çoğalmalarını önler", "Bağırsakta çoğalmalarını artırır", "Kana geçmelerini kolaylaştırır", "Toksin üretimlerini artırır", "Zararlı bakterileri etkilemez"],
  "**Probiotics: Prevent harmful bacteria from multiplying in the intestine.**",
  ["Ters", "Görselde yoktur", "Görselde yoktur", "Etkiler"], None, K31)
F(31, "intestine alive.",
  "Görsele göre probiyotiklerin bağırsağa ulaşma şekli nasıl ifade edilmiştir?",
  ["Bağırsağa canlı ulaşırlar", "Bağırsağa ölü ulaşırlar", "Midede tamamen sindirilirler", "Yalnızca kan yoluyla ulaşırlar", "Bağırsağa hiç ulaşamazlar"],
  "**Probiotics: They reach the intestine alive.** (Slayt 30: sindirim kanalında canlı kalabilen.)",
  ["Ters", "Asitlere dayanıklıdır", "Görselde yoktur", "Ulaşırlar"], None, K31)
F(31, "Aids",
  "Görselde probiyotiklerin yararları arasında hangisi gösterilmemiştir?",
  ["Bağırsak geçirgenliğini artırmak", "Sindirime yardım etmek", "Bağırsak hareketini iyileştirmek", "Gıda olarak alınabilmek", "Sağlığa yararlı etki oluşturmak"],
  "**Probiotics: reach the intestine alive; aids digestion; improves bowel movement; can be ingested as food; prevent harmful bacteria from multiplying; produce beneficial effect on health.**",
  ["Gösterilmiştir", "Gösterilmiştir", "Gösterilmiştir", "Gösterilmiştir"], None, K31)
F(31, "Aids",
  "Görsele göre probiyotiklerin sindirim ve bağırsak hareketine etkisi hangisidir?",
  ["Sindirime yardım eder, bağırsak hareketini iyileştirir", "Sindirimi yavaşlatır, bağırsak hareketini durdurur", "Sindirime etkisizdir, ishal yapar",
   "Sindirimi bozar, kabızlık yapar", "Yalnızca mide hareketini artırır"],
  "**Probiotics: Aids digestion; It improves bowel movement.**",
  ["Ters", "Görselde yoktur", "Görselde yoktur", "Görselde yoktur"], None, K31)

K32 = "PREBİYOTİK = BAKTERİNİN YEMEĞİ|Faydalı bakterilerin **kolonda** üremesini sağlayan **sindirilemeyen lifli gıda parçaları** (ör. **yer elması, soğan**) · Sindirim ↑ · Bağırsak hc. düzenler · İmmün sistemi **güçlendirir** · İltihabı **azaltır** · **Simbiyotik = probiyotik + prebiyotik**"
F(32, "bakterilerin kolonda üremesini",
  "Slayta göre prebiyotik nedir?",
  ["Faydalı bakterilerin kolonda üremesini sağlayan sindirilemeyen lifli gıda parçaları",
   "İnsan kaynaklı, asitlere dayanıklı ve bakteriyosin salgılayan canlı bakteriler",
   "Probiyotik ve prebiyotik içeren ürünlerin birlikte kullanıldığı kombinasyonlar",
   "Mide florasından kalkan uyarılarla salgılanan proteaz ve gastrik asit karışımı",
   "Kalın bağırsakta posanın fermentasyonuyla ortaya çıkan gaz ve yağ asitleri"],
  "**Prebiyotikler → faydalı bakterilerin kolonda üremesini sağlayan sindirilemeyen lifli gıda parçalarıdır.**",
  ["Probiyotiktir", "Simbiyotiktir", "Slayt 10", "Slayt 17 ürünleridir"], None, K32)
F(32, "gıda parçalarıdır. Ör: Yer",
  "Slaytta prebiyotiklere örnek olarak verilen gıdalar hangileridir?",
  ["Yer elması ve soğan", "Kefir ve boza", "Ev yoğurdu ve peynir", "Tarhana ve şıra", "Ev turşusu ve kefir"],
  "**...sindirilemeyen lifli gıda parçalarıdır. Ör: Yer elması, soğan.**",
  ["Probiyotik içerir", "Probiyotik içerir", "Probiyotik içerir", "Probiyotik içerir"],
  "Tuzak: Fermente besinler PRObiyotik; lifli yer elması-soğan PREbiyotik.", K32)
F(32, "prebiyotik kombinasyonları.",
  "Slayta göre simbiyotik nedir?",
  ["Probiyotik ve prebiyotik kombinasyonu", "Sindirilemeyen lifli gıda parçası", "Bakteriyosin salgılayan canlı bakteri", "Mikrobiyota oranlarındaki dengesizlik", "Kommensallerin lümenden kaçması"],
  "**Simbiyotik → probiyotik ve prebiyotik kombinasyonları.**",
  ["Prebiyotiktir", "Probiyotiktir", "Disbiyosistir", "Bakteriyel translokasyondur"], None, K32)
F(32, "İmmün sistemini güçlendirir.",
  "Slaytta prebiyotiklerin etkileri arasında hangisi sayılmamıştır?",
  ["Bağırsak geçirgenliğini artırma", "Sindirim sisteminin daha iyi çalışmasını sağlama", "Bağırsak hücrelerini düzenleme",
   "İmmün sistemi güçlendirme", "Vücutta iltihabı azaltma"],
  "**Prebiyotikler: Sindirim sis.nin daha iyi çalışmasını sağlar. Bağırsak hc.lerini düzenler. İmmün sistemini güçlendirir. Vücutta iltihabı azaltır.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K32)
F(32, "bakterilerin kolonda üremesini",
  "Slayta göre prebiyotikler faydalı bakterilerin hangi bölgede üremesini sağlar?",
  ["Kolon", "Mide", "Özofagus", "Ağız boşluğu", "Safra kesesi"],
  "**Prebiyotikler → faydalı bakterilerin kolonda üremesini sağlayan sindirilemeyen lifli gıda parçalarıdır.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K32)
F(32, "İmmün sistemini güçlendirir.",
  "Slayta göre prebiyotiklerin immün sisteme etkisi hangisidir?",
  ["Güçlendirir", "Baskılar", "Etkilemez", "Otoimmüniteyi başlatır", "Alerjiyi tetikler"],
  "**İmmün sistemini güçlendirir.**",
  ["Ters", "Etkiler", "Slaytta yoktur", "Slaytta yoktur"], None, K32)
F(32, "Vücutta iltihabı azaltır.",
  "Slayta göre prebiyotiklerin vücuttaki iltihaba etkisi hangisidir?",
  ["Azaltır", "Artırır", "Etkilemez", "Yalnızca kolonda artırır", "Kronikleştirir"],
  "**Vücutta iltihabı azaltır.**",
  ["Ters", "Etkiler", "Ters", "Ters"], None, K32)
F(32, "gıda parçalarıdır. Ör: Yer",
  "Diyetine yer elması ve soğan eklenen bir kişide slayta göre bu gıdaların etkisi nasıl açıklanır?",
  ["Faydalı bakterilerin kolonda üremesini sağlarlar", "Bağırsağa doğrudan canlı bakteri taşırlar", "Bakteriyosin salgılarlar",
   "Mide asidine dayanıklı bakteri içerirler", "Bağırsak geçirgenliğini artırırlar"],
  "**Prebiyotikler → faydalı bakterilerin kolonda üremesini sağlayan sindirilemeyen lifli gıda parçalarıdır. Ör: Yer elması, soğan.**",
  ["Probiyotik özelliğidir", "Probiyotik özelliğidir", "Probiyotik özelliğidir", "Ters"],
  "Tuzak: Prebiyotik bakteri DEĞİLDİR, bakteriyi besler.", K32)
F(32, "prebiyotik kombinasyonları.",
  "Probiyotik, prebiyotik ve simbiyotik kavramlarıyla ilgili eşleştirmelerden hangisi yanlıştır?",
  ["Prebiyotik – bakteriyosin salgılayan canlı bakteri", "Probiyotik – insan kaynaklı, asitlere dayanıklı bakteri", "Simbiyotik – probiyotik ve prebiyotik kombinasyonu",
   "Prebiyotik – sindirilemeyen lifli gıda parçası", "Kefir – probiyotik içeren fermente besin"],
  "**Prebiyotikler → faydalı bakterilerin kolonda üremesini sağlayan sindirilemeyen lifli gıda parçalarıdır ... Simbiyotik → probiyotik ve prebiyotik kombinasyonları.** Bakteriyosin salgılayan bakteri probiyotiktir.",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K32)
F(32, "Bağırsak hc.lerini düzenler.",
  "Prebiyotiklerle ilgili aşağıdakilerden hangileri slayta göre doğrudur?\nI. Sindirim sisteminin daha iyi çalışmasını sağlar.\nII. Bağırsak hücrelerini düzenler.\nIII. Vücutta iltihabı azaltır.\nIV. Bakteriyosin salgılayan canlı bakterilerdir.",
  R4, "**Sindirim sis.nin daha iyi çalışmasını sağlar. Bağırsak hc.lerini düzenler. İmmün sistemini güçlendirir. Vücutta iltihabı azaltır.** IV probiyotik tanımıdır.",
  ["III de doğrudur", "IV yanlıştır", "IV yanlıştır", "IV yanlıştır"], None, K32, a="B", shuf=False)
