# Slayt 31-42: boyanma, toksijenite deneyleri, Schick, ribotiplendirme, toksoit aşı, diğer Corynebacterium türleri
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]

K31 = "NEISSER/ALBERT: GÖVDE SARI, UÇ MOR|Boyalar: **1.** Gram **2.** Metilen mavisi **3.** Neisser/Albert · Basil **gövdesi sarı-kahverengi**, **uçtaki metakromatik cisimcikler MOR**"
F(31, "kısımlarında bulunan metakromatik",
  "Slayta göre Neisser/Albert boyasında basil gövdesi hangi renkte boyanır?",
  ["Sarı-kahverengi", "Mor", "Mavi", "Kırmızı", "Yeşil"],
  "**Basil gövdesi sarı-kahverengi, basilin uç kısımlarında bulunan metakromatik cisimcikler mor boyanır.**",
  ["Uçtaki metakromatik cisimcikler mor", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K31)
F(31, "cisimcikler mor boyanır.",
  "Slayta göre Neisser/Albert boyasında basilin uç kısımlarındaki metakromatik cisimcikler hangi renkte boyanır?",
  ["Mor", "Sarı-kahverengi", "Yeşil", "Siyah", "Renksiz kalır"],
  "**...basilin uç kısımlarında bulunan metakromatik cisimcikler mor boyanır.**",
  ["Gövde böyle boyanır", "Slaytta yoktur", "Slaytta yoktur", "Boyanır"], None, K31)
F(31, "3. Neisser / Albert",
  "Slayta göre C. diphtheriae laboratuvar tanısında sayılan boyama yöntemleri arasında hangisi yoktur?",
  ["Giemsa", "Gram", "Metilen mavisi", "Neisser", "Albert"],
  "**Boyanma: 1. Gram 2. Metilen mavisi 3. Neisser / Albert.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K31)

K32 = "TOKSİJENİTE = ELEK + PCR|**Elek test** = in vitro immünodifüzyon (doku kültürü tarafsızlaştırma geleneği) · Alternatif: **CDC'nin PCR temelli nükleik asit çoğaltma** yöntemi → **tox geni** · PCR hem **izole suşta** hem **direkt klinik örnekte** (membran sürüntüsü/biyopsi)"
F(32, "C. diphtheriae ekzotoksin üretimi kontrol edilir.",
  "Slayta göre toksijenite deneyinde ne kontrol edilir?",
  ["C. diphtheriae'nin ekzotoksin üretimi", "Bakterinin oda ısısındaki hareket yeteneği", "Kapsül varlığı", "Spor varlığı", "Katalaz aktivitesi"],
  "**Toksijenite Deneyi: C. diphtheriae ekzotoksin üretimi kontrol edilir.**",
  ["Hareketsizdir", "Kapsülsüzdür", "Sporsuzdur", "Katalaz testi ayrı bir testtir"], None, K32)
F(32, "tarafsızlaştırma deneyi (in- vitro immünodifüzyon deneyi = Elek test)",
  "Slayta göre Elek test hangi yöntemin adıdır?",
  ["İn vitro immünodifüzyon deneyi", "İn vivo hayvan deneyi", "PCR temelli nükleik asit çoğaltma", "Serolojik antikor ölçümü", "Alerjik deri testi"],
  "**...doku kültürü tarafsızlaştırma deneyi (in-vitro immünodifüzyon deneyi = Elek test).**",
  ["Kobay deneyidir", "CDC alternatifidir", "Antikor seviyesi ölçer", "Schick testidir"], None, K32)
F(32, "(CDC) tarafından geliştirilen PCR temelli nükleik asit çoğaltma",
  "Slayta göre toksijenite için Elek teste alternatif yöntem hangisidir?",
  ["CDC tarafından geliştirilen PCR temelli nükleik asit çoğaltma yöntemi", "Kişinin difteriye duyarlılığını ölçen Schick testi", "Anton testi", "CAMP testi", "Amin testi"],
  "**Alternatif yöntem ise, CDC tarafından geliştirilen PCR temelli nükleik asit çoğaltma yöntemi.**",
  ["Duyarlılığı gösterir", "Listeria testidir", "Listeria testidir", "Gardnerella testidir"], None, K32)
F(32, "yöntemi. Yöntem; izole suşlarda ve direkt klinik örneklerde",
  "Slayta göre CDC'nin PCR temelli yöntemi tox genini hangi örneklerde saptar?",
  ["İzole suşlarda ve direkt klinik örneklerde", "Yalnızca izole suşlarda", "Yalnızca kan serumunda", "Yalnızca kobaydan alınan doku örneklerinde", "Yalnızca idrarda"],
  "**Yöntem; izole suşlarda ve direkt klinik örneklerde (membran sürüntüsü veya biyopsi) tox genini saptar.**",
  ["Direkt örnekte de", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K32)
F(32, "(membran sürüntüsü veya biyopsi) tox genini saptar.",
  "Slayta göre PCR temelli yöntemde hangi gen saptanır?",
  ["tox geni", "mecA geni", "inlA geni", "actA geni", "16S rRNA geni"],
  "**...(membran sürüntüsü veya biyopsi) tox genini saptar.**",
  ["Slaytta yoktur", "Listeria internalin geni", "Listeria ActA geni", "Slaytta yoktur"], None, K32)

K33 = "TOKSİNSİZ SUŞ DA ÖNEMLİ: SEPTİ-ENDO-ARTRİT-OSTEO-APSE|Toksin oluşturmayan suşlar: **septisemi, endokardit, septik artrit, osteomiyelit, apse** → ihmal edilmemeli"
F(33, "C. diphtheriae’nin toksin oluşturmayan suşları:",
  "Slayta göre C. diphtheriae'nin toksin oluşturmayan suşları hangi hastalıklarla ilişkilidir?",
  ["Septisemi, endokardit, septik artrit, osteomiyelit, apse", "Boğaz difterisi, larinks difterisi ve burun difterisi", "Eritrazma ve böbrek taşı",
   "Bakteriyel vajinoz", "Erizipeloid ve farenjit"],
  "**C. diphtheriae'nin toksin oluşturmayan suşları: Septisemi, Endokardit, Septik artrit, Osteomiyelit, Apse oluşumu gibi hastalıklarla ilişkili olduğu için ihmal edilmemelidir.**",
  ["Toksinle oluşur", "C. minutissimum ve C. urealyticum", "Gardnerella", "Erysipelothrix ve Arcanobacterium"], None, K33)
F(33, " Osteomiyelit",
  "Slayta göre C. diphtheriae'nin toksin oluşturmayan suşlarının ilişkili olduğu hastalıklar arasında hangisi yoktur?",
  ["Menenjit", "Septisemi", "Endokardit", "Septik artrit", "Osteomiyelit"],
  "**Septisemi, Endokardit, Septik artrit, Osteomiyelit, Apse oluşumu.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K33)
F(33, "gibi hastalıklarla ilişkili olduğu için ihmal edilmemelidir.",
  "Slayta göre toksin oluşturmayan C. diphtheriae suşları için hangisi doğrudur?",
  ["İhmal edilmemelidir", "Hastalık yapmadıkları için rapor edilmez", "Yalnızca psödomembran yaparlar", "Yalnızca deri florasıdır", "Yalnızca kobayda hastalık yapar"],
  "**...ihmal edilmemelidir.**",
  ["Hastalık yaparlar", "Psödomembran toksinle olur", "Slaytta yoktur", "Slaytta yoktur"], None, K33)

K34 = "İN VİVO KOBAY: EN ÖNEMLİ BULGU BÖBREK ÜSTÜ BEZİ|**24 saatlik** kültürden **1 cm³**, kobay **deri altına** · Toksin varsa **en geç 4 günde** ölür · Şırınga yerinde **ödemli infiltrasyon**, yakın lenf bezinde **büyüme**, iç organlarda **hiperemi**, boşluklarda **transüda**, **%50 midede ülser** · EN ÖNEMLİ: **böbrek üstü bezinde şişlik ve kızarıklık**"
F(34, "edilir. Suş toksin oluşturuyorsa hayvan en geç 4 günde ölür.",
  "Slayta göre in vivo toksijenite deneyinde toksin oluşturan suş verilen kobay en geç kaç günde ölür?",
  ["4 gün", "1 gün", "10 gün", "20 gün", "30 gün"],
  "**Suş toksin oluşturuyorsa hayvan en geç 4 günde ölür.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K34)
F(34, " Bakterinin 24 saatlik kültüründen, 1cm3 kobayın deri altına şırınga",
  "Slayta göre in vivo toksijenite deneyinde kobaya ne kadar ve nereye verilir?",
  ["1 cm³, deri altına", "10 cm³, kas içine", "1 cm³, damar içine", "5 cm³, karın içine", "0,1 cm³, deri içine"],
  "**Bakterinin 24 saatlik kültüründen, 1cm3 kobayın deri altına şırınga edilir.**",
  ["Miktar ve yol farklı", "Deri altıdır", "Slaytta yoktur", "Slaytta yoktur"], None, K34)
F(34, " En önemli bulgu; böbrek üstü bezinde şişlik ve kızarıklık.",
  "Slayta göre in vivo toksijenite deneyinde en önemli bulgu hangisidir?",
  ["Böbrek üstü bezinde şişlik ve kızarıklık", "Midede ülser", "Lenf bezlerinde büyüme", "İç organlarda hiperemi", "Vücut boşluklarında transüda toplanması"],
  "**En önemli bulgu; böbrek üstü bezinde şişlik ve kızarıklık.**",
  ["Bulgudur, en önemlisi değildir", "Bulgudur, en önemlisi değildir", "Bulgudur, en önemlisi değildir", "Bulgudur, en önemlisi değildir"], None, K34)
F(34, "%50’nde midede ülser saptanır.",
  "Slayta göre in vivo toksijenite deneyinde olguların yüzde kaçında midede ülser saptanır?",
  ["%50", "%5", "%20", "%75", "%95"],
  "**...olguların %50'nde midede ülser saptanır.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Toksoit aşının etkinliğidir"], None, K34)
F(34, " Şırınga yerinde ödemli infiltrasyon, yakın lenf bezlerinde büyüme,",
  "Slayta göre in vivo toksijenite deneyinde şırınga yerinde ne görülür?",
  ["Ödemli infiltrasyon", "Gri psödomembran", "Kırmızımsı-kahve yama", "Clue cell", "Presipitasyon çizgileri"],
  "**Şırınga yerinde ödemli infiltrasyon, yakın lenf bezlerinde büyüme, iç organlarda hiperemi, vücut boşluklarında transüda.**",
  ["Boğazda olur", "Eritrazma lezyonu", "Gardnerella bulgusu", "Elek testinde olur"], None, K34)
F(34, " İn vitro (Elek testi)",
  "Slayta göre toksijenite deneyi hangi iki başlık altında verilmiştir?",
  ["İn vitro (Elek testi) ve in vivo (hayvan deneyi)", "Serolojik testler ve alerjik deri testleri", "Kültür ve mikroskopi", "PFGE ve ribotiplendirme", "Biyotiplendirme ve CAMP"],
  "**Toksijenite Deneyi: İn vitro (Elek testi), İn vivo (hayvan deneyi).**",
  ["Schick ve antikor ölçümüdür", "Tanının diğer adımlarıdır", "Moleküler tiplendirmedir", "Farklı testlerdir"], None, K34)
F(34, " vücut boşluklarında transüda, olguların",
  "Slayta göre in vivo toksijenite deneyinde vücut boşluklarında ne birikir?",
  ["Transüda", "Eksüda", "Kan", "Safra", "Lenf"],
  "**...iç organlarda hiperemi, vücut boşluklarında transüda.**",
  ["Slaytta transüda yazar", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K34)

K35 = "ELEK = FİLTRE KAĞIDI + PRESİPİTASYON|Üremiş bakterinin üzerine **filtre kağıtları** · Toksin varsa birleşir → **presipitasyon çizgileri** · Kağıt eni **0,5 cm** · **%20 at serumlu jeloz** · Suş **şeride dik** ekilir · **37°C'de 18., 24., 48. saatler**"
F(35, "Besiyerinde üremiş bakterilerin üzerine antitoksin emdirilmiş",
  "Slayta göre Elek testinde besiyerinde üremiş bakterilerin üzerine ne yerleştirilir?",
  ["Emdirilmiş filtre kağıtları", "Steril cam lamel", "Gümüş disk", "Kobay dokusu", "Mukus tabakası"],
  "**Besiyerinde üremiş bakterilerin üzerine emdirilmiş filtre kağıtları yerleştirilir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "O in vivo deneydir", "Slaytta yoktur"], None, K35)
F(35, "Toksin varsa, antitoksinle birleşecek ve presipitasyon çizgileri",
  "Slayta göre Elek testinde toksin varsa ne oluşur?",
  ["Presipitasyon çizgileri", "Gri-siyah koloni", "Kahverengi hale", "Beta hemoliz zonu", "Balık kokusu"],
  "**Toksin varsa ... presipitasyon çizgileri oluşacak.**",
  ["Tellüritli bsy.", "CTBA sisteinaz", "Listeria", "Gardnerella amin testi"], None, K35)
F(36, " 0.5cm ende antitoksin emdirilmiş kağıt",
  "Slayta göre Elek testinde kullanılan kağıt şeridin eni kaç cm'dir?",
  ["0,5 cm", "2 cm", "5 cm", "0,1 cm", "1,5 cm"],
  "**0.5cm ende ... kağıt.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K35)
F(36, " %20 at serumlu jeloz bsy.",
  "Slayta göre Elek testinde hangi besiyeri kullanılır?",
  ["%20 at serumlu jeloz", "%75 serumlu Löffler", "Potasyum tellüritli agar", "Kolistin-nalidiksik agar", "Koyun kanlı agar"],
  "**%20 at serumlu jeloz bsy.**",
  ["Löffler kültür bsy.dir", "Kültür bsy.dir", "Selektif kültür bsy.dir", "Listeria için kullanılır"], None, K35)
F(36, " Şerite dik olarak şüpheli difteri bakterisi,",
  "Slayta göre Elek testinde şüpheli difteri bakterisi şeride göre nasıl ekilir?",
  ["Şeride dik olarak", "Şeride paralel olarak", "Şeridin üzerine damlatılarak", "Besiyerinin kenarına", "Şeridin altına gömülerek"],
  "**Şerite dik olarak şüpheli difteri bakterisi, 37oC'de 18., 24. ve 48. saatlerde incelenir.**",
  ["Dik ekilir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K35)
F(36, "37oC’de 18., 24. ve 48. saatlerde incelenir.",
  "Slayta göre Elek testi hangi ısıda ve hangi saatlerde incelenir?",
  ["37°C'de 18., 24. ve 48. saatlerde", "22°C'de 24. ve 48. saatlerde", "4°C'de 1-2 gün sonra", "37°C'de yalnızca 72. saatte", "45°C'de 6. saatte"],
  "**Şerite dik olarak şüpheli difteri bakterisi, 37oC'de 18., 24. ve 48. saatlerde incelenir.**",
  ["Isı ve saatler farklı", "Listeria soğuk zenginleştirmesi", "Slaytta yoktur", "Slaytta yoktur"], None, K35)
F(36, " Presipitasyon bantları araştırılır.",
  "Slayta göre Elek testinde ne araştırılır?",
  ["Presipitasyon bantları", "Hemoliz zonu", "Metakromatik cisimcikler", "Clue cell", "Üreaz aktivitesi"],
  "**Presipitasyon bantları araştırılır.**",
  ["Listeria bulgusudur", "Boyama bulgusudur", "Gardnerella bulgusudur", "C. urealyticum özelliğidir"], None, K35)

K37 = "SCHICK: DUYARLILIK · 0,01 IU/mL SINIR|**Schick testi** = alerjik test: kişinin difteriye **duyarlı olup olmadığını** belirler · Serolojik: antikor **<0,01 IU/mL → yok**, **>0,01 IU/mL → bağışık**"
F(37, "Schick testi: Kişinin difteriye duyarlı olup olmadığı, vücudunda",
  "Slayta göre Schick testi neyi belirler?",
  ["Kişinin difteriye duyarlı olup olmadığını", "Suşun toksin üretip üretmediğini", "Besiyerinin selektifliğini", "Bakterinin hareketini", "Psödomembranın büyüklüğünü"],
  "**Schick testi: Kişinin difteriye duyarlı olup olmadığı ... belirler.**",
  ["Elek testi/PCR", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K37)
F(37, "Alerjik Testler",
  "Slayta göre Schick testi hangi test grubunda yer alır?",
  ["Alerjik testler", "Serolojik testler", "Toksijenite deneyleri", "Moleküler tiplendirme", "Biyotiplendirme"],
  "**Alerjik Testler — Schick testi.**",
  ["Antikor seviyesi ölçümüdür", "Elek ve PCR'dır", "PFGE'dir", "Biyokimyasal deneylerdir"], None, K37)
F(37, " Antikor seviyesi <0.01 IU/mL ise antikor yok.",
  "Slayta göre difteri toksinine karşı antikor seviyesi kaçın altındaysa antikor yok kabul edilir?",
  ["0,01 IU/mL", "0,1 IU/mL", "1 IU/mL", "10 IU/mL", "100 IU/mL"],
  "**Antikor seviyesi <0.01 IU/mL ise antikor yok.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K37)
F(37, " >0.01 IU/mL immuniteyi (bağışıklığı) gösterir.",
  "Slayta göre difteri toksinine karşı antikor seviyesinin 0,01 IU/mL üzerinde olması neyi gösterir?",
  ["Bağışıklığı (immünite)", "Aktif enfeksiyonu", "Duyarlılığı", "Toksin üretimini", "Taşıyıcılığı"],
  "**>0.01 IU/mL immuniteyi (bağışıklığı) gösterir.**",
  ["Slaytta yoktur", "Antikor yoksa duyarlı", "Elek testi gösterir", "Slaytta yoktur"], None, K37)
# ÇIKMIŞ — Dönem II Final, S85 (DÖÇ-11). Cevap: b
F(37, "Schick testi: Kişinin difteriye duyarlı olup olmadığı, vücudunda",
  "Schick alerjik testi, hangi hastalığın tanısında kullanılır?",
  ["Bacillus cereus gastroenteriti", "Difteri", "Şarbon", "Eritrazma", "Listeryoz"],
  "**Alerjik Testler — Schick testi: Kişinin difteriye duyarlı olup olmadığını belirler.**",
  ["Slaytta Schick ile ilişkilendirilmemiştir", "Şarbonda kullanılmaz", "C. minutissimum; Schick ilgisiz", "Listeria'da Anton testi kullanılır"],
  None, K37, a="B", tag="fakulte", src="Dönem II Final, S85 (DÖÇ-11)", shuf=False)

K38 = "RİBOTİPLENDİRME = PFGE|Moleküler yöntem **PFGE** · İzolatların **epidemiyolojik ilişkisi** ortaya konur · Hastalığın **kontrol programlarına yön verir**"
F(38, "Ribotiplendirme",
  "Slayta göre ribotiplendirmede kullanılan moleküler yöntem hangisidir?",
  ["Pulsed field gel electrophoresis (PFGE)", "Elek testi", "Alerjik testlerden Schick testi", "Anton testi", "CAMP testi"],
  "**Moleküler yöntemlerle (Pulsed field gel electrophoresis = PFGE) ... epidemiyolojik olarak birbiri ile ilişkili olup olmadığı ortaya konabilir.**",
  ["Toksijenite testidir", "Alerjik testtir", "Listeria testidir", "Listeria testidir"], None, K38)
F(38, "epidemiyolojik olarak birbiri ile ilişkili olup olmadığı ortaya",
  "Slayta göre ribotiplendirme ile ne ortaya konur?",
  ["İzolatların epidemiyolojik olarak ilişkili olup olmadığı", "Suşun toksin üretip üretmediği", "Kişinin bağışık olup olmadığı",
   "Bakterinin hareketli olup olmadığı", "Kullanılan besiyerinin selektif olup olmadığı"],
  "**...eş zamanlı veya belirli bir dönemde elde edilen izolatların epidemiyolojik olarak birbiri ile ilişkili olup olmadığı ortaya konabilir.**",
  ["Elek/PCR gösterir", "Schick/seroloji gösterir", "Hareket testi", "Slaytta yoktur"], None, K38)
F(38, " Bu yöntemler hastalığın kontrolüne yönelik programlara yön verir.",
  "Slayta göre ribotiplendirme gibi moleküler yöntemlerin katkısı nedir?",
  ["Hastalığın kontrolüne yönelik programlara yön verir", "Hastanın bağışıklık düzeyini sayısal olarak ölçer", "Toksin miktarını hesaplar", "Psödomembranı çözer", "Taşıyıcılığı sonlandırır"],
  "**Bu yöntemler hastalığın kontrolüne yönelik programlara yön verir.**",
  ["Seroloji ölçer", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K38)

K39 = "TOKSOİT: %95 - 10 YIL|**Formaldehitle inaktive** difteri toksini · Etkinlik **%95** · Süre **10 yıl** · **DBT, Td veya Dt (erişkin)** · Toksin **4-6 haftalık buyyon kültürü** süzülerek · Süzüntüye **%0,3-0,4 formalin**, **37°C'de 1 ay** → toksik özellik gider, **antijenik özellik kalır** = **toksoit (anatoksin)**"
F(39, " Formaldehitle inaktive edilmiş difteri toksini",
  "Slayta göre difteri toksoit aşısı nasıl elde edilir?",
  ["Difteri toksininin formaldehitle inaktive edilmesiyle", "Canlı zayıflatılmış bakteriden", "Kapsül polisakkaritinden", "Öldürülmüş tam bakteriden", "Rekombinant olarak üretilen kapsül proteininden"],
  "**Difteri Toksoit (Anatoksin) Aşısı: Formaldehitle inaktive edilmiş difteri toksini.**",
  ["Slaytta yoktur", "Kapsülsüzdür", "Slaytta yoktur", "Slaytta yoktur"], None, K39)
F(39, " Etkinliği %95",
  "Slayta göre difteri toksoit aşısının etkinliği yüzde kaçtır?",
  ["%95", "%50", "%75", "%85", "%100"],
  "**Etkinliği %95.**",
  ["Kobayda mide ülseri oranıdır", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K39)
F(39, " Süresi 10 yıl",
  "Slayta göre difteri toksoit aşısının koruma süresi ne kadardır?",
  ["10 yıl", "1 yıl", "3 yıl", "5 yıl", "Ömür boyu"],
  "**Süresi 10 yıl.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K39)
F(39, " DBT, Td veya Dt (erişkin) olarak verilir.",
  "Slayta göre difteri toksoiti hangi formlarda verilir?",
  ["DBT, Td veya Dt (erişkin)", "BCG", "KKK", "OPV", "Hib"],
  "**DBT, Td veya Dt (erişkin) olarak verilir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K39)
F(39, " Toksin; 4-6 haftalık buyyon kültürü süzülerek elde edilir.",
  "Slayta göre toksoit yapımında kullanılan toksin nasıl elde edilir?",
  ["4-6 haftalık buyyon kültürü süzülerek", "24 saatlik kanlı agar kültüründen", "Kobay kanından", "At serumundan", "Membran biyopsisinden"],
  "**Toksin; 4-6 haftalık buyyon kültürü süzülerek elde edilir.**",
  ["Süre ve bsy. farklı", "Slaytta yoktur", "Elek testinde kullanılır", "PCR örneğidir"], None, K39)
F(39, " Süzüntüye %0,3 - %0,4 formalin ilave edilip 37oC’de bir ay",
  "Slayta göre toksoit hazırlanırken süzüntüye hangi oranda formalin eklenir?",
  ["%0,3 - %0,4", "%3 - %4", "%20", "%0,03", "%10"],
  "**Süzüntüye %0,3 - %0,4 formalin ilave edilip 37oC'de bir ay bekletilir.**",
  ["On kat fazladır", "Elek jelozundaki at serumu oranıdır", "On kat azdır", "Amin testindeki KOH oranıdır"], None, K39)
F(39, "bekletildiğinde toksin özelliği kaybolur, antijenik özelliği kalır.",
  "Slayta göre süzüntü formalinle 37°C'de bir ay bekletildiğinde ne olur?",
  ["Toksin özelliği kaybolur, antijenik özelliği kalır", "Hem toksik hem antijenik özellik kaybolur", "Toksik özellik artar, antijenik özellik kaybolur",
   "Yalnızca antijenik özellik kaybolur", "Hiçbir özelliği değişmez"],
  "**...bekletildiğinde toksin özelliği kaybolur, antijenik özelliği kalır.**",
  ["Antijenik özellik kalır", "Ters", "Toksik özellik gider", "Değişir"], None, K39)
F(39, " Aşı olarak kullanılan bu maddeye toksoit (anatoksin) denir.",
  "Slayta göre toksik özelliği kaybolup antijenik özelliği kalan maddeye ne denir?",
  ["Toksoit (anatoksin)", "Ekzotoksin", "Endotoksin", "Siderofor", "Hemolizin"],
  "**Aşı olarak kullanılan bu maddeye toksoit (anatoksin) denir.**",
  ["Aktif toksindir", "Lipopolisakkarittir", "Listeria virülans faktörüdür", "Listeria virülans faktörüdür"], None, K39)
F(39, " Etkinliği %95",
  "Difteri toksoit aşısıyla ilgili aşağıdaki eşleştirmelerden hangisi slayta göre yanlıştır?",
  ["Koruma süresi – 1 yıl", "Etkinlik – %95", "Elde ediliş – formaldehitle inaktivasyon", "Uygulama – DBT, Td veya Dt", "Toksin kaynağı – 4-6 haftalık buyyon kültürü"],
  "**Etkinliği %95, Süresi 10 yıl, Formaldehitle inaktive edilmiş difteri toksini, DBT/Td/Dt, 4-6 haftalık buyyon kültürü.**",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K39)

K41 = "DİĞER KORİNELER: mi-ure-jei-amy-pseudo-stri-xero|**minutissimum · urealyticum · jeikeum · amycolatum · pseudodiphteriticum · striatum · xerosis**"
F(41, "Klinik Önemi Olan Diğer Corynebacterim Türleri",
  "Slayta göre klinik önemi olan diğer Corynebacterium türleri arasında hangisi yoktur?",
  ["C. tetani", "C. minutissimum", "C. urealyticum", "C. jeikeum", "C. xerosis"],
  "**C. minutissimum, C. urealyticum, C. jeikeum, C. amycolatum, C. pseudodiphteriticum, C. striatum, C. xerosis.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K41)
F(41, " C. amycolatum",
  "Slayta göre klinik önemi olan diğer Corynebacterium türleri arasında hangisi sayılmıştır?",
  ["C. amycolatum", "C. botulinum", "C. perfringens", "C. difficile", "C. burnetii"],
  "**C. minutissimum, C. urealyticum, C. jeikeum, C. amycolatum, C. pseudodiphteriticum, C. striatum, C. xerosis.**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K41)

K42 = "KIVRIMDA KIRMIZI-KAHVE YAMA = ERİTRAZMA (minutissimum)|**C. minutissimum → eritrazma**: kasık, koltuk altı, pubis, intergluteal, meme altı, periumblikal → **düzensiz kırmızımsı-kahve yama**, **yüzeyel** deri enf. · Çoğu tür **deride normal flora** · **urealyticum: üreaz, böbrek taşı** · **jeikeum: lipofilik, YBÜ fırsatçı**"
F(42, " Eritrazma: Vücudun kıvrım yerlerinde (kasık, koltuk altı, pubis,",
  "Slayta göre eritrazma etkeni hangisidir?",
  ["Corynebacterium minutissimum", "Corynebacterium urealyticum", "Corynebacterium jeikeum", "Listeria monocytogenes", "Gardnerella vaginalis"],
  "**Corynebacterium minutissimum — Eritrazma: Vücudun kıvrım yerlerinde ... yüzeyel deri enfeksiyonu.**",
  ["Böbrek taşı yapar", "YBÜ fırsatçısıdır", "Listeryoz yapar", "Bakteriyel vajinoz yapar"], None, K42)
F(42, "intergluteal bölge, meme altı ve periumblikal bölgeler) belirgin",
  "Slayta göre eritrazma lezyonları hangi bölgelerde görülür?",
  ["Vücudun kıvrım yerlerinde", "Avuç içi ve ayak tabanında", "Saçlı deride", "Ağız mukozasında", "Tırnak yataklarında"],
  "**Eritrazma: Vücudun kıvrım yerlerinde (kasık, koltuk altı, pubis, intergluteal bölge, meme altı ve periumblikal bölgeler)...**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K42)
F(42, "düzensiz kırmızımsı-kahve yama tarzı lezyonlarla seyreden",
  "Slayta göre eritrazma lezyonlarının görünümü nasıldır?",
  ["Düzensiz kırmızımsı-kahve yama tarzı", "Gri, sıkı yapışık membran", "Kabarık kenarlı morumsu plak", "İçi sıvı dolu veziküller", "Siyah nekrotik eskar"],
  "**...belirgin düzensiz kırmızımsı-kahve yama tarzı lezyonlarla seyreden yüzeyel deri enfeksiyonu.**",
  ["Difteri psödomembranı", "Erizipeloid lezyonu", "Slaytta yoktur", "Slaytta yoktur"], None, K42)
F(42, "yüzeyel deri enfeksiyonu.",
  "Slayta göre eritrazma hangi derinlikte bir enfeksiyondur?",
  ["Yüzeyel deri enfeksiyonu", "Derin yumuşak doku enfeksiyonu", "Kemik enfeksiyonu", "Sistemik enfeksiyon", "Santral sinir sistemi enfeksiyonu"],
  "**...lezyonlarla seyreden yüzeyel deri enfeksiyonu.**",
  ["Yüzeyeldir", "Yüzeyeldir", "Yüzeyeldir", "Yüzeyeldir"], None, K42)
F(42, " Birçoğu insan derisinde normal flora üyesi olarak bulunur.",
  "Slayta göre diğer Corynebacterium türlerinin çoğu nerede bulunur?",
  ["İnsan derisinde normal flora üyesi olarak", "Toprak ve suda spor halinde, uzun süre canlı", "Çürüyen bitkilerde", "Domuz ve hindilerde", "Vajen florasında"],
  "**Birçoğu insan derisinde normal flora üyesi olarak bulunur.**",
  ["Sporsuzdur", "Listeria", "Erysipelothrix", "Gardnerella"], None, K42)
F(42, " C.urealyticum (üreaz enzimi var, böbrek taşı oluşturabilir)",
  "Slayta göre üreaz enzimi bulunan ve böbrek taşı oluşturabilen tür hangisidir?",
  ["C. urealyticum", "C. minutissimum", "C. jeikeum", "C. xerosis", "C. striatum"],
  "**C. urealyticum (üreaz enzimi var, böbrek taşı oluşturabilir).**",
  ["Eritrazma yapar", "Lipofilik, YBÜ fırsatçısı", "Slaytta özellik verilmemiştir", "Slaytta özellik verilmemiştir"], None, K42)
F(42, " C.jeikeum (lipofilik tür, yoğun bakım ünitelerinde fırsatçı enf.)",
  "Slayta göre lipofilik olup yoğun bakım ünitelerinde fırsatçı enfeksiyon yapan tür hangisidir?",
  ["C. jeikeum", "C. urealyticum", "C. minutissimum", "C. amycolatum", "C. pseudodiphteriticum"],
  "**C. jeikeum (lipofilik tür, yoğun bakım ünitelerinde fırsatçı enf.).**",
  ["Üreaz, böbrek taşı", "Eritrazma", "Slaytta özellik verilmemiştir", "Slaytta özellik verilmemiştir"], None, K42)
F(42, " C.urealyticum (üreaz enzimi var, böbrek taşı oluşturabilir)",
  "Tür – özellik eşleştirmesinden hangisi slayta göre yanlıştır?",
  ["C. jeikeum – üreaz ile böbrek taşı", "C. minutissimum – eritrazma", "C. urealyticum – üreaz enzimi", "C. jeikeum – lipofilik tür", "C. jeikeum – yoğun bakımda fırsatçı enfeksiyon"],
  "**C. urealyticum (üreaz enzimi var, böbrek taşı oluşturabilir), C. jeikeum (lipofilik tür, yoğun bakım ünitelerinde fırsatçı enf.).**",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K42)
F(42, " Eritrazma: Vücudun kıvrım yerlerinde (kasık, koltuk altı, pubis,",
  "Koltuk altı ve kasık bölgesinde düzensiz, kırmızımsı-kahve renkli yama tarzı yüzeyel lezyonları olan bir hastada slaytlara göre en olası tanı hangisidir?",
  ["Eritrazma", "Deri difterisi", "Erizipeloid", "Bakteriyel vajinoz", "Granülomatozis infantiseptika"],
  "**Eritrazma: Vücudun kıvrım yerlerinde ... düzensiz kırmızımsı-kahve yama tarzı lezyonlarla seyreden yüzeyel deri enfeksiyonu.**",
  ["İyileşmeyen ülser + gri membran", "Parmakta ağrılı morumsu lezyon", "Vajinal akıntı tablosu", "Yenidoğanda çoklu apse"], None, K42)
