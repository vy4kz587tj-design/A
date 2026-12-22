# -*- coding: utf-8 -*-
"""Spot kartlar (TUS Analiz tarzı): her kart = bir KODLA başlığı + maddeleri.
   El yazısı font, kareli zemin, mor başlık kutusu, mavi maddeler.
Kullanım: python3 -I bin/spot.py <deste>
"""
import os, re, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas as rcanvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import proto as P

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FNT = os.path.join(KOK, "bin", "font")
LS = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("EL", os.path.join(FNT, "Shantell-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("ELB", os.path.join(FNT, "Shantell-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("LSR", LS + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LSB", LS + "LiberationSans-Bold.ttf"))

KIRMIZI = (0.93, 0.13, 0.13)     # baslik
SIYAH = (0.10, 0.10, 0.10)       # alt baslik
MOR = (0.48, 0.16, 0.56)         # kutu cercevesi
PEMBE = (0.84, 0.15, 0.42)       # kutu yazisi
MAVI = (0.17, 0.23, 0.56)        # maddeler
KARE = (0.85, 0.88, 0.93)        # kareli zemin
CERCEVE = (0.24, 0.27, 0.32)
GRI = (0.45, 0.45, 0.45)


DEG = {"↔": "<->", "→": "->", "←": "<-", "↑": "artar", "↓": "azalır", "≥": ">=", "≤": "<=",
       "⁰": "^0", "¹": "^1", "²": "^2", "³": "^3", "⁴": "^4", "⁵": "^5", "⁶": "^6",
       "⁷": "^7", "⁸": "^8", "⁹": "^9", "×": "x", "–": "-", "—": "-", "’": "'", "“": '"', "”": '"'}


def _ust(m):
    return "^" + "".join(DEG[c][1] for c in m.group(0))


def temiz(s):
    s = str(s).replace("**", "")
    s = re.sub(r"[\u2070\u00b9\u00b2\u00b3\u2074-\u2079]+", _ust, s)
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


TR_KUCUK = str.maketrans("IİÇĞÖŞÜ", "ıiçğöşü")
KISALTMA = {"GİS", "TUS", "DNA", "RNA", "ATP", "ADP", "PCR", "CFU", "IgA", "IgG", "IgM", "IgE",
            "HIV", "EBV", "CMV", "HLA", "MHC", "TNF", "IL", "pH", "GİT", "KOAH", "BOS", "AIDS",
            "SSS", "ÜSYE", "MSS", "EKG", "MR", "BT", "IV", "IM", "SC", "PO", "TGF", "LPS"}


def baslik_duzelt(t):
    if t != t.upper(): return t                # normal yazılmış başlık aynen (Latince i/ı bozulmasın)
    out = []
    for w in t.split():
        c = re.sub(r"[^A-Za-zÇĞİÖŞÜçğıöşü]", "", w)
        if c in KISALTMA:
            out.append(w)                      # kısaltma aynen
        else:
            k = w.translate(TR_KUCUK).lower()
            out.append(k[:1].translate(str.maketrans("iı", "İI")).upper() + k[1:])
    return " ".join(out)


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


def basligi_sigdir(bas, w, en=3):
    """başlığı karta sığdıran punto ve satır sayısı"""
    T = w * 0.150
    while T > w * 0.075:
        ln = sar(bas, "ELB", T, w - 18)
        if len(ln) <= en and all(pdfmetrics.stringWidth(l, "ELB", T) <= w - 18 for l in ln):
            return T, len(ln)
        T *= 0.93
    return T, len(sar(bas, "ELB", T, w - 18))


def olcu(bas, md, w):
    """kart dizgisi: puntolar, satırlar, yükseklik. İlk madde (tanım) mor kutuya, kalanı listeye"""
    MB = w * 0.052; SM = MB * 1.30; T, _ = basligi_sigdir(baslik_duzelt(bas), w)
    bl = sar(baslik_duzelt(bas), "ELB", T, w - 16)
    kutu = sar(md[0], "EL", MB, w - 34) if md else []; liste = [sar(m, "EL", MB, w - w * 0.20) for m in md[1:]]
    h = T * 0.98 + (len(bl) - 1) * T * 0.92 + MB * 1.5 + (len(kutu) * SM + MB * 0.9) + MB * 0.9 + sum(len(l) * SM + SM * 0.18 for l in liste) + 8
    return MB, SM, T, bl, kutu, liste, h


def kart_ciz(c, x, y, w, bas, md, p):
    """TUS Analiz kartı: kalın kırmızı başlık, mor çerçeveli kutuda pembe anahtar cümle, mavi madde listesi, kareli zemin"""
    MB, SM, T, bl, kutu, liste, h = olcu(bas, md, w); c.saveState()
    c.setFillColorRGB(1, 1, 1); c.setStrokeColorRGB(*CERCEVE); c.setLineWidth(1.3); c.rect(x, y, w, h, fill=1, stroke=1)
    c.setStrokeColorRGB(*KARE); c.setLineWidth(0.45); adim = w / 14
    gy = y + adim
    while gy < y + h - 2: c.line(x + 2, gy, x + w - 2, gy); gy += adim
    gx = x + adim
    while gx < x + w - 2: c.line(gx, y + 2, gx, y + h - 2); gx += adim
    ty = y + h - T * 0.98; c.setFont("ELB", T); c.setFillColorRGB(*KIRMIZI)
    for ln in bl: c.drawCentredString(x + w / 2, ty, ln); ty -= T * 0.92
    ty += T * 0.92 - MB * 1.5; kh = len(kutu) * SM + MB * 0.5
    c.setStrokeColorRGB(*MOR); c.setLineWidth(1.6); c.setFillColorRGB(1, 0.975, 0.99); c.rect(x + 9, ty - kh + MB * 0.55, w - 18, kh, fill=1, stroke=1)
    c.setFillColorRGB(*PEMBE); c.setFont("EL", MB); yy = ty - MB * 0.45
    for ln in kutu: c.drawCentredString(x + w / 2, yy, ln); yy -= SM
    ty = ty - kh - MB * 0.75; c.setFillColorRGB(*MAVI)
    for l in liste:
        c.setFont("EL", MB * 1.25); c.drawString(x + w * 0.055, ty, "•"); c.setFont("EL", MB)
        for ln in l: c.drawString(x + w * 0.115, ty, ln); ty -= SM
        ty -= SM * 0.18
    c.setFont("LSR", 6.2); c.setFillColorRGB(*GRI); c.drawRightString(x + w - 5, y + 4, f"slayt {p}"); c.restoreState()


def kur(deste, yol=None):
    ders, konu = P.DECKS[deste]; kk = kartlar(deste)
    W, H = 551.6, 777.6; M = 34; ARA = 14; KW = (W - 2 * M - ARA) / 2; UST = H - 64; ALT = 30   # kitapla aynı sayfa boyu
    yol = yol or os.path.join(KOK, "out", f"{ders} - {konu} - spot kartlar.pdf"); c = rcanvas.Canvas(yol, pagesize=(W, H))
    def baslik():
        t = f"{P.U(konu)} · SPOT KARTLAR"; pt = min(13, 13 * (W - 2 * M) / pdfmetrics.stringWidth(t, "LSB", 13))
        c.setFont("LSB", pt); c.setFillColorRGB(*KIRMIZI); c.drawCentredString(W / 2, H - 42, t)
    baslik(); kol = [UST, UST]; kalan = list(kk)
    while kalan:                                   # sıradaki kart sığmıyorsa sığan ilk kart öne alınır (yarım sayfa boş kalmasın)
        j = 0 if kol[0] >= kol[1] else 1; sec = None
        for jj in (j, 1 - j):
            sec = next((i for i, (b_, m_, _) in enumerate(kalan) if kol[jj] - olcu(b_, m_, KW)[-1] >= ALT), None)
            if sec is not None: j = jj; break
        if sec is None:
            if kol == [UST, UST]: sec = 0          # sayfadan uzun kart: yine de bas
            else: c.showPage(); baslik(); kol = [UST, UST]; continue
        b_, m_, p_ = kalan.pop(sec); h = olcu(b_, m_, KW)[-1]
        kart_ciz(c, M + j * (KW + ARA), kol[j] - h, KW, b_, m_, p_); kol[j] -= h + ARA
    c.showPage(); c.save(); print(f"{yol}: {len(kk)} kart, {os.path.getsize(yol) / 1e6:.1f} MB"); return yol


if __name__ == "__main__":
    kur(sys.argv[1])
