"""sarı almamış BASILI yazı: python3 -I bosyazi.py <deste>..."""
import sys; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor as V, slss, json, os
for d in sys.argv[1:]:
    I=json.load(open(os.path.join(slss.ROOT,"idx","isaret",d+".json"))); W=slss.words(d); oc=slss.ocr_sayfa(d)
    for p,(pw,ph,ws) in enumerate(W,1):
        if p in V.EL_YAZISI.get(d,()) or p in oc: continue
        t=I.get(str(p)); K=t["kut"] if t else []; L=[w for w in ws if sum(c.isalnum() for c in w["text"])>=2 and not slss.sayfa_no(w,pw,ph)]
        B=[w for w in L if not any(b[0]-1<=(w["x0"]+w["x1"])/2<=b[2]+1 and b[1]-1<=(w["top"]+w["bottom"])/2<=b[3]+1 for b in K)]
        if B: print(d[3:],p,"%d/%d"%(len(B),len(L)),[w["text"] for w in B][:8])
