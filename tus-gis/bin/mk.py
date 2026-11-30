# -*- coding: utf-8 -*-
"""sol/<ders>.py (çözümler) + q/temel.json (soru metni/şık/anahtar) → sol_<ders>.json → tus.py ile PDF"""
import sys, os, json, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = {"anatomi": ("01", "Anatomi"), "histoloji": ("02", "Histoloji - Embriyoloji"), "fizyoloji": ("03", "Fizyoloji"),
         "biyokimya": ("04", "Biyokimya"), "mikrobiyoloji": ("05", "Mikrobiyoloji"), "patoloji": ("06", "Patoloji"),
         "farmakoloji": ("07", "Farmakoloji")}
ASCII = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")

def make(code):
    sp = importlib.util.spec_from_file_location("sol_" + code, os.path.join(ROOT, "sol", code + ".py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    Q = {q["n"]: q for q in json.load(open(os.path.join(ROOT, "q", "temel.json"))) if len(q["o"]) == 5 and q["a"]}
    qs = []
    for n in sorted(m.SOL):
        base, sol = Q[n], m.SOL[n]
        assert len(sol["oe"]) == 5, f"S{n}: 5 şık açıklaması gerekli"
        if "a" in sol: assert sol["a"] == base["a"], f"S{n}: anahtar {base['a']} ≠ çözüm {sol['a']}"
        qs.append(dict(n=n, q=base["q"], o=base["o"], a=base["a"], exp=sol["exp"], oe=sol["oe"],
                       kod=sol.get("kod"), ss=sol.get("ss"), schema=sol.get("schema")))
    no, name = NAMES[code]
    out = f"TUS 2026 Temel - {no} {name} - {len(qs)} soru (Meditus tarzi, ss li, sik sik cozum).pdf".translate(ASCII)
    S = dict(head="TUS 2026 TEMEL BİLİMLER", topic=name, out=out, qs=qs)
    json.dump(S, open(os.path.join(ROOT, f"sol_{code}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"sol_{code}.json: {len(qs)} soru → {out}")

if __name__ == "__main__":
    for c in sys.argv[1:]: make(c)
