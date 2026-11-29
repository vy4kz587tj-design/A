# -*- coding: utf-8 -*-
"""GİS ve Metabolizma kurulu — tek PDF (bölümlü). sol/gis.py + q/temel.json → SS'ler bağlanır → build_multi."""
import sys, os, json, importlib.util, re, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "bin"))
import tus

g_sp = importlib.util.spec_from_file_location("gis", os.path.join(ROOT, "sol", "gis.py"))
G = importlib.util.module_from_spec(g_sp); g_sp.loader.exec_module(G)
Q = {q["n"]: q for q in json.load(open(os.path.join(ROOT, "q", "temel.json"))) if len(q["o"]) == 5 and q["a"]}

# komite çıkmış eşleşmesi (arac.zip txt_keep): her sorunun kw'si geçmişte sorulmuş mu?
CIK = ""
cdir = os.path.join(ROOT, "arac", "txt_keep")
if os.path.isdir(cdir):
    for fn in os.listdir(cdir):
        if "GIS" in fn or "Kurul3" in fn:
            CIK += "\n" + open(os.path.join(cdir, fn), encoding="utf-8", errors="ignore").read()
CIKF = tus.fold(CIK)

def komite_flag(sol):
    for t, w in (sol.get("kw") or []):
        if w >= 3 and tus.fold(t) in CIKF:
            return "Bu konu komitede de çıktı"
    return None

def build():
    sections = []
    for title, nums in G.SECTIONS:
        qs = []
        for n in nums:
            base, sol = Q[n], G.SOL[n]
            q = dict(n=n, q=base["q"], o=base["o"], a=base["a"], exp=sol["exp"], oe=sol["oe"],
                     kod=sol.get("kod"), ss=sol.get("ss"), schema=sol.get("schema"), komite=komite_flag(sol))
            sk = q.get("ss")
            if sk:
                img, sc = tus.ss(sk["book"], sk["p"], sk["find"])
                if img:
                    sk["img"] = img
                else:
                    print(f"  S{n}: SS eşleşmedi ({sc:.2f}) — kaynak: {sk['book']} s{sk['p']}", flush=True)
                    if not q.get("schema"): q["ss"] = None  # şema yoksa SS'siz bırak
            qs.append(q)
        sections.append((title, qs))
    ntot = sum(len(q) for _, q in sections)
    out = f"GIS Komitesi - {ntot} soru cozumlu (Meditus tarzi, ss li) - TUS cikmislari.pdf"
    p = tus.build_multi("TUS 2026 TEMEL — GİS VE METABOLİZMA", "GİS ve Metabolizma kurulu", sections, out)
    print(p, f"{os.path.getsize(p)/1e6:.2f} MB")
    return p

if __name__ == "__main__":
    build()
