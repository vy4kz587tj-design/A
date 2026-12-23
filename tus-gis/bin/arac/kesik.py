"""Şekil etiketlerinin sarı kutusu yazıya oturuyor mu: python3 -I bin/arac/kesik.py <deste>... [--png klasör]
Kalemsiz slaytta harf harf ölçülür. K: harflerin bir bölümü kutunun üstünden/altından taşıyor, D: kutunun hemen yanında açıkta harf kalmış,
B: kutuda harf yok, Y: kutu yazıdan yana taşmış.  --png: şüpheli kutuların büyütülmüş kesitlerini (pembe çerçeveyle) tek sayfada toplar."""
import sys, os
sys.path.insert(0, "/home/user/a/tus-gis/bin")
import json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from concurrent.futures import ProcessPoolExecutor
import slss, vektor as V

KK = 4


def bak(a):
    deck, p, kut = a; L = [b for b in kut if b[4] == 0 and b[3] - b[1] > 3]
    if not L: return []
    im = V._ham(deck, p, 72 * KK, True); pw = slss.words(deck)[p - 1][0]; k = im.width / pw; A = np.asarray(im, np.int16); H, W = A.shape[:2]; out = []
    for b in L:
        x0, y0, x1, y1 = (int(round(v * k)) for v in b[:4]); h = y1 - y0; pay = int(0.9 * h)
        X0, Y0, X1, Y1 = max(0, x0 - pay), max(0, y0 - pay), min(W, x1 + pay), min(H, y1 + pay); C = A[Y0:Y1, X0:X1]; ic = A[max(0, y0):y1, max(0, x0):x1].reshape(-1, 3)
        if len(ic) < 50: continue
        z = np.median(ic, axis=0); f = np.abs(C - z).max(axis=2); u = float(np.percentile(np.abs(ic - z).max(axis=1), 97))
        if u < 30: continue
        lb, n = nd.label(f > 0.5 * u, np.ones((3, 3)))
        if not n: continue
        t, s = y0 - Y0, x0 - X0; G = []      # harf benzeri parçalar: (kutu içi oranı, üst, alt, sol, sağ), kutuya göre
        for i, (r, c) in enumerate(nd.find_objects(lb)):
            ch, cw = r.stop - r.start, c.stop - c.start
            if not (0.28 * h <= ch <= 1.35 * h and cw <= 3.2 * h) or r.start == 0 or c.start == 0 or r.stop == lb.shape[0] or c.stop == lb.shape[1]: continue
            m = lb[r, c] == i + 1; al = m.sum()
            if al < 0.012 * h * h or (cw > 1.2 * ch and al > 0.75 * ch * cw): continue      # düz çizgi/dolu blok harf değil
            g = np.zeros_like(m); g[max(0, t - r.start):max(0, t + h - r.start), max(0, s - c.start):max(0, s + x1 - x0 - c.start)] = True
            G.append(((m & g).sum() / al, r.start - t, r.stop - t, c.start - s, c.stop - s))
        w = x1 - x0; ned = []; I = [q for q in G if q[0] >= 0.12 and 0 <= (q[3] + q[4]) / 2 <= w]; kes = [q for q in I if q[0] < 0.82 and q[3] >= -2 and q[4] <= w + 2]
        if len(kes) >= 2 and len(kes) >= 0.3 * len(I): ned.append("K%d/%d" % (len(kes), len(I)))
        S = [q for q in I if q[0] >= 0.5]
        if not S: ned.append("B")
        elif min(q[3] for q in S) > 1.2 * h or w - max(q[4] for q in S) > 1.2 * h: ned.append("Y%.1f/%.1f" % (min(q[3] for q in S) / h, (w - max(q[4] for q in S)) / h))
        for ad, F in (("sol", [q for q in G if q[0] < 0.6 and -0.35 * h <= q[4] <= 0.35 * h and q[3] < 0]), ("sağ", [q for q in G if q[0] < 0.6 and w - 0.35 * h <= q[3] <= w + 0.35 * h and q[4] > w])):
            F = [q for q in F if q[2] - q[1] >= 0.42 * h and min(q[2], h) - max(q[1], 0) >= 0.7 * (q[2] - q[1]) and q[4] - q[3] <= 1.6 * h]
            F = [q for q in F if not any(o is not b and o[0] * k - 2 <= x0 + (q[3] + q[4]) / 2 <= o[2] * k + 2 and o[1] * k - 2 <= y0 + (q[1] + q[2]) / 2 <= o[3] * k + 2 for o in kut)]
            if F: ned.append("D" + ad)
        if ned: out.append((deck, p, [round(v, 1) for v in b[:4]], ned))
    return out


if __name__ == "__main__":
    ar = sys.argv[1:]; kl = ar[ar.index("--png") + 1] if "--png" in ar else None; D = [x for x in ar if not x.startswith("--") and x != kl]; T = []
    for d in D:
        J = json.load(open(os.path.join(slss.ROOT, "idx", "isaret", d + ".json"))); T += [(d, int(p), r["kut"]) for p, r in J.items() if p.isdigit() and isinstance(r, dict) and r.get("kut")]; slss.words(d)
    with ProcessPoolExecutor(3) as ex: S = [s for r in ex.map(bak, T, chunksize=4) for s in r]
    for d in D:
        L = [s for s in S if s[0] == d]; print(d, "slayt", len({s[1] for s in L}), "kutu", len(L))
        for i, (_, p, b, n) in enumerate(L): print("  %d) s%d %s %s" % (i, p, b, " ".join(n)))
        if kl and L:
            P = []
            for i, (_, p, b, n) in enumerate(L):
                im = V._ham(d, p, 216, True); k = im.width / slss.words(d)[p - 1][0]; h = b[3] - b[1]; q = [b[0] - 2 * h, b[1] - 1.2 * h, b[2] + 2 * h, b[3] + 1.2 * h]
                c = im.crop([int(v * k) for v in q]); o = min(35 / max(8, h * k), 420 / c.width); c = c.resize((max(1, int(c.width * o)), max(1, int(c.height * o))), Image.LANCZOS); g = ImageDraw.Draw(c)
                g.rectangle([(b[0] - q[0]) * k * o, (b[1] - q[1]) * k * o, (b[2] - q[0]) * k * o, (b[3] - q[1]) * k * o], outline=(230, 0, 200)); t = Image.new("RGB", (430, 150), "white"); t.paste(c, (2, 14))
                ImageDraw.Draw(t).text((2, 1), "%d) s%d %s" % (i, p, " ".join(n).encode("ascii", "replace").decode()), fill=(200, 0, 0)); P.append(t)
            for j in range(0, len(P), 60):
                q = P[j:j + 60]; Z = Image.new("RGB", (430 * 6, 150 * ((len(q) + 5) // 6)), "gray")
                for i, t in enumerate(q): Z.paste(t, (430 * (i % 6), 150 * (i // 6)))
                Z.save(os.path.join(kl, "%s_%d.png" % (d, j // 60 + 1)))
