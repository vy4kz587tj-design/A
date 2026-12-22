# -*- coding: utf-8 -*-
"""Beyaz tahta (tek dev kanvas), tamamen vektör: kitabın sayfaları resme çevrilmeden yerleştirilir.

  SOL  : açık gri pano — ders slaytları (fosforlu + altı çizili), satırda 10, her slaytın altında not boşluğu.
  SAĞ  : aynı gri pano — soru kitabının sayfaları, satırda 10, her sayfanın altında not boşluğu.
Kullanım: python3 -I bin/tahta.py <deste> [kitap.pdf]   (önce bin/kitap.py <deste>)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pikepdf
from pikepdf import Name, Dictionary
import proto as P

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZEMIN = (0.2, 0.2, 0.2); GRI = (227 / 255, 226 / 255, 221 / 255)   # #E3E2DD
SUT = 10; KEN = 1224; ARA_X = 900; IC = 367      # satırda 10; kanvas kenarı; panolar arası; pano iç kenarı
WS, GS, NS = 792, 240, 1.20     # sol: slayt eni, sütun boşluğu, not boşluğu
WQ, GQ, NQ = 677, 194, 1.17     # sağ: sayfa eni, sütun boşluğu, not boşluğu


def izgara(oran, en, gap, notu, sut):
    """sayfa oranları -> ([(x, y, en, boy)], toplam yükseklik); y aşağı doğru"""
    yer, y = [], 0.0
    for i in range(0, len(oran), sut):
        sira = oran[i:i + sut]; hmax = max(en * a for a in sira)
        yer += [(j * (en + gap), y, en, en * a) for j, a in enumerate(sira)]
        y += hmax * (1 + notu)
    return yer, y


def kur(deste, kitap=None, sut=SUT):
    ders, konu = P.DECKS[deste]
    kitap = kitap or os.path.join(KOK, "out", f"{ders} - {konu}.pdf")
    src = pikepdf.open(kitap); n = len(P.slaytlar(deste))
    kutu = [[float(v) for v in p.mediabox] for p in src.pages]
    oran = [(b[3] - b[1]) / (b[2] - b[0]) for b in kutu]
    solY, hS = izgara(oran[:n], WS, GS, NS, sut); sagY, hQ = izgara(oran[n:], WQ, GQ, NQ, sut)
    wSol = 2 * IC + sut * WS + (sut - 1) * GS; wSag = 2 * IC + sut * WQ + (sut - 1) * GQ
    hSol, hSag = hS + 2 * IC, hQ + 2 * IC
    W = KEN + wSol + ARA_X + wSag + KEN; H = 2 * KEN + max(hSol, hSag); xSol, xSag = KEN, KEN + wSol + ARA_X

    dst = pikepdf.new(); pg = dst.add_blank_page(page_size=(612, 792)); xo = Dictionary()
    pg.obj["/MediaBox"] = pikepdf.Array([0, 0, round(W, 1), round(H, 1)])      # pikepdf 14400 pt üstünü doğrudan kabul etmiyor
    ic = ["%.3f %.3f %.3f rg 0 0 %.1f %.1f re f" % (*ZEMIN, W, H),
          "%.4f %.4f %.4f rg %.1f %.1f %.1f %.1f re f" % (*GRI, xSol, H - KEN - hSol, wSol, hSol),
          "%.1f %.1f %.1f %.1f re f" % (xSag, H - KEN - hSag, wSag, hSag)]
    for i, (x, y, w, h) in enumerate(solY + sagY):
        b = kutu[i]; k = w / (b[2] - b[0]); X = (xSol if i < n else xSag) + IC + x; Y = H - KEN - IC - y - h
        xo[f"/P{i}"] = dst.copy_foreign(src.pages[i].as_form_xobject())
        ic.append("1 1 1 rg %.2f %.2f %.2f %.2f re f" % (X, Y, w, h))
        ic.append("q %.5f 0 0 %.5f %.3f %.3f cm /P%d Do Q" % (k, k, X - b[0] * k, Y - b[1] * k, i))
    pg.obj["/Resources"] = Dictionary(XObject=xo); pg.obj["/Contents"] = dst.make_stream("\n".join(ic).encode())
    yol = os.path.join(KOK, "out", f"{ders} - {konu} - beyaz tahta.pdf")
    dst.save(yol, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    print(f"{yol}: {W:.0f}x{H:.0f} pt, {n} slayt + {len(kutu) - n} sayfa, {os.path.getsize(yol) / 1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    kur(sys.argv[1], *(sys.argv[2:3] or [None]))
