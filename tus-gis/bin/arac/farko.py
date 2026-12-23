"""üretimdeki işaret önbelleği ile güncel kodun işareti hangi sayfada farklı: python3 -I farko.py <deste>...  → $S/farko_<deste>.json; önbelleğe yazmaz"""
import sys, os, json, concurrent.futures as cf
sys.path.insert(0, "/home/user/a/tus-gis/bin"); S = "/tmp/claude-0/s/737002142336/scratchpad/"
import vektor, proto, slss
def is_(a):
    try: return a[1], json.loads(json.dumps(vektor.isaret(*a)))
    except Exception as e: return a[1], "HATA %r" % e
if __name__ == "__main__":
    for d in sys.argv[1:]:
        try: O = json.load(open(os.path.join(slss.ROOT, "idx", "isaret", d + ".json")))
        except OSError: print(d, "önbellek yok", flush=True); continue
        sl = [p for p in proto.slaytlar(d) if str(p) in O]; slss.words(d); slss.resim_yazi(d); slss.ocr_sayfa(d); R = {}
        with cf.ProcessPoolExecutor(int(os.environ.get("N", 3))) as ex:
            for p, y in ex.map(is_, [(d, p) for p in sl], chunksize=2):
                x = O[str(p)]
                if x == y: continue
                k = lambda i: {tuple(q) for q in (i or {}).get("kut", [])} if not isinstance(i, str) else set(); R[p] = {"gitti": sorted(k(x) - k(y)), "geldi": sorted(k(y) - k(x)), "hata": y if isinstance(y, str) and y else ""}
        json.dump(R, open(S + "farko_%s.json" % d, "w"), ensure_ascii=False)
        print(d, len(sl), "slayt, farklı:", {p: (len(v["gitti"]), len(v["geldi"])) for p, v in R.items()}, [v["hata"] for v in R.values() if v["hata"]][:2], flush=True)
