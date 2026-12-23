"""işaret önbelleğinden yalnız verilen sayfaları düşürür: python3 -I sayfasil.py <deste>:<sayfa,sayfa>...  |  -s → soluk_<deste>.json'daki sayfalar"""
import sys, os, json
S="/tmp/claude-0/s/737002142336/scratchpad/"
for a in sys.argv[1:]:
    if a=="-s": continue
    d,_,p=a.partition(":"); f="/home/user/a/tus-gis/idx/isaret/%s.json"%d; j=json.load(open(f))
    ps=[int(x) for x in p.split(",")] if p else [q for q,k in json.load(open(S+"soluk_%s.json"%d)) if "-s" not in sys.argv or any(w[0][0]!="°" for w in k)]
    n=[q for q in ps if j.pop(str(q),None) is not None]; json.dump(j,open(f+".y","w")); os.replace(f+".y",f); print(d,"silinen",n)
