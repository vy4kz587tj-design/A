# -*- coding: utf-8 -*-
"""Slaytı resme çevirmeden (vektör) PDF'e gömer; yazı her yakınlaştırmada keskin kalır.
klasik.py reportlab'de slaytın yerine boş bir form (SL<sayfa>) çizer. gom(), PDF kaydedildikten sonra o formun içini
slaytın özgün sayfası + sarı fosfor + 4 renkli altçizgi ile doldurur. Form tek nesnedir: aynı slayt kaç soruda geçerse
geçsin PDF'te bir kez yer alır.
Fosfor: zemin renkliyse/koyuysa önce karışım modlarıyla beyaza çekilir, sonra Multiply ile sarı. Yazı koyu kalır.
Çok ağır sayfalar (binlerce küçük resim) telefonda takılır: onlar 300 dpi resim olarak girer."""
import os, sys, io, json, collections, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pikepdf
from pikepdf import Name, Dictionary, Array
from PIL import Image
import slss

AGIR = 1.2           # sn; 100 dpi'de bundan uzun çizilen slayt resim olarak girer
SARI = (1.0, 0.941, 0.0)
OLC = 10.0           # _line4 piksel tabanlı: 10 kat büyüt, sonra böl
SURE = os.path.join(slss.ROOT, "idx", "slsure"); os.makedirs(SURE, exist_ok=True)


class _Cizgi:
    """slss._line4'ün PIL yerine PDF komutu yazan kalemi"""
    def __init__(self, ph): self.ph = ph; self.op = []
    def line(self, xy, fill, width):
        x0, y, x1, _ = [v / OLC for v in xy]; w = width / OLC
        self.op.append("%.3f %.3f %.3f rg %.2f %.2f %.2f %.2f re f" % (
            *(v / 255 for v in fill), x0, self.ph - y - w / 2, x1 - x0, w))


def sureler(deck):
    """slayt başına çizim süresi (sn), önbellekli"""
    f = os.path.join(SURE, deck + ".json")
    if slss.taze(f, deck): return json.load(open(f))
    import time, pypdfium2
    pdf = pypdfium2.PdfDocument(os.path.join(slss.SLIDES, deck + ".pdf")); out = []
    for i in range(len(pdf)):
        t = time.time(); pdf[i].render(scale=100 / 72); out.append(round(time.time() - t, 3))
    json.dump(out, open(f, "w")); return out


def _ham(deck, p, dpi):
    r = subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(p), "-l", str(p), "-png", "-singlefile",
                        os.path.join(slss.SLIDES, deck + ".pdf"), "-"], capture_output=True)
    if r.stdout[:4] != b"\x89PNG":
        b = os.path.join(slss.IMG, f"_ham_{deck}_{p}_{os.getpid()}")
        subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(p), "-l", str(p), "-png", "-singlefile",
                        os.path.join(slss.SLIDES, deck + ".pdf"), b], check=True)
        im = Image.open(b + ".png").convert("RGB"); im.load(); os.remove(b + ".png"); return im
    return Image.open(io.BytesIO(r.stdout)).convert("RGB")


def _zemin(im, k, b):
    """satır kutusunun (zemin rengi 0-1, yazı zeminden açık mı?): zemin = en sık renk"""
    e = 0.3 * (b[3] - b[1])      # kısa kelimede zemin payı yetsin
    kut = im.crop((max(0, int((b[0] - e) * k)), int(b[1] * k), min(im.width, max(int((b[2] + e) * k), int(b[0] * k) + 4)), max(int(b[1] * k) + 2, int(b[3] * k))))
    px = list(kut.get_flattened_data()); say = collections.Counter((r >> 4, g >> 4, m >> 4) for r, g, m in px)
    en = say.most_common(1)[0][0]; gr = [v for v in px if (v[0] >> 4, v[1] >> 4, v[2] >> 4) == en]
    z = [sum(v[c] for v in gr) / len(gr) / 255 for c in range(3)]; lz = sum(z) / 3 * 255
    fark = [sum(v) / 3 - lz for v in px]; fark = [v for v in fark if abs(v) > 45]
    return z, bool(fark) and sum(fark) > 0


def _renk_kutusu(im, k, w):
    """OCR'ın kelime sandığı düz renkli kare (grafiğin renk anahtarı) mı? Fosforlanırsa rengi değişir, grafikle uyuşmaz"""
    dx, dy = 0.22 * (w["x1"] - w["x0"]), 0.22 * (w["bottom"] - w["top"])
    kut = im.crop((int((w["x0"] + dx) * k), int((w["top"] + dy) * k), max(int((w["x1"] - dx) * k), int((w["x0"] + dx) * k) + 2), max(int((w["bottom"] - dy) * k), int((w["top"] + dy) * k) + 2)))
    px = list(kut.get_flattened_data()); ort = [sum(v[c] for v in px) / len(px) for c in range(3)]
    return max(ort) - min(ort) > 60 and sum(max(abs(v[c] - ort[c]) for c in range(3)) < 30 for v in px) > 0.8 * len(px)


def _yazi_mi(w, ws, ort):
    """OCR'ın ok, çizim ya da simgeyi harf sandığı kelimeler elenir: harfsiz; ya da yanında benzer boyda kelime olmayan 1-2 harf / olağandışı uzun kısa kelime"""
    t = "".join(c for c in w["text"] if c.isalnum()); h = w["bottom"] - w["top"]
    if not t: return False
    if (len(t) <= 3 and h > 1.9 * ort) or (len(t) <= 2 and not t.isdigit()):
        return any(v is not w and len(v["text"].strip()) > 2 and 0.5 < (v["bottom"] - v["top"]) / h < 2 and min(v["bottom"], w["bottom"]) - max(v["top"], w["top"]) > 0.5 * min(h, v["bottom"] - v["top"]) and
                   -0.5 * h < max(v["x0"], w["x0"]) - min(v["x1"], w["x1"]) < 1.2 * h for v in ws)
    return True


def _renk_kirp(im, k, w):
    """OCR kelimesinin başına yapışmış renk karesini kutudan at"""
    y0, y1 = int((w["top"] + 0.25 * (w["bottom"] - w["top"])) * k), int((w["bottom"] - 0.25 * (w["bottom"] - w["top"])) * k) + 1; x = int(w["x0"] * k); son = int((w["x0"] + 1.3 * (w["bottom"] - w["top"])) * k); n = 0
    while x + n < min(son, im.width - 1):
        px = list(im.crop((x + n, y0, x + n + 1, y1)).get_flattened_data()); ort = [sum(v[c] for v in px) / len(px) for c in range(3)]
        if max(ort) - min(ort) < 60 or any(max(abs(v[c] - ort[c]) for c in range(3)) > 40 for v in px): break
        n += 1
    return dict(w, x0=w["x0"] + (n + 2) / k) if n >= 3 else w


def isaret(deck, p, im=None):
    """fosfor + altçizgi PDF komutları (nokta, sol-alt köken). Zemin beyaz değilse önce beyaza çekilir:
    açık yazı/koyu zemin → Difference ile terslenir; sonra ColorDodge (kaynak = 1 - zemin); en son sarı Multiply."""
    pw, ph, ws = slss.words(deck)[p - 1]
    if p in slss.ocr_sayfa(deck) and len(ws) < 25: return ""      # resimdeki tek tük yazı (site adı, etiket) fosforlanmaz
    ws = [w for w in ws if not (w["text"].strip().isdigit() and (w["x0"] > 0.8 * pw or w["top"] > 0.9 * ph) and (w["top"] < 0.25 * ph or w["top"] > 0.85 * ph))]
    if not ws: return ""
    im = im or _ham(deck, p, 72); k = im.width / pw
    if p in slss.ocr_sayfa(deck):
        uz = sorted(w["bottom"] - w["top"] for w in ws if len(w["text"].strip()) > 3) or [12]; ort = uz[len(uz) // 2]
        ws = [w for w in ws if _yazi_mi(w, ws, ort)]
        ws = [_renk_kirp(im, k, w) for w in ws if len(w["text"].strip()) > 4 or not _renk_kutusu(im, k, w)]
    if not ws: return ""
    sar, ter, bey = [], [], []
    for x0, y0, x1, y1 in slss._segments(ws, 1.0):
        hp = 0.10 * (y1 - y0); b = (x0 - hp, y0 - hp * 0.5, x1 + hp, y1)
        r = "%.2f %.2f %.2f %.2f re" % (b[0], ph - b[3], b[2] - b[0], b[3] - b[1]); sar.append(r)
        z, ters = _zemin(im, k, b)
        if ters: ter.append(r); z = [1 - v for v in z]
        if min(z) < 0.97: bey.append("%.3f %.3f %.3f rg %s f" % (*(1 - max(v, 0.06) for v in z), r))
    d = _Cizgi(ph); slss._line4(d, ws, OLC, ince=p in slss.ocr_sayfa(deck))
    out = ["q"]
    if ter: out += ["/GSf gs 1 1 1 rg"] + [r + " f" for r in ter]
    if bey: out += ["/GSd gs"] + bey
    out += ["/GSm gs", "%.3f %.3f %.3f rg" % SARI] + [r + " f" for r in sar] + ["/GSn gs", *d.op, "Q"]
    return "\n".join(out)


def _resim_form(dst, deck, p, pw, ph, dpi=300):
    im = _ham(deck, p, dpi); buf = io.BytesIO()
    im.save(buf, "JPEG", quality=92, subsampling=0, optimize=True)
    x = dst.make_stream(buf.getvalue()); x.Type = Name.XObject; x.Subtype = Name.Image
    x.Width, x.Height, x.BitsPerComponent, x.ColorSpace, x.Filter = im.width, im.height, 8, Name.DeviceRGB, Name.DCTDecode
    return x, "q %.3f 0 0 %.3f 0 0 cm /Fx Do Q" % (pw, ph)


def _isaret_is(a): return a[1], isaret(*a)

def isaretler(deck, ps):
    """sayfaların işaret komutları; paralel hesaplanır, slayt ya da kod değişene dek idx/isaret/ önbelleğinden gelir"""
    import concurrent.futures as cf
    kl = os.path.join(slss.ROOT, "idx", "isaret"); os.makedirs(kl, exist_ok=True); f = os.path.join(kl, deck + ".json")
    iz = [int(os.path.getmtime(x)) for x in (os.path.join(slss.SLIDES, deck + ".pdf"), __file__, slss.__file__)]
    try: d = json.load(open(f)); d = d if d.get("iz") == iz else {}
    except Exception: d = {}
    d.setdefault("iz", iz); eks = [p for p in ps if str(p) not in d]
    if eks:
        slss.words(deck); slss.ocr_sayfa(deck)
        with cf.ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as ex:
            for p, t in ex.map(_isaret_is, [(deck, p) for p in eks], chunksize=4): d[str(p)] = t
        json.dump(d, open(f, "w"))
    return {p: d[str(p)] for p in ps}


def gom(yol, deck, cikti=None, on="SL"):
    """reportlab PDF'indeki boş SL<p> formlarını gerçek slaytla doldur"""
    dst = pikepdf.open(yol, allow_overwriting_input=True)
    src = pikepdf.open(os.path.join(slss.SLIDES, deck + ".pdf"))
    if any(pg.obj.get("/Annots") for pg in src.pages):   # sayfaya eklenmiş el yazısı/kalem notları da görünsün
        try: src.generate_appearance_streams(); src.flatten_annotations()
        except Exception as e: print("not düzleştirme:", e)
    form = {}
    for pg in dst.pages:
        for ad, ob in (pg.obj.get("/Resources", Dictionary()).get("/XObject", Dictionary()) or {}).items():
            if ad.startswith("/FormXob." + on): form[int(ad.split(on)[-1])] = ob
    sn = sureler(deck); agir = []; isa = isaretler(deck, sorted(form))
    for p, ob in sorted(form.items()):
        pw, ph, _ = slss.words(deck)[p - 1]; sp = src.pages[p - 1]
        if sn[p - 1] > AGIR:
            fx, ic = _resim_form(dst, deck, p, pw, ph); agir.append(p)
        else:
            mb = [float(v) for v in sp.trimbox]
            fx = dst.copy_foreign(sp.as_form_xobject())
            ic = "q 1 0 0 1 %.3f %.3f cm /Fx Do Q" % (-mb[0], -mb[1])
        yal = dst.make_stream(("q 1 1 1 rg 0 0 %.3f %.3f re f Q\n" % (pw, ph) + ic).encode())       # yalın slayt (beyaz tahtanın orta panosu da bunu kullanır)
        yal.Type = Name.XObject; yal.Subtype = Name.Form; yal.BBox = Array([0, 0, pw, ph]); yal.Resources = Dictionary(XObject=Dictionary(Fx=fx))
        ob.write(("/Yx Do\n" + isa[p]).encode())
        ob["/BBox"] = Array([0, 0, pw, ph])
        ob["/Resources"] = Dictionary(XObject=Dictionary(Yx=yal), ExtGState=Dictionary(
            GSd=Dictionary(Type=Name.ExtGState, BM=Name.ColorDodge), GSf=Dictionary(Type=Name.ExtGState, BM=Name.Difference), GSm=Dictionary(Type=Name.ExtGState, BM=Name.Multiply),
            GSn=Dictionary(Type=Name.ExtGState, BM=Name.Normal)))
    dst.save(cikti or yol, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    return len(form), agir


if __name__ == "__main__":
    for d in sys.argv[1:]:
        s = sureler(d); print(d, len(s), "slayt | en ağır:", sorted(((v, i + 1) for i, v in enumerate(s)), reverse=True)[:5])
