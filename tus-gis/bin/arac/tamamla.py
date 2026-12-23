"""Sarısız kalan şekil yazılarını ekyazi.json'a ekler, yeniden çizip okuyarak doğrular, tutmayanı geri alır:
python3 -I tamamla.py <sarisiz.py klasörü> <deste>...   (önce sarisiz.py çalışır)
Çıktı: <klasör>/ek_<deste>.json = {slayt: [[satır, x0, üst, x1, alt, bayrak]]} + ekranda özet. El yazısı, telif satırı ve sözlükte olmayan okuma eklenmez."""
import sys, os, io, re, json, subprocess, difflib, time, concurrent.futures as cf
KOK = "/home/user/a/tus-gis"; sys.path.insert(0, KOK + "/bin"); sys.path.insert(1, KOK + "/bin/arac"); os.environ["OMP_THREAD_LIMIT"] = "1"
import numpy as np, pypdfium2, pikepdf
from PIL import Image, ImageFilter
import slss, vektor as V
from sarisiz import RED, slaytlar
F = KOK + "/qb/ekyazi.json"; K = 3.0
sade_ = lambda t: slss._norm(re.sub(r"^\W+|\W+$", "", t))

def sozluk(C):
    f = C + "/sozluk.json"
    if os.path.exists(f): return set(json.load(open(f)))
    from collections import Counter
    n = Counter()
    for a in sorted(os.listdir(KOK + "/idx/isaret")):
        d = a[:-5]
        if not d.startswith("k1_"): continue
        for _, _, ws in slss.words(d): n.update({sade_(w["text"]) for w in ws})
        for L in slss.resim_yazi(d).values(): n.update({sade_(w["text"]) for w in L if w.get("c", 0) >= 88})
    n.update("neutrophilopoiesis megakaryopoiesis lymphopoiesis monopoiesis thrombopoiesis hemocytoblast megakaryoblast promegakaryocyte metamyelocyte promyelocyte myeloblast normoblast proerythroblast eosinophilic basophilic neutrophilic".split())
    s = sorted(k for k in n if len(k) >= 3 and k.isalpha()); json.dump(s, open(f, "w")); return set(s)

def yaz(d, kayit):
    """{sayfa: kayıt} → ekyazi.json (biçim ve mtime korunur)"""
    st = os.stat(F); E = json.load(open(F, encoding="utf-8")); k = E.setdefault(d, {})
    for p, r in kayit.items():
        if r: k[p] = r
        else: k.pop(p, None)
    t = re.sub(r"\[\s+([^\[\]{}]*?)\s+\]", lambda m: "[" + re.sub(r"\s*\n\s*", " ", m.group(1)) + "]", json.dumps(E, ensure_ascii=False, indent=1)); assert json.loads(t) == E
    open(F + ".y", "w", encoding="utf-8").write(t); os.replace(F + ".y", F); os.utime(F, ns=(st.st_atime_ns, st.st_mtime_ns))

def duzelt(w, g, soz):
    """okunan kelime → (sözlükteki yazılışı, solda/sağda eksik harf) ya da None; baş/son harfi kaçmış okuma tamamlanır"""
    t = sade_(w)
    if t in soz: return (w, 0, 0) if g >= 60 else None
    if len(t) >= 6:
        for h in "abcdefghijklmnoprstuvyz":
            if h + t in soz: return h + w, 1, 0
            if t + h in soz: return w + h, 0, 1
        y = difflib.get_close_matches(t, [k for k in soz if abs(len(k) - len(t)) <= 1 and k[:2] == t[:2]], 1, 0.88)
        if y: return y[0], 0, 0
        if g >= 93 and not any(t in k for k in soz): return w, 0, 0
    return None

def aday(a):
    """slaytta sarısız kalan, sözlükten geçen satırlar: [{ad, k: kelimeler, b: kutu, f: bayrak}]; okuma = sarisiz.py + OCR önbelleğinin elenmiş kelimeleri"""
    d, p, veri, L, H, kalem, rz, soz = a; pw, ph, ws = slss.words(d)[p - 1]; ws = slss.katman(os.path.join(slss.SLIDES, d + ".pdf"))[p - 1][2] if p in slss.ocr_sayfa(d) else ws; g = pypdfium2.PdfDocument(veri)[0]; A = np.asarray(g.render(scale=K * pw / g.get_size()[0]).to_pil().convert("RGB")).astype(np.int16); I = A.mean(axis=2)
    sari = (A[..., 0] > 215) & (A[..., 1] > 185) & (A[..., 2] < 110); M = np.asarray(Image.fromarray((sari * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))) > 0; W = []
    for w, x0, y0, x1, y1, gv in sorted([tuple(w[:6]) for w in L] + [(w["text"], w["x0"], w["top"], w["x1"], w["bottom"], w["c"]) for w in H], key=lambda w: (-len(w[0]), -w[5])):
        w = re.sub(r"^\W+|[^\w)]+$", "", w); h = y1 - y0; harf = sum(c.isalpha() for c in w)
        if harf < 3 or harf < 0.7 * len(w) or RED.search(w) or not 3.5 < h < 60: continue
        q = duzelt(w, gv, soz)
        if not q: continue
        en = (x1 - x0) / max(1, len(w)); x0 -= q[1] * en; x1 += q[2] * en; X0, Y0, X1, Y1 = (int(max(0, v) * K) for v in (x0, y0, x1, y1)); R = I[Y0:Y1, X0:X1]
        if R.shape[0] < 8 or R.shape[1] < 12 or M[Y0:Y1, X0:X1].mean() > 0.35 or any(min(x1, u[3]) - max(x0, u[1]) > 0.3 * min(x1 - x0, u[3] - u[1]) and min(y1, u[4]) - max(y0, u[2]) > 0.3 * min(h, u[4] - u[2]) for u in W): continue
        if any(min(x1, v["x1"]) - max(x0, v["x0"]) > 0.3 * (x1 - x0) and min(y1, v["bottom"]) - max(y0, v["top"]) > 0.3 * h for v in ws): continue      # basılı yazı: burada işi yok
        if kalem is not None and kalem[int(y0 * 1.5):int(y1 * 1.5) + 1, int(x0 * 1.5):int(x1 * 1.5) + 1].mean() > 0.02: continue
        cev = np.concatenate([I[max(0, Y0 - 5):Y0, X0:X1].ravel(), I[Y1:Y1 + 5, X0:X1].ravel()]); cev = cev if cev.size else R.ravel(); acik = np.median(cev) < 120 and np.percentile(R, 97) > 165      # koyu zeminde açık yazı
        C = A[Y0:Y1, X0:X1].reshape(-1, 3); r = C.mean(axis=1); ko = C[r >= np.percentile(r, 94)].mean(axis=0) if acik else C[r <= np.percentile(r, 8)].mean(axis=0)
        mur = (np.abs(A[Y0:Y1, X0:X1] - ko).max(axis=2) < 70).mean(axis=1) > 0.05; en_u, son, bos = (0, 0), None, 0      # satırın dikey sınırı: mürekkepli en uzun şerit
        for i, m in enumerate(list(mur) + [False] * 4):
            if m: son = i if son is None else son; bos = 0; bit = i
            elif son is not None:
                bos += 1
                if bos > 3: en_u = max(en_u, (bit - son, son)); son = None
        if en_u[0] > 0.45 * (Y1 - Y0): y0, y1 = (Y0 + en_u[1]) / K - 0.4, (Y0 + en_u[1] + en_u[0]) / K + 0.7
        W.append([q[0], x0, y0, x1, y1, gv, float(cev.std()), float(np.median(cev)), float(ko.max()), acik])
    G = []
    for w in sorted(W, key=lambda w: (w[2] + w[4], w[1])):
        for g in G:
            if any(min(u[4], w[4]) - max(u[2], w[2]) > 0.5 * min(u[4] - u[2], w[4] - w[2]) and -3 < max(w[1], u[1]) - min(w[3], u[3]) < 1.6 * max(u[4] - u[2], w[4] - w[2]) for u in g): g.append(w); break
        else: G.append([w])
    S = []
    for g in G:
        g.sort(key=lambda w: w[1]); u, a_ = min(w[2] for w in g), max(w[4] for w in g); yan = " ".join(w["text"] for w in rz if min(w["bottom"], a_) - max(w["top"], u) > 0.4 * (a_ - u) and w["x0"] < g[-1][3] + 90 and w["x1"] > g[0][1] - 90)
        if RED.search(" ".join(w[0] for w in g) + " " + yan) or max(w[5] for w in g) < 66: continue
        oy, ac, ko = (np.median([w[i] for w in g]) for i in (6, 7, 8)); f = (0 if oy < 12 else 3) if g[0][9] else 0 if oy < 4 and ac > 235 else 2 if ko < 105 else 1
        S.append({"ad": " ".join(w[0] for w in g), "k": [[w[0], round(w[1] - 0.4, 1), round(u - 0.3, 1), round(w[3] + 0.4, 1), round(a_ + 0.3, 1)] for w in g], "b": [float(g[0][1]), float(u), float(g[-1][3]), float(a_)], "g": float(min(w[5] for w in g)), "f": f, "y": [v for v in ((0, 3, 1) if g[0][9] else (2, 0, 1) if ko < 105 else (1, 0, 2)) if v != f]})
    return p, S

def olc(a):
    """slaydı güncel kodla boyar, her satırın sarısını ve okunurluğunu ölçer → (işaret, [tuttu mu])"""
    d, p, S = a; r = V.isaret(d, p)
    if not r: return p, r, [False] * len(S)
    V.pisir((d, p, r)); src, kl = V._kaynak(d); D = pikepdf.new(); ic, ky, pw, ph, _ = V.slayt_kur(D, src, kl, d, p, r); q = D.add_blank_page(page_size=(pw, ph)); q.obj["/Contents"] = D.make_stream(ic); q.obj["/Resources"] = ky
    b = io.BytesIO(); D.save(b); g = pypdfium2.PdfDocument(b.getvalue())[0]; im = g.render(scale=K).to_pil().convert("RGB"); A = np.asarray(im).astype(np.int16); sari = (A[..., 0] > 200) & (A[..., 1] > 170) & (A[..., 2] < 120); out = []; ozgun = None
    for s in S:
        ok = True
        for w in s["k"]:
            R = sari[int(w[2] * K):int(w[4] * K), int(w[1] * K):int(w[3] * K)]; ok &= bool(R.size and R.mean() > 0.3)
        if ok:
            x0, y0, x1, y1 = s["b"]; c = im.crop((int((x0 - 3) * K), int((y0 - 2.5) * K), int((x1 + 3) * K), int((y1 + 2.5) * K))).convert("L"); c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS); f = io.BytesIO(); c.save(f, "PNG"); o = 0
            for psm in ("7", "6"):
                L = [q.split("\t") for q in subprocess.run(["tesseract", "-", "-", "--psm", psm, "-l", "eng", "--dpi", "400", "tsv"], input=f.getvalue(), capture_output=True).stdout.decode("utf-8", "replace").split("\n")[1:]]; L = [q for q in L if len(q) > 11 and q[11].strip()]
                if L: o = max(o, difflib.SequenceMatcher(None, slss._norm(" ".join(q[11] for q in L)), slss._norm(s["ad"])).ratio() - (0.3 if np.mean([float(q[10]) for q in L]) < 55 else 0))
            B = A[int(y0 * K):int(y1 * K), int(x0 * K):int(x1 * K)].astype(np.float32); r_, g_ = B[..., 0], B[..., 1]; kir = ((r_ > 120) & (g_ > 0.3 * r_) & (g_ < 0.84 * r_) | (B[..., 2] > 120)).mean(); mur = (B.max(axis=2) < 110).mean()
            if o < 0.68 and s.get("g", 0) >= 80 and kir < 0.2 and mur < 0.42 and ozgun is None: ozgun = pypdfium2.PdfDocument(slss.ocr_kaynak(os.path.join(slss.SLIDES, d + ".pdf")))[p - 1]; ozgun = ozgun.render(scale=K * pw / ozgun.get_size()[0]).to_pil().convert("L")
            if o < 0.68 and s.get("g", 0) >= 80 and kir < 0.2 and mur < 0.42:      # sarısız hâli de bu biçimde okunmuyorsa okunurluk ölçü değildir: temiz sarı yeter
                c = ozgun.crop((int((x0 - 3) * K), int((y0 - 2.5) * K), int((x1 + 3) * K), int((y1 + 2.5) * K))); c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS); f = io.BytesIO(); c.save(f, "PNG"); t = subprocess.run(["tesseract", "-", "-", "--psm", "7", "-l", "eng", "--dpi", "400"], input=f.getvalue(), capture_output=True).stdout.decode("utf-8", "replace")
                if difflib.SequenceMatcher(None, slss._norm(" ".join(t.split())), slss._norm(s["ad"])).ratio() < o + 0.1: o = 1
            ok = o >= 0.68 and kir < 0.3 and mur < 0.5
        out.append(ok)
    return p, r, out

def deste(C, d, soz):
    t0 = time.time(); J = json.load(open(f"{C}/{d}.json")); kp = slss.kalem(d); KP = pypdfium2.PdfDocument(kp) if kp else None; E = json.load(open(F, encoding="utf-8")).get(d, {}); H = {}; V_ = slaytlar(d); rzf = os.path.join(slss.RCACHE, d + ".json"); ham = json.load(open(rzf, encoding="utf-8")) if os.path.exists(rzf) else {}; df = f"{C}/derin_{d}.json"; der = json.load(open(df, encoding="utf-8")) if os.path.exists(df) else {}; rz = slss.resim_yazi(d); L = []
    for n, veri in V_.items():
        p = str(n); h = [w for w in ham.get(p, []) if w.get("c", 0) >= 60]
        if n in V.EL_YAZISI.get(d, ()) or not (h or p in J or p in der): continue
        L.append((d, n, veri, J.get(p, []) + der.get(p, []), h, np.asarray(KP[n - 1].render(scale=1.5 * slss.words(d)[n - 1][0] / KP[n - 1].get_size()[0]).to_pil().convert("L")) < 245 if KP is not None else None, rz.get(n, []), soz))
    with cf.ProcessPoolExecutor(3) as ex: H = {str(p): S for p, S in ex.map(aday, L, chunksize=2) if S}
    esas = {p: E.get(p) for p in H}; kf = f"{KOK}/idx/kapali/{d}.json"; kap = json.load(open(kf)) if os.path.exists(kf) else {}; kap0 = json.dumps(kap)
    for p, S in H.items():      # okunmadığı için kapatılmış yazı, bu kez okunarak doğrulanacak: kapağı kalkar
        if p in kap: kap[p] = [b for b in kap[p] if not any(min(b[2], s["b"][2]) > max(b[0], s["b"][0]) - 8 and min(b[3], s["b"][3]) > max(b[1], s["b"][1]) - 6 for s in S)]
        if p in kap and not kap[p]: del kap[p]
    if json.dumps(kap) != kap0: json.dump(kap, open(kf + ".y", "w")); os.replace(kf + ".y", kf)
    son = {}; bek = {p: list(S) for p, S in H.items()}; tamam = {p: [] for p in H}
    def kaydet(P):
        k = {}
        for p in P:
            r = json.loads(json.dumps(esas[p])) if esas[p] else {}; e = [w + ([s["f"]] if s["f"] else []) for s in tamam[p] + bek[p] for w in s["k"]]
            if e: r["ekle"] = r.get("ekle", []) + e
            k[p] = r or None
        yaz(d, k)
    for tur in range(4):
        P = [p for p in H if bek[p]] if tur else list(H)
        if not P: break
        if tur == 3: bek = {p: [] for p in H}      # hiçbir bayrakla tutmayan geri alınır, sayfa son hâliyle yeniden hesaplanır
        kaydet(P); slss_onbellek()
        with cf.ProcessPoolExecutor(3, initializer=slss_onbellek) as ex: R = {str(p): (r, ok) for p, r, ok in ex.map(olc, [(d, int(p), tamam[p] + bek[p]) for p in P])}
        for p, (r, ok) in R.items():
            son[p] = r; n = len(tamam[p]); yeni = []
            for s, o in zip(bek[p], ok[n:]):
                if o: tamam[p].append(s); continue
                y = s["y"]
                if y: s["f"] = y.pop(0); yeni.append(s)
                else: s["dus"] = 1; yeni.append(s)
            bek[p] = yeni
    I = f"{KOK}/idx/isaret/{d}.json"; j = json.load(open(I)); al = lambda r: sum((b[2] - b[0]) * (b[3] - b[1]) for b in (r or {}).get("kut", [])); az = [p for p, r in son.items() if al(r) < 0.98 * al(j.get(p))]      # ek etiket slaydın önceki sarısını eksilttiyse o slayt eski hâline döner
    if az:
        yaz(d, {p: esas[p] for p in az}); print(d, "sarısı azalan, geri alınan slayt", az, flush=True)
        for p in az: son.pop(p); tamam[p] = []
    j.update(son); json.dump(j, open(I + ".y", "w")); os.replace(I + ".y", I)
    json.dump({p: [[s["ad"], *s["b"], s["f"]] for s in S] for p, S in tamam.items() if S}, open(f"{C}/ek_{d}.json", "w"), ensure_ascii=False)
    dus = {p: [s["ad"] for s in H[p] if s not in tamam[p]] for p in H}; print(d, "eklenen satır", sum(map(len, tamam.values())), "slayt", ",".join(p for p in H if tamam[p]), "| tutmayan", {p: v for p, v in dus.items() if v}, "| %.0f sn" % (time.time() - t0), flush=True)

def slss_onbellek():
    """ekyazi değişince bellekteki okuma tazelensin"""
    slss._rz.clear()

if __name__ == "__main__":
    C = sys.argv[1]; soz = sozluk(C)
    for d in sys.argv[2:]: deste(C, d, soz)
