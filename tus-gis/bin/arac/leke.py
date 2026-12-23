"""yutulan işaretler ve siyah lekeler: python3 -I leke.py [--eski vektor_eski.py] <deste>[:sayfa,...]...
1) metin katmanındaki HER öge (madde işareti, '(+)', '→', ':' ve tek harf dahil; okunur.py yalnız 2+ harfli kelimeye bakar) teslim edilen slaytta duruyor mu
2) kalemsiz slaytta açık olup sonuçta siyaha dönen, harften kalın alan var mı → $S/leke_<deste>.json"""
import sys, os, json, importlib.util
sys.path.insert(0, "/home/user/a/tus-gis/bin"); S = "/tmp/claude-0/s/737002142336/scratchpad/"; ar = sys.argv[1:]
if ar[:1] == ["--eski"]:
    import vektor as _v
    sp = importlib.util.spec_from_file_location("vektor", ar[1]); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); m.__file__ = _v.__file__; sys.modules["vektor"] = m; ar = ar[2:]
import numpy as np
from PIL import Image, ImageFilter
sp = importlib.util.spec_from_file_location("solukbul", S + "solukbul.py"); sb = importlib.util.module_from_spec(sp); sys.modules["solukbul"] = sb; sp.loader.exec_module(sb)
import okunur, slss, vektor
if len(sys.argv) > 2 and sys.argv[1] == "--eski":
    os.makedirs(S + "pis_eski", exist_ok=True); vektor._pis_yol = lambda deck, p: S + "pis_eski/%s_%d.pkl" % (deck, p)
    def _isa(d, L):
        r = {p: vektor.isaret(d, p) for p in L}
        for p in L: vektor.pisir((d, p, r[p]))
        return r
    sb.vektor.isaretler = _isa


def bak(a):
    d, p, hf, sf = a; ham = okunur._ayrit(hf); boy = ham.shape[::-1]; son = okunur._ayrit(sf, boy); pw, ph, ws = slss.words(d)[p - 1]; k = boy[0] / pw; K = 2; r = []
    if p not in slss.ocr_sayfa(d):
        for w in ws:
            h = w["bottom"] - w["top"]; t = w["text"].strip()
            if not t or t in "._-–,'’" or h < 6: continue
            y0, y1, x0, x1 = round((w["top"] + 0.08 * h) * k), round((w["bottom"] - 0.2 * h) * k), round(w["x0"] * k), round(w["x1"] * k)
            if y0 < K or x0 < K or y1 + K > boy[1] or x1 + K > boy[0] or y1 - y0 < 5 or x1 - x0 < 3: continue
            A = ham[y0:y1, x0:x1]
            if np.sort(A.ravel())[-max(4, A.size // 30):].mean() < 15: continue
            b = okunur._benzer(A, son[y0 - K:y1 + K, x0 - K:x1 + K], K)
            if b < 0.4: r.append((t, round(b, 2), [round(float(w[u]), 1) for u in ("x0", "top", "x1", "bottom")]))
    H, O = (np.asarray(Image.open(f).convert("L").resize(boy, Image.BICUBIC), np.int16) for f in (hf, sf)); M = (O < 70) & (H > 130)
    for u0, v0, u1, v1, *_ in (ISA.get(p) or {}).get("op", []): M[max(0, int(v0 * k) - 2):int(v1 * k) + 3, max(0, int(u0 * k) - 2):int(u1 * k) + 3] = False      # kendi altçizgimiz
    D = Image.fromarray(M.astype(np.uint8) * 255); n = max(5, int(4.2 * k) | 1); E = np.asarray(D.filter(ImageFilter.MinFilter(n))) > 0
    if E.any():
        ys, xs = np.nonzero(E); kut = {}
        for y, x in zip(ys, xs): q = kut.setdefault((y // 40, x // 60), [x, y, x, y, 0]); q[0] = min(q[0], x); q[1] = min(q[1], y); q[2] = max(q[2], x); q[3] = max(q[3], y); q[4] += 1
        kb = [(w["x0"] * k, w["top"] * k, w["x1"] * k, w["bottom"] * k) for w in ws + slss.resim_yazi(d).get(p, [])]
        for q in kut.values():
            cx, cy = (q[0] + q[2]) / 2, (q[1] + q[3]) / 2; b = [b for b in kb if b[0] - 3 <= cx <= b[2] + 3 and b[1] - 3 <= cy <= b[3] + 3]
            if any(0 < (H[max(0, int(b0[1])):int(b0[3]) + 1, max(0, int(b0[0])):int(b0[2]) + 1] > 130).mean() < 0.45 for b0 in b): continue      # koyu zemindeki kalın açık renkli harfin siyaha dönmesi leke değil
            r.append(("LEKE", q[4], [round(float(v) / k, 1) for v in q[:4]]))
    return p, r


sb.sayfa = bak; ISA = {}; _eski = sb.vektor.isaretler
def _al(d, L): ISA.clear(); ISA.update(_eski(d, L)); return dict(ISA)
sb.vektor.isaretler = _al
if __name__ == "__main__":
    for a in ar:
        d, _, p = a.partition(":"); r = sb.dene(d, [int(x) for x in p.split(",")] if p else None); json.dump(r, open(S + "leke_%s.json" % d, "w"), ensure_ascii=False); y = [(p, q) for p, k in r for q in k if q[0] != "LEKE"]; l = [(p, q) for p, k in r for q in k if q[0] == "LEKE"]
        print(f"{d}: yutulan {len(y)}, leke {len(l)} (slayt {sorted({p for p, _ in l})[:20]})", flush=True)
        for p in sorted({p for p, _ in y}): print("   s%d: %s" % (p, ", ".join("%s %.2f %s" % (q[0], q[1], [round(v) for v in q[2][:2]]) for s, q in y if s == p)[:330]), flush=True)
