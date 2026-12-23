"""qb/ekyazi.json'dan elle eklenmiş etiketi çıkarır, zaman damgası korunur, sayfanın işaret önbelleği silinir: python3 -I ekcikar.py <deste> <sayfa> <x0,üst>..."""
import json, os, sys
R="/home/user/a/tus-gis/"; p=R+"qb/ekyazi.json"; st=os.stat(p); J=json.load(open(p,encoding="utf-8")); d,s=sys.argv[1:3]; B=[tuple(float(v) for v in a.split(",")) for a in sys.argv[3:]]
E=J[d][s]; n=len(E.get("ekle",[])); E["ekle"]=[e for e in E.get("ekle",[]) if not any(abs(e[1]-x)<0.6 and abs(e[2]-y)<0.6 for x,y in B)]; print("çıkarılan",n-len(E["ekle"]))
if not E["ekle"]: E.pop("ekle")
q=lambda x: json.dumps(x,ensure_ascii=False)
t="{\n"+",\n".join(' %s: {\n%s\n }'%(q(d),",\n".join('  %s: {\n%s\n  }'%(q(s),",\n".join('   %s: [\n%s\n   ]'%(q(k),",\n".join("    "+q(x) for x in L)) for k,L in e.items())) for s,e in v.items())) for d,v in J.items())+"\n}\n"
assert json.loads(t)==J; open(p,"w",encoding="utf-8").write(t); os.utime(p,ns=(st.st_atime_ns,st.st_mtime_ns)); f=R+"idx/isaret/%s.json"%d
if os.path.exists(f): K=json.load(open(f)); K.pop(s,None); json.dump(K,open(f,"w"))
