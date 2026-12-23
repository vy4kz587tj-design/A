"""Şekil yazılarının yerini (pt) okur, elle etiket eklerken ölçü almak için: python3 -I bin/arac/etiketoku.py <deste> <sayfa> [x0 y0 x1 y1] [px/pt=6] [yatay esneme=1]
Kalemsiz slaytı büyütüp 3 biçimde okur (düz, tek renk kanalı, eşiklenmiş), satır satır birleştirip yazar."""
import sys, os, io, subprocess
sys.path.insert(0, "/home/user/a/tus-gis/bin/arac"); sys.path.insert(0, "/home/user/a/tus-gis/bin")
import numpy as np, pypdfium2, slss
from PIL import Image, ImageOps
from concurrent.futures import ThreadPoolExecutor
a = sys.argv[1:]; d, p = a[0], int(a[1]); v = [float(x) for x in a[2:]]; pw, ph, _ = slss.words(d)[p - 1]
x0, y0, x1, y1 = v[:4] if len(v) >= 4 else (0, 0, pw, ph); k = v[4] if len(v) > 4 else 6; es = v[5] if len(v) > 5 else 1
g = pypdfium2.PdfDocument(slss.ocr_kaynak(os.path.join(slss.SLIDES, d + ".pdf")))[p - 1]; I = g.render(scale=k * pw / g.get_size()[0]).to_pil().convert("RGB").crop([int(q * k) for q in (x0, y0, x1, y1)])
if es != 1: I = I.resize((int(I.width * es), I.height), Image.LANCZOS)
R, G, B = I.split(); V = [I.convert("L"), ImageOps.autocontrast(G, cutoff=2), ImageOps.autocontrast(R, cutoff=2), ImageOps.invert(ImageOps.autocontrast(I.convert("L"), cutoff=2))]
def oku(q):
    im, psm = q; b = io.BytesIO(); im.save(b, "PNG"); t = subprocess.run(["tesseract", "-", "-", "--psm", psm, "-l", "eng", "--dpi", "300", "tsv"], input=b.getvalue(), capture_output=True, env=dict(os.environ, OMP_THREAD_LIMIT="1")).stdout.decode("utf-8", "replace")
    return [(float(c[10]), c[11].strip(), x0 + int(c[6]) / k / es, y0 + int(c[7]) / k, x0 + (int(c[6]) + int(c[8])) / k / es, y0 + (int(c[7]) + int(c[9])) / k) for c in (s.split("\t") for s in t.split("\n")[1:]) if len(c) > 11 and c[11].strip() and float(c[10]) > 25]
W = []
for L in ThreadPoolExecutor(4).map(oku, [(im, s) for im in V for s in ("11", "6")]):
    for w in L:
        if not any(ch.isalnum() for ch in w[1]): continue
        e = [u for u in W if min(u[4], w[4]) - max(u[2], w[2]) > 0.4 * min(u[4] - u[2], w[4] - w[2]) and min(u[5], w[5]) - max(u[3], w[3]) > 0.4 * min(u[5] - u[3], w[5] - w[3])]
        if not e: W.append(w)
        elif w[0] > max(u[0] for u in e) + 3: W = [u for u in W if u not in e] + [w]
S = []
for w in sorted(W, key=lambda w: (w[3] + w[5], w[2])):
    for s in S:
        if any(min(u[5], w[5]) - max(u[3], w[3]) > 0.5 * min(u[5] - u[3], w[5] - w[3]) and -2 < max(u[2], w[2]) - min(u[4], w[4]) < 1.2 * max(u[5] - u[3], w[5] - w[3]) for u in s): s.append(w); break
    else: S.append([w])
for s in S: s.sort(key=lambda w: w[2]); print('["%s",%.1f,%.1f,%.1f,%.1f]  %s' % (" ".join(w[1] for w in s), min(w[2] for w in s), min(w[3] for w in s), max(w[4] for w in s), max(w[5] for w in s), "/".join("%d" % w[0] for w in s)))
