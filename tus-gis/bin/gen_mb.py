#!/usr/bin/env python3
"""Generate microbiology question bank from Hayati Hoca slides.
Meditus-format TUS-style questions with explanations."""
import json, os, sys

OUTF = os.path.join(os.path.dirname(__file__), '..', 'qb', 'mb_slides.json')

def Q(stem, opts, ans, expl, topic, source="Hayati Hoca Slayt"):
    return {"stem": stem, "o": opts, "a": ans, "expl": expl, "topic": topic, "source": source}

questions = []

# ═══════════════════════════════════════════════════════
# BÖLÜM 1: GENEL MİKROBİYOLOJİ ÖZET (Siyah slayt)
# ═══════════════════════════════════════════════════════

questions += [
# --- Gram negatif çomak identifikasyonu ---
Q("Gram negatif çomakların identifikasyonunda ilk yapılması gereken test aşağıdakilerden hangisidir?",
  ["Oksidaz testi","Katalaz testi","Koagülaz testi","İndol testi","Üreaz testi"],
  "A", "Gram negatif çomaklar önce oksidaz testine göre ayrılır. Oksidaz(-) → Enterobacteriaceae, Oksidaz(+) → Pseudomonas, Campylobacter vb.",
  "Gram Negatif İdentifikasyon"),

Q("Aşağıdakilerden hangisi oksidaz negatif, fermentatif gram negatif basillerdendir?",
  ["Pseudomonas aeruginosa","Escherichia coli","Campylobacter jejuni","Helicobacter pylori","Vibrio cholerae"],
  "B", "E. coli Enterobacteriaceae ailesinden olup oksidaz(-) ve fermentatiftir. Pseudomonas, Campylobacter, Helicobacter ve Vibrio oksidaz(+)dir.",
  "Enterobacteriaceae"),

Q("Aşağıdaki bakterilerden hangisi oksidaz pozitif, non-fermentatif gram negatif basildir?",
  ["E. coli","Klebsiella pneumoniae","Pseudomonas aeruginosa","Salmonella typhi","Shigella dysenteriae"],
  "C", "P. aeruginosa oksidaz(+) non-fermentatif gram negatif basildir. Diğerleri Enterobacteriaceae (oksidaz(-), fermentatif).",
  "Pseudomonas"),

Q("Aşağıdakilerden hangisi oksidaz negatif, non-fermentatif gram negatif basildir?",
  ["Pseudomonas aeruginosa","Burkholderia cepacia","Acinetobacter baumannii","Vibrio cholerae","Campylobacter jejuni"],
  "C", "Acinetobacter non-fermentatif, hareketsiz, kokobasil şeklinde olup oksidaz(-)dir. Tedavide SAM (sulbaktam-ampisilin) kullanılır.",
  "Nonfermentatif"),

Q("Stenotrophomonas maltophilia'nın tedavisinde kullanılan antibiyotik aşağıdakilerden hangisidir?",
  ["İmipenem","Meropenem","TMP-SXT","Vankomisin","Metronidazol"],
  "C", "S. maltophilia non-fermentatif, hareketli olup imipenem dirençlidir. Tedavide TMP-SXT kullanılır.",
  "Nonfermentatif"),

# --- Enterobacteriaceae ---
Q("Enterobacteriaceae ailesinin ortak özellikleri ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Fakültatif anaeroptur","Oksidaz negatiftir","Glikozu fermente eder","Gram pozitif çomaklardır","Dışkıda en yoğun aerobik bakteridir"],
  "D", "Enterobacteriaceae gram NEGATİF çomaklardır. Fakültatif anaerop, oksidaz(-), glikozu fermente eden bakterilerdir.",
  "Enterobacteriaceae"),

Q("Aşağıdaki Enterobacteriaceae üyelerinden hangisi laktoz pozitiftir?",
  ["Salmonella","Shigella","Proteus","Escherichia coli","Yersinia"],
  "D", "Laktoz(+): E. coli, Klebsiella, Enterobacter, Citrobacter*(geç), Serratia*(geç). Laktoz(-): Salmonella, Shigella, Proteus, Yersinia.",
  "Enterobacteriaceae"),

Q("Aşağıdakilerden hangisi laktoz negatif Enterobacteriaceae üyesidir?",
  ["E. coli","Klebsiella","Enterobacter","Salmonella","Citrobacter"],
  "D", "Salmonella laktoz(-), H2S(+), hareketli bir Enterobacteriaceae üyesidir.",
  "Enterobacteriaceae"),

Q("H2S pozitif olan Enterobacteriaceae üyeleri aşağıdakilerden hangisinde doğru verilmiştir?",
  ["E. coli, Klebsiella","Salmonella, Proteus, Citrobacter, Edwardsiella","Shigella, Yersinia","Enterobacter, Serratia","Klebsiella, Morganella"],
  "B", "H2S pozitif olanlar: Salmonella spp., Proteus spp., Citrobacter spp. ve Edwardsiella tarda.",
  "Enterobacteriaceae"),

# --- E. coli ---
Q("Yenidoğan menenjiti ve sepsisinin en sık gram negatif etkeni aşağıdakilerden hangisidir?",
  ["Klebsiella pneumoniae","Pseudomonas aeruginosa","Escherichia coli","Proteus mirabilis","Serratia marcescens"],
  "C", "E. coli K1 antijeni sayesinde yenidoğan menenjiti ve sepsisinin en sık gram negatif etkenidir.",
  "E. coli"),

Q("Toplum kaynaklı sepsis olgularında en sık kaynak aşağıdakilerden hangisidir?",
  ["Solunum sistemi","Üriner sistem","Gastrointestinal sistem","Deri ve yumuşak doku","Santral sinir sistemi"],
  "B", "Toplum kaynaklı sepsis olgularında özellikle kaynak üriner sistem ise en sık etken E. coli'dir.",
  "E. coli"),

Q("Peritonitin en sık etkeni aşağıdakilerden hangisidir?",
  ["Staphylococcus aureus","Streptococcus pneumoniae","Escherichia coli","Bacteroides fragilis","Enterococcus faecalis"],
  "C", "E. coli peritonitin en sık etkenidir. Ayrıca üriner sistem infeksiyonlarının ve hastane infeksiyonlarının en sık gram negatif etkenidir.",
  "E. coli"),

Q("Turist diaresinin en sık etkeni aşağıdakilerden hangisidir?",
  ["Enterohemorajik E. coli","Enterotoksijenik E. coli","Enteropatojen E. coli","Enteroinvaziv E. coli","Enteroagregatif E. coli"],
  "B", "ETEC ince barsakta etkili olup turist diaresinin en sık nedenidir. Gelişmekte olan ülkelerde çocuk ishallerinin de en önemli nedenidir.",
  "E. coli"),

Q("Enterotoksijenik E. coli (ETEC) ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Kalın barsakta etkilidir","Verositotoksin üretir","Turist diaresine neden olur","Hamburger ile bulaşır","HÜS'e neden olur"],
  "C", "ETEC ince barsakta etkili olup sulu ishal yapar. Turist diaresinin ve gelişmekte olan ülkelerde çocuk ishallerinin en önemli nedenidir.",
  "E. coli"),

Q("Enteropatojen E. coli (EPEC) ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["İnce barsak mukozasına tutunur","Mikrovilluslarda bozulma yapar","Kalın barsakta etkilidir","Bakıcı/hemşire kaynaklı süt çocuğu ishallerine neden olur","Uzun süreli sulu ishallere neden olabilir"],
  "C", "EPEC ince barsak mukozasına tutunarak etkili olur, kalın barsakta DEĞİL. Süt çocuğu ishallerinden sorumludur.",
  "E. coli"),

Q("Enterohemorajik E. coli (EHEC) ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Kolonda etkilidir","Verositotoksin (Shiga-like toksin) üretir","Gb3 reseptörlerine bağlanır","Toksin üretimi lizojenik faj kontrolündedir","İnce barsakta etkilidir"],
  "E", "EHEC kolonda etkilidir, ince barsakta değil. Verositotoksin üretir, Gb3 reseptörlerine bağlanır. İyi pişmemiş etlerle (hamburger) bulaşır.",
  "E. coli"),

Q("Hemolitik üremik sendroma (HÜS) neden olan E. coli patotipi aşağıdakilerden hangisidir?",
  ["ETEC","EPEC","EHEC","EIEC","EAEC"],
  "C", "EHEC (O157:H7) verositotoksin üreterek HÜS'e neden olur. Gb3 reseptörlerine bağlanır (barsak, böbrek).",
  "E. coli"),

Q("Sereny testi aşağıdaki bakterilerden hangisinin patojenitesini göstermek için kullanılır?",
  ["ETEC","EPEC","EHEC","EIEC","Salmonella"],
  "D", "Sereny testi bakterinin epitele yapışma özelliğini test eder. Bakteri süspansiyonu tavşan gözüne damlatılır, keratokonjonktivit oluşursa pozitiftir.",
  "E. coli"),

# --- Salmonella ---
Q("Salmonella cinsindeki bakterilerin antijenik yapıları ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["H kirpik antijeni vardır","O somatik antijeni vardır","Vi kapsül antijeni bulunur","M antijeni mukoid koloni oluşturanlarda bulunur","K1 antijeni en önemli virülans faktörüdür"],
  "E", "K1 antijeni E. coli'ye aittir. Salmonella'nın H (protein-kirpik), O (LPS-somatik) ve Vi (kapsül) antijenleri vardır.",
  "Salmonella"),

Q("Salmonella'nın serolojik tanısında kullanılan test aşağıdakilerden hangisidir?",
  ["Wright deneyi","Rose Bengal testi","Gruber-Widal testi","Paul-Bunnell testi","VDRL"],
  "C", "Salmonella tanısında Gruber-Widal testi kullanılır. O ve H antijenlerine karşı oluşan antikorlar araştırılır. 10 gün arayla 2 kat artış tanıyı destekler.",
  "Salmonella"),

Q("S. typhi (Eberth basili) ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Glikozu gaz yaparak parçalar","Laktoz pozitiftir","H2S negatiftir","Sadece insanda hastalık yapar","Hareketsizdir"],
  "D", "S. typhi sadece insanda hastalık yapar. Glikozu gaz yapmadan parçalar. TSİ'de üst kırmızı, alt sarı, gaz yok, H2S ince çizgi.",
  "Salmonella"),

Q("Salmonella'nın biyokimyasal özellikleri ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["İMVİC: + - + - dir","Laktoz pozitiftir","Üreaz pozitiftir","İMVİC: - + - + dir","Sitrat negatiftir"],
  "D", "Salmonella İMVİC: - + - + dir. Laktoz(-), glukoz(+), üre(-), sitrat(+). TSİ'de dipte asit(sarı), yatıkta alkali(kırmızı).",
  "Salmonella"),

Q("Tifo hastalığının en sık etkeni aşağıdakilerden hangisidir?",
  ["S. enteritidis","S. typhimurium","S. typhi","S. paratyphi","S. choleraesuis"],
  "C", "S. typhi (Eberth basili) insanlarda tifo hastalığının en sık etkenidir. D grubu Salmonella'dır.",
  "Salmonella"),

# --- Neisseria ---
Q("Neisseria gonorrhoeae'nın selektif besiyeri aşağıdakilerden hangisidir?",
  ["EMB agar","MacConkey agar","Thayer-Martin agar","Çikolata agar","BCYE agar"],
  "C", "N. gonorrhoeae selektif besiyeri: Thayer-Martin agar. Non-selektif: Çikolata agar. BCYE agar Legionella içindir.",
  "Neisseria"),

Q("N. gonorrhoeae ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["IgA1 proteaz üretir","Fago-lizozom birleşmesini önler","Kapsülü yoktur","Pili proteinlerinde antijenik varyasyon gösterir","Aşı geliştirmek kolaydır"],
  "E", "N. gonorrhoeae kapsülsüzdür ve pili proteinlerindeki sık antijenik değişimler aşı çalışmalarını zorlaştırır.",
  "Neisseria"),

Q("Meningokok ile gonokok arasındaki fark ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["İkisi de maltoz(-)'dir","Meningokok maltoz(+), gonokok maltoz(-)dir","İkisi de glukoz(-)'dir","Gonokok maltoz(+), meningokok maltoz(-)dir","İkisi de oksidaz(-)dir"],
  "B", "Meningokok: M(+) maltoz pozitif, G(+) glukoz pozitif. Gonokok: G(+) glukoz pozitif, M(-) maltoz negatif. İkisi de gram negatif diplokok, oksidaz(+).",
  "Neisseria"),

Q("Menenks irritasyon bulguları ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Ense sertliği: başın öne eğilmeye direnç göstermesi","Brudzinski: ense fleksiyonunda dizlerin kırılması","Kernig: kalça ve diz fleksiyondayken diz ekstensiyonunda ağrı","Tüfek tetiği pozisyonu görülür","Bu bulgular sadece viral menenjitte görülür"],
  "E", "Menenks irritasyon bulguları (ense sertliği, Brudzinski, Kernig) bakteriyel menenjitte belirgindir ama viral menenjitte de görülebilir.",
  "Neisseria"),

# --- Moraxella ---
Q("Moraxella catarrhalis ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Gram negatif diplokoktur","Oksidaz ve katalaz pozitiftir","DNase üretir","Beta-laktamaz negatiftir","Kanlı ve çikolata agarda ürer"],
  "D", "M. catarrhalis klinik izolatlarının çoğu beta-laktamaz POZİTİFtir. Gram negatif diplokok, oksidaz(+), katalaz(+), DNase(+).",
  "Moraxella"),

Q("Moraxella'nın hızlı tanısında kullanılan enzim aşağıdakilerden hangisidir?",
  ["Koagülaz","Katalaz","Butirat esteraz","Üreaz","Oksidaz"],
  "C", "Moraxella'nın tanısında butirat esteraz enzimi önemlidir (bromo-chloro-indolyl butyrate testi).",
  "Moraxella"),

# --- Haemophilus ---
Q("Haemophilus influenzae'nın kanlı agarda S. aureus ile birlikte üremesine ne ad verilir?",
  ["Quellung fenomeni","CAMP fenomeni","Satellit fenomeni","Uydu reaksiyonu","Optochin duyarlılığı"],
  "C", "Haemophilus kanlı agarda S. aureus ile birlikte çoğalır → satellit fenomeni (süt annelik). S. aureus'un hemolizi ile açığa çıkan NAD (V faktörü) kullanılır.",
  "Haemophilus"),

Q("Haemophilus ducreyi'nin neden olduğu hastalık aşağıdakilerden hangisidir?",
  ["Menenjit","Pnömoni","Şankroid (yumuşak şankr)","Boğmaca","Konjunktivit"],
  "C", "H. ducreyi cinsel yolla bulaşır ve şankroid (CYBH - yumuşak şankr) hastalığına neden olur.",
  "Haemophilus"),

Q("H. influenzae kapsüllü tip b'nin en sık neden olduğu hastalık aşağıdakilerden hangisidir?",
  ["Otitis media","KOAH alevlenmesi","Menenjit","Sinüzit","Konjunktivit"],
  "C", "H. influenzae kapsüllü (özellikle tip b) menenjit, artrit, osteomiyelit, selülit ve bakteriyemiye neden olur. Kapsülsüz form KOAH, sinüzit, otitis media yapar.",
  "Haemophilus"),

# --- Legionella ---
Q("Legionella pneumophila'nın kültürü için kullanılan besiyeri aşağıdakilerden hangisidir?",
  ["Thayer-Martin agar","MacConkey agar","BCYE agar","EMB agar","Bordet-Gengou agar"],
  "C", "Legionella tanısında BCYE agar (Buffered Charcoal Yeast Extract agar) kullanılır. Aktif kömür ve sistein içeren besiyeridir.",
  "Legionella"),

Q("Lejyoner hastalığı ile Pontiac ateşi arasındaki fark ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["İkisinin de mortalitesi yüksektir","Pontiac ateşi pnömoni ile seyreder","Lejyoner hastalığı bildirimi zorunludur","Pontiac ateşinin kuluçka süresi 2-10 gündür","İkisinde de tedavi gerekmez"],
  "C", "Lejyoner: pnömoni, kuluçka 2-10 gün, mortalite %10-40, bildirimi zorunlu. Pontiac: pnömonisiz, kuluçka 1-2 gün, mortalite %0, tedavi gereksiz.",
  "Legionella"),

Q("Balgam örneğinde lökositler varken bakteri görülmemesi veya az lökosit görülmesi hangi bakteriyi düşündürür?",
  ["Streptococcus pneumoniae","Haemophilus influenzae","Legionella pneumophila","Mycoplasma pneumoniae","Chlamydia pneumoniae"],
  "C", "Legionella Gram boyamada balgam örneğinde lökositler varken bakteri görülmemesi veya az lökosit görülmesi Lejyoner hastalığını düşündürür.",
  "Legionella"),

# --- Pasteurella ---
Q("Kedi ve köpek ısırıkları sonrası gelişen infeksiyonlarda en sık etken aşağıdakilerden hangisidir?",
  ["Staphylococcus aureus","Streptococcus pyogenes","Pasteurella multocida","Bartonella henselae","Francisella tularensis"],
  "C", "Pasteurella multocida gram negatif, kokobasil, oksidaz(+), fakültatif anaerop, hareketsiz. Kedi köpek ısırıklarında önemli etken.",
  "Pasteurella"),

# --- Gardnerella ---
Q("Bakteriyel vaginosis etkeni aşağıdakilerden hangisidir?",
  ["Candida albicans","Trichomonas vaginalis","Gardnerella vaginalis","Neisseria gonorrhoeae","Chlamydia trachomatis"],
  "C", "Gardnerella vaginalis bakteriyel vaginosis etkenidir. Laktobasiller kaybolur, Gram negatif/labil basil ve koklar artar. Balıksı koku, clue cells görülür.",
  "Gardnerella"),

Q("Bakteriyel vaginosis tanısında mikroskopik olarak görülen tipik bulgu aşağıdakilerden hangisidir?",
  ["Hif ve psödohif","Hareketli trofozoitler","Clue cells","Donovan cisimcikleri","Tzanck hücreleri"],
  "C", "Gardnerella vaginalis infeksiyonunda clue cells görülür. %10 KOH-trimetilamin ile balıksı koku ortaya çıkar.",
  "Gardnerella"),

# --- Francisella ---
Q("Tularemi etkeni aşağıdakilerden hangisidir?",
  ["Brucella melitensis","Francisella tularensis","Yersinia pestis","Bacillus anthracis","Pasteurella multocida"],
  "B", "F. tularensis tularemi etkenidir. Zoonoz hastalıktır. Sistein-glukoz içeren kanlı agar (Francis besiyeri) ile kültür yapılır.",
  "Francisella"),

Q("Francisella tularensis'in kültüründe kullanılan besiyeri aşağıdakilerden hangisidir?",
  ["BCYE agar","Bordet-Gengou agar","Sistein-glukoz içeren kanlı agar (Francis besiyeri)","Thayer-Martin agar","Löwenstein-Jensen besiyeri"],
  "C", "Francisella üretilmesi güç, sistein ve yumurta sarısı gibi zenginleştiricilere ihtiyaç duyar. Francis besiyeri (sistein-glukoz kanlı agar) kullanılır.",
  "Francisella"),

# --- Brucella ---
Q("Bruselloz (malta humması, dalgalı ateş) etkeni aşağıdakilerden hangisidir?",
  ["Francisella tularensis","Brucella melitensis","Yersinia pestis","Coxiella burnetii","Bartonella quintana"],
  "B", "Brucella insanda bruselloz (malta humması, dalgalı ateş) yapar. Sığır, koyun, keçi, domuz, köpek gibi hayvanlardan bulaşır (zoonoz).",
  "Brucella"),

Q("Bruselloz tanısında kullanılan serolojik testler ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Rose Bengal testi lam aglütinasyon testidir","Wright deneyi tüpte aglütinasyon testidir","B-Spot testi tam kan ile yapılır","Wright deneyi antijen olarak B. abortus S99 kullanır","Rose Bengal testi ile titre belirlenir"],
  "E", "Rose Bengal testi ile antikor varlığı pozitif/negatif olarak saptanabilir ama titre belirlenemez. Titre için Wright deneyi (tüpte aglütinasyon) yapılır.",
  "Brucella"),

Q("Wright deneyi (tüpte aglütinasyon) ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Lam aglütinasyon testidir","Tam kan ile çalışılır","Bruselloz tanısında standart serolojik testtir","Endemik bölgelerde 1/160 üzeri pozitiftir","Sadece IgM saptanır"],
  "C", "Wright deneyi bruselloz tanısında standart serolojik testtir. Endemik bölgelerde 1/320, diğer bölgelerde 1/160 üzeri pozitif kabul edilir.",
  "Brucella"),

# --- Bordetella ---
Q("Boğmaca etkeni aşağıdakilerden hangisidir?",
  ["Corynebacterium diphtheriae","Bordetella pertussis","Bordetella parapertussis","Mycobacterium tuberculosis","Streptococcus pyogenes"],
  "B", "Bordetella pertussis boğmaca etkenidir. Gram negatif kokobasil, zorunlu aerobik, hareketsizdir.",
  "Bordetella"),

Q("Bordetella pertussis tanısında kullanılan besiyeri aşağıdakilerden hangisidir?",
  ["BCYE agar","Thayer-Martin agar","Bordet-Gengou agar (patates-gliserol-kanlı agar)","MacConkey agar","Löwenstein-Jensen besiyeri"],
  "C", "B. pertussis tanısında nazofaringeal sürüntü veya aspirat Bordet-Gengou (patates-gliserol-kanlı agar) besiyerine ekilir.",
  "Bordetella"),

Q("Boğmaca tanısı ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Serolojik test tek başına tanı koydurur","Tipik öksürük tanıda önemlidir","Lökopeni ve ESR artışı görülür","MacConkey agarda üretilir","Kanda lökosit sayısı düşer"],
  "B", "Boğmacada tipik öksürük tanıda önemlidir. Kanda lökosit sayısı artar (lökositoz), ESR değişmez. Boğmaca tanısı koyduran tek serolojik yöntem yoktur.",
  "Bordetella"),

# --- Pseudomonas ---
Q("Pseudomonas aeruginosa ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Oksidaz pozitiftir","Hareketlidir","Mavi-yeşil pigment üretir","Kuru ortamda daha iyi ürer","Beta hemolitiktir"],
  "D", "P. aeruginosa suda ve nemli ortamda daha iyi ürer. Oksidaz(+), hareketli, beta hemolitik, mavi-yeşil pigment (piyosiyanin) üretir.",
  "Pseudomonas"),

Q("P. aeruginosa'nın virülans faktörleri ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Alginat biyofilm oluşturur","Nerominidaz sialik asidin uzaklaştırılmasını sağlar","Ekzotoksin A protein sentezini inhibe eder","LPS endotoksin etkisi gösterir","Virülans faktörü yoktur"],
  "E", "P. aeruginosa çok sayıda virülans faktörüne sahiptir: Alginat (biyofilm), nerominidaz, LPS, ekzotoksin A, enterotoksin.",
  "Pseudomonas"),

Q("P. aeruginosa'nın en sık neden olduğu kulak infeksiyonu aşağıdakilerden hangisidir?",
  ["Otitis media akut","Otitis media kronik","Otitis eksterna","Mastoidit","Perikondrit"],
  "C", "P. aeruginosa otitis eksterna (yüzücü kulağı) yapar. Kulağa su kaçması sonucu oluşur. Diabetiklerde malign otitis eksternaya ilerleyebilir.",
  "Pseudomonas"),

Q("Kistik fibroz hastalarında en önemli patojen aşağıdakilerden hangisidir?",
  ["Staphylococcus aureus","Haemophilus influenzae","Pseudomonas aeruginosa","Streptococcus pneumoniae","Klebsiella pneumoniae"],
  "C", "Kistik fibrozda en önemli patojen P. aeruginosa'dır. Mukoid yapısı (alginat) ile kolayca kolonize olur. Hastaların %80'i zamanla enfekte olur.",
  "Pseudomonas"),

Q("P. aeruginosa lens keratiti ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Sadece çocuklarda görülür","Kontakt lens kullanımı ile ilişkisizdir","Özellikle kontakt lens kullananlarda görülür","Tedavisi gerekmez","Fungal etkenlerle karışmaz"],
  "C", "P. aeruginosa kontakt lens kullananlarda lens keratiti yapabilir. Yanık infeksiyonları, kistik fibroz ve otitis eksterna da önemli klinik tablolardır.",
  "Pseudomonas"),

# --- Klebsiella ---
Q("Klebsiella pneumoniae ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Hareketlidir","Kapsülsüzdür","Laktoz pozitiftir","Oksidaz pozitiftir","İndol pozitiftir"],
  "C", "Klebsiella kapsüllü, hareketsiz, laktoz(+) bir Enterobacteriaceae üyesidir. Friedlander pnömonisi etkenidir.",
  "Klebsiella"),

Q("Proteus ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Üreaz negatiftir","Swarming yapmaz","Üreaz pozitiftir ve swarming yapar","Laktoz pozitiftir","H2S negatiftir"],
  "C", "Proteus üreaz(+), swarming fenomeni gösterir. Laktoz(-), H2S(+). Üriner sistem taşlarına (strüvit) neden olabilir.",
  "Proteus"),

Q("Serratia marcescens ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Kırmızı pigment üretir","Dezenfektanlara duyarlıdır","Hareketli değildir","Sadece toplum kaynaklı infeksiyon yapar","Laktoz negatiftir"],
  "A", "Serratia marcescens kırmızı pigment üretir ve dezenfektanlara dirençlidir. Hastane infeksiyonlarının önemli etkenlerindendir.",
  "Serratia"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 2: ENTERİK GRAM NEGATİF BAKTERİLER
# ═══════════════════════════════════════════════════════

Q("Oksidaz testi ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Sitokrom oksidaz varlığında indofenol mavisi oluşur","Katalaz enzimini gösterir","Koagülaz aktivitesini gösterir","Oksidaz pozitiflik fermentatif bakterileri gösterir","Gordon-McLeod ayıracı kullanılmaz"],
  "A", "Sitokrom oksidaz testi için Kovacs oksidaz ayıracı kullanılır. Pozitiflikte mavi-mor renk (indofenol mavisi) oluşur.",
  "Enterik Bakteriler"),

Q("MacConkey agar ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Selektif ve diferansiyel besiyeridir","Sadece gram pozitif bakteriler ürer","Laktoz fermantasyonunu göstermez","Enterobacteriaceae üremez","Çikolata agar ile aynıdır"],
  "A", "MacConkey agar gram negatif bakteriler için selektif ve diferansiyel besiyeridir. Laktoz(+) bakteriler pembe koloni oluşturur.",
  "Enterik Bakteriler"),

Q("EMB (Eosin Methylene Blue) agarda metalik yeşil parlama gösteren bakteri aşağıdakilerden hangisidir?",
  ["Klebsiella pneumoniae","Salmonella typhi","Escherichia coli","Proteus mirabilis","Shigella flexneri"],
  "C", "E. coli EMB agarda metalik yeşil parlama gösterir. Bu özellik E. coli'nin güçlü laktoz fermantasyonundan kaynaklanır.",
  "Enterik Bakteriler"),

Q("TSİ (Triple Sugar Iron) besiyerinde dipte asit (sarı), yatıkta alkali (kırmızı), H2S pozitif sonucu veren bakteri aşağıdakilerden hangisidir?",
  ["E. coli","Shigella","Salmonella","Klebsiella","Enterobacter"],
  "C", "Salmonella TSİ'de dipte asit (sarı=glukoz+), yatıkta alkali (kırmızı=laktoz-), H2S(+) verir. E. coli her ikisi de asittir (laktoz+).",
  "Enterik Bakteriler"),

Q("İMVİC testi + + - - olan bakteri aşağıdakilerden hangisidir?",
  ["Salmonella","Klebsiella","E. coli","Enterobacter","Citrobacter"],
  "C", "E. coli İMVİC: + + - - (İndol+, Metil kırmızısı+, VP-, Sitrat-). Klebsiella/Enterobacter: - - + + (zıttı).",
  "Enterik Bakteriler"),

# --- Shigella ---
Q("Shigella ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Laktoz negatiftir","H2S negatiftir","Hareketsizdir","Hareketlidir","Dizanteri etkenidir"],
  "D", "Shigella hareketsizdir (H antijeni yok). Laktoz(-), H2S(-), hareketsiz. Basilli dizanterinin en sık etkenidir.",
  "Shigella"),

Q("Shigella türleri arasında en ağır dizanteriye neden olan tür aşağıdakilerden hangisidir?",
  ["S. sonnei","S. flexneri","S. boydii","S. dysenteriae","S. typhi"],
  "D", "S. dysenteriae tip 1 (Shiga basili) en ağır dizanteriye neden olur. Shiga toksini üretir. S. sonnei en hafif seyirlidir.",
  "Shigella"),

# --- Yersinia ---
Q("Yersinia pestis'in neden olduğu hastalık aşağıdakilerden hangisidir?",
  ["Tularemi","Bruselloz","Veba (plague)","Şarbon","Malta humması"],
  "C", "Y. pestis veba (plague) etkenidir. Pire ısırığı ile bulaşır. Bubonik, septisemik ve pnömonik formları vardır.",
  "Yersinia"),

Q("Yersinia enterocolitica ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Sadece 37°C'de ürer","4°C'de de ürer (soğuk zenginleştirme)","H2S pozitiftir","Laktoz pozitiftir","Hareketsizdir"],
  "B", "Y. enterocolitica 4°C'de de ürer (soğuk zenginleştirme yapılabilir). İshal, mezenterik lenfadenit, psödoapandisit yapabilir.",
  "Yersinia"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 3: CAMPYLOBACTER & HELİCOBACTER
# ═══════════════════════════════════════════════════════

Q("Campylobacter jejuni ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Mikroaerofil ortamda ürer","42°C'de ürer","Bakteri filtresi ile tanı konur","Martı kanadı görünümü tipiktir","Zorunlu anaeroptur"],
  "E", "Campylobacter mikroaerofil ortamda, 42°C'de ürer. Zorunlu anaerop DEĞİLDİR. Martı kanadı şeklinde, ishal, tavuk ile bulaşır.",
  "Campylobacter"),

Q("Campylobacter infeksiyonunun önemli komplikasyonu aşağıdakilerden hangisidir?",
  ["Hemolitik üremik sendrom","Guillain-Barré sendromu","Reiter sendromu","Reaktif artrit","Stevens-Johnson sendromu"],
  "B", "Campylobacter jejuni infeksiyonu sonrası Guillain-Barré sendromu (GBS) gelişebilir. Tavukla bulaşır, ishal yapar.",
  "Campylobacter"),

Q("Helicobacter pylori ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Üreaz negatiftir","Oksidaz negatiftir","Üreaz pozitiftir","Spor oluşturur","Gram pozitiftir"],
  "C", "H. pylori üreaz pozitiftir. Bu özellik tanıda kullanılır (üreaz testi, C13/C14 üre nefes testi). Gastrit, ülser, MALT lenfoma etkenidir.",
  "Helicobacter"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 4: VIBRIO
# ═══════════════════════════════════════════════════════

Q("Vibrio, Aeromonas ve Plesiomonas ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Halofil değillerdir","Deniz ürünleri ile ilişkisizdir","Halofil olup deniz ürünleri ile bulaşır ve ishal yapar","Gram pozitiftirler","Oksidaz negatiftirler"],
  "C", "Vibrio, Aeromonas ve Plesiomonas halofil (tuz seven) olup deniz ürünleri ile bulaşır ve ishal yapar.",
  "Vibrio"),

Q("V. cholerae'nın neden olduğu ishalin karakteristiği aşağıdakilerden hangisidir?",
  ["Kanlı ishal","Pirinç suyu görünümünde sulu ishal","Mukuslu ishal","Yağlı ishal","Pürülan ishal"],
  "B", "V. cholerae kolera etkenidir. Pirinç suyu görünümünde sulu ishal yapar. Kolera toksini adenilat siklazı aktive ederek cAMP arttırır.",
  "Vibrio"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 5: ANTİBİYOTİK DİRENÇ
# ═══════════════════════════════════════════════════════

Q("ESBL (genişlemiş spektrumlu beta-laktamaz) üreten bakterilerin tedavisinde tercih edilen antibiyotik grubu aşağıdakilerden hangisidir?",
  ["Sefalosporinler","Penisilinler","Karbapenemler","Makrolidler","Aminoglikozidler"],
  "C", "ESBL üreten bakterilerde 3. ve 4. kuşak sefalosporinler etkisizdir. Tedavide karbapenemler (imipenem, meropenem) tercih edilir.",
  "Antibiyotik Direnç"),

Q("Acinetobacter baumannii tedavisinde kullanılan antibiyotik kombinasyonu aşağıdakilerden hangisidir?",
  ["Penisilin + Gentamisin","Sulbaktam + Ampisilin (SAM)","Vankomisin + Gentamisin","Metronidazol + Siprofloksasin","TMP-SXT"],
  "B", "Acinetobacter tedavisinde SAM (sulbaktam-ampisilin) kullanılır. Sulbaktam'ın Acinetobacter'e karşı intrinsik aktivitesi vardır.",
  "Antibiyotik Direnç"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 6: CHLAMYDIA & MYCOPLASMA (Ders 1)
# ═══════════════════════════════════════════════════════

Q("Chlamydia ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Hücre dışında çoğalır","Zorunlu hücre içi parazittir","Peptidoglikan tabakası kalındır","Gram boyama ile kolay boyanır","Yapay besiyerinde üretilebilir"],
  "B", "Chlamydia zorunlu hücre içi parazitidir. ATP üretemez (enerji paraziti). Hücre kültüründe üretilir, yapay besiyerinde üretilemez.",
  "Chlamydia"),

Q("Chlamydia trachomatis'in neden olduğu hastalıklar ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Trahom (A-C serotipi)","Lenfogranüloma venereum (L1-L3)","Üretrit, servisit (D-K)","Neonatal konjunktivit ve pnömoni","Atipik pnömoni (yetişkin)"],
  "E", "Atipik pnömoni yapan C. pneumoniae'dir, C. trachomatis değil. C. trachomatis: trahom, LGV, genital infeksiyon, neonatal hastalık.",
  "Chlamydia"),

Q("Mycoplasma pneumoniae ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Hücre duvarı vardır","Beta-laktam antibiyotiklere duyarlıdır","Hücre duvarı yoktur","Gram pozitif boyanır","Spor oluşturur"],
  "C", "Mycoplasma hücre duvarı olmayan en küçük serbest yaşayan mikroorganizmadır. Hücre duvarı olmadığı için beta-laktamlar etkisizdir.",
  "Mycoplasma"),

Q("Mycoplasma tanısında kullanılan serolojik test aşağıdakilerden hangisidir?",
  ["Widal testi","Soğuk aglütinin testi","Wright deneyi","ASO testi","VDRL"],
  "B", "Mycoplasma pneumoniae infeksiyonunda soğuk aglütininler (IgM tipi, anti-I) oluşur. 4°C'de eritrositleri aglütine eder.",
  "Mycoplasma"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 7: RİCKETTSIA & NOCARDIA (Ders 2)
# ═══════════════════════════════════════════════════════

Q("Rickettsia ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Hücre dışında çoğalır","Zorunlu hücre içi parazitidir","Yapay besiyerinde üretilir","Gram boyama ile iyi boyanır","Hücre duvarı yoktur"],
  "B", "Rickettsia zorunlu hücre içi parazitidir (Chlamydia gibi). Artropodlar (bit, kene, pire) ile bulaşır.",
  "Rickettsia"),

Q("Epidemik tifüs etkeni ve vektörü aşağıdakilerden hangisinde doğru verilmiştir?",
  ["R. prowazekii - vücut biti","R. typhi - pire","R. rickettsii - kene","Orientia tsutsugamushi - akar","Coxiella burnetii - kene"],
  "A", "Epidemik (salgın) tifüs: R. prowazekii, vücut biti ile bulaşır. Endemik tifüs: R. typhi, pire ile bulaşır.",
  "Rickettsia"),

Q("Nocardia ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Zorunlu anaeroptur","Aside dirençli boyama ile boyanabilir","Hücre içi parazittir","Hücre duvarı yoktur","Spor oluşturur"],
  "B", "Nocardia kısmen aside dirençli boyama ile boyanabilir (zayıf aside dirençli). Toprakta bulunur, immün yetmezli hastalarda akciğer infeksiyonu yapar.",
  "Nocardia"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 8: BORRELİA & LEPTOSPİRA (Ders 3)
# ═══════════════════════════════════════════════════════

Q("Lyme hastalığı etkeni aşağıdakilerden hangisidir?",
  ["Borrelia recurrentis","Borrelia burgdorferi","Treponema pallidum","Leptospira interrogans","Borrelia hermsii"],
  "B", "B. burgdorferi Lyme hastalığı etkenidir. Ixodes cinsi kenelerle bulaşır. Eritema migrans (boğa gözü döküntüsü) tipiktir.",
  "Borrelia"),

Q("Leptospiroz ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["İnsandan insana bulaşır","Hayvan idrarı ile kontamine su ile bulaşır","Vektör artropodlardır","Sadece karaciğeri tutar","Tanıda VDRL kullanılır"],
  "B", "Leptospira interrogans leptospiroz etkenidir. Hayvan idrarı ile kontamine su ile bulaşır. Weil hastalığı: hepatit, nefrit, menenjit triadı.",
  "Leptospira"),

Q("Tekrarlayan ateş (relapsing fever) etkeni aşağıdakilerden hangisidir?",
  ["Borrelia burgdorferi","Borrelia recurrentis","Treponema pallidum","Leptospira interrogans","Treponema pertenue"],
  "B", "B. recurrentis tekrarlayan ateş (relapsing fever) etkenidir. Vücut biti ile bulaşır. Antijenik varyasyon ile tekrarlayan ateş atakları yapar.",
  "Borrelia"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 9: ANAEROP BAKTERİLER (Ders 10)
# ═══════════════════════════════════════════════════════

Q("Bacteroides fragilis ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Sporlu anaeroptur","İntraabdominal apselerin en sık anaerop etkenidir","Gram pozitiftir","Metronidazole dirençlidir","Zorunlu aeroptur"],
  "B", "B. fragilis sporsuz, gram negatif anaerop basil olup intraabdominal apselerin en sık anaerop etkenidir. Metronidazole duyarlıdır.",
  "Anaeroplar"),

Q("Anaerop infeksiyonların tedavisinde en sık kullanılan antibiyotik aşağıdakilerden hangisidir?",
  ["Penisilin G","Metronidazol","Gentamisin","Siprofloksasin","TMP-SXT"],
  "B", "Metronidazol anaerop infeksiyonların tedavisinde ilk seçenektir. Bacteroides, Clostridium ve diğer anaeroplar üzerine etkilidir.",
  "Anaeroplar"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 10: ANAEROP SPORLU BASİLLER (Ders 11 - Clostridium)
# ═══════════════════════════════════════════════════════

Q("Clostridium tetani'nin ürettiği toksin aşağıdakilerden hangisidir?",
  ["Alfa toksin (lesitinaz)","Tetanospazmin","Botulin toksin","Enterotoksin A","Eritrojenik toksin"],
  "B", "C. tetani tetanospazmin üretir. Bu nörotoksin inhibitör nöronları (Renshaw hücreleri) bloke ederek spastik paralizi yapar.",
  "Clostridium"),

Q("Clostridium botulinum ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Spastik paralizi yapar","Flask (gevşek) paralizi yapar","Tetanospazmin üretir","Sadece yara infeksiyonu yapar","Alfa toksin üretir"],
  "B", "C. botulinum botulin toksin üretir. Bu toksin asetilkolin salınımını bloke ederek flask (gevşek) paralizi yapar. Konserve gıdalarla zehirlenme.",
  "Clostridium"),

Q("Clostridium perfringens ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Hareketlidir","Alfa toksin (lesitinaz/fosfolipaz C) üretir","Spor oluşturmaz","Zorunlu aeroptur","Nörotoksin üretir"],
  "B", "C. perfringens hareketsiz, spor oluşturan, alfa toksin (lesitinaz/fosfolipaz C) üreten anaeroptur. Gazlı gangren (miyonekroz) etkenidir.",
  "Clostridium"),

Q("Gazlı gangren (miyonekroz) etkeni aşağıdakilerden hangisidir?",
  ["C. tetani","C. botulinum","C. perfringens","C. difficile","C. septicum"],
  "C", "C. perfringens gazlı gangren (miyonekroz) etkenidir. Alfa toksin (lesitinaz) ile kas dokusunu yıkar. Çift zonlu hemoliz yapar.",
  "Clostridium"),

Q("C. difficile ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Antibiyotik kullanımı ile ilişkisizdir","Psödomembranöz kolit etkenidir","Sadece toksin A üretir","Metronidazole dirençlidir","Nörotoksin üretir"],
  "B", "C. difficile antibiyotik kullanımı sonrası psödomembranöz kolit etkenidir. Toksin A (enterotoksin) ve Toksin B (sitotoksin) üretir.",
  "Clostridium"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 11: AEROP GRAM NEGATİF KÜÇÜK BASİLLER
# ═══════════════════════════════════════════════════════

Q("HACEK grubu bakterileri ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Sadece menenjit yaparlar","Subakut bakteriyel endokardit etkenleridir","Gram pozitiftirler","Oksidaz negatiftirler","Spor oluştururlar"],
  "B", "HACEK: Haemophilus, Actinobacillus, Cardiobacterium, Eikenella, Kingella. Subakut bakteriyel endokarditin önemli etkenleridir.",
  "Küçük Basiller"),

Q("Bartonella henselae'nın neden olduğu hastalık aşağıdakilerden hangisidir?",
  ["Kedi tırmığı hastalığı","Köpek ısırığı infeksiyonu","Lyme hastalığı","Tularemi","Q ateşi"],
  "A", "Bartonella henselae kedi tırmığı hastalığı etkenidir. Regional lenfadenopati yapar. Tanıda Warthin-Starry gümüş boyama kullanılır.",
  "Küçük Basiller"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 12: NONFERMENTATİF GRAM NEGATİFLER
# ═══════════════════════════════════════════════════════

Q("Burkholderia cepacia ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Oksidaz negatiftir","Kistik fibroz hastalarında Pseudomonas'tan sonra en sık etkendir","Gram pozitiftir","Spor oluşturur","Hareketsizdir"],
  "B", "B. cepacia oksidaz(+), non-fermentatif gram negatif basildir. KF hastalarında P. aeruginosa'dan sonra en sık etkendir.",
  "Nonfermentatif"),

Q("Elizabethkingia meningoseptica (eski adı Chryseobacterium) ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Yetişkinlerde menenjit yapar","Yenidoğan menenjitinin önemli etkenlerindendir","Gram pozitiftir","Sporludur","Oksidaz negatiftir"],
  "B", "E. meningoseptica yenidoğanlarda menenjit ve sepsise neden olur. Vankomisin ile tedavi edilir (gram negatif olmasına rağmen).",
  "Nonfermentatif"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 13: KIVRIK GRAM NEGATİF ÇOMAKLAR
# ═══════════════════════════════════════════════════════

Q("Vibrio cholerae'nın en önemli virülans faktörü aşağıdakilerden hangisidir?",
  ["LPS","Kolera toksini","Pili","Kapsül","İnvazin"],
  "B", "V. cholerae kolera toksini (CT) üretir. A alt ünitesi adenilat siklazı aktive ederek cAMP arttırır → sulu ishal.",
  "Vibrio"),

Q("V. parahaemolyticus ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Tatlı suda yaşar","Deniz ürünleri ile bulaşır","Kolera toksini üretir","Halofil değildir","Laktoz pozitiftir"],
  "B", "V. parahaemolyticus halofil (tuz seven) olup deniz ürünleri (özellikle çiğ balık) ile bulaşır ve ishal yapar. Kanagawa fenomeni pozitiftir.",
  "Vibrio"),

Q("Campylobacter jejuni kültürü için uygun koşullar aşağıdakilerden hangisidir?",
  ["37°C, aerobik ortam","42°C, mikroaerofil ortam","25°C, anaerobik ortam","56°C, aerobik ortam","4°C, anaerobik ortam"],
  "B", "C. jejuni 42°C'de, mikroaerofil ortamda (%5 O2, %10 CO2) ürer. Bakteri filtresi ile tanı konabilir.",
  "Campylobacter"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 14: GRAM NEGATİF LAB (Lab3)
# ═══════════════════════════════════════════════════════

Q("Gram negatif bakterilerin tanısında kullanılan biyokimyasal testlerden İMVİC aşağıdakilerden hangisini ifade eder?",
  ["İndol, Metil kırmızısı, Voges-Proskauer, Sitrat","İndol, Metil mavisi, VP, Sitrat","İzonitril, Metil kırmızısı, VP, Katalaz","İndol, Makrolid, VP, Siprofloksasin","İndol, Metil kırmızısı, Vankomisin, Sitrat"],
  "A", "İMVİC: İndol, Metil kırmızısı (MR), Voges-Proskauer (VP), Sitrat kullanım testlerinin kısaltmasıdır.",
  "Lab Yöntemleri"),

Q("API 20E sistemi aşağıdakilerden hangisinin identifikasyonunda kullanılır?",
  ["Gram pozitif koklar","Mantarlar","Enterobacteriaceae ve gram negatif çomaklar","Mikobakteriler","Anaerob bakteriler"],
  "C", "API 20E sistemi Enterobacteriaceae ve diğer gram negatif çomakların biyokimyasal identifikasyonunda kullanılan standardize bir sistemdir.",
  "Lab Yöntemleri"),

# ═══════════════════════════════════════════════════════
# BÖLÜM 15: PANKREAS VE DALAK ANATOMİSİ
# ═══════════════════════════════════════════════════════

Q("Pankreas başının kanlanmasını sağlayan arterler aşağıdakilerden hangisinde doğru verilmiştir?",
  ["A. gastrica sinistra ve dextra","A. pancreaticoduodenalis superior ve inferior","A. lienalis","A. mesenterica inferior","A. hepatica communis ve A. renalis"],
  "B", "Pankreas başı A. pancreaticoduodenalis superior (truncus coeliacus'tan) ve A. pancreaticoduodenalis inferior (A. mesenterica superior'dan) ile kanlanır.",
  "Pankreas Anatomisi"),

Q("Pankreas gövde ve kuyruğunun kanlanmasını sağlayan arter aşağıdakilerden hangisidir?",
  ["A. mesenterica superior","A. pancreaticoduodenalis","A. lienalis (splenica)","A. hepatica propria","A. gastroduodenalis"],
  "C", "Pankreas gövde ve kuyruğu A. lienalis (splenica) dalları ile kanlanır. A. lienalis truncus coeliacus'un dalıdır.",
  "Pankreas Anatomisi"),

Q("Dalağın vasküler pedikülünde yer alan yapılar aşağıdakilerden hangisinde doğru verilmiştir?",
  ["A. ve V. lienalis, pankreas kuyruğu","A. hepatica, V. porta","A. ve V. mesenterica superior","A. renalis, V. renalis","A. gastrica sinistra, V. coronaria"],
  "A", "Dalağın hilumunda A. ve V. lienalis ile pankreas kuyruğu yer alır. Splenektomide pankreas kuyruğu yaralanması riski vardır.",
  "Dalak Anatomisi"),

Q("Dalağın peritoneal bağları ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Lig. gastrolienale dalağı mideye bağlar","Lig. splenorenal dalağı böbreğe bağlar","Lig. phrenicocolicum dalağı kolona bağlar","Lig. splenorenal içinde A. ve V. lienalis geçer","Dalak tamamen retroperitonealdir"],
  "E", "Dalak intraperitoneal bir organdır, retroperitoneal DEĞİL. Peritoneal bağları: gastrolienale, splenorenal, phrenicocolicum.",
  "Dalak Anatomisi"),

Q("Pankreas ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Tamamen intraperitoneal organdır","Baş kısmı hariç retroperitonealdir","Sadece endokrin fonksiyonu vardır","Ductus pancreaticus minor yoktur","L3-L4 seviyesindedir"],
  "B", "Pankreas retroperitoneal bir organdır (baş kısmı hariç, sekonder retroperitoneal). Hem ekzokrin hem endokrin fonksiyonu vardır. L1-L2 seviyesinde.",
  "Pankreas Anatomisi"),

Q("Ductus pancreaticus major (Wirsung kanalı) aşağıdaki yapılardan hangisine açılır?",
  ["Papilla duodeni minor","Papilla duodeni major (Vater papillası)","Pylorus","Jejunum","İleum"],
  "B", "Wirsung kanalı ductus choledochus ile birleşerek ampulla Vateri'yi oluşturur ve papilla duodeni major'a (Vater papillası) açılır.",
  "Pankreas Anatomisi"),

# ═══════════════════════════════════════════════════════
# EKSTRA: BESİYERLERİ GENEL ÖZET
# ═══════════════════════════════════════════════════════

Q("Aşağıdaki bakteri-besiyeri eşleştirmelerinden hangisi yanlıştır?",
  ["Legionella → BCYE agar","B. pertussis → Bordet-Gengou agar","N. gonorrhoeae → Thayer-Martin agar","C. diphtheriae → Löffler besiyeri","Salmonella → Löwenstein-Jensen besiyeri"],
  "E", "Löwenstein-Jensen besiyeri Mycobacterium tuberculosis içindir. Salmonella için SS agar, XLD agar veya Hektoen enteric agar kullanılır.",
  "Besiyerleri"),

Q("Aşağıdaki bakteri-hastalık eşleştirmelerinden hangisi yanlıştır?",
  ["C. tetani → Tetanoz","C. botulinum → Botulizm","C. perfringens → Gazlı gangren","C. difficile → Psödomembranöz kolit","C. tetani → Gazlı gangren"],
  "E", "C. tetani tetanoz etkenidir, gazlı gangren değil. Gazlı gangren C. perfringens'in neden olduğu hastalıktır.",
  "Clostridium"),

Q("Aşağıdaki serolojik test-hastalık eşleştirmelerinden hangisi doğrudur?",
  ["Widal testi → Bruselloz","Wright deneyi → Tifo","Widal testi → Tifo","ASO → Tüberküloz","Paul-Bunnell → Sifiliz"],
  "C", "Widal (Gruber-Widal) testi Salmonella (tifo) tanısında, Wright deneyi Brucella (bruselloz) tanısında kullanılır.",
  "Serolojik Testler"),

Q("Aşağıdaki bakteri-virülans faktörü eşleştirmelerinden hangisi yanlıştır?",
  ["E. coli K1 → Yenidoğan menenjiti","P. aeruginosa alginat → Biyofilm","EHEC verositotoksin → HÜS","S. typhi Vi antijeni → Fagositozdan korunma","N. gonorrhoeae kapsül → Antifagositik etki"],
  "E", "N. gonorrhoeae kapsülsüzdür. Pili proteinlerindeki antijenik varyasyon ile bağışıklık sisteminden kaçar.",
  "Virülans Faktörleri"),

Q("Aşağıdaki antibiyotik direnç mekanizmalarından hangisi doğrudur?",
  ["MRSA → PBP2a değişikliği (mecA geni)","ESBL → Porin kaybı","VRE → Beta-laktamaz üretimi","KPC → Efluks pompası","AmpC → Van geni"],
  "A", "MRSA mecA geni ile PBP2a üretir → tüm beta-laktamlara dirençlidir. ESBL beta-laktamaz üretimi, VRE van geni ile direnç gösterir.",
  "Antibiyotik Direnç"),

# ═══════════════════════════════════════════════════════
# BONUS: FAKÜLTATIF ANAEROB GRAM NEGATİF BASİLLER
# ═══════════════════════════════════════════════════════

Q("Enterobacter ile Klebsiella arasındaki en önemli fark aşağıdakilerden hangisidir?",
  ["Enterobacter hareketli, Klebsiella hareketsiz","İkisi de hareketlidir","İkisi de hareketsizdir","Enterobacter laktoz(-), Klebsiella laktoz(+)","Enterobacter kapsülsüz, Klebsiella kapsüllü olmadığı için"],
  "A", "Enterobacter hareketli, Klebsiella hareketsiz. İkisi de laktoz(+), İMVİC: - - + + şeklindedir.",
  "Enterobacteriaceae"),

Q("Citrobacter ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Laktoz negatiftir","Geç laktoz fermantasyonu gösterir","H2S negatiftir","Üreaz negatiftir","Sitrat negatiftir"],
  "B", "Citrobacter geç laktoz fermantasyonu gösterir (24 saat sonra). H2S pozitiftir. Adını sitrat kullanımından alır.",
  "Enterobacteriaceae"),

Q("Morganella morganii ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Üreaz negatiftir","Üreaz pozitiftir","Laktoz pozitiftir","H2S pozitiftir","Hareketsizdir"],
  "B", "Morganella üreaz pozitiftir (Proteus gibi). Üriner sistem infeksiyonlarına neden olabilir.",
  "Enterobacteriaceae"),

Q("Edwardsiella tarda ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["H2S negatiftir","Laktoz pozitiftir","H2S pozitiftir","Üreaz pozitiftir","Oksidaz pozitiftir"],
  "C", "Edwardsiella tarda H2S pozitif, laktoz negatif bir Enterobacteriaceae üyesidir. Gastroenterit ve yara infeksiyonlarına neden olur.",
  "Enterobacteriaceae"),

# ═══════════════════════════════════════════════════════
# TOKSİN VE MEKANİZMALAR
# ═══════════════════════════════════════════════════════

Q("Shiga toksini ve Shiga-like toksin ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Sadece Shigella üretir","Sadece E. coli üretir","Shiga: S. dysenteriae, Shiga-like: EHEC üretir","Adenilat siklazı aktive eder","cAMP arttırır"],
  "C", "Shiga toksinini S. dysenteriae tip 1, Shiga-like (vero) toksini EHEC (O157:H7) üretir. 60S ribozomal alt üniteyi inhibe ederek protein sentezini durdurur.",
  "Toksinler"),

Q("Kolera toksini hangi enzimi aktive eder?",
  ["Fosfolipaz C","Adenilat siklaz","Guanilat siklaz","Protein kinaz C","ADP-riboziltransferaz"],
  "B", "Kolera toksini Gs proteini ADP-ribozile ederek adenilat siklazı sürekli aktive eder → cAMP artar → sulu ishal.",
  "Toksinler"),

Q("Botulinum toksininin etki mekanizması aşağıdakilerden hangisidir?",
  ["Protein sentezini inhibe eder","Asetilkolin salınımını bloke eder","Adenilat siklazı aktive eder","Hücre membranında por oluşturur","DNA sentezini inhibe eder"],
  "B", "Botulinum toksini nöromüsküler kavşakta asetilkolin salınımını bloke eder → flask (gevşek) paralizi yapar. En güçlü biyolojik toksindir.",
  "Toksinler"),

Q("Tetanospazmin'in etki mekanizması aşağıdakilerden hangisidir?",
  ["Motor nöronları inhibe eder","İnhibitör nöronları (Renshaw hücreleri) bloke eder","Asetilkolin salınımını bloke eder","Protein sentezini durdurur","cAMP arttırır"],
  "B", "Tetanospazmin inhibitör nöronları (Renshaw hücreleri) bloke eder → kas gevşemesi engellendiği için spastik paralizi gelişir.",
  "Toksinler"),

Q("Ekzotoksin A üreten ve protein sentezini inhibe eden bakteri aşağıdakilerden hangisidir?",
  ["C. diphtheriae","P. aeruginosa","S. aureus","C. perfringens","V. cholerae"],
  "B", "P. aeruginosa ekzotoksin A üretir. EF-2'yi ADP-ribozile ederek protein sentezini inhibe eder (difteri toksini ile aynı mekanizma).",
  "Toksinler"),

Q("Alfa toksin (lesitinaz/fosfolipaz C) üreten bakteri aşağıdakilerden hangisidir?",
  ["C. tetani","C. botulinum","C. perfringens","C. difficile","C. septicum"],
  "C", "C. perfringens alfa toksin (lesitinaz/fosfolipaz C) üretir. Hücre membranındaki fosfolipidleri parçalayarak doku hasarı yapar.",
  "Toksinler"),

# ═══════════════════════════════════════════════════════
# GENEL KARMA SORULAR
# ═══════════════════════════════════════════════════════

Q("MacConkey agarda pembe koloni oluşturan bakteri aşağıdakilerden hangisidir?",
  ["Salmonella","Shigella","E. coli","Proteus","Yersinia"],
  "C", "E. coli laktoz(+) olduğu için MacConkey agarda pembe (asit) koloni oluşturur. Laktoz(-) bakteriler renksiz koloni verir.",
  "Besiyerleri"),

Q("TCBS (Thiosulfate Citrate Bile Salts Sucrose) agar aşağıdaki bakterilerden hangisinin izolasyonunda kullanılır?",
  ["Salmonella","Shigella","Vibrio","E. coli","Campylobacter"],
  "C", "TCBS agar Vibrio izolasyonunda kullanılan selektif besiyeridir. V. cholerae sarı koloni (sukroz+), V. parahaemolyticus yeşil koloni (sukroz-) oluşturur.",
  "Besiyerleri"),

Q("Skirrow besiyeri aşağıdaki bakterilerden hangisinin izolasyonunda kullanılır?",
  ["Legionella","Campylobacter","Brucella","Francisella","Bordetella"],
  "B", "Skirrow besiyeri Campylobacter izolasyonunda kullanılır. 42°C'de, mikroaerofil ortamda inkübe edilir.",
  "Besiyerleri"),

Q("SS (Salmonella-Shigella) agar ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Non-selektif besiyeridir","Salmonella ve Shigella izolasyonunda selektif besiyeridir","Gram pozitif bakteriler ürer","Sadece anaerop bakteriler ürer","Mantarlar için kullanılır"],
  "B", "SS agar Salmonella ve Shigella izolasyonunda kullanılan selektif ve diferansiyel besiyeridir. Safra tuzları gram pozitif bakterileri inhibe eder.",
  "Besiyerleri"),

Q("Aşağıdakilerden hangisi zoonotik bir hastalık DEĞİLDİR?",
  ["Tularemi","Bruselloz","Leptospiroz","Tifo","Lyme hastalığı"],
  "D", "Tifo (S. typhi) sadece insanda hastalık yapar, zoonoz DEĞİLDİR. Tularemi, bruselloz, leptospiroz ve Lyme hastalığı zoonotik hastalıklardır.",
  "Zoonotik Hastalıklar"),

Q("Aşağıdaki hastalıklardan hangisinin bildirimi zorunludur?",
  ["Üst solunum yolu infeksiyonu","Otitis media","Lejyoner hastalığı","Akut bronşit","Farenjit"],
  "C", "Lejyoner hastalığı bildirimi zorunlu hastalıklardandır. Kolera, veba, tularemi, bruselloz, şarbon, tifo da bildirimi zorunlu hastalıklardır.",
  "Bildirimi Zorunlu"),

Q("Piyosiyanin pigmenti üreten bakteri aşağıdakilerden hangisidir?",
  ["Serratia marcescens","Pseudomonas aeruginosa","Staphylococcus aureus","Chromobacterium violaceum","Mycobacterium tuberculosis"],
  "B", "P. aeruginosa piyosiyanin (mavi-yeşil), piyoverdin (sarı-yeşil) ve piyorubin (kırmızı-kahverengi) pigmentleri üretir.",
  "Pigmentler"),

Q("Kırmızı pigment üreten bakteri aşağıdakilerden hangisidir?",
  ["E. coli","Klebsiella","Serratia marcescens","Proteus","Salmonella"],
  "C", "Serratia marcescens prodigiosin adlı kırmızı pigment üretir. Hastane infeksiyonlarının ve dezenfektan direncinin önemli etkenidir.",
  "Pigmentler"),

Q("Karamel renginde pigment yapan bakteri aşağıdakilerden hangisidir?",
  ["Pseudomonas aeruginosa","Serratia marcescens","Moraxella catarrhalis","Staphylococcus aureus","Chromobacterium violaceum"],
  "C", "Moraxella karamel renginde pigment yapar. Asakkarolitik, hemolitik özelliği değişkendir, butirat esteraz pozitiftir.",
  "Pigmentler"),

Q("Weil hastalığı aşağıdaki etkenlerden hangisinin neden olduğu ciddi klinik tablodur?",
  ["Borrelia burgdorferi","Leptospira interrogans","Treponema pallidum","Brucella melitensis","Rickettsia prowazekii"],
  "B", "Weil hastalığı Leptospira interrogans'ın neden olduğu ciddi klinik tablodur: hepatit + nefrit + menenjit triadı. Mortalitesi yüksektir.",
  "Leptospira"),

Q("Eritema migrans (boğa gözü döküntüsü) aşağıdaki hastalıklardan hangisinin tipik bulgusudur?",
  ["Sifiliz","Lyme hastalığı","Bruselloz","Q ateşi","Tifüs"],
  "B", "Eritema migrans Lyme hastalığının (B. burgdorferi) evre 1 bulgusudur. Kene ısırığı yerinde genişleyen halka şeklinde döküntüdür.",
  "Borrelia"),

Q("Q ateşi etkeni ve özelliği ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Coxiella burnetii, artropod vektörü zorunludur","Coxiella burnetii, aerosol yolu ile bulaşır","Rickettsia prowazekii etkenidir","Vücut biti ile bulaşır","Döküntü karakteristiktir"],
  "B", "Q ateşi Coxiella burnetii'nin neden olduğu hastalıktır. Aerosol yolu ile bulaşır (artropod vektörü zorunlu değil). Döküntü tipik değildir.",
  "Rickettsia"),

Q("Rocky Mountain Spotted Fever (RMSF) etkeni aşağıdakilerden hangisidir?",
  ["R. prowazekii","R. typhi","R. rickettsii","Orientia tsutsugamushi","Ehrlichia chaffeensis"],
  "C", "R. rickettsii RMSF etkenidir. Kene ile bulaşır. Santripetal (el ve ayaklardan gövdeye) yayılan döküntü karakteristiktir.",
  "Rickettsia"),

Q("Nocardia tedavisinde kullanılan antibiyotik aşağıdakilerden hangisidir?",
  ["Penisilin G","Metronidazol","TMP-SXT","Vankomisin","Klindamisin"],
  "C", "Nocardia tedavisinde TMP-SXT (trimetoprim-sülfametoksazol) uzun süreli kullanılır. İmmün yetmezli hastalarda akciğer infeksiyonu yapar.",
  "Nocardia"),

Q("Chlamydia trachomatis L1-L3 serotiplerinin neden olduğu hastalık aşağıdakilerden hangisidir?",
  ["Trahom","Üretrit","Lenfogranüloma venereum","Neonatal konjunktivit","Pnömoni"],
  "C", "C. trachomatis L1-L3 serotipi lenfogranüloma venereum (LGV) etkenidir. Cinsel yolla bulaşır, inguinal lenfadenopati yapar.",
  "Chlamydia"),

Q("Mycoplasma pneumoniae'nin neden olduğu pnömoninin özelliği aşağıdakilerden hangisidir?",
  ["Lober pnömoni","Atipik (walking) pnömoni","Kavitasyon tipiktir","Plevral efüzyon sık","Hemorajik pnömoni"],
  "B", "M. pneumoniae atipik (walking) pnömoni etkenidir. Hafif seyirli, genç erişkinlerde sık görülür. Hücre duvarı yoktur.",
  "Mycoplasma"),

# ═══════════════════════════════════════════════════════
# EK SORULAR — 170+ yeni soru (toplam 300+)
# ═══════════════════════════════════════════════════════

# --- Enterobacteriaceae genel (İMVİC, TSİ, laktoz, H2S) ---
Q("İMVİC testi sırası ile aşağıdaki testlerden hangilerini içerir?",
  ["İndol, Metil kırmızısı, VP, Sitrat","İndol, Metil mavisi, VP, Sitrat","İndol, Metil kırmızısı, Voges, Koagülaz","İndol, Metil kırmızısı, VP, Katalaz","İndol, Mukozite, VP, Sitrat"],
  "A", "İMVİC: İndol, Metil red (kırmızısı), Voges-Proskauer, Sitrat kullanımı testlerini kapsar. E. coli ++-- , Enterobacter --++ paterni gösterir.",
  "Enterobacteriaceae"),

Q("E. coli'nin İMVİC paterni aşağıdakilerden hangisidir?",
  ["+ + - -","- - + +","+ - + -","- + - +","+ + + +"],
  "A", "E. coli İMVİC paterni ++-- (İndol+, MR+, VP-, Sitrat-). Enterobacter/Klebsiella --++ paterni gösterir.",
  "Enterobacteriaceae"),

Q("TSİ (Triple Sugar Iron) besiyerinde hem yüzey hem dip sarı olan bakteri aşağıdakilerden hangisidir?",
  ["Salmonella typhi","Shigella dysenteriae","E. coli","Pseudomonas aeruginosa","Proteus mirabilis"],
  "C", "E. coli laktoz, glukoz ve sükrozu fermente eder → TSİ'de A/A (asit/asit). Salmonella ve Shigella laktoz(-) olduğundan K/A verir.",
  "Enterobacteriaceae"),

Q("TSİ besiyerinde K/A, H2S(+), gaz(+) paterni gösteren bakteri aşağıdakilerden hangisidir?",
  ["E. coli","Shigella flexneri","Salmonella typhimurium","Yersinia enterocolitica","Vibrio cholerae"],
  "C", "Salmonella typhimurium TSİ'de alkalin/asit (K/A), H2S(+), gaz(+) verir. S. typhi H2S az pozitif, gaz(-) gösterir.",
  "Enterobacteriaceae"),

Q("Aşağıdakilerden hangisi Enterobacteriaceae ailesinin serolojik sınıflandırmasında kullanılmaz?",
  ["O antijeni","H antijeni","K (kapsül) antijeni","Vi antijeni","M proteini"],
  "E", "M proteini Streptococcus pyogenes'in virülans faktörüdür. Enterobacteriaceae O (somatik), H (flagellar), K/Vi (kapsül) antijenleri ile sınıflandırılır.",
  "Enterobacteriaceae"),

Q("Aşağıdakilerden hangisi geç laktoz fermente eden bir bakteridir?",
  ["E. coli","Klebsiella","Citrobacter","Pseudomonas","Proteus"],
  "C", "Citrobacter geç laktoz fermente eden bir bakteridir. E. coli ve Klebsiella erken laktoz(+), Pseudomonas ve Proteus laktoz(-)dir.",
  "Enterobacteriaceae"),

Q("Enterobacteriaceae ailesinde en sık hastane infeksiyonu etkeni aşağıdakilerden hangisidir?",
  ["Salmonella","Shigella","E. coli","Yersinia","Citrobacter"],
  "C", "E. coli en sık üriner sistem infeksiyonu ve neonatal menenjit etkenidir. Hastane ve toplum kökenli infeksiyonlarda en sık Enterobacteriaceae üyesidir.",
  "Enterobacteriaceae"),

Q("Hektoen enterik agar hangi bakterilerin izolasyonunda kullanılır?",
  ["Staphylococcus aureus","Salmonella ve Shigella","Neisseria gonorrhoeae","Mycobacterium tuberculosis","Vibrio cholerae"],
  "B", "Hektoen enterik agar selektif-diferansiyel besiyeridir. Salmonella (yeşil-mavi koloni, H2S+) ve Shigella (yeşil koloni) izolasyonunda kullanılır.",
  "Enterobacteriaceae"),

# --- E. coli tipleri ---
Q("ETEC (Enterotoksijenik E. coli) ishaline neden olan toksinler aşağıdakilerden hangisidir?",
  ["Shiga toksin","LT ve ST (ısıya dayanıklı ve dayanıksız)","Verotoksin","Alfa toksin","Sitotoksin"],
  "B", "ETEC ısıya dayanıksız LT (cAMP↑, kolera benzeri) ve ısıya dayanıklı ST (cGMP↑) toksinleri üretir. Turist ishaline neden olur.",
  "E. coli"),

Q("EPEC (Enteropatojenik E. coli) ishalinin temel mekanizması aşağıdakilerden hangisidir?",
  ["Toksin üretimi","Attaching-effacing lezyon","Mukoza invazyonu","İntrasellüler çoğalma","Süperantijen salınımı"],
  "B", "EPEC mikrovilli tahribatı yaparak attaching-effacing (A/E) lezyon oluşturur. Bebek ishalinin önemli nedenidir. Toksin üretmez.",
  "E. coli"),

Q("EIEC'nin (Enteroinvaziv E. coli) patogenez mekanizması aşağıdaki bakterilerden hangisine benzer?",
  ["Vibrio cholerae","Salmonella typhi","Shigella","Campylobacter jejuni","Yersinia enterocolitica"],
  "C", "EIEC Shigella benzeri mukoza invazyonu yapar. Kanlı-mukuslu dizanteri tablosu oluşturur. Sereny testi pozitiftir (keratokonjunktivit).",
  "E. coli"),

Q("EAEC (Enteroagregatif E. coli) ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Kanlı ishal yapar","Turist ishalinin en sık nedenidir","Persistan (kronik) ishal yapar","HÜS'e neden olur","Neonatal menenjit yapar"],
  "C", "EAEC tuğla duvarı (stacked brick) paterni ile mukozaya yapışır. Özellikle çocuklarda persistan (>14 gün) ishale neden olur.",
  "E. coli"),

Q("O157:H7 serotipli E. coli (EHEC) infeksiyonunun en ciddi komplikasyonu aşağıdakilerden hangisidir?",
  ["Bakteriyemi","Hemolitik üremik sendrom (HÜS)","Guillain-Barré sendromu","Reaktif artrit","Tifo"],
  "B", "EHEC O157:H7 Shiga-like toksin (verotoksin) üretir. HÜS (trombositopeni + mikroanjiopatik hemolitik anemi + akut böbrek yetmezliği) en ciddi komplikasyondur.",
  "E. coli"),

Q("ExPEC (Ekstraintestinal Patojen E. coli) ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Üriner sistem infeksiyonu yapar","Neonatal menenjit yapabilir","K1 kapsüler antijeni taşır","İshal en sık klinik tablodur","P fimbriası üriner yapışmada önemlidir"],
  "D", "ExPEC primer olarak ekstraintestinal infeksiyon yapar (ÜSİ, menenjit, sepsis). İshal yapan patojenler farklıdır (ETEC, EHEC, EPEC vb.).",
  "E. coli"),

# --- Salmonella ---
Q("Salmonella typhi'nin diğer Salmonella türlerinden farkı aşağıdakilerden hangisidir?",
  ["Laktoz fermente eder","Vi kapsül antijeni taşır","H2S üretmez","Hareketlidir","Oksidaz pozitiftir"],
  "B", "S. typhi Vi (virülans) kapsül antijeni taşır. Bu antijen bakteriyi fagositozdan korur. Diğer Salmonella türlerinin çoğunda Vi antijeni yoktur.",
  "Salmonella"),

Q("Widal testinde aşağıdaki antikorlardan hangisinin yüksek titrede bulunması aktif tifo infeksiyonunu destekler?",
  ["Anti-O","Anti-H","Anti-Vi","Anti-K","Anti-M"],
  "A", "Anti-O (IgM) aktif infeksiyonu, Anti-H (IgG) geçirilmiş infeksiyon/aşılanmayı gösterir. Anti-Vi taşıyıcılık belirteci olarak kullanılır.",
  "Salmonella"),

Q("Salmonella'nın sürekli taşıyıcılığında (kronik portör) bakterinin yerleşim yeri aşağıdakilerden hangisidir?",
  ["Dalak","Böbrek","Safra kesesi","Apendiks","Kemik iliği"],
  "C", "Kronik Salmonella portörlüğünde bakteri safra kesesinde yerleşir. Safra taşı varlığı taşıyıcılığı kolaylaştırır. Tedavide kolesistektomi gerekebilir.",
  "Salmonella"),

Q("Nontifoid Salmonella infeksiyonlarında en sık klinik tablo aşağıdakilerden hangisidir?",
  ["Tifo","Gastroenterit","Osteomiyelit","Bakteriyemi","Menenjit"],
  "B", "Nontifoid Salmonella en sık akut gastroenterit yapar. Kuluçka süresi 6-48 saattir. Genellikle self-limited seyreder.",
  "Salmonella"),

Q("Orak hücreli anemi hastalarında Salmonella'nın en sık neden olduğu ekstraintestinal infeksiyon aşağıdakilerden hangisidir?",
  ["Menenjit","Pnömoni","Osteomiyelit","Endokardit","Peritonit"],
  "C", "Orak hücreli anemide Salmonella en sık osteomiyelit etkenidir (normal popülasyonda S. aureus). Fonksiyonel aspleni ve vasküler oklüzyon predispozan faktörlerdir.",
  "Salmonella"),

# --- Shigella ---
Q("Shigella türleri arasında en ağır dizanteri tablosu oluşturan tür aşağıdakilerden hangisidir?",
  ["S. sonnei","S. flexneri","S. boydii","S. dysenteriae","Hepsi eşit şiddette"],
  "D", "S. dysenteriae tip 1 Shiga toksini üretir ve en ağır dizanteri tablosu oluşturur. HÜS komplikasyonu bu türde en sıktır.",
  "Shigella"),

Q("Shigella ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["İnvaziv bir patojendir","Çok düşük infektif dozla hastalık yapar","H2S üretir","Sadece insanlarda hastalık yapar","Dışkı-ağız yolu ile bulaşır"],
  "C", "Shigella H2S ÜRETMEZ (TSİ'de H2S negatif). Çok düşük infektif doz (10-200 bakteri) yeterlidir. İnsandan insana direkt bulaş en önemli yoldur.",
  "Shigella"),

Q("Shigella'nın kolon mukozasına invazyonunu göstermek için kullanılan test aşağıdakilerden hangisidir?",
  ["Widal testi","Sereny testi","Wright testi","Mantoux testi","Schick testi"],
  "B", "Sereny testi: Bakteri kobay gözüne inokule edilir, keratokonjunktivit gelişirse invazyon kapasitesi gösterilmiş olur. EIEC'de de pozitiftir.",
  "Shigella"),

Q("Shigella flexneri infeksiyonunun geç dönem komplikasyonu aşağıdakilerden hangisidir?",
  ["HÜS","Reaktif artrit (Reiter sendromu)","Guillain-Barré","Romatizmal ateş","Glomerülonefrit"],
  "B", "S. flexneri HLA-B27 pozitif bireylerde reaktif artrit (Reiter sendromu: artrit + üretrit + konjunktivit) tetikleyebilir.",
  "Shigella"),

Q("Shigella'nın en sık izole edilen türü aşağıdakilerden hangisidir?",
  ["S. dysenteriae","S. flexneri","S. boydii","S. sonnei","Hepsi eşit"],
  "D", "Gelişmiş ülkelerde en sık S. sonnei, gelişmekte olan ülkelerde S. flexneri izole edilir. S. sonnei en hafif klinik tablo oluşturur.",
  "Shigella"),

# --- Klebsiella ---
Q("Klebsiella pneumoniae ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Kapsüllüdür","Friedlander pnömonisi yapar","Mukoid koloni oluşturur","Hareketlidir","ESBL üretebilir"],
  "D", "Klebsiella HAREKETSİZDİR (flagellası yoktur). Kalın kapsülü mukoid koloni oluşturur. Friedlander pnömonisi (kavitasyon, lober pnömoni) yapar.",
  "Klebsiella"),

Q("Klebsiella pneumoniae'nin neden olduğu pnömonide akciğer grafisinde tipik bulgu aşağıdakilerden hangisidir?",
  ["Bilateral buzlu cam","Lober konsolidasyon + düşen fissür bulgusu","Kavitasyon olmaz","Plevral kalınlaşma","Hiler lenfadenopati"],
  "B", "Friedlander pnömonisinde üst lobda lober konsolidasyon ve enfekte lobun genişlemesiyle fissürün aşağı itilmesi (bulging/düşen fissür) tipiktir.",
  "Klebsiella"),

Q("Klebsiella granulomatis'in neden olduğu hastalık aşağıdakilerden hangisidir?",
  ["Şankroid","Granuloma inguinale (Donovanoz)","Lenfogranüloma venereum","Sifiliz","Gonore"],
  "B", "K. granulomatis granuloma inguinale (Donovanoz) etkenidir. Genital bölgede ağrısız, kanamalı granülomatöz ülserler oluşturur. Donovan cisimcikleri görülür.",
  "Klebsiella"),

# --- Proteus ---
Q("Proteus mirabilis infeksiyonunun en karakteristik komplikasyonu aşağıdakilerden hangisidir?",
  ["Hemolitik üremik sendrom","Strüvit (amonyum magnezyum fosfat) taşı","Safra taşı","Böbrek kisti","Renal arter stenozu"],
  "B", "Proteus güçlü üreaz aktivitesi ile üreyi parçalar → NH3↑ → pH↑ → strüvit (staghorn/geyik boynuzu) taşları oluşur.",
  "Proteus"),

Q("Proteus'un katı besiyerinde gösterdiği karakteristik üreme paterni aşağıdakilerden hangisidir?",
  ["Mukoid koloni","Hemoliz","Swarming (yayılma)","Pigment üretimi","Uydu koloni"],
  "C", "Proteus flagellalı ve çok hareketli olduğundan katı besiyerinde swarming (yayılma/dalga şeklinde üreme) gösterir.",
  "Proteus"),

Q("Proteus mirabilis ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["İndol pozitiftir","Fenilalanin deaminaz negatiftir","Üreaz pozitiftir","Laktoz fermente eder","Oksidaz pozitiftir"],
  "C", "P. mirabilis üreaz(+), indol(-), fenilalanin deaminaz(+), laktoz(-), swarming(+). P. vulgaris ise indol(+)dur.",
  "Proteus"),

# --- Yersinia ---
Q("Yersinia enterocolitica'nın izolasyonunda kullanılan özel yöntem aşağıdakilerden hangisidir?",
  ["42°C'de kültür","Soğuk zenginleştirme (4°C)","BCYE agarda üretme","Anaerob kültür","Thayer-Martin besiyeri"],
  "B", "Y. enterocolitica soğukta üreyebilen (psikrofil) bir bakteridir. 4°C'de soğuk zenginleştirme ile kan bankası kontaminasyonlarında izole edilir.",
  "Yersinia"),

Q("Yersinia enterocolitica infeksiyonunun apandisiti taklit eden klinik tablosu aşağıdakilerden hangisidir?",
  ["Terminal ileit","Mezenterik lenfadenit","Kolesistit","Pankreatit","Divertikülit"],
  "B", "Y. enterocolitica mezenterik lenfadenit (sağ alt kadran ağrısı) yaparak akut apandisiti taklit eder. Pseudoapandisit tablosu oluşturur.",
  "Yersinia"),

Q("Yersinia pestis'in bulaşma yolu ve hastalık tablosu ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Dışkı-ağız yolu, gastroenterit","Pire ısırığı, bubonik veba","Kene ısırığı, döküntülü ateş","Sivrisinek, ensefalit","Su, kolera benzeri ishal"],
  "B", "Y. pestis kemirici piresi ile bulaşır. Bubonik veba (ağrılı inguinal lenfadenopati), pnömonik ve septisemik formları vardır.",
  "Yersinia"),

Q("Yersinia ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Soğukta üreyebilir","Bipolar boyanan kokobasildir","Laktoz fermente eder","Üreaz pozitiftir","Kan bankası kontaminasyonu yapabilir"],
  "C", "Yersinia laktoz fermente ETMEZ. Soğukta üreyebilir (psikrofil), bipolar boyanan kokobasil, üreaz(+) (Y. enterocolitica).",
  "Yersinia"),

# --- Vibrio ---
Q("Vibrio cholerae'nin ishal mekanizması aşağıdakilerden hangisidir?",
  ["Mukoza invazyonu","Adenilat siklaz aktivasyonu → cAMP↑","Sitotoksin ile hücre ölümü","Nötrofil kemotaksisi","Süperantijen etkisi"],
  "B", "Kolera toksini A-B yapısındadır. A alt ünitesi Gs proteinini ADP-ribozile eder → adenilat siklaz kalıcı aktif → cAMP↑ → masif sulu (pirinç suyu) ishal.",
  "Vibrio"),

Q("Vibrio cholerae izolasyonunda kullanılan selektif besiyeri aşağıdakilerden hangisidir?",
  ["MacConkey agar","TCBS agar","EMB agar","SS agar","BCYE agar"],
  "B", "TCBS (Tiyosülfat Sitrat Safra tuzu Sükroz) agar Vibrio izolasyonunda kullanılan selektif besiyeridir. V. cholerae sarı koloni oluşturur.",
  "Vibrio"),

Q("V. cholerae El Tor biyotipi ile klasik biyotip arasındaki fark ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["El Tor hemoliz yapmaz","El Tor daha hafif hastalık yapar ama taşıyıcılık fazladır","Klasik biyotip daha yaygındır","El Tor Voges-Proskauer negatiftir","Fark yoktur"],
  "B", "El Tor biyotipi: hemoliz(+), VP(+), polimiksin dirençli, tavuk eritrositi aglütine eder. Daha hafif hastalık ama daha yaygın ve uzun süreli taşıyıcılık.",
  "Vibrio"),

Q("Vibrio vulnificus infeksiyonu için en önemli risk faktörü aşağıdakilerden hangisidir?",
  ["Diyabet","Kronik karaciğer hastalığı (siroz)","Böbrek yetmezliği","HIV infeksiyonu","Malignite"],
  "B", "V. vulnificus sirozlu hastalarda çiğ deniz ürünü (özellikle istiridye) yenmesi sonrası ciddi septisemi ve nekrotizan fasit yapar. Mortalitesi çok yüksektir.",
  "Vibrio"),

# --- Campylobacter ---
Q("Campylobacter jejuni kültüründe gerekli özel koşul aşağıdakilerden hangisidir?",
  ["Anaerob ortam","Mikroaerofilik ortam (42°C)","Hiperkapnik ortam (10% CO2)","Aerob ortam (37°C)","Soğuk zenginleştirme (4°C)"],
  "B", "C. jejuni mikroaerofilik ortamda (5% O2, 10% CO2) ve 42°C'de ürer. Bu sıcaklık diğer enterik patojenleri inhibe ederek selektif etki gösterir.",
  "Campylobacter"),

Q("Campylobacter jejuni infeksiyonunun en önemli postinfeksiyöz komplikasyonu aşağıdakilerden hangisidir?",
  ["Hemolitik üremik sendrom","Reaktif artrit","Guillain-Barré sendromu","Romatizmal ateş","Glomerülonefrit"],
  "C", "C. jejuni infeksiyonu sonrası Guillain-Barré sendromu (asendan flask paralizi) gelişebilir. Gangliyozidlere karşı moleküler benzerlik (mimetizm) mekanizmasıyladır.",
  "Campylobacter"),

Q("Campylobacter jejuni'nin Gram boyama morfolojisi aşağıdakilerden hangisidir?",
  ["Gram pozitif kok","Gram negatif düz çomak","Gram negatif virgül/martı kanadı şekli","Gram pozitif spor yapan çomak","Gram negatif diplokok"],
  "C", "C. jejuni gram negatif, virgül (S veya martı kanadı) şeklinde, spiral/kıvrımlı çomaktır. Hareketli (tek polar flagella), oksidaz(+).",
  "Campylobacter"),

Q("Gelişmiş ülkelerde en sık bakteriyel gastroenterit etkeni aşağıdakilerden hangisidir?",
  ["Salmonella","Shigella","E. coli O157:H7","Campylobacter jejuni","Vibrio cholerae"],
  "D", "Gelişmiş ülkelerde C. jejuni en sık bakteriyel ishal etkenidir. Az pişmiş tavuk eti en önemli bulaş kaynağıdır.",
  "Campylobacter"),

# --- Helicobacter ---
Q("Helicobacter pylori infeksiyonunun tanısında invaziv olmayan yöntem aşağıdakilerden hangisidir?",
  ["CLO (hızlı üreaz) testi","Histopatoloji","Kültür","Üre nefes testi","Endoskopik biyopsi"],
  "D", "Üre nefes testi (13C/14C işaretli üre) invaziv olmayan tanı yöntemidir. CLO, histopatoloji ve kültür endoskopik biyopsi gerektirir.",
  "Helicobacter"),

Q("H. pylori'nin mide mukozasında kolonizasyonunu sağlayan en önemli virülans faktörü aşağıdakilerden hangisidir?",
  ["CagA proteini","VacA toksini","Üreaz","Lipopolisakkarit","Flagella"],
  "C", "Üreaz, üreyi NH3 ve CO2'ye parçalar → çevreyi nötralize eder → asidik mide ortamında hayatta kalmayı sağlar. CagA ve VacA ise hastalık şiddetini belirler.",
  "Helicobacter"),

Q("H. pylori eradikasyon tedavisinde standart üçlü rejim aşağıdakilerden hangisidir?",
  ["Amoksisilin + metronidazol + bizmut","PPI + amoksisilin + klaritromisin","PPI + metronidazol + vankomisin","H2 blokör + tetrasiklin + bizmut","PPI + siprofloksasin + amoksisilin"],
  "B", "Standart üçlü tedavi: PPI (proton pompa inhibitörü) + amoksisilin + klaritromisin, 14 gün. Dirençte bizmut dörtlü tedaviye geçilir.",
  "Helicobacter"),

Q("Helicobacter pylori ile ilişkili malignite aşağıdakilerden hangisidir?",
  ["Hepatoselüler karsinom","Mide MALT lenfoması","Kolon adenokarsinomu","Özofagus skuamöz hücreli karsinom","Pankreas kanseri"],
  "B", "H. pylori MALT (Mucosa-Associated Lymphoid Tissue) lenfoma ve mide adenokarsinomu riskini artırır. WHO Grup 1 karsinojendir.",
  "Helicobacter"),

# --- Neisseria ---
Q("Neisseria meningitidis'in en sık menenjite neden olan serogrubu aşağıdakilerden hangisidir?",
  ["A","B","C","W-135","Y"],
  "B", "N. meningitidis serogrup B gelişmiş ülkelerde en sık menenjit etkenidir. Kapsül polisakkariti sialik asit içerdiğinden aşı geliştirmek güçtür.",
  "Neisseria"),

Q("Neisseria gonorrhoeae için kullanılan selektif besiyeri aşağıdakilerden hangisidir?",
  ["MacConkey agar","TCBS agar","Thayer-Martin agar","Löwenstein-Jensen","BCYE agar"],
  "C", "Thayer-Martin modifiye agar: çikolata agar + VCN (vankomsin, kolistin, nistatin). Gonokok izolasyonu için selektif-zenginleştirilmiş besiyeridir.",
  "Neisseria"),

Q("Neisseria'nın tanısında Gram boyama ile görülen tipik morfoloji aşağıdakilerden hangisidir?",
  ["Gram pozitif koklar, üzüm salkımı","Gram negatif diplokoklar, böbrek/kahve çekirdeği","Gram pozitif diplokoklar, mum alevi","Gram negatif çomaklar","Gram pozitif zincir oluşturan koklar"],
  "B", "Neisseria gram negatif, böbrek/kahve çekirdeği şekilli diplokoklardır. İntrasellüler (PMN içinde) yerleşim gösterirler.",
  "Neisseria"),

Q("Kompleman eksikliği (C5-C9) olan hastalarda tekrarlayan infeksiyonlara en sık neden olan bakteri aşağıdakilerden hangisidir?",
  ["S. pneumoniae","S. aureus","N. meningitidis","E. coli","P. aeruginosa"],
  "C", "Terminal kompleman (C5-C9, MAC) eksikliğinde Neisseria (özellikle N. meningitidis) infeksiyonlarına yatkınlık artar. MAC kapsüllü gram negatiflerin lizisi için gereklidir.",
  "Neisseria"),

Q("Gonokok oftalmia neonatorum profilaksisinde kullanılan ajan aşağıdakilerden hangisidir?",
  ["Topikal eritromisin veya gümüş nitrat","Oral amoksisilin","IV seftriakson","Topikal gentamisin","Oral azitromisin"],
  "A", "Yenidoğan gözüne doğum sonrası eritromisin pomad veya %1 gümüş nitrat (Credé profilaksisi) uygulanır. Gonokok ve Chlamydia konjunktivitini önler.",
  "Neisseria"),

# --- Haemophilus ---
Q("Haemophilus influenzae üremesi için gerekli büyüme faktörleri aşağıdakilerden hangisidir?",
  ["Yalnızca X faktörü","Yalnızca V faktörü","X (hemin) ve V (NAD) faktörleri","Sistein ve demir","Kolesterol"],
  "C", "H. influenzae üremek için X faktörü (hemin) ve V faktörü (NAD) gerektirir. Çikolata agarda her ikisi de bulunur.",
  "Haemophilus"),

Q("Hib (H. influenzae tip b) aşısı hangi tür aşıdır?",
  ["Canlı attenüe","İnaktif tam hücre","Konjuge polisakkarit","Toksoid","Rekombinan protein"],
  "C", "Hib aşısı konjuge aşıdır: PRP (polyribosylribitol phosphate) kapsül polisakkariti taşıyıcı proteine konjuge edilmiştir. T-hücre bağımlı yanıt oluşturur.",
  "Haemophilus"),

Q("Tiplendirilemeyen (non-typeable) H. influenzae'nin en sık neden olduğu infeksiyon aşağıdakilerden hangisidir?",
  ["Menenjit","Epiglottit","Otitis media","Septik artrit","Selülit"],
  "C", "Kapsülsüz (non-typeable) H. influenzae mukozal infeksiyonlar yapar: otitis media, sinüzit, bronşit. Kapsüllü tip b ise invaziv hastalık (menenjit, epiglottit).",
  "Haemophilus"),

Q("H. influenzae tip b menenjitinde BOS'ta tipik bulgular aşağıdakilerden hangisidir?",
  ["Lenfosit artışı, protein normal, glukoz normal","Nötrofil artışı, protein yüksek, glukoz düşük","Hücre normal, protein yüksek, glukoz normal","Eozinofil artışı","BOS tamamen normal"],
  "B", "Bakteriyel menenjitte: BOS'ta nötrofil hakimiyeti, protein↑, glukoz↓ (<40 mg/dL veya BOS/kan glukozu <0.4). Gram boyamada gram negatif kokobasil görülür.",
  "Haemophilus"),

# --- Legionella ---
Q("Legionella pneumophila izolasyonunda kullanılan besiyeri aşağıdakilerden hangisidir?",
  ["Kanlı agar","Çikolata agar","BCYE (Buffered Charcoal Yeast Extract)","MacConkey agar","Löwenstein-Jensen"],
  "C", "BCYE besiyeri sistein ve demir ile zenginleştirilmiştir. Legionella rutin besiyerlerinde ÜREMEZ. Aktif kömür toksinleri absorbe eder.",
  "Legionella"),

Q("Legionella pnömonisinin hızlı tanısında kullanılan invaziv olmayan test aşağıdakilerden hangisidir?",
  ["Balgam kültürü","İdrar antijen testi","Seroloji","BOS analizi","Plevral sıvı kültürü"],
  "B", "İdrar Legionella antijen testi L. pneumophila serogrup 1 için duyarlı ve spesifiktir. Hızlı sonuç verir. Haftalarca pozitif kalabilir.",
  "Legionella"),

Q("Pontiac ateşi ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Ağır pnömoni yapar","Pnömoni yapmayan, self-limited ateşli hastalıktır","Sadece immün yetmezlerde görülür","Antibiyotik tedavisi gerektirir","Mortalitesi yüksektir"],
  "B", "Pontiac ateşi Legionella'nın hafif, pnömoni yapmayan, grip benzeri formudur. Self-limited seyreder, antibiyotik gerekmez. İnkübasyonu kısa (1-2 gün).",
  "Legionella"),

# --- Brucella ---
Q("Brucella melitensis'in en sık bulaş kaynağı aşağıdakilerden hangisidir?",
  ["Sığır","Koyun/keçi","Domuz","Köpek","At"],
  "B", "B. melitensis koyun/keçi, B. abortus sığır, B. suis domuz, B. canis köpekten bulaşır. B. melitensis en virülan tür olup en sık insanda hastalık yapar.",
  "Brucella"),

Q("Bruselloz tanısında kullanılan tarama testi aşağıdakilerden hangisidir?",
  ["Widal testi","Wright aglütinasyon testi","Rose Bengal testi","Gruber reaksiyonu","Paul-Bunnell testi"],
  "C", "Rose Bengal testi bruselloz için hızlı tarama testidir (lam aglütinasyon). Pozitif ise Wright (tüp aglütinasyon) testi ile titre belirlenir.",
  "Brucella"),

Q("Brusellozda en sık tutulan organ/sistem aşağıdakilerden hangisidir?",
  ["Merkezi sinir sistemi","Kas-iskelet sistemi","Solunum sistemi","Gastrointestinal sistem","Üriner sistem"],
  "B", "Brusellozda en sık tutulum kas-iskelet sistemidir (%40-80): sakroileit, spondilit, artrit. En sık komplikasyon sakroileittir.",
  "Brucella"),

Q("Brucella tedavisinde standart rejim aşağıdakilerden hangisidir?",
  ["Doksisiklin + streptomisin","Penisilin + metronidazol","Siprofloksasin + klindamisin","TMP-SXT tek başına","Vankomisin + gentamisin"],
  "A", "WHO önerisi: Doksisiklin (6 hafta) + streptomisin (2-3 hafta). Alternatif: Doksisiklin + rifampisin (6 hafta). Kombinasyon tedavisi şarttır.",
  "Brucella"),

# --- Bordetella ---
Q("Bordetella pertussis infeksiyonunun (boğmaca) paroksismal dönemindeki tipik bulgu aşağıdakilerden hangisidir?",
  ["Yüksek ateş","Croup öksürüğü","Nöbet şeklinde öksürük + inspiratuar whoop","Prodüktif balgam","Hemoptizi"],
  "C", "Paroksismal dönemde ardışık öksürük nöbetleri sonrasında derin inspirasyonla whoop sesi duyulur. Öksürük sonrası kusma olabilir.",
  "Bordetella"),

Q("Boğmacada (pertussis) laboratuvar bulgularından en karakteristik olan aşağıdakilerden hangisidir?",
  ["Eozinofili","Lenfositoz","Nötrofili","Trombositopeni","Pansitopeni"],
  "B", "Pertussis toksini lenfosit artışına neden olur (lenfositoz-promoting factor). Beyaz küre 15.000-100.000'e çıkabilir, lenfosit hakimiyetlidir.",
  "Bordetella"),

Q("Bordetella pertussis izolasyonunda kullanılan besiyeri aşağıdakilerden hangisidir?",
  ["BCYE agar","MacConkey agar","Bordet-Gengou agar","TCBS agar","SS agar"],
  "C", "Bordet-Gengou agar (patates-gliserol-kanlı agar) B. pertussis izolasyonunda kullanılır. İnkübasyonda 3-7 gün gerekir.",
  "Bordetella"),

# --- Pasteurella ---
Q("Kedi ısırığı sonrası gelişen hızlı ilerleyen selülit tablosunda en olası etken aşağıdakilerden hangisidir?",
  ["Staphylococcus aureus","Pasteurella multocida","Clostridium perfringens","Eikenella corrodens","Bartonella henselae"],
  "B", "P. multocida kedi/köpek ısırığında en sık etkendir. Çok hızlı gelişen (24 saat içinde) selülit karakteristiktir. Tedavi: Amoksisilin-klavulanat.",
  "Pasteurella"),

Q("Pasteurella multocida ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Gram negatif kokobasildir","Kedi ağız florasında bulunur","Oksidaz pozitiftir","Zorunlu aeroptur","Penisiline duyarlıdır"],
  "D", "P. multocida fakültatif anaeroptur (zorunlu aerop DEĞİL). Gram negatif kokobasil, oksidaz(+), penisiline duyarlıdır.",
  "Pasteurella"),

# --- Francisella ---
Q("Francisella tularensis'in en sık klinik formu aşağıdakilerden hangisidir?",
  ["Pnömonik","Ülseroglandüler","Oküloglandüler","Tifoidal","Orofaringeal"],
  "B", "Ülseroglandüler form en sıktır (%75-85). Giriş yerinde ülser + bölgesel lenfadenopati. Kene ısırığı veya hayvan teması ile bulaşır.",
  "Francisella"),

Q("Francisella tularensis ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Fakültatif intrasellülerdir","Francis agarda ürer","Çok düşük infektif dozu vardır","Rutin besiyerlerinde kolayca ürer","Biyoterörizm ajanıdır"],
  "D", "F. tularensis rutin besiyerlerinde ÜREMEZ. Sistein ile zenginleştirilmiş Francis besiyeri veya BCYE gerektirir. Laboratuvar infeksiyonu riski yüksektir.",
  "Francisella"),

# --- Chlamydia ek ---
Q("Chlamydia trachomatis serotip A-C'nin neden olduğu hastalık aşağıdakilerden hangisidir?",
  ["Neonatal pnömoni","Üretrit","Trahom","Lenfogranüloma venereum","Psittakoz"],
  "C", "Serotip A-C → trahom (körlüğün en sık infeksiyöz nedeni). D-K → üretrit, servisit, neonatal konjunktivit/pnömoni. L1-L3 → LGV.",
  "Chlamydia"),

Q("Chlamydia psittaci'nin bulaş kaynağı aşağıdakilerden hangisidir?",
  ["İnsandan insana","Kuşlardan (papağan, güvercin)","Kedilerden","Kenelerden","Sivrisineklerden"],
  "B", "C. psittaci kuşlardan (özellikle papağan, muhabbet kuşu) aerosol yolu ile bulaşır. Atipik pnömoni yapar. Pet shop çalışanlarında risk fazladır.",
  "Chlamydia"),

Q("Chlamydia hücre döngüsünde infeksiyöz form aşağıdakilerden hangisidir?",
  ["Retiküler cisimcik (RB)","Elementer cisimcik (EB)","İnklüzyon cisimciği","L-formu","Protoplast"],
  "B", "EB (Elementer cisimcik) infeksiyöz ama metabolik inaktif formdur. RB (Retiküler cisimcik) metabolik aktif ama infeksiyöz değildir.",
  "Chlamydia"),

Q("Chlamydia trachomatis infeksiyonunun tedavisinde ilk seçenek aşağıdakilerden hangisidir?",
  ["Penisilin","Azitromisin veya doksisiklin","Metronidazol","Siprofloksasin","Vankomisin"],
  "B", "Chlamydia tedavisinde azitromisin (tek doz 1g) veya doksisiklin (7 gün) ilk seçenektir. Hücre duvarı sentez inhibitörleri (beta-laktamlar) etkisizdir.",
  "Chlamydia"),

Q("Fitz-Hugh-Curtis sendromu aşağıdaki etkenlerden hangisi ile ilişkilidir?",
  ["E. coli","Chlamydia trachomatis / N. gonorrhoeae","Mycoplasma pneumoniae","Treponema pallidum","Gardnerella vaginalis"],
  "B", "Fitz-Hugh-Curtis: Pelvik inflamatuar hastalıkta (PID) perihepatit. C. trachomatis ve N. gonorrhoeae kaynaklı PID komplikasyonudur. Sağ üst kadran ağrısı yapar.",
  "Chlamydia"),

# --- Mycoplasma ek ---
Q("Mycoplasma pneumoniae infeksiyonunda pozitif olabilen serolojik test aşağıdakilerden hangisidir?",
  ["Widal testi","Soğuk aglütinin testi","Wright testi","ASO testi","Paul-Bunnell testi"],
  "B", "M. pneumoniae infeksiyonunda soğuk aglütininler (IgM, anti-I) pozitif olabilir. Eritrositleri 4°C'de aglütine eder. Otoimmün hemolitik anemiye neden olabilir.",
  "Mycoplasma"),

Q("Mycoplasma ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Hücre duvarı yoktur","Beta-laktam antibiyotikler etkisizdir","Kolesterol gerektirir","Gram boyama ile görülebilir","En küçük serbest yaşayan mikroorganizmadır"],
  "D", "Mycoplasma hücre duvarı olmadığı için Gram boyama ile BOYANMAZ. Kolesterol içeren özel besiyerinde (PPLO agar) ürer. Beta-laktamlar etkisizdir.",
  "Mycoplasma"),

Q("Ureaplasma urealyticum'un Mycoplasma'dan ayrılmasını sağlayan özellik aşağıdakilerden hangisidir?",
  ["Hücre duvarı varlığı","Üreaz aktivitesi","Oksidaz pozitifliği","Spor yapması","Laktoz fermentasyonu"],
  "B", "Ureaplasma üreaz(+) olup üreyi hidrolize eder. Bu özellik Mycoplasma'da yoktur. Her ikisinde de hücre duvarı yoktur.",
  "Mycoplasma"),

Q("Mycoplasma hominis ile en sık ilişkili klinik tablo aşağıdakilerden hangisidir?",
  ["Atipik pnömoni","Pelvik inflamatuar hastalık","Otitis media","Menenjit","Gastroenterit"],
  "B", "M. hominis üst genital yol infeksiyonları yapar: PID, postpartum/postabortum ateş, BV ile birliktelik. M. pneumoniae ise atipik pnömoni yapar.",
  "Mycoplasma"),

# --- Rickettsia ek ---
Q("Weil-Felix reaksiyonunda kullanılan Proteus suşları aşağıdakilerden hangisidir?",
  ["P. mirabilis","P. vulgaris OX-19, OX-2, OX-K","P. rettgeri","P. penneri","P. stuartii"],
  "B", "Weil-Felix: Rickettsia antijenlerinin Proteus vulgaris OX-19, OX-2, OX-K ile çapraz reaksiyon vermesi prensibine dayanır. Düşük duyarlılık/özgüllük.",
  "Rickettsia"),

Q("Epidemik tifüs etkeni ve vektörü aşağıdakilerden hangisidir?",
  ["R. rickettsii, kene","R. prowazekii, vücut biti","R. typhi, pire","R. akari, akar","Orientia, akar"],
  "B", "R. prowazekii epidemik (salgın) tifüs etkenidir. Pediculus humanus corporis (vücut biti) ile bulaşır. Kalabalık, hijyensiz ortamlarda salgın yapar.",
  "Rickettsia"),

Q("Rickettsia'ların temel hedef hücresi aşağıdakilerden hangisidir?",
  ["Makrofajlar","Nötrofiller","Vasküler endotel hücreleri","Hepatositler","Lenfositler"],
  "C", "Rickettsia vasküler endotel hücrelerine tropizm gösterir. Vaskülit → döküntü, ödem, organ hasarı yapar. RMSF'de periferik döküntü tipiktir.",
  "Rickettsia"),

Q("Scrub typhus (çalı tifüsü) etkeni ve vektörü aşağıdakilerden hangisidir?",
  ["R. prowazekii, bit","R. typhi, pire","Orientia tsutsugamushi, trombiculid akar (çiğer)","R. rickettsii, kene","Ehrlichia, kene"],
  "C", "Orientia tsutsugamushi scrub typhus etkenidir. Trombiculid akar larvaları (çiğer) ile bulaşır. Isırık yerinde eschar (siyah kabuk) tipiktir.",
  "Rickettsia"),

Q("Doksisiklin aşağıdaki Rickettsia hastalıklarından hangisinde birinci basamak tedavidir?",
  ["Yalnızca RMSF","Yalnızca epidemik tifüs","Yalnızca Q ateşi","Tüm Rickettsia infeksiyonlarında","Yalnızca endemik tifüs"],
  "D", "Doksisiklin TÜM Rickettsia infeksiyonlarında (RMSF, epidemik/endemik tifüs, Q ateşi, scrub typhus) birinci basamak tedavidir.",
  "Rickettsia"),

# --- Clostridium ek ---
Q("Clostridium difficile infeksiyonunun en önemli risk faktörü aşağıdakilerden hangisidir?",
  ["İmmün yetmezlik","Geniş spektrumlu antibiyotik kullanımı","Diyabet","Malignite","Böbrek yetmezliği"],
  "B", "C. difficile antibiyotik ilişkili ishal/psödomembranöz kolit etkenidir. Normal floranın baskılanması sonucu aşırı çoğalır. En sık: klindamisin, ampisilin, sefalosporinler.",
  "Clostridium"),

Q("C. difficile infeksiyonunun tanısında kullanılan test aşağıdakilerden hangisidir?",
  ["Kan kültürü","Dışkıda toksin A/B testi (EIA veya PCR)","İdrar kültürü","Widal testi","Seroloji"],
  "B", "C. difficile tanısı: dışkıda toksin A (enterotoksin) ve toksin B (sitotoksin) aranması. NAAT (PCR) en duyarlı yöntemdir.",
  "Clostridium"),

Q("Clostridium botulinum'un neden olduğu botulizmde etki mekanizması aşağıdakilerden hangisidir?",
  ["Asetilkolin reseptörlerinin blokajı","SNARE proteinlerinin yıkımı → Ach salınımının engellenmesi","Adenilat siklaz aktivasyonu","Protein sentezi inhibisyonu","Hücre membranında por oluşumu"],
  "B", "Botulinum toksini SNARE proteinlerini (SNAP-25, VAMP, syntaxin) proteolitik yıkıma uğratır → presinaptik Ach salınımı bloke → flask (gevşek) paralizi.",
  "Clostridium"),

Q("Gazlı gangren (miyonekroz) tedavisinde en önemli yaklaşım aşağıdakilerden hangisidir?",
  ["Yalnızca antibiyotik","Yalnızca hiperbarik oksijen","Cerrahi debridman + yüksek doz penisilin","Antitoksin","İmmünglobülin"],
  "C", "Gazlı gangren tedavisinde agresif cerrahi debridman + yüksek doz IV penisilin G esastır. Klindamisin eklenir (toksin üretimini baskılar). HBO adjuvan.",
  "Clostridium"),

Q("Tetanoz toksininin (tetanospazmin) etki mekanizması aşağıdakilerden hangisidir?",
  ["Presinaptik Ach salınım blokajı","İnhibitör nöronlardan GABA/glisin salınımının blokajı","Adenilat siklaz aktivasyonu","Na kanallarının blokajı","K kanallarının aktivasyonu"],
  "B", "Tetanospazmin retrograd aksonal transport ile spinal korda ulaşır. Renshaw hücrelerinden inhibitör nörotransmitter (GABA, glisin) salınımını bloke eder → spastik paralizi.",
  "Clostridium"),

Q("Yenidoğan tetanozu (tetanus neonatorum) profilaksisinde en etkili yöntem aşağıdakilerden hangisidir?",
  ["Yenidoğana antitoksin verilmesi","Anneye gebelikte tetanoz toksoid aşısı","Umbilikal kordun antiseptik bakımı","Yenidoğana antibiyotik profilaksisi","Hiçbiri etkili değildir"],
  "B", "Annede gebelikte (5. ve 6. aylarda) tetanoz toksoid aşısı → maternal IgG antikorlar transplasental geçiş → yenidoğanı korur.",
  "Clostridium"),

# --- Anaerop bakteriler ---
Q("Anaerop infeksiyonların en karakteristik klinik bulgusu aşağıdakilerden hangisidir?",
  ["Yüksek ateş","Kötü kokulu akıntı/apse","Lenfadenopati","Splenomegali","Eritema nodozum"],
  "B", "Anaerop infeksiyonlarda kötü koku (pütrid koku) karakteristiktir. Gaz oluşumu, nekrotik doku ve polimikrobiyal infeksiyon tipiktir.",
  "Anaeroplar"),

Q("Karın içi apsede en sık izole edilen anaerop bakteri aşağıdakilerden hangisidir?",
  ["Clostridium perfringens","Bacteroides fragilis","Prevotella melaninogenica","Fusobacterium nucleatum","Peptostreptococcus"],
  "B", "B. fragilis GİS'in en sık anaerop komensalidir ve karın içi apselerin en sık anaerop etkenidir. Kapsül polisakkkariti apse oluşumunu indükler.",
  "Anaeroplar"),

Q("Anaerop infeksiyonların tedavisinde en etkili antibiyotik aşağıdakilerden hangisidir?",
  ["Aminoglikozidler","Metronidazol","Makrolidler","Fluorokinolonlar","TMP-SXT"],
  "B", "Metronidazol anaerop bakterilere (özellikle B. fragilis, C. difficile) karşı en etkili ajandır. DNA'ya bağlanarak bakterisidal etki gösterir.",
  "Anaeroplar"),

Q("Lemierre sendromu (postanginal sepsis) etkeni aşağıdakilerden hangisidir?",
  ["Bacteroides fragilis","Fusobacterium necrophorum","Prevotella intermedia","Peptostreptococcus","Actinomyces israelii"],
  "B", "F. necrophorum tonsillofarenjit sonrası internal juguler ven tromboflebiti ve septik pulmoner emboli yapar (Lemierre sendromu).",
  "Anaeroplar"),

# --- Pankreas anatomisi ek ---
Q("Pankreasın ana kanalı (Wirsung kanalı) aşağıdaki yapılardan hangisine açılır?",
  ["Duodenum 1. kısım","Duodenum 2. kısım (majör papilla)","Duodenum 3. kısım","Jejunum","Mide"],
  "B", "Wirsung kanalı (ductus pancreaticus major) duodenum 2. kısmında majör papilla (Vater ampullası) düzeyinde koledok kanalı ile birleşerek açılır.",
  "Pankreas Anatomisi"),

Q("Annüler pankreas aşağıdaki pankreas embriyolojik anomalilerinden hangisidir?",
  ["Pankreasın yokluğu","Pankreas dokusunun duodenumu halka şeklinde sarması","Ektopik pankreas dokusu","Pankreas divisum","Pankreatik kist"],
  "B", "Annüler pankreasta ventral pankreas tomurcuğu duodenumu halka şeklinde sarar. Duodenal obstrüksiyona (kusma, safralı aspirat) neden olabilir.",
  "Pankreas Anatomisi"),

Q("Pankreasın aksesuar kanalı (Santorini kanalı) aşağıdaki yapılardan hangisine açılır?",
  ["Majör papilla","Minör papilla","Jejunum","Mide","Kolédok kanalı"],
  "B", "Santorini kanalı (ductus pancreaticus accessorius) duodenum 2. kısmında minör papillaya açılır. Pankreas divisumda bu kanal ana drenaj yolu olur.",
  "Pankreas Anatomisi"),

# --- Dalak ek ---
Q("Dalağın beyaz pulpasının temel fonksiyonu aşağıdakilerden hangisidir?",
  ["Eritrosit filtrasyonu","İmmün yanıt (T ve B lenfosit)","Trombosit depolama","Eritropoez","Safra üretimi"],
  "B", "Beyaz pulpa: Periarteriolar lenfoid kılıf (PALS, T hücre) + lenfoid foliküller (B hücre). Antijene spesifik immün yanıt buradan başlar.",
  "Dalak Anatomisi"),

Q("Splenektomi sonrası en sık hayatı tehdit eden infeksiyon etkeni aşağıdakilerden hangisidir?",
  ["E. coli","Staphylococcus aureus","Streptococcus pneumoniae","Pseudomonas aeruginosa","Mycobacterium tuberculosis"],
  "C", "Splenektomi sonrası kapsüllü bakterilere (S. pneumoniae, H. influenzae, N. meningitidis) yatkınlık artar. OPSI (Overwhelming Post-Splenectomy Infection) riski.",
  "Dalak Anatomisi"),

Q("Dalağın kırmızı pulpasının temel fonksiyonu aşağıdakilerden hangisidir?",
  ["Antikor üretimi","Yaşlı ve hasarlı eritrositlerin filtrasyonu","T hücre olgunlaşması","Kompleman sentezi","Sitokin üretimi"],
  "B", "Kırmızı pulpa sinüzoidlerden oluşur. Yaşlı/hasarlı eritrositleri, kapsülsüz bakterileri ve kan hücresi inklüzyonlarını filtreler (culling, pitting).",
  "Dalak Anatomisi"),

# --- Besiyerleri genel ek ---
Q("EMB (Eozin Metilen Blue) besiyerinde metalik yeşil parlaklık gösteren bakteri aşağıdakilerden hangisidir?",
  ["Klebsiella","E. coli","Proteus","Salmonella","Shigella"],
  "B", "E. coli EMB besiyerinde karakteristik metalik yeşil parlaklık (green sheen) gösterir. Güçlü laktoz fermentasyonunun göstergesidir.",
  "Besiyerleri"),

Q("Selenit F zenginleştirme besiyeri aşağıdaki bakterilerin izolasyonunda kullanılır?",
  ["Vibrio","Neisseria","Salmonella ve Shigella","Legionella","Mycobacterium"],
  "C", "Selenit F ve tetrationat buyyon Salmonella ve Shigella için zenginleştirme besiyerleridir. Normal florayı inhibe ederek patojenlerin üremesini kolaylaştırır.",
  "Besiyerleri"),

Q("XLD (Xylose Lysine Deoxycholate) besiyerinde Salmonella kolonileri aşağıdaki görünümlerden hangisini gösterir?",
  ["Pembe koloni","Sarı koloni","Kırmızı koloni + siyah merkez (H2S)","Yeşil koloni","Renksiz koloni"],
  "C", "Salmonella XLD'de kırmızı koloni + siyah merkez (H2S üretimi) gösterir. Shigella kırmızı (H2S-), laktoz(+) bakteriler sarı koloni oluşturur.",
  "Besiyerleri"),

Q("Löwenstein-Jensen besiyeri aşağıdaki bakterilerden hangisinin üretilmesinde kullanılır?",
  ["Legionella pneumophila","Mycobacterium tuberculosis","Brucella melitensis","Corynebacterium diphtheriae","Bordetella pertussis"],
  "B", "Löwenstein-Jensen (LJ) yumurta bazlı katı besiyeridir. M. tuberculosis izolasyonunda kullanılır. Malaşit yeşili ile kontaminasyonu önler. Üreme 3-8 haftada.",
  "Besiyerleri"),

Q("SS (Salmonella-Shigella) agar besiyerinin özelliği aşağıdakilerden hangisidir?",
  ["Zenginleştirilmiş besiyeridir","Yüksek selektif, gram pozitif ve laktoz(+) üreyen bakterileri inhibe eder","Anaerob bakteriler için kullanılır","Mantarlar için selektiftir","Virolojide kullanılır"],
  "B", "SS agar yüksek selektiftir. Safra tuzları gram pozitifleri, laktoz indikatörü laktoz(-) kolonileri ayırt ettirir. Salmonella ve Shigella izolasyonunda kullanılır.",
  "Besiyerleri"),

# --- Toksin mekanizmaları ---
Q("A-B tipi toksinlerin genel mekanizması aşağıdakilerden hangisidir?",
  ["A alt ünitesi hücreye bağlanır, B alt ünitesi enzim aktivitesi gösterir","B alt ünitesi hücreye bağlanır, A alt ünitesi enzim aktivitesi gösterir","Her iki alt ünite birlikte bağlanır","A ve B aynı polipeptiddir","Toksin membrana por açar"],
  "B", "A-B toksinlerde B (binding) hücre yüzey reseptörüne bağlanır, A (active) enzimatik aktivite gösterir. Kolera, difteri, botulin, tetanoz bu gruptandır.",
  "Toksinler"),

Q("Lipopolisakkarit (LPS/endotoksin) ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Gram negatif bakterilerin dış membranında bulunur","Lipid A toksik kısmıdır","Bakteri ölünce salınır","Isıya dayanıklıdır","Toksoid yapılabilir"],
  "E", "LPS/endotoksin toksoid haline GETİRİLEMEZ (protein olmadığı için formaldehit ile inaktive edilemez). Lipid A toksik aktiviteden sorumludur.",
  "Toksinler"),

Q("Süperantijen etkisi gösteren toksin aşağıdakilerden hangisidir?",
  ["Kolera toksini","TSST-1 (Toksik Şok Sendromu Toksini-1)","Tetanospazmin","Botulin toksini","Shiga toksini"],
  "B", "TSST-1 süperantijendir: MHC-II + TCR'ye antijen işlenmeden bağlanır → masif T hücre aktivasyonu → sitokin fırtınası → toksik şok sendromu.",
  "Toksinler"),

Q("Kolera toksininin hücre içi hedefi aşağıdakilerden hangisidir?",
  ["Rho GTPaz","Gs proteini (ADP-ribozilasyon)","Gi proteini","Aktin","Protein sentez ribozomu"],
  "B", "Kolera toksini A alt ünitesi Gsα'yı ADP-ribozile eder → adenilat siklaz kalıcı aktif → cAMP↑ → Cl- sekresyonu↑, Na+/su emilimi↓ → sekretuvar ishal.",
  "Toksinler"),

Q("Shiga toksini ve Shiga-like toksinlerin (verotoksin) ortak etki mekanizması aşağıdakilerden hangisidir?",
  ["cAMP artışı","cGMP artışı","60S ribozomal alt üniteyi inaktive ederek protein sentezini durdurma","Na/K pompası inhibisyonu","Membran porları oluşturma"],
  "C", "Shiga toksini ve verotoksinler (EHEC) N-glukozidaz aktivitesi ile 28S rRNA'yı hasarlar → 60S ribozomal alt ünite inaktif → protein sentezi durur → hücre ölümü.",
  "Toksinler"),

Q("Difteri toksininin etki mekanizması aşağıdakilerden hangisidir?",
  ["cAMP artışı","EF-2'nin ADP-ribozilasyonu → protein sentezi durması","SNARE yıkımı","DNA giraza inhibisyon","Hücre membranında por oluşumu"],
  "B", "Difteri toksini A fragmanı EF-2'yi (elongation factor-2) ADP-ribozile eder → protein sentezi durur → miyokardit, nöropati. Pseudomonas ekzotoksin A da aynı mekanizma.",
  "Toksinler"),

# --- Antibiyotik direnç ---
Q("ESBL (Genişlemiş Spektrumlu Beta-Laktamaz) üreten bakterilerin tedavisinde tercih edilen antibiyotik aşağıdakilerden hangisidir?",
  ["Sefalosporinler","Karbapenemler","Penisilinler","Aminoglikozidler","Makrolidler"],
  "B", "ESBL üreten bakteriler (E. coli, Klebsiella) 3. ve 4. kuşak sefalosporinlere dirençlidir. Karbapenemler (imipenem, meropenem) ESBL'ye dirençlidir.",
  "Antibiyotik Direnç"),

Q("MRSA'nın (Metisiline Dirençli S. aureus) direnç mekanizması aşağıdakilerden hangisidir?",
  ["Beta-laktamaz üretimi","Değişmiş PBP (PBP2a, mecA geni)","Porin kaybı","Efluks pompası","Target by-pass"],
  "B", "MRSA mecA geni kodladığı PBP2a (değişmiş penisilin bağlayıcı protein) ile tüm beta-laktamlara dirençlidir. Tedavi: Vankomisin, linezolid, daptomisin.",
  "Antibiyotik Direnç"),

Q("VRE (Vankomisine Dirençli Enterokok) tedavisinde kullanılabilen antibiyotikler aşağıdakilerden hangisidir?",
  ["Vankomisin + gentamisin","Linezolid veya daptomisin","Penisilin + klavulanat","İmipenem","Seftriakson"],
  "B", "VRE tedavisinde linezolid (oksazolidinon) veya daptomisin (lipopeptid) kullanılır. vanA geni plazmid aracılı yüksek düzey vankomisin direnci sağlar.",
  "Antibiyotik Direnç"),

Q("CRE (Karbapenem Dirençli Enterobacteriaceae) için son çare tedavi seçeneği aşağıdakilerden hangisidir?",
  ["Meropenem","Siprofloksasin","Kolistin (polimiksin)","Metronidazol","Klindamisin"],
  "C", "CRE tedavisinde kolistin (polimiksin B/E) son çare antibiyotiktir. Nefrotoksik yan etkisi nedeniyle dikkatli kullanılmalıdır. KPC, NDM enzimleri dirençten sorumludur.",
  "Antibiyotik Direnç"),

Q("AmpC beta-laktamaz ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["Klavulanat ile inhibe edilir","Kromozomal indüklenebilir beta-laktamazdır","Sadece gram pozitif bakterilerde bulunur","Karbapenemleri hidrolize eder","Yalnızca plazmid kaynaklıdır"],
  "B", "AmpC kromozomal, indüklenebilir beta-laktamazdır. SPACE (Serratia, Pseudomonas/Providencia, Acinetobacter, Citrobacter, Enterobacter) organizmalarında bulunur. Klavulanat ile inhibe OLMAZ.",
  "Antibiyotik Direnç"),

Q("Metallo-beta-laktamaz (NDM, VIM, IMP) üreten bakterilerin özelliği aşağıdakilerden hangisidir?",
  ["Yalnızca penisilinlere dirençli","Tüm beta-laktamlara (aztreonam hariç) dirençli","Sadece sefalosporinlere dirençli","Aminoglikozidlere dirençli","Makrolidlere dirençli"],
  "B", "Metallo-beta-laktamazlar (NDM-1 vb.) tüm beta-laktamları (penisilin, sefalosporin, karbapenem) hidrolize eder. Aztreonam (monobaktam) istisnadır.",
  "Antibiyotik Direnç"),

# --- Lab yöntemleri ---
Q("Gram boyamanın birincil boyası aşağıdakilerden hangisidir?",
  ["Safranin","Kristal viyole","Metilen mavisi","Karbolfuksin","Aside dirençli boya"],
  "B", "Gram boyama: 1) Kristal viyole (birincil boya), 2) Lugol iyodu (mordan), 3) Alkol-aseton (dekolorize), 4) Safranin (karşıt boya).",
  "Lab Yöntemleri"),

Q("PCR (Polimeraz Zincir Reaksiyonu) ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["DNA'yı amplifiye eder","Denatürasyon, annealing, elongasyon basamakları vardır","Taq polimeraz kullanılır","Canlı bakteri gerektirir","Çok küçük miktarda DNA yeterlidir"],
  "D", "PCR canlı bakteri GEREKTIRMEZ. Ölü bakterilerden de DNA amplifiye edilebilir. Bu nedenle tedavi monitorizasyonunda dikkatli yorumlanmalıdır.",
  "Lab Yöntemleri"),

Q("ELISA testinin en yaygın kullanılan formatı aşağıdakilerden hangisidir?",
  ["Direkt ELISA","Sandviç (sandwich) ELISA","Kompetitif ELISA","İnhibisyon ELISA","Dot blot"],
  "B", "Sandviç ELISA en yaygın kullanılır: Yakalayıcı antikor + antijen + işaretli algılayıcı antikor. HIV, Hepatit, Toxoplasma taramasında kullanılır.",
  "Lab Yöntemleri"),

Q("Ziehl-Neelsen boyama aşağıdaki bakterilerden hangisinin tanısında kullanılır?",
  ["E. coli","S. aureus","Mycobacterium tuberculosis","N. meningitidis","H. influenzae"],
  "C", "Ziehl-Neelsen aside dirençli boyama (ARB) yöntemidir. Mycobacterium'un mikolik asit içeren hücre duvarı nedeniyle aside dirençlidir (kırmızı boyanır).",
  "Lab Yöntemleri"),

Q("Karanlık alan mikroskopisi aşağıdaki bakterilerden hangisinin tanısında kullanılır?",
  ["E. coli","Staphylococcus aureus","Treponema pallidum","Mycobacterium tuberculosis","Streptococcus pneumoniae"],
  "C", "T. pallidum (sifiliz etkeni) çok ince olup normal ışık mikroskobu ile görülemez. Karanlık alan mikroskopisinde hareketli spiral organizma olarak izlenir.",
  "Lab Yöntemleri"),

# --- Zoonotik hastalıklar ---
Q("Aşağıdaki hastalık-etken-bulaş yolu eşleştirmelerinden hangisi yanlıştır?",
  ["Bruselloz – Brucella – süt/temas","Tularemi – F. tularensis – kene/tavşan","Leptospiroz – L. interrogans – kontamine su","Veba – Y. pestis – pire","Şarbon – B. anthracis – sivrisinek"],
  "E", "Şarbon (antraks) B. anthracis'in sporları ile deri teması, inhalasyon veya ingestion yoluyla bulaşır. Sivrisinek vektör DEĞİLDİR.",
  "Zoonotik Hastalıklar"),

Q("Leptospiroz bulaşında en önemli kaynak aşağıdakilerden hangisidir?",
  ["İnfekte hayvan idrarı ile kontamine olmuş su","Kene ısırığı","Sivrisinek ısırığı","Damlacık","Dışkı-ağız yolu"],
  "A", "Leptospira infekte hayvanların (sıçan, köpek) idrarı ile suya karışır. Kontamine su ile cilt/mukoza teması bulaş yoludur. Çeltik işçileri risk grubu.",
  "Zoonotik Hastalıklar"),

Q("Hantavirüs bulaşında temel kaynak aşağıdakilerden hangisidir?",
  ["Kene","Sivrisinek","Kemirici dışkı/idrar aerosolu","Kontamine su","Kedi tırmığı"],
  "C", "Hantavirüs kemirici (fare, sıçan) dışkı/idrar aerosolünün inhalasyonu ile bulaşır. Hantavirüs pulmoner sendrom ve hemorajik ateş ile renal sendrom yapar.",
  "Zoonotik Hastalıklar"),

Q("Kedilerden insanlara bulaşabilen hastalık-etken eşleştirmesinden hangisi doğrudur?",
  ["Kedi tırmığı hastalığı – Bartonella henselae","Kuduz – Rabies virus","Toksoplazmoz – T. gondii","Hepsi doğrudur","Hiçbiri doğru değildir"],
  "D", "Kedilerden: B. henselae (kedi tırmığı/ısırığı), Pasteurella (ısırık), Toxoplasma (dışkıdan ookist), Rabies (ısırık) bulaşabilir.",
  "Zoonotik Hastalıklar"),

Q("Bruselloz tanısında en güvenilir yöntem aşağıdakilerden hangisidir?",
  ["Widal testi","Wright aglütinasyonu","Kan kültürü","Deri testi","İdrar kültürü"],
  "C", "Kan kültürü (altın standart) en güvenilir yöntemdir. Uzun inkübasyon gerekir (BACTEC otomatize sistemle 7 gün, konvansiyonel 4-6 hafta).",
  "Zoonotik Hastalıklar"),

# --- Cinsel yolla bulaşan hastalıklar ---
Q("Gonore tedavisinde güncel önerilen rejim aşağıdakilerden hangisidir?",
  ["Oral siprofloksasin","IM seftriakson (tek doz)","IV penisilin G","Oral doksisiklin","Oral metronidazol"],
  "B", "CDC güncel önerisi: IM seftriakson 500 mg tek doz. Eşzamanlı Chlamydia olasılığı için doksisiklin veya azitromisin eklenir.",
  "CYBH"),

Q("Sifilizin (frengi) birincil evresindeki tipik bulgu aşağıdakilerden hangisidir?",
  ["Makülopapüler döküntü","Ağrısız, sert kenarlı ülser (şankr)","Gom","Tabes dorsalis","Argyll Robertson pupil"],
  "B", "Primer sifiliz: T. pallidum giriş yerinde ağrısız, sert kenarlı, temiz tabanlı ülser (sert şankr). Spontan iyileşir ama tedavisiz sekonder evreye ilerler.",
  "CYBH"),

Q("Şankroid (yumuşak şankr) etkeni aşağıdakilerden hangisidir?",
  ["Treponema pallidum","Chlamydia trachomatis L1-L3","Haemophilus ducreyi","Klebsiella granulomatis","Herpes simplex virus"],
  "C", "H. ducreyi şankroid etkenidir. Ağrılı, yumuşak kenarlı, purülan tabanlı genital ülser + ağrılı inguinal lenfadenopati (bubo) karakteristiktir.",
  "CYBH"),

Q("Genital ülserlerin ayırıcı tanısında ağrılı ülser + ağrılı LAP aşağıdakilerden hangisini düşündürür?",
  ["Primer sifiliz","Şankroid","LGV","Granuloma inguinale","Herpes"],
  "B", "Şankroid: AĞRILI ülser + AĞRILI LAP. Sifiliz: ağrısız ülser + ağrısız LAP. LGV: ağrısız ülser + ağrılı LAP (bubo). Herpes: ağrılı veziküller.",
  "CYBH"),

# --- Nozokomiyal infeksiyonlar ---
Q("Hastane kaynaklı (nozokomiyal) infeksiyonlarda en sık etken aşağıdakilerden hangisidir?",
  ["Pseudomonas aeruginosa","E. coli","Staphylococcus aureus","Klebsiella pneumoniae","Acinetobacter baumannii"],
  "C", "Global olarak S. aureus (özellikle MRSA) nozokomiyal infeksiyonlarda en sık etkenlerden biridir. Kateter, cerrahi yara ve kan dolaşımı infeksiyonlarında sık.",
  "Nozokomiyal"),

Q("Yoğun bakım ünitelerinde ventilatör ilişkili pnömonide en sık etken aşağıdakilerden hangisidir?",
  ["S. pneumoniae","P. aeruginosa","M. pneumoniae","L. pneumophila","S. pyogenes"],
  "B", "P. aeruginosa YBÜ'de ventilatör ilişkili pnömonide (VİP) en sık gram negatif etkendir. Biyofilm oluşturur, çoklu ilaç direnci sık.",
  "Nozokomiyal"),

Q("Acinetobacter baumannii infeksiyonları ile ilgili aşağıdakilerden hangisi yanlıştır?",
  ["Çoklu ilaç direnci sıktır","Çevrede uzun süre canlı kalabilir","Sulbaktam-ampisilin (SAM) etkili olabilir","Oksidaz pozitiftir","YBÜ salgınlarına neden olur"],
  "D", "Acinetobacter oksidaz NEGATİFTİR. Non-fermentatif, hareketsiz, kokobasil. Çevrede haftalarca canlı kalır. SAM (sulbaktam aktif bileşen) tedavide kullanılır.",
  "Nozokomiyal"),

Q("Kateter ilişkili üriner sistem infeksiyonunda en sık etken aşağıdakilerden hangisidir?",
  ["S. aureus","P. aeruginosa","E. coli","C. difficile","S. pneumoniae"],
  "C", "E. coli hem toplum hem hastane kökenli ÜSİ'de en sık etkendir. Uzun süreli kateterizasyonda Pseudomonas, Enterococcus, Candida artar.",
  "Nozokomiyal"),

# --- Biyoterörizm ajanları ---
Q("CDC Kategori A biyoterörizm ajanları arasında aşağıdakilerden hangisi yer almaz?",
  ["Bacillus anthracis","Yersinia pestis","Francisella tularensis","Brucella melitensis","Clostridium botulinum toksini"],
  "D", "Brucella Kategori B'dedir. Kategori A: B. anthracis (şarbon), Y. pestis (veba), F. tularensis (tularemi), C. botulinum toksini, Variola (çiçek), viral hemorajik ateşler.",
  "Biyoterörizm"),

Q("İnhalasyon şarbonu (pulmoner antraks) tanısında en önemli radyolojik bulgu aşağıdakilerden hangisidir?",
  ["Lober konsolidasyon","Mediastinal genişleme","Kavitasyon","Plevral kalınlaşma","Miliyer patern"],
  "B", "İnhalasyon antraksta hemorajik mediastinit → mediastinal genişleme (widened mediastinum) karakteristik radyolojik bulgudur. Mortalitesi çok yüksektir.",
  "Biyoterörizm"),

Q("Biyoterörizm şüphesinde beyaz toz örneğinden izole edilen büyük, hareketsiz, non-hemolitik gram pozitif çomak aşağıdakilerden hangisidir?",
  ["Clostridium perfringens","Bacillus anthracis","Bacillus cereus","Corynebacterium diphtheriae","Listeria monocytogenes"],
  "B", "B. anthracis büyük, hareketsiz (non-motil), non-hemolitik, kapsüllü (poli-D-glutamik asit), spor yapan gram pozitif çomaktır. Medusa başı koloni tipiktir.",
  "Biyoterörizm"),

# --- Bildirimi zorunlu hastalıklar ---
Q("Aşağıdakilerden hangisi Türkiye'de Grup A (ihbarı zorunlu) hastalıklardan DEĞİLDİR?",
  ["Kolera","Veba","Çiçek","Tüberküloz","Sarı humma"],
  "D", "Tüberküloz Grup C (laboratuvar sürveyans) hastalığıdır. Grup A: Kolera, veba, çiçek, sarı humma, viral hemorajik ateşler → uluslararası bildirimi zorunlu.",
  "Bildirimi Zorunlu"),

Q("Kolera salgınında bildirimin yapılacağı kurum aşağıdakilerden hangisidir?",
  ["Hastane müdürlüğü","Halk Sağlığı Müdürlüğü / DSÖ","Eczane","Üniversite","Sigorta şirketi"],
  "B", "Kolera WHO'ya (DSÖ) uluslararası bildirimi zorunlu hastalıktır. Ulusal düzeyde Halk Sağlığı Genel Müdürlüğü'ne bildirim yapılır.",
  "Bildirimi Zorunlu"),

Q("Aşağıdakilerden hangisi bildirimi zorunlu hastalıklardandır?",
  ["Grip","Bruselloz","Soğuk algınlığı","Akne","Migren"],
  "B", "Bruselloz Türkiye'de bildirimi zorunlu (Grup C) hastalıktandır. Zoonoz olması ve halk sağlığı açısından önemi nedeniyle sürveyans yapılır.",
  "Bildirimi Zorunlu"),

# --- Aşılar ---
Q("Aşağıdaki aşılardan hangisi canlı attenüe aşıdır?",
  ["Hepatit B","Tetanoz toksoid","BCG","Hib konjuge","Pnömokok polisakkarit"],
  "C", "BCG (Bacille Calmette-Guérin) canlı attenüe aşıdır. M. bovis suşundan hazırlanır. Tüberküloz profilaksisinde kullanılır.",
  "Aşılar"),

Q("Toksoid aşı aşağıdakilerden hangisidir?",
  ["BCG","OPV","Tetanoz aşısı","Hepatit A","Kızamık aşısı"],
  "C", "Toksoid: Bakteriyel ekzotoksinlerin formaldehit ile inaktive edilmiş hali. Tetanoz ve difteri aşıları toksoiddir. İmmünojeniktir ama toksik değildir.",
  "Aşılar"),

Q("Konjuge aşıların klasik polisakkarit aşılara üstünlüğü aşağıdakilerden hangisidir?",
  ["Daha ucuzdur","T-hücre bağımlı yanıt oluşturur, 2 yaş altında etkilidir","Daha az antijen içerir","Adjuvan gerektirmez","Tek doz yeterlidir"],
  "B", "Konjuge aşılarda polisakkarit taşıyıcı proteine bağlanır → T-hücre bağımlı yanıt → immünolojik hafıza + 2 yaş altında etkili. Hib, meningokok, pnömokok konjuge.",
  "Aşılar"),

Q("Oral polio aşısı (OPV) ile ilgili aşağıdakilerden hangisi doğrudur?",
  ["İnaktif aşıdır","Canlı attenüe aşıdır, sekretuar IgA oluşturur","Toksoid aşıdır","Rekombinan aşıdır","Konjuge aşıdır"],
  "B", "OPV canlı attenüe aşıdır. Bağırsak mukozasında sekretuar IgA oluşturur → fekal-oral bulaşı engeller. Çok nadir VAPP (vaccine-associated paralytic polio) riski.",
  "Aşılar"),

Q("İmmün yetmezlikli hastalarda kontrendike olan aşı tipi aşağıdakilerden hangisidir?",
  ["İnaktif aşılar","Toksoid aşılar","Canlı attenüe aşılar","Konjuge aşılar","Rekombinan aşılar"],
  "C", "Canlı attenüe aşılar (BCG, OPV, MMR, varisella, rotavirüs, sarı humma) immün yetmezlikli hastalarda kontrendikedir. Hastalık yapabilirler.",
  "Aşılar"),

# --- Vaka soruları ---
Q("32 yaşında erkek hasta, kırsal bölgede çiftçilik yapıyor. 2 haftadır ateş, gece terlemesi, bel/eklem ağrısı şikayetleri var. Muayenede hepatosplenomegali saptanıyor. Rose Bengal testi pozitif, Wright titresi 1/320. En olası tanı aşağıdakilerden hangisidir?",
  ["Tifo","Bruselloz","Tüberküloz","Lenfoma","Malarya"],
  "B", "Kırsal bölge, çiftçi, undülan ateş, gece terlemesi, hepatosplenomegali, Rose Bengal(+), Wright 1/320 → Bruselloz. En sık B. melitensis.",
  "Vaka"),

Q("6 aylık bebek, 3 gündür sulu ishal ve kusma. Dışkı makroskopik olarak pirinç suyu görünümünde. Ciddi dehidratasyon mevcut. En olası etken aşağıdakilerden hangisidir?",
  ["E. coli O157:H7","Rotavirüs","Vibrio cholerae","Salmonella typhi","Clostridium difficile"],
  "C", "Pirinç suyu görünümünde masif sulu ishal + ciddi dehidratasyon → Kolera (V. cholerae). Rotavirüs de sulu ishal yapar ama pirinç suyu görünümü kolera için tipik.",
  "Vaka"),

Q("22 yaşında üniversite öğrencisi, ani başlangıçlı yüksek ateş, şiddetli baş ağrısı, ense sertliği ve peteşiyal döküntüler ile başvuruyor. BOS'ta gram negatif diplokoklar görülüyor. En olası etken aşağıdakilerden hangisidir?",
  ["S. pneumoniae","N. meningitidis","H. influenzae","L. monocytogenes","E. coli"],
  "B", "Genç erişkin, menenjit bulguları, peteşiyal döküntü, BOS'ta gram negatif diplokok → N. meningitidis (meningokok). Fulminan seyredebilir (Waterhouse-Friderichsen sendromu).",
  "Vaka"),

Q("45 yaşında erkek, kronik alkolizm öyküsü. Üst lobda kaviter lober pnömoni saptanıyor. Balgam kültüründe mukoid, kapsüllü gram negatif çomak üretiliyor. En olası etken aşağıdakilerden hangisidir?",
  ["S. pneumoniae","M. tuberculosis","Klebsiella pneumoniae","Legionella pneumophila","S. aureus"],
  "C", "Alkolik hasta, üst lob kaviter pnömoni, mukoid kapsüllü gram negatif çomak → Klebsiella pneumoniae (Friedlander pnömonisi). Alkolizm en önemli risk faktörü.",
  "Vaka"),

Q("3 yaşında çocuk, düzensiz aşılı, 2 haftadır nöbet şeklinde öksürük atakları. Öksürük sonrası inspiratuar whoop ve kusma var. Lökositoz (45.000, %80 lenfosit) saptanıyor. En olası tanı aşağıdakilerden hangisidir?",
  ["Krup","Bronşiolit","Boğmaca (pertussis)","Pnömoni","Astım atağı"],
  "C", "Paroksismal öksürük, whoop, posttussif kusma, belirgin lenfositoz → Boğmaca. B. pertussis pertussis toksini lenfosit artışına neden olur.",
  "Vaka"),

Q("28 yaşında kadın, az pişmiş tavuk yedikten 2 gün sonra kanlı-mukuslu ishal, karın ağrısı ve ateş başlıyor. Dışkı kültüründe 42°C'de mikroaerofilik ortamda üreyen virgül şekilli gram negatif çomak izole ediliyor. En olası etken aşağıdakilerden hangisidir?",
  ["Salmonella enteritidis","Shigella sonnei","Campylobacter jejuni","E. coli O157:H7","Yersinia enterocolitica"],
  "C", "Az pişmiş tavuk, kanlı ishal, 42°C'de mikroaerofilik üreme, virgül şekilli gram negatif çomak → C. jejuni. Gelişmiş ülkelerde en sık bakteriyel ishal etkeni.",
  "Vaka"),

Q("55 yaşında erkek, sirozlu hasta. Çiğ istiridye yedikten 24 saat sonra ateş, hipotansiyon ve bacaklarda hemorajik büller gelişiyor. En olası etken aşağıdakilerden hangisidir?",
  ["V. cholerae","V. vulnificus","V. parahaemolyticus","Salmonella","Listeria"],
  "B", "Siroz + çiğ deniz ürünü + hemorajik büller + septik şok → V. vulnificus. Sirozlu hastalarda mortalite %50'nin üzerindedir.",
  "Vaka"),

Q("35 yaşında kadın, otel klimasından sonra yüksek ateş, öksürük, ishal ve konfüzyon başlıyor. Akciğer grafisinde lober pnömoni var. Balgam Gram boyamada bakteri görülmüyor, kanlı agarda üreme yok. İdrar antijen testi pozitif. En olası etken aşağıdakilerden hangisidir?",
  ["S. pneumoniae","M. pneumoniae","Legionella pneumophila","C. pneumoniae","İnfluenza"],
  "C", "Klima/su sistemi maruziyeti, pnömoni + GİS semptomlar + nörolojik bulgular, rutin kültürde üreme yok, idrar antijeni(+) → Legionella. BCYE'de ürer.",
  "Vaka"),

Q("18 yaşında erkek öğrenci, sağ alt kadran ağrısı ile başvuruyor. Apandektomi yapılıyor ancak apendiks normal bulunuyor. Mezenterik lenf nodları büyümüş ve enflamedir. Dışkı kültüründe soğuk zenginleştirme ile üreyen bakteri izole ediliyor. En olası etken aşağıdakilerden hangisidir?",
  ["E. coli","Salmonella","Yersinia enterocolitica","Shigella","Campylobacter"],
  "C", "Pseudoapandisit (normal apendiks + mezenterik lenfadenit), soğuk zenginleştirme ile izole → Y. enterocolitica. Özellikle çocuk ve genç erişkinlerde.",
  "Vaka"),

Q("40 yaşında erkek, 1 aydır epigastrik ağrı, dispepsi ve erken doyma şikayeti var. Endoskopide antral erozyon ve duodenal ülser saptanıyor. Biyopside CLO (hızlı üreaz) testi pozitif. Bu hastaya verilecek eradikasyon tedavisi aşağıdakilerden hangisidir?",
  ["Yalnızca PPI","PPI + amoksisilin + klaritromisin","Yalnızca antasit","PPI + metronidazol tek başına","Sukralfat + ranitidin"],
  "B", "CLO testi(+) → H. pylori infeksiyonu. Standart üçlü eradikasyon: PPI + amoksisilin + klaritromisin (14 gün). Tedavi sonrası kontrol gerekir.",
  "Vaka"),
]

# Save
with open(OUTF, 'w', encoding='utf-8') as f:
    json.dump(questions, f, ensure_ascii=False, indent=1)
print(f"Toplam {len(questions)} soru kaydedildi → {OUTF}")
