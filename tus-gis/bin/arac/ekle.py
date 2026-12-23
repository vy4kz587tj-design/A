# -*- coding: utf-8 -*-
"""python3 -I ekle.py <kaynak.txt>  ->  '>>> deste | Bölüm' başlıkları altındaki blokları qb/soru/<deste>.txt'de o bölümün sonuna ekler."""
import sys, re, os
KOK = "/home/user/a/tus-gis/qb/soru/"
t = open(sys.argv[1], encoding="utf-8").read(); n = 0; plan = []
for bas, govde in re.findall(r"^>>> (.+?)\n(.*?)(?=^>>> |\Z)", t, re.S | re.M):
    d, _, b = [x.strip() for x in bas.partition("|")]; plan.append((d, b, govde.strip()))
D = {}
for d, b, g in plan:
    s = D.get(d) or open(KOK + d + ".txt", encoding="utf-8").read()
    m = list(re.finditer(r"^# %s\s*$" % re.escape(b), s, re.M))
    if len(m) != 1: raise SystemExit(f"HATA bölüm {len(m)} kez: {d} | {b}")
    for kok in re.findall(r"^(~.+)$", g, re.M):
        dg = lambda m, i: re.search(r"^\+ (.+)$", m[i:], re.M)[1].strip()
        if kok + "\n" in s and dg(s, s.index(kok + "\n")) == dg(g, g.index(kok + "\n")): raise SystemExit(f"HATA zaten var: {d} | {kok}")
    son = re.search(r"^# ", s[m[0].end():], re.M); k = m[0].end() + son.start() if son else len(s)
    s = s[:k].rstrip("\n") + "\n\n" + g + "\n\n" + s[k:]; D[d] = s.rstrip("\n") + "\n"; n += len(re.findall(r"^& ", g, re.M))
for d, s in D.items():
    y = KOK + d + ".txt"; open(y + ".g", "w", encoding="utf-8").write(s); os.replace(y + ".g", y)
print("eklenen", n, "soru,", len(D), "deste")
