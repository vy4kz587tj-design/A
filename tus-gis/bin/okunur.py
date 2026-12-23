# -*- coding: utf-8 -*-
"""Fosforlu slaytta her basılı kelime okunuyor mu? Ham slayttaki harf biçimi, çıktıda sarının üstünde koyu olarak aranır.
denet.py yalnız ham slaytın koyu piksellerine bakıyordu; koyu zemindeki açık yazının sarının altında silinmesini görmüyordu.
Kullanım: python3 -I bin/okunur.py <deste>[:sayfa,sayfa] ...   → deste başına okunmayan kelimeler (0 olmalı; ° resim içi yazı)
          python3 -I bin/okunur.py --urun <deste> ...           → teslim edilen iki dosyanın kendisi (tahta PDF'i + .goodnotes parçaları) aynı ölçüyle denetlenir
Neden --urun: slayt tek başına doğru çizilirken tahtaya küçültülüp konunca yazısı silinebiliyordu; ara dosyaya bakmak yetmez."""
import concurrent.futures as cf, json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pikepdf
import proto, slss, vektor
from PIL import Image, ImageFilter

SERIT = re.compile(rb"q\s+n ([\d.-]+) ([\d.-]+) ([\d.-]+) ([\d.-]+) re W\* n\s+[\d.-]+ 0 0 [\d.-]+ [\d.-]+ [\d.-]+ cm\s+/FormXob\.SC(\d+) Do\s+Q")      # klasik.serit
DPI = 200         # 96 iken küçük etiketlerde bir piksellik kayma "okunmuyor" sayılıyordu
_LUM = np.array([0.2126, 0.7152, 0.0722])


def _bas(pdf, a, b, t, ad):
    """poppler: karışım modlarını Apple ile aynı çiziyor (pdfium form içinde farklı)"""
    subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(a), "-l", str(b), "-png", pdf, os.path.join(t, ad)], check=True, stderr=subprocess.DEVNULL)
    return {int(f[len(ad) + 1:-4]): os.path.join(t, f) for f in os.listdir(t) if f.startswith(ad + "-")}


def _kelime(ham, son, w, k, pay):
    """(okunurluk 0-1 ya da None, kelime sarının altında mı): zemin rengi ham slaytta kutunun üst-alt kenarından ölçülür (kalın harfte en sık renk yazının kendisi çıkıyor);
    zeminden ayrışan pikseller harftir, çıktıda aynı yerler çevresinden koyu olmalı. Zemini kararan kutu sarı değilse de okunmaz sayılır"""
    h = w["bottom"] - w["top"]; y0, y1 = max(0, round((w["top"] - pay * h) * k)), round((w["bottom"] + pay * h) * k) + 1; x0, x1 = max(0, int(w["x0"] * k)), int(w["x1"] * k) + 1
    a = ham[y0:y1, x0:x1].astype(np.int16); b = son[y0:y1, x0:x1].astype(np.int16)
    if a.shape[0] < 5 or a.shape[1] < 3 or a.shape != b.shape: return None, False
    z = vektor._kenar_rengi(a, max(1, round(0.1 * len(a))))
    u, t = max(1, round(0.12 * len(a))), max(1, round(0.16 * len(a))); a, b = a[u:-t].reshape(-1, 3), b[u:-t].reshape(-1, 3)      # altçizgi ölçüye girmesin
    if len(a) < 15: return None, False
    uz = np.abs(a - z).max(axis=1); tepe = np.sort(uz)[int(0.97 * len(uz))]
    if tepe < 40: return None, False                                             # ham slaytta da seçilmiyor
    harf, bos = uz > 0.7 * tepe, uz < 0.2 * tepe
    if harf.sum() < 6 or bos.sum() < 6: return None, False
    zs = np.median(b[bos], axis=0); L = b @ _LUM; lz = float(np.median(L[bos]))
    if not (zs[0] > 190 and zs[1] > 170 and zs[2] < 110): return (0.0, True) if np.abs(zs - z).max() > 45 and lz < 110 else (None, False)      # fosforlu değil; karardıysa siyah kutu
    return float((lz - L[harf] > 45).mean()), True


def sayfa(a):
    d, p, hf, sf, *nf = a; ham, son = Image.open(hf).convert("RGB"), Image.open(sf).convert("RGB")
    if son.size != ham.size: son = son.resize(ham.size)
    pw, ph, ws = slss.words(d)[p - 1]; k = ham.width / pw; kay, n = [], 0; ham, son = np.asarray(ham), np.asarray(son); oc = p in slss.ocr_sayfa(d)
    kal = (np.asarray(Image.open(nf[0]).convert("L").resize((ham.shape[1], ham.shape[0]))) < 235) if nf and nf[0] else None      # el yazısı notun altında kalan kelime ölçülmez
    for w, res in [(w, "°" if oc else "") for w in ws] + [(w, "°") for w in slss.resim_yazi(d).get(p, [])]:
        if sum(c.isalnum() for c in w["text"]) < 2: continue
        if kal is not None and (q := kal[int(w["top"] * k):int(w["bottom"] * k) + 1, int(w["x0"] * k):int(w["x1"] * k) + 1]).size and q.mean() > 0.02: continue
        o, sari = _kelime(ham, son, w, k, 0.2 if res else 0); n += sari
        if o is not None and o < 0.55: kay.append((res + w["text"], round(o, 2), [round(float(w[u]), 2) for u in ("x0", "top", "x1", "bottom")]))
    return p, n, kay


def kapat(d, kay):
    """resim içinde okunaksız kalan yazılar idx/kapali/<deste>.json'a eklenir: vektor.isaret o öbeğe sarı koymaz. → eklenen sayfalar"""
    f = os.path.join(slss.ROOT, "idx", "kapali", d + ".json"); os.makedirs(os.path.dirname(f), exist_ok=True); e = vektor._kapali(d); yeni = []
    for p, k in kay:
        b = [q[2] for q in k if q[0][0] == "°" and q[2] not in e.get(str(p), [])]
        if b: e[str(p)] = e.get(str(p), []) + b; yeni.append(p)
    if yeni: json.dump(e, open(f, "w"))
    return yeni


def dene(d, sec=None, tur=3):
    """kitap üretmeden: fosforlu slaytlar (notlar hariç) geçici dosyaya kurulur, kalemsiz ham slaytla kelime kelime karşılaştırılır"""
    src = slss.ocr_kaynak(os.path.join(slss.SLIDES, d + ".pdf")); sl = sec or list(proto.slaytlar(d)); isa = vektor.isaretler(d, sl); slss.resim_yazi(d)
    with tempfile.TemporaryDirectory() as t, cf.ProcessPoolExecutor(4) as ex:
        S = pikepdf.open(src); D = pikepdf.new(); son = os.path.join(t, "son.pdf")
        for p in sl:
            ic, ky, pw, ph, _ = vektor.slayt_kur(D, S, None, d, p, isa[p]); pg = D.add_blank_page(page_size=(pw, ph)); pg.obj["/Resources"] = ky; pg.obj["/Contents"] = D.make_stream(ic)
        D.save(son); m = -(-len(sl) // 8); H, C = {}, {}
        A = [ex.submit(_bas, src, p, p, t, "h%d" % p) for p in sl]; B = [ex.submit(_bas, son, x, min(len(sl), x + m - 1), t, "s%d" % x) for x in range(1, len(sl) + 1, m)]
        for f in A: H.update(f.result())
        for f in B: C.update(f.result())
        r = list(ex.map(sayfa, [(d, p, H[p], C[i]) for i, p in enumerate(sl, 1)], chunksize=4))
    top = sum(n for _, n, _ in r); kay = [(p, k) for p, _, k in r if k]
    print(f"{d}: {len(sl)} slayt, fosforlu {top} kelime, okunmayan {sum(len(k) for _, k in kay)}" + "".join("\n   s%d: %s" % (p, ", ".join("%s %.2f" % q[:2] for q in k[:8])) for p, k in kay[:25]), flush=True)
    yeni = kapat(d, kay) if tur else []
    if yeni: print(f"   sarısız bırakılan resim yazısı: {len(yeni)} slayt, yeniden bakılıyor", flush=True); return dene(d, yeni, tur - 1)
    return kay


def urun(d):
    """tahta PDF'inin sol panosu, .goodnotes slayt parçaları ve soru sayfalarındaki kesitler ham slaytla karşılaştırılır"""
    import io, zipfile, gntahta, tahta
    ders, konu = proto.DECKS[d]; sl = list(proto.slaytlar(d)); n = len(sl); o = os.path.join(slss.ROOT, "out", ""); src = slss.ocr_kaynak(os.path.join(slss.SLIDES, d + ".pdf")); kl = slss.kalem(d)
    K = pikepdf.open(f"{o}{ders} - {konu}.pdf"); kutu = [[float(v) for v in p.mediabox] for p in K.pages]; W_, H_, _, og = tahta.yerlesim([(k[2] - k[0], k[3] - k[1]) for k in kutu], n); S = [g for g in og if g[0] == "S"]
    slss.words(d); slss.ocr_sayfa(d); slss.resim_yazi(d)
    with tempfile.TemporaryDirectory() as t, cf.ProcessPoolExecutor(4) as ex:
        z = zipfile.ZipFile(f"{o}BEYAZ TAHTA - {konu}.goodnotes"); E = [i for i in z.infolist() if i.filename.startswith("attachments/")][2:]; sira = sorted(og, key=lambda g: "QKSY".index(g[0])); D = pikepdf.new(); Q = pikepdf.new(); qs = []
        for g, i in zip(sira, E):
            if g[0] in "SQ":
                with pikepdf.open(io.BytesIO(z.read(i))) as e: (D if g[0] == "S" else Q).pages.extend(e.pages)
                if g[0] == "Q": qs.append(g[1])
        D.save(t + "/gn.pdf"); Q.save(t + "/gq.pdf"); m = -(-n // 6); nq = len(qs); mq = max(1, -(-nq // 4))
        H = [ex.submit(_bas, src, p, p, t, "h%d" % p) for p in sl]; G = [ex.submit(_bas, t + "/gn.pdf", x, min(n, x + m - 1), t, "g%d" % x) for x in range(1, n + 1, m)]; T = [ex.submit(_bas, t + "/gq.pdf", x, min(nq, x + mq - 1), t, "q%d" % x) for x in range(1, nq + 1, mq)]
        N = [ex.submit(_bas, kl, p, p, t, "n%d" % p) for p in sl] if kl else []; R = [ex.submit(_satir, f"{o}BEYAZ TAHTA - {konu}.pdf", [g for g in S if g[3] == y], [slss.words(d)[sl[g[1]] - 1][0] for g in S if g[3] == y], t) for y in sorted({g[3] for g in S})]
        top = lambda L: {k: v for f in L for k, v in f.result().items()}; H, G, T, N, R = top(H), top(G), top(T), top(N), top(R)
        for ad, C in (("tahta PDF", {i: R[i - 1] for i in range(1, n + 1)}), ("goodnotes", G)):
            r = list(ex.map(sayfa, [(d, p, H[p], C[i], N.get(p)) for i, p in enumerate(sl, 1)], chunksize=4)); kay = [(p, k) for p, _, k in r if k]
            print(f"{d} {ad}: {n} slayt, fosforlu {sum(x for _, x, _ in r)} kelime, okunmayan {sum(len(k) for _, k in kay)}" + "".join("\n   s%d: %s" % (p, ", ".join("%s %.2f" % q[:2] for q in k[:8])) for p, k in kay[:20]), flush=True)
        kes = []      # soru sayfalarındaki kesit = GoodNotes slayt parçasının aynı yeri mi
        for j, q in enumerate(qs, 1):
            im = Image.open(T[j]).convert("RGB"); k = im.width / (kutu[q][2] - kutu[q][0]); boy = kutu[q][3] - kutu[q][1]
            for v in gntahta.KESIT.finditer(K.pages[q].Contents.read_bytes()):
                x, y, w, h, a, _, e, f = (float(u) for u in v.groups()[:8]); s = int(v.group(9).split(b"SL")[1]); i = sl.index(s) + 1; sm = Image.open(G[i]).convert("RGB"); ks = sm.width / slss.words(d)[s - 1][0]; ph = slss.words(d)[s - 1][1]; x0, y0 = (x - e) / a, (y - f) / a
                A = im.crop([round(u * k) for u in (x - kutu[q][0], boy - (y - kutu[q][1]) - h, x - kutu[q][0] + w, boy - (y - kutu[q][1]))]); B = sm.crop([round(u * ks) for u in (x0, ph - y0 - h / a, x0 + w / a, ph - y0)]).resize(A.size, Image.BOX)
                A, B = (np.asarray(u.filter(ImageFilter.GaussianBlur(3)), np.int16) for u in (A, B)); kes.append((round(float(np.abs(A - B).mean()), 1), q + 1, s))
        kot = [c for c in kes if c[0] > 22]; SL_ = json.load(open(os.path.join(slss.ROOT, "idx", "serit", d + ".json"))); sat = []      # bölünmüş cümle satırları: her kelimesi okunuyor mu
        for j, q in enumerate(qs, 1):
            im = Image.open(T[j]).convert("RGB"); k = im.width / (kutu[q][2] - kutu[q][0]); boy = kutu[q][3] - kutu[q][1]
            for v in SERIT.finditer(K.pages[q].Contents.read_bytes()):
                x, y, w, h = (float(u) for u in v.groups()[:4]); s, a0, t0, a1, b0 = SL_[int(v.group(5))]; ham = Image.open(H[s]).convert("RGB"); kh = ham.width / slss.words(d)[s - 1][0]
                B = ham.crop([round(u * kh) for u in (a0, t0, a1, b0)]); A = im.crop([round(u * k) for u in (x - kutu[q][0], boy - (y - kutu[q][1]) - h, x - kutu[q][0] + w, boy - (y - kutu[q][1]))]).resize(B.size, Image.BICUBIC); hh = (b0 - t0) / 1.22
                for w_ in slss.words(d)[s - 1][2]:
                    if sum(c.isalnum() for c in w_["text"]) < 2 or w_["x0"] < a0 or w_["x1"] > a1 or not t0 <= w_["top"] <= t0 + 0.3 * hh or not b0 - 0.4 * hh <= w_["bottom"] <= b0: continue
                    o, sari = _kelime(np.asarray(B), np.asarray(A), dict(w_, x0=w_["x0"] - a0, x1=w_["x1"] - a0, top=w_["top"] - t0, bottom=w_["bottom"] - t0), kh, 0); sat.append((o, q + 1, s, w_["text"])) if o is not None else None
        ko = sorted(c for c in sat if c[0] < 0.45); print(f"{d} cümle satırları: {len(SL_)} satır, {len(sat)} kelime, okunmayan {len(ko)}", [("s%d" % c[2], c[3], round(c[0], 2)) for c in ko[:8]], flush=True)
        print(f"{d} soru kesitleri: {len(kes)}, slayttan farklı {len(kot)}", sorted(kot, reverse=True)[:8], "| en büyük fark %.0f" % max([c[0] for c in kes] or [0]), flush=True)


def _satir(pdf, L, pw, t):
    """tahta PDF'inin bir slayt satırı tek seferde çizilir → {slayt sırası: png}"""
    import pypdfium2      # tahta tek dev sayfa: poppler her satır için bütün sayfanın resimlerini açıyor (satır başına 10 dk), pdfium yalnız kırpılan yeri (2-3 sn); tahtada karışım modu yok, iki çizici aynı sonucu verir
    x0, y0 = min(g[2] for g in L), L[0][3]; w = L[0][4]; k = DPI * pw[0] / w / 72; ad = os.path.join(t, "r%d" % L[0][1]); en, boy = max(g[2] + w for g in L) - x0, max(g[5] for g in L)
    D = pypdfium2.PdfDocument(pdf); p = D[0]; PW, PH = p.get_size(); im = p.render(scale=k, crop=(x0, max(0, PH - y0 - boy), max(0, PW - x0 - en), y0)).to_pil().convert("RGB"); out = {}
    for g in L:
        X, Y = round((g[2] - x0) * k), round((g[3] - y0) * k); f = "%s_%d.png" % (ad, g[1]); im.crop((X, Y, X + round(w * k), Y + round(g[5] * k))).save(f, compress_level=1); out[g[1]] = f
    return out


if __name__ == "__main__":
    if sys.argv[1:2] == ["--urun"]:
        for d in sys.argv[2:]: urun(d)
        sys.exit()
    for a in sys.argv[1:]: d, _, p = a.partition(":"); dene(d, [int(x) for x in p.split(",")] if p else None)
