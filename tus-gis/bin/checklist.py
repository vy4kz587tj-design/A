# -*- coding: utf-8 -*-
"""Checklist PDF (küçük stajlar checklist formatı):
   numaralı kalın mavi soru kökü + '…' + kırmızı cevap, alt maddeler kırmızı.
Kullanım: python3 -I bin/checklist.py <deste>
"""
import os, re, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas as rcanvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import proto as P

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LS = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("LSR", LS + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LSB", LS + "LiberationSans-Bold.ttf"))

SAYFA = (312, 708.96)
MAVI = (0.08, 0.18, 0.60)
KIRMIZI = (0.85, 0.11, 0.13)
M = 16
PK, PC = 9.2, 9.0       # punto: kök / cevap
SK, SC = 11.6, 11.2     # satır yüksekliği


def temiz(s):
    return re.sub(r"\s+", " ", str(s).replace("**", "")).strip()


def maddeler(deste):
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
                if par:
                    md += [temiz(x) for x in par.split(" · ") if temiz(x)]
            out.append((bas, md))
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


def kur(deste):
    ders, konu = P.DECKS[deste]
    md = maddeler(deste)
    W, H = SAYFA
    yol = os.path.join(KOK, "out", f"{ders} - {konu} - checklist.pdf")
    c = rcanvas.Canvas(yol, pagesize=SAYFA)

    def basliksay():
        c.setFont("LSB", 12); c.setFillColorRGB(*KIRMIZI)
        c.drawCentredString(W / 2, H - M - 4, f"{konu.upper()} CHECKLİST")
        return H - M - 22

    y = basliksay()
    for i, (bas, alt) in enumerate(md, start=1):
        gerek = SK * (1 + len(sar(bas, "LSB", PK, W - 2 * M - 18))) + SC * sum(
            len(sar(a, "LSR", PC, W - 2 * M - 30)) for a in alt)
        if y - gerek < M:
            c.showPage(); y = basliksay()
        c.setFont("LSB", PK); c.setFillColorRGB(*MAVI)
        no = f"{i}."
        c.drawString(M, y, no)
        x0 = M + 16
        for ln in sar(bas + "…", "LSB", PK, W - M - x0):
            c.drawString(x0, y, ln); y -= SK
        c.setFont("LSR", PC); c.setFillColorRGB(*KIRMIZI)
        for a in alt:
            for j, ln in enumerate(sar(a, "LSR", PC, W - M - x0 - 14)):
                if j == 0:
                    c.drawString(x0 + 2, y, "•")
                c.drawString(x0 + 14, y, ln); y -= SC
        y -= 3
    c.showPage(); c.save()
    print(f"{yol}: {len(md)} madde, {os.path.getsize(yol)/1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    kur(sys.argv[1])
