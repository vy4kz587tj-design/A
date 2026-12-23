"""Teslim dosyasında lekeli sarı kutular (yazı yerine doku/çizim boyanmış): python3 -I kirli.py <çıktı klasörü> <deste>...
Temiz fosforda yalnız sarı ile siyah arası renk olur; turuncu/kahve payı yüksek kutu lekelidir."""
import sys, os, json, time, concurrent.futures as cf
sys.path.insert(0, "/home/user/a/tus-gis/bin"); sys.path.insert(1, "/home/user/a/tus-gis/bin/arac")
import numpy as np, pypdfium2, slss
from sarisiz import slaytlar
K = 2.5

def sayfa(a):
    d, p, veri, kut = a; pw, ph, _ = slss.words(d)[p - 1]; g = pypdfium2.PdfDocument(veri)[0]; A = np.asarray(g.render(scale=K * pw / g.get_size()[0]).to_pil().convert("RGB")).astype(np.float32); out = []
    for b in kut:
        if b[4] == 1: continue
        R = A[int(b[1] * K) + 1:int(b[3] * K) - 1, int(b[0] * K) + 1:int(b[2] * K) - 1]
        if R.size < 300: continue
        r, gg, bb = R[..., 0], R[..., 1], R[..., 2]; o = gg / np.maximum(r, 1); kir = (r > 120) & (o > 0.3) & (o < 0.84) | (bb > 120); sut = kir.mean(axis=0) > 0.3
        if kir.mean() > 0.10 or sut.mean() > 0.15: out.append([round(v, 1) for v in b[:4]] + [round(float(kir.mean()), 2), round(float(sut.mean()), 2)])
    return p, out

if __name__ == "__main__":
    C = sys.argv[1]; os.makedirs(C, exist_ok=True)
    for d in sys.argv[2:]:
        t = time.time(); V = slaytlar(d); slss.words(d); I = json.load(open("/home/user/a/tus-gis/idx/isaret/%s.json" % d))
        L = [(d, p, v, (I.get(str(p)) or {}).get("kut", [])) for p, v in V.items()]
        with cf.ProcessPoolExecutor(3) as ex: r = {p: o for p, o in ex.map(sayfa, L, chunksize=4) if o}
        json.dump(r, open(f"{C}/kirli_{d}.json", "w")); print(d, "lekeli slayt", len(r), "kutu", sum(map(len, r.values())), {p: len(o) for p, o in r.items()}, "| %.0f sn" % (time.time() - t), flush=True)
