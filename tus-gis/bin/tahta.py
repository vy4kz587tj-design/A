# -*- coding: utf-8 -*-
"""Beyaz tahta (tek dev kanvas):
   koyu noktalı zemin · ÜSTTE beyaz pano = slaytlar (fosforlu + altı çizili)
   ALTTA açık gri pano = soru kitabının sayfaları. Satır başına N tane.
Kullanım: python3 -I bin/tahta.py <deste> [sutun]
"""
import os, re, sys, glob, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageFont, ImageDraw
import proto as P
import slss

Image.MAX_IMAGE_PIXELS = None
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LS = "/usr/share/fonts/truetype/liberation/"
CANVAS = (38, 38, 38)
NOKTA = (82, 82, 82)
BEYAZ = (255, 255, 255)
GRI = (232, 231, 226)
DPI = 100
SG = 820          # slayt genişliği (px)
QG = 700          # soru sayfası genişliği (px)
BOS = 110         # hücreler arası
KEN = 170         # pano iç kenar payı
UST = 250         # pano başlık yüksekliği
DIS = 150         # kanvas kenar payı
ARA = 260         # iki pano arası


def soru_pdf(ders, konu):
    ad = sorted(glob.glob(os.path.join(KOK, "out", f"{ders} - {konu} - fosforlu*soru (ss li).pdf")))
    if not ad:
        return None
    return max(ad, key=lambda f: int(re.search(r"- (\d+) soru", f).group(1)))


def sayfa_resim(pdf, gen, wd):
    subprocess.run(["pdftoppm", "-r", str(int(gen / 8.27)), "-jpeg", "-jpegopt", "quality=82",
                    pdf, os.path.join(wd, "q")], check=True)
    return sorted(glob.glob(os.path.join(wd, "q-*.jpg")))


def pano(im, d, x, y, w, h, renk, baslik, fb, yazi):
    d.rectangle([x, y, x + w, y + h], fill=renk)
    d.text((x + KEN, y + 80), baslik, font=fb, fill=yazi)


def kur(deste, sut=10):
    ders, konu = P.DECKS[deste]
    n = len(slss.words(deste))
    slayt = [slss.slide_full(deste, i, DPI)[0] for i in range(1, n + 1)]
    wd = tempfile.mkdtemp(prefix="tahta_")
    qp = soru_pdf(ders, konu)
    sorular = sayfa_resim(qp, QG, wd) if qp else []
    if len(sorular) > n:            # kitabın başındaki slayt sayfaları üstteki panoda zaten var
        for f in sorular[:n]:
            os.remove(f)
        sorular = sorular[n:]

    fb = ImageFont.truetype(LS + "LiberationSans-Bold.ttf", 74)

    sb = []
    for p in slayt:
        with Image.open(p) as im0:
            sb.append((p, int(im0.height * SG / im0.width)))
    qb = []
    for p in sorular:
        with Image.open(p) as im0:
            qb.append((p, int(im0.height * QG / im0.width)))

    def izgara(hucre, gen):
        sy = (len(hucre) + sut - 1) // sut
        return sy, [max(h for _, h in hucre[r * sut:(r + 1) * sut]) for r in range(sy)]

    ssy, syuk = izgara(sb, SG) if sb else (0, [])
    qsy, qyuk = izgara(qb, QG) if qb else (0, [])

    PW = 2 * KEN + sut * SG + (sut - 1) * BOS
    QW = 2 * KEN + sut * QG + (sut - 1) * BOS
    W0 = max(PW, QW)
    PH = UST + sum(h + BOS for h in syuk) - BOS + KEN
    QH = UST + sum(h + BOS for h in qyuk) - BOS + KEN if qb else 0

    W = 2 * DIS + W0
    H = 2 * DIS + PH + (ARA + QH if qb else 0)
    im = Image.new("RGB", (W, H), CANVAS)
    d = ImageDraw.Draw(im)
    for yy in range(0, H, 70):
        for xx in range(0, W, 70):
            d.ellipse([xx, yy, xx + 5, yy + 5], fill=NOKTA)

    def doldur(hucre, sutgen, yukler, x0, y0, cerceve):
        y = y0 + UST
        for r in range(len(yukler)):
            for c in range(sut):
                k = r * sut + c
                if k >= len(hucre):
                    break
                p, yuk = hucre[k]
                x = x0 + KEN + c * (sutgen + BOS)
                with Image.open(p) as s:
                    im.paste(s.convert("RGB").resize((sutgen, yuk), Image.LANCZOS), (x, y))
                d.rectangle([x, y, x + sutgen, y + yuk], outline=cerceve, width=2)
            y += yukler[r] + BOS

    pano(im, d, DIS, DIS, W0, PH, BEYAZ, f"{ders} – {konu}", fb, (30, 30, 30))
    doldur(sb, SG, syuk, DIS, DIS, (150, 150, 150))
    if qb:
        qy0 = DIS + PH + ARA
        pano(im, d, DIS, qy0, W0, QH, GRI, f"{konu} – SORULAR ({len(qb)} sayfa)", fb, (45, 45, 45))
        doldur(qb, QG, qyuk, DIS, qy0, (170, 170, 170))

    ad = f"{ders} - {konu} - beyaz tahta.pdf"
    yol = os.path.join(KOK, "out", ad)
    os.makedirs(os.path.join(KOK, "out"), exist_ok=True)
    im.save(yol, "PDF", resolution=200.0, quality=80)
    print(f"{yol}: {im.width}x{im.height} px, {os.path.getsize(yol)/1e6:.1f} MB")
    for f in sorular:
        os.remove(f)
    os.rmdir(wd)
    return yol


if __name__ == "__main__":
    kur(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10)
