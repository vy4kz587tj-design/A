# -*- coding: utf-8 -*-
"""Cümlenin ögeleri: slayttaki her basılı kelimeye özne / nesne / tümleç / yüklem / vurgu rolü verir (altçizginin rengi buradan gelir).
Önce yüklem bulunur, sonra ona bağlanan öbekler ekine göre ayrılır: -ı/-i nesne, -a/-da/-dan/-la ve edat öbekleri tümleç, yalın öbek özne;
geçişli yüklemin hemen önündeki ikinci yalın öbek belirtisiz nesnedir. Yüklemsiz satır (başlık, madde adı) özne rengini alır; sayı + birim vurgudur.
Kullanım: python3 -I bin/oge.py "cümle" ...   → ögelerine ayrılmış hâli · python3 -I bin/oge.py --slayt deste:sayfa,sayfa"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

OZNE, VURGU, YUKLEM, TUMLEC, NESNE = range(5)
NOKTALAMA = ".,;:!?()[]{}\"'“”‘’…*•-–—/➢➤→⇒=<>|\uf0a7\uf0d8\uf076\uf0fc\uf0b7"
BAG = {"ve", "veya", "yada", "ya", "hem", "ile", "&"}                                     # iki eş ögeyi bağlar
GIRIS = {"ve", "veya", "ancak", "fakat", "ama", "çünkü", "ayrıca", "böylece", "dolayısıyla", "oysa", "yani", "hatta", "ya", "böylelikle", "bununla", "ardından", "sonra"}
EDAT = {"ile", "için", "gibi", "kadar", "göre", "rağmen", "karşın", "sonra", "önce", "dolayı", "beraber", "birlikte", "boyunca", "itibaren", "beri", "değin", "dek", "üzere",
        "olarak", "zaman", "anda", "sürece", "takdirde", "sonucu", "aracılığı", "nedeniyle", "sayesinde", "tarafından", "sırasında", "esnasında", "halinde", "şeklinde", "itibarıyla", "süresince", "doğrultusunda", "ötürü"}
ILGI = re.compile(r"^(ara(sı|ları)|iç(i|leri)|üzer(i|leri)|üst(ü|leri)|alt(ı|ları)|dış(ı|ları)|taraf(ı|ları)|sıra(sı|ları)|esna(sı|ları)|çevre(si|leri)|etraf(ı|ları)|yan(ı|ları)|ön(ü|leri)|arka(sı|ları)|"
                  r"orta(sı|ları)|boy(u|ları)|saye(si|leri)|neden(i|leri)|sonu(cu|çları)|yol(u|ları)|aracılı(ğı|kları)|vasıta(sı|ları)|hal(i|leri)|hâl(i|leri)|şekl?(i|leri)|düzey(i|leri)|seviye(si|leri)|"
                  r"bakım(ı|ları)|açı(sı|ları)|hakk(ı|ları)|yön(ü|leri)|süre(si|leri)|uç(u|ları)|taban(ı|ları)|yüzey(i|leri))(n(da|de|dan|den|a|e|ca|ce|daki|deki)|y?la|y?le|yla|yle|n)?$")
SIFATIMSI = {"içi", "dışı", "arası", "üstü", "altı", "sonrası", "öncesi", "ötesi"}          # hücre içi Ca, atım sonrası
TIP_SIFAT = re.compile(r"([üu]l[ae]r|papill[ae]r|kapill[ae]r|alveol[ae]r|nükleer|fibril[ae]r|lamell[ae]r|bipol[ae]r|unipol[ae]r|pol[ae]r|primer|sekonder|tersiyer|line[ae]r|[^l][oiu]ner|solunuml[ae]r)$")      # -er/-ar ile biten sıfat, çoğul değil
TERIM_SIFAT = re.compile(r"(sforile|arize|abilize|yonize|timüle|nhibe|ktive|if|ik|al|el|öz|oid|iyel|ör|siz|sız|suz|süz|lı|li|lu|lü)$")
AD_KESIN = set("kalp kan damar lif kas duvar kapak basınç sistol diyastol uyarı hücre doku endotel miyokard epikard endokard atriyum ventrikül aort arter ven kapiller lenf plazma serum kemik ilik tabaka".split())
SIFAT = set("sağ sol ön arka üst alt iç dış büyük küçük yeni eski ince kalın uzun kısa geniş dar yüksek düşük bazı tüm bütün her bu şu o bir iki üç dört beş altı yedi sekiz dokuz on tek çok az birçok birkaç diğer başka aynı farklı "
            "ilk son en daha komşu triküspit biküspit mitral interkale transvers olgun genç düz çizgili beyaz kırmızı mavi mor koyu açık soluk ana temel primer sekonder tersiyer sistolik diyastolik elektriksel kimyasal mekanik yavaş hızlı erken geç normal anormal".split())
KISALTMA_SIFAT = {"SA", "AV", "SR", "NA", "K", "CA", "CL", "H", "MG"}                      # SA düğüm, AV kapak: arkasındaki adla tek öbek
ZARF = set("genellikle kesinlikle sadece yalnız yalnızca özellikle çoğunlukla normalde daima sürekli hızla yavaşça giderek bazen sıklıkla nadiren hemen tekrar yeniden doğrudan direkt içeri dışarı birlikte tamamen kısmen önce sonra burada orada "
           "yaklaşık yeterince aniden kolayca zamanla ayrıca böylece dolayısıyla her hergün hızlı yavaş fazla çok az daha".split())
YUKLEM_SIFAT = set("açık kapalı düşük yüksek var yok fazla az pozitif negatif uzun kısa aynıdır değil gerekli eşit".split())
GECISLI = set("içermek göstermek oluşturmak yapmak salgılamak salmak üretmek sentezlemek sağlamak taşımak kapsamak bulundurmak barındırmak almak vermek göndermek yaratmak kazanmak istemek gerektirmek getirmek döşemek örtmek çevrelemek beslemek "
              "kaplamak sarmak azaltmak artırmak arttırmak düşürmek yükseltmek etkilemek düzenlemek başlatmak kolaylaştırmak engellemek önlemek bağlamak çıkarmak uyarmak iletmek ayırmak birleştirmek açmak kapatmak kısaltmak uzatmak tutmak kullanmak "
              "temsil tanımlamak belirlemek kısıtlamak hızlandırmak yavaşlatmak kaybetmek değiştirmek pompalamak doldurmak boşaltmak ölçmek yansıtmak gerçekleştirmek üstlenmek toplamak dağıtmak yıkmak çekmek itmek izlemek sınırlamak vurgulamak "
              "desteklemek korumak bırakmak yakalamak parçalamak sindirmek emmek bölmek içine tetiklemek aktive uyandırmak geçirmek atmak yazdırmak kaydetmek çizmek".split())
LATIN = {"tunika", "tunica", "lamina", "zona", "stratum", "membrana", "vasa", "vaza", "nervus", "arteria", "vena", "valva", "nodus", "septum", "truncus", "bulbus", "ductus", "sinus"}      # tunika media, vaza vasorum: iki kelimelik ad
GECISSIZ = set("artmak azalmak oluşmak gelişmek kapanmak açılmak başlamak bitmek sürmek durmak kasılmak gevşemek çıkmak girmek geçmek gelmek gitmek dönmek düşmek yükselmek uzamak kısalmak bulunmak olmak kalmak yerleşmek uzanmak yayılmak ulaşmak "
               "benzemek değişmek görülmek gözlenmek akmak atmak çalışmak birleşmek ayrılmak sonlanmak devam denmek var yok değil gerekmek yaklaşmak karışmak bağlanmak farklılaşmak olgunlaşmak büyümek küçülmek genişlemek daralmak seyretmek ilerlemek".split())
DEYIM = {"etmek": None, "olmak": None, "eylemek": None, "kılmak": None, "almak": {"yer", "rol", "görev", "ad", "adını", "adı", "isim", "ismini"}, "oynamak": {"rol", "rolü"}, "gelmek": {"meydana", "karşılık", "haline", "hâline", "araya", "ortaya"},
         "vermek": {"adı", "ad", "ismi", "izin", "yanıt", "cevap", "tepki", "destek"}, "yapmak": {"görev", "etki", "baskı", "görevi"}, "çıkmak": {"ortaya", "meydana"}, "geçmek": {"harekete"}, "kaldırmak": {"ortadan"},
         "kalkmak": {"ortadan"}, "koymak": {"ortaya"}, "denmek": {"adı", "de", "da"}, "getirmek": {"meydana", "yerine", "haline", "hâline"}, "bulunmak": {"etkide", "katkıda"}}
BIRIM = re.compile(r"^(sn|s|msn|ms|dk|dakika|dakikada|saniye|saniyede|saat|gün|hafta|ay|yıl|ml|lt|l|litre|cm|mm|µm|μm|um|nm|mm³|mmhg|hz|mv|mv’?a|volt|kg|gr?|mg|m/sn|cm/sn|mm/sn|m/s|ml/dk|lt/dk|atım|atım/dk|vuru|vuru/dk|kez|kat|adet|°c|c|joule|watt|/dk|/dakika)\b", re.I)
SAYI = re.compile(r"^[~≈<>±+−-]?%?\d[\d.,:/x×%–−-]*(/dk|/dakika|/sn|/mm³|’?[a-zçğıöşü]{0,3}|mv|sn|ms|msn|ml|hz|mm|µm|μm|cm)?$", re.I)

_Z = None; _O = {}


def _coz(k):
    global _Z
    if _Z is None:
        import logging, zeyrek; logging.disable(logging.WARNING); _Z = zeyrek.MorphAnalyzer()
    try: r = _Z.analyze(k)
    except Exception: return []
    return [p for p in (r[0] if r else []) if p.formatted != "Unk" and p.lemma != "Unk"]


def ozellik(t):
    """kelime → (özellikler, yüklem kökü): bütün çözümlerin birleşimi; bilinmeyen terimde ekin yazılışına bakılır"""
    k = t.replace("I", "ı").replace("İ", "i").lower().strip(NOKTALAMA); ek = bool(re.match(r"[’'`]", t)) and len(k) <= 5
    if (k, ek) in _O: return _O[k, ek]
    o, kok = set(), ""; P = _coz(k) if k and not ek else []; kk = k
    if ek: k = "terimon" + k                   # sözcükten kopmuş ek: Ca ’nin
    if any(not re.search(r"P[12](sg|pl)|A[12](sg|pl)|Imp|Opt|Desr", p.formatted) for p in P): P = [p for p in P if not re.search(r"P[12](sg|pl)|A[12](sg|pl)|Imp|Opt|Desr", p.formatted)]
    else: P = []
    for p in P:
        f = p.formatted; s = f.split("→")[-1] if "→" in f else f.split("] ", 1)[-1]
        fiil = bool(re.search(r"(:(Aor|Prog1|Prog2|Past|Narr|Fut|Neces)\+|:Cop)", s)) and "Verb" in s
        if fiil:
            o.add("fiil"); kok = kok or p.lemma
            if ":Cop" in s: o.add("ek"); o |= {"adyuk"} if "Zero→Verb" in f else set()
            if ":Pass" in f: o.add("edilgen")
            if ":Caus" in f: o.add("ettirgen")
            if "Zero→Verb" in f and re.search(r":P3(sg|pl)", f): o.add("iyelik")
            continue
        for ad, d in (("acc", ":Acc"), ("dat", ":Dat"), ("loc", ":Loc"), ("abl", ":Abl"), ("ins", ":Ins"), ("gen", ":Gen")):
            if d in s: o.add(ad)
        if not re.search(r":(Acc|Dat|Loc|Abl|Ins|Gen|Equ)", s):
            if re.search(r":P3(sg|pl)", s): o.add("iyelik")
            if "Noun" in s or "Pron" in s: o.add("yalın")
        elif re.search(r":P3(sg|pl)", s): o.add("iyelikli hal")
        if ":A3pl" in s and "Noun" in s: o.add("çoğul")
        if re.search(r"(Pres|Past|Fut|Aor)Part→Adj", f): o.add("ortaç")
        if re.search(r"→Adj$|→Adj\+|:Adj$|:Adj\b", f) and not s.startswith("Noun"): o.add("sıfat")
        if "Noun" in s: o.add("ad")
        if s.endswith("Adv") or ":Adv" in s or s.startswith("Adv"): o.add("zarf")
        if re.search(r":(While|ByDoingSo|AfterDoingSo|When|SinceDoingSo|AsIf|WithoutHavingDoneSo|WithoutBeingAbleToHaveDoneSo|Adamantly|InBetween)", f): o.add("ulaç")
        if ":Inf1" in f and re.search(r"m[ae]k$", k): o.add("mastar")
        if ":Rel→Adj" in f or re.search(r"[dt][ae]ki$", k): o.add("ki")
    if not P and k and len(k) <= 3: o |= {"yalın", "ad"}
    if not P and len(k) > 3:                   # terim sözlükte yok: ek yazılışından
        o.add("terim"); h = "’" in t or "'" in t
        if re.search(r"[ae]n[ıiuü]n$|[ıiuü]n[ıiuü]n$|[ae]r[ıi]n$|[^aeıioöuü][ıiuü]n$", k) and (h or not re.search(r"(sin|zin|tin|min|gin|lin|pin|rin|bin|nin)$", k) or re.search(r"[sln][ıiuü]n[ıiuü]n$|[ıiuü]n[ıiuü]n$|l[ae]r[ıi]n$", k)): o |= {"gen"}
        elif re.search(r"[dt][ıiuü]r(l[ae]r)?$", k): o |= {"fiil", "ek", "adyuk"}; kok = k
        elif re.search(r"n?[dt][ae]$", k) and (h or re.search(r"(nda|nde|larda|lerde|onda|unda|ünde|umda|ümde|alde|ülde|ulda|ilde|ında|inde)$", k)): o |= {"loc"}
        elif re.search(r"[dt][ae]n$", k): o |= {"abl"}
        elif re.search(r"(yla|yle|larla|lerle|onla|ıyla|iyle|[^aeıioöuül]l[ae])$", k): o |= {"ins"}
        elif re.search(r"(s[ıiuü]n[ae]|[ıiuü]n[ae]|lar[ae]|ler[ae]|y[ae]|on[a]|üm[e]|um[a])$", k) and (h or not re.search(r"(iya|una|ina|ona|uma)$", k)): o |= {"dat"}
        elif re.search(r"(s[ıiuü]n[ıiuü]|y[ıiuü]|l[ae]r[ıi]n[ıi])$", k): o |= {"acc"}
        elif re.search(r"[^aeıioöuü][ıuü]$|[^aeıioöuü]i$", k): o |= {"acc", "iyelik", "yalın"}
        elif re.search(r"[^aeıioöuü]l[ae]r$|[aeıioöuü]l[ae]r$", k) and not TIP_SIFAT.search(k): o |= {"çoğul", "yalın", "ad"}
        elif TERIM_SIFAT.search(k): o |= {"sıfat"}
        else: o |= {"yalın", "ad"}
    if TIP_SIFAT.search(k): o = {"sıfat"}
    if k in AD_KESIN: o |= {"ad", "yalın"}; o -= {"sıfat", "zarf"}
    if k in SIFAT: o |= {"sıfat"}; o -= {"iyelik", "acc"}
    if k in ("değil", "var", "yok"): o |= {"fiil", "ek", "adyuk"}; kok = k
    if k.startswith("değil"): kok = "değil"
    if re.match(r"(vardır|yoktur|vardı|yoktu)$", k): kok = "var"
    if "adyuk" in o and "fiil" in o and kok not in ("var", "yok", "değil") and re.search(r"[dt][ıiuü]r(l[ae]r)?$", k): o -= {"yalın", "çoğul", "acc"}
    _O[kk, ek] = (frozenset(o), kok); return _O[kk, ek]


class _T:
    """cümledeki kelime"""
    def __init__(s, w, bas):
        s.w = w; s.t = w["text"].strip(); s.bas = bas; yap = re.match(r"(.*[a-zçğıöşü]{2}\.)[A-ZÇĞİÖŞÜ][a-zçğıöşü]", s.t); s.t = yap.group(1) if yap else s.t       # "tabakadır.Elastik": bitişik yazılmış iki cümle
        s.t = s.t.replace("arafindan", "arafından"); s.k = s.t.replace("I", "ı").replace("İ", "i").lower().strip(NOKTALAMA); s.o, s.kok = ozellik(s.t)
        s.vir = bool(re.search(r"[,،]\W*$", s.t)); s.son = bool(re.search(r"[.;:!?…]\W*$", s.t)); s.buyuk = s.t.strip(NOKTALAMA)[:1].isupper()
        s.kisa = s.t.strip(NOKTALAMA).isupper() and len(s.t.strip(NOKTALAMA)) <= 5 and s.k not in ("o", "bu")
        s.hal = bool(s.o & {"dat", "loc", "abl", "ins"}) and not ("yalın" in s.o and s.k in SIFAT) and "ki" not in s.o and s.k not in LATIN
        s.sayi = bool(SAYI.match(s.t.strip("(),;:.’'")))
        s.edat = s.k in EDAT
        s.yal = not s.hal and not s.edat and "gen" not in s.o and "ulaç" not in s.o and not ("acc" in s.o and "iyelik" not in s.o)

    def __repr__(s): return "%s{%s}" % (s.t, ",".join(sorted(s.o)))


def _yuklemler(T):
    """yüklem yerleri: ek-fiilliler her yerde, geniş zaman ancak cümle/yan cümle sonunda (akar su, çalışır durum yüklem değil)"""
    out, a = [], 0
    for i, t in enumerate(T):
        if "fiil" not in t.o: continue
        son = i == len(T) - 1; n = None if son else T[i + 1]; sinir = son or t.vir or t.son or n.k in GIRIS or n.k in ("bu", "ise") or (n.bas and n.buyuk) or not n.k
        if "çoğul" in t.o and "ek" not in t.o and not (sinir and i > a and not re.search(r"[;:]\W*$", t.t) and (T[i - 1].hal or T[i - 1].edat or "acc" in T[i - 1].o or T[i - 1].k in ZARF)): continue      # etkiler: ad mı fiil mi
        if t.k in ("var", "yok", "değil") and not sinir: continue
        if "ek" in t.o or sinir: out.append(i); a = i + 1
    return out


def _liste_mi(T, i, y):
    """i'deki virgül eş ögeleri mi ayırıyor (aktin, miyozin ve troponin), yoksa özneden sonraki virgül mü"""
    for j in range(i + 1, y):
        if T[j].k in ("ve", "veya", "yada", "ya") or T[j].vir: return True
        if T[j].hal or T[j].edat or "gen" in T[j].o or "ulaç" in T[j].o or ("acc" in T[j].o and "iyelik" not in T[j].o): return False
    return False


def _yan(T, a, y, ozne, R):
    """tek yargı: T[a..y], y = yüklem → R'ye roller; ozne = öznesi daha önce söylendi. Döner: özne bulundu mu"""
    Y = T[y]; y0 = y; dey = DEYIM.get(Y.kok, ())
    if y > a:
        p = T[y - 1]; serbest = p.yal and not p.vir and "ulaç" not in p.o and p.k not in ZARF - {"yavaş", "hızlı", "fazla", "az"}
        if dey is None and (serbest or p.k == "neden") and p.k not in BAG and "adyuk" not in Y.o or p.k in (dey or ()): y0 = y - 1
        elif Y.kok == "değil" and (serbest or p.hal) and p.k not in BAG: y0 = y - 1
        elif "adyuk" in Y.o and Y.kok not in ("var", "yok", "değil"):       # ad soylu yüklem: … bir pompadır, … ortadaki tabakadır
            while y0 > a and y - y0 < 5:
                p, q = T[y0 - 1], T[y0]
                if p.vir or p.son or p.hal or p.edat or "ulaç" in p.o or p.k in ("ise", "de", "da") or p.k in BAG: break
                if "çoğul" in p.o and "gen" not in p.o: break
                if "gen" in p.o and not ("iyelik" in Y.o or re.search(r"[sıiuü][ıiuü]d[ıiuü]r$", Y.k)): break
                if "iyelik" in p.o and "sıfat" not in p.o and "gen" not in p.o and p.k not in SIFATIMSI: break
                ad = "sıfat" not in p.o and "ortaç" not in p.o and not p.sayi and p.k not in SIFAT and p.k not in ZARF and "ki" not in p.o and "gen" not in p.o
                if ad and not ozne and (y0 - 1 == a or q.k in SIFAT or q.sayi or "ortaç" in q.o or ("sıfat" in q.o and "ad" not in q.o)): break      # geriye kalan yalın ad özne
                y0 -= 1
    for i in range(y0, y + 1): R[i] = YUKLEM
    while a < y0 and (T[a].k in GIRIS and T[a].k not in EDAT or T[a].k in ("da", "de") and a and T[a - 1].k == "ya"): R[a] = None; a += 1       # ve, ya da, ancak, böylece: sonraki ögenin rengine katılır
    obek, cur, tam = [], [], None
    var = ozne
    for i in range(a, y0):
        t = T[i]; n = T[i + 1] if i + 1 < y0 else None; cur.append(i); kap = None
        if "gen" in t.o and not t.hal: tam = i if any("iyelik" in T[j].o or "iyelikli hal" in T[j].o or re.search(r"(s[ıiuü]|[ıiuü])(n[ıiuüae]|nd[ae]|nd[ae]n|yl[ae])?$", T[j].k) for j in range(i + 1, y0)) else None
        acik = tam is not None and i > tam and not (t.o & {"iyelik", "iyelikli hal"} or ("terim" in t.o and "acc" in t.o))      # tamlayanın tamlananı henüz gelmedi
        if t.o & {"iyelik", "iyelikli hal"} and tam is not None and i > tam: tam = None
        ortac = n is not None and ("ortaç" in n.o and "fiil" not in n.o or (i + 2 < y0 and "ortaç" in T[i + 2].o and n.k in ZARF | {"yeni", "ilk"}))
        if t.k in ("ise", "de", "da") and len(cur) > 1: kap = None if n is not None and "ortaç" in n.o and "fiil" not in n.o else "baş"
        elif n is not None and n.k in ("ise", "de", "da"): kap = None
        elif t.k == "ile" and n is not None and any("gen" in T[j].o or "çoğul" in T[j].o for j in range(i + 1, min(i + 4, y0))) and not (n.k in ZARF) and T[i - 1].k not in ("aracılığı", "etkisi", "yardımı") and i == a + len(cur) - 1 and len(cur) < 4: kap = None
        elif t.edat and len(cur) > 1 or "ulaç" in t.o: kap = None if n is not None and n.k == "ile" else TUMLEC
        elif "acc" in t.o and not acik and i + 1 <= y and ("ulaç" in T[i + 1].o or i + 2 <= y and "ulaç" in T[i + 2].o and not T[i + 1].hal and "acc" not in T[i + 1].o): kap = NESNE      # kapakları iterek, fosfolambanı fosforile ederek
        elif "acc" in t.o and not acik and i + 1 <= y and "ortaç" in T[i + 1].o and "fiil" not in T[i + 1].o: kap = NESNE if i + 1 >= y0 else None      # kanı taşıyan … kanallardır · bölgeyi dolduran kan
        elif acik: kap = None
        elif t.hal and not ("yalın" in t.o and "terim" in t.o): kap = None if ortac or (n is not None and (n.edat and n.k not in ("sonucu",))) else TUMLEC
        elif "acc" in t.o and "iyelik" not in t.o: kap = NESNE
        elif n is not None and n.k in BAG: kap = None
        elif n is not None and (n.edat or ILGI.match(n.k) or "ki" in n.o): kap = None
        elif t.k in ZARF and n is not None and "sıfat" not in n.o and not n.sayi and (len(cur) == 1) and t.k not in ("her", "daha", "çok"): kap = TUMLEC
        elif n is None: kap = "yalın"
        elif "gen" in t.o: kap = None
        elif t.vir: kap = None if _liste_mi(T, i, y0) else "yalın"
        elif "çoğul" in t.o and ("sıfat" not in t.o or "fiil" in t.o): kap = "yalın"
        elif len(cur) == 2 and T[cur[0]].k in LATIN and not (n.o & {"iyelik", "iyelikli hal"}): kap = "yalın"
        elif "iyelik" in t.o and t.k not in SIFATIMSI and "sıfat" not in t.o and not (n.o & {"iyelik", "iyelikli hal"}) and "ortaç" not in t.o: kap = "yalın"
        elif n.k in ZARF and "sıfat" not in n.o and any("ad" in T[j].o for j in cur): kap = "yalın"      # Ca 2+ hızla girer
        elif not var and "ad" in t.o and len(cur) > 1 and (T[i - 1].o & {"ortaç"} or T[cur[0]].k in ("her", "bu", "tüm", "bütün")) and "ad" in n.o and not (n.o & {"iyelik", "iyelikli hal"}): kap = "yalın"      # pompalanan kan | arter çeperinin
        elif not var and "ad" in t.o and "sıfat" not in t.o and not t.sayi and t.k not in SIFAT and not (t.kisa and t.t.strip(NOKTALAMA).upper() in KISALTMA_SIFAT):
            nn = n.k in SIFAT or ("sıfat" in n.o and "ad" not in n.o) or n.sayi and not re.search(r"\d$", t.k)
            hal_tek = "terim" not in n.o and (n.hal or "gen" in n.o or ("acc" in n.o and "iyelik" not in n.o)) and "iyelikli hal" not in n.o and not re.search(r"[sıiuü][ıiuü]n(da|de|dan|den|a|e|ı|i|u|ü|ın|in|un|ün)$", n.k)
            if nn or hal_tek or n.k in ZARF: kap = "yalın"
        if kap is not None:
            if kap in ("yalın", "baş"): var = True
            obek.append((cur, kap)); cur = []; tam = None
    if cur: obek.append((cur, "yalın"))
    # yalın öbekler: özne mi, belirtisiz nesne mi
    gec = "edilgen" not in Y.o and "adyuk" not in Y.o and (Y.kok in GECISLI or "ettirgen" in Y.o or (y0 < y and Y.kok == "etmek"))
    gec2 = gec or not (Y.o & {"edilgen", "adyuk"}) and Y.kok not in GECISSIZ and "etken değil" not in Y.o
    rol = []
    for c, k in obek:
        h = T[c[-1]] if not (T[c[-1]].k in ("ise", "de", "da") and len(c) > 1) else T[c[-2]]
        if k == "baş": k = TUMLEC if h.hal or h.edat else NESNE if "acc" in h.o and "iyelik" not in h.o else "yalın"
        if k == "yalın" and "acc" in h.o and gec and "iyelik" in h.o and all(T[j].k in SIFAT for j in c[:-1]): k = NESNE          # tek başına 'lifleri', 'kalbi', 'bu inhibisyonu'
        if k == "yalın" and "zarf" in h.o and not (h.o & {"ad", "yalın"}) or k == "yalın" and len(c) == 1 and h.k in ZARF: k = TUMLEC
        rol.append(k)
    yal = [i for i, k in enumerate(rol) if k == "yalın"]
    for n, i in enumerate(yal):
        bitis = i == len(rol) - 1
        if (gec or gec2 and (len(yal) > 1 or ozne)) and bitis and NESNE not in rol: rol[i] = NESNE          # çizgilenme gösterir · sinirler uyarı gönderir
        elif i > 0 and NESNE in rol[:i] and T[obek[i][0][-1]].k in ZARF | {"miktar"}: rol[i] = TUMLEC          # liflerini bir miktar uyarır
        elif bitis and y0 < y and T[y - 1].k == "neden" and re.search(r"[ae]$", T[obek[i][0][-1]].k): rol[i] = TUMLEC      # impulsa neden olur
        else: rol[i] = OZNE
    for (c, _), r in zip(obek, rol):
        for i in c: R[i] = r
    return ozne or OZNE in rol


def _sayilar(T, R):
    """sayı + birim siyah vurgu"""
    for i, t in enumerate(T):
        if not t.sayi or i and T[i - 1].k in ("faz", "tip", "evre", "şekil", "derece", "sınıf", "grup", "faktör", "nt", "tablo"): continue      # Faz 3 ad, ölçü değil
        if R.get(i) == YUKLEM and i == len(T) - 1: continue
        R[i] = VURGU
        if i + 1 < len(T) and BIRIM.match(T[i + 1].k) and "fiil" not in T[i + 1].o: R[i + 1] = VURGU
        if i + 1 < len(T) and T[i + 1].t in ("–", "-", "±", "x", "×") and i + 2 < len(T) and T[i + 2].sayi: R[i + 1] = VURGU


def _parca(T, ozne, sonra):
    """iki nokta / noktalı virgülle ayrılmış parça → (roller, yüklemi var mı, özne söylendi mi)"""
    R = {}; Y = _yuklemler(T); a = 0
    if not Y and T:
        s = T[-1]
        if "mastar" in s.o and len(T) > 1 or s.k in YUKLEM_SIFAT and len(T) > 1 and any("çoğul" in t.o or "iyelik" in t.o for t in T[:-1]): Y = [len(T) - 1]
    if not Y:
        for i in range(len(T)): R[i] = YUKLEM if ozne else OZNE       # başlık ya da "Süresi: 0,12 sn" gibi eksiltili yargı
        return R, False, True
    for n, y in enumerate(Y): b = _yan(T, a, y, ozne and n == 0, R); ozne = ozne or b; a = y + 1
    if a < len(T):
        for i in range(a, len(T)): R[i] = YUKLEM if len(T) - a <= 2 else OZNE
    return R, True, ozne


def cumle(ws, bas=()):
    """kelime listesi (tek cümle) → {id(kelime): rol}"""
    T = [_T(w, id(w) in bas) for w in ws]; ic, dis, dep = [], [], 0
    for i, t in enumerate(T):                   # ayraç içi, önündeki ögenin rengini alır
        ac = t.t.count("("); kp = t.t.count(")")
        (ic if (dep > 0 or t.t.startswith("(")) and any("(" in x.t for x in T[:i + 1]) and i > 0 and dis else dis).append(i); dep = max(0, dep + ac - kp)
    if dep > 0 and len(ic) > 12: dis, ic = list(range(len(T))), []      # kapanmamış ayraç
    for i in ic:                                # PK-A (Protein Kinaz A), → virgül öndeki kelimenin
        if T[i].vir and ")" in T[i].t and dis and any(j < i for j in dis): T[max(j for j in dis if j < i)].vir = True
    out = {}; parca, cur = [], []
    for i in dis:
        t = T[i]; ok = t.t in ("→", "⇒", "=", "➔") or (t.t in ("–", "—") and cur and not T[cur[-1]].sayi and len(cur) > 0)
        if ok and cur: parca.append(cur + [i]); cur = []; continue
        cur.append(i)
        if re.search(r"[:;]\W*$", t.t): parca.append(cur); cur = []
    if cur: parca.append(cur)
    ozne = False; ham = {}
    for n, p in enumerate(parca):
        L = [T[i] for i in p]; R, yuk, o = _parca(L, ozne, n + 1 < len(parca)); ham.update({i: R.get(j, OZNE) for j, i in enumerate(p)}); _sayilar(L, R); ozne = (o and not yuk) or (ozne and yuk)
        for j, i in enumerate(p): out[i] = R.get(j, OZNE)
    for i in ic:
        onc = max((j for j in dis if j < i), default=None); ara = not T[i].k and 0 < i < len(T) - 1 and T[i - 1].sayi and T[i + 1].sayi
        out[i] = VURGU if T[i].sayi or ara or (i > 0 and T[i - 1].sayi and BIRIM.match(T[i].k)) else ham.get(onc, OZNE)
    son = next((out[i] for i in reversed(range(len(T))) if out.get(i) is not None), OZNE)
    for i in reversed(range(len(T))):           # yargı başındaki bağlaç: sonraki ögenin rengi (çizgi kopmasın)
        if i in out and out[i] is None: out[i] = son
        son = out.get(i, son)
    return {id(T[i].w): r for i, r in out.items()}


def ogeler(ws):
    """sayfadaki kelimeler → {id(kelime): rol}. Cümleler sütun ve madde sırasıyla kurulur; kısa bırakılmış satır yeni maddedir"""
    import slss
    out = {}
    for s in slss._sentences(ws):
        s = [w for w in s if not slss._madde(w["text"]) or w["text"].strip() in ("-", "–")]
        if not s: continue
        sat, bas = [[s[0]]], set()              # satırlara böl
        for a, b in zip(s, s[1:]):
            h = a["bottom"] - a["top"]
            if b["x0"] < a["x0"] and (b["top"] + b["bottom"]) / 2 > a["bottom"] - 0.15 * h: sat.append([b]); bas.add(id(b))
            else: sat[-1].append(b)
        sag = max(g[-1]["x1"] for g in sat); cum = [sat[0]]
        for o, g in zip(sat, sat[1:]):
            w = g[0]; h = w["bottom"] - w["top"]; t = w["text"].strip(); sira = bool(re.match(r"^\(?([a-zA-Z0-9]|[IVX]{1,4}|\d{1,2})[\)\.\-]", t)) and not re.match(r"^\d+[.,]\d", t)
            sigar = o[-1]["x1"] + 0.3 * h + (w["x1"] - w["x0"]) < sag - 0.6 * h
            if sira or (sigar and (t[:1].isupper() or t[:1].isdigit()) and not re.search(r",$|^(ve|veya|ile)$", o[-1]["text"].strip())): cum.append(g)
            else: cum[-1] = cum[-1] + g
        for c in cum:
            while c and re.match(r"^\(?([a-zA-Z0-9]|[IVX]{1,4}|\d{1,2})[\)\.]$", c[0]["text"].strip()) and len(c) > 1: out[id(c[0])] = OZNE; c = c[1:]
            out.update(cumle(c, bas))
    return out


AD = ("ÖZNE", "vurgu", "YÜKLEM", "tümleç", "NESNE")


def yaz(ws, R):
    s, son = [], None
    for w in ws:
        r = R.get(id(w))
        if r is None: continue
        if r != son: s.append([r, []]); son = r
        s[-1][1].append(w["text"])
    return " | ".join("%s: %s" % (AD[r], " ".join(k)) for r, k in s)


if __name__ == "__main__":
    A = sys.argv[1:]
    if A[:1] == ["--slayt"]:
        import slss
        for a in A[1:]:
            d, p = a.split(":")
            for n in p.split(","):
                ws = slss.words(d)[int(n) - 1][2]; R = ogeler(ws); print("== %s s%s" % (d, n))
                for s in slss._sentences(ws):
                    if any(id(w) in R for w in s): print("  ", yaz(s, R))
    else:
        for c in A: ws = [{"text": t} for t in c.split()]; print(yaz(ws, cumle(ws)))
