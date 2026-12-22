# slayt 37-53: kaynak, çıkış, taşınma, giriş, duyarlı konak
K37 = "REZERVUAR = EV, KAYNAK = KAPI|**Rezervuar**: patojenin **yaşadığı ve çoğaldığı doğal ortam** (kolera taşıyan **insan**; V. cholerae yalnız insanda hastalık yapar). **Kaynak (taşıyıcı)**: konağın etkeni **aldığı** kişi/obje (**Salmonella'lı tavuk, bitli tarak, kolera bulaşmış su/gıda**)."
F(37, "•Patojen bir mikroorganizmanın içinde yaşadığı ve çoğaldığı",
  "Patojen bir mikroorganizmanın içinde yaşadığı ve çoğaldığı doğal ortama ne ad verilir?",
  ["Rezervuar", "Kaynak (taşıyıcı)", "Vektör", "Giriş kapısı", "Fomit"],
  "**Rezervuar (Kaynak): Patojen bir mikroorganizmanın içinde yaşadığı ve çoğaldığı DOĞAL ORTAM. İnsan, hayvan, bitki, su, yiyecek, toprak, eşya, …**",
  ["Kaynak konağın etkeni aldığı kişi/objedir", "Vektör taşıyıcı canlıdır",
   "Giriş kapısı mo.nın vücuda girdiği yerdir", "Fomit cansız vektör olan araç-gereçtir"], None, K37)
F(37, "•Konağın enfeksiyon etkenini aldığı kişi / obje.",
  "Konağın enfeksiyon etkenini aldığı kişi ya da objeye ne ad verilir?",
  ["Kaynak (taşıyıcı)", "Rezervuar", "Duyarlı konak", "Son konak", "Ara konak"],
  "**Kaynak (Taşıyıcı): Konağın enfeksiyon etkenini aldığı kişi / obje.**",
  ["Rezervuar etkenin yaşayıp çoğaldığı doğal ortamdır", "Duyarlı konak etkeni barındıran ve çoğaltan canlıdır",
   "Son konak erişkin parazitin bulunduğu konaktır", "Ara konak olgunlaşmamış parazitin bulunduğu konaktır"],
  "Tuzak: Rezervuar (yaşayıp ÇOĞALDIĞI yer) ile kaynağı (etkenin ALINDIĞI yer) karıştırmak.", K37)
F(37, "Ör: Kolera mikrobu taşıyan insan, rezervuardır (kolera hastalığı etkeni",
  "Slaytta kolera mikrobu taşıyan insanın rezervuar olarak verilmesinin gerekçesi hangisidir?",
  ["Vibrio cholerae'nin sadece insanda hastalık yapması", "Kolera mikrobunun suda çoğalamaması",
   "Kolera mikrobunun vektörle taşınması", "Kolera mikrobunun toprakta bulunması", "Kolera mikrobunun hayvanlarda da hastalık yapması"],
  "**Ör: Kolera mikrobu taşıyan insan, rezervuardır (kolera hastalığı etkeni Vibrio cholerae bakterisi sadece insanda hastalık yapar).**",
  ["Slaytta böyle bir gerekçe yoktur", "Vektör slaytta kolera için verilmemiştir", "Toprak gerekçe olarak verilmemiştir", "Sadece insanda hastalık yapar"], None, K37)
F(37, "Salmonella ile kontamine (m.organizma bulaşmış) tavuk,",
  "Salmonella ile kontamine tavuk slaytta hangi kavrama örnek verilmiştir?",
  ["Kaynak", "Rezervuar", "Vektör", "Portör", "Son konak"],
  "**Kaynak (Taşıyıcı) ... Ör: Salmonella ile kontamine (m.organizma bulaşmış) tavuk, bitli tarak, kolera mikrobu ile bulaşmış su veya gıda kaynaktır.**",
  ["Slaytta rezervuar örneği kolera taşıyan insandır", "Vektör örneği sivrisinektir",
   "Portör belirti göstermeyen taşıyıcı kişi/hayvandır", "Son konak parazitlerle ilgilidir"], None, K37)
F(37, "Bitli tarak Kolera mikrobu ile bulaşmış su veya gıda kaynaktır.",
  "Aşağıdakilerden hangisi slaytta 'kaynak' örneği olarak verilmemiştir?",
  ["Kolera mikrobu taşıyan insan", "Salmonella ile kontamine tavuk", "Bitli tarak", "Kolera mikrobu ile bulaşmış su", "Kolera mikrobu ile bulaşmış gıda"],
  "**Kolera mikrobu taşıyan insan, rezervuardır ... Salmonella ile kontamine tavuk, bitli tarak, kolera mikrobu ile bulaşmış su veya gıda kaynaktır.**",
  ["Kaynak örneğidir", "Kaynak örneğidir", "Kaynak örneğidir", "Kaynak örneğidir"],
  "Tuzak: Aynı mikrop (kolera) hem rezervuar hem kaynak örneğinde geçer; insan = rezervuar, su/gıda = kaynak.", K37)
F(37, "2. Enfeksiyon Kaynağı:",
  "Rezervuar ve kaynak ile ilgili;\nI. Rezervuar, patojenin yaşadığı ve çoğaldığı doğal ortamdır.\nII. Kaynak, konağın etkeni aldığı kişi ya da objedir.\nIII. Bitli tarak bir rezervuar örneğidir.\nifadelerinden hangileri doğrudur?",
  ["Yalnız I", "Yalnız II", "I ve II", "I ve III", "II ve III"],
  "**Rezervuar: patojenin yaşadığı ve çoğaldığı DOĞAL ORTAM. Kaynak (Taşıyıcı): Konağın enfeksiyon etkenini aldığı kişi / obje. Bitli tarak ... kaynaktır.** III yanlıştır.",
  ["II de doğrudur", "I de doğrudur", "III yanlıştır: bitli tarak kaynak örneğidir", "III yanlıştır"], None, K37, a="C", shuf=False)

K38 = "PORTÖR'ÜN 3 ZAMANI: ÖNCE – SONRA – HİÇ|**Kuluçka** (hastalıktan **önce**) · **Nekahat** = **iyileşme** (hastalıktan **sonra**) · **Sağlam** (**hiç** hastalanmadan). Rezervuar 4'lü: **eşya/yiyecek – su/hava/toprak/kanalizasyon – hasta insan/hayvan – portör**."
F(38, "Portör: Hastalık belirtisi olmaksızın etken mikroorganizmayı",
  "Slayta göre portörlük kaç çeşittir?",
  ["Üç", "İki", "Dört", "Beş", "Altı"],
  "**Portör: Hastalık belirtisi olmaksızın etken mikroorganizmayı vücudunda taşıyıp etrafa bulaştıran kişi / hayvan. Üç çeşittir: Kuluçka dönemi, Nekahat (iyileşme) dönemi, Sağlam portörlük.**",
  ["Üç çeşit sayılmıştır", "Üç çeşit sayılmıştır", "Üç çeşit sayılmıştır", "Üç çeşit sayılmıştır"], None, K38)
F(38, "• Nekahat (iyileşme) dönemi portörlüğü",
  "Slaytta 'nekahat' teriminin karşılığı olarak hangisi verilmiştir?",
  ["İyileşme", "Kuluçka", "Bulaşma", "Taşıyıcılık", "Hastalık"],
  "**Nekahat (iyileşme) dönemi portörlüğü.**",
  ["Kuluçka ayrı bir portörlük çeşididir", "Bulaşma taşınma halkasıdır", "Taşıyıcılık portörün kendisidir", "Nekahat hastalık sonrasıdır"],
  "Tuzak: Nekahat (iyileşme) ile kuluçkayı karıştırmak.", K38)
F(38, "• Sağlam portörlük",
  "Aşağıdakilerden hangisi slaytta sayılan portörlük çeşitlerinden biri değildir?",
  ["Vektör portörlüğü", "Kuluçka dönemi portörlüğü", "Nekahat dönemi portörlüğü", "Sağlam portörlük", "Hepsi sayılmıştır"],
  "**Portör ... Üç çeşittir: Kuluçka dönemi portörlüğü, Nekahat (iyileşme) dönemi portörlüğü, Sağlam portörlük.**",
  ["Sayılmıştır", "Sayılmıştır", "Vektör portörlüğü sayılmamıştır", "Sayılmıştır"], None, K38, shuf=False)
F(38, "Rezervuar neler olabilir?",
  "Slayta göre aşağıdakilerden hangisi rezervuar olabilecekler arasında sayılmamıştır?",
  ["Antiserum", "Etkenle bulaşmış eşya", "Kanalizasyon", "Hasta insan / hayvan", "Portör"],
  "**Rezervuar neler olabilir? Etkenle bulaşmış olan eşya, yiyecek, içecek vb.; Su, hava, toprak, kanalizasyon, vb.; Hasta insan / hayvan; Portör.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K38)
F(38, "vücudunda taşıyıp etrafa bulaştıran kişi / hayvan. Üç çeşittir:",
  "Hastalık belirtisi olmaksızın etken mikroorganizmayı vücudunda taşıyıp etrafa bulaştıran kişiye ne ad verilir?",
  ["Portör", "Vektör", "Rezervuar", "Duyarlı konak", "Kaynak"],
  "**Portör: Hastalık belirtisi olmaksızın etken mikroorganizmayı vücudunda taşıyıp etrafa bulaştıran kişi / hayvan.**",
  ["Vektör genellikle artropottur", "Rezervuar doğal yaşam ortamıdır", "Duyarlı konak etkeni barındırır ama tanım belirti yokluğunu vurgulamaz", "Kaynak etkenin alındığı kişi/objedir"], None, K38)
F(38, "• Kuluçka dönemi portörlüğü",
  "Portörlük ile ilgili;\nI. Kuluçka dönemi portörlüğü\nII. Nekahat (iyileşme) dönemi portörlüğü\nIII. Sağlam portörlük\nIV. Vektör portörlüğü\nhangileri slaytta sayılan çeşitlerdir?",
  ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"],
  "**Üç çeşittir: Kuluçka dönemi portörlüğü, Nekahat (iyileşme) dönemi portörlüğü, Sağlam portörlük.** IV yoktur.",
  ["III de vardır", "IV yoktur", "IV yoktur; II vardır", "IV yoktur"], None, K38, a="B", shuf=False)

K39 = "REZERVUAR LİSTESİ: 'TOZ-SU-GIDA-EŞYA + İNSAN + EV/VAHŞİ HAYVAN'|Toprak, toz, kontamine **su, gıda, eşya**, enfekte **insan**, **evcil** ve **vahşi** hayvanlar."
F(39, "Toprak, toz, kontamine su, kontamine gıda, kontamine eşya,",
  "Slaytta sayılan enfeksiyon rezervuarları arasında hangisi yoktur?",
  ["Aşı", "Toz", "Kontamine eşya", "Evcil hayvanlar", "Vahşi hayvanlar"],
  "**Enfeksiyon rezervuarları: Toprak, toz, kontamine su, kontamine gıda, kontamine eşya, enfekte insanlar, evcil hayvanlar, vahşi hayvanlar, … sayılabilir.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K39)
F(39, "enfekte insanlar, evcil hayvanlar, vahşi hayvanlar, … sayılabilir.",
  "Enfeksiyon rezervuarları ile ilgili;\nI. Enfekte insanlar rezervuar olabilir.\nII. Evcil ve vahşi hayvanlar rezervuar olabilir.\nIII. Toprak ve toz rezervuar olabilir.\nifadelerinden hangileri slayta göre doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Toprak, toz, kontamine su, kontamine gıda, kontamine eşya, enfekte insanlar, evcil hayvanlar, vahşi hayvanlar ... sayılabilir.**",
  ["II ve III de doğrudur", "III de doğrudur", "II de doğrudur", "I de doğrudur"], None, K39, a="E", shuf=False)

K40 = "HAVA = ZOR, SU = PATLAMA, KUŞ = UÇAR|**Hava** ile bulaşanın **kontrolü zor** · **Su** ile salgın **birden başlar**, çok kişiye yayılır = **patlayıcı salgın** · **Ev hayvanı daha SIK** bulaştırır, **vahşi hayvan daha ZOR** kontrol · **Kuş** rezervuarsa **yayılma kolay**."
F(40, "Hava ile bulaşan hastalıkların kontrolü zordur.",
  "Slayta göre kontrolü zor olan hastalıklar hangi yolla bulaşanlardır?",
  ["Hava", "Su", "Süt", "Dışkı", "Cinsel temas"],
  "**Hava ile bulaşan hastalıkların kontrolü zordur.**",
  ["Su ile bulaşanlarda patlayıcı salgın görülür", "Slaytta süt için kontrol zorluğu belirtilmez",
   "Sindirim yolu (dışkı) kontrolü kolay olarak verilmiştir", "Slaytta bu yol için kontrol zorluğu belirtilmez"], None, K40)
F(40, "Sularla bulaşan hastalıklarda salgınlar birdenbire başlar ve çok",
  "Birdenbire başlayan ve çok sayıda kişi arasında yayılan 'patlayıcı salgın' slayta göre hangi bulaşma ile ilişkilidir?",
  ["Su ile bulaşma", "Hava ile bulaşma", "Vahşi hayvanlarla bulaşma", "Kuşlarla bulaşma", "Cinsel temasla bulaşma"],
  "**Sularla bulaşan hastalıklarda salgınlar birdenbire başlar ve çok sayıda kişi arasında yayılır (patlayıcı salgın).**",
  ["Havada kontrol zordur ama patlayıcı salgın su ile ilişkilendirilmiştir", "Vahşi hayvanlardan bulaşanların kontrolü zordur",
   "Kuşlarda yayılma kolaydır", "Ürogenital yolda böyle bilgi yoktur"], None, K40)
F(40, "Ev hayvanları vahşi hayvanlara kıyasla daha sık patojen",
  "Ev hayvanları ve vahşi hayvanlar karşılaştırıldığında slayta göre hangisi doğrudur?",
  ["Ev hayvanları daha sık bulaştırır; vahşi hayvanlardan bulaşanlar daha zor kontrol edilir",
   "Vahşi hayvanlar daha sık bulaştırır; ev hayvanlarından bulaşanlar daha zor kontrol edilir",
   "İkisi de eşit sıklıkta bulaştırır ve kontrolü kolaydır",
   "Ev hayvanları hiç patojen bulaştırmaz",
   "Vahşi hayvanlardan bulaşanların kontrolü daha kolaydır"],
  "**Ev hayvanları vahşi hayvanlara kıyasla daha sık patojen bulaştırabilir. Ancak vahşi hy.dan bulaşan enf. hast.ları daha zor kontrole alınır.**",
  ["Ters verilmiştir", "Slaytta fark belirtilmiştir", "Ev hayvanları daha sık bulaştırır", "Vahşi hayvanlardan bulaşanlar daha zor kontrol edilir"],
  "Tuzak: 'Sık' ile 'zor kontrol' özelliklerini aynı gruba vermek.", K40)
F(40, "Rezervuar kuş ise yayılma kolay olur.",
  "Slayta göre rezervuar hangi canlı olduğunda yayılma kolay olur?",
  ["Kuş", "Köpek", "Sığır", "Domuz", "İnsan"],
  "**Rezervuar kuş ise yayılma kolay olur.**",
  ["Slaytta bu bağlamda köpek geçmez", "Slaytta bu bağlamda sığır geçmez", "Slaytta bu bağlamda domuz geçmez", "Slaytta bu bağlamda insan geçmez"], None, K40)
F(40, "Epidemiyoloji= Toplumdaki hastalık, salgın, kaza ve sağlıkla ilgili durumların",
  "Toplumdaki hastalık, salgın, kaza ve sağlıkla ilgili durumların dağılımını, görülme sıklıklarını ve bunları etkileyen faktörleri inceleyen tıp bilim dalı hangisidir?",
  ["Epidemiyoloji", "Mikoloji", "Mikrobiyoloji", "İmmünoloji", "Parazitoloji"],
  "**Epidemiyoloji = Toplumdaki hastalık, salgın, kaza ve sağlıkla ilgili durumların dağılımını, görülme sıklıklarını ve bunları etkileyen faktörleri inceleyen tıp bilim dalı.**",
  ["Mikoloji mantarları inceler", "Tanım epidemiyolojiye aittir", "Tanım epidemiyolojiye aittir", "Tanım epidemiyolojiye aittir"], None, K40)
F(40, "Enfeksiyon kaynağının cinsi ve özelliği epidemiyolojik yönden",
  "Enfeksiyon kaynağı ile ilgili;\nI. Kaynağın cinsi ve özelliği epidemiyolojik yönden önemlidir.\nII. Hava ile bulaşan hastalıkların kontrolü kolaydır.\nIII. Sularla bulaşan hastalıklarda salgınlar birdenbire başlar.\nifadelerinden hangileri doğrudur?",
  ["Yalnız I", "Yalnız III", "I ve II", "I ve III", "II ve III"],
  "**Enfeksiyon kaynağının cinsi ve özelliği epidemiyolojik yönden önemlidir. Hava ile bulaşan hastalıkların kontrolü zordur. Sularla bulaşan hastalıklarda salgınlar birdenbire başlar.** II yanlıştır.",
  ["III de doğrudur", "I de doğrudur", "II yanlıştır (kontrol zordur)", "II yanlıştır"], None, K40, a="D", shuf=False)

K41 = "ÇIKIŞ KAPISI = 'SOLUNUM-BOŞALTIM-SİNDİRİM-YARALI DERİ'|Mo. **vücut salgıları** ile çıkar: **balgam, tükürük, dışkı, idrar, kan, kusmuk**. Deri yalnız **bütünlüğü bozulmuşsa** çıkış kapısıdır."
F(41, "•Solunum sistemi, boşaltım sistemi, sindirim sistemi ve derinin",
  "Slayta göre deri hangi durumda kaynaktan çıkış kapısı olarak sayılmıştır?",
  ["Bütünlüğünün bozulduğu yerlerde", "Sağlam olduğu her durumda", "Yalnız saç köklerinin bulunduğu yerlerde", "Yalnız yoğun terleme sırasında", "Hiçbir durumda çıkış kapısı olmaz"],
  "**3. Kaynaktan çıkış (çıkış kapısı): Solunum sistemi, boşaltım sistemi, sindirim sistemi ve derinin bütünlüğünün bozulduğu yerler.**",
  ["Slayt bütünlüğün bozulmasını şart koşar", "Saç kökü Demodex ile ilgilidir", "Slaytta ter geçmez", "Bütünlüğü bozulmuşsa çıkış kapısıdır"], None, K41)
F(41, "•Mikroorganizma balgam, tükürük, dışkı, idrar, kan, kusmuk gibi",
  "Slayta göre mikroorganizmanın vücut dışına çıktığı salgılar arasında hangisi sayılmamıştır?",
  ["Gözyaşı", "Balgam", "Tükürük", "İdrar", "Kusmuk"],
  "**Mikroorganizma balgam, tükürük, dışkı, idrar, kan, kusmuk gibi vücut salgıları ile vücut dışına çıkar.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K41)
F(41, "3. Kaynaktan çıkış (çıkış kapısı):",
  "Enfeksiyon zincirinde kaynaktan çıkış halkasının parantez içindeki karşılığı hangisidir?",
  ["Çıkış kapısı", "Giriş kapısı", "Rezervuar", "Taşınma", "Duyarlılık"],
  "**3. Kaynaktan çıkış (çıkış kapısı).**",
  ["Giriş kapısı 5. halkadır", "Rezervuar 2. halkadır", "Taşınma 4. halkadır", "Duyarlılık son halkadır"], None, K41)
F(41, "vücut salgıları ile vücut dışına çıkar.",
  "Kaynaktan çıkış ile ilgili;\nI. Solunum, boşaltım ve sindirim sistemleri çıkış kapısıdır.\nII. Mikroorganizma kan ve kusmuk ile de dışarı çıkabilir.\nIII. Sağlam deri çıkış kapısıdır.\nifadelerinden hangileri doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Solunum sistemi, boşaltım sistemi, sindirim sistemi ve derinin bütünlüğünün bozulduğu yerler. Mikroorganizma balgam, tükürük, dışkı, idrar, kan, kusmuk gibi vücut salgıları ile vücut dışına çıkar.** III yanlıştır.",
  ["II de doğrudur", "III yanlıştır (bütünlüğü bozulmuş deri)", "III yanlıştır; II doğrudur", "III yanlıştır"], None, K41, a="B", shuf=False)

K42 = "ÇIKIŞ YOLLARI: SOLUNUM ZOR – SİNDİRİM KOLAY|**Solunum**: koruyucu hekimlikte **en önemli**, **kontrolü zor** (influenza, kızamık) · **Sindirim**: dışkı, **kontrolü kolay** (tifo, kolera, Hep A) · **Ürogenital**: cinsel temas (sifiliz, gonore) · **Diğer**: kan, plasenta, kulak/sinüs akıntısı, yara, vektör (**Hep B**)."
F(42, "Solunum yolu: Koruyucu hekimlik açısından en önemli yol.",
  "Slayta göre koruyucu hekimlik açısından en önemli çıkış yolu hangisidir ve neden?",
  ["Solunum yolu – kontrolü zor", "Sindirim yolu – kontrolü zor", "Ürogenital yol – kontrolü kolay",
   "Solunum yolu – kontrolü kolay", "Sindirim yolu – kontrolü kolay"],
  "**Solunum yolu: Koruyucu hekimlik açısından en önemli yol. Çünkü kontrolü zor.**",
  ["Sindirim yolunun kontrolü kolaydır", "Ürogenital yol en önemli yol olarak verilmemiştir",
   "Solunum yolunun kontrolü zordur", "Sindirim yolu en önemli yol değildir"],
  "Tuzak: Solunum (zor) ve sindirim (kolay) kontrolünü ters çevirmek.", K42)
F(42, "Sindirim yolu: Genelde dışkı ile çıkarılır. Kontrolü kolay.",
  "Slayta göre sindirim yolu ile çıkan etkenlerin özelliği hangisidir?",
  ["Genelde dışkı ile çıkarılır, kontrolü kolaydır", "Genelde balgamla çıkar, kontrolü zordur",
   "Cinsel temasla bulaşır", "Yalnız kan yoluyla çıkar", "Koruyucu hekimlik açısından en önemli yoldur"],
  "**Sindirim yolu: Genelde dışkı ile çıkarılır. Kontrolü kolay. Ör: Tifo, kolera, Hepatit A.**",
  ["Bu solunum yoluna benzer", "Cinsel temas ürogenital yoldur", "Kan diğer yollar arasındadır", "En önemli yol solunum yoludur"], None, K42)
F(42, "Ör: Tifo, kolera, Hepatit A, …",
  "Aşağıdakilerden hangisi slaytta sindirim yolu ile çıkan etkenlere örnek verilmiştir?",
  ["Hepatit A", "Influenza", "Kızamık", "Gonore", "Hepatit B"],
  "**Sindirim yolu ... Ör: Tifo, kolera, Hepatit A.**",
  ["Solunum yolu örneğidir", "Solunum yolu örneğidir", "Ürogenital yol örneğidir", "Diğer yollar (kan vb.) örneğidir"],
  "Tuzak: Hepatit A (sindirim) ile Hepatit B'yi (kan/diğer) karıştırmak.", K42)
F(42, "Ürogenital yol: Cinsel temasla bulaşır.",
  "Slayta göre ürogenital yol ile bulaşan hastalıklara örnek hangisidir?",
  ["Gonore", "Tifo", "Kolera", "Influenza", "Hepatit A"],
  "**Ürogenital yol: Cinsel temasla bulaşır. Ör: Sifiliz, gonore.**",
  ["Sindirim yolu örneğidir", "Sindirim yolu örneğidir", "Solunum yolu örneğidir", "Sindirim yolu örneğidir"], None, K42)
F(42, "Diğer yollar: Kan, plasenta, kulak ve sinüs akıntıları, yara,",
  "Slaytta 'diğer yollar' başlığı altında sayılanlar arasında hangisi yoktur?",
  ["Dışkı", "Kan", "Plasenta", "Kulak ve sinüs akıntıları", "Vektör"],
  "**Diğer yollar: Kan, plasenta, kulak ve sinüs akıntıları, yara, vektör. Ör: Hepatit B.** Dışkı sindirim yolundadır.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K42)
F(42, "Ör: Influenza, kızamık, ...",
  "Çıkış yolu ve örnek eşleştirmelerinden hangisi yanlıştır?",
  ["Kızamık – sindirim yolu", "Influenza – solunum yolu", "Tifo – sindirim yolu", "Sifiliz – ürogenital yol", "Hepatit B – diğer yollar"],
  "**Solunum yolu Ör: Influenza, kızamık. Sindirim yolu Ör: Tifo, kolera, Hepatit A. Ürogenital Ör: Sifiliz, gonore. Diğer yollar Ör: Hepatit B.**",
  ["Doğru eşleştirme", "Doğru eşleştirme", "Doğru eşleştirme", "Doğru eşleştirme"], None, K42)

K43 = "PİKNİK RESMİ: 9 OK|Hayvan **ısırması ve dışkı** · dolaylı **artropod vektör** · **hava yoluyla solunumsal damlacık** · **mukozadan mukozaya temas** · **su kaynağı** · **fekal kontaminasyon** · **sinekler** · **parenteral enjeksiyon** · **toz**."
F(43, "Hastalıkların bulaşma şekilleri",
  "Slayttaki 'Hastalıkların bulaşma şekilleri' şeklinde gösterilmeyen bulaşma şekli hangisidir?",
  ["Plasenta yoluyla geçiş", "Parenteral enjeksiyonlar", "Hava yoluyla solunumsal damlacıklar", "Mukozadan mukozaya temas", "Dolaylı artropod vektör"],
  "**Şekilde: hayvan ısırmaları ve dışkı, dolaylı artropod vektör, hava yoluyla solunumsal damlacıklar, mukozadan mukozaya temas, su kaynağı, fekal kontaminasyon, sinekler, parenteral enjeksiyonlar, toz.** Plasenta şekilde yoktur.",
  ["Şekilde vardır", "Şekilde vardır", "Şekilde vardır", "Şekilde vardır"], None, K43)
F(43, "Hastalıkların bulaşma şekilleri",
  "Slayttaki 'Hastalıkların bulaşma şekilleri' şeklinde hayvanlardan insana bulaşma hangi yolla gösterilmiştir?",
  ["Hayvan ısırmaları ve dışkı", "Mukozadan mukozaya temas", "Parenteral enjeksiyonlar", "Fekal kontaminasyonlu su", "Solunumsal damlacıklar"],
  "**Şekilde köpekten gelen ok 'Hayvan ısırmaları ve dışkı' olarak gösterilmiştir.**",
  ["İki insan arasında gösterilmiştir", "Enjektörle gösterilmiştir", "Su kaynağına giden ok olarak gösterilmiştir", "İnsanlar arasında gösterilmiştir"], None, K43)
F(43, "Hastalıkların bulaşma şekilleri",
  "Slayttaki 'Hastalıkların bulaşma şekilleri' şeklinde iki insan arasında doğrudan gösterilen bulaşma yolları hangileridir?",
  ["Hava yoluyla solunumsal damlacıklar ve mukozadan mukozaya temas", "Parenteral enjeksiyonlar ve havadaki toz",
   "Sinekler, fekal kontaminasyon ve su kaynağı", "Hayvan ısırmaları ile hayvan dışkısı", "Dolaylı artropod vektör ve yerdeki toz"],
  "**Şekilde iki insan arasında 'Hava yoluyla solunumsal damlacıklar' ve 'Mukozadan mukozaya temas' okları vardır.**",
  ["Enjeksiyon ve toz dışarıdan gelir", "Sinek ve su dolaylı yollardır", "Hayvandan gelir", "Vektör ve toz dolaylı yollardır"], None, K43)

K44 = "TAŞIYICI 6'LI: 'REZ-SU-BESİN-EŞYA-VEKTÖR-PORTÖR'|4. halka = **taşıyıcı ile geçiş** (yayılma yolları). Mo. **doğrudan** ya da **taşıyıcılarla** taşınır. Cansız nesne örnekleri: **tarak, makas, giysi, havlu**."
F(44, "4. Taşıyıcı ile geçiş (yayılma yolları):",
  "Enfeksiyon zincirinin 4. halkası slaytta hangi adla verilmiştir?",
  ["Taşıyıcı ile geçiş (yayılma yolları)", "Kaynaktan çıkış (çıkış kapısı)", "Giriş kapısı",
   "Duyarlı konak", "Tropizmin olduğu organa varış"],
  "**4. Taşıyıcı ile geçiş (yayılma yolları).**",
  ["3. halkadır", "5. halkadır", "7. maddedir", "6. maddedir"], None, K44)
F(44, "Kontamine cansız nesneler (tarak, makas, giysi, havlu, …)",
  "Slaytta kontamine cansız nesnelere örnek olarak verilmeyen hangisidir?",
  ["Sivrisinek", "Tarak", "Makas", "Giysi", "Havlu"],
  "**Kontamine cansız nesneler (tarak, makas, giysi, havlu, …).** Sivrisinek canlı bir vektördür.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K44)
F(44, "•Taşıyıcı (Kaynak) neler olabilir?",
  "Slayta göre taşıyıcı (kaynak) olabilecekler arasında hangisi yoktur?",
  ["Salgısal IgA", "Rezervuarın kendisi", "Kontamine su", "Vektör", "Portör"],
  "**Taşıyıcı (Kaynak) neler olabilir? Rezervuarın kendisi, kontamine su, kontamine besinler, kontamine cansız nesneler, vektör, portör olabilir.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K44)
F(44, "•Mo.lar ya doğrudan / çeşitli taşıyıcılarla bir yerden başka bir yere",
  "Slayta göre mikroorganizmalar bir yerden başka bir yere nasıl taşınır?",
  ["Ya doğrudan ya da çeşitli taşıyıcılarla", "Yalnız artropot vektörlerle", "Yalnız sağlam portörlerle",
   "Yalnız kontamine su ve besinle", "Yalnız hava yoluyla damlacıkla"],
  "**Mo.lar ya doğrudan / çeşitli taşıyıcılarla bir yerden başka bir yere taşınır.**",
  ["Vektör taşıyıcılardan yalnız biridir", "Portör taşıyıcılardan yalnız biridir",
   "Su taşıyıcılardan yalnız biridir", "Slaytta 'yalnız' sınırlaması yoktur"], None, K44)

K45 = "DİREKT = YÜZ YÜZE, İNDİREKT = ARACI|**Direkt**: hasta ile **doğrudan temas / aynı oda**; ÜSYE'de **Flügge damlacıkları** (tükürük). **İndirekt**: **cansız** veya **canlı** → canlı da **mekanik / biyolojik**."
F(45, "ÜSYE’larında fhlügge damlacıkları denen tükürük",
  "Üst solunum yolu enfeksiyonlarında virüsün içinde bulunduğu tükürük damlacıklarına ne ad verilir?",
  ["Flügge damlacıkları", "Fomitler", "Aerosol tozları", "Bakteriyosinler", "Kontaminantlar"],
  "**ÜSYE'larında Flügge damlacıkları denen tükürük damlacıkların içinde bulunan virüsün solunması.**",
  ["Fomitler cansız vektör olan araç-gereçlerdir", "Slaytta bu adla geçmez", "Bakteriyosin interferens maddesidir", "Kontaminant ortamdan bulaşan mo.dur"], None, K45)
F(45, "Hasta kişi ile doğrudan temas / aynı odada bulunma",
  "Hasta kişi ile doğrudan temas ya da aynı odada bulunma ile oluşan bulaşma hangisidir?",
  ["Direkt bulaşma", "İndirekt-cansız bulaşma", "İndirekt-canlı-mekanik bulaşma", "İndirekt-canlı-biyolojik bulaşma", "Vektörle bulaşma"],
  "**Direkt bulaşma: Hasta kişi ile doğrudan temas / aynı odada bulunma; ÜSYE'larında Flügge damlacıkları ... virüsün solunması.**",
  ["Cansız aracı gerekir", "Canlı aracı mekanik taşır", "Vektör indirekt-canlı bulaşmadır", "Etken aracı canlıda evrim geçirir"], None, K45)
F(45, "Biyolojik",
  "Slayttaki sınıflamaya göre indirekt-canlı bulaşma hangi iki alt tipe ayrılır?",
  ["Mekanik ve biyolojik", "Cansız ve canlı", "Direkt ve indirekt", "Lokal ve genel", "Ekzojen ve endojen"],
  "**İndirekt bulaşma: Cansız; Canlı → Mekanik, Biyolojik.**",
  ["Bulaşmanın iki ana tipidir", "İndirekt bulaşmanın iki ana koludur", "Enfeksiyonun yayılım tipidir", "Enfeksiyonun kaynağına göre tiplerdir"], None, K45)
F(45, "İndirekt bulaşma:",
  "Bulaşma şekilleri ile ilgili;\nI. Flügge damlacıklarının solunması direkt bulaşmadır.\nII. İndirekt bulaşma cansız ve canlı olarak ikiye ayrılır.\nIII. İndirekt-canlı bulaşma mekanik ve biyolojik olabilir.\nifadelerinden hangileri doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Direkt bulaşma: ... Flügge damlacıkları ... İndirekt bulaşma: Cansız, Canlı (Mekanik, Biyolojik).**",
  ["II ve III de doğrudur", "III de doğrudur", "II de doğrudur", "I de doğrudur"], None, K45, a="E", shuf=False)
F(45, "Direkt bulaşma:",
  "Aşağıdakilerden hangisi slayta göre direkt bulaşmaya örnektir?",
  ["Hasta kişi ile aynı odada bulunma", "Kontamine su içme", "Karasineğin gıdaya mo. taşıması",
   "Sivrisinekle sıtma bulaşı", "Kontamine havlu kullanma"],
  "**Direkt bulaşma: Hasta kişi ile doğrudan temas / aynı odada bulunma.**",
  ["İndirekt-cansız bulaşmadır", "İndirekt-canlı-mekanik bulaşmadır", "İndirekt-canlı-biyolojik bulaşmadır", "İndirekt-cansız bulaşmadır (eşya)"], None, K45)

K46 = "TABLO KODU: ÇIKIŞ YOLU → HASTALIK|**Tükürük** → herpes uçuğu, **enfeksiyöz mononükleoz**, strep boğazı · **Deriden deriye** → **impetigo**, egzama, çıban, siğil, sifiliz · **Kan** → **Hep B**, CMV, sıtma, AIDS · **Hayvan ısırması** → **kuduz** · **Hayvan ölüsü** → **tularemi, şarbon**."
F(46, "Sık görülen enfeksiyon hastalıklarının canlı bulaş yolları",
  "Slayttaki tabloya göre doğrudan tükürük taşınması ile bulaşan hastalıklardan biri hangisidir?",
  ["Enfeksiyöz mononükleoz", "Hepatit B", "Kuduz", "Tularemi", "Gonore"],
  "**Tablo – Tükürük: Doğrudan tükürük taşınması → Herpes uçuğu, enfeksiyöz mononükleoz, strep boğazı.**",
  ["Kan (transfüzyon/iğne) yoluyla", "Hayvan ısırması ile (zoonotik)", "Hayvan ölüleri ile temas (zoonotik)", "Üretral/servikal sekresyon (genital)"], None, K46)
F(46, "Sık görülen enfeksiyon hastalıklarının canlı bulaş yolları",
  "Slayttaki tabloya göre hayvan ısırması ile bulaşan hastalık hangisidir?",
  ["Kuduz", "Sıtma", "Tularemi", "Lyme hastalığı", "Kabakulak"],
  "**Tablo – Zoonotik: Hayvan ısırması → Kuduz.**",
  ["Böcek ısırması / artropod ile", "Hayvan ölüleri ile temas", "Artropod (eklembacaklı) ile", "Solunum sekresyonları ile"], None, K46)
F(46, "Sık görülen enfeksiyon hastalıklarının canlı bulaş yolları",
  "Slayttaki tabloya göre hayvan ölüleri ile temas sonucu bulaşan hastalıklar hangileridir?",
  ["Tularemi ve şarbon", "Kuduz ve sıtma", "Sarı humma ve veba", "Gonore ve herpes", "İmpetigo ve egzama"],
  "**Tablo – Zoonotik: Hayvan ölüleri ile temas → Tularemi, şarbon.**",
  ["Kuduz hayvan ısırması, sıtma böcek ısırması ile", "Artropod ile bulaşır", "Genital sekresyonla bulaşır", "Deriden deriye temasla bulaşır"], None, K46)
F(46, "Sık görülen enfeksiyon hastalıklarının canlı bulaş yolları",
  "Slayttaki tabloya göre deriden deriye doğrudan temasla bulaşan hastalıklardan biri hangisidir?",
  ["İmpetigo", "Kabakulak", "Hepatit B", "Kolera", "Tularemi"],
  "**Tablo – Deri: Deriden deriye doğrudan temas → İmpetigo, egzama, çıbanlar, siğiller, sifiliz.**",
  ["Solunum sekresyonu (aerosol damlacık) ile", "Kan yoluyla", "GİS sekresyonu (dışkı) ile", "Hayvan ölüleri ile"], None, K46)
F(46, "Sık görülen enfeksiyon hastalıklarının canlı bulaş yolları",
  "Slayttaki tabloya göre transfüzyon veya iğne batması yaralanmasıyla bulaşan hastalıklar arasında hangisi yoktur?",
  ["Kolera", "Hepatit B", "Sitomegalovirüs enfeksiyonu", "Sıtma", "AIDS"],
  "**Tablo – Kan: Transfüzyon veya iğne batması yaralanması → Hepatit B, sitomegalovirüs enfeksiyonu, sıtma, AIDS.** Kolera GİS sekresyonları ile bulaşır.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K46)
F(46, "Sık görülen enfeksiyon hastalıklarının canlı bulaş yolları",
  "Slayttaki tabloya göre solunum sekresyonlarında aerosol damlacık inhalasyonu ile bulaşan hastalıklardan biri hangisidir?",
  ["Kabakulak", "İmpetigo", "Gonore", "Tularemi", "Giardiyaz"],
  "**Tablo – Solunum sekresyonları: Aerosol damlacık inhalasyonu → Soğuk algınlığı, influenza, pnömoni, kabakulak, kızamık, suçiçeği, TB.**",
  ["Deriden deriye temas", "Genital sekresyon", "Hayvan ölüleri ile temas", "GİS sekresyonu (dışkı → ağız)"], None, K46)

K47 = "CANSIZ ARACI: 'TOZ – SU-SÜT-YİYECEK – EŞYA – TOPRAK-HAVA'|**İndirekt-cansız** = cansız aracılarla. Eşya: **bardak, havlu, kitap, oyuncak, para**. Tıbbi araç-gereç = **fomit** (cansız vektör)."
F(47, "İndirekt-cansız bulaşma: Cansız aracılarla oluşan bulaşmadır.",
  "Cansız aracılarla oluşan bulaşmaya ne ad verilir?",
  ["İndirekt-cansız bulaşma", "Direkt bulaşma", "İndirekt-canlı-mekanik bulaşma", "İndirekt-canlı-biyolojik bulaşma", "Flügge bulaşması"],
  "**İndirekt-cansız bulaşma: Cansız aracılarla oluşan bulaşmadır.**",
  ["Direkt bulaşmada aracı yoktur", "Mekanik bulaşmada aracı canlıdır", "Biyolojik bulaşmada aracı canlıdır", "Flügge damlacıkları direkt bulaşmadır"], None, K47)
F(47, "Eşyalar (bardak, havlu, kitap, oyuncak, para, vb.)",
  "Slaytta indirekt-cansız bulaşmaya örnek olarak verilen eşyalar arasında hangisi yoktur?",
  ["Sivrisinek", "Bardak", "Kitap", "Oyuncak", "Para"],
  "**Eşyalar (bardak, havlu, kitap, oyuncak, para, vb.).** Sivrisinek canlı aracıdır.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K47)
F(47, "Enfekte tozlar",
  "İndirekt-cansız bulaşma örnekleri ile ilgili;\nI. Enfekte tozlar\nII. Su, süt, yiyecek maddeleri\nIII. Toprak, hava\nIV. Karasinek\nhangileri slaytta sayılmıştır?",
  ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"],
  "**Ör: Enfekte tozlar; Su, süt, yiyecek maddeleri; Eşyalar; Toprak, hava.** Karasinek canlı-mekanik aracıdır.",
  ["III de sayılmıştır", "IV sayılmamıştır", "IV sayılmamıştır; II sayılmıştır", "IV sayılmamıştır"], None, K47, a="B", shuf=False)

F(48, "Enfeksiyonun cansız vektörleri olabilen farklı tıbbi araçgereçler ve aparatlar (fomitler)",
  "Enfeksiyonun cansız vektörleri olabilen tıbbi araç-gereç ve aparatlara ne ad verilir?",
  ["Fomit", "Portör", "Rezervuar", "Ara konak", "Vektör artropot"],
  "**Enfeksiyonun cansız vektörleri olabilen farklı tıbbi araç-gereçler ve aparatlar (fomitler).**",
  ["Portör canlı taşıyıcıdır", "Rezervuar doğal yaşam ortamıdır", "Ara konak parazitle ilgili canlıdır", "Artropot canlı vektördür"],
  "Tuzak: 'Vektör' kelimesini görüp artropot seçmek; fomit CANSIZ vektördür.", K47)
F(48, "Enfeksiyonun cansız vektörleri olabilen farklı tıbbi araçgereçler ve aparatlar (fomitler)",
  "Fomitler slayta göre bulaşma şekillerinden hangisi içinde değerlendirilir?",
  ["İndirekt-cansız bulaşma", "Direkt bulaşma", "İndirekt-canlı-mekanik bulaşma", "İndirekt-canlı-biyolojik bulaşma", "Sağlam portörlük"],
  "**Fomitler: Enfeksiyonun cansız vektörleri olabilen tıbbi araç-gereçler ve aparatlar** → cansız aracıyla bulaşma.",
  ["Direkt bulaşmada aracı yoktur", "Mekanik bulaşmada aracı canlıdır", "Biyolojik bulaşmada etken aracı canlıda evrim geçirir", "Portörlük taşıyıcı kişi/hayvandır"], None, K47)

K49 = "ARACI → HASTALIK: 'SU-SÜT-TOPRAK'|**Su** → **tifo, kolera, leptospirozis** · **Süt** → **tüberküloz, bruselloz** · **Toprak** → **şarbon, tetanos, kancalı kurt** · **Hava** → damlacık · **Yiyecek** → hasta hayvan ürünü / gıda çalışanının kontamine ettiği gıda. Kod: '**SÜT = TB'li Bruno**'."
F(49, "Süt: Tüberküloz, bruselloz, vb.",
  "Slayta göre süt ile bulaşan hastalıklar hangileridir?",
  ["Tüberküloz ve bruselloz", "Tifo ve kolera", "Şarbon ve tetanos", "Leptospirozis ve kolera", "Sıtma ve tenya"],
  "**Süt: Tüberküloz, bruselloz, vb.**",
  ["Su ile bulaşır", "Toprak ile bulaşır", "Su ile bulaşır", "Canlı-biyolojik aracılarla bulaşır"], None, K49)
F(49, "Su: Sindirim sistemi enf.da tifo, kolera, leptospirozis gibi",
  "Slayta göre su ile bulaşan sindirim sistemi enfeksiyonları arasında hangisi sayılmıştır?",
  ["Leptospirozis", "Bruselloz", "Şarbon", "Tetanos", "Tüberküloz"],
  "**Su: Sindirim sistemi enf.da tifo, kolera, leptospirozis gibi.**",
  ["Süt ile bulaşır", "Toprak ile bulaşır", "Toprak ile bulaşır", "Süt ile bulaşır"], None, K49)
F(49, "Toprak: Şarbon, tetanos, kancalı",
  "Slayta göre toprak ile bulaşan enfeksiyonlar arasında hangisi yoktur?",
  ["Kolera", "Şarbon", "Tetanos", "Kancalı kurt enfeksiyonu", "Hepsi topraktan bulaşır"],
  "**Toprak: Şarbon, tetanos, kancalı kurt enfeksiyonu.** Kolera su ile bulaşır.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Kolera topraktan değil sudan bulaşır"], None, K49, shuf=False)
F(49, "Hava: Damlacık enfeksiyonu",
  "Slaytta hava ile indirekt-cansız bulaşmaya verilen örnek hangisidir?",
  ["Damlacık enfeksiyonu", "Kancalı kurt enfeksiyonu", "Bruselloz", "Leptospirozis", "Tenya"],
  "**Hava: Damlacık enfeksiyonu.**",
  ["Toprak ile bulaşır", "Süt ile bulaşır", "Su ile bulaşır", "Canlı-biyolojik bulaşmadır"], None, K49)
F(49, "Yiyecek maddeleri: Hasta hayvan",
  "Slayta göre yiyecek maddeleri aracılığıyla oluşan enfeksiyonlar hangi gıdalarla ilişkilendirilmiştir?",
  ["Hasta hayvan ürünleri ve gıda işiyle uğraşanlarca kontamine edilmiş gıdalar", "Yalnız uzun süre saklanmış ambalajlı hazır gıdalar",
   "Yalnız yüksek ısıda pişirilmiş et ve süt ürünleri", "Yalnız topraktan elde edilen bitkisel gıdalar", "Yalnız nem içermeyen kuru gıda maddeleri"],
  "**Yiyecek maddeleri: Hasta hayvan ürünleri, gıda işi ile uğraşanlarca kontamine edilmiş gıdalar aracılığı ile oluşan enf.lar.**",
  ["Slaytta böyle bir sınırlama yoktur", "Slaytta böyle bir sınırlama yoktur", "Slaytta böyle bir sınırlama yoktur", "Slaytta böyle bir sınırlama yoktur"], None, K49)
F(49, "kurt enfeksiyonu.",
  "İndirekt-cansız aracı ve hastalık eşleştirmelerinden hangisi yanlıştır?",
  ["Süt – leptospirozis", "Su – kolera", "Süt – bruselloz", "Toprak – tetanos", "Toprak – şarbon"],
  "**Su: tifo, kolera, leptospirozis. Süt: tüberküloz, bruselloz. Toprak: şarbon, tetanos, kancalı kurt.** Leptospirozis su ile bulaşır.",
  ["Doğru eşleştirme", "Doğru eşleştirme", "Doğru eşleştirme", "Doğru eşleştirme"], None, K49)

K50 = "MEKANİK = POSTACI, BİYOLOJİK = OKUL|**Mekanik**: aracı canlı **sadece taşır** (karasinek, hamam böceği → tifo, kolera, dizanteri). **Biyolojik**: etken aracıda **biyolojik evrim** geçirip hastalık yapıcı olur (**sivrisinek → sıtma**, sığır/domuz/köpek → **tenya**, **bit/pire → veba, tifüs**)."
F(50, "İndirekt-canlı-mekanik bulaşma: Aracı olan canlı etkeni sadece",
  "Aracı canlının etkeni sadece mekanik olarak taşıdığı bulaşmaya ne ad verilir?",
  ["İndirekt-canlı-mekanik bulaşma", "İndirekt-canlı-biyolojik bulaşma", "İndirekt-cansız bulaşma", "Direkt bulaşma", "Portör bulaşması"],
  "**İndirekt-canlı-mekanik bulaşma: Aracı olan canlı etkeni sadece mekanik olarak taşır.**",
  ["Biyolojikte etken aracıda evrim geçirir", "Cansız bulaşmada aracı cansızdır", "Direkt bulaşmada aracı yoktur", "Slaytta böyle bir bulaşma tipi yoktur"], None, K50)
F(50, "İndirekt-canlı-biyolojik bulaşma: Etken mo., aracı canlı",
  "Etken mikroorganizmanın aracı canlı vücudunda biyolojik evrim geçirerek hastalık yapıcı hâle dönüştüğü bulaşma hangisidir?",
  ["İndirekt-canlı-biyolojik bulaşma", "İndirekt-canlı-mekanik bulaşma", "İndirekt-cansız bulaşma", "Direkt bulaşma", "Flügge bulaşması"],
  "**İndirekt-canlı-biyolojik bulaşma: Etken mo., aracı canlı vücudunda biyolojik evrim geçirerek hastalık yapıcı hale dönüşür.**",
  ["Mekanik bulaşmada etken değişmez, yalnız taşınır", "Cansız bulaşmada aracı cansızdır", "Direkt bulaşmada aracı yoktur", "Flügge damlacıkları direkt bulaşmadır"],
  "Tuzak: Her böcek aracılı bulaşmayı biyolojik sanmak; karasinek mekaniktir.", K50)
F(50, "Ör: Karasinek veya hamam böcekleri aracılığı ile vücut",
  "Karasineklerin vücut yüzeylerine bulaşan tifo, kolera ve dizanteri etkenlerini gıdalara taşıması hangi bulaşma tipidir?",
  ["İndirekt-canlı-mekanik", "İndirekt-canlı-biyolojik", "İndirekt-cansız", "Direkt", "Endojen"],
  "**Ör: Karasinek veya hamam böcekleri aracılığı ile vücut yüzeylerine bulaşan mo.ları (tifo, kolera, dizanteri etkenleri gibi) insanların yediği gıda maddeleri üzerine taşıması.**",
  ["Etken sinekte evrim geçirmez", "Aracı canlıdır", "Aracı vardır", "Endojen enfeksiyon kendi florasından gelir"], None, K50)
F(50, "Sivrisineklerle sıtma",
  "Sivrisineklerle sıtma bulaşması hangi bulaşma tipine örnektir?",
  ["İndirekt-canlı-biyolojik", "İndirekt-canlı-mekanik", "İndirekt-cansız", "Direkt", "Flügge damlacığı"],
  "**İndirekt-canlı-biyolojik bulaşma ... Ör: Sivrisineklerle sıtma.**",
  ["Mekanik örnek karasinek ve hamam böceğidir", "Aracı canlıdır", "Aracı vardır", "Flügge damlacıkları ÜSYE ile ilgilidir"], None, K50)
F(50, "Sığır, domuz, köpek gibi hayvanlarla tenya",
  "Slayta göre sığır, domuz, köpek gibi hayvanlarla taşınan ve biyolojik bulaşma örneği olan etken hangisidir?",
  ["Tenya", "Sıtma", "Veba", "Kolera", "Dizanteri"],
  "**Ör: Sivrisineklerle sıtma; sığır, domuz, köpek gibi hayvanlarla tenya; bit, pire gibi vektörlerle veba ve tifüs etkenlerinin taşınması.**",
  ["Sivrisinekle taşınır", "Bit, pire ile taşınır", "Karasinekle mekanik taşınır", "Karasinekle mekanik taşınır"], None, K50)
F(50, "Bit, pire gibi vektörlerle veba ve tifüs",
  "Slayta göre bit ve pire gibi vektörlerle taşınan etkenlerin yol açtığı hastalıklar hangileridir?",
  ["Veba ve tifüs", "Sıtma ve tenya", "Tifo ve kolera", "Şarbon ve tetanos", "Tüberküloz ve bruselloz"],
  "**Bit, pire gibi vektörlerle veba ve tifüs etkenlerinin taşınması.**",
  ["Sivrisinek ve hayvanlarla taşınır", "Karasinekle mekanik taşınır / su ile bulaşır", "Toprak ile bulaşır", "Süt ile bulaşır"],
  "Tuzak: Tifüs (bit-pire, biyolojik) ile tifoyu (karasinek-mekanik / su) karıştırmak.", K50)

K51 = "GİRİŞ = ÇIKIŞ (GENELLİKLE)|5. halka **giriş kapısı** = vücuda girdiği yer: ağız, burun, deri, vajina, göz, kulak, damar. **Genellikle giriş ve çıkış aynı**; istisna sindirim: **giriş ORAL, çıkış FEKAL**."
F(51, "•Mikroorganizmaların vücuda girdiği yer.",
  "Mikroorganizmaların vücuda girdiği yere ne ad verilir?",
  ["Giriş kapısı", "Çıkış kapısı", "Rezervuar", "Kaynak", "Tropizm"],
  "**5. Giriş kapısı: Mikroorganizmaların vücuda girdiği yer.**",
  ["Çıkış kapısı kaynaktan çıkış yeridir", "Rezervuar yaşama ortamıdır", "Kaynak etkenin alındığı kişi/objedir", "Tropizm dokuya yönelmedir"], None, K51)
F(51, "•Genellikle giriş ve çıkış yolları aynıdır. Ağız, burun, deri, vajina,",
  "Slayta göre giriş ve çıkış yolları arasındaki ilişki için hangisi doğrudur?",
  ["Genellikle aynıdır", "Her zaman farklıdır", "Hiçbir zaman aynı olamaz", "Yalnız deri için aynıdır", "Yalnız solunum yolu için farklıdır"],
  "**Genellikle giriş ve çıkış yolları aynıdır. Ağız, burun, deri, vajina, göz, kulak, damarlar gibi.**",
  ["Genellikle aynıdır", "Genellikle aynıdır", "Slaytta böyle sınırlama yoktur", "Slaytta böyle bilgi yoktur"], None, K51)
F(51, "Sindirim yolu (giriş kapısı oral, çıkış kapısı fekal)",
  "Slayta göre sindirim yolunda giriş ve çıkış kapıları hangisidir?",
  ["Giriş oral, çıkış fekal", "Giriş fekal, çıkış oral", "Giriş ve çıkış oral", "Giriş ve çıkış fekal", "Giriş deri, çıkış fekal"],
  "**Sindirim yolu (giriş kapısı oral, çıkış kapısı fekal).**",
  ["Ters verilmiştir", "Çıkış fekaldir", "Giriş oraldir", "Giriş oraldir"], None, K51)
F(51, "Derideki yara-bere, çatlak",
  "Slaytta giriş kapısı örnekleri arasında hangisi sayılmamıştır?",
  ["Saç kökü", "Solunum yolu", "Sindirim yolu", "Mukozal yol", "Derideki yara-bere, çatlak"],
  "**Ör: Solunum yolu, Sindirim yolu (giriş kapısı oral, çıkış kapısı fekal), Mukozal yol, Derideki yara-bere, çatlak.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K51)

K52 = "GİRİŞ HARİTASI|**Salmonella, Shigella → GİS** · **Stafilokok → deri, fekal-oral (GİS)** · **A grubu β-hemolitik strep → solunum, deri** · **M. tuberculosis → solunum** · **B. anthracis (şarbon) → GİS + deri + solunum (3 kapı)**."
F(52, "Mo.lar giriş bölgelerine göre spesifik hastalık yaparlar.",
  "Slayta göre mikroorganizmalar hastalığı neye göre spesifik olarak yapar?",
  ["Giriş bölgelerine göre", "Yalnız boyutlarına göre", "Yalnız rezervuarlarına göre", "Yalnız vektörlerine göre", "Yalnız portör tipine göre"],
  "**Mo.lar giriş bölgelerine göre spesifik hastalık yaparlar.**",
  ["Slaytta boyut geçmez", "Slaytta rezervuar geçmez", "Slaytta vektör geçmez", "Slaytta portör geçmez"], None, K52)
F(52, "Mycobacterium tuberculosis ----- solunum yolları",
  "Slayta göre Mycobacterium tuberculosis'in giriş kapısı hangisidir?",
  ["Solunum yolları", "GİS", "Deri", "Ürogenital yol", "Damarlar"],
  "**Mycobacterium tuberculosis ----- solunum yolları.**",
  ["Salmonella ve Shigella için GİS verilmiştir", "Stafilokoklar için genellikle deri verilmiştir",
   "Slaytta M. tuberculosis için verilmemiştir", "Slaytta M. tuberculosis için verilmemiştir"], None, K52)
F(52, "Bacillus anthracis (şarbon) ----- GİS, deri, solunum yolları",
  "Slayta göre GİS, deri ve solunum yollarının üçünden de girebilen etken hangisidir?",
  ["Bacillus anthracis", "Salmonella", "Shigella", "Mycobacterium tuberculosis", "A grubu beta hemolitik streptokok"],
  "**Bacillus anthracis (şarbon) ----- GİS, deri, solunum yolları -ndan girebilir.**",
  ["Yalnız GİS", "Yalnız GİS", "Yalnız solunum yolları", "Solunum yolları ve deri"], None, K52)
F(52, "Stafilokoklar ---- Genellikle deri, fekal-oral yol (GİS)",
  "Slayta göre stafilokokların giriş kapıları hangisidir?",
  ["Genellikle deri, fekal-oral yol (GİS)", "Yalnız solunum yolları (damlacık)", "Solunum yolları ve deri",
   "GİS, deri ve solunum yolları", "Yalnız ürogenital yol (cinsel temas)"],
  "**Stafilokoklar ---- Genellikle deri, fekal-oral yol (GİS).**",
  ["M. tuberculosis için verilmiştir", "A grubu beta hemolitik streptokok için verilmiştir", "B. anthracis için verilmiştir", "Slaytta verilmemiştir"], None, K52)
F(52, "A grubu Beta hemolitik Streptokoklar ---- solunum yolları, deri",
  "Slayta göre A grubu beta hemolitik streptokokların giriş kapıları hangisidir?",
  ["Solunum yolları ve deri", "Yalnız GİS", "Genellikle deri ve fekal-oral yol", "GİS, deri ve solunum yolları", "Yalnız solunum yolları"],
  "**A grubu Beta hemolitik Streptokoklar ---- solunum yolları, deri.**",
  ["Salmonella/Shigella için verilmiştir", "Stafilokoklar için verilmiştir", "B. anthracis için verilmiştir", "M. tuberculosis için verilmiştir"],
  "Tuzak: Stafilokok (deri + GİS) ile A grubu streptokoku (solunum + deri) karıştırmak.", K52)
F(52, "Salmonella ------ GİS",
  "Etken ve giriş kapısı eşleştirmelerinden hangisi yanlıştır?",
  ["Shigella – solunum yolları", "Salmonella – GİS", "M. tuberculosis – solunum yolları", "B. anthracis – deri", "Stafilokoklar – deri"],
  "**Salmonella ------ GİS; Shigella ---------- GİS; M. tuberculosis ----- solunum yolları; B. anthracis ----- GİS, deri, solunum yolları; Stafilokoklar ---- genellikle deri.**",
  ["Doğru eşleştirme", "Doğru eşleştirme", "Doğru eşleştirme", "Doğru eşleştirme"], None, K52)

K53 = "SON İKİ HALKA: PUSULA + KAPI AÇIK MI?|**6. Tropizm**: hangi kapıdan girerse girsin **uygun doku-hücreye gider**, hasarı orada yapar. **7. Duyarlı konak**: mo.yı **barındırır, üremesini sağlar** – ama **etkeni alan her konak HASTA OLMAZ**."
F(53, "•Mo., vücuda hangi giriş kapısından girerse girsin kendine uygun",
  "Enfeksiyon zincirinde 'tropizmin olduğu organa varış' basamağı neyi ifade eder?",
  ["Mo.nın hangi kapıdan girerse girsin kendine uygun doku ve hücrelere gidip hasar oluşturmasını",
   "Mo.nın yalnız girdiği kapıda kalıp hasarı orada oluşturmasını", "Mo.nın konaktan dışkı gibi salgılarla dışarı çıkmasını",
   "Mo.nın aracı canlı vücudunda biyolojik evrim geçirmesini", "Mo.nın antijen yapısını değiştirip immün yanıttan kaçmasını"],
  "**6. Tropizmin olduğu organa varış: Mo., vücuda hangi giriş kapısından girerse girsin kendine uygun olan doku ve hc.lere gider yerleşir ve hasarını bu yerlerde oluşturur.**",
  ["Tropizmde hasar uygun dokuda oluşur", "Bu kaynaktan çıkıştır", "Bu biyolojik bulaşmadır", "Bu prion özelliğidir"], None, K53)
F(53, "•Mo.yı vücudunun üzerinde / içinde barındıran, üremesi ve",
  "Mikroorganizmayı vücudunun üzerinde ya da içinde barındıran, üremesini ve çoğalmasını sağlayan insan ya da hayvana ne ad verilir?",
  ["Duyarlı konak", "Vektör", "Fomit", "Kaynak", "Ara konak"],
  "**7. Duyarlı konak: Mo.yı vücudunun üzerinde / içinde barındıran, üremesi ve çoğalmasını sağlayan insan / hayvan.**",
  ["Vektör taşıyıcı canlıdır", "Fomit cansız araç-gereçtir", "Kaynak etkenin alındığı kişi/objedir", "Ara konak parazitin olgunlaştığı konaktır"], None, K53)
F(53, "•Etkeni alan her konakta mutlaka hasta olmayacağını ifade eder.",
  "Slayta göre duyarlı konak kavramı ile ilgili hangisi doğrudur?",
  ["Etkeni alan her konak mutlaka hasta olmaz", "Etkeni alan her konak mutlaka hasta olur",
   "Duyarlı konak etkeni barındırmaz", "Duyarlı konak yalnız bitkidir", "Duyarlı konakta mo. çoğalamaz"],
  "**7. Duyarlı konak: ... Etkeni alan her konakta mutlaka hasta olmayacağını ifade eder.**",
  ["Slayt tam tersini söyler", "Barındırır", "İnsan / hayvandır", "Üremesini ve çoğalmasını sağlar"],
  "Tuzak: 'Duyarlı' kelimesinden 'mutlaka hastalanır' anlamı çıkarmak.", K53)
F(53, "6. Tropizmin olduğu organa varış:",
  "Enfeksiyon zinciri basamakları ile ilgili;\nI. Giriş kapısı mikroorganizmanın vücuda girdiği yerdir.\nII. Tropizm nedeniyle mo. kendine uygun doku ve hücrelere yerleşir.\nIII. Duyarlı konak, etkeni alan ve mutlaka hastalanan kişidir.\nifadelerinden hangileri doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Giriş kapısı: Mikroorganizmaların vücuda girdiği yer. Tropizm ... kendine uygun olan doku ve hc.lere gider yerleşir. Duyarlı konak ... etkeni alan her konakta mutlaka hasta olmayacağını ifade eder.** III yanlıştır.",
  ["II de doğrudur", "III yanlıştır", "III yanlıştır; II doğrudur", "III yanlıştır"], None, K53, a="B", shuf=False)
