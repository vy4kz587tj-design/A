# -*- coding: utf-8 -*-
"""Slaytı resme çevirmeden (vektör) PDF'e gömer; yazı her yakınlaştırmada keskin kalır.
klasik.py reportlab'de slaytın yerine boş bir form (SL<sayfa>) çizer. gom(), PDF kaydedildikten sonra o formun içini
slaytın özgün sayfası + sarı fosfor + 4 renkli altçizgi ile doldurur. Form tek nesnedir: aynı slayt kaç soruda geçerse
geçsin PDF'te bir kez yer alır.
Fosfor iki aşamada kurulur. (1) isaret(): zemin renkliyse/koyuysa karışım modlarıyla beyaza çekilir, yazı koyu kalır; bu hâl yalnız ara görüntüde kullanılır.
(2) pisir(): ara görüntüdeki harfler yüksek çözünürlükte kalıba alınır; dosyaya düz sarı kutu + altçizgi + harf kalıbı yazılır, karışım modu YOKTUR.
Neden: slayt tahtaya ya da soru kesitine küçültülüp konunca poppler, pdfium ve telefonlar karışım modlarını farklı çiziyor, koyu zeminli slaytların yazısı siliniyordu.
Çok ağır sayfalar (binlerce küçük resim) telefonda takılır: onlar 300 dpi resim olarak girer."""
import os, re, sys, io, json, collections, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pikepdf
from pikepdf import Name, Dictionary, Array
from PIL import Image
from scipy import ndimage
import oge, slss

AGIR = 1.2           # sn; 100 dpi'de bundan uzun çizilen slayt resim olarak girer
SARI = (1.0, 0.941, 0.0)
# basılı tablosunun üstü el yazısıyla kapatılmış sayfalar: slayt olarak durur, sarı fosfor ve altçizgi almaz
EL_YAZISI = {"k1_hi_hemato": {23}, "k1_em_kalpgel": {46}}
# kullanıcının slayta yapıştırdığı not kartı ve ekran görüntüsü (nokta, üst-sol köken): not olduğu için üstüne sarı ve altçizgi gelmez
NOT_KUTU = {"k1_mb_konak2": {50: [(412, 498, 441, 538)]}, "k1_bf_dolasimdin": {60: [(278, 375, 305, 440)], 81: [(190, 110, 300, 170), (160, 298, 306, 362)]}, "k1_fz_kalpkas": {12: [(0, 0, 384, 540)], 29: [(488, 464, 558, 490)]}, "k1_fz_kalpkas2": {21: [(488, 464, 558, 490)]}, "k1_fz_duzen": {17: [(538, 252, 650, 290)]}, "k1_fz_arterbasinc": {27: [(240, 285, 350, 307)]}, "k1_bf_biyoelektrik": {38: [(405.2, 212.4, 487, 231.6)], 43: [(785, 200, 815, 240)]}, "k1_bf_kalpelektrik": {27: [(290, 62, 448, 243)], 28: [(326, 175, 586, 369)], 29: [(262, 125, 472, 349)], 30: [(310, 163, 410, 376)]}, "k1_fz_ekg": {50: [(520, 395, 640, 520)], 59: [(741, 283, 780, 320)]}}
SEKME = {d: (609, 0, 665, 88) for d in ("k1_mb_konak1", "k1_mb_konak2", "k1_mb_mikrobiyota1", "k1_mb_mikrobiyota2", "k1_mb_coryne", "k1_mb_bacillus")}      # köşedeki renkli sayfa numarası sekmesi: sarı almaz
OLC = 10.0           # _line4 piksel tabanlı: 10 kat büyüt, sonra böl
SURE = os.path.join(slss.ROOT, "idx", "slsure"); os.makedirs(SURE, exist_ok=True)


class _Cizgi:
    """slss._line4'ün PIL yerine PDF komutu yazan kalemi"""
    def __init__(self): self.op = []
    def line(self, xy, fill, width):
        x0, y, x1, _ = [v / OLC for v in xy]; w = width / OLC
        self.op.append((x0, y - w / 2, x1, y + w / 2, fill))


def sureler(deck):
    """slayt başına çizim süresi (sn), önbellekli"""
    f = os.path.join(SURE, deck + ".json")
    if slss.taze(f, deck): return json.load(open(f))
    import time, pypdfium2
    pdf = pypdfium2.PdfDocument(os.path.join(slss.SLIDES, deck + ".pdf")); out = []
    for i in range(len(pdf)):
        t = time.time(); pdf[i].render(scale=100 / 72); out.append(round(time.time() - t, 3))
    json.dump(out, open(f, "w")); return out


def _ham(deck, p, dpi, olcum=False):
    """slaytın görüntüsü; olcum: kalem izleri çıkarılmış kopyadan (üstünden geçen kırmızı kalem yazının rengi sanılıyordu)"""
    src = os.path.join(slss.SLIDES, deck + ".pdf"); src = slss.ocr_kaynak(src) if olcum else src
    r = subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(p), "-l", str(p), "-png", "-singlefile", src, "-"], capture_output=True)
    if r.stdout[:4] != b"\x89PNG":
        b = os.path.join(slss.IMG, f"_ham_{deck}_{p}_{os.getpid()}")
        subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(p), "-l", str(p), "-png", "-singlefile", src, b], check=True)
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
_isik = lambda c: 0.2126 * (c[..., 0] * SARI[0]) ** 2.2 + 0.7152 * (c[..., 1] * SARI[1]) ** 2.2      # sarıyla çarpılmış rengin parlaklığı
_GRI = np.array([0.3, 0.59, 0.11], np.float32)      # PDF Saturation karışımının parlaklığı
_AK = 0.2126 * SARI[0] ** 2.2 + 0.7152 * SARI[1] ** 2.2 + 0.05


def _kirp(A, k, w, pay=0):
    """görüntü dizisinden (0-1) kelime kutusu"""
    return A[max(0, int(w["top"] * k)):int(w["bottom"] * k) + 1, max(0, int((w["x0"] - pay) * k)):max(0, int((w["x1"] + pay) * k) + 1)]


TABAN = 0.02         # beyaza çekilebilen en koyu zemin kanalı: ColorDodge böleni bunun altına inmez
OLU = 0.045          # bundan koyu kanal beyaza çekilince gürültüsü de büyür: o yön kullanılmaz
FARK = 0.85          # zeminden fark yolunda zeminin payı (renk geçişi, JPEG lekesi)


def _soluk(A, k, w, z, ters, esik=4.5):
    """kelimenin sarının altındaki hâlini benzetir → (önce griye çevrilsin mi, ColorBurn kaynağı ya da None, sonuçtaki karşıtlık; 2'nin altı okunmaz).
    ters: 0 düz, 1 terslenmiş (z de terslenmiş verilir), 2 zeminden fark. Yazının çoğunluk rengine bakılır ('0:' içindeki siyah iki nokta turuncu sıfırı gizlemesin)"""
    if not any(c.isalnum() for c in w["text"]): return False, None, 9.0
    K = _kirp(A, k, w); z = np.asarray(z, np.float32); olu = z < OLU
    if len(K) < 5 or K.shape[1] < 3: return False, None, 9.0
    if ters == 2: P = np.minimum(1, (1 - np.abs(K - z)) / FARK); olu = np.zeros(3, bool)
    else: P = np.minimum(1, (1 - K if ters else K) / np.maximum(z, TABAN)); P[..., olu] = 1      # beyaza çekilemeyen kanal gürültüdür, yazı rengi sanılmasın
    n = max(1, round(0.1 * len(P))); kenar = max(float(_isik(np.median(q.reshape(-1, 3), axis=0))) for q in (P[:n], P[-n:]))      # altı çizili kelimede alt şerit yazı renginde olabilir
    if olu[:2].any() or kenar < 0.5 * (_AK - 0.05): return False, None, 0.0          # kırmızı ya da yeşili sıfır zemin sarıya dönmez; zemin sanılan renk yazınınsa kutu kararır
    # ham slayttaki harf pikselleri sonuçta da zeminden koyu kalıyor mu (okunur.py ile aynı ölçü): yalnız karşıtlığa bakınca büyütülen gürültü yazı sanılıyordu
    uz = np.abs(K - _kenar_rengi(K, n)).max(axis=-1).reshape(-1); th = float(np.sort(uz)[int(0.97 * len(uz))]); harf, bos = uz > 0.7 * th, uz < 0.2 * th; C = P[int(0.12 * len(P)):len(P) - int(0.16 * len(P))]; P = P.reshape(-1, 3)
    def son(gri, yak, kn):
        if th < 0.15 or harf.sum() < 6 or bos.sum() < 6: return gri, yak, kn
        Q = np.repeat((P @ _GRI)[:, None], 3, axis=1) if gri else P; Q = np.maximum(0, 1 - (1 - Q) / yak) if yak else Q; L = Q[:, 0] * 0.2126 * SARI[0] + Q[:, 1] * 0.7152 * SARI[1]; lz = float(np.median(L[bos]))
        return gri, yak, kn if lz > 0.65 and float((L[bos] > 0.55).mean()) > 0.8 and float((lz - L[harf] > 0.19).mean()) >= 0.6 else 0.0
    uy = (1 - P).max(axis=1); tepe = float(uy.max()); kr = lambda c: _AK / (float(_isik(c)) + 0.05)
    if tepe < 0.1: return False, None, 1.0
    y = P[uy > 0.75 * tepe]; y = y[np.argsort(y.sum(axis=1))][len(y) // 2]
    # kutuya üst satırın kuyruğu girmişse ya da kelime iki renkliyse en koyu pikseller yazının çoğunu göstermez: sütun sütun harf çekirdeğine bakılır, soluk kalan pay büyükse onun rengi esas alınır
    u = (1 - C).max(axis=2); q = u.max(axis=0) if len(u) else np.zeros(0); X = [x for x in range(1, len(q) - 1) if q[x] >= max(0.12, 0.3 * tepe) and q[x] >= q[x - 1] and q[x] >= q[x + 1]]
    if len(X) >= 3 and kr(y) >= 2.6:
        R = C[u.argmax(axis=0)[X], X]; s = np.array([kr(c) < 2.6 for c in R])
        if s.mean() >= 0.3: y = np.median(R[s], axis=0)
    g = float(y @ _GRI)
    if ters != 2:
        if kr(y) >= esik: return son(False, None, kr(y))
        v = kr(np.maximum(0, 1 - (1 - y) / YAK))
        if v >= 2.6: return son(False, YAK, v)                                     # turuncu, açık gri: yakınca kırmızı / koyu gri olur
        if olu[2] or kr(y) >= 2.2: return son(False, None, kr(y))                  # sarı zemin griye çevrilirse kapkara olur
    q = max(0.05, min(0.6, (1 - g) / 0.9))                                         # sarı: beyazdan yalnız mavi kanalda ayrılıyor, sarı çarpım onu siler → önce gri, sonra yak
    return son(True, q, kr(np.full(3, max(0.0, 1 - (1 - g) / q))))

def _daralt(im, k, w, ort):
    """OCR kutusu yanındaki çizimi de almışsa (olağandışı yüksek) yazının durduğu şeride indir: koyu piksel taşıyan sütunu en çok olan pencere"""
    h = w["bottom"] - w["top"]
    if h < 1.45 * ort or w["x1"] - w["x0"] > 0.38 * h * len(w["text"].strip()): return w      # harf eni boyuyla uyumlu: resmin içindeki büyük başlık
    x0, y0, x1, y1 = int(w["x0"] * k), int(w["top"] * k), int(w["x1"] * k) + 1, int(w["bottom"] * k) + 1; g = im.crop((x0, y0, x1, y1)).convert("L"); en, boy = g.size; v = list(g.get_flattened_data())
    H = max(3, int(1.1 * ort * k)); es = min(90, sorted(v)[len(v) // 2] * 0.6); sat = [{c for c in range(en) if v[r * en + c] < es} for r in range(boy)]
    iyi = max(range(max(1, boy - H + 1)), key=lambda r: (len(set().union(*sat[r:r + H])), sum(len(q) for q in sat[r:r + H])))
    return dict(w, top=w["top"] + iyi / k, bottom=min(w["bottom"], w["top"] + (iyi + H) / k))


def _tamamla(im, k, ws, yerel):
    """OCR'ın satırda okuyamadığı kelimeler: okunan parçanın iki yanında, aynı satır şeridinde süren harf boyundaki koyu lekeler de yazıdır.
    İnce çizgi (etiket oku) ya da şeridin dışına taşan leke (çizim, çerçeve) görülünce durulur."""
    g = im.convert("L"); W, H = g.size; px = g.load(); ek = []
    for p in slss._parcalar(ws):
        if not any(0 < w["d"] < 2 for w in p): continue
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
                if sut:
                    if run is None: bas = x
                    run = (min(sut), max(sut)) if run is None else (min(run[0], *sut), max(run[1], *sut)); bos = 0
                    if abs(x - bas) > .9 * h and run[1] - run[0] < .3 * h: break      # etiket oku: ucundaki topa kadar uzamasın
                    continue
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


TOP = re.compile(r"(?=.*[oO0cCQ].*[oO0cCQ])[oO0cCQDuUlI]{3}")      # yan yana toplar harf sanılıyor: 'OOO', 'olo', 'CuC'
def _yazi_mi(w, ws, ort):
    """OCR'ın ok, çizim ya da simgeyi harf sandığı kelimeler elenir: harfsiz; ya da yanında benzer boyda kelime olmayan 1-2 harf / olağandışı uzun kısa kelime"""
    t = "".join(c for c in w["text"] if c.isalnum()); h = w["bottom"] - w["top"]
    if not t or (len(t) <= 3 and w["x1"] - w["x0"] > 1.3 * h * len(w["text"].strip())): return False      # 69 birim eninde iki harf: doku ya da ok çizgisi
    if (len(t) <= 3 and not 0.6 * ort < h < 1.9 * ort) or (len(t) <= 2 and not t.isdigit()):
        return any(v is not w and sum(c.isalnum() for c in v["text"]) > 2 and 0.5 < (v["bottom"] - v["top"]) / h < 2 and min(v["bottom"], w["bottom"]) - max(v["top"], w["top"]) > 0.5 * min(h, v["bottom"] - v["top"]) and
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


def _satira_cek(w, ws, ort):
    """satırındakilerden çok yüksek okunan kutu, aynı satırdaki en yakın olağan boylu kelimenin şeridine çekilir (koyu zeminli altyazıda koyu piksel aramak yanıltıyor)"""
    if w["bottom"] - w["top"] < 1.45 * ort or w["x1"] - w["x0"] > 0.38 * (w["bottom"] - w["top"]) * len(w["text"].strip()): return None
    K = [v for v in ws if v["bottom"] - v["top"] <= 1.25 * ort and len(v["text"]) > 2 and w["top"] <= (v["top"] + v["bottom"]) / 2 <= w["bottom"]]
    if not K: return None
    uz = lambda v: max(v["x0"] - w["x1"], w["x0"] - v["x1"], 0); v = min(K, key=uz)
    return dict(w, top=v["top"], bottom=v["bottom"]) if uz(v) < 12 * ort else None


def _ocr_temiz(im, k, ws):
    """OCR kelimelerinden çizim, ok ve renk karelerini at; elle verilen kutulara (qb/ekyazi.json) dokunma"""
    el = [w for w in ws if w.get("e")]; ws = [w for w in ws if not w.get("e")]
    uz = sorted(w["bottom"] - w["top"] for w in ws if len(w["text"].strip()) > 3) or [12]; ort = uz[len(uz) // 2]
    ws = [w for w in ws if not TOP.fullmatch("".join(c for c in w["text"] if c.isalnum()))]; ws = [w for w in ws if _yazi_mi(w, ws, ort)]
    ws = [w for w in ws if w.get("c", 99) >= 45 or w.get("n", 9) > 1 or len(w["text"]) > 3]
    if ws and "d" in ws[0]: ws = [_satira_cek(w, ws, ort) or _daralt(im, k, w, ort) for w in ws]
    return [_renk_kirp(im, k, w) for w in ws if len(w["text"].strip()) > 4 or not _renk_kutusu(im, k, w)] + el


SITE = re.compile(r"www|https?:|yükleniyor|\.(com|org|net|gov)|^\d+$", re.I)
def _cumlede(w, ws):
    """yalnız rakamdan oluşan ama satırdaki başka kelimeye bitişik sayı ("X13 000"): eksen değeri ya da sayfa numarası değil, cümlenin parçası"""
    h = w["bottom"] - w["top"]; satir = lambda v: min(v["bottom"], w["bottom"]) - max(v["top"], w["top"]) > 0.5 * h and max(v["x0"] - w["x1"], w["x0"] - v["x1"]) < 1.2 * h
    return w["text"].strip().isdigit() and any(satir(v) for v in ws if v is not w and any(c.isalpha() for c in v["text"]))


def _dik(ws):
    """dik (dönük) basılı yazılar sütun sütun [[kelime...]]: satır sayılınca boyunun onda biri kadar yan pay alıp komşusunu kaplıyor, altçizgisi yazıyı ortadan kesiyordu"""
    en = lambda w: w["x1"] - w["x0"]; S = [[w] for w in ws if len(w["text"].strip()) > 3 and w["bottom"] - w["top"] > 2 * en(w)]
    ayni = lambda w, g: any(abs(w["x0"] - v["x0"]) < 0.25 * en(v) and abs(w["x1"] - v["x1"]) < 0.25 * en(v) and max(v["top"] - w["bottom"], w["top"] - v["bottom"]) < 0.8 * en(v) for v in g)
    for g in S:
        for w in ws:
            if w not in g and ayni(w, g): g.append(w)
    return S


def _kenar_rengi(K, n):
    """kutunun zemini: üst ve alt şeridin ortanca rengi; ikisi ayrıysa (altı çizili başlıkta alt şerit yazı rengindedir) kutuda daha çok yer kaplayanı"""
    u, a = (np.median(q.reshape(-1, 3), axis=0) for q in (K[:n], K[-n:])); esik = 0.08 if K.dtype.kind == "f" else 20
    if np.abs(u - a).max() < esik: return np.median(np.concatenate([K[:n].reshape(-1, 3), K[-n:].reshape(-1, 3)]), axis=0)
    say = [float((np.abs(K - q).max(axis=-1) < 1.2 * esik).mean()) for q in (u, a)]; return u if say[0] >= say[1] else a


def _kenar_zemin(X):
    """soldan ya da sağdan başlayan, tepeden tabana dolu sütunlar yazı değil ikinci zemindir (madde işareti renkli kutunun kenarına denk gelince dışarıdaki beyaz, açık renkli yazı sanılıyordu)"""
    D = X.mean(axis=0) >= 0.95; n = len(D); i = n if D.all() else int(np.argmin(D)); j = 0 if D.all() else int(np.argmin(D[::-1])); X[:, :i] = False
    if j: X[:, n - j:] = False


def _olc(A, k, w):
    """tek kelime: (kendi zemini 0-1, sarının üstünde olduğu gibi okunurluğu, ters çevrilince okunurluğu); harf seçilmiyorsa None.
    Zemin kutunun üst-alt kenar şeridinden ölçülür: kalın harflerde kutunun içinde en sık renk yazının kendisi olabiliyor"""
    K = _kirp(A, k, w, 0.1 * (w["bottom"] - w["top"])); boy, en = K.shape[:2]
    if en < 3 or boy < 5: return None
    n = max(1, round(0.1 * boy)); px = K.reshape(-1, 3); z = _kenar_rengi(K, n)
    d, t = _isik(np.minimum(1, px / np.maximum(z, TABAN))), _isik(np.minimum(1, (1 - px) / np.maximum(1 - z, TABAN))); ay = np.abs(px - z).max(axis=1) > 0.12; koyu, acik = ay & (d < 0.4) & (d < t), ay & (t < 0.4) & (t < d)      # camgöbeği/sarı gibi doygun zeminin kendisi terslenince karanlık görünür, yazı sanılmasın
    S1, S2 = koyu.reshape(boy, en), acik.reshape(boy, en); b1, b2 = (X.sum(axis=1) >= 0.8 * np.maximum(1, en - Y.sum(axis=1)) for X, Y in ((S1, S2), (S2, S1)))      # harf dışı pikseli baştan başa açık (koyu) satır yazı değil ikinci zemindir: yarısı renkli kutunun dışına taşan satırda "(+)" ve madde işareti ters sanılıp siliniyordu
    S1[b1] = False; S2[b2] = False; _kenar_zemin(S1); _kenar_zemin(S2)
    if koyu.sum() + acik.sum() >= 12: px = px[koyu if koyu.sum() >= acik.sum() else acik]      # yazının üstünden geçen parlak süs çizgisi yazının rengi sanılmasın
    uz = np.abs(px - z).max(axis=1); m = min(len(px), max(3, len(px) // 25)); y = px[np.argsort(-uz)[:m]].mean(axis=0)
    if np.abs(y - z).max() < 0.12: return None
    def kr(a, b): return 0.0 if b[:2].min() < OLU else _AK / (float(_isik(np.minimum(1, a / np.maximum(b, TABAN)))) + 0.05)      # kırmızısı ya da yeşili sıfır zemin beyaza çekilemez; mavisi önemsiz (sarı çarpım siler)
    return [float(v) for v in z], kr(y, z), kr(1 - y, 1 - z)


def _harf_bol(A, k, w, z):
    """içinde hem zeminden açık hem koyu harf olan kelimeyi böler: '(gap' → siyah ayraç + sarı yazı; tek yönde işlenince azınlıktaki harf siliniyordu"""
    K = _kirp(A, k, w)
    if K.shape[1] < 8 or K.shape[0] < 5 or not 0.06 < sum(z) / 3 < 0.9: return [w]
    z = np.asarray(z, np.float32); d = _isik(np.minimum(1, K / np.maximum(z, TABAN))); t = _isik(np.minimum(1, (1 - K) / np.maximum(1 - z, TABAN)))
    ay = np.abs(K - z).max(axis=-1) > 0.12; ko, ac = ay & (d < 0.4) & (d < t), ay & (t < 0.4) & (t < d); _kenar_zemin(ko); _kenar_zemin(ac); ko, ac = ko.sum(axis=0), ac.sum(axis=0); az = ac if ac.sum() < ko.sum() else ko; cok = ko if az is ac else ac; S = (ko - ac).tolist()
    if max(S) < 3 or min(S) > -3 or ((az >= 2) & (cok >= 2)).sum() > 0.25 * (az >= 2).sum(): return [w]      # iki renk aynı sütunda: harf değil, yazıyı kesen çizgi
    G = []                                                              # art arda aynı yöndeki sütunlar (boş sütun öndekine katılır)
    for x, v in enumerate(S):
        yon = (v > 0) - (v < 0)
        if G and (yon == 0 or yon == G[-1][0] or G[-1][0] == 0): G[-1][1] = x + 1; G[-1][2] += abs(v); G[-1][0] = G[-1][0] or yon
        else: G.append([yon, x + 1, abs(v)])
    B = []
    for g in G:                                                         # tek tük sütun (kenar yumuşatması) komşusuna katılır
        if B and (g[2] < 6 or g[0] == B[-1][0]): B[-1][1] = g[1]; B[-1][2] += g[2]
        elif B and B[-1][2] < 6: B[-1] = [g[0], g[1], B[-1][2] + g[2]]
        else: B.append(list(g))
    if len(B) < 2: return [w]
    out = []; x = w["x0"]
    for i, g in enumerate(B): s = w["x1"] if i == len(B) - 1 else w["x0"] + g[1] / k; out.append(dict(w, x0=x, x1=s)); x = s
    return out


def _dilim(A, k, b, ic, esik=4.5):
    """satır kutusu → [(kutu, zemin, ters, kelimeler)]: aynı satırdaki siyah ve beyaz kelimeler ayrı yönde işlenir (yoksa biri sarının altında yok oluyordu),
    renk geçişli zemin parça parça beyazlatılır. ters None: hiçbir yolla okunmayan kelime, olduğu gibi bırakılır"""
    ic = [v for w in ic for o in [_olc(A, k, w)] for v in (_harf_bol(A, k, w, o[0]) if o else [w])]
    ic = sorted(ic, key=lambda w: w["x0"]); O = [_olc(A, k, w) for w in ic]; V = [(w, o) for w, o in zip(ic, O) if o]
    if not V: return None
    en = lambda w: w["x1"] - w["x0"]; ters0 = 2 * sum(en(w) for w, o in V if o[2] > o[1]) > sum(en(w) for w, _ in V); G = []
    for w, o in zip(ic, O):
        if o is None:
            if G: G[-1][2].append(w)
            else: G.append([None, None, [w]])
            continue
        z, d, t = o; bu, oteki = (t, d) if ters0 else (d, t); ters = ters0 if bu >= 3 or bu >= 0.8 * oteki else not ters0
        if max(d, t) < 2.2 and any(c.isalnum() for c in w["text"]):      # yazı ile zemin iki yönde de yakın: bütün yollar benzetilip en okunaklısı seçilir
            R = [_soluk(A, k, w, [1 - v for v in z] if m == 1 else z, m, esik)[2] for m in (0, 1, 2)]; en_iyi = max(R); ters = None if en_iyi < 2 else 0 if R[0] >= 0.8 * en_iyi else 1 if R[1] >= 0.8 * en_iyi else 2
        ters = ters if ters is None else int(ters)
        if G and G[-1][0] is None: G[-1][:2] = [list(z), ters]; G[-1][2].append(w)
        elif G and G[-1][1] == ters and max(abs(u - v) for u, v in zip(z, G[-1][0])) <= 0.04: G[-1][0] = [(u + v) / 2 if ters == 2 else (max if ters else min)(u, v) for u, v in zip(z, G[-1][0])]; G[-1][2].append(w)
        else: G.append([list(z), ters, [w]])
    out = []; x = b[0]
    for i, (z, ters, ws) in enumerate(G):
        s = b[2] if i == len(G) - 1 else max(x + 0.1, (max(w["x1"] for w in ws) + G[i + 1][2][0]["x0"]) / 2); out.append(((x, b[1], s, b[3]), z, ters, ws)); x = s
    return out


def _duz_zemin(A, k, w):
    """kelimenin üst ve alt şeridi tek renk mi (fotoğraf ya da doku değil)"""
    K = _kirp(A, k, w); n = max(1, round(0.1 * len(K)))
    if not K.size: return False
    e = np.concatenate([K[:n].reshape(-1, 3), K[-n:].reshape(-1, 3)]); return float((np.abs(e - _kenar_rengi(K, n)).max(axis=1) < 0.15).mean()) >= 0.8


def _kenar_payi(A, k, b, z, ic):
    """kutunun sol/sağ payı (ya da madde işareti) komşu resme taşıyorsa zemini tutmayan sütunlar bırakılır: terslenince siyah leke oluyordu.
    Yalnız madde işareti olan kutu iki renkli zemine düşüyorsa hiç boyanmaz (None): işaretin kendisi zeminle birlikte sarıya karışıp siliniyordu"""
    h = [w for w in ic if any(c.isalnum() for c in w["text"])]
    K = A[max(0, int(b[1] * k)):int(b[3] * k) + 1]; z = np.asarray(z, np.float32); uy = lambda x: float((np.abs(K[:, x] - z).max(axis=-1) < 0.25).mean()) >= 0.35
    if not h: X = range(max(0, int(b[0] * k)), min(K.shape[1], int(b[2] * k) + 1)); return b if sum(map(uy, X)) >= 0.85 * len(X) else None
    x, son = max(0, int(b[0] * k)), int(min(w["x0"] for w in h) * k); y, bas = min(K.shape[1] - 1, int(b[2] * k)), int(max(w["x1"] for w in h) * k) + 1
    while x < son and not uy(x): x += 1
    while y > bas and not uy(y): y -= 1
    return (max(b[0], x / k), b[1], min(b[2], (y + 1) / k), b[3])


def _saglam(A, k, par, esik=4.5, resim=None):
    """son kapı: benzetimde okunmayan kelimenin üstüne sarı konmaz, yazı slayttaki hâliyle kalır → [(kutu, zemin, ters, [(kelime, gri, yak)])]"""
    out = []; resim = esik < 4 if resim is None else resim
    for b, z, ters, ic in par:
        if ters is None: continue
        zz = [1 - v for v in z] if ters == 1 else list(z); ic = sorted(ic, key=lambda w: w["x0"]); S = [(w, *_soluk(A, k, w, zz, ters, esik)) for w in ic]
        if all(kn >= 1.9 for *_, kn in S): out.append((b, zz, ters, [(w, g, y) for w, g, y, _ in S])); continue
        x = b[0]; L = []; kay = top = 0
        for i, (w, g, y, kn) in enumerate(S):
            s = b[2] if i == len(S) - 1 else max(x + 0.1, (w["x1"] + S[i + 1][0]["x0"]) / 2); en = w["x1"] - w["x0"]; top += en
            if kn >= 1.9: L.append(((x, b[1], s, b[3]), zz, ters, [(w, g, y)]))
            else:
                yeni = _dilim(A, k, (x, b[1], s, b[3]), [w], esik) if ters != 2 and (not resim or w.get("e") or _duz_zemin(A, k, w)) else None; var = False      # bu kelime komşularından ayrı yönde okunuyor olabilir
                for b2, z2, t2, ic2 in yeni or []:
                    if t2 is None: continue
                    z3 = [1 - v for v in z2] if t2 == 1 else z2; S2 = [(v, *_soluk(A, k, v, z3, t2, esik)) for v in ic2]
                    if all(q[3] >= 1.9 for q in S2): L.append((b2, z3, t2, [q[:3] for q in S2])); var = True
                kay += 0 if var else en
            x = s
        if not resim or kay < 0.4 * top: out += L      # fotoğraf üstündeki etiketin yarısı okunmuyorsa yarım sarı bırakılmaz
    return out


def _payli(ic):
    """OCR kutusu harfe sıfırdır: zemin harfin dışından ölçülsün diye satır payı eklenir; komşularından çok uzun kutu satırın ortanca boyuna çekilir"""
    ort = lambda a: sorted(w[a] for w in ic)[len(ic) // 2]; h = sorted(w["bottom"] - w["top"] for w in ic)[len(ic) // 2]; u, t = ort("top"), ort("bottom"); out = []
    for w in ic:
        a, b = (u, t) if len(ic) > 2 and w["bottom"] - w["top"] > 1.4 * h else (w["top"], w["bottom"]); p = 0.04 if w.get("e") else 0.2; out.append(dict(w, top=a - p * (b - a), bottom=b + p * (b - a)))      # elle yazılan kutunun payı zaten içinde: çerçeve çizgisine taşmasın
    return out


def _kes(a, b):
    return max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])


def _cikar(q, o):
    """dikdörtgen farkı q - o → en çok dört parça"""
    k = _kes(q, o)
    if k[2] - k[0] <= 0.01 or k[3] - k[1] <= 0.01: return [q]
    return [r for r in ((q[0], q[1], q[2], k[1]), (q[0], k[3], q[2], q[3]), (q[0], k[1], k[0], k[3]), (k[2], k[1], q[2], k[3])) if r[2] - r[0] > 0.05 and r[3] - r[1] > 0.05]


def _cok_cikar(q, L):
    """q dikdörtgeninden L'deki bütün dikdörtgenler çıkarılınca kalan parçalar"""
    par = [q]
    for o in L: par = [y for x in par for y in _cikar(x, o)]
    return par


def _ayrik(kut):
    """[(kutu, zemin, ters, asil)] -> birbirine binmeyen parçalar. Ters çevirme ve beyazlatma aynı yere iki kez uygulanınca yeşil şerit
    ya da yeniden beyazlayan yazı bırakıyordu. Aynı satırda binenler (H₂O'daki alt simge) tek kutu olur, alt alta binen satırlar bölüşür"""
    K = [[list(b), z, t, a] for b, z, t, a in kut]; al = lambda b: max(0, b[2] - b[0]) * max(0, b[3] - b[1])
    i = 0
    while i < len(K):
        for j in range(len(K)):
            if j == i or K[i][2] != K[j][2]: continue
            a, b = K[i][0], K[j][0]; o = _kes(a, b); kis = min(a[3] - a[1], b[3] - b[1])
            if o[2] > o[0] and o[3] - o[1] > 0.55 * kis:
                bu, kc = (i, j) if al(a) >= al(b) else (j, i); B = K[kc][0]; A = K[bu][0]
                K[bu][0] = [min(A[0], B[0]), min(A[1], B[1]), max(A[2], B[2]), max(A[3], B[3])]; K[bu][3] = min(K[bu][3], K[kc][3]); del K[kc]; i = -1; break
        i += 1
    out = []
    for b, z, t, a in K:
        par = [tuple(b)]
        for o, *_ in out: par = [r for q in par for r in _cikar(q, o)]
        out += [(q, z, t, a) for q in par]
    return out


def _kapali(deck):
    """okunur.py'nin okunaksız bulduğu resim yazıları {sayfa: [[x0, üst, x1, alt]]}: oraya sarı da altçizgi de konmaz, slayt aslıyla kalır"""
    try: return json.load(open(os.path.join(slss.ROOT, "idx", "kapali", deck + ".json")))
    except OSError: return {}


def _kapat(grup, kap):
    """okunmayan kelimenin bulunduğu yazı öbeği (üst üste satırlar) tümüyle sarısız kalır, yarım sarı öbek bırakılmaz; uzun metinde tek tük kelime yalnız kendi satırını kapatır"""
    S = slss._segments(grup, 1.0); kal = set(); ky = lambda s, b: min(s[2], b[2]) > max(s[0], b[0]) and min(s[3], b[3]) - max(s[1], b[1]) > 0.4 * (b[3] - b[1])
    by = lambda s: s[3] - s[1]; alt = lambda s, t: max(s[1], t[1]) - min(s[3], t[3]) < 0.7 * min(by(s), by(t)) and min(s[2], t[2]) - max(s[0], t[0]) > 0.3 * min(s[2] - s[0], t[2] - t[0])
    yan = lambda s, t: alt(s, t) or min(s[3], t[3]) - max(s[1], t[1]) > 0.5 * min(by(s), by(t)) and max(s[0], t[0]) - min(s[2], t[2]) < 1.2 * max(by(s), by(t))
    ic = lambda w, i: S[i][0] <= (w["x0"] + w["x1"]) / 2 <= S[i][2] and S[i][1] <= (w["top"] + w["bottom"]) / 2 <= S[i][3]; kotu = {i for i, s in enumerate(S) if any(ky(s, b) for b in kap)}
    for i in kotu:
        ob, yeni = {i}, [i]
        while yeni:
            x = yeni.pop()
            for j in range(len(S)):
                if j not in ob and yan(S[x], S[j]): ob.add(j); yeni.append(j)
        n = sum(any(ic(w, j) for j in ob) for w in grup); m = sum(any(ky(S[j], b) for j in ob) for b in kap)
        kal |= ob if n < 25 or m >= 0.15 * n else ob & kotu
        es = [j for j, s in enumerate(S) if 0.7 < by(s) / by(S[i]) < 1.4]; n = sum(any(ic(w, j) for j in es) for w in grup); m = sum(any(ky(S[j], b) for j in es) for b in kap)
        if m >= 0.3 * n: kal |= set(es)      # aynı boydaki etiketlerin üçte biri okunmuyorsa öbürleri de sarısız: şekil alacalı görünmesin
    return [w for w in grup if not any(ic(w, i) for i in kal)]


def _koyu_alt(G, k, c):
    """altçizginin hemen altındaki zemin beyaz/pastel değil mi: lacivert, siyah, yeşil çizgi orada kaybolur, arkasına ince sarı pay konur"""
    y, x = int(c[3] * k) + 1, int(c[0] * k); q = G[y:y + max(2, int(1.5 * k)), x:max(x + 1, int(c[2] * k))]
    return q.size > 0 and float(np.median(q[..., :3] @ np.array([0.2126, 0.7152, 0.0722], np.float32))) < 0.6


SUTUN = {"k1_mb_konak2": {8: ((86, 240, 256),)}, "k1_mb_konak1": {44: ((287, 285, 345),)}, "k1_bf_dolasimdin": {21: ((172, 205, 235),)}, "k1_fz_serebral": {7: ((515, 395, 440),)}, "k1_fz_ozeldolasim": {3: ((642, 85, 540), (720, 85, 540), (830, 85, 540))}, "k1_fz_pihtilasma": {26: ((455, 255, 320),)}, "k1_fz_mikro": {44: ((415, 300, 380),)}, "k1_fz_basincreg": {20: ((534, 445, 485),), 28: ((550, 430, 470),)}, "k1_fz_arterbasinc": {8: ((130, 95, 145), (350, 470, 530))}, "k1_hi_hemato": {22: (316, 560), 24: (150, 303)}, "k1_fz_kapak": {10: tuple((x, 395, 425) for x in (180, 230, 270, 308, 360)), 28: (100, 165, 230, 350)}, "k1_fz_giris": {10: (113, 203), 11: (120, 206)}}      # hücre yazıları birbirine çok yakın tablo: sütun sınırları (pt; yalnız bir şeritte geçerliyse (x, üst, alt)), sarı ve altçizgi çizginin öbür yanına geçmesin


def _cizgi_kirp(op, K):
    """altçizgi yalnız sarının altında durur: OCR çöpünün sarısız çizgisi atılır, yazıyı aşan ucu kesilir; kelime arası boşluk köprülenir.
    op: [(x0, üst, x1, alt, renk)], K: sarı kutular [x0, üst, x1, alt]"""
    L = []
    for c in op:
        x0, y0, x1, y1 = c[:4]; B = sorted((b[0], b[2], b[3] - b[1]) for b in K if b[1] + 0.4 * (b[3] - b[1]) <= y0 <= b[3] + 0.4 * (b[3] - b[1])); G = []
        for u, v, h in B:
            if G and u - G[-1][1] <= 1.2 * max(h, G[-1][2]): G[-1] = [G[-1][0], max(v, G[-1][1]), max(h, G[-1][2])]
            else: G.append([u, v, h])
        for u, v, h in G:
            a, b = max(x0, u), min(x1, v)
            if b - a > min(0.25 * h, 0.5 * (x1 - x0)): L.append((x0 if a - x0 < 0.1 * h else a, y0, x1 if x1 - b < 0.1 * h else b, y1, *c[4:]))
    return L


def isaret(deck, p, im=None):
    """fosfor + altçizgi planı → {on: zemini beyaza çeken PDF komutları (nokta, sol-alt köken), kut: [x0, üst, x1, alt, basılı yazı mı], op: [x0, üst, x1, alt, r, g, b]} ya da "".
    Açık yazı/koyu zemin → Difference ile terslenir; sonra ColorDodge (kaynak = 1 - zemin); açık renkli kelime ColorBurn ile koyulaşır."""
    if p in EL_YAZISI.get(deck, ()): return ""
    pw, ph, ws = slss.words(deck)[p - 1]; oc = p in slss.ocr_sayfa(deck)
    ws = [w for w in ws if (not slss.sayfa_no(w, pw, ph) or _cumlede(w, ws)) and "kleniyor…" not in w["text"]]      # inmemiş resmin "Yükleniyor…" yer tutucusu
    rz = slss.resim_yazi(deck).get(p, []); rz = [w for w in rz if w.get("e") or not SITE.search(w["text"]) or _cumlede(w, rz)]
    if oc and (rz or len(ws) < 25):      # görsel slayt: başlık gibi gerçek yazı PDF'in kendi katmanından (yeri kesin), resim içi yazı çok okumalı rz'den; tek tük site adı fosforlanmaz
        ws = slss.katman(os.path.join(slss.SLIDES, deck + ".pdf"))[p - 1][2]; ws = [w for w in ws if _cumlede(w, ws) or not slss.sayfa_no(w, pw, ph) and not SITE.search(w["text"])]; oc = False
        kes = lambda w, v: max(0, min(w["x1"], v["x1"]) - max(w["x0"], v["x0"])) * max(0, min(w["bottom"], v["bottom"]) - max(w["top"], v["top"]))
        im = im or _ham(deck, p, 72, True); ws = [w for w in ws if slss.gorunur(im, im.width / pw, w, ws)]
        rz = [w for w in rz if not any(kes(w, v) > 0.15 * (w["x1"] - w["x0"]) * (w["bottom"] - w["top"]) for v in ws)]
    nk = (*NOT_KUTU.get(deck, {}).get(p, ()), *([SEKME[deck]] if deck in SEKME else ())); ws, rz = ([w for w in L if not any(b[0] <= (w["x0"] + w["x1"]) / 2 <= b[2] and b[1] <= (w["top"] + w["bottom"]) / 2 <= b[3] for b in nk)] for L in (ws, rz)) if nk else (ws, rz)
    if not ws and not rz: return ""
    st = SUTUN.get(deck, {}).get(p)
    if st: st = [x if isinstance(x, tuple) else (x, 0, 9e9) for x in st]; ws, rz = ([dict(w, sut=sum(w["x0"] > x and u <= w["top"] <= v for x, u, v in st)) for w in L] for L in (ws, rz))
    if not oc: ws = [dict(w, asil=1) for w in ws]      # PDF'in kendi yazısı: kutu boyu güvenilir (slss._parcalar büyük başlığı küçük metinden ayırır)
    im2 = _ham(deck, p, 144, True); im = im or im2.resize((im2.width // 2, im2.height // 2), Image.BOX); k = im.width / pw
    if ws and not oc: ws = [w for w in ws if any(c.isalnum() for c in w["text"]) or not _solgun(im2, im2.width / pw, w)]
    if rz: rz = [dict(w) for w in rz]; rz = _tamamla(im2, im2.width / pw, _ocr_temiz(im2, im2.width / pw, rz), ws)
    if oc and ws: ws = _ocr_temiz(im, k, ws)
    kap = _kapali(deck).get(str(p)); etiket = [w for w in rz if w.get("c", 0) >= 60 and sum(c.isalnum() for c in w["text"]) >= 3]
    if kap and rz: rz = _kapat(rz, kap)
    if kap and oc and ws: ws = _kapat(ws, kap)
    kut, yak, gri, rpar, hal = [], [], [], [], []; d = _Cizgi(); A = np.asarray(im2, np.float32) / 255; ka = A.shape[1] / pw
    def boya(L, asil):
        for b, z, ters, ic in L:
            kut.append((b, z, ters, asil))
            for w, g, y in ic:
                q = _kes((w["x0"] - 0.4, w["top"], w["x1"] + 0.4, w["bottom"]), b)
                if q[2] <= q[0] or q[3] <= q[1]: continue
                r = "%.2f %.2f %.2f %.2f re f" % (q[0], ph - q[3], q[2] - q[0], q[3] - q[1])
                if g: gri.append(r)
                if y: yak.append("%.2f %.2f %.2f rg %s" % (y, y, y, r))
    for g in ([] if oc else _dik(ws)):      # dik yazı: kendi kutusu kadar sarı, altçizgisiz
        b = tuple(f(w[a] for w in g) for f, a in ((min, "x0"), (min, "top"), (max, "x1"), (max, "bottom"))); ws = [w for w in ws if w not in g]
        z, t = _zemin(im, k, b, g)[:2]; boya(_saglam(A, ka, [(b, z, int(t), g)], 4.5), 1)
    for grup, ince in ((ws, oc), (rz, True)):
        if not grup: continue
        asil = grup is ws and not oc      # aşağıda süzülünce liste değişiyor: tek bir "+" bütün sayfanın soluk yazı düzeltmesini kapatıyordu
        for x0, y0, x1, y1 in slss._segments(grup, 1.0):
            ic = [w for w in grup if x0 <= (w["x0"] + w["x1"]) / 2 <= x1 and y0 <= (w["top"] + w["bottom"]) / 2 <= y1]
            if not any(c.isalnum() for w in ic for c in w["text"]): grup = [w for w in grup if w not in ic]; continue      # yazıdan uzakta tek başına duran madde işareti çizilmez
            if grup is rz and any(w["d"] > 1 for w in ic): hal.append((x0 - 0.08 * (y1 - y0), y0, x1 + 0.08 * (y1 - y0), y1, max(w["d"] for w in ic))); continue      # doku fotoğrafı üstündeki yazı (ekyazi'de elle 2: koyu, 3: beyaz): zemini düzleşmez, pisir harfi koyuluğundan ayırır
            if asil and p in FOTO.get(deck, ()): continue      # fotoğraf üstündeki yazının zemini ölçülemez: hepsi aşağıda, yazının kendi örtüsünden alınan harf kalıbıyla boyanır
            hp = 0.10 * (y1 - y0); b = (x0 - hp, y0 - hp * 0.5, x1 + hp, y1)
            if grup is rz and any(w["d"] and x0 <= (w["x0"] + w["x1"]) / 2 <= x1 and y0 <= (w["top"] + w["bottom"]) / 2 <= y1 for w in rz): par = [(b, _zemin_koyu(im2, ka, b), 0, ic)]
            else: par = asil and _dilim(A, ka, b, ic) or [(b, *(lambda q: (q[0], int(q[1])))(_zemin(im, k, b, ic)), ic)]
            par = [q for b, z, t, ic in par for q in [(_kenar_payi(A, ka, b, z, ic) if t is not None else b, z, t, ic)] if q[0]] if asil else [(b, z, t, _payli(ic)) for b, z, t, ic in par]
            if grup is rz: rpar.append(par); continue
            boya(_saglam(A, ka, par, 4.5 if asil else 3), int(asil))
        if grup is rz:      # şeklin etiketleri tek düzen: kimi kelime koyulaştırılıp kimi soluk kalmaz; onda birinden çoğu sarı alamıyorsa hiçbiri almaz
            L = [_saglam(A, ka, q, 3, True) for q in rpar]; Y = [bool(y) for q in L for *_, ic in q for w, g, y in ic if any(c.isalnum() for c in w["text"])]
            if any(Y) and not all(Y): L = [_saglam(A, ka, q, 99 if sum(Y) >= 0.25 * len(Y) else 2, True) for q in rpar]
            bos = [w for w in etiket if w["d"] < 2 and not any(b[0] - 1 <= (w["x0"] + w["x1"]) / 2 <= b[2] + 1 and b[1] <= (w["top"] + w["bottom"]) / 2 <= b[3] for q in L for b, *_ in q)]
            if len(bos) >= 3 and len(bos) >= 0.1 * len(etiket): continue
            for q in L: boya(q, 0)
        slss._line4(d, grup, OLC, ince=ince)
    if nk:      # not kartının/ekran görüntüsünün üstüne sarı ve birleştirilmiş altçizgi taşmasın
        kes_ = lambda q: [y for b in [tuple(q)] for y in _cok_cikar(b, nk)]; kut = [(x, *k[1:]) for k in kut for x in kes_(k[0])]; d.op = [(*x, c[4]) for c in d.op for x in kes_(c[:4])]
    bosta = [w for w in ws if any(c.isalnum() for c in w["text"]) and not any(b[0] - 1 <= (w["x0"] + w["x1"]) / 2 <= b[2] + 1 and b[1] <= (w["top"] + w["bottom"]) / 2 <= b[3] for b, *_ in kut)] if ws and not oc else []; fot = []
    if bosta:      # zemini iki renkli ya da fotoğraf olduğu için sarı alamayan basılı yazı: harf kalıbı yazının kendi örtüsünden alınır, görünmeyen yazıya dokunulmaz
        F = 255 - _yazi_farki(slss.ocr_kaynak(os.path.join(slss.SLIDES, deck + ".pdf")), p, 1440, False)[..., 0]; kf = F.shape[1] / pw
        gor = lambda w: (lambda q: q.size > 0 and float((q > 40).mean()) > 0.04)(F[max(0, int(w["top"] * kf)):int(w["bottom"] * kf) + 1, max(0, int(w["x0"] * kf)):int(w["x1"] * kf) + 1])
        for x0, y0, x1, y1 in slss._segments([w for w in bosta if gor(w)], 1.0): 
            h = y1 - y0; q = [x0 - 0.1 * h, y0 - 0.05 * h, x1 + 0.1 * h, y1]
            for b, *_ in kut:      # satırın sarı alan parçasıyla arada ince çizgi kalmasın
                if min(b[3], q[3]) - max(b[1], q[1]) > 0.6 * h: q[0], q[2] = b[2] if 0 < q[0] - b[2] < 0.5 * h else q[0], b[0] if 0 < b[0] - q[2] < 0.5 * h else q[2]
            fot += _cok_cikar(tuple(q), [b for b, *_ in kut] + fot)
    if not kut and not fot and not hal: return ""
    d.op = _cizgi_kirp(d.op, [b for b, *_ in kut] + fot + [b[:4] for b in hal])
    G = A; frk, ter, bey = [], [], []; rk = lambda b: "%.2f %.2f %.2f %.2f re" % (b[0], ph - b[3], b[2] - b[0], b[3] - b[1]); A = _ayrik(kut)
    for b, z, ters, _ in A:
        r = rk(b)
        if ters == 2: frk.append("%.3f %.3f %.3f rg %s f" % (*z, r)); z = [FARK] * 3
        if ters: ter.append(r)
        if min(z) < 0.97: bey.append("%.3f %.3f %.3f rg %s f" % (*(1 - max(v if v > 0.97 else 0.94 * v, TABAN) for v in z), r))      # pay: geçişli zeminin koyu ucu da beyaza çıksın
    out = ["q"]
    if frk: out += ["/GSf gs"] + frk
    if ter: out += ["/GSf gs 1 1 1 rg"] + [r + " f" for r in ter]
    if bey: out += ["/GSd gs"] + bey
    if gri: out += ["/GSs gs 0.5 0.5 0.5 rg"] + gri
    if yak: out += ["/GSb gs"] + yak
    yv = lambda L: [round(float(v), 3) for v in L]
    alt = [yv((c[0], c[1], c[2], c[3] + 0.45 * (c[3] - c[1]))) for c in d.op if _koyu_alt(G, ka, c)]
    return {"on": "\n".join(out + ["Q"]), "kut": [yv(b) + [a] for b, _, _, a in A] + [yv(b) + [2] for b in fot] + [yv(b[:4]) + [0] for b in hal], **({"hal": [yv(b) for b in hal]} if hal else {}), "op": [yv(c[:4]) + [round(v / 255, 4) for v in c[4]] for c in d.op], **({"alt": alt} if alt else {})}


PIS = 6000            # ara görüntünün eni (piksel): 13 inçlik slaytta ~450 dpi, harf kalıbı yakınlaştırınca da keskin
PIS_SURUM = 6
_GS = {"GSb": "ColorBurn", "GSd": "ColorDodge", "GSf": "Difference", "GSs": "Saturation"}


def _solgun(im, k, w):
    """sarının üstünde seçilmeyecek kadar açık renkli madde işareti (soluk gri ok): sarı yazıdan başlar, işaret kendi yerinde görünür kalır"""
    q = np.asarray(im.crop((int(w["x0"] * k), int(w["top"] * k), int(w["x1"] * k) + 1, int(w["bottom"] * k) + 1)), np.float32).reshape(-1, 3) / 255
    return len(q) > 0 and _parlak(SARI) / _parlak(np.percentile(q, 2, axis=0)) < 1.35


def _g4(M):
    """bool dizi (True = mürekkep) → CCITT G4 veri"""
    from PIL import TiffImagePlugin
    TiffImagePlugin.STRIP_SIZE = 2 ** 31; b = io.BytesIO(); Image.fromarray(M).save(b, "TIFF", compression="group4"); t = Image.open(io.BytesIO(b.getvalue())).tag_v2
    if len(t[273]) != 1: raise ValueError("G4 tek şerit değil")
    return b.getvalue()[t[273][0]:t[273][0] + t[279][0]]


def _harf_kalip(K):
    """beyaza çekilmiş kutu (uint8) → [(renk, tür, bool kalıp)]; tür 0 satırın kendi harfleri, 1 üst satırdan sarkan kuyruk (ğ, y, ç), 2 alt satırdan taşan uç: ikisi slaytta çizilir,
    tek satırlık soru kesitinde çizilmez. Her harf kümesi kendi koyuluğunun yarısından kesilir (soluk '+' işareti koyu komşusunun eşiğinde silinmesin), aynı renkler tek kalıpta.
    Mavi kanala bakılmaz: sarının mavisi sıfır, sonuçta görünmez; saf sarı zeminde (1,1,0) bütün kutu mürekkep sanılıyordu"""
    D = 255 - K[..., :2].min(axis=2).astype(np.int16); D[:2] = D[-2:] = 0; D[:, :2] = D[:, -2:] = 0      # kutunun kenar pikselleri yarı boyalı
    v = np.concatenate([[0], (D.max(axis=0) > 56).astype(np.int8), [0]]); bas, son = np.flatnonzero(np.diff(v) == 1), np.flatnonzero(np.diff(v) == -1); G = []
    def ekle(r, f, a, b, m):
        for g in G:
            if g[1] == f and np.abs(g[0] - r).max() < 0.16: g[2][:, a:b] |= m; return
        M = np.zeros(D.shape, bool); M[:, a:b] = m; G.append((r, f, M))
    for a, b in zip(bas, son):
        q = D[:, a:b]; n = q[q > 56]; H = len(D)
        if len(n) < max(3, min(12, 0.12 * H)): continue      # minik yazının ince harfi (l, i) birkaç piksel
        t = float(np.sort(n)[int(0.9 * (len(n) - 1))]); m = q > max(56, 0.5 * t); C = K[:, a:b]; guc = q > 0.85 * t
        fark = C[..., 0].astype(np.int16) - C[..., 1]; sn = np.where(fark > 60, 1, np.where(fark < -60, 2, 0)); pay = [float((sn[guc] == i).mean()) for i in range(3)]; ana = int(np.argmax(pay)); par = [i for i in range(3) if pay[i] > 0.1]
        # üst satırın renkli altçizgisi siyah harflere değiyorsa küme iki renklidir: her renk kendi kalıbını alır (yoksa bütün satır kırmızı çıkıyordu)
        for r, m in [(np.median(C[guc & (sn == i)], axis=0) / 255 * SARI, m & ((sn == i) | (i == ana) & ~np.isin(sn, par))) for i in par] if len(par) > 1 else [(np.median(C[guc], axis=0) / 255 * SARI, m)]:
            if m[:5].any() or m[-5:].any():
                L, _ = ndimage.label(m)
                for i, s in enumerate(ndimage.find_objects(L), 1):
                    f = 1 if s[0].start <= 4 and s[0].stop < 0.3 * H else 2 if s[0].stop >= H - 4 and s[0].start > 0.86 * H else 0
                    if f: ekle(r, f, a, b, L == i); m &= L != i
            if m.any(): ekle(r, 0, a, b, m)
    return G


FOTO = {"fz_yapi": {1}, "k1_fz_kangrup": {1}, "k1_fz_kanbilesim": {2}, "k1_fz_kalpkas": {7}, "k1_fz_duzen": {1}, "k1_fz_lokal": {1}, "k1_fz_debi": {1}}      # yazının zemini fotoğraf: harf kalıbı renkten değil, yazının kendi örtüsünden (_yazi_farki)


def _yazi_bas(yol, p, en, at="", zemin=(255, 255, 255, 255)):
    """sayfanın basımı (int16); at: "yazı" ya da "resim" → basmadan önce o nesneler atılır; at sayı ise yalnız o sıradaki nesne kalır"""
    import pypdfium2
    d = pypdfium2.PdfDocument(yol); g = d[p - 1]; sil = [o for i, o in enumerate(g.get_objects(max_depth=1)) if (i != at if isinstance(at, int) else at and (o.type == 1) == (at == "yazı"))]
    for o in sil: g.remove_obj(o)
    if sil: g.gen_content()
    return g.render(scale=en / g.get_size()[0], rev_byteorder=True, fill_color=zemin).to_numpy()[..., :3].astype(np.int16)


def _ortu(yol, p, en, at="resim"): return 255 - (_yazi_bas(yol, p, en, at) - _yazi_bas(yol, p, en, at, (0, 0, 0, 255))).min(axis=2)      # harfin kendi örtüsü (0-255)
def _fark(yol, p, en): return np.abs(_yazi_bas(yol, p, en) - _yazi_bas(yol, p, en, "yazı")).max(axis=2)      # yazının sayfada görünen etkisi; üstü kapalı harfte 0


_SON = {}
def _yazi_iki(yol, p):
    """küçük boyda (harf örtüsü, görünen etki, sayfada görünmeyen yazı nesnelerinin sırası: üstüne resim/kutu konmuş "Yükleniyor…" gibi); son sayfa bellekte tutulur"""
    if (yol, p) not in _SON:
        import pypdfium2
        en = _Harf.EN; D, gor = _ortu(yol, p, en), _fark(yol, p, en); g = pypdfium2.PdfDocument(yol)[p - 1]; w, h = g.get_size(); mb = g.get_mediabox(); k = en / w; giz = []; kap = (D > 20) & (gor <= 2)
        for i, o in enumerate(g.get_objects(max_depth=1)) if kap.sum() > 20 and not g.get_rotation() else ():
            if o.type != 1: continue
            a, b, c, d = o.get_bounds(); q = max(0, a - mb[0] - 1), max(0, mb[1] + h - d - 1), min(w, c - mb[0] + 1), min(h, mb[1] + h - b + 1)
            if q[2] - q[0] < 1 or q[3] - q[1] < 1 or kap[int(q[1] * k):int(q[3] * k) + 1, int(q[0] * k):int(q[2] * k) + 1].sum() < 8: continue
            m = _ortu(yol, p, en, i) > 20      # nesnenin yalnız kendi harfleri: kutusuna başka satırların görünen harfleri de giriyor
            if m.sum() > 8 and (gor[m] <= 2).mean() > 0.5: giz.append(i)
        _SON.clear(); _SON[yol, p] = D, gor, giz
    return _SON[yol, p]


def _yazi_farki(yol, p, en=PIS, saf=True):
    """sayfanın PDF yazısı siyah, geri kalan her yer beyaz (uint8 görüntü). saf: harfin kendi örtüsü; yalnız yazı beyaz ve siyah zemine basılır, rengi fotoğrafa yakın
    harf de tam çıkar, resmin altında gizli kalan yazı çıkmaz. Değilse sayfanın yazılı ve yazısız basımının farkı: resmin altında kalan, görünmeyen yazı boş çıkar"""
    kc, gr, giz = _yazi_iki(yol, p) if saf or en == _Harf.EN else (None, None, None)
    if not saf: D = (_fark(yol, p, en) if gr is None else gr) * 1.6
    else:
        D = kc.copy() if en == _Harf.EN else _ortu(yol, p, en); gor = None if not giz else gr if en == _Harf.EN else _fark(yol, p, en)
        for i in giz: D[(_ortu(yol, p, en, i) > 4) & (gor <= 2)] = 0
    return np.repeat((255 - np.clip(D, 0, 255)).astype(np.uint8)[..., None], 3, axis=2)


_KAY = {}
def _kaynak(deck):
    """(kalemsiz slayt PDF'i, kalem katmanı ya da None); sayfaya eklenmiş el yazısı/kalem notları da görünsün"""
    if deck not in _KAY:
        kl = slss.kalem(deck); src = os.path.join(slss.SLIDES, deck + ".pdf"); src = pikepdf.open(slss.ocr_kaynak(src) if kl else src); kl = pikepdf.open(kl) if kl else None
        if any(pg.obj.get("/Annots") for pg in src.pages):
            try: src.generate_appearance_streams(); src.flatten_annotations()
            except Exception as e: print("not düzleştirme:", e)
        _KAY[deck] = src, kl
    return _KAY[deck]


def _pis_yol(deck, p): return os.path.join(slss.ROOT, "idx", "pis", deck, "%d.pkl" % p)


def _pis_iz(deck, p, isa):
    import hashlib
    f = slss.ocr_kaynak(os.path.join(slss.SLIDES, deck + ".pdf")); return hashlib.md5(json.dumps([PIS, PIS_SURUM, os.path.getmtime(f), isa] + ["foto2"] * (p in FOTO.get(deck, ())), sort_keys=True).encode()).hexdigest()


def _parlak(v): return float((np.asarray(v) ** 2.2) @ np.array([0.2126, 0.7152, 0.0722])) + 0.05      # göreli parlaklık (karşıtlık oranı için)


class _Harf:
    """basılı yazının doğruluk ölçüsü: PDF'teki harflerin kendi örtüsü. Zemini iki renkli kutuda ya da fotoğrafta kalan kelimenin harfi sarının altında lekeye karışıyor
    ya da eksik kalıyordu; kalıbı bu örtüyle uyuşmayan kelime örtünün kendisinden çizilir"""
    EN = 1500

    def __init__(self, deck, p, pw, ph):
        import pypdfium2
        self.yol, self.p, self.k, self.duz, self._tam, self._gor, self._sayfa, self._buyuk = slss.ocr_kaynak(os.path.join(slss.SLIDES, deck + ".pdf")), p, self.EN / pw, [], None, None, None, None
        w, h = pypdfium2.PdfDocument(self.yol)[p - 1].get_size(); self.uy = abs(w - pw) < 0.5 and abs(h - ph) < 0.5
        self.ws = [v for v in slss.katman(os.path.join(slss.SLIDES, deck + ".pdf"))[p - 1][2] if any(c.isalnum() for c in v["text"])] if self.uy else []
        self.a = 255 - _yazi_farki(self.yol, p, self.EN)[..., 0] if self.ws else None
        self.ort = (self.a > 140) & (_yazi_iki(self.yol, p)[1] <= 2) if self.ws else None      # görünen yazının üstüne binen ok/çizim altında kalan harf pikselleri

    def tam(self):
        if self._tam is None: self._tam = _yazi_farki(self.yol, self.p)
        return self._tam

    def gorunur(self, dl, ink):
        """yazı sayfada gerçekten seçiliyor mu (resmin altında kalan yazı çizilmez)"""
        if self._gor is None: self._gor = 255 - _yazi_farki(self.yol, self.p, self.EN, False)[..., 0]
        return float((self._gor[dl][ink] > 40).mean()) > 0.6

    def sayfa(self):
        if self._sayfa is None: self._sayfa = _yazi_bas(self.yol, self.p, self.EN)
        return self._sayfa

    def binen(self, dl, kap):
        """harflerin üstüne binen çizimin rengi; tek renk değilse (fotoğraf) ya da sarıda seçilmeyecek kadar açıksa None"""
        v = self.sayfa()[dl][kap]; c = np.median(v, axis=0)
        return c if (np.abs(v - c).max(axis=1) < 40).mean() > 0.6 and _parlak(SARI) / _parlak(c / 255) >= 1.8 else None

    def cizim(self, Y0, Y1, X0, X1, c):
        """üste binen çizimin (ok) tam boy kalıbı: rengi yazının zemininden çok çizime yakın pikseller, harfler hariç"""
        if self._buyuk is None: self._buyuk = _yazi_bas(self.yol, self.p, PIS)
        q = self._buyuk[Y0:Y1, X0:X1]; h = self.tam()[Y0:Y1, X0:X1, 0] < 235; u = lambda r: np.abs(q - r).max(axis=2); yk = u(c) < 40
        z = q[~h & ~yk]; z = np.median(z, axis=0) if len(z) > 50 else np.array([255, 255, 255]); m = (u(c) < u(z)) & (~h | yk); return ndimage.binary_opening(m, iterations=2) if m.mean() < 0.45 else m & False

    def renk(self, dl, ink):
        """kelimenin slaytta görünen rengi; sarının üstünde okunmayacak kadar açıksa siyah"""
        c = np.median(self.sayfa()[dl][ink], axis=0) / 255
        return c * 255 if _parlak(SARI) / _parlak(c * SARI) >= 3 else c * 0

    def kotu(self, b, G, X0, Y0, en, boy, k):
        """kalıpları (G) harf örtüsüyle uyuşmayan kelimeler → [(ilk sütun, son sütun, renk, üste binen çizimin rengi)]: örtünün dörtte biri kalıpta yok, harfin çevresi de boyalı
        ya da harfin üstüne ok binmiş"""
        W = sorted((w for w in self.ws if b[0] <= (w["x0"] + w["x1"]) / 2 <= b[2] and b[1] <= (w["top"] + w["bottom"]) / 2 <= b[3]), key=lambda w: w["x0"])
        if not W: return []
        M = np.zeros((boy, en), bool)
        for _, _, m in G: M |= m
        o = k / self.k; v = np.arange(int(np.ceil((Y0 + 3) / o)), int((Y0 + boy - 3) / o)); u = np.arange(int(np.ceil((X0 + 3) / o)), int((X0 + en - 3) / o))
        if len(v) < 5 or len(u) < 5: return []
        dl = np.ix_(v, u); m = M[np.ix_(((v + 0.5) * o - Y0).astype(int).clip(0, boy - 1), ((u + 0.5) * o - X0).astype(int).clip(0, en - 1))]; al = self.a[dl]; var = ndimage.binary_dilation(m, iterations=1)
        hale = ndimage.binary_dilation(al > 20, iterations=3) & ~ndimage.binary_dilation(al > 20, iterations=1); out = []
        for i, w in enumerate(W):
            c = (u >= w["x0"] * self.k) & (u <= w["x1"] * self.k); ink = (al > 140) & c; hl = hale & c
            if ink.sum() < 12: continue
            eks, lek = float((~var[ink]).mean()), float(m[hl].mean()) if hl.any() else 0.0; kotu = eks > 0.25 or lek > 0.3
            for g in np.array_split(np.flatnonzero(c), max(1, round((w["x1"] - w["x0"]) / (0.6 * (w["bottom"] - w["top"]))))):      # harf harf: uzun kelimenin yalnız ilk ya da son harfi yutulmuş olabilir
                i1, h1 = ink[:, g], hl[:, g]
                if i1.sum() >= 8 and (~var[:, g][i1]).mean() > 0.4 or h1.sum() >= 12 and m[:, g][h1].mean() > 0.45: kotu = True; break
            kap = self.ort[dl] & ink; bin_ = self.binen(dl, kap) if kap.sum() > max(10, 0.03 * ink.sum()) else None
            if (kotu or bin_ is not None) and self.gorunur(dl, ink):
                self.duz.append((w["text"], round(eks, 2), round(lek, 2), [round(float(w[q]), 1) for q in ("x0", "top", "x1", "bottom")]))
                s0 = 0 if i == 0 else int((W[i - 1]["x1"] + w["x0"]) / 2 * k - X0); s1 = en if i == len(W) - 1 else int((w["x1"] + W[i + 1]["x0"]) / 2 * k - X0); gr = ink & ~kap; out.append((max(0, s0), min(en, s1), self.renk(dl, gr & (al > 220) if (gr & (al > 220)).sum() > 8 else gr), bin_))
        return out


def _koyu_harf(K, silik=False, parlak=False, yumusak=False):
    """doku fotoğrafı üstündeki gri/siyah yazı → beyaz zeminde aynı yazı. Boyalı doku en parlak kanalında açık, yazı üç kanalda da koyudur.
    silik (ekyazi'de elle 2.5): zemin düz renkli, harf ince ve soluk; yarı koyuluktan kesilirse i, t, s çizgileri kayboluyor → geçiş zemine kadar uzanır
    parlak (elle 2.6 koyu, 3.6 beyaz yazı): zemin yatayda parlayıp kararan tüp, oval gibi çizim; tek eşik yarısını siyaha boyar, yarısındaki harfi siler → her sütun kendi zeminine göre ölçülür
    yumusak (elle 2.3): düz açık zeminde gri ya da bulanık yazı; eşiklenince harf tırtıklı çıkıyor → yazı ile zemin arası doğrusal açılır, kenar pürüzsüz kalır"""
    if yumusak:
        v = K.mean(axis=2).astype(np.float32); lo, hi = np.percentile(v, 2), np.percentile(v, 82)
        return np.repeat((255 * np.clip((v - lo - 0.08 * (hi - lo)) / max(1, 0.8 * (hi - lo)), 0, 1)).round().astype(np.uint8)[..., None], 3, axis=2)
    m = K.max(axis=2).astype(np.float32)
    if parlak:
        t, z, w = np.percentile(m, 1.5), np.percentile(m, 92, axis=0), max(3, m.shape[0] // 3) | 1
        z = np.convolve(np.pad(z, w // 2, "edge"), np.ones(w) / w, "valid"); m = 255 - 255 * np.clip((z - t - 12) / 24, 0, 1) * (1 - np.clip((m - t) / np.maximum(20, z - t), 0, 1))      # parlamanın tam ortasında zemin yazıyla aynı renk: orada siyah çizgi çıkmasın
    lo, hi = np.percentile(m, 1.5), np.percentile(m, 60); e = lo + (0.68 if parlak else 0.74 if silik else 0.5) * (hi - lo); g = (0.2 if silik else 0.16) * (hi - lo); a = np.clip((e + g - m) / max(1, 2 * g), 0, 1)[..., None]
    r = np.median(K[m <= lo + 0.2 * (hi - lo)], axis=0); return (255 * (1 - a) + r * a).round().astype(np.uint8)


def pisir(a):
    """slaytın fosforlu bölümünü karışım modu kullanmadan çizilecek parçalara çevirir ve idx/pis/ içine yazar:
    sar: sarı kutular, op: altçizgiler, mas: [kutu, en, boy, renk, G4 harf kalıbı, sarı kutunun sırası, tür] (basılı yazı), res: [kutu, en, boy, JPEG] (resmin içindeki yazı: kendi görüntüsüyle)"""
    import pickle
    deck, p, isa = a; yol = _pis_yol(deck, p); iz = _pis_iz(deck, p, isa)
    try:
        if pickle.load(open(yol, "rb"))["iz"] == iz: return p
    except Exception: pass
    pw, ph, _ = slss.words(deck)[p - 1]; src, _ = _kaynak(deck); d = pikepdf.new(); pg = d.add_blank_page(page_size=(pw, ph)); fx, ic = _slayt_form(d, src, p)
    pg.obj["/Resources"] = Dictionary(XObject=Dictionary(Fx=fx), ExtGState=Dictionary(**{q: Dictionary(Type=Name.ExtGState, BM=Name("/" + b)) for q, b in _GS.items()}))
    pg.obj["/Contents"] = d.make_stream(("q 1 1 1 rg 0 0 %.3f %.3f re f Q\n%s\n%s" % (pw, ph, ic, isa["on"])).encode())
    b = io.BytesIO(); d.save(b); import pypdfium2      # sayfa düzeyinde pdfium karışımları poppler ile aynı çiziyor, üç kat hızlı; sonucu okunur.py poppler ile ayrıca denetler
    I = pypdfium2.PdfDocument(b.getvalue())[0].render(scale=PIS / pw, rev_byteorder=True).to_numpy()[..., :3]
    if p in FOTO.get(deck, ()): I = _yazi_farki(slss.ocr_kaynak(os.path.join(slss.SLIDES, deck + ".pdf")), p)
    F = _yazi_farki(slss.ocr_kaynak(os.path.join(slss.SLIDES, deck + ".pdf")), p) if p not in FOTO.get(deck, ()) and any(b[4] == 2 for b in isa["kut"]) else I
    H = _Harf(deck, p, pw, ph) if any(b[4] == 1 for b in isa["kut"]) else None
    k = I.shape[1] / pw; nk = lambda x0, y0, x1, y1: (x0 / k, ph - y1 / k, x1 / k, ph - y0 / k); sar, mas, res = [], [], []; ocr = [b[:4] for b in isa["kut"] if not b[4]]
    for x0, y0, x1, y1, asil in isa["kut"]:
        X0, Y0, X1, Y1 = max(0, int(np.ceil(x0 * k))), max(0, int(np.ceil(y0 * k))), min(I.shape[1], int(x1 * k)), min(I.shape[0], int(y1 * k))
        if X1 - X0 < 12 or Y1 - Y0 < 12: continue
        K = (F if asil == 2 else I)[Y0:Y1, X0:X1]
        if asil:
            sar.append((x0, ph - y1, x1, ph - y0)); G = _harf_kalip(K); B = H.kotu((x0, y0, x1, y1), G, X0, Y0, X1 - X0, Y1 - Y0, k) if asil == 1 else []
            if B:
                K = K.copy()
                for s0, s1, c, _ in B: T = H.tam()[Y0:Y1, X0 + s0:X0 + s1].astype(np.float32); K[:, s0:s1] = (T + (255 - T) * c / 255).round()
                G = _harf_kalip(K)
                for s0, s1, _, c in B:      # kelimenin üstünden geçen ok kendi renginde, harflerin arkasında kalır
                    if c is None: continue
                    M = np.zeros(K.shape[:2], bool); M[:, s0:s1] = H.cizim(Y0, Y1, X0 + s0, X0 + s1, c); M[:2] = M[-2:] = False
                    if M.any(): G.insert(0, (c / 255, 0, M))
            for r, f, M in G:
                yy, xx = np.flatnonzero(M.any(axis=1)), np.flatnonzero(M.any(axis=0)); a0, a1, b0, b1 = yy[0], yy[-1] + 1, xx[0], xx[-1] + 1
                mas.append((nk(X0 + b0, Y0 + a0, X0 + b1, Y0 + a1), int(b1 - b0), int(a1 - a0), tuple(round(float(v), 3) for v in r), _g4(M[a0:a1, b0:b1]), len(sar) - 1, f))
            continue
        c = np.ones(K.shape, np.float32) * np.array(SARI, np.float32)      # resim içi yazı: görüntünün kendisi sarıya çarpılır, altçizgi kuyrukların arkasında kalır
        for u0, v0, u1, v1, *rn in isa["op"]:
            a0, a1, b0, b1 = max(0, round(v0 * k) - Y0), max(0, round(v1 * k) - Y0), max(0, round(u0 * k) - X0), max(0, round(u1 * k) - X0); c[a0:a1, b0:b1] = rn
        for h in isa.get("hal", []): K = _koyu_harf(255 - K if h[4] >= 3 else K, h[4] % 1 > 0.4, h[4] % 1 > 0.55, 0 < h[4] % 1 < 0.4) if h[:4] == [x0, y0, x1, y1] else K
        im = Image.fromarray((K[2:-2, 2:-2] * c[2:-2, 2:-2]).round().astype(np.uint8)); im = im.resize((max(8, round(im.width * 0.42)), max(8, round(im.height * 0.42))), Image.LANCZOS); b = io.BytesIO(); im.save(b, "JPEG", quality=84, subsampling=0, optimize=True)
        res.append((nk(X0 + 2, Y0 + 2, X1 - 2, Y1 - 2), im.width, im.height, b.getvalue()))
    op, alt = [], []
    for c in isa["op"] + isa.get("alt", []):
        par = [tuple(c[:4])]
        for b in ocr: par = [y for x in par for y in _cikar(x, b)]
        (op if c[4:] else alt).extend(((x[0], ph - x[3], x[2], ph - x[1]), tuple(c[4:])) for x in par)
    os.makedirs(os.path.dirname(yol), exist_ok=True); g = yol + ".%d" % os.getpid(); pickle.dump({"iz": iz, "sar": sar, "op": op, "alt": [b for b, _ in alt], "mas": mas, "res": res, "duz": H.duz if H else []}, open(g, "wb")); os.replace(g, yol); return p


def _resim_form(dst, deck, p, pw, ph, dpi=300):
    im = _ham(deck, p, dpi, bool(slss.kalem(deck))); buf = io.BytesIO()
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
    iz = [int(os.path.getmtime(x)) if os.path.exists(x) else 0 for x in (os.path.join(slss.SLIDES, deck + ".pdf"), __file__, slss.__file__, oge.__file__, os.path.join(slss.ROOT, "qb", "ekyazi.json"))]
    try: d = json.load(open(f)); d = d if d.get("iz") == iz else {}
    except Exception: d = {}
    d.setdefault("iz", iz); ks = _kapali(deck); eks = [p for p in ps if str(p) not in d or d.get("kap", {}).get(str(p)) != ks.get(str(p))]
    if eks:
        slss.words(deck); slss.ocr_sayfa(deck); slss.resim_yazi(deck)
        with cf.ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as ex:
            for p, t in ex.map(_isaret_is, [(deck, p) for p in eks], chunksize=4): d[str(p)] = t
        d["kap"] = {**d.get("kap", {}), **{str(p): ks[str(p)] for p in eks if str(p) in ks}}; json.dump(d, open(f, "w"))
    isl = [(deck, p, d[str(p)]) for p in ps if d[str(p)]]
    if any(not os.path.exists(_pis_yol(deck, p)) or os.path.getmtime(_pis_yol(deck, p)) < max(iz) for _, p, _ in isl) or any(_pis_eski(a) for a in isl):
        with cf.ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as ex: list(ex.map(pisir, isl, chunksize=2))
    return {p: d[str(p)] for p in ps}


def _pis_eski(a):
    import pickle
    try: return pickle.load(open(_pis_yol(a[0], a[1]), "rb"))["iz"] != _pis_iz(*a)
    except Exception: return True


# sayfanın başlangıç grafik durumu: form çağıranın rengini devralır; zeminini renk belirtmeden (varsayılan siyahla) çizen slayt soru sayfasında beyaz çıkıyordu
BAS = "0 g 0 G 1 w 0 J 0 j 10 M [] 0 d 0 Tc 0 Tw 100 Tz 0 Tr 0 Ts"


def _slayt_form(dst, src, p):
    """slaytın özgün sayfası form olarak → (form, çizim komutu)"""
    sp = src.pages[p - 1]; sade(src, sp); mb = [float(v) for v in sp.trimbox]
    return dst.copy_foreign(sp.as_form_xobject()), "q " + BAS + " 1 0 0 1 %.3f %.3f cm /Fx Do Q" % (-mb[0], -mb[1])


def _kalem_koyu(dst, kp, src, p, pw, ph, kut):
    """sarı bandın üstüne gelen açık renkli (beyaz, sarı, camgöbeği) el yazısı ve işaret görünmez oluyordu: o izlerin yalnız banda düşen bölümü aynı tonun
    koyusuyla yeniden çizilir → (form, ilgili kutular) ya da None. Kalın beyaz iz (yazıyı kapatmak için sürülmüş) ve slaytta zaten görünmeyen iz olduğu gibi kalır"""
    mb = [float(v) for v in kp.trimbox]; isik = lambda c: sum(k * (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4) for k, v in zip((0.2126, 0.7152, 0.0722), c)) + 0.05
    oran = lambda a, b: max(isik(a), isik(b)) / min(isik(a), isik(b)); st = dict(m=(1, 0, 0, 1, 0, 0), w=1.0, c=(0.0, 0.0, 0.0), f=(0.0, 0.0, 0.0)); yig, yol, nok, cik, ilgi = [], [], [], [], set(); zem = None; kirp = False
    def renk(v):
        v = [float(x) for x in v if not isinstance(x, Name)]
        return tuple(v) if len(v) == 3 else (v[0],) * 3 if len(v) == 1 else tuple((1 - x) * (1 - v[3]) for x in v[:3]) if len(v) == 4 else (0.0, 0.0, 0.0)
    for o in pikepdf.parse_content_stream(kp):
        op, v = str(o.operator), o.operands
        if op in ("m", "l", "c", "v", "y", "h", "re"):
            yol.append(o); m = st["m"]; q = [float(x) for x in v]
            if op == "re": q = [q[0], q[1], q[0] + q[2], q[1], q[0] + q[2], q[1] + q[3], q[0], q[1] + q[3]]
            nok += [(m[0] * x + m[2] * y + m[4] - mb[0], m[1] * x + m[3] * y + m[5] - mb[1]) for x, y in zip(q[::2], q[1::2])]; continue
        if op in ("W", "W*"): yol.append(o); kirp = True; continue
        if op in ("S", "s", "f", "F", "f*", "B", "B*", "b", "b*", "n"):
            if kirp: cik += yol + [pikepdf.ContentStreamInstruction([], pikepdf.Operator("n"))]
            elif nok and op != "n":
                ciz = op in ("S", "s"); r = st["c" if ciz else "f"]; uz = sum(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 for a, b in zip(nok, nok[1:])); m = st["m"]
                en = st["w"] * abs(m[0] * m[3] - m[1] * m[2]) ** 0.5 if ciz else abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(nok, nok[1:] + nok[:1]))) / max(uz, 0.1)
                if en <= 4.5 and oran(r, SARI) < 2.2:
                    P = [(a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])) for a, b in zip(nok, nok[1:] + nok[-1:]) for t in (0, 0.25, 0.5, 0.75)]; ic = [(i, x, y) for x, y in P for i, B in enumerate(kut) if B[0] - en / 2 < x < B[2] + en / 2 and B[1] - en / 2 < y < B[3] + en / 2]
                    if ic:
                        if zem is None:
                            d = pikepdf.new(); g = d.add_blank_page(page_size=(pw, ph)); fx, kom = _slayt_form(d, src, p); g.obj["/Resources"] = Dictionary(XObject=Dictionary(Fx=fx)); g.obj["/Contents"] = d.make_stream(("q 1 1 1 rg 0 0 %.3f %.3f re f Q\n" % (pw, ph) + kom).encode())
                            b = io.BytesIO(); d.save(b); import pypdfium2; zem = pypdfium2.PdfDocument(b.getvalue())[0].render(scale=1, rev_byteorder=True).to_numpy()[..., :3] / 255.0
                        Z = np.array([zem[min(zem.shape[0] - 1, max(0, int(ph - y))), min(zem.shape[1] - 1, max(0, int(x)))] for _, x, y in ic])
                        if oran(r, tuple(np.median(Z, axis=0))) >= 1.3:
                            hs = max(r) - min(r); k = tuple(round(0.42 * x if hs > 0.25 else y, 3) for x, y in zip(r, (0.08, 0.1, 0.5))); K = [pikepdf.Object.parse(b"%.3f" % x) for x in k]
                            cik += [pikepdf.ContentStreamInstruction(K, pikepdf.Operator("RG")), pikepdf.ContentStreamInstruction(K, pikepdf.Operator("rg"))] + yol + [o]; ilgi |= {i for i, *_ in ic}
            yol, nok, kirp = [], [], False; continue
        if op == "q": yig.append(dict(st))
        elif op == "Q": st = yig.pop() if yig else st
        elif op == "cm":
            a, b = [float(x) for x in v], st["m"]; st["m"] = (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3], a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5])
        elif op == "w": st["w"] = float(v[0])
        elif op in ("SC", "SCN", "RG", "G", "K"): st["c"] = renk(v); continue
        elif op in ("sc", "scn", "rg", "g", "k"): st["f"] = renk(v); continue
        elif op in ("CS", "cs"): continue
        elif op not in ("J", "j", "M", "d", "ri", "i", "gs"): continue      # yazı ve resim yeniden çizilmez
        cik.append(o)
    if not ilgi: return None
    x = dst.copy_foreign(kp.as_form_xobject()); x.write(pikepdf.unparse_content_stream(cik)); return x, sorted(ilgi)


def slayt_kur(dst, src, kl, deck, p, isa, agir=False):
    """tek slayt → (içerik, kaynaklar, en, boy, resme mi çevrildi): altta kalemsiz slayt, üstünde fosfor + altçizgi + harf kalıbı (pisir), en üstte el yazısı notlar"""
    pw, ph, _ = slss.words(deck)[p - 1]; fx, ic = _resim_form(dst, deck, p, pw, ph) if agir else _slayt_form(dst, src, p)
    def kat(ic, **xo):
        x = dst.make_stream(ic.encode()); x.Type = Name.XObject; x.Subtype = Name.Form; x.BBox = Array([0, 0, pw, ph]); x.Resources = Dictionary(XObject=Dictionary(**xo)); return x
    yal = alt = kat("q 1 1 1 rg 0 0 %.3f %.3f re f Q\n" % (pw, ph) + ic, Fx=fx); xo = {}; ust = ""       # Yx = yalın slayt (beyaz tahtanın orta panosu da bunu kullanır)
    if kl and kl.pages[p - 1].obj.Contents.read_bytes().strip():       # notlar ayrı katman: sarının altında kırmızı kalem yeşile dönüyordu
        mb = [float(v) for v in kl.pages[p - 1].trimbox]; iz = kat("q " + BAS + " 1 0 0 1 %.3f %.3f cm /Fx Do Q" % (-mb[0], -mb[1]), Fx=dst.copy_foreign(kl.pages[p - 1].as_form_xobject()))
        yal = kat("/Ax Do\n/Ix Do", Ax=alt, Ix=iz); xo = dict(Ax=alt, Ix=iz); ust = "\n/Ix Do"
    fos = ""
    if isa:
        import pickle
        q = pickle.load(open(_pis_yol(deck, p), "rb")); re_ = lambda b: "%.3f %.3f %.3f %.3f re f" % (b[0], b[1], b[2] - b[0], b[3] - b[1]); L = ["q", "%.3f %.3f %.3f rg" % SARI] + [re_(b) for b in q["sar"] + q.get("alt", [])] + ["%.3f %.3f %.3f rg %s" % (*r, re_(b)) for b, r in q["op"]]
        yer = lambda b, ad: "q %.4f 0 0 %.4f %.4f %.4f cm /%s Do Q" % (b[2] - b[0], b[3] - b[1], b[0], b[1], ad)
        for n, (b, en, boy, r, veri, *_) in enumerate(q["mas"]):
            x = dst.make_stream(veri); x.Type = Name.XObject; x.Subtype = Name.Image; x.Width, x.Height, x.BitsPerComponent, x.ImageMask, x.Filter = en, boy, 1, True, Name.CCITTFaxDecode
            x.DecodeParms = Dictionary(K=-1, Columns=en, Rows=boy); x.Decode = Array([0, 1]); xo["M%d" % n] = x; L.append("%.3f %.3f %.3f rg %s" % (*r, yer(b, "M%d" % n)))
        for n, (b, en, boy, veri) in enumerate(q["res"]):
            x = dst.make_stream(veri); x.Type = Name.XObject; x.Subtype = Name.Image; x.Width, x.Height, x.BitsPerComponent, x.ColorSpace, x.Filter = en, boy, 8, Name.DeviceRGB, Name.DCTDecode
            xo["R%d" % n] = x; L.append(yer(b, "R%d" % n))
        fos = "\n".join(L + ["Q"])
        if ust:
            kut = q["sar"] + q.get("alt", []) + [b for b, *_ in q["res"]]; kk = _kalem_koyu(dst, kl.pages[p - 1], src, p, pw, ph, kut)
            if kk: xo["Kx"] = kat("q " + BAS + " 1 0 0 1 %.3f %.3f cm /Fx Do Q" % (-mb[0], -mb[1]), Fx=kk[0]); ust += "\nq " + " ".join(re_(kut[i])[:-2] for i in kk[1]) + " W n /Kx Do Q"
    return (("/Ax Do\n" if ust else "/Yx Do\n") + fos + ust).encode(), Dictionary(XObject=Dictionary(Yx=yal, **xo)), pw, ph, agir


def _g4_ac(en, boy, veri):
    """_g4'ün tersi: CCITT G4 veri → bool dizi"""
    import struct
    veri += b"\0" * (len(veri) % 2); E = [(256, en), (257, boy), (258, 1), (259, 4), (262, 1), (273, 8), (277, 1), (278, boy), (279, len(veri))]
    return np.asarray(Image.open(io.BytesIO(b"II*\0" + struct.pack("<I", 8 + len(veri)) + veri + struct.pack("<H", len(E)) + b"".join(struct.pack("<HHII", q, 4, 1, v) for q, v in E) + bytes(4))))


_TUM = {}
def _sikisik(deck, p, a0, t, a1, b, mas):
    """satır aralığı harf boyundan dar yazıda sarı kutular iç içe geçer; tek satırlık kesitte harflerin tepesi kesiliyor, üst satırın harfleri görünüyordu.
    Satır sıkışıksa (üstü, altı, [(kutu, en, boy, renk, G4 kalıp)]): yalnız bu satırın harfleri, PDF'teki kendi örtüleriyle. Değilse None"""
    import pypdfium2
    pw, ph, ws = slss.words(deck)[p - 1]; ws = [w for w in ws if min(w["x1"], a1) - max(w["x0"], a0) > 1 and any(c.isalnum() for c in w["text"])]; ort = lambda w: (w["top"] + w["bottom"]) / 2
    own = sorted((w for w in ws if abs(ort(w) - (t + b) / 2) < 0.25 * (b - t)), key=lambda w: w["x0"])
    if not own: return None
    h = max(w["bottom"] - w["top"] for w in own); buy = [w for w in own if w["bottom"] - w["top"] > 0.8 * h]; T, A = min(w["top"] for w in buy), max(w["bottom"] for w in buy); m = (T + A) / 2; h = A - T
    if max((min(w["bottom"], A) - max(w["top"], T) for w in ws if abs(ort(w) - m) > 0.35 * h), default=0) < 0.15 * h: return None
    yol = slss.ocr_kaynak(os.path.join(slss.SLIDES, deck + ".pdf")); g = pypdfium2.PdfDocument(yol)[p - 1]; w0, h0 = g.get_size(); mb = g.get_mediabox()
    if abs(w0 - pw) > 0.5 or abs(h0 - ph) > 0.5 or g.get_rotation(): return None
    if (yol, p) not in _TUM: _TUM.clear(); _TUM[yol, p] = _yazi_farki(yol, p)[..., 0] < 128
    F = _TUM[yol, p]; k = F.shape[1] / pw; X, Y = int(a0 * k), int(t * k); en, boy = int(np.ceil(a1 * k)) - X, int(np.ceil(b * k)) - Y; G = {}; son = None; tp = g.get_textpage()
    K = [(B, _g4_ac(e, y, v), r) for B, e, y, r, v, _, f in mas if f == 0 and min(B[2], a1) > max(B[0], a0) and min(B[3], ph - t) > max(B[1], ph - b)]
    for i in range(tp.count_chars()):
        try: x0, y0, x1, y1 = tp.get_charbox(i); _, v0, _, v1 = tp.get_charbox(i, loose=True)
        except Exception: continue
        x0, x1 = x0 - mb[0], x1 - mb[0]; u0, u1 = mb[1] + ph - y1, mb[1] + ph - y0
        if x1 - x0 < 0.05 or not a0 - 0.5 <= (x0 + x1) / 2 <= a1 + 0.5 or abs(mb[1] + ph - (v0 + v1) / 2 - m) > 0.35 * h: continue
        s = np.s_[max(0, int(u0 * k) - Y - 1):max(0, int(u1 * k) - Y + 2), max(0, int(x0 * k) - X - 1):max(0, int(x1 * k) - X + 2)]; c = F[Y:Y + boy, X:X + en][s]
        if not c.any(): continue
        say = lambda B, M: M[max(0, int((u0 - ph + B[3]) * k)):max(0, int((u1 - ph + B[3]) * k)), max(0, int((x0 - B[0]) * k)):max(0, int((x1 - B[0]) * k))].sum()
        oy = max(((say(B, M), r) for B, M, r in K), default=(0, None)); son = oy[1] if oy[0] > 0.05 * c.size else son or oy[1] or (0.0, 0.0, 0.0)
        M = G.setdefault(son, np.zeros((boy, en), bool)); M[s][:c.shape[0], :c.shape[1]] |= c[:M[s].shape[0], :M[s].shape[1]]
    if not G: return None
    kal = []
    for r, M in G.items():
        yy, xx = np.flatnonzero(M.any(axis=1)), np.flatnonzero(M.any(axis=0)); v0, v1, u0, u1 = yy[0], yy[-1] + 1, xx[0], xx[-1] + 1
        kal.append((((X + u0) / k, ph - (Y + v1) / k, (X + u1) / k, ph - (Y + v0) / k), int(u1 - u0), int(v1 - v0), r, _g4(M[v0:v1, u0:u1])))
    return T, A, kal


def serit_kur(sl, deck, p, a0, t, a1, b, isa, dst=None):
    """bölünmüş cümlenin tek satırı (slayt noktası, üst-sol köken) → (içerik, kaynaklar): yalnız o satırın sarısı, altçizgisi, harfleri; komşu satırın kuyruğu ve çizgisi yok.
    Satır fosfor almadıysa slaytın kendisi kırpılır. sl: slaytın dolu formu (resimleri ortak kullanılır)"""
    import pickle
    ph = slss.words(deck)[p - 1][1]; y0, y1 = ph - b, ph - t; kay = "q 1 0 0 1 %.3f %.3f cm" % (-a0, -y0); q = pickle.load(open(_pis_yol(deck, p), "rb")) if isa else {"sar": [], "res": []}
    ic = lambda B: min(B[3], y1) - max(B[1], y0) > 0.5 * min(B[3] - B[1], y1 - y0) and min(B[2], a1) - max(B[0], a0) > 0.05
    kut = {i: B for i, B in enumerate(q["sar"]) if ic(B)}; res = [(j, r[0]) for j, r in enumerate(q["res"]) if ic(r[0])]; X = np.zeros(400, bool)
    for B in [*kut.values(), *(r for _, r in res)]: X[int(max(0, (B[0] - a0) / (a1 - a0) * 400)):int(np.ceil(min(400, (B[2] - a0) / (a1 - a0) * 400)))] = True
    if X.mean() < 0.9: return (kay + " /S Do Q").encode(), Dictionary(XObject=Dictionary(S=sl))
    r4 = lambda u0, v0, u1, v1: "%.3f %.3f %.3f %.3f re f" % (u0, v0, u1 - u0, v1 - v0); L = [kay, "%.3f %.3f %.3f rg" % SARI] + [r4(max(B[0], a0), B[1], min(B[2], a1), B[3]) for B in kut.values()]; xo = {}; hh = y1 - y0
    sk = _sikisik(deck, p, a0, t, a1, b, q["mas"]) if dst is not None and not res else None
    if sk:
        T, A, kal = sk; op = [(B, r) for B, r in q["op"] if A - 0.3 * (A - T) < ph - (B[1] + B[3]) / 2 < A + 0.25 * (A - T) and min(B[2], a1) - max(B[0], a0) > 0.05]; al = min([ph - A] if not op else [max(ph - A, min(B[1] for B, _ in op))])
        L = [kay, "%.3f %.3f %.3f rg" % SARI] + [r4(a0, al, a1, ph - T)] + ["%.3f %.3f %.3f rg %s" % (*r, r4(max(B[0], a0), B[1], min(B[2], a1), B[3])) for B, r in op]
        for n, (B, en, boy, r, veri) in enumerate(kal):
            x = dst.make_stream(veri); x.Type = Name.XObject; x.Subtype = Name.Image; x.Width, x.Height, x.BitsPerComponent, x.ImageMask, x.Filter = en, boy, 1, True, Name.CCITTFaxDecode
            x.DecodeParms = Dictionary(K=-1, Columns=en, Rows=boy); x.Decode = Array([0, 1]); xo["H%d" % n] = x; L.append("%.3f %.3f %.3f rg q %.4f 0 0 %.4f %.4f %.4f cm /H%d Do Q" % (*r, B[2] - B[0], B[3] - B[1], B[0], B[1], n))
        return "\n".join(L + ["Q"]).encode(), Dictionary(XObject=Dictionary(**xo))
    al = min([B[1] for B in [*kut.values(), *(r for _, r in res)]])
    for B in q.get("alt", []):
        if abs(B[3] - (B[3] - B[1]) / 2.9 - al) < 0.3 * hh and min(B[2], a1) - max(B[0], a0) > 0.05: L.append(r4(max(B[0], a0), B[1], min(B[2], a1), B[3]))
    for B, r in q["op"]:
        if abs((B[1] + B[3]) / 2 - al) < 0.3 * hh and min(B[2], a1) - max(B[0], a0) > 0.05: L.append("%.3f %.3f %.3f rg %s" % (*r, r4(max(B[0], a0), B[1], min(B[2], a1), B[3])))
    im = sl.Resources.XObject; yer = lambda B, ad: "q %.4f 0 0 %.4f %.4f %.4f cm /%s Do Q" % (B[2] - B[0], B[3] - B[1], B[0], B[1], ad)
    for n, (B, _, _, r, _, i, f) in enumerate(q["mas"]):
        kendi = f == 0 and i in kut; kuyruk = f == 1 and i not in kut and abs(q["sar"][i][3] - al) < 0.3 * hh      # satırın kendi kuyruğu alttaki kutunun kalıbında
        if (kendi or kuyruk) and min(B[2], a1) - max(B[0], a0) > 0.05: ad = "M%d" % n; xo[ad] = im["/" + ad]; L.append("%.3f %.3f %.3f rg %s" % (*r, yer(B, ad)))
    for j, B in res: ad = "R%d" % j; xo[ad] = im["/" + ad]; L.append(yer(B, ad))
    return "\n".join(L + ["Q"]).encode(), Dictionary(XObject=Dictionary(**xo))


def gom(yol, deck, cikti=None, on="SL", serit=()):
    """reportlab PDF'indeki boş SL<p> formlarını gerçek slaytla, SC<n> formlarını tek satırlık cümle kesitiyle doldur"""
    dst = pikepdf.open(yol, allow_overwriting_input=True)
    src, kl = _kaynak(deck); form = {}; sc = {}
    for pg in dst.pages:
        for ad, ob in (pg.obj.get("/Resources", Dictionary()).get("/XObject", Dictionary()) or {}).items():
            if ad.startswith("/FormXob." + on): form[int(ad.split(on)[-1])] = ob
            elif ad.startswith("/FormXob.SC"): sc[int(ad.split("SC")[-1])] = ob
    for p in {serit[n][0] for n in sc} - set(form):      # kitaba girmeyen (kopya) slayttan kesit
        x = dst.make_stream(b""); x.Type = Name.XObject; x.Subtype = Name.Form; form[p] = x
    sn = sureler(deck); agir = []; isa = isaretler(deck, sorted(form))
    for p, ob in sorted(form.items()):
        ic, ky, pw, ph, ag = slayt_kur(dst, src, kl, deck, p, isa[p], sn[p - 1] > AGIR); agir += [p] if ag else []
        ob.write(ic); ob["/BBox"] = Array([0, 0, pw, ph]); ob["/Resources"] = ky
    for n, ob in sorted(sc.items()):
        p, a0, t, a1, b = serit[n]; ic, ky = serit_kur(form[p], deck, p, a0, t, a1, b, isa[p], dst); ob.write(ic); ob["/BBox"] = Array([0, 0, a1 - a0, b - t]); ob["/Resources"] = ky
    dst.save(cikti or yol, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    return len(form), agir


if __name__ == "__main__":
    for d in sys.argv[1:]:
        s = sureler(d); print(d, len(s), "slayt | en ağır:", sorted(((v, i + 1) for i, v in enumerate(s)), reverse=True)[:5])
