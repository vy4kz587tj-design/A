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
    qs = [q for q in qs if not soru.OLUMSUZ.search(q["stem"]) and "\n" not in q["stem"]]
    yol = yol or os.path.join(KOK, "out", f"{ders} - {konu} - checklist.pdf"); c = rcanvas.Canvas(yol, pagesize=(W, H))
    def bas():
        y = H - M - 6; c.setFillColorRGB(*KIRMIZI)
        for ln in sar(P.U(konu) + " CHECKLİST", "LSB", 11, W - 2 * M): draw(c, (W - tw(ln, "LSB", 11)) / 2, y, ln, "LSB", 11); y -= 13.5
        return y - 6
    y = bas(); bol = None
    for i, q in enumerate(qs, 1):
        kk = re.sub(r"\s*\?\s*$", "", q["stem"]) + "…"; cv = q["o"]["ABCDE".index(q["a"])]
        A = sar(kk, "LSB", 8.8, W - 2 * M - 18); B = sar(cv, "LSB", 8.8, W - 2 * M - 30); yb = q.get("bolum") != bol and q.get("bolum")
        if y - (len(A) + len(B)) * 11 - (20 if yb else 0) < M: c.showPage(); y = bas()
        if yb:
            bol = q["bolum"]; c.setFillColorRGB(0.93, 0.95, 0.985); c.rect(M, y - 4.5, W - 2 * M, 13, stroke=0, fill=1)
            c.setFillColorRGB(*MAVI); draw(c, M + 5, y - 1, bol, "LSB", 8.2); y -= 17
        c.setFillColorRGB(*MAVI); draw(c, M, y, f"{i}.", "LSB", 8.8)
        for ln in A: draw(c, M + 18, y, ln, "LSB", 8.8); y -= 11
        c.setFillColorRGB(*KIRMIZI); draw(c, M + 20, y, "→", "LSB", 8.8)
        for ln in B: draw(c, M + 32, y, ln, "LSB", 8.8); y -= 11
        y -= 3.5
    c.showPage(); c.save(); print(f"{yol}: {len(qs)} madde, {os.path.getsize(yol) / 1e6:.1f} MB"); return yol


if __name__ == "__main__":
    kur(sys.argv[1])
