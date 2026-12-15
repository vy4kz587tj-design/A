#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Çıkmış TUS (qb/all_tt.json) + banka (qb/bank_cand.json) sorularını destelere ekler; YALNIZ slaytta karşılığı olanlar.
1) Eşleme (API'siz): kök + doğru şıktaki nadir slayt terimleri en çok hangi deste sayfasında; doğru şıkkın
   kelimelerinin çoğu o sayfada geçmeli.
2) Gemini: OCR yazımını düzeltir (anlam, şık sırası, cevap AYNI), hl'yi slayttan birebir alır, why/x/akilda yazar;
   slayt cevabı desteklemiyorsa atlar. Düzeltilmiş metin aslına benzemiyorsa soru alınmaz.
3) dogrula kapısı (iki kör hakem + kanıt). Geçen → qb/proto/<deste>_bankK1.json (tag tus|banka, src kaynak);
   deste 200 full'a kadar full, sonra 150 practice'e kadar practice.
Kullanım: python3 -I bin/banka_deste.py [deste...] [--say] [--limit N]"""
import os, sys, re, json, glob, math, argparse, collections, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gensoru as G
import dogrula as D

ROOT = G.ROOT
DURUM = os.path.join(ROOT, "qb", "_banka_islenen.json")
DERS = {"AN": ("an_",), "BK": ("bk_",), "FZ": ("fz_",), "HE": ("hi_",), "FHE": ("fz_", "hi_")}
W = re.compile(r"[a-zçğıöşüâîû]{5,}")
HEDEF = {"full": 200, "practice": 150}

PROMPT = """Sen TUS soru editörüsün. Aşağıda GERÇEK çıkmış/banka soruları var (OCR'dan; bitişik ya da bozuk yazım olabilir).
Her soru için:
- "stem" ve "o": YALNIZ yazım/boşluk/OCR hatasını düzelt; anlamı, şık sırasını ve doğru cevabı ASLA değiştirme; şık harfi yazma.
- "hl": SLAYT METNİNDEN doğru cevabı destekleyen ifadeyi BİREBİR kopyala (en çok 25 kelime).
- "why": doğru cevabın gerekçesi, 1-2 cümle, yalnız slayttaki bilgiyle.
- "x": her YANLIŞ şık harfi için neden yanlış olduğu (slayta dayanarak, kısa).
- "akilda": tek cümle akılda kalsın. "trap": varsa sık yapılan hata.
- Doğru cevap slayt metniyle DESTEKLENMİYORSA ya da soru resim/şekil/tablo gerektiriyorsa yalnız {{"id":n,"atla":true}} yaz.
SADECE JSON dizi: [{{"id":1,"stem":"...","o":["...","...","...","...","..."],"hl":"...","why":"...","x":{{"A":"..."}},"akilda":"...","trap":"..."}}]

SLAYT METNİ:
{ctx}

SORULAR:
{qs}"""


def anahtar(t): return t[:6]


def baslik(s):
    return " ".join(("İ" + w[1:] if w[:1] == "i" else w[:1].upper() + w[1:]) for w in s.replace("_", " ").split())


def kaynaklar():
    out = []
    for q in json.load(open(os.path.join(ROOT, "qb", "all_tt.json"), encoding="utf-8")):
        if q.get("img") in (True, "True"): continue
        out.append(dict(id="tus:" + q["id"], stem=q["stem"], o=q["o"], a=q["a"], tag="tus", ders=q.get("ders"), exp="",
                        src="TUS " + baslik(str(q.get("exam", ""))) + f" #{q.get('n', '')}"))
    for q in json.load(open(os.path.join(ROOT, "qb", "bank_cand.json"), encoding="utf-8")):
        out.append(dict(id="banka:" + q["id"], stem=q["stem"], o=q["o"], a=q["a"], tag="banka", ders=q.get("subj"),
                        exp=q.get("exp", ""), src=str(q.get("bank", "banka"))))
    return [q for q in out if isinstance(q["o"], list) and len(q["o"]) == 5 and q["a"] in list("ABCDE")]


def esle(adaylar, desteler):
    """her aday → (deste, sayfa) ya da yok"""
    P = {(d, p): {anahtar(w) for w in W.findall(D.fold(t))} for d in desteler for p, t in G.slide_text(d).items()}
    inv = collections.defaultdict(list)
    for k, ws in P.items():
        for w in ws: inv[w].append(k)
    N = max(1, len(P))
    out = {}
    for q in adaylar:
        izin = DERS.get(q["ders"])
        dogru = {anahtar(w) for w in W.findall(D.fold(D.opt(q["o"]["ABCDE".index(q["a"])])))}
        kel = {anahtar(w) for w in W.findall(D.fold(q["stem"]))} | dogru
        puan = collections.Counter()
        for w in kel:
            if 0 < len(inv.get(w, ())) <= N // 4:
                idf = math.log(N / len(inv[w]))
                for k in inv[w]:
                    if not izin or k[0].startswith(izin): puan[k] += idf
        for k, s in puan.most_common(3):
            if s < 10: break
            if not dogru or len(dogru & P[k]) / len(dogru) >= 0.6:
                out[q["id"]] = k; break
    return out


def benzer(a, b, esik=0.75):
    f = lambda s: re.sub(r"\W+", "", D.fold(D.opt(s)))
    return difflib.SequenceMatcher(None, f(a), f(b)).ratio() >= esik


def sayac(deck):
    qs = [q for f in glob.glob(os.path.join(ROOT, "qb", "proto", f"{deck}_*.json"))
          if re.match(rf"{re.escape(deck)}_(part|bank)", os.path.basename(f)) for q in json.load(open(f, encoding="utf-8"))]
    # tekrar kontrolü yalnız gerçek kaynaklı sorularla: üretilmiş benzer soru var diye çıkmış TUS/banka sorusu atlanmasın
    return collections.Counter(q.get("sec", "full") for q in qs), [D._tok(q.get("stem", "")) for q in qs if q.get("tag") in ("tus", "banka", "fakulte")]


def isle(deck, grup, pages, cache, durum, log):
    sec_say, eski = sayac(deck)
    # kullanıcı (15.12): "çıkmış TUS sorularına iyice bak" → gerçek sorular için kapasite sınırı yok (kapı yine slayt şartı arar)
    yeni, aday_q = [], {}
    for p in sorted({q["p"] for q in grup}):
        part = [q for q in grup if q["p"] == p]
        for i in range(0, len(part), 8):
            alt = part[i:i + 8]
            ctx = "\n".join(f"[SLAYT {k}] {pages[k]}" for k in range(p - 1, p + 2) if k in pages)[:7000]
            qtxt = "\n\n".join(f"{j}. KÖK: {q['stem']}\n" + "\n".join(f"{'ABCDE'[k]}) {t}" for k, t in enumerate(q["o"]))
                               + f"\nDOĞRU: {q['a']}" + (f"\nKAYNAK AÇIKLAMA: {q['exp'][:400]}" if q["exp"] else "")
                               for j, q in enumerate(alt, 1))
            try:
                res = G.parse_json_array(G.call_gemini(PROMPT.format(ctx=ctx, qs=qtxt)))
            except Exception as e:
                log(f"  ⚠️ yazar: {str(e)[:80]}"); continue
            for r in res:
                try: q = alt[int(r.get("id", 0)) - 1]
                except Exception: continue
                if r.get("atla"):
                    durum[q["id"]] = "slayt desteklemiyor"; continue
                o = [str(t).strip() for t in (r.get("o") or [])]
                if len(o) != 5 or not benzer(q["stem"], r.get("stem", ""), 0.7) or not all(benzer(a, b) for a, b in zip(q["o"], o)):
                    durum[q["id"]] = "düzeltme aslına benzemiyor"; continue
                nq = dict(deck=deck, sec="full", stem=str(r["stem"]).strip(), o=o, a=q["a"], src=q["src"], tag=q["tag"],
                          why=str(r.get("why", "")).strip(), x={k: str(v) for k, v in (r.get("x") or {}).items()},
                          trap=str(r.get("trap", "")).strip(), p=q["p"], hl=str(r.get("hl", "")).strip(),
                          akilda=str(r.get("akilda", "")).strip())
                t = D._tok(nq["stem"])
                if t and any(len(t & u) / len(t | u) >= 0.62 for u in eski if u):
                    durum[q["id"]] = "destede benzeri var"; continue
                eski.append(t); yeni.append(nq); aday_q[id(nq)] = q
    gecen = {id(q) for q in D.verify(yeni, deck, pages, cache, log=log)} if yeni else set()
    ekle = []
    for nq in yeni:
        q = aday_q[id(nq)]
        if id(nq) in gecen:
            nq["sec"] = "full"; sec_say["full"] += 1; ekle.append(nq); durum[q["id"]] = "eklendi"
        elif D.qkey(nq) in cache:
            durum[q["id"]] = "kapıdan geçmedi: " + str(cache[D.qkey(nq)].get("neden", ""))[:80]
    if ekle:
        import fcntl
        fn = os.path.join(ROOT, "qb", "proto", f"{deck}_bankK1.json")
        with open(os.path.join(ROOT, ".kilit_json"), "a") as k:   # kısa yazma kilidi (sik_aciklama ile aynı dosya)
            fcntl.flock(k, fcntl.LOCK_EX)
            eskiler = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else []
            tmp = fn + ".tmp"; json.dump(eskiler + ekle, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=2); os.replace(tmp, fn)
    return len(ekle)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("desteler", nargs="*")
    ap.add_argument("--say", action="store_true", help="API'siz: deste başına eşleşen aday sayısı")
    ap.add_argument("--limit", type=int, default=300, help="bu çalıştırmada en fazla N aday işle")
    a = ap.parse_args()
    desteler = [d for d in (a.desteler or sorted({re.sub(r"_(part|bank).*", "", os.path.basename(f))
                for f in glob.glob(os.path.join(ROOT, "qb", "proto", "*.json"))}))
                if os.path.exists(os.path.join(ROOT, "slides", f"{d}.pdf"))]
    durum = json.load(open(DURUM, encoding="utf-8")) if os.path.exists(DURUM) else {}
    adaylar = [q for q in kaynaklar() if q["id"] not in durum]
    es = esle(adaylar, desteler)
    by = collections.defaultdict(list)
    for q in adaylar:
        if q["id"] in es: q["p"] = es[q["id"]][1]; by[es[q["id"]][0]].append(q)
    if a.say:
        print(" ".join(f"{d}:{len(by[d])}" for d in desteler if by[d]), f"| toplam {sum(map(len, by.values()))}/{len(adaylar)}")
        return
    if all(G.kota_bitti(m) for m in G.WRITERS):
        print("BANKA: yazar modellerin günlük kotası bitti, atlandı"); return
    cache, budget, T = D.load_cache(), a.limit, 0
    for d in desteler:
        if budget <= 0: break
        if not by[d]: continue
        grup = by[d][:budget]; budget -= len(grup)
        n = isle(d, grup, G.slide_text(d), cache, durum, print)
        T += n; D.save_cache(cache)
        json.dump(durum, open(DURUM, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        print(f"{d}: +{n} çıkmış/banka sorusu")
    print(f"BANKA: {T} soru eklendi")


if __name__ == "__main__":
    main()
