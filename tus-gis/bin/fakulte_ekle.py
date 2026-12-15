#!/usr/bin/env python3
"""Arel fakülte çıkmışlarını desteye ekler (kullanıcı 15.12: "çıkmış soruların hepsini ekle").
Kaynak: sol/exam/k3_*.py (20.12.2024 GİS Kurul 3 sınavı; açıklama + şık açıklamaları + akılda kalsın).
Cevabın geçtiği slayt cümlesi bulunursa p/hl (SS'li), bulunamazsa p=0 (SS'siz, yanlış yer göstermez).
Zaten olanlar (kök benzerliği) atlanır. Çıktı: qb/proto/<deste>_bankArel.json
Kullanım: python3 -I bin/fakulte_ekle.py [--kuru]"""
import os, sys, re, json, glob, ast, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slss

ROOT = slss.ROOT; PROTO = os.path.join(ROOT, "qb", "proto")
PFX = {"AN": "an_", "HE": "hi_", "BK": "bk_", "FZ": "fz_", "MB": "mb_", "PN": "fz_"}
NEG = re.compile(r"degil|yanlis|yoktur|olamaz|beklenmez|disinda|haric|bulunmaz|gorulmez|icermez")
RESIM = re.compile(r"resimde|sekilde|goruntude|okla gosterilen|isaretli yapi")
# sınavdaki ders kodu -> deste (slaytı olmayan desteler de olur: SS'siz girer, Arel kitabında görünür)
KOD = {"k_an_agiz": "an_agiz", "k_an_bagirsak": "an_bagirsak", "k_an_inguinal": "an_karin", "k_an_karin_arter": "an_arter",
       "k_an_pharynx": "an_pharynx", "k_an_tukuruk": "an_agiz", "k_bk_amino": "bk_protein", "k_bk_glikojen": "bk_karb",
       "k_bk_kh": "bk_karb", "k_bk_lipit": "bk_lipit", "k_bk_lipojenez": "bk_lipit", "k_bk_uronik": "bk_karb",
       "k_em_sindirim": "hi_gelisim", "k_fz_pankreas": "fz_salgi", "k_hi_kc": "hi_kcsafra", "k_hi_ozofagus_mide": "hi_ozmide",
       "k_hi_tukuruk": "hi_tukpank", "k_mb_anaerop_spor": "mb_sporlu", "k_fz_org": "fz_beslenme"}
GECERLI = set(re.findall(r'^\s*"([a-z]{2}_[a-z_]+)"\s*:', open(os.path.join(ROOT, "bin", "proto.py"), encoding="utf-8").read(), re.M))

def liste(v):
    return v if isinstance(v, list) else ast.literal_eval(v)

def kaynak():
    for f in sorted(glob.glob(os.path.join(ROOT, "sol", "exam", "k3_*.py"))):
        sp = importlib.util.spec_from_file_location("k3", f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        for v in m.SOL.values(): yield v

def ara(desteler, ans, stem, extra):
    """en iyi (skor, sa, ss, deste, sayfa, cümle)"""
    ka, ks, ke = slss._tk(ans), slss._tk(stem), slss._tk(extra)
    top = (0, 0, 0, None, 0, "")
    for d in desteler:
        for i, (pw, ph, ws) in enumerate(slss.words(d), 1):
            for s in slss._sentences(ws):
                T = slss._tk(" ".join(w["text"] for w in s))
                if not T: continue
                sa = slss._hit(ka, T) / len(ka) if ka else 0
                ss = slss._hit(ks, T) / len(ks) if ks else 0
                se = slss._hit(ke, T) / len(ke) if ke else 0
                sc = sa + 0.5 * ss + 0.4 * se
                if sc > top[0]: top = (sc, sa, max(ss, se), d, i, " ".join(w["text"] for w in s))
    return top

def main():
    kuru = "--kuru" in sys.argv
    # yalnız fakülte sorularıyla karşılaştır: üretilmiş benzer soru var diye gerçek sınav sorusu atlanmasın
    var = [slss._tk(q.get("stem", "")) for f in glob.glob(os.path.join(PROTO, "*.json")) for q in json.load(open(f, encoding="utf-8")) if str(q.get("src", "")).startswith("Arel")]
    yeni, ss_li = {}, 0
    for v in kaynak():
        t = slss._tk(v["q"])
        if t and any(len(t & u) / len(t | u) >= 0.6 for u in var if u): continue
        o = liste(v["o"]); oe = liste(v.get("oe") or [""] * 5); a = v["a"]
        ai = "ABCDE".index(a) if a in list("ABCDE") else 0
        if RESIM.search(slss.fold(v["q"])): print("atla (resimli):", v["q"][:60]); continue
        kd = v.get("d") or ""; hedef = KOD.get(kd) or (kd[2:] if kd.startswith("k_") else "")
        if hedef not in GECERLI: hedef = ""   # bilinmeyen kod (ör. k_hi_agiz) → slaytta ara
        var_sl = os.path.exists(os.path.join(ROOT, "slides", hedef + ".pdf"))
        desteler = [hedef] if var_sl else [os.path.basename(x)[:-4] for x in sorted(glob.glob(os.path.join(ROOT, "slides", PFX.get(v["sec"], "") + "*.pdf")))]
        sc, sa, ss, d, p, hl = ara(desteler, o[ai], v["q"], v.get("f", ""))
        neg = bool(NEG.search(slss.fold(v["q"])))
        # sıkı eşik: emin değilsen SS koyma (kullanıcı: "alakasız yeri gösterme"); kod destesi yoksa ve emin değilsen kod destesine yaz
        emin = (sa >= 0.6 and ss >= 0.3 and sc >= 0.9) or (neg and ss >= 0.6 and sc >= 0.7)
        if not var_sl and not emin and hedef: d = hedef
        if not emin: p, hl = 0, ""
        else: ss_li += 1
        rec = {"deck": d, "sec": "full", "stem": v["q"], "o": o, "a": a, "src": f"Arel çıkmış – 24-25 · S{v['n']}",
               "tag": "fakulte", "why": v.get("exp", ""), "x": {L: oe[i] for i, L in enumerate("ABCDE") if i != ai and i < len(oe) and oe[i]},
               "p": str(p), "hl": hl, "akilda": v.get("kod", "")}
        yeni.setdefault(d, []).append(rec); var.append(t)
        print(f"{'SS ' if p else '-- '}{d} s{p} | {v['q'][:55]} | {hl[:60]}")
    for d, qs in yeni.items():
        fn = os.path.join(PROTO, f"{d}_bankArel.json")
        eski = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else []
        if not kuru: json.dump(eski + qs, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"EKLENEN {sum(map(len, yeni.values()))} (SS'li {ss_li}) → {', '.join(f'{d}:{len(q)}' for d, q in yeni.items())}")

if __name__ == "__main__":
    main()
