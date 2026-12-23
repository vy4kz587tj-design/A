# ocrsayfa.py <deste> <sayfa,...>: yalnız bu sayfaların resim içi yazısını kalemsiz kopyadan yeniden okur, önbelleği günceller; eski ve yeni kelimeleri yazar
import sys, os, json
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss
d=sys.argv[1]; f=os.path.join(slss.RCACHE,d+".json"); e=json.load(open(f,encoding="utf-8")); src=os.path.join(slss.SLIDES,d+".pdf"); W=slss.words(d); oc=slss.ocr_sayfa(d)
for p in [int(x) for x in sys.argv[2].split(",")]:
    pw,ph,ws=W[p-1]; i,r=slss._resim_ocr((slss.ocr_kaynak(src),p,pw,ph,[] if p in oc else ws,p in oc)); eski=e.get(str(p)) or []
    print(d,p,"eski",len(eski),[w["text"] for w in eski][:60]); print("   yeni",len(r or []),[w["text"] for w in r or []][:60])
    e.pop(str(p),None)
    if r: e[str(p)]=r
json.dump(e,open(f,"w",encoding="utf-8"),ensure_ascii=False)
