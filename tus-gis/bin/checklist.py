# -*- coding: utf-8 -*-
"""Checklist (küçük stajlar checklist biçimi): numaralı kalın mavi soru + '…' + kırmızı cevap; dar telefon sayfası.
İçerik destenin sorularıdır (olumsuz kökler hariç), konu başlıklarıyla: cevabı kapatıp kendini sınamak için.
Kullanım: python3 -I bin/checklist.py <deste>"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas as rcanvas
import proto as P, soru
from tus import draw, tw

KOK = P.ROOT if hasattr(P, "ROOT") else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 312, 708.96; M = 16
MAVI = (0.08, 0.18, 0.60); KIRMIZI = (0.85, 0.11, 0.13)


def sar(s, font, punto, gen):
    cik, satir = [], ""
    for w in s.split():
        t = (satir + " " + w).strip()
        if tw(t, font, punto) <= gen or not satir: satir = t
        else: cik.append(satir); satir = w
    return cik + ([satir] if satir else [])


def kur(deste, yol=None):
    ders, konu = P.DECKS[deste]
    qs = [q for q in P.load([f"{deste}_part*.json", f"{deste}_bank*.json"]) if q["deck"] == deste]
    qs = [q for q in qs if not soru.OLUMSUZ.search(q["stem"]) and "\n" not in q["stem"]]; GI = 18 if len(qs) < 100 else 23      # üç haneli numara yazıya yapışmasın
    yol = yol or os.path.join(KOK, "out", f"{ders} - {konu} - checklist.pdf"); c = rcanvas.Canvas(yol, pagesize=(W, H))
    def bas():
        y = H - M - 6; c.setFillColorRGB(*KIRMIZI)
        for ln in sar(P.U(konu) + " CHECKLİST", "LSB", 11, W - 2 * M): draw(c, (W - tw(ln, "LSB", 11)) / 2, y, ln, "LSB", 11); y -= 13.5
        return y - 6
    # sığdırma: son sayfada birkaç madde kalmasın; önce sıkıştırıp sayfayı azalt, olmuyorsa aralığı açıp sayfaları doldur
    boy = [(len(sar(re.sub(r"\s*\?\s*$", "", q["stem"]) + "…", "LSB", 8.8, W - 2 * M - GI)) + len(sar(q["o"]["ABCDE".index(q["a"])], "LSB", 8.8, W - 2 * M - GI - 12)), bool(q.get("bolum") and (j == 0 or qs[j - 1].get("bolum") != q["bolum"]))) for j, q in enumerate(qs)]
    ust = 13.5 * len(sar(P.U(konu) + " CHECKLİST", "LSB", 11, W - 2 * M)) + 6
    def say(ara, st):
        y, n = H - M - 6 - ust, 1
        for ns, b in boy:
            if y - ns * st - (20 if b else 0) < M: n += 1; y = H - M - 6 - ust
            y -= ns * st + ara + (17 if b else 0)
        return n, y
    n0, y0 = say(3.5, 11); ARALIK, ST = 3.5, 11
    if n0 > 1 and y0 > 0.45 * H:
        kis = [(a, t) for a, t in ((3, 11), (2.6, 10.8), (2.2, 10.6), (2, 10.4)) if say(a, t)[0] < n0]
        ARALIK, ST = kis[0] if kis else (max((v / 2 for v in range(7, 21)), key=lambda a: (say(a, 11)[0] == n0, a)), 11)
    y = bas(); bol = None
    for i, q in enumerate(qs, 1):
        kk = re.sub(r"\s*\?\s*$", "", q["stem"]) + "…"; cv = q["o"]["ABCDE".index(q["a"])]
        A = sar(kk, "LSB", 8.8, W - 2 * M - GI); B = sar(cv, "LSB", 8.8, W - 2 * M - GI - 12); yb = q.get("bolum") != bol and q.get("bolum")
        if y - (len(A) + len(B)) * ST - (20 if yb else 0) < M: c.showPage(); y = bas()
        if yb:
            bol = q["bolum"]; c.setFillColorRGB(0.93, 0.95, 0.985); c.rect(M, y - 4.5, W - 2 * M, 13, stroke=0, fill=1)
            c.setFillColorRGB(*MAVI); draw(c, M + 5, y - 1, bol, "LSB", 8.2); y -= 17
        c.setFillColorRGB(*MAVI); draw(c, M, y, f"{i}.", "LSB", 8.8)
        for ln in A: draw(c, M + GI, y, ln, "LSB", 8.8); y -= ST
        c.setFillColorRGB(*KIRMIZI); draw(c, M + GI + 2, y, "→", "LSB", 8.8)
        for ln in B: draw(c, M + GI + 14, y, ln, "LSB", 8.8); y -= ST
        y -= ARALIK
    c.showPage(); c.save(); print(f"{yol}: {len(qs)} madde, {os.path.getsize(yol) / 1e6:.1f} MB"); return yol


if __name__ == "__main__":
    kur(sys.argv[1])
