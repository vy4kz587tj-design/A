# -*- coding: utf-8 -*-
"""Üretilen kitabı ham slaytla karşılaştırır: fosforlu slayt sayfasında yazı/şekil kaybı var mı?
Kullanım: python3 -I bin/denet.py <deste>...   → koyu piksel kaybı olan slaytlar + sayfa sayısı + boyut
"""
import os, sys, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proto, slss
import pypdfium2
from PIL import ImageFilter

KOYU = 110


def _koyu(pdf, i, w=700):
    pg = pdf[i]; im = pg.render(scale=w / pg.get_width()).to_pil().convert("L")
    return im.point(lambda v: 255 if v < KOYU else 0)


def tek(a):
    """slayttaki koyu piksellerin kitapta karşılığı olmayan oranı"""
    deck, kitap, sira, p = a; i = p - 1
    h, k = pypdfium2.PdfDocument(os.path.join(slss.SLIDES, deck + ".pdf")), pypdfium2.PdfDocument(kitap)
    x = _koyu(h, i); y = _koyu(k, sira).resize(x.size).filter(ImageFilter.MaxFilter(5))
    n = sum(1 for v in x.get_flattened_data() if v); kay = sum(1 for v, z in zip(x.get_flattened_data(), y.get_flattened_data()) if v and not z)
    return i + 1, n, kay / max(n, 1)


if __name__ == "__main__":
    with cf.ProcessPoolExecutor(4) as ex:
        for d in sys.argv[1:]:
            ders, konu = proto.DECKS[d]; f = os.path.join(slss.ROOT, "out", f"{ders} - {konu}.pdf")
            if not os.path.exists(f): print(d, "KİTAP YOK"); continue
            sl = proto.slaytlar(d); n = len(sl); top = len(pypdfium2.PdfDocument(f))
            r = [x for x in ex.map(tek, [(d, f, s, p) for s, p in enumerate(sl)], chunksize=6) if x[1] > 150 and x[2] > 0.25]
            print(f"{d}: {n} slayt, {top} sayfa, {os.path.getsize(f) / 1e6:.1f} MB, kayıplı slayt {len(r)}", " ".join(f"s{a}:%{100 * c:.0f}" for a, b, c in r[:25]))
