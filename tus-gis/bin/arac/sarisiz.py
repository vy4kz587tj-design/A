"""Teslim dosyasında (.goodnotes) sarısız kalan şekil yazıları: python3 -I sarisiz.py <çıktı klasörü> <deste>...
Slaytlar dosyanın içindeki parçalardan çizilir, sarı bölgeler beyazla örtülür, resimlerde kalan yazı tesseract ile okunur.
Çıktı: <klasör>/<deste>.json = {slayt: [[kelime, x0, üst, x1, alt, güven, zemin oynaklığı, zemin açıklığı, yazının en açık kanalı]]} (pt)"""
import sys, os, io, re, json, zipfile, subprocess, time, concurrent.futures as cf
sys.path.insert(0, "/home/user/a/tus-gis/bin"); os.environ["OMP_THREAD_LIMIT"] = "1"
import numpy as np, pypdfium2, pypdfium2.raw as raw, pikepdf
from PIL import Image, ImageFilter
import slss, proto, tahta, gntahta
O = "/home/user/a/tus-gis/out/"; K = 3.0      # px/pt
RED = re.compile(r"www|https?:|\.(com|org|net|gov|edu)|copyr|©|compan|permission|reserved|reproduc|publish|display|saunders|elsevier|kluwer|lippincott|mcgraw|hill|shutter|alamy|stock|figure|fig\.|yükleniyor|kleniyor|wiley|pearson|cummings|benjamin|education|inc\.", re.I)

def slaytlar(d):
    """{slayt no: parça PDF baytları}"""
    ders, konu = proto.DECKS[d]; sl = list(proto.slaytlar(d)); P = pikepdf.open(f"{O}{ders} - {konu}.pdf"); kutu = [[float(v) for v in p.mediabox] for p in P.pages]
    og = tahta.yerlesim([(k[2] - k[0], k[3] - k[1]) for k in kutu], len(sl))[3]; z = zipfile.ZipFile(f"{O}BEYAZ TAHTA - {konu}.goodnotes"); E = [i for i in z.infolist() if i.filename.startswith("attachments/")]
    return {sl[g[1]]: z.read(i) for g, i in zip(gntahta.ekler(d, og), E) if g[0] == "S"}

def bolge(d, p, pw, ph):
    """slayttaki resimlerin kutuları (pt, üst-sol köken); tarama slaytta bütün sayfa"""
    if p in slss.ocr_sayfa(d): return [(0, 0, pw, ph)]
    g = pypdfium2.PdfDocument(slss.ocr_kaynak(os.path.join(slss.SLIDES, d + ".pdf")))[p - 1]; w, h = g.get_size(); k = pw / w; B = []
    for o in g.get_objects(max_depth=6):
        if o.type != raw.FPDF_PAGEOBJ_IMAGE: continue
        try: a = o.get_bounds() if hasattr(o, "get_bounds") else o.get_pos()
        except Exception: continue
        b = (max(0, a[0] * k), max(0, (h - a[3]) * k), min(pw, a[2] * k), min(ph, (h - a[1]) * k))
        if b[2] - b[0] > 40 and b[3] - b[1] > 25 and (b[2] - b[0]) * (b[3] - b[1]) > 0.012 * pw * ph: B.append(b)
    B.sort(key=lambda b: -(b[2] - b[0]) * (b[3] - b[1])); S = []
    for b in B:      # büyük resmin içinde kalan küçük parça ayrıca okunmaz
        if not any(b[0] >= c[0] - 2 and b[1] >= c[1] - 2 and b[2] <= c[2] + 2 and b[3] <= c[3] + 2 for c in S): S.append(b)
    return S if len(S) <= 6 else [(min(b[0] for b in S), min(b[1] for b in S), max(b[2] for b in S), max(b[3] for b in S))]

def sayfa(a):
    d, p, veri = a; pw, ph, _ = slss.words(d)[p - 1]; g = pypdfium2.PdfDocument(veri)[0]; k = K * pw / g.get_size()[0]; im = g.render(scale=k).to_pil().convert("RGB"); out = []
    A = np.asarray(im).astype(np.int16); sari = (A[..., 0] > 215) & (A[..., 1] > 185) & (A[..., 2] < 110)
    m = Image.fromarray((sari * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)); im2 = im.copy(); im2.paste((255, 255, 255), mask=m); M = np.asarray(m) > 0
    for b in bolge(d, p, pw, ph):
        c = im2.crop([int(v * K) for v in b]); s = 1.0
        if min(c.size) < 30: continue
        f = io.BytesIO(); c.convert("L").save(f, "PNG")
        try: t = subprocess.run(["tesseract", "-", "-", "--psm", "11", "-l", "eng", "--dpi", "216", "tsv"], input=f.getvalue(), capture_output=True, timeout=60).stdout.decode("utf-8", "replace")
        except subprocess.TimeoutExpired: continue
        for l in t.split("\n")[1:]:
            q = l.split("\t")
            if len(q) < 12 or not q[11].strip(): continue
            w, gv = q[11].strip(), float(q[10]); x, y, u, v = (int(i) for i in q[6:10]); harf = sum(c2.isalpha() for c2 in w); x0, y0, x1, y1 = b[0] + x / K, b[1] + y / K, b[0] + (x + u) / K, b[1] + (y + v) / K; h = y1 - y0
            if gv < 55 or harf < 3 or harf < 0.7 * len(w) or RED.search(w) or not 4 < h < 60 or not re.search(r"[aeiouyıöüAEIOUY]", w) or (x1 - x0) < 0.28 * h * len(w) or (x1 - x0) > 1.5 * h * len(w): continue
            if harf < 4 and gv < 80: continue
            X0, Y0, X1, Y1 = (int(i * K) for i in (x0, y0, x1, y1)); R = A[max(0, Y0 - 6):Y1 + 6, max(0, X0 - 6):X1 + 6]
            if M[Y0:Y1, X0:X1].mean() > 0.35 or not R.size: continue
            G = R.max(axis=2).astype(float); es = np.percentile(G, 60); zem = R[G >= es].astype(float); koyu = R[R.mean(axis=2) <= np.percentile(R.mean(axis=2), 8)]
            out.append([w, round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1), round(gv), round(float(R.mean(axis=2)[G >= es].std()), 1), round(float(zem.mean())), round(float(koyu.mean(axis=0).max()))])
    return p, out

if __name__ == "__main__":
    C = sys.argv[1]; os.makedirs(C, exist_ok=True)
    for d in sys.argv[2:]:
        t = time.time(); V = slaytlar(d); slss.words(d); slss.ocr_sayfa(d)
        with cf.ProcessPoolExecutor(4) as ex: r = {p: o for p, o in ex.map(sayfa, [(d, p, v) for p, v in V.items()], chunksize=2) if o}
        json.dump(r, open(f"{C}/{d}.json", "w"), ensure_ascii=False); print(d, "slayt", len(V), "sarısız kelimeli", len(r), "kelime", sum(map(len, r.values())), "| %.0f sn" % (time.time() - t), flush=True)
