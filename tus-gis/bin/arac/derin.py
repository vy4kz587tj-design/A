"""Resimli slaytların kalemsiz hâlini büyütüp iki biçimde okur: şekil yazılarının tam listesi (tamamla.py'nin ikinci kaynağı).
python3 -I bin/arac/derin.py <klasör> <deste>... [-j 3] → <klasör>/derin_<deste>.json {slayt: [[kelime, x0, üst, x1, alt, güven]]} (pt)"""
import sys, os, io, json, time, subprocess, collections, concurrent.futures as cf
sys.path.insert(0, "/home/user/a/tus-gis/bin")
import numpy as np, pypdfium2, slss
from PIL import Image, ImageOps
def resimler(yol):
    """sayfa → resimlerin kapladığı kutu (px sırası: x0, üst, x1, alt pt); her sayfada yinelenen zemin resmi sayılmaz"""
    D = pypdfium2.PdfDocument(yol); T = collections.Counter(); L = {}
    for i, g in enumerate(D, 1):
        W, H = g.get_size(); L[i] = []
        for o in g.get_objects(filter=[pypdfium2.raw.FPDF_PAGEOBJ_IMAGE], max_depth=1):
            try: x0, y0, x1, y1 = o.get_pos() if hasattr(o, "get_pos") else o.get_bounds(); px = o.get_px_size()
            except Exception: continue
            k = (tuple(px), round(x0), round(y0), round(x1), round(y1)); T[k] += 1; L[i].append((k, (max(0, x0), max(0, H - y1), min(W, x1), min(H, H - y0)), W, H))
    out = {}
    for i, R in L.items():
        B = [b for k, b, W, H in R if T[k] <= max(3, 0.3 * len(D)) and (b[2] - b[0]) * (b[3] - b[1]) > 0.02 * W * H]
        if B: out[i] = (min(b[0] for b in B), min(b[1] for b in B), max(b[2] for b in B), max(b[3] for b in B))
    return out
def sayfa(a):
    d, p, kt = a; pw, ph, _ = slss.words(d)[p - 1]; g = pypdfium2.PdfDocument(slss.ocr_kaynak(os.path.join(slss.SLIDES, d + ".pdf")))[p - 1]; W0, H0 = g.get_size(); o = pw / W0; k = min(4.5, 3400 / pw)
    x0, y0, x1, y1 = (v * o for v in kt); x0, y0, x1, y1 = max(0, x0 - 4), max(0, y0 - 4), min(pw, x1 + 4), min(ph, y1 + 4); I = g.render(scale=k * o).to_pil().convert("RGB").crop([int(q * k) for q in (x0, y0, x1, y1)]); W = []
    for im in (I.convert("L"), ImageOps.autocontrast(I.split()[1], cutoff=2)):
        b = io.BytesIO(); im.save(b, "PNG")
        try: t = subprocess.run(["tesseract", "-", "-", "--psm", "11", "-l", "eng+tur", "--dpi", "300", "tsv"], input=b.getvalue(), capture_output=True, timeout=60, env=dict(os.environ, OMP_THREAD_LIMIT="1")).stdout.decode("utf-8", "replace")
        except subprocess.TimeoutExpired: continue
        for c in (s.split("\t") for s in t.split("\n")[1:]):
            if len(c) < 12 or float(c[10]) < 60 or sum(h.isalpha() for h in c[11]) < 3: continue
            w = [c[11].strip(), round(x0 + int(c[6]) / k, 1), round(y0 + int(c[7]) / k, 1), round(x0 + (int(c[6]) + int(c[8])) / k, 1), round(y0 + (int(c[7]) + int(c[9])) / k, 1), float(c[10])]
            e = [u for u in W if min(u[3], w[3]) - max(u[1], w[1]) > 0.4 * min(u[3] - u[1], w[3] - w[1]) and min(u[4], w[4]) - max(u[2], w[2]) > 0.4 * min(u[4] - u[2], w[4] - w[2])]
            if not e: W.append(w)
            elif w[5] > max(u[5] for u in e): W = [u for u in W if u not in e] + [w]
    return p, W
if __name__ == "__main__":
    A = sys.argv[1:]; n = int(A[A.index("-j") + 1]) if "-j" in A else 3; A = A[:A.index("-j")] if "-j" in A else A
    for d in A[1:]:
        t0 = time.time(); R = resimler(os.path.join(slss.SLIDES, d + ".pdf")); sys.path.insert(0, "/home/user/a/tus-gis/bin/arac"); import proto; sl = set(proto.slaytlar(d))
        with cf.ProcessPoolExecutor(n) as ex: J = {p: W for p, W in ex.map(sayfa, [(d, p, b) for p, b in R.items() if p in sl]) if W}
        json.dump(J, open(f"{A[0]}/derin_{d}.json", "w"), ensure_ascii=False); print(d, "resimli slayt", len(R), "yazılı", len(J), "kelime", sum(map(len, J.values())), "| %d sn" % (time.time() - t0), flush=True)
