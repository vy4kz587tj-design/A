# -*- coding: utf-8 -*-
# Kullanım: python3 check_rat.py <modul> <slayt_txt>
import sys, re, unicodedata, importlib
sys.path.insert(0, "/tmp/claude-0/-home-user-A/36c3a43b-067d-5f37-b05d-6d59fbba8e2e/scratchpad/meditus")
def norm(s):
    s = s.lower()
    tr = {'ı':'i','İ':'i','ş':'s','ğ':'g','ü':'u','ö':'o','ç':'c','â':'a','î':'i','û':'u'}
    s = "".join(tr.get(c, c) for c in s)
    s = unicodedata.normalize("NFKD", s); s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s)).strip()
M = importlib.import_module(sys.argv[1]); ps = open(sys.argv[2], encoding="utf8", errors="ignore").read().split("\f")
assert len(M.Q) == len(M.R), (len(M.Q), len(M.R))
bad = 0
for i, ((qt, o, c, pg, f), r) in enumerate(zip(M.Q, M.R), 1):
    assert len(o) == 5 and c in "ABCDE", (i, qt)
    page = norm(ps[pg-1]) if pg-1 < len(ps) else ""
    key = norm(r)
    ok = key in page or key[:30] in page or (len(key) > 40 and key[-30:] in page)
    if not ok:
        bad += 1; print(f"  KONTROL #{i} s.{pg}: {r[:70]}")
print(f"{sys.argv[1]}: {len(M.Q)} soru, metinde birebir bulunamayan gerekçe: {bad}")
