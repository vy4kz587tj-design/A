# -*- coding: utf-8 -*-
"""Gerçek GoodNotes beyaz tahtası (.goodnotes). Yerleşim tahta.py ile birebir aynı; fark: her slayt ve soru sayfası tahtada ayrı,
taşınabilir bir PDF parçasıdır (vektör, yakınlaştırınca bozulmaz), zemin noktalı koyu tahtadır.

Dosya biçimi (kullanıcının GoodNotes'tan dışa aktardığı tahtalardan çözüldü): zip içinde uzunluk önekli protobuf kayıtları.
  index.events.pb   belge (30), tahta sayfası (54), sayfa adı (64), ek başına (6), not katmanı (102, 106)
  notes/<sayfa+1>   her parça iki kayıt: başlık + yer (sol üst, en-boy, merkez); tahtanın ortası 250000, 250000
  attachments/<id>  tek sayfalık PDF
Kullanıcıya ait klasör kimliği repoda değil: slides/ek/gn_klasor (yoksa alan yazılmaz).
Kullanım: python3 -I bin/gntahta.py <deste>   (önce bin/kitap.py <deste>)"""
import io, os, random, re, struct, sys, time, uuid, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pikepdf
from pikepdf import Array, Dictionary, Name
import fontkirp, proto as P, tahta as T

OLCEK = 927.6379 / T.EN                     # GoodNotes'un tahtaya koyduğu sayfa eni / dışa aktarılan PDF'teki en
ORTA = 250000.0
SABLON = "7E6CA4A6-7B89-57B5-84BF-FC9C3B4B7132"      # GoodNotes'un noktalı tahta şablonu
NOKTA = 0.4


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


def tek(src, i, tur, kutu, en=2000, q=80):
    """kitabın bir sayfası -> tek sayfalık PDF baytları. Ağır parçada yalnız fotoğraflar resme döner: yazı, fosfor ve harf kalıbı her zaman keskin kalır"""
    hafif = _tek(src, i, tur, kutu, False)
    if len(hafif) <= AGIR_EK: return hafif
    agir = _tek(src, i, tur, kutu, True, en, q); return agir if len(agir) < 0.9 * len(hafif) else hafif


def _tek(src, i, tur, kutu, resim, en=2000, q=80):
    d = pikepdf.new(); w, h = kutu[2] - kutu[0], kutu[3] - kutu[1]; pg = d.add_blank_page(page_size=(w, h))
    if tur in "SY":
        F = d.copy_foreign(T.slayt_formu(src.pages[i])[tur == "Y"]); ic = "/F Do"
        if resim and tur == "Y": F = resimle(d, F, w, h, en, q)
        elif resim:                                      # sarının altındaki slayt resim, üstündeki sarı kutu + harf kalıbı + notlar vektör
            x = F.Resources.XObject; ad = "/Ax" if "/Ax" in x else "/Yx"; x[ad] = resimle(d, x[ad], w, h, en, q)
    else:
        F = d.copy_foreign(src.pages[i].as_form_xobject()); ic = "%.4f %.4f %.4f rg 0 0 %.2f %.2f re f q 1 0 0 1 %.3f %.3f cm /F Do Q" % (*T.GRI, w, h, -kutu[0], -kutu[1])
        if resim: kesitle(d, F)
    buda(F, set()); pg.obj["/Resources"] = Dictionary(XObject=Dictionary(F=F)); pg.obj["/Contents"] = d.make_stream(ic.encode())
    return kaydet(fontkirp.kirp(d))


SINIR = 57_000_000     # .goodnotes toplamı bunu aşarsa yalnız fotoğraf yüklü parçalar kademeli küçülür (kullanıcının sınırı 60 MB)
AGIR_EK = 340_000      # bu boyutu aşan parçada (fotoğraf yüklü slayt) alttaki slayt resme çevrilir: .goodnotes telefona sığsın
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


def gri(w, h):
    d = pikepdf.new(); pg = d.add_blank_page(page_size=(w, h)); pg.obj["/Contents"] = d.make_stream(("%.4f %.4f %.4f rg 0 0 %.2f %.2f re f" % (*T.GRI, w, h)).encode()); return kaydet(d)


def kur(deste):
    ders, konu = P.DECKS[deste]; src = pikepdf.open(os.path.join(T.KOK, "out", f"{ders} - {konu}.pdf")); n = len(P.slaytlar(deste))
    kutu = [[float(v) for v in p.mediabox] for p in src.pages]; W, H, panolar, og = T.yerlesim([(k[2] - k[0], k[3] - k[1]) for k in kutu], n)
    og.sort(key=lambda o: "QKSY".index(o[0]))      # GoodNotes parçaları sırayla yüklüyor: sorular ve kartlar ilk gelsin, yalın slaytlar en son
    par = [(gri(w / 10, h / 10), x, y, w, h) for x, y, w, h in panolar] + [(tek(src, i, tur, kutu[i]), x, y, w, h) for tur, i, x, y, w, h in og]
    for en, q in ((1800, 76), (1600, 74), (1400, 72)):
        if sum(len(e[0]) for e in par) < SINIR: break
        k = len(panolar); par = par[:k] + [(tek(src, o[1], o[0], kutu[o[1]], en, q) if len(e[0]) > AGIR_EK // 2 else e[0], *e[1:]) for e, o in zip(par[k:], og)]
    r = random.Random(); r32 = lambda: r.getrandbits(32); belge, sayfa = kim(), uuid.uuid4().int & ~1; notlar = str(uuid.UUID(int=sayfa + 1)).upper(); sayfa = str(uuid.UUID(int=sayfa)).upper()
    ist = r.randrange(10 ** 18, 9 * 10 ** 18); t0 = time.time() * 1000; sn = [1700140000000 + r.randrange(10 ** 6)]; kl = os.path.join(T.KOK, "slides", "ek", "gn_klasor"); kl = open(kl).read().strip() if os.path.exists(kl) else None

    def olay(kime, no, govde, saat):      # saat: (zaman alanı, kimlik alanı, istemci alanı, sıra alanı)
        sn[0] += 1; ek = [(saat[0], ("d", t0 + sn[0] % 100000 / 50)), (saat[1], kim()), (saat[2], ist), (saat[3], sn[0])]
        return ms((1, kime), (no, ms(*sorted(govde + ek, key=lambda c: c[0]))))
    dg = lambda v, k=1: ms((1, v), (2, ms((1, k), (2, r32()))))
    A = (10, 11, 13, 14); ol = [
        olay(belge, 30, [(1, belge), (2, dg(f"BEYAZ TAHTA - {konu}")), (3, dg(kim())), (6, dg("P")), (7, dg(kl) if kl else None), (9, "auto"), (15, 4), (17, b""), (18, b""), (19, ms((2, ms((1, 1), (2, r32()))))), (20, 31)], A),
        olay(sayfa, 54, [(1, belge), (2, sayfa), (3, dg(SABLON)), (4, dg("4XfJ7")), (15, 31), (16, 1), (17, ms((1, ms((2, ms((1, fl(NOKTA, NOKTA, NOKTA, 1)), (2, fl(*T.ZEMIN, 1)))))), (2, ms((1, 1), (2, r32())))))], A),
        olay(sayfa, 64, [(1, belge), (2, sayfa), (3, dg("Tahta 1")), (15, 24)], A)]
    ek, nt, sira = [], [], 1000 + r.randrange(10 ** 5)
    for j, (pdf, x, y, w, h) in enumerate(par):
        e, a, z = kim(), kim(), r32(); ek.append((a, pdf)); x, y, w, h = ORTA + (x - W / 2) * OLCEK, ORTA + (y - H / 2) * OLCEK, w * OLCEK, h * OLCEK
        ol.append(olay(a, 6, [(1, a), (2, a), (5, len(pdf)), (6, belge), (12, b""), (16, 24)], (10, 11, 14, 15)))
        nt += [ms((1, e), (2, ms((2, z))), (4, a), (8, ist), (9, sira + j), (14, 5381), (16, 24)),
               ms((1, ms((1, e), (2, ms((1, fl(x, y)), (2, fl(w, h)))), (3, ms((1, fl(x + w / 2, y + h / 2)), (2, fl(w, h)))), (4, a), (6, 3), (15, ms((2, z))), (18, 24))))]
    for no in (102, 106): ol.append(olay(notlar, no, [(1, notlar), (15, 24), (16, belge)], A))
    kap = pypdfium_kapak(os.path.join(T.KOK, "out", f"BEYAZ TAHTA - {konu}.pdf"))
    yol = os.path.join(T.KOK, "out", f"BEYAZ TAHTA - {konu}.goodnotes")
    with zipfile.ZipFile(yol + ".part", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("document.info.pb", ms((1, 4))); z.writestr("index.search.pb", b""); z.writestr("index.notes.pb", akis([ms((1, notlar), (2, "notes/" + notlar))]))
        z.writestr("notes/" + notlar, akis(nt)); z.writestr("index.events.pb", akis(ol)); z.writestr("thumbnail.jpg", kap)
        z.writestr("index.attachments.pb", akis([ms((1, a), (2, "attachments/" + a)) for a, _ in ek])); z.writestr("schema.pb", ms((1, 31)))
        for a, pdf in ek: z.writestr("attachments/" + a, pdf)
    os.replace(yol + ".part", yol); print(f"{yol}: {len(ek)} parça, {os.path.getsize(yol) / 1e6:.1f} MB"); return yol


def pypdfium_kapak(pdf):
    import pypdfium2
    p = pypdfium2.PdfDocument(pdf)[0]; b = io.BytesIO(); p.render(scale=500 / p.get_size()[0]).to_pil().convert("RGB").save(b, "JPEG", quality=80); return b.getvalue()


if __name__ == "__main__":
    for d in sys.argv[1:]: kur(d)
