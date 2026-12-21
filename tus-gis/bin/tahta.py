# -*- coding: utf-8 -*-
"""Beyaz tahta (tek dev kanvas).

  SOL  : beyaz pano — sadece ders slaytları, aralarında geniş boşluk,
         her slaytın altında not boşluğu.
  SAĞ  : açık gri pano — soru kitabının sayfaları (dosyalar), satırda 10,
         her sayfanın altında not boşluğu.
Kullanım: python3 -I bin/tahta.py <deste> [sutun]
"""
import os, re, sys, glob, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from reportlab.pdfgen import canvas as rcanvas
import proto as P
import slss

Image.MAX_IMAGE_PIXELS = None
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZEMIN = (0.2, 0.2, 0.2)
BEYAZ = (1, 1, 1)
GRI = (227 / 255, 226 / 255, 221 / 255)   # #E3E2DD

SUT = 10
KEN = 1224        # kanvas kenar payı
ARA_X = 900       # iki pano arası
IC = 367          # pano iç kenar payı

WS, GS, NS = 792, 240, 1.20     # sol: slayt eni, sütun boşluğu, not boşluğu
WQ, GQ, NQ = 677, 194, 1.17     # sağ: sayfa eni, sütun boşluğu, not boşluğu
SLAYT_DPI = 100
SORU_DPI = 110


def soru_pdf(ders, konu):
    ad = glob.glob(os.path.join(KOK, "out", f"{ders} - {konu} - fosforlu*soru (ss li).pdf"))
    return max(ad, key=lambda f: int(re.search(r"- (\d+) soru", f).group(1))) if ad else None


def oran(p):
    with Image.open(p) as im:
        return im.height / im.width


def izgara(oge, en, gap, notu, sut):
    """oge: [(yol, oran)] -> (yerlesim, toplam_yukseklik); y aşağı doğru."""
    yer, y = [], 0.0
    for i in range(0, len(oge), sut):
        sira = oge[i:i + sut]
        hmax = max(en * a for _, a in sira)
        for j, (p, a) in enumerate(sira):
            yer.append((p, j * (en + gap), y, en, en * a))
        y += hmax * (1 + notu)
    return yer, y


def kur(deste, sut=SUT):
    ders, konu = P.DECKS[deste]
    n = len(slss.words(deste))
    slayt = [slss.slide_full(deste, i, SLAYT_DPI)[0] for i in range(1, n + 1)]

    wd = tempfile.mkdtemp(prefix="tahta_")
    qp = soru_pdf(ders, konu)
    sorular = []
    if qp:
        subprocess.run(["pdftoppm", "-r", str(SORU_DPI), "-jpeg", "-jpegopt", "quality=72",
                        qp, os.path.join(wd, "q")], check=True)
        sorular = sorted(glob.glob(os.path.join(wd, "q-*.jpg")))
        if len(sorular) > n:          # kitabın başındaki slayt sayfaları solda zaten var
            for f in sorular[:n]:
                os.remove(f)
            sorular = sorular[n:]

    S = [(p, oran(p)) for p in slayt]
    Q = [(p, oran(p)) for p in sorular]

    solYer, hS = izgara(S, WS, GS, NS, sut)
    sagYer, hQ = izgara(Q, WQ, GQ, NQ, sut) if Q else ([], 0.0)
    wSol = 2 * IC + sut * WS + (sut - 1) * GS
    wSag = 2 * IC + sut * WQ + (sut - 1) * GQ
    hSol = hS + 2 * IC
    hSag = hQ + 2 * IC if Q else 0

    W = KEN + wSol + ARA_X + wSag + KEN
    H = KEN + max(hSol, hSag) + KEN
    xSol, xSag = KEN, KEN + wSol + ARA_X

    yol = os.path.join(KOK, "out", f"{ders} - {konu} - beyaz tahta.pdf")
    os.makedirs(os.path.join(KOK, "out"), exist_ok=True)
    c = rcanvas.Canvas(yol, pagesize=(W, H))
    c.setPageCompression(1)
    c.setFillColorRGB(*ZEMIN); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColorRGB(*BEYAZ); c.rect(xSol, H - KEN - hSol, wSol, hSol, fill=1, stroke=0)
    if Q:
        c.setFillColorRGB(*GRI); c.rect(xSag, H - KEN - hSag, wSag, hSag, fill=1, stroke=0)

    for x0, yer in ((xSol, solYer), (xSag, sagYer)):
        for p, x, y, w, h in yer:
            c.drawImage(p, x0 + IC + x, H - KEN - IC - y - h, w, h)

    c.showPage(); c.save()
    for f in sorular:
        os.remove(f)
    os.rmdir(wd)
    print(f"{yol}: {W:.0f}x{H:.0f} pt, {os.path.getsize(yol)/1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    kur(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else SUT)
