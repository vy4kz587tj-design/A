# -*- coding: utf-8 -*-
"""bank_cand.json içindeki sorulardan komite slaytında karşılığı olanları bul → qb/bank_slide.json
Aranan ifade: doğru şık (kısa ise) ya da sorudaki ardışık kelime çiftleri; sayfada ek bağlam terimi de aranır."""
import os, re, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "bin"))
import tus, mkbank

DECKS = {"AN": mkbank.BOOKSETS["AN"][0], "HE": mkbank.BOOKSETS["HE"][0], "FZ": mkbank.BOOKSETS["FZ"][0], "BK": mkbank.BOOKSETS["BK"][0]}
ALLD = [d for v in DECKS.values() for d in v]
STOP = set("asagidakilerden hangisi hangileri hastada hastanin olarak degildir yanlistir dogrudur ifadelerden ilgili yukaridaki seceneklerden bulunur bulunmaz gorulur gorulmez aittir "
           "yapilan muayenede sonucunda sirasinda ancak icin ile ve veya bir olan olusur olusan yaslarinda yasindaki kadin erkek hasta basvuruyor sikayetiyle".split())
_idx = {}


def page_texts(deck):
    if deck not in _idx:
        pages = tus.index_book(os.path.join(tus.BOOKS, deck + ".pdf"))
        _idx[deck] = [tus.fold(p) for p in pages]
    return _idx[deck]


_tok = {}


def page_tokens(deck):
    if deck not in _tok:
        _tok[deck] = [set(re.findall(r"[a-z0-9]{3,}", pg)) for pg in page_texts(deck)]
    return _tok[deck]


def fast_search(ph, group, top=6):
    ts = [t for t in re.findall(r"[a-z0-9]{3,}", tus.fold(ph))]
    if not ts: return []
    res = []
    for b in group:
        for i, tk in enumerate(page_tokens(b), 1):
            sc = sum(2 if len(t) >= 6 else 1 for t in ts if t in tk)
            if sc >= max(2, sum(2 if len(t) >= 6 else 1 for t in ts) * 0.7): res.append((sc, b, i))
    res.sort(key=lambda r: -r[0]); return res[:top]


def words(s): return [w for w in re.findall(r"[a-z0-9]{3,}", tus.fold(s))]


def phrases(q):
    ai = "ABCDE".index(q["a"]) if q["a"] in "ABCDE" else 0
    a = q["o"][ai]
    ph = []
    if 2 <= len(a) <= 40 and not re.match(r"^(I|II|III|IV|V|Yalnız|Hepsi)", a): ph.append(a)
    w = [x for x in re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü\-’']{4,}", q["stem"]) if tus.fold(x) not in STOP]
    for i in range(len(w) - 1): ph.append(w[i] + " " + w[i + 1])
    return ph[:14]


def find_slide(q):
    subj = q["subj"]; own = DECKS[subj]; others = [d for d in ALLD if d not in own]
    ai = "ABCDE".index(q["a"]) if q["a"] in "ABCDE" else 0
    ctx = {w for w in words(q["stem"] + " " + q["o"][ai]) if w not in STOP}
    best = None
    for ph in phrases(q):
        pw = set(words(ph))
        for grp in (own, others):
            for sc, b, p in fast_search(ph, grp):
                pg = page_texts(b)[p - 1]
                nctx = sum(1 for w in ctx if w not in pw and w in pg)
                if nctx < 2: continue
                try: m = tus._match(mkbank.words_of(b, p), ph)[0]
                except Exception: continue
                if m >= 0.8 and (best is None or (nctx, m) > (best[4], best[3])): best = (b, p, ph, m, nctx)
            if best: break
        if best and best[4] >= 3: break
    return best


def main():
    cand = json.load(open(os.path.join(ROOT, "qb/bank_cand.json")))
    out, miss = [], 0
    for k, q in enumerate(cand):
        subj = q["subj"]; own = DECKS[subj]; others = [d for d in ALLD if d not in own]
        ai = "ABCDE".index(q["a"]) if q["a"] in "ABCDE" else 0
        ctx = {w for w in words(q["stem"] + " " + q["o"][ai]) if w not in STOP}
        best = None
        for ph in phrases(q):
            pw = set(words(ph))
            for grp in (own, others):
                for sc, b, p in fast_search(ph, grp):
                    pg = page_texts(b)[p - 1]
                    nctx = sum(1 for w in ctx if w not in pw and w in pg)
                    if nctx < 2: continue
                    try: m = tus._match(mkbank.words_of(b, p), ph)[0]
                    except Exception: continue
                    if m >= 0.8 and (best is None or (nctx, m) > (best[4], best[3])): best = (b, p, ph, m, nctx)
                if best: break
            if best and best[4] >= 3: break
        if best:
            q = dict(q); q["slide"] = dict(deck=best[0], page=best[1], find=best[2], ctx=best[4]); out.append(q)
        else: miss += 1
        if k % 100 == 0: print(k, len(cand), len(out), flush=True)
    json.dump(out, open(os.path.join(ROOT, "qb/bank_slide.json"), "w"), ensure_ascii=False)
    from collections import Counter
    print("slaytta karşılığı olan:", len(out), Counter(q["subj"] for q in out), "yok:", miss)


if __name__ == "__main__":
    main()
