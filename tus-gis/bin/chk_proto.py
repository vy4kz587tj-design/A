# -*- coding: utf-8 -*-
"""Soru JSON doğrulayıcı. Kullanım: python3 -I bin/chk_proto.py qb/proto/<dosya>.json [...]
Şema, şık sayısı, cevap harfi ve hl ifadesinin slayt sayfasında bulunup bulunmadığını kontrol eder."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slss

bad = tot = 0
for fn in sys.argv[1:]:
    qs = json.load(open(fn, encoding="utf-8"))
    for i, q in enumerate(qs, 1):
        tot += 1; err = []
        for k in ("stem", "o", "a", "deck", "p", "hl", "why", "sec"):
            if k not in q: err.append("eksik:" + k)
        if len(q.get("o", [])) != 5: err.append("şık!=5")
        if q.get("a") not in list("ABCDE"): err.append("cevap")
        if q.get("sec") not in ("full", "practice"): err.append("sec")
        if not err and not os.path.exists(os.path.join(slss.SLIDES, q["deck"] + ".pdf")): err.append("deck yok")
        if not err:
            sc, pg = slss.locate(q["deck"], int(q["p"]), q["hl"])
            if sc < 0.6: err.append(f"hl bulunamadı (en iyi {sc:.2f} s.{pg})")
            elif pg != int(q["p"]): err.append(f"hl başka sayfada: p={pg} olmalı")
        if err:
            bad += 1; print(f"{os.path.basename(fn)} #{i}: {'; '.join(err)} | {q.get('stem','')[:60]}")
print(f"TOPLAM {tot} soru, sorunlu {bad}")
