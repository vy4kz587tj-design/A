# kök başlangıcına göre sorunun slayt satırını (hl) değiştirir; hepsi bulunursa yazar
import os, re, sys
R="/home/user/a/tus-gis/qb/soru/"
T=[
("k1_bf_biyoelektrik","Bradikardinin nedenleri","67 | -@17,59,52,89"),
("k1_bf_biyoelektrik","Flutter ve fibrilasyonun uyarı","69 | Flutter: Dakikada 250-400 uyarı … dolaşıma veremez."),
("k1_bf_dolasimdin","Kalbin kana aktardığı hidrodinamik","10 | naklederek dolaşımı sağlar. Hidrodinamik … potansiyel"),
("k1_bf_dolasimdin","Aşağıdaki anlatımlardan hangi/hangileri doğrudur? I. Damar kesit","62 | damar ya da boru daraldığında … statik basınç azalıyor"),
("k1_bf_dolasimdin","İnvaziv arteriyel basınç ölçümü","90 | İnvaziv arter basıncı ölçümünde arter içine yerleştirilen kanül veya kateter sıvı dolu hat"),
("k1_bf_kalpelektrik","Atriyum ve ventrikül sistolü sırasında","15 | Atriumların sistolü ile atriumlar içlerindeki … pompalanır."),
("k1_bf_kalpelektrik","Ektopik pacemaker nedir ve en sık","16 | Kalbin farklı bölümlerinde sıklıkla … ektopik pacemaker denir."),
("k1_bf_kalpelektrik","Kalp kasında hücre içi Ca²⁺ artışı","37 | konsantrasyonunun artması ile başlatılır … salınması ile."),
("k1_bf_kalpelektrik","Kalp kasının gevşemesinde Ca²⁺","42 | SR daki Ca-ATPase pompasının … Hücre zarındaki Na-Ca değiş-tokuşu ile. Na-Ca değiş-"),
("k1_em_damargel","Aortik arkuslar nerede seyreder","2 | Aortik arkuslar faringeal arkus mezenşimi … sonlanırlar."),
("k1_em_damargel","Çift aortik arkus anomalisinde ne olur","32 | -"),
("k1_em_damargel","Embriyonun venöz sistemini oluşturan","42 | Vitellin venler … Kardinal venler"),
("k1_em_kalpgel","Aşağıdakilerden hangisi kalp gelişimi ile ilgili yanlıştır","45 | Sol sinüs boynuzundan, … -Koroner sinüs oluşur."),
("k1_em_kalpgel","Foramen ovale kapağı neyden oluşur","73 | Septum primumun alt … ovale kapağını"),
("k1_em_kalpgel","Foramen ovale kapağı aşağıdakilerden","73 | Septum primumun alt … ovale kapağını"),
("k1_em_kalpgel","Konotrunkal bölünme hangi haftada","97 | -@8,4,92,24"),
("k1_fz_arterbasinc","I. Atım hacminin artması, II. periferik","13 | Atım Hacmi artarsa, nabız basıncı artar. … Sistolik basınç artarsa nabız basıncı artar."),
("k1_fz_arterbasinc","Normal ve yetişkin bir insanın ortalama","4 | -@5,43,92,97"),
("k1_fz_basincreg","Kardiyovasküler sistem regülasyonu ile ilgili aşağıdaki ifad","15 | uyarılması (NTS … inhibe ederler."),
("k1_fz_basincreg","Ayağa kalkıldığında yeterli kan basıncının","21 | Bu refleks, ayağa … yardımcı olur."),
("k1_fz_debi","I. Ventriküllerdeki kan hacmi","13 | -@4,22,96,97"),
("k1_fz_debi","I. Atriyal kasılma, II. kas","17 | Atriyal kasılmalar … Kas aktivitesi"),
("k1_fz_ekg","EKG yöntemini geliştiren","6 | 1895 f de hollandalı doktor … bulunmuştur."),
("k1_fz_ekg","V7, V8 ve V9 derivasyonları","58 | Kalbin arka duvarını incelemek üzere Posteriyor … bu şekilde belirtilir."),
("k1_fz_ekg","Normal bir P dalgasının süresi","60 | Süresi 0,04sn-0,12sn. Amplitüdü … mVolt."),
("k1_fz_ekg","I. P dalgası - atriyum depolarizasyonu","9 | -@0,28,88,90"),
("k1_fz_ekg","P dalgasının normalde bifazik","62 | V1 ve V2’de ise P dalgası bifaziktır. … bölümü negatif defleksiyon"),
("k1_fz_ekg","Atriyumun tümü depolarize olduğunda","36 | Burada ise, Atriumum tümü depolarize olmuştur, … P dalgası pozitiftir."),
("k1_fz_ekg","U dalgası ile ilgili aşağıdaki ifadelerden","72 | U dalgası her zaman ve her kişide … görülmez!"),
("k1_fz_giris","Ohm yasasına göre kan akımı neyle","26 | Bir damar sisteminde kan akımı (F) … ters orantılıdır."),
("k1_fz_giris","Laminer akımda hangi katman","29 | Damar duvarına en yakın kan … kan ise hızlı akar."),
("k1_fz_kalpkas","Sinoatriyal nodun ileti hızı ve lif çapı","55 | -@14,31,82,84"),
("k1_fz_kalpkas","Kalpte iletinin en hızlı gerçekleştiği","55 | -@14,31,82,84"),
("k1_fz_kalpkas","Kardiak impuls ile ilgili hangi ifade","55 | -@14,31,82,84"),
("k1_fz_kalpkas","AV düğümdeki gecikmenin nedeni","52 | A-V deki gecikmenin nedeni; … daha negatiftir."),
("k1_fz_kalpkas","Potansiyel -40 mV'a ulaşınca hangi kanallar","24 | ulaşınca T- Ca 2+ kanalları kapanır ve … depolarizasyon fazı başlar."),
("k1_fz_kalpkas","Normalde en hızlı spontan diyastolik","16 | -@14,43,76,90"),
("k1_fz_kalpkas","Pacemaker potansiyelinin","23 | Akımının başlaması: MP -60 … pozitifleşmesine katkı sağlar."),
("k1_fz_kalpkas","Parasempatik sistemin miyokard kontraktilitesine","40 | -@1,20,46,98"),
("k1_fz_kalpkas","Sempatik sistemin kalp üzerine etkileri","40 | -@45,20,97,99"),
("k1_fz_kalpkas","SA düğüm frekansını azaltan etkenler","50 | -@47,14,90,86"),
("k1_fz_kalpkas","Aşağıdakilerden hangisi kalbin hızını azaltıcı","50 | -@47,14,90,86"),
("k1_fz_kalpkas","Kalbin fonksiyonu ile ilgili hangi bilgi","36 | OSS kalbin kasılma ve gevşeme hızını, … uyarıyı başlatmaz."),
("k1_fz_kalpkas2","Kalbe giden postganglionik sempatik lifler","32 | Ganglion stellatumdan … verir."),
("k1_fz_kalpkas2","Sempatik etkiyle dinlenim potansiyeli","33 | Daha pozitif dinlenim potansiyeli … hızı artar"),
("k1_fz_kapak","İkinci kalp sesinin fizyolojik olarak çift","23 | -@8,8,88,100"),
("k1_fz_kapak","Dördüncü kalp sesi ne zaman duyulur","28 | Geç diyastolik sestir; … oluşur (patolojiktir)."),
("k1_fz_kapak","Stenoz nedir ve üfürüm nasıl oluşur","32 | Stenoz (Darlık): Kapak ağzının … türbülans oluşur."),
("k1_fz_kapak","Yetmezlik (regürjitasyon) nedir","32 | Yetmezlik (Regürjitasyon): Kapağın tam … üfürüm oluşturur."),
("k1_fz_lokal","Dokuda O₂ eksikliğine metabolik yanıtın","19 | Ortamda O 2 eksikliğine yol … kan akımı artar."),
("k1_fz_mikro","I. Kapiller hidrostatik basıncın artması, II. plazma kolloid","32 | Kapiller hidrostatik basıncın yükselmesi … Kapiller geçirgenliğin artması"),
("k1_fz_mikro","Aşağıdakilerden hangisi periferik venöz basıncı artıran etke","50 | -@2,1,52,99"),
("k1_fz_siklus","İzovolumetrik gevşemede hacim ve basınç","30 | Tüm kapaklar kapalıyken ventrikül hacmi … kadar iner."),
("k1_fz_siklus","Aort basınç eğrisindeki çentik (insura)","50 | Diyastolün başlamasıyla aortada ters yönde … görülmesinde neden olur."),
("k1_fz_siklus","Viseral ve pariyetal plevra nereleri","58 | Viseral Pleura, Akciğerlerin … yüzünü kaplar."),
("k1_fz_uzunbasinc","Kan basıncını etkileyecek şiddette akut","12 | Atrial miyokardın gerilmesi sonucu … salınımını artırır."),
("k1_fz_uzunbasinc","Total plazma hacmini etkileyen üç","26 | Total plazma … ANP"),
("k1_hi_dolasim","Kalbin pompa görevi dışında slaytta","4 | Kalp kanı pompalar. Atrial natriüretik … salgılar."),
("k1_hi_dolasim","Subendokardiyal tabakanın işlevi ve içeriği","5 | 4) Subendokardial tabaka; gevşek bağ … damarları içerir."),
("k1_hi_dolasim","Aterosklerozda hangi değişiklikler","52 | Ateroskleroz; İntimada proliferasyon. … depolanması"),
("k1_hi_dolasim","Ven kapakçıkları hangi yapının","87 | Kapakçıklar lümene uzanan … dokusundan oluşur."),
("k1_hi_hemato","Megakaryoblastın özellikleri","32 | Mitoz yeteneği olan son hücre … Büyük bir hücredir (yaklaşık 30 μm)"),
("k1_hi_hemato","Granülopoezde mitoz yeteneği olan son","43 | Nötrofilik Myelosit … Mitoz yeteneği olan son hücre"),
("k1_hi_hemato","Bazofilin nukleusu ve granülleri","48 | Nukleus s şeklinde … Kanda 8 saat, dokuda bilinmiyor"),
("k1_hi_hemato","Monoblast ve promonositin çapları","52 | Monoblast … 10-15 μm çapında"),
("k1_hi_hemato","Lenfoblast ve lenfositin çapları","55 | -@5,66,95,92"),
("k1_hi_hemato","Lenfositin çekirdeği ve sitoplazması","55 | -@52,66,95,92"),
("k1_hi_kalpdamar","Makula adherens (desmozom) kalp kasında","20 | Makula adherens (desmozomlar): Kas … yardımcı olur."),
("k1_hi_kalpdamar","Nodal kalp kası hücreleri için hangisi","36 | SA ve AV düğümlerin her ikisindeki … disklerden yoksundurlar."),
("k1_hi_kalpdamar","Nodal kardiyak kas hücrelerinin özellikleriyle","36 | SA ve AV düğümlerin her ikisindeki … disklerden yoksundurlar."),
("k1_hi_kalpdamar","Aşağıda belirtilen hücre tiplerinden hangisi kalbin elektrik","33 | Sinoatriyal düğüm, … Purkinje liflerinden oluşur."),
("k1_hi_kalpdamar","Hormon sentezleyen kalp kası hücreleri özellikle","40 | Bunlar özellikle atriyum duvarında ve ventriküller arası septumda"),
("k1_hi_kalpdamar","Koroner arterler hangi arter tipindendir","43 | Kalbin besleyici damarları koroner … tabakada yayılarak ağ oluştururlar."),
("k1_hi_kalpdamar","Tunika intima hangi üç öğeden","47 | Tek tabaka halinde yassı epitel … subendotelyal tabaka."),
("k1_hi_kan","Eritrositin ömrü ve yıkım yeri","26 | Yaşlanan eritrositler Kİ ve … Eritrosit ömrü yaklaşık 120 gündür"),
("k1_hi_kan","Granülositlerin organel ve enerji","32 | gER, GK ve … kullanılır."),
("k1_hi_kan","Pıhtılaşma olayları hangi sırayla","66 | Endotel hasarında trombositler … kaldırılır."),
("k1_hi_kan","Sarı kemik iliği nasıl oluşur","71 | Sarı Kİ: yaşın artmasıyla Kİ … kısmı inaktifdir"),
("k1_hi_kan","Granülopoez evrelerinin sırası","92 | -@0,18,100,68"),
("k1_hi_kan","Megakaryoblast ve megakaryositin özellikleri","102 | -@22,0,98,88"),
]
kuru="--yaz" not in sys.argv; D={}; hata=0
for d,k,y in T:
    s=D.get(d) or open(R+d+".txt",encoding="utf-8").read().split("\n"); D[d]=s
    i=[n for n,l in enumerate(s) if l.lstrip("~").startswith(k)]
    if len(i)!=1: print("KÖK",len(i),d,k); hata+=1; continue
    n=i[0]-1
    while s[n][:1]=="%": n-=1
    if not re.match(r"\d+(-\d+)? \| ",s[n]): print("BAŞLIK?",d,k,s[n][:80]); hata+=1; continue
    P=s[n].split(" | "); p0=P[0]; p1,h=y.split(" | ",1)
    if p0.split("-")[0]!=p1: print("SAYFA",d,k,p0,p1); hata+=1
    if len(p0.split("-"))>1: h_=p0   # sayfa-sıra yazımı korunur
    s[n]=" | ".join([p0,h]+P[2:])
if hata: raise SystemExit("hata %d"%hata)
if not kuru:
    import shutil,time
    for d,s in D.items():
        f=R+d+".txt"; shutil.copy(f,"/tmp/claude-0/s/737002142336/scratchpad/bak/%s.txt.%d"%(d,time.time())); open(f+".g","w",encoding="utf-8").write("\n".join(s)); os.replace(f+".g",f)
    print("yazıldı",len(D),"dosya",len(T),"soru")
