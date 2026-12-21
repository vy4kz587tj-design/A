# Mikrobiyota I, slayt 13-25: sınıflandırma, dağılım, filumlar, deri ve üst solunum florası
K13 = "ÖZGÜL MİKROBİYOTA PROFİLİ 8 YER|Ağız-farenks · solunum · **deri** · ürogenital · mide · bağırsak · **anne sütü** · **plasenta**"
T13 = "İnsan vücudunda mikrobiota içeren bölümler"
F(13, T13, "Slayttaki şemada özgül mikrobiyota profili ile ilişkilendirilen yapılar arasında hangisi yoktur?",
  ["Beyin omurilik sıvısı", "Anne sütü (breast milk)", "Plasenta (placenta)", "Mide", "Deri"],
  "**Şema – Specific microbial profiles associated with: Mouth, pharynx; Respiratory system; Skin; Urogenital tract; Stomach; Intestinal tract; Breast milk; Placenta.** BOS sterildir.",
  ["Gösterilmiştir", "Gösterilmiştir", "Gösterilmiştir", "Gösterilmiştir"], None, K13)
F(13, T13, "Slayttaki şemada özgül mikrobiyota profili gösterilen yapılar arasında hangisi yer alır?",
  ["Anne sütü", "Kan", "Periton sıvısı", "Plevra sıvısı", "Perikard sıvısı"],
  "**Şema – ... Breast milk (anne sütü), Placenta.**",
  ["Steril bölgedir", "Steril bölgedir", "Steril bölgedir", "Steril bölgedir"], None, K13)

K14 = "FİLUM HARİTASI = 16S rRNA|Filumlar **16S rRNA gen dizilimine** göre karşılaştırılır · **Proteobacteria** sınıfları: **Alfa, Beta, Gama, Delta, Epsilon, Zeta**"
F(14, "Proteobacteria",
  "Slayttaki şekilde Proteobacteria filumunun alt sınıfları arasında hangisi gösterilmemiştir?",
  ["Omega-", "Alpha-", "Beta-", "Gamma-", "Epsilon-"],
  "**Şekil – Proteobacteria: Gamma-, Alpha-, Beta-, Delta-, Epsilon-, Zeta-.**",
  ["Gösterilmiştir", "Gösterilmiştir", "Gösterilmiştir", "Gösterilmiştir"], None, K14)
F(14, "m 16S rRNA Gen",
  "Slayttaki şekilde bakteri filumları hangi yönteme göre karşılaştırılmıştır?",
  ["16S rRNA gen dizilimlerine göre", "Gram boyanma özelliklerine göre", "Hücre duvarı kalınlığına göre",
   "Kapsül yapısına göre", "Hareket özelliklerine göre"],
  "**Şekil 15.1: 16S ribozomal RNA gen dizilim karşılaştırmalarına göre bazı ana Bacteria filumları.**",
  ["Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir"], None, K14)

K15 = "TABLO KODU: PROTEO 4 SINIF · FİRMİCUTES 3 · ACTİNO 1|**Alfa**: Rickettsiaceae, Brucellaceae · **Beta**: Neisseriaceae, Alcaligenaceae (Bordetella) · **Gama**: Legionellales, Pseudomonadaceae, Vibrionaceae, **Enterobacteriaceae**, Pasteurellaceae (Haemophilus) · **Epsilon**: Campylobacteraceae · **Firmicutes**: Clostridia, Mollicutes (Mycoplasmatales), Bacilli (**Bacillales**: Staphylococcaceae; **Lactobacillales**: Streptococcaceae, Enterococcaceae) · **Actinobacteria**: Corynebacteriaceae, Mycobacteriaceae, Bifidobacteriaceae (Gardnerella)"
T15 = "Bakterilerin sınıflandırılması"
F(15, T15, "Slayttaki sınıflandırma tablosuna göre Enterobacteriaceae ailesi hangi sınıfta yer alır?",
  ["Gammaproteobacteria", "Alphaproteobacteria", "Betaproteobacteria", "Epsilonproteobacteria", "Bacilli"],
  "**Tablo – Proteobacteria / Gammaproteobacteria / Enterobacteriales / Enterobacteriaceae (Enterobacter, Escherichia, Hafnia, Klebsiella, Morganella, Proteus, Providencia, Salmonella, Shigella, Yersinia).**",
  ["Rickettsiaceae ve Brucellaceae sınıfıdır", "Neisseriaceae sınıfıdır", "Campylobacteraceae sınıfıdır", "Firmicutes sınıfıdır"], None, K15)
F(15, T15, "Slayttaki tabloya göre Streptococcaceae ve Enterococcaceae aileleri hangi takımda (ordo) yer alır?",
  ["Lactobacillales", "Bacillales", "Clostridiales", "Actinomycetales", "Enterobacteriales"],
  "**Tablo – Firmicutes / Bacilli / Lactobacillales / Streptococcaceae, Enterococcaceae.**",
  ["Staphylococcaceae ve Bacillaceae takımıdır", "Clostridiaceae takımıdır", "Corynebacteriaceae takımıdır", "Enterobacteriaceae takımıdır"], None, K15)
F(15, T15, "Slayttaki tabloya göre Neisseriaceae ailesi hangi sınıftadır?",
  ["Betaproteobacteria", "Alphaproteobacteria", "Gammaproteobacteria", "Epsilonproteobacteria", "Actinobacteria"],
  "**Tablo – Betaproteobacteria / Neisseriales / Neisseriaceae.**",
  ["Rickettsiales ve Rhizobiales sınıfıdır", "Enterobacteriales sınıfıdır", "Campylobacterales sınıfıdır", "Corynebacteriaceae sınıfıdır"], None, K15)
F(15, T15, "Slayttaki tabloya göre Campylobacteraceae ailesi hangi sınıftadır?",
  ["Epsilonproteobacteria", "Alphaproteobacteria", "Betaproteobacteria", "Gammaproteobacteria", "Clostridia"],
  "**Tablo – Epsilonproteobacteria / Campylobacterales / Campylobacteraceae.**",
  ["Rickettsiaceae sınıfıdır", "Neisseriaceae sınıfıdır", "Enterobacteriaceae sınıfıdır", "Firmicutes sınıfıdır"], None, K15)
F(15, T15, "Slayttaki tabloya göre Rickettsiaceae ailesi hangi sınıftadır?",
  ["Alphaproteobacteria", "Betaproteobacteria", "Gammaproteobacteria", "Epsilonproteobacteria", "Chlamydiae"],
  "**Tablo – Alphaproteobacteria / Rickettsiales / Rickettsiaceae (Coxiella).**",
  ["Neisseriaceae sınıfıdır", "Enterobacteriaceae sınıfıdır", "Campylobacteraceae sınıfıdır", "Chlamydiaceae sınıfıdır"], None, K15)
F(15, T15, "Slayttaki tabloya göre Corynebacteriaceae ve Mycobacteriaceae aileleri hangi filumda yer alır?",
  ["Actinobacteria", "Firmicutes", "Proteobacteria", "Chlamydiae", "Bacteroidetes"],
  "**Tablo – Actinobacteria / Actinomycetales / Corynebacteriaceae, Mycobacteriaceae, Micrococcaceae.**",
  ["Staphylococcaceae filumudur", "Enterobacteriaceae filumudur", "Chlamydiaceae filumudur", "Tabloda yer almaz"], None, K15)
F(15, T15, "Slayttaki tabloya göre Staphylococcaceae ailesi hangi takımda (ordo) yer alır?",
  ["Bacillales", "Lactobacillales", "Clostridiales", "Pseudomonadales", "Actinomycetales"],
  "**Tablo – Firmicutes / Bacilli / Bacillales / Staphylococcaceae, Bacillaceae.**",
  ["Streptococcaceae takımıdır", "Clostridiaceae takımıdır", "Pseudomonadaceae takımıdır", "Corynebacteriaceae takımıdır"], None, K15)
F(15, T15, "Slayttaki tabloya göre Haemophilus hangi ailede yer alır?",
  ["Pasteurellaceae", "Enterobacteriaceae", "Neisseriaceae", "Vibrionaceae", "Pseudomonadaceae"],
  "**Tablo – Gammaproteobacteria / Pasteurellales / Pasteurellaceae (Haemophilus).**",
  ["Escherichia, Klebsiella ailesidir", "Betaproteobacteria ailesidir", "Aeromonas ve Vibrio ailesidir", "Ayrı ailedir"], None, K15)
F(15, T15, "Slayttaki tabloya göre Bifidobacteriaceae ailesinde parantez içinde örnek olarak verilen cins hangisidir?",
  ["Gardnerella", "Bordetella", "Coxiella", "Haemophilus", "Klebsiella"],
  "**Tablo – Actinobacteria / Bifidobacterales / Bifidobacteraceae (Gardnerella).**",
  ["Alcaligenaceae örneğidir", "Rickettsiaceae örneğidir", "Pasteurellaceae örneğidir", "Enterobacteriaceae örneğidir"], None, K15)
F(15, T15, "Slayttaki tabloya göre Mollicutes sınıfında yer alan takım hangisidir?",
  ["Mycoplasmatales", "Clostridiales", "Bacillales", "Lactobacillales", "Chlamydiales"],
  "**Tablo – Firmicutes / Mollicutes / Mycoplasmatales.**",
  ["Clostridia sınıfının takımıdır", "Bacilli sınıfının takımıdır", "Bacilli sınıfının takımıdır", "Chlamydiae sınıfının takımıdır"], None, K15)

K16 = "PASTA KODU: KOLON 195 EN ÇOK, VAJEN 5 EN AZ|**Ağız, özefagus, mide, vajen**: Firmicutes baskın · **Deri**: **Actinobacteria** baskın · **Kolon**: **Firmicutes + Bacteroidetes** yarı yarıya"
T16 = "Mikrobiyotada yoğun bulunan bakterilerin dağılımları"
# ÇIKMIŞ — Arel Dönem II Kurul (20.10.2023), S74 (DÖÇ-21). Cevap: deride en fazla Proteobacteria (yanlış ifade)
F(16, T16,
  "Mikrobiyota ile ilgili olarak hangisi yanlıştır?",
  ["Deride en fazla Proteobacterler bulunur.", "Kolonda en fazla Bacterioides bulunur.", "En fazla mikroorganizma yükü barsaklarda bulunur.",
   "Barsak mikrobiyotasında bulunan probiyotikler kısa zincirli yağ asitleri üretirler.", "İnsan-mikrobiyota arasındaki ilişki simbiyotiktir."],
  "**Şema – Skin (48): en büyük dilim Actinobacteria'dır; Proteobacteria daha küçük paydadır.** Kolonda Bacteroidetes ile Firmicutes baskındır; bakteri sayısı distale gittikçe artar (kolon 10¹²/g).",
  ["Kolon pastasında Bacteroidetes en büyük iki dilimden biridir", "Kolonda 10¹²/g ile en yüksek yük vardır",
   "Flora prebiyotik fermentasyonuyla kısa zincirli yağ asidi üretir (slayt 10)", "NF mo.ları konakları ile simbiyotik yaşar (slayt 10)"],
  None, K16, a="A", tag="fakulte", src="Arel Dönem II Kurul (20.10.2023), S74 (DÖÇ-21)", shuf=False)
F(16, T16, "Slayttaki dağılım şemasında en fazla filotip sayısı (195) ile gösterilen bölge hangisidir?",
  ["Kolon", "Ağız", "Deri", "Özefagus", "Mide"],
  "**Şema – Colon (195), Mouth (56), Skin (48), Oesophagus (43), Stomach (25), Vagina (5).**",
  ["56", "48", "43", "25"], None, K16)
F(16, T16, "Slayttaki dağılım şemasına göre deride en büyük payı hangi filum oluşturur?",
  ["Actinobacteria", "Bacteroidetes", "Firmicutes", "Proteobacteria", "Diğer filumlar"],
  "**Şema – Skin (48): en büyük dilim Actinobacteria (yeşil), ardından Firmicutes ve Proteobacteria.**",
  ["Deride çok küçüktür", "İkinci sıradadır", "Daha küçüktür", "En küçük paydır"], None, K16)
F(16, T16, "Slayttaki dağılım şemasına göre vajen mikrobiyotasının neredeyse tamamını hangi filum oluşturur?",
  ["Firmicutes", "Bacteroidetes", "Actinobacteria", "Proteobacteria", "Diğer filumlar"],
  "**Şema – Vagina (5): pasta neredeyse tamamen Firmicutes (açık mavi).**",
  ["Gösterilmemiştir", "Çok küçük paydır", "Çok küçük paydır", "Gösterilmemiştir"], None, K16)
F(16, T16, "Slayttaki dağılım şemasına göre kolonda en büyük payı paylaşan iki filum hangileridir?",
  ["Firmicutes ve Bacteroidetes", "Actinobacteria ve Proteobacteria", "Proteobacteria ve diğer filumlar",
   "Actinobacteria ve Firmicutes", "Bacteroidetes ve Proteobacteria"],
  "**Şema – Colon (195): pastanın yaklaşık yarısı Firmicutes, yarısı Bacteroidetes.**",
  ["Kolonda çok küçük paydır", "Kolonda çok küçük paydır", "Actinobacteria kolonda çok küçüktür", "Proteobacteria kolonda çok küçüktür"], None, K16)
F(16, T16, "Slayttaki dağılım şemasında en az filotip sayısı ile gösterilen bölge hangisidir?",
  ["Vajen", "Mide", "Özefagus", "Deri", "Ağız"],
  "**Şema – Vagina (5).**",
  ["25", "43", "48", "56"], None, K16)

K17 = "FİRMİCUTES = GRAM(+) 'BAC-MOL-CLOS' · BACTEROİDES = GRAM(−) ZORUNLU ANAEROP SPORSUZ|Firmicutes: genellikle **Gram pozitif** duvar → **Bacillus, Mollicutes, Clostridia** · Bacteroides: **Gram negatif, zorunlu anaerop, sporsuz**, genellikle **mutual**, **nadiren** enfeksiyon · **B. fragilis = potansiyel patojen**"
F(17, "Genellikle Gram-pozitif",
  "Slayta göre Firmicutes filumundaki bakteriler genellikle nasıl bir hücre duvarına sahiptir?",
  ["Gram pozitif", "Gram negatif", "Hücre duvarsız", "Aside dirençli", "Gram değişken"],
  "**Firmicutes: Genellikle Gram-pozitif hücre duvarına sahip bakterilerdir.**",
  ["Bacteroides ve Proteobacteria özelliğidir", "Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir"], None, K17)
F(17, "Clostridia",
  "Aşağıdakilerden hangisi slaytta Firmicutes örneği olarak verilmiştir?",
  ["Clostridia", "Bacteroides fragilis", "Corynebacterium", "Escherichia coli", "Helicobacter"],
  "**Firmicutes: Bacillus, Mollicutes, Clostridia.**",
  ["Bacteroides'tir", "Actinobacteria'dır", "Proteobacteria'dır", "Proteobacteria'dır"], None, K17)
F(17, "Mollicutes",
  "Genellikle Gram pozitif hücre duvarına sahip bakterilerden oluşan filumun slayttaki örnekleri arasında hangisi yer alır?",
  ["Mollicutes", "Mycobacterium", "Proteus", "Klebsiella", "Nocardia"],
  "**Firmicutes: Bacillus, Mollicutes, Clostridia.**",
  ["Actinobacteria'dır", "Proteobacteria'dır", "Proteobacteria'dır", "Actinobacteria'dır"], None, K17)
F(17, "Gram-negatif, zorunlu anaerop,",
  "Slayta göre Bacteroides grubunun özellikleri hangi seçenekte doğru verilmiştir?",
  ["Gram negatif, zorunlu anaerop, sporsuz", "Gram pozitif, aerop, sporlu", "Gram negatif, fakültatif anaerop, sporlu",
   "Gram pozitif, zorunlu anaerop, sporlu", "Gram negatif, zorunlu aerop, sporsuz"],
  "**Bacterioides: Gram-negatif, zorunlu anaerop, sporsuz bakteriler.**",
  ["Hepsi ters", "Sporsuz ve zorunlu anaeroptur", "Gram negatif ve sporsuzdur", "Anaeroptur"], None, K17)
F(17, "Genellikle mutual yaşarlar.",
  "Slayta göre Bacteroides grubu bakteriler genellikle nasıl yaşar ve ne sıklıkta enfeksiyon yapar?",
  ["Genellikle mutual yaşar; nadiren enfeksiyon yapar", "Genellikle parazit yaşar; sık enfeksiyon yapar",
   "Zorunlu patojendir; her zaman enfeksiyon yapar", "Genellikle mutual yaşar; sık enfeksiyon yapar", "Hücre içi yaşar; sık enfeksiyon yapar"],
  "**Genellikle mutual yaşarlar. Nadiren enfeksiyon yaparlar.**",
  ["Slaytta verilmemiştir", "Slaytta verilmemiştir", "Sık enfeksiyon Proteobacteria özelliğidir", "Slaytta verilmemiştir"], None, K17)
F(17, "B. fragilis, potansiyel patojen.",
  "Slaytta Bacteroides grubunda potansiyel patojen olarak belirtilen tür hangisidir?",
  ["B. fragilis", "Bifidobacterium", "Propionibacterium", "Streptomyces", "Leifsonia"],
  "**B. fragilis, potansiyel patojen.**",
  ["Actinobacteria; GİS kommensali", "Actinobacteria'dır", "Actinobacteria'dır", "Actinobacteria'dır"], None, K17)
F(17, "Nadiren enfeksiyon yaparlar.",
  "Bacteroides grubu ile ilgili;\nI. Gram negatiftir.\nII. Sporsuzdur.\nIII. Sık enfeksiyon yapar.\nifadelerinden hangileri slayta göre doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Gram-negatif, zorunlu anaerop, sporsuz bakteriler. Genellikle mutual yaşarlar. Nadiren enfeksiyon yaparlar.** III yanlıştır.",
  ["II de doğrudur", "III yanlıştır (nadiren)", "III yanlıştır; II doğrudur", "III yanlıştır"], None, K17, a="B", shuf=False)

K18 = "ACTİNO = YÜKSEK G+C GRAM(+) · PROTEO = GRAM(−) FAKÜLTATİF, SIK ENFEKSİYON|Actinobacteria: **DNA'da G+C yüksek, Gram pozitif**; patojen + nonpatojen: Corynebacterium, Mycobacterium, Nocardia, Tropheryma, Propionibacterium, Streptomyces, Leifsonia, **Bifidobacterium (GİS kommensali)** · Proteobacteria: **Gram negatif, fakültatif anaerop**, **sık enfeksiyon**: E. coli, Proteus, Helicobacter, Klebsiella"
F(18, "DNA’sında G+C içeriği yüksek olan",
  "DNA'sında G+C içeriği yüksek olan Gram pozitif bakterilerden oluşan filum hangisidir?",
  ["Actinobacteria", "Proteobacteria", "Bacteroides", "Firmicutes", "Verrucomicrobia"],
  "**Actinobacteria: DNA'sında G+C içeriği yüksek olan Gram-pozitif bakteriler.**",
  ["Gram negatiftir", "Gram negatiftir", "Genellikle Gram pozitif; G+C bilgisi verilmemiştir", "Slaytta verilmemiştir"], None, K18)
F(18, "duvarı olan fakültatif",
  "Slayta göre Proteobacteria filumundaki bakterilerin özelliği hangisidir?",
  ["Gram negatif hücre duvarlı, fakültatif anaerop", "Gram pozitif, DNA'sında G+C yüksek", "Gram negatif, zorunlu anaerop, sporsuz",
   "Genellikle Gram pozitif hücre duvarlı", "Hücre duvarsız, zorunlu aerop"],
  "**Proteobacteria: Gram-negatif hücre duvarı olan fakültatif anaerop bakteriler.**",
  ["Actinobacteria", "Bacteroides", "Firmicutes", "Slaytta verilmemiştir"], None, K18)
F(18, "Sık enfeksiyon yaparlar.",
  "Slayta göre sık enfeksiyon yapan bakteri filumu hangisidir?",
  ["Proteobacteria", "Bacteroides", "Verrucomicrobia", "Firmicutes", "Actinobacteria"],
  "**Proteobacteria: ... Sık enfeksiyon yaparlar.**",
  ["Nadiren enfeksiyon yapar", "Slaytta verilmemiştir", "Slaytta verilmemiştir", "Patojen ve nonpatojen olanları vardır"], None, K18)
F(18, "Mycobacterium",
  "Aşağıdakilerden hangisi slaytta Actinobacteria örneği olarak verilmiştir?",
  ["Mycobacterium", "E. coli", "Proteus", "Helicobacter", "Klebsiella"],
  "**Actinobacteria: Corynebacterium, Mycobacterium, Nocardia, Tropheryma, Propionibacterium, Streptomyces, Leifsonia, Bifidobacterium.**",
  ["Proteobacteria'dır", "Proteobacteria'dır", "Proteobacteria'dır", "Proteobacteria'dır"], None, K18)
F(18, "Helicobacter",
  "Aşağıdakilerden hangisi slaytta Proteobacteria örneği olarak verilmiştir?",
  ["Helicobacter", "Nocardia", "Tropheryma", "Streptomyces", "Corynebacterium"],
  "**Proteobacteria: E. coli, Proteus, Helicobacter, Klebsiella.**",
  ["Actinobacteria'dır", "Actinobacteria'dır", "Actinobacteria'dır", "Actinobacteria'dır"], None, K18)
F(18, "Bifidobacterium (GİS kommensali)",
  "Slaytta GİS kommensali olarak belirtilen Actinobacteria üyesi hangisidir?",
  ["Bifidobacterium", "Mycobacterium", "Nocardia", "Tropheryma", "Leifsonia"],
  "**Bifidobacterium (GİS kommensali).**",
  ["GİS kommensali olarak belirtilmemiştir", "GİS kommensali olarak belirtilmemiştir", "GİS kommensali olarak belirtilmemiştir", "GİS kommensali olarak belirtilmemiştir"], None, K18)
F(18, "Klebsiella",
  "Slaytlardaki filum–bakteri eşleştirmelerinden hangisi yanlıştır?",
  ["Klebsiella – Actinobacteria", "Proteus – Proteobacteria", "Nocardia – Actinobacteria", "B. fragilis – Bacteroides", "Clostridia – Firmicutes"],
  "**Proteobacteria: E. coli, Proteus, Helicobacter, Klebsiella.** Klebsiella Proteobacteria'dır.",
  ["Doğru", "Doğru", "Doğru", "Doğru"], None, K18)
F(18, "Patojen ve nonpatojen olanları",
  "Actinobacteria ile ilgili;\nI. DNA'sında G+C içeriği yüksektir.\nII. Gram pozitiftir.\nIII. Yalnız nonpatojen türleri vardır.\nifadelerinden hangileri slayta göre doğrudur?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**DNA'sında G+C içeriği yüksek olan Gram-pozitif bakteriler. Patojen ve nonpatojen olanları vardır.** III yanlıştır.",
  ["II de doğrudur", "III yanlıştır (patojenleri de var)", "III yanlıştır; II doğrudur", "III yanlıştır"], None, K18, a="B", shuf=False)

K20 = "DERİ: STERİL YER YOK|Cildin **hiçbir bölgesi steril değil** · **Kalıcı + geçici** flora · Kalıcı flora **kıvrım yerlerinde** sınırlı"
F(20, "yerlerinde sınırlı kalmıştır.",
  "Slayta göre derinin kalıcı florası nerede sınırlı kalmıştır?",
  ["Kıvrım yerlerinde", "Avuç içlerinde", "Saçlı deride", "Tırnak altlarında", "Ayak tabanlarında"],
  "**Derinin kalıcı florası, kıvrım yerlerinde sınırlı kalmıştır.**",
  ["Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir"], None, K20)
F(20, "Cildin hiç bir bölgesi steril değil.",
  "Slayta göre deri florası ile ilgili hangisi doğrudur?",
  ["Cildin hiçbir bölgesi steril değildir", "Derinin büyük bölümü sterildir", "Deride yalnız geçici flora bulunur",
   "Deride yalnız kalıcı flora bulunur", "Kalıcı flora yalnız avuç içinde bulunur"],
  "**Cildin hiç bir bölgesi steril değil. Deride kalıcı ve geçici flora bulunur.**",
  ["Ters", "Kalıcı da vardır", "Geçici de vardır", "Kıvrım yerlerinde sınırlıdır"], None, K20)

K21 = "DERİ AEROBUNUN %90'I = KNS|**KNS** (aerobun **%90**'ı) · **Difteroid basil** · Corynebacterium · Propionibacterium · Peptococcus · **Gram(+) sporlu basil** · **α-hemolitik strep** · **Saprofit mikobakteri** · **Koliform** · **Seyrek: S. aureus + Clostridium** · Mantar: **Candida**"
F(21, "Derideki aerop bakterilerin %90’ı koagülaz negatif",
  "Slayta göre derideki aerop bakterilerin %90'ını hangisi oluşturur?",
  ["Koagülaz negatif stafilokoklar", "Staphylococcus aureus", "Alfa hemolitik streptokoklar", "Koliform basiller", "Difteroid basiller"],
  "**Derideki aerop bakterilerin %90'ı koagülaz negatif stafilokoklardır (KNS).**",
  ["Deride daha seyrek bulunur", "Floradadır ama %90 değildir", "Floradadır ama %90 değildir", "Floradadır ama %90 değildir"], None, K21)
F(21, "Derideki aerop bakterilerin %90’ı koagülaz negatif",
  "Slayta göre koagülaz negatif stafilokoklar derideki aerop bakterilerin yaklaşık yüzde kaçını oluşturur?",
  ["%90", "%10", "%30", "%50", "%99"],
  "**Derideki aerop bakterilerin %90'ı koagülaz negatif stafilokoklardır (KNS).**",
  ["Slayt %90 der", "Slayt %90 der", "Slayt %90 der", "Slayt %90 der"], None, K21)
F(21, "Daha seyrek olarak; S.aureus ve Clostridium spp.",
  "Slayta göre deride daha seyrek olarak bulunan bakteriler hangileridir?",
  ["S. aureus ve Clostridium türleri", "Koagülaz negatif stafilokoklar", "Difteroid basiller ve Corynebacterium",
   "Alfa hemolitik streptokoklar", "Saprofit mikobakteriler ve koliformlar"],
  "**Daha seyrek olarak; S.aureus ve Clostridium spp.**",
  ["Aerobun %90'ıdır", "Seyrek olarak belirtilmemiştir", "Seyrek olarak belirtilmemiştir", "Seyrek olarak belirtilmemiştir"], None, K21)
F(21, "Saprofit mikobakteriler",
  "Slaytta deri florasında sayılan bakteriler arasında hangisi yoktur?",
  ["Gardnerella vaginalis", "Peptococcus", "Saprofit mikobakteriler", "Koliform basiller", "Gram-pozitif sporlu basiller"],
  "**Deri: KNS, Difteroid basiller, Corynebacterium, Propionobacterium, Peptococcus, Gram-pozitif sporlu basiller, Alfa hemolitik streptokoklar, Saprofit mikobakteriler, Koliform basiller.** Gardnerella vajen florasındadır.",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K21)
F(21, "Deride mantar olarak; Candida spp. ve Malassesia furfur",
  "Slaytta deride bulunan mantarlar arasında sayılan maya hangisidir?",
  ["Candida türleri", "Aspergillus türleri", "Mucor türleri", "Histoplasma", "Cryptococcus"],
  "**Deride mantar olarak; Candida spp. ... yer alır.**",
  ["Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir"], None, K21)
F(21, "Alfa hemolitik streptokoklar",
  "Deri florası ile ilgili;\nI. Koagülaz negatif stafilokoklar\nII. Alfa hemolitik streptokoklar\nIII. Saprofit mikobakteriler\nIV. Gardnerella vaginalis\nhangileri slaytta sayılmıştır?",
  ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"],
  "**KNS, Difteroid basiller, ..., Alfa hemolitik streptokoklar, Saprofit mikobakteriler, Koliform basiller.** Gardnerella vajen florasındadır.",
  ["III de sayılmıştır", "IV vajen florasıdır", "IV vajen florasıdır; II sayılmıştır", "IV vajen florasıdır"], None, K21, a="B", shuf=False)

K22 = "DERİ = DIŞ DÜNYAYA AÇIK|Çevreyle **sürekli temas** → çok mo. **geçici** bulunur · **Sert yıkama + antiseptik** bile kalıcı florayı **tamamen silemez**: azalır, **hızla tamamlanır**"
F(22, "flora üyelerini buradan tamamen uzaklaştıramaz, flora üyeleri",
  "Slayta göre sertçe yıkama ve antiseptik maddelerin kullanımı derinin kalıcı florasını nasıl etkiler?",
  ["Flora üyeleri azalır ancak hızla tamamlanır", "Flora üyeleri tamamen ve kalıcı olarak uzaklaşır", "Flora üyeleri artar",
   "Kalıcı flora geçici floraya dönüşür", "Flora üyeleri yıllarca geri gelmez"],
  "**Sertçe yıkama ve antiseptik maddelerin kullanımı dahi kalıcı flora üyelerini buradan tamamen uzaklaştıramaz, flora üyeleri azalır ancak hızla tamamlanır.**",
  ["Tamamen uzaklaştıramaz", "Azalır", "Slaytta verilmemiştir", "Hızla tamamlanır"], None, K22)
F(22, "Deri devamlı olarak dış çevre ile ilişkilidir. Bu yüzden bir çok",
  "Slayta göre deride birçok mikroorganizmanın geçici olarak bulunabilmesinin nedeni hangisidir?",
  ["Derinin devamlı olarak dış çevre ile ilişkili olması", "Derinin steril olması", "Derinin sürekli nemli ve alkali pH'da olması",
   "Derinin lenfatik sistemden tamamen yoksun olması", "Derinin kalıcı florasının olmaması"],
  "**Deri devamlı olarak dış çevre ile ilişkilidir. Bu yüzden bir çok mo. geçici olarak deride bulunabilir.**",
  ["Steril değildir", "Slaytta verilmemiştir", "Slaytta verilmemiştir", "Kalıcı florası vardır"], None, K22)

K23 = "BURUN 4'LÜ|Üst SY = **burun, ağız boşluğu, boğaz** · Sık: **Difteroit** · **Hemoliz yapmayan stafilokok** · **Streptokok** · **Gram(−) kok**"
F(23, "Hemoliz yapmayan stafilokok türleri",
  "Slaytta üst solunum yollarında (burun) sık görülen bakteriler arasında hangisi sayılmamıştır?",
  ["Bacteroides fragilis", "Difteroitler", "Hemoliz yapmayan stafilokok türleri", "Streptokok türleri", "Gram-negatif koklar"],
  "**Üst solunum yollarında sık görülen bakteriler: Difteroitler, Hemoliz yapmayan stafilokok türleri, Streptokok türleri, Gram-negatif koklar.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K23)
F(23, "Üst solunum yollarında (burun, ağız boşluğu, boğaz) sık",
  "Slayta göre üst solunum yolları hangi bölgeleri kapsar?",
  ["Burun, ağız boşluğu, boğaz", "Bronşiol ve alveoller", "Trakea, bronş ve alveoller", "Larinks, plevra, alveoller", "Burun, bronşiol, alveoller"],
  "**Üst solunum yollarında (burun, ağız boşluğu, boğaz) sık görülen bakteriler.**",
  ["Alt SY; sterildir", "Alt SY içerir", "Plevra sterildir", "Bronşiol/alveol sterildir"], None, K23)
F(23, "Gram-negatif koklar",
  "Slayta göre burunda sık görülen stafilokoklar nasıl tanımlanmıştır?",
  ["Hemoliz yapmayan stafilokok türleri", "Beta hemoliz yapan stafilokoklar", "Koagülaz pozitif stafilokoklar",
   "Yalnız Staphylococcus aureus", "Alfa hemoliz yapan stafilokoklar"],
  "**Hemoliz yapmayan stafilokok türleri.**",
  ["Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir", "Slaytta verilmemiştir"], None, K23)

K24 = "BOĞAZ: α-HEMOLİTİK + BURUN FLORASI|**α-hemolitik strep** (S. viridans) · **A grubu DIŞI β-hemolitik strep** · **KNS** · **Neisseria** · **Peptostreptococcus** · **Haemophilus**"
F(24, "A grubu dışındaki beta hemolitik streptokoklar",
  "Slayta göre boğazda sık görülen beta hemolitik streptokoklar hangileridir?",
  ["A grubu dışındaki beta hemolitik streptokoklar", "Yalnız A grubu beta hemolitik streptokoklar", "Tüm gruplardan beta hemolitik streptokoklar",
   "Boğazda beta hemolitik streptokok bulunmaz", "Yalnız A ve B grubu beta hemolitik streptokoklar"],
  "**Boğazda sık görülen bakteriler: ... A grubu dışındaki beta hemolitik streptokoklar.**",
  ["A grubu hariçtir", "A grubu hariçtir", "Bulunur", "A grubu hariçtir"],
  "Tuzak: Boğaz florasında beta hemolitik strep VAR ama A grubu DIŞINDAKİLER.", K24)
F(24, "Streptococcus viridans",
  "Slayta göre boğaz florasında sık görülen alfa hemolitik streptokok hangisidir?",
  ["Streptococcus viridans", "Staphylococcus aureus", "Bacteroides fragilis", "Escherichia coli", "Clostridium türleri"],
  "**α-hemolitik streptokoklar ve burun florasındaki bakteriler; Streptococcus viridans.**",
  ["Streptokok değildir", "Kolon florasıdır", "Kolon florasıdır", "Kolon florasıdır"], None, K24)
F(24, "Peptostreptococcus",
  "Slaytta boğazda sık görülen bakteriler arasında hangisi sayılmamıştır?",
  ["Escherichia coli", "Koagülaz negatif stafilokoklar", "Neisseria", "Peptostreptococcus", "Haemophilus"],
  "**Boğaz: α-hemolitik streptokoklar, S. viridans, A grubu dışındaki beta hemolitik streptokoklar, KNS, Neisseria, Peptostreptococcus, Haemophilus.**",
  ["Sayılmıştır", "Sayılmıştır", "Sayılmıştır", "Sayılmıştır"], None, K24)
F(24, "Koagülaz negatif stafilokoklar (KNS)",
  "Boğaz florası ile ilgili;\nI. Neisseria\nII. Haemophilus\nIII. Koagülaz negatif stafilokoklar\nIV. A grubu beta hemolitik streptokoklar\nhangileri slaytta sık görülen bakteriler arasında sayılmıştır?",
  ["I ve II", "I, II ve III", "I, III ve IV", "II, III ve IV", "I, II, III ve IV"],
  "**KNS, Neisseria, Peptostreptococcus, Haemophilus ... A grubu dışındaki beta hemolitik streptokoklar.** IV sayılmamıştır.",
  ["III de sayılmıştır", "IV hariç tutulmuştur", "IV hariç tutulmuştur; II sayılmıştır", "IV hariç tutulmuştur"], None, K24, a="B", shuf=False)

K25 = "FARENKS-TRAKEA 3'LÜ|**Hemolitik olmayan strep** · **α-hemolitik strep** · **Neisseria**"
F(25, "Neisseria türleri",
  "Slayta göre farenks ve trakeada sık görülen bakteriler arasında hangisi yer alır?",
  ["Neisseria türleri", "Bacteroides fragilis", "Proteus mirabilis", "Clostridium türleri", "Escherichia coli"],
  "**Üst Solunum Yolları: Farenks ve Trakea – Hemolitik olmayan streptokoklar, Alfa hemolitik streptokoklar, Neisseria türleri.**",
  ["Kolon florasıdır", "Kolon florasıdır", "Kolon florasıdır", "Kolon florasıdır"], None, K25)
F(25, "Hemolitik olmayan streptokoklar",
  "Farenks ve trakea florası ile ilgili;\nI. Hemolitik olmayan streptokoklar\nII. Alfa hemolitik streptokoklar\nIII. Neisseria türleri\nhangileri slaytta sık görülen bakteriler arasında sayılmıştır?",
  ["Yalnız I", "I ve II", "I ve III", "II ve III", "I, II ve III"],
  "**Hemolitik olmayan streptokoklar, Alfa hemolitik streptokoklar, Neisseria türleri.**",
  ["II ve III de sayılmıştır", "III de sayılmıştır", "II de sayılmıştır", "I de sayılmıştır"], None, K25, a="E", shuf=False)
