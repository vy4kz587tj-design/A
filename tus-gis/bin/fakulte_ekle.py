#!/usr/bin/env python3
"""Arel fakülte çıkmışlarını desteye ekler (kullanıcı 15.12: "çıkmış soruların hepsini ekle").
Kaynak: sol/exam/k3_*.py (24-25) + sol/exam/arel_*.py (21-22, 22-23, 23-24; modülde ETIKET); açıklama + şık açıklamaları + akılda kalsın.
Cevabın geçtiği slayt cümlesi bulunursa p/hl (SS'li), bulunamazsa p=0 (SS'siz, yanlış yer göstermez).
Zaten olanlar atlanır: kök VE doğru şık benzerse (aynı kök, farklı cevap = farklı soru). Çıktı: qb/proto/<deste>_bankArel.json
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

KONUSUZ = {"mb_imm", "mb_para", "mb_viro"}   # slaytı olan hiçbir destede işlenmeyen konular: SS arama, Arel kitabına SS'siz gir

def kaynak():
    for f in sorted(glob.glob(os.path.join(ROOT, "sol", "exam", "k3_*.py"))) + sorted(glob.glob(os.path.join(ROOT, "sol", "exam", "arel_*.py"))):
        sp = importlib.util.spec_from_file_location("k3", f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        for v in m.SOL.values(): yield getattr(m, "ETIKET", "Arel çıkmış – 24-25"), v

# elle bakıldı (15.12): bulunan slayt cümlesi cevabı göstermiyor → SS koyma (kullanıcı: "alakasız yeri gösterme")
SS_YOK = {("Arel çıkmış – 21-22", n) for n in (23, 25, 26, 28, 41, 46, 49, 53)} | {("Arel çıkmış – 22-23", n) for n in (20, 35, 42, 63)} | \
         {("Arel çıkmış – 23-24", n) for n in (1, 2, 3, 42, 44, 45, 46, 48, 49, 51, 57, 62)}
SINAV = re.compile(r"(\d\d-\d\d)\s*·?\s*S(\d+)")

def ayni(t, c, var):
    """kök Jaccard >= 0.6 VE doğru şık Jaccard >= 0.5 → aynı soru"""
    return any(len(t & u) / len(t | u) >= 0.6 and (not c or not w or len(c & w) / len(c | w) >= 0.5) for u, w in var if u)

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
    def dogru(q):
        o = q.get("o") or []; a = q.get("a", "")
        return slss._tk(o["ABCDE".index(a)]) if a in list("ABCDE") and "ABCDE".index(a) < len(o) else set()
    arel = [q for f in glob.glob(os.path.join(PROTO, "*.json")) for q in json.load(open(f, encoding="utf-8")) if str(q.get("src", "")).startswith("Arel")]
    var = [(slss._tk(q.get("stem", "")), dogru(q)) for q in arel]
    no = {(y, int(n)) for q in arel for y, n in SINAV.findall(q["src"])}   # aynı sınavın aynı numarası zaten var

    yeni, ss_li = {}, 0
    for etiket, v in kaynak():
        t = slss._tk(v["q"])
        o = liste(v["o"]); oe = liste(v.get("oe") or [""] * 5); a = v["a"]
        ai = "ABCDE".index(a) if a in list("ABCDE") else 0
        c = slss._tk(o[ai])
        if (etiket[-5:], v["n"]) in no or (t and ayni(t, c, var)): continue
        if RESIM.search(slss.fold(v["q"])): print("atla (resimli):", v["q"][:60]); continue
        kd = v.get("d") or ""; hedef = KOD.get(kd) or (kd[2:] if kd.startswith("k_") else "")
        if hedef not in GECERLI: hedef = ""   # bilinmeyen kod (ör. k_hi_agiz) → slaytta ara
        var_sl = os.path.exists(os.path.join(ROOT, "slides", hedef + ".pdf"))
        desteler = [hedef] if var_sl else [] if hedef in KONUSUZ else [os.path.basename(x)[:-4] for x in sorted(glob.glob(os.path.join(ROOT, "slides", PFX.get(v["sec"], "") + "*.pdf")))]
        sc, sa, ss, d, p, hl = ara(desteler, o[ai], v["q"], v.get("f", ""))
        neg = bool(NEG.search(slss.fold(v["q"])))
        # sıkı eşik: emin değilsen SS koyma (kullanıcı: "alakasız yeri gösterme"); kod destesi yoksa ve emin değilsen kod destesine yaz
        emin = ((sa >= 0.6 and ss >= 0.3 and sc >= 0.9) or (neg and ss >= 0.6 and sc >= 0.7)) and (etiket, v["n"]) not in SS_YOK
        if not var_sl and not emin and hedef: d = hedef
        if not emin: p, hl = 0, ""
        else: ss_li += 1
        rec = {"deck": d, "sec": "full", "stem": v["q"], "o": o, "a": a, "src": f"{etiket} · S{v['n']}{v.get('ek', '')}",
               "tag": "fakulte", "why": v.get("exp", ""), "x": {L: oe[i] for i, L in enumerate("ABCDE") if i != ai and i < len(oe) and oe[i]},
               "p": str(p), "hl": hl, "akilda": v.get("kod", "")}
        yeni.setdefault(d, []).append(rec); var.append((t, c))
        print(f"{'SS ' if p else '-- '}{d} s{p} | {v['q'][:55]} | {hl[:60]}")
    for d, qs in yeni.items():
        fn = os.path.join(PROTO, f"{d}_bankArel.json")
        eski = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else []
        if not kuru: json.dump(eski + qs, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"EKLENEN {sum(map(len, yeni.values()))} (SS'li {ss_li}) → {', '.join(f'{d}:{len(q)}' for d, q in yeni.items())}")

if __name__ == "__main__":
    main()
