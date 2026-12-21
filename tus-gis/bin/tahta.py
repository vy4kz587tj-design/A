# -*- coding: utf-8 -*-
"""Beyaz tahta: koyu noktalı zemin.
   SOL blok: slaytlar (fosforlu + altı çizili), satır başına N tane.
   SAĞ blok: açık gri pano; aynı slaytlar, HER SLAYTIN YANINDA o slaytın soruları.
Kullanım: python3 -I bin/tahta.py <deste> [sutun]
"""
import os, re, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import proto as P
import slss

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LS = "/usr/share/fonts/truetype/liberation/"
CANVAS = (38, 38, 38)            # dış zemin
NOKTA = (82, 82, 82)             # nokta ızgara
PANO = (232, 231, 226)           # açık gri pano
KIRMIZI = (190, 20, 25)
MAVI = (25, 45, 160)
SIYAH = (25, 25, 25)
DPI = 100


def F(ad, px):
    return ImageFont.truetype(LS + ad, px)


def sorular(deste):
    d = {}
    for f in sorted(glob.glob(os.path.join(KOK, "qb", "proto", f"{deste}_*.json"))):
        for q in json.load(open(f, encoding="utf-8")):
            if q.get("deck") and q["deck"] != deste:
                continue
            p = q.get("p")
            if not p:
                continue
            d.setdefault(int(p), []).append(q)
    return d


def temiz(s):
    return re.sub(r"\s+", " ", s.replace("**", "")).strip()


def sar(d, s, f, gen):
    cik, satir = [], ""
    for w in s.split():
        t = (satir + " " + w).strip()
        if d.textlength(t, font=f) <= gen or not satir:
            satir = t
        else:
            cik.append(satir); satir = w
    if satir:
        cik.append(satir)
    return cik


def kur(deste, sut=10, soru_slayt=4):
    ders, konu = P.DECKS[deste]
    n = len(slss.words(deste))
    sayfalar = [slss.slide_full(deste, i, DPI)[0] for i in range(1, n + 1)]
    sor = sorular(deste)

    SG = 900                       # slayt genişliği
    QG = 880                       # soru sütunu genişliği
    IC = 26                        # slayt ile soru arası
    BOS = 90                       # hücreler arası
    UST = 260
    KEN = 180                      # pano kenar payı
    fk = F("LiberationSans-Bold.ttf", 25)
    fo = F("LiberationSans-Regular.ttf", 23)
    fc = F("LiberationSans-Bold.ttf", 24)
    fnum = F("LiberationSans-Bold.ttf", 26)
    fb = F("LiberationSans-Bold.ttf", 76)

    olc = Image.new("RGB", (8, 8)); od = ImageDraw.Draw(olc)

    hucre = []
    for i, p in enumerate(sayfalar, start=1):
        im = Image.open(p); yuk = int(im.height * SG / im.width)
        sat = []
        for k, q in enumerate(sor.get(i, [])[:soru_slayt], start=1):
            for ln in sar(od, f"{k}. " + temiz(q["stem"]), fk, QG):
                sat.append(("k", ln))
            for j, o in enumerate(q["o"]):
                for ln in sar(od, f"{'ABCDE'[j]}) " + temiz(o), fo, QG - 20):
                    sat.append(("o", ln))
            sat.append(("c", "Cevap: " + q["a"]))
            sat.append(("bos", ""))
        hucre.append((p, yuk, sat))

    sy = (len(hucre) + sut - 1) // sut
    satir_yuk = []
    for r in range(sy):
        g = hucre[r * sut:(r + 1) * sut]
        res = max(h for _, h, _ in g)
        qy = max((sum(32 if t == "k" else (14 if t == "bos" else 30) for t, _ in s) for _, _, s in g), default=0)
        satir_yuk.append((max(res, qy), res))

    HG = SG + IC + QG
    PW = BOS + sut * (HG + BOS)
    PH = UST + sum(h + BOS for h, _ in satir_yuk) + BOS
    SOLW = BOS + sut * (SG + BOS)
    SOLH = UST + sum(r + BOS for _, r in satir_yuk) + BOS
    ARA = 420

    W = KEN + SOLW + ARA + PW + KEN
    H = max(SOLH + 2 * KEN, PH + 2 * KEN)
    im = Image.new("RGB", (W, H), CANVAS)
    d = ImageDraw.Draw(im)
    for yy in range(0, H, 70):
        for xx in range(0, W, 70):
            d.ellipse([xx, yy, xx + 5, yy + 5], fill=NOKTA)

    d.text((KEN + BOS, KEN + 90), f"{ders} – {konu}", font=fb, fill=(235, 235, 235))
    y = KEN + UST
    for r in range(sy):
        _, res = satir_yuk[r]
        for c in range(sut):
            k = r * sut + c
            if k >= len(hucre):
                break
            p, yuk, _ = hucre[k]
            x = KEN + BOS + c * (SG + BOS)
            im.paste(Image.open(p).convert("RGB").resize((SG, yuk), Image.LANCZOS), (x, y))
            d.rectangle([x, y, x + SG, y + yuk], outline=(120, 120, 120), width=2)
        y += res + BOS

    PX = KEN + SOLW + ARA
    PY = KEN
    d.rectangle([PX, PY, PX + PW, PY + PH], fill=PANO)
    d.text((PX + BOS, PY + 90), f"{konu} – SORULAR", font=fb, fill=(45, 45, 45))
    y = PY + UST
    for r in range(sy):
        hy, res = satir_yuk[r]
        for c in range(sut):
            k = r * sut + c
            if k >= len(hucre):
                break
            p, yuk, sat = hucre[k]
            x = PX + BOS + c * (HG + BOS)
            im.paste(Image.open(p).convert("RGB").resize((SG, yuk), Image.LANCZOS), (x, y))
            d.rectangle([x, y, x + SG, y + yuk], outline=(120, 120, 120), width=2)
            d.rectangle([x + SG - 52, y, x + SG, y + 32], fill=(150, 120, 200))
            d.text((x + SG - 46, y + 2), str(k + 1), font=fnum, fill=(255, 255, 255))
            qx, qy = x + SG + IC, y
            for tip, ln in sat:
                if tip == "k":
                    d.text((qx, qy), ln, font=fk, fill=KIRMIZI); qy += 32
                elif tip == "o":
                    d.text((qx + 18, qy), ln, font=fo, fill=SIYAH); qy += 30
                elif tip == "c":
                    d.text((qx, qy), ln, font=fc, fill=MAVI); qy += 30
                else:
                    qy += 14
        y += hy + BOS

    ad = f"{ders} - {konu} - beyaz tahta.pdf"
    yol = os.path.join(KOK, "out", ad)
    os.makedirs(os.path.join(KOK, "out"), exist_ok=True)
    im.save(yol, "PDF", resolution=200.0)
    print(f"{yol}: {im.width}x{im.height} px, {os.path.getsize(yol)/1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    kur(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10)
