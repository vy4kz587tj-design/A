# Mikrobiyota I, pekiştirme: vaka ve karşılaştırma soruları (her biri ilgili slayta bağlı)
for _f in ("qb/gen/k1_mb_mikrobiyota1_1.py", "qb/gen/k1_mb_mikrobiyota1_2.py", "qb/gen/k1_mb_mikrobiyota1_3.py", "qb/gen/k1_mb_mikrobiyota1_4.py"):
    for _l in open(_f, encoding="utf-8"):
        if (_l.startswith("K") or _l.startswith("T")) and " = " in _l and _l.rstrip().endswith('"'): exec(_l)

F(4, "Derinin iyod solüsyonu ile silinmesi.",
  "Ameliyat öncesi derisi iyot solüsyonu ile silinen bir hastada derinin kalıcı florası için slayta göre ne beklenir?",
  ["Kısa sürede tekrar eski sayısına ulaşır", "Kalıcı olarak yok olur", "Yerini kalıcı olarak Gram negatif basiller alır",
   "Deri bundan sonra steril kalır", "Yalnız mantarlardan oluşan bir flora gelişir"],
  "**Kalıcı flora, çeşitli nedenlerle ortadan kaldırılsa da kısa sürede tekrar eski sayısına ulaşır. Ör: Derinin iyod solüsyonu ile silinmesi.**",
  ["Slayt tekrar oluştuğunu söyler", "Slaytta verilmemiştir", "Cildin hiçbir bölgesi steril değildir", "Slaytta verilmemiştir"], None, K4)
F(5, "mo.lar fırsatçı patojen olabilirler. Bu mo.lara ‘’Oportünist =",
  "Bağışıklık sistemi baskılanmış bir hastada normal florasında bulunan bir mikroorganizma enfeksiyona neden oluyor. Slayta göre bu mikroorganizma için kullanılan terim hangisidir?",
  ["Potansiyel (fırsatçı) patojen", "Zorunlu (primer) patojen", "Kontaminant (geçici bulaş)", "Saprofit", "Mutualist"],
  "**Normal flora mo.ları ... bağışıklık sisteminin baskılanması durumunda fırsatçı patojen olabilirler. Bu mo.lara 'Oportünist = Fırsatçı patojen = Potansiyel patojen' denir.**",
  ["Sağlıklı konakta da hastalık yapar", "Slaytta verilmemiştir", "Slaytta verilmemiştir", "Karşılıklı yarar ilişkisidir"], None, K5)
F(10, "K ve B vitamini sentezi yaparlar.",
  "Uzun süre florası bozulan bir hastada K vitamini eksikliği gelişmesi, slayta göre floranın hangi işlevinin kaybıyla açıklanır?",
  ["K ve B vitamini sentezi", "Serotonin hormonu oluşumu", "Bakteriyel interferans", "Bakteriosin salgılama", "Kısa zincirli yağ asidi üretimi"],
  "**NF bakterileri ... K ve B vitamini sentezi yaparlar.**",
  ["Hormon oluşumudur", "Yerleşmeyi önleme işlevidir", "Antibakteriyel işlevdir", "Fermentasyon ürünüdür"], None, K10)
F(10, "reseptörleri ve diğer bağlanma yerleri için yarışırlar.",
  "Patojen bir bakterinin bağlanacağı hücre yüzey reseptörlerinin flora bakterileri tarafından işgal edilmesi slayttaki hangi işleve örnektir?",
  ["Patojenlerle bağlanma yerleri için yarışma", "Serotonin hormonunun oluşumunu sağlama", "K ve B vitamini sentezi",
   "Besinlerin absorbsiyonu", "Kısa zincirli yağ asitlerinin üretimi"],
  "**Patojen bakterilerle besinler, yerleşme yeri, hücre yüzey reseptörleri ve diğer bağlanma yerleri için yarışırlar.**",
  ["Ayrı işlevdir", "Ayrı işlevdir", "Ayrı işlevdir", "Ayrı işlevdir"], None, K10)
F(11, "normal koşullarda sterildir. Kültürde üreme olmaz ama son genetik",
  "Sağlıklı bir bireyden lomber ponksiyonla alınan BOS örneğinin kültüründe slayta göre ne beklenir?",
  ["Üreme olmaz", "Koagülaz negatif stafilokok ürer", "Laktobasil ürer", "Koliform bakteri ürer", "Viridans streptokok ürer"],
  "**Kan, İdrar, BOS ... normal koşullarda sterildir. Kültürde üreme olmaz ama son genetik çalışmalarda genomlar gösterilmiştir.**",
  ["Deri florasıdır", "Vajen florasıdır", "Bağırsak florasıdır", "Ağız/boğaz florasıdır"], None, K11)
F(11, "Plevra",
  "Aşağıdaki bölgelerden hangisi slayta göre normal koşullarda mikrobiyota içerir?",
  ["Vajen-üretra mukozası", "Plevra", "Periton", "Perikard sıvısı", "Bronşiol ve alveoller"],
  "**Mikrobiyota içermeyen: Kan, İdrar, BOS, Alt solunum yolları (bronşiol ve alveoller), Plevra, Periton, Perikart sıvıları. İçeren: ... Vagen-üretra mukozaları.**",
  ["Sterildir", "Sterildir", "Sterildir", "Sterildir"], None, K11)
F(47, "Erkeklerde ve kadınlarda idrar kesesi sterildir.",
  "Sağlıklı bir kişinin mesanesinden doğrudan alınan idrar örneği için slayta göre hangisi beklenir?",
  ["Sterildir", "KNS ile kaplıdır", "Laktobasil hakimdir", "E. coli hakimdir", "Corynebacterium hakimdir"],
  "**Erkeklerde ve kadınlarda idrar kesesi sterildir.** İdrar normal koşullarda sterildir (slayt 11).",
  ["İdrar yolunun dışa yakın kısmıdır", "Vajen florasıdır", "Dışa yakın kısımdadır", "Dışa yakın kısımdadır"], None, K47)
F(17, "B. fragilis, potansiyel patojen.",
  "Slaytlara göre Bacteroides fragilis hangi grupta yer alır?",
  ["Bacteroides", "Firmicutes", "Actinobacteria", "Proteobacteria", "Verrucomicrobia"],
  "**Bacterioides: Gram-negatif, zorunlu anaerop, sporsuz bakteriler ... B. fragilis, potansiyel patojen.**",
  ["Bacillus, Mollicutes, Clostridia", "Corynebacterium, Mycobacterium vb.", "E. coli, Proteus vb.", "Slaytta örnek verilmemiştir"], None, K17)
F(18, "Tropheryma",
  "Slaytlara göre Tropheryma hangi filumda yer alır?",
  ["Actinobacteria", "Proteobacteria", "Firmicutes", "Bacteroides", "Fusobacteria"],
  "**Actinobacteria: ... Corynebacterium, Mycobacterium, Nocardia, Tropheryma, Propionibacterium ...**",
  ["E. coli, Proteus, Helicobacter, Klebsiella", "Bacillus, Mollicutes, Clostridia", "B. fragilis", "Slaytta örnek verilmemiştir"], None, K18)
F(18, "E.coli",
  "Slaytlara göre Escherichia coli hangi filumda yer alır?",
  ["Proteobacteria", "Actinobacteria", "Firmicutes", "Bacteroides", "Verrucomicrobia"],
  "**Proteobacteria: Gram-negatif hücre duvarı olan fakültatif anaerop bakteriler ... E.coli, Proteus, Helicobacter, Klebsiella.**",
  ["Gram pozitif G+C yüksek grup", "Genellikle Gram pozitif grup", "Zorunlu anaerop sporsuz grup", "Slaytta örnek verilmemiştir"], None, K18)
F(21, "Difteroid basiller",
  "Aşağıdaki basillerden hangisi slaytta deri florasında sayılmıştır?",
  ["Difteroid basiller", "Fusiform basiller", "Anaerobik laktobasiller", "Bifidobacterium", "Laktik asit streptokokları"],
  "**Deri: ... Difteroid basiller, Corynebacterium, Propionobacterium, Peptococcus, Gram-pozitif sporlu basiller ...**",
  ["Ağız florasıdır", "Dişler çıkınca ağızda yer alır", "GİS kommensalidir", "Anne sütüyle beslenen bebekte bağırsaktadır"], None, K21)
F(21, "Derideki aerop bakterilerin %90’ı koagülaz negatif",
  "Sağlıklı bir kişinin ön kol derisinden alınan sürüntü kültüründe en sık üremesi beklenen aerop bakteri grubu hangisidir?",
  ["Koagülaz negatif stafilokoklar", "Staphylococcus aureus", "Clostridium türleri", "Koliform basiller", "Alfa hemolitik streptokoklar"],
  "**Derideki aerop bakterilerin %90'ı koagülaz negatif stafilokoklardır (KNS).**",
  ["Daha seyrektir", "Daha seyrektir ve anaeroptur", "Floradadır ama %90 değildir", "Floradadır ama %90 değildir"], None, K21)
F(27, "ve anaeroplar artar.",
  "Total protez kullanan yaşlı bir hastanın ağız florasında slayta göre hangi değişiklik beklenir?",
  ["Gram negatif bakteriler ve anaeroplar artar", "Flora tamamen kaybolur", "Yalnız viridans streptokoklar kalır",
   "Aerobik stafilokoklar hakim olur", "Laktobasiller hakim olur"],
  "**Protezlilerde: Gram-negatif bakteriler ve anaeroplar artar.**",
  ["Slaytta verilmemiştir", "Slaytta verilmemiştir", "Diş öncesi dönem florasıdır", "Slaytta verilmemiştir"], None, K27)
F(28, "saat sonra viridans streptokoklar kalıcı floranın ilk ve kalıcı üyesi",
  "Bir günlük yenidoğanın ağız florasında kalıcı floranın ilk üyesi olarak slayta göre hangi bakteri beklenir?",
  ["Viridans streptokoklar", "Streptococcus mutans", "Fusobacterium türleri", "Spiroketler", "Bacteroides türleri"],
  "**Ağız florası, doğumdan 6-8 saat sonra oluşmaya başlar ve 4-12 saat sonra viridans streptokoklar kalıcı floranın ilk ve kalıcı üyesi olmaya BAŞLAR.**",
  ["Diş çürüğü ile ilişkilidir", "Plak geliştikçe katılır", "Plağa en son katılır", "Dişler çıkınca yer alır"], None, K28)
F(31, "Tükürükte bulunan asidik glikoproteinler, diş yüzeyinde birkaç",
  "Slayta göre diş plağı oluşumunun ilk basamağı hangisidir?",
  ["Tükürük glikoproteinlerinin diş yüzeyinde ince film oluşturması", "Plak gelişirken spiroketlerin de plağa katılması", "Fusobacterium'un streptokok matriksine gömülmesi",
   "Oksijen azalınca anaerop bakterilerin hakim olması", "S. mutans'ın laktik asit üretmesi"],
  "**Tükürükte bulunan asidik glikoproteinler, diş yüzeyinde birkaç mikron kalınlığında ince bir film tabaka oluşturur. Oluşan bu ince tabaka bölgeye bakterilerin yapışmasını kolaylaştırır.**",
  ["En son basamaktır", "Plak oluştuktan sonradır", "Plak geliştikten sonradır", "Çürükle ilgilidir"], None, K31)
F(34, "Mide sıvısında ortalama pH 2’dir.",
  "Slayta göre midede mikroorganizma sayısının minimum düzeyde olmasının nedeni hangisidir?",
  ["Mide sıvısının ortalama pH'sının 2 olması", "Midede oksijenin olmaması", "Mide sıvısının alkali olması",
   "Midede lenfatik sistem bulunmaması", "Midenin steril olması"],
  "**Mide sıvısında ortalama pH 2'dir. Bu da mikroorganizma sayısını minimumda tutar (10³-10⁵ bakteri/gr).**",
  ["Slaytta verilmemiştir", "Asittir", "Slaytta verilmemiştir", "Steril değildir; 10³–10⁵ bakteri/g vardır"], None, K34)
F(36, "koliform bakteriler hakimdir.",
  "Mama ile beslenen 3 aylık bir bebeğin bağırsak florasında slayta göre hangi bakteriler hakimdir?",
  ["Gram negatif basiller, özellikle koliform bakteriler", "Laktobasiller ve laktik asit streptokokları", "Viridans streptokoklar",
   "Koagülaz negatif stafilokoklar", "Spiroketler"],
  "**Mama ile beslenen bebeklerde ise bağırsak florası karışıktır. Laktobasiller daha az, buna karşın Gram-negatif basiller özellikle koliform bakteriler hakimdir.**",
  ["Anne sütü ile beslenenlerde", "Ağız florasıdır", "Deri florasıdır", "Plak florasıdır"], None, K36)
F(39, "Kolonda 10 12 /g",
  "Slayttaki değerlere göre kolondaki bakteri yoğunluğu midedekinin yaklaşık kaç katıdır?",
  ["10⁹ katı", "10 katı", "10⁴ katı", "10¹² katı", "10³ katı"],
  "**Midede 10³/g, İnce bağırsakta 10⁸/g, Kolonda 10¹²/g bakteri bulunur.** 10¹² / 10³ = 10⁹.",
  ["Hesap hatalı", "İnce bağırsak/mide oranına yakındır (10⁵)", "Kolon değerinin kendisidir", "Midenin değeridir"], None, K39)
F(42, "Kalın bağırsakta, çok fazla sayıda bakteri bulunur. Floranın",
  "Sağlıklı bir bireyin kolon içeriğinden alınan örnekte slayta göre baskın olması beklenen bakteri grubu hangisidir?",
  ["Anaerobik bakteriler", "Zorunlu aerobik bakteriler", "Mikroaerofilik bakteriler", "Mantarlar", "Protozoonlar"],
  "**Kalın bağırsakta, çok fazla sayıda bakteri bulunur. Floranın çoğu anaerobik bakteriler, küçük bir kısmı fakültatif anaerop bakterilerdir (koliform bakteriler).**",
  ["Slaytta verilmemiştir", "Slaytta verilmemiştir", "Az bulunur", "Az bulunur"], None, K42)
F(43, "Obezite",
  "Slaytta mikrobiyota değişiklikleriyle ilişkisi gösterilen metabolik hastalıklar hangileridir?",
  ["Obezite ve tip 2 diyabet", "Tip 1 diyabet ve gut", "Hipotiroidi ve Cushing", "Fenilketonüri ve galaktozemi", "Hemokromatoz ve Wilson"],
  "**... Kolon kanseri, Tip 2 diyabet, Obezite ...**",
  ["Slaytta sayılmamıştır", "Slaytta sayılmamıştır", "Slaytta sayılmamıştır", "Slaytta sayılmamıştır"], None, K43)
F(48, "nötr olur ve Gram-pozitif ve Gram-negatif bakteriler yerleşir.",
  "Puberte öncesi 7 yaşındaki bir kız çocuğunun vajen florası için slayta göre hangisi beklenir?",
  ["pH nötrdür; Gram pozitif ve Gram negatif bakteriler yerleşmiştir", "pH asittir; laktobasiller floraya tekrar hakim olmuştur",
   "Vajen sterildir", "Annesinin florasını taşır ve anaerop laktobasiller hakimdir", "Yalnız Candida türleri bulunur"],
  "**Birkaç hafta sonra pH nötr olur ve Gram-pozitif ve Gram-negatif bakteriler yerleşir. Puberte ile beraber tekrar flora değişerek Laktobasiller floraya hakim olur.**",
  ["Puberte sonrasıdır", "Steril değildir", "Doğum sonrası ilk haftalardır", "Slaytta verilmemiştir"], None, K48)
F(53, "Candida albicans",
  "Slayttaki şemada hem kalın bağırsak hem vajen florasında gösterilen mantar hangisidir?",
  ["Candida albicans", "Pityrosporum ovale", "Aspergillus türleri", "Mucor türleri", "Cryptococcus türleri"],
  "**Şema – Large intestine: ... Candida albicans ... Vagina: ... Candida albicans.**",
  ["Deride gösterilmiştir", "Şemada yoktur", "Şemada yoktur", "Şemada yoktur"], None, K53)
F(53, "Escherichia coli",
  "Slayttaki şemada hem kalın bağırsak hem üretra florasında gösterilen bakteri hangisidir?",
  ["Escherichia coli", "Proteus mirabilis", "Mycobacterium türleri", "Klebsiella türleri", "Gardnerella vaginalis"],
  "**Şema – Large intestine: ... Escherichia coli ... Urethra: ... Escherichia coli.**",
  ["Yalnız kalın bağırsak", "Yalnız üretra", "Yalnız kalın bağırsak", "Yalnız vajen"], None, K53)
F(53, "Staphylococcus epidermidis",
  "Slayttaki şemada Staphylococcus epidermidis hangi iki bölgede gösterilmiştir?",
  ["Burun ve deri", "Ağız ve boğaz", "Kalın bağırsak ve üretra", "Vajen ve üretra", "Boğaz ve kalın bağırsak"],
  "**Şema – Nose: S. aureus, S. epidermidis, Corynebacterium. Skin: S. epidermidis, P. acnes, Pityrosporum ovale.**",
  ["Gösterilmemiştir", "Gösterilmemiştir", "Gösterilmemiştir", "Gösterilmemiştir"], None, K53)
F(7, T7,
  "Slayttaki videoda bağırsakta bulunduğu belirtilen altı filumdan hangisi, slayt 6'daki 'en fazla bulunan bakteriler' listesinde yer almaz?",
  ["Fusobacteria", "Firmicutes", "Actinobacteria", "Proteobacteria", "Verrucomicrobia"],
  "**Şema – 6 phyla in gut: Bacteroidetes, Firmicutes, Actinobacteria, Proteobacteria, Verrucomicrobia, Fusobacteria.** Slayt 6: Firmicutes, Bacteriodes, Actinobacteria, Verrucomicrobia, Proteobacteria.",
  ["İki listede de vardır", "İki listede de vardır", "İki listede de vardır", "İki listede de vardır"], None, K7)
F(29, "Eariy colonizer (0-3 months)",
  "Slayttaki şemada erken kolonizer (0–3 ay) olarak gösterilen maya hangisidir?",
  ["Candida", "Pityrosporum", "Cryptococcus", "Aspergillus", "Mucor"],
  "**Şema – Early colonizer (0-3 months): Streptococcus, Staphylococcus, Fusobacterium, Neisseria, Veillonella, Lactobacillus, Candida.**",
  ["Şemada yoktur", "Şemada yoktur", "Şemada yoktur", "Şemada yoktur"], None, K29)
F(38, "Doğum şekli",
  "Hem mikrobiyotanın kişiden kişiye farklılığında hem intestinal mikrobiyotanın içerik ve yoğunluğunda etkili olarak sayılan faktör hangisidir?",
  ["Doğum şekli", "Kan grubu", "Göz rengi", "Boy uzunluğu", "Saç rengi"],
  "**İntestinal mikrobiyota: Yaşı, Beslenme alışkanlıkları, Coğrafik kökeni, Yaşam tarzı, Doğum şekli ... gibi çeşitli çevresel faktörlerden etkilenir.** Slayt 8'de de doğum şekli sayılmıştır.",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K38)
F(13, T13,
  "Slayttaki şemada özgül mikrobiyota profili gösterilen ve gebelikle ilişkili yapı hangisidir?",
  ["Plasenta (placenta)", "Periton", "Perikard", "Plevra", "Beyin omurilik sıvısı"],
  "**Şema – Specific microbial profiles associated with: ... Breast milk, Placenta.**",
  ["Steril bölgedir", "Steril bölgedir", "Steril bölgedir", "Steril bölgedir"], None, K13)
F(15, T15, "Slayttaki tabloya göre Pseudomonadaceae ailesi hangi sınıftadır?",
  ["Gammaproteobacteria", "Alphaproteobacteria", "Betaproteobacteria", "Epsilonproteobacteria", "Bacilli"],
  "**Tablo – Gammaproteobacteria / Pseudomonadales / Pseudomonadaceae.**",
  ["Rickettsiaceae sınıfıdır", "Neisseriaceae sınıfıdır", "Campylobacteraceae sınıfıdır", "Staphylococcaceae sınıfıdır"], None, K15)
F(15, T15, "Slayttaki tabloya göre Clostridiaceae ailesi hangi filumda yer alır?",
  ["Firmicutes", "Proteobacteria", "Actinobacteria", "Chlamydiae", "Bacteroidetes"],
  "**Tablo – Firmicutes / Clostridia / Clostridiales / Clostridiaceae.**",
  ["Gram negatif sınıflardır", "Corynebacteriaceae filumudur", "Chlamydiaceae filumudur", "Tabloda yoktur"], None, K15)
F(15, T15, "Slayttaki tabloya göre Brucellaceae ailesi hangi sınıftadır?",
  ["Alphaproteobacteria", "Betaproteobacteria", "Gammaproteobacteria", "Epsilonproteobacteria", "Clostridia"],
  "**Tablo – Alphaproteobacteria / Rhizobiales / Brucellaceae.**",
  ["Neisseriaceae sınıfıdır", "Enterobacteriaceae sınıfıdır", "Campylobacteraceae sınıfıdır", "Firmicutes sınıfıdır"], None, K15)
F(15, T15, "Slayttaki tabloya göre Vibrionaceae ailesinde parantez içinde verilen cinsler hangileridir?",
  ["Aeromonas, Vibrio", "Bordetella türleri", "Coxiella", "Haemophilus türleri", "Gardnerella"],
  "**Tablo – Gammaproteobacteria / Vibrionales / Vibrionaceae (Aeromonas, Vibrio).**",
  ["Alcaligenaceae", "Rickettsiaceae", "Pasteurellaceae", "Bifidobacteriaceae"], None, K15)
F(16, T16, "Slayttaki dağılım şemasına göre ağız mikrobiyotasında en büyük payı hangi filum oluşturur?",
  ["Firmicutes", "Bacteroidetes", "Actinobacteria", "Proteobacteria", "Diğer filumlar"],
  "**Şema – Mouth (56): pastanın büyük kısmı Firmicutes (açık mavi).**",
  ["Küçük paydır", "Küçük paydır", "Küçük paydır", "Küçük paydır"], None, K16)
F(24, "α-hemolitik streptokoklar ve burun florasındaki bakteriler",
  "Slayta göre boğaz florası ile burun florası arasındaki ilişki nasıldır?",
  ["Boğazda α-hemolitik streptokoklarla birlikte burun florasındaki bakteriler de sık görülür", "Boğaz florası burun florasından tamamen farklıdır ve ortak bakteri yoktur",
   "Boğaz normal koşullarda alt solunum yolları gibi sterildir", "Burun florası boğaza hiç geçmez", "Boğazda yalnız anaeroplar bulunur"],
  "**Boğazda sık görülen bakteriler: α-hemolitik streptokoklar ve burun florasındaki bakteriler.**",
  ["Burun florası da bulunur", "Steril değildir", "Burun florası da bulunur", "Slaytta verilmemiştir"], None, K24)
F(40, "Fusobacteria",
  "Slayta göre sağlıklı insanların intestinal mikrobiyotasında Bacteroidetes ve Firmicutes dışında sık görülen bakteriler arasında hangisi yer alır?",
  ["Fusobacteria", "Chlamydiae", "Cyanobacteria", "Spirochaetes", "Deinococcus-Thermus"],
  "**Sağlıklı insanlarda intestinal mikrobiyota sık görülen bakteriler: Firmicutes, Bacteroides, Proteobacteria, Actinobacteria, Fusobacteria, Verrucomicrobia.**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K40)
F(45, T45,
  "Slayttaki 'Flora ve obezite' şemasına göre Firmicutes/Bacteroidetes oranı hangi durumda daha yüksektir?",
  ["Obez bireylerde", "Zayıf (lean) bireylerde", "İkisinde eşittir", "Şemada oran gösterilmemiştir", "Yalnız çocuklarda"],
  "**Şema – Obese: Firmicute yüksek, Bacteroidetes çok düşük; Lean: Bacteroidetes daha yüksek.**",
  ["Bacteroidetes daha yüksektir", "Eşit değildir", "Göreceli miktar gösterilmiştir", "Şemada yaş yoktur"], None, K45)
F(32, "(S.sanguis, S.mutans, S.sobrinus ve S.mitis) yapışarak çoğalabilir.",
  "Slayta göre hem diş yüzeyindeki glikoprotein tabakaya yapışabilen hem de diş çürümelerinde rol alan türler hangileridir?",
  ["S. mutans ve S. sobrinus", "S. sanguis ve S. mitis", "Fusobacterium ve spiroketler", "S. sanguis ve Fusobacterium", "S. mitis ve spiroketler"],
  "**Glikoprotein tabakaya ... (S.sanguis, S.mutans, S.sobrinus ve S.mitis) yapışarak çoğalabilir.** Diş çürümelerinde rol alan: S.sobrinus ve S.mutans (slayt 33).",
  ["Yapışır; çürükte belirtilmemiştir", "Plağa sonradan katılır", "Çürükte belirtilmemiştir", "Çürükte belirtilmemiştir"], None, K32)
F(20, "Deride kalıcı ve geçici flora",
  "Slayta göre deride hangi flora tipleri bulunur?",
  ["Kalıcı ve geçici flora", "Yalnız geçici flora", "Yalnız kalıcı flora", "Hiç flora bulunmaz", "Yalnız mantar florası"],
  "**Cildin hiç bir bölgesi steril değil. Deride kalıcı ve geçici flora bulunur.**",
  ["Kalıcı flora da vardır", "Geçici flora da vardır", "Cildin hiçbir bölgesi steril değildir", "Bakteriler de vardır"], None, K20)
