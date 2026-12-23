# adaybak.py <deste>: tamamla'nın adaylarını yazmadan listeler
import sys,json,os; sys.path.insert(0,"/home/user/a/tus-gis/bin/arac"); sys.path.insert(0,"/home/user/a/tus-gis/bin"); import tamamla as T, slss, numpy as np, pypdfium2, concurrent.futures as cf
C="/tmp/claude-0/s/737002142336/scratchpad/ss"; soz=T.sozluk(C); d=sys.argv[1]; V_=T.slaytlar(d); J=json.load(open(C+"/"+d+".json")); f=os.path.join(slss.RCACHE,d+".json"); ham=json.load(open(f,encoding="utf-8")) if os.path.exists(f) else {}; der=json.load(open(C+"/derin_"+d+".json")); E=json.load(open(T.F,encoding="utf-8")).get(d,{}); kp=slss.kalem(d); KP=pypdfium2.PdfDocument(kp) if kp else None; rz=slss.resim_yazi(d); L=[]
for n,veri in V_.items():
    p=str(n); h=[w for w in ham.get(p,[]) if w.get("c",0)>=60]
    if n in T.V.EL_YAZISI.get(d,()) or not (h or p in J or p in der): continue
    km=np.asarray(KP[n-1].render(scale=1.5*slss.words(d)[n-1][0]/KP[n-1].get_size()[0]).to_pil().convert("L"))<245 if KP is not None else None
    L.append((d,n,veri,J.get(p,[])+der.get(p,[]),h,km,rz.get(n,[]),soz,(E.get(p) or {}).get("ekle",[])))
with cf.ProcessPoolExecutor(3) as ex:
    for p,S in ex.map(T.aday,L,chunksize=2):
        if S: print(p,[(s["ad"],s["f"],[round(v) for v in s["b"]]) for s in S])
