# -*- coding: utf-8 -*-
"""Beyaz tahta (tek dev kanvas, arkadaşın dosyasındaki ölçüler).

Kanvas: düz koyu zemin (#333333).
  SOL blok  : panosuz, sıkı ızgara — önce slaytlar, altında soru sayfaları (satırda 10).
  SAĞ ÜST   : beyaz pano, slaytlar; HER SLAYTIN ALTINDA not boşluğu (1.6 x slayt boyu).
  SAĞ ALT   : açık gri pano, soru sayfaları; her sayfanın altında not boşluğu (1.17 x).
Ölçüler arkadaşın PDF'inden ölçüldü (pt): sütun adımı 871, slayt eni 792,
satır adımı 1494; soru sayfası eni 677, satır adımı 1800.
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
GRI = (0.894, 0.886, 0.863)

SUT = 10
KEN = 1224        # kanvas kenar payı
ARA_X = 664       # sol blok ile pano arası
ARA_Y = 1555      # iki pano arası
IC = 367          # pano iç kenar payı

WA, GA = 814, 57              # sol blok: öğe eni, sütun boşluğu
NA_S, NA_Q = 0.45, 0.25       # sol blok not boşluğu (slayt / soru sayfası)
WB, GB, NB = 792, 79, 1.60    # beyaz pano: slayt eni, sütun boşluğu, not boşluğu
WC, GC, NC = 677, 194, 1.17   # gri pano: sayfa eni, sütun boşluğu, not boşluğu

SLAYT_DPI = 100
SORU_DPI = 110


def soru_pdf(ders, konu):
    ad = glob.glob(os.path.join(KOK, "out", f"{ders} - {konu} - fosforlu*soru (ss li).pdf"))
    return max(ad, key=lambda f: int(re.search(r"- (\d+) soru", f).group(1))) if ad else None


def oran(p):
    with Image.open(p) as im:
        return im.height / im.width


def izgara(oge, en, gap, notu, x0, y0, sut):
    """oge: [(yol, oran)] -> (yerlesim, toplam_yukseklik). y aşağı doğru artar."""
    yer, y = [], y0
    for i in range(0, len(oge), sut):
        sira = oge[i:i + sut]
        hmax = max(en * a for _, a in sira)
        for j, (p, a) in enumerate(sira):
            yer.append((p, x0 + j * (en + gap), y, en, en * a))
        y += hmax * (1 + notu)
    return yer, y - y0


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
        if len(sorular) > n:            # kitabın başındaki slayt sayfaları zaten panoda
            for f in sorular[:n]:
                os.remove(f)
            sorular = sorular[n:]

    S = [(p, oran(p)) for p in slayt]
    Q = [(p, oran(p)) for p in sorular]

    wA = sut * WA + (sut - 1) * GA
    wB = 2 * IC + sut * WB + (sut - 1) * GB
    wC = 2 * IC + sut * WC + (sut - 1) * GC
    xA = KEN
    xP = xA + wA + ARA_X
    W = xP + max(wB, wC) + KEN

    aS, hAS = izgara(S, WA, GA, NA_S, xA, 0, sut)
    aQ, hAQ = izgara(Q, WA, GA, NA_Q, xA, hAS + 400, sut)
    hA = hAS + 400 + hAQ

    bS, hB0 = izgara(S, WB, GB, NB, xP + IC, IC, sut)
    hB = hB0 + 2 * IC
    cQ, hC0 = izgara(Q, WC, GC, NC, xP + IC, IC, sut)
    hC = hC0 + 2 * IC if Q else 0

    sag = hB + (ARA_Y + hC if Q else 0)
    H = KEN + max(hA, sag) + KEN

    yol = os.path.join(KOK, "out", f"{ders} - {konu} - beyaz tahta.pdf")
    os.makedirs(os.path.join(KOK, "out"), exist_ok=True)
    c = rcanvas.Canvas(yol, pagesize=(W, H))
    c.setPageCompression(1)
    c.setFillColorRGB(*ZEMIN); c.rect(0, 0, W, H, fill=1, stroke=0)

    def koy(yer, dy):
        for p, x, y, w, h in yer:
            c.drawImage(p, x, H - (KEN + dy + y) - h, w, h)

    koy(aS, 0); koy(aQ, 0)

    c.setFillColorRGB(*BEYAZ)
    c.rect(xP, H - KEN - hB, wB, hB, fill=1, stroke=0)
    koy(bS, 0)
    if Q:
        dy = hB + ARA_Y
        c.setFillColorRGB(*GRI)
        c.rect(xP, H - KEN - dy - hC, wC, hC, fill=1, stroke=0)
        koy(cQ, dy)

    c.showPage(); c.save()
    for f in sorular:
        os.remove(f)
    os.rmdir(wd)
    print(f"{yol}: {W:.0f}x{H:.0f} pt, {os.path.getsize(yol)/1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    kur(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else SUT)
