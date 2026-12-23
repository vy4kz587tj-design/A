"""ekyazi.json'da kaydı olan sayfaları işaret önbelleğinden düşürür (elle düzeltmeden sonra, üretimden önce): python3 -I bin/arac/etkaz.py <deste>..."""
import json, os, sys
K = "/home/user/a/tus-gis"; E = json.load(open(K + "/qb/ekyazi.json", encoding="utf-8"))
for d in sys.argv[1:]:
    f = "%s/idx/isaret/%s.json" % (K, d); j = json.load(open(f)); L = [p for p in E.get(d, {}) if p in j]
    for p in L: del j[p]
    json.dump(j, open(f + ".y", "w")); os.replace(f + ".y", f); print(d, "düşen", len(L))
