# -*- coding: utf-8 -*-
"""Tüm destelerin tek satırlık durumu. Kullanım: python3 -I bin/durum.py"""
import os, sys, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slss, proto
d = collections.defaultdict(collections.Counter)
for f in glob.glob(os.path.join(slss.ROOT, "qb", "proto", "*.json")):
    try:
        qs = json.load(open(f, encoding="utf-8"))
    except Exception:
        continue
    if not isinstance(qs, list) or not qs or not isinstance(qs[0], dict) or "deck" not in qs[0]:
        continue
    for q in qs:
        d[q["deck"]][q["sec"]] += 1
for k in sorted(proto.DECKS):
    pdf = os.path.join(slss.SLIDES, k + ".pdf")
    out = os.path.join(slss.ROOT, "out", "SORU_%s.pdf" % k)
    mb = "%5.1f MB" % (os.path.getsize(out) / 1e6) if os.path.exists(out) else "   -   "
    print("%-15s full %3d  deneme %3d  slayt %s  kitap %s" % (
        k, d[k]["full"], d[k]["practice"], "var" if os.path.exists(pdf) else "YOK", mb))
