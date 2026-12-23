#!/usr/bin/env python3
"""PDF'i soru dosyalarına göre güncel olmayan desteleri yazar (özet qb/_pdf_durum.json'da tutulur).
Kullanım: degisen.py <deste>...   |   degisen.py --kaydet <deste>..."""
import sys, os, glob, json, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, "qb", "_pdf_durum.json")


def ozet(d):
    m = hashlib.sha1()
    for f in sorted(glob.glob(f"{ROOT}/qb/proto/{d}_part*.json") + glob.glob(f"{ROOT}/qb/proto/{d}_bank*.json")):
        m.update(open(f, "rb").read())
    return m.hexdigest()[:16]


st = json.load(open(F)) if os.path.exists(F) else {}
if sys.argv[1:2] == ["--kaydet"]:
    for d in sys.argv[2:]: st[d] = ozet(d)
    json.dump(st, open(F, "w"), indent=1, sort_keys=True)
else:
    for d in sys.argv[1:]:
        if os.path.exists(f"{ROOT}/slides/{d}.pdf") and st.get(d) != ozet(d): print(d)
