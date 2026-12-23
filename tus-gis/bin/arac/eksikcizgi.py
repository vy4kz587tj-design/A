"""fosforlu yazıda harfin bir parçası eksik mi: her kelimenin okunurluğu ölçülür, eşiğin altındakiler özgünü üstte, fosforlusu altta tek görselde toplanır.
python3 -I eksikcizgi.py <eşik 0.8> <deste>[:sayfa,..]...  → $S/ec/<deste>.png + özet (önbelleğe yazmaz, ürün gerekmez)"""
import sys, os, json, tempfile, concurrent.futures as cf
sys.path.insert(0, "/home/user/a/tus-gis/bin"); S = "/tmp/claude-0/s/737002142336/scratchpad/"
import numpy as np, pikepdf, okunur, vektor, slss, proto
from PIL import Image, ImageDraw
def _eksik(ham, son, w, k, pay):
    """harf pikselinin payı: çıktıda bir piksel çevresinde bile koyu nokta kalmamış (ince yazıda kayma yanıltmasın diye çevreye bakılır)"""
    h = w["bottom"] - w["top"]; y0, y1 = max(0, round((w["top"] - pay * h) * k)), round((w["bottom"] + pay * h) * k) + 1; x0, x1 = max(0, int(w["x0"] * k)), int(w["x1"] * k) + 1
    a = ham[y0:y1, x0:x1].astype(np.int16); b = son[y0:y1, x0:x1].astype(np.int16)
    if a.shape[0] < 5 or a.shape[1] < 3 or a.shape != b.shape: return None, False
    z = vektor._kenar_rengi(a, max(1, round(0.1 * len(a)))); u, t = max(1, round(0.12 * len(a))), max(1, round(0.16 * len(a))); a, b = a[u:-t], b[u:-t]
    if a.size < 45: return None, False
    uz = np.abs(a - z).max(axis=2); tepe = np.sort(uz.ravel())[int(0.97 * uz.size)]
    if tepe < 40: return None, False
    harf, bos = uz > 0.7 * tepe, uz < 0.2 * tepe
    if harf.sum() < 6 or bos.sum() < 6: return None, False
    zs = np.median(b[bos], axis=0); L = b @ okunur._LUM; lz = float(np.median(L[bos]))
    if not (zs[0] > 190 and zs[1] > 170 and zs[2] < 110): return None, False
    P = np.pad(L, 1, mode="edge"); M = np.min([P[1 + i:1 + i + L.shape[0], 1 + j:1 + j + L.shape[1]] for i in (-1, 0, 1) for j in (-1, 0, 1)], axis=0)
    fark = 0.5 * float(lz - np.percentile(L[harf], 15))      # soluk etikette harfin kendi koyuluğuna göre
    return 1 - float((lz - M[harf] <= fark).mean()), True


def sayfa(a):
    d, p, hf, sf, es = a; ham, son = Image.open(hf).convert("RGB"), Image.open(sf).convert("RGB")
    if son.size != ham.size: son = son.resize(ham.size)
    pw, ph, ws = slss.words(d)[p - 1]; k = ham.width / pw; H, T = np.asarray(ham), np.asarray(son); oc = p in slss.ocr_sayfa(d); r = []; n = 0
    for w, res in [(w, "°" if oc else "") for w in ws] + [(w, "°") for w in slss.resim_yazi(d).get(p, [])]:
        if sum(c.isalnum() for c in w["text"]) < 1: continue
        o, sari = _eksik(H, T, w, k, 0.2 if res else 0); n += sari
        if o is None or o >= es: continue
        h = w["bottom"] - w["top"]; b = tuple(int(v) for v in ((w["x0"] - .5 * h) * k, (w["top"] - .35 * h) * k, (w["x1"] + .5 * h) * k, (w["bottom"] + .35 * h) * k))
        r.append((round(o, 2), p, res + w["text"], [round(w[u], 1) for u in ("x0", "top", "x1", "bottom")], ham.crop(b), son.crop(b)))
    return p, n, r
def deste(a, es):
    d, _, ps = a.partition(":"); src = slss.ocr_kaynak(os.path.join(slss.SLIDES, d + ".pdf")); sl = [int(x) for x in ps.split(",")] if ps else list(proto.slaytlar(d)); isa = vektor.isaretler(d, sl); slss.resim_yazi(d); slss.ocr_sayfa(d)
    with tempfile.TemporaryDirectory() as t, cf.ProcessPoolExecutor(3) as ex:
        K = pikepdf.open(src); D = pikepdf.new(); son = os.path.join(t, "son.pdf")
        for p in sl:
            ic, ky, pw, ph, _ = vektor.slayt_kur(D, K, None, d, p, isa[p]); pg = D.add_blank_page(page_size=(pw, ph)); pg.obj["/Resources"] = ky; pg.obj["/Contents"] = D.make_stream(ic)
        D.save(son); H, C = {}, {}; m = -(-len(sl) // 6)
        A = [ex.submit(okunur._bas, src, p, p, t, "h%d" % p) for p in sl]; B = [ex.submit(okunur._bas, son, x, min(len(sl), x + m - 1), t, "s%d" % x) for x in range(1, len(sl) + 1, m)]
        for f in A: H.update(f.result())
        for f in B: C.update(f.result())
        R = list(ex.map(sayfa, [(d, p, H[p], C[i], es) for i, p in enumerate(sl, 1)], chunksize=4))
    r = sorted((q for _, _, x in R for q in x), key=lambda q: q[0]); n = sum(x for _, x, _ in R); say = {}
    for q in r: say.setdefault(q[1], []).append(q[0])
    print(f"{d}: {n} kelime, eşik altı {len(r)} (<0.55: {sum(q[0] < .55 for q in r)}, <0.7: {sum(q[0] < .7 for q in r)}) | " + " ".join(f"s{p}:{len(v)}/{min(v):.2f}" for p, v in sorted(say.items(), key=lambda u: -len(u[1]))[:14]), flush=True)
    os.makedirs(S + "ec", exist_ok=True); json.dump([q[:4] for q in r], open(S + "ec/" + d + ".json", "w"), ensure_ascii=False)
    if not r: return
    W = 2000; X = Y = sy = 0; T = Image.new("RGB", (W, 6000), (90, 90, 90)); dr = ImageDraw.Draw(T)
    for o, p, _, _, a, b in r:
        s = min(2.0, 34 / max(8, a.height) * 1.6); a, b = (x.resize((max(1, int(x.width * s)), max(1, int(x.height * s))), Image.LANCZOS) for x in (a, b)); g, h = max(a.width, 60) + 6, 2 * a.height + 18
        if X + g > W: X = 0; Y += sy + 4; sy = 0
        if Y + h > 6000: break
        dr.text((X + 2, Y), f"s{p} {o:.2f}", fill=(255, 255, 255)); T.paste(a, (X, Y + 12)); T.paste(b, (X, Y + 14 + a.height)); X += g; sy = max(sy, h)
    T.crop((0, 0, W, Y + sy)).save(S + "ec/" + d + ".png")
if __name__ == "__main__":
    for a in sys.argv[2:]: deste(a, float(sys.argv[1]))
