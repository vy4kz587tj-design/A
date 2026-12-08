# -*- coding: utf-8 -*-
"""Meditus tarzı hazır soru bankası (markdown) -> qb/proto/<deste>_bankN.json
Kullanım: python3 -I bin/bank2proto.py <bank.md> <deste> ["Bölüm adı"]
Her soru için slides/txt/<deste>.txt içinden BİREBİR hl ifadesi ve doğru sayfa bulunur;
slss.locate ile doğrulanmayan soru atılır."""
import os, re, sys, json, unicodedata, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slss

ROOT = slss.ROOT
STOP = set("ve ile bir bu da de ki için olan olarak hangisi hangileri aşağıdakilerden değildir yoktur doğru yanlış nedir ne gibi en çok az var yok vardır olur daha ise hem veya ya ancak yalnız sadece".split())


def nrm(s):
    s = s.lower()
    for a, b in (("ı", "i"), ("İ", "i"), ("ş", "s"), ("ğ", "g"), ("ü", "u"), ("ö", "o"), ("ç", "c"), ("â", "a"), ("î", "i"), ("û", "u")):
        s = s.replace(a, b)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]", " ", s)


def toks(s):
    return set(w for w in nrm(s).split() if len(w) > 3 and w not in STOP)


# ---------- bankayı ayrıştır ----------
def parse(md, section):
    txt = open(md, encoding="utf-8").read()
    secs = re.split(r"\n## ", txt)
    blk = None
    for s in secs:
        if s.split("\n", 1)[0].strip() == section:
            blk = s
    if blk is None:
        sys.exit("bölüm bulunamadı: " + section)
    parts = re.split(r"\n(?=\*\*\d+\. )", blk)
    out = []
    for pt in parts[1:]:
        lines = pt.split("\n")
        # stem: ilk satırdan, kapanış ** gelene kadar
        stem_l = []
        i = 0
        while i < len(lines):
            stem_l.append(lines[i])
            t = re.sub(r"\s*`\[[^\]]*\]`\s*$", "", lines[i].rstrip())
            if t.endswith("**") and (i > 0 or t.count("**") >= 2):
                break
            if re.match(r"^- (\*\*)?[A-E]\)", lines[i]):
                stem_l.pop(); i -= 1; break
            i += 1
        i += 1
        stem = " ".join(stem_l)
        tag = ""
        m = re.search(r"`\[([^\]]+)\]`", stem)
        if m:
            tag = m.group(1); stem = stem.replace(m.group(0), "")
        stem = re.sub(r"^\*\*\d+\.\s*", "", stem.strip()).strip()
        stem = stem.replace("**", "").strip()
        opts = {}
        ans = None
        xs = {}
        note = ""
        for ln in lines[i:]:
            mo = re.match(r"^- (\*\*)?([A-E])\)\s*(.*?)\s*(\*\*)?$", ln)
            if mo:
                L, t = mo.group(2), mo.group(3).replace("**", "").strip()
                opts[L] = t
                if mo.group(1): ans = ans or L
                continue
            ma = re.match(r"^- Doğru cevap:\s*\*\*([A-E])\*\*", ln)
            if ma:
                ans = ma.group(1); continue
            mx = re.match(r"^\s+- ([A-E])\)\s*(.*)$", ln)
            if mx:
                xs[mx.group(1)] = mx.group(2).strip(); continue
            mn = re.match(r"^\s*> (.*)$", ln)
            if mn:
                note = (note + " " + mn.group(1).strip()).strip()
        if len(opts) != 5 or ans not in opts or len(stem) < 15:
            continue
        out.append({"stem": stem, "o": [opts[k] for k in "ABCDE"], "a": ans, "x": xs, "note": note, "tag": tag})
    return out


# ---------- slayt metni ----------
def slide_lines(deck):
    fn = os.path.join(ROOT, "slides", "txt", deck + ".txt")
    pg, out = 0, []
    for ln in open(fn, encoding="utf-8"):
        m = re.match(r"=== SLAYT (\d+) ===", ln.strip())
        if m:
            pg = int(m.group(1)); continue
        t = " ".join(ln.split())
        if len(t.split()) >= 3 and pg:
            out.append((pg, t))
    return out


def window(line, want, lo=4, hi=11):
    w = line.split()
    if len(w) <= hi:
        return " ".join(w)
    best, bs = " ".join(w[:hi]), -1
    for a in range(0, len(w) - lo + 1):
        for L in (hi, 8, 6):
            if a + L > len(w): continue
            cand = w[a:a + L]
            sc = len(toks(" ".join(cand)) & want)
            if sc > bs:
                bs, best = sc, " ".join(cand)
    return best


def bolden(why, keyt):
    """doğru şıkkın anahtar terimlerini why içinde kalınlaştır"""
    if "**" in why:
        return why
    out = []
    for w in why.split(" "):
        c = nrm(w).strip()
        if len(c) > 4 and c in keyt and "**" not in w:
            out.append("**" + w + "**")
        else:
            out.append(w)
    r = " ".join(out)
    return r if "**" in r else why


def main():
    md, deck = sys.argv[1], sys.argv[2]
    section = sys.argv[3] if len(sys.argv) > 3 else None
    qs = parse(md, section)
    SL = slide_lines(deck)
    seen = set()
    for f in sorted(os.listdir(os.path.join(ROOT, "qb", "proto"))):
        if f.startswith(deck + "_") and f.endswith(".json"):
            for q in json.load(open(os.path.join(ROOT, "qb", "proto", f), encoding="utf-8")):
                seen.add(nrm(q["stem"])[:60])
    ok, fail = [], 0
    for q in qs:
        key = nrm(q["stem"])[:60]
        if key in seen:
            continue
        at = toks(q["o"]["ABCDE".index(q["a"])]); st = toks(q["stem"])
        want = at | st
        scored = []
        for pg, ln in SL:
            lt = toks(ln)
            if not lt: continue
            sc = (2.0 * len(at & lt) + len(st & lt)) / (len(lt) ** 0.5)
            if len(ln) < 20: sc *= 0.5
            scored.append((sc, pg, ln))
        scored.sort(key=lambda z: -z[0])
        hit = None
        for sc, pg, ln in scored[:10]:
            if sc <= 0.3: break
            hl = window(ln, want).strip(" •\u2022-–—*>\t")
            if len(hl) < 22: continue
            s2, p2 = slss.locate(deck, pg, hl)
            if s2 >= 0.62 and p2 == pg:
                hit = (pg, hl, ln); break
        if not hit:
            fail += 1; continue
        pg, hl, ln = hit
        seen.add(key)
        full = len(q["x"]) >= 4
        why = ""
        if full:
            why = re.sub(r"^Doğru[:\s]*", "", q["x"].get(q["a"], "")).strip()
        if not why:
            why = q["note"] or ln
        rec = {"deck": deck, "sec": "full" if full else "practice", "stem": q["stem"], "o": q["o"],
               "a": q["a"], "src": "Komite slaytı", "tag": "slayt",
               "why": bolden(why, at),
               "p": pg, "hl": hl, "akilda": ln.strip(" •\u2022-–—*>\t")[:150]}
        if full:
            rec["x"] = {k: v for k, v in q["x"].items() if k != q["a"]}
            if q["note"]: rec["trap"] = q["note"][:220]

        if q["tag"].startswith("ÇIKMIŞ"):
            rec["tag"] = "fakulte"; rec["src"] = "Arel çıkmış – " + q["tag"].replace("ÇIKMIŞ ", "")
        ok.append(rec)
    print("ayrıştırılan %d, eşleşen %d, eşleşmeyen %d" % (len(qs), len(ok), fail))
    print("sec:", dict(collections.Counter(r["sec"] for r in ok)), "cevap:", dict(sorted(collections.Counter(r["a"] for r in ok).items())))
    n = 0
    for i in range(0, len(ok), 60):
        n += 1
        fn = os.path.join(ROOT, "qb", "proto", "%s_bank%d.json" % (deck, n))
        json.dump(ok[i:i + 60], open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("yazıldı", os.path.basename(fn), len(ok[i:i + 60]))


main()
