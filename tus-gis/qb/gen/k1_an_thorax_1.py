# Thorax duvarı: slayt 1-16 (genel yapı, sınırlar, aperturalar, angulus sterni, tabakalar)
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]

K1 = "THORAX = TERS KONİ|**Tepesi yukarıda, tabanı aşağıda koni** şeklinde · İçinde: **akciğerler, pleura, mediastinum, kalp, pericardium, büyük damarlar, lenf ganglionları, trachea, oesophagus, sinirler**"
F(1, "Tepesi yukarıda, tabanı aşağıda koni şeklindedir.",
  "Slayta göre thorax'ın şekli nasıl tanımlanır?",
  ["Tepesi yukarıda, tabanı aşağıda koni şeklinde", "Tepesi aşağıda, tabanı yukarıda koni şeklinde", "Tam küre şeklinde",
   "Önden arkaya yassılaşmış disk şeklinde", "Düzgün kenarlı kübik yapıda"],
  "**Thorax: Göğüs. Tepesi yukarıda, tabanı aşağıda koni şeklindedir.**",
  ["Ters", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K1)
F(1, "pericardium, büyük damarlar, lenf ganglionları, trachea,",
  "Slayta göre thorax boşluğunda bulunan yapılar arasında hangisi yoktur?",
  ["Karaciğer", "Pleura", "Mediastinum", "Trachea", "Oesophagus"],
  "**Bu koninin içindeki boşlukta akciğerler, pleura, mediastinum, kalp, pericardium, büyük damarlar, lenf ganglionları, trachea, oesophagus ve sinirler bulunur.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K1)
F(1, "içindeki boşlukta akciğerler, pleura, mediastinum, kalp,",
  "Slayta göre thorax boşluğunda bulunan yapılar arasında hangisi sayılmıştır?",
  ["Lenf ganglionları", "Dalak", "Böbrekler", "Pankreas", "Mide"],
  "**...akciğerler, pleura, mediastinum, kalp, pericardium, büyük damarlar, lenf ganglionları, trachea, oesophagus ve sinirler bulunur.**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K1)

K4 = "THORAX DUVARI: ARKA-ÖN-YAN|**Arkada**: I-XII. torakal vertebralar + **discus intervertebralis**'ler · **Önde**: sternum (**processus xiphoideus, corpus sterni, manubrium sterni**) · **Lateralde**: costalar + intercostal aralığı kapatan **üç tabakalı yassı kaslar**"
F(4, " Arkada: I-XII. Torakal",
  "Slayta göre thorax duvarını arkada hangi yapılar oluşturur?",
  ["I-XII. torakal vertebralar ve discus intervertebralisler", "Sternum, processus xiphoideus ve arcus costalis", "Costalar ve intercostal aralığı kapatan kaslar",
   "Manubrium sterni ile corpus sterni birleşim yeri", "Diaphragma ve fascia endothoracica tabakaları"],
  "**Thorax duvarı — Arkada: I-XII. Torakal vertebralar ve discus intervertebralis'ler.**",
  ["Öndedir", "Lateraldedir", "Öndedir", "Slaytta yoktur"], None, K4)
F(4, " Önde: Sternum’un bölümleri",
  "Slayta göre thorax duvarını önde hangi yapı oluşturur?",
  ["Sternum'un bölümleri", "Torakal vertebralar", "Costalar", "Intercostal kaslar", "Discus intervertebralisler"],
  "**Önde: Sternum'un bölümleri olan processus xiphoideus, corpus sterni ve manubrium sterni.**",
  ["Arkadadır", "Lateraldedir", "Lateraldedir", "Arkadadır"], None, K4)
F(4, "sterni",
  "Slayta göre sternum'un bölümleri hangileridir?",
  ["Processus xiphoideus, corpus sterni, manubrium sterni", "Caput, collum ve corpus costae", "Angulus, tuberculum ve sulcus costae",
   "Apertura thoracis superior ve apertura inferior", "Arcus costalis ve cartilago costae'lar"],
  "**Sternum'un bölümleri olan processus xiphoideus, corpus sterni ve manubrium sterni.**",
  ["Costa bölümleridir", "Costa oluşumlarıdır", "Thorax girişleridir", "Kaburga yapılarıdır"], None, K4)
F(5, " Lateralde: Costalar ve birbirleriyle komşu costalar",
  "Slayta göre thorax duvarını lateralde hangi yapılar oluşturur?",
  ["Costalar ve intercostal aralığı kapatan üç tabakalı yassı kaslar", "Sternum ve ona tutunan kıkırdak kaburgalar",
   "Torakal vertebralar ve aralarındaki discus intervertebralisler", "Diaphragma ve m. transversus thoracis lifleri",
   "Fascia endothoracica ve altındaki pleura"],
  "**Lateralde: Costalar ve birbirleriyle komşu costalar arasındaki intercostal aralığı kapatan üç tabakadan oluşan yassı kaslar.**",
  ["Öndedir", "Arkadadır", "Slaytta yoktur", "İç yüzü örten yapılardır"], None, K4)
F(5, "arasındaki intercostal aralığı kapatan üç tabakadan oluşan",
  "Slayta göre intercostal aralığı kapatan yassı kaslar kaç tabakadan oluşur?",
  ["Üç", "Bir", "İki", "Dört", "Beş"],
  "**...intercostal aralığı kapatan üç tabakadan oluşan yassı kaslar.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K4)

K6 = "YUKARIDA DAR, AŞAĞIDA GENİŞ|Thorax = **düzensiz şekilli silindir** · Yukarıda **dar giriş: apertura thoracis superior** · Aşağıda **geniş giriş: apertura thoracis inferior**"
F(6, " Yukarıda dar (apertura thoracis superior) ve aşağıda",
  "Slayta göre thorax'ın yukarıdaki dar girişinin adı nedir?",
  ["Apertura thoracis superior", "Apertura thoracis inferior", "Angulus sterni", "Arcus costalis", "Hiatus aorticus"],
  "**Yukarıda dar (apertura thoracis superior) ve aşağıda geniş bir girişi (apertura thoracis inferior) olan düzensiz şekilli bir silindir.**",
  ["Aşağıdaki geniş giriştir", "Sternum üzerindeki açıdır", "Kıkırdak kaburga kemeridir", "Slaytta yoktur"], None, K6)
F(6, "geniş bir girişi (apertura thoracis inferior) olan",
  "Slayta göre thorax'ın aşağıdaki geniş girişinin adı nedir?",
  ["Apertura thoracis inferior", "Apertura thoracis superior", "Angulus sterni", "Membrana intercostalis externa", "Fascia endothoracica"],
  "**...aşağıda geniş bir girişi (apertura thoracis inferior) olan düzensiz şekilli bir silindir.**",
  ["Yukarıdaki dar giriştir", "Sternum üzerindeki açıdır", "Kıkırdak kaburgalar arasındaki zardır", "İç yüzü örten fasciadır"], None, K6)
F(6, "düzensiz şekilli bir silindir.",
  "Slayta göre thorax genel olarak hangi şekle benzetilir?",
  ["Düzensiz şekilli bir silindir", "Düzgün bir küp", "Yassı bir disk", "Üçgen prizma", "Kusursuz bir küre"],
  "**...olan düzensiz şekilli bir silindir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K6)

K7 = "APERTURA SUPERİOR: MANUBRİUM-1.COSTA-Th1|**Önde**: manubrium sterni'nin **üst kenarı** · **Yanlarda**: **1. costa**'lar · **Arkada**: **1. torakal vertebra**"
F(7, " Önde manubrium",
  "Slayta göre apertura thoracis superior'u önde hangi yapı sınırlar?",
  ["Manubrium sterni'nin üst kenarı", "Processus xiphoideus", "Corpus sterni'nin alt kenarı", "Arcus costalis", "12. torakal vertebra"],
  "**Apertura thoracis superior — Önde manubrium sterni'nin üst kenarı.**",
  ["Apertura inferior sınırıdır", "Slaytta yoktur", "Apertura inferior sınırıdır", "Apertura inferior sınırıdır"], None, K7)
F(7, " Yanlarda 1. costa’lar",
  "Slayta göre apertura thoracis superior'u yanlarda hangi yapı sınırlar?",
  ["1. costalar", "11. ve 12. costalar", "Arcus costalis", "Cartilago costae", "2.-6. kıkırdak kaburgalar"],
  "**Apertura thoracis superior — Yanlarda 1. costa'lar.**",
  ["Apertura inferior sınırıdır", "Apertura inferior sınırıdır", "Slaytta yoktur", "M. transversus thoracis sonlanma yeridir"], None, K7)
F(7, " Arkada 1. torakal",
  "Slayta göre apertura thoracis superior'u arkada hangi yapı sınırlar?",
  ["1. torakal vertebra", "12. torakal vertebra", "5. torakal vertebra", "7. servikal vertebra", "1. lumbal vertebra"],
  "**Apertura thoracis superior — Arkada 1. torakal vertebra.**",
  ["Apertura inferior sınırıdır", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K7)

K8 = "APERTURA İNFERİOR: XİPHOİD-ARCUS-11/12-Th12|**Önde**: processus **xiphoideus** · **Ön-yanlarda**: **arcus costalis** · **Arka-yanlarda**: **11. ve 12. costa**'lar · **Arkada**: **12. torakal vertebra**"
F(8, " Önde processus",
  "Slayta göre apertura thoracis inferior'u önde hangi yapı sınırlar?",
  ["Processus xiphoideus", "Manubrium sterni'nin üst kenarı", "Corpus sterni'nin üst kenarı", "1. costa", "Angulus sterni"],
  "**Apertura thoracis inferior — Önde processus xiphoideus.**",
  ["Apertura superior sınırıdır", "Slaytta yoktur", "Apertura superior sınırıdır", "Slaytta yoktur"], None, K8)
F(8, " Ön-yanlarda arcus",
  "Slayta göre apertura thoracis inferior'u ön-yanlarda hangi yapı sınırlar?",
  ["Arcus costalis", "1. costalar", "Manubrium sterni", "12. torakal vertebra", "Discus intervertebralis"],
  "**Apertura thoracis inferior — Ön-yanlarda arcus costalis.**",
  ["Apertura superior sınırıdır", "Apertura superior sınırıdır", "Arkadadır", "Slaytta yoktur"], None, K8)
F(8, " Arka yanlarda 11. ve",
  "Slayta göre apertura thoracis inferior'u arka-yanlarda hangi yapılar sınırlar?",
  ["11. ve 12. costalar", "1. ve 2. costalar", "2.-6. kıkırdak kaburgalar", "7.-10. costalar", "Yalnızca 12. costa"],
  "**Apertura thoracis inferior — Arka yanlarda 11. ve 12. costa'lar.**",
  ["Apertura superior sınırıdır", "M. transversus thoracis ile ilgilidir", "Slaytta yoktur", "İkisi birlikte verilmiştir"], None, K8)
F(8, " Arkada 12. torakal",
  "Slayta göre apertura thoracis inferior'u arkada hangi yapı sınırlar?",
  ["12. torakal vertebra", "1. torakal vertebra", "5. torakal vertebra", "1. lumbal vertebra", "7. servikal vertebra"],
  "**Apertura thoracis inferior — Arkada 12. torakal vertebra.**",
  ["Apertura superior sınırıdır", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K8)
F(8, "Apertura thoracis",
  "Apertura thoracis superior ve inferior sınırlarına ait eşleştirmelerden hangisi slayta göre yanlıştır?",
  ["Apertura superior – arkada 12. torakal vertebra", "Apertura superior – önde manubrium sterni'nin üst kenarı",
   "Apertura superior – yanlarda 1. costalar", "Apertura inferior – önde processus xiphoideus", "Apertura inferior – ön-yanlarda arcus costalis"],
  "**Apertura thoracis superior — Arkada 1. torakal vertebra; Apertura thoracis inferior — Arkada 12. torakal vertebra.**",
  ["Doğru", "Doğru", "Doğru", "Doğru"],
  "Tuzak: Üstte Th1, altta Th12.", K8)

K10 = "ANGULUS STERNİ = LOUİS AÇISI = Th4-Th5|**Manubrium sterni + corpus sterni** birleşim yerinde, **açıklığı arkaya bakan** açı · Oryantasyonda **Th4-Th5 arası discus intervertebralis** seviyesi"
F(10, "Angulus sterni (Louis",
  "Slayta göre angulus sterni'nin diğer adı nedir?",
  ["Louis açısı", "Sibson açısı", "Treitz açısı", "His açısı", "Cobb açısı"],
  "**Angulus sterni (Louis açısı).**",
  ["Sibson fasyası vardır, açı değil", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K10)
F(10, "açısı): Manibrium sterni",
  "Slayta göre angulus sterni nerede bulunur?",
  ["Manubrium sterni ile corpus sterni'nin birleşim yerinde", "Corpus sterni ile processus xiphoideus birleşiminde",
   "Sternum ile 1. kıkırdak kaburga birleşiminde", "Arcus costalis üzerinde", "Manubrium sterni'nin üst kenarında"],
  "**Angulus sterni (Louis açısı): Manibrium sterni ile corpus sterni'nin birleşim yerinde açıklığı arkaya bakan açı.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Apertura superior sınırıdır"], None, K10)
F(10, "birleşim yerinde açıklığı",
  "Slayta göre angulus sterni'nin açıklığı hangi yöne bakar?",
  ["Arkaya", "Öne", "Yukarıya", "Aşağıya", "Sola"],
  "**...birleşim yerinde açıklığı arkaya bakan açı.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K10)
F(10, "bakımından Th 4 ve Th 5 arasındaki discus",
  "Slayta göre angulus sterni oryantasyon bakımından hangi seviyededir?",
  ["Th4 ve Th5 arasındaki discus intervertebralis", "Th1 ve Th2 arasındaki discus intervertebralis",
   "Th7 ve Th8 arasındaki discus intervertebralis", "Th12 ve L1 arasındaki discus intervertebralis", "C7 ve Th1 arasındaki discus intervertebralis"],
  "**Bu açı oryantasyon bakımından Th4 ve Th5 arasındaki discus intervertebralis seviyesindedir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K10)
F(10, "arasındaki",
  "Bir hastada göğüs ön duvarında manubrium ile corpus sterni birleşiminde öne doğru çıkıntı yapan açı palpe ediliyor. Slayta göre bu nokta hangi vertebra seviyesine karşılık gelir?",
  ["Th4-Th5 arası", "Th1 seviyesi", "Th8 seviyesi", "Th12 seviyesi", "C7 seviyesi"],
  "**Angulus sterni ... Th4 ve Th5 arasındaki discus intervertebralis seviyesindedir.**",
  ["Apertura superior arka sınırıdır", "Slaytta yoktur", "Apertura inferior arka sınırıdır", "Slaytta yoktur"], None, K10)

K12 = "THORAX ANATOMİSİ 4 BAŞLIK|**Thorax duvarı · Cavitas pleuralis'ler · Pulmones · Mediastinum**"
F(12, "THORAX Anatomisi",
  "Slayta göre thorax anatomisi başlıkları arasında hangisi yoktur?",
  ["Cavitas abdominalis", "Thorax duvarı", "Cavitas pleuralis'ler", "Pulmones", "Mediastinum"],
  "**THORAX Anatomisi: Thorax duvarı, Cavitas pleuralis'ler, Pulmones, Mediastinum.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K12)
F(12, " Cavitas pleuralis’ler",
  "Slayta göre thorax anatomisi başlıkları arasında hangisi sayılmıştır?",
  ["Cavitas pleuralis'ler", "Cavitas pelvis", "Cavitas oris", "Cavitas nasi", "Cavitas cranii"],
  "**THORAX Anatomisi: Thorax duvarı, Cavitas pleuralis'ler, Pulmones, Mediastinum.**",
  ["Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır", "Sayılmamıştır"], None, K12)

K14 = "APERTURA SUPERİOR KESİTİ|Kesitte: **columna vertebralis, mediastinum, sağ ve sol cavitas pleuralis, costa I, manubrium sterni, oesophagus, trachea, v. jugularis interna, corpus sterni, processus xiphoideus, angulus sterni**"
F(14, "Sol cavitas pleuralis",
  "Slayttaki apertura thoracis superior şemasında mediastinum'un iki yanında hangi boşluklar yer alır?",
  ["Sağ ve sol cavitas pleuralis", "Sağ ve sol cavitas pericardialis", "Sağ ve sol cavitas abdominalis",
   "Sağ ve sol sinus transversus", "Sağ ve sol recessus costodiaphragmaticus"],
  "**Apertura thoracis superior şeması: Mediastinum, Sol cavitas pleuralis, sağ cavitas pleuralis.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K14)
F(14, "Oesophagus",
  "Slayttaki thorax kesiti şemasında yer alan yapılar arasında hangisi yoktur?",
  ["Ren dexter", "Oesophagus", "Manubrium sterni", "Columna vertebralis", "Processus xiphoideus"],
  "**Şemada: Columna vertebralis, Mediastinum, cavitas pleuralis, Costa I, Manubrium sterni, Oesophagus, Trachea, V. jugularis interna, Corpus sterni, Processus xiphoideus.**",
  ["Şemada vardır", "Şemada vardır", "Şemada vardır", "Şemada vardır"], None, K14)

K15 = "THORAX YÜKSEKLİĞİ: 15-19 / 26-30 / 30-35|**Önde 15-19 cm** · **Arkada 26-30 cm** · **Yanlarda 30-35 cm**"
F(15, "Önde: 15-19 cm.,",
  "Slayta göre thorax'ın önde yüksekliği kaç cm'dir?",
  ["15-19 cm", "26-30 cm", "30-35 cm", "5-9 cm", "40-45 cm"],
  "**Thorax'ın yüksekliği — Önde: 15-19 cm.**",
  ["Arkadaki ölçüdür", "Yanlardaki ölçüdür", "Slaytta yoktur", "Slaytta yoktur"], None, K15)
F(15, "Arkada: 26-30 cm.,",
  "Slayta göre thorax'ın arkada yüksekliği kaç cm'dir?",
  ["26-30 cm", "15-19 cm", "30-35 cm", "10-14 cm", "40-45 cm"],
  "**Thorax'ın yüksekliği — Arkada: 26-30 cm.**",
  ["Öndeki ölçüdür", "Yanlardaki ölçüdür", "Slaytta yoktur", "Slaytta yoktur"], None, K15)
F(15, "Yanlarda: 30-35 cm.",
  "Slayta göre thorax'ın yanlarda yüksekliği kaç cm'dir?",
  ["30-35 cm", "15-19 cm", "26-30 cm", "20-25 cm", "36-40 cm"],
  "**Thorax'ın yüksekliği — Yanlarda: 30-35 cm.**",
  ["Öndeki ölçüdür", "Arkadaki ölçüdür", "Slaytta yoktur", "Slaytta yoktur"], None, K15)
F(15, "Thorax’ın yüksekliği",
  "Slayta göre thorax en yüksek hangi tarafta ölçülür?",
  ["Yanlarda", "Önde", "Arkada", "Önde ve arkada eşit", "Her yerde eşittir"],
  "**Önde: 15-19 cm., Arkada: 26-30 cm., Yanlarda: 30-35 cm.**",
  ["En kısa yerdir", "Yanlardan kısadır", "Farklıdır", "Farklıdır"], None, K15)

K16 = "GÖĞÜS ÖN DUVARI TABAKALARI|**Deri** (kalın, bazı erkeklerde kıllı, yağ bezi fazla) · **Deri altı** (yağ azdır; bazen **m. sternalis**, arter, ven, sinir) · **Fascia pectoralis** (m. pectoralis major'u örter, **sternuma sıkıca yapışır**) · **Yüzeyel kas katı** (**m. SCM, m. pectoralis major, m. rectus abdominis** başlangıcı) · **Kemik katı** (**sternum**)"
F(16, "Deri: Kalın olup bazı erkeklerde kıllıdır. Yağ bezleri",
  "Slayta göre göğüs ön duvarı derisinin özellikleri hangileridir?",
  ["Kalındır, bazı erkeklerde kıllıdır, yağ bezleri fazladır", "İncedir, hiç kıl ve yağ bezi içermez",
   "Kalındır ancak kılsızdır ve yağ bezleri azdır", "İncedir ve yağ dokusu çok fazladır",
   "Yalnızca kas lifinden oluşur, bez içermez"],
  "**Deri: Kalın olup bazı erkeklerde kıllıdır. Yağ bezleri fazladır.**",
  ["Ters", "Yağ bezleri fazladır", "Kalındır", "Slaytta yoktur"], None, K16)
F(16, "Deri altı tabakası: Yağ dokusu azdır. Bazen burada m.",
  "Slayta göre göğüs ön duvarı deri altı tabakasında bazen hangi kas bulunur?",
  ["M. sternalis", "M. transversus thoracis", "M. intercostalis intimi", "M. pectoralis minor", "Diaphragma"],
  "**Deri altı tabakası: Yağ dokusu azdır. Bazen burada m. sternalis denilen bir kas, arterler, venler ve sinirler bulunur.**",
  ["Göğüs ön duvarının iç yüzündedir", "Kaburga arasındadır", "Slaytta yoktur", "Slaytta yoktur"], None, K16)
F(16, "sternalis denilen bir kas, arterler, venler ve sinirler",
  "Slayta göre göğüs ön duvarı deri altı tabakasında yağ dokusu nasıldır?",
  ["Azdır", "Çok fazladır", "Hiç yoktur", "Yalnızca kadınlarda vardır", "Yalnızca sternum üzerinde vardır"],
  "**Deri altı tabakası: Yağ dokusu azdır.**",
  ["Ters", "Azdır ama vardır", "Slaytta yoktur", "Slaytta yoktur"], None, K16)
F(16, "Fascia pectoralis: M. pectoralis major’u örten fascia’dır.",
  "Slayta göre fascia pectoralis hangi kası örter?",
  ["M. pectoralis major", "M. transversus thoracis", "M. sternalis", "M. rectus abdominis", "M. intercostalis externus"],
  "**Fascia pectoralis: M. pectoralis major'u örten fascia'dır.**",
  ["İç yüzdeki kastır", "Deri altındaki kastır", "Yüzeyel kas katındadır ama fascia onu örtmez", "Kaburga arası kastır"], None, K16)
F(16, "Sternuma sıkıca yapışır.",
  "Slayta göre fascia pectoralis hangi yapıya sıkıca yapışır?",
  ["Sternum", "Clavicula", "Costa XII", "Processus xiphoideus dışındaki tüm kaburgalar", "Columna vertebralis"],
  "**Fascia pectoralis ... Sternuma sıkıca yapışır.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K16)
F(16, "Yüzeyel kas katı: Bu bölgede m. scm, m. pectoralis major",
  "Slayta göre göğüs ön duvarı yüzeyel kas katında hangi kaslar bulunur?",
  ["M. SCM, m. pectoralis major ve m. rectus abdominis'in başlangıç kısımları", "M. transversus thoracis ve m. intercostales intimi lifleri",
   "Yalnızca m. sternalis ve fascia pectoralis", "Diaphragma ve m. intercostales interni lifleri",
   "M. latissimus dorsi ve m. trapezius lifleri"],
  "**Yüzeyel kas katı: Bu bölgede m. scm, m. pectoralis major ve m. rectus abdominis'in başlangıç kısımları bulunur.**",
  ["İç yüzdeki kaslardır", "Deri altı tabakasındadır", "Slaytta yoktur", "Slaytta yoktur"], None, K16)
F(16, "Kemik katı: Sternum bulunur.",
  "Slayta göre göğüs ön duvarının kemik katında hangi yapı bulunur?",
  ["Sternum", "Clavicula", "Scapula", "Columna vertebralis", "Costa XII"],
  "**Kemik katı: Sternum bulunur.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Thorax duvarının arkasındadır", "Slaytta yoktur"], None, K16)
F(16, "Bu bölgenin tabakaları",
  "Slayta göre göğüs ön duvarı tabakaları arasında hangisi sayılmamıştır?",
  ["Fascia endothoracica", "Deri", "Deri altı tabakası", "Fascia pectoralis", "Kemik katı"],
  "**Bu bölgenin tabakaları: Deri, Deri altı tabakası, Fascia pectoralis, Yüzeyel kas katı, Kemik katı.** Fascia endothoracica göğüs kafesinin iç yüzünü örter (slayt 27).",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K16)
