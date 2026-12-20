# -*- coding: utf-8 -*-
"""Mizah dergisi kapağı tarzında tek kare karikatür sayfası (slayt grubunun sonuna).
Kullanıcı referansı: şeftali zemin, kutu logo, arkada kırmızı hale, büyük kafalı iki karakter, el yazısı balonlar, altta etiket.
Karakterler özgün (konak = insan, mikroorganizma = bakteri); gerçek kişi çizilmez.
Spec: qb/karikatur/<deste>.json -> {"<slayt>": {"baslik","sol","sag","alt","imza"}}"""
import os, json, math
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import Color

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(ROOT, "fonts")
for n, f in (("HAND", "PatrickHand.ttf"), ("BANG", "Bangers.ttf")):
    try: pdfmetrics.registerFont(TTFont(n, os.path.join(FD, f)))
    except Exception: pass

def spec(deck):
    p = os.path.join(ROOT, "qb", "karikatur", deck + ".json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}

def U(s): return s.replace("i", "İ").replace("ı", "I").upper()

def _wrap(t, font, size, width):
    out, cur = [], ""
    for w in t.split():
        s = (cur + " " + w).strip()
        if pdfmetrics.stringWidth(s, font, size) > width and cur: out.append(cur); cur = w
        else: cur = s
    if cur: out.append(cur)
    return out

def bubble(c, cx, cy, w, text, tail, size=12.5):
    """oval konuşma balonu, el yazısı büyük harf, kuyruk konuşana"""
    L = _wrap(U(text), "HAND", size, w * 0.74); ld = size * 1.08
    h = max(44, len(L) * ld + 26)
    c.setLineWidth(1.6); c.setStrokeColorRGB(0, 0, 0); c.setFillColorRGB(1, 1, 1)
    p = c.beginPath(); tx, ty = tail
    p.moveTo(cx - w * 0.10, cy - h * 0.36); p.lineTo(tx, ty); p.lineTo(cx + w * 0.06, cy - h * 0.42); p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.ellipse(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, stroke=1, fill=1)
    c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(3)
    c.line(cx - w * 0.09, cy - h * 0.36 + 2, cx + w * 0.05, cy - h * 0.41 + 2)
    c.setFillColorRGB(0.08, 0.08, 0.08)
    y = cy + (len(L) - 1) * ld / 2 - size * 0.33
    for s in L:
        c.setFont("HAND", size); c.drawCentredString(cx, y, s); y -= ld

def logo(c, x, y):
    """özgün kutu logo + 'MİKROP' yazısı"""
    # 3B kutu
    c.setLineWidth(1.4); c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(1.0, 0.86, 0.15); c.rect(x, y - 50, 52, 50, stroke=1, fill=1)
    p = c.beginPath(); p.moveTo(x, y); p.lineTo(x + 16, y + 14); p.lineTo(x + 68, y + 14); p.lineTo(x + 52, y); p.close()
    c.setFillColorRGB(1.0, 0.95, 0.55); c.drawPath(p, stroke=1, fill=1)
    p = c.beginPath(); p.moveTo(x + 52, y); p.lineTo(x + 68, y + 14); p.lineTo(x + 68, y - 36); p.lineTo(x + 52, y - 50); p.close()
    c.setFillColorRGB(0.85, 0.66, 0.05); c.drawPath(p, stroke=1, fill=1)
    # kutudan bakan bakteri gözleri
    c.setFillColorRGB(1, 1, 1)
    for ex in (x + 15, x + 29): c.circle(ex, y - 14, 6, stroke=1, fill=1)
    c.setFillColorRGB(0, 0, 0)
    for ex in (x + 17, x + 31): c.circle(ex, y - 15, 2.6, stroke=0, fill=1)
    c.setFillColorRGB(0.2, 0.6, 0.25); c.roundRect(x + 6, y - 44, 40, 14, 7, stroke=1, fill=1)
    # yazı
    X = x + 80
    def L(t, col, size, dy=0, box=None):
        nonlocal X
        w = pdfmetrics.stringWidth(t, "BANG", size)
        if box:
            c.setFillColorRGB(*box); c.setStrokeColorRGB(0, 0, 0); c.rect(X - 3, y - 50 + dy, w + 6, size * 0.82, stroke=1, fill=1)
        c.setFillColorRGB(*col); c.setFont("BANG", size); c.drawString(X, y - 44 + dy, t); X += w + 4
    L("Mi", (0.1, 0.1, 0.1), 46); L("K", (1, 1, 1), 62, -4, box=(0.86, 0.1, 0.1)); L("ROP", (0.1, 0.1, 0.1), 46)
    c.setFont("HAND", 13); c.setFillColorRGB(0.35, 0.12, 0.1); c.drawString(X + 6, y - 40, "mizah · tıp")

def konak(c, x, y, s=1.0):
    """büyük kafalı insan (konak): takım elbise, çizgili kravat, iri burun, kurnaz bakış"""
    k = s; c.setLineWidth(1.6); c.setStrokeColorRGB(0, 0, 0)
    # gövde
    c.setFillColorRGB(0.42, 0.55, 0.45)
    p = c.beginPath(); p.moveTo(x - 95 * k, y - 210 * k); p.curveTo(x - 92 * k, y - 120 * k, x - 70 * k, y - 95 * k, x - 20 * k, y - 88 * k)
    p.lineTo(x + 30 * k, y - 88 * k); p.curveTo(x + 80 * k, y - 95 * k, x + 100 * k, y - 125 * k, x + 104 * k, y - 210 * k); p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColorRGB(0.97, 0.97, 0.97)
    p = c.beginPath(); p.moveTo(x - 22 * k, y - 88 * k); p.lineTo(x + 32 * k, y - 88 * k); p.lineTo(x + 6 * k, y - 160 * k); p.close(); c.drawPath(p, stroke=1, fill=1)
    # kravat (çizgili)
    c.setFillColorRGB(0.18, 0.2, 0.42)
    p = c.beginPath(); p.moveTo(x - 4 * k, y - 92 * k); p.lineTo(x + 16 * k, y - 92 * k); p.lineTo(x + 20 * k, y - 150 * k); p.lineTo(x + 6 * k, y - 166 * k); p.lineTo(x - 8 * k, y - 150 * k); p.close(); c.drawPath(p, stroke=1, fill=1)
    c.setStrokeColorRGB(0.85, 0.85, 0.9); c.setLineWidth(2.2)
    for i in range(5): yy = y - (102 + i * 11) * k; c.line(x - 5 * k, yy, x + 17 * k, yy - 6 * k)
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(1.6)
    # boyun + kafa
    sk = (0.96, 0.78, 0.62)
    c.setFillColorRGB(*sk); c.rect(x - 14 * k, y - 92 * k, 34 * k, 22 * k, stroke=1, fill=1)
    c.ellipse(x - 62 * k, y - 80 * k, x + 70 * k, y + 70 * k, stroke=1, fill=1)
    # kulak
    c.ellipse(x - 74 * k, y - 22 * k, x - 52 * k, y + 14 * k, stroke=1, fill=1)
    # yan saç (gri)
    c.setFillColorRGB(0.78, 0.78, 0.78)
    p = c.beginPath(); p.moveTo(x - 60 * k, y + 20 * k); p.curveTo(x - 62 * k, y + 50 * k, x - 40 * k, y + 64 * k, x - 20 * k, y + 66 * k)
    p.curveTo(x - 38 * k, y + 46 * k, x - 50 * k, y + 32 * k, x - 52 * k, y + 8 * k); p.close(); c.drawPath(p, stroke=1, fill=1)
    # kaşlar (bir kaş havada)
    c.setLineWidth(3.2); c.line(x - 18 * k, y + 30 * k, x + 4 * k, y + 24 * k); c.line(x + 22 * k, y + 26 * k, x + 46 * k, y + 36 * k)
    # gözler (yana bakış)
    c.setLineWidth(1.4); c.setFillColorRGB(1, 1, 1)
    c.ellipse(x - 16 * k, y + 6 * k, x + 4 * k, y + 20 * k, stroke=1, fill=1); c.ellipse(x + 22 * k, y + 8 * k, x + 44 * k, y + 22 * k, stroke=1, fill=1)
    c.setFillColorRGB(0, 0, 0); c.circle(x + 1 * k, y + 13 * k, 3.4 * k, stroke=0, fill=1); c.circle(x + 41 * k, y + 15 * k, 3.4 * k, stroke=0, fill=1)
    # iri burun
    c.setFillColorRGB(0.95, 0.68, 0.55); c.ellipse(x + 8 * k, y - 30 * k, x + 52 * k, y + 8 * k, stroke=1, fill=1)
    # bıyık + ağız (alaycı)
    c.setFillColorRGB(0.55, 0.55, 0.55)
    p = c.beginPath(); p.moveTo(x - 4 * k, y - 34 * k); p.curveTo(x + 14 * k, y - 26 * k, x + 34 * k, y - 26 * k, x + 54 * k, y - 34 * k)
    p.curveTo(x + 34 * k, y - 42 * k, x + 14 * k, y - 42 * k, x - 4 * k, y - 34 * k); c.drawPath(p, stroke=1, fill=1)
    c.setLineWidth(2); p = c.beginPath(); p.moveTo(x + 6 * k, y - 50 * k); p.curveTo(x + 20 * k, y - 55 * k, x + 36 * k, y - 54 * k, x + 48 * k, y - 46 * k); c.drawPath(p, stroke=1, fill=0)
    # yanak kırışığı
    c.setLineWidth(1.2); c.arc(x - 30 * k, y - 46 * k, x - 6 * k, y - 10 * k, 200, 80)

def bakteri(c, x, y, s=1.0, renk=(0.55, 0.78, 0.4)):
    """kapsül (çomak) bakteri: kamçı, pili, iri gözler, ellerinde yüzük kutusu"""
    k = s; c.setStrokeColorRGB(0, 0, 0)
    # kamçılar
    c.setLineWidth(2)
    for j, ox in enumerate((-30, 0, 30)):
        p = c.beginPath(); p.moveTo(x + ox * k, y - 150 * k)
        p.curveTo(x + (ox - 25) * k, y - 175 * k, x + (ox + 25) * k, y - 190 * k, x + (ox - 10) * k, y - 215 * k); c.drawPath(p, stroke=1, fill=0)
    # gövde (kapsül)
    c.setLineWidth(1.8); c.setFillColorRGB(*renk)
    c.roundRect(x - 62 * k, y - 160 * k, 124 * k, 230 * k, 62 * k, stroke=1, fill=1)
    # kapsül parlaklık + nükleoid lekeleri
    c.setFillColorRGB(min(1, renk[0] + .25), min(1, renk[1] + .18), min(1, renk[2] + .3)); c.ellipse(x - 46 * k, y + 20 * k, x - 24 * k, y + 56 * k, stroke=0, fill=1)
    c.setFillColorRGB(renk[0] * .75, renk[1] * .8, renk[2] * .7)
    for (a, b) in ((-30, -110), (25, -125), (-5, -85), (35, -70)): c.circle(x + a * k, y + b * k, 5 * k, stroke=0, fill=1)
    # pili
    c.setLineWidth(1)
    for i in range(14):
        a = i / 14 * 2 * math.pi; r1 = 64 * k
        px, py = x + r1 * math.cos(a) * 0.98, y - 45 * k + 118 * k * math.sin(a)
        c.line(px, py, px + 7 * k * math.cos(a), py + 7 * k * math.sin(a))
    # gözler (yukarı-sola, çekingen)
    c.setLineWidth(1.4); c.setFillColorRGB(1, 1, 1)
    c.ellipse(x - 34 * k, y + 2 * k, x - 6 * k, y + 34 * k, stroke=1, fill=1); c.ellipse(x + 2 * k, y + 2 * k, x + 30 * k, y + 34 * k, stroke=1, fill=1)
    c.setFillColorRGB(0, 0, 0); c.circle(x - 25 * k, y + 20 * k, 4.5 * k, stroke=0, fill=1); c.circle(x + 10 * k, y + 20 * k, 4.5 * k, stroke=0, fill=1)
    c.setLineWidth(2.4); c.line(x - 36 * k, y + 40 * k, x - 8 * k, y + 46 * k); c.line(x + 4 * k, y + 46 * k, x + 30 * k, y + 40 * k)
    # ağız (kararsız dalga) + yanak
    c.setLineWidth(1.8); p = c.beginPath(); p.moveTo(x - 22 * k, y - 22 * k); p.curveTo(x - 12 * k, y - 16 * k, x - 4 * k, y - 28 * k, x + 6 * k, y - 22 * k)
    p.curveTo(x + 12 * k, y - 18 * k, x + 18 * k, y - 26 * k, x + 22 * k, y - 22 * k); c.drawPath(p, stroke=1, fill=0)
    c.setFillColorRGB(0.95, 0.5, 0.5)
    for ox in (-44, 34): c.ellipse(x + ox * k, y - 12 * k, x + (ox + 12) * k, y - 4 * k, stroke=0, fill=1)

def yuzuk_kutusu(c, x, y, s=1.0, yazi="+/+"):
    k = s; c.setLineWidth(1.4); c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(0.6, 0.12, 0.15); c.roundRect(x - 26 * k, y - 18 * k, 52 * k, 22 * k, 4, stroke=1, fill=1)
    p = c.beginPath(); p.moveTo(x - 26 * k, y + 4 * k); p.lineTo(x - 20 * k, y + 26 * k); p.lineTo(x + 32 * k, y + 26 * k); p.lineTo(x + 26 * k, y + 4 * k); p.close()
    c.setFillColorRGB(0.72, 0.2, 0.22); c.drawPath(p, stroke=1, fill=1)
    c.setFillColorRGB(1.0, 0.82, 0.2); c.circle(x, y + 2 * k, 9 * k, stroke=1, fill=1); c.setFillColorRGB(0.6, 0.12, 0.15); c.circle(x, y + 2 * k, 5 * k, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1); c.setFont("BANG", 11 * k); c.drawCentredString(x, y - 14 * k, yazi)
    # el(ler)
    c.setFillColorRGB(0.55, 0.78, 0.4)
    for ox in (-30, 30): c.circle(x + ox * k, y - 8 * k, 8 * k, stroke=1, fill=1)

def sayfa(c, W, H, sp, deck_baslik, pg):
    """tam A4 karikatür sayfası"""
    c.setFillColorRGB(0.98, 0.80, 0.66); c.rect(0, 0, W, H, stroke=0, fill=1)
    logo(c, 34, H - 40)
    # kırmızı hale
    cx, cy = W / 2, H * 0.47
    try:
        c.radialGradient(cx, cy, 250, (Color(0.86, 0.08, 0.08), Color(0.93, 0.36, 0.28), Color(0.98, 0.80, 0.66)), extend=False)
    except Exception:
        c.setFillColorRGB(0.9, 0.25, 0.2); c.circle(cx, cy, 230, stroke=0, fill=1)
    c.setFillColorRGB(0.98, 0.80, 0.66); c.rect(0, 0, W, 40, stroke=0, fill=1)
    konak(c, W * 0.33, H * 0.44, 1.35)
    bakteri(c, W * 0.72, H * 0.40, 1.15)
    yuzuk_kutusu(c, W * 0.60, H * 0.28, 1.1, sp.get("kutu", "+/+"))
    bubble(c, W * 0.34, H * 0.70, 235, sp["sol"], (W * 0.36, H * 0.57))
    bubble(c, W * 0.74, H * 0.62, 205, sp["sag"], (W * 0.70, H * 0.53), 12)
    # alt etiket (gri kutu)
    t = U(sp.get("baslik", "")); c.setFont("BANG", 22); w = pdfmetrics.stringWidth(t, "BANG", 22) + 30
    c.setFillColorRGB(0.45, 0.45, 0.47); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(2)
    c.rect(W / 2 - w / 2, 86, w, 34, stroke=1, fill=1); c.setFillColorRGB(1, 1, 1); c.drawCentredString(W / 2, 96, t)
    # alt bilgi + imza
    c.setFillColorRGB(0.25, 0.08, 0.06); c.setFont("HAND", 11.5)
    y = 66
    for s in _wrap(sp.get("alt", ""), "HAND", 11.5, W - 80): c.drawCentredString(W / 2, y, s); y -= 13
    c.setFont("HAND", 12); c.drawRightString(W - 30, 24, sp.get("imza", "çizim: kurul-bot"))
    c.setFont("HAND", 10); c.drawString(30, 24, f"{deck_baslik} · Slayt {pg}")
