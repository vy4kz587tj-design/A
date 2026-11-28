# -*- coding: utf-8 -*-
# Meditus tarzı kitap düzeni: kırmızı kurdele başlık, üst bilgi çizgisi, alt sayfa numarası.
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics

RED = (220/255.0, 4/255.0, 20/255.0)     # TUSDATA soru kitabından ölçülen kırmızı
RED_DARK = (176/255.0, 0/255.0, 11/255.0)
HILITE = (255/255.0, 240/255.0, 154/255.0)   # doğru şık vurgu sarısı
CHECK = (0.0, 0.60, 0.25)                    # yeşil onay işareti
RED_SOFT = (0.985, 0.90, 0.905)

# --- kitaptan ölçülen sayfa geometrisi ---
PAGE = (468.0, 666.96)
MARGIN_L = 45.0
MARGIN_T = 31.4
MARGIN_B = 34.0
COLW = 178.0
COLGAP = 18.0
LEAD = 1.21           # 8 punto gövdede 9.7 pt satır aralığı
S_Q = 8.0             # soru metni (kırmızı kalın)
S_OPT = 8.0           # şıklar (kırmızı)
S_ANS = 8.0           # "Doğru cevap" (kalın italik)
S_EXP = 8.0           # açıklama
S_DIS = 7.6           # çeldirici satırları
S_HEAD = 7.0          # kırmızı ara başlık
S_TAG = 6.0           # [Komite] etiketi
S_BAND = 7.0          # görsel altı bant yazısı
BLK = (0.07, 0.07, 0.07)
GRY = (0.45, 0.45, 0.45)
UNDERLINE_WORDS = {
    "yanlistir", "yanlis", "degildir", "dogrudur", "dogru", "hangisidir", "hangileridir",
    "yanlistir?", "degildir?", "bulunmaz", "yoktur", "olmaz",
}


def _norm_word(w):
    w = w.strip().lower()
    tr = {'ı': 'i', 'İ': 'i', 'ş': 's', 'ğ': 'g', 'ü': 'u', 'ö': 'o', 'ç': 'c', 'â': 'a'}
    w = "".join(tr.get(ch, ch) for ch in w)
    return "".join(ch for ch in w if ch.isalnum())


def should_underline(word):
    return _norm_word(word) in UNDERLINE_WORDS


def ribbon(c, W, H, lines, y_top=None, h=None):
    """Bölüm başlığı: kitaptaki gibi yuvarlak köşeli kırmızı bant, beyaz büyük harf."""
    bw = W - 2 * MARGIN_L
    bh = h or (26.0 if len(lines) == 1 else 40.0)
    y = (y_top if y_top is not None else H - 90) - bh
    x = MARGIN_L
    c.setFillColorRGB(*RED)
    c.roundRect(x, y, bw, bh, 5.0, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1)
    n = len(lines)
    size = 13.5 if n > 1 else 15.0
    ty = y + bh / 2 + ((n - 1) * (size + 3) / 2) - size * 0.35
    for ln in lines:
        c.setFont("DJB", size); c.drawCentredString(W / 2, ty, ln)
        ty -= size + 3
    c.setFillColorRGB(0, 0, 0)
    return y


def _old_ribbon(c, W, H, lines, y_top=None, h=None):
    bw = W - 30 * mm
    bh = h or (13.5 * mm if len(lines) == 1 else 20 * mm)
    y = (y_top if y_top is not None else H - 32 * mm) - bh
    x = 15 * mm
    # kurdele uçları
    c.setFillColorRGB(*RED_SOFT)
    c.rect(x, y, 9 * mm, bh, stroke=0, fill=1)
    c.rect(x + bw - 9 * mm, y, 9 * mm, bh, stroke=0, fill=1)
    c.setStrokeColorRGB(*RED); c.setLineWidth(0.9)
    c.rect(x, y, bw, bh, stroke=1, fill=0)
    c.setFillColorRGB(*RED)
    c.roundRect(x + 5 * mm, y + 1.2 * mm, bw - 10 * mm, bh - 2.4 * mm, 2.2 * mm, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1)
    n = len(lines)
    size = 15 if n > 1 else 17
    ty = y + bh / 2 + (size * 0.35 if n == 1 else (n - 1) * (size + 2) / 2 - size * 0.15)
    for ln in lines:
        c.setFont("DJB", size); c.drawCentredString(W / 2, ty - size * 0.35, ln)
        ty -= size + 2
    c.setFillColorRGB(0, 0, 0)
    return y


def running_head(c, W, H, book, chapter):
    """Üst bilgi: siyah kalın kitap adı + kırmızı kalın bölüm adı, altında kırmızı çizgi."""
    y = H - MARGIN_T
    c.setFont("DJB", 8.2)
    t1 = book + " – "
    w1 = pdfmetrics.stringWidth(t1, "DJB", 8.2)
    w2 = pdfmetrics.stringWidth(chapter, "DJB", 8.2)
    x = 15 * mm
    if w1 + w2 > W - 30 * mm:   # sığmazsa bölüm adını kısalt
        while w2 > W - 30 * mm - w1 and len(chapter) > 8:
            chapter = chapter[:-2]
            w2 = pdfmetrics.stringWidth(chapter + "…", "DJB", 8.2)
        chapter = chapter + "…"
    xr = W - MARGIN_L - w1 - w2
    c.setFillColorRGB(*BLK); c.drawString(xr, y, t1)
    c.setFillColorRGB(*RED); c.drawString(xr + w1, y, chapter)
    c.setStrokeColorRGB(*RED); c.setLineWidth(0.8)
    c.line(MARGIN_L, y - 4.0, W - MARGIN_L, y - 4.0)
    c.setFillColorRGB(0, 0, 0)


def page_foot(c, W, n):
    """Alt bilgi: ortada sayfa numarası, iki yanında ince çizgi."""
    y = 20.0
    s = str(n)
    c.setFont("DJB", 8.6); tw = pdfmetrics.stringWidth(s, "DJB", 8.6)
    c.setStrokeColorRGB(*RED); c.setLineWidth(0.6)
    c.line(MARGIN_L, y + 3.0, W / 2 - tw / 2 - 8, y + 3.0)
    c.line(W / 2 + tw / 2 + 8, y + 3.0, W - MARGIN_L, y + 3.0)
    c.setFillColorRGB(*BLK); c.drawCentredString(W / 2, y, s)
    c.setFillColorRGB(0, 0, 0)


def red_label(c, x, y, text, size=8.0):
    """Kırmızı büyük harf ara başlık (kitaptaki gibi)."""
    c.setFillColorRGB(*RED); c.setFont("DJB", size); c.drawString(x, y, text)
    c.setFillColorRGB(0, 0, 0)


def runs_bold_terms(text, terms, base="DJ", bold="DJB"):
    """Kitaptaki gibi: açıklamada cevabın anahtar kelimeleri kalın."""
    import re
    keys = set()
    for t in terms or []:
        for w in re.split(r"[^0-9A-Za-zÇĞİÖŞÜçğıöşü]+", str(t)):
            if len(w) >= 4:
                keys.add(_norm_word(w))
    out = []
    for w in (text or "").split(" "):
        if not w:
            continue
        out.append((w, bold if _norm_word(w) in keys else base))
    return out or [("", base)]


def justify_gap(run, size, width, is_last):
    """Satırı iki yana yaslamak için kelimeler arasına eklenecek boşluk."""
    if is_last or len(run) < 2:
        return 0.0
    nat = 0.0
    for i, (t, f) in enumerate(run):
        tt = t if i < len(run) - 1 else t.rstrip()
        nat += pdfmetrics.stringWidth(tt, f, size)
    gaps = len(run) - 1
    extra = (width - nat) / gaps
    if extra <= 0 or extra > size * 0.55:
        return 0.0
    return extra
