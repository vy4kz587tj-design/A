"""harflerinin üstüne ok/çizim binen basılı kelimeler: python3 -I kaptar.py <deste>...  (N= süreç sayısı) → kap_<deste>.json"""
import sys, os, json, time
sys.path.insert(0, "/home/user/a/tus-gis/bin"); import vektor, slss, numpy as np
from multiprocessing import Pool
S = "/tmp/claude-0/s/737002142336/scratchpad/"
def bak(a):
    d, p = a; pw, ph, _ = slss.words(d)[p - 1]
    try: H = vektor._Harf(d, p, pw, ph)
    except Exception as e: return p, ["HATA %s" % e]
    out = []
    for w in H.ws:
        dl = slice(int(w["top"] * H.k), int(w["bottom"] * H.k) + 1), slice(int(w["x0"] * H.k), int(w["x1"] * H.k) + 1); ink = H.a[dl] > 140; kap = H.ort[dl] & ink
        if ink.sum() < 12 or kap.sum() <= max(10, 0.03 * ink.sum()): continue
        c = H.binen(dl, kap)
        if H.gorunur(dl, ink): out.append((w["text"], round(float(kap.sum() / ink.sum()), 2), None if c is None else [int(v) for v in c]))
    return p, out
if __name__ == "__main__":
    for d in sys.argv[1:]:
        t = time.time()
        with Pool(int(os.environ.get("N", 2))) as P: R = {p: r for p, r in P.imap_unordered(bak, [(d, i + 1) for i in range(len(slss.words(d)))], chunksize=4) if r}
        json.dump(R, open(S + "kap_%s.json" % d, "w"), ensure_ascii=False); print(d, "%d sn" % (time.time() - t), dict(sorted(R.items())), flush=True)
