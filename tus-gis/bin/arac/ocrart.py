# resim içi yazıyı yalnız kalem izi bir resmin üstüne değen sayfalarda yeniden oku; ötekilerde eski okuma aynen geçerli
import sys, os, json, time, concurrent.futures as cf
sys.path.insert(0, "/home/user/a/tus-gis/bin")
import slss, pypdfium2, pypdfium2.raw as R
from PIL import ImageChops
Y, K = os.path.join(slss.SLIDES, "_yedek"), os.path.join(slss.SLIDES, "_kalemsiz")
def degisti(a):
    d, i, pw, ph, tam = a; p, q = (pypdfium2.PdfDocument(os.path.join(x, d + ".pdf"))[i - 1] for x in (Y, K)); gw, gh = p.get_size(); kut = [(0, 0, 1, 1)] if tam else []
    for o in p.get_objects(max_depth=4):
        if o.type != R.FPDF_PAGEOBJ_IMAGE: continue
        try: l, b, r, t = o.get_bounds() if hasattr(o, "get_bounds") else o.get_pos()
        except Exception: continue
        k = (l / gw, (gh - t) / gh, r / gw, (gh - b) / gh)
        if 0.05 < (k[2] - k[0]) * (k[3] - k[1]) < 0.94: kut.append(k)
    if not kut: return i, False
    x, y = (g.render(scale=360 / gw).to_pil().convert("RGB") for g in (p, q)); f = ImageChops.difference(x, y)
    for k in kut:
        c = [max(0, int(k[0] * x.width) - 2), max(0, int(k[1] * x.height) - 2), min(x.width, int(k[2] * x.width) + 3), min(x.height, int(k[3] * x.height) + 3)]
        if c[2] > c[0] and c[3] > c[1] and max(e[1] for e in f.crop(c).getextrema()) > 24: return i, True
    return i, False
def deste(d):
    t = time.time(); f = os.path.join(slss.RCACHE, d + ".json"); src = os.path.join(slss.SLIDES, d + ".pdf"); w = slss.words(d); oc = slss.ocr_sayfa(d); t1 = time.time()
    if slss.taze(f, d) and json.load(open(f)).get("_v") == slss.RSUR: print(d, "zaten taze", flush=True); return
    try: e = json.load(open(f, encoding="utf-8"))
    except OSError: e = {}
    if e.pop("_v", 0) != slss.RSUR: e = {}; ye = list(range(1, len(w) + 1)); var = False
    else: var = True
    with cf.ProcessPoolExecutor(4) as ex:
        if var: ye = [i for i, c in ex.map(degisti, [(d, i, p[0], p[1], i in oc) for i, p in enumerate(w, 1)], chunksize=4) if c]
        yeni = {k: v for k, v in e.items() if int(k) not in ye}
        for i, r in ex.map(slss._resim_ocr, [(slss.ocr_kaynak(src), i, w[i - 1][0], w[i - 1][1], [] if i in oc else w[i - 1][2], i in oc) for i in ye]):
            if r: yeni[str(i)] = r
    json.dump({**yeni, "_v": slss.RSUR}, open(f, "w", encoding="utf-8"), ensure_ascii=False)
    print(d, len(w), "sayfa, kelime", sum(len(p[2]) for p in w), "| yazı katmansız", len(oc), "| yeniden okunan", len(ye), "| kelime %.0f sn, resim %.0f sn" % (t1 - t, time.time() - t1), flush=True)
for d in sys.argv[1:]: deste(d)
print("BITTI", flush=True)
