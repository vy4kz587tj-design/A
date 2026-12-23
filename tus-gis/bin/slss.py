# -*- coding: utf-8 -*-
"""Slayt SS: slayt sayfasında ifadeyi bul, sarı fosfor + lacivert kutu + lacivert ok + kırmızı alt çizgi, kırp."""
import os, re, json, math, hashlib, subprocess, unicodedata
import pdfplumber
from PIL import Image, ImageDraw, ImageChops, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLIDES = os.path.join(ROOT, "slides")
IMG = os.path.join(ROOT, "img", "slss"); os.makedirs(IMG, exist_ok=True)
WCACHE = os.path.join(ROOT, "idx", "slwords"); os.makedirs(WCACHE, exist_ok=True)

NAVY = (20, 40, 110); RED = (205, 25, 25); YEL = (255, 240, 0)

def fold(t):
    t = unicodedata.normalize("NFKD", (t or "").replace("İ", "i").replace("I", "ı").lower())
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    return t.replace("ı", "i")

def _norm(w): return fold(re.sub(r"[^\w]", "", w))

def taze(onbellek, deck):
    """önbellek dosyası slayttan yeni mi? (slayt değişince eski metin/kopya/süre kaydı kullanılmasın)"""
    src = os.path.join(SLIDES, deck + ".pdf")
    return os.path.exists(onbellek) and (not os.path.exists(src) or os.path.getmtime(onbellek) >= os.path.getmtime(src))

def kalem(deck):
    """yalnız kalem izlerini taşıyan dosya (fosforsil.py) ya da None"""
    k, s = (os.path.join(SLIDES, a, deck + ".pdf") for a in ("_kalem", "")); return k if os.path.exists(k) and os.path.getmtime(k) >= os.path.getmtime(s) else None


def ocr_kaynak(src):
    """OCR'ın okuyacağı dosya: kalem izleri çıkarılmış kopya varsa o (fosforsil.py), yoksa slaytın kendisi"""
    k = os.path.join(SLIDES, "_kalemsiz", os.path.basename(src)); return k if os.path.exists(k) and os.path.getmtime(k) >= os.path.getmtime(src) else src


_mem = {}
def words(deck):
    """deck -> [ (pw, ph, [word dicts]) per page ]  (OCR'lu desteler için tesseract tsv)"""
    if deck in _mem: return _mem[deck]
    key = os.path.join(WCACHE, deck + ".json"); src = os.path.join(SLIDES, deck + ".pdf"); gkey = os.path.join(WCACHE, deck + ".n.json")
    if taze(gkey, deck):
        _mem[deck] = json.load(open(gkey)); return _mem[deck]
    out = json.load(open(key)) if taze(key, deck) else _oku_kelime(src, key)
    # zeminle aynı renkte duran gizli yazı (web'den yapışmış "Yükleniyor…" gibi) kelime sayılmaz: fosforu boş yere kutu çiziyordu
    import pypdfium2
    pdf = pypdfium2.PdfDocument(src); kz = pypdfium2.PdfDocument(ocr_kaynak(src)); oc = ocr_sayfa(deck)
    for i, p in enumerate(out, 1):
        if i in oc: continue
        p[2] = [w for w in p[2] if w["text"].strip("\ufffc\ufeff\u200b\u200e\u200f\xad ")]      # görünmez karakterin kutusu komşu harfi siliyordu
        im = pdf[i - 1].render(scale=1.0).to_pil().convert("RGB"); p[2] = _tasan(pdf[i - 1], im, p) + p[2]
        p[2] = [w for w in p[2] if sum(c.isalnum() for c in w["text"]) < 2 or gorunur(im, im.width / p[0], w, p[2])]; p[2] = _ortulu(kz[i - 1], *p)
    json.dump(out, open(gkey, "w"), ensure_ascii=False); _mem[deck] = out
    return out


def _tasan(pg, im, p):
    """sayfanın kenarından taşan başlık/satır: pdftotext bu kelimeleri atlıyor, pdfium veriyor → kutusu sayfaya kırpılmış kelimeler (üstten taşan sırada önce gelsin diye başa eklenir)"""
    pw, ph, ws = p; tp = pg.get_textpage(); out = []; cur = None
    for i in range(tp.count_chars()):
        c = tp.get_text_range(i, 1)
        if not c or c.isspace() or ord(c[0]) < 32: cur = None; continue
        try: l, b, r, u = tp.get_charbox(i, loose=True)
        except Exception: cur = None; continue
        if cur and abs(ph - u - cur["top"]) < 0.5 * (u - b) and -1 <= l - cur["x1"] + (r - l) and l - cur["x1"] < 0.3 * (u - b): cur["text"] += c; cur["top"] = min(cur["top"], ph - u); cur["x1"] = max(cur["x1"], r); cur["bottom"] = max(cur["bottom"], ph - b)
        else: cur = {"text": c, "x0": l, "top": ph - u, "x1": r, "bottom": ph - b}; out.append(cur)
    ek = []
    for w in out:
        if sum(c.isalnum() for c in w["text"]) < 2 or not (w["top"] < 0 or w["bottom"] > ph or w["x0"] < 0 or w["x1"] > pw) or w["bottom"] < 4 or w["top"] > ph - 4 or w["x1"] < 4 or w["x0"] > pw - 4: continue
        if any(min(w["x1"], v["x1"]) - max(w["x0"], v["x0"]) > 0.3 * (w["x1"] - w["x0"]) and min(w["bottom"], v["bottom"]) - max(w["top"], v["top"]) > 0.3 * (w["bottom"] - w["top"]) for v in ws): continue
        w = dict(w, x0=max(0.0, w["x0"]), top=max(0.0, w["top"]), x1=min(pw, w["x1"]), bottom=min(ph, w["bottom"]))
        if gorunur(im, im.width / pw, w, ws): ek.append(w)
    return ek


def _ortulu(pg, pw, ph, ws):
    """kelimeler, sonradan üstüne konan resmin altında kalanlar (slaytta görünmeyenler) çıkarılmış, yarısı kapananlar görünen yerine kırpılmış olarak.
    Kelimeyi çizen yazı nesnesi biliniyorsa ölçü çizim sırası ve resmin o yerdeki donukluğu; bilinmiyorsa harfler resimsiz çizimde var, gerçek sayfada yok"""
    import numpy as np, pypdfium2.raw as R
    N = list(pg.get_objects(max_depth=1)); G, Y = [], []
    for n, o in enumerate(N):
        if o.type not in (R.FPDF_PAGEOBJ_IMAGE, R.FPDF_PAGEOBJ_TEXT): continue
        try: b = o.get_bounds() if hasattr(o, "get_bounds") else o.get_pos(); (Y if o.type == R.FPDF_PAGEOBJ_TEXT else G).append((n, (b[0], ph - b[3], b[2], ph - b[1])))
        except Exception: continue
    yat = lambda w, b: max(0, min(w["x1"], b[2]) - max(w["x0"], b[0])); dik = lambda w, b: max(0, min(w["bottom"], b[3]) - max(w["top"], b[1])); boy = lambda w: w["bottom"] - w["top"]
    aday = [i for i, w in enumerate(ws) if any(yat(w, b) > 1 and dik(w, b) > 0.2 * boy(w) for _, b in G)]
    if not aday: return ws
    k = min(4.0, 2400 / pw); F = np.asarray(pg.render(scale=k).to_pil().convert("RGB"), np.int16); out = list(ws); kalan, S = [], {}
    for i in aday:
        w = ws[i]; yz = [(n, b) for n, b in Y if yat(w, b) > 0.8 * (w["x1"] - w["x0"]) and dik(w, b) > 0.6 * (b[3] - b[1]) and b[3] - b[1] < 1.5 * boy(w)]
        if not yz: kalan.append(i); continue
        n0, b0 = max(yz); u = [(n, b) for n, b in G if n > n0 and yat(w, b) > 1 and dik(w, b) > 0.2 * boy(w)]
        if u: S[i] = (b0, u)
    for n, _ in G: pg.remove_obj(N[n])
    T = np.asarray(pg.render(scale=k).to_pil().convert("RGB"), np.int16)
    if S:
        for o in N:
            if o.type != R.FPDF_PAGEOBJ_IMAGE: pg.remove_obj(o)
        A = {}
        for n in sorted({n for _, u in S.values() for n, _ in u}):
            pg.insert_obj(N[n]); a = pg.render(scale=k, fill_color=(0, 0, 0, 0)).to_numpy(); A[n] = a[..., 3] > 230 if a.shape[2] == 4 else np.ones(a.shape[:2], bool); pg.remove_obj(N[n])
        for i, (b0, u) in S.items():
            w = ws[i]; y0, y1, x0, x1 = int(max(w["top"], b0[1]) * k), int(min(w["bottom"], b0[3]) * k) + 1, max(0, int(w["x0"] * k)), int(w["x1"] * k) + 1
            m = np.zeros(F.shape[:2], bool)[y0:y1, x0:x1]
            for n, _ in u: m |= A[n][y0:y1, x0:x1]
            if not m.size: continue
            acik = np.flatnonzero(m.mean(axis=0) < 0.3)             # harfi tam görünen sütunlar (altı ya da üstü kapanan harf slayttaki hâliyle kalır)
            if len(acik) < 0.15 * m.shape[1]: out[i] = None
            elif len(acik) < 0.97 * m.shape[1] and len(acik) > 0.9 * (acik[-1] - acik[0] + 1): out[i] = dict(w, x0=max(w["x0"], (x0 + acik[0]) / k), x1=min(w["x1"], (x0 + acik[-1] + 1) / k))
    d = lambda a, m, b: float(np.abs(a[m].mean(axis=0) - a[b].mean(axis=0)).max()); gor = {}
    for i in kalan:
        w = ws[i]; y0, y1, x0, x1 = (max(0, int(v * k)) for v in (w["top"], w["bottom"], w["x0"], w["x1"])); t, f = T[y0:y1 + 1, x0:x1 + 1], F[y0:y1 + 1, x0:x1 + 1]
        if t.shape[0] < 6 or t.shape[1] < 4: continue
        z = np.median(np.concatenate([t[:2].reshape(-1, 3), t[-2:].reshape(-1, 3)]), axis=0); u = np.abs(t - z).max(axis=-1)
        if u.max() < 60: continue                                  # beyaz zeminde beyaz yazı: resmin üstüne yazılmış demektir, görünür
        M, B = u > 0.6 * u.max(), u < 0.12 * u.max(); D = []; n = 8      # kelime 8 dilimde: harfi kendi renginde görünen dilimlerin payı
        for j in range(n):
            s = slice(j * t.shape[1] // n, (j + 1) * t.shape[1] // n); m, b = M[:, s], B[:, s]
            if m.sum() < 6 or b.sum() < 6: continue
            D.append(d(f[:, s], m, b) > 0.35 * d(t[:, s], m, b) and float(np.abs(f[:, s][m].mean(axis=0) - t[:, s][m].mean(axis=0)).max()) < 90)
        if D: gor[i] = sum(D) / len(D)
        if D and gor[i] < 0.6: out[i] = None
    for _, b in G:                                                  # altındaki kelimelerin çoğunu örten resim hepsini örtüyordur (şeklin kendi yazısı alttakine denk gelince görünür sanılıyor)
        L = [i for i in gor if gor[i] < 1 and yat(ws[i], b) * dik(ws[i], b) > 0.95 * (ws[i]["x1"] - ws[i]["x0"]) * boy(ws[i])]; k_ = [i for i in L if out[i] is None]
        if len(k_) >= 3 and len(k_) >= 0.6 * len(L): out = [None if i in L else w for i, w in enumerate(out)]
    return [w for w in out if w is not None]


def gorunur(im, k, w, ws=()):
    """kelimenin orta kuşağında zeminden ayrılan bir şey var mı (kutusuna taşan komşu kelimeler sayılmaz)"""
    h = w["bottom"] - w["top"]; x, y = max(0, int(w["x0"] * k)), max(0, int((w["top"] + 0.2 * h) * k)); x1, y1 = max(int(w["x1"] * k) + 1, x + 2), max(int((w["top"] + 0.75 * h) * k), y + 2)
    b = im.crop((x, y, x1, y1)); kom = [v for v in ws if v is not w and v["x0"] < w["x1"] and v["x1"] > w["x0"] and v["top"] < w["bottom"] and v["bottom"] > w["top"]]
    if kom:
        z = b.getcolors(b.width * b.height); z = max(z)[1]; kap = 0
        for v in kom:
            q = (max(0, int(v["x0"] * k) - 1 - x), max(0, int(v["top"] * k) - 1 - y), min(b.width, int(v["x1"] * k) + 2 - x), min(b.height, int(v["bottom"] * k) + 2 - y))
            if q[2] > q[0] and q[3] > q[1]: b.paste(z, q); kap += (q[2] - q[0]) * (q[3] - q[1])
        if kap > 0.7 * b.width * b.height: return True      # geriye bakılacak yer kalmadı: görünür say
    return max(u - a for a, u in b.getextrema()) > 14


_ktm = {}
def katman(src):
    """PDF'in kendi yazı katmanı: [[pw, ph, kelimeler]]. pdftotext -bbox: pdfplumber bazı PDF'lerde her sayfaya tüm destenin kelimelerini veriyordu (k1_mb_konak1: 1438/sayfa)"""
    if src in _ktm: return _ktm[src]
    import html as _h
    out = []; xml = subprocess.run(["pdftotext", "-bbox", src, "-"], capture_output=True, text=True).stdout
    for pgm in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', xml, re.S):
        ws = [{"text": _h.unescape(t), "x0": float(a), "top": float(b), "x1": float(c), "bottom": float(d)}
              for a, b, c, d, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', pgm.group(3))
              if _h.unescape(t).strip()]
        out.append([float(pgm.group(1)), float(pgm.group(2)), ws])
    _ktm[src] = out; return out


def _oku_kelime(src, key):
    out = [list(p) for p in katman(src)]
    bos = {i for i, p in enumerate(out, 1) if len(p[2]) < 8}
    if len(bos) == len(out):                           # hiçbir sayfanın yazı katmanı yok -> tüm deste OCR
        out = _ocr(ocr_kaynak(src), out)
    else:                                              # karışık deste: yalnız yazı katmanı olmayan sayfaları OCR'la
        try:                                           # (katmanı olan sayfa OCR'lanmaz: OCR metni daima daha bozuk)
            import pdf_inspector
            need = {i + 1 for i in pdf_inspector.classify_pdf(src).pages_needing_ocr}
        except Exception:
            need = set()
        only = bos | {i for i in need if i in bos}
        if only: out = _ocr(ocr_kaynak(src), out, only)
    json.dump(out, open(key, "w"), ensure_ascii=False)
    return out

_ocrm = {}
def ocr_sayfa(deck):
    """kendi yazı katmanı olmayan (OCR'lanan) sayfa numaraları"""
    if deck not in _ocrm:
        t = subprocess.run(["pdftotext", os.path.join(SLIDES, deck + ".pdf"), "-"], capture_output=True, text=True).stdout.split("\f")
        _ocrm[deck] = {i for i, x in enumerate(t, 1) if len(x.split()) < 8}
    return _ocrm[deck]

_rz = {}; RCACHE = os.path.join(ROOT, "idx", "slresim"); os.makedirs(RCACHE, exist_ok=True)
RSUR = 10        # resim yazısı okumasının sürümü: okuma değişince artır, önbellek yenilenir
SESLI = re.compile(r"[aeıioöuüâîû]", re.I)

OKUMA = ((330, "keskin"), (330, 110), (220, 80), (330, "yerel"))       # sayfa görüntüsünden okumalar


def _resim_ocr(a, ayri=False):
    """slayttaki resimlerin (tablo, şema) içinde duran yazılar. Aynı yazı birkaç biçimde okunur: önce resmin kendi pikselleri kendi oranında (slaytta enine
    çekilmiş tablo düzgün okunur), sonra sayfa görüntüsü (OKUMA); birinin kaçırdığını öbürü tamamlar. n = kaç okumada görüldü, d = koyu yazı"""
    import tempfile, pypdfium2, pypdfium2.raw as R
    from PIL import ImageChops, ImageFilter
    src, i, pw, ph, ws, tam = a; pg = pypdfium2.PdfDocument(src)[i - 1]; gw, gh = pg.get_size(); K, dog = [(0, 0, pw, ph)] if tam else [], []
    for o in pg.get_objects(max_depth=4):
        if o.type != R.FPDF_PAGEOBJ_IMAGE: continue
        try: l, b, r, t = o.get_bounds() if hasattr(o, "get_bounds") else o.get_pos()
        except Exception: continue
        q = (l / gw * pw, (gh - t) / gh * ph, r / gw * pw, (gh - b) / gh * ph); al = (q[2] - q[0]) * (q[3] - q[1]) / (pw * ph)
        if not (0 < (q[0] + q[2]) / 2 < pw and 0 < (q[1] + q[3]) / 2 < ph) or not 0.06 < al < 0.93: continue
        m = o.get_matrix().get(); dog += [(o, q)] if m[0] > 0 and m[3] > 0 and abs(m[1]) + abs(m[2]) < 1e-3 else []
        if not tam: K.append(q)
    if not K: return i, []
    ust = lambda w, v: min(w["x1"], v["x1"]) > max(w["x0"], v["x0"]) and min(w["bottom"], v["bottom"]) - max(w["top"], v["top"]) > 0.3 * (w["bottom"] - w["top"])
    yerel = lambda im, r: ImageChops.subtract(im.filter(ImageFilter.BoxBlur(r)), im).point(lambda v: 0 if v > 28 else 255)
    def oku(im, sx, sy, x0, y0, koyu, psm=11):
        with tempfile.TemporaryDirectory() as td:
            g = td + "/p.png"; im.save(g)
            try: tsv = subprocess.run(["tesseract", g, "-", "-l", "tur", "--psm", str(psm), "tsv"], capture_output=True, text=True, timeout=120, env=dict(os.environ, OMP_THREAD_LIMIT="1")).stdout
            except subprocess.TimeoutExpired: return []
        yeni = []
        for ln in tsv.splitlines()[1:]:
            c = ln.split("\t")
            if len(c) < 12 or not c[11].strip() or float(c[10]) < 25: continue
            x, y, w, h = (int(v) for v in c[6:10]); w = {"text": c[11], "x0": round(x0 + x / sx, 2), "x1": round(x0 + (x + w) / sx, 2), "top": round(y0 + y / sy, 2), "bottom": round(y0 + (y + h) / sy, 2), "c": int(float(c[10])), "n": 1, "d": koyu}
            cx, cy = (w["x0"] + w["x1"]) / 2, (w["top"] + w["bottom"]) / 2
            if any(q[0] < cx < q[2] and q[1] < cy < q[3] for q in K) and not any(ust(w, v) for v in ws): yeni.append(w)
        return yeni
    syf = {}
    def gorunur(w, im, sx, sy, q):      # resmin bu yeri slaytta gerçekten görünüyor mu (üstü başka yazı ya da kutuyla örtülmüş olabilir)
        if not syf: syf["im"] = pg.render(scale=144 / 72 * pw / gw).to_pil().convert("L")
        ob = (max(8, int((w["x1"] - w["x0"]) * 1.2)), max(6, int((w["bottom"] - w["top"]) * 1.2))); az = lambda g, k: list(g.crop(tuple(int(v) for v in k)).filter(ImageFilter.GaussianBlur(1)).resize(ob, 1).tobytes())
        A = az(syf["im"], (w["x0"] * 2, w["top"] * 2, w["x1"] * 2 + 1, w["bottom"] * 2 + 1)); B = az(im, ((w["x0"] - q[0]) * sx, (w["top"] - q[1]) * sy, (w["x1"] - q[0]) * sx + 1, (w["bottom"] - q[1]) * sy + 1))
        n = len(A); ma, mb = sum(A) / n, sum(B) / n; sa, sb = sum((v - ma) ** 2 for v in A), sum((v - mb) ** 2 for v in B)
        return sa > 0 and sb > 0 and sum((x - ma) * (y - mb) for x, y in zip(A, B)) / (sa * sb) ** 0.5 > 0.5
    def okumalar():
        for o, q in dog:                                     # resmin kendi pikselleri, kendi oranında
            try: im = o.get_bitmap(render=False).to_pil().convert("L")
            except Exception: continue
            en, boy = im.size; k = min(3, 3200 / max(en, boy))
            if en * boy < 9000: continue
            ob = lambda k: im.resize((max(1, int(en * k)), max(1, int(boy * k))), 1)
            for ad, k, psm in (("k6", k, 6), ("k11", min(2, k), 11), ("y11", min(2, k), 11)):
                g = ob(k); g = yerel(g, max(8, int(12 * k))) if ad == "y11" else g.filter(ImageFilter.UnsharpMask(3, 150, 0)); sx, sy = g.width / (q[2] - q[0]), g.height / (q[3] - q[1])
                yield ad, [w for w in oku(g, sx, sy, q[0], q[1], int(ad == "y11"), psm) if gorunur(w, g, sx, sy, q)]
        for dpi, on in OKUMA:
            im = pg.render(scale=dpi / 72 * pw / gw).to_pil().convert("L")
            if on == "keskin": im = im.filter(ImageFilter.UnsharpMask(2, 200, 0))
            elif on == "yerel": im = yerel(im, dpi // 12)                                                      # soluk ya da renkli yazı
            elif on != "duz": im = im.point(lambda v: 0 if v < on else 255)                                    # koyu yazı: 110 açık zeminde, 50-80 fotoğraf üstünde
            yield f"{dpi}{on}", oku(im, dpi / 72, dpi / 72, 0, 0, int(on not in ("duz", "keskin")))
    if ayri: return i, list(okumalar())
    return i, _okuma_birles(y for _, y in okumalar())


def _okuma_birles(okumalar):
    ust = lambda w, v: min(w["x1"], v["x1"]) > max(w["x0"], v["x0"]) and min(w["bottom"], v["bottom"]) - max(w["top"], v["top"]) > 0.3 * (w["bottom"] - w["top"])
    out = []
    for yeni in okumalar:
        for w in yeni:
            w = dict(w); es = [v for v in out if ust(w, v) or ust(v, w)]
            for v in es:
                v["n"] += 1; v["d"] |= w["d"]; h, y = v["bottom"] - v["top"], w["bottom"] - w["top"]
                if 0.45 * h < y < h and _norm(v["text"]) == _norm(w["text"]): v.update(top=w["top"], bottom=w["bottom"])      # dar kutu: yanındaki çizimi içine almasın
            if not es: out.append(w)
            elif w["c"] >= 60 and all(w["x0"] < v["x0"] + 3 and w["x1"] > v["x1"] - 3 for v in es) and (w["x1"] - w["x0"] > 1.15 * sum(v["x1"] - v["x0"] for v in es) or len(es) > 1 and w["c"] >= min(v["c"] for v in es)):      # öncekiler kelimenin parçasıymış
                w["n"] = max(v["n"] for v in es); w["d"] = max(v["d"] for v in es); out = [v for v in out if v not in es] + [w]
            elif len(es) == 1 and w["c"] > es[0]["c"] + 15 and len(w["text"]) >= len(es[0]["text"]): w["n"] = es[0]["n"]; w["d"] = es[0]["d"]; out[out.index(es[0])] = w
    return out


def _guvenli(ws, yerel=()):
    """OCR kelimelerinden gerçek yazı olanlar: okunaklı kelimeler + onların satırındaki bitişik, daha az okunaklı komşular"""
    harf = lambda w: len([c for c in w["text"] if c.isalpha()]); h = lambda w: w["bottom"] - w["top"]
    ws = [w for w in ws if not re.search(r"www|https?:|\.(com|org|net|gov)|forum|gercek|^\W*com\W*$|copyr|©", w["text"], re.I)]      # site adı / filigran
    al = [w for w in ws if SESLI.search(w["text"]) and harf(w) > 2 and (w["c"] >= 80 or w["n"] > 1 and w["c"] >= (45 if harf(w) > 3 else 60))]; kal = [w for w in ws if w not in al]
    yakin = lambda w, v: v is not w and (min(v["bottom"], w["bottom"]) > max(v["top"], w["top"]) and max(v["x0"], w["x0"]) - min(v["x1"], w["x1"]) < 1.6 * h(w) or
                                         min(v["x1"], w["x1"]) > max(v["x0"], w["x0"]) and max(v["top"], w["top"]) - min(v["bottom"], w["bottom"]) < 1.2 * h(w))
    med = lambda L: sorted(L)[len(L) // 2] if L else 0
    iyi = [w for w in al if w["c"] >= 80 and harf(w) > 3]; mh, mo = med([h(w) for w in iyi]), med([(w["x1"] - w["x0"]) / h(w) / len(w["text"]) for w in iyi])      # resimdeki okunaklı yazının boyu ve harf eni
    def bicim(w):      # okunamasa da yazı biçiminde: boyu, harf eni ve harf oranı okunaklı kelimeler gibi
        return len(iyi) > 3 and harf(w) > 3 and harf(w) >= 0.8 * len(w["text"]) and SESLI.search(w["text"]) and 0.7 < h(w) / mh < 1.45 and 0.7 < (w["x1"] - w["x0"]) / h(w) / len(w["text"]) / mo < 1.4
    bel = [w for w in al if not (w["c"] >= 75 or any(yakin(w, v) for v in al) or any(yakin(w, v) for v in yerel) or w["n"] > 2 and bicim(w))]      # tek başına duran belirsiz okuma = çizim
    al = [w for w in al if w not in bel]; kal += bel; n = len(al)
    zy = [w for w in kal if w["n"] > 1 and bicim(w)]; al += [w for w in zy if any(yakin(w, v) for v in zy + al)]; kal = [w for w in kal if w not in al]
    ek = al
    while ek:
        yeni = [w for w in kal if any(0.55 < h(w) / h(v) < 1.7 and min(v["bottom"], w["bottom"]) - max(v["top"], w["top"]) > 0.5 * min(h(v), h(w)) and
                                      -0.3 * h(v) < max(v["x0"], w["x0"]) - min(v["x1"], w["x1"]) < 1.6 * h(v) for v in ek)]
        kal = [w for w in kal if w not in yeni]; al = al + yeni; ek = yeni
    return al, n

def resim_yazi(deck):
    """{sayfa: [kelime]}: resim içindeki yazılar (yalnız en az 5 okunaklı kelimesi olan sayfalar; önbellekli)"""
    if deck in _rz: return _rz[deck]
    f = os.path.join(RCACHE, deck + ".json"); src = os.path.join(SLIDES, deck + ".pdf"); oc = ocr_sayfa(deck)
    d = json.load(open(f, encoding="utf-8")) if taze(f, deck) else {}
    if d.pop("_v", 0) != RSUR:
        from concurrent.futures import ProcessPoolExecutor
        d = {}
        with ProcessPoolExecutor(4) as ex:
            for i, w in ex.map(_resim_ocr, [(ocr_kaynak(src), i, p[0], p[1], [] if i in oc else p[2], i in oc) for i, p in enumerate(words(deck), 1)]):
                if w: d[str(i)] = w
        json.dump({**d, "_v": RSUR}, open(f, "w", encoding="utf-8"), ensure_ascii=False)
    out = {}
    for i, ws in d.items():
        al, n = _guvenli(ws, [] if int(i) in oc else words(deck)[int(i) - 1][2])
        gv = sorted(w["c"] for w in al[:n])
        if n >= 5 and gv[n // 2] >= 78 or (int(i) in oc and n >= 15): out[int(i)] = al
    # elle düzeltme (qb/ekyazi.json): {deste: {sayfa: {"sil": [[x0,üst,x1,alt]...], "ekle": [[yazı,x0,üst,x1,alt(,1: resim/gölge üstünde koyu yazı)]...]}}} pt; yazı birkaç kelimeyse kutu kelimelere bölünür
    try: ek = json.load(open(os.path.join(ROOT, "qb", "ekyazi.json"), encoding="utf-8")).get(deck, {})
    except OSError: ek = {}
    for i, e in ek.items():
        ic = lambda w: any(k[0] <= (w["x0"] + w["x1"]) / 2 <= k[2] and k[1] <= (w["top"] + w["bottom"]) / 2 <= k[3] for k in e.get("sil", []) + [x[1:5] for x in e.get("ekle", [])])
        L = out[int(i)] = [w for w in out.get(int(i), []) if not ic(w)]
        for x in (y for z in e.get("ekle", []) for y in _kelimele(z)):
            w = dict(zip(("text", "x0", "top", "x1", "bottom"), x), c=95, n=9, d=x[5], e=1)      # aynı satırdaki sağ komşusunun önüne girer: ifade araması kelime sırasına bakar
            sag = [j for j, v in enumerate(L) if v["x0"] >= w["x1"] - 2 and min(v["bottom"], w["bottom"]) - max(v["top"], w["top"]) > 0.5 * (w["bottom"] - w["top"])]
            L.insert(min(sag, key=lambda j: L[j]["x0"]) if sag else len(L), w)
    _rz[deck] = out; return out

def _kelimele(z):
    """[yazı, x0, üst, x1, alt(, d)] -> kelime kelime; genişlik harf enlerine göre paylaştırılır"""
    yz, x0, u, x1, a = z[:5]; d = z[5] if len(z) > 5 else 0; k = yz.split()
    if len(k) < 2: return [[yz, x0, u, x1, a, d]]
    fn = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 40); o = (x1 - x0) / fn.getlength(yz); out, on = [], ""
    for w in k: s = x0 + fn.getlength(on) * o; out.append([w, s, u, s + fn.getlength(w) * o, a, d]); on += w + " "
    return out

def _ocr(src, pages, only=None):
    """görsel slaytları tesseract ile okur (4 paralel, sayfa başına tek iş parçacığı)"""
    import tempfile
    from concurrent.futures import ThreadPoolExecutor
    def tek(i):
        pw, ph, ws = pages[i - 1]
        if only is not None and i not in only: return [pw, ph, ws]
        with tempfile.TemporaryDirectory() as d:
            base = os.path.join(d, "p")
            subprocess.run(["pdftoppm", "-r", "200", "-f", str(i), "-l", str(i), "-png", "-singlefile", src, base], check=True)
            try:
                tsv = subprocess.run(["tesseract", base + ".png", "-", "-l", "tur", "tsv"], capture_output=True, text=True,
                                     timeout=90, env=dict(os.environ, OMP_THREAD_LIMIT="1")).stdout
            except subprocess.TimeoutExpired: return [pw, ph, ws]
        s = 200 / 72.0; new = []
        for ln in tsv.splitlines()[1:]:
            f = ln.split("\t")
            if len(f) < 12 or not f[11].strip() or float(f[10]) < 40: continue
            l, t, w, h = (int(x) for x in f[6:10])
            new.append({"text": f[11], "x0": l / s, "x1": (l + w) / s, "top": t / s, "bottom": (t + h) / s})
        return [pw, ph, new]
    with ThreadPoolExecutor(4) as ex: return list(ex.map(tek, range(1, len(pages) + 1)))

def match(ws, find):
    ft = [t for t in (_norm(x) for x in find.split()) if t]
    if not ft: return 0, []
    wn = [_norm(w["text"]) for w in ws]
    def eq(a, b):
        if not a or not b: return False
        if a == b: return True
        n = min(len(a), len(b))
        return n >= 4 and (a.startswith(b) or b.startswith(a)) or (len(a) >= 6 and len(b) >= 6 and a[:5] == b[:5])
    best = (0, []); L = len(ft)
    for i in range(len(ws)):
        if not any(eq(wn[i], t) for t in ft[:2]): continue
        hit, j, k, used = 0, i, 0, []
        while j < len(ws) and j < i + L + 4 and k < L:
            if eq(wn[j], ft[k]): hit += 1; used.append(j); k += 1; j += 1
            elif k + 1 < L and eq(wn[j], ft[k + 1]): hit += 1; used.append(j); k += 2; j += 1
            else: j += 1
        if hit > best[0] and used: best = (hit, [ws[x] for x in range(used[0], used[-1] + 1)])
        if hit == L: break
    return best[0] / L, best[1]

def locate(deck, p, hl):
    """(skor, sayfa) — önce verilen sayfa, sonra ±2, sonra tüm deste"""
    pages = words(deck); n = len(pages)
    order = [p] + [q for d in (1, -1, 2, -2) for q in [p + d]] + list(range(1, n + 1))
    best = (0, p)
    for q in order:
        if not (1 <= q <= n): continue
        s, _ = match(pages[q - 1][2], hl)
        if s > best[0]: best = (s, q)
        if s >= 0.85 and q in order[:5]: return best
    return best

UCOL = [(220, 25, 25), (30, 90, 220), (15, 30, 110)]  # kırmızı, mavi, lacivert kalem

def _segments(ws, s):
    """kelimeleri görsel satırlara ve bitişik parçalara böl -> [(x0,y0,x1,y1)] px; parça içinde üst/alt kenar düz"""
    out = []
    for g in _parcalar(ws):
        cur = None
        for w in g:
            h = w["bottom"] - w["top"]; H = (cur[3] - cur[1]) / s if cur else 0; bos = w["x0"] - cur[2] / s if cur else 9e9
            ic = lambda u, a, U, B, b: u >= U - 0.3 * b and a <= B + 0.25 * b      # küçük kutu büyüğün satırında mı
            us = w.get("asil") and bos < 0.45 * max(h, H) and (ic(w["top"], w["bottom"], cur[1] / s, cur[3] / s, H) if h < H else ic(cur[1] / s, cur[3] / s, w["top"], w["bottom"], h))      # Na⁺, Ca²⁺: satırdan çok küçük üs ayrı parça sayılınca sarının dışında kalıyordu
            if cur and (bos < 2.2 * h and abs(h - H) < 0.6 * h or us):
                cur[2] = max(cur[2], w["x1"] * s); cur[1] = min(cur[1], w["top"] * s); cur[3] = max(cur[3], w["bottom"] * s)
            else:
                if cur: out.append(tuple(cur))
                cur = [w["x0"] * s, w["top"] * s, w["x1"] * s, w["bottom"] * s]
        if cur: out.append(tuple(cur))
    return out

def _rolelines(d, im, ws, s, segs, pad, u):
    wd = max(5, int(6 * u)); rows = []
    for b in sorted(segs, key=lambda b: (b[3], b[0])):
        if rows and abs(rows[-1][3] - b[3]) < 0.5 * (b[3] - b[1]):
            r = rows[-1]; rows[-1] = (min(r[0], b[0]), min(r[1], b[1]), max(r[2], b[2]), max(r[3], b[3]))
        else: rows.append(tuple(b))
    for k, b in enumerate(rows):
        y = b[3] + pad + 2 * u
        d.line([b[0] - pad, y, b[2] + pad, y], fill=UCOL[k % len(UCOL)], width=wd)
        r = wd / 2
        for x in (b[0] - pad, b[2] + pad): d.ellipse([x - r, y - r, x + r, y + r], fill=UCOL[k % len(UCOL)])

YUK = ("dır","dir","dur","dür","tır","tir","tur","tür","ır","ir","ur","ür","ar","er","maz","mez","mış","miş","muş","müş","dı","di","du","dü","ti","tı")
# NOT: _rolelines/RCOL deb2c2d'den beri KULLANILMIYOR; SS ve tam slayt altçizgisini _line4 çizer.
RCOL = {"ozne": (215, 20, 20), "nesne": (25, 95, 230), "yuklem": (10, 25, 105)}

def _rolelines(d, im, ws, s, segs, pad, u):
    """özne=kırmızı, nesne/tümleç=mavi, yüklem=lacivert; slaytta renkli (vurgulu) kelimeye çift çizgi"""
    wd = max(11, int(13 * u)); px = im.load()
    def inside(w):
        cx, cy = (w["x0"] + w["x1"]) / 2 * s, (w["top"] + w["bottom"]) / 2 * s
        return any(b[0] - 2 <= cx <= b[2] + 2 and b[1] - 2 <= cy <= b[3] + 2 for b in segs)
    def vurgu(w):
        x0, y0, x1, y1 = int(w["x0"] * s), int(w["top"] * s), int(w["x1"] * s), int(w["bottom"] * s)
        n = c = 0
        for x in range(x0, x1, 2):
            for y in range(y0, y1, 2):
                r, g, b = px[x, y][:3]; n += 1
                if max(r, g, b) - min(r, g, b) > 110 and not (r > 180 and g > 150): c += 1
        return n and c / n > 0.06
    rows = {}
    for w in ws:
        if w["text"].strip() in ("•", "-", "–", "▪", "") or not inside(w): continue
        rows.setdefault(round(w["bottom"] / 4), []).append(w)
    for g in rows.values():
        g.sort(key=lambda w: w["x0"]); n = len(g); role = ["nesne"] * n
        k = next((i for i, w in enumerate(g) if w["text"][-1] in ",;:"), None)
        k = k + 1 if k is not None else max(1, round(n / 3))
        for i in range(min(k, n)): role[i] = "ozne"
        last = g[-1]["text"].rstrip(".,;:!)").lower()
        if g[-1]["text"].endswith(".") or (n > 1 and last.endswith(YUK)):
            role[-1] = "yuklem"
            if n == 1: role[0] = "yuklem"
        i = 0
        while i < n:
            j = i
            while j + 1 < n and role[j + 1] == role[i] and g[j + 1]["x0"] - g[j]["x1"] < 2.5 * (g[j]["bottom"] - g[j]["top"]): j += 1
            x0, x1 = g[i]["x0"] * s, g[j]["x1"] * s; hh = (g[i]["bottom"] - g[i]["top"]) * s; wd = max(3, int(0.13 * hh)); y = (g[i]["top"] * s) + 0.84 * hh + wd / 2
            col = RCOL[role[i]]; r = wd / 2
            d.line([x0, y, x1, y], fill=col, width=wd)
            for x in (x0, x1): d.ellipse([x - r, y - r, x + r, y + r], fill=col)
            i = j + 1
        for w in g:
            if vurgu(w):
                y = w["top"] * s + 0.84 * hh + wd * 1.6
                d.line([w["x0"] * s, y, w["x1"] * s, y], fill=RCOL[role[g.index(w)]], width=max(4, wd // 2))

def _topic(segs, boxes):
    """cevap satırlarından dikey/yatay komşu satırlara genişleyen konu bloğu (+ üstündeki başlık)"""
    blk = [tuple(b) for b in boxes]; pool = [b for b in segs if b not in blk]
    def hh(b): return b[3] - b[1]
    changed = True
    while changed and len(blk) < 14:
        changed = False
        x0 = min(b[0] for b in blk); x1 = max(b[2] for b in blk)
        y0 = min(b[1] for b in blk); y1 = max(b[3] for b in blk)
        for b in list(pool):
            ov = min(x1, b[2]) - max(x0, b[0])
            gap = max(b[1] - y1, y0 - b[3])
            if ov > 0.3 * min(x1 - x0, b[2] - b[0]) and gap < 1.7 * hh(b):
                blk.append(b); pool.remove(b); changed = True; break
    return blk

UCOL4 = [(220, 20, 20), (20, 20, 20), (12, 25, 110), (140, 10, 35), (0, 135, 45)]  # özne kırmızı, vurgu siyah, yüklem lacivert, tümleç bordo, nesne yeşil
SLF = os.path.join(ROOT, "img", "slfull"); os.makedirs(SLF, exist_ok=True)

def _line4(d, ws, s, keep=None, ince=False):
    """prototip altçizgi: satırda kırmızı/siyah/lacivert/bordo sırayla, kalın; renkler kelime sınırında
    BİTİŞİK → satır başına kopuksuz tek çizgi (kullanıcı: "alt çizerken birleştirme yapılsın")"""
    rows = []; boy = lambda w: w["bottom"] - w["top"]
    def us(w):      # üs/üst simge (10⁻⁹): kendi çizgisi olmaz, satırın üstünden geçerdi
        return len(w["text"].strip()) < 4 and any(boy(v) > 1.25 * boy(w) and -0.3 * boy(v) < max(v["x0"], w["x0"]) - min(v["x1"], w["x1"]) < 0.35 * boy(v) and v["top"] - 0.3 * boy(v) < w["top"] and w["bottom"] < v["bottom"] - 0.12 * boy(v) for v in ws)
    for w in sorted(ws, key=lambda w: w["bottom"]):
        if w["text"].strip() in ("•", "-", "–", "▪", "►", "▶", "") or us(w): continue
        if keep and not keep(w): continue
        # görsel satır = alt kenarı yakın kelimeler (sabit 4 pt kovası bir satırı ikiye bölüp çizgiyi kırıyordu)
        if rows and w["bottom"] - rows[-1][0]["bottom"] < 0.35 * (w["bottom"] - w["top"]): rows[-1].append(w)
        else: rows.append([w])
    import oge
    R = oge.ogeler(ws); par = {id(w): i for i, g in enumerate(_parcalar(ws)) for w in g}
    tum = []
    for sat in rows:
        sat.sort(key=lambda w: w["x0"]); kume = [[sat[0]]]
        for w in sat[1:]:      # yan yana sütun/etiketler ayrı çizilir: çizgi fosforla aynı yerde bölünür
            v = kume[-1][-1]
            if par[id(w)] == par[id(v)] or w["x0"] - v["x1"] < 0.9 * (v["bottom"] - v["top"]): kume[-1].append(w)
            else: kume.append([w])
        tum.append(kume)
    for si, kume in enumerate(tum):
        for g in kume:
            r = [R.get(id(w), 1) for w in g]; hrf = [any(c.isalnum() for c in w["text"]) for w in g]
            for i in range(len(g)):      # tek başına duran işaret (=, →, ~) kendi rengini taşımaz: öncekinin, satır başındaysa sonraki kelimenin çizgisi sürer
                if not hrf[i]: r[i] = r[i - 1] if i else next((q for q, v in zip(r, hrf) if v), r[0])
            h = max(w["bottom"] - w["top"] for w in g) * s; wd = max(4, int(0.15 * h)); alt = sorted(w["bottom"] for w in g)
            if ince: h = sorted(w["bottom"] - w["top"] for w in g)[len(g) // 2] * s; wd = max(4, int(0.09 * h)); alt = alt[:len(alt) // 2 + 1]      # OCR kutuları oynak: ortanca alt kenar, ince çizgi
            y = alt[-1] * s + wd / 2; parca, i = [], 0
            sik = [w["top"] + 0.14 * boy(w) for k2 in tum[si + 1:si + 3] for g2 in k2 for w in g2 if any(c.isalnum() for c in w["text"]) and w["x0"] < g[-1]["x1"] and w["x1"] > g[0]["x0"] and w["top"] > g[0]["top"] + 0.4 * boy(g[0])]
            if sik and y + wd / 2 > min(sik) * s:      # satır arası çok dar: çizgi alttaki satırın harflerine binmez, üst satırın tabanına çekilip inceltilir
                yb = max(min(sik) * s, alt[-1] * s - 0.12 * h); wd = max(0.05 * h, min(wd, yb - alt[-1] * s + 0.2 * h)); y = yb - wd / 2
            while i < len(g):
                j = i
                while j + 1 < len(g) and r[j + 1] == r[i]: j += 1
                parca.append([g[i]["x0"] * s - 0.08 * h, g[j]["x1"] * s + 0.08 * h, r[i]]); i = j + 1
            for p, n in zip(parca, parca[1:]): p[1] = n[0]  # renk değişiminde kelime boşluğu kopukluk bırakmasın
            for x0, x1, c in parca: d.line([x0, y, x1, y], fill=UCOL4[c], width=wd)

def _bright(im, ov):
    """fosfor: kutu içinde açık arka planı beyazlat, koyu yazıyı koru, sonra sarı ile çarp"""
    g = im.convert("L"); txt = g.point(lambda v: 255 if v < 125 else 0)
    lit = Image.composite(im, Image.new("RGB", im.size, (255, 255, 255)), txt)
    box = ov.convert("L").point(lambda v: 255 if v < 250 else 0)
    return Image.composite(ImageChops.multiply(lit, ov), im, box)

def slide_full(deck, p, dpi=220):
    """tüm slayt: her satır sarı fosfor + kalın 4 renkli (kırmızı/siyah/mavi/yeşil) altçizgi -> (jpg, pw, ph)"""
    pw, ph, ws = words(deck)[p - 1]
    out = os.path.join(SLF, f"{deck}_{p}_{dpi}_g3.jpg")
    if os.path.exists(out): return out, pw, ph
    base = out[:-4] + "_raw"
    subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(p), "-l", str(p), "-png", "-singlefile",
                    os.path.join(SLIDES, deck + ".pdf"), base], check=True)
    im = Image.open(base + ".png").convert("RGB"); os.remove(base + ".png")
    sc = im.width / pw; u = sc / 2.2; pad = 3 * u
    ws = [w for w in ws if not (w["text"].strip().isdigit() and w["x0"] > 0.8 * pw and w["top"] < 0.25 * ph)]
    segs = _segments(ws, sc)
    ov = Image.new("RGB", im.size, (255, 255, 255)); od = ImageDraw.Draw(ov)
    for b in segs:
        hp = 0.10 * (b[3] - b[1])
        od.rectangle([b[0] - hp, b[1] - hp * 0.5, b[2] + hp, b[3]], fill=YEL)
    im = _bright(im, ov); d = ImageDraw.Draw(im)
    _line4(d, ws, sc)
    im.save(out, "JPEG", quality=90, optimize=True)
    return out, pw, ph

TSTOP = {"slayt", "hangi", "asagi", "degil", "olara", "gore", "yanli", "dogru", "ilgil", "belir", "icin", "olan", "bir",
         "ile", "gibi", "daha", "veya", "hakki", "nedir", "secen", "ozell", "sunla", "bunla", "hepsi"}
BUL = tuple(b for b in ("•", "▪", "►", "▶", "◦", "●", "■", "□", "➢", "✓", "\uf0a7", "\uf0d8", "\uf076", "\uf0fc", "\uf0b7") if b)

def _tk(s):
    """içerik kelimeleri (5 harflik kök): doğru şık/kök ile slayt cümlesini eşleştirmek için"""
    return {w[:5] for w in re.findall(r"[a-z0-9]{3,}", fold(s))} - TSTOP

def _rows(ws):
    """kelimeler -> satırlar; üst/alt simge (10³, Ca²⁺) yanındaki büyük kelimenin satırına girer"""
    alt = {id(w): w["bottom"] for w in ws}; boy = {id(w): w["bottom"] - w["top"] for w in ws}      # simgenin eşiği yanındaki büyük kelimenin boyu: kendi boyuyla satırı ikiye bölüyordu ("Böylece Ca | ²⁺'nin geri alımı")
    for w in ws:
        hw = w["bottom"] - w["top"]
        if len(w["text"].strip()) > 4: continue
        for p in ws:
            H = p["bottom"] - p["top"]
            if hw < 0.76 * H and -0.15 * H <= w["x0"] - p["x1"] <= 0.3 * H and min(w["bottom"], p["bottom"]) - max(w["top"], p["top"]) > 0.5 * hw:
                alt[id(w)] = p["bottom"]; boy[id(w)] = H; break
    rows = []
    for w in sorted(ws, key=lambda w: alt[id(w)]):
        if rows and alt[id(w)] - alt[id(rows[-1][0])] < 0.35 * boy[id(w)]: rows[-1].append(w)
        else: rows.append([w])
    for g in rows: g.sort(key=lambda w: w["x0"])
    return rows

def _madde(t):
    """tek başına duran madde işareti (Wingdings/Symbol özel karakterleri dahil)"""
    t = t.strip(); return t in BUL or t in ("-", "–") or (len(t) == 1 and 0xF020 <= ord(t) <= 0xF0FF)

KISALT = set("lig ligg art artt for proc gl gll gld gldd nod ncl nuc sup inf ant post dext sin med lat prof dr vb vs bkz or orn str staph strep sp spp subsp cl clost cor myc hem yy mo var int ext com desc asc thor abd digit max min no nos tr trr ram seg diam rec rad fac tub sulc inc".split())  # noktası cümle bitirmez

def _parcalar(ws):
    """satırları sütun boşluğundan ve satır ortasındaki madde işaretinden (yan yana sütunlar) böl -> [[kelime]]"""
    out, sag = [], []                       # sag: sağ sütun parçalarının başlangıcı (x0, üst)
    for g in _rows(ws):
        cur = [g[0]]
        for w in g[1:]:
            h = w["bottom"] - w["top"]; bos = w["x0"] - cur[-1]["x1"]; hv = cur[-1]["bottom"] - cur[-1]["top"]
            boyu = w.get("asil") and cur[-1].get("asil") and bos > 0.6 * min(h, hv) and max(h, hv) > 1.5 * min(h, hv) and all(sum(c.isalpha() for c in v["text"]) > 3 for v in (cur[-1], w))      # yan yana duran büyük başlık ile küçük metin aynı satır değil: başlığın altçizgisi metnin içinden geçiyordu
            if bos < 2.2 * h and not boyu and cur[-1].get("sut") == w.get("sut") and not (w["text"].strip() not in ("-", "–") and _madde(w["text"]) and bos > 0.5 * h): cur.append(w)
            else: out.append(cur); cur = [w]; sag.append((w["x0"], w["top"]))
        out.append(cur)
    hizali = lambda w, h, yon: any(abs(x - w["x0"]) < 0.1 * h and 0.5 * h < (t - w["top"]) * yon < 1.7 * h for x, t in sag)
    son = []                                # sütun arası dar satır: komşu satırlardaki sağ sütun başlangıcıyla hizalıysa orası da bölünür
    for c in out:
        cur = [c[0]]
        for w in c[1:]:
            h = w["bottom"] - w["top"]
            bos = w["x0"] - cur[-1]["x1"]
            if bos > 0.9 * h and any(abs(x - w["x0"]) < 0.4 * h and 0 < abs(t - w["top"]) < 3.2 * h for x, t in sag): son.append(cur); cur = [w]
            elif bos > 0.15 * h and hizali(w, h, 1) and hizali(w, h, -1): son.append(cur); cur = [w]      # araları çok dar iki sütun: hem üst hem alt satırda sağ sütun tam burada başlıyor
            else: cur.append(w)
        son.append(cur)
    return son

def _aralik(ws, hl):
    """'ilk ifade … son ifade' -> ilk ifadenin satırından son ifadenin satırına kadar, aynı sütundaki satırlar (liste soruları)"""
    a, b = [t.strip() for t in hl.split("…", 1)]; (s1, w1), (s2, w2) = match(ws, a), match(ws, b)
    if min(s1, s2) < 0.6: return []
    u, v = w1 + w2, []; P = _parcalar(ws); ids = {id(w) for w in u}; t, al = min(w["top"] for w in u), max(w["bottom"] for w in u)
    k = [c for c in P if any(id(w) in ids for w in c)]; x0, x1 = min(c[0]["x0"] for c in k), max(c[-1]["x1"] for c in k)      # sütunun eni = ifadelerin geçtiği satırların eni
    for c in P:
        h = 0.3 * max(w["bottom"] - w["top"] for w in c)
        if min(w["top"] for w in c) >= t - h and max(w["bottom"] for w in c) <= al + h and c[0]["x0"] < x1 and c[-1]["x1"] > x0:
            c = [w for w in c if not _madde(w["text"])]
            if c: v.append(c)
    return v

def _sentences(ws):
    """sayfa kelimeleri -> cümle/madde listeleri; önce sütun/kutu blokları (sağdaki resim yazısı karışmaz)"""
    chunks, first = _parcalar(ws), set()
    blocks = []
    for c in chunks:
        first.add(id(c[0])); x0, x1 = c[0]["x0"], c[-1]["x1"]
        top = min(w["top"] for w in c); h = max(w["bottom"] - w["top"] for w in c)
        for b in blocks:
            l = b[-1]; lb = max(w["bottom"] for w in l)
            if -0.2 * h <= top - lb < 0.9 * h and min(x1, l[-1]["x1"]) - max(x0, l[0]["x0"]) > -0.5 * h:
                b.append(c); break
        else: blocks.append([c])
    out = []
    for b in blocks:
        cur = []
        for w in (w for c in b for w in c):
            t = w["text"].strip(); h = w["bottom"] - w["top"]
            bul = t.startswith(BUL) or ((t == "o" or _madde(t)) and id(w) in first)
            hp = sorted(x["bottom"] - x["top"] for x in cur)[len(cur) // 2] if cur else h
            # yazı boyu değişimi yalnız satır başında (OCR kelime kutuları harfe göre değişir: 've' < 'karaciğer')
            if cur and (bul or (id(w) in first and abs(h - hp) > 0.45 * max(h, hp))):
                out.append(cur); cur = []
            cur.append(w)
            if t[-1:] in ".!?" and not re.fullmatch(r"\(?[A-Za-zÇĞİÖŞÜçğıöşü]{1,2}\.|\d+\.", t) and _norm(t) not in KISALT:
                out.append(cur); cur = []
        if cur: out.append(cur)
    return out

def _hit(a, b):
    """a'daki köklerden kaçı b'de (yazım farkına toleranslı: mezenterium~mesenterium, agar~agarda)"""
    n = 0
    for x in a:
        if x in b or any(min(len(x), len(y)) >= 4 and (x.startswith(y) or y.startswith(x)) or
                         (len(x) == len(y) == 5 and sum(c != d for c, d in zip(x, y)) == 1) for y in b): n += 1
    return n

def _anchor(ws, hl, ans, stem, need=0.6):
    """cevabın geçtiği cümle (kelime listesi) ya da None. hl'nin cümlesi doğru şıkkın bir terimini içeriyorsa o;
    içermiyorsa doğru şık terimlerinin en az yarısını içeren en iyi cümle (kullanıcı: 'alakasız yeri gösterme')."""
    sents = _sentences(ws)
    if not sents: return None
    ka, ks = _tk(ans), _tk(stem)
    T = [_tk(" ".join(w["text"] for w in s)) for s in sents]
    hs, ids = None, set()
    if hl:
        sc, hw = match(ws, hl)
        if sc >= 0.6 and hw:
            ids = {id(w) for w in hw}
            k = max(range(len(sents)), key=lambda i: sum(id(w) in ids for w in sents[i]))
            if any(id(w) in ids for w in sents[k]): hs = k
    sa = lambda i: _hit(ka, T[i]) / len(ka) if ka else 0.0
    ss = lambda i: _hit(ks, T[i]) / len(ks) if ks else 0.0
    b = max(range(len(sents)), key=lambda i: (sa(i), ss(i)))
    neg = re.search(r"degil|yanlis|yoktur|olamaz|beklenmez|disinda|haric|bulunmaz|gorulmez|icermez", fold(stem))
    # hl cümlesinden yalnız şu hâlde ayrıl: cevabın hiçbir terimi yok, soru olumsuz değil, hl kısa/konu dışı
    kay = hs is None or (ka and sa(hs) == 0 and not neg and (ss(hs) < 0.5 or len(hl.split()) <= 3))
    if hs is not None and not (kay and sa(b) >= need): k = hs
    elif ka and sa(b) >= need: k = b
    else: return None
    s = [w for w in sents[k] if not _madde(w["text"])]
    rows = _rows(s)
    if len(rows) > 6:   # çok uzun blok → yalnız hl/cevap geçen satırlar
        keep = [r for r in rows if any(id(w) in ids for w in r) or (ka & _tk(" ".join(w["text"] for w in r)))]
        s = [w for r in (keep[:6] or rows[:4]) for w in r]
    return s or None

def _arrow(d, tail, tip, w, col=NAVY):
    """kalın lacivert ok, beyaz kenarlı, büyük üçgen uç"""
    (ax, ay), (bx, by) = tail, tip
    L = math.hypot(bx - ax, by - ay) or 1.0; ux, uy = (bx - ax) / L, (by - ay) / L; px, py = -uy, ux
    for c, e in (((255, 255, 255), 0.45 * w), (col, 0)):
        cx, cy = bx - ux * 3.0 * w, by - uy * 3.0 * w; hw_ = 1.9 * w + e
        d.line([ax - ux * e, ay - uy * e, cx, cy], fill=c, width=int(w + 2 * e))
        d.polygon([(bx + ux * e, by + uy * e), (cx + px * hw_ - ux * e, cy + py * hw_ - uy * e),
                   (cx - px * hw_ - ux * e, cy - py * hw_ - uy * e)], fill=c)

def shot(deck, p, hl, dpi=300, ans="", stem=""):
    """SS jpg yolu, sayfa, işaret (1/0). Cevabın geçtiği cümle (hl + doğru şık terimleriyle) kırmızı çerçeve +
    büyük lacivert ok; görüntü o bölgeye yakınlaşır. Bulunamazsa tüm slayt, işaretsiz (yanlış yer göstermez)."""
    pages = words(deck)
    sc, q = locate(deck, p, hl) if hl else (0, p)
    if sc < 0.6: q = p
    ch = _anchor(pages[q - 1][2], hl if sc >= 0.6 else "", ans, stem)
    if not ch and ans:
        for r in (p, p - 1, p + 1):
            if r != q and 1 <= r <= len(pages):
                ch = _anchor(pages[r - 1][2], "", ans, stem, need=0.7)
                if ch: q = r; break
    key = hashlib.md5(f"{deck}|{q}|{hl}|{ans}|{stem}|{dpi}|v27".encode()).hexdigest()[:14]
    out = os.path.join(IMG, key + ".jpg")
    if os.path.exists(out): return out, q, 1.0 if ch else 0.0
    pw, ph, ws = pages[q - 1]
    base = os.path.join(IMG, key + "_raw")
    subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(q), "-l", str(q), "-png", "-singlefile",
                    os.path.join(SLIDES, deck + ".pdf"), base], check=True)
    im = Image.open(base + ".png").convert("RGB"); os.remove(base + ".png")
    s = im.width / pw; IW, IH = im.size; u = s / 2.2
    if ch:
        boxes = sorted(((min(w["x0"] for w in g) * s, min(w["top"] for w in g) * s,
                         max(w["x1"] for w in g) * s, max(w["bottom"] for w in g) * s) for g in _rows(ch)), key=lambda b: (b[1], b[0]))
        lh = sorted(b[3] - b[1] for b in boxes)[len(boxes) // 2]
        ov = Image.new("RGB", im.size, (255, 255, 255)); od = ImageDraw.Draw(ov)
        pad = 3 * u
        segs = _topic(_segments(ws, s), boxes)
        for b in segs: od.rectangle([b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad], fill=YEL)
        im = _bright(im, ov)
        d = ImageDraw.Draw(im)
        def _in(w, S=segs):
            cx, cy = (w["x0"] + w["x1"]) / 2 * s, (w["top"] + w["bottom"]) / 2 * s
            if any(b[0] - 2 <= cx <= b[2] + 2 and b[1] - 2 <= cy <= b[3] + 2 for b in boxes): return False  # cevap satırı: lacivert
            return any(b[0] - 2 <= cx <= b[2] + 2 and b[1] - 2 <= cy <= b[3] + 2 for b in S)
        _line4(d, ws, s, _in)
        x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes); x1 = max(b[2] for b in boxes); y1 = max(b[3] for b in boxes)
        fx0, fy0, fx1, fy1 = x0 - 0.2 * lh, y0 - 0.15 * lh, x1 + 0.2 * lh, y1 + 0.3 * lh
        # cevap cümlesi: kalın lacivert altçizgi (kırmızı çerçeve yok)
        uw = max(5, int(0.12 * lh), int(0.003 * IW))
        for b in boxes: d.rectangle([b[0] - 2, b[3] + 0.06 * lh, b[2] + 2, b[3] + 0.06 * lh + uw], fill=NAVY)
        # büyük lacivert ok: sol üstten çerçevenin köşesine; üstte yer yoksa soldan yatay
        Lr = max(2.6 * lh, 0.07 * IW); aw = max(6, int(0.24 * lh), int(0.0065 * IW))  # küçük etikette de büyük ok
        tip = (fx0 - 0.04 * lh, fy0 - 0.04 * lh); tail = (tip[0] - 0.72 * Lr, tip[1] - 0.72 * Lr)
        if tail[1] < 0.3 * lh or tail[0] < 0.3 * lh:  # yer yoksa soldan yatay
            yc = (boxes[0][1] + boxes[0][3]) / 2; tip = (fx0 - 0.06 * lh, yc); tail = (tip[0] - Lr, yc)
        tail = (max(0.3 * lh, tail[0]), max(0.3 * lh, tail[1]))
        _arrow(d, tail, tip, aw)
        # kırp: çerçeve + ok + bağlam; okunur olsun diye dar (en az %55 genişlik)
        bx0 = min(fx0, tail[0]) - 0.5 * lh; by0 = min(fy0, tail[1]) - 0.5 * lh; bx1 = fx1 + 0.8 * lh; by1 = fy1 + 0.8 * lh
        cw = IW; chh = min(IH, max(by1 - by0, 0.36 * cw))
        cx = (bx0 + bx1) / 2; cy = (by0 + by1) / 2
        L = min(max(0, cx - cw / 2), IW - cw); T = min(max(0, cy - chh / 2), IH - chh)
        im = im.crop((int(L), int(T), int(L + cw), int(T + chh)))
    # siyah letterbox şeritlerini kırp (sütunun %85'i koyuysa şerit)
    bw = im.convert("L").point(lambda v: 255 if v < 60 else 0)
    cnt = bw.resize((im.width, 1), Image.BOX).tobytes(); a, b = 0, im.width
    while a < b - 10 and max(cnt[a:a + 6]) > 216: a += 1
    while b > a + 10 and max(cnt[max(0, b - 6):b]) > 216: b -= 1
    if a > 0 or b < im.width: im = im.crop((a, 0, b, im.height))
    # beyaz kenarları kırp
    g = im.convert("L").point(lambda v: 255 if v < 235 else 0)
    bb = g.getbbox()
    if bb:
        p = int(14 * u)
        im = im.crop((max(0, bb[0] - p), max(0, bb[1] - p), min(im.width, bb[2] + p), min(im.height, bb[3] + p)))
    cap = 1100
    if im.width > cap: im = im.resize((cap, int(im.height * cap / im.width)), Image.LANCZOS)
    im.save(out, "JPEG", quality=88, optimize=True)
    return out, q, 1.0 if ch else 0.0

def _ok_yeri(fr, lh, ws, pw, ph):
    """çerçeveye giden ok (kuyruk, uç): soldan/sağdan/alttan/üstten; yazının üstüne en az binen yön"""
    L = min(max(2.4 * lh, 0.065 * pw), 0.11 * pw); b = 2.0; e = 0.22 * lh
    yc = (fr[1] + fr[3]) / 2; xc = fr[0] + min(0.25 * (fr[2] - fr[0]), 3 * lh)
    ad = [((fr[0] - b - L, yc), (fr[0] - b, yc)), ((fr[2] + b + L, yc), (fr[2] + b, yc)),
          ((xc, fr[3] + b + L), (xc, fr[3] + b)), ((xc, fr[1] - b - L), (xc, fr[1] - b))]
    iyi = []
    for i, ((ax, ay), (bx, by)) in enumerate(ad):
        if not (1 <= ax <= pw - 1 and 1 <= ay <= ph - 1): continue
        x0, x1, y0, y1 = min(ax, bx) - (e if i > 1 else 0), max(ax, bx) + (e if i > 1 else 0), min(ay, by) - (e if i < 2 else 0), max(ay, by) + (e if i < 2 else 0)
        n = sum(w["x0"] < x1 and w["x1"] > x0 and w["top"] < y1 and w["bottom"] > y0 for w in ws)
        iyi.append((n, i, ((ax, ay), (bx, by))))
    if iyi and min(iyi)[0] == 0: return min(iyi)[2]
    if fr[0] < 0.14 * pw: return "oluk"      # yazıya binmeden yer yok: ok, resmin solundaki boş şeritten girer
    if iyi: return min(iyi)[2]
    sol, sag = fr[0] - b, pw - fr[2] - b      # çerçeve slaydı kaplıyor: kalan boşluğa sığan kısa ok
    if max(sol, sag) > 0.02 * pw: return ((1, yc), (fr[0] - b, yc)) if sol >= sag else ((pw - 1, yc), (fr[2] + b, yc))
    return None

def _cerceve(rows, pw, ph):
    """satırlar -> (çerçeve, satırlar, ortanca satır yüksekliği)"""
    boxes = [(min(w["x0"] for w in g), min(w["top"] for w in g), max(w["x1"] for w in g), max(w["bottom"] for w in g)) for g in rows]
    lh = sorted(b[3] - b[1] for b in boxes)[len(boxes) // 2]
    return (max(1, min(b[0] for b in boxes) - 0.15 * lh), max(1, min(b[1] for b in boxes) - 0.12 * lh),
            min(pw - 1, max(b[2] for b in boxes) + 0.15 * lh), min(ph - 1, max(b[3] for b in boxes) + 0.25 * lh)), rows, lh

def _kenar(c, ws, pw):
    """çerçevenin yan kenarı bir kelimenin üstünden geçmesin: kesilen kelimeyi içine alana dek yana büyür"""
    (x0, y0, x1, y1), rows, lh = c
    for _ in range(4):
        k = [w for w in ws if y0 < (w["top"] + w["bottom"]) / 2 < y1 and not _madde(w["text"]) and w["bottom"] - w["top"] < 2 * lh]
        sol = [w["x0"] for w in k if w["x0"] < x0 - 0.05 * lh and w["x1"] > x0 + 0.05 * lh]; sag = [w["x1"] for w in k if w["x0"] < x1 - 0.05 * lh and w["x1"] > x1 + 0.05 * lh]
        if not sol and not sag: break
        if sol: x0 = max(1, min(sol) - 0.15 * lh)
        if sag: x1 = min(pw - 1, max(sag) + 0.15 * lh)
    return (x0, y0, x1, y1), rows, lh

def metin_kutu(ws, t, pw, ph):
    """slayttaki 't' ifadesinin kutusu (pt); ifade tek satırda geçer"""
    sc, w = match(ws, t)
    if sc < 0.6: return None
    g = max(_rows(w), key=len); return _cerceve([g], pw, ph)[0]

def sayfa_no(w, pw, ph):
    """slaytın köşesindeki sayfa numarası mı?"""
    t = w["text"].strip()
    return t.isdigit() and ((w["x0"] > 0.8 * pw or w["top"] > 0.9 * ph) and (w["top"] < 0.25 * ph or w["top"] > 0.85 * ph) or len(t) == 3 and w["x0"] > 0.88 * pw and w["top"] > 0.8 * ph)

OLUMSUZ = re.compile(r"degil|yanlis|yoktur|olamaz|beklenmez|disinda|haric|bulunmaz|gorulmez|icermez|olusturmaz|hangisi .*m[ae]z\b")

def _tamamla(ws, ch, ans, stem=""):
    """cevabın sayıları ya da terimlerinin yarısı çerçevenin dışında kalıyorsa çerçeve cevabı bütünüyle gösterene dek büyür:
    önce aynı satırdaki hücreler ve cümleler, sonra aynı sütundaki komşu cümleler (en çok 7 satır)"""
    sy = lambda t: {n.replace(",", ".") for n in re.findall(r"(?<![^\W\d_])\d+(?:[.,]\d+)?(?![^\W\d_])", t)}
    met = lambda L: " ".join(w["text"] for w in L); ka = set() if OLUMSUZ.search(fold(stem)) else _tk(ans); san = sy(ans)
    def kap(L): t = met(L); return {("s", n) for n in san & sy(t)} | {("k", k) for k in ka & _tk(t)}
    eksik = lambda h: any(a == "s" for a, _ in h) or (ka and sum(a == "k" for a, _ in h) >= 0.5 * len(ka))
    var = kap(ch); ist = kap(ws) - var
    if not eksik(ist): return ch
    lh = sorted(w["bottom"] - w["top"] for w in ch)[len(ch) // 2]; S = [[w for w in s if not _madde(w["text"])] for s in _sentences(ws)]; S = [s for s in S if s]; ids = {id(w) for w in ch}
    R = [(min(w["top"] for w in g), max(w["bottom"] for w in g)) for g in _rows(ch)]; ayni = lambda w: any(a <= (w["top"] + w["bottom"]) / 2 <= b for a, b in R)
    yan = [w for s in S if any(ayni(w) for w in s) and not any(id(w) in ids for w in s) and kap(s) - var and len(_rows(s)) <= 4 for w in s]      # tablo hücresi ya da aynı satırda başlayan cümle
    if yan:
        x0, x1 = min(w["x0"] for w in ch + yan), max(w["x1"] for w in ch + yan); yi = {id(w) for w in yan}
        ch = ch + yan + [w for w in ws if id(w) not in ids | yi and ayni(w) and x0 <= (w["x0"] + w["x1"]) / 2 <= x1 and not _madde(w["text"])]; ids = {id(w) for w in ch}
    ist -= kap(ch); ix = [i for i, s in enumerate(S) if any(id(w) in ids for w in s)]
    if not eksik(ist) or not ix: return ch
    x0, x1, n0 = min(w["x0"] for w in ch), max(w["x1"] for w in ch), len(_rows(ch)); en = (0, ch, ix[0], ix[-1])
    for a in range(ix[0], max(-1, ix[0] - 4), -1):
        for b in range(ix[-1], min(len(S), ix[-1] + 7)):
            ek = [i for i in range(a, b + 1) if i not in ix]
            if not ek: continue
            if any(min(x1, max(w["x1"] for w in S[i])) <= max(x0, min(w["x0"] for w in S[i])) for i in ek): break      # başka sütun
            P = ch + [w for i in ek for w in S[i]]; r = sorted((min(w["top"] for w in g), max(w["bottom"] for w in g)) for g in _rows(P))
            if len(r) > 7 or any(q[0] - p[1] > 1.5 * lh for p, q in zip(r, r[1:])): break
            puan = sum(3 if h[0] == "s" else 1 for h in kap(P) & ist) - 0.35 * (len(r) - n0)
            if puan > en[0]: en = (puan, P, a, b)
    P = en[1]
    if len(_rows(P)) > 5:      # uzun çerçevede cevaba katkısı olmayan baştaki cümle atılır
        for i in range(en[2], en[3]):
            si = {id(w) for w in S[i]}; K = [w for w in P if id(w) not in si]
            if not K or kap(K) != kap(P) or _tk(met(S[i])) & _tk(stem) or min(w["top"] for w in K) < max(w["bottom"] for w in S[i]) - 0.4 * lh: break      # başlığı ya da tablo satırının ilk hücresini atma
            P = K
    return P

def yer_satir(deck, p, hl, ans="", stem=""):
    """cevabın slayttaki yeri: (sayfa, (çerçeve x0,y0,x1,y1) | None, çerçevedeki satırlar [[kelime]], satır yüksekliği, pw, ph); pt, üst-sol köken"""
    pages = [(a, b, [w for w in ws if not sayfa_no(w, a, b)]) for a, b, ws in words(deck)]
    if hl[:1] == "-" and (hl == "-" or hl[1] == "@"): return p, None, [], 0, pages[p - 1][0], pages[p - 1][1]      # şekil sorusu: slaytın tamamı ya da "-@" bölgesi
    pw, ph, ws = pages[p - 1]; rows = _aralik(ws, hl) if "…" in hl else []
    if rows: return (p, *_kenar(_cerceve(rows, pw, ph), ws, pw), pw, ph)
    sc, q = locate(deck, p, hl) if hl else (0, p)
    if sc < 0.6: q = p
    ch = _anchor(pages[q - 1][2], hl if sc >= 0.6 else "", ans, stem)
    if not ch and ans:
        for r in (p, p - 1, p + 1):
            if r != q and 1 <= r <= len(pages):
                ch = _anchor(pages[r - 1][2], "", ans, stem, need=0.7)
                if ch: q = r; break
    pw, ph, ws = pages[q - 1]
    if not ch: return q, None, [], 0, pw, ph
    rows = _rows(ch); want = _tk(hl) | _tk(ans)
    if want and len(rows) > 4:  # uzun blokta kutu yalnız cevabı taşıyan satırlar; kısa cümle yarım kesilmez
        sc_ = [len(_tk(" ".join(w["text"] for w in g)) & want) for g in rows]
        if max(sc_) > 0:
            ix = [i for i, v in enumerate(sc_) if v > 0]; rows = rows[ix[0]:ix[-1] + 1]
    if ans and hl: rows = _rows(_tamamla(ws, [w for g in rows for w in g], ans, stem))
    return (q, *_kenar(_cerceve(rows, pw, ph), ws, pw), pw, ph)

def yer(deck, p, hl, ans="", stem=""):
    """(sayfa, çerçeve | None, (ok kuyruk, uç) | "oluk" | None, pw, ph)"""
    q, fr, rows, lh, pw, ph = yer_satir(deck, p, hl, ans, stem)
    return q, fr, _ok_yeri(fr, lh, words(deck)[q - 1][2], pw, ph) if fr else None, pw, ph

def full_mark(deck, p, hl, ans="", stem="", dpi=200):
    """yer() + slaytın fosforlu resmi: (jpg, sayfa, işaret, çerçeve, ok, pw, ph)"""
    q, fr, ar, pw, ph = yer(deck, p, hl, ans, stem)
    path, _, _ = slide_full(deck, q, dpi)
    return path, q, 1.0 if fr else 0.0, fr, ar, pw, ph

if __name__ == "__main__":
    import sys
    print(shot(sys.argv[1], int(sys.argv[2]), sys.argv[3]))
