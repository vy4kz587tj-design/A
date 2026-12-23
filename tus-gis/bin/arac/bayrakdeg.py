# bayrakdeg.py <deste> <sayfa> <eski bayrak> <yeni bayrak> [adı içeren...] : ekyazi'deki etiketlerin bayrağını değiştirir
import sys, json; sys.path.insert(0,"/home/user/a/tus-gis/bin/arac"); from etiketduz import duz; import tamamla as T
d,p,a,b=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); ad=sys.argv[5:]
E=json.load(open(T.F,encoding="utf-8")); r=E[d][str(p)]; n=0
for w in r.get("ekle",[]):
    if len(w)>5 and abs(w[5]-a)<0.01 and (not ad or any(x in w[0] for x in ad)): w[5]=b; n+=1
T.yaz(d,{str(p):r}); duz(d,p); print(d,p,n)
