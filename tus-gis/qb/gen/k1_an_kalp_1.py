# Kalp: slayt 1-45 (dolaşım sistemi, kalbin yeri/projeksiyonu, duvar tabakaları, pericardium)
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]

K01 = "DOLAŞIM SİSTEMİ|**Görev**: besin + oksijeni hücrelere taşımak · metabolizma artıklarını **akciğer ve böbreğe** götürmek · **hormonları** hedef organlara ulaştırmak · **İçeriği**: kalp (cor) + damarlar (arter, ven, lenf damarları)"
F(1, "oksijeni hücrelere taşımak",
  "Slayta göre dolaşım sistemi dışarıdan alınan besin maddelerini ve oksijeni nereye taşır?",
  ["Hücrelere", "Yalnızca akciğerlere", "Yalnızca böbreklere", "Endokrin bezlere", "Lenf düğümlerine"],
  "**Canlılarda dışarıdan alınan besin maddelerini ve oksijeni hücrelere taşımak** dolaşım sisteminin görevidir.",
  ["Hücrelere taşır", "Akciğer artık atılan organdır", "Böbrek artık atılan organdır", "Slaytta yoktur"], None, K01)
F(1, "atmakla görevli olan organlara",
  "Slayta göre hücrelerde oluşan metabolizma artıkları hangi organlara taşınır?",
  ["Akciğer ve böbreğe", "Karaciğer ve dalağa", "Mide ve bağırsağa", "Deri ve kemik iliğine", "Timus ve tonsillere"],
  "**Hücrelerde meydana gelen metabolizma artıklarını dışarı atmakla görevli olan organlara (akciğer, böbrek) taşımak** dolaşım sisteminin görevidir.",
  ["Akciğer ve böbrektir", "Slaytta bu organlar sayılmaz", "Slaytta bu organlar sayılmaz", "Slaytta bu organlar sayılmaz"], None, K01)
F(1, "hormonları",
  "Slayta göre endokrin bezlerde üretilen hormonları hedef organlara ulaştıran sistem hangisidir?",
  ["Dolaşım sistemi", "Sinir sistemi", "Solunum sistemi", "Boşaltım sistemi", "Sindirim sistemi"],
  "**Endokrin bezlerde üretilen hormonları hedef organlara ulaştırmakla görevli sisteme dolaşım sistemi denir.**",
  ["Dolaşım sistemidir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K01)
F(1, "Dolaşım sistemi içerisinde kalp",
  "Slayta göre dolaşım sistemi içerisinde hangi yapılar bulunur?",
  ["Kalp (cor) ve damarlar (arter, ven ve lenf damarları)",
   "Yalnızca kalp ve damarlardan arter ile venler (lenf damarları hariç)",
   "Yalnızca damarlar (arter, ven ve lenf damarları), kalp hariç",
   "Kalp (cor) ve metabolizma artıklarını atan organlar (akciğer, böbrek)",
   "Kalp (cor), lenf düğümleri ve hormon üreten endokrin bezler"],
  "**Dolaşım sistemi içerisinde kalp (cor) ve damarlar (arter, ven ve lenf damarları) bulunur.**",
  ["Lenf damarları da dahildir", "Kalp de dahildir", "Slaytta bu sayım yoktur", "Slaytta bu sayım yoktur"], None, K01)

K02 = "KAN DOLAŞIMININ AKIŞI|**Kalp**: dolaşım sisteminin temel organı, **mekanik etki** ile kanı vücuda dağıtır · **Arter → kapiller**: kılcal damar duvarı **çok ince** → kan ile doku arasında **gaz ve madde alışverişi** · **Venöz kapiller → küçük ven → büyük ven → kalp**"
F(2, "Kalp dolaşım sisteminin temel organı",
  "Slayta göre kalp, oluşturduğu hangi etki ile kanı bütün vücuda dağıtır?",
  ["Mekanik etki", "Kimyasal etki", "Ozmotik etki", "Elektriksel etki", "Hormonal etki"],
  "**Kalp dolaşım sisteminin temel organı olup oluşturduğu mekanik etki ile kanı bütün vücuda dağıtır.**",
  ["Mekanik etkidir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K02)
F(2, "Kalpten çıkan kan arterler içerisinde dağılarak",
  "Slayta göre kalpten çıkan kan arterler içerisinde dağılarak nereye ulaşır?",
  ["Kılcal damarlara (kapillerler)", "Doğrudan büyük venlere", "Doğrudan lenf düğümlerine",
   "Doğrudan sinus coronarius'a", "Doğrudan truncus pulmonalis'e"],
  "**Kalpten çıkan kan arterler içerisinde dağılarak kılcal damarlara (kapillerler) ulaşır.**",
  ["Kapillerlere ulaşır", "Kapiller aşamasından sonradır", "Lenf yolu ayrı bir yoldur", "Slaytta yoktur"], None, K02)
F(2, "Kılcal damarların duvarları çok ince",
  "Slayta göre kılcal damarların kan ile dokular arasında gaz ve madde alışverişini sağlamasının nedeni nedir?",
  ["Duvarlarının çok ince olması", "Duvarlarının çok kalın olması", "İçlerinde kapakçık bulunması",
   "Kas tabakalarının üç katlı olması", "Lenf düğümlerine uğramaları"],
  "**Kılcal damarların duvarları çok ince olduğundan kan ile dokular arasında gaz ve madde alışverişini sağlarlar.**",
  ["İnce olmasıdır", "Tersidir", "Slaytta yoktur", "Slaytta yoktur"], None, K02)
F(3, "dokulardaki artık ürünleri",
  "Slayta göre besini ve oksijeni dokulara bırakan kan, artık ürünleri alarak nereye geçer?",
  ["Venöz kılcal damarlara", "Arteriyel kılcal damarlara", "Lenf düğümlerine",
   "Doğrudan sağ atriuma", "Doğrudan aortaya"],
  "**Bünyesindeki besini ve oksijeni dokulara bırakan kan, aynı zamanda dokulardaki artık ürünleri de alarak venöz kılcal damarlara geçer.**",
  ["Arteriyel taraf besini getirendir", "Venöz kapillerlerdir", "Lenf yolu ayrıdır", "Slaytta yoktur"], None, K02)
F(3, "Bu küçük venler aralarında",
  "Slayta göre küçük venler aralarında birleşerek ne oluşturur?",
  ["Daha büyük venleri oluşturarak kanı kalbe getirirler", "Kılcal damarları oluşturarak kanı dokuya dağıtırlar",
   "Lenf kapillerlerini oluşturarak lenfi toplarlar", "Arterleri oluşturarak kanı vücuda dağıtırlar",
   "Sinus coronarius'u oluşturarak kanı aortaya verirler"],
  "**Bu küçük venler aralarında birleşerek daha büyük venleri oluşturarak kanı kalbe getirirler.**",
  ["Kılcal damarlar venlerden önce gelir", "Büyük venleri oluştururlar", "Lenf kapilleri ayrı sistemdir", "Arterler kalpten çıkar"], None, K02)

K03 = "LENF DOLAŞIMI|**Neden**: doku sıvısının **tamamı** venöz kapillerle geri alınamaz · **Lenf kapilleri**: bir uçları **kapalı** başlar, kalan sıvıyı + **büyük moleküllü bileşikleri** alır · **Yol**: küçük → büyük lenf damarı → **lenf düğümleri** → sonunda **venlere** açılır"
F(4, "venöz kapillerler",
  "Slayta göre hücreler arasına geçen doku sıvısı için hangisi doğrudur?",
  ["Tamamı venöz kapillerler tarafından geri alınamaz", "Tamamı venöz kapillerler tarafından geri alınır",
   "Tamamı arteriyel kapillerler tarafından geri alınır", "Tamamı doğrudan sinus coronarius'a dökülür",
   "Tamamı epicardium tarafından emilir"],
  "**Ancak hücreler arasına geçen doku sıvısının tamamı venöz kapillerler tarafından geri alınamaz.**",
  ["Tamamı alınamaz", "Arteriyel taraf sıvıyı veren taraftır", "Slaytta yoktur", "Slaytta yoktur"], None, K03)
F(4, "lenf kapillerleri tarafından alınır",
  "Slayta göre hücreler arasında kalan sıvı ve büyük moleküllü bileşikler hangi damarlar tarafından alınır?",
  ["Bir uçları kapalı olarak başlayan lenf kapillerleri", "Bir uçları kapalı olarak başlayan venöz kapillerler",
   "Her iki ucu açık olan arteriyel kapillerler", "Kalbin kendi venleri olan vv. cardiacae minimae",
   "Pericardium serosum'un lamina visceralis'i"],
  "**Hücreler arasında kalan bu sıvı ve büyük moleküllü bileşikler bir uçları kapalı olarak başlayan lenf kapillerleri tarafından alınır.**",
  ["Venöz kapiller sıvının bir kısmını alır", "Arteriyel kapiller sıvıyı verir", "Bunlar kalbin venleridir", "Lenf kapilleridir"], None, K03)
F(4, "lenf düğümlerine uğrayarak ilerler",
  "Slayta göre lenf damarları yolu boyunca nereye uğrayarak ilerler?",
  ["Çeşitli lenf düğümlerine", "Kalbin boşluklarına", "Pericardium boşluğuna",
   "Sinus transversus pericardii'ye", "Trigonum fibrosum'lara"],
  "**Bunlar yolu boyunca çeşitli lenf düğümlerine uğrayarak ilerler.**",
  ["Lenf düğümleridir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K03)
F(4, "dolaşımına aktarmak üzere venlere",
  "Slayta göre lenf damarları sonunda lenf sıvısını nereye açılarak kan dolaşımına aktarır?",
  ["Venlere", "Arterlere", "Kapillerlere", "Sağ ventriküle", "Aortaya"],
  "**Sonunda lenf sıvısını kan dolaşımına aktarmak üzere venlere açılırlar.**",
  ["Venlere açılır", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K03)

K05 = "KALBİN YERİ|**Kese**: pericardium, **mediastinum medius**'ta · **Şekil**: tabanı **yukarıda**, tepesi **aşağıda** koni · **Komşu**: sağ-sol **akciğerler** · ön **sternum + 3.-6. kıkırdak kaburgalar** · alt **diaphragma** · arka **oesophagus, aorta thoracica, n. vagus**"
F(5, "Kalp pericardium denilen bir",
  "Slayta göre kalp hangi kese içerisinde bulunur?",
  ["Pericardium", "Pleura", "Peritoneum", "Fascia endothoracica", "Mediastinum superius"],
  "**Kalp pericardium denilen bir kese içerisinde bulunur.**",
  ["Pericardium'dur", "Akciğer zarıdır", "Karın zarıdır", "Bu bir fasyadır"], None, K05)
F(5, "mediastinum",
  "Slayta göre kalp mediastinum'un hangi bölümünde bulunur?",
  ["Mediastinum medius", "Mediastinum superius", "Mediastinum anterius",
   "Mediastinum posterius", "Cavitas pleuralis"],
  "**Kalp pericardium denilen bir kese içerisinde bulunur, mediastinum mediusta bulunur.**",
  ["Mediastinum medius'tur", "Slaytta medius denir", "Slaytta medius denir", "Slaytta medius denir"], None, K05)
F(5, "Tabanı",
  "Slayta göre kalbin şekli ve konumu için hangisi doğrudur?",
  ["Tabanı yukarıda, tepesi aşağıda koni şeklindedir", "Tabanı aşağıda, tepesi yukarıda koni şeklindedir",
   "Tabanı önde, tepesi arkada küre şeklindedir", "Tabanı arkada, tepesi önde silindir şeklindedir",
   "Tabanı solda, tepesi sağda piramit şeklindedir"],
  "**Tabanı yukarıda, tepesi aşağıda koni şeklinde bir organdır.**",
  ["Taban yukarıdadır", "Tersidir", "Koni şeklindedir", "Koni şeklindedir"], None, K05)
F(5, "Pericardium’un sağında ve",
  "Slayta göre pericardium'un sağında ve solunda hangi oluşum bulunur?",
  ["Akciğerler", "Böbrekler", "Diaphragma", "Oesophagus", "Aorta thoracica"],
  "**Pericardium'un sağında ve solunda akciğerler bulunur.**",
  ["Akciğerlerdir", "Diaphragma alttadır", "Oesophagus arkadadır", "Slaytta yoktur"], None, K05)
F(5, "önünde",
  "Slayta göre pericardium'un önünde hangi oluşumlar bulunur?",
  ["Sternum ve 3.-6. kıkırdak kaburgalar", "Oesophagus ve aorta thoracica",
   "Diaphragma ve n. vagus", "Akciğerler ve pleura", "T5-T8 omurlar ve n. vagus"],
  "**Pericardium'un önünde sternum ve 3.-6. kıkırdak kaburgalar bulunur.**",
  ["Sternum ve kıkırdak kaburgalardır", "Diaphragma alttadır", "Akciğerler yanlardadır", "Bunlar arkadadır"], None, K05)
F(5, "altında",
  "Slayta göre pericardium'un altında hangi oluşum bulunur?",
  ["Diaphragma", "Sternum", "Oesophagus", "Akciğerler", "N. vagus"],
  "**Pericardium'un altında diaphragma bulunur.**",
  ["Sternum öndedir", "Oesophagus arkadadır", "Akciğerler yanlardadır", "Diaphragma'dır"], None, K05)
F(5, "arkasında ise",
  "Slayta göre pericardium'un arkasında hangi oluşumlar bulunur?",
  ["Oesophagus, aorta thoracica ve n. vagus", "Sternum, 3.-6. kıkırdak kaburgalar ve pleura",
   "Diaphragma, akciğerler ve pleura", "N. phrenicus, radix pulmonis ve diaphragma",
   "Trachea, thymus ve v. cava superior"],
  "**Pericardium'un arkasında ise oesophagus, aorta thoracica ve n. vagus bulunur.**",
  ["Bu üçü arkadadır", "Bunlar öndedir", "Diaphragma alttadır", "Slaytta bu sayım yoktur"], None, K05)

K06 = "KALP: SAYILAR|**Atım**: dakikada **70-80**, günde **100 bin** · **Hacim**: her atımda **70 ml**, dakikada **5 lt**, günde **3.784 litre** · **Damar ağı**: **96 bin km** · **Büyüklük**: kişinin kendi **sol yumruğu** kadar · **Kurbağa**: kalp **üç bölmeli** (2 kulakçık + 1 karıncık)"
F(6, "Erişkin kalp atım sayısı dakikada 70-80",
  "Slayta göre erişkin kalp atım sayısı dakikada kaçtır?",
  ["70-80", "40-50", "55-65", "90-100", "110-120"],
  "**Erişkin kalp atım sayısı dakikada 70-80'dir.**",
  ["70-80'dir", "Slaytta 70-80 verilir", "Slaytta 70-80 verilir", "Slaytta 70-80 verilir"], None, K06)
F(6, "Günde 100 bin defa atar",
  "Slayta göre kalp günde kaç defa atar?",
  ["100 bin", "10 bin", "50 bin", "500 bin", "1 milyon"],
  "**Günde 100 bin defa atar.**",
  ["100 bindir", "Slaytta 100 bin verilir", "Slaytta 100 bin verilir", "Slaytta 100 bin verilir"], None, K06)
F(6, "Günde 3.784 litre kan pompalar",
  "Slayta göre kalp günde kaç litre kan pompalar?",
  ["3.784 litre", "1.784 litre", "2.500 litre", "5.000 litre", "7.200 litre"],
  "**Günde 3.784 litre kan pompalar.**",
  ["3.784 litredir", "Slaytta 3.784 verilir", "Slaytta 3.784 verilir", "Slaytta 3.784 verilir"], None, K06)
F(6, "atımda 70 ml, dakikada 5 lt",
  "Slayta göre kalbin her bir atımda pompaladığı kan miktarı ve dakikadaki miktarı nedir?",
  ["Her atımda 70 ml, dakikada 5 lt", "Her atımda 50 ml, dakikada 3 lt",
   "Her atımda 100 ml, dakikada 8 lt", "Her atımda 120 ml, dakikada 10 lt",
   "Her atımda 30 ml, dakikada 2 lt"],
  "**Günde 3.784 litre kan pompalar (Her bir atımda 70 ml, dakikada 5 lt).**",
  ["70 ml ve 5 lt'dir", "Slaytta 70 ml verilir", "Slaytta 70 ml verilir", "Slaytta 70 ml verilir"], None, K06)
F(6, "96 bin km uzunluğunda bir damar",
  "Slayta göre kalbin pompaladığı kan kaç km uzunluğunda bir damar ağında geçer?",
  ["96 bin km", "16 bin km", "48 bin km", "150 bin km", "200 bin km"],
  "**Bu kan 96 bin km uzunluğunda bir damar ağında geçer.**",
  ["96 bin km'dir", "Slaytta 96 bin verilir", "Slaytta 96 bin verilir", "Slaytta 96 bin verilir"], None, K06)
F(6, "Her şahsın sol yumruğu",
  "Slayta göre kalbin büyüklüğü neye eşittir?",
  ["Her şahsın sol yumruğu büyüklüğündedir", "Her şahsın sağ avuç içi büyüklüğündedir",
   "Her şahsın iki yumruğu büyüklüğündedir", "Her şahsın baş parmağı büyüklüğündedir",
   "Her şahsın böbreği büyüklüğündedir"],
  "**Her şahsın sol yumruğu büyüklüğündedir.**",
  ["Sol yumruk kadardır", "Slaytta yumruk denir", "Slaytta tek yumruk denir", "Slaytta yumruk denir"], None, K06)
F(6, "Kurbağalarda kalp üç bölmelidir",
  "Slayta göre kurbağalarda kalbin yapısı nasıldır?",
  ["Üç bölmelidir; üstte iki kulakçık, altta bir karıncık bulunur",
   "Üç bölmelidir; üstte bir kulakçık, altta iki karıncık bulunur",
   "Dört bölmelidir; üstte iki kulakçık, altta iki karıncık bulunur",
   "İki bölmelidir; üstte bir kulakçık, altta bir karıncık bulunur",
   "Beş bölmelidir; üstte iki kulakçık, altta üç karıncık bulunur"],
  "**Kurbağalarda kalp üç bölmelidir. Üstte iki kulakçık, altta bir karıncık bulunur.**",
  ["İki kulakçık, bir karıncıktır", "Tersidir", "Bu insan kalbidir", "Slaytta üç bölme denir"], None, K06)

K07 = "KAN MİKTARI|**Erişkin**: vücut ağırlığının **%6-8**'i kadar kan (yaklaşık **5 litre**) · **Dağılım**: **%84** sistemik dolaşımda, **%16** kalp ve pulmoner dolaşımda"
F(7, "vücut ağırlığını %6-8 kadar kan",
  "Slayta göre erişkinlerde vücut ağırlığının yüzde kaçı kadar kan bulunur?",
  ["%6-8", "%2-4", "%10-12", "%15-18", "%20-25"],
  "**Erişkinlerde vücut ağırlığını %6-8 kadar kan bulunur (yaklaşık 5 litre).**",
  ["%6-8'dir", "Slaytta %6-8 verilir", "Slaytta %6-8 verilir", "Slaytta %6-8 verilir"], None, K07)
F(7, "yaklaşık 5 litre",
  "Slayta göre erişkinde bulunan kan miktarı yaklaşık kaç litredir?",
  ["5 litre", "2 litre", "3 litre", "8 litre", "10 litre"],
  "**Erişkinlerde vücut ağırlığını %6-8 kadar kan bulunur (yaklaşık 5 litre).**",
  ["5 litredir", "Slaytta 5 litre verilir", "Slaytta 5 litre verilir", "Slaytta 5 litre verilir"], None, K07)
F(7, "%84 sistemik dolaşımda",
  "Slayta göre kanın yüzde kaçı sistemik dolaşımda bulunur?",
  ["%84", "%16", "%60", "%40", "%95"],
  "**Bu kanın %84 sistemik dolaşımda, %16 kalp ve pulmoner dolaşımda bulunur.**",
  ["%84'tür", "Bu kalp ve pulmoner dolaşımdır", "Slaytta %84 verilir", "Slaytta %84 verilir"], None, K07)
F(7, "%16 kalp",
  "Slayta göre kanın %16'sı nerede bulunur?",
  ["Kalp ve pulmoner dolaşımda", "Sistemik dolaşımda", "Lenf damarlarında",
   "Pericardium boşluğunda", "Karaciğer ve dalakta"],
  "**Bu kanın %84 sistemik dolaşımda, %16 kalp ve pulmoner dolaşımda bulunur.**",
  ["Sistemik dolaşım %84'tür", "Kalp ve pulmoner dolaşımdır", "Slaytta yoktur", "Slaytta yoktur"], None, K07)

K09 = "KALBİN ÖLÇÜLERİ|**Yerleşim**: **2/3**'ü orta hattın **solunda**, **1/3**'ü **sağında** · **Boyut**: **12 cm** boy, **9 cm** genişlik, **6 cm** kalınlık · **Ağırlık**: erkek **300 gr**, kadın **250 gr** · **Hacim**: **500-700 cc**"
F(9, "orta hattın",
  "Slayta göre kalbin orta hatta göre yerleşimi nasıldır?",
  ["2/3'ü solunda, 1/3'ü sağında yerleşmiştir", "1/3'ü solunda, 2/3'ü sağında yerleşmiştir",
   "Tamamı solunda yerleşmiştir", "Yarısı solunda, yarısı sağında yerleşmiştir",
   "3/4'ü sağında, 1/4'ü solunda yerleşmiştir"],
  "**Kalbin 2/3'ü orta hattın solunda, 1/3'ü orta hattın sağında yerleşmiştir.**",
  ["2/3 soldadır", "Tersidir", "Bir kısmı sağdadır", "Slaytta 2/3-1/3 verilir"], None, K09)
F(9, "12 cm boyunda, 9 cm",
  "Slayta göre kalbin boyu, genişliği ve kalınlığı sırasıyla kaç cm'dir?",
  ["12 cm boy, 9 cm genişlik, 6 cm kalınlık", "9 cm boy, 12 cm genişlik, 6 cm kalınlık",
   "15 cm boy, 10 cm genişlik, 8 cm kalınlık", "10 cm boy, 8 cm genişlik, 5 cm kalınlık",
   "14 cm boy, 11 cm genişlik, 7 cm kalınlık"],
  "**Kalp: 12 cm boyunda, 9 cm genişliğinde ve 6 cm kalınlığındadır.**",
  ["12-9-6 cm'dir", "Boy ve genişlik yer değiştirilmiştir", "Slaytta 12-9-6 verilir", "Slaytta 12-9-6 verilir"], None, K09)
F(9, "Ağırlığı erkeklerde: 300 gr",
  "Slayta göre kalbin ağırlığı erkeklerde ve kadınlarda kaç gramdır?",
  ["Erkeklerde 300 gr, kadınlarda 250 gr", "Erkeklerde 250 gr, kadınlarda 300 gr",
   "Erkeklerde 400 gr, kadınlarda 350 gr", "Erkeklerde 200 gr, kadınlarda 150 gr",
   "Erkeklerde 500 gr, kadınlarda 450 gr"],
  "**Ağırlığı erkeklerde: 300 gr, kadınlarda: 250 gr'dır.**",
  ["300 ve 250 gramdır", "Değerler ters verilmiştir", "Slaytta 300-250 verilir", "Slaytta 300-250 verilir"], None, K09)
F(9, "Hacmi: 500-700cc",
  "Slayta göre kalbin hacmi ne kadardır?",
  ["500-700 cc", "200-300 cc", "800-1000 cc", "300-400 cc", "1000-1200 cc"],
  "**Hacmi: 500-700 cc kadardır.**",
  ["500-700 cc'dir", "Slaytta 500-700 verilir", "Slaytta 500-700 verilir", "Slaytta 500-700 verilir"], None, K09)

K10 = "KALBİN PROJEKSİYONU (rölatif matite)|**Tanım**: kalbin göğüste bulunduğu yer, **dört nokta** ile belirlenir · **1. nokta**: sağ **3. kıkırdak kaburga üst kenarı**, linea mediana anterior'dan **2 cm** · **2. nokta**: sağ **6. kıkırdak kaburga**, **2 cm** · **3. nokta**: sol **5. interkostal aralık** (kalbin tepesi), **7-9 cm**"
F(10, "Kalbin göğüste bulunduğu yere kalbin",
  "Slayta göre kalbin göğüste bulunduğu yere ne ad verilir?",
  ["Kalbin projeksiyonu", "Absolut matite sahası", "Mediastinum medius",
   "Cavitas pericardialis", "Sinus obliquus pericardii"],
  "**Kalbin göğüste bulunduğu yere kalbin projeksiyonu denir.**",
  ["Projeksiyondur", "O doğrudan komşuluk yapan bölümdür", "Burası kalbin bulunduğu boşluktur", "Burası seröz tabakalar arasıdır"], None, K10)
F(10, "Buna göre dört nokta belirleriz",
  "Slayta göre kalbin projeksiyonu için kaç nokta belirlenir?",
  ["Dört", "İki", "Üç", "Beş", "Altı"],
  "**Buna göre dört nokta belirleriz.**",
  ["Dörttür", "Slaytta dört denir", "Slaytta dört denir", "Slaytta dört denir"], None, K10)
F(10, "Sağ 3. kıkırdak kaburga üst kenarında",
  "Slayta göre rölatif matite sahasının 1. noktası nerededir?",
  ["Sağ 3. kıkırdak kaburga üst kenarında, linea mediana anterior'dan 2 cm uzaklıkta",
   "Sağ 6. kıkırdak kaburgada, linea mediana anterior'dan 2 cm uzaklıkta",
   "Sol 5. interkostal aralıkta, linea mediana anterior'dan 7-9 cm uzaklıkta",
   "Sol 3. kıkırdak kaburgada, linea mediana anterior'dan 7 cm uzaklıkta",
   "Sağ 2. interkostal aralıkta, linea mediana anterior'dan 4 cm uzaklıkta"],
  "**1. nokta: Sağ 3. kıkırdak kaburga üst kenarında, linea mediana anterior'dan 2 cm uzaklıktaki noktadır.**",
  ["Sağ 3. kıkırdak kaburgadır", "Burası 2. noktadır", "Burası 3. noktadır", "Slaytta böyle bir nokta yoktur"], None, K10)
F(10, "Sağ 6. kıkırdak kaburgada",
  "Slayta göre rölatif matite sahasının 2. noktası nerededir?",
  ["Sağ 6. kıkırdak kaburgada, linea mediana anterior'dan 2 cm uzaklıkta",
   "Sağ 3. kıkırdak kaburga üst kenarında, linea mediana anterior'dan 2 cm uzaklıkta",
   "Sol 5. interkostal aralıkta, linea mediana anterior'dan 7-9 cm uzaklıkta",
   "Sol 6. kıkırdak kaburgada, linea mediana anterior'dan 7 cm uzaklıkta",
   "Sağ 5. interkostal aralıkta, linea mediana anterior'dan 9 cm uzaklıkta"],
  "**2. nokta: Sağ 6. kıkırdak kaburgada, linea mediana anterior'dan 2 cm uzaklıktaki noktadır.**",
  ["Sağ 6. kıkırdak kaburgadır", "Burası 1. noktadır", "Burası 3. noktadır", "Slaytta böyle bir nokta yoktur"], None, K10)
F(10, "Sol 5. interkostal aralıkta",
  "Slayta göre rölatif matite sahasının 3. noktası nerededir ve neye uyar?",
  ["Sol 5. interkostal aralıkta, linea mediana anterior'dan 7-9 cm uzakta; kalbin tepesine uyar",
   "Sağ 5. interkostal aralıkta, linea mediana anterior'dan 7-9 cm uzakta; kalbin tabanına uyar",
   "Sol 3. kıkırdak kaburgada, linea mediana anterior'dan 2 cm uzakta; kalbin tepesine uyar",
   "Sağ 6. kıkırdak kaburgada, linea mediana anterior'dan 2 cm uzakta; kalbin tepesine uyar",
   "Sol 2. interkostal aralıkta, linea mediana anterior'dan 4 cm uzakta; kalbin tabanına uyar"],
  "**3. nokta: Sol 5. interkostal aralıkta (kalbin tepesine uyar), linea mediana anterior'dan 7-9 cm uzakta.**",
  ["Sol 5. interkostal aralıktır", "Sol taraftadır ve tepeye uyar", "5. interkostal aralıktadır", "Burası 2. noktadır"], None, K10)

K14 = "ABSOLUT (MUTLAK) MATİTE SAHASI|**Tanım**: kalbin göğüs ön duvarı ile **direkt komşuluk** yapan bölümü · kalbin **ön yüzünün** göğüs ön duvarı ile **doğrudan** komşuluk yapan bölümünün **iz düşümü**"
F(14, "direk komşuluk yapan bölümüne absolut",
  "Slayta göre kalbin göğüs ön duvarı ile direkt komşuluk yapan bölümüne ne ad verilir?",
  ["Absolut (mutlak) matite sahası", "Rölatif (izafi) matite sahası", "Kalbin projeksiyonu",
   "Facies sternocostalis", "Mediastinum medius"],
  "**Kalbin göğüs ön duvarı ile direk komşuluk yapan bölümüne absolut: mutlak matite sahası denir.**",
  ["Rölatif matite dört nokta ile belirlenir", "Projeksiyon kalbin göğüsteki yeridir", "Bu kalbin ön yüzünün adıdır", "Bu kalbin bulunduğu mediastinum bölümüdür"], None, K14)
F(15, "kalbin ön yüzünün göğüs ön duvarı",
  "Slayta göre absolut (mutlak) matite sahası neyin iz düşümüdür?",
  ["Kalbin ön yüzünün göğüs ön duvarı ile doğrudan komşuluk yapan bölümünün",
   "Kalbin arka yüzünün göğüs arka duvarı ile komşuluk yapan bölümünün",
   "Kalbin alt yüzünün diaphragma ile komşuluk yapan bölümünün",
   "Kalbin yan yüzlerinin akciğerlerle komşuluk yapan bölümünün",
   "Pericardium fibrosum'un diaphragma ile kaynaştığı bölümünün"],
  "**Absolut (mutlak) matite sahası: kalbin ön yüzünün göğüs ön duvarı ile doğrudan komşuluk yapan bölümünün iz düşümü.**",
  ["Ön yüzdür", "Ön yüz söz konusudur", "Bu facies diaphragmatica'dır", "Bu facies pulmonalis'tir"], None, K14)

K16 = "KAPAKLARIN İZDÜŞÜMÜ|**Hat**: sol **3. kıkırdak kaburga** ↔ sağ **6. kıkırdak kaburga** birleşimi = **septum atrioventriculare** · kalp kapakları bu **hat üzerinde** bulunur"
F(16, "Sol 3.kıkırdak kaburgayı sağ 6.kıkırdak kaburgaya",
  "Slayta göre septum atrioventriculare'ye uyan hat hangisidir?",
  ["Sol 3. kıkırdak kaburgayı sağ 6. kıkırdak kaburgaya birleştiren hat",
   "Sağ 3. kıkırdak kaburgayı sol 6. kıkırdak kaburgaya birleştiren hat",
   "Sol 5. interkostal aralığı sağ 2. interkostal aralığa birleştiren hat",
   "Sol 4. kıkırdak kaburgayı sağ 5. kıkırdak kaburgaya birleştiren hat",
   "Sağ 2. interkostal aralığı sol 2. interkostal aralığa birleştiren hat"],
  "**Sol 3. kıkırdak kaburgayı sağ 6. kıkırdak kaburgaya birleştirdiğimiz yer septum atrioventriculareye uyar.**",
  ["Sol 3 - sağ 6'dır", "Taraflar ters verilmiştir", "Bunlar dinleme odaklarıdır", "Slaytta bu hat yoktur"], None, K16)
F(16, "kalp kapakları bu hat üzerinde",
  "Slayta göre kalp kapakları nerede bulunur?",
  ["Septum atrioventriculare'ye uyan hat üzerinde", "Linea mediana anterior üzerinde",
   "Sol 5. interkostal aralık boyunca", "Sağ 3. kıkırdak kaburga üst kenarında",
   "Processus xiphoideus hizasında"],
  "**Sol 3. kıkırdak kaburgayı sağ 6. kıkırdak kaburgaya birleştirdiğimiz yer septum atrioventriculareye uyar ve kalp kapakları bu hat üzerinde bulunur.**",
  ["Bu hat üzerindedir", "Slaytta orta hat denmez", "Burası kalbin tepesidir", "Burası 1. noktadır"], None, K16)

K17 = "KAPAKLARIN GÖĞÜS ÖN DUVARINDAKİ İZDÜŞÜMÜ|**Trikuspit** (ostium atrioventriculare dextrum): **5. kıkırdak kaburgaların sternal uçları** septum atrioventriculare'yi kestiği yer · **Mitral** (sinistrum): sol **4. kıkırdak kaburganın** sternuma tutunduğu yer · **Truncus pulmonalis**: sol **3. kıkırdak kaburganın** sternuma tutunduğu yer · **Aorta**: sol **3. kıkırdak kaburganın alt kenarı** hizası"
F(17, "5.kıkırdak kaburgaların sternal uçlarını",
  "Slayta göre ostium atrioventriculare dextrum (triküspit kapak) göğüs ön duvarında nereye izdüşer?",
  ["5. kıkırdak kaburgaların sternal uçlarını birleştirdiğimizde septum atrioventriculare'yi kestiği yere",
   "Sol 4. kıkırdak kaburganın sternuma tutunduğu yere, septum atrioventriculare hattının solunda",
   "Sol 3. kıkırdak kaburganın sternuma tutunduğu yere, septum atrioventriculare hattının üstünde",
   "Sol 3. kıkırdak kaburganın alt kenarı hizasına, linea mediana anterior'un sol tarafında",
   "Sağ 6. kıkırdak kaburga hizasına, linea mediana anterior'dan 2 cm uzaklıktaki noktaya"],
  "**Ostium atrioventriculare dextrum: Trikuspit kapak 5. kıkırdak kaburgaların sternal uçlarını birleştirdiğimizde septum atrioventriculareye kestiği yer.**",
  ["5. kıkırdak kaburgalardır", "Burası mitral kapağın izdüşümüdür", "Burası truncus pulmonalis'in izdüşümüdür", "Burası valva aorta'nın izdüşümüdür"], None, K17)
F(17, "Mitral kapak: sol 4.kıkırdak kaburganın",
  "Slayta göre ostium atrioventriculare sinistrum (mitral kapak) göğüs ön duvarında nereye izdüşer?",
  ["Sol 4. kıkırdak kaburganın sternuma tutunduğu yere",
   "Sol 3. kıkırdak kaburganın sternuma tutunduğu yere",
   "Sol 3. kıkırdak kaburganın alt kenarı hizasına",
   "5. kıkırdak kaburgaların sternal uçlarını birleştiren hatta",
   "Sol 5. interkostal aralıkta orta hattın 7-9 cm solunda"],
  "**Ostium atrioventriculare sinistrum: Mitral kapak: sol 4. kıkırdak kaburganın sternuma tutunduğu yer.**",
  ["Sol 4. kıkırdak kaburgadır", "Burası truncus pulmonalis'in izdüşümüdür", "Burası valva aorta'nın izdüşümüdür", "Burası triküspit kapağın izdüşümüdür"], None, K17)
F(17, "Ostium trunci pulmonalis",
  "Slayta göre ostium trunci pulmonalis (valva trunci pulmonalis) göğüs ön duvarında nereye izdüşer?",
  ["Sol 3. kıkırdak kaburganın sternuma tutunduğu yere",
   "Sol 3. kıkırdak kaburganın alt kenarı hizasına",
   "Sol 4. kıkırdak kaburganın sternuma tutunduğu yere",
   "Sağ 6. kıkırdak kaburga hizasına",
   "Sol 5. interkostal aralığa"],
  "**Ostium trunci pulmonalis (valva trunci pulmonalis): sol 3. kıkırdak kaburganın sternuma tutunduğu yer.**",
  ["Sternuma tutunduğu yerdir", "Burası valva aorta'nın izdüşümüdür", "Burası mitral kapağın izdüşümüdür", "Burası triküspit kapağın dinleme yeridir"], None, K17)
F(17, "Ostium aorta",
  "Slayta göre ostium aorta (valva aorta) göğüs ön duvarında nereye izdüşer?",
  ["Sol 3. kıkırdak kaburganın alt kenarı hizasına",
   "Sol 3. kıkırdak kaburganın sternuma tutunduğu yere",
   "Sol 4. kıkırdak kaburganın sternuma tutunduğu yere",
   "5. kıkırdak kaburgaların sternal uçlarını birleştiren hatta",
   "Sağ 2. interkostal aralıkta sternumun sağ kenarına"],
  "**Ostium aorta (valva aorta): sol 3. kıkırdak kaburganın alt kenarı hizasındadır.**",
  ["Alt kenar hizasıdır", "Burası truncus pulmonalis'in izdüşümüdür", "Burası mitral kapağın izdüşümüdür", "Burası triküspit kapağın izdüşümüdür"], None, K17)

K18 = "KAPAK SESLERİNİN DİNLENDİĞİ YERLER|**Trikuspit**: sağ **6. kıkırdak kaburga** hizası · **Mitral**: **5. interkostal aralık**, orta hattın **7-9 cm** solu (kalbin tepesi) · **Valva trunci pulmonalis**: **2. interkostal aralık**, sternumun **sol** tarafı · **Valva aorta**: **2. interkostal aralık**, sternumun **sağ** tarafı"
F(18, "Trikuspit kapak sağ",
  "Slayta göre triküspit kapağın kapanma sesi nerede dinlenir?",
  ["Sağ 6. kıkırdak kaburga hizasında", "Sol 6. kıkırdak kaburga hizasında",
   "5. interkostal aralıkta orta hattın 7-9 cm solunda", "2. interkostal aralıkta sternumun sol tarafında",
   "2. interkostal aralıkta sternumun sağ tarafında"],
  "**Trikuspit kapak sağ 6. kıkırdak kaburga hizasında dinlenir.**",
  ["Sağ 6. kıkırdak kaburgadır", "Sağ taraftadır", "Burası mitral odağıdır", "Burası pulmoner odaktır"], None, K18)
F(18, "Mitral kapak: 5.interkostal",
  "Slayta göre mitral kapağın sesi nerede dinlenir?",
  ["5. interkostal aralıkta, orta hattın 7-9 cm sol tarafında",
   "5. interkostal aralıkta, orta hattın 7-9 cm sağ tarafında",
   "2. interkostal aralıkta, sternumun sol tarafında",
   "2. interkostal aralıkta, sternumun sağ tarafında",
   "Sağ 6. kıkırdak kaburga hizasında"],
  "**Mitral kapak: 5. interkostal aralıkta, orta hattın 7-9 cm sol tarafında (kalbin tepesinde) dinlenir.**",
  ["Sol taraftadır", "Mitral solda dinlenir", "Burası pulmoner odaktır", "Burası aort odağıdır"], None, K18)
F(18, "valva trunci pulmonalis sesi",
  "Slayta göre valva trunci pulmonalis sesi nerede dinlenir?",
  ["2. interkostal aralıkta ve sternumun sol tarafında", "2. interkostal aralıkta ve sternumun sağ tarafında",
   "5. interkostal aralıkta ve orta hattın 7-9 cm solunda", "Sağ 6. kıkırdak kaburga hizasında",
   "Sol 4. kıkırdak kaburganın sternuma tutunduğu yerde"],
  "**Valva trunci pulmonalis sesi 2. interkostal aralıkta ve sternumun sol tarafında dinlenir.**",
  ["Sternumun solundadır", "Burası aort odağıdır", "Burası mitral odağıdır", "Burası triküspit odağıdır"], None, K18)
F(18, "valva aorta: 2.interkostal",
  "Slayta göre valva aorta sesi nerede dinlenir?",
  ["2. interkostal aralıkta ve sternumun sağ tarafında", "2. interkostal aralıkta ve sternumun sol tarafında",
   "5. interkostal aralıkta ve orta hattın 7-9 cm solunda", "Sağ 6. kıkırdak kaburga hizasında",
   "Sol 3. kıkırdak kaburganın alt kenarı hizasında"],
  "**Valva aorta: 2. interkostal aralıkta ve sternumun sağ tarafında dinlenir.**",
  ["Sternumun sağındadır", "Burası pulmoner odaktır", "Burası mitral odağıdır", "Burası triküspit odağıdır"], None, K18)

K20 = "KALP DUVARI|**3 tabakalı**, içten dışa: **Endocardium** → **Myocardium** → **Pericardium** (epicardium)"
F(20, "3tabaklı",
  "Slayta göre kalp duvarları kaç tabakalıdır?",
  ["3", "2", "4", "5", "6"],
  "**Kalp duvarları 3 tabaklıdır.**",
  ["Üç tabakadır", "Slaytta üç denir", "Slaytta üç denir", "Slaytta üç denir"], None, K20)
F(23, "Kalp duvarı içten dışa doğru üç tabakadan",
  "Slayta göre kalp duvarını içten dışa doğru oluşturan tabakalar sırasıyla hangileridir?",
  ["Endocardium, myocardium, epicardium", "Epicardium, myocardium, endocardium",
   "Myocardium, endocardium, epicardium", "Endocardium, epicardium, myocardium",
   "Epicardium, endocardium, myocardium"],
  "**Kalp duvarı içten dışa doğru üç tabakadan (endocardium, myocardium ve epicardium) oluşur.**",
  ["İçten dışa bu sıradadır", "Sıra terstir", "Sıra yanlıştır", "Sıra yanlıştır"], None, K20)
F(23, "Kalp boşluklarının iç yüzünü döşeyen",
  "Slayta göre endocardium nedir?",
  ["Kalp boşluklarının iç yüzünü döşeyen ve kalp kapakçıklarını oluşturan ince, düz ve parlak bir zardır",
   "Kalbin en kalın tabakası olup kalp duvarının orta katını oluşturan, atriumlarda iki tabakalı kastır",
   "Pericardium serosum'un kalbin üzerini örten ve lamina visceralis adını alan ince seröz yaprağıdır",
   "Kalp deliklerinin etrafındaki dört anulus fibrosus ile trigonum fibrosum'lardan oluşan iskelettir",
   "Kalbi ve kalbe giren-çıkan damarların başlangıç kısmını saran iki tabakalı serofibröz kesedir"],
  "**Endocardium: Kalp boşluklarının iç yüzünü döşeyen ve kalp kapakçıklarını oluşturan ince, düz ve parlak bir zardır.**",
  ["Bu endocardium'dur", "Bu kalbin iskeletidir", "Bu myocardium'dur", "Bu epicardium'dur"], None, K20)
F(23, "kalp kapakçıklarını oluşturan",
  "Slayta göre kalp kapakçıklarını hangi tabaka oluşturur?",
  ["Endocardium", "Myocardium", "Epicardium", "Pericardium fibrosum", "Anulus fibrosus"],
  "**Endocardium: Kalp boşluklarının iç yüzünü döşeyen ve kalp kapakçıklarını oluşturan ince, düz ve parlak bir zardır.**",
  ["Endocardium'dur", "Bu kas tabakasıdır", "Bu dış yapraktır", "Bu dış fibröz tabakadır"], None, K20)

K24 = "MYOCARDIUM|**En kalın** tabaka, kalp duvarının **orta** katı · **Yapı**: çizgili kasa benzer, **çalışma**: düz kasa benzer · **Atrium**: iki tabakalı ve ince · **Ventrikül**: üç tabakalı ve kalın · **Sol ventrikül** sağdan kalın: sağ akciğere, sol **tüm vücuda** kan gönderir"
F(24, "Kalbin en kalın tabakası",
  "Slayta göre kalbin en kalın tabakası hangisidir ve nerede bulunur?",
  ["Myocardium; kalp duvarının orta katını oluşturur", "Endocardium; kalp duvarının iç katını oluşturur",
   "Epicardium; kalp duvarının dış katını oluşturur", "Pericardium fibrosum; kesenin dış katını oluşturur",
   "Pericardium serosum; kesenin iç katını oluşturur"],
  "**Myocardium: Kalbin en kalın tabakası olup kalp duvarının orta katını oluşturur.**",
  ["Endocardium ince bir zardır", "Epicardium seröz yapraktır", "Myocardium orta kattadır", "Pericardium kalbin kesesidir"], None, K24)
F(24, "Kalp kası yapı itibariyle çizgili kasa",
  "Slayta göre kalp kası yapı ve çalışma bakımından hangi kaslara benzer?",
  ["Yapı itibariyle çizgili kasa, çalışması bakımından düz kasa benzer",
   "Yapı itibariyle düz kasa, çalışması bakımından çizgili kasa benzer",
   "Hem yapı hem çalışma bakımından çizgili kasa benzer",
   "Hem yapı hem çalışma bakımından düz kasa benzer",
   "Yapı itibariyle düz kasa, çalışması bakımından iskelet kasına benzer"],
  "**Kalp kası yapı itibariyle çizgili kasa, ancak çalışması bakımından düz kasa benzer.**",
  ["Tersidir", "Yapı çizgili, çalışma düzdür", "Çalışma düz kasa benzer", "Yapı çizgili kasa benzer"], None, K24)
F(24, "Kalp kası atriumlarda iki tabakalı",
  "Slayta göre kalp kasının atrium ve ventriküllerdeki tabaka sayısı ve kalınlığı nasıldır?",
  ["Atriumlarda iki tabakalı ve ince, ventriküllerde üç tabakalı ve daha kalındır",
   "Atriumlarda üç tabakalı ve kalın, ventriküllerde iki tabakalı ve incedir",
   "Her ikisinde de iki tabakalı ve aynı kalınlıktadır",
   "Her ikisinde de üç tabakalı ve aynı kalınlıktadır",
   "Atriumlarda tek tabakalı, ventriküllerde iki tabakalıdır"],
  "**Kalp kası atriumlarda iki tabakalı ve ince, ventriküllerde ise üç tabakalı ve daha kalındır.**",
  ["Atrium 2, ventrikül 3 tabakadır", "Tersidir", "Sayılar farklıdır", "Sayılar farklıdır"], None, K24)
F(24, "Sol ventriküldeki kas tabakası sağ ventrikülden",
  "Slayta göre sol ventriküldeki kas tabakasının sağ ventrikülden daha kalın olmasının nedeni nedir?",
  ["Sağ ventrikül kanı akciğerlere gönderirken, sol ventrikülün kanı tüm vücuda dağıtması",
   "Sağ ventrikülün kanı tüm vücuda dağıtması, sol ventrikülün kanı akciğerlere göndermesi",
   "Sol ventrikülün kanı yalnızca koroner arterlere göndermesi",
   "Sol ventrikül duvarında trabecula carnea bulunmaması",
   "Sol ventrikülde üç papiller kas bulunması"],
  "**Sol ventriküldeki kas tabakası sağ ventrikülden daha kalındır. Çünkü sağ ventrikül kanı akciğerlere gönderirken, sol ventrikül kanı tüm vücuda dağıtır.**",
  ["Sol tüm vücuda dağıtır", "Tersidir", "Slaytta böyle bir neden yoktur", "Slaytta böyle bir neden yoktur"], None, K24)

K25 = "KAS LİFLERİNİN DEVAMLILIĞI|**Atrium ↔ ventrikül** kas tabakası birbirinin devamı **değil** → ayrı ayrı çalışabilirler · **Sağ ↔ sol atrium** lifleri bile devamı **değil** · **Ventrikülleri** saran lifler **birbirinin devamı** · **Atrium kası**: yüzeyel lifler **her iki** atriumu, derin lifler **sadece bir** atriumu sarar"
F(25, "Atrium ve ventrikülleri saran kas tabakası birbirinin devamı",
  "Slayta göre atrium ve ventriküllerin ayrı ayrı çalışabilmesinin nedeni nedir?",
  ["Atrium ve ventrikülleri saran kas tabakasının birbirinin devamı olmaması",
   "Atrium ve ventrikülleri saran kas tabakasının birbirinin devamı olması",
   "Atrium kasının ventrikül kasından kalın olması",
   "Ventriküllerde trabecula carnea bulunması",
   "Atriumlarda musculi pectinati bulunması"],
  "**Atrium ve ventrikülleri saran kas tabakası birbirinin devamı değildir o yüzden atrium ve ventriküller ayrı ayrı çalışabilir.**",
  ["Devamı değildir", "Tersidir", "Slaytta bu neden yoktur", "Slaytta bu neden yoktur"], None, K25)
F(25, "sağ ve sol atriumu saran kas",
  "Slayta göre sağ ve sol atriumu saran kas lifleri için hangisi doğrudur?",
  ["Birbirlerinin devamı değildir", "Birbirlerinin devamıdır",
   "Yalnızca derin tabakada birbirinin devamıdır", "Trabecula carnea ile birleşir",
   "Chorda tendinea ile birbirine bağlanır"],
  "**Hatta sağ ve sol atriumu saran kas lifleri bile birbirlerinin devamı değildir.**",
  ["Devamı değildir", "Ventrikül lifleri devamıdır", "Slaytta yoktur", "Slaytta yoktur"], None, K25)
F(25, "ventrikülleri saran kas tabakası lifleri",
  "Slayta göre ventrikülleri saran kas tabakasının lifleri için hangisi doğrudur?",
  ["Birbirlerinin devamıdır", "Birbirlerinin devamı değildir",
   "Yalnızca yüzeyel tabakada bulunur", "Yalnızca derin tabakada bulunur",
   "Atrium lifleriyle doğrudan devam eder"],
  "**Oysaki ventrikülleri saran kas tabakası lifleri bir birlerinin devamıdır.**",
  ["Devamıdır", "İki tabaka atriumdadır", "İki tabaka atriumdadır", "Atrium lifleri devamı değildir"], None, K25)
F(25, "Yüzeyel",
  "Slayta göre atriumları saran kas tabakasında yüzeyel ve derin liflerin dağılımı nasıldır?",
  ["Yüzeyel lifler her iki atriumu, derin lifler sadece bir atriumu sarar",
   "Yüzeyel lifler sadece bir atriumu, derin lifler her iki atriumu sarar",
   "Her iki tabaka da sadece bir atriumu sarar",
   "Her iki tabaka da her iki atriumu sarar",
   "Yüzeyel lifler ventrikülleri, derin lifler atriumları sarar"],
  "**Atriumları saran kas tabakası yüzeyel ve derin olarak bulunur. Yüzeyel tabakadaki lifler her iki ariumu, derin tabakadaki lifler ise sadece bir atriumu sarar.**",
  ["Yüzeyel her ikisini sarar", "Tersidir", "Slaytta ayrım vardır", "Slaytta ayrım vardır"], None, K25)

K26 = "VENTRİKÜL KASI|**Sol ventrikül duvarı** sağ tarafın **3 katı** kalınlığında, **3 tabakalı**, lifleri birbirinin **devamı** · **Lif seyri**: dış tabaka **longitudinal** (tepeye doğru) → orta tabaka **sirküler** → iç tabaka yine **longitudinal**, **kalp iskeletinde** son bulur"
F(26, "Ventriküldeki kas tabakası atriumlardan",
  "Slayta göre ventriküldeki kas tabakası atriumlardakine göre nasıldır?",
  ["Daha kalın ve komplekstir", "Daha ince ve basittir",
   "Aynı kalınlıkta fakat daha basittir", "Daha ince fakat daha komplekstir",
   "Yalnızca iki tabakalıdır"],
  "**Ventriküldeki kas tabakası atriumlardan daha kalın ve komplekstir.**",
  ["Kalın ve komplekstir", "Tersidir", "Daha kalındır", "Daha kalındır"], None, K26)
F(26, "Sol ventrikül duvarı sağ tarafın 3 katı",
  "Slayta göre sol ventrikül duvarı sağ tarafın kaç katı kalınlığındadır?",
  ["3 katı", "2 katı", "4 katı", "5 katı", "1,5 katı"],
  "**Sol ventrikül duvarı sağ tarafın 3 katı kalınlığındadır.**",
  ["3 katıdır", "Slaytta 3 kat denir", "Slaytta 3 kat denir", "Slaytta 3 kat denir"], None, K26)
F(26, "Kalp iskeletinden başlayan kas lifleri dış tabakada",
  "Slayta göre kalp iskeletinden başlayan kas lifleri dış tabakada nasıl seyreder?",
  ["Longitudinal olarak tepeye doğru uzanır", "Sirküler olarak tepeye doğru uzanır",
   "Oblik olarak tabana doğru uzanır", "Transvers olarak septuma doğru uzanır",
   "Spiral olarak papiller kaslara uzanır"],
  "**Kalp iskeletinden başlayan kas lifleri dış tabakada longitudinal (sarı) olarak tepeye doğru uzanır.**",
  ["Sirküler olan orta tabakadır", "Longitudinaldir", "Slaytta yoktur", "Slaytta yoktur"], None, K26)
F(26, "sirküler",
  "Slayta göre kalbin orta kas tabakasını oluşturan lifler nasıl seyreder?",
  ["Sirküler şekilde", "Longitudinal şekilde", "Oblik şekilde", "Transvers şekilde", "Spiral şekilde"],
  "**Bu liflerin bir kısmı sirküler (siyah) şekilde seyreder ve orta tabakayı oluşturur.**",
  ["Longitudinal olan dış ve iç tabakadır", "Sirkülerdir", "Slaytta yoktur", "Slaytta yoktur"], None, K26)
F(26, "iç tabakayı oluşturacak şekilde longitudinal",
  "Slayta göre kalbin iç kas tabakasını oluşturan lifler nerede son bulur?",
  ["Kalp iskeletinde", "Papiller kaslarda", "Trabecula carnea'da",
   "Septum interatriale'de", "Anulus fibrosus dışındaki epicardium'da"],
  "**Yine aynı lifler iç tabakayı oluşturacak şekilde longitudinal olarak yukarı doğru kalp iskeletinde son bulur.**",
  ["Kalp iskeletidir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K26)
F(133, "Pericardium serozumun kalbin üzerini örten",
  "Slayta göre epicardium nedir?",
  ["Pericardium serosum'un kalbin üzerini örten yaprağıdır",
   "Pericardium fibrosum'un kalbin üzerini örten yaprağıdır",
   "Kalp boşluklarının iç yüzünü döşeyen zardır",
   "Kalp duvarının orta katını oluşturan kas tabakasıdır",
   "Kalp deliklerinin etrafındaki fibröz halkadır"],
  "**Epicardium: Pericardium serozumun kalbin üzerini örten yaprağıdır.**",
  ["Fibrosum dış tabakadır", "Serosum'un yaprağıdır", "Bu endocardium'dur", "Bu myocardium'dur"], None, K26)

K28 = "PERICARDIUM: YERİ|**Tanım**: kalbi ve kalbe giren-çıkan damarların kalbe yakın bölümlerini içine alan **torba** şeklindeki örtü · **Yer**: **corpus sterni** arkasında · **2.-6. kıkırdak kaburgalar** arasında · **T5-T8** omurların önünde"
F(28, "Kalbe giren ve çıkan damarların kalbe yakın bölümlerini",
  "Slayta göre pericardium neyi içine alır?",
  ["Kalbe giren ve çıkan damarların kalbe yakın bölümlerini ve kalbi",
   "Yalnızca kalbi, damarlar pericardium dışında kalır",
   "Kalbi ve akciğerlerin mediastinal yüzünü",
   "Kalbi ve oesophagus'un thoracica bölümünü",
   "Kalbi ve diaphragma'nın merkezi tendonunu"],
  "**Kalbe giren ve çıkan damarların kalbe yakın bölümlerini ve kalbi içine alan torba şeklindeki örtüye pericardium denir.**",
  ["Damarlar da içindedir", "Damarların kalbe yakın kısmı da içindedir", "Oesophagus arkadadır", "Akciğer içinde değildir"], None, K28)
F(28, "Pericardium corpus sterni’nin arkasında",
  "Slayta göre pericardium nerede bulunur?",
  ["Corpus sterni'nin arkasında", "Manubrium sterni'nin arkasında",
   "Processus xiphoideus'un arkasında", "Corpus sterni'nin önünde",
   "Claviculaların arkasında"],
  "**YERİ: Pericardium corpus sterni'nin arkasındadır.**",
  ["Manubrium üsttedir", "Processus xiphoideus alttadır", "Corpus sterni arkasıdır", "Pericardium sternumun arkasındadır"], None, K28)
F(28, "2 - 6 kıkırdak kaburgaların arasında",
  "Slayta göre pericardium kaçıncı kıkırdak kaburgalar arasında bulunur?",
  ["2.-6. kıkırdak kaburgalar", "1.-4. kıkırdak kaburgalar", "3.-7. kıkırdak kaburgalar",
   "4.-8. kıkırdak kaburgalar", "5.-9. kıkırdak kaburgalar"],
  "**Pericardium 2 - 6 kıkırdak kaburgaların arasındadır.**",
  ["2-6 arasıdır", "Slaytta 2-6 verilir", "Slaytta 2-6 verilir", "Slaytta 2-6 verilir"], None, K28)
F(28, "T 5 - 8 omurların önünde",
  "Slayta göre pericardium hangi omurların önünde bulunur?",
  ["T5-T8", "T1-T4", "T3-T6", "T7-T10", "T9-T12"],
  "**Pericardium T 5 - 8 omurların önündedir.**",
  ["T5-T8'dir", "Slaytta T5-8 verilir", "Slaytta T5-8 verilir", "Slaytta T5-8 verilir"], None, K28)

K29 = "PERICARDIUM KOMŞULUKLARI|**Ön**: corpus sterni · **2.-6. kıkırdak costa** arka yüzü · **akciğer ön kenarları** · **Arka**: oesophagus · aorta thoracica · **n. vagus dexter** · **Yan**: **n. phrenicus** · a. pericardiacophrenica · radix pulmonis · pleura mediastinalis · **Alt**: diaphragma"
F(29, "Akciğer ön kenarları",
  "Slayta göre pericardium'un ön komşulukları arasında hangisi yer alır?",
  ["Akciğer ön kenarları", "Oesophagus", "Aorta thoracica", "N. vagus dexter", "Diaphragma"],
  "**Pericardium komşulukları: Ön: Corpus sterni, 2.-6. kıkırdak costa arka yüzü, akciğer ön kenarları.**",
  ["Oesophagus arkadadır", "Aorta thoracica arkadadır", "N. vagus dexter arkadadır", "Akciğer ön kenarları öndedir"], None, K29)
F(29, "N.vagus dexter",
  "Slayta göre pericardium'un arka komşulukları hangileridir?",
  ["Oesophagus, aorta thoracica ve n. vagus dexter",
   "Corpus sterni, kıkırdak costalar ve akciğer ön kenarları",
   "N. phrenicus, a. pericardiacophrenica ve radix pulmonis",
   "Diaphragma, pleura mediastinalis ve akciğerler",
   "Trachea, thymus ve v. cava superior"],
  "**Pericardium komşulukları: Arka: Oesephagus, Aorta thoracica, N.vagus dexter.**",
  ["Bu üçü arkadadır", "Bunlar öndedir", "Diaphragma alttadır", "Bunlar yanlardadır"], None, K29)
F(31, "N.phrenicus",
  "Slayta göre pericardium'un yanlardaki komşulukları hangileridir?",
  ["N. phrenicus, a. pericardiacophrenica, radix pulmonis ve pleura mediastinalis",
   "Oesophagus, aorta thoracica, n. vagus ve v. azygos",
   "Corpus sterni, kıkırdak costalar, akciğer ön kenarları ve thymus",
   "Diaphragma, oesophagus, aorta thoracica ve n. vagus dexter",
   "V. cava superior, v. cava inferior, aorta ascendens ve truncus pulmonalis"],
  "**Pericardium komşulukları: Yanlarda: N.phrenicus, A.pericardiacophrenica, Radix pulmonis, Pleura mediastinalis.**",
  ["Bu dördü yanlardadır", "Bunlar arkadadır", "Diaphragma alttadır", "Bunlar öndedir"], None, K29)
F(31, "Altta",
  "Slayta göre pericardium'un alttaki komşusu hangisidir?",
  ["Diaphragma", "Oesophagus", "Corpus sterni", "Radix pulmonis", "Pleura mediastinalis"],
  "**Pericardium komşulukları: Altta: Diaphragma.**",
  ["Oesophagus arkadadır", "Corpus sterni öndedir", "Radix pulmonis yandadır", "Diaphragma alttadır"], None, K29)

K32 = "PERICARDIUM: TABAKALAR|**İki tabakalı serofibröz torba** · **Pericardium fibrosum**: dışta, fibröz · **Pericardium serosum**: içte, seröz · **Dış yaprak** kalbe giren-çıkan damarlara **girdikleri yerde tutunarak** kalbi torba gibi sarar · **Sadece v. cava inferior'a tutunmaz**"
F(32, "İki tabakalı serofibröz bir torba",
  "Slayta göre pericardium nasıl bir yapıdır?",
  ["İki tabakalı serofibröz bir torbadır", "Üç tabakalı serofibröz bir torbadır",
   "Tek tabakalı seröz bir zardır", "Tek tabakalı fibröz bir zardır",
   "Dört tabakalı musküler bir kesedir"],
  "**Pericardium: İki tabakalı serofibröz bir torba.**",
  ["İki tabakalıdır", "Slaytta iki denir", "İki tabakalıdır", "İki tabakalıdır"], None, K32)
F(32, "Pericardium fibrosum",
  "Slayta göre pericardium fibrosum nerede bulunur ve nasıl bir yapıdadır?",
  ["Dışta, fibröz yapıdadır", "İçte, seröz yapıdadır",
   "Dışta, seröz yapıdadır", "İçte, fibröz yapıdadır",
   "Kalbin yüzeyinde, musküler yapıdadır"],
  "**Pericardium fibrosum: Dışta, Fibröz.**",
  ["Dışta ve fibrözdür", "Bu serosum'dur", "Fibrozdur", "Dıştadır"], None, K32)
F(32, "Pericardium serosum",
  "Slayta göre pericardium serosum nerede bulunur ve nasıl bir yapıdadır?",
  ["İçte, seröz yapıdadır", "Dışta, fibröz yapıdadır",
   "İçte, fibröz yapıdadır", "Dışta, seröz yapıdadır",
   "Kalbin kas tabakası içinde, musküler yapıdadır"],
  "**Pericardium serosum: İçte, Seröz.**",
  ["İçte ve serözdür", "Bu fibrosum'dur", "Serözdur", "İçtedir"], None, K32)
F(32, "Dış yaprak kalbe giren ve çıkan",
  "Slayta göre pericardium'un dış yaprağı kalbi nasıl sarar?",
  ["Kalbe giren ve çıkan damarların kalbe girdikleri yerlerde bu damarlara tutunarak kalbi bir torba gibi sarar",
   "Doğrudan myocardium'a yapışarak, araya hiç boşluk bırakmadan kalbi ince bir zar gibi sarar",
   "Diaphragma'nın merkezi tendonundan başlayarak kalbi yukarı doğru bir huni şeklinde sarar",
   "Akciğerlerin mediastinal yüzüne ve radix pulmonis'e tutunarak kalbi yalnızca yanlardan sarar",
   "Septum interatriale ile septum interventriculare'ye tutunarak kalbi ikiye bölerek sarar"],
  "**Dış yaprak kalbe giren ve çıkan damarların kalbe girdikleri yerlerde bu damarlara tutunarak kalbi bir torba gibi sarar.**",
  ["Damarlara tutunur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K32)
F(32, "Sadece v.cava inferiora tutunmaz",
  "Slayta göre pericardium'un dış yaprağı hangi damara tutunmaz?",
  ["V. cava inferior", "V. cava superior", "Aorta ascendens", "Truncus pulmonalis", "V. pulmonalis dextra"],
  "**Sadece v.cava inferiora tutunmaz.**",
  ["V. cava inferior'dur", "Buna tutunur", "Buna tutunur", "Buna tutunur"], None, K32)

K33 = "CAVITAS PERICARDIALIS|**Yer**: iki **seröz tabaka** arasında · **İçerik**: **liquor pericardii** denilen sıvı · **Görev**: **kaygan**dır, kalbin çalışması sırasında **sürtünmeyi azaltır** · **Miktar**: **20-30 cm³**; perikarditte **250-500 cm³**'e çıkabilir → **kardiak tamponad**"
F(33, "İki seröz tabaka arasında",
  "Slayta göre cavitas pericardialis nerededir?",
  ["İki seröz tabaka arasında", "Pericardium fibrosum ile sternum arasında",
   "Myocardium ile endocardium arasında", "Diaphragma ile pericardium fibrosum arasında",
   "Pleura ile pericardium arasında"],
  "**Cavitas pericardialis: İki seröz tabaka arasındadır.**",
  ["Seröz tabakalar arasıdır", "Slaytta yoktur", "Bunlar kalp duvarı tabakalarıdır", "Slaytta yoktur"], None, K33)
F(33, "Liquor pericardii denilen bir sıvı",
  "Slayta göre cavitas pericardialis içinde bulunan sıvının adı nedir?",
  ["Liquor pericardii", "Liquor cerebrospinalis", "Liquor amnii", "Liquor seminalis", "Liquor synovialis"],
  "**Liquor pericardii denilen bir sıvı bulunur.**",
  ["Liquor pericardii'dir", "Bu beyin-omurilik sıvısıdır", "Slaytta yoktur", "Slaytta yoktur"], None, K33)
F(33, "kalbin çalışması esnasında sürtünmeyi azaltır",
  "Slayta göre liquor pericardii'nin görevi nedir?",
  ["Kaygan olup kalbin çalışması esnasında sürtünmeyi azaltır",
   "Fibröz yapıda olup kalbin ani genişlemesini engeller",
   "Uyartı ileterek kalbin atım hızını ihtiyaca göre ayarlar",
   "Besleyici olup kalp kasının beslenmesini sağlar",
   "Yapıştırıcı olup kalp kapakçıklarını birbirine tutturur"],
  "**Kaygan: kalbin çalışması esnasında sürtünmeyi azaltır.**",
  ["Sürtünmeyi azaltır", "Bu pericardium fibrosum'un işidir", "Bu iletim sisteminin işidir", "Bu koroner arterlerin işidir"], None, K33)
F(137, "miktarı 20-30",
  "Slayta göre cavitas pericardiales içindeki liquor pericardii miktarı ne kadardır?",
  ["20-30 cm³", "5-10 cm³", "50-60 cm³", "100-150 cm³", "250-500 cm³"],
  "**Bu aralıkta miktarı 20-30 cm küp arasında değişen ve liquor pericardii denilen bir sıvı bulunur.**",
  ["20-30 cm³'tür", "Slaytta 20-30 verilir", "Slaytta 20-30 verilir", "Bu perikarditteki miktardır"], None, K33)
F(137, "bu sıvı 250",
  "Slayta göre pericardium hastalıklarında (pericarditis) sıvı miktarı kaça kadar çıkabilir?",
  ["250 hatta 500 cm³", "50 hatta 100 cm³", "100 hatta 150 cm³", "600 hatta 800 cm³", "1000 hatta 1200 cm³"],
  "**Pericardium hastalıklarında (pericarditis) bu sıvı 250 hatta 500 cm3'e çıkabilir.**",
  ["250-500 cm³'tür", "Slaytta 250-500 verilir", "Slaytta 250-500 verilir", "Slaytta 250-500 verilir"], None, K33)
F(137, "fibrözler",
  "Slayta göre perikard sıvısı arttığında kalbe basınç yapmasının nedeni nedir ve bu duruma ne denir?",
  ["Fibrözler genişleyemeyeceği için sıvı kalbe basınç yapar; bu duruma kardiak tamponad denilir",
   "Seröz tabakanın sıvıyı emememesi ve iltihaplanması; bu duruma perikardit denilir",
   "Myocardium'un orta katının kalınlaşarak boşluğu daraltması; bu duruma hipertrofi denilir",
   "Kapakçıkların tam kapanmayıp kanı geri kaçırması; bu duruma rejurjitasyon denilir",
   "Sinus obliquus pericardii'nin kapanıp sıvıyı hapsetmesi; bu duruma efüzyon denilir"],
  "**Bu gibi durumlarda fibrözler genişleyemiyeceği için sıvı kalbe basınç yapar. Bu duruma kardiak tamponad denilir.**",
  ["Fibröz tabaka genişleyemez", "Emilim slaytta geçmez", "Bu kas tabakası ile ilgili değildir", "Bu kapak hastalığıdır"], None, K33)

K135 = "PERICARDIUM FIBROSUM|**Tutunma**: sadece **v. cava inferior'a tutunmaz**, orada doğrudan **diaphragma'ya** tutunur · **Görev**: kalbin **ani genişlemesini engeller**; devamlı basınç altında ancak **%35** kadar genişleyebilir · **Hacim**: boş kabul edilirse **500-800 cm³** · **Dış yüz**: **mat** · yukarıda büyük damarların **adventisiyası** olarak devam eder · tabanı **diaphragma** ile kaynaşır"
F(135, "burada doğrudan",
  "Slayta göre pericardium fibrosum v. cava inferior bölgesinde neye tutunur?",
  ["Doğrudan diaphragma'ya", "Doğrudan sternuma", "Doğrudan oesophagus'a",
   "Doğrudan aorta thoracica'ya", "Doğrudan pleura mediastinalis'e"],
  "**Sadece v. cava inferior'a tutunmaz, burada doğrudan diaphragmaya tutunur.**",
  ["Diaphragma'ya tutunur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K135)
F(135, "Kalbin ani olarak",
  "Slayta göre pericardium fibrosum'un görevi nedir?",
  ["Kalbin ani olarak genişlemesini engellemek", "Kalbin çalışırken sürtünmesini azaltmak",
   "Kalbe uyartı iletip atımı başlatmak", "Kalp kasını kanla beslemek", "Kalbin kirli kanını toplamak"],
  "**Kalbin ani olarak genişlemesini engelleyen bu torba, devamlı basınç altında kaldığı zaman ancak %35'i kadar genişleyebilir.**",
  ["Ani genişlemeyi engeller", "Bu liquor pericardii'nin işidir", "Bu iletim sisteminin işidir", "Bu koroner arterlerin işidir"], None, K135)
F(135, "%35’i kadar",
  "Slayta göre fibröz perikard devamlı basınç altında kaldığında ne kadar genişleyebilir?",
  ["%35'i kadar", "%10'u kadar", "%20'si kadar", "%50'si kadar", "%75'i kadar"],
  "**Kalbin ani olarak genişlemesini engelleyen bu torba, devamlı basınç altında kaldığı zaman ancak %35'i kadar genişleyebilir.**",
  ["%35'tir", "Slaytta %35 verilir", "Slaytta %35 verilir", "Slaytta %35 verilir"], None, K135)
F(135, "500-800",
  "Slayta göre fibröz perikard içi boş olarak kabul edilirse hacmi ne kadardır?",
  ["500-800 cm³", "200-300 cm³", "300-500 cm³", "800-1000 cm³", "1000-1500 cm³"],
  "**Fibröz perikardı içi boş olarak kabul edersek 500-800 cm3'tür.**",
  ["500-800 cm³'tür", "Slaytta 500-800 verilir", "Slaytta 500-800 verilir", "Slaytta 500-800 verilir"], None, K135)
F(135, "Dış yüzü mat",
  "Slayta göre fibröz perikardın dış yüzü nasıl görünür?",
  ["Mat görünüşlüdür", "Parlak görünüşlüdür", "Saydam görünüşlüdür",
   "Pürtüklü ve kırmızı görünüşlüdür", "Sarımtırak ve yağlı görünüşlüdür"],
  "**Dış yüzü mat görünüşlüdür.**",
  ["Parlak olan endocardium'dur", "Mattır", "Slaytta yoktur", "Slaytta yoktur"], None, K135)
F(135, "Yukarıda Büyük damarların",
  "Slayta göre fibröz perikard yukarıda ne olarak devam eder?",
  ["Büyük damarların adventisiyası olarak", "Akciğeri saran pleura mediastinalis olarak",
   "Göğüs duvarını döşeyen fascia endothoracica olarak", "Kalbi örten epicardium olarak",
   "Kalp deliklerini çevreleyen anulus fibrosus olarak"],
  "**Yukarıda Büyük damarların adeventisiyası olarak devam eder.**",
  ["Adventisiya olarak devam eder", "Slaytta yoktur", "Slaytta yoktur", "Bu seröz yapraktır"], None, K135)
F(135, "Tabanı diaphragma üzerine oturur",
  "Slayta göre fibröz perikardın tabanı için hangisi doğrudur?",
  ["Diaphragma üzerine oturur ve onunla kaynaşır", "Sternum üzerine oturur ve onunla kaynaşır",
   "Oesophagus üzerine oturur ve onunla kaynaşır", "Akciğer üzerine oturur ve onunla kaynaşır",
   "Omurlar üzerine oturur ve onlarla kaynaşır"],
  "**Tabanı diaphragma üzerine oturur ve onunla kaynaşır.**",
  ["Sternum öndedir", "Oesophagus arkadadır", "Diaphragma ile kaynaşır", "Akciğerler yanlardadır"], None, K135)

K136 = "PERICARDIUM SEROSUM|**İnce, seröz** zar; **iki tabaka**: **lamina visceralis** (kalbin üzerini örter = **epicardium**) + **lamina parietalis** (fibröz perikardın **iç yüzünü** örter) · aralarındaki boşluk = **cavitas pericardiaca**, içindeki sıvı = **liquor pericardii**"
F(136, "lamina",
  "Slayta göre pericardium serosum hangi iki tabakadan oluşur?",
  ["Lamina visceralis ve lamina parietalis", "Lamina fibrosa ve lamina serosa",
   "Lamina superficialis ve lamina profunda", "Lamina interna ve lamina externa",
   "Lamina muscularis ve lamina adventitia"],
  "**Bu zar lamina visceralis ve lamina parietalis olmak üzere iki tabakadan oluşur.**",
  ["Visceralis ve parietalistir", "Slaytta bu isimler yoktur", "Slaytta bu isimler yoktur", "Slaytta bu isimler yoktur"], None, K136)
F(136, "Lamina visceralis kalbin üzerini",
  "Slayta göre lamina visceralis neyi örter ve hangi adı alır?",
  ["Kalbin üzerini örter ve epicardium adını alır",
   "Fibröz perikardın iç yüzünü örter ve epicardium adını alır",
   "Kalbin üzerini örter ve endocardium adını alır",
   "Fibröz perikardın dış yüzünü örter ve adventisia adını alır",
   "Kalp kapakçıklarını örter ve anulus fibrosus adını alır"],
  "**Lamina visceralis kalbin üzerini örter ve epicardium adını alır.**",
  ["Fibröz perikardın iç yüzünü lamina parietalis örter", "İç yüzü döşeyen endocardium'dur", "Bu fibröz tabakadır", "Kalbi örter, epicardium'dur"], None, K136)
F(136, "Lamina parietalis ise fibröz",
  "Slayta göre lamina parietalis neyi örter?",
  ["Fibröz perikardın iç yüzünü", "Kalbin üzerini", "Kalp boşluklarının iç yüzünü",
   "Akciğerlerin mediastinal yüzünü", "Diaphragma'nın üst yüzünü"],
  "**Lamina parietalis ise fibröz perikardın iç yüzünü örter.**",
  ["Kalbin üzerini lamina visceralis örter", "Fibröz perikardın iç yüzüdür", "Burayı endocardium döşer", "Slaytta yoktur"], None, K136)
F(136, "boşluğa",
  "Slayta göre lamina visceralis ve lamina parietalis arasındaki boşluğun adı nedir?",
  ["Cavitas pericardiaca", "Cavitas pleuralis", "Sinus transversus pericardii",
   "Sinus obliquus pericardii", "Cavitas thoracis"],
  "**Lamina visceralis ve lamina parietalis arasında meydana gelen boşluğa cavitas pericardiaca denir.**",
  ["Cavitas pericardiaca'dır", "Bu akciğer zarı boşluğudur", "Bu bir çıkmazdır", "Bu bir çıkmazdır"], None, K136)

K34 = "PERICARDIUM'UN DAMAR VE SİNİRLERİ|**Arterler**: a. pericardiacophrenica + a. musculophrenica (**a. thoracica interna**'dan) · aa. bronchiales · aa. oesophageales · a. phrenica superior · **koroner arterler** (lamina visceralis'e) · **Venler**: v. azygos · v. pericardiacophrenica · v. thoracica interna · **Sinirler**: fibrosum = **n. phrenicus**, serosum = **otonom** (PS: n. vagus, S: truncus sympathicus)"
F(34, "a.pericardiacophrenica",
  "Slayta göre pericardium'u besleyen a. pericardiacophrenica hangi arterin dalıdır?",
  ["A. thoracica interna", "A. subclavia", "Aorta thoracica", "A. coronaria dextra", "A. phrenica inferior"],
  "**Pericardium'un Arterleri: a.pericardiacophrenica (a.thoracica interna).**",
  ["A. thoracica interna'dır", "Slaytta a. thoracica interna denir", "Slaytta a. thoracica interna denir", "Slaytta a. thoracica interna denir"], None, K34)
F(34, "a.musculophrenica",
  "Slayta göre pericardium'u besleyen a. musculophrenica hangi arterin dalıdır?",
  ["A. thoracica interna", "A. subclavia", "Aorta thoracica", "A. coronaria sinistra", "A. intercostalis suprema"],
  "**Pericardium'un Arterleri: a.musculophrenica (a.thoracica interna).**",
  ["A. thoracica interna'dır", "Slaytta a. thoracica interna denir", "Slaytta a. thoracica interna denir", "Slaytta a. thoracica interna denir"], None, K34)
F(34, "Coroner arterler",
  "Slayta göre koroner arterler pericardium'un hangi tabakasını besler?",
  ["Lamina visceralis", "Lamina parietalis", "Pericardium fibrosum",
   "Cavitas pericardialis", "Sinus transversus pericardii"],
  "**Coroner arterler ( → lamina visceralis ) pericardium'un arterleri arasındadır.**",
  ["Lamina visceralis'tir", "Slaytta visceralis denir", "Slaytta visceralis denir", "Burası bir boşluktur"], None, K34)
F(35, "v.azygos",
  "Slayta göre pericardium'un venleri hangileridir?",
  ["V. azygos, v. pericardiacophrenica ve v. thoracica interna",
   "V. cava superior, v. cava inferior ve sinus coronarius",
   "V. cordis magna, v. cordis parva ve v. cordis media",
   "Vv. pulmonales, vv. cardiacae minimae ve v. obliqua",
   "V. hemiazygos, v. intercostalis superior ve v. brachiocephalica"],
  "**Pericardium'un Venleri: v.azygos, v.pericardiacophrenica, v.thoracica interna.**",
  ["Bu üçü slaytta sayılır", "Bunlar kalbe açılan venlerdir", "Bunlar kalbin venleridir", "Bunlar kalbin venleridir"], None, K34)
F(36, "Pericardium fibrosum",
  "Slayta göre pericardium fibrosum'un siniri hangisidir?",
  ["N. phrenicus", "N. vagus", "Truncus sympathicus", "N. intercostalis", "Plexus cardiacus"],
  "**Pericardium'un sinirleri: Pericardium fibrosum: N.phrenicus.**",
  ["N. vagus serosum'un PS lifidir", "N. phrenicus'tur", "Bu S liflerin kaynağıdır", "Slaytta yoktur"], None, K34)
F(36, "Otonom sinir sistemi",
  "Slayta göre pericardium serosum hangi sinir sistemi tarafından innerve edilir?",
  ["Otonom sinir sistemi", "Somatik sinir sistemi", "Yalnızca n. phrenicus",
   "Yalnızca n. intercostalis", "Yalnızca plexus brachialis"],
  "**Pericardium serosum: Otonom sinir sistemi tarafından innerve edilir.**",
  ["Otonomdur", "N. phrenicus fibrosum'un siniridir", "Slaytta otonom denir", "Slaytta yoktur"], None, K34)
F(36, "N.vagus",
  "Slayta göre pericardium serosum'a gelen parasempatik lifler hangi sinirden gelir?",
  ["N. vagus", "Truncus sympathicus", "N. phrenicus", "N. intercostalis", "N. splanchnicus major"],
  "**PS lifler: N.vagus.**",
  ["N. vagus'tur", "Bu sempatik liflerin kaynağıdır", "Bu fibrosum'un siniridir", "Slaytta yoktur"], None, K34)
F(36, "Truncus sympathicus",
  "Slayta göre pericardium serosum'a gelen sempatik lifler nereden gelir?",
  ["Truncus sympathicus", "N. vagus", "N. phrenicus", "Plexus brachialis", "N. intercostalis"],
  "**S lifler: Truncus sympathicus.**",
  ["Truncus sympathicus'tur", "Bu parasempatik liflerin kaynağıdır", "Bu fibrosum'un siniridir", "Slaytta yoktur"], None, K34)
F(141, "Visseral yaprağın",
  "Slayta göre pericardium'un visseral yaprağının siniri için hangisi doğrudur?",
  ["Siniri yoktur", "Siniri n. phrenicus'tur", "Siniri n. vagus'tur",
   "Siniri truncus sympathicus'tur", "Siniri n. intercostalis'tir"],
  "**Visseral yaprağın siniri yoktur.**",
  ["Siniri yoktur", "Bu fibröz ve parietal yaprağın siniridir", "Slaytta yoktur", "Slaytta yoktur"], None, K34)
F(141, "ağrı duyusu n.phrenicus",
  "Slayta göre pericardium'un ağrı duyusu hangi sinirle algılanır ve nerede hissedilir?",
  ["N. phrenicus ile algılanır, sternum'un arkasında hissedilir",
   "N. vagus ile algılanır, sternum'un arkasında hissedilir",
   "N. phrenicus ile algılanır, sol omuzda hissedilir",
   "Truncus sympathicus ile algılanır, sırtta hissedilir",
   "N. intercostalis ile algılanır, karın ön duvarında hissedilir"],
  "**O yüzden ağrı duyusu n.phrenicus tarafından algılanır ve sternum'un arkasında hissedilir.**",
  ["N. phrenicus ve sternum arkasıdır", "Ağrıyı n. phrenicus algılar", "Yeri sternum arkasıdır", "Slaytta yoktur"], None, K34)
F(141, "sinus",
  "Slayta göre myocardium ve subendokardial bağ dokusu içindeki lenf damarları hangi yolu takip eder?",
  ["Sinus coronarius'u takip eder", "V. azygos'u takip eder",
   "A. thoracica interna'yı takip eder", "N. phrenicus'u takip eder",
   "Truncus pulmonalis'i takip eder"],
  "**Lenf: Myocardium ve subendokardial bağ dokusu içindeki lenf damarları epikardiumdakine burdan da sinus coronarius'u takip eder.**",
  ["Sinus coronarius'tur", "Bu pericardium'un venidir", "Bu pericardium'un arteridir", "Bu pericardium'un siniridir"], None, K34)

K37 = "PERİKARD GİRİŞİMLERİ|**Parasentez / perikardiyosentez**: **sol 5. ve 6. interkostal aralıktan**, **sternum kenarından** girilerek perikard sıvısı alınır · **Endikasyon**: **kardiyak tamponad**"
F(37, "Pericard’dan sıvı alınması",
  "Slayta göre pericard'dan sıvı alınması işlemine ne ad verilir?",
  ["Parasentez", "Torasentez", "Lomber ponksiyon", "Anjiografi", "Ekokardiyografi"],
  "**parasentez: Pericard'dan sıvı alınması.**",
  ["Parasentezdir", "Slaytta yoktur", "Slaytta yoktur", "Bu görüntüleme yöntemidir"], None, K37)
F(37, "Sol 5. Ve 6. İntercostal aralıklardan",
  "Slayta göre perikard sıvısı hangi aralıklardan ve nereden girilerek alınır?",
  ["Sol 5. ve 6. interkostal aralıklardan, sternum kenarından",
   "Sağ 5. ve 6. interkostal aralıklardan, sternum kenarından",
   "Sol 2. ve 3. interkostal aralıklardan, orta aksiller hattan",
   "Sağ 2. ve 3. interkostal aralıklardan, orta klavikular hattan",
   "Sol 8. ve 9. interkostal aralıklardan, skapular hattan"],
  "**Sol 5. Ve 6. İntercostal aralıklardan sternum kenarından girilerek pericard sıvısı alınır.**",
  ["Sol 5-6 ve sternum kenarıdır", "Sol taraftan girilir", "Slaytta 5-6 denir", "Slaytta sol taraf denir"], None, K37)
F(45, "Eğer kardiyak tamponat",
  "Slayta göre perikardiyosentez hangi durumda yapılır?",
  ["Kardiyak tamponat olursa", "Myokard enfarktüsü olursa",
   "Mitral kapak prolapsusu olursa", "Ventriküler septal defekt olursa",
   "Atrial septal defekt olursa"],
  "**Perikardiyosentez: Eğer kardiyak tamponat olursa bu işlem yapılır.**",
  ["Kardiyak tamponattır", "Bu kapak hastalığıdır", "Bu koroner tıkanmasıdır", "Bu septum defektidir"], None, K37)
F(45, "Perikard boşluğu içindeki",
  "Slayta göre perikardiyosentez nedir?",
  ["Perikard boşluğu içindeki sıvının dışarı çıkartılmasıdır",
   "Perikard boşluğuna ilaç verilmesidir",
   "Perikardın cerrahi olarak çıkarılmasıdır",
   "Koroner arterlerin radyoopak madde ile görüntülenmesidir",
   "Kalbin ultrasonografik dalgalarla görüntülenmesidir"],
  "**Perikardiyosentez: Perikard boşluğu içindeki sıvının dışarı çıkartılması.**",
  ["Slaytta yoktur", "Sıvının çıkarılmasıdır", "Bu koroner anjiografidir", "Slaytta yoktur"], None, K37)

K39 = "SINUS TRANSVERSUS PERICARDII|**Yer**: aorta ve truncus pulmonalis'in **arkasında**, v. cava superior'un **önünde** · işaret parmağı **transvers** yönde · **Cerrahi önem**: bu hizanın **üstünde büyük damarlar bağlanır**, dolaşım durdurulup cerrahi işlem yapılır"
F(39, "aorta ve truncus pulmonalis’in arkasında",
  "Slayta göre sinus transversus pericardii'de parmak hangi yapıların arkasından ve önünden geçirilir?",
  ["Aorta ve truncus pulmonalis'in arkasından, v. cava superior'un önünden",
   "Aorta ve truncus pulmonalis'in önünden, v. cava superior'un arkasından",
   "V. cava inferior'un arkasından, vv. pulmonales'in önünden",
   "Vv. pulmonales'in arkasından, v. cava inferior'un önünden",
   "Oesophagus'un arkasından, aorta thoracica'nın önünden"],
  "**Sinus transversus pericardii: işaret parmağımızı aorta ve truncus pulmonalis'in arkasında ve v.cava superior'un da önünden geçirerek baş parmağımız ile birleştirebiliriz.**",
  ["Arkasından ve önünden geçer", "Yön ters verilmiştir", "Burası sinus obliquus'tur", "Burası sinus obliquus'tur"], None, K39)
F(39, "transvers yönde bulunduğu",
  "Slayta göre sinus transversus pericardii'nin adını aldığı özellik nedir?",
  ["İşaret parmağının transvers yönde bulunması", "İşaret parmağının longitudinal yönde bulunması",
   "İşaret parmağının oblik yönde bulunması", "Parmağın kalbin tepesinde kalması",
   "Parmağın v. cava inferior'a değmesi"],
  "**İşaret parmağımızın transvers yönde bulunduğu yer.**",
  ["Transvers yöndür", "Oblik olan diğer çıkmazdır", "Slaytta transvers denir", "Burası sinus obliquus'tur"], None, K39)
F(40, "Bu hizasının",
  "Slayta göre sinus transversus pericardii'nin cerrahi önemi nedir?",
  ["Bu hizanın üstünde büyük damarlar bağlanır ve dolaşım durdurulup cerrahi işlemler yapılır",
   "Bu hizadan iğne ile girilerek perikard sıvısı alınır ve kardiyak tamponat giderilir",
   "Bu hizadan a. femoralis yoluyla gelen katater koroner arterlerin ağzına sokulur",
   "Bu hizadan elektrot yerleştirilerek kalbin iletim sistemi doğrudan uyarılır",
   "Bu hizada kalbin tepe kısmı yukarı kaldırılarak kalp kapakçıkları onarılır"],
  "**Sinus transversus pericardii: Cerrahi önemi: Bu hizasının üstünde büyük damarlar bağlanır ve dolaşım durdurulup cerrahi işlemler yapılır.**",
  ["Büyük damarlar bağlanır", "Bu koroner anjiografidir", "Bu perikardiyosentezdir", "Slaytta yoktur"], None, K39)

K42 = "SINUS OBLIQUUS PERICARDII|**Yapılış**: kalbin **tepesi yukarı kaldırılır**, işaret parmağı kalbin **altından yukarı-sağa** sokulur, parmak bir **çıkmaza** girer · **Sınır**: yukarıda **vv. pulmonales**, aşağıda **v. cava inferior**"
F(42, "kalbin tepe kısmını yukarı",
  "Slayta göre sinus obliquus pericardii nasıl gösterilir?",
  ["Kalbin tepe kısmı yukarı kaldırılarak işaret parmağı kalbin altından yukarı sağa doğru sokulur",
   "İşaret parmağı aorta ve truncus pulmonalis'in arkasından geçirilir",
   "İşaret parmağı v. cava superior'un önünden geçirilerek baş parmakla birleştirilir",
   "Sol 5. interkostal aralıktan iğne ile girilir",
   "Kasıktan a. femoralis yoluyla katater ilerletilir"],
  "**Sinus obliquus pericardii: kalbin tepe kısmını yukarı kaldırarak işaret parmağımızı kalbin altında yukarı sağa doğru soktuğumuzda parmağımız bir çıkmaza girer.**",
  ["Tepe kaldırılır", "Burası sinus transversus'tur", "Burası sinus transversus'tur", "Bu perikardiyosentezdir"], None, K42)
F(42, "Parmağımız yukarıda",
  "Slayta göre sinus obliquus pericardii'de parmak yukarıda ve aşağıda hangi damarlara değer?",
  ["Yukarıda vv. pulmonales'e, aşağıda v. cava inferior'a",
   "Yukarıda v. cava superior'a, aşağıda v. cava inferior'a",
   "Yukarıda aortaya, aşağıda truncus pulmonalis'e",
   "Yukarıda v. cava inferior'a, aşağıda vv. pulmonales'e",
   "Yukarıda sinus coronarius'a, aşağıda v. cordis magna'ya"],
  "**Parmağımız yukarıda v.pulmanislere aşağıda v.cava inferior'a değer.**",
  ["V. cava superior sinus transversus ile ilgilidir", "Yukarıda pulmoner venler, aşağıda VCI'dir", "Yön ters verilmiştir", "Bunlar sinus transversus'un sınırlarıdır"], None, K42)

K43 = "PERİKARDİT ve EFÜZYON|**Perikardit**: perikardın **iltihaplanması**, belirti **göğüs ağrısı**, steteskopla **ipek hışırtı sesi** · **Perikardiyal efüzyon**: perikard boşluğuna **sıvı birikmesi** → kalp baskılanır, etkili çalışamaz → **kardiyak tamponat**"
F(43, "Perikardın iltihaplanması",
  "Slayta göre perikardit nedir ve belirtisi nedir?",
  ["Perikardın iltihaplanmasıdır; belirtisi göğüs ağrısıdır",
   "Perikard boşluğuna sıvı birikmesidir; belirtisi göğüs ağrısıdır",
   "Perikardın fibrozla kalınlaşmasıdır; belirtisi nefes darlığıdır",
   "Kalbin ani genişlemesidir; belirtisi çarpıntıdır",
   "Kapakların kapanmamasıdır; belirtisi üfürümdür"],
  "**Perikardit ve perikardiyal effüzyon: Perikardın iltihaplanması, belirtisi göğüs ağrısı.**",
  ["İltihaplanmadır", "Sıvı birikmesi efüzyondur", "Slaytta yoktur", "Slaytta yoktur"], None, K43)
F(43, "ipek hışırtı sesi",
  "Slayta göre perikardit steteskopla dinlendiğinde hangi ses duyulur?",
  ["İpek hışırtı sesi", "Karakteristik üfürüm (murmur)", "Çift vuru sesi",
   "Metalik klik sesi", "Ral sesi"],
  "**Steteskopla dinlendiğinde ipek hışırtı sesi duyulur.**",
  ["Üfürüm mitral prolapsusta görülür", "İpek hışırtısıdır", "Slaytta yoktur", "Slaytta yoktur"], None, K43)
F(43, "Perikardiyal efüzyon perikard boşluğuna sıvı",
  "Slayta göre perikardiyal efüzyonun sonucu nedir?",
  ["Kalp baskılanır, etkili çalışamaz ve sonuçta kardiyak tamponat oluşur",
   "Kalbin iletim sistemi bozulur ve atım hızı yavaşlar",
   "Koroner arterler tıkanır ve myokard enfarktüsü oluşur",
   "Kapakçıklar kalınlaşır ve rejurjitasyon oluşur",
   "Septum interatriale açılır ve atrial septal defekt oluşur"],
  "**Perikardiyal efüzyon perikard boşluğuna sıvı birikmesi sonuçta kalp baskılanır ve etkili çalışamaz ve sonuçta kardiyak tamponat oluşur.**",
  ["Kardiyak tamponat oluşur", "Slaytta yoktur", "Bu MI'dır", "Bu kapak hastalığıdır"], None, K43)
