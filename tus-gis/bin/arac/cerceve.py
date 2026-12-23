"""soru kesitinin çerçevesi doğru satırları mı gösteriyor: python3 -I cerceve.py <çıktı öneki|-> <deste>...
hl'deki kelimelerin eksiği (e) ve çerçevedeki yabancı kelime payı (y) ölçülür, şüpheliler basılır"""
import sys, os
sys.path.insert(0, "/home/user/a/tus-gis/bin"); os.chdir("/home/user/a/tus-gis")
import slss, soru, pypdfium2, concurrent.futures as cf
from PIL import Image, ImageDraw, ImageFont
def is_(d):
    cik = []; P = pypdfium2.PdfDocument("slides/%s.pdf" % d)
    for i, q in enumerate(soru.oku(d)[0], 1):
        hl = q.get("hl", "")
        if not hl or hl[:1] == "-": continue
        g = q.get("_d"); ans = q["o"][g] if isinstance(g, int) else q["o"][0]
        try: p, fr, rows, lh, pw, ph = slss.yer_satir(d, int(q["p"]), hl, ans, q["stem"])
        except Exception as e: print(d, i, "HATA", e); continue
        T = slss._tk(" ".join(x["text"] for r in rows for x in r)); H = slss._tk(hl.replace("…", " "))
        K = set(slss._tk(q.get("cumle") or q.get("why") or q.get("kanit") or "")) | set(H) | set(slss._tk(q["stem"])) | {t for o in q["o"] for t in slss._tk(o)}
        if not T or not H: continue
        e = 1 - slss._hit(set(H), set(T)) / max(1, len(set(H))); y = 1 - slss._hit(set(T), K) / max(1, len(set(T)))
        if e > 0.12 or y > 0.5:
            s = 760 / pw; im = P[p - 1].render(scale=s).to_pil().convert("RGB")
            if fr:
                ImageDraw.Draw(im).rectangle([v * s for v in fr], outline=(220, 0, 0), width=3); m = 45 * s
                im = im.crop((0, max(0, int(fr[1] * s - m)), im.width, min(im.height, int(fr[3] * s + m))))
            cik.append((d, i, p, round(e, 2), round(y, 2), q["stem"], ans, hl, im))
    return cik
if __name__ == "__main__":
    with cf.ProcessPoolExecutor(3) as ex: R = [x for r in ex.map(is_, sys.argv[2:]) for x in r]
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13); K = []
    for d, i, p, e, y, st, an, hl, im in R:
        print(d, "#%d s%d e%.2f y%.2f | %s | %s" % (i, p, e, y, st[:50], hl[:60])); W = 500
        im = im.resize((W, max(1, int(im.height * W / im.width)))); c = Image.new("RGB", (W, im.height + 36), (255, 255, 255)); c.paste(im, (0, 36)); g = ImageDraw.Draw(c)
        g.text((3, 1), ("%s #%d s%d e%.1f y%.1f %s" % (d[3:], i, p, e, y, st))[:72], fill=(0, 0, 0), font=F); g.text((3, 18), "→ " + an[:68], fill=(180, 0, 0), font=F); K.append(c)
    if sys.argv[1] != "-" and K:
        n = 0
        while K:
            hh = [0] * 4; col = [[] for _ in range(4)]
            while K:
                j = hh.index(min(hh))
                if hh[j] + K[0].height > 2300: break
                k = K.pop(0); col[j].append((hh[j], k)); hh[j] += k.height + 6
            C = Image.new("RGB", (2024, max(hh)), (90, 90, 90)); [C.paste(k, (j * 506, y)) for j, l in enumerate(col) for y, k in l]; C.save(sys.argv[1] + "%d.png" % n); print(n, C.size); n += 1
