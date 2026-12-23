# "=" cümlesini en iyi gösteren satır aralığını önerir: oner.py <deste>... [--yaz]   (yalnız kapsama belirgin artıyorsa)
import sys, os, re, time, shutil
sys.path.insert(0, "/home/user/a/tus-gis/bin"); os.chdir("/home/user/a/tus-gis")
import slss, soru
yaz = "--yaz" in sys.argv; atla = set(open("/tmp/claude-0/s/737002142336/scratchpad/oner_atla.txt", encoding="utf-8").read().split("\n")) if os.path.exists("/tmp/claude-0/s/737002142336/scratchpad/oner_atla.txt") else set()
met = lambda L: " ".join(w["text"] for w in L)
sy = lambda t: {n.replace(",", ".") for n in re.findall(r"\d+(?:[.,]\d+)?", t)}
def kaps(K, N, t):      # kelime + sayı kapsaması
    T = slss._tk(t); n = len(K) + len(N)
    return (slss._hit(K, T) + len(N & sy(t))) / max(1, n)
for d in [a for a in sys.argv[1:] if a[:2] != "--"]:
    Q = soru.oku(d)[0]; W = slss.words(d); deg = []
    for i, q in enumerate(Q, 1):
        hl = q.get("hl", ""); p = int(q["p"])
        if not hl or hl[:1] == "-": continue
        ans = q["o"][q["_d"]]; ols = bool(slss.OLUMSUZ.search(slss.fold(q["stem"]))); hed = q["why"] + ("" if ols else " " + ans); K = slss._tk(hed); N = sy(q["why"])
        pp, fr, rows, lh, pw, ph = slss.yer_satir(d, p, hl, ans, q["stem"])
        if pp != p or not fr: continue
        simdi = kaps(K, N, " ".join(met(r) for r in rows))
        if simdi >= 0.8: continue
        ws = [w for w in W[p - 1][2] if not slss.sayfa_no(w, pw, ph)]; Sx = [[w for w in s if not slss._madde(w["text"])] for s in slss._sentences(ws)]; Sx = [s for s in Sx if s]
        en = (simdi - 0.03 * len(rows), None)
        for a in range(len(Sx)):
            P = []
            for b in range(a, min(len(Sx), a + 7)):
                s = Sx[b]
                if P and min(max(w["x1"] for w in P), max(w["x1"] for w in s)) <= max(min(w["x0"] for w in P), min(w["x0"] for w in s)): break
                P = P + s; r = slss._rows(P)
                if len(r) > 8: break
                v = kaps(K, N, met(P)) - 0.03 * len(r)
                if v > en[0] + 1e-6: en = (v, (a, b, P, len(r)))
        if not en[1]: continue
        a, b, P, nr = en[1]; yeni = kaps(K, N, met(P))
        if yeni < simdi + 0.15: continue
        ilk, son = Sx[a], Sx[b]; ok = None
        if a == b and len(ilk) <= 8: adaylar = [met(ilk)]
        else: adaylar = ["%s … %s" % (met(ilk[:m]), met(son[-n:])) for m in sorted({min(len(ilk), v) for v in (4, 5, 6, 3, 7, 9)}, key=lambda v: abs(v - 4)) for n in sorted({min(len(son), v) for v in (3, 4, 2, 5, 7)}, key=lambda v: abs(v - 3))]
        for h in adaylar:
            try: p2, f2, r2, *_ = slss.yer_satir(d, p, h, ans, q["stem"])
            except Exception: continue
            if p2 == p and f2 and len(r2) <= nr + 2 and kaps(K, N, " ".join(met(r) for r in r2)) >= yeni - 0.05: ok = (h, r2); break
        if not ok or q["stem"][:40] in atla: 
            if not ok: print("  ? %s #%d s%d %.2f→%.2f aralık yazılamadı | %s" % (d[3:], i, p, simdi, yeni, met(P)[:90]))
            continue
        t0 = " ".join(met(r) for r in rows); t1 = " ".join(met(r) for r in ok[1]); KA = slss._tk(ans); NA = sy(ans); c0 = 1.0 if ols else kaps(KA, NA, t0); c1 = 1.0 if ols else kaps(KA, NA, t1)
        if c1 < c0 + 0.2 and yeni < simdi + 0.35: continue
        if c0 >= 0.99 and not ols and yeni < simdi + 0.5: continue
        deg.append((q["stem"], p, hl, ok[0])); print("%s #%d s%d %.2f→%.2f | %s | → %s\n      eski: %s\n      yeni: %s" % (d[3:], i, p, simdi, yeni, q["stem"][:70], ans[:50], " / ".join(met(r) for r in rows)[:170], " / ".join(met(r) for r in ok[1])[:330]))
    if yaz and deg:
        f = "qb/soru/%s.txt" % d; s = open(f, encoding="utf-8").read().split("\n"); shutil.copy(f, "/tmp/claude-0/s/737002142336/scratchpad/bak/%s.txt.%d" % (d, time.time())); n = 0
        for st, p, eski, yh in deg:
            for j, l in enumerate(s):
                if l.lstrip("~").strip() == st.split("\n")[0].strip():
                    k = j - 1
                    while s[k][:1] == "%": k -= 1
                    P = s[k].split(" | ")
                    if P[0].split("-")[0] == str(p) and P[1] == eski: P[1] = yh; s[k] = " | ".join(P); n += 1
        open(f + ".g", "w", encoding="utf-8").write("\n".join(s)); os.replace(f + ".g", f); print(d, "yazıldı", n, "/", len(deg))
