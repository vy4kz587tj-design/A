# -*- coding: utf-8 -*-
"""TUS çıkmış soru çözüm paketi — Meditus tarzı 2 sütun (468x667), SS'li (kitap sayfasından kırpılmış, kırmızı kutu + ok).
Kaynağı bulunamayan soruya özet şema çizilir. Kullanım: python3 tus.py <ders_kodu>   (sol_<kod>.json okunur)
Kullanıcının build3.py düzeni temel alındı (aynı ölçüler/renkler); kitap SS'i için kaynak etiketi eklendi."""
import os, re, sys, json, math, hashlib, subprocess, unicodedata, collections
import pdfplumber
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from fontTools.ttLib import TTFont as FT

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS, IMG, OUT, IDX = (os.path.join(ROOT, d) for d in ("books", "img", "out", "idx"))
for d in (IMG, OUT, IDX): os.makedirs(d, exist_ok=True)

LD = "/usr/share/fonts/truetype/liberation/"; DJ = "/usr/share/fonts/truetype/dejavu/"
FONTS = {"LS": LD + "LiberationSans-Regular.ttf", "LSB": LD + "LiberationSans-Bold.ttf",
         "LSI": LD + "LiberationSans-Italic.ttf", "LSBI": LD + "LiberationSans-BoldItalic.ttf",
         "DJ": DJ + "DejaVuSans.ttf", "DJB": DJ + "DejaVuSans-Bold.ttf"}
EKSIK = collections.Counter()      # yazı tipinde olmayan, sayfada boş kutu çıkan harfler (kitap.py üretimin sonunda yazar)
_bol = TTFont.splitString
def _bol_say(self, text, doc, encoding="utf-8"):
    g = self.face.charToGlyph; EKSIK.update((self.fontName, c) for c in (text if isinstance(text, str) else text.decode(encoding)) if ord(c) > 32 and ord(c) not in g)
    return _bol(self, text, doc, encoding)
TTFont.splitString = _bol_say
for n, p in FONTS.items(): pdfmetrics.registerFont(TTFont(n, p))
CMAP = {n: set(FT(p).getBestCmap()) for n, p in FONTS.items() if n.startswith("LS")}
FALL = {"LS": "DJ", "LSI": "DJ", "LSB": "DJB", "LSBI": "DJB"}

QRED = (0.75, 0.11, 0.11); GRAY = (0.38, 0.38, 0.38); INK = (0.08, 0.08, 0.08)
GREEN = (0.10, 0.52, 0.22); KBG = (1.0, 0.97, 0.76)
W, H, M, GAP = 468, 667, 30, 16
CW = (W - 2 * M - GAP) / 2

# ------------------------------------------------------------------ glif yedekli yazı
def runs(text, font):
    """metni, birincil fontta olmayan karakterler DejaVu'ya düşecek şekilde parçala"""
    cm = CMAP.get(font)
    if cm is None: return [(text, font)]
    out = []
    for ch in text:
        f = font if (ord(ch) in cm or ch == " ") else FALL[font]
        if out and out[-1][1] == f: out[-1] = (out[-1][0] + ch, f)
        else: out.append((ch, f))
    return out

def tw(text, font, size): return sum(pdfmetrics.stringWidth(t, f, size) for t, f in runs(text, font))

def draw(c, x, y, text, font, size):
    for t, f in runs(text, font):
        c.setFont(f, size); c.drawString(x, y, t); x += pdfmetrics.stringWidth(t, f, size)
    return x

def wrap(t, font, size, width):
    out, cur = [], ""
    for wd in t.split():
        s = (cur + " " + wd).strip()
        if tw(s, font, size) <= width or not cur: cur = s
        else: out.append(cur); cur = wd
    if cur: out.append(cur)
    return out

def rich(text, base="LS", bold="LSB", color=INK):
    """'**kalın**' işaretli metni (söz, font, renk) parçalarına böl"""
    segs = []
    for i, part in enumerate(re.split(r"\*\*", text)):
        if part: segs.append((part, bold if i % 2 else base, color))
    return segs

# ------------------------------------------------------------------ sayfa akışı
class Flow:
    def __init__(self, c, head, topic):
        self.c, self.head, self.topic = c, head, topic; self.page = 0; self.new_page()
    def new_page(self):
        if self.page: self.footer(); self.c.showPage()
        self.page += 1; self.col = 0; self.y = H - 52
        c = self.c; c.setPageSize((W, H))
        pre = self.head + " - "
        c.setFillColorRGB(0.1, 0.1, 0.1); x = draw(c, M, H - 34, pre, "LSB", 9)
        tp = self.topic.replace("i", "İ").replace("ı", "I").upper()
        while tw(tp, "LSB", 9) > W - M - x: tp = tp[:-2]
        c.setFillColorRGB(*QRED); draw(c, x, H - 34, tp, "LSB", 9)
        c.setStrokeColorRGB(0.1, 0.1, 0.1); c.setLineWidth(0.9); c.line(M, H - 41, W - M, H - 41)
    def footer(self):
        c = self.c; c.setStrokeColorRGB(0.3, 0.3, 0.3); c.setLineWidth(0.5)
        c.line(M, 24, W / 2 - 14, 24); c.line(W / 2 + 14, 24, W - M, 24)
        c.setFillColorRGB(0, 0, 0); c.setFont("LSB", 9); c.drawCentredString(W / 2, 21, str(self.page))
    def x(self): return M + self.col * (CW + GAP)
    def need(self, h):
        if self.y - h < 40:
            if self.col == 0: self.col = 1; self.y = H - 52
            else: self.new_page()
    def finish(self): self.footer(); self.c.showPage()

def para(f, segs, size=8.0, ld=10.5, indent=0, justify=True, lead=None):
    """iki yana yaslı zengin paragraf. segs=[(metin, font, renk)]; lead=(sembol, font, renk) asılı girinti başı"""
    toks = [(w, fn, col) for t, fn, col in segs for w in t.split()]
    width = CW - indent
    lines, cur, cwid = [], [], 0
    sp = pdfmetrics.stringWidth(" ", "LS", size)
    for w, fn, col in toks:
        ww = tw(w, fn, size)
        if cur and cwid + sp + ww > width: lines.append((cur, cwid)); cur, cwid = [], 0
        cur.append((w, fn, col)); cwid += (sp if cur[:-1] else 0) + ww
    if cur: lines.append((cur, cwid))
    c = f.c
    for i, (ln, lw) in enumerate(lines):
        f.need(ld); x = f.x()
        if i == 0 and lead:
            c.setFillColorRGB(*lead[2]); draw(c, x + 1, f.y - 8, lead[0], lead[1], size)
        last = i == len(lines) - 1
        raw = sum(tw(w, fn, size) for w, fn, _ in ln)
        gap = sp if (last or len(ln) == 1 or not justify) else (width - raw) / (len(ln) - 1)
        cx = x + indent
        for w, fn, col in ln:
            c.setFillColorRGB(*col); cx = draw(c, cx, f.y - 8, w, fn, size) + gap
        f.y -= ld

# ------------------------------------------------------------------ kitap indeksi + arama
def fold(t):
    t = unicodedata.normalize("NFKD", (t or "").replace("İ", "i").replace("I", "ı").lower())
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    return t.replace("ı", "i")

def index_book(pdf):
    key = os.path.join(IDX, os.path.basename(pdf) + ".json")
    if os.path.exists(key): return json.load(open(key))
    txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
    pages = txt.split("\f")
    if pages and not pages[-1].strip(): pages = pages[:-1]
    json.dump(pages, open(key, "w"), ensure_ascii=False)
    return pages

def search(terms, books, top=6, show=2):
    """terms: [(ifade, ağırlık)] — ifade tam (katlanmış) alt dize olarak aranır. books: [(dosya, etiket)]"""
    res = []
    T = [(fold(t), w) for t, w in terms]
    for b, lab in books:
        pages = index_book(os.path.join(BOOKS, b))
        for i, pg in enumerate(pages, 1):
            fp = fold(pg); s = sum(w for t, w in T if t in fp)
            if s > 0: res.append((s, b, lab, i, pg))
    res.sort(key=lambda r: -r[0])
    out = []
    for s, b, lab, i, pg in res[:top]:
        lines = [l.strip() for l in pg.splitlines() if l.strip()]
        hit = [l for l in lines if any(t in fold(l) for t, w in T if w >= 2)][:show] or [l for l in lines if any(t in fold(l) for t, _ in T)][:show]
        out.append((s, b, i, [h[:150] for h in hit]))
    return out

# ------------------------------------------------------------------ SS: sayfadan kırp, kırmızı kutu + ok
def _match(words, find):
    """find ifadesinin sayfadaki en iyi ardışık kelime penceresi → (puan, [kelimeler])"""
    ft = [fold(re.sub(r"[^\w]", "", x)) for x in find.split()]
    ft = [t for t in ft if t]
    if not ft: return 0, []
    wn = [fold(re.sub(r"[^\w]", "", w["text"])) for w in words]
    def eq(a, b):
        if not a or not b: return False
        if a == b: return True
        return len(a) >= 6 and len(b) >= 6 and a[:5] == b[:5]   # kısa kelimede birebir (tendo ≠ tendonu)
    best = (0, [])
    L = len(ft)
    for i in range(len(words)):
        if not eq(wn[i], ft[0]) and not any(eq(wn[i], t) for t in ft): continue
        hit, j, k, used = 0, i, 0, []
        while j < len(words) and j < i + L + 3 and k < L:
            if eq(wn[j], ft[k]): hit += 1; used.append(j); k += 1; j += 1
            elif k + 1 < L and eq(wn[j], ft[k + 1]): hit += 1; used.append(j); k += 2; j += 1
            else: j += 1
        if hit > best[0] and used: best = (hit, [words[x] for x in range(used[0], used[-1] + 1)])
        if hit == L: break
    return best[0] / L, best[1]

def ss(book, p, find, dpi=300):
    """find: 'ifade' ya da 'ifade1 || ifade2' (her biri ayrı kırmızı kutu; ok ilkine)"""
    key = hashlib.md5(f"{book}|{p}|{find}|{dpi}|v5".encode()).hexdigest()[:14]
    out = os.path.join(IMG, key + ".jpg")
    if os.path.exists(out): return out, 1.0
    src = os.path.join(BOOKS, book)
    with pdfplumber.open(src) as pdf:
        page = pdf.pages[p - 1]; PW, PH = page.width, page.height
        words = [w for w in page.extract_words() if w["text"].strip()]
    parts = [x.strip() for x in (find or "").split("||") if x.strip()]
    hits = [_match(words, fp) for fp in parts]
    score = min([h[0] for h in hits]) if hits else 0
    base = os.path.join(IMG, key + "_raw")
    subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(p), "-l", str(p), "-png", "-singlefile", src, base], check=True)
    im = Image.open(base + ".png").convert("RGB"); s = im.width / PW; IW, IH = im.size
    if hits and all(h[1] for h in hits) and score >= 0.6:
        boxes = [(min(w["x0"] for w in ws) * s, min(w["top"] for w in ws) * s,
                  max(w["x1"] for w in ws) * s, max(w["bottom"] for w in ws) * s) for _, ws in hits]
        x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes); x1 = max(b[2] for b in boxes); y1 = max(b[3] for b in boxes)
        row = [w for w in words if w["bottom"] * s > y0 - 2 and w["top"] * s < y1 + 2]
        lx0 = min([x0] + [w["x0"] * s for w in row]); lx1 = max([x1] + [w["x1"] * s for w in row])
        u0 = s / 2.08
        cw = min(IW, max(lx1 - lx0 + 60 * u0, IW * 0.55)); ch = min(IH, max(y1 - y0 + 170 * u0, cw * 0.52))
        cx, cy = (lx0 + lx1) / 2, (y0 + y1) / 2 - 10 * u0
        Lc = min(max(0, cx - cw / 2), IW - cw); Tc = min(max(0, cy - ch / 2), IH - ch)
        d = ImageDraw.Draw(im); red = (205, 25, 25)
        u = s / 2.08                       # 150 dpi referans birimi; dpi ile orantılı kalınlık
        pad = int(6 * u); bw = max(3, int(4 * u)); rad = int(6 * u)
        for bx in boxes[1:]:
            d.rounded_rectangle([bx[0] - pad, bx[1] - pad, bx[2] + pad, bx[3] + pad], radius=rad, outline=red, width=bw)
        x0, y0, x1, y1 = boxes[0]
        d.rounded_rectangle([x0 - pad, y0 - pad, x1 + pad, y1 + pad], radius=rad, outline=red, width=bw)
        aw = max(4, int(5 * u)); ah = int(18 * u)
        tipx, tipy = x0 + min(40 * u, (x1 - x0) / 3), y0 - pad - 3 * u
        if tipy - Tc > 55 * u: sx, sy = tipx - 30 * u, max(Tc + 8 * u, tipy - 70 * u)
        else:
            tipx, tipy = x0 - pad - 3 * u, (y0 + y1) / 2; sx, sy = max(Lc + 8 * u, tipx - 80 * u), tipy
            if tipx - Lc < 40 * u: tipx, tipy = (x0 + x1) / 2, y1 + pad + 3 * u; sx, sy = tipx, min(Tc + ch - 8 * u, tipy + 70 * u)
        d.line([sx, sy, tipx, tipy], fill=red, width=aw)
        a = math.atan2(tipy - sy, tipx - sx)
        for da in (0.5, -0.5):
            d.line([tipx, tipy, tipx - ah * math.cos(a + da), tipy - ah * math.sin(a + da)], fill=red, width=aw)
        im = im.crop((int(Lc), int(Tc), int(Lc + cw), int(Tc + ch)))
    else:
        os.remove(base + ".png"); return None, score
    cap = 1500
    if im.width > cap: im = im.resize((cap, int(im.height * cap / im.width)), Image.LANCZOS)
    im.save(out, "JPEG", quality=92, optimize=True); os.remove(base + ".png")
    return out, score

# ------------------------------------------------------------------ özet şema (kaynak SS'i yoksa)
def _pf(size, bold=False): return ImageFont.truetype(FONTS["DJB" if bold else "DJ"], size)

def _pwrap(d, text, font, width):
    out, cur = [], ""
    for wd in str(text).split():
        s = (cur + " " + wd).strip()
        if d.textlength(s, font=font) <= width or not cur: cur = s
        else: out.append(cur); cur = wd
    out.append(cur); return out

def schema(sc):
    """sc = {'title': str, 'head': [..], 'rows': [[..], ..], 'note': str?}  → JPEG yolu"""
    key = hashlib.md5(json.dumps(sc, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:14]
    out = os.path.join(IMG, "sch_" + key + ".jpg")
    if os.path.exists(out): return out
    Wd = 1000; pad = 18; f = _pf(25); fb = _pf(25, True); ft = _pf(27, True); fn = _pf(22)
    tmp = Image.new("RGB", (Wd, 10)); d = ImageDraw.Draw(tmp)
    cols = len(sc["head"]); widths = sc.get("widths") or [1 / cols] * cols
    colw = [(Wd - 2 * pad) * w for w in widths]
    def rowh(cells, font):
        return max(len(_pwrap(d, c, font, cw_ - 24)) for c, cw_ in zip(cells, colw)) * 33 + 18
    title_lines = _pwrap(d, "ÖZET ŞEMA · " + sc["title"], ft, Wd - 2 * pad - 20)
    hh = len(title_lines) * 36 + 22
    rows_h = [rowh(sc["head"], fb)] + [rowh(r, f) for r in sc["rows"]]
    note_lines = _pwrap(d, sc["note"], fn, Wd - 2 * pad - 10) if sc.get("note") else []
    Ht = hh + sum(rows_h) + (len(note_lines) * 30 + 20 if note_lines else 0) + pad * 2
    im = Image.new("RGB", (Wd, Ht), "white"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, Wd, hh], fill=(190, 28, 28))
    for i, l in enumerate(title_lines): d.text((pad + 6, 12 + i * 36), l, font=ft, fill="white")
    y = hh + pad
    for ri, (cells, rh) in enumerate(zip([sc["head"]] + sc["rows"], rows_h)):
        bg = (250, 225, 225) if ri == 0 else ((255, 251, 220) if ri % 2 else (255, 255, 255))
        d.rectangle([pad, y, Wd - pad, y + rh], fill=bg, outline=(170, 170, 170), width=2)
        x = pad
        for ci, (cell, cwid) in enumerate(zip(cells, colw)):
            font = fb if (ri == 0 or ci == 0) else f
            for li, l in enumerate(_pwrap(d, cell, font, cwid - 24)):
                d.text((x + 12, y + 9 + li * 33), l, font=font, fill=(25, 25, 25))
            if ci: d.line([x, y, x, y + rh], fill=(170, 170, 170), width=2)
            x += cwid
        y += rh
    if note_lines:
        y += 12
        for i, l in enumerate(note_lines): d.text((pad + 4, y + i * 30), l, font=fn, fill=(120, 20, 20))
    im.save(out, "JPEG", quality=85, optimize=True)
    return out

# ------------------------------------------------------------------ soru çizimi
def image_block(f, path, caption):
    im = Image.open(path); iw = CW; ih = iw * im.height / im.width
    if ih > 205: ih = 205; iw = ih * im.width / im.height
    capl = wrap(caption, "LSI", 6.3, CW)
    f.need(ih + 10 + 8 * len(capl)); x = f.x(); c = f.c
    c.drawImage(ImageReader(path), x, f.y - ih, iw, ih)
    c.setStrokeColorRGB(0.65, 0.65, 0.65); c.setLineWidth(0.4); c.rect(x, f.y - ih, iw, ih)
    f.y -= ih + 9
    c.setFillColorRGB(*GRAY)
    for l in capl: draw(c, x, f.y - 1, l, "LSI", 6.3); f.y -= 8

def render_q(f, q, tag):
    c = f.c; fs = 8.4; ld = 11.0
    ql = [l for part in q["q"].split("\n") for l in wrap(part, "LSB", fs, CW - 18)]
    half = (CW - 18) / 2 - 16
    grid = all(tw(o, "LS", fs) <= half for o in q["o"])
    rows = [(0, 1), (2, 3)]
    if grid: oh = sum(max(len(wrap(q["o"][i], "LS", fs, half)) for i in r) for r in rows) * ld + ld
    else: oh = sum(len(wrap(o, "LS", fs, CW - 34)) for o in q["o"]) * ld
    f.need(len(ql) * (ld + 1) + min(oh, 3 * ld) + 8)
    x = f.x(); c.setFillColorRGB(*QRED); draw(c, x, f.y - 9, f"{q['n']}.", "LSB", fs)
    for l in ql:
        f.need(ld + 1); x = f.x(); c.setFillColorRGB(*QRED); draw(c, x + 18, f.y - 9, l, "LSB", fs); f.y -= ld + 1
    f.y -= 3
    if q.get("figimg"):
        image_block(f, q["figimg"], "Sorunun orijinal şekli (ÖSYM kitapçığından)")
    if grid:
        for r in rows:
            h = max(len(wrap(q["o"][i], "LS", fs, half)) for i in r) * ld
            f.need(h); x = f.x()
            for k, i in enumerate(r):
                xx = x + 18 + k * (half + 24)
                c.setFillColorRGB(*QRED); draw(c, xx, f.y - 9, "ABCDE"[i] + ")", "LSB", fs)
                for j, l in enumerate(wrap(q["o"][i], "LS", fs, half)): draw(c, xx + 16, f.y - 9 - j * ld, l, "LS", fs)
            f.y -= h + 2
        el = wrap(q["o"][4], "LS", fs, half); f.need(len(el) * ld); x = f.x()
        xx = x + 18 + (CW - 18) / 2 - (tw(el[0], "LS", fs) + 16) / 2
        c.setFillColorRGB(*QRED); draw(c, xx, f.y - 9, "E)", "LSB", fs)
        for j, l in enumerate(el): draw(c, xx + 16, f.y - 9 - j * ld, l, "LS", fs)
        f.y -= len(el) * ld + 2
    else:
        for i, o in enumerate(q["o"]):
            ol = wrap(o, "LS", fs, CW - 34)
            for j, l in enumerate(ol):
                f.need(ld); x = f.x(); c.setFillColorRGB(*QRED)
                if j == 0: draw(c, x + 18, f.y - 9, "ABCDE"[i] + ")", "LSB", fs)
                draw(c, x + 34, f.y - 9, l, "LS", fs); f.y -= ld
            f.y -= 1
    f.y -= 6
    f.need(ld * 3); x = f.x()
    c.setFillColorRGB(0.05, 0.05, 0.05); xe = draw(c, x, f.y - 9, f"Doğru cevap: {q['a']}", "LSBI", fs + 0.4)
    c.setFillColorRGB(*GRAY)
    if xe + 6 + tw(tag, "LSI", 6.4) <= x + CW: draw(c, xe + 6, f.y - 8.6, tag, "LSI", 6.4); f.y -= ld + 4
    else: f.y -= ld; draw(c, x, f.y - 8, tag, "LSI", 6.4); f.y -= 10
    para(f, rich(q["exp"]), 8.0, 10.6)
    f.y -= 4
    ai = "ABCDE".index(q["a"])
    for k in range(5):
        ok = k == ai
        segs = [(f"{'ABCDE'[k]}) {q['o'][k]}:", "LSB", GREEN if ok else (0.62, 0.12, 0.12))] + rich(q["oe"][k], "LS", "LSB")
        para(f, segs, 7.5, 9.6, indent=9, lead=("✓" if ok else "✗", "DJB", GREEN if ok else (0.75, 0.12, 0.12)))
        f.y -= 1.5
    if q.get("kod"):
        f.y -= 3
        lines = wrap("◆ KODLA: " + re.sub(r"\*\*", "", q["kod"]), "LS", 7.5, CW - 14)
        hbox = len(lines) * 9.6 + 8
        f.need(hbox + 2); x = f.x()
        c.setFillColorRGB(*KBG); c.setStrokeColorRGB(0.85, 0.72, 0.2); c.setLineWidth(0.6)
        c.roundRect(x, f.y - hbox, CW, hbox, 4, stroke=1, fill=1)
        yy = f.y - 4
        for i, l in enumerate(lines):
            c.setFillColorRGB(0.45, 0.30, 0.0) if i == 0 else c.setFillColorRGB(*INK)
            if i == 0:
                xx = draw(c, x + 7, yy - 8, "◆ KODLA:", "LSB", 7.5); c.setFillColorRGB(*INK)
                draw(c, xx + 3, yy - 8, l[len("◆ KODLA:"):].strip(), "LS", 7.5)
            else: draw(c, x + 7, yy - 8, l, "LS", 7.5)
            yy -= 9.6
        f.y -= hbox + 4
    f.y -= 5
    sk = q.get("ss")
    if sk and sk.get("img"):
        image_block(f, sk["img"], f"Kaynak: {sk['label']}, PDF sayfa {sk['p']} — cevabın geçtiği yer kırmızı okla gösterildi")
    elif q.get("schema"):
        image_block(f, schema(q["schema"]), "Özet şema — bu sorunun cevabı kaynak kitaplarda tek bir sayfada geçmediği için tablo hâlinde özetlendi")
    f.y -= 16

def answer_key(c, head, topic, qs, note=None):
    f = Flow(c, head, topic + " – CEVAP ANAHTARI")
    c.setFillColorRGB(*QRED); draw(c, M, f.y - 14, "CEVAP ANAHTARI", "LSB", 14); f.y -= 34
    colw = (W - 2 * M) / 5
    for i, q in enumerate(qs):
        if i % 5 == 0 and i: f.y -= 18
        x = M + (i % 5) * colw
        c.setFillColorRGB(*INK); xx = draw(c, x, f.y, f"S{q['n']}.", "LSB", 10)
        c.setFillColorRGB(*GREEN); draw(c, xx + 4, f.y, q["a"], "LSB", 10)
    f.y -= 30
    c.setFillColorRGB(*GRAY)
    for l in wrap(note or ("Numaralar TUS 2026 Temel Bilimler sınavındaki soru numaralarıdır. Her sorunun altında şık şık çözüm, "
                  "cevabın geçtiği kaynak kitap sayfasının SS'i (kırmızı kutu + ok) ya da özet şema vardır."), "LSI", 7.5, W - 2 * M):
        draw(c, M, f.y, l, "LSI", 7.5); f.y -= 10
    f.finish()

def section_banner(f, title):
    # banner bir sütunun başında dursun (sütun ortasında kalmasın)
    if not (f.y > H - 60):
        if f.col == 0: f.col = 1; f.y = H - 52
        else: f.new_page()
    c = f.c; x = f.x(); bh = 15
    c.setFillColorRGB(*QRED); c.roundRect(x, f.y - bh, CW, bh, 3, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1); draw(c, x + 7, f.y - bh + 4.3, title.upper(), "LSB", 8.6)
    f.y -= bh + 9

def build_multi(head, topic, sections, outname):
    from io import BytesIO
    buf = BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H)); c.setTitle(outname[:-4]); c.setAuthor("TUS çalışma notu")
    f = Flow(c, head, topic); allq = []
    for title, qs in sections:
        section_banner(f, title)
        for q in qs:
            tag = f"(Çıkmış soru – TUS 2026 Temel, S{q['n']})"
            if q.get("komite"): tag += f"   ◆ {q['komite']}"
            render_q(f, q, tag); allq.append(q)
    f.finish()
    answer_key(c, head, topic, allq)
    c.save(); path = os.path.join(OUT, outname); open(path, "wb").write(buf.getvalue()); return path

def build(code, head, topic, qs, outname):
    from io import BytesIO
    buf = BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H))
    c.setTitle(outname[:-4]); c.setAuthor("TUS çalışma notu")
    f = Flow(c, head, topic)
    for q in qs: render_q(f, q, f"(Çıkmış soru – TUS 2026 Temel, S{q['n']})")
    f.finish()
    answer_key(c, head, topic, qs)
    c.save()
    path = os.path.join(OUT, outname)
    open(path, "wb").write(buf.getvalue())
    return path

if __name__ == "__main__":
    code = sys.argv[1]
    S = json.load(open(os.path.join(ROOT, f"sol_{code}.json")))
    for q in S["qs"]:
        sk = q.get("ss")
        if sk:
            img, sc = ss(sk["book"], sk["p"], sk["find"])
            if img: sk["img"] = img
            else: print(f"  S{q['n']}: SS bulunamadı (eşleşme {sc:.2f}) → şema", flush=True)
    p = build(code, S["head"], S["topic"], S["qs"], S["out"])
    print(p, f"{os.path.getsize(p)/1e6:.2f} MB")

def build_bank(head, topic, sections, outname):
    from io import BytesIO
    buf = BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H)); c.setTitle(outname[:-4]); c.setAuthor("TUS çalışma notu")
    f = Flow(c, head, topic); allq = []
    for title, qs in sections:
        section_banner(f, f"{title} ({len(qs)} soru)")
        for q in qs:
            render_q(f, q, q["tag"]); allq.append(q)
    f.finish()
    answer_key(c, head, topic, allq, note="Sorular 2006-2026 arası TUS Temel Bilimler sınavlarından (ÖSYM) komite konularına göre seçildi; "
               "her sorunun yanında sınav yılı ve orijinal soru numarası yazılıdır. Çözümler şık şık; SS önce komite slaytından, yoksa TUS kitabından alınmıştır.")
    c.save(); path = os.path.join(OUT, outname); open(path, "wb").write(buf.getvalue()); return path
