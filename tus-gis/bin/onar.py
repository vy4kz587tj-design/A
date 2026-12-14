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
- GERÇEKÇİ: slayttaki BAŞKA gerçek yapı/terim/değerlerden kur (öğrencinin karıştırabileceği yakın kavram);
  uydurma/absürt ifade YOK (slaytta geçmeyen terim, organa imkânsız renk vb.). Slayt dışı kelime kullanırsan şık reddedilir.
- "hepsi/hiçbiri" yok, doğru şıkkı ele veren kelime tekrarı yok.
"x": her çeldirici için neden yanlış olduğunu slayta dayanarak 1-2 cümle yaz. "trap" eski çeldiriciye atıf yapıyorsa güncelle.
SADECE JSON dizi: [{{"id":1,"celdiriciler":["...","...","...","..."],"x":["...","...","...","..."],"trap":"..."}}]

SLAYT METNİ:
{ctx}

SORULAR:
{qs}"""


KELIME = re.compile(r"[a-zçğıöşüâîû]{4,}")
BOS = set("veya daha olan olarak için gibi kadar sadece yalnız yalnızca değil fazla ancak sonra önce "
          "arasında birlikte tarafından şeklinde olur bulunur bulunan".split())
SAY = {"sozluk": 0}


def sozluk(pages):
    """Destenin slayt sözlüğü: kelimelerin ilk 5 harfi (Türkçe ekleri tolere eder)."""
    return {t[:5] for t in KELIME.findall(D.fold(" ".join(pages.values())))}


def slaytta(text, voc):
    """Çeldiricinin içerik kelimelerinin en az yarısı destede geçmeli (uydurma terim/renk engeli)."""
    ts = [t for t in KELIME.findall(D.fold(text)) if t not in BOS]
    return not ts or sum(t[:5] in voc for t in ts) / len(ts) >= 0.5


def onar_grup(part, voc, ctx, log, denendi):
    qtxt = "\n\n".join(f"{j}. KÖK: {q['stem']}\nDOĞRU ŞIK: {D.opt(q['o']['ABCDE'.index(q['a'])])}\n"
                       f"ESKİ ÇELDİRİCİLER: " + " | ".join(D.opt(t) for k, t in enumerate(q["o"]) if "ABCDE"[k] != q["a"])
                       + f"\nTRAP: {q.get('trap', '')}" for j, q in enumerate(part, 1))
    try:
        res = G.parse_json_array(G.call_gemini(PROMPT.format(ctx=ctx, qs=qtxt)))
    except Exception as e:
        log(f"  ⚠️ yazar: {str(e)[:80]}"); return {}   # yazar yanıtsız → "denendi" sayılmaz, sonra yeniden denenir
    out = {}
    for r in res:
        try: j = int(r.get("id", 0))
        except Exception: continue
        if not 1 <= j <= len(part): continue
        q = part[j - 1]
        denendi.add(id(q))
        cel, xs = r.get("celdiriciler") or [], r.get("x") or []
        if len(cel) != 4 or len(xs) != 4: continue
        ai = "ABCDE".index(q["a"])
        pref = bool(D.LETTER.match(str(q["o"][0])))
        texts = [str(c).strip() for c in cel]
        if not all(slaytta(t, voc) for t in texts):
            SAY["sozluk"] += 1; continue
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
            if not pages:
                pages = G.slide_text(deck); voc = sozluk(pages)
            yeni, denendi = {}, set()
            for ctx, part in D._chunks(aday, pages):
                yeni.update(onar_grup(part, voc, ctx, print, denendi))
            adaylar = list(yeni.values())
            gecen = {id(q) for q in D.verify(adaylar, deck, pages, cache, log=print)}
            degisti, aday_id = False, {id(x) for x in aday}
            for k, q in enumerate(qs):
                if id(q) not in aday_id: continue
                nq = yeni.get(id(q))
                if nq is not None and id(nq) in gecen:
                    if a.kuru and OK < 2:
                        print("ESKİ:", [D.opt(t)[:50] for t in q["o"]], "\nYENİ:", [D.opt(t)[:50] for t in nq["o"]])
                    qs[k] = nq; degisti = True; OK += 1
                elif id(q) not in denendi or (nq is not None and D.qkey(nq) not in cache):
                    pass   # yazar ya da hakem yanıt vermedi (kota) → işaretleme, sonraki gece yeniden dene
                else:
                    cache[D.qkey(q)]["onarim"] = "olmadı"
            T += len(aday); budget -= len(aday)
            if degisti and not a.kuru:
                json.dump(qs, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            if not a.kuru: D.save_cache(cache)
            if budget <= 0: break
    print(f"ONARIM: {T} aday, {OK} onarıldı (kapıdan geçti), {T - OK} orijinal kaldı "
          f"({SAY['sozluk']} öneri slayt dışı kelime yüzünden reddedildi)")


if __name__ == "__main__":
    main()
