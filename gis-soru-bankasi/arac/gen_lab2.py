# -*- coding: utf-8 -*-
# Atlas etiket havuzundan ek "bu yapı nedir?" soruları üretir (etiket kapatılır, ok gösterir).
import json, re, random, sys
sys.path.insert(0, "meditus")
import importlib
POOL = json.load(open("lab_pool.json", encoding="utf8"))
titles, pool = POOL["titles"], POOL["pool"]

FIX = {"obliguus": "obliquus", "guadratus": "quadratus", "umblicus": "umbilicalis",
       "guadratus lumborum": "quadratus lumborum", "communıs": "communis",
       "majorıs": "majoris", "lienalis": "lienalis"}

EPON = {"wirsung","santorini","treitz","bauhin","morgagni","kerckring","calot","douglas",
        "vater","glisson","splen","lien","kohlrausch","rosenmüller","waldeyer","stensen","wharton"}

def clean(t):
    t = " ".join(t.split()).strip(" .,:;—–->|#\"'()")
    for a, b in FIX.items():
        t = re.sub(a, b, t, flags=re.I)
    t = re.sub(r"\bObliguus\b", "Obliquus", t, flags=re.I)
    t = re.sub(r"\bguadratus\b", "quadratus", t, flags=re.I)
    # anatomik yazım: ilk kelime büyük, gerisi küçük (özel adlar hariç)
    ws = t.split(" ")
    out = []
    for i, w in enumerate(ws):
        core = w.replace("İ", "I").strip("().,").lower()
        if i == 0 or core in EPON:
            out.append(w if i == 0 else w)
        else:
            out.append(w.replace("İ", "I").lower() if core not in EPON else w)
    t = " ".join(out)
    if t and t[0].islower():
        t = t[0].upper() + t[1:]
    return t


def samekey(t):
    tr = {"ı":"i","İ":"i","ş":"s","ğ":"g","ü":"u","ö":"o","ç":"c"}
    k = "".join(tr.get(c, c) for c in t.lower())
    return re.sub(r"[^a-z0-9]", "", k)

GIS_PAGES = [4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,30,31,32,34,35]
BAD = re.compile(r"(?i)^(deri|tepesi|açılır|bulunurlar|ad verilen|etrafını|dış|iç|üst|alt|arka|ön|salgı|hem|var|yok)$")
TEK_OK = {"duodenum","jejenum","jejunum","ileum","caecum","rectum","prostat","prostata",
          "urachus","ovarium","peritoneum","promontorium","nefron","pankreas","mesane",
          "hilum","pylorus","gaster","lien","splen","trachea","choanae","mandibula","nefron"}

def tekkelime_ok(t):
    ws = [w for w in t.replace("(", " ").replace(")", " ").split() if len(w) > 1]
    if len(ws) >= 2:
        return True
    k = ws[0].lower().replace("İ", "i") if ws else ""
    return k in TEK_OK

existing = set()
M = importlib.import_module("sorular_lab")
for q in M.Q:
    existing.add(clean(q[1][("ABCDE".index(q[2]))]).lower())
    existing.add(clean(q[7].split(":")[-1]).lower()[:28])

cands = {}
for pg in GIS_PAGES:
    items = pool.get(str(pg)) or pool.get(pg) or []
    good = []
    for g in items:
        t = clean(g["t"])
        if len(t) < 8 or BAD.match(t) or g["c"] < 86 or g["w"] < 55:
            continue
        if not tekkelime_ok(t):
            continue
        if not re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]{4}", t):
            continue
        good.append({"t": t, "x": g["x"], "y": g["y"], "w": g["w"], "h": g["h"]})
    if len(good) >= 3:
        cands[pg] = good

rnd = random.Random(4242)
Q = []
allnames = [g["t"] for pg in cands for g in cands[pg]]
for pg in sorted(cands):
    tit = titles.get(str(pg), titles.get(pg, "")).strip()
    for g in cands[pg]:
        key = g["t"].lower()
        if key in existing or any(key[:22] == e[:22] for e in existing if e):
            continue
        gk = samekey(g["t"])
        others = []
        seen = {gk}
        for o in cands[pg]:
            ok = samekey(o["t"])
            if ok in seen: continue
            seen.add(ok); others.append(o["t"])
        pool4 = others[:] or []
        extra = [n for n in allnames if samekey(n) not in seen]
        rnd.shuffle(extra)
        while len(pool4) < 4 and extra:
            n = extra.pop()
            if samekey(n) in seen: continue
            seen.add(samekey(n)); pool4.append(n)
        rnd.shuffle(pool4)
        opts = [g["t"]] + pool4[:4]
        if len(opts) < 5 or len({samekey(o) for o in opts}) < 5:
            continue
        stem = "Atlasta %s görüntüsünde, kırmızı kutu ile kapatılan yapı aşağıdakilerden hangisidir?" % ("\u201c"+tit+"\u201d" if tit else "verilen")
        exp = "Kapatılan etiket: %s. Atlas sayfası: %s (s.%d)." % (g["t"], tit if tit else "-", pg)
        Q.append((stem, tuple(opts), "A", pg, 1, (g["x"], g["y"], g["w"], g["h"]), "mask", exp))
        existing.add(key)

out = ["# -*- coding: utf-8 -*-",
       "# Atlas etiket havuzundan otomatik üretilen ek lab soruları (etiket kapatılır).",
       "Q = ["]
for q in Q:
    out.append(" (%r,\n  %r, %r, %d, 1, %r, %r,\n  %r)," % (q[0], q[1], q[2], q[3], q[5], q[6], q[7]))
out.append("]")
open("meditus/sorular_lab2.py", "w", encoding="utf8").write("\n".join(out))
print(len(Q), "ek lab sorusu üretildi")
