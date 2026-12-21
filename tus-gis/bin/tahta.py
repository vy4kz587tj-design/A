# -*- coding: utf-8 -*-
"""Beyaz tahta: slaytlar grid halinde, her slaytın altında el yazısı kodlama notu.
Kullanım: python3 -I bin/tahta.py <deste> [sutun]
Çıktı: out/<DERS> - <Konu> - beyaz tahta.pdf  (tek büyük sayfa)
"""
import os, re, sys, json, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import proto as P

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(KOK, "bin", "font")
ZEMIN = (232, 231, 226)          # pano (acik gri)
CANVAS = (46, 46, 46)            # dis zemin (koyu gri)
NOKTA = (78, 78, 78)             # nokta izgara
MAVI = (28, 48, 168)
KIRMIZI = (200, 25, 30)
MOR = (110, 40, 150)
SIYAH = (30, 30, 30)
DPI = 110                        # slayt küçük resim çözünürlüğü


def fnt(ad, px):
    return ImageFont.truetype(os.path.join(FONT, ad), px)


def notlar(deste):
    """slayt no -> [not satırları] (akilda/KODLA'dan)"""
    d = {}
    for f in sorted(glob.glob(os.path.join(KOK, "qb", "proto", f"{deste}_*.json"))):
        for q in json.load(open(f, encoding="utf-8")):
            if q.get("deck") and q["deck"] != deste:
                continue
            ak = q.get("akilda") or ""
            p = q.get("p")
            if not ak or not p:
                continue
            d.setdefault(p, ak)
    out = {}
    for p, ak in d.items():
        bas, _, gov = ak.partition("|")
        sat = [("B", bas.strip())]
        for par in re.split(r" · |\n", gov):
            par = par.strip()
            if not par:
                continue
            par = re.sub(r"^[0-9]+\.\s*", "", par)
            sat.append(("n", par))
        out[p] = sat
    return out


def temiz(s):
    s = s.replace("**", "").replace("·", "-")
    return re.sub(r"\s+", " ", s).strip()


def sar(d, s, f, gen):
    """kelime kaydırma"""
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


def kur(deste, sut=6):
    pdf = os.path.join(KOK, "slides", f"{deste}.pdf")
    ders, konu = P.DECKS[deste]
    tmp = os.path.join(KOK, "idx", "tahta", deste)
    os.makedirs(tmp, exist_ok=True)
    if not glob.glob(os.path.join(tmp, "s-*.png")):
        subprocess.run(["pdftoppm", "-r", str(DPI), "-png", pdf, os.path.join(tmp, "s")], check=True)
    sayfalar = sorted(glob.glob(os.path.join(tmp, "s-*.png")),
                      key=lambda p: int(re.search(r"s-(\d+)", p).group(1)))
    nt = notlar(deste)

    SG = 1000                                   # hücre genişliği (slayt)
    BOS, UST = 70, 230                          # hücreler arası boşluk, başlık payı
    LS = "/usr/share/fonts/truetype/liberation/"
    fb = ImageFont.truetype(LS + "LiberationSans-Bold.ttf", 38)    # not başlığı
    fn = ImageFont.truetype(LS + "LiberationSans-Regular.ttf", 34)  # not satırı
    fnum = fnt("LiberationSans-Bold.ttf", 30) if os.path.exists(os.path.join(FONT, "LiberationSans-Bold.ttf")) \
        else ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 30)
    fbaslik = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 86)

    olc = Image.new("RGB", (10, 10)); od = ImageDraw.Draw(olc)

    # her slayt için: resim boyu + not satırları
    hucre = []
    for i, p in enumerate(sayfalar, start=1):
        im = Image.open(p)
        oran = SG / im.width
        yuk = int(im.height * oran)
        sat = []
        for tip, metin in nt.get(i, []):
            f = fb if tip == "B" else fn
            for ln in sar(od, temiz(metin), f, SG - 40):
                sat.append((tip, ln))
        hucre.append((p, yuk, sat))

    satir_sayisi = (len(hucre) + sut - 1) // sut
    satir_yuk = []
    for r in range(satir_sayisi):
        g = hucre[r * sut:(r + 1) * sut]
        res = max(h for _, h, _ in g)
        notyuk = max((sum(52 if t == "B" else 46 for t, _ in s) for _, _, s in g), default=0)
        satir_yuk.append((res, notyuk + 30))

    PW = BOS + sut * (SG + BOS)
    PH = UST + sum(a + b + BOS for a, b in satir_yuk) + BOS
    KEN = 150                                  # pano ile dis zemin arasi
    W, H = PW + 2 * KEN, PH + 2 * KEN
    im = Image.new("RGB", (W, H), CANVAS)
    d = ImageDraw.Draw(im)
    for yy in range(0, H, 60):                 # nokta izgara
        for xx in range(0, W, 60):
            d.ellipse([xx, yy, xx + 4, yy + 4], fill=NOKTA)
    d.rectangle([KEN, KEN, KEN + PW, KEN + PH], fill=ZEMIN)
    d.text((KEN + BOS, KEN + 60), f"{ders} – {konu}", font=fbaslik, fill=(40, 40, 40))

    y = KEN + UST
    for r in range(satir_sayisi):
        res, nyuk = satir_yuk[r]
        for c in range(sut):
            k = r * sut + c
            if k >= len(hucre):
                break
            p, yuk, sat = hucre[k]
            x = KEN + BOS + c * (SG + BOS)
            s = Image.open(p).convert("RGB").resize((SG, yuk), Image.LANCZOS)
            im.paste(s, (x, y))
            d.rectangle([x, y, x + SG, y + yuk], outline=(150, 150, 150), width=2)
            d.rectangle([x + SG - 56, y, x + SG, y + 34], fill=(150, 120, 200))
            d.text((x + SG - 50, y + 3), str(k + 1), font=fnum, fill=(255, 255, 255))
            yy = y + res + 18
            renk = [MAVI, KIRMIZI, MOR][r % 3]
            for tip, ln in sat:
                if tip == "B":
                    d.text((x + 6, yy), ln, font=fb, fill=KIRMIZI); yy += 52
                else:
                    d.text((x + 24, yy), "• " + ln, font=fn, fill=renk); yy += 46
        y += res + nyuk + BOS

    ad = f"{ders} - {konu} - beyaz tahta.pdf"
    yol = os.path.join(KOK, "out", ad)
    os.makedirs(os.path.join(KOK, "out"), exist_ok=True)
    im.save(yol, "PDF", resolution=150.0)
    print(f"{yol}: {im.width}x{im.height} px, {os.path.getsize(yol)/1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    kur(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10)
