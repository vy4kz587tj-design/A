"""gnciz.py <dosya.goodnotes> <çıktı.png> [en px] [x0,y0,x1,y1 (tahtanın yüzdesi)] [örnek.goodnotes ...]: tahtayı dosyanın KENDİ kayıtlarından çizer (gri not + üyeleri kat sırasıyla), kayıt iskeletini gerçek örneklerle karşılaştırır"""
import sys, io, struct, zipfile, collections
import pypdfium2
from PIL import Image, ImageDraw


def vi(b, i):
    n = s = 0
    while True:
        c = b[i]; i += 1; n |= (c & 127) << s; s += 7
        if c < 128: return n, i


def coz(b):
    i, o = 0, []
    while i < len(b):
        k, i = vi(b, i); f, t = k >> 3, k & 7
        if t == 0: v, i = vi(b, i)
        elif t == 1: v = struct.unpack("<d", b[i:i + 8])[0]; i += 8
        elif t == 5: v = struct.unpack("<f", b[i:i + 4])[0]; i += 4
        elif t == 2:
            n, i = vi(b, i); v = b[i:i + n]; i += n
            if len(v) != n: raise ValueError
        else: raise ValueError
        if f == 0: raise ValueError
        o.append((f, t, v))
    return o


def akis(b):
    i, L = 0, []
    while i < len(b): n, i = vi(b, i); L.append(b[i:i + n]); i += n
    return L


def g(b, *yol):
    for f in yol:
        if b is None: return None
        b = next((v for ff, _, v in coz(b) if ff == f), None)
    return b


def iskelet(b, der=0):
    o = []
    for f, t, v in coz(b):
        if t == 2 and v:
            try: v.decode().isprintable() or 1 / 0; a = "yazı"
            except Exception:
                try: a = iskelet(v, der + 1)
                except Exception: a = "bayt"
        else: a = {0: "v", 1: "d", 2: "boş", 5: "f"}[t]
        o.append((f, a))
    return tuple(o)


def ac(yol):
    z = zipfile.ZipFile(yol); assert z.testzip() is None; n = next(x for x in z.namelist() if x.startswith("notes/")); L = akis(z.read(n)); return z, [(L[i], L[i + 1]) for i in range(0, len(L) - 1, 2)]


if __name__ == "__main__":
    z, K = ac(sys.argv[1]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 1800; ek = {n.split("/")[1]: n for n in z.namelist() if n.startswith("attachments/")}; notu, par = {}, []
    f2 = lambda b: [v for _, _, v in coz(b)]
    for h, b in K:
        t, _, q = coz(b)[0]
        if t == 20: notu[g(h, 1)] = (f2(g(q, 20, 1)), f2(g(q, 21, 2)), f2(g(q, 30)), f2(g(q, 7, 1)))
    for h, b in K:
        t, _, q = coz(b)[0]
        if t == 1:
            gr = g(h, 20); k = notu[gr][0] if gr else (0, 0); assert gr == (g(q, 100, 1) if gr else None); x, y = f2(g(q, 2, 1)); w, s = f2(g(q, 2, 2)); cx, cy = f2(g(q, 3, 1)); assert abs(cx - x - w / 2) < 1 and abs(cy - y - s / 2) < 1
            par.append((f2(g(q, 5, 1)) if g(q, 5) else [0, 0], x + k[0], y + k[1], w, s, g(h, 4).decode(), gr))
            if gr: n = notu[gr]; assert -1 <= x and x + w <= n[1][0] + 1 and -1 <= y and y + s <= n[1][1] + 1, "üye notun dışında"; assert par[-1][0] > n[3], "üye notun altında"
    kul = {p[5] for p in par}; print("öğe", len(K), "| not", len(notu), [tuple(round(v) for v in n[1][:2]) for n in notu.values()], "| PDF parçası", len(par), "üye", sum(p[6] is not None for p in par), "| ek", len(ek), "kullanılmayan", len(set(ek) - kul), "eksik", len(kul - set(ek)))
    if len(sys.argv) > 5:
        O = collections.defaultdict(set)
        for y in sys.argv[5:]:
            for h, b in ac(y)[1]: O[coz(b)[0][0]].add((iskelet(h), iskelet(b)))
        C = collections.Counter((coz(b)[0][0], (iskelet(h), iskelet(b)) in O[coz(b)[0][0]]) for h, b in K); print("gerçek örnekle aynı iskelet (tür, aynı mı):", dict(C))
        for h, b in K:
            t = coz(b)[0][0]
            if (iskelet(h), iskelet(b)) not in O[t]: print("FARK", t, iskelet(h), iskelet(b)); [print("  örnek", x) for x in list(O[t])[:3]]; break
    kutu = [(p[1], p[2], p[1] + p[3], p[2] + p[4]) for p in par] + [(*n[0], n[0][0] + n[1][0], n[0][1] + n[1][1]) for n in notu.values()]; X0, Y0, X1, Y1 = min(k[0] for k in kutu), min(k[1] for k in kutu), max(k[2] for k in kutu), max(k[3] for k in kutu)
    if len(sys.argv) > 4 and sys.argv[4] != "-": a = [float(v) / 100 for v in sys.argv[4].split(",")]; X0, Y0, X1, Y1 = X0 + a[0] * (X1 - X0), Y0 + a[1] * (Y1 - Y0), X0 + a[2] * (X1 - X0), Y0 + a[3] * (Y1 - Y0)
    s = W / (X1 - X0); T = Image.new("RGB", (W, round((Y1 - Y0) * s)), (51, 51, 51)); D = ImageDraw.Draw(T); on = {}
    for n in notu.values(): D.rectangle([(n[0][0] - X0) * s, (n[0][1] - Y0) * s, (n[0][0] + n[1][0] - X0) * s, (n[0][1] + n[1][1] - Y0) * s], fill=tuple(round(v * 255) for v in n[2][:3]))
    for _, x, y, w, h, a, _ in sorted(par, key=lambda p: p[0]):
        if x > X1 or x + w < X0 or y > Y1 or y + h < Y0: continue
        if a not in on: p = pypdfium2.PdfDocument(z.read(ek[a]))[0]; on[a] = p.render(scale=max(0.02, w * s / p.get_size()[0])).to_pil().convert("RGB")
        T.paste(on[a], (round((x - X0) * s), round((y - Y0) * s)))
    T.save(sys.argv[2]); print("tahta %.0f x %.0f pt" % (X1 - X0, Y1 - Y0), T.size)
