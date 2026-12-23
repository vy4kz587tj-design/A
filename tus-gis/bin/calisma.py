#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Claude'un açıklamaları kendisinin yazması için çalışma kâğıdı (kullanıcı 15.12: "repoları durdur, sen kendin hazırla").
  python3 -I bin/calisma.py <deste> [--bas N] [--adet M]
Çıktı: sıra no, sayfa, kök, şıklar (doğru şık *), cevabın geçebileceği slayt cümleleri K1..K5 (tüm destede aranır).
Dizin qb/_calisma/<deste>.json → bin/uygula.py cevapları bu sıra numaralarıyla soruya yazar.
Fakülte (Arel) soruları ve Claude'un yazdıkları (av=2) listelenmez."""
import os, sys, json, glob, re, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aciklama as A

ap = argparse.ArgumentParser()
ap.add_argument("deste"); ap.add_argument("--bas", type=int, default=1); ap.add_argument("--adet", type=int, default=40)
a = ap.parse_args(); d = a.deste
qs = []
for fn in sorted(glob.glob(os.path.join(A.ROOT, "qb", "proto", "*.json"))):
    for q in json.load(open(fn, encoding="utf-8")):
        if (q.get("deck") == d and q.get("sec") == "full" and len(q.get("o", [])) == 5 and q.get("a") in list("ABCDE")
                and not str(q.get("src", "")).startswith("Arel") and int(q.get("av", 0)) < 2):
            qs.append((fn, q))
# kitaptaki tekrar ayıklamasıyla aynı: aynı kök bir kez
seen, uniq = set(), []
for fn, q in qs:
    k = A.slss.fold(re.sub(r"\W", "", q["stem"]))[:90]
    if k not in seen: seen.add(k); uniq.append((fn, q))
uniq.sort(key=lambda t: int(t[1].get("p") or 0))
os.makedirs(os.path.join(A.ROOT, "qb", "_calisma"), exist_ok=True)
ix = os.path.join(A.ROOT, "qb", "_calisma", d + ".json")
C = A.cumleler(d); idf = A.idf_tablo(C)
dizin = []
for fn, q in uniq:
    ad = A.adaylar(q, C, idf, k=5)
    dizin.append({"fn": fn, "stem": q["stem"], "o": q["o"], "a": q["a"], "k": [[C[i][0], C[i][1]] for i in ad]})
json.dump(dizin, open(ix, "w", encoding="utf-8"), ensure_ascii=False)
print(f"{d}: {len(dizin)} soru (yazılacak)")
for n, e in enumerate(dizin[a.bas - 1: a.bas - 1 + a.adet], a.bas):
    o = " | ".join(f"{'ABCDE'[k]}{'*' if 'ABCDE'[k] == e['a'] else ''}) {A.temiz(t)}" for k, t in enumerate(e["o"]))
    print(f"#{n} {e['stem']}\n  {o}")
    for m, (p, t) in enumerate(e["k"], 1): print(f"  K{m} s{p}: {t[:170]}")
