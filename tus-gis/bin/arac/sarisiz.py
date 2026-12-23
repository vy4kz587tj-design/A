"""şekil etiketlerinin çoğu sarı almamış sayfalar: python3 -I sarisiz.py <deste>..."""
import sys,pickle,os; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss,json
E=json.load(open("/home/user/a/tus-gis/qb/ekyazi.json",encoding="utf-8"))
for d in sys.argv[1:]:
    R=slss.resim_yazi(d); L=[]; PH=[x[1] for x in slss.words(d)]
    for p,W in sorted(R.items()):
        f="/home/user/a/tus-gis/idx/pis/%s/%d.pkl"%(d,p)
        if not os.path.exists(f): continue
        X=pickle.load(open(f,"rb")); X=X if isinstance(X,dict) else X; sar=[tuple(b[:4]) for b in X["sar"]]+[tuple(r[0]) for r in X["res"]]+[tuple(m[0]) for m in X["mas"]]
        w=[w for w in W if w.get("c",0)>=60 and sum(c.isalnum() for c in w["text"])>=3]; n=0
        for a in w:
            x,y=(a["x0"]+a["x1"])/2,PH[p-1]-(a["top"]+a["bottom"])/2
            n+=any(b[0]-1<=x<=b[2]+1 and b[1]-1<=y<=b[3]+1 for b in sar)
        if len(w)>=3 and n<0.5*len(w): L.append((p,n,len(w)))
    print(d,L,flush=True)
