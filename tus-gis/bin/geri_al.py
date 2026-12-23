#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""qb/_red/<deste>.json'da nedeni kalıba uyan soruları kaynak dosyalarına, git'teki (--ref) asıl sıralarıyla geri koyar.
Geri konan sorular bir sonraki dogrula.py çalışmasında yeniden denetlenir.
Kullanım: python3 -I bin/geri_al.py <deste> --neden "<regex>" [--ref <commit>]"""
import os, sys, json, re, glob, subprocess, argparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN = ("_neden", "_kaynak")


def at_ref(ref, name):
    r = subprocess.run(["git", "-C", ROOT, "show", f"{ref}:tus-gis/qb/proto/{name}"], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deste"); ap.add_argument("--neden", required=True); ap.add_argument("--ref", default="HEAD")
    a = ap.parse_args()
    rf = os.path.join(ROOT, "qb", "_red", f"{a.deste}.json")
    red = json.load(open(rf, encoding="utf-8")) if os.path.exists(rf) else []
    pat = re.compile(a.neden)
    geri = {q["stem"]: {k: v for k, v in q.items() if k not in CLEAN} for q in red if pat.search(q.get("_neden", ""))}
    konan = set()
    for fn in sorted(glob.glob(os.path.join(ROOT, "qb", "proto", f"{a.deste}_part*.json"))):
        cur = json.load(open(fn, encoding="utf-8"))
        by = {q["stem"]: q for q in cur}
        orig = at_ref(a.ref, os.path.basename(fn))
        yeni, ekle = [], 0
        for q in orig:
            if q["stem"] in by: yeni.append(by.pop(q["stem"]))
            elif q["stem"] in geri and q["stem"] not in konan:
                yeni.append(geri[q["stem"]]); konan.add(q["stem"]); ekle += 1
        yeni += list(by.values())
        if ekle:
            json.dump(yeni, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            print(f"{os.path.basename(fn)}: +{ekle} geri kondu")
    kalan = [q for q in red if q["stem"] not in konan]
    json.dump(kalan, open(rf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{a.deste}: {len(konan)} soru geri kondu, _red'de {len(kalan)} kaldı")


if __name__ == "__main__":
    main()
