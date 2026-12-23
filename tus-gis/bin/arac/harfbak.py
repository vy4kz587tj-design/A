"""basılı kelimelerin harf denetimi: her slayt yeniden pişirilir, örtüsüyle uyuşmayıp düzeltilen kelimeler yazılır.  python3 -I harfbak.py <deste>[:sayfa,...]...  → $S/harf_<deste>.json"""
import sys, os, json, pickle, time, concurrent.futures as cf
sys.path.insert(0, "/home/user/a/tus-gis/bin"); S = "/tmp/claude-0/s/737002142336/scratchpad/"
import vektor, proto, slss
def is_(a):
    d, p = a
    try:
        r = vektor.isaret(d, p)
        if not r: return p, []
        r = json.loads(json.dumps(r)); vektor.pisir((d, p, r)); return p, pickle.load(open(vektor._pis_yol(d, p), "rb")).get("duz", [])
    except Exception as e: return p, [("HATA %r" % e, 0, 0, [])]
if __name__ == "__main__":
    for a in sys.argv[1:]:
        t = time.time(); d, _, s = a.partition(":"); sl = [int(x) for x in s.split(",")] if s else list(proto.slaytlar(d)); slss.words(d); slss.resim_yazi(d); slss.ocr_sayfa(d)
        with cf.ProcessPoolExecutor(int(os.environ.get("N", 3))) as ex: R = {p: v for p, v in ex.map(is_, [(d, p) for p in sl], chunksize=2) if v}
        json.dump(R, open(S + "harf_%s.json" % d, "w"), ensure_ascii=False); print(d, len(sl), "slayt %.0f sn, düzeltilen:" % (time.time() - t), sum(map(len, R.values())), {p: [(x[0], x[1], x[2]) for x in v][:6] for p, v in R.items()}, flush=True)
