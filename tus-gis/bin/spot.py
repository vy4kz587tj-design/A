# -*- coding: utf-8 -*-
"""Spot kartlar (TUS Analiz tarzı): her kart = bir KODLA başlığı + maddeleri.
   El yazısı font, kareli zemin, mor başlık kutusu, mavi maddeler.
Kullanım: python3 -I bin/spot.py <deste>
"""
import io, os, re, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas as rcanvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import proto as P
from tus import draw, tw, CMAP, FALL

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FNT = os.path.join(KOK, "bin", "font")
LS = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("EL", os.path.join(FNT, "Shantell-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("ELB", os.path.join(FNT, "Shantell-SemiBold.ttf")))
for _f in ("EL", "ELB"): CMAP[_f] = set(pdfmetrics.getFont(_f).face.charToGlyph); FALL[_f] = "DJB"      # α, β, Δ, ⁺ el yazısı fontunda yok: boş kutu çıkıyordu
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


def temiz(s):
    s = str(s).replace("**", ""); s = re.sub(r"\^(\d+)", lambda m: m[1].translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), s).replace("->", "→")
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
        if tw(t, font, punto) <= gen or not satir:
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
        if len(ln) <= en and all(tw(l, "ELB", T) <= w - 18 for l in ln):
            return T, len(ln)
        T *= 0.93
    return T, len(sar(bas, "ELB", T, w - 18))


def olcu(bas, md, w):
    """kart dizgisi: puntolar, satırlar, yükseklik. İlk madde (tanım) mor kutuya, kalanı listeye"""
    MB = w * 0.052; SM = MB * 1.30; T, _ = basligi_sigdir(baslik_duzelt(bas), w)
    bl = sar(baslik_duzelt(bas), "ELB", T, w - 16)
    kutu = sar(md[0], "EL", MB, w - 34) if md else []; liste = [sar(m, "EL", MB, w - w * 0.20) for m in md[1:]]
    h = T * 0.98 + (len(bl) - 1) * T * 0.92 + MB * 1.5 + (len(kutu) * SM + MB * 1.8 if kutu else MB * 0.4) + sum(len(l) * SM + SM * 0.18 for l in liste) + 8
    return MB, SM, T, bl, kutu, liste, h


def bol(bas, md, p, w, en):
    """sayfadan uzun kart (alt satırları sayfanın dışında kalıyordu) dengeli iki karta ayrılır; devam kartı kutusuzdur (ilk madde boş)"""
    if olcu(bas, md, w)[-1] <= en or len(md) < 3: return [(bas, md, p)]
    dv = bas if bas.endswith("(devam)") else bas + " (devam)"
    k = min(range(2, len(md)), key=lambda k: max(olcu(bas, md[:k], w)[-1], olcu(dv, [""] + md[k:], w)[-1]))
    return bol(bas, md[:k], p, w, en) + bol(dv, [""] + md[k:], p, w, en)


def orta(c, x, y, s, f, p): draw(c, x - tw(s, f, p) / 2, y, s, f, p)


def kart_ciz(c, x, y, w, bas, md, p):
    """TUS Analiz kartı: kalın kırmızı başlık, mor çerçeveli kutuda pembe anahtar cümle, mavi madde listesi, kareli zemin"""
    MB, SM, T, bl, kutu, liste, h = olcu(bas, md, w); c.saveState()
    c.setFillColorRGB(1, 1, 1); c.setStrokeColorRGB(*CERCEVE); c.setLineWidth(1.3); c.rect(x, y, w, h, fill=1, stroke=1)
    c.setStrokeColorRGB(*KARE); c.setLineWidth(0.45); adim = w / 14
    gy = y + adim
    while gy < y + h - 2: c.line(x + 2, gy, x + w - 2, gy); gy += adim
    gx = x + adim
    while gx < x + w - 2: c.line(gx, y + 2, gx, y + h - 2); gx += adim
    ty = y + h - T * 0.98; c.setFillColorRGB(*KIRMIZI)
    for ln in bl: orta(c, x + w / 2, ty, ln, "ELB", T); ty -= T * 0.92
    ty += T * 0.92 - MB * 1.5; kh = len(kutu) * SM + MB * 0.5
    if not kutu: kh = -MB * 0.35
    else: c.setStrokeColorRGB(*MOR); c.setLineWidth(1.6); c.setFillColorRGB(1, 0.975, 0.99); c.rect(x + 9, ty - kh + MB * 0.55, w - 18, kh, fill=1, stroke=1)
    c.setFillColorRGB(*PEMBE); yy = ty - MB * 0.45
    for ln in kutu: orta(c, x + w / 2, yy, ln, "EL", MB); yy -= SM
    ty = ty - kh - MB * 0.75; c.setFillColorRGB(*MAVI)
    for l in liste:
        c.setFont("EL", MB * 1.25); c.drawString(x + w * 0.055, ty, "•")
        for ln in l: draw(c, x + w * 0.115, ty, ln, "EL", MB); ty -= SM
        ty -= SM * 0.18
    c.setFont("LSR", 6.2); c.setFillColorRGB(*GRI); c.drawRightString(x + w - 5, y + 4, f"slayt {p}"); c.restoreState()


def kodlar(deste):
    """[(bölüm, kodlama)] soru sırasıyla"""
    f = os.path.join(KOK, "qb", "proto", deste + "_part1.json")
    return [(q.get("bolum") or "", re.sub(r"\s+", " ", q["kod"])) for q in json.load(open(f, encoding="utf-8")) if q.get("kod")] if os.path.exists(f) else []


KP, KS = 9.6, 12.4          # kodlama kartı: punto, satır aralığı


def zengin(t, gen):
    """**vurgulu** metni satırlara böl -> [[(parça, vurgulu mu, önünde boşluk var mı)]]"""
    soz = [[]]
    for i, p in enumerate(t.split("**")):
        for u in re.split(r"(\s+)", p):
            if u.isspace(): soz.append([])
            elif u: soz[-1].append((u, i % 2))
    out, cur, en, bos = [], [], 0, tw(" ", "EL", KP)
    for z in (z for z in soz if z):
        w = sum(tw(u, "EL", KP) for u, _ in z)
        if cur and en + bos + w > gen: out.append(cur); cur, en = [], 0
        cur += [(u, v, k == 0 and bool(cur)) for k, (u, v) in enumerate(z)]; en += w + (bos if en else 0)
    return out + ([cur] if cur else [])


def kod_kart(c, x, ust, w, alt, K):
    """x sütununda ust'ten aşağı, alt'a kadar sığan kodlamaları karta bas; basılanlar K'dan düşer. Dönen: kartın alt kenarı"""
    BAS = 25; sat, y, b0, n = [], BAS, None, 0
    for b, k in K:
        L = zengin(k, w - 30); ek = (15 if b != b0 else 0) + len(L) * KS + 4
        if ust - y - ek - 6 < alt: break
        sat.append((b if b != b0 else None, L)); b0 = b; y += ek; n += 1
    if n < 3 and n < len(K): return ust
    del K[:n]; h = y + 6; yy = ust - h; c.saveState()
    c.setFillColorRGB(1, 1, 1); c.setStrokeColorRGB(*MOR); c.setLineWidth(1.3); c.rect(x, yy, w, h, fill=1, stroke=1); c.setStrokeColorRGB(*KARE); c.setLineWidth(0.45); ad = w / 14
    g = yy + ad
    while g < ust - 2: c.line(x + 2, g, x + w - 2, g); g += ad
    g = x + ad
    while g < x + w - 2: c.line(g, yy + 2, g, ust - 2); g += ad
    c.setFillColorRGB(*MOR); c.setFont("ELB", 15); c.drawCentredString(x + w / 2, ust - 18, "KODLA"); ty = ust - BAS - KP
    for b, L in sat:
        if b: c.setFillColorRGB(*KIRMIZI); pt = min(9.2, 9.2 * (w - 20) / tw(b, "ELB", 9.2)); draw(c, x + 9, ty - 2, b, "ELB", pt); ty -= 15
        c.setFillColorRGB(*MAVI); draw(c, x + 9, ty, "•", "EL", KP * 1.2)
        for ln in L:
            cx = x + 20
            for u, v, bos in ln: c.setFillColorRGB(*(PEMBE if v else MAVI)); cx = draw(c, cx + (tw(" ", "EL", KP) if bos else 0), ty, u, "EL", KP)
            ty -= KS
        ty -= 4
    c.restoreState(); return yy


def kur(deste, yol=None):
    """son sayfada birkaç kodlama yalnız kalıyorsa kodlama yazısı en çok %9 küçültülüp o sayfa kaldırılır"""
    ders, konu = P.DECKS[deste]; yol = yol or os.path.join(KOK, "out", f"{ders} - {konu} - spot kartlar.pdf"); sec = 1.0; n, dolu = _ciz(deste, io.BytesIO(), 1.0)
    if n > 1 and dolu < 0.35: sec = next((o for o in (0.97, 0.94, 0.91) if _ciz(deste, io.BytesIO(), o)[0] < n), 1.0)
    _ciz(deste, yol, sec); print(f"{yol}: {len(kartlar(deste))} kart, {os.path.getsize(yol) / 1e6:.1f} MB"); return yol


def _ciz(deste, yol, oran):
    """kartları yol'a basar -> (sayfa sayısı, son sayfanın doluluğu)"""
    global KP, KS
    KP, KS = 9.6 * oran, 12.4 * oran; ders, konu = P.DECKS[deste]; kk = kartlar(deste); K = kodlar(deste)
    W, H = 551.6, 777.6; M = 34; ARA = 14; KW = (W - 2 * M - ARA) / 2; UST = H - 64; ALT = 30   # kitapla aynı sayfa boyu
    c = rcanvas.Canvas(yol, pagesize=(W, H))
    def baslik():
        t = f"{P.U(konu)} · SPOT KARTLAR" + (" VE KODLAR" if K else ""); pt = min(13, 13 * (W - 2 * M) / pdfmetrics.stringWidth(t, "LSB", 13))
        c.setFont("LSB", pt); c.setFillColorRGB(*KIRMIZI); c.drawCentredString(W / 2, H - 42, t)
    def doldur():                                  # sayfada kalan boşluğa kodlama kartı
        for j in (0, 1):
            if K and kol[j] - ALT > 90:
                kol[j] = kod_kart(c, M + j * (KW + ARA), kol[j], KW, ALT, K) - ARA
    baslik(); kol = [UST, UST]; kalan = [z for k in kk for z in bol(*k, KW, UST - ALT)]
    while kalan:                                   # sıradaki kart sığmıyorsa sığan ilk kart öne alınır (yarım sayfa boş kalmasın)
        j = 0 if kol[0] >= kol[1] else 1; sec = None
        for jj in (j, 1 - j):
            sec = next((i for i, (b_, m_, _) in enumerate(kalan) if kol[jj] - olcu(b_, m_, KW)[-1] >= ALT), None)
            if sec is not None: j = jj; break
        if sec is None:
            if kol == [UST, UST]: sec = 0          # sayfadan uzun kart: yine de bas
            else: doldur(); c.showPage(); baslik(); kol = [UST, UST]; continue
        b_, m_, p_ = kalan.pop(sec); h = olcu(b_, m_, KW)[-1]
        kart_ciz(c, M + j * (KW + ARA), kol[j] - h, KW, b_, m_, p_); kol[j] -= h + ARA
    doldur()
    while K: c.showPage(); baslik(); kol = [UST, UST]; doldur()
    n = c.getPageNumber(); c.showPage(); c.save(); return n, sum(UST - k for k in kol) / (2 * (UST - ALT))


if __name__ == "__main__":
    kur(sys.argv[1])
