# ekyaz.py <eklenecek.json>: {deste:{sayfa:{sil,ekle}}} parçasını qb/ekyazi.json'a aynı biçimle katar, dosyanın zaman damgasını korur, etkilenen sayfaların işaret önbelleğini siler
import json, sys, os
R="/home/user/a/tus-gis/"; p=R+"qb/ekyazi.json"; st=os.stat(p); J=json.load(open(p,encoding="utf-8")); Y=json.load(open(sys.argv[1],encoding="utf-8")); et={}
for d,v in Y.items():
    for s,e in v.items():
        h=J.setdefault(d,{}).setdefault(str(s),{}); et.setdefault(d,set()).add(str(s))
        for k in ("sil","ekle"):
            for x in e.get(k,[]):
                if x not in h.setdefault(k,[]): h[k].append(x)
        for k in ("sil","ekle"):
            if not h.get(k): h.pop(k,None)
        J[d][str(s)]={k:h[k] for k in ("sil","ekle") if k in h}
q=lambda x: json.dumps(x,ensure_ascii=False)
t="{\n"+",\n".join(' %s: {\n%s\n }'%(q(d),",\n".join('  %s: {\n%s\n  }'%(q(s),",\n".join('   %s: [\n%s\n   ]'%(q(k),",\n".join("    "+q(x) for x in L)) for k,L in e.items())) for s,e in v.items())) for d,v in J.items())+"\n}\n"
assert json.loads(t)==J; open(p,"w",encoding="utf-8").write(t); os.utime(p,ns=(st.st_atime_ns,st.st_mtime_ns))
for d,L in et.items():
    f=R+"idx/isaret/%s.json"%d
    if os.path.exists(f):
        K=json.load(open(f)); n=[s for s in L if K.pop(s,None) is not None]; json.dump(K,open(f,"w")); print(d,"işaret silindi:",sorted(map(int,L)))
    else: print(d,"önbellek yok:",sorted(map(int,L)))
