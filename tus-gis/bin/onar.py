#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""İpucu onarımı: doğruluğu kapıdan geçmiş ama doğru şıkkı belirgin uzun olan (_part) sorularda kök ve doğru şık
AYNEN kalır; 4 çeldirici aynı türden, benzer uzunlukta ve slayta göre açıkça yanlış olacak şekilde yeniden yazılır.
Yeni hâli yine dogrula.verify'dan (iki kör hakem) geçmezse orijinal korunur.
Kullanım: python3 -I bin/onar.py <deste>... [--limit N] [--kuru]"""
import os, sys, json, glob, re, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gensoru as G
import dogrula as D

PROMPT = """Sen TUS soru editörüsün. Aşağıdaki sorularda doğru şık diğerlerinden belirgin uzun; öğrenci uzunluktan tahmin edebiliyor.
Her soru için KÖKÜ ve DOĞRU ŞIKKI KESİNLİKLE DEĞİŞTİRME. Yalnız 4 çeldiriciyi yeniden yaz:
- doğru şıkla aynı türden (aynı kategori/yapı), uzunluğu doğru şıkkın %80-%110'u kadar,
- SLAYT METNİNE göre açıkça YANLIŞ (slayttaki başka bir yapıya/kavrama ait bilgi olabilir), kısmen doğru olmasın,
- "hepsi/hiçbiri" yok, doğru şıkkı ele veren kelime tekrarı yok.
"x": her çeldirici için neden yanlış olduğunu slayta dayanarak 1-2 cümle yaz. "trap" eski çeldiriciye atıf yapıyorsa güncelle.
SADECE JSON dizi: [{{"id":1,"celdiriciler":["...","...","...","..."],"x":["...","...","...","..."],"trap":"..."}}]

SLAYT METNİ:
{ctx}

SORULAR:
{qs}"""


def onar_grup(part, pages, ctx, log):
    qtxt = "\n\n".join(f"{j}. KÖK: {q['stem']}\nDOĞRU ŞIK: {D.opt(q['o']['ABCDE'.index(q['a'])])}\n"
                       f"ESKİ ÇELDİRİCİLER: " + " | ".join(D.opt(t) for k, t in enumerate(q["o"]) if "ABCDE"[k] != q["a"])
                       + f"\nTRAP: {q.get('trap', '')}" for j, q in enumerate(part, 1))
    try:
        res = G.parse_json_array(G.call_gemini(PROMPT.format(ctx=ctx, qs=qtxt)))
    except Exception as e:
        log(f"  ⚠️ yazar: {str(e)[:80]}"); return {}
    out = {}
    for r in res:
        try: j = int(r.get("id", 0))
        except Exception: continue
        if not 1 <= j <= len(part): continue
        q = part[j - 1]
        cel, xs = r.get("celdiriciler") or [], r.get("x") or []
        if len(cel) != 4 or len(xs) != 4: continue
        ai = "ABCDE".index(q["a"])
        pref = bool(D.LETTER.match(str(q["o"][0])))
        texts = [str(c).strip() for c in cel]
        texts.insert(ai, D.opt(q["o"][ai]))
        o = [f"{'ABCDE'[k]}) {t}" if pref else t for k, t in enumerate(texts)]
        x = {L: str(v).strip() for L, v in zip([L for L in "ABCDE" if L != q["a"]], xs)}
        nq = dict(q, o=o, x=x)
        if r.get("trap"): nq["trap"] = str(r["trap"]).strip()
        if D.uzun_ipucu(nq) or len({D.fold(D.opt(t)) for t in o}) != 5: continue
        out[id(q)] = nq
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("desteler", nargs="+")
    ap.add_argument("--limit", type=int, default=200)
    ap.add_argument("--kuru", action="store_true", help="dosyaya yazma, örnek göster")
    a = ap.parse_args()
    cache = D.load_cache()
    budget, T, OK = a.limit, 0, 0
    for deck in a.desteler:
        if budget <= 0: break
        files = sorted(glob.glob(os.path.join(G.ROOT, "qb", "proto", f"{deck}_part*.json")))
        pages = None
        for fn in files:
            qs = json.load(open(fn, encoding="utf-8"))
            aday = [q for q in qs if (cache.get(D.qkey(q)) or {}).get("ok") and cache[D.qkey(q)].get("uzun")
                    and not cache[D.qkey(q)].get("onarim")][:budget]
            if not aday: continue
            pages = pages or G.slide_text(deck)
            yeni = {}
            for ctx, part in D._chunks(aday, pages):
                yeni.update(onar_grup(part, pages, ctx, print))
            adaylar = list(yeni.values())
            gecen = {id(q) for q in D.verify(adaylar, deck, pages, cache, log=print)}
            degisti = False
            for k, q in enumerate(qs):
                if id(q) not in {id(x) for x in aday}: continue
                nq = yeni.get(id(q))
                if nq is not None and id(nq) in gecen:
                    if a.kuru and OK < 2:
                        print("ESKİ:", [D.opt(t)[:50] for t in q["o"]], "\nYENİ:", [D.opt(t)[:50] for t in nq["o"]])
                    qs[k] = nq; degisti = True; OK += 1
                else:
                    cache[D.qkey(q)]["onarim"] = "olmadı"
            T += len(aday); budget -= len(aday)
            if degisti and not a.kuru:
                json.dump(qs, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            if not a.kuru: D.save_cache(cache)
            if budget <= 0: break
    print(f"ONARIM: {T} aday, {OK} onarıldı (kapıdan geçti), {T - OK} orijinal kaldı")


if __name__ == "__main__":
    main()
