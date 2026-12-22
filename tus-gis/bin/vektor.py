# -*- coding: utf-8 -*-
"""Slaytı resme çevirmeden (vektör) PDF'e gömer; yazı her yakınlaştırmada keskin kalır.
klasik.py reportlab'de slaytın yerine boş bir form (SL<sayfa>) çizer. gom(), PDF kaydedildikten sonra o formun içini
slaytın özgün sayfası + sarı fosfor + 4 renkli altçizgi ile doldurur. Form tek nesnedir: aynı slayt kaç soruda geçerse
geçsin PDF'te bir kez yer alır.
Fosfor: zemin renkliyse/koyuysa önce karışım modlarıyla beyaza çekilir, sonra Multiply ile sarı. Yazı koyu kalır.
Çok ağır sayfalar (binlerce küçük resim) telefonda takılır: onlar 300 dpi resim olarak girer."""
import os, re, sys, io, json, collections, subprocess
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


_lum = lambda c: 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def _zemin(im, k, b, ic=()):
    """satır kutusunun (zemin rengi 0-1, yazı zeminden açık mı?): zemin = kelime kutuları dışındaki en sık renk.
    Yön kararı kelime kutularının içi ile dışının ortalamasından gelir: satırı kesen parlak çizgi ya da
    bandın yanındaki koyu zemin, koyu yazılı satırı ters çevirmesin."""
    e = 0.3 * (b[3] - b[1])
    x0 = max(0, int((b[0] - e) * k)); y0 = int(b[1] * k)
    x1 = min(im.width, max(int((b[2] + e) * k), int(b[0] * k) + 4)); y1 = max(int(b[1] * k) + 2, int(b[3] * k))
    kut = im.crop((x0, y0, x1, y1)); w = kut.width
    px = list(kut.get_flattened_data())
    kut_ic = []
    for q in ic:
        kut_ic.append((max(0, int(q["x0"] * k) - x0), max(0, int(q["top"] * k) - y0),
                       min(w, int(q["x1"] * k) + 1 - x0), min(kut.height, int(q["bottom"] * k) + 1 - y0)))
    def icinde(i):
        cx, cy = i % w, i // w
        return any(a0 <= cx < a1 and b0 <= cy < b1 for a0, b0, a1, b1 in kut_ic)
    yaz = [v for i, v in enumerate(px) if icinde(i)] if kut_ic else []
    hav = yaz if len(yaz) >= 8 else px           # zemin, yazının durduğu kutulardan ölçülür: satırdan geniş
    say = collections.Counter((r >> 4, g >> 4, m >> 4) for r, g, m in hav)      # kutuda yazı azınlık, zemin çoğunluk
    en = say.most_common(1)[0][0]; gr = [v for v in hav if (v[0] >> 4, v[1] >> 4, v[2] >> 4) == en]
    z = [sum(v[c] for v in gr) / len(gr) / 255 for c in range(3)]; ly = _lum([255 * v for v in z])
    if len(yaz) >= 8:
        # yazının rengi: zeminden ayrışan piksellerin en sık rengi (satırı kesen birkaç parlak çizgi azınlıkta kalır)
        ay = [v for v in yaz if abs(_lum(v) - ly) > 45]
        if len(ay) >= 8:
            s2 = collections.Counter((r >> 4, g >> 4, m >> 4) for r, g, m in ay).most_common(1)[0][0]
            g2 = [v for v in ay if (v[0] >> 4, v[1] >> 4, v[2] >> 4) == s2]
            return z, sum(_lum(v) for v in g2) / len(g2) > ly
    fark = [_lum(v) - ly for v in px]; fark = [v for v in fark if abs(v) > 45]
    return z, sum(1 for v in fark if v > 0) > sum(1 for v in fark if v < 0)


def _zemin_koyu(im, k, b):
    """fotoğraf/şema üstündeki KOYU yazının zemini: doku yüzünden en sık renk yazının kendisi çıkabilir → parlak yarının ortalaması"""
    e = 0.3 * (b[3] - b[1]); kut = im.crop((max(0, int((b[0] - e) * k)), int(b[1] * k), min(im.width, int((b[2] + e) * k) + 2), max(int(b[1] * k) + 2, int(b[3] * k))))
    px = sorted(kut.get_flattened_data(), key=sum); n = len(px); gr = px[int(.6 * n):int(.88 * n) + 1]
    return [sum(v[c] for v in gr) / len(gr) / 255 for c in range(3)]


YAK = 0.3            # ColorBurn kaynağı: küçüldükçe soluk yazı koyulaşır, beyaz zemin beyaz kalır
def _soluk(im, k, w, z, ters):
    """sarının altında okunmayacak kadar açık renkli kelime mi (turuncu, sarı, açık gri)? Zemini beyaza çekilmiş ve sarıyla çarpılmış hâli benzetilir"""
    if not any(c.isalnum() for c in w["text"]): return False
    px = list(im.crop((max(0, int(w["x0"] * k)), max(0, int(w["top"] * k)), min(im.width, int(w["x1"] * k) + 1), min(im.height, int(w["bottom"] * k) + 1))).get_flattened_data())
    if not px: return False
    par = lambda c: [min(1, (1 - v / 255 if ters else v / 255) / max(q, 0.06)) for v, q in zip(c, z)]
    L = lambda c: 0.2126 * (c[0] * SARI[0]) ** 2.2 + 0.7152 * (c[1] * SARI[1]) ** 2.2
    return (L((1, 1)) + 0.05) / (sorted(L(par(c)) for c in px)[int(0.03 * len(px))] + 0.05) < 2.2


def _daralt(im, k, w, ort):
    """OCR kutusu yanındaki çizimi de almışsa (olağandışı yüksek) yazının durduğu şeride indir: koyu piksel taşıyan sütunu en çok olan pencere"""
    h = w["bottom"] - w["top"]
    if h < 1.45 * ort: return w
    x0, y0, x1, y1 = int(w["x0"] * k), int(w["top"] * k), int(w["x1"] * k) + 1, int(w["bottom"] * k) + 1; g = im.crop((x0, y0, x1, y1)).convert("L"); en, boy = g.size; v = list(g.get_flattened_data())
    H = max(3, int(1.1 * ort * k)); es = min(90, sorted(v)[len(v) // 2] * 0.6); sat = [{c for c in range(en) if v[r * en + c] < es} for r in range(boy)]
    iyi = max(range(max(1, boy - H + 1)), key=lambda r: (len(set().union(*sat[r:r + H])), sum(len(q) for q in sat[r:r + H])))
    return dict(w, top=w["top"] + iyi / k, bottom=min(w["bottom"], w["top"] + (iyi + H) / k))


def _tamamla(im, k, ws, yerel):
    """OCR'ın satırda okuyamadığı kelimeler: okunan parçanın iki yanında, aynı satır şeridinde süren harf boyundaki koyu lekeler de yazıdır.
    İnce çizgi (etiket oku) ya da şeridin dışına taşan leke (çizim, çerçeve) görülünce durulur."""
    g = im.convert("L"); W, H = g.size; px = g.load(); ek = []
    for p in slss._parcalar(ws):
        if not any(w["d"] for w in p): continue
        hs = sorted(w["bottom"] - w["top"] for w in p); h = hs[len(hs) // 2] * k; y1 = sorted(w["bottom"] for w in p)[len(p) // 2] * k; y0 = min(sorted(w["top"] for w in p)[len(p) // 2] * k, y1 - .8 * h); t = .3 * h
        for w in p:
            if (w["bottom"] - w["top"]) * k < .75 * h: w["top"], w["bottom"] = min(w["top"], y0 / k), max(w["bottom"], y1 / k)      # yalnız x-yüksekliğini alan kutu satır boyuna çekilir
        a, b = max(0, int(y0 - t)), min(H - 1, int(y1 + t)); X0, X1 = int(p[0]["x0"] * k), int(p[-1]["x1"] * k)
        ic = sorted(px[x, y] for x in range(max(0, X0), min(W, X1), 2) for y in range(int(y0), min(H, int(y1)), 2)); es = .62 * (ic[int(.8 * len(ic))] if ic else 255)
        eng = [(int(w["x0"] * k), int(w["x1"] * k)) for w in list(ws) + list(yerel) if w not in p and min(w["bottom"] * k, y1) - max(w["top"] * k, y0) > .3 * h]
        for yon, x in ((1, X1), (-1, X0)):
            son, bos, run = x, 0, None
            while 0 < x + yon < W - 1 and abs(x - son) < 14 * h:
                x += yon
                if any(u <= x <= v for u, v in eng): son = x if run is None and bos < .7 * h else son; break
                sut = [y for y in range(a, b + 1) if px[x, y] < es]
                if sut: run = (min(sut), max(sut)) if run is None else (min(run[0], *sut), max(run[1], *sut)); bos = 0 if run else bos; continue
                if run is not None:                 # leke bitti: harf mi?
                    if run[0] <= a or run[1] >= b: break
                    if run[1] - run[0] >= .3 * h: son = x
                    elif abs(x - son) > .9 * h: break
                    run = None
                bos += 1
                if bos > .55 * h: break
            if abs(son - (X1 if yon > 0 else X0)) > .35 * h:
                u, v = sorted((son, X1 if yon > 0 else X0)); ek.append({"text": "yazı", "x0": u / k, "x1": v / k, "top": y0 / k, "bottom": y1 / k, "c": 60, "n": 1, "d": 1})
    return ws + ek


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


def _ocr_temiz(im, k, ws):
    """OCR kelimelerinden çizim, ok ve renk karelerini at; elle verilen kutulara (qb/ekyazi.json) dokunma"""
    el = [w for w in ws if w.get("e")]; ws = [w for w in ws if not w.get("e")]
    uz = sorted(w["bottom"] - w["top"] for w in ws if len(w["text"].strip()) > 3) or [12]; ort = uz[len(uz) // 2]
    ws = [w for w in ws if _yazi_mi(w, ws, ort)]
    if ws and "d" in ws[0]: ws = [_daralt(im, k, w, ort) for w in ws]
    return [_renk_kirp(im, k, w) for w in ws if len(w["text"].strip()) > 4 or not _renk_kutusu(im, k, w)] + el


SITE = re.compile(r"www|https?:|\.(com|org|net|gov)|^\d+$", re.I)
def isaret(deck, p, im=None):
    """fosfor + altçizgi PDF komutları (nokta, sol-alt köken). Zemin beyaz değilse önce beyaza çekilir:
    açık yazı/koyu zemin → Difference ile terslenir; sonra ColorDodge (kaynak = 1 - zemin); açık renkli kelime ColorBurn ile koyulaşır; en son sarı Multiply."""
    pw, ph, ws = slss.words(deck)[p - 1]; oc = p in slss.ocr_sayfa(deck)
    ws = [w for w in ws if not slss.sayfa_no(w, pw, ph)]
    rz = slss.resim_yazi(deck).get(p, [])
    if oc and (rz or len(ws) < 25):      # görsel slayt: başlık gibi gerçek yazı PDF'in kendi katmanından (yeri kesin), resim içi yazı çok okumalı rz'den; tek tük site adı fosforlanmaz
        ws = [w for w in slss.katman(os.path.join(slss.SLIDES, deck + ".pdf"))[p - 1][2] if not slss.sayfa_no(w, pw, ph) and not SITE.search(w["text"])]; oc = False
        kes = lambda w, v: max(0, min(w["x1"], v["x1"]) - max(w["x0"], v["x0"])) * max(0, min(w["bottom"], v["bottom"]) - max(w["top"], v["top"]))
        im = im or _ham(deck, p, 72); ws = [w for w in ws if slss.gorunur(im, im.width / pw, w, ws)]
        rz = [w for w in rz if not any(kes(w, v) > 0.15 * (w["x1"] - w["x0"]) * (w["bottom"] - w["top"]) for v in ws)]
    if not ws and not rz: return ""
    im = im or _ham(deck, p, 72); k = im.width / pw
    if rz: im2 = _ham(deck, p, 144); rz = [dict(w) for w in rz]; rz = _tamamla(im2, im2.width / pw, _ocr_temiz(im2, im2.width / pw, rz), ws)
    if oc and ws: ws = _ocr_temiz(im, k, ws)
    sar, ter, bey, yak = [], [], [], []; d = _Cizgi(ph); im3 = _ham(deck, p, 144) if ws and not oc else None
    for grup, ince in ((ws, oc), (rz, True)):
        if not grup: continue
        for x0, y0, x1, y1 in slss._segments(grup, 1.0):
            ic = [w for w in grup if x0 <= (w["x0"] + w["x1"]) / 2 <= x1 and y0 <= (w["top"] + w["bottom"]) / 2 <= y1]
            if not any(c.isalnum() for w in ic for c in w["text"]): grup = [w for w in grup if w not in ic]; continue      # yazıdan uzakta tek başına duran madde işareti çizilmez
            hp = 0.10 * (y1 - y0); b = (x0 - hp, y0 - hp * 0.5, x1 + hp, y1)
            r = "%.2f %.2f %.2f %.2f re" % (b[0], ph - b[3], b[2] - b[0], b[3] - b[1]); sar.append(r)
            if grup is rz and any(w["d"] and x0 <= (w["x0"] + w["x1"]) / 2 <= x1 and y0 <= (w["top"] + w["bottom"]) / 2 <= y1 for w in rz): z, ters = _zemin_koyu(im2, im2.width / pw, b), False
            else: z, ters = _zemin(im, k, b, ic)
            if ters: ter.append(r); z = [1 - v for v in z]
            if min(z) < 0.97: bey.append("%.3f %.3f %.3f rg %s f" % (*(1 - max(v, 0.06) for v in z), r))
            if im3 and grup is ws: yak += ["%.2f %.2f %.2f %.2f re" % (w["x0"] - 0.4, ph - w["bottom"], w["x1"] - w["x0"] + 0.8, w["bottom"] - w["top"]) for w in ic if _soluk(im3, im3.width / pw, w, z, ters)]
        slss._line4(d, grup, OLC, ince=ince)
    if not sar: return ""
    out = ["q"]
    if ter: out += ["/GSf gs 1 1 1 rg"] + [r + " f" for r in ter]
    if bey: out += ["/GSd gs"] + bey
    if yak: out += ["/GSb gs %.2f %.2f %.2f rg" % (YAK, YAK, YAK)] + [r + " f" for r in yak]
    out += ["/GSm gs", "%.3f %.3f %.3f rg" % SARI] + [r + " f" for r in sar] + ["/GSn gs", *d.op, "Q"]
    return "\n".join(out)


def _resim_form(dst, deck, p, pw, ph, dpi=300):
    im = _ham(deck, p, dpi); buf = io.BytesIO()
    im.save(buf, "JPEG", quality=92, subsampling=0, optimize=True)
    x = dst.make_stream(buf.getvalue()); x.Type = Name.XObject; x.Subtype = Name.Image
    x.Width, x.Height, x.BitsPerComponent, x.ColorSpace, x.Filter = im.width, im.height, 8, Name.DeviceRGB, Name.DCTDecode
    return x, "q %.3f 0 0 %.3f 0 0 cm /Fx Do Q" % (pw, ph)


def sade(src, sp):
    """sayfada görünmeyen çizimleri at (True: değişti). Uzun sayfadan bölünmüş PDF'lerde her sayfa bütün slaytların resim ve yazısını taşıyor, boş kırpma
    alanıyla gizliyor (k1_mb_konak2: yazı slaytı 1,5 MB resim). Görünüm değişmez; dosya küçülür, açılış hızlanır"""
    mb = [float(v) for v in sp.mediabox]; ky = sp.obj.get("/Resources"); xo = (ky.get("/XObject") if ky is not None else None) or {}
    try: ops = list(pikepdf.parse_content_stream(sp))
    except Exception: return False
    car = lambda m, n: (m[0] * n[0] + m[1] * n[2], m[0] * n[1] + m[1] * n[3], m[2] * n[0] + m[3] * n[2], m[2] * n[1] + m[3] * n[3], m[4] * n[0] + m[5] * n[2] + n[4], m[4] * n[1] + m[5] * n[3] + n[5])
    nok = lambda m, x, y: (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])
    kes = lambda a, b: (max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3]))
    bos = lambda k: k[2] - k[0] < 0.01 or k[3] - k[1] < 0.01
    kutu = lambda P: (min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P))
    cik, yig = [], []; m = (1, 0, 0, 1, 0, 0); kl = tuple(mb); yol = []; w = False; at = None; ats = 0; den = []
    for o in ops:
        op = str(o.operator); v = o.operands
        if at is not None:                       # kırpma alanı boş: eşleşen Q'ya kadar hiçbir şey görünmez
            ats += 1
            if op == "q": at += 1
            elif op == "Q":
                if at == 0: at = None; cik += den; den = []; m, kl = yig.pop(); cik.append(o); yol = []
                else: at -= 1
            elif op in ("BDC", "BMC"): den.append(o)      # etiket ayraçlarının dengesi korunur
            elif op == "EMC":
                if den and str(den[-1].operator) != "EMC": den.pop()
                else: den.append(o)
            continue
        if op == "q": yig.append((m, kl))
        elif op == "Q": m, kl = yig.pop() if yig else (m, kl)
        elif op == "cm": m = car([float(x) for x in v], m)
        elif op == "re": x, y, e, b = (float(q) for q in v); yol += [nok(m, *p) for p in ((x, y), (x + e, y), (x, y + b), (x + e, y + b))]
        elif op in ("m", "l", "c", "v", "y"): s = [float(q) for q in v]; yol += [nok(m, s[i], s[i + 1]) for i in range(0, len(s), 2)]
        elif op in ("W", "W*"): w = True
        elif op in ("n", "f", "F", "f*", "S", "s", "B", "B*", "b", "b*"):
            if w: kl = kes(kl, kutu(yol)) if yol else (0, 0, 0, 0)
            yol = []; w = False
            if yig and bos(kl): cik.append(o); at = 0; continue
        elif op == "Do" and v:
            x = xo.get(str(v[0]))
            if x is not None and x.get("/Subtype") == "/Image" and bos(kes(kl, kutu([nok(m, a, b) for a in (0, 1) for b in (0, 1)]))): ats += 1; continue
        cik.append(o)
    if not ats: return False
    c = pikepdf.unparse_content_stream(cik); sp.obj["/Contents"] = src.make_stream(c)
    ad = {str(o.operands[0]) for o in cik if str(o.operator) == "Do"}
    if xo: sp.obj["/Resources"] = Dictionary({**dict(ky.items()), "/XObject": Dictionary({k: x for k, x in xo.items() if k in ad})})
    return True


def _isaret_is(a): return a[1], isaret(*a)

def isaretler(deck, ps):
    """sayfaların işaret komutları; paralel hesaplanır, slayt ya da kod değişene dek idx/isaret/ önbelleğinden gelir"""
    import concurrent.futures as cf
    kl = os.path.join(slss.ROOT, "idx", "isaret"); os.makedirs(kl, exist_ok=True); f = os.path.join(kl, deck + ".json")
    iz = [int(os.path.getmtime(x)) if os.path.exists(x) else 0 for x in (os.path.join(slss.SLIDES, deck + ".pdf"), __file__, slss.__file__, os.path.join(slss.ROOT, "qb", "ekyazi.json"))]
    try: d = json.load(open(f)); d = d if d.get("iz") == iz else {}
    except Exception: d = {}
    d.setdefault("iz", iz); eks = [p for p in ps if str(p) not in d]
    if eks:
        slss.words(deck); slss.ocr_sayfa(deck); slss.resim_yazi(deck)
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
            sade(src, sp); mb = [float(v) for v in sp.trimbox]
            fx = dst.copy_foreign(sp.as_form_xobject())
            ic = "q 1 0 0 1 %.3f %.3f cm /Fx Do Q" % (-mb[0], -mb[1])
        yal = dst.make_stream(("q 1 1 1 rg 0 0 %.3f %.3f re f Q\n" % (pw, ph) + ic).encode())       # yalın slayt (beyaz tahtanın orta panosu da bunu kullanır)
        yal.Type = Name.XObject; yal.Subtype = Name.Form; yal.BBox = Array([0, 0, pw, ph]); yal.Resources = Dictionary(XObject=Dictionary(Fx=fx))
        ob.write(("/Yx Do\n" + isa[p]).encode())
        ob["/BBox"] = Array([0, 0, pw, ph])
        ob["/Resources"] = Dictionary(XObject=Dictionary(Yx=yal), ExtGState=Dictionary(
            GSb=Dictionary(Type=Name.ExtGState, BM=Name.ColorBurn), GSd=Dictionary(Type=Name.ExtGState, BM=Name.ColorDodge), GSf=Dictionary(Type=Name.ExtGState, BM=Name.Difference), GSm=Dictionary(Type=Name.ExtGState, BM=Name.Multiply),
            GSn=Dictionary(Type=Name.ExtGState, BM=Name.Normal)))
    dst.save(cikti or yol, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    return len(form), agir


if __name__ == "__main__":
    for d in sys.argv[1:]:
        s = sureler(d); print(d, len(s), "slayt | en ağır:", sorted(((v, i + 1) for i, v in enumerate(s)), reverse=True)[:5])
