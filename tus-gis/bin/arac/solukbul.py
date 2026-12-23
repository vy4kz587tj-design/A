"""sarının üstünde soluk kalan (karşıtlığı düşük) yazılar: python3 -I solukbul.py [-r önek] <deste>[:sayfa,sayfa]...   okunur.dene gibi slaytı geçici dosyaya kurar; harf çekirdeğinin sarıya karşıtlığı ölçülür"""
import sys, os, json, tempfile, concurrent.futures as cf
sys.path.insert(0, "/home/user/a/tus-gis/bin")
import numpy as np, pikepdf
import okunur, proto, slss, vektor
from PIL import Image
LIN = lambda c: (np.asarray(c, np.float32) / 255) ** 2.2 @ np.array([0.2126, 0.7152, 0.0722], np.float32)
ES = 2.6


def olc(ham, son, w, k):
    """(soluk tepe oranı, ortanca karşıtlık, tepe sayısı) ya da None"""
    h = w["bottom"] - w["top"]; y0, y1 = max(0, round((w["top"] + 0.06 * h) * k)), round((w["bottom"] - 0.16 * h) * k); x0, x1 = max(0, int(w["x0"] * k)), int(w["x1"] * k) + 1
    a = ham[y0:y1, x0:x1].astype(np.int16); b = son[y0:y1, x0:x1]
    if a.shape[0] < 5 or a.shape[1] < 4 or a.shape != b.shape: return None
    z = vektor._kenar_rengi(a, max(1, round(0.1 * len(a)))); uz = np.abs(a - z).max(axis=-1); tepe = float(np.sort(uz.ravel())[int(0.97 * uz.size)])
    if tepe < 40: return None
    bos = uz < 0.2 * tepe
    if bos.sum() < 6: return None
    zs = np.median(b[bos], axis=0)
    if not (zs[0] > 190 and zs[1] > 170 and zs[2] < 110): return None
    L = LIN(b); Lz = float(LIN(zs)); q = np.pad(uz.max(axis=0), 1, constant_values=0); y = uz.argmax(axis=0); es = max(40, 0.3 * tepe)
    X = [x for x in range(a.shape[1]) if q[x + 1] >= es and q[x + 1] >= q[x] and q[x + 1] >= q[x + 2]]
    if len(X) < 3: return None
    cr = np.array([(Lz + 0.05) / (float(L[max(0, y[x] - 1):y[x] + 2, max(0, x - 1):x + 2].min()) + 0.05) for x in X])
    return float((cr < ES).mean()), float(np.median(cr)), len(X)


def sayfa(a):
    d, p, hf, sf = a; ham, son = Image.open(hf).convert("RGB"), Image.open(sf).convert("RGB")
    if son.size != ham.size: son = son.resize(ham.size)
    pw, ph, ws = slss.words(d)[p - 1]; k = ham.width / pw; ham, son = np.asarray(ham), np.asarray(son); oc = p in slss.ocr_sayfa(d); r = []
    for w, res in [(w, "°" if oc else "") for w in ws] + [(w, "°") for w in slss.resim_yazi(d).get(p, [])]:
        if sum(c.isalnum() for c in w["text"]) < 2: continue
        o = olc(ham, son, w, k)
        if o and o[0] >= 0.3: r.append((res + w["text"], round(o[0], 2), round(o[1], 1), [round(float(w[u]), 1) for u in ("x0", "top", "x1", "bottom")]))
    return p, r


def dene(d, sec=None):
    src = slss.ocr_kaynak(os.path.join(slss.SLIDES, d + ".pdf")); sl = sec or list(proto.slaytlar(d)); isa = vektor.isaretler(d, sl); slss.resim_yazi(d)
    with tempfile.TemporaryDirectory() as t, cf.ProcessPoolExecutor(3) as ex:
        S = pikepdf.open(src); D = pikepdf.new(); son = os.path.join(t, "son.pdf")
        for p in sl:
            ic, ky, pw, ph, _ = vektor.slayt_kur(D, S, None, d, p, isa[p]); pg = D.add_blank_page(page_size=(pw, ph)); pg.obj["/Resources"] = ky; pg.obj["/Contents"] = D.make_stream(ic)
        D.save(son); m = -(-len(sl) // 6); H, C = {}, {}
        A = [ex.submit(okunur._bas, src, p, p, t, "h%d" % p) for p in sl]; B = [ex.submit(okunur._bas, son, x, min(len(sl), x + m - 1), t, "s%d" % x) for x in range(1, len(sl) + 1, m)]
        for f in A: H.update(f.result())
        for f in B: C.update(f.result())
        return [(p, k) for p, k in ex.map(sayfa, [(d, p, H[p], C[i]) for i, p in enumerate(sl, 1)], chunksize=4) if k]


if __name__ == "__main__":
    for a in sys.argv[1:]:
        d, _, p = a.partition(":"); r = dene(d, [int(x) for x in p.split(",")] if p else None); json.dump(r, open("/tmp/claude-0/s/737002142336/scratchpad/soluk_%s.json" % d, "w"), ensure_ascii=False)
        y = sum(1 for _, k in r for q in k if q[0][0] != "°"); print("%s: soluk %d yazı, %d etiket" % (d, y, sum(len(k) for _, k in r) - y), flush=True)
        for p, k in r:
            m = [q for q in k if q[0][0] != "°"]
            if m: print("   s%d: %s" % (p, ", ".join("%s %.2f/%.1f" % q[:3] for q in m[:10])), flush=True)
