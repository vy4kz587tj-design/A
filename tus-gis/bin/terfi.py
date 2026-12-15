#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deneme → açıklamalı (full) terfisi. Açıklamalı sorusu az kalan destede (bk_karb 48, hi_sindirim 5) slayt sayfası (p),
birebir hl ve gerekçesi (why) olan deneme sorularını sayfalara yayarak full yapar:
  1) full 150'ye kadar (en az 60 deneme kalır)  2) sonra full 200'e kadar (en az 150 deneme kalır).
Şık açıklamalarını (x) sonra sik_aciklama.py yazar. Kullanım: python3 -I bin/terfi.py [deste...] [--kuru]"""
import os, sys, json, glob, re, argparse, collections, fcntl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def anahtar(q): return (q.get("stem"), tuple(q.get("o") or []))


def uygun(q):
    return (q.get("sec") == "practice" and int(q.get("p") or 0) > 0 and str(q.get("hl") or "").strip()
            and len(str(q.get("why") or "")) >= 20 and len(q.get("o") or []) == 5 and q.get("a") in list("ABCDE"))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("desteler", nargs="*"); ap.add_argument("--kuru", action="store_true")
    a = ap.parse_args()
    desteler = a.desteler or sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(ROOT, "slides", "*.pdf")))
    with open(os.path.join(ROOT, ".kilit_json"), "a") as k:   # sik_aciklama / banka_deste ile aynı kısa yazma kilidi
        fcntl.flock(k, fcntl.LOCK_EX)
        for d in desteler:
            files = [f for f in sorted(glob.glob(os.path.join(ROOT, "qb", "proto", f"{d}_*.json")))
                     if re.match(rf"{re.escape(d)}_(part|bank)", os.path.basename(f))]
            data = {f: json.load(open(f, encoding="utf-8")) for f in files}
            qs = [q for v in data.values() for q in v]
            full = sum(q.get("sec") != "practice" for q in qs); prac = sum(q.get("sec") == "practice" for q in qs)
            aday = [q for q in qs if uygun(q)]
            n1 = max(0, min(150 - full, prac - 60, len(aday)))
            n2 = max(0, min(200 - full - n1, prac - n1 - 150, len(aday) - n1))
            n = n1 + n2
            if n <= 0: continue
            by = collections.defaultdict(list)
            for q in aday: by[int(q["p"])].append(q)
            sec = []
            while len(sec) < n:                      # her sayfadan sırayla birer → slaytın tamamına yayılır
                for p in sorted(by):
                    if by[p] and len(sec) < n: sec.append(by[p].pop(0))
            ids = {id(q) for q in sec}
            for q in sec: q["sec"] = "full"
            if not a.kuru:
                for f, v in data.items():
                    if any(id(q) in ids for q in v):
                        tmp = f + ".tmp"; json.dump(v, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=2); os.replace(tmp, f)
            print(f"TERFİ {d}: {n} deneme → açıklamalı (full {full}→{full + n}, deneme {prac}→{prac - n})")


if __name__ == "__main__":
    main()
