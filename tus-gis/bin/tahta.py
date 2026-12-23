# -*- coding: utf-8 -*-
"""Beyaz tahta (tek dev kanvas), tamamen vektör. Ölçüler kullanıcının GoodNotes'tan dışa aktardığı tahtadan alındı (pt, 4:3 slayt = 612 x 459):
koyu zemin #333333, kenar 696; slaytlar arası 54,6, satırda 10; bölgeler arası 268. Aralıklar slaytın gerçek boyuna göre ölçeklenir (bosluk).

  SOL  : fosforlu + altı çizili slaytlar doğrudan koyu zeminde, sık ızgara.
  ORTA : gri tahta — aynı fosforlu slaytlar, her satırın altında yazmak için boşluk.
  SAĞ  : gri tahta — soru sayfaları (zeminsiz, gri görünür), sonra spot kartlar ve checklist; altlarında yazma boşluğu.
Son satır eksik kalabilir. Kullanım: python3 -I bin/tahta.py <deste> [kitap.pdf]   (önce bin/kitap.py <deste>)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pikepdf
from pikepdf import Name, Dictionary, Array
import proto as P

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZEMIN = (0.2, 0.2, 0.2); GRI = (0.8941177, 0.8862745, 0.8627451)   # GoodNotes'un gri yapışkan notu, #E4E2DC
SUT = 10; EN = 612.0; SUT_ARA = 54.6; KEN = 696.0; ARA = 268.0      # satırda 10; öğe eni; sütun arası; kanvas kenarı; bölgeler arası
SOL_UST = 461.0; SOL_ARA = 54.6                                     # sol blok panonun üstünden bu kadar aşağıda başlar; satır arası
IC_SOL, IC_UST, IC_SAG, IC_ALT = 135.7, 231.6, 284.7, 834.0         # pano iç payları (IC_ALT: son satırdan sonra)
NOT_SLAYT = 1147.0; NOT_SORU = 744.0                                # slayt ve soru satırlarının altındaki yazma boşluğu
BIRIM = 1122 / 612                                                  # GoodNotes'ta 1122 pt enli duran 4:3 slayt dışa aktarımda 612 pt


def sira(boy, adim):
    """öğe boyları -> [(sütun, satır üstü)], son satırın alt kenarı. adim(en büyük boy) = satır adımı"""
    yer, y, alt = [], 0.0, 0.0
    for i in range(0, len(boy), SUT):
        g = boy[i:i + SUT]; yer += [(j, y) for j in range(len(g))]; alt = y + max(g); y += adim(max(g))
    return yer, alt


def slayt_formu(pg):
    """kitabın slayt sayfasındaki fosforlu form"""
    for ad, ob in pg.obj["/Resources"]["/XObject"].items():
        if ad.startswith("/FormXob.SL"): return ob
    raise SystemExit("slayt formu yok")


def olcek(olc, n):
    """GoodNotes tahta noktası / yerleşim birimi. Slayt, kullanıcının kendi içe aktardığı boyda durur: yatay slayt 841,5 pt yüksek (16:9 → 1496, 4:3 → 1122 enli), dikey sayfa 927 pt enli"""
    o = sorted(h / w for w, h in olc[:n])[n // 2]; return (841.5 / o if o < 1 else 927.0) / EN


def yerlesim(olc, n):
    """sayfa ölçüleri [(en, boy)] (ilk n = slayt) -> (W, H, panolar [(x, üst, en, boy)], öğeler [(tür, sayfa, x, üst, en, boy)]); üst = kanvasın üst kenarından uzaklık.
    tür: S koyu zemindeki slayt, Y gri tahtadaki aynı slayt, Q soru sayfası, K dar spot/checklist sayfası"""
    boy = lambda i: EN * olc[i][1] / olc[i][0]; b = BIRIM / olcek(olc, n)        # b: aralıkların tahtadaki gerçek ölçüsü her slayt oranında aynı kalır
    KEN, ARA, SOL_UST, SOL_ARA, IC_SOL, IC_UST, IC_SAG, IC_ALT, NOT_SLAYT, NOT_SORU = (globals()[a] * b for a in "KEN ARA SOL_UST SOL_ARA IC_SOL IC_UST IC_SAG IC_ALT NOT_SLAYT NOT_SORU".split()); ADIM = EN + SUT_ARA * b
    sb = [boy(i) for i in range(n)]; qi = [i for i in range(n, len(olc)) if olc[i][0] > 400]; ki = [i for i in range(n, len(olc)) if olc[i][0] <= 400]
    solY, solH = sira(sb, lambda h: h + SOL_ARA); ortY, ortH = sira(sb, lambda h: h + NOT_SLAYT)
    qb = [boy(i) for i in qi]; qh = max(qb); sagY, sagH = sira(qb, lambda h: h + NOT_SORU)
    y0 = sagH + NOT_SORU; kY, kH = sira([qh] * len(ki), lambda h: h + NOT_SORU)
    if ki: sagH = y0 + kH
    pano = IC_SOL + (SUT - 1) * ADIM + EN + IC_SAG; blok = (SUT - 1) * ADIM + EN
    xO = KEN + blok + ARA; xQ = xO + pano + ARA; W = xQ + pano + KEN
    hP = IC_UST + max(ortH, sagH) + IC_ALT; H = 2 * KEN + max(hP, SOL_UST + solH)           # iki pano aynı boyda
    og = [("S", i, KEN + a * ADIM, KEN + SOL_UST + b, EN, sb[i]) for i, (a, b) in enumerate(solY)]
    og += [("Y", i, xO + IC_SOL + a * ADIM, KEN + IC_UST + b, EN, sb[i]) for i, (a, b) in enumerate(ortY)]
    og += [("Q", i, xQ + IC_SOL + a * ADIM, KEN + IC_UST + b, EN, h) for i, (a, b), h in zip(qi, sagY, qb)]
    og += [("K", i, xQ + IC_SOL + a * ADIM, KEN + IC_UST + y0 + b, qh / olc[i][1] * olc[i][0], qh) for i, (a, b) in zip(ki, kY)]
    return W, H, [(xO, KEN, pano, hP), (xQ, KEN, pano, hP)], og


def kur(deste, kitap=None):
    ders, konu = P.DECKS[deste]
    kitap = kitap or os.path.join(KOK, "out", f"{ders} - {konu}.pdf")
    src = pikepdf.open(kitap); n = len(P.slaytlar(deste)); dst = pikepdf.new(); xo = Dictionary(); ic = []
    kutu = [[float(v) for v in p.mediabox] for p in src.pages]
    W, H, panolar, ogeler = yerlesim([(k[2] - k[0], k[3] - k[1]) for k in kutu], n)
    ic += ["%.3f %.3f %.3f rg 0 0 %.1f %.1f re f" % (*ZEMIN, W, H), "%.4f %.4f %.4f rg" % GRI] + ["%.1f %.1f %.1f %.1f re f" % (x, H - y - h, w, h) for x, y, w, h in panolar]
    for tur, i, x, y, w, h in ogeler:
        if tur in "SY": ob = slayt_formu(src.pages[i]); bx = by = 0.0
        else: ob = src.pages[i].as_form_xobject(); bx, by = kutu[i][:2]
        k = w / (kutu[i][2] - kutu[i][0]); ad = "/%s%d" % (tur.replace("Y", "S"), i)       # gri tahtadaki slayt soldakiyle aynı form
        if ad not in xo: xo[ad] = dst.copy_foreign(ob)
        ic.append("q %.5f 0 0 %.5f %.3f %.3f cm %s Do Q" % (k, k, x - bx * k, H - y - h - by * k, ad))

    pg = dst.add_blank_page(page_size=(612, 792))
    pg.obj["/MediaBox"] = Array([0, 0, round(W, 1), round(H, 1)])                            # pikepdf 14400 pt üstünü doğrudan kabul etmiyor
    pg.obj["/Resources"] = Dictionary(XObject=xo); pg.obj["/Contents"] = dst.make_stream("\n".join(ic).encode())
    yol = os.path.join(KOK, "out", f"BEYAZ TAHTA - {konu}.pdf")      # kitapla aynı adla başlamasın (telefonda ikisi karışıyor)
    dst.save(yol, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    print(f"{yol}: {W:.0f}x{H:.0f} pt, {n} slayt + {sum(o[0] == 'Q' for o in ogeler)} soru + {sum(o[0] == 'K' for o in ogeler)} kart sayfası, {os.path.getsize(yol) / 1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    kur(sys.argv[1], *(sys.argv[2:3] or [None]))
