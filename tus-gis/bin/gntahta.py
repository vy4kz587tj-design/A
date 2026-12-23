# -*- coding: utf-8 -*-
"""Gerçek GoodNotes beyaz tahtası (.goodnotes). Yerleşim tahta.py ile birebir aynı; fark: her slayt ve soru sayfası tahtada ayrı,
taşınabilir bir PDF parçasıdır (vektör, yakınlaştırınca bozulmaz), zemin noktalı koyu tahtadır.

Gri tahta PDF DEĞİL, GoodNotes'un kendi yapışkan notudur (dev boyda, gri renkli) ve üstündeki slaytlar o notun üyesidir. Gri dikdörtgen PDF parçası
olunca GoodNotes aynı kattaki parçaları gelişigüzel sıralıyor: gri, slaytların çoğunu ve üstüne yazılan kalemi örtüyordu (23 Aralık).
Aynı slayt soldaki ızgarada ve gri tahtada aynı eki paylaşır: dosya küçük, açılış hızlı.

Dosya biçimi (kullanıcının GoodNotes'tan dışa aktardığı tahtalardan çözüldü): zip içinde uzunluk önekli protobuf kayıtları.
  index.events.pb   belge (30), tahta sayfası (54), sayfa adı (64), ek başına (6), not katmanı (102, 106)
  notes/<sayfa+1>   her öğe iki kayıt: başlık + gövde; tahtanın ortası 250000, 250000. Gövde türü 1 = PDF parçası, 20 = yapışkan not, 7 = kalem.
                    Üyede başlık 20 ve gövde 100 = notun kimliği, yer notun sol üstüne göredir. Kat sırası: notta alan 7, PDF parçasında alan 5.
  attachments/<id>  tek sayfalık PDF
Kullanıcıya ait klasör kimliği repoda değil: slides/ek/gn_klasor (yoksa alan yazılmaz).
Kullanım: python3 -I bin/gntahta.py <deste>   (önce bin/kitap.py <deste>)"""
import functools, io, os, random, re, struct, sys, time, uuid, zipfile, zlib
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pikepdf
from pikepdf import Array, Dictionary, Name
import fontkirp, proto as P, tahta as T

ICE = 1.558333                              # GoodNotes PDF sayfasını tahtaya bu katla koyuyor (960 x 540 pt → 1496 x 841,5)
ORTA = 250000.0
SEMA = 35                                   # yapışkan notlu dosyanın şema sürümü
# GoodNotes'un boş yapışkan notundaki metin kaydı (bütün örnek notlarda aynı): boş yazı, Helvetica Neue 24
NOT_METIN = bytes.fromhex("0a6e1260627634315d00000050000000f2160a5b122e1a140dcccc4c3e1592b5fe3d1d00000032250000803fc5020000cac3e003ecfcff01003001b5041200921a290a020a00120b08160067ffffff011a160d"
                          "00b010ffffffffffffffffff01627634241a081380fda487e7b38420012a520a301a05250000803ff2010e48656c766574696361204e657565c5020000c041e003c4ffffffffffffffff01b5040000a0c1121e0a020a"
                          "0012001a1608ffffffffffffffffff0110ffffffffffffffffff01")
SABLON = "7E6CA4A6-7B89-57B5-84BF-FC9C3B4B7132"      # GoodNotes'un noktalı tahta şablonu
NOKTA = 0.4
AD_EKI = os.environ.get("GN_AD_EKI", "")      # yeniden gönderilen tahtanın hem dosya hem belge adına eklenir ("YENİ"): kullanıcı uygulamada eskisiyle karıştırmasın


def vi(n):
    o = b""
    while True:
        n, c = n >> 7, n & 127; o += bytes([c | (128 if n else 0)])
        if not n: return o


def al(f, v):
    if isinstance(v, tuple): return vi(f << 3 | (5 if v[0] == "f" else 1)) + struct.pack("<" + v[0], v[1])
    if isinstance(v, int): return vi(f << 3) + vi(v)
    v = v.encode() if isinstance(v, str) else v
    return vi(f << 3 | 2) + vi(len(v)) + v


def ms(*c): return b"".join(al(f, v) for f, v in c if v is not None)
def akis(kay): return b"".join(vi(len(k)) + k for k in kay)
def kim(): return str(uuid.uuid4()).upper()
def fl(*v): return ms(*((i, ("f", x)) for i, x in enumerate(v, 1)))


def tek(src, i, tur, kutu, en, sikis=None):
    """kitabın bir sayfası -> tek sayfalık PDF baytları; en: tahtadaki en. sikis = (px, kalite) verilirse yalnız fotoğraflar resme döner: yazı, fosfor ve harf kalıbı her zaman keskin kalır"""
    hafif = _tek(src, i, tur, kutu, en, None)
    if not sikis or len(hafif) <= AGIR_EK: return hafif
    agir = _tek(src, i, tur, kutu, en, sikis); return agir if len(agir) < 0.9 * len(hafif) else hafif


def _tek(src, i, tur, kutu, en, sikis):
    d = pikepdf.new(); w, h = kutu[2] - kutu[0], kutu[3] - kutu[1]; k = en / ICE / w; pg = d.add_blank_page(page_size=(w * k, h * k)); bas = "%.6f 0 0 %.6f 0 0 cm " % (k, k)
    if tur == "S":
        F = d.copy_foreign(T.slayt_formu(src.pages[i])); ic = bas + "/F Do"
        if sikis:                                        # sarının altındaki slayt resim, üstündeki sarı kutu + harf kalıbı + notlar vektör
            x = F.Resources.XObject; ad = "/Ax" if "/Ax" in x else "/Yx"; x[ad] = resimle(d, x[ad], w, h, *sikis)
    else:
        F = d.copy_foreign(src.pages[i].as_form_xobject()); ic = bas + "%.7f %.7f %.7f rg 0 0 %.2f %.2f re f q 1 0 0 1 %.3f %.3f cm /F Do Q" % (*T.GRI, w, h, -kutu[0], -kutu[1])
        if sikis: kesitle(d, F, sikis[0] / 7.4)
    buda(F, set()); pg.obj["/Resources"] = Dictionary(XObject=Dictionary(F=F)); pg.obj["/Contents"] = d.make_stream(ic.encode())
    return kaydet(fontkirp.kirp(d))


@functools.lru_cache(None)
def boyu(b): return len(zlib.compress(b, 6))      # dosyada kaplayacağı yer


def _is(a):
    """tek() paralel çalışsın: her süreç kitabı kendisi açar"""
    yol, *b = a; return tek(_ac(yol), *b)


@functools.lru_cache(1)
def _ac(yol): return pikepdf.open(yol)


SINIR = 57_000_000     # .goodnotes toplamı bunu aşarsa (ancak o zaman) fotoğraf yüklü parçalar kademeli küçülür (kullanıcının sınırı 60 MB); aşmazsa bütün resimler özgün çözünürlükte
KADEME = ((2600, 90), (2200, 86), (2000, 80), (1800, 76), (1600, 74), (1400, 72))      # (slayt eni px, JPEG kalitesi)
AGIR_EK = 340_000      # küçültme yalnız bu boyutu aşan parçaya uygulanır
KESIT = re.compile(rb"q\s+n ([\d.-]+) ([\d.-]+) ([\d.-]+) ([\d.-]+) re W\* n\s+([\d.-]+) 0 0 ([\d.-]+) ([\d.-]+) ([\d.-]+) cm\s+/(FormXob\.SL\d+) Do\s+Q")      # klasik.dilim


def _jpeg(d, F, w, h, ic, olc, q):
    """F formunu w x h noktalık sayfaya ic komutuyla çizip JPEG resim nesnesi yapar"""
    import pypdfium2
    t = pikepdf.new(); pg = t.add_blank_page(page_size=(w, h)); pg.obj["/Resources"] = Dictionary(XObject=Dictionary(F=t.copy_foreign(d.make_indirect(F)))); pg.obj["/Contents"] = t.make_stream(ic.encode())
    b = io.BytesIO(); t.save(b); im = pypdfium2.PdfDocument(b.getvalue())[0].render(scale=olc).to_pil().convert("RGB"); b = io.BytesIO(); im.save(b, "JPEG", quality=q, subsampling=0 if q > 82 else 1, optimize=True)
    x = d.make_stream(b.getvalue()); x.Type = Name.XObject; x.Subtype = Name.Image; x.Width, x.Height, x.BitsPerComponent, x.ColorSpace, x.Filter = im.width, im.height, 8, Name.DeviceRGB, Name.DCTDecode; return x


def resimle(d, F, w, h, en=2000, q=80):
    """slayt formu -> aynı boyda, içi tek JPEG olan form"""
    x = _jpeg(d, F, w, h, "q 1 1 1 rg 0 0 %.2f %.2f re f Q /F Do" % (w, h), en / w, q); o = d.make_stream(("q %.3f 0 0 %.3f 0 0 cm /I Do Q" % (w, h)).encode())
    o.Type = Name.XObject; o.Subtype = Name.Form; o.BBox = Array([0, 0, w, h]); o.Resources = Dictionary(XObject=Dictionary(I=x)); return o


def kesitle(d, F, dpi=260):
    """soru sayfasındaki slayt kesitleri -> JPEG; soru yazısı vektör kalır"""
    xo = F.Resources.XObject; n = [0]
    def deg(m):
        x, y, w, h, a, b, e, f = (float(v) for v in m.groups()[:8]); n[0] += 1; ad = "K%d" % n[0]; w, h = max(w, 1), max(h, 1)
        xo["/" + ad] = _jpeg(d, xo["/" + m.group(9).decode()], w, h, "q 1 1 1 rg 0 0 %.2f %.2f re f Q q %.6f 0 0 %.6f %.4f %.4f cm /F Do Q" % (w, h, a, b, e - x, f - y), dpi / 72, 84)
        return ("q %.4f 0 0 %.4f %.4f %.4f cm /%s Do Q" % (w, h, x, y, ad)).encode()
    F.write(KESIT.sub(deg, F.read_bytes()))


def buda(ob, gor):
    """form içindeki kullanılmayan resimleri kaynak listesinden çıkar: bazı slaytlar başka slaytların resimlerini de listeliyor, tek sayfalık parçada boş yere yer tutuyor"""
    if ob.objgen in gor: return
    gor.add(ob.objgen); res = ob.get("/Resources"); xo = res.get("/XObject") if res is not None else None
    if not xo: return
    ad = {a.decode("latin1") for a in re.findall(rb"/([^\s/<>\[\](){}%]+)\s+Do\b", ob.read_bytes())}
    kal = {k: v for k, v in xo.items() if k[1:] in ad or "#" in k}; ob["/Resources"] = Dictionary({**dict(res.items()), "/XObject": Dictionary(kal)})
    for v in kal.values():
        if v.get("/Subtype") == "/Form": buda(v, gor)


def kaydet(d):
    b = io.BytesIO(); d.remove_unreferenced_resources(); d.save(b, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate); return b.getvalue()


def ekler(deste, og=None):
    """dosyadaki eklerin sırası: [(tür, kitap sayfası)] — önce slaytlar (gri tahtadaki "Y" öğesi "S" ekini kullanır), sonra sorular ve kartlar. Denetimler de bunu kullanır"""
    if og is None: og = olculer(deste)[-1]
    return [(o[0], o[1]) for o in og if o[0] != "Y"]


def olculer(deste):
    """(kitap yolu, sayfa kutuları, ölçek, W, H, panolar, öğeler)"""
    ders, konu = P.DECKS[deste]; yol = os.path.join(T.KOK, "out", f"{ders} - {konu}.pdf"); src = pikepdf.open(yol); n = len(P.slaytlar(deste))
    kutu = [[float(v) for v in p.mediabox] for p in src.pages]; olc = [(k[2] - k[0], k[3] - k[1]) for k in kutu]; return (yol, kutu, T.olcek(olc, n), *T.yerlesim(olc, n))


def kur(deste):
    konu = P.DECKS[deste][1]; kitap, kutu, OL, W, H, panolar, og = olculer(deste); sirali = ekler(deste, og); en = {(o[0], o[1]): o[4] * OL for o in og}
    with ProcessPoolExecutor(4) as ex:
        bas = lambda L, s=None: list(ex.map(_is, [(kitap, i, tur, kutu[i], en[tur, i], s) for tur, i in L], chunksize=3)); oz = par = bas(sirali); kal = "özgün"
        for s in KADEME:                                 # sınır aşılırsa en çok yer kazandıran parçadan başlanır, sığınca durulur: kalan slaytlar özgün çözünürlükte kalır
            if sum(map(boyu, par)) < SINIR: break
            ag = [j for j, e in enumerate(oz) if len(e) > AGIR_EK]; kc = dict(zip(ag, bas([sirali[j] for j in ag], s))); par, n = list(oz), 0
            top = sum(map(boyu, par))
            for j in sorted(ag, key=lambda j: boyu(kc[j]) - boyu(oz[j])):
                if top < SINIR: break
                top += boyu(kc[j]) - boyu(oz[j]); par[j] = kc[j]; n += 1
            kal = "%d parça en çok %d px, kalanı özgün" % (n, s[0])
    r = random.Random(); r32 = lambda: r.getrandbits(32); belge, sayfa = kim(), uuid.uuid4().int & ~1; notlar = str(uuid.UUID(int=sayfa + 1)).upper(); sayfa = str(uuid.UUID(int=sayfa)).upper()
    ist = r.randrange(10 ** 18, 9 * 10 ** 18); t0 = time.time() * 1000; sn = [1700140000000 + r.randrange(10 ** 6)]; kl = os.path.join(T.KOK, "slides", "ek", "gn_klasor"); kl = open(kl).read().strip() if os.path.exists(kl) else None

    def olay(kime, no, govde, saat):      # saat: (zaman alanı, kimlik alanı, istemci alanı, sıra alanı)
        sn[0] += 1; ek = [(saat[0], ("d", t0 + sn[0] % 100000 / 50)), (saat[1], kim()), (saat[2], ist), (saat[3], sn[0])]
        return ms((1, kime), (no, ms(*sorted(govde + ek, key=lambda c: c[0]))))
    dg = lambda v, k=1: ms((1, v), (2, ms((1, k), (2, r32()))))
    A = (10, 11, 13, 14); ol = [
        olay(belge, 30, [(1, belge), (2, dg(f"BEYAZ TAHTA - {konu}{AD_EKI}")), (3, dg(kim())), (6, dg("P")), (7, dg(kl) if kl else None), (9, "auto"), (15, 4), (17, b""), (18, b""), (19, ms((2, ms((1, 1), (2, r32()))))), (20, 31)], A),
        olay(sayfa, 54, [(1, belge), (2, sayfa), (3, dg(SABLON)), (4, dg("4XfJ7")), (15, 31), (16, 1), (17, ms((1, ms((2, ms((1, fl(NOKTA, NOKTA, NOKTA, 1)), (2, fl(*T.ZEMIN, 1)))))), (2, ms((1, 1), (2, r32())))))], A),
        olay(sayfa, 64, [(1, belge), (2, sayfa), (3, dg("Tahta 1")), (15, 24)], A)]
    ek = {k: (kim(), pdf) for k, pdf in zip(sirali, par)}
    for a, pdf in ek.values(): ol.append(olay(a, 6, [(1, a), (2, a), (5, len(pdf)), (6, belge), (12, b""), (16, 24)], (10, 11, 14, 15)))
    nt, sira, kat = [], [1000 + r.randrange(10 ** 5)], [0]
    yer = lambda x, y: (ORTA + (x - W / 2) * OL, ORTA + (y - H / 2) * OL)

    def baslik(e, z, sema, a=None, grup=None):
        sira[0] += 1; return ms((1, e), (2, z), (4, a), (8, ist), (9, sira[0]), (14, 5381), (16, sema), (20, grup))

    def ustkat(): kat[0] += 1; return ms((1, ms((1, kat[0]), (2, r32()))))      # kat sırası: sonra gelen üstte

    def parca(o, grup=None, kose=(0, 0)):
        tur, i, x, y, w, h = o; e, a = kim(), ek["S" if tur == "Y" else tur, i][0]; x, y = yer(x, y); x, y, w, h = x - kose[0], y - kose[1], w * OL, h * OL; z = ms((1, 2 if grup else None), (2, r32()))
        return [baslik(e, z, 24, a, grup), ms((1, ms((1, e), (2, ms((1, fl(x, y)), (2, fl(w, h)))), (3, ms((1, fl(x + w / 2, y + h / 2)), (2, fl(w, h)))), (4, a), (5, ustkat() if grup else None), (6, 3), (15, z), (18, 24),
                                                     (100, ms((1, grup)) if grup else None))))]
    for o in og:
        if o[0] == "S": nt += parca(o)
    notu = []
    for x, y, w, h in panolar:                                                # gri tahtalar önce (altta), üyeleri sonra
        g, z, kose = kim(), ms((1, 1), (2, r32())), yer(x, y); notu.append((g, kose, x, x + w))
        nt += [baslik(g, z, SEMA), ms((20, ms((1, g), (2, SEMA), (3, z), (7, ustkat()), (20, ms((1, fl(*kose)), (3, ("f", 1.0)))), (21, ms((2, fl(w * OL, h * OL, float("inf"))))), (30, fl(*T.GRI, 1)), (31, NOT_METIN), (40, 1))))]
    for o in og:
        if o[0] != "S": g, kose = next((g, k) for g, k, x0, x1 in notu if x0 <= o[2] < x1); nt += parca(o, g, kose)
    for no, sema in ((102, 24), (106, SEMA)): ol.append(olay(notlar, no, [(1, notlar), (15, sema), (16, belge)], A))
    kap = pypdfium_kapak(os.path.join(T.KOK, "out", f"BEYAZ TAHTA - {konu}.pdf"))
    yol = os.path.join(T.KOK, "out", f"BEYAZ TAHTA - {konu}{AD_EKI}.goodnotes")
    with zipfile.ZipFile(yol + ".part", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("document.info.pb", ms((1, 4))); z.writestr("index.search.pb", b""); z.writestr("index.notes.pb", akis([ms((1, notlar), (2, "notes/" + notlar))]))
        z.writestr("notes/" + notlar, akis(nt)); z.writestr("index.events.pb", akis(ol)); z.writestr("thumbnail.jpg", kap)
        z.writestr("index.attachments.pb", akis([ms((1, a), (2, "attachments/" + a)) for a, _ in ek.values()])); z.writestr("schema.pb", ms((1, SEMA)))
        for a, pdf in ek.values(): z.writestr("attachments/" + a, pdf)
    os.replace(yol + ".part", yol); print(f"{yol}: {len(nt) // 2} öğe, {len(ek)} ek, resimler {kal}, {os.path.getsize(yol) / 1e6:.1f} MB"); return yol


def pypdfium_kapak(pdf):
    import pypdfium2
    p = pypdfium2.PdfDocument(pdf)[0]; b = io.BytesIO(); p.render(scale=500 / p.get_size()[0]).to_pil().convert("RGB").save(b, "JPEG", quality=80); return b.getvalue()


if __name__ == "__main__":
    for d in sys.argv[1:]: kur(d)
