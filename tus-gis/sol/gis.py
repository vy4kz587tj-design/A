# -*- coding: utf-8 -*-
# TUS 2026 Temel Bilimler → "Gastrointestinal Sistem ve Metabolizma Ders Kurulu" (Arel Dönem II) ile ilgili 38 soru.
# Seçim ölçütü: GİS organları/damar-sinirleri, GİS histoloji-fizyolojisi, kurulun biyokimyası (ara metabolizma),
# GİS enfeksiyonları + kurul sınavında yer alan immünoloji, GİS patolojisi ve farmakolojisi.
# exp/oe: **kalın** işaretli. ss: kitap/komite sayfası (sonradan eklenir). kw: SS araması için anahtar terimler.
import importlib.util, os
_sp = importlib.util.spec_from_file_location("anat", os.path.join(os.path.dirname(__file__), "anatomi.py"))
_an = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_an)

# Gastrointestinal Sistem komitesi — yalnız komite dersleri (Anatomi, Histoloji, Embriyoloji, Fizyoloji, Biyokimya/Metabolizma).
# Mikrobiyoloji/Patoloji/Farmakoloji bu komiteye girmez; S11 (üriner) ve S28 (hematoloji) GİS dışı olduğu için alınmadı.
SECTIONS = [("Anatomi", [3, 8, 9, 10, 12]),
            ("Histoloji ve Embriyoloji", [19]),
            ("Fizyoloji", [22]),
            ("Biyokimya (Metabolizma)", [29, 30, 32, 33, 35, 36, 37, 38, 42, 44, 46])]

SOL = {n: dict(_an.SOL[n]) for n in (3, 8, 9, 10, 11, 12)}

SOL.update({
19: dict(
 exp="Tekrarlayan **gastrik + duodenal ülser**, **ishal** ve **steatore** üçlüsü **Zollinger-Ellison sendromunu (gastrinoma)** düşündürür. Gastrin normalde **antrum ve duodenumdaki G hücrelerinden** salınır; gastrinomada (çoğu duodenum/pankreas – 'gastrinoma üçgeni') aşırı gastrin parietal hücreleri ve ECL hücrelerini uyarır → aşırı asit → çoklu/atipik ülserler; düşük pH pankreas lipazını inaktive ettiği için **yağlı dışkı** olur. İmmünohistokimyada artmış ifade **gastrin**dir.",
 oe=["Duodenum-jejunum **I hücrelerinden**; safra kesesini kasar, pankreas enzim salgısını artırır; asit/ülser yapmaz.",
     "Duodenum-jejunum **K hücrelerinden**; inkretin, mide asidini **azaltır** (enterogastron) — tablonun tersi.",
     "G hücresi hormonu; gastrinomada artar → ZES (çoklu ülser + ishal + steatore).",
     "Duodenum **S hücrelerinden**; bikarbonat salgısını artırır, normalde gastrini baskılar. Gastrinomada **sekretin testi** gastrini paradoksal olarak artırır (tanı testi) ama artan hormon sekretin değildir.",
     "Duodenum **M hücrelerinden**; açlıktaki göç eden motor kompleksi (MMC) başlatır; eritromisin agonistidir."],
 kod="ZES üçlüsü: Ülser (çoklu/atipik) + İshal + Steatore → Gastrin↑ (G hücresi). Tanı: açlık gastrini + sekretin testi.",
 kw=[("gastrin", 3), ("G hücre", 3), ("Zollinger", 4), ("gastrinoma", 4)]),
22: dict(
 exp="Parasempatik sistem ('dinlen ve sindir') ACh ile **motiliteyi ve salgıları artırır** ama **sfinkterleri gevşetir**. Vagus/pelvik sinirler: tükürük (bol ve sulu), mide asidi (parietal hücre M3 + gastrin), pankreas ekzokrin salgısı ve peristaltizm artar; **internal anal sfinkter (ve AÖS, pilor) gevşer**. Sfinkter tonusunu artıran **sempatik** sistemdir. Bu yüzden internal anal sfinkter tonusunun artması en az olasıdır.",
 oe=["Vagal ACh pankreas asiner hücrelerinden enzim salgısını artırır (sefalik/gastrik faz).",
     "Parasempatik uyarı internal anal sfinkteri **gevşetir**; tonusu artıran sempatiktir.",
     "ACh miyenterik pleksus üzerinden peristaltizmi ve motiliteyi artırır.",
     "Parasempatik → bol, sulu (seröz) tükürük; sempatik → az, viskoz tükürük.",
     "Vagus parietal hücreyi doğrudan (ACh–M3) ve G hücresi üzerinden (GRP) uyarır → asit artar."],
 kod="Parasempatik: salgı↑ motilite↑ SFİNKTER↓ (gevşer). Sempatik: sfinkteri kasar, motiliteyi azaltır.",
 kw=[("parasempatik", 3), ("sfinkter", 2), ("internal anal", 3), ("asetilkolin", 1), ("gevşe", 2)]),
28: dict(
 exp="Pıhtılaşma faktörlerinin çoğu (**fibrinojen-I, protrombin-II, V, VII, IX, X, XI, XII, XIII**) **hepatositlerde** sentezlenir; II-VII-IX-X ayrıca **K vitaminine bağımlıdır**. **Faktör III (doku faktörü, tromboplastin)** ise bir membran glikoproteinidir ve **subendotelyal fibroblastlar, düz kas hücreleri**, aktive monosit/endotel tarafından eksprese edilir; karaciğer dışı kaynaklıdır ve ekstrinsik yolu FVIIa ile başlatır.",
 oe=["Fibrinojen hepatositlerde yapılır; akut faz reaktanıdır.",
     "Doku faktörü subendotelyal hücrelerin yüzeyindedir; karaciğer dışı kaynaklıdır.",
     "FIX hepatositlerde yapılır; K vitamini bağımlıdır (eksikliği hemofili B).",
     "Protrombin hepatositlerde yapılır; K vitamini bağımlıdır.",
     "FV esas olarak hepatositlerde yapılır (bir kısmı trombosit α-granüllerinde depolanır)."],
 kod="K vitamini bağımlı '10-9-7-2' (X, IX, VII, II) + protein C/S. Karaciğer DIŞI kaynaklı: doku faktörü (III); vWF endotel/megakaryosit.",
 kw=[("doku faktörü", 3), ("tromboplastin", 2), ("faktör III", 3), ("karaciğer", 1), ("subendotel", 2)]),
29: dict(
 exp="**Kısa açlık toleransı + hipoglisemi + hepatomegali + laktik asidoz + hiperürisemi** (ince kol-bacak, 'bebek yüzü') = **von Gierke hastalığı (GSD tip Ia)**: **glukoz-6-fosfataz** eksikliği. Bu ER enzimi hem **glikojenolizin hem glukoneogenezin son basamağıdır**; karaciğer serbest glukoz veremez → açlık hipoglisemisi. Biriken G6P glikolize kayar → **laktat**; laktat ürat atılımıyla yarışır ve ATP/Pi düşüşü pürin yıkımını artırır → **hiperürisemi**; ayrıca hiperlipidemi görülür.",
 oe=["Metakromatik lökodistrofi (sülfatid birikimi); nörolojik gerileme yapar, hipoglisemi yapmaz.",
     "Pompe (GSD II, lizozomal asit maltaz); kardiyomegali ve hipotoni, kan şekeri normaldir.",
     "Fenilketonüri; mental gerilik, küf kokusu, açık ten; hipoglisemi/laktik asidoz yok.",
     "von Gierke: glukoz-6-fosfataz eksikliği.",
     "Sitrülinemi (üre döngüsü); hiperamonyemi, kusma, letarji; tablo uymaz."],
 kod="von Gierke 'HİLA': Hipoglisemi, hepatomegali, İ (hiperürisemi), Laktik asidoz (+ hiperlipidemi).",
 kw=[("glukoz-6-fosfataz", 4), ("von gierke", 4), ("glikojen depo", 2), ("laktik asidoz", 2), ("hiperürisemi", 2)]),
30: dict(
 exp="Proton gradiyentini bozup elektron taşınmasını engellemeyen ajanlar **ayırıcılardır (uncoupler)**: 2,4-dinitrofenol, termogenin (UCP-1), yüksek doz salisilat. Protonları ATP sentazı atlayarak matrikse geri taşırlar → **elektron taşınması ve O₂ tüketimi sürer (hatta artar)** ama **ATP sentezi azalır**; enerji **ısı** olarak açığa çıkar (hipertermi).",
 oe=["ATP düşünce glikoliz hızlanır, laktat azalmaz; NAD⁺ birikmesi ayırıcıya özgü değildir.",
     "O₂ tüketimi sürer/artar, ATP sentezi azalır — ayırıcının tanımı.",
     "Elektron taşınmasının azalması ve NADH birikmesi **zincir inhibitörlerinin** (rotenon, siyanür, CO) etkisidir.",
     "Gliserol-3-fosfat mekiği bozulmaz; FMNH₂ birikimi kompleks I inhibisyonunda görülür.",
     "ATP-ADP taşıyıcısının bozulması **atraktilozid** etkisidir; ATP sentezi **azalır**, artmaz."],
 kod="Ayırıcı = 'yakar ama üretmez': O₂ tüketimi ↑, ATP ↓, ısı ↑ (2,4-DNP, termogenin, yüksek doz aspirin).",
 kw=[("ayırıcı", 3), ("uncoupl", 3), ("dinitrofenol", 3), ("termogenin", 3), ("proton gradi", 2)]),
32: dict(
 exp="İnsanda pürin yıkımının son ürünü **ürik asittir** (ksantin oksidaz: hipoksantin → ksantin → ürat). Diğer memelilerde bulunan **ürikaz (ürat oksidaz)**, ürik asidi **çok daha çözünür allantoine** dönüştürür; insanda bu enzim işlevsel değildir. Rekombinant ürikaz (**rasburikaz**, peglotikaz) tümör lizis sendromu ve dirençli gutta kullanılır.",
 oe=["AMP'yi IMP'ye çevirir (NH₃ açığa çıkar); kasta pürin nükleotid döngüsü.",
     "Hipoksantin → ksantin → **ürik asit**; allopurinol/febuksostat hedefi; allantoin yapmaz.",
     "İnozin → hipoksantin, guanozin → guanin; eksikliği T hücre immün yetmezliği yapar.",
     "Ürat → allantoin (çözünür); insanda yok, rasburikaz olarak verilir.",
     "Nükleotitlerden fosfatı uzaklaştırır (AMP → adenozin, IMP → inozin)."],
 kod="İnsanda son ürün ÜRİK ASİT (ürikaz yok). Rasburikaz = rekombinant ürikaz → allantoin.",
 kw=[("ürikaz", 4), ("allantoin", 4), ("ksantin oksidaz", 2), ("ürik asit", 1)]),
33: dict(
 exp="Pirimidinler pürinlerden farklı olarak halka açılarak **çözünür ürünlere** yıkılır: sitozin → urasil → dihidrourasil → β-üreidopropiyonat → **β-alanin** + CO₂ + NH₃. Timin ise **β-aminoizobütirata** yıkılır. β-alanin karnozin, anserin ve koenzim A (pantotenat) yapısına girer.",
 oe=["γ-glutamil bağı glutatyon ve γ-glutamil döngüsünde yer alır; urasilden oluşmaz.",
     "Serinden tRNA üzerinde sentezlenir (21. amino asit).",
     "Üre döngüsünde arginazla argininden oluşur.",
     "Serinden (SHMT) oluşur; pürin halkasının **yapımına** katılır.",
     "Urasilin (ve sitozinin) yıkım ürünüdür."],
 kod="Urasil → β-ALANİN; Timin → β-aminoİZObütirat. Pürin → ürik asit (az çözünür), pirimidin → çözünür ürünler.",
 kw=[("beta-alanin", 4), ("β-alanin", 4), ("urasil", 2), ("pirimidin yıkım", 3), ("aminoizobütirat", 3)]),
35: dict(
 exp="Nörotransmitter öncülü amino asitler: **glutamat → GABA** (glutamat dekarboksilaz, B6; glutamat kendisi uyarıcı NT), **histidin → histamin** (histidin dekarboksilaz), **tirozin → dopamin → noradrenalin → adrenalin**, **triptofan → serotonin → melatonin**. **Valin** dallı zincirli amino asittir; nörotransmitter yapımında kullanılmaz, süksinil-KoA'ya yıkılır (glukojenik; MSUD'de birikir).",
 oe=["Glutamat dekarboksilaz (B6) ile GABA'ya dönüşür; kendisi de uyarıcı NT'dir.",
     "Histidin dekarboksilaz ile histamine dönüşür.",
     "Dopamin, noradrenalin, adrenalin öncülüdür.",
     "Dallı zincirli; NT öncülü değildir, süksinil-KoA'ya yıkılır.",
     "Serotonin ve melatonin öncülüdür (ayrıca niasin)."],
 kod="NT öncülleri 'GHTT': Glutamat→GABA, Histidin→histamin, Tirozin→katekolaminler, Triptofan→serotonin. Val-Leu-İle NT yapmaz.",
 kw=[("GABA", 2), ("histamin", 2), ("serotonin", 2), ("dopamin", 1), ("dekarboksilaz", 2)]),
36: dict(
 exp="Leptin hipotalamusun **arkuat çekirdeğinde** iki yolu birlikte düzenler: **POMC/CART nöronlarını uyarır → α-MSH** (melanokortin-4 reseptörü → tokluk, iştah ↓, enerji harcaması ↑) ve **NPY/AgRP nöronlarını baskılar**. Böylece iştah azalır. Leptin eksikliği/direnci obeziteye yol açar.",
 oe=["POMC'tan oluşur, MC4R üzerinden iştahı **baskılar**; leptin yapımını artırır.",
     "İştah açıcıdır (oreksijenik); leptin **baskılar**.",
     "Mide fundusundan salınan iştah açıcı hormon; yemek öncesi artar, leptinle uyarılmaz.",
     "İleum-kolon **L hücrelerinden** besinle salınan inkretin; leptinle uyarılmaz.",
     "Duodenum **I hücrelerinden** yağ/protein ile salınır; vagal yolla tokluk verir, leptine bağlı değildir."],
 kod="Leptin 'POMC'u Pompalar, NPY'yi Ezer' → α-MSH → MC4R → tokluk. Ghrelin tek iştah açıcı GİS hormonu.",
 kw=[("leptin", 4), ("α-MSH", 3), ("POMC", 3), ("NPY", 2), ("arkuat", 2)]),
37: dict(
 exp="**Gangliozitler** = seramid + oligosakkarit zinciri + **sialik asit (NANA)** içeren **asidik glikosfingolipitlerdir** (GM1, GM2, GM3...); çoğu **N-asetilgalaktozamin** de içerir. Sinir sisteminde boldur; GM2 birikimi **Tay-Sachs** (heksozaminidaz A) hastalığıdır.",
 oe=["Seramid + **fosforilkolin** (fosfosfingolipit), şeker içermez; Niemann-Pick.",
     "Seramid + oligosakkarit + **sialik asit** + GalNAc.",
     "Seramid + oligosakkarit (GalNAc içerebilir) ama **sialik asit yok** (nötral glikosfingolipit); Fabry'de globotriaozilseramid birikir.",
     "Seramid + tek galaktoz (galaktoserebrozit), miyelinde; Krabbe.",
     "Difosfatidilgliserol; mitokondri iç zarı gliserofosfolipiti, seramid içermez."],
 kod="Sialik asit = Gangliozit (asidik). Sialiksiz şekerli: globozit/serebrozit. Fosfokolinli: sfingomiyelin.",
 kw=[("gangliozit", 4), ("sialik asit", 3), ("NANA", 2), ("globozit", 2), ("seramid", 1)]),
38: dict(
 exp="Kontrolsüz tip 1 DM'de **insülin yok, glukagon/katekolamin baskın** → adipositte cAMP ↑ → PKA **hormona duyarlı lipazı (HSL)** fosforile edip aktive eder → **lipoliz ↑** → serbest yağ asidi ↑ → karaciğerde keton cisimleri ↑ (DKA). İnsülin normalde HSL'yi baskılar. İnsülinle uyarılan enzimler (glukokinaz, yağ asidi sentaz, LPL, glikojen sentaz) ise azalır.",
 oe=["İnsülinle **indüklenir**; insülin eksikliğinde azalır.",
     "Lipogenez enzimi; insülinle indüklenir, tip 1 DM'de azalır.",
     "Yağ dokusu LPL'si insülinle artar; eksikliğinde azalır → hipertrigliseridemi.",
     "İnsülin eksikliğinde fosforilasyonla **aktive** olur → lipoliz ↑ → keton ↑.",
     "İnsülin defosforilasyonla aktive eder; glukagon baskın durumda inaktiftir."],
 kod="İnsülin yok → 'HSL serbest': lipoliz↑ → FFA↑ → keton↑ (DKA). LPL↓ → hipertrigliseridemi.",
 kw=[("hormona duyarlı lipaz", 4), ("hormon duyarlı lipaz", 4), ("HSL", 2), ("lipoliz", 2), ("keton", 1)]),
42: dict(
 exp="Normal O₂'de **HIF-1α**, prolil hidroksilaz (PHD) ile hidroksillenir, **VHL** proteinine bağlanıp ubikitinlenir ve proteazomda yıkılır. **Hipokside** HIF-1α stabil kalır, HIF-1β ile birleşip HRE bölgelerine bağlanır → **glikolitik enzimler (heksokinaz, PFK, aldolaz, PK, LDH-A), GLUT1, PDK1**, VEGF ve EPO transkripsiyonu artar (Warburg etkisi).",
 oe=["HIF-1'in **hedef genidir** (anjiyogenez); glikoliz enzimlerini düzenlemez.",
     "Hipokside stabilize olan transkripsiyon faktörü; glikoliz enzimlerini artırır.",
     "Büyüme baskılayıcı/fibrozis-EMT sitokini; hipoksi-glikoliz düzenleyicisi değildir.",
     "VEGF ailesinden anjiyojenik faktör; glikoliz enzimlerini düzenlemez.",
     "Proliferasyon ve anjiyogenez faktörü; glikolitik transkripsiyonun anahtarı değildir."],
 kod="Hipoksi → HIF-1α (O₂ varken PHD + VHL ile yıkılır) → glikoliz enzimleri + GLUT1 + VEGF + EPO.",
 kw=[("HIF", 4), ("hipoksi", 2), ("Warburg", 3), ("glikoliz", 1)]),
44: dict(
 exp="Sfingozin sentezi ER'de başlar: **palmitoil-KoA + serin → 3-ketosfinganin** (serin palmitoiltransferaz; **piridoksal fosfat ve Mn²⁺ gerekir**) → NADPH ile sfinganin → açillenip dihidroseramid → FAD'li desatürazla seramid. Bu yüzden kullanılan element **manganez**dir.",
 oe=["Serin palmitoiltransferaz basamağında PLP ile birlikte gerekir.",
     "Hem, sitokromlar ve Fe-S proteinlerinde; sfingozin sentezinde yok.",
     "Karbonik anhidraz, alkol dehidrogenaz, ALA dehidrataz kofaktörü.",
     "Sitokrom c oksidaz, lizil oksidaz, tirozinaz, Cu/Zn-SOD kofaktörü.",
     "İnsülin etkisini güçlendirir (glukoz tolerans faktörü)."],
 kod="Sfingozin: Serin + Palmitoil-KoA → (PLP + Mn²⁺) 3-ketosfinganin. Mn ayrıca arginaz, piruvat karboksilaz, Mn-SOD'da.",
 kw=[("sfingozin", 3), ("serin palmitoil", 4), ("Mn", 2), ("mangan", 4), ("ketosfinganin", 4)]),
46: dict(
 exp="Koenzim–görev eşleştirmeleri: **KoA** açil taşır, **biotin** karboksilasyon (piruvat karboksilaz, asetil-KoA karboksilaz, propiyonil-KoA karboksilaz), **PLP** transaminasyon, **FAD/FMN** redoks tepkimeleri. **Aldehit (aktif aldehit, 2C birim) transferi** ise **tiamin pirofosfatın (TPP)** işidir (transketolaz, oksidatif dekarboksilasyon). **Lipoik asit** α-ketoasit dehidrogenaz komplekslerinde **açil transferi ve redoks** yapar. Yanlış eşleştirme E.",
 oe=["Doğru: koenzim A açil grubunu taşır.",
     "Doğru: biotin CO₂ taşıyarak karboksilasyon yapar.",
     "Doğru: PLP amino grubu aktarır.",
     "Doğru: FAD/FMN elektron taşır.",
     "Yanlış: aldehit transferi **TPP**'nin görevidir; lipoik asit açil ve elektron taşır."],
 kod="TPP aldehit taşır (transketolaz, dekarboksilasyon); lipoik asit açil + elektron taşır. PDH koenzimleri 'TLCFN': TPP, Lipoat, KoA, FAD, NAD.",
 kw=[("lipoik asit", 4), ("tiamin pirofosfat", 3), ("TPP", 2), ("transketolaz", 2), ("koenzim", 1)]),
48: dict(
 exp="Midede **B hücreli lenfoma (MALT)** + kanama; biyopside **gram negatif kıvrık basil**, **oksidaz, katalaz ve üreaz pozitif** → **Helicobacter pylori**. Güçlü üreaz amonyak üreterek asidi tamponlar (üre nefes testi, CLO testi). Gastrit, peptik ülser, mide adenokarsinomu ve MALT lenfomasıyla ilişkilidir; erken MALT lenfoması eradikasyonla gerileyebilir.",
 oe=["Enterobakter; **oksidaz negatif**, üreaz negatif; tifo etkeni.",
     "Gram **pozitif**, anaerop, sporlu basil; psödomembranöz kolit.",
     "Gram negatif ama **oksidaz negatif**; soğukta üreme, mezenterik lenfadenit (psödoapandisit).",
     "Kıvrık GNB; oksidaz, katalaz ve **üreaz pozitif**; MALT lenfoması ile ilişkili.",
     "Kıvrık GNB, oksidaz/katalaz pozitif ama **üreaz negatif**; enterokolit, Guillain-Barré."],
 kod="Kıvrık GNB + oksidaz/katalaz(+) + ÜREAZ(+) = H. pylori. Campylobacter üreaz(−), 42 °C'de ürer.",
 kw=[("pylori", 4), ("üreaz", 3), ("MALT", 3), ("helicobacter", 4)]),
50: dict(
 exp="**Clostridium perfringens** kanlı agarda **çift hemoliz zonu** yapar: içte **θ toksin (perfringolizin O)** ile tam hemoliz, dışta **α toksin (lesitinaz/fosfolipaz C)** ile eksik hemoliz. Ayrıca yumurta sarılı besiyerinde lesitinaz (**Nagler** testi), sütte 'fırtınalı fermentasyon' yapar; gazlı gangren, gıda zehirlenmesi (ısıtılmış et) ve nekrotizan enterit etkenidir.",
 oe=["Hemoliz yapmaz; CCFA'da sarı buzlu cam koloniler, at ahırı kokusu; toksin A/B.",
     "Kanlı agarda yayılarak üreme (swarming), terminal 'davul tokmağı' spor; tetanospazmin.",
     "İç θ (tam) + dış α (eksik) hemoliz zonu.",
     "Botulinum toksini (flask paralizi); yumurta sarılı agarda lipaz.",
     "Swarming yapar; kolon kanseri/nötropeniyle ilişkili spontan gazlı gangren; çift zon yapmaz."],
 kod="Çift hemoliz = Perfringens: iç halka θ (tam), dış halka α (lesitinaz, eksik). Nagler (+).",
 kw=[("çift hemoliz", 4), ("perfringens", 3), ("lesitinaz", 2), ("Nagler", 3), ("çift zon", 4)]),
51: dict(
 exp="**XLD (ksiloz-lizin-deoksikolat) agar** dışkıdan Salmonella ve Shigella için **seçici-ayırt edici** besiyeridir: **deoksikolat** gram pozitifleri baskılar (seçici); **ksiloz fermentasyonu** (sarı), **lizin dekarboksilasyonu** (kırmızı) ve **H₂S** (siyah merkez) ayırt ettirir → Shigella kırmızı koloni, Salmonella siyah merkezli kırmızı koloni. Diğerleri: SS agar, Hektoen enterik, MacConkey; zenginleştirme için selenit F.",
 oe=["N. gonorrhoeae/meningitidis için (çikolatalı agar + vankomisin, kolistin, nistatin, trimetoprim).",
     "Mycobacterium tuberculosis için yumurtalı, malahit yeşilli besiyeri.",
     "Antibiyotik duyarlılık (disk difüzyon) besiyeri; seçici değildir.",
     "Salmonella-Shigella için seçici-ayırt edici besiyeri.",
     "S. aureus için (%7,5 NaCl seçici, mannitol fermentasyonu ayırt edici)."],
 kod="XLD'de Shigella KIRMIZI, Salmonella KIRMIZI + SİYAH merkez (H₂S). Selenit F = zenginleştirme.",
 kw=[("XLD", 4), ("ksiloz", 3), ("deoksikolat", 3), ("SS agar", 2), ("Hektoen", 2)]),
53: dict(
 exp="**Listeria monocytogenes**: sporsuz gram pozitif kısa basil, hücreler **V/L (Çin harfi)** dizilimi gösterir; **25 °C'de takla (tumbling)** hareketi, yarı katı besiyerinde şemsiye hareketi; **4 °C'de üreyebilir** (soğukta zenginleştirme). Pastörize edilmemiş süt/peynir, şarküteri ve az pişmiş etle bulaşır; gebe, yenidoğan, yaşlı ve bağışıklığı baskılanmışta menenjit-sepsis yapar. Katalaz (+), β-hemoliz (listeriolizin O), CAMP (+); sefalosporinlere doğal dirençlidir (ampisilin ± gentamisin).",
 oe=["Gram pozitif ama **sporlu** basil; ısıtılmış pirinç (emetik toksin).",
     "**Gram negatif** kokobasil; çiğ süt/peynir ile bruselloz (dalgalı ateş).",
     "Gram pozitif, **anaerop, sporlu**, hareketsiz.",
     "Takla hareketi, soğukta üreme, V/L dizilim; sporsuz aerop gram pozitif basil.",
     "25 °C'de hareketli ve soğukta üreyebilir ama **gram negatiftir**."],
 kod="Listeria 'soğukta üreyen taklacı': 25 °C takla, 4 °C üreme, Çin harfi dizilim, sefalosporine doğal dirençli.",
 kw=[("listeria", 4), ("takla", 4), ("monocytogenes", 3), ("Çin harf", 3)]),
55: dict(
 exp="**Hepatit B virusu (Hepadnaviridae)** kısmen çift sarmallı halkasal DNA taşır ama **pregenomik RNA ara ürünü üzerinden** çoğalır: viral polimerazın **revers transkriptaz** aktivitesi RNA'yı DNA'ya geri yazar. Bu yüzden nükleozit/nükleotit RT inhibitörleri (**tenofovir, entekavir**, lamivudin) HBV'de etkilidir.",
 oe=["dsDNA (Papillomaviridae); konak DNA polimerazıyla çoğalır; E6/E7 onkoproteinleri.",
     "DNA virusu olduğu hâlde RT kullanır (pregenomik RNA → DNA).",
     "dsDNA; kendi DNA polimerazı vardır (asiklovir hedefi), RT kullanmaz.",
     "dsDNA; viral DNA polimerazı ile çoğalır, RT yok.",
     "dsDNA; **sitoplazmada** kendi enzimleriyle çoğalır, RT yok."],
 kod="DNA virüsü ama RT kullanan tek grup = HBV (pregenomik RNA'dan geri yazılır) → tenofovir/entekavir.",
 kw=[("revers transkriptaz", 4), ("hepatit B", 3), ("HBV", 2), ("pregenomik", 4), ("hepadna", 3)]),
56: dict(
 exp="**Caliciviridae** (norovirus, sapovirus): **(+) tek iplikli RNA**, **ikozahedral kapsid**, **zarfsız** → çevreye ve aside dayanıklı. Norovirus, kapalı topluluklarda (gemi, yurt, hastane) salgın **akut gastroenterit** etkenidir; fekal-oral bulaş, çok düşük enfektif doz. Aynı yapıdaki diğer aileler: Picornaviridae (enterovirus, HAV), Hepeviridae (HEV), Astroviridae.",
 oe=["(+)ssRNA, ikozahedral, zarfsız — norovirus.",
     "(+)ssRNA ama **zarflı**, heliks nükleokapsid.",
     "**Çift iplikli**, segmentli RNA (rotavirus); zarfsız.",
     "**(−)ssRNA**, zarflı, mermi şekilli (kuduz).",
     "**(−) veya ambisens** segmentli RNA, zarflı (KKKA, hantavirus)."],
 kod="(+)RNA + zarfsız + ikozahedral: Pikorna, Hepe, Astro, Kalisi. Rota = dsRNA.",
 kw=[("calici", 4), ("kalisi", 4), ("norovirus", 3), ("zarfsız", 2)]),
61: dict(
 exp="**Tip 1 (anında, IgE aracılı) aşırı duyarlılık**: alerjen, mast hücresi/bazofil yüzeyindeki FcεRI'ye bağlı **IgE**'leri çapraz bağlar → degranülasyon: hazır mediyatörler (**histamin**, triptaz, heparin), yeni sentezlenen lipid mediyatörler (**prostaglandin D₂, lökotrien C₄/D₄/E₄**, PAF), sitokinler (IL-4, IL-5, IL-13). **Defensinler** ise doğal bağışıklığın **antimikrobiyal peptitleridir** (nötrofil α-defensin, epitel β-defensin); tip 1 reaksiyonun bileşeni değildir.",
 oe=["Doğal bağışıklığın antimikrobiyal peptidi; tip 1 reaksiyonda yer almaz.",
     "Mast hücresinde hazır bulunan erken faz mediyatörü (vazodilatasyon, geçirgenlik, bronkospazm).",
     "PGD₂ mast hücresinde yeni sentezlenir (bronkokonstriksiyon, vazodilatasyon).",
     "LTC₄/D₄/E₄ güçlü ve uzun süreli bronkokonstriktör (geç faz).",
     "Reaksiyonun merkezindeki antikor; FcεRI'ye bağlanarak mast hücresini duyarlar."],
 kod="Tip 1 = IgE + mast hücresi: histamin (hazır), PG-LT (yeni sentez), IL-4/5/13. Defensin = doğal bağışıklık peptidi.",
 kw=[("tip 1", 3), ("tip I", 3), ("IgE", 3), ("mast hücre", 2), ("anafilak", 2), ("defensin", 3)]),
62: dict(
 exp="Modifiye asit-fast boyamada **kırmızı oval ookistler** ve **25×15 μm** boyut → **Cystoisospora (Isospora) belli**: koksidiyalar içinde en büyük, uzun-oval (20-33 × 10-19 μm) ookistler, içinde 1-2 sporoblast. Bağışıklığı baskılanmışta (AIDS, transplant) uzun süreli sulu ishal yapar; **eozinofili yapan tek protozoondur**. Tedavi: TMP-SMX.",
 oe=["En büyük oval ookist (≈25-30 × 12-16 μm); TMP-SMX.",
     "Küçük (4-6 μm), yuvarlak asit-fast ookist.",
     "8-10 μm yuvarlak, değişken boyanan ('hayalet') ookist; UV'de otofloresan.",
     "Ookistini yalnız kedi atar; insanda dışkıda asit-fast ookistle tanı konmaz.",
     "Çiğ sığır etiyle; dışkıda ≈14 × 10 μm sporokistler görülür, 25×15 μm oval ookist tipik değil."],
 kod="Asit-fast ookist boyları '4-8-25': Kriptosporidyum 4-6, Siklospora 8-10, Sistoizospora 25-30 μm (oval) → TMP-SMX.",
 kw=[("isospora", 4), ("belli", 3), ("cryptospor", 3), ("cyclospora", 3), ("asit-fast", 2), ("ookist", 2)]),
68: dict(
 exp="**CD21 = CR2 (kompleman reseptörü 2)**, C3d'yi bağlar; **olgun B lenfositleri** ve foliküler dendritik hücrelerde bulunur ve B hücre ko-reseptör kompleksinin (**CD19-CD21-CD81**) parçasıdır. **EBV** zarf glikoproteini **gp350/220** CD21'e bağlanarak B hücresine girer (HLA sınıf II kofaktör olarak gp42 ile).",
 oe=["T hücre reseptör kompleksinin sinyal bileşeni (pan-T belirteci).",
     "Sitotoksik T hücre ko-reseptörü (MHC sınıf I'e bağlanır).",
     "Öncül lenfoblastların **çekirdeğinde** DNA polimeraz; yüzey reseptörü değil (ALL belirteci).",
     "T hücre/NK belirteci.",
     "CR2; olgun B hücresi + FDC; EBV reseptörü."],
 kod="EBV 'yirmi bir'e girer: CD21 (CR2) — B hücresi + FDC; kofaktör HLA-II.",
 kw=[("CD21", 4), ("CR2", 3), ("Epstein", 2), ("EBV", 2)]),
65: dict(
 exp="Akut pankreatitte aktive **pankreas lipazları** peripankreatik ve omental yağ hücrelerindeki trigliseritleri parçalar; açığa çıkan yağ asitleri **kalsiyumla birleşip sabunlaşır** → makroskopide **tebeşir beyazı-sarı odaklar**: **enzimatik yağ nekrozu**. (Travmatik yağ nekrozu ise memede görülen, enzimatik olmayan tiptir.)",
 oe=["Protein denatürasyonu **koagülasyon nekrozunun** (iskemi) mekanizmasıdır.",
     "Kaspaz aktivasyonu **apoptozun** mekanizmasıdır.",
     "Ubikitin-proteazom protein yıkımı/atrofi yoludur; yağ nekrozunu açıklamaz.",
     "Lipaz aracılı enzimatik yıkım + kalsiyum sabunları.",
     "İmmünolojik hasar fibrinoid nekrozda (immün kompleks vaskülit) görülür."],
 kod="Pankreatit + tebeşir beyazı odak = enzimatik yağ nekrozu (lipaz + Ca²⁺ → sabunlaşma).",
 kw=[("yağ nekrozu", 4), ("sabunlaşma", 4), ("saponifikasyon", 4), ("enzimatik", 2)]),
69: dict(
 exp="**IgG4 ilişkili hastalık**: IgG4 (+) plazma hücreli lenfoplazmositer infiltrat, **storiform fibrozis** ve **obliteratif flebit** ile kitle oluşturan sistemik fibroinflamatuvar tablo: **tip 1 otoimmün pankreatit**, **Mikulicz** (tükürük/gözyaşı bezleri), **Riedel tiroiditi**, **idiyopatik retroperitoneal fibrozis**, sklerozan kolanjit, orbital psödotümör, aortit. **Hipertrofik skar** ise yara iyileşmesinde aşırı kollajen birikimidir (TGF-β), IgG4 ile ilişkisizdir.",
 oe=["Tükürük ve gözyaşı bezlerinin IgG4 ilişkili tutulumu.",
     "Tiroidin taş sertliğinde fibrozisi; IgG4 spektrumunda.",
     "Üreterleri sıkıştıran fibrozis; IgG4 spektrumunda.",
     "Tip 1 OİP, IgG4 hastalığının pankreas tutulumu (steroide yanıtlı).",
     "Yara iyileşmesinde aşırı kollajen birikimi; IgG4 ilişkili değildir."],
 kod="IgG4 hastalığı: otoimmün pankreatit tip 1, Mikulicz, Riedel, retroperitoneal fibrozis, sklerozan kolanjit → storiform fibrozis + obliteratif flebit.",
 kw=[("IgG4", 4), ("otoimmün pankreatit", 3), ("Riedel", 2), ("Mikulicz", 2), ("storiform", 3)]),
78: dict(
 exp="**Düşük dereceli apendiseal müsinöz neoplazi (LAMN)**: düşük atipili müsinöz epitel, **ekstraselüler müsin gölcükleri**, apendiks duvarına **itici (pushing)** tarzda ilerleme, **fibrotik-hiyalinize duvar**; rüptürle **psödomiksoma peritonei** yapabilir. **Desmoplastik stroma** ise **infiltratif (yıkıcı) invazyonun** göstergesidir → müsinöz adenokarsinomda görülür, LAMN'de beklenmez.",
 oe=["LAMN'nin tanımlayıcı epiteli.",
     "LAMN'de tipiktir; rüptürle psödomiksoma peritonei.",
     "LAMN itici tarzda ilerler (infiltratif değil).",
     "Desmoplazi infiltratif invazyonu gösterir → adenokarsinom.",
     "LAMN'de duvar fibrotik-hiyalinizedir."],
 kod="LAMN 'iter ama sızmaz': itici invazyon + müsin gölü + fibrotik duvar; desmoplazi = adenokarsinom.",
 kw=[("apendiks", 2), ("müsinöz", 3), ("LAMN", 4), ("psödomiksoma", 3), ("desmoplas", 2)]),
81: dict(
 exp="Genç kadında **iyi sınırlı, subkapsüler** karaciğer kitlesi; **merkezde yıldızsı skar**, skarda **kalın duvarlı (displastik) arterler** ve **duktüler proliferasyon**, çevresinde hepatosit nodülleri → **fokal nodüler hiperplazi (FNH)**. Anormal arteriyel akıma karşı hiperplastik yanıttır; benign, malign potansiyeli yok, OKS ile nedensel ilişkisi yoktur.",
 oe=["Siroz zemininde, atipik hepatositler, kalın trabeküller, retikülin kaybı; (fibrolameller varyantta skar olsa da büyük onkositik hücreler ve lamellar kollajen vardır).",
     "Siroz zemininde büyük rejeneratif nodül; merkezi yıldızsı skar yok.",
     "OKS kullanan kadın; **skarsız**, portal alan/duktül yok, kanama riski.",
     "Yıldızsı skar + kalın duvarlı arter + duktül = FNH.",
     "Fibrozsiz yaygın mikronodüller, portal hipertansiyon; yıldızsı skar yok."],
 kod="Yıldız skar + kalın duvarlı arter + duktül = FNH (benign, OKS ile ilişkisiz); Adenom = OKS, skarsız, kanama riski.",
 kw=[("fokal nodüler hiperplazi", 4), ("FNH", 3), ("yıldız", 3), ("santral skar", 3)]),
82: dict(
 exp="Akut pankreatitte hasarı başlatan kritik olay **asiner hücre içinde tripsinojenin uygunsuz olarak tripsine aktivasyonudur** (katepsin B ile kolokalizasyon; PRSS1/SPINK1 mutasyonları). Tripsin diğer proenzimleri (fosfolipaz A₂, elastaz, kimotripsin, kallikrein) ve komplemanı aktive eder → **otodijesyon**, yağ nekrozu, damar hasarı. Etiyoloji: safra taşı, alkol, hipertrigliseridemi, hiperkalsemi.",
 oe=["Tip 1 otoimmün pankreatitin bulgusu; akut pankreatitin başlatıcısı değil.",
     "Yara iyileşmesi/fibrozis (kronik pankreatitte stellat hücre aktivasyonu) ile ilgilidir.",
     "Tripsin aktivasyonu zincirleme zimojen aktivasyonunu başlatır.",
     "İnflamasyonu büyüten **ikincil** olaylardır.",
     "Pankreas duktal adenokarsinomunun (KRAS, CDKN2A, TP53, SMAD4) moleküler değişikliği."],
 kod="Akut pankreatit 'T ile başlar': Tripsinojen → Tripsin (asiner içinde) → diğer zimojenler → otodijesyon.",
 kw=[("tripsin", 4), ("akut pankreatit", 3), ("otodijesyon", 3), ("tripsinojen", 4)]),
84: dict(
 exp="**Rifampin** güçlü bir **CYP3A4 indükleyicisidir** (inhibitör değil); birlikte verilen ilaçların (OKS, varfarin, siklosporin, proteaz inhibitörleri) düzeyini düşürür. CYP3A4 **inhibitörleri**: proteaz inhibitörleri (**ritonavir**, kobisistat), makrolidler (**klaritromisin**, eritromisin; azitromisin hariç), azoller (ketokonazol, itrakonazol, **posakonazol**, vorikonazol), non-DHP KKB (**verapamil**, diltiazem), greyfurt suyu.",
 oe=["Güçlü CYP3A4 inhibitörü ('booster').",
     "CYP3A4 inhibitörü makrolid.",
     "Güçlü CYP3A4 inhibitörü azol.",
     "CYP3A4 **indükleyicisi**.",
     "Orta düzey CYP3A4 inhibitörü (non-DHP KKB)."],
 kod="İndükleyiciler: Rifampin, Karbamazepin, Fenitoin, Fenobarbital, St. John's wort, Griseofulvin. İnhibitörler: PI, makrolid, azol, verapamil/diltiazem, greyfurt.",
 kw=[("CYP3A4", 4), ("rifampin", 3), ("indükle", 2), ("inhibit", 1)]),
87: dict(
 exp="**Antrakinon (antrasen) türevi uyarıcı laksatifler** — **senna**, kaskara, aloe — uzun süreli kullanımda kolon epitelinde apoptoza ve lamina propriada **lipofuksin yüklü makrofaj** birikimine yol açar → mukozanın kahverengi-siyah boyanması: **melanosis (psödomelanosis) coli**; benigndir, ilaç kesilince geriler.",
 oe=["Antrakinon uyarıcı laksatif; melanosis coli yapar.",
     "Klorür kanalı (ClC-2) aktivatörü sekretagog; melanosis yapmaz.",
     "Difenilmetan uyarıcı laksatif; klasik olarak melanosis coli ile ilişkilendirilmez.",
     "Osmotik laksatif; hepatik ensefalopatide amonyağı azaltır.",
     "Osmotik laksatif; kolonoskopi hazırlığı."],
 kod="Melanosis coli = ANTRAKİNON (senna, kaskara, aloe) → lipofuksinli makrofaj, geri dönüşlü.",
 kw=[("senna", 4), ("melanosis", 4), ("antrakinon", 4), ("laksatif", 2)]),
96: dict(
 exp="I. **Repaglinid** (meglitinid) β hücresinde KATP kanalını kapatır (SUR1'e sülfonilürelerden farklı bir bölgeden bağlanır) → insülin salgısı ✓. II. **Glimepirid** (sülfonilüre) KATP kanalının **SUR1** alt birimine bağlanır ✓. III. **Eksenatid** GLP-1 reseptör **agonistidir** (antagonisti değil) ve oral değil **enjektabldir** ✗. IV. **Alogliptin** DPP-4'ü inhibe ederek endojen GLP-1/GIP'i artırır ✓. Doğru: **I, II ve IV**.",
 oe=["Eksik: II ve IV de doğru.",
     "III yanlış: eksenatid GLP-1 **agonistidir**.",
     "III yanlış.",
     "Eksik: I ve II de doğru.",
     "I, II ve IV doğru eşleştirmelerdir."],
 kod="İnkretin ekseni: GLP-1 L hücresinden; eksenatid/liraglutid AGONİST, gliptinler DPP-4 inhibitörü (GLP-1 yıkımını önler).",
 kw=[("repaglinid", 3), ("glimepirid", 3), ("eksenatid", 3), ("DPP-4", 3), ("SUR", 2)]),
99: dict(
 exp="**Simvastatin** (lovastatin, atorvastatin gibi) **CYP3A4** ile metabolize olur. Güçlü CYP3A4 inhibitörü bir antidepresan olan **nefazodon** eklenince statin düzeyi yükselir → **miyopati/rabdomiyoliz** (yaygın kas ağrısı). Diğer seçenekler CYP3A4'ü anlamlı inhibe etmez. (Pravastatin ve rosuvastatin CYP3A4'ten etkilenmez.)",
 oe=["Güçlü CYP3A4 inhibitörü (ayrıca hepatotoksik) → statin düzeyi ↑ → miyopati.",
     "α2 antagonisti; anlamlı CYP3A4 inhibisyonu yok.",
     "Yüksek dozda hafif CYP2D6 inhibisyonu; 3A4 etkisi önemsiz.",
     "SNRI; CYP inhibisyonu minimal.",
     "Orta düzey **CYP2D6** inhibitörü; simvastatin 3A4 substratıdır."],
 kod="Statin miyopatisi + 3A4 inhibitörü: nefazodon, makrolid, azol, proteaz inhibitörü, greyfurt. Pravastatin/rosuvastatin güvenli seçenek.",
 kw=[("simvastatin", 3), ("nefazodon", 4), ("miyopati", 2), ("CYP3A4", 2)]),
})

# ---- SS (komite slaytı / TUS kitabı) ve şema atamaları ----
def _S(book, label, p, find): return {"book": book + ".pdf", "label": label, "p": p, "find": find}
KFS = "Komite Fizyoloji — Sindirim kanalının salgı işlevleri"
KFM = "Komite Fizyoloji — GİS Motilitesi"
KBG = "Komite Biyokimya — Glikojen metabolizması"
KBN = "Komite Biyokimya — Nükleotid metabolizması"
KBL = "Komite Biyokimya — Lipit metabolizması"
KBO = "Komite Biyokimya — Hücresel oksijen kullanımı"
BS1 = "Biyokimya Şampiyonların Notu (21. baskı) Cilt 1"
BS2 = "Biyokimya Şampiyonların Notu (21. baskı) Cilt 2"
FS2 = "Fizyoloji Şampiyonların Notu (21. baskı) Cilt 2"

SOL[19]["ss"] = _S("k_fz_salgi", KFS, 23, "Gastrin, G hücrelerinden salgılanan bir hormondur")
SOL[22]["ss"] = _S("k_fz_motilite", KFM, 51, "internal anal sfinkter || gevşer ve eğer aynı anda eksternal")
SOL[29]["ss"] = _S("bk_sampiyon2", BS2, 87, "Glukoz-6-fosfataz eksikliğine bağlı olarak hiperürisemi görülür")
SOL[30]["ss"] = _S("bk_sampiyon1", BS1, 13, "Ayırıcılar (Uncoupler)")
SOL[32]["ss"] = _S("bk_sampiyon2", BS2, 88, "ürik asidi suda çözünen allantoine çeviren ürat oksidaz")
SOL[33]["ss"] = _S("k_bk_nukleotid", KBN, 41, "β-alanin, β-aminoisobutirat")
SOL[36]["ss"] = _S("fz_sampiyon2", FS2, 38, "iştah düzenlenmesinde görevli")
SOL[37]["ss"] = _S("k_bk_lipit", KBL, 10, "Gangliozitler üzerindeki sialik asit nedeni ile")
SOL[38]["ss"] = _S("k_bk_lipit", KBL, 22, "Hormona duyarlı lipaz, (özellikle epinefrin ve glukagon")
SOL[42]["ss"] = _S("k_bk_oksijen", KBO, 12, "hidroksillenemez yıkımdan kaçar")
MBS = "Mikrobiyoloji Şampiyonların Notu (21. baskı) Cilt 2"
MBI = "Komite Mikrobiyoloji — İmmünoloji ders notu"
SOL[50]["ss"] = _S("k_mb_anaerop", "Komite Mikrobiyoloji — Anaerop bakteriler", 51, "C.perfringens kolonileri: İç içe iki || hemoliz zonu")
SOL[51]["ss"] = _S("k_mb_enterik", "Komite Mikrobiyoloji — Enterik gram negatif çomaklar", 13, "XLD.(Xylose Lysine Deoxycholate)")
SOL[56]["ss"] = _S("mb_sampiyon2", MBS, 86, "Calicivirüs")
SOL[61]["ss"] = _S("mb_immun", MBI, 1, "Tip 1 aşırı duyarlılık reaksiyonunda görev alan IgE")
SOL[62]["ss"] = _S("mb_sampiyon2", MBS, 8, "Isospora belli (insan) || İmmün yetmezliklilerde kronik ishal")
SOL[68]["ss"] = _S("mb_sampiyon2", MBS, 77, "Epstein-Barr || C3d Kompleman resept örü CR2")

SOL[48]["schema"] = {"title": "Kıvrık gram negatif basiller (üreaz ayrımı)",
 "head": ["Özellik", "H. pylori", "Campylobacter jejuni"], "widths": [0.26, 0.37, 0.37],
 "rows": [["Oksidaz / Katalaz", "Pozitif", "Pozitif"], ["Üreaz", "POZİTİF (güçlü)", "Negatif"],
          ["Üreme ısısı", "37 °C (mikroaerofil)", "42 °C"], ["Yerleşim", "Mide antrumu", "İnce/kalın bağırsak"],
          ["İlişkili hastalık", "Gastrit, ülser, MALT lenfoma, Ca", "Enterit, Guillain-Barré"]],
 "note": "Mide biyopsisi + üreaz(+) kıvrık GNB = H. pylori (üre nefes / CLO testi)."}
SOL[53]["schema"] = {"title": "Listeria monocytogenes — ayırt edici özellikler",
 "head": ["Özellik", "Listeria monocytogenes"], "widths": [0.4, 0.6],
 "rows": [["Morfoloji", "Sporsuz, aerop, gram (+) kısa basil; V/L (Çin harfi) dizilim"],
          ["Hareket", "25 °C'de takla (tumbling); yarı katıda şemsiye"],
          ["Üreme", "4 °C'de üreyebilir (soğukta zenginleştirme)"],
          ["Bulaş", "Pastörize olmayan süt/peynir, şarküteri, az pişmiş et"],
          ["Risk / tedavi", "Gebe-yenidoğan-yaşlı-immünsüprese; ampisilin (sefalosporine doğal dirençli)"]]}
SOL[55]["schema"] = {"title": "Replikasyonda revers transkriptaz kullanan viruslar",
 "head": ["Virus", "Genom → replikasyon"], "widths": [0.4, 0.6],
 "rows": [["Hepatit B (Hepadnaviridae)", "Kısmi dsDNA → PREGENOMİK RNA → (RT) → DNA"],
          ["Retroviruslar (HIV)", "(+)ssRNA → (RT) → DNA → entegrasyon"],
          ["HPV, HSV, Adeno, Pox", "dsDNA → DNA polimeraz (RT YOK)"]],
 "note": "DNA virüsü olup RT kullanan tek grup HBV → tenofovir / entekavir etkili."}

# Kaynağı tek sayfada geçmeyen sorular → özet şema
SOL[28]["schema"] = {"title": "Pıhtılaşma faktörlerinin sentez yeri",
 "head": ["Faktör", "Sentez yeri", "Not"], "widths": [0.30, 0.34, 0.36],
 "rows": [["I, II, V, VII, IX, X, XI, XIII", "Karaciğer (hepatosit)", "II-VII-IX-X: K vitamini bağımlı"],
          ["III (doku faktörü)", "Subendotel fibroblast / düz kas", "Karaciğer DIŞI — ekstrinsik yolu başlatır"],
          ["IV (Ca²⁺)", "Diyet / kemik", "Kofaktör"],
          ["vWF", "Endotel + megakaryosit", "FVIII taşıyıcısı"],
          ["VIII", "Karaciğer sinüzoidal endotel", "Karaciğerde, hepatositte değil"]]}
SOL[35]["schema"] = {"title": "Nörotransmitter öncülü amino asitler",
 "head": ["Amino asit", "Ürün (nörotransmitter)"], "widths": [0.4, 0.6],
 "rows": [["Glutamat", "GABA (glutamat dekarboksilaz, B6) — ayrıca uyarıcı NT"],
          ["Histidin", "Histamin (histidin dekarboksilaz)"],
          ["Tirozin", "Dopamin → Noradrenalin → Adrenalin"],
          ["Triptofan", "Serotonin → Melatonin"],
          ["VALİN", "Nörotransmitter YAPMAZ — süksinil-KoA'ya yıkılır"]]}
SOL[44]["schema"] = {"title": "Mangan (Mn²⁺) gerektiren enzimler ve sfingozin sentezi",
 "head": ["Basamak / Enzim", "Rol"], "widths": [0.46, 0.54],
 "rows": [["Serin + Palmitoil-KoA → 3-ketosfinganin", "Serin palmitoiltransferaz (PLP + Mn²⁺)"],
          ["3-ketosfinganin → sfinganin", "NADPH"],
          ["Sfinganin → seramid → sfingozin", "Açillenme + FAD'li desatüraz"],
          ["Diğer Mn enzimleri", "Arginaz, piruvat karboksilaz, Mn-SOD (mitokondri)"]],
 "note": "Soruda sorulan element: Manganez (Mn)."}
SOL[46]["schema"] = {"title": "Koenzim – taşıdığı grup (doğru eşleştirmeler)",
 "head": ["Koenzim", "Taşıdığı grup / reaksiyon"], "widths": [0.4, 0.6],
 "rows": [["Koenzim A", "Açil grubu"],
          ["Biotin", "CO₂ — karboksilasyon"],
          ["Piridoksal fosfat (B6)", "Amino grubu — transaminasyon"],
          ["FAD / FMN", "Elektron — oksidasyon/redüksiyon"],
          ["Tiamin pirofosfat (TPP)", "ALDEHİT (aktif aldehit, 2C) — transketolaz"],
          ["Lipoik asit (YANLIŞ eşleşme)", "Açil + elektron taşır — aldehit DEĞİL"]],
 "note": "E şıkkı yanlış: aldehit transferi TPP'nin işidir, lipoik asidin değil."}

PA1 = "Patoloji Şampiyonların Notu (21. baskı) Cilt 1"
PA2 = "Patoloji Şampiyonların Notu (21. baskı) Cilt 2"
FA2 = "Farmakoloji Şampiyonların Notu (21. baskı) Cilt 2"
SOL[65]["ss"] = _S("pa_sampiyon2", PA2, 69, "tebeşir beyazı yağ nekrozu alanları izlenir")
SOL[69]["ss"] = _S("pa_sampiyon1", PA1, 55, "obliteratif flebit ile karakterize bir hasta")
SOL[78]["ss"] = _S("pa_sampiyon2", PA2, 33, "düşük dereceli (eski ismi mukosel) ve yüksek dereceli müsinöz neoplaziler")
SOL[81]["ss"] = _S("pa_sampiyon2", PA2, 61, "yıldız tipinde santral skar görülür")
SOL[82]["ss"] = _S("pa_sampiyon2", PA2, 68, "Tripsin aktivasyonunun akut pankreatiti başlatan olaydır")
SOL[87]["ss"] = _S("fa_sampiyon2", FA2, 213, "Antrakinon türevleri (Aloe, senna")
SOL[96]["ss"] = _S("fa_sampiyon2", FA2, 57, "GLP-1 reseptör agonisti")
SOL[84]["schema"] = {"title": "CYP3A4: indükleyiciler ve inhibitörler",
 "head": ["İndükleyiciler (düzeyi düşürür)", "İnhibitörler (düzeyi yükseltir)"], "widths": [0.5, 0.5],
 "rows": [["Rifampin", "Ritonavir / kobisistat (proteaz inh.)"],
          ["Karbamazepin, Fenitoin, Fenobarbital", "Klaritromisin, eritromisin (makrolid)"],
          ["St. John's wort", "Ketokonazol, itrakonazol, posakonazol (azol)"],
          ["Griseofulvin, Rifabutin", "Verapamil, diltiazem; greyfurt suyu"]],
 "note": "Soruda inhibisyon YAPMAYAN = Rifampin (güçlü indükleyici)."}
SOL[99]["schema"] = {"title": "Statin + CYP3A4 inhibitörü = miyopati/rabdomiyoliz",
 "head": ["Konu", "Açıklama"], "widths": [0.34, 0.66],
 "rows": [["CYP3A4 ile yıkılan statinler", "Simvastatin, lovastatin, atorvastatin"],
          ["Riski artıran (3A4 inhib.)", "Nefazodon, makrolid, azol, proteaz inh., greyfurt, verapamil"],
          ["Sonuç", "Statin düzeyi ↑ → yaygın kas ağrısı, CK ↑, rabdomiyoliz"],
          ["Güvenli statin", "Pravastatin, rosuvastatin (CYP3A4 substratı değil)"]],
 "note": "Bu hastada eklenen antidepresan: Nefazodon (güçlü CYP3A4 inhibitörü)."}
