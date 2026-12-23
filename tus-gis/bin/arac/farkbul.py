"""eski ve yeni vektor.py hangi sayfada farklı işaret üretiyor: python3 -I farkbul.py <eski.py> <deste>...  → $S/fark_<deste>.json; önbelleğe yazmaz"""
import sys, os, json, importlib.util, concurrent.futures as cf
sys.path.insert(0, "/home/user/a/tus-gis/bin"); S = "/tmp/claude-0/s/737002142336/scratchpad/"
import vektor, proto, slss
sp = importlib.util.spec_from_file_location("vektor_eski", sys.argv[1]); eski = importlib.util.module_from_spec(sp); sp.loader.exec_module(eski); eski.__file__ = vektor.__file__
def is_(a):
    d, p = a
    try: x, y = eski.isaret(d, p), vektor.isaret(d, p)
    except Exception as e: return p, "HATA %r" % e
    if x == y: return p, None
    f = lambda i: (i or {"on": ""})["on"].split("\n") if i else []
    A, B = set(f(x)), set(f(y)); return p, [sorted(A - B)[:6], sorted(B - A)[:6]]
for d in sys.argv[2:]:
    sl = list(proto.slaytlar(d)); slss.words(d); slss.resim_yazi(d); slss.ocr_sayfa(d)
    with cf.ProcessPoolExecutor(2) as ex: r = [(p, v) for p, v in ex.map(is_, [(d, p) for p in sl], chunksize=4) if v]
    json.dump(r, open(S + "fark_%s.json" % d, "w"), ensure_ascii=False); print(d, len(sl), "slayt, farklı:", [p for p, _ in r], flush=True)
