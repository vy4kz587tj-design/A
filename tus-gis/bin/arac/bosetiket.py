"""sarı almamış şekil etiketleri: python3 -I bosetiket.py <deste>... → deste sayfa kaç/toplam [kelimeler]"""
import sys; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor as V, slss, json, os
for d in sys.argv[1:]:
    rz=slss.resim_yazi(d); f=os.path.join(slss.ROOT,"idx","isaret",d+".json"); I=json.load(open(f)); W=slss.words(d); sy=[]
    for p in range(1,len(W)+1):
        t=I.get(str(p)); L=[w for w in rz.get(p,[]) if w.get("c",0)>=60 and sum(c.isalnum() for c in w["text"])>=3]
        if not L or p in V.EL_YAZISI.get(d,()): continue
        K=t["kut"] if t else []; B=[w for w in L if not any(b[0]-1<=(w["x0"]+w["x1"])/2<=b[2]+1 and b[1]<=(w["top"]+w["bottom"])/2<=b[3] for b in K)]
        if B: sy.append((p,len(B),len(L),[w["text"] for w in B][:9]))
    for p,a,b,k in sy: print(d[3:],p,"%d/%d"%(a,b),"KAPALI" if str(p) in V._kapali(d) else "",k)
