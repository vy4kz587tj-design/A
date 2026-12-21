# -*- coding: utf-8 -*-
"""Spot kartlar (TUS Analiz tarzı): her kart = bir KODLA başlığı + maddeleri.
   El yazısı font, kareli zemin, mor başlık kutusu, mavi maddeler.
Kullanım: python3 -I bin/spot.py <deste>
"""
import os, re, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas as rcanvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import proto as P

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FNT = os.path.join(KOK, "bin", "font")
LS = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("EL", os.path.join(FNT, "PatrickHand.ttf")))
pdfmetrics.registerFont(TTFont("ELB", os.path.join(FNT, "Caveat.ttf")))
pdfmetrics.registerFont(TTFont("LSR", LS + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LSB", LS + "LiberationSans-Bold.ttf"))

KIRMIZI = (0.85, 0.11, 0.13)
MOR = (0.45, 0.15, 0.60)
MOR_ZEMIN = (0.96, 0.92, 0.99)
MAVI = (0.10, 0.20, 0.55)
KARE = (0.80, 0.86, 0.94)
GRI = (0.40, 0.40, 0.40)


DEG = {"↔": "<->", "→": "->", "←": "<-", "↑": "artar", "↓": "azalır", "≥": ">=", "≤": "<=",
       "⁰": "^0", "¹": "^1", "²": "^2", "³": "^3", "⁴": "^4", "⁵": "^5", "⁶": "^6",
       "⁷": "^7", "⁸": "^8", "⁹": "^9", "×": "x", "–": "-", "—": "-", "’": "'", "“": '"', "”": '"'}


def temiz(s):
    s = str(s).replace("**", "")
    for k, v in DEG.items():
        s = s.replace(k, v)
    return re.sub(r"\s+", " ", s).strip()


def kartlar(deste):
    """[(baslik, [madde], slayt_no)] — KODLA'lardan, sırayla, tekrarsız."""
    gor, out = set(), []
    for f in sorted(glob.glob(os.path.join(KOK, "qb", "proto", f"{deste}_*.json"))):
        for q in json.load(open(f, encoding="utf-8")):
            if q.get("deck") and q["deck"] != deste:
                continue
            ak = q.get("akilda") or ""
            if "|" not in ak:
                continue
            bas, govde = ak.split("|", 1)
            bas = temiz(bas)
            if bas in gor:
                continue
            gor.add(bas)
            md = []
            for par in govde.split("\n"):
                par = temiz(par)
                if not par:
                    continue
                md += [temiz(x) for x in par.split(" · ") if temiz(x)]
            out.append((bas, md, q.get("p")))
    return out


def sar(s, font, punto, gen):
    cik, satir = [], ""
    for w in s.split():
        t = (satir + " " + w).strip()
        if pdfmetrics.stringWidth(t, font, punto) <= gen or not satir:
            satir = t
        else:
            cik.append(satir); satir = w
    if satir:
        cik.append(satir)
    return cik


def kart_ciz(c, x, y, w, h, bas, md, p, ders):
    c.saveState()
    c.setFillColorRGB(1, 1, 1); c.setStrokeColorRGB(0.25, 0.30, 0.45); c.setLineWidth(1.4)
    c.rect(x, y, w, h, fill=1, stroke=1)
    c.setStrokeColorRGB(*KARE); c.setLineWidth(0.35)
    for gy in range(int(y) + 12, int(y + h), 13):
        c.line(x + 3, gy, x + w - 3, gy)
    for gx in range(int(x) + 12, int(x + w), 13):
        c.line(gx, y + 3, gx, y + h - 3)

    ty = y + h - 34
    c.setFont("ELB", 30); c.setFillColorRGB(*KIRMIZI)
    for ln in sar(bas, "ELB", 30, w - 26):
        c.drawCentredString(x + w / 2, ty, ln); ty -= 27
    ty -= 4
    c.setFont("LSR", 8.5); c.setFillColorRGB(*GRI)
    c.drawCentredString(x + w / 2, ty, f"Slayt {p} – {ders}"); ty -= 16

    c.setFillColorRGB(*MOR_ZEMIN); c.setStrokeColorRGB(*MOR); c.setLineWidth(1.1)
    c.roundRect(x + 14, ty - 5, w - 28, 19, 4, fill=1, stroke=1)
    c.setFont("EL", 13); c.setFillColorRGB(*MOR)
    c.drawString(x + 22, ty, "bilinmesi gerekenler"); ty -= 24

    c.setFont("EL", 13); c.setFillColorRGB(*MAVI)
    for m in md:
        for i, ln in enumerate(sar(m, "EL", 13, w - 44)):
            if ty < y + 16:
                break
            c.drawString(x + (22 if i else 16), ty, ("• " if i == 0 else "   ") + ln); ty -= 16
    c.restoreState()


def kur(deste):
    ders, konu = P.DECKS[deste]
    kk = kartlar(deste)
    W, H = A4
    M = 14 * mm
    KW = (W - 2 * M - 8 * mm) / 2
    UST = H - M - 20 * mm
    ALT = M
    ARA = 7 * mm

    yol = os.path.join(KOK, "out", f"{ders} - {konu} - spot kartlar.pdf")
    c = rcanvas.Canvas(yol, pagesize=A4)

    def baslik():
        c.setFont("LSB", 13); c.setFillColorRGB(*KIRMIZI)
        c.drawCentredString(W / 2, H - M - 4, f"{ders} – {konu} · SPOT KARTLAR")

    baslik()
    kol = [UST, UST]                       # iki sütunun o anki alt sınırı
    for bas, md, p in kk:
        bl = len(sar(bas, "ELB", 30, KW - 26))
        ml = sum(len(sar(m, "EL", 13, KW - 44)) for m in md)
        KH = 34 + bl * 27 + 20 + 24 + ml * 16 + 14
        j = 0 if kol[0] >= kol[1] else 1
        if kol[j] - KH < ALT:
            if min(kol) - KH < ALT:
                c.showPage(); baslik(); kol = [UST, UST]; j = 0
            else:
                j = 1 - j
        cx = M + j * (KW + 8 * mm)
        cy = kol[j] - KH
        kart_ciz(c, cx, cy, KW, KH, bas, md, p, ders)
        kol[j] = cy - ARA
    c.showPage(); c.save()
    print(f"{yol}: {len(kk)} kart, {os.path.getsize(yol)/1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    kur(sys.argv[1])
