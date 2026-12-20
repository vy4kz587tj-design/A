# s.11-12 vaka 1, s.14 testler, s.15-17 hemofili A
V1 = ("10 yaşında erkek çocuk, dirseğini çarptıktan sonra dirsekte giderek artan şişlik, ısı artışı ve hareket kısıtlılığı ile başvuruyor. "
      "Daha önce küçük çarpmalar sonrası morarma ve eklem şişlikleri olmuş; anne tarafında dayısında da benzer yakınmalar var. "
      "Trombosit 250.000/mm³, PT 12 sn (N: 11–14), aPTT 60 sn (N: 25–35), fibrinojen normal, Faktör VIII <%1.")

F(15, "Hemofili A (şiddetli form)",
  V1 + "\nBu hasta için en olası tanı aşağıdakilerden hangisidir?",
  ["Hemofili A", "von Willebrand hastalığı", "Vitamin K eksikliği", "Warfarin doz aşımı", "Primer trombosit fonksiyon bozukluğu"],
  "**aPTT uzamış → intrinsik yolda sorun var; Faktör VIII eksikliği → Hemofili A. Kesin Tanı: Hemofili A (şiddetli form).**",
  ["vWH'da kanama zamanı uzar, vWF düşer ve yüzeyel kanama baskındır",
   "Vitamin K eksikliğinde PT erken ve belirgin uzar",
   "Warfarin doz aşımında PT belirgin uzar",
   "Trombosit fonksiyon bozukluğunda peteşi/mukozal kanama tipiktir; aPTT ve F-VIII normaldir"],
  "Tuzak: Eklem kanaması + izole aPTT uzaması + erkek + anne tarafı = Hemofili A; vWH'yı seçmemek için kanama zamanı ve vWF'ye bak.",
  "HEMOFİLİ A: 'A'dam (erkek) + 'A'rtrit gibi eklem kanaması + F-VIII ('A' = 8 değil ama 'A sekiz' diye ezberle).")

F(12, "Faktör VIII düzeyi",
  V1 + "\nBu hastada eksik olan koagülasyon faktörü aşağıdakilerden hangisidir?",
  ["Faktör VIII", "Faktör VII", "Faktör IX", "Faktör XI", "von Willebrand faktörü"],
  "**Faktör VIII eksikliği → Hemofili A. Nedeni: Faktör VIII eksikliği.** Laboratuvarda Faktör VIII düzeyi <%1 (çok düşük).",
  ["VII eksikliği PT'yi uzatır; hastada PT normal",
   "IX eksikliği slaytta bu vakada verilmez; ölçülen düşük faktör VIII'dir",
   "XI eksikliği de aPTT'yi uzatabilir ama ölçülen düşük faktör VIII'dir",
   "vWF hemofili A'da genellikle normaldir"],
  "Tuzak: aPTT uzayan her durumu hemofili A sanmak; burada F-VIII ölçümü tanıyı koyar.",
  "aPTT ↑ + F-VIII <%1 = şiddetli Hemofili A.")

F(15, "Kalıtım: X’e bağlı resesif → Erkeklerde görülür, taşıyıcı anneden geçer.",
  V1 + "\nBu hastalığın kalıtım şekli aşağıdakilerden hangisidir?",
  ["X'e bağlı resesif", "Otozomal dominant", "Otozomal resesif", "X'e bağlı dominant", "Mitokondriyal"],
  "**Hemofili A – Kalıtım: X'e bağlı resesif → Erkeklerde görülür, taşıyıcı anneden geçer.** Vakadaki anne tarafındaki dayıda benzer öykü buna uyar.",
  ["Otozomal dominant kalıtım vWH (tip 1) içindir",
   "Otozomal resesif kalıtımda anne tarafı erkek akraba paterni beklenmez",
   "X'e bağlı dominantta kadınlar da sık hasta olur",
   "Mitokondriyal kalıtım slaytta hemofili için geçmez"],
  "Tuzak: Hemofili A ile vWH'nın kalıtımını karıştırmak.",
  "Anne taşır, OĞUL hastalanır, DAYI da hasta = X'e bağlı resesif.")

F(15, "Sekonder hemostaz → hematom, eklem içi kanama, derin doku",
  "Sekonder hemostaz bozukluklarına daha karakteristik olan kanama tipi aşağıdakilerden hangisidir?",
  ["Eklem içi kanama", "Peteşi", "Purpura", "Burun kanaması", "Diş eti kanaması"],
  "**Klinik ipucu: Sekonder hemostaz → hematom, eklem içi kanama, derin doku kanaması daha karakteristik** (mukozal kanama da olabilir). Primer hemostaz bozukluğunda peteşi, purpura, mukozal ve burun kanaması tipiktir.",
  ["Peteşi primer hemostaz bozukluğunda tipiktir",
   "Purpura primer hemostaz bozukluğunda tipiktir",
   "Burun kanaması primer hemostaz bozukluğunda daha karakteristiktir",
   "Diş eti (mukozal) kanaması primer hemostaz bozukluğunda daha tipiktir"],
  "Tuzak: Sekonder bozuklukta mukozal kanamanın 'hiç olmayacağını' sanmak; olabilir ama karakteristik değildir.",
  "PRİMER = YÜZEY (peteşi, purpura, burun); SEKONDER = DERİN (eklem, kas, hematom).")

F(15, "Primer hemostaz bozukluğu → peteşi, purpura, mukozal kanama,",
  "Primer hemostaz bozukluğunda daha karakteristik olan bulgu aşağıdakilerden hangisidir?",
  ["Peteşi ve purpura", "Hemartroz", "Derin kas içi hematom", "Retroperitoneal hematom", "Eklem içi kanama sonrası kontraktür"],
  "**Primer hemostaz bozukluğu → peteşi, purpura, mukozal kanama, burun kanaması daha karakteristik.**",
  ["Hemartroz (eklem içi kanama) sekonder hemostaz bozukluğuna özgüdür",
   "Derin kas içi hematom sekonder bozukluk bulgusudur",
   "Retroperitoneal hematom derin doku kanamasıdır (sekonder)",
   "Eklem kanaması komplikasyonu sekonder bozukluğa aittir"],
  "Tuzak: Kanamanın şiddetine göre değil YERİNE göre karar vermek gerekir.",
  "Trombosit sorunu = deri ve mukoza; faktör sorunu = eklem ve kas.")

F(15, "etnik kökene göre belirgin değişmediği kabul edilir.",
  "Hemofili A sıklığının coğrafya ve etnik köken ile ilişkisi konusunda slaytta belirtilen bilgi aşağıdakilerden hangisidir?",
  ["Belirgin değişmediği kabul edilir",
   "Akdeniz kökenlilerde belirgin yüksektir",
   "Kuzey Avrupa'da belirgin yüksektir",
   "Afrika kökenlilerde hiç görülmez",
   "Akraba evliliği olan toplumlarda kadınlarda sık görülür"],
  "**Hemofili A sıklığının coğrafya veya etnik kökene göre belirgin değişmediği kabul edilir.**",
  ["Etnik dağılım farkı slaytta belirtilmez",
   "Bölgesel yükseklik slaytta yoktur",
   "Tüm kökenlerde görülür",
   "X'e bağlı resesif olduğundan kadınlar genellikle taşıyıcıdır"],
  "Tuzak: Talasemi gibi etnik dağılımı olan hastalıklarla karıştırmak.",
  "Hemofili A: her yerde benzer sıklıkta, ERKEK bebeklerde.")

F(16, "PT (Prothrombin Time), ekstrinsik ve ortak yolu değerlendirir.",
  V1 + "\nBu hastada PT'nin normal olması aşağıdakilerden hangisini gösterir?",
  ["Ekstrinsik yolun sağlam olduğunu",
   "İntrinsik yolun sağlam olduğunu",
   "Faktör VIII düzeyinin normal olduğunu",
   "Trombosit fonksiyonunun bozuk olduğunu",
   "vWF düzeyinin düşük olduğunu"],
  "**PT ekstrinsik ve ortak yolu değerlendirir; hastada PT'nin normal olması ekstrinsik yolun sağlam olduğunu** ve Faktör VII, X, V, II ve fibrinojenin normal düzeyde olduğunu gösterir. Bozukluk intrinsik yola özgüdür.",
  ["İntrinsik yolu aPTT değerlendirir; o uzamıştır",
   "F-VIII intrinsik yoldadır, PT ile değerlendirilmez",
   "Trombosit fonksiyonunu PT ölçmez",
   "vWF düzeyi PT ile değerlendirilmez"],
  "Tuzak: PT normal = 'pıhtılaşma normal' sanmak.",
  "PT normal → DIŞ yol + ORTAK yol temiz → sorun İÇERİDE.")

F(16, "Özellikle Faktör VII, X, V, II (protrombin) ve fibrinojen düzeyleri hakkında bilgi verir.",
  "PT (protrombin zamanı) özellikle aşağıdaki faktörlerden hangisi hakkında bilgi vermez?",
  ["Faktör VIII", "Faktör VII", "Faktör X", "Faktör V", "Fibrinojen"],
  "**PT özellikle Faktör VII, X, V, II (protrombin) ve fibrinojen düzeyleri hakkında bilgi verir.** Faktör VIII intrinsik yoldadır ve aPTT ile değerlendirilir.",
  ["VII PT'nin en duyarlı olduğu faktördür",
   "X ortak yoldadır; PT ile değerlendirilir",
   "V ortak yoldadır; PT ile değerlendirilir",
   "Fibrinojen ortak yoldadır; PT ile değerlendirilir"],
  "Tuzak: VII ile VIII'i karıştırmak.",
  "PT = 7 + ortak (10, 5, 2, 1). 8 YOK.")

F(17, "Faktör XII, XI, IX, VIII ve ortak yol faktörleri (X, V, II, fibrinojen)",
  "aPTT ile aktivitesi değerlendirilen faktörler arasında aşağıdakilerden hangisi yer almaz?",
  ["Faktör VII", "Faktör XII", "Faktör XI", "Faktör IX", "Faktör VIII"],
  "**aPTT intrinsik ve ortak yoldaki faktörlerin aktivitesini ölçer → Faktör XII, XI, IX, VIII ve ortak yol faktörleri (X, V, II, fibrinojen).** Faktör VII ekstrinsik yoldadır.",
  ["XII intrinsik yolun ilk faktörüdür",
   "XI intrinsik yoldadır",
   "IX intrinsik yoldadır",
   "VIII intrinsik yoldadır; eksikliği aPTT'yi uzatır"],
  "Tuzak: aPTT'nin tüm faktörleri ölçtüğünü sanmak.",
  "aPTT = 12-11-9-8 + ortak. 7 yalnız PT'de.")

F(17, "intrinsik ve ortak yoldaki faktörlerin aktivitesini ölçer.",
  "Aşağıdaki testlerden hangisi Faktör XI eksikliği hakkında bilgi verir?",
  ["Pıhtılaşma zamanı", "Aktive parsiyel tromboplastin zamanı", "Protrombin zamanı", "Trombin zamanı", "Kanama zamanı"],
  "**aPTT, intrinsik ve ortak yoldaki faktörlerin aktivitesini ölçer → Faktör XII, XI, IX, VIII ve ortak yol faktörleri.**",
  {"A": "Pıhtılaşma zamanı slaytta faktör eksikliği testi olarak verilmez",
   "C": "PT ekstrinsik ve ortak yolu değerlendirir; XI'i göstermez",
   "D": "Trombin zamanı fibrinojen → fibrin basamağını değerlendirir",
   "E": "Kanama zamanı primer hemostazı değerlendirir"},
  "Tuzak: PT'yi seçmek; XI intrinsik yoldadır.",
  "İntrinsik faktör eksik → aPTT.",
  a="B", tag="kitap", src="Tustime Biyokimya", shuf=False)

F(17, "Hastada Faktör VIII eksik → Bu nedenle aPTT uzamış.",
  V1 + "\nBu hastada aPTT'nin uzamasının nedeni aşağıdakilerden hangisidir?",
  ["Faktör VIII eksikliği", "Trombosit sayısının azalması", "vWF eksikliği", "Faktör VII eksikliği", "Fibrinojen eksikliği"],
  "**aPTT intrinsik ve ortak yoldaki faktörlerin aktivitesini ölçer; hastada Faktör VIII eksik → bu nedenle aPTT uzamış.**",
  ["Trombosit sayısı normaldir (250.000)",
   "vWF bu hastalıkta genellikle normaldir",
   "VII eksikliği PT'yi uzatırdı; PT normaldir",
   "Fibrinojen normaldir"],
  "Tuzak: aPTT uzamasını trombosit sorununa bağlamak.",
  "aPTT ↑ = intrinsik faktör eksik (burada 8).")

F(17, "von Willebrand faktörü yeterli (bu hastalıkta genellikle normaldir).",
  V1 + "\nBu hastada primer hemostazın etkilenmemiş olmasının nedeni aşağıdakilerden hangisidir?",
  ["Trombosit sayı ve fonksiyonu ile vWF'nin normal olması",
   "PT'nin normal olması",
   "Faktör VIII düzeyinin düşük olması",
   "Fibrinojen düzeyinin normal olması",
   "aPTT'nin uzun olması"],
  "**Trombosit sayısı ve fonksiyonu normal; von Willebrand faktörü yeterli (bu hastalıkta genellikle normaldir) → bu nedenle primer hemostaz etkilenmemiştir.**",
  ["PT sekonder hemostazı (ekstrinsik+ortak) değerlendirir",
   "F-VIII düşüklüğü sekonder hemostazı bozar",
   "Fibrinojen primer tıkacın değil fibrin ağının substratıdır",
   "aPTT uzaması sekonder hemostaz bozukluğunu gösterir"],
  "Tuzak: Sekonder hemostaz testlerini primer hemostaz kanıtı saymak.",
  "Primer hemostaz = trombosit + vWF. İkisi normal → primer sağlam.")

F(16, "Erkeklerde sadece bir X kromozomu olduğu için bu kromozomda hastalık varsa doğrudan hastalık",
  "Hemofili A'nın neredeyse yalnızca erkeklerde görülmesinin nedeni aşağıdakilerden hangisidir?",
  ["Erkeklerde tek X kromozomu bulunması",
   "Erkeklerde Faktör VIII sentezinin androjenle baskılanması",
   "Hastalığın Y kromozomunda kodlanması",
   "Kadınlarda vWF düzeyinin yüksek olması",
   "Hastalığın otozomal dominant geçmesi"],
  "**Erkeklerde sadece bir X kromozomu olduğu için bu kromozomda hastalık varsa doğrudan hastalık ortaya çıkar; kadınlarda diğer X telafi edebilir → taşıyıcı olurlar.**",
  ["Androjen etkisi slaytta verilmez",
   "Hastalık X kromozomundadır, Y'de değil",
   "vWF ile ilgili bir açıklama değildir",
   "Hemofili A X'e bağlı resesiftir"],
  "Tuzak: Y'ye bağlı kalıtımla karıştırmak.",
  "Erkek = tek X → yedeği yok.")

F(16, "Bir X’te mutasyon varsa, diğeri telafi edebilir → taşıyıcı olurlar, ama",
  "Hemofili A geni taşıyan bir kadının genellikle hasta olmamasının nedeni aşağıdakilerden hangisidir?",
  ["Diğer X kromozomunun telafi etmesi",
   "Kadınlarda Faktör VIII'in karaciğerde fazla sentezlenmesi",
   "Mutasyonun yalnız erkek germ hücrelerinde olması",
   "Kadınlarda intrinsik yolun kullanılmaması",
   "Östrojenin Faktör IX'u artırması"],
  "**Kadınlar iki X kromozomu taşır; bir X'te mutasyon varsa diğeri telafi edebilir → taşıyıcı olurlar ama genellikle hasta olmazlar.**",
  ["Bu açıklama slaytta yoktur",
   "Mutasyon kadının X kromozomundadır (taşıyıcı)",
   "İntrinsik yol kadınlarda da çalışır",
   "Hemofili A F-VIII ile ilgilidir; F-IX açıklaması yanlıştır"],
  "Tuzak: Taşıyıcı anneyi hasta sanmak.",
  "Kadın = iki X → biri bozuksa diğeri YEDEK.")

F(16, "Bu nedenle hemofili hastalarının çoğu erkektir, taşıyıcı olanlar ise genellikle annedir.",
  "Hemofili A için aşağıdaki ifadelerden hangisi yanlıştır?",
  ["Hastaların çoğu kadındır",
   "Taşıyıcılar genellikle annedir",
   "X'e bağlı resesif geçer",
   "aPTT uzar, PT normaldir",
   "Faktör VIII eksiktir"],
  "**Hemofili hastalarının çoğu erkektir, taşıyıcı olanlar ise genellikle annedir.**",
  ["Taşıyıcının anne olması doğrudur",
   "X'e bağlı resesif kalıtım doğrudur",
   "İzole aPTT uzaması doğrudur",
   "F-VIII eksikliği doğrudur"],
  "Tuzak: 'Taşıyıcı' ile 'hasta'yı karıştırmak.",
  "Hasta OĞUL, taşıyıcı ANNE.")

F(15, "aPTT uzamış → intrinsik yolda sorun var.",
  "Laboratuvarda izole aPTT uzaması (PT normal) saptanan bir hastada sorunun bulunduğu yol aşağıdakilerden hangisidir?",
  ["İntrinsik yol", "Ekstrinsik yol", "Fibrinolitik sistem", "Primer hemostaz", "Protein C yolu"],
  "**aPTT uzamış → intrinsik yolda sorun var.** PT normal olduğu için ekstrinsik ve ortak yol sağlamdır.",
  ["Ekstrinsik yol bozukluğunda PT uzar",
   "Fibrinoliz PT/aPTT ile değerlendirilmez",
   "Primer hemostaz kanama zamanı/PFA ile değerlendirilir",
   "Protein C bozukluğu kanama değil tromboz eğilimi yapar"],
  "Tuzak: aPTT'yi trombosit testi sanmak.",
  "aPTT = İÇ (intrinsik). PT = DIŞ.")

F(11, "Ailede anne tarafında dayısında da benzer şikayetler olduğu belirtiliyor.",
  V1 + "\nÖyküdeki hangi bulgu kalıtım şekli konusunda en önemli ipucunu verir?",
  ["Anne tarafında dayıda benzer şikayetlerin olması",
   "Dirseğini oyun oynarken çarpması",
   "Hareket kısıtlılığının gelişmesi",
   "Dirsekte ısı artışı olması",
   "Trombosit sayısının normal olması"],
  "**Ailede anne tarafında dayısında da benzer şikayetler olduğu belirtiliyor;** bu, taşıyıcı anneden erkek çocuklara geçen X'e bağlı resesif kalıtımı düşündürür.",
  ["Travma kanamayı tetikler ama kalıtımı göstermez",
   "Hareket kısıtlılığı eklem içi kanamanın sonucudur",
   "Isı artışı eklem kanamasının bulgusudur",
   "Trombosit sayısı kalıtım ipucu değildir"],
  "Tuzak: Klinik bulguyu kalıtım ipucu sanmak.",
  "Anne → dayı → oğul: X'e bağlı resesif çizgisi.")

F(11, "Daha önce de küçük çarpmalar sonrası morarma ve eklem şişlikleri olduğu öğreniliyor.",
  V1 + "\nBu hastanın eklem şişliğinin en olası nedeni aşağıdakilerden hangisidir?",
  ["Eklem içi kanama (hemartroz)", "Septik artrit", "Gut artriti", "Romatoid artrit", "Kırığa bağlı ödem"],
  "**Küçük çarpmalar sonrası morarma ve eklem şişlikleri** sekonder hemostaz bozukluğuna (hemofili A) uyar: **sekonder hemostaz → hematom, eklem içi kanama, derin doku kanaması daha karakteristik.**",
  ["Septik artrit için ateş ve enfeksiyon bulgusu beklenir",
   "Gut 10 yaşında ve tekrarlayan travma sonrası beklenmez",
   "RA kanama bozukluğu ve aPTT uzamasıyla açıklanamaz",
   "Kırık tekrarlayan morarma ve faktör eksikliğini açıklamaz"],
  "Tuzak: Eklem şişliğini inflamatuvar artrit sanmak.",
  "Hemofili = HEM-artroz.")

# ---- s.14 testler
F(14, "Ekstrinsik + ortak koagülasyon yolu → sekonder",
  "PT/INR testi esas olarak aşağıdakilerden hangisini değerlendirir?",
  ["Ekstrinsik ve ortak koagülasyon yolunu", "İntrinsik ve ortak yolu", "Trombosit fonksiyonunu", "Fibrinolitik sistemi", "vWF fonksiyonunu"],
  "**PT/INR: Ekstrinsik + ortak koagülasyon yolu → sekonder hemostaz.**",
  ["İntrinsik + ortak yolu aPTT değerlendirir",
   "Trombosit fonksiyonunu kanama zamanı/PFA-100 değerlendirir",
   "Fibrinoliz slayttaki test tablosunda yoktur",
   "vWF fonksiyonunu PFA-100/200 değerlendirir"],
  "Tuzak: PT ile aPTT'yi karıştırmak.",
  "PT = 'PeT dışarıda gezer' → ekstrinsik. aPTT = 'aPaTTı içeride' → intrinsik.")

F(14, "İntrinsik + ortak yol → sekonder hemostaz",
  "aPTT testi esas olarak aşağıdakilerden hangisini değerlendirir?",
  ["İntrinsik ve ortak yolu", "Ekstrinsik ve ortak yolu", "Primer hemostazı", "Trombosit sayısını", "Fibrinolizi"],
  "**aPTT: İntrinsik + ortak yol → sekonder hemostaz.**",
  ["Ekstrinsik + ortak yolu PT değerlendirir",
   "Primer hemostazı kanama zamanı değerlendirir",
   "Trombosit sayısı ayrı bir testtir",
   "Fibrinoliz aPTT ile ölçülmez"],
  "Tuzak: aPTT'yi primer hemostaz testi sanmak.",
  "aPTT = İÇ yol.")

F(14, "Primer hemostazı (özellikle trombosit fonksiyonu)",
  "Kanama zamanı esas olarak aşağıdakilerden hangisini değerlendirir?",
  ["Primer hemostazı (özellikle trombosit fonksiyonu)", "Ekstrinsik yolu", "İntrinsik yolu", "Ortak yolu", "Fibrin çapraz bağlanmasını"],
  "**Kanama zamanı: Primer hemostazı (özellikle trombosit fonksiyonu) değerlendirir.**",
  ["Ekstrinsik yolu PT değerlendirir",
   "İntrinsik yolu aPTT değerlendirir",
   "Ortak yol PT ve aPTT'de birlikte değerlendirilir",
   "Çapraz bağlanma kanama zamanıyla ölçülmez"],
  "Tuzak: 'Kanama zamanı' ile 'pıhtılaşma zamanı'nı karıştırmak.",
  "KANAMA zamanı = TROMBOSİT (primer).")

F(14, "Primer hemostazın önemli bir bileşeni",
  "Trombosit sayısı hemostaz değerlendirmesinde esas olarak neyi yansıtır?",
  ["Primer hemostazın önemli bir bileşenini", "Ekstrinsik yolu", "İntrinsik yolu", "Ortak yolu", "Fibrinolizi"],
  "**Trombosit sayısı: Primer hemostazın önemli bir bileşeni.**",
  ["Ekstrinsik yol PT ile değerlendirilir",
   "İntrinsik yol aPTT ile değerlendirilir",
   "Ortak yol faktörleri PT/aPTT ile değerlendirilir",
   "Fibrinoliz trombosit sayısıyla değerlendirilmez"],
  "Tuzak: Trombosit sayısının normal olmasını 'trombosit fonksiyonu normal' sanmak (vWH'da sayı normal, fonksiyon bozuk).",
  "Sayı ≠ fonksiyon. Sayı normal olsa da kanama zamanı uzayabilir.")

F(14, "Kanama zamanı günümüzde rutin olarak pek kullanılmıyor; yerini büyük ölçüde PFA-100/PFA-200 testleri",
  "Günümüzde kanama zamanı testinin yerini büyük ölçüde alan test aşağıdakilerden hangisidir?",
  ["PFA-100/PFA-200", "PT/INR", "aPTT", "Trombosit sayısı", "Fibrinojen düzeyi"],
  "**Kanama zamanı günümüzde rutin olarak pek kullanılmıyor; yerini büyük ölçüde PFA-100/PFA-200 testleri aldı.**",
  ["PT/INR sekonder hemostaz (ekstrinsik) testidir",
   "aPTT sekonder hemostaz (intrinsik) testidir",
   "Trombosit sayısı fonksiyonu göstermez",
   "Fibrinojen ortak yol substratıdır"],
  "Tuzak: Kanama zamanının yerini PT'nin aldığını düşünmek.",
  "Kanama zamanı → PFA (Platelet Function Analyzer).")

F(14, "Bu testler; trombosit adezyon/agregasyonu ve von Willebrand faktörünün fonksiyonunu",
  "PFA-100/200 testleri aşağıdakilerden hangisini değerlendirmek için kullanılır?",
  ["Trombosit adezyon/agregasyonu ve vWF fonksiyonunu",
   "Ekstrinsik yol faktörlerini",
   "İntrinsik yol faktörlerini",
   "Fibrinolitik aktiviteyi",
   "Vitamin K düzeyini"],
  "**PFA-100/200 testleri trombosit adezyon/agregasyonu ve von Willebrand faktörünün fonksiyonunu değerlendirmek için kullanılır.**",
  ["Ekstrinsik yolu PT değerlendirir",
   "İntrinsik yolu aPTT değerlendirir",
   "Fibrinoliz PFA ile değerlendirilmez",
   "Vitamin K düzeyi PFA ile ölçülmez (PT dolaylı yansıtır)"],
  "Tuzak: PFA'yı koagülasyon faktörü testi sanmak.",
  "PFA = trombosit + vWF (primer hemostaz).")

F(14, "Esas olarak neyi değerlendirir?",
  "Hemostaz testleri ve değerlendirdikleri alanlar ile ilgili aşağıdaki eşleştirmelerden hangisi yanlıştır?",
  ["aPTT – ekstrinsik ve ortak yol",
   "PT/INR – ekstrinsik ve ortak yol",
   "Kanama zamanı – primer hemostaz",
   "PFA-100/200 – trombosit adezyon/agregasyonu",
   "Trombosit sayısı – primer hemostazın bileşeni"],
  "**PT/INR ekstrinsik + ortak yolu; aPTT intrinsik + ortak yolu değerlendirir.** Kanama zamanı ve PFA primer hemostaz testleridir.",
  ["PT/INR eşleştirmesi doğrudur",
   "Kanama zamanı eşleştirmesi doğrudur",
   "PFA eşleştirmesi doğrudur",
   "Trombosit sayısı eşleştirmesi doğrudur"],
  "Tuzak: PT ile aPTT'nin yollarını yer değiştirmek.",
  "PT dış, aPTT iç; ikisi de ortak yolu görür.")

F(14, "İntrinsik + ortak yol → sekonder hemostaz",
  "Aşağıdaki testlerden hangisi sekonder hemostazı değerlendiren testlerdendir?",
  ["aPTT", "Kanama zamanı", "PFA-100", "Trombosit sayısı", "PFA-200"],
  "**PT/INR ve aPTT sekonder hemostazı değerlendirir;** trombosit sayısı, kanama zamanı ve PFA-100/200 primer hemostazla ilgilidir.",
  ["Kanama zamanı primer hemostazı değerlendirir",
   "PFA-100 trombosit fonksiyonunu değerlendirir",
   "Trombosit sayısı primer hemostazın bileşenidir",
   "PFA-200 trombosit fonksiyonunu değerlendirir"],
  "Tuzak: Tüm 'zaman' testlerini aynı gruba koymak.",
  "Sekonder = PT + aPTT; primer = trombosit sayısı + kanama zamanı + PFA.")

F(14, "Primer hemostazı (özellikle trombosit fonksiyonu)",
  "Hemostaz testleri ile ilgili;\nI. PT/INR ekstrinsik ve ortak yolu değerlendirir.\nII. aPTT intrinsik ve ortak yolu değerlendirir.\nIII. Kanama zamanı primer hemostazı değerlendirir.\nIV. PFA-100/200 vWF fonksiyonunu değerlendirmede kullanılır.\nifadelerinden hangileri doğrudur?",
  ["I ve II", "III ve IV", "I, II ve III", "II, III ve IV", "I, II, III ve IV"],
  "**PT/INR: ekstrinsik + ortak yol; aPTT: intrinsik + ortak yol; kanama zamanı: primer hemostaz; PFA-100/200: trombosit adezyon/agregasyonu ve vWF fonksiyonu.** Dördü de doğrudur.",
  {"A": "III ve IV de doğrudur", "B": "I ve II de doğrudur", "C": "IV de doğrudur", "D": "I de doğrudur"},
  "Tuzak: PFA'nın vWF'yi de değerlendirdiğini atlamak.",
  "Tablo ezberi: PT dış, aPTT iç, KZ ve PFA trombosit.",
  a="E", shuf=False)

P(14, "PT/INR",
  "PT/INR hangi yolu değerlendirir?",
  ["Ekstrinsik + ortak", "İntrinsik + ortak", "Yalnız intrinsik", "Primer hemostaz", "Fibrinoliz"],
  "**PT/INR: Ekstrinsik + ortak koagülasyon yolu.**", "PT = dış.")

P(14, "İntrinsik + ortak yol → sekonder hemostaz",
  "aPTT hangi yolu değerlendirir?",
  ["İntrinsik + ortak", "Ekstrinsik + ortak", "Yalnız ekstrinsik", "Primer hemostaz", "Fibrinoliz"],
  "**aPTT: İntrinsik + ortak yol.**", "aPTT = iç.")

P(14, "Kanama zamanı",
  "Kanama zamanı neyi değerlendirir?",
  ["Primer hemostaz (trombosit fonksiyonu)", "Ekstrinsik yol", "İntrinsik yol", "Ortak yol", "Fibrinoliz"],
  "**Kanama zamanı: Primer hemostazı (özellikle trombosit fonksiyonu) değerlendirir.**", "Kanama zamanı = trombosit.")

P(14, "PFA-100/200",
  "Kanama zamanının yerini alan test hangisidir?",
  ["PFA-100/200", "PT", "aPTT", "INR", "Trombin zamanı"],
  "**Kanama zamanının yerini büyük ölçüde PFA-100/PFA-200 testleri aldı.**", "KZ → PFA.")

P(15, "Nedeni: Faktör VIII eksikliği",
  "Hemofili A'da eksik olan faktör hangisidir?",
  ["Faktör VIII", "Faktör IX", "Faktör VII", "vWF", "Faktör XI"],
  "**Hemofili A – Nedeni: Faktör VIII eksikliği.**", "A = 8.")

P(15, "Kalıtım: X’e bağlı resesif",
  "Hemofili A'nın kalıtımı nasıldır?",
  ["X'e bağlı resesif", "Otozomal dominant", "Otozomal resesif", "X'e bağlı dominant", "Y'ye bağlı"],
  "**Kalıtım: X'e bağlı resesif → Erkeklerde görülür.**", "Anne taşır, oğul hasta.")

P(15, "kanaması daha karakteristik, fakat mukozal kanama da olabilir.",
  "Eklem içi kanama hangi hemostaz bozukluğunda daha karakteristiktir?",
  ["Sekonder", "Primer", "Fibrinolitik", "Vasküler", "Hiçbiri"],
  "**Sekonder hemostaz → hematom, eklem içi kanama, derin doku kanaması daha karakteristik.**", "Derin = sekonder.")

P(15, "burun kanaması daha karakteristik;",
  "Peteşi ve burun kanaması hangi hemostaz bozukluğunda daha karakteristiktir?",
  ["Primer", "Sekonder", "Fibrinolitik", "Ortak yol", "İntrinsik yol"],
  "**Primer hemostaz bozukluğu → peteşi, purpura, mukozal kanama, burun kanaması daha karakteristik.**", "Yüzey = primer.")

P(16, "Hemofili A X’e bağlı resesif bir hastalıktır.",
  "Hemofili A'da taşıyıcı genellikle kimdir?",
  ["Anne", "Baba", "Erkek kardeş", "Baba tarafı dede", "Oğul"],
  "**Hemofili hastalarının çoğu erkektir, taşıyıcı olanlar ise genellikle annedir.**", "Taşıyıcı ANNE.")

P(17, "Trombosit sayısı ve fonksiyonu normal.",
  "Hemofili A'da trombosit sayısı nasıldır?",
  ["Normal", "Azalmış", "Artmış", "Fonksiyonu bozuk", "Ölçülemez"],
  "**Hemofili A'da trombosit sayısı ve fonksiyonu normal.**", "Hemofili = faktör sorunu, trombosit normal.")
