# plan.py <deste> <slayt>: işaret planını yazdırır (kutu zemini/yönü, karışım komutları)
import sys
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor as V, slss, numpy as np
from PIL import Image
d,p=sys.argv[1],int(sys.argv[2]); pw,ph,ws=slss.words(d)[p-1]; print("sayfa",pw,ph,"ocr" if p in slss.ocr_sayfa(d) else "", "resim yazısı", len(slss.resim_yazi(d).get(p,[])))
_s=V._saglam; _d=V._dilim
def D(A,k,b,ic,esik=4.5):
    r=_d(A,k,b,ic,esik)
    print("DILIM",[round(v,1) for v in b]," ".join(w["text"] for w in ic)[:60]); 
    for q in r or []: print("    ",[round(v,1) for v in q[0]],[round(v,3) for v in q[1]],q[2]," ".join(w["text"] for w in q[3])[:50])
    return r
def SA(A,k,par,esik=4.5):
    r=_s(A,k,par,esik)
    for b,z,t,ic in r: print("  SAGLAM",[round(v,1) for v in b],[round(v,3) for v in z],t,[(w["text"],g,y) for w,g,y in ic][:4])
    return r
V._dilim=D; V._saglam=SA; r=V.isaret(d,p); print(r["on"][:1500] if r else r)
