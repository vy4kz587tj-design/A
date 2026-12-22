# -*- coding: utf-8 -*-
"""Beyaz tahta (tek dev kanvas), tamamen vektör. Ölçüler kullanıcının GoodNotes'tan dışa aktardığı tahtadan alındı (pt):
koyu zemin #333333, kenar 696; slayt eni 612, slaytlar arası 54,6, satırda 10; bölgeler arası 268.

  SOL  : fosforlu + altı çizili slaytlar doğrudan koyu zeminde, sık ızgara.
  ORTA : gri pano — aynı slaytlar fosforsuz, her satırın altında 1147 pt not boşluğu.
  SAĞ  : gri pano — soru sayfaları (zeminsiz, gri görünür), sonra spot kartlar ve checklist; altlarında not boşluğu.
Son satır eksik kalabilir. Kullanım: python3 -I bin/tahta.py <deste> [kitap.pdf]   (önce bin/kitap.py <deste>)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pikepdf
from pikepdf import Name, Dictionary, Array
import proto as P

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZEMIN = (0.2, 0.2, 0.2); GRI = (227 / 255, 226 / 255, 221 / 255)   # #E3E2DD
SUT = 10; EN = 612.0; ADIM = 666.6; KEN = 696.0; ARA = 268.0       # satırda 10; öğe eni; sütun adımı; kanvas kenarı; bölgeler arası
SOL_UST = 461.0; SOL_ARA = 54.6                                     # sol blok panonun üstünden bu kadar aşağıda başlar; satır arası
IC_SOL, IC_UST, IC_SAG, IC_ALT = 135.7, 231.6, 284.7, 834.0         # pano iç payları (IC_ALT: son satırdan sonra)
NOT_SLAYT = 1147.0; SATIR_SORU = 1606.0                             # slayt satırının altındaki not boşluğu; soru satırı adımı


def sira(boy, adim):
    """öğe boyları -> [(sütun, satır üstü)], son satırın alt kenarı. adim(en büyük boy) = satır adımı"""
    yer, y, alt = [], 0.0, 0.0
    for i in range(0, len(boy), SUT):
        g = boy[i:i + SUT]; yer += [(j, y) for j in range(len(g))]; alt = y + max(g); y += adim(max(g))
    return yer, alt


def slayt_formu(pg):
    """kitabın slayt sayfasındaki (fosforlu form, altındaki yalın slayt formu)"""
    for ad, ob in pg.obj["/Resources"]["/XObject"].items():
        if ad.startswith("/FormXob.SL"): return ob, ob["/Resources"]["/XObject"]["/Yx"]
    raise SystemExit("slayt formu yok")


def kur(deste, kitap=None):
    ders, konu = P.DECKS[deste]
    kitap = kitap or os.path.join(KOK, "out", f"{ders} - {konu}.pdf")
    src = pikepdf.open(kitap); n = len(P.slaytlar(deste)); dst = pikepdf.new(); xo = Dictionary(); ic = []
    kutu = [[float(v) for v in p.mediabox] for p in src.pages]; olc = lambda i: (kutu[i][2] - kutu[i][0], kutu[i][3] - kutu[i][1])
    sb = [EN * olc(i)[1] / olc(i)[0] for i in range(n)]                                     # slayt boyları
    qi = [i for i in range(n, len(kutu)) if olc(i)[0] > 400]; ki = [i for i in range(n, len(kutu)) if olc(i)[0] <= 400]   # soru sayfaları; dar spot/checklist sayfaları
    solY, solH = sira(sb, lambda h: h + SOL_ARA); ortY, ortH = sira(sb, lambda h: h + NOT_SLAYT)
    qb = [EN * olc(i)[1] / olc(i)[0] for i in qi]; qh = max(qb); sagY, sagH = sira(qb, lambda h: SATIR_SORU)
    y0 = (len(qi) + SUT - 1) // SUT * SATIR_SORU; kY, kH = sira([qh] * len(ki), lambda h: SATIR_SORU)
    if ki: sagH = y0 + kH
    pano = IC_SOL + (SUT - 1) * ADIM + EN + IC_SAG; blok = (SUT - 1) * ADIM + EN
    xS, xO = KEN, KEN + blok + ARA; xQ = xO + pano + ARA; W = xQ + pano + KEN
    hP = IC_UST + max(ortH, sagH) + IC_ALT; H = 2 * KEN + max(hP, SOL_UST + solH)           # iki pano aynı boyda
    ust = H - KEN

    def koy(ad, ob, x, y, k, bx=0.0, by=0.0):
        xo[ad] = dst.copy_foreign(ob); ic.append("q %.5f 0 0 %.5f %.3f %.3f cm %s Do Q" % (k, k, x - bx * k, y - by * k, ad))
    ic += ["%.3f %.3f %.3f rg 0 0 %.1f %.1f re f" % (*ZEMIN, W, H), "%.4f %.4f %.4f rg" % GRI,
           "%.1f %.1f %.1f %.1f re f" % (xO, ust - hP, pano, hP), "%.1f %.1f %.1f %.1f re f" % (xQ, ust - hP, pano, hP)]
    for i in range(n):
        fos, yal = slayt_formu(src.pages[i]); k = EN / olc(i)[0]
        (a, b), (c, d) = solY[i], ortY[i]
        koy(f"/S{i}", fos, xS + a * ADIM, ust - SOL_UST - b - sb[i], k)
        koy(f"/Y{i}", yal, xO + IC_SOL + c * ADIM, ust - IC_UST - d - sb[i], k)
    for i, (a, b), h in zip(qi, sagY, qb):
        koy(f"/Q{i}", src.pages[i].as_form_xobject(), xQ + IC_SOL + a * ADIM, ust - IC_UST - b - h, EN / olc(i)[0], kutu[i][0], kutu[i][1])
    for i, (a, b) in zip(ki, kY):
        k = qh / olc(i)[1]; koy(f"/K{i}", src.pages[i].as_form_xobject(), xQ + IC_SOL + a * ADIM, ust - IC_UST - y0 - b - qh, k, kutu[i][0], kutu[i][1])

    pg = dst.add_blank_page(page_size=(612, 792))
    pg.obj["/MediaBox"] = Array([0, 0, round(W, 1), round(H, 1)])                            # pikepdf 14400 pt üstünü doğrudan kabul etmiyor
    pg.obj["/Resources"] = Dictionary(XObject=xo); pg.obj["/Contents"] = dst.make_stream("\n".join(ic).encode())
    yol = os.path.join(KOK, "out", f"{ders} - {konu} - beyaz tahta.pdf")
    dst.save(yol, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    print(f"{yol}: {W:.0f}x{H:.0f} pt, {n} slayt + {len(qi)} soru + {len(ki)} kart sayfası, {os.path.getsize(yol) / 1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    kur(sys.argv[1], *(sys.argv[2:3] or [None]))
