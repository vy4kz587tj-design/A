# -*- coding: utf-8 -*-
"""Destenin iki teslim dosyası: kitap (slaytlar + sorular + spot kartlar + checklist) ve beyaz tahta. Hepsi vektör.
Kullanım: python3 -I bin/kitap.py <deste>..."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pikepdf
import proto, klasik, spot, checklist, tahta, soru, tus
SINIR = 60_000_000


def yap(deck):
    if os.path.exists(os.path.join(klasik.slss.ROOT, "qb", "soru", deck + ".txt")) and not soru.yap(deck, 0): sys.exit("sorunlu soru var: python3 -I bin/soru.py " + deck)
    ders, konu = proto.DECKS[deck]; out = os.path.join(klasik.slss.ROOT, "out", f"{ders} - {konu}.pdf")
    ana = klasik.build(deck)
    with tempfile.TemporaryDirectory() as t:
        ek = [(spot.kur(deck, os.path.join(t, "s.pdf")), "Spot kartlar"), (checklist.kur(deck, os.path.join(t, "c.pdf")), "Checklist")]
        with pikepdf.open(ana) as p:
            for f, ad in ek:
                n = len(p.pages)
                with pikepdf.open(f) as e: p.pages.extend(e.pages)
                with p.open_outline() as o: o.root.append(pikepdf.OutlineItem(ad, n))
            p.save(out, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate); say = len(p.pages)
    os.remove(ana); th = tahta.kur(deck, out)
    for f in (out, th):
        b = os.path.getsize(f)
        if b > SINIR: print(f"UYARI {os.path.basename(f)} {b / 1e6:.1f} MB > 60")
    if tus.EKSIK: print("EKSİK HARF (sayfada boş kutu):", dict(tus.EKSIK))
    print(f"KITAP {os.path.basename(out)}: {say} sayfa, {os.path.getsize(out) / 1e6:.1f} MB")


if __name__ == "__main__":
    for d in sys.argv[1:]: yap(d)
