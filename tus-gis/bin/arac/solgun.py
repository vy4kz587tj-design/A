# solgun.py : deste başına sarıda görünmeyecek kadar açık madde işareti sayısı ve sarıya giren sayfa numarası
import sys, json, os, glob; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor as V, slss, numpy as np, concurrent.futures as cf
def _solgun(im,k,w):
    q=np.asarray(im.crop((int(w["x0"]*k),int(w["top"]*k),int(w["x1"]*k)+1,int(w["bottom"]*k)+1)),np.float32).reshape(-1,3)/255
    return len(q)>0 and V._parlak(V.SARI)/V._parlak(np.percentile(q,2,axis=0))<1.35
def is_(a):
    d,p=a; pw,ph,ws=slss.words(d)[p-1]
    M=[w for w in ws if not any(c.isalnum() for c in w["text"])]; no=[w["text"] for w in ws if slss.sayfa_no(w,pw,ph) and V._cumlede(w,ws)]
    if not M or p in slss.ocr_sayfa(d): return d,p,0,no
    im=V._ham(d,p,72,True); return d,p,sum(_solgun(im,im.width/pw,w) for w in M),no
if __name__=="__main__":
    D=sys.argv[1:]; I=[(d,p+1) for d in D for p in range(len(slss.words(d)))]; T={}
    with cf.ProcessPoolExecutor(3) as ex:
        for d,p,n,no in ex.map(is_,I,chunksize=8):
            t=T.setdefault(d,[0,0,[]]); t[0]+=n; t[1]+=n>0
            if no: t[2].append((p,no))
    for d,t in T.items(): print(d,"solgun işaret",t[0],"slayt",t[1],"| cümleye giren sayfa no",t[2][:12])
