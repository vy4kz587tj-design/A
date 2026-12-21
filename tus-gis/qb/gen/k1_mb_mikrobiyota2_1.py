# Mikrobiyota II, slayt 2-12: GİS mikrobiyotası, segmentler, şekil, uyarılar, bağırsak-beyin aksı
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R4b = ["I ve II", "I, II ve III", "I, II ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]

K2 = "DERS 5'İN İKİ SORUSU|**GİS mikrobiyotası nedir, ne işe yarar?** · **Geçirgen bağırsak**: tanımı + oluşumu"
F(2, "Gastrointestinal sistem mikrobiyotası nedir? Ne işe yarar?",
  "Slaytta dersin amaç ve içeriği arasında hangisi sayılmamıştır?",
  ["Normal floradaki bakterilerin sınıflandırılması", "Gastrointestinal sistem mikrobiyotasının ne olduğu", "Gastrointestinal sistem mikrobiyotasının ne işe yaradığı",
   "Geçirgen bağırsağın tanımı", "Geçirgen bağırsağın oluşumu"],
  "**Dersin amaç ve içeriği: Gastrointestinal sistem mikrobiyotası nedir? Ne işe yarar? Geçirgen bağırsak tanımı, oluşumu ... konularında bilgi sahibi olunmasını sağlamak.** Bakterilerin sınıflandırılması bir önceki dersin (Mikrobiyota I) konusudur.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K2)

K3 = "6'YA 3: MİKROBİYOTA BEYNİN 2 KATI|Görsel: mikrobiyota **6 pound**, beyin **3 pound** · Başlık: 'Unuttuğumuz bir **organımız** mı?'"
F(3, "6 POUNDS",
  "Slayt 3'teki görselde mikrobiyota ağırlık bakımından hangi organla karşılaştırılmış ve sonuç ne bulunmuştur?",
  ["Beyin; mikrobiyota beynin yaklaşık iki katıdır", "Beyin; mikrobiyota beynin yaklaşık yarısıdır", "Karaciğer; ikisinin ağırlığı yaklaşık eşittir",
   "Kalp; mikrobiyota kalbin yaklaşık iki katıdır", "Deri; mikrobiyota derinin yaklaşık yarısıdır"],
  "**Görselde mikrobiyota 6 pound, beyin 3 pound olarak gösterilmiştir (başlık: 'Mikrobiyota: Unuttuğumuz bir organımız mı?').**",
  ["Ters: 6'ya 3 mikrobiyota lehinedir", "Karaciğerle karşılaştırılmamıştır", "Kalple karşılaştırılmamıştır", "Deriyle karşılaştırılmamıştır"],
  "Tuzak: Ağır olan mikrobiyotadır (6 pound), beyin 3 pound.", K3)
F(3, "Unuttuğumuz bir organımız mı?",
  "Mikrobiyotayı ağırlık bakımından beyinle karşılaştıran slaytın başlığında mikrobiyota için hangi soru sorulmaktadır?",
  ["Unuttuğumuz bir organımız mı?", "Gereksiz bir yükümüz mü?", "Bir enfeksiyon kaynağı mı?", "Geçici bir kolonizasyon mu?", "Steril bir boşluk mu?"],
  "**Mikrobiyota: Unuttuğumuz bir organımız mı?** Görselde mikrobiyota (6 pound) beyinden (3 pound) ağırdır.",
  ["Başlıkta yoktur", "Başlıkta yoktur", "Başlıkta yoktur", "Başlıkta yoktur"], None, K3)

K4 = "GİS = FLORANIN EN BÜYÜĞÜ|**Çeşitlilik + yoğunluk** → en büyük **GİS** · GİS **~10¹⁴ bakteri** içerir"
F(4, "GİS mikrobiyom çeşitliliği ve",
  "Normal flora içinde mikrobiyom çeşitliliği ve yoğunluğu bakımından en büyük sistem hangisidir?",
  ["Gastrointestinal sistem", "Deri", "Üst solunum yolları", "Ürogenital sistem", "Konjonktiva"],
  "**NF.da En Büyük Kim? GİS mikrobiyom çeşitliliği ve yoğunluğu açısından en büyük.**",
  ["GİS'ten küçüktür", "GİS'ten küçüktür", "GİS'ten küçüktür", "GİS'ten küçüktür"], None, K4)
F(4, "kadar bakteri içerir.",
  "Slayta göre gastrointestinal sistem yaklaşık kaç bakteri içerir?",
  ["~10¹⁴", "~10⁴", "~10⁸", "~10²⁰", "~10³"],
  "**Gastrointestinal sistem (GİS), ~10¹⁴ kadar bakteri içerir.**",
  ["Çok düşük", "Çok düşük", "Slayttaki değerin çok üstünde", "Midedeki yoğunluk sınırına (<10³) yakındır"], None, K4)
F(4, "yoğunluğu açısından en büyük.",
  "GİS mikrobiyomu slaytta hangi iki özellik bakımından en büyük olarak nitelendirilmiştir?",
  ["Çeşitlilik ve yoğunluk", "Ağırlık ve hacim", "Patojenite ve virülans", "Oksijen ihtiyacı ve pH", "Gen sayısı ve uzunluk"],
  "**GİS mikrobiyom çeşitliliği ve yoğunluğu açısından en büyük.**",
  ["Slaytta ölçüt değildir", "Slaytta ölçüt değildir", "Slaytta ölçüt değildir", "Slaytta ölçüt değildir"], None, K4)

K5 = "İKİNCİ BEYİN = EN ÇOK BAKTERİ + EN ÇOK SİNİR HÜCRESİ|Mikrobiyota denince **GİS** akla gelir · GİS'deki tüm mikrobiyal organizmalar = **bağırsak mikrobiyotası** · Adı: **ikinci beyin** · **Kronik hastalıklarla** ilişkili"
F(5, "bağırsak mikrobiyotası denir.",
  "GİS'de doğal olarak bulunan mikrobiyal organizmaların tamamına ne ad verilir?",
  ["Bağırsak mikrobiyotası", "Geçici flora", "Bakteriyel translokasyon", "Disbiyosis", "Simbiyotik"],
  "**GİS'de doğal bulunan mikrobiyal organizmaların tamamına bağırsak mikrobiyotası denir.**",
  ["Floranın yalnız kısa süre kalan kısmıdır", "Bakterinin lümenden kaçmasıdır", "Mikrobiyota oranlarındaki dengesizliktir",
   "Probiyotik + prebiyotik kombinasyonudur"], None, K5)
F(5, "bulundurduğu için, ikinci beyin olarak adlandırılmakta ve kronik",
  "Bağırsak mikrobiyotası slaytta hangi adla da anılmaktadır?",
  ["İkinci beyin", "Birinci savunma hattı", "Ana sindirim bezi", "Üçüncü böbrek", "Biyolojik filtre"],
  "**Bağırsak mikrobiyotası, en fazla sayıda bakteri ve sinir hücresi bulundurduğu için, ikinci beyin olarak adlandırılmakta...**",
  ["Slaytta bu ad yoktur", "Slaytta bu ad yoktur", "Slaytta bu ad yoktur", "Slaytta bu ad yoktur"], None, K5)
F(5, "Bağırsak mikrobiyotası, en fazla sayıda bakteri ve sinir hücresi",
  "Bağırsak mikrobiyotasının 'ikinci beyin' olarak adlandırılmasının slayttaki gerekçesi hangisidir?",
  ["En fazla sayıda bakteri ve sinir hücresini bulundurması", "Beyinle aynı embriyolojik tabakadan köken alması",
   "Tüm nörotransmitterleri tek başına üretebilmesi", "Beyin kadar fazla oksijen ve glukoz tüketmesi", "Kan-beyin bariyerini doğrudan oluşturması"],
  "**Bağırsak mikrobiyotası, en fazla sayıda bakteri ve sinir hücresi bulundurduğu için, ikinci beyin olarak adlandırılmakta...**",
  ["Slaytta gerekçe değildir", "Slaytta yoktur", "Slaytta yoktur", "KZYA kan-beyin bariyerine etkilidir; bariyeri oluşturmaz"], None, K5)
F(5, "hastalıklarla ilişkili bulunmaktadır.",
  "Slayta göre bağırsak mikrobiyotası hangi hastalık grubuyla ilişkili bulunmaktadır?",
  ["Kronik hastalıklar", "Konjenital anomaliler", "Travmatik yaralanmalar", "Kromozom hastalıkları", "Mesleki zehirlenmeler"],
  "**Bağırsak mikrobiyotası ... ikinci beyin olarak adlandırılmakta ve kronik hastalıklarla ilişkili bulunmaktadır.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K5)
F(5, "Mikrobiyota denince GİS akla gelir.",
  "Bağırsak mikrobiyotası ile ilgili aşağıdaki ifadelerden hangileri slayta göre doğrudur?\nI. Mikrobiyota denince GİS akla gelir.\nII. GİS'de doğal bulunan mikrobiyal organizmaların tamamına bağırsak mikrobiyotası denir.\nIII. İkinci beyin olarak adlandırılmaktadır.\nIV. Kronik hastalıklarla ilişkisiz bulunmuştur.",
  R4, "**Mikrobiyota denince GİS akla gelir. GİS'de doğal bulunan mikrobiyal organizmaların tamamına bağırsak mikrobiyotası denir. ... ikinci beyin olarak adlandırılmakta ve kronik hastalıklarla ilişkili bulunmaktadır.** IV yanlıştır.",
  ["III de doğrudur", "IV yanlıştır", "IV yanlıştır", "IV yanlıştır"], None, K5, a="B", shuf=False)

K6 = "BEYİN ↔ BAĞIRSAK|Görsel: **BRAIN** ile **GUT** birbirine bağlı → **bağırsak-beyin aksı** (slayt 12)"
F(6, "GUT",
  "Slayt 6'daki görselde beyin (BRAIN) ile hangi yapı arasındaki bağlantı gösterilmektedir?",
  ["Bağırsak (GUT)", "Kalp (HEART)", "Akciğer (LUNG)", "Böbrek (KIDNEY)", "Deri"],
  "**Görselde BRAIN ve GUT yazılı iki yapı birbirine bağlı gösterilmiştir;** slayt 12'de bu ilişki bağırsak-beyin aksı olarak anlatılır.",
  ["Görselde yoktur", "Görselde yoktur", "Görselde yoktur", "Görselde yoktur"], None, K6)

K7 = "GİZLİ ORGAN: KİŞİYE ÖZEL, ANNE KARNINDA BAŞLAR|**Konağa spesifik** türler · **Karmaşık ekosistem**, konağın **fizyolojik çevresi** ile ilişkili · **İntrauterin** başlar → **doğum şekli + beslenme** ile şekillenir → zamanla **olgunlaşır** · Fizyolojik gelişim + savunma → **gizli organ**"
F(7, "En önemli özelliklerinden biri, bileşiminde konağa spesifik",
  "Slayta göre bağırsak mikrobiyotasının en önemli özelliklerinden biri hangisidir?",
  ["Bileşiminde konağa spesifik türlerin bulunması", "Tüm bireylerde birebir aynı türlerden oluşması", "Doğumdan sonra bileşiminin hiç değişmemesi",
   "Yalnızca tek bir bakteri türünden oluşması", "Konağın fizyolojik çevresinden bağımsız olması"],
  "**En önemli özelliklerinden biri, bileşiminde konağa spesifik türlerin bulunmasıdır.**",
  ["Konağa spesifiktir", "Doğum şekli ve beslenme ile şekillenir, zamanla olgunlaşır", "Karmaşık bir ekosistemdir", "Fizyolojik çevre ile ilişkilidir"], None, K7)
F(7, "İntrauterin dönemde oluşmaya başlar, doğum şekli ve beslenme",
  "Slayta göre bağırsak mikrobiyotası hangi dönemde oluşmaya başlar?",
  ["İntrauterin dönemde", "Doğum anında", "Sütten kesilince", "Ergenlik döneminde", "Katı gıdaya geçişte"],
  "**İntrauterin dönemde oluşmaya başlar, doğum şekli ve beslenme ile şekillenerek zamanla olgunlaşır.**",
  ["Daha önce başlar", "Daha önce başlar", "Daha önce başlar", "Daha önce başlar"],
  "Tuzak: Doğum şekli şekillendirir; başlangıç doğumdan ÖNCE (intrauterin).", K7)
F(7, "İntrauterin dönemde oluşmaya başlar, doğum şekli ve beslenme",
  "Slayta göre bağırsak mikrobiyotasını şekillendiren iki etken hangisidir?",
  ["Doğum şekli ve beslenme", "Kan grubu ve cinsiyet", "Ten rengi ve boy", "Kan basıncı ve nabız", "Göz rengi ve kan grubu"],
  "**İntrauterin dönemde oluşmaya başlar, doğum şekli ve beslenme ile şekillenerek zamanla olgunlaşır.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K7)
F(7, "Konağın fizyolojik gelişimi ve savunmasında yer aldığı için gizli",
  "Bağırsak mikrobiyotasının 'gizli bir organ' olarak düşünülmesinin slayttaki gerekçesi hangisidir?",
  ["Konağın fizyolojik gelişimi ve savunmasında yer alması", "Görüntüleme yöntemleriyle bağırsakta hiç saptanamaması", "Yalnız intrauterin dönemde var olması",
   "Steril bir organın içinde gizli kalması", "Konağın genomuna ve hücrelerine tamamen entegre olması"],
  "**Konağın fizyolojik gelişimi ve savunmasında yer aldığı için gizli bir organ olarak düşünülmektedir.**",
  ["Slaytta gerekçe değildir", "İntrauterin başlar, zamanla olgunlaşır", "Slaytta yoktur", "Slaytta yoktur"], None, K7)
F(7, "Bağırsak mikrobiyotası, karmaşık bir ekosistem olup konağın",
  "Slaytta bağırsak mikrobiyotası nasıl bir yapı olarak tanımlanmış ve neyle ilişkilendirilmiştir?",
  ["Karmaşık bir ekosistem; konağın fizyolojik çevresi ile", "Basit bir topluluk; yalnızca diyetin kalorisi ile", "Steril bir ortam; konağın genetiği ile",
   "Geçici bir kolonizasyon; mevsimsel değişimler ile", "Tek türlü bir koloni; konağın yaşı ile"],
  "**Bağırsak mikrobiyotası, karmaşık bir ekosistem olup konağın fizyolojik çevresi ile ilişkilidir.**",
  ["Basit değildir", "Steril değildir", "Slaytta yoktur", "Tek türlü değildir"], None, K7)
F(7, "ile şekillenerek zamanla olgunlaşır.",
  "Slayta göre bağırsak mikrobiyotasının gelişim süreci hangi sırayla verilmiştir?",
  ["İntrauterin başlangıç → doğum şekli ve beslenmeyle şekillenme → zamanla olgunlaşma",
   "Doğumda başlangıç → intrauterin şekillenme → beslenmeyle olgunlaşma",
   "Beslenmeyle başlangıç → doğum şekliyle olgunlaşma → intrauterin şekillenme",
   "Olgunlaşma → doğum şekliyle başlangıç → beslenmeyle şekillenme",
   "İntrauterin olgunlaşma → doğumda başlangıç → beslenmeyle şekillenme"],
  "**İntrauterin dönemde oluşmaya başlar, doğum şekli ve beslenme ile şekillenerek zamanla olgunlaşır.**",
  ["Başlangıç intrauterindir", "Sıra karışık", "Olgunlaşma en sondadır", "İntrauterin dönem başlangıçtır, olgunlaşma değil"], None, K7)
F(7, "En önemli özelliklerinden biri, bileşiminde konağa spesifik",
  "Bağırsak mikrobiyotası ile ilgili aşağıdakilerden hangileri slayta göre doğrudur?\nI. Bileşiminde konağa spesifik türler bulunur.\nII. İntrauterin dönemde oluşmaya başlar.\nIII. Doğum şeklinden etkilenmez.\nIV. Gizli bir organ olarak düşünülür.",
  R4b, "**Bileşiminde konağa spesifik türlerin bulunması ... İntrauterin dönemde oluşmaya başlar, doğum şekli ve beslenme ile şekillenir ... gizli bir organ olarak düşünülmektedir.** III yanlıştır.",
  ["IV de doğrudur", "III yanlıştır", "III yanlıştır", "III yanlıştır"], None, K7, a="C", shuf=False)
F(7, "İntrauterin dönemde oluşmaya başlar, doğum şekli ve beslenme",
  "Sezaryenle doğan ve anne sütü almayan bir bebeğin bağırsak mikrobiyotasının vajinal doğan, anne sütüyle beslenen bir bebeğinkinden farklı olması slayttaki hangi bilgiyle açıklanır?",
  ["Doğum şekli ve beslenme ile şekillenmesi", "Bileşiminin yalnızca genetik olarak belirlenmesi", "Ergenlik döneminde oluşmaya başlaması",
   "Tüm bireylerde aynı türlerden oluşması", "Konağın fizyolojik çevresinden bağımsız olması"],
  "**İntrauterin dönemde oluşmaya başlar, doğum şekli ve beslenme ile şekillenerek zamanla olgunlaşır.** (Slayt 28: sezaryen ve anne sütü almamak olumsuz etkiler.)",
  ["Slaytta yoktur", "İntrauterin başlar", "Konağa spesifiktir", "Fizyolojik çevre ile ilişkilidir"], None, K7)

K8 = "SEGMENT = GÖREV = FLORA|Aynı organın **farklı segmentlerinde** de çeşitli · Bölüm değişirse **fonksiyon** da değişir · İşlev **bölümün görevine** göre şekillenir · **Jejunum + duodenum: emilim** · **İnce bağırsak: immünolojik** · **Kolon = biyoreaktör**: k.hidrat **fermentasyonu + su emilimi**"
F(8, "Kolon ise biyoreaktör olup k.hidratların fermentasyonu ve suyun",
  "Slayta göre kolon hangi benzetmeyle ifade edilmiştir?",
  ["Biyoreaktör", "Filtre", "Pompa", "Termostat", "Rezervuar"],
  "**Kolon ise biyoreaktör olup k.hidratların fermentasyonu ve suyun emilimini sağlar.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K8)
F(8, "Kolon ise biyoreaktör olup k.hidratların fermentasyonu ve suyun",
  "Kolonun biyoreaktör olarak sağladığı iki işlev hangisidir?",
  ["K.hidratların fermentasyonu ve suyun emilimi", "Besinlerin emilimi ve immünolojik görev", "Proteaz ve gastrik asit salgılanması",
   "Safra salgısı ve yağların emülsiyonu", "Pepsin salgısı ve demir emilimi"],
  "**Kolon ise biyoreaktör olup k.hidratların fermentasyonu ve suyun emilimini sağlar.**",
  ["Jejunum-duodenum ve ince bağırsağın görevidir", "Mide florasından kalkan uyarının etkisidir", "Slaytta yoktur", "Slaytta yoktur"], None, K8)
F(8, "Jejunum ve duodenumda besinlerin emilimi gerçekleşir.",
  "Slayta göre besinlerin emiliminin gerçekleştiği bağırsak segmentleri hangileridir?",
  ["Jejunum ve duodenum", "Çekum ve rektum", "Kolon ve rektum", "Kolon ve apendiks", "Çekum ve kolon"],
  "**Jejunum ve duodenumda besinlerin emilimi gerçekleşir.**",
  ["Slaytta yoktur", "Kolon k.hidrat fermentasyonu ve su emilimi yapar", "Kolon biyoreaktördür", "Slaytta yoktur"], None, K8)
F(8, "İnce bağırsak immünolojik olarak da görev yapar.",
  "Slaytta ince bağırsağın emilim dışında hangi görevi vurgulanmıştır?",
  ["İmmünolojik görev", "Suyun emilimi", "K.hidratların fermentasyonu", "Gastrik asit salgısı", "Proteaz salgısı"],
  "**İnce bağırsak immünolojik olarak da görev yapar.**",
  ["Kolonun görevidir", "Kolonun görevidir", "Mide florasıyla ilişkilidir", "Mide florasıyla ilişkilidir"], None, K8)
F(8, "fonksiyonların da değişmesine yol açar.",
  "Mikrobiyotanın organların bölümlerine göre değişmesinin slayttaki sonucu hangisidir?",
  ["Fonksiyonların da değişmesi", "Fonksiyonların her bölümde aynı kalması", "Yalnızca bakteri sayısının değişmesi",
   "Yalnızca patojenlerin artması", "Bölümler arasında hiçbir fark olmaması"],
  "**Mikrobiyota, aynı organın farklı segmentlerinde de çeşitlidir. Dolayısıyla: Organların bölümlerine göre mikrobiyotanın değişmesi, fonksiyonların da değişmesine yol açar.**",
  ["Ters", "Slaytta yoktur", "Slaytta yoktur", "Segmentler çeşitlidir"], None, K8)
F(8, "Her bir bağırsak bölümündeki mikrobiyotanın işlevi o bölümün",
  "Slayta göre her bir bağırsak bölümündeki mikrobiyotanın işlevi neye göre şekillenir?",
  ["O bölümün görevine göre", "Bölümdeki kan akımına göre", "Bölümün embriyolojik kökenine göre", "Konağın kan grubuna göre", "Diyetin kalori miktarına göre"],
  "**Her bir bağırsak bölümündeki mikrobiyotanın işlevi o bölümün görevine göre şekillenir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K8)
F(8, "Mikrobiyota, aynı organın farklı segmentlerinde de çeşitlidir.",
  "Slayta göre mikrobiyota ile ilgili hangisi doğrudur?",
  ["Aynı organın farklı segmentlerinde de çeşitlidir", "Bir organın tüm segmentlerinde aynıdır", "Yalnızca farklı organlar arasında değişir",
   "Segmentlerden bağımsız olarak tek tiptir", "Yalnızca kolonda bulunur"],
  "**Mikrobiyota, aynı organın farklı segmentlerinde de çeşitlidir.**",
  ["Ters", "Aynı organın segmentleri arasında da değişir", "Ters", "Mide, duodenum, ileumda da vardır"], None, K8)
F(8, "Jejunum ve duodenumda besinlerin emilimi gerçekleşir.",
  "Bağırsak segmentleri ve slayttaki görevlerinin eşleştirmesinden hangisi yanlıştır?",
  ["Kolon – immünolojik görev", "Jejunum – besinlerin emilimi", "Duodenum – besinlerin emilimi", "İnce bağırsak – immünolojik görev", "Kolon – suyun emilimi"],
  "**Jejunum ve duodenumda besinlerin emilimi gerçekleşir. İnce bağırsak immünolojik olarak da görev yapar. Kolon ise biyoreaktör olup k.hidratların fermentasyonu ve suyun emilimini sağlar.** İmmünolojik görev ince bağırsağa aittir.",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K8)
F(8, "Bağırsak segmentlerinin görevlerini hatırlayacak olursak:",
  "Bağırsak segmentlerinin görevleri ile ilgili aşağıdakilerden hangileri slayta göre doğrudur?\nI. Jejunum ve duodenumda besinlerin emilimi gerçekleşir.\nII. İnce bağırsak immünolojik olarak da görev yapar.\nIII. Kolon k.hidratların fermentasyonunu sağlar.\nIV. Kolon proteaz ve gastrik asit salgılatır.",
  R4, "**Jejunum ve duodenumda besinlerin emilimi gerçekleşir. İnce bağırsak immünolojik olarak da görev yapar. Kolon ise biyoreaktör olup k.hidratların fermentasyonu ve suyun emilimini sağlar.** Proteaz ve gastrik asit mide florası uyarısıyla ilişkilidir.",
  ["III de doğrudur", "IV yanlıştır", "IV yanlıştır", "IV yanlıştır"], None, K8, a="B", shuf=False)

K9 = "AŞAĞI İNDİKÇE KALABALIK|**Mide <10³** · **Duodenum 10³–10⁴** · **Kolon 10¹¹–10¹² CFU/ml** · Distale doğru **bakteri yükü ↑ (10² → 10¹¹ cfu/g)** ve **pH ↑**; **antimikrobiyaller ↓, oksijen ↓** · Ağız: Peptostreptococcus, Fusobacterium, Bacteroides · Mide/duodenum: Strepto-Stafilo-Lakto (+ midede bazı mantarlar)"
T9 = "Bağırsağın uzunluğuna göre tür ve bolluk değişir."
F(9, T9,
  "Slayttaki şekle göre midedeki bakteri yoğunluğu ne kadardır?",
  ["<10³ CFU/ml", "10³–10⁴ CFU/ml", "10⁵–10⁶ CFU/ml", "10¹¹–10¹² CFU/ml", "~10¹⁴ CFU/ml"],
  "**Şekil: Stomach <10³ CFU/ml; Duodenum 10³–10⁴ CFU/ml; Colon 10¹¹–10¹² CFU/ml.** Bağırsağın uzunluğuna göre tür ve bolluk değişir.",
  ["Duodenumun değeridir", "Şekilde yoktur", "Kolonun değeridir", "Tüm GİS'teki toplam bakteri sayısıdır"], None, K9)
F(9, T9,
  "Slayttaki şekle göre duodenumdaki bakteri yoğunluğu ne kadardır?",
  ["10³–10⁴ CFU/ml", "<10³ CFU/ml", "10¹¹–10¹² CFU/ml", "10⁶–10⁷ CFU/ml", "10¹³–10¹⁴ CFU/ml"],
  "**Şekil: Duodenum 10³–10⁴ CFU/ml (Streptococci, Staphylococci, Lactobacilli).**",
  ["Midenin değeridir", "Kolonun değeridir", "Şekilde yoktur", "Şekilde yoktur"], None, K9)
F(9, T9,
  "Slayttaki şekle göre kolondaki bakteri yoğunluğu ne kadardır?",
  ["10¹¹–10¹² CFU/ml", "10³–10⁴ CFU/ml", "<10³ CFU/ml", "10⁵–10⁶ CFU/ml", "10¹⁵–10¹⁶ CFU/ml"],
  "**Şekil: Colon 10¹¹–10¹² CFU/ml; Bacteroides, Bifidobacterium, Clostridium, Enterococci.**",
  ["Duodenumun değeridir", "Midenin değeridir", "Şekilde yoktur", "Şekilde yoktur"], None, K9)
F(9, T9,
  "Slayttaki şekle göre midede gösterilen mikroorganizmalar arasında hangisi yoktur?",
  ["Bacteroides", "Streptococci", "Staphylococci", "Lactobacilli", "Bazı mantarlar"],
  "**Şekil: Stomach <10³ CFU/ml — Streptococci, Staphylococci, Lactobacilli, some fungi.** Bacteroides ağız, ileum ve kolonda gösterilmiştir.",
  ["Midede gösterilmiştir", "Midede gösterilmiştir", "Midede gösterilmiştir", "Midede gösterilmiştir"], None, K9)
F(9, T9,
  "Slayttaki şekilde ağız (mouth) için gösterilen bakteriler hangi seçenekte birlikte verilmiştir?",
  ["Peptostreptococcus, Fusobacterium, Bacteroides", "Streptococci, Staphylococci, Lactobacilli", "Coliforms, Bacteroides, Clostridium",
   "Bacteroides, Bifidobacterium, Enterococci", "Lactobacilli, Streptococci, bazı mantarlar"],
  "**Şekil: Mouth — Peptostreptococcus, Fusobacterium, Bacteroides.**",
  ["Duodenum/mide bakterileridir", "İleum bakterileridir", "Kolon bakterileridir", "Mide florasıdır"], None, K9)
F(9, "lleum",
  "Slayttaki şekilde ileum için gösterilen bakteriler hangi seçenekte birlikte verilmiştir?",
  ["Coliforms, Bacteroides, Bifidobacterium, Clostridium", "Streptococci, Staphylococci, Lactobacilli, bazı mantarlar",
   "Peptostreptococcus, Fusobacterium, Bacteroides", "Streptococci, Staphylococci, Lactobacilli", "Lactobacilli, Enterococci, Streptococci, mantarlar"],
  "**Şekil: Ileum — Coliforms, Bacteroides, Bifidobacterium, Clostridium.**",
  ["Mide florasıdır", "Ağız florasıdır", "Duodenum florasıdır", "Şekilde böyle bir grup yoktur"], None, K9)
F(9, "Predorninant families in the:",
  "Slayttaki şekle göre ince bağırsakta baskın (predominant) aileler hangileridir?",
  ["Lactobacillaceae ve Enterobacteriaceae", "Bacteroidaceae ve Prevotellaceae", "Lachnospiraceae ve Ruminococcaceae",
   "Rikenellaceae ve Prevotellaceae", "Bacteroidaceae ve Rikenellaceae"],
  "**Predominant families in the: Small intestine — Lactobacillaceae, Enterobacteriaceae; Colon — Bacteroidaceae, Prevotellaceae, Rikenellaceae, Lachnospiraceae, Ruminococcaceae.**",
  ["Kolon ailesidir", "Kolonda kıvrımlar arası bölge aileleridir", "Kolon ailesidir", "Kolon (digesta) ailesidir"], None, K9)
F(9, "Inter-fold regions",
  "Slayttaki şekle göre kolonda kıvrımlar arası bölgelerde (inter-fold regions) baskın aileler hangileridir?",
  ["Lachnospiraceae ve Ruminococcaceae", "Lactobacillaceae ve Enterobacteriaceae", "Bacteroidaceae ve Prevotellaceae",
   "Rikenellaceae ve Bacteroidaceae", "Enterobacteriaceae ve Prevotellaceae"],
  "**Şekil: Inter-fold regions — Lachnospiraceae, Ruminococcaceae; Digesta — Bacteroidaceae, Prevotellaceae, Rikenellaceae.**",
  ["İnce bağırsak aileleridir", "Digesta aileleridir", "Digesta aileleridir", "Karışık; şekilde böyle eşleşme yoktur"], None, K9)
F(9, "Digesta",
  "Slayttaki şekle göre kolonun lümen içeriğinde (digesta) baskın aileler hangileridir?",
  ["Bacteroidaceae, Prevotellaceae, Rikenellaceae", "Lachnospiraceae, Ruminococcaceae, Lactobacillaceae",
   "Lactobacillaceae, Enterobacteriaceae, Prevotellaceae", "Enterobacteriaceae, Lachnospiraceae, Rikenellaceae", "Ruminococcaceae, Lactobacillaceae, Bacteroidaceae"],
  "**Şekil: Digesta — Bacteroidaceae, Prevotellaceae, Rikenellaceae.**",
  ["Lachnospiraceae-Ruminococcaceae kıvrımlar arasıdır; Lactobacillaceae ince bağırsaktadır", "İlk ikisi ince bağırsak ailesidir",
   "Karışık", "Karışık"], None, K9)
F(9, "Antimicrobiels",
  "Slayttaki şekle göre bağırsakta proksimalden distale doğru hangi ikisi artar?",
  ["Bakteri yükü ve pH", "Antimikrobiyaller ve oksijen", "Oksijen ve pH", "Bakteri yükü ve oksijen", "pH ve antimikrobiyaller"],
  "**Şekil (proksimal → distal): Bacterial load 10² → 10¹¹ cfu/g artar, pH artar; antimicrobials ve oxygen azalır.**",
  ["İkisi de azalır", "Oksijen azalır", "Oksijen azalır", "Antimikrobiyaller azalır"],
  "Tuzak: Distale gittikçe bakteri ve pH ARTAR; oksijen ve antimikrobiyal AZALIR.", K9)
F(9, "Antimicrobiels",
  "Slayttaki şekle göre bağırsakta proksimalden distale doğru hangi ikisi azalır?",
  ["Antimikrobiyaller ve oksijen", "Bakteri yükü ve pH", "Oksijen ve bakteri yükü", "pH ve antimikrobiyaller", "Bakteri yükü ve antimikrobiyaller"],
  "**Şekil (proksimal → distal): antimicrobials ve oxygen azalır; bacterial load ve pH artar.**",
  ["İkisi de artar", "Bakteri yükü artar", "pH artar", "Bakteri yükü artar"], None, K9)
F(9, T9,
  "Slayttaki şekle göre bağırsakta bakteri yükü proksimalden distale yaklaşık nasıl değişir?",
  ["10² cfu/g'den 10¹¹ cfu/g'ye çıkar", "10¹¹ cfu/g'den 10² cfu/g'ye iner", "10³ cfu/g'den 10⁴ cfu/g'ye çıkar",
   "Tüm segmentlerde 10⁸ cfu/g'de sabit kalır", "10¹⁴ cfu/g'den 10³ cfu/g'ye iner"],
  "**Şekil: Bacterial load 10² cfu/g (proksimal) → 10¹¹ cfu/g (distal).**",
  ["Ters", "Duodenum aralığına benzer; şekilde değildir", "Sabit değildir", "Ters ve yanlış değer"], None, K9)
F(9, T9,
  "Slayt başlığına göre bağırsağın uzunluğu boyunca ne değişir?",
  ["Tür ve bolluk", "Yalnızca türler, sayı sabittir", "Yalnızca sayı, türler sabittir", "Hiçbiri; flora homojendir", "Yalnızca mantarların oranı"],
  "**Bağırsağın uzunluğuna göre tür ve bolluk değişir.**",
  ["Bolluk da değişir", "Türler de değişir", "Flora homojen değildir", "Slaytta yoktur"], None, K9)
F(9, T9,
  "Slayttaki şekle göre bakteri yoğunluğunun sıralaması hangisinde doğru verilmiştir?",
  ["Mide < duodenum < kolon", "Kolon < duodenum < mide", "Duodenum < mide < kolon", "Mide < kolon < duodenum", "Kolon < mide < duodenum"],
  "**Şekil: Mide <10³, duodenum 10³–10⁴, kolon 10¹¹–10¹² CFU/ml.**",
  ["Ters", "Mide duodenumdan azdır", "Kolon en yüksektir", "Kolon en yüksektir"], None, K9)
F(9, T9,
  "Slayttaki şekilde kolon için gösterilen bakteriler arasında hangisi yoktur?",
  ["Staphylococci", "Bacteroides", "Bifidobacterium", "Clostridium", "Enterococci"],
  "**Şekil: Colon 10¹¹–10¹² CFU/ml — Bacteroides, Bifidobacterium, Clostridium, Enterococci.** Staphylococci mide ve duodenumda gösterilmiştir.",
  ["Kolonda gösterilmiştir", "Kolonda gösterilmiştir", "Kolonda gösterilmiştir", "Kolonda gösterilmiştir"], None, K9)
F(9, T9,
  "Slayttaki şekilde hem midede hem duodenumda gösterilen bakteri grupları hangileridir?",
  ["Streptococci, Staphylococci, Lactobacilli", "Bacteroides, Bifidobacterium, Clostridium", "Coliforms, Clostridium, Bacteroides",
   "Peptostreptococcus, Fusobacterium, Bacteroides", "Enterococci, Bacteroides, Bifidobacterium"],
  "**Şekil: Duodenum — Streptococci, Staphylococci, Lactobacilli; Stomach — Streptococci, Staphylococci, Lactobacilli, some fungi.**",
  ["Kolon/ileum grubudur", "İleum grubudur", "Ağız grubudur", "Kolon grubudur"], None, K9)
F(9, T9,
  "Slayttaki şekilde mide florasında bakterilere ek olarak hangisi gösterilmiştir?",
  ["Bazı mantarlar", "Virüsler", "Protozoonlar", "Helmintler", "Arkeler"],
  "**Şekil: Stomach — Streptococci, Staphylococci, Lactobacilli, some fungi.**",
  ["Şekilde yoktur", "Şekilde yoktur", "Şekilde yoktur", "Şekilde yoktur"], None, K9)
F(9, "Predorninant families in the:",
  "Slayttaki şekle göre kolonda baskın aileler arasında hangisi yoktur?",
  ["Lactobacillaceae", "Bacteroidaceae", "Prevotellaceae", "Rikenellaceae", "Ruminococcaceae"],
  "**Colon — Bacteroidaceae, Prevotellaceae, Rikenellaceae, Lachnospiraceae, Ruminococcaceae; Small intestine — Lactobacillaceae, Enterobacteriaceae.**",
  ["Kolon ailesidir", "Kolon ailesidir", "Kolon ailesidir", "Kolon ailesidir"], None, K9)

K10 = "HER DURAK KENDİ CEVABI|Floradan kalkan uyarı → **farklı cevaplar** · **Mide → proteaz + gastrik asit** · **İnce bağırsak → emilim + immünolojik etki** · **Kolon → k.hidrat sindirimi + su emilimi**"
F(10, "Ör: Midenin NF.’dan kalkan uyarıları midenin proteaz ve gastrik asit",
  "Slayta göre midenin normal florasından kalkan uyarılar hangisine yol açar?",
  ["Proteaz ve gastrik asit salgılanmasına", "Besinlerin emilimine ve immünolojik etkilere", "K.hidrat sindirimi ve suyun emilimine",
   "Safra salgısının durmasına", "Peristaltizmin tamamen durmasına"],
  "**Ör: Midenin NF.'dan kalkan uyarıları midenin proteaz ve gastrik asit salgılanmasına...**",
  ["İnce bağırsak uyarılarının etkisidir", "Kolon uyarılarının etkisidir", "Slaytta yoktur", "Slaytta yoktur"], None, K10)
F(10, "İnce bağırsaktan kalkan uyarılar besinlerin emilimi ve immünolojik",
  "Slayta göre ince bağırsaktan kalkan uyarılar neye etki eder?",
  ["Besinlerin emilimi ve immünolojik etkilere", "Proteaz ve gastrik asit salgılanmasına", "K.hidrat sindirimi ve suyun emilimine",
   "Yalnızca safra asidi sentezine", "Yalnızca vitamin sentezine"],
  "**İnce bağırsaktan kalkan uyarılar besinlerin emilimi ve immünolojik etkilere...**",
  ["Mide uyarılarının etkisidir", "Kolon uyarılarının etkisidir", "Slaytta yoktur", "Slaytta yoktur"], None, K10)
F(10, "Kolondan çıkan uyarılar k.hidrat sindirimi ve suyun emilimine",
  "Slayta göre kolondan çıkan uyarılar neye etki eder?",
  ["K.hidrat sindirimi ve suyun emilimine", "Proteaz ve gastrik asit salgılanmasına", "Besinlerin emilimi ve immünolojik etkilere",
   "Yalnızca demir emilimine", "Yalnızca safra salgısına"],
  "**Kolondan çıkan uyarılar k.hidrat sindirimi ve suyun emilimine etki eder.**",
  ["Mide uyarılarının etkisidir", "İnce bağırsak uyarılarının etkisidir", "Slaytta yoktur", "Slaytta yoktur"], None, K10)
F(10, "Organların mikrobiyotasından kalkan uyarılar; farklı cevaplara",
  "Slayta göre organların mikrobiyotasından kalkan uyarılar için hangisi doğrudur?",
  ["Farklı cevaplara yol açar", "Tüm organlarda aynı cevabı oluşturur", "Yalnızca immün cevaba yol açar",
   "Hiçbir fizyolojik cevaba yol açmaz", "Yalnızca mide düzeyinde etkilidir"],
  "**Organların mikrobiyotasından kalkan uyarılar; farklı cevaplara yol açar.**",
  ["Ters", "Emilim, salgı ve su emilimini de etkiler", "Ters", "İnce bağırsak ve kolon uyarıları da vardır"], None, K10)
F(10, "Ör: Midenin NF.’dan kalkan uyarıları midenin proteaz ve gastrik asit",
  "Organ ve mikrobiyotasından kalkan uyarının etkisi eşleştirmesinden hangisi yanlıştır?",
  ["Mide – suyun emilimi", "Mide – gastrik asit salgılanması", "İnce bağırsak – besinlerin emilimi", "İnce bağırsak – immünolojik etkiler", "Kolon – k.hidrat sindirimi"],
  "**Midenin NF.'dan kalkan uyarıları proteaz ve gastrik asit salgılanmasına, ince bağırsaktan kalkan uyarılar besinlerin emilimi ve immünolojik etkilere, kolondan çıkan uyarılar k.hidrat sindirimi ve suyun emilimine etki eder.** Su emilimi kolona aittir.",
  ["Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme", "Doğru eşleşme"], None, K10)
F(10, "Kolondan çıkan uyarılar k.hidrat sindirimi ve suyun emilimine",
  "Mikrobiyotadan kalkan uyarılarla ilgili aşağıdakilerden hangileri slayta göre doğrudur?\nI. Mide florası uyarıları proteaz salgılanmasına etki eder.\nII. Mide florası uyarıları gastrik asit salgılanmasına etki eder.\nIII. Kolon uyarıları suyun emilimine etki eder.\nIV. Kolon uyarıları immünolojik etkilerden sorumlu tek uyarıdır.",
  R4, "**Midenin NF.'dan kalkan uyarıları midenin proteaz ve gastrik asit salgılanmasına; ince bağırsaktan kalkan uyarılar besinlerin emilimi ve immünolojik etkilere; kolondan çıkan uyarılar k.hidrat sindirimi ve suyun emilimine etki eder.** IV yanlıştır.",
  ["III de doğrudur", "IV yanlıştır", "IV yanlıştır", "IV yanlıştır"], None, K10, a="B", shuf=False)

K11 = "50 FİLUMDAN 6'SI BAĞIRSAKTA|**50+ bilinen filum**, bağırsakta genelde **yalnız 6**: **Bacteroidetes*, Firmicutes*** (yıldızlı), Actinobacteria, Proteobacteria, Verrucomicrobia, Fusobacteria · İnsan genomu **23.000 gen** ↔ mikrobiyom **1.000.000+ gen** · **10–100 trilyon** organizma, **>1000 tür**, bakteri + mantar + virüs"
F(11, "Generally only 6 phyla found in gut",
  "Slayta göre bilinen bakteri filumlarından bağırsakta genellikle kaç tanesi bulunur?",
  ["6", "2", "12", "23", "50"],
  "**Over 50 known bacterial phyla; generally only 6 phyla found in gut.**",
  ["Az", "Fazla", "Fazla", "Bilinen filum sayısıdır (50'den fazla)"], None, K11)
F(11, "Over 50 known bacterial phyla",
  "Slaytta bilinen bakteri filumu sayısı için hangisi belirtilmiştir?",
  ["50'den fazla", "6'dan az", "Yaklaşık 10", "Yaklaşık 1000", "23.000"],
  "**Tree of life: Over 50 known bacterial phyla.**",
  ["Bağırsakta bulunan filum sayısı 6'dır", "Slaytta yoktur", "1000'den fazla olan tür sayısıdır", "İnsan genomundaki gen sayısıdır"], None, K11)
F(11, "Bacteroidetes* Firmicutes*",
  "Slaytta bağırsakta bulunan filumlar arasında yıldızla (*) işaretlenen iki filum hangisidir?",
  ["Bacteroidetes ve Firmicutes", "Actinobacteria ve Proteobacteria", "Verrucomicrobia ve Fusobacteria", "Firmicutes ve Proteobacteria", "Bacteroidetes ve Fusobacteria"],
  "**Generally only 6 phyla found in gut: Bacteroidetes*, Firmicutes*, Actinobacteria, Proteobacteria, Verrucomicrobia, Fusobacteria.**",
  ["Yıldızsızdır", "Yıldızsızdır", "Proteobacteria yıldızsızdır", "Fusobacteria yıldızsızdır"], None, K11)
F(11, "Generally only 6 phyla found in gut",
  "Slayttaki bağırsakta bulunan 6 filum listesinde hangisi yer almaz?",
  ["Lactobacillaceae", "Bacteroidetes", "Firmicutes", "Actinobacteria", "Fusobacteria"],
  "**Generally only 6 phyla found in gut: Bacteroidetes, Firmicutes, Actinobacteria, Proteobacteria, Verrucomicrobia, Fusobacteria.** Lactobacillaceae bir ailedir (slayt 9: ince bağırsakta baskın).",
  ["Listededir", "Listededir", "Listededir", "Listededir"], None, K11)
F(11, "1,000,000+ genes",
  "Slayta göre insan genomu ile insan mikrobiyomunun gen sayıları nasıl karşılaştırılmıştır?",
  ["Genom ~23.000 gen; mikrobiyom 1.000.000'dan fazla gen", "Genom 1.000.000'dan fazla gen; mikrobiyom ~23.000 gen",
   "Genom ve mikrobiyomun gen sayısı yaklaşık eşittir", "Genom ~23.000 gen; mikrobiyom ~50.000 gen", "Genom ~1000 gen; mikrobiyom ~23.000 gen"],
  "**Human genome: 23,000 genes; Human microbiome: 1,000,000+ genes.**",
  ["Ters", "Mikrobiyom çok daha fazladır", "Mikrobiyom 1.000.000+", "Genom 23.000"], None, K11)
F(11, "10-100 trillion organisms",
  "Slayta göre insan mikrobiyomundaki organizma sayısı ne kadardır?",
  ["10–100 trilyon", "10–100 milyon", "1–10 milyar", "Yaklaşık 23 bin", "Yaklaşık 1000"],
  "**Human microbiome: 10–100 trillion organisms, >1000 different species.**",
  ["Az", "Az", "İnsan genomunun gen sayısına yakındır", "Tür sayısıdır"], None, K11)
F(11, ">1000 different species",
  "Slayta göre insan mikrobiyomunda kaç farklı tür bulunur?",
  [">1000", "6", "Yaklaşık 50", "Yaklaşık 100", "23.000"],
  "**Human microbiome: >1000 different species.**",
  ["Bağırsakta bulunan filum sayısıdır", "Bilinen filum sayısıdır (50'den fazla)", "Slaytta yoktur", "İnsan genomundaki gen sayısıdır"], None, K11)
F(11, "Bacteria, fungi, viruses",
  "Slayta göre insan mikrobiyomunu oluşturan mikroorganizma grupları hangileridir?",
  ["Bakteri, mantar ve virüs", "Yalnızca bakteri", "Bakteri ve protozoon", "Yalnızca bakteri ve virüs", "Bakteri ve helmint"],
  "**Human microbiome: Bacteria, fungi, viruses.**",
  ["Mantar ve virüs de vardır", "Slaytta protozoon yoktur", "Mantar da vardır", "Slaytta helmint yoktur"], None, K11)
F(11, "Birçok bakteri türü mevcut fakat sadece bazıları",
  "Slayt başlığına göre birçok bakteri türü mevcut olmasına rağmen ne olmuştur?",
  ["Sadece bazıları intestinal mikrobiyotamızla uyum sağlamıştır", "Hepsi bağırsağa yerleşip kalıcı olarak uyum sağlamıştır",
   "Hiçbiri bağırsakta kalıcı olamamıştır", "Yalnızca patojen olanlar intestinal mikrobiyotaya uyum sağlamıştır", "Hepsi insan genomuna katılmıştır"],
  "**Birçok bakteri türü mevcut fakat sadece bazıları intestinal mikroyatamızla hayata uyum sağladı.**",
  ["Sadece bazıları", "Bazıları uyum sağlamıştır", "Slaytta yoktur", "Slaytta yoktur"], None, K11)

K12 = "BAĞIRSAK-BEYİN AKSI: İKİ YÖNLÜ YOL|GİS **enterik + bağırsak dışı nöronlardan zengin** → mikrobiyota **SSS ile birlikte çalışır** · **Metabolitler → enterik nöronlar → SSS** · Akım **iki taraflı** · Etki: **otonom, beyin işlevi, motor koordinasyon, duygulanım, ısı, davranış, biliş** · Simbiyoz yararı: **kompleks k.hidrat sindirimi + immün cevabın olgunlaşması**"
F(12, "GİS; bağırsak içi (enterik) ve bağırsak dışı nöron hc.lerden zengin.",
  "Bağırsak mikrobiyotasının SSS ile birlikte çalışmasının slayttaki gerekçesi hangisidir?",
  ["GİS'in enterik ve bağırsak dışı nöron hücrelerinden zengin olması", "GİS'in kan-beyin bariyerini oluşturan hücreleri içermesi",
   "Bağırsak bakterilerinin doğrudan beyne göç etmesi", "Beynin bağırsak florasını steril tutması", "GİS'in SSS ile aynı damarlardan beslenmesi"],
  "**GİS; bağırsak içi (enterik) ve bağırsak dışı nöron hc.lerden zengin. Bu nedenle bağırsak mikrobiyotası vücuttaki birçok fonksiyonu düzenlemekte ve SSS ile birlikte çalışmakta.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K12)
F(12, "Çeşitli metabolitler üreterek enterik nöronlar üzerinden SSS’deki",
  "Slayta göre bağırsak mikrobiyotası SSS'deki nöronları hangi yolla etkiler?",
  ["Metabolitler üreterek enterik nöronlar üzerinden", "Doğrudan beyin dokusuna göç ederek", "Omuriliği kolonize ederek",
   "Kan-beyin bariyerini ortadan kaldırarak", "Yalnızca ateş oluşturarak"],
  "**Çeşitli metabolitler üreterek enterik nöronlar üzerinden SSS'deki nöronları etkilemekte, konağın metabolizması ve fizyolojisini düzenlemektedir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K12)
F(12, "Çeşitli metabolitler üreterek enterik nöronlar üzerinden SSS’deki",
  "Slayta göre bağırsak mikrobiyotası ürettiği metabolitlerle konağın neyini düzenlemektedir?",
  ["Metabolizmasını ve fizyolojisini", "Yalnızca genomunu", "Yalnızca kan grubunu", "Yalnızca kemik yapısını", "Yalnızca deri rengini"],
  "**...SSS'deki nöronları etkilemekte, konağın metabolizması ve fizyolojisini düzenlemektedir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K12)
F(12, "Otonom fonksiyonları, beynin işlevini, motor koordinasyonu,",
  "Slayta göre bağırsak-beyin aksı aracılığıyla etkilenen fonksiyonlar arasında hangisi sayılmamıştır?",
  ["Kemik mineralizasyonu", "Otonom fonksiyonlar", "Motor koordinasyon", "Duygulanım", "Isı regülasyonu"],
  "**Bağırsak-beyin aksı: Otonom fonksiyonları, beynin işlevini, motor koordinasyonu, duygulanımı, ısı regülasyonunu, davranış ve bilişi etkilemektedir.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K12)
F(12, "duygulanımı, ısı regülasyonunu, davranış ve bilişi etkilemektedir.",
  "Bağırsak-beyin aksı aracılığıyla etkilenen fonksiyonlarla ilgili aşağıdakilerden hangileri slaytta sayılmıştır?\nI. Davranış\nII. Biliş\nIII. Isı regülasyonu",
  R3, "**Otonom fonksiyonları, beynin işlevini, motor koordinasyonu, duygulanımı, ısı regülasyonunu, davranış ve bilişi etkilemektedir.**",
  ["II ve III de sayılmıştır", "III de sayılmıştır", "II de sayılmıştır", "I de sayılmıştır"], None, K12, a="E", shuf=False)
F(12, "Bu iki taraflı nöral akım aynı zamanda bağırsak-beyin aksı",
  "Slaytta bağırsak ile SSS arasındaki nöral akım nasıl nitelendirilmiştir?",
  ["İki taraflı", "Yalnızca beyinden bağırsağa", "Yalnızca bağırsaktan beyne", "Yalnızca hormonal", "Yalnızca uykuda aktif"],
  "**Bu iki taraflı nöral akım aynı zamanda bağırsak-beyin aksı aracılığıyla işlev görür.**",
  ["Tek yönlü değildir", "Tek yönlü değildir", "Nöral akımdır", "Slaytta yoktur"], None, K12)
F(12, "Mikrobiyota ve konak arasındaki simbiyotik ilişkiler; kompleks",
  "Slayta göre mikrobiyota ile konak arasındaki simbiyotik ilişkilerin yararları hangileridir?",
  ["Kompleks k.hidratların sindirimi ve immün cevabın olgunlaşması", "Proteaz salgısının ve gastrik asidin tamamen durması",
   "Konak genomunun değişmesi ve yeni genlerin kazanılması", "Kan-beyin bariyerinin ortadan kalkması ve ateş", "Bağırsak geçirgenliğinin artması ve translokasyon"],
  "**Mikrobiyota ve konak arasındaki simbiyotik ilişkiler; kompleks k.hidratların sindirimi ve immün cevabın olgunlaşması gibi yararlara da sahip.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Geçirgen bağırsak tablosudur, yarar değildir"], None, K12)
F(12, "Bu iki taraflı nöral akım aynı zamanda bağırsak-beyin aksı",
  "Bağırsak florası bozulan bir hastada duygudurum ve davranış değişiklikleri gözleniyor. Slayta göre bu ilişki en iyi hangi kavramla açıklanır?",
  ["Bağırsak-beyin aksı", "Enterohepatik dolaşım", "Portal ven sistemi", "Lenfatik drenaj", "Retiküloendotelyal sistem"],
  "**Bu iki taraflı nöral akım aynı zamanda bağırsak-beyin aksı aracılığıyla işlev görür: ... duygulanımı, ... davranış ve bilişi etkilemektedir.**",
  ["Slaytta bu ilişkiyle anılmaz", "Slaytta bu ilişkiyle anılmaz", "Slaytta bu ilişkiyle anılmaz", "Slaytta bu ilişkiyle anılmaz"], None, K12)
F(12, "Bağırsak Mikrobiyotasının Önemi",
  "Bağırsak mikrobiyotası ve sinir sistemi ilişkisiyle ilgili hangisi slayta göre yanlıştır?",
  ["Mikrobiyota SSS'den bağımsız çalışır", "GİS enterik nöron hücrelerinden zengindir", "Mikrobiyota metabolitlerle SSS nöronlarını etkiler",
   "Nöral akım iki taraflıdır", "Bağırsak-beyin aksı motor koordinasyonu etkiler"],
  "**...bağırsak mikrobiyotası vücuttaki birçok fonksiyonu düzenlemekte ve SSS ile birlikte çalışmakta.**",
  ["Doğrudur", "Doğrudur", "Doğrudur", "Doğrudur"], None, K12)
