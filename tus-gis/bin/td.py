# -*- coding: utf-8 -*-
"""Tusdata 'TÜM TUS SORULARI' düzeninde birleşik soru bankası çizicisi.
A4, iki sütun, Arial-uyumlu (Liberation Sans) yazı; kalın soru kökü, gri '(... sorusu)' etiketi,
seçenek ızgarası, madde imli açıklama, şık şık çözüm, slayt SS'i, 'Doğru cevap: X'."""
import os, re
from io import BytesIO
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
import tus
from tus import runs, tw, draw, wrap

W, H = 595.28, 841.89
MT, MB, MI, MO = 62, 46, 40, 52          # üst, alt, iç (cilt) ve dış kenar boşluğu
GAP = 22
INK = (0.07, 0.07, 0.07); GR = (0.42, 0.42, 0.42); TAG = (0.82, 0.82, 0.80)
BOXBG = (0.94, 0.93, 0.90); TABBG = (0.12, 0.12, 0.12); ACC = (0.70, 0.10, 0.14)
PAGEBG = (0.995, 0.993, 0.975)                       # kremsi sayfa arka planı
FS, LD = 9.3, 12.6                      # gövde yazı boyu / satır aralığı
NEG = r"(değildir|değil|yanlıştır|yanlış|olmaz|bulunmaz|görülmez|görülmesi beklenmez|beklenmez|kullanılmaz|katılmaz|almaz|" \
      r"yer almaz|oluşmaz|içermez|etkilemez|artmaz|azalmaz|en az|en olası|en fazla|en önemli|en sık|öncelikle|sadece|yalnız|" \
      r"hızlandırmaz|neden olmaz|sentezlenemez|geçmez|uymaz|ilişkili değildir|inhibe edilmez|gerçekleşmez|beslemez|uygun değildir)"


class Book:
    def __init__(self, title):
        self.buf = BytesIO(); self.c = canvas.Canvas(self.buf, pagesize=(W, H))
        self.c.setTitle(title); self.c.setAuthor("TUS çalışma kitabı")
        self.page = 0; self.part = ""; self.tab = ""; self.open = False; self.toc = []

    # ------------------------------------------------------------ sayfa
    def left(self): return self.page % 2 == 0           # çift sayfa = sol sayfa
    def x0(self): return MO if self.left() else MI
    def cw(self): return (W - MI - MO - GAP) / 2
    def x(self): return self.x0() + self.col * (self.cw() + GAP)

    def new_page(self, plain=False):
        if self.open: self.c.showPage()
        self.page += 1; self.open = True; self.col = 0; self.y = H - MT
        c = self.c
        c.setFillColorRGB(*PAGEBG); c.rect(0, 0, W, H, stroke=0, fill=1)
        if plain: return
        L = self.left(); x0 = self.x0(); x1 = W - (MI if L else MO)
        # başlık: sol sayfada "34 ◀ GİS KOMİTESİ", sağda "ANATOMİ ▶ 35"
        c.setFillColorRGB(*INK)
        if L:
            xx = draw(c, x0, H - 40, str(self.page), "LSB", 13) + 8
            xx = draw(c, xx, H - 40, "◀", "DJB", 9) + 4
            draw(c, xx, H - 40, "TÜM TUS SORULARI · GİS KOMİTESİ", "LSB", 11)
        else:
            t = self.part.upper().replace("İ", "İ")
            pn = str(self.page); wpn = tw(pn, "LSB", 13)
            xx = x1 - wpn; draw(c, xx, H - 40, pn, "LSB", 13)
            xx -= 8 + tw("▶", "DJB", 9); draw(c, xx, H - 40, "▶", "DJB", 9)
            xx -= 4 + tw(t, "LSB", 11); draw(c, xx, H - 40, t, "LSB", 11)
        c.setStrokeColorRGB(*ACC); c.setLineWidth(2.0); c.line(x0, H - 47, x1, H - 47)
        # kenar sekmesi (siyah, döndürülmüş konu adı)
        if self.tab:
            th = 128; ty = H - 150 - th; tw_ = 17
            tx = W - tw_ if not L else 0
            c.setFillColorRGB(*TABBG); c.rect(tx, ty, tw_, th, stroke=0, fill=1)
            c.saveState(); c.translate(tx + tw_ / 2 + 3.2, ty + th / 2); c.rotate(90)
            c.setFillColorRGB(1, 1, 1); lab = self.tab
            while tw(lab, "LSB", 8.2) > th - 10: lab = lab[:-2]
            draw(c, -tw(lab, "LSB", 8.2) / 2, 0, lab, "LSB", 8.2); c.restoreState()
        # sütun ayırıcı ince çizgi
        cx = self.x0() + self.cw() + GAP / 2
        c.setStrokeColorRGB(0.80, 0.78, 0.72); c.setLineWidth(0.4); c.line(cx, MB, cx, H - MT + 4)

    def need(self, h):
        if self.y - h < MB:
            if self.col == 0: self.col = 1; self.y = H - MT
            else: self.new_page()

    def save(self, path):
        if self.open: self.c.showPage()
        self.c.save(); open(path, "wb").write(self.buf.getvalue()); return path

    # ------------------------------------------------------------ yazı
    def para(self, segs, size=FS, ld=LD, indent=0, justify=True, lead=None, width=None):
        """segs=[(metin, font, renk, altçizgi)]"""
        toks = []
        for t, fn, col, ul in segs:
            for k, w in enumerate(t.split()):
                if toks and k == 0 and not t[:1].isspace() and re.match(r"^[.,;:?!)]", w):
                    pw, pf, pc, pu = toks[-1]; toks[-1] = (pw + w, pf, pc, pu)   # noktalama öncekine yapışsın
                else: toks.append((w, fn, col, ul))
        width = (width or self.cw()) - indent
        sp = pdfmetrics.stringWidth(" ", "LS", size)
        lines, cur, cwid = [], [], 0
        for w, fn, col, ul in toks:
            ww = tw(w, fn, size)
            if cur and cwid + sp + ww > width: lines.append(cur); cur, cwid = [], 0
            cur.append((w, fn, col, ul)); cwid += (sp if len(cur) > 1 else 0) + ww
        if cur: lines.append(cur)
        c = self.c
        for i, ln in enumerate(lines):
            self.need(ld); x = self.x()
            if i == 0 and lead:
                c.setFillColorRGB(*lead[2]); draw(c, x + lead[3], self.y - size, lead[0], lead[1], size)
            last = i == len(lines) - 1
            raw = sum(tw(w, fn, size) for w, fn, _, _ in ln)
            gap = sp if (last or len(ln) == 1 or not justify) else (width - raw) / (len(ln) - 1)
            gap = min(gap, sp * 3.2)
            cx = x + indent
            for k, (w, fn, col, ul) in enumerate(ln):
                c.setFillColorRGB(*col); nx = draw(c, cx, self.y - size, w, fn, size)
                if ul:
                    c.setStrokeColorRGB(*col); c.setLineWidth(0.7)
                    nxt = ln[k + 1][3] if k + 1 < len(ln) else False
                    c.line(cx, self.y - size - 1.6, nx + (gap if nxt else 0), self.y - size - 1.6)
                cx = nx + gap
            self.y -= ld


def rich(text, base="LS", bold="LSB", col=INK, ul_neg=False):
    out = []
    for i, part in enumerate(re.split(r"\*\*", text)):
        if not part: continue
        f = bold if i % 2 else base
        if ul_neg:
            for j, p2 in enumerate(re.split("(" + NEG.replace("(", "(?:", 1) + r"[?.,:;!]*)", part)):
                if p2: out.append((p2, f, col, j % 2 == 1))
        else: out.append((part, f, col, False))
    return out


def tag_box(b, text, x):
    """gri vurgulu etiket: (TUS 2014 Sonbahar · S41)"""
    c = b.c; w = tw(text, "LSB", 8.4) + 8
    c.setFillColorRGB(*TAG); c.roundRect(x, b.y - 12.4, w, 12.6, 1.5, stroke=0, fill=1)
    c.setFillColorRGB(*INK); draw(c, x + 4, b.y - 9.4, text, "LSB", 8.4)
    return w


def image_block(b, path, caption):
    if not os.path.exists(path): return
    im = Image.open(path); iw = b.cw(); ih = iw * im.height / im.width
    if ih > 250: ih = 250; iw = ih * im.width / im.height
    capl = wrap(caption, "LSBI", 8, b.cw())
    b.need(ih + 10 + 10 * len(capl)); x = b.x() + (b.cw() - iw) / 2; c = b.c
    c.drawImage(ImageReader(path), x, b.y - ih, iw, ih)
    c.setStrokeColorRGB(0.55, 0.55, 0.55); c.setLineWidth(0.5); c.rect(x, b.y - ih, iw, ih)
    b.y -= ih + 6
    for l in capl:
        c.setFillColorRGB(*INK); draw(c, b.x(), b.y - 8, l, "LSBI", 8); b.y -= 10
    b.y -= 2


def options(b, o):
    c = b.c; cw = b.cw(); ind = 18
    half = (cw - ind) / 2 - 4
    grid = all(tw(t, "LS", FS) + 16 <= half for t in o)
    lab = lambda i: "ABCDE"[i] + ")"
    if grid:
        for r in ((0, 1), (2, 3)):
            b.need(LD); x = b.x()
            for k, i in enumerate(r):
                xx = x + ind + k * (half + 8)
                c.setFillColorRGB(*INK); xe = draw(c, xx, b.y - FS, lab(i), "LSB", FS)
                draw(c, xe + 3, b.y - FS, o[i], "LS", FS)
            b.y -= LD
        b.need(LD); x = b.x(); wE = tw("E) " + o[4], "LS", FS)
        xx = x + ind + (cw - ind - wE) / 2
        xe = draw(c, xx, b.y - FS, "E)", "LSB", FS); draw(c, xe + 3, b.y - FS, o[4], "LS", FS); b.y -= LD
    else:
        for i, t in enumerate(o):
            ls = wrap(t, "LS", FS, cw - ind - 16)
            for j, l in enumerate(ls):
                b.need(LD); x = b.x(); c.setFillColorRGB(*INK)
                if j == 0: draw(c, x + ind, b.y - FS, lab(i), "LSB", FS)
                draw(c, x + ind + 16, b.y - FS, l, "LS", FS); b.y -= LD


def info_box(b, title, text):
    """Tusdata 'Bu soru ... ' tarzı gri gölgeli kutu"""
    c = b.c; cw = b.cw(); inner = cw - 16
    tl = wrap(title, "LSBI", 8.8, inner); bl = wrap(re.sub(r"\*\*", "", text), "LSB", 8.6, inner)
    h = len(tl) * 11 + len(bl) * 11.2 + 14
    b.need(h + 4); x = b.x()
    c.setFillColorRGB(*BOXBG); c.setStrokeColorRGB(0.55, 0.42, 0.28); c.setLineWidth(1.0)
    c.rect(x, b.y - h, cw, h, stroke=1, fill=1)
    yy = b.y - 6
    c.setFillColorRGB(*INK)
    for l in tl:
        xx = x + 8; draw(c, xx, yy - 8.8, l, "LSBI", 8.8)
        c.setLineWidth(0.6); c.line(xx, yy - 10.6, xx + tw(l, "LSBI", 8.8), yy - 10.6); yy -= 11
    yy -= 2
    for l in bl: draw(c, x + 8, yy - 8.6, l, "LSB", 8.6); yy -= 11.2
    b.y -= h + 6


def render_q(b, q):
    c = b.c; cw = b.cw(); ind = max(18, tw(f"{q['n']}.", "LSB", FS + 0.4) + 5)
    stem = q["q"]
    lines = [l for l in stem.split("\n") if l.strip()]
    # soru kökü: kalın, olumsuz/önemli ifadeler altı çizili
    b.need(LD * 4 + 30)
    first = True
    for part in lines:
        roman = re.match(r"^\s*(I{1,3}|IV|V|VI)\.\s", part)
        segs = rich(part.strip(), "LSB" if not roman else "LS", "LSB", INK, ul_neg=not roman)
        if first:
            b.need(LD); c.setFillColorRGB(*INK); draw(c, b.x(), b.y - FS, f"{q['n']}.", "LSB", FS + 0.4)
            first = False
        b.para(segs, FS + 0.2, LD + 0.4, indent=ind + (10 if roman else 0))
    b.y -= 3
    b.need(15); tag_box(b, q["tag"], b.x() + ind); b.y -= 17
    if q.get("figimg"): image_block(b, q["figimg"], q.get("figcap") or "Sorunun ÖSYM kitapçığındaki orijinal şekli")
    options(b, q["o"])
    b.y -= 5
    # açıklama — madde imli, kalın anahtar sözcükler
    b.para(rich(q["exp"]), FS, LD, indent=14, lead=("•", "LSB", INK, 4))
    b.y -= 2
    ai = "ABCDE".index(q["a"]) if q["a"] in "ABCDE" else -1
    for k in range(5):
        ok = k == ai
        oe_text = q["oe"][k] if q["oe"][k] else ""
        segs = [(f"{'ABCDE'[k]} seçeneği:", "LSB", INK, False)] + (rich(re.sub(r"^Doğru\.\s*", "", oe_text) if ok else oe_text) if oe_text else [])
        b.para(segs, FS - 0.5, LD - 1.0, indent=28, lead=("✓" if ok else "✗" if ai >= 0 else "–", "DJB", (0.05, 0.45, 0.15) if ok else (0.55, 0.1, 0.1) if ai >= 0 else (0.4, 0.4, 0.4), 16))
    if q.get("kod"):
        b.y -= 4; info_box(b, "Akılda kalsın:", q["kod"])
    sk = q.get("ss")
    if sk and sk.get("img"):
        b.y -= 2; image_block(b, sk["img"], f"“{sk['label']}” — s. {sk['p']} (kırmızı kutu)")
    elif q.get("schema"):
        b.y -= 2; image_block(b, tus.schema(q["schema"]), "Özet şema")
    b.need(LD + 2); c.setFillColorRGB(*ACC)
    ans_text = f"Doğru cevap: {q['a']}" if q["a"] in "ABCDE" else "Doğru cevap: belirtilmemiş"
    draw(c, b.x(), b.y - FS - 1, ans_text, "LSBI", FS + 0.8); b.y -= LD + 16


def topic_head(b, title, n):
    """Tusdata konu başlığı: ortalı, kalın, büyük harf, iki yanında çizgi"""
    if b.y < H - MT - 4 and b.y - 90 < MB:
        if b.col == 0: b.col = 1; b.y = H - MT
        else: b.new_page()
    c = b.c; x = b.x(); cw = b.cw()
    t = title.replace("i", "İ").upper() if False else tr_upper(title)
    ls = wrap(t, "LSB", 11, cw - 20)
    b.y -= 4
    c.setFillColorRGB(*ACC); c.rect(x, b.y - 3, cw, 3, stroke=0, fill=1); b.y -= 10
    for l in ls:
        c.setFillColorRGB(*INK)
        draw(c, x + (cw - tw(l, "LSB", 11)) / 2, b.y - 11, l, "LSB", 11); b.y -= 14
    sub = f"{n} soru"
    c.setFillColorRGB(*GR); draw(c, x + (cw - tw(sub, "LSI", 8)) / 2, b.y - 8, sub, "LSI", 8); b.y -= 12
    c.setFillColorRGB(*ACC); c.rect(x, b.y - 1, cw, 1, stroke=0, fill=1); b.y -= 14


def tr_upper(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def part_page(b, part, subtitle, n, topics):
    """ders ayıraç sayfası"""
    b.part = part; b.tab = part
    b.new_page(plain=True); c = b.c
    if not b.left():
        pass
    c.setFillColorRGB(0.70, 0.10, 0.14); c.rect(0, H * 0.52 + 150, W, 4, stroke=0, fill=1)
    c.setFillColorRGB(*TABBG); c.rect(0, H * 0.52, W, 150, stroke=0, fill=1)
    c.setFillColorRGB(0.70, 0.10, 0.14); c.rect(0, H * 0.52 - 4, W, 4, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1)
    t = tr_upper(part); draw(c, (W - tw(t, "LSB", 40)) / 2, H * 0.52 + 82, t, "LSB", 40)
    draw(c, (W - tw(subtitle, "LS", 13)) / 2, H * 0.52 + 50, subtitle, "LS", 13)
    s2 = f"{n} soru · şık şık çözümlü · komite slaytı SS'li"
    draw(c, (W - tw(s2, "LSI", 11)) / 2, H * 0.52 + 26, s2, "LSI", 11)
    y = H * 0.52 - 40; c.setFillColorRGB(*INK)
    draw(c, 90, y, "KONULAR", "LSB", 12); y -= 8
    c.setLineWidth(1.2); c.line(90, y, W - 90, y); y -= 20
    for i, (tt, k) in enumerate(topics, 1):
        draw(c, 90, y, f"{i}. {tt}", "LS", 11); s = f"{k} soru"; draw(c, W - 90 - tw(s, "LS", 11), y, s, "LS", 11); y -= 18
    c.setFillColorRGB(*GR); s = str(b.page); draw(c, (W - tw(s, "LS", 9)) / 2, 26, s, "LS", 9)
    b.toc.append((part, b.page))
    b.new_page()


def answer_key(b, part, qs):
    b.tab = part + " · Cevaplar"
    if b.y < H - MT - 4: b.new_page()
    c = b.c; t = tr_upper(part) + " — CEVAP ANAHTARI"
    if b.col == 1: b.new_page()
    x0 = b.x0(); full = W - MI - MO
    c.setFillColorRGB(*INK); draw(c, x0, b.y - 14, t, "LSB", 14); b.y -= 26
    per = 10; cwid = full / per; row = 17
    for i, q in enumerate(qs):
        if i % per == 0:
            if b.y - row < MB: b.new_page(); b.y -= 6
            b.y -= row
        x = x0 + (i % per) * cwid
        c.setFillColorRGB(*BOXBG if (i // per) % 2 else (1, 1, 1)); c.rect(x, b.y - 4, cwid - 2, row - 1, stroke=0, fill=1)
        c.setFillColorRGB(*INK); xx = draw(c, x + 3, b.y + 1, f"{q['n']}.", "LSB", 9.4)
        draw(c, xx + 3, b.y + 1, q["a"], "LS", 9.4)
    b.y -= 30
    b.col = 1  # sonraki içerik yeni sayfadan başlasın
    b.y = MB
