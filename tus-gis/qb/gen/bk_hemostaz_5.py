# s.18-20 vaka 2: warfarin + vitamin K eksikliği
V2 = ("68 yaşında erkek, 2 haftadır diş fırçalarken diş eti kanaması, aralıklı burun kanaması ve bugün başlayan melena ile başvuruyor. "
      "Atriyal fibrilasyon nedeniyle 6 aydır warfarin kullanıyor; son zamanlarda iştahsız ve yeşil yapraklı sebze yemiyor. "
      "PT 30 sn (N: 11–14), aPTT hafif uzamış, trombosit 220.000/mm³, fibrinojen normal, karaciğer fonksiyon testleri hafif bozuk.")

F(19, "Warfarin ilişkili kanama + Vitamin K eksikliği",
  V2 + "\nBu hasta için en olası tanı aşağıdakilerden hangisidir?",
  ["Warfarin ilişkili kanama ve vitamin K eksikliği", "Hemofili A", "von Willebrand hastalığı", "Primer trombosit fonksiyon bozukluğu", "Faktör XIII eksikliği"],
  "**PT ciddi uzamış, aPTT hafif uzamış → Warfarin doz aşımı ve/veya vitamin K eksikliği düşünülür. Kesin Tanı: Warfarin ilişkili kanama + Vitamin K eksikliği.**",
  ["Hemofili A'da PT normal, aPTT belirgin uzundur",
   "vWH'da PT normaldir; kanama zamanı uzar",
   "Trombosit bozukluğunda PT/aPTT uzamaz",
   "XIII eksikliği PT/aPTT'yi uzatmaz; slaytta bu tablo yoktur"],
  "Tuzak: Mukozal kanama görüp primer hemostaz bozukluğu sanmak; burada PT belirgin uzundur.",
  "Warfarin + yeşil sebze yok = K vitamini ÇİFT DARBE → PT ↑↑.")

F(19, "Warfarin, vitamin K antagonisti olduğundan; eksiklik ve ilaç bir araya gelince faktör II, VII, IX, X sentezi",
  V2 + "\nBu hastada koagülasyonun bozulma mekanizması aşağıdakilerden hangisidir?",
  ["Faktör II, VII, IX, X sentezinin azalması",
   "Faktör VIII'in plazmada stabil kalamaması",
   "Trombositlerin endotele yapışamaması",
   "Fibrinojenin trombinle fibrine dönüşememesi",
   "Antitrombin aktivitesinin artması"],
  "**Warfarin vitamin K antagonisti olduğundan; eksiklik ve ilaç bir araya gelince faktör II, VII, IX, X sentezi azalır → koagülasyon bozulur.**",
  ["F-VIII'in stabil kalamaması vWH mekanizmasıdır",
   "Adezyon bozukluğu primer hemostaz/vWF ile ilgilidir",
   "Fibrinojen normaldir",
   "Warfarin antitrombine etki etmez"],
  "Tuzak: Warfarini trombin inhibitörü sanmak.",
  "Warfarin = K vitamini düşmanı → 1972 faktörleri düşer.")

F(19, "Warfarin, vitamin K antagonisti olduğundan;",
  "Warfarinin antikoagülan etkisi aşağıdakilerden hangisine dayanır?",
  ["Vitamin K antagonisti olmasına", "Antitrombini güçlendirmesine", "Kalsiyumu şelatlamasına", "Plazminojeni aktive etmesine", "Trombosit agregasyonunu inhibe etmesine"],
  "**Warfarin, vitamin K antagonisti olduğundan faktör II, VII, IX, X sentezini azaltır.**",
  ["Antitrombini heparin güçlendirir",
   "Kalsiyumu sitrat/EDTA şelatlar",
   "Plazminojen aktivasyonu fibrinolizdir",
   "Trombosit agregasyonu inhibisyonu slaytta warfarin mekanizması değildir"],
  "Tuzak: Warfarin ile heparinin mekanizmalarını karıştırmak.",
  "WARfarin = K vitaminiyle WAR (savaş).")

F(18, "son zamanlarda iştahsızlık ve yeşil yapraklı sebzeleri yememeye",
  V2 + "\nÖyküdeki hangi bulgu vitamin K eksikliğini düşündürür?",
  ["Yeşil yapraklı sebzeleri yememesi", "Beta bloker kullanması", "Atriyal fibrilasyon tanısı", "68 yaşında olması", "Karında hassasiyet olmaması"],
  "**Son zamanlarda iştahsızlık ve yeşil yapraklı sebzeleri yememeye başlamış;** diyetle K vitamini alımı azalınca warfarin etkisi artar ve vitamin K eksikliği gelişir.",
  ["Beta bloker hipertansiyon içindir; K vitaminiyle ilgisi yok",
   "AF warfarin kullanım nedenidir",
   "Yaş tek başına eksiklik nedeni değildir",
   "Karın muayenesi K vitamini durumunu göstermez"],
  "Tuzak: İlacı (warfarin) eksiklik nedeni sanıp diyetteki ipucunu kaçırmak.",
  "Yeşil yaprak = K vitamini deposu.")

F(19, "PT ciddi uzamış, aPTT hafif uzamış.",
  V2 + "\nBu hastanın koagülasyon testlerinde beklenen tablo aşağıdakilerden hangisidir?",
  ["PT belirgin uzun, aPTT hafif uzun",
   "PT normal, aPTT belirgin uzun",
   "PT ve aPTT normal, kanama zamanı uzun",
   "PT hafif uzun, aPTT belirgin uzun",
   "PT ve aPTT normal, trombosit düşük"],
  "**PT ciddi uzamış, aPTT hafif uzamış → Warfarin doz aşımı ve/veya vitamin K eksikliği düşünülür.**",
  ["Bu tablo hemofili A'ya uyar",
   "Bu tablo primer hemostaz bozukluğuna uyar",
   "K vitamini eksikliğinde önce ve daha belirgin PT uzar",
   "Trombosit sayısı normaldir"],
  "Tuzak: K vitamini faktörlerinden üçü (II, IX, X) aPTT'yi de etkiler diye aPTT'nin daha çok uzayacağını sanmak.",
  "K vitamini eksikliğinde PT önce ve en çok uzar (F-VII en kısa ömürlü).")

F(20, "Faktör VII, ekstrinsik yolda görev alır ve yarı ömrü en kısa olan faktördür (~6 saat).",
  "Warfarin kullanımı veya vitamin K eksikliğinde PT'nin aPTT'ye göre daha erken ve belirgin uzamasının nedeni aşağıdakilerden hangisidir?",
  ["Faktör VII'nin yarı ömrünün en kısa olması",
   "Faktör VIII'in K vitamini bağımlı olması",
   "aPTT'nin vitamin K faktörlerini hiç ölçmemesi",
   "Fibrinojenin K vitamini bağımlı olması",
   "Faktör IX'un yarı ömrünün en kısa olması"],
  "**Faktör VII, ekstrinsik yolda görev alır ve yarı ömrü en kısa olan faktördür; warfarin ya da vitamin K eksikliğinde ilk düşen faktör VII olur → bu da ilk olarak PT'yi uzatır.**",
  ["F-VIII K vitamini bağımlı değildir",
   "aPTT, IX ve X düzeyleri belirgin düşerse uzar",
   "Fibrinojen K vitamini bağımlı değildir",
   "En kısa yarı ömürlü olan VII'dir, IX değil"],
  "Tuzak: aPTT'nin K vitamini faktörlerinden hiç etkilenmediğini sanmak; IX ve X düşerse o da uzar.",
  "7 = en kısa ömür = ilk düşen = PT ilk uzar.")

F(20, "aPTT ise ancak faktör IX veya X düzeyleri belirgin düşerse uzar.",
  "Vitamin K eksikliğinde aPTT'nin uzaması için hangi faktörlerin belirgin düşmesi gerekir?",
  ["Faktör IX veya X", "Faktör VII veya VIII", "Faktör XII veya XI", "Faktör V veya VIII", "Fibrinojen veya XIII"],
  "**aPTT ise ancak faktör IX veya X düzeyleri belirgin düşerse uzar.** Bu yüzden vitamin K eksikliğinde aPTT geç ve hafif uzar.",
  ["VII aPTT'de değil PT'de değerlendirilir; VIII K vitamini bağımlı değildir",
   "XII ve XI K vitamini bağımlı değildir",
   "V ve VIII K vitamini bağımlı değildir",
   "Fibrinojen ve XIII K vitamini bağımlı değildir"],
  "Tuzak: aPTT'yi etkileyen ama K vitamini bağımlı olmayan faktörleri seçmek.",
  "K vitamini faktörleri aPTT'de: 9 ve 10 (+2).")

F(20, "Faktör VII, plazmada en kısa yarı ömre sahip vitamin K bağımlı koagülasyon faktörüdür (~4–6 saat).",
  "Plazmada en kısa yarı ömre sahip vitamin K bağımlı koagülasyon faktörü aşağıdakilerden hangisidir?",
  ["Faktör VII", "Faktör II", "Faktör IX", "Faktör X", "Protein S"],
  "**Faktör VII, plazmada en kısa yarı ömre sahip vitamin K bağımlı koagülasyon faktörüdür.** Bu nedenle vitamin K eksikliğinde ilk düşen faktördür.",
  ["Protrombin (II) daha uzun ömürlüdür",
   "IX daha uzun ömürlüdür",
   "X daha uzun ömürlüdür",
   "Protein S bir antikoagülandır; slaytta en kısa ömürlü olarak verilmez"],
  "Tuzak: Protrombini 'ilk' faktör olduğu için seçmek.",
  "7 = 'kısa ömürlü kelebek'.")

F(20, "Gammakarboksilasyon işlemi yapılamaz → faktörler kararsız hale gelir.",
  "Vitamin K eksikliğinde koagülasyon faktörlerinde ortaya çıkan temel sorun aşağıdakilerden hangisidir?",
  ["Gamma-karboksilasyon yapılamaması", "Hidroksilasyon yapılamaması", "Faktörlerin aşırı karboksillenmesi", "Fosforilasyon yapılamaması", "Faktörlerin karaciğerde hiç transkripsiyonunun olmaması"],
  "**Vitamin K eksikliğinde gammakarboksilasyon işlemi yapılamaz → faktörler kararsız hale gelir;** bu bozulma en hızlı Faktör VII'de kendini gösterir.",
  ["Hidroksilasyon C vitamini ile ilişkilidir",
   "Sorun eksik karboksilasyondur",
   "Fosforilasyon K vitamininin işi değildir",
   "Sentez devam eder ama karboksilasyon eksik kalır"],
  "Tuzak: Faktörlerin hiç sentezlenmediğini sanmak; sorun karboksilasyondadır.",
  "K yok → Gla yok → faktör 'kararsız'.")

F(20, "Bu, vitamin K eksikliğinin erken göstergesi olarak klinikte kullanılır.",
  "Vitamin K eksikliğinin erken göstergesi olarak klinikte kullanılan test aşağıdakilerden hangisidir?",
  ["PT", "aPTT", "Kanama zamanı", "PFA-100", "Trombosit sayısı"],
  "**Erken dönemde PT uzar (çünkü PT, faktör VII düzeyine duyarlıdır); bu, vitamin K eksikliğinin erken göstergesi olarak klinikte kullanılır.**",
  ["aPTT daha geç ve hafif uzar",
   "Kanama zamanı primer hemostaz testidir",
   "PFA trombosit/vWF fonksiyonunu değerlendirir",
   "Trombosit sayısı vitamin K ile ilgili değildir"],
  "Tuzak: aPTT'yi seçmek.",
  "K vitamini takibi = PT/INR.")

F(20, "Warfarin ya da vitamin K eksikliğinde ilk düşen faktör VII olur → bu da ilk olarak PT'yi uzatır.",
  "Warfarin tedavisine başlanan bir hastada ilk düşmesi beklenen koagülasyon faktörü aşağıdakilerden hangisidir?",
  ["Faktör VII", "Faktör II", "Faktör IX", "Faktör X", "Faktör VIII"],
  "**Warfarin ya da vitamin K eksikliğinde ilk düşen faktör VII olur → bu da ilk olarak PT'yi uzatır.**",
  ["II'nin yarı ömrü daha uzundur",
   "IX'un yarı ömrü daha uzundur",
   "X'un yarı ömrü daha uzundur",
   "VIII K vitamini bağımlı değildir"],
  "Tuzak: 'Protrombin zamanı' adından dolayı ilk düşenin protrombin olduğunu sanmak.",
  "İlk düşen = 7.")

F(20, "PT (Prothrombin Time), özellikle ekstrinsik yolu ve ortak yolu değerlendirir.",
  V2 + "\nBu hastada PT'nin aPTT'ye göre daha fazla uzaması ile ilgili;\nI. Faktör VII ekstrinsik yoldadır.\nII. Faktör VII en kısa yarı ömürlü vitamin K bağımlı faktördür.\nIII. Faktör VIII düzeyi düşmüştür.\nifadelerinden hangileri açıklamada yer alır?",
  ["Yalnız I", "Yalnız III", "I ve II", "II ve III", "I, II ve III"],
  "**Faktör VII, ekstrinsik yolda görev alır ve yarı ömrü en kısa olan faktördür; warfarin ya da vitamin K eksikliğinde ilk düşen faktör VII olur → ilk olarak PT uzar.** F-VIII K vitamini bağımlı değildir.",
  {"A": "II de açıklamanın parçasıdır", "B": "III yanlıştır",
   "D": "III açıklamada yer almaz", "E": "III yanlıştır"},
  "Tuzak: F-VIII'i K vitamini bağımlı sanmak.",
  "PT ↑↑ = 7 ekstrinsik + 7 kısa ömür.",
  a="C", shuf=False)

F(19, "Warfarin doz aşımı ve/veya vitamin K eksikliği düşünülür.",
  "Hafif aPTT uzamasıyla birlikte PT'nin belirgin uzadığı bir hastada öncelikle düşünülmesi gerekenler aşağıdakilerden hangisidir?",
  ["Warfarin doz aşımı ve/veya vitamin K eksikliği",
   "Hemofili A",
   "von Willebrand hastalığı tip 1",
   "Trombosit fonksiyon bozukluğu",
   "Protein S eksikliği"],
  "**PT ciddi uzamış, aPTT hafif uzamış → Warfarin doz aşımı ve/veya vitamin K eksikliği düşünülür.**",
  ["Hemofili A'da PT normaldir",
   "vWH'da PT normaldir",
   "Trombosit bozukluğunda PT/aPTT normaldir",
   "Protein S eksikliği kanama değil pıhtılaşma eğilimi yapar"],
  "Tuzak: Uzun PT'yi intrinsik yol bozukluğu sanmak.",
  "PT ↑↑ + aPTT ↑ = K vitamini sorunu.")

F(19, "Karaciğer fonksiyon testleri",
  V2 + "\nBu hastada karaciğer fonksiyon testlerinin bozuk olmasının koagülasyonla ilişkisi aşağıdakilerden hangisidir?",
  ["K vitamini bağımlı faktörler karaciğerde sentezlenir",
   "vWF karaciğerde depolanır",
   "Trombositler karaciğerde yapılır",
   "Plazmin karaciğerde aktive olur",
   "Kalsiyum karaciğerde şelatlanır"],
  "**K vitamini, karaciğerde sentezlenen faktörlerin (II, VII, IX, X) γ-karboksilasyonunu sağlar;** karaciğer fonksiyon bozukluğu bu faktörlerin yapımını da etkiler.",
  ["vWF'nin karaciğerle ilişkisi slaytta verilmez",
   "Trombositler kemik iliğinde yapılır",
   "Plazminojen aktivasyonu slaytta karaciğerle ilişkilendirilmez",
   "Kalsiyum şelasyonu laboratuvarda EDTA/sitratla yapılır"],
  "Tuzak: Karaciğer bulgusunu tesadüfi saymak.",
  "Karaciğer = faktör fabrikası.")

F(18, "peteşiler (deride görülen kırmızı-mor renkli küçük kanama odakları).",
  "Deride görülen kırmızı-mor renkli küçük kanama odakları için kullanılan terim aşağıdakilerden hangisidir?",
  ["Peteşi", "Hematom", "Hemartroz", "Melena", "Ekimoz"],
  "**Peteşiler: deride görülen kırmızı-mor renkli küçük kanama odakları.**",
  ["Hematom doku içinde kan birikimidir (derin)",
   "Hemartroz eklem içi kanamadır",
   "Melena siyah dışkıdır (üst GİS kanaması)",
   "Ekimoz daha geniş morarmadır"],
  "Tuzak: Ekimoz ile peteşiyi karıştırmak.",
  "Peteşi = iğne ucu; ekimoz = morluk.")

F(18, "Başvuru Nedeni: Diş eti kanaması ve dışkıda siyahlık (melena)",
  "Dışkıda siyahlık için kullanılan terim aşağıdakilerden hangisidir?",
  ["Melena", "Hematokezya", "Hematemez", "Hemoptizi", "Hematüri"],
  "**Başvuru nedeni: Diş eti kanaması ve dışkıda siyahlık (melena).**",
  ["Hematokezya rektumdan taze kan gelmesidir",
   "Hematemez kan kusmadır",
   "Hemoptizi kan tükürmedir",
   "Hematüri idrarda kandır"],
  "Tuzak: Hematokezya ile melenayı karıştırmak.",
  "MELena = MELanin gibi KARA.")

P(19, "Warfarin, vitamin K antagonisti olduğundan;",
  "Warfarin neyin antagonistidir?",
  ["Vitamin K", "Antitrombin", "Kalsiyum", "Plazmin", "vWF"],
  "**Warfarin, vitamin K antagonistidir.**", "Warfarin ↔ K.")

P(20, "Vitamin K bağımlı faktörler: Faktör II, VII, IX, X",
  "Vitamin K bağımlı faktörler hangileridir?",
  ["II, VII, IX, X", "V, VIII, XI, XII", "I, V, VIII, XIII", "VII, VIII, IX, XI", "II, V, VII, X"],
  "**Vitamin K bağımlı faktörler: Faktör II, VII, IX, X.**", "1972.")

P(20, "yarı ömrü en kısa olan faktördür (~6 saat).",
  "Yarı ömrü en kısa vitamin K bağımlı faktör hangisidir?",
  ["Faktör VII", "Faktör II", "Faktör IX", "Faktör X", "Protein C"],
  "**Faktör VII yarı ömrü en kısa olan faktördür.**", "7 = kısa ömür.")

P(20, "Erken dönemde PT uzar (çünkü PT, faktör VII düzeyine duyarlıdır).",
  "Vitamin K eksikliğinde ilk uzayan test hangisidir?",
  ["PT", "aPTT", "Kanama zamanı", "PFA-100", "Trombosit sayısı"],
  "**Erken dönemde PT uzar (çünkü PT, faktör VII düzeyine duyarlıdır).**", "K eksik → PT.")

P(19, "PT ciddi uzamış, aPTT hafif uzamış.",
  "Warfarin doz aşımında hangi test daha belirgin uzar?",
  ["PT", "aPTT", "Kanama zamanı", "PFA", "Trombosit sayısı"],
  "**PT ciddi uzamış, aPTT hafif uzamış.**", "Warfarin → PT.")

P(20, "Bu bozulma, en hızlı şekilde Faktör VII’de kendini gösterir.",
  "Vitamin K eksikliği en hızlı hangi faktörde kendini gösterir?",
  ["Faktör VII", "Faktör X", "Faktör IX", "Faktör II", "Faktör VIII"],
  "**Bu bozulma, en hızlı şekilde Faktör VII'de kendini gösterir.**", "İlk 7 düşer.")

P(18, "Son 6 aydır warfarin kullanıyor (atriyal fibrilasyon nedeniyle).",
  "Vaka 2'deki hasta warfarini hangi nedenle kullanıyor?",
  ["Atriyal fibrilasyon", "Hipertansiyon", "Hemofili", "Derin ven trombozu", "Kalp yetmezliği"],
  "**Son 6 aydır warfarin kullanıyor (atriyal fibrilasyon nedeniyle).**", "AF → warfarin.")
