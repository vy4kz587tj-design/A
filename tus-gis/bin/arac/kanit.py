# "=" slayt cümlesi ile çerçevenin gösterdiği metni karşılaştırır: python3 -I kanit.py <eşik> <deste>...
import sys, os
sys.path.insert(0, "/home/user/a/tus-gis/bin"); os.chdir("/home/user/a/tus-gis")
import slss, soru
es = float(sys.argv[1])
for d in sys.argv[2:]:
    ör = []
    for i, q in enumerate(soru.oku(d)[0], 1):
        hl = q.get("hl", ""); k = q.get("kanit") or q.get("why") or q.get("cumle") or ""
        if not hl or hl[:1] == "-": continue
        g = q.get("_d"); ans = q["o"][g] if isinstance(g, int) else q["o"][0]
        try: p, fr, rows, lh, pw, ph = slss.yer_satir(d, int(q["p"]), hl, ans, q["stem"])
        except Exception as e: ör.append((i, q["p"], "HATA", str(e)[:60])); continue
        t = " ".join(x["text"] for r in rows for x in r); K = slss._tk(k); T = slss._tk(t)
        o = slss._hit(K, T) / max(1, len(K)); A = slss._tk(ans); oa = slss._hit(A, T) / max(1, len(A))
        if o < es: ör.append((i, f"s{q['p']}→{p}", round(o, 2), round(oa, 2), "| " + q["stem"][:60], "| " + ans[:44], "| " + t[:110]))
    print(d, len(ör)); [print("   ", *o) for o in ör]
