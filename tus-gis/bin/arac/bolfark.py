"""soru kesitinde alt/üst simgeyi harfinden ayıran eski satır bölmeleri: python3 -I bolfark.py <deste>..."""
import sys, os, json
sys.path.insert(0, "/home/user/a/tus-gis/bin"); import klasik, slss, proto
K = next(v for v in vars(klasik).values() if isinstance(v, type) and hasattr(v, "pencere")); o = object.__new__(K); yeni = K.bol
def eski(g, kap):
    n = len(g); en = lambda i, j: g[j - 1]["x1"] - g[i]["x0"]; iyi = [(0, 0.0, 0)] + [None] * n
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            if en(i, j) > kap and j - i > 1: break
            v = (iyi[i][0] + 1, iyi[i][1] + (kap - en(i, j)) ** 2, i)
            if iyi[j] is None or v[:2] < iyi[j][:2]: iyi[j] = v
    par, j = [], n
    while j: par.insert(0, g[iyi[j][2]:j]); j = iyi[j][2]
    return par
C = klasik
def bolunmus(q, bol):
    pg, fr, rows, lh, pw, ph = slss.yer_satir(q["deck"], int(q["p"]), q.get("hl", ""), q["o"]["ABCDE".index(q["a"])], q["stem"])
    if not fr: return []
    pt = sorted(v["bottom"] - v["top"] for g in rows for v in g); pt = pt[len(pt) // 2] / 1.17; ws = slss.words(q["deck"])[pg - 1][2]
    if o.pencere(ws, fr, rows, lh, pt, pw, ph): return []
    k = C.SSPT / pt; ic = C.CW - C.SOL - C.SAG - 5
    for _ in range(4):
        par = [p for g in rows for p in bol(sorted(g, key=lambda v: v["x0"]), ic / k)]; k = min(C.SSUST / pt, ic / max(p[-1]["x1"] - p[0]["x0"] for p in par)); h = 13 + sum((max(v["bottom"] for v in p) - min(v["top"] for v in p)) * 1.33 * k for p in par) + 6
        if h <= C.SSBOY + 20: break
        k *= 0.9
    out = []
    for a, b in zip(par, par[1:]):
        x, y = a[-1], b[0]; h = max(x["bottom"] - x["top"], y["bottom"] - y["top"])
        if abs(x["top"] - y["top"]) < h and -0.2 * h < y["x0"] - x["x1"] < 0.12 * h: out.append(x["text"] + "|" + y["text"])
    return out
for d in sys.argv[1:]:
    Q = json.load(open("/home/user/a/tus-gis/qb/proto/%s_part1.json" % d)); Q = Q["q"] if isinstance(Q, dict) and "q" in Q else Q; Q = Q if isinstance(Q, list) else [x for v in Q.values() if isinstance(v, list) for x in v]; r = []; e = 0
    for i, q in enumerate(Q, 1):
        if not isinstance(q, dict) or "stem" not in q: continue
        q.setdefault("deck", d)
        try: v = bolunmus(q, eski); y = bolunmus(q, yeni)
        except Exception as h: e += 1; continue
        if v: r.append((i, q["p"], v, "yeni:", y))
    print(d, len(Q), "soru, simgesi ayrılan:", r, "hata %d" % e if e else "", flush=True)
