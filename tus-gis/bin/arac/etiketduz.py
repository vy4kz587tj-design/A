"""Tek slaydın etiketlerini elle düzeltir, işaret önbelleğinden düşürür: from etiketduz import duz
duz(deste, sayfa, cikar=["yazı parçası"...], ekle=[["yazı", x0, üst, x1, alt(, bayrak)]...], sil=[[x0, üst, x1, alt]...])   (pt; cikar: ekyazi'deki eski eklerden adı geçenleri atar; sil kutusuna düşen eski ekler de atılır)"""
import sys, os, json
sys.path.insert(0, "/home/user/a/tus-gis/bin/arac"); sys.path.insert(0, "/home/user/a/tus-gis/bin")
import tamamla as T
def duz(d, p, cikar=(), ekle=(), sil=()):
    r = json.load(open(T.F, encoding="utf-8")).get(d, {}).get(str(p)) or {}; e = [w for w in r.get("ekle", []) if not any(c.lower() in w[0].lower() for c in cikar) and not any(b[0] <= (w[1] + w[3]) / 2 <= b[2] and b[1] <= (w[2] + w[4]) / 2 <= b[3] for b in sil)] + [list(w) for w in ekle]; s = r.get("sil", []) + [list(b) for b in sil]
    n = {**({"sil": s} if s else {}), **({"ekle": e} if e else {})}; T.yaz(d, {str(p): n or None})
    f = "%s/idx/isaret/%s.json" % (T.KOK, d); j = json.load(open(f)); j.pop(str(p), None); json.dump(j, open(f + ".y", "w")); os.replace(f + ".y", f)
