# çerçevesi ne hl satırını ne de cevabın terimlerini gösteren sorular: python3 -I cevapyok.py <deste>...
import sys, os
sys.path.insert(0, "/home/user/a/tus-gis/bin"); os.chdir("/home/user/a/tus-gis")
import slss, soru
for d in sys.argv[1:]:
    ör = []
    for i, q in enumerate(soru.oku(d)[0], 1):
        hl = q.get("hl", "")
        if not hl or hl[:1] == "-" or "…" in hl: continue
        g = q.get("_d"); ans = q["o"][g] if isinstance(g, int) else q["o"][0]
        p, fr, rows, lh, pw, ph = slss.yer_satir(d, int(q["p"]), hl, ans, q["stem"])
        if not fr: ör.append((i, q["p"], "ÇERÇEVE YOK", hl[:50])); continue
        P = slss.words(d)[int(q["p"]) - 1][2]; sc, w = slss.match(P, hl)
        ic = sum(fr[0] <= (a["x0"] + a["x1"]) / 2 <= fr[2] and fr[1] <= (a["top"] + a["bottom"]) / 2 <= fr[3] for a in w) / max(1, len(w)) if p == int(q["p"]) else 0
        t = " ".join(x["text"] for r in rows for x in r); ka = slss._tk(ans); oran = slss._hit(ka, slss._tk(t)) / max(1, len(ka))
        if ic < 0.45 and oran < 0.67: ör.append((i, f"s{q['p']}→{p}", round(ic, 2), round(oran, 2), hl[:46], "| " + ans[:44], "| " + t[:80]))
    print(d, len(ör)); [print("   ", o) for o in ör]
