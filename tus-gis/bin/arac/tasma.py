# altçizgisi sarıyı aşan ya da sarısız kalan slaytlar (önbellekten): python3 -I tasma.py [--sil] <deste>...   --sil: o slaytların işaretini önbellekten düşürür
import sys, json, os; R="/home/user/a/tus-gis"; sys.path.insert(0, R+"/bin"); import vektor
sil="--sil" in sys.argv; D=[a for a in sys.argv[1:] if a!="--sil"]; top=0
for d in D:
    f=R+"/idx/isaret/"+d+".json"; J=json.load(open(f)); y={}
    for p,q in J.items():
        if not p.isdigit() or not q: continue
        e=[tuple(c[:4]) for c in q["op"]]; n=[tuple(c[:4]) for c in vektor._cizgi_kirp([(*c[:4], 0) for c in q["op"]],[b[:4] for b in q["kut"]])]
        fark=sum(c[2]-c[0] for c in e)-sum(c[2]-c[0] for c in n)
        if fark>1.5: y[int(p)]=[round(fark,1), [tuple(round(v) for v in c) for c in e if c not in n][:4]]
    top+=len(y); print(d,len(y),dict(sorted(y.items())))
    if sil and y:
        for p in y: J.pop(str(p),None)
        json.dump(J,open(f,"w"))
print("toplam",top)
