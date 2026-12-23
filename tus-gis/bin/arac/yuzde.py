"""slayttaki satırların yüzde kutuları (kesit bölgesi yazmak için): python3 -I yuzde.py <deste> <sayfa> [<sayfa>...]"""
import sys; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss
d=sys.argv[1]
for p in map(int,sys.argv[2:]):
    pw,ph,ws=slss.words(d)[p-1]; print("==",p,round(pw),round(ph)); R=[]
    for w in sorted(ws,key=lambda w:(w["top"]+w["bottom"])/2):
        c=(w["top"]+w["bottom"])/2
        if R and abs(R[-1][0]-c)<0.45*(w["bottom"]-w["top"]): R[-1][1].append(w)
        else: R.append([c,[w]])
    for _,r in R:
        r.sort(key=lambda w:w["x0"]); print("%4.0f,%.0f,%.0f,%.0f  %s"%(min(w["x0"] for w in r)*100/pw,min(w["top"] for w in r)*100/ph,max(w["x1"] for w in r)*100/pw,max(w["bottom"] for w in r)*100/ph," ".join(w["text"] for w in r)[:110]))
