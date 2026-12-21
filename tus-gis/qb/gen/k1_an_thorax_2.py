# Thorax duvarı: slayt 18-30 (m. transversus thoracis, intercostal kaslar, fascia endothoracica, T5/T7/T8 kesitleri)
R4 = ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"]
R3 = ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"]

K18 = "M. TRANSVERSUS THORACIS|**İç yüzde**: göğüs ön duvarının iç yüzü · **Başlangıç**: sternum alt ucu + buraya tutunan kıkırdak kaburgalar · **Bitiş**: yukarı-dışa giderek **2.-6. kıkırdak kaburgalar** · **Sinir**: intercostal sinirler · **İş**: kaburgaları aşağı çeker, **ekspirasyona** yardım"
F(18, "M. transversus thoracis: Göğüs ön duvarının iç yüzünde",
  "Slayta göre m. transversus thoracis nerede bulunur?",
  ["Göğüs ön duvarının iç yüzünde", "Göğüs ön duvarının dış yüzünde", "Göğüs arka duvarının iç yüzünde",
   "Diaphragmanın alt yüzünde", "Boyun ön duvarının iç yüzünde"],
  "**M. transversus thoracis: Göğüs ön duvarının iç yüzünde bulunur.**",
  ["İç yüzdedir", "Ön duvardadır", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "Bu kaslar sternum’un alt ucundan ve buraya tutunan",
  "Slayta göre m. transversus thoracis nereden başlar?",
  ["Sternum'un alt ucundan ve buraya tutunan kıkırdak kaburgalardan",
   "Manubrium sterni'nin üst kenarından ve claviculadan", "Tuberculum costae hizasındaki kemik çıkıntıdan",
   "Angulus costae ile omurlar arasındaki alandan", "I. kaburganın iç kenarı boyunca uzanan alandan"],
  "**Bu kaslar sternum'un alt ucundan ve buraya tutunan kıkırdak kaburgalardan başlar.**",
  ["Alt uçtan başlar", "Bu m. intercostales externi'nin başlangıcıdır", "Burası m. intercostales interni ile ilgilidir",
   "Burası fascia endothoracica ile ilgilidir"], None, K18)
F(18, "Yukarı ve dışa doğru uzanarak 2.-6. kıkırdak kaburgalarda",
  "Slayta göre m. transversus thoracis nerede sonlanır?",
  ["2.-6. kıkırdak kaburgalarda", "1.-4. kıkırdak kaburgalarda", "7.-10. kıkırdak kaburgalarda",
   "11. ve 12. kaburgalarda", "Processus xiphoideus'ta"],
  "**Yukarı ve dışa doğru uzanarak 2.-6. kıkırdak kaburgalarda sonlanırlar.**",
  ["2.-6. arasıdır", "2.-6. arasıdır", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "Yukarı ve dışa doğru uzanarak",
  "Slayta göre m. transversus thoracis lifleri hangi yöne uzanır?",
  ["Yukarı ve dışa doğru", "Aşağı ve dışa doğru", "Yukarı ve içe doğru",
   "Aşağı ve içe doğru", "Tam yatay olarak"],
  "**Yukarı ve dışa doğru uzanarak 2.-6. kıkırdak kaburgalarda sonlanırlar.**",
  ["Yukarı uzanır", "Dışa uzanır", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "İntercostal sinirler tarafından innerve edilir.",
  "Slayta göre m. transversus thoracis'i hangi sinirler innerve eder?",
  ["İntercostal sinirler", "N. phrenicus", "N. vagus", "N. thoracicus longus", "Truncus sympathicus dalları"],
  "**İntercostal sinirler tarafından innerve edilir.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "Kaburgaları aşağı doğru çekerek expirationa yardım eder.",
  "Slayta göre m. transversus thoracis'in fonksiyonu nedir?",
  ["Kaburgaları aşağı çekerek ekspirasyona yardım etmek", "Kaburgaları yukarı kaldırarak inspirasyona yardım etmek",
   "Sternumu öne itmek", "Diaphragmayı aşağı çekmek", "Columna vertebralis'i yana eğmek"],
  "**Kaburgaları aşağı doğru çekerek expirationa yardım eder.**",
  ["İnspirasyon değil ekspirasyon", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K18)
F(18, "Bu kaslar sternum’un alt ucundan",
  "Slaytta m. transversus thoracis için verilenlerden hangisi yanlıştır?",
  ["Göğüs ön duvarının dış yüzündedir", "Göğüs ön duvarının iç yüzündedir",
   "Sternum'un alt ucundan başlar", "2.-6. kıkırdak kaburgalarda sonlanır", "Ekspirasyona yardım eder"],
  "**M. transversus thoracis: Göğüs ön duvarının iç yüzünde bulunur.** Slaytta dış yüz denmemiştir.",
  ["Slaytta böyle yazar", "Slaytta böyle yazar", "Slaytta böyle yazar", "Slaytta böyle yazar"], None, K18)

K19 = "SLAYT 19: M. TRANSVERSUS THORACIS ÇİZİMİ|Etiket: **m. transversus thoracis** · Göğüs ön duvarının **iç yüzünü** gösteren çizim"
F(19, "m. transversus thoracis",
  "Slayt 19'daki çizimde hangi kas etiketlenmiştir?",
  ["M. transversus thoracis", "M. intercostales externi", "M. intercostales interni",
   "M. intercostales intimi", "M. pectoralis major"],
  "**Slayt 19'daki etiket: m. transversus thoracis.**",
  ["Etiket bu değildir", "Etiket bu değildir", "Etiket bu değildir", "Etiket bu değildir"], None, K19)

K20 = "ÜÇ İNTERCOSTAL KAS|**m. intercostales externi** · **m. intercostales interni** · **m. intercostales intimi** · Lifler: **üstteki kaburganın alt kenarından** başlar, **alttaki kaburganın üst kenarına** tutunur"
F(20, "m. intercostales externi",
  "Slayt 20'de intercostal kaslardan hangisi sayılmamıştır?",
  ["M. transversus thoracis", "M. intercostales externi", "M. intercostales interni",
   "M. intercostales intimi", "Hepsi sayılmıştır"],
  "**Slayt 20: m. intercostales externi, m. intercostales interni, m. intercostales intimi.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Üçü sayılmıştır"], None, K20)
F(20, "Lifleri üstteki kaburganın alt kenarından başlar ve alttaki",
  "Slayt 20'ye göre lifler nereden başlayıp nereye tutunur?",
  ["Üstteki kaburganın alt kenarından başlar, alttaki kaburganın üst kenarına tutunur",
   "Alttaki kaburganın üst kenarından başlar, üstteki kaburganın alt kenarına tutunur",
   "Sternumdan başlar, angulus costae'ya tutunur",
   "Tuberculum costae'dan başlar, sulcus costae'ya tutunur",
   "Omur gövdesinden başlar, sternuma tutunur"],
  "**Lifleri üstteki kaburganın alt kenarından başlar ve alttaki kaburganın üst kenarına tutunur.**",
  ["Ters yönde yazılmış", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K20)

K22 = "M. INTERCOSTALES EXTERNI|**En dıştaki** kas, **12 kaburga arasındaki 11 aralıkta** · **Arkada** tuberculum costae hizasından, **önde** kemik-kıkırdak costa birleşimine kadar · İleride **membrana intercostales externi** olarak devam · **Son iki aralıkta** kaburga ucuna kadar kas lifi · Lifler: üstteki kaburganın alt kenarı → alttaki kaburganın üst kenarı · Üst ucu **omur gövdesine daha yakın** · **İnspirasyon**"
F(22, "M. intercostales externi: Dışta olanıdır ve 12 kaburga arasındaki",
  "Slayta göre m. intercostales externi kaç aralıkta bulunur?",
  ["11", "9", "10", "12", "13"],
  "**M. intercostales externi: Dışta olanıdır ve 12 kaburga arasındaki 11 aralıkta bulunur.**",
  ["Slaytta 11 yazar", "Slaytta 11 yazar", "Slaytta 11 yazar", "Slaytta 11 yazar"], None, K22)
F(22, "M. intercostales externi: Dışta olanıdır",
  "Slayta göre m. intercostales externi intercostal kaslar içinde nerede yer alır?",
  ["En dışta", "En içte", "Ortada", "Sulcus costae'nin içinde", "Fascia endothoracica'nın altında"],
  "**M. intercostales externi: Dışta olanıdır...**",
  ["Dıştadır", "Dıştadır", "Slaytta yoktur", "Slaytta yoktur"], None, K22)
F(22, "Arkada tuberculum costae hizasından, önde kemik costae ile",
  "Slayta göre m. intercostales externi arkada nereden başlar?",
  ["Tuberculum costae hizasından", "Angulus costae'dan", "Omur gövdesinden",
   "Processus transversus'tan", "Sulcus costae'dan"],
  "**Arkada tuberculum costae hizasından, önde kemik costae ile kıkırdak costae birleşim yerine kadar gelir.**",
  ["Burası m. intercostales interni sınırıdır", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K22)
F(22, "önde kemik costae ile kıkırdak costae birleşim yerine kadar gelir.",
  "Slayta göre m. intercostales externi önde nereye kadar gelir?",
  ["Kemik costae ile kıkırdak costae birleşim yerine", "Sternum kenarındaki kıkırdak kaburgalara",
   "Processus xiphoideus ve arcus costalis hizasına", "Linea mediana anterior ile sternum kenarına",
   "Angulus sterni ile manubrium birleşim yerine"],
  "**...önde kemik costae ile kıkırdak costae birleşim yerine kadar gelir.**",
  ["Sternuma kadar gelen m. intercostales interni'dir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K22)
F(22, "Kıkırdak kaburgalar arasında membrana intercostales externi",
  "Slayta göre m. intercostales externi kıkırdak kaburgalar arasında ne olarak devam eder?",
  ["Membrana intercostales externi", "Membrana intercostalis interna", "Fascia endothoracica",
   "Fascia subserosa", "Fascia pectoralis"],
  "**Kıkırdak kaburgalar arasında membrana intercostales externi olarak devam eder.**",
  ["Bu m. intercostales interni'nin devamıdır", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K22)
F(22, "Son iki aralıkta ise kaburgaların ucuna kadar kas lifi şeklinde",
  "Slayta göre son iki aralıkta m. intercostales externi nasıl devam eder?",
  ["Kaburgaların ucuna kadar kas lifi şeklinde", "Yalnızca membran şeklinde", "Hiç bulunmaz",
   "Yalnızca tuberculum costae'ya kadar", "Fascia olarak"],
  "**Son iki aralıkta ise kaburgaların ucuna kadar kas lifi şeklinde devam eder.**",
  ["Kas lifi şeklindedir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K22)
F(22, "Kasın üst ucu omur gövdesine daha yakındır.",
  "Slayta göre m. intercostales externi'nin üst ucu için ne söylenmiştir?",
  ["Omur gövdesine daha yakındır", "Sternuma daha yakındır", "Angulus costae'ya daha yakındır",
   "Processus xiphoideus'a daha yakındır", "Clavicula'ya daha yakındır"],
  "**Kasın üst ucu omur gövdesine daha yakındır.**",
  ["Slaytta omur gövdesi yazar", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K22)
F(22, "Fonksiyonu: İnspiration yaptırırlar.",
  "Slayta göre m. intercostales externi'nin fonksiyonu nedir?",
  ["İnspirasyon yaptırmak", "Ekspirasyona yardım etmek", "Kaburgaları aşağı çekmek",
   "Diaphragmayı yukarı itmek", "Sternumu sabitlemek"],
  "**Fonksiyonu: İnspiration yaptırırlar.**",
  ["Ekspirasyon m. intercostales interni'dir", "Aşağı çekmek ekspirasyondur", "Slaytta yoktur", "Slaytta yoktur"], None, K22)
F(22, "Lifleri üstteki kaburganın alt kenarından başlar ve alttaki",
  "Slayt 22'ye göre m. intercostales externi lifleri için hangisi doğrudur?",
  ["Üstteki kaburganın alt kenarından başlar", "Alttaki kaburganın üst kenarından başlar",
   "Sternumdan başlar", "Omur gövdesinden başlar", "Sulcus costae'den başlar"],
  "**Lifleri üstteki kaburganın alt kenarından başlar ve alttaki kaburganın üst kenarına tutunur.**",
  ["Bu m. intercostales interni'dir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K22)

K23 = "SLAYT 23: ÜÇ ETİKET|**m. intercostales externi** · **membrana intercostalis interna** · **m. intercostales interni**"
F(23, "membrana intercostalis interna",
  "Slayt 23'teki etiketler arasında hangisi vardır?",
  ["Membrana intercostalis interna", "Fascia endothoracica", "Fascia subserosa",
   "M. transversus thoracis", "Ductus thoracicus"],
  "**Slayt 23 etiketleri: m. intercostales externi, membrana intercostalis interna, m. intercostales interni.**",
  ["Bu slayt 27'dedir", "Bu slayt 27'dedir", "Bu slayt 19'dadır", "Bu slayt 29'dadır"], None, K23)

K24 = "M. INTERCOSTALES INTERNI|**11 adet** · **Sternum → angulus costae** arası **kas lifi** · **Angulus costae → omurlar** arası **membrana intercostalis interna** · Lifler: **kaburganın üst kenarından** başlar, yukarı uzanır, **üstteki kaburganın alt kenarında** sonlanır · Yön: **externi'yi çaprazlar** · **Ekspirasyon**"
F(24, "M. intercostales interni: 11 adet kastır.",
  "Slayta göre m. intercostales interni kaç adettir?",
  ["11", "9", "10", "12", "6"],
  "**M. intercostales interni: 11 adet kastır.**",
  ["Slaytta 11 yazar", "Slaytta 11 yazar", "Slaytta 11 yazar", "Slaytta 11 yazar"], None, K24)
F(24, "Bu kaslar sternum’dan angulus costae’ya kadar olan alanda kas",
  "Slayta göre m. intercostales interni hangi alanda kas lifi olarak bulunur?",
  ["Sternum'dan angulus costae'ya kadar", "Angulus costae'dan omurlara kadar",
   "Tuberculum costae'dan sternuma kadar", "Yalnızca kıkırdak kaburgalar arasında",
   "Yalnızca son iki aralıkta"],
  "**Bu kaslar sternum'dan angulus costae'ya kadar olan alanda kas lifi olarak bulunur.**",
  ["Orası membran olarak devam eder", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K24)
F(24, "Angulus costae’dan omurlara kadar olan alanda ise membrana",
  "Slayta göre angulus costae ile omurlar arasında m. intercostales interni ne olarak devam eder?",
  ["Membrana intercostalis interna", "Membrana intercostales externa", "Fascia endothoracica",
   "Fascia subserosa", "Kas lifi"],
  "**Angulus costae'dan omurlara kadar olan alanda ise membrana intercostalis interna olarak devam eder.**",
  ["O, externi'nin devamıdır", "Slaytta yoktur", "Slaytta yoktur", "Orada kas lifi yoktur"], None, K24)
F(24, "Bu kasın lifleri kaburganın üst kenarından başlar yukarı doğru",
  "Slayta göre m. intercostales interni lifleri nereden başlar?",
  ["Kaburganın üst kenarından", "Kaburganın alt kenarından", "Tuberculum costae'dan",
   "Sulcus costae'den", "Omur gövdesinden"],
  "**Bu kasın lifleri kaburganın üst kenarından başlar yukarı doğru uzanarak üstteki kaburganın alt kenarında sonlanır.**",
  ["Alt kenardan başlayan externi'dir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K24)
F(24, "uzanarak üstteki kaburganın alt kenarında sonlanır.",
  "Slayta göre m. intercostales interni lifleri nerede sonlanır?",
  ["Üstteki kaburganın alt kenarında", "Alttaki kaburganın üst kenarında", "Sternumda",
   "Angulus costae'da", "Processus xiphoideus'ta"],
  "**...yukarı doğru uzanarak üstteki kaburganın alt kenarında sonlanır.**",
  ["Bu externi'nin sonlanmasıdır", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K24)
F(24, "Liflerin yönü m. intercostalis externi’nin liflerini çaprazlayacak",
  "Slayta göre m. intercostales interni liflerinin yönü nasıldır?",
  ["M. intercostalis externi'nin liflerini çaprazlar", "M. intercostalis externi ile tamamen paraleldir",
   "Tam dikey uzanır", "Tam yatay uzanır", "Sulcus costae boyunca uzanır"],
  "**Liflerin yönü m. intercostalis externi'nin liflerini çaprazlayacak şekildedir.**",
  ["Çaprazlar, paralel değildir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K24)
F(24, "Fonksiyonları: Ekspirasyona yardım ederler.",
  "Slayta göre m. intercostales interni'nin fonksiyonu nedir?",
  ["Ekspirasyona yardım etmek", "İnspirasyon yaptırmak", "Kaburgaları yukarı kaldırmak",
   "Diaphragmayı aşağı çekmek", "Sternumu öne itmek"],
  "**Fonksiyonları: Ekspirasyona yardım ederler.**",
  ["İnspirasyon externi'dir", "Yukarı kaldırmak inspirasyondur", "Slaytta yoktur", "Slaytta yoktur"], None, K24)

K25 = "M. INTERCOSTALES INTIMI|**interni** liflerinin bir kısmı **sulcus costae'nin iç kenarına**, bir kısmı **dış kenarına** tutunur · İki lif grubu arasından **v. a. n. intercostales** geçer · Damar-sinirin **iç tarafında** kalan lifler = **intimi** · **Ekspirasyon** · Sinir: **n. intercostales**"
F(25, "bir kısmı sulcus costae’nin iç kenarına, bir kısmıda dış",
  "Slayta göre m. intercostales interni liflerinin bir kısmı nereye tutunur?",
  ["Sulcus costae'nin iç ve dış kenarına", "Tuberculum costae ve angulus costae'ya",
   "Angulus costae ile omurlar arasındaki alana", "Sternumun arka yüzü ve processus xiphoideusa",
   "Omur gövdesi ve discus intervertebralise"],
  "**M. intercostales intimi: M. intercostales interni'nin liflerinin bir kısmı sulcus costae'nin iç kenarına, bir kısmıda dış kenarına tutunur.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K25)
F(25, "İki lif grubu arasından v. a. n. intercostales’ler geçer.",
  "Slayta göre iki lif grubu arasından ne geçer?",
  ["V. a. n. intercostales", "Ductus thoracicus", "N. phrenicus", "V. azygos", "Truncus sympathicus"],
  "**İki lif grubu arasından v. a. n. intercostales'ler geçer.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K25)
F(25, "V. a. n. intercostales’lerin iç tarafında kalan kas lifleri m.",
  "Slayta göre m. intercostales intimi hangi lifleri kapsar?",
  ["V. a. n. intercostales'lerin iç tarafında kalan lifleri", "V. a. n. intercostales'lerin dış tarafında kalan lifleri",
   "Sulcus costae'nin üstünde kalan lifleri", "Sternuma tutunan lifleri", "Omurlara tutunan lifleri"],
  "**V. a. n. intercostales'lerin iç tarafında kalan kas lifleri m. intercostales intimi olarak adlandırılır.**",
  ["İç taraftadır", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K25)
F(25, "Fonksiyonları: Kaburgaları aşağı doğru çekerek ekspirasyona",
  "Slayta göre m. intercostales intimi'nin fonksiyonu nedir?",
  ["Kaburgaları aşağı çekerek ekspirasyona yardım etmek", "Kaburgaları yukarı kaldırıp inspirasyon yaptırmak",
   "Sternumu sabitlemek", "Diaphragmayı aşağı çekmek", "Omurları yana eğmek"],
  "**Fonksiyonları: Kaburgaları aşağı doğru çekerek ekspirasyona yardım ederler.**",
  ["İnspirasyon externi'dir", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K25)
F(25, "Sinirleri: N. intercostales.",
  "Slayta göre m. intercostales intimi'nin siniri hangisidir?",
  ["N. intercostales", "N. phrenicus", "N. vagus", "N. thoracodorsalis", "N. thoracicus longus"],
  "**Sinirleri: N. intercostales.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K25)

K26 = "SLAYT 26: V.A.N. INTERCOSTALIS|Etiket: **v.a.n. intercostalis** (ven-arter-sinir)"
F(26, "v.a.n. intercostalis",
  "Slayt 26'da hangi yapı etiketlenmiştir?",
  ["V.a.n. intercostalis", "Ductus thoracicus", "V. azygos", "N. phrenicus", "Aorta descendens"],
  "**Slayt 26'daki etiket: v.a.n. intercostalis.**",
  ["Bu slayt 29'dadır", "Bu slayt 28'dedir", "Bu slayt 29'dadır", "Bu slayt 28'dedir"], None, K26)

K27 = "FASCIA ENDOTHORACICA|Göğüs kafesinin **iç yüzünü** örter · Boyunda **fascia prevertebralis** ile devam · Önde **I. kaburga iç kenarı** boyunca **skalen kas fasciaları (Sibson fasyası)** ile · Sternum arkasında **fascia cervicalis'in lamina pretrachealis**'i ile · Aşağıda **diaphragmanın üst yüzünü** örter, **fascia transversalis** ile devam · Pleura ile arasında **fascia subserosa**"
F(27, "Fascia endothoracica: Göğüs kafesinin iç yüzünü örten fasciadır.",
  "Slayta göre fascia endothoracica neyi örter?",
  ["Göğüs kafesinin iç yüzünü", "Göğüs kafesinin dış yüzünü", "M. pectoralis major'ı",
   "Diaphragmanın alt yüzünü", "Boyun ön yüzünü"],
  "**Fascia endothoracica: Göğüs kafesinin iç yüzünü örten fasciadır.**",
  ["İç yüzdür", "Onu fascia pectoralis örter", "Üst yüzünü örter", "Slaytta yoktur"], None, K27)
F(27, "Boyundaki fascia prevertebralis ile devam eder.",
  "Slayta göre fascia endothoracica boyunda hangi fascia ile devam eder?",
  ["Fascia prevertebralis", "Fascia pectoralis", "Fascia transversalis",
   "Fascia subserosa", "Lamina pretrachealis"],
  "**Boyundaki fascia prevertebralis ile devam eder.**",
  ["Göğüs ön duvarındadır", "Aşağıda devam ettiği fasciadır", "Pleura ile arasındadır",
   "Sternum arkasında devam ettiği yapıdır"], None, K27)
F(27, "Önde I. kaburganın iç kenarı boyunca skalen kasların fasciaları",
  "Slayta göre fascia endothoracica önde hangi yapı boyunca skalen kas fasciaları ile devam eder?",
  ["I. kaburganın iç kenarı", "II. kaburganın dış kenarı", "Sternumun ön yüzü",
   "Angulus sterni", "Processus xiphoideus"],
  "**Önde I. kaburganın iç kenarı boyunca skalen kasların fasciaları (Sibson fasyası) ile ... devam eder.**",
  ["Slaytta I. kaburga yazar", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "(Sibson fasyası) ile, sternum’un arkasında da fascia cervicalis’in",
  "Slayta göre skalen kasların fasciaları hangi adla anılır?",
  ["Sibson fasyası", "Scarpa fasyası", "Camper fasyası", "Gerota fasyası", "Buck fasyası"],
  "**Önde I. kaburganın iç kenarı boyunca skalen kasların fasciaları (Sibson fasyası) ile ... devam eder.**",
  ["Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "sternum’un arkasında da fascia cervicalis’in",
  "Slayta göre fascia endothoracica sternumun arkasında hangi yapı ile devam eder?",
  ["Fascia cervicalis'in lamina pretrachealis'i", "Boyundaki fascia prevertebralis tabakası",
   "Aşağıdaki fascia transversalis tabakası", "Pleura ile arasındaki fascia subserosa",
   "Göğüs ön duvarındaki fascia pectoralis"],
  "**...sternum'un arkasında da fascia cervicalis'in lamina pretrachealis'i ile devam eder.**",
  ["Boyunda devam ettiği fasciadır", "Aşağıda devam ettiği fasciadır", "Pleura ile arasındadır",
   "Göğüs ön duvarındadır"], None, K27)
F(27, "Aşağıda diaphragmanın üst yüzünü örter ve fascia tranversalis ile",
  "Slayta göre fascia endothoracica aşağıda neyi örter?",
  ["Diaphragmanın üst yüzünü", "Diaphragmanın alt yüzünü", "Peritonu",
   "Karaciğerin üst yüzünü", "Mediastinumun tamamını"],
  "**Aşağıda diaphragmanın üst yüzünü örter ve fascia tranversalis ile devam eder.**",
  ["Üst yüzdür", "Slaytta yoktur", "Slaytta yoktur", "Slaytta yoktur"], None, K27)
F(27, "ve fascia tranversalis ile devam eder.",
  "Slayta göre fascia endothoracica aşağıda hangi fascia ile devam eder?",
  ["Fascia transversalis", "Fascia prevertebralis", "Fascia pectoralis",
   "Lamina pretrachealis", "Fascia subserosa"],
  "**Aşağıda diaphragmanın üst yüzünü örter ve fascia tranversalis ile devam eder.**",
  ["Boyunda devam ettiği fasciadır", "Göğüs ön duvarındadır", "Sternum arkasındaki devamıdır",
   "Pleura ile arasındadır"], None, K27)
F(27, "Fascia endothoracica ile pleura arasında fascia subserosa bulunur.",
  "Slayta göre fascia endothoracica ile pleura arasında ne bulunur?",
  ["Fascia subserosa", "Fascia transversalis", "Fascia prevertebralis",
   "Lamina pretrachealis", "Fascia pectoralis"],
  "**Fascia endothoracica ile pleura arasında fascia subserosa bulunur.**",
  ["Aşağıda devam ettiği fasciadır", "Boyunda devam ettiği fasciadır", "Sternum arkasındaki devamıdır",
   "Göğüs ön duvarındadır"], None, K27)

K28 = "T5 KESİTİ|**A** v. cava sup. · **B** truncus pulmonaris · **C** a. pulmonalis dextra · **D** a. pulmonalis sinistra · **E** v. azygos · **F** aorta descendens · **G** hilar lenf nodu · **H** m. intercostalis interni · **I** m. intercostalis externi"
F(28, "Thorax T5 Level",
  "Slayt 28 hangi seviyedeki thorax kesitini gösterir?",
  ["T5", "T4", "T7", "T8", "T10"],
  "**Thorax T5 Level.**",
  ["Slaytta T5 yazar", "Bu slayt 29'dadır", "Bu slayt 30'dadır", "Slaytta yoktur"], None, K28)
F(28, "A. Vena cava sup.",
  "Slayt 28'deki T5 kesitinde A harfi hangi yapıyı gösterir?",
  ["Vena cava superior", "Truncus pulmonaris", "V. azygos", "Aorta descendens", "A. pulmonalis dextra"],
  "**A. Vena cava sup.**",
  ["O B'dir", "O E'dir", "O F'dir", "O C'dir"], None, K28)
F(28, "B. Truncus pulmonaris",
  "Slayt 28'deki T5 kesitinde B harfi hangi yapıyı gösterir?",
  ["Truncus pulmonaris", "Vena cava superior", "Aorta descendens", "V. azygos", "A. pulmonalis sinistra"],
  "**B. Truncus pulmonaris.**",
  ["O A'dır", "O F'dir", "O E'dir", "O D'dir"], None, K28)
F(28, "E. V. azygos",
  "Slayt 28'deki T5 kesitinde V. azygos hangi harfle gösterilmiştir?",
  ["E", "A", "B", "F", "G"],
  "**E. V. azygos.**",
  ["A v. cava sup.'dur", "B truncus pulmonaris'tir", "F aorta descendens'tir", "G hilar lenf nodudur"], None, K28)
F(28, "F. Aorta descendens",
  "Slayt 28'deki T5 kesitinde F harfi hangi yapıyı gösterir?",
  ["Aorta descendens", "V. azygos", "Truncus pulmonaris", "Vena cava superior", "A. pulmonalis dextra"],
  "**F. Aorta descendens.**",
  ["O E'dir", "O B'dir", "O A'dır", "O C'dir"], None, K28)
F(28, "G. Lymph node - Hilar",
  "Slayt 28'deki T5 kesitinde G harfi neyi gösterir?",
  ["Hilar lenf nodu", "V. azygos", "Aorta descendens", "M. intercostalis interni", "M. intercostalis externi"],
  "**G. Lymph node - Hilar.**",
  ["O E'dir", "O F'dir", "O H'dir", "O I'dır"], None, K28)
F(28, "H. M. intercostalis interni",
  "Slayt 28'deki T5 kesitinde H harfi hangi kası gösterir?",
  ["M. intercostalis interni", "M. intercostalis externi", "M. transversus thoracis",
   "M. pectoralis major", "Diaphragma"],
  "**H. M. intercostalis interni.**",
  ["O I'dır", "Slaytta bu kesitte yoktur", "Slaytta bu kesitte yoktur", "Slaytta bu kesitte yoktur"], None, K28)
F(28, "C. A. pulmonaria dextra",
  "Slayt 28'deki T5 kesitinde C harfi hangi yapıyı gösterir?",
  ["A. pulmonalis dextra", "A. pulmonalis sinistra", "Truncus pulmonaris",
   "Vena cava superior", "Aorta descendens"],
  "**C. A. pulmonaria dextra.**",
  ["O D'dir", "O B'dir", "O A'dır", "O F'dir"], None, K28)

K29 = "T7 KESİTİ|**A** atrium dextrum · **B** ventriculus dexter · **C** atrium sinistrum · **D** v. pulmonalis sinistra · **E** ductus thoracicus · **F** cartilago costae · **G** pericardium · **N1** n. phrenicus"
F(29, "Thorax T7 Level",
  "Slayt 29 hangi seviyedeki thorax kesitini gösterir?",
  ["T7", "T5", "T8", "T4", "T10"],
  "**Thorax T7 Level.**",
  ["Bu slayt 28'dedir", "Bu slayt 30'dadır", "Slaytta yoktur", "Slaytta yoktur"], None, K29)
F(29, "A. Atrium dextrum",
  "Slayt 29'daki T7 kesitinde A harfi hangi yapıyı gösterir?",
  ["Atrium dextrum", "Ventriculus dexter", "Atrium sinistrum", "Pericardium", "Ductus thoracicus"],
  "**A. Atrium dextrum.**",
  ["O B'dir", "O C'dir", "O G'dir", "O E'dir"], None, K29)
F(29, "E. Ductus thoracicus",
  "Slayt 29'daki T7 kesitinde ductus thoracicus hangi harfle gösterilmiştir?",
  ["E", "A", "C", "G", "N1"],
  "**E. Ductus thoracicus.**",
  ["A atrium dextrum'dur", "C atrium sinistrum'dur", "G pericardium'dur", "N1 n. phrenicus'tur"], None, K29)
F(29, "G. Pericardium",
  "Slayt 29'daki T7 kesitinde G harfi hangi yapıyı gösterir?",
  ["Pericardium", "Cartilago costae", "Ductus thoracicus", "V. pulmonalis sinistra", "Atrium sinistrum"],
  "**G. Pericardium.**",
  ["O F'dir", "O E'dir", "O D'dir", "O C'dir"], None, K29)
F(29, "N1. N. phreniccus",
  "Slayt 29'daki T7 kesitinde N1 neyi gösterir?",
  ["N. phrenicus", "Ductus thoracicus", "Pericardium", "Cartilago costae", "V. pulmonalis sinistra"],
  "**N1. N. phreniccus.**",
  ["O E'dir", "O G'dir", "O F'dir", "O D'dir"], None, K29)
F(29, "D. V. pulmonalis sinistra",
  "Slayt 29'daki T7 kesitinde D harfi hangi yapıyı gösterir?",
  ["V. pulmonalis sinistra", "Atrium sinistrum", "Ventriculus dexter", "Ductus thoracicus", "Pericardium"],
  "**D. V. pulmonalis sinistra.**",
  ["O C'dir", "O B'dir", "O E'dir", "O G'dir"], None, K29)

K30 = "T8 KESİTİ|**A** pulmo dexter lobus inf. · **B** lobus hepatis dexter · **C** pulmo dexter lobus med. · **D** m. papillaris · **E** moderator band · **F** ventriculus sinister · **G/H** pulmo sinister lobus sup./inf. · **I** pericardial yağ dokusu · **J** spinal cord · **K** m. pectoralis major · **A1** a. coronaria dextra"
F(30, "Thorax T8 Level",
  "Slayt 30 hangi seviyedeki thorax kesitini gösterir?",
  ["T8", "T5", "T7", "T6", "T10"],
  "**Thorax T8 Level.**",
  ["Bu slayt 28'dedir", "Bu slayt 29'dadır", "Slaytta yoktur", "Slaytta yoktur"], None, K30)
F(30, "B. Lobus hepatis dexter",
  "Slayt 30'daki T8 kesitinde B harfi hangi yapıyı gösterir?",
  ["Lobus hepatis dexter", "Pulmo dexter lobus inferior", "Pulmo dexter lobus medius",
   "Ventriculus sinister", "M. papillaris"],
  "**B. Lobus hepatis dexter.**",
  ["O A'dır", "O C'dir", "O F'dir", "O D'dir"], None, K30)
F(30, "E. Moderator Band",
  "Slayt 30'daki T8 kesitinde moderator band hangi harfle gösterilmiştir?",
  ["E", "D", "F", "I", "A1"],
  "**E. Moderator Band.**",
  ["D m. papillaris'tir", "F ventriculus sinister'dir", "I pericardial yağ dokusudur", "A1 a. coronaria dextra'dır"], None, K30)
F(30, "D. M. papillaris",
  "Slayt 30'daki T8 kesitinde D harfi hangi yapıyı gösterir?",
  ["M. papillaris", "Moderator band", "Ventriculus sinister", "Pericardial yağ dokusu", "M. pectoralis major"],
  "**D. M. papillaris.**",
  ["O E'dir", "O F'dir", "O I'dır", "O K'dır"], None, K30)
F(30, "I. Pericardial yağ dokusu",
  "Slayt 30'daki T8 kesitinde I harfi neyi gösterir?",
  ["Pericardial yağ dokusu", "Spinal cord", "M. pectoralis major", "Moderator band", "M. papillaris"],
  "**I. Pericardial yağ dokusu.**",
  ["O J'dir", "O K'dır", "O E'dir", "O D'dir"], None, K30)
F(30, "J. Spinal cord",
  "Slayt 30'daki T8 kesitinde J harfi neyi gösterir?",
  ["Spinal cord", "Pericardial yağ dokusu", "M. pectoralis major", "Ventriculus sinister", "Moderator band"],
  "**J. Spinal cord.**",
  ["O I'dır", "O K'dır", "O F'dir", "O E'dir"], None, K30)
F(30, "A1. A. coronaria dextra",
  "Slayt 30'daki T8 kesitinde A1 neyi gösterir?",
  ["A. coronaria dextra", "Pulmo dexter lobus inferior", "Moderator band", "M. papillaris", "Spinal cord"],
  "**A1. A. coronaria dextra.**",
  ["O A'dır", "O E'dir", "O D'dir", "O J'dir"], None, K30)
F(30, "K. M. pectoralis major",
  "Slayt 30'daki T8 kesitinde K harfi hangi kası gösterir?",
  ["M. pectoralis major", "M. papillaris", "M. intercostalis interni",
   "M. transversus thoracis", "Diaphragma"],
  "**K. M. pectoralis major.**",
  ["O D'dir", "Bu kesitte etiketlenmemiştir", "Bu kesitte etiketlenmemiştir", "Bu kesitte etiketlenmemiştir"], None, K30)
F(30, "G. Pulmo sinister, lobus sup.",
  "Slayt 30'daki T8 kesitinde G harfi hangi yapıyı gösterir?",
  ["Pulmo sinister lobus superior", "Pulmo sinister lobus inferior", "Pulmo dexter lobus inferior",
   "Pulmo dexter lobus medius", "Lobus hepatis dexter"],
  "**G. Pulmo sinister, lobus sup.**",
  ["O H'dir", "O A'dır", "O C'dir", "O B'dir"], None, K30)
